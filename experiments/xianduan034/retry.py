"""Retry one full snapshot with a user-authorized higher runtime budget."""

from __future__ import annotations

import gzip
import os
import resource
import shutil
import sys
import threading
import time
from typing import Any

from budget import seed_count
from run import ROOT, normalize, save

import chanlab.algo.xianduan as xd_module
from chanlab.algo.bi import BiSeries
from chanlab.algo.chan_table import ChanTable
from chanlab.algo.fenxing import FenxingSeries
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.merged_kline import MergedKlineSeries
from chanlab.algo.xianduan import XianduanSeries
from chanlab.data.fenxing_table import plain


def main() -> None:
    """Preserve selector logic while changing only its runtime limit."""
    bm = os.environ.get("MEMO034_BI", "weak")
    xm = os.environ.get("MEMO034_XD", "weak")
    key = f"bi-{bm}_xd-{xm}"
    budget = int(os.environ.get("MEMO034_STATE_LIMIT", "200000000"))
    sys.setrecursionlimit(20000)
    raw = KlineTSeries.read_csv(
        ROOT / "adapted/table.csv", ROOT / "adapted/context.csv"
    )
    merged = MergedKlineSeries.derive_from(raw, {"initialization": "UP"}, "memo015")
    fx = FenxingSeries.derive_from(merged, {}, "memo019")
    bi = BiSeries.derive_from(fx, {"distance_mode": bm}, "memo029")
    original = xd_module.solve
    metrics: dict[str, Any] = {
        "bi": len(bi),
        "state_budget": budget,
        "recursion_limit": sys.getrecursionlimit(),
    }

    def measured(data: dict[str, Any], pens: list[Any]) -> dict[str, Any]:
        metrics["initial_states"] = seed_count(data, pens)
        save(f"{key}-retry-metrics.json", metrics)
        print("seed_count", key, metrics["initial_states"], flush=True)
        result: dict[str, Any] = original(data, pens, limit=budget)
        metrics.update(
            {k: result[k] for k in ("state_records", "state_digest") if k in result}
        )
        return result

    xd_module.solve = measured
    done = threading.Event()
    owner = threading.get_ident()

    def monitor() -> None:
        """Observe counters without tracing or mutating calculation frames."""
        while not done.wait(20):
            frame = sys._current_frames().get(owner)
            while frame is not None:
                if (
                    frame.f_code.co_filename.endswith("_xianduan_select.py")
                    and frame.f_code.co_name == "solve"
                ):
                    values = frame.f_locals
                    save(
                        f"{key}-live.json",
                        {
                            "generated_records": values.get("generated"),
                            "frontier": values.get("frontier"),
                            "pens": len(bi),
                            "elapsed_seconds": time.perf_counter() - start,
                        },
                    )
                    break
                frame = frame.f_back
            del frame

    start = time.perf_counter()
    threading.Thread(target=monitor, daemon=True).start()
    try:
        xd = XianduanSeries.derive_from(bi, {"xd_mode": xm})
    except (RuntimeError, MemoryError, RecursionError) as exc:
        metrics.update(
            status="incomplete",
            error=str(exc),
            seconds=time.perf_counter() - start,
            peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        )
        save(f"{key}-retry-metrics.json", metrics)
        print(metrics, flush=True)
        return
    finally:
        done.set()
    metrics.update(
        status="complete",
        xd=len(xd),
        seconds=time.perf_counter() - start,
        peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        tail=plain(xd.tail),
    )
    save(
        f"{key}.json.gz",
        {
            "config": dict(xd.config),
            "records": normalize(xd, "xd"),
            "trace": plain(xd.trace),
            "tail": plain(xd.tail),
        },
    )
    save(f"{key}-retry-metrics.json", metrics)
    print("xd", key, metrics, flush=True)
    dest = ROOT / key
    dest.mkdir(exist_ok=True)
    table = xd.to_chan_table(ChanTable.from_source_series(raw, raw.context), key)
    table.write_csv(dest / "table.csv", dest / "context.csv")
    loaded = ChanTable.read_csv(dest / "table.csv", dest / "context.csv")
    restored = XianduanSeries.from_chan_table(loaded, key)
    assert restored.items == xd.items and restored.tail == xd.tail
    assert plain(restored.trace) == plain(xd.trace)
    assert tuple(loaded.source_series) == tuple(raw)
    metrics["native_roundtrip"] = "PASS"
    for path in (dest / "table.csv", dest / "context.csv"):
        with (
            path.open("rb") as source,
            gzip.open(path.with_suffix(path.suffix + ".gz"), "wb") as target,
        ):
            shutil.copyfileobj(source, target)
        path.unlink()
    save(f"{key}-retry-metrics.json", metrics)
    print("roundtrip", key, "PASS", flush=True)


if __name__ == "__main__":
    main()
