"""Consolidate completed full runs and verify their native compressed exports."""

from __future__ import annotations

import csv
import gzip
import json
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

from compare import ROOT, read
from run import normalize

from chanlab.algo.chan_table import ChanTable
from chanlab.algo.kline import KlineTSeries
from chanlab.algo.xianduan import XianduanSeries
from chanlab.data.fenxing_table import plain


def native_export(key: str) -> dict[str, Any]:
    """Namespace source metadata and independently reload the final native table."""
    csv.field_size_limit(sys.maxsize)
    dest = ROOT / key
    with (ROOT / "adapted/context.csv").open(newline="") as stream:
        native_context = dict(list(csv.reader(stream))[1:])
    with tempfile.TemporaryDirectory(prefix="tds034-export-") as temp:
        folder = Path(temp)
        for name in ("table.csv", "context.csv"):
            with (
                gzip.open(dest / (name + ".gz"), "rb") as source,
                (folder / name).open("wb") as target,
            ):
                shutil.copyfileobj(source, target)
        with (folder / "context.csv").open(newline="") as stream:
            original_context = dict(list(csv.reader(stream))[1:])
        # Add adapter provenance to early runs whose raw domain had empty context.
        context = original_context | native_context
        with (folder / "context.csv").open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(("key", "value"))
            writer.writerows(context.items())
        table = ChanTable.read_csv(folder / "table.csv", folder / "context.csv")
        xd = XianduanSeries.from_chan_table(table, key)
        records = read(f"{key}.json.gz")
        assert (
            json.loads(json.dumps(normalize(xd, "xd"), default=str))
            == records["records"]
        )
        assert plain(xd.trace) == records["trace"] and plain(xd.tail) == records["tail"]
        raw = KlineTSeries.read_csv(
            ROOT / "adapted/table.csv", ROOT / "adapted/context.csv"
        )
        assert tuple(table.source_series) == tuple(raw)
        assert all(table.context[k] == v for k, v in native_context.items())
        for name in ("table.csv", "context.csv"):
            output = dest / (name + ".gz")
            temporary = output.with_suffix(output.suffix + ".tmp")
            with (
                (folder / name).open("rb") as source,
                gzip.open(temporary, "wb") as target,
            ):
                shutil.copyfileobj(source, target)
            with gzip.open(temporary, "rb") as stream:
                assert stream.read() == (folder / name).read_bytes()
            temporary.replace(output)
    return {
        "status": "PASS",
        "raw": len(raw),
        "xd": len(xd),
        "source_context_namespaced": True,
        "source_raw_and_xd_trace_tail_equal": True,
    }


def main() -> None:
    """Prefer higher-budget successful retries, retaining initial failures."""
    original = json.loads((ROOT / "summary.json").read_text())
    result: dict[str, Any] = {
        "raw": original["raw"],
        "mk": original["mk"],
        "fx": original["fx"],
        "modes": {},
    }
    for bm in ("strong", "weak"):
        for xm in ("strong", "weak"):
            key = f"bi-{bm}_xd-{xm}"
            metrics_path = ROOT / f"{key}-retry-metrics.json"
            initial = original["modes"].get(key, {})
            retry = (
                json.loads(metrics_path.read_text()) if metrics_path.exists() else {}
            )
            selected = retry if retry.get("native_roundtrip") else initial
            ready = bool(selected.get("native_roundtrip"))
            row = {
                "initial_attempt": initial,
                "retry": retry,
                "status": "complete" if ready else "pending",
                "bi": len(read(f"bi-{bm}.json.gz")["records"]),
            }
            if ready:
                row.update(
                    xd=len(read(f"{key}.json.gz")["records"]),
                    export=native_export(key),
                    seconds=selected.get("seconds"),
                    state_budget=selected.get(
                        "state_budget", original.get("state_budget")
                    ),
                )
            result["modes"][key] = row
    result["all_four_complete"] = all(
        row["status"] == "complete" for row in result["modes"].values()
    )
    (ROOT / "final-summary.json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
