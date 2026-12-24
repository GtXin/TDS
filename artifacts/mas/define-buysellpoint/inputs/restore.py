"""Rerun the upstream extraction supplied with WX043 to a new target, audit anchors and WX022 evidence."""

import json
import sys
from dataclasses import asdict
from datetime import datetime
from hashlib import sha256
from pathlib import Path

from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
from chanlab.algo._zoushi_scan import scan_zoushi

HERE = Path(__file__).resolve().parent
PREV = HERE.parents[1] / "define-zhongshu-043" / "inputs"
sys.path.insert(0, str(PREV))
import extract


def restore(d):
    return tuple(
        Segment(
            **{
                k: datetime.fromisoformat(v)
                if k in {"start_time", "end_time", "confirmed_at"}
                else v
                for k, v in row.items()
            }
        )
        for row in d["segments"]
    )


def encode(x):
    return json.loads(json.dumps(x, default=datetime.isoformat))


def main():
    assert __debug__
    assert (
        extract.sha(PREV / "extract.py")
        == "90f08be9467843ed8cb5ad761324f1114b404b426a8bf1e97aaeedbe372e2b61"
    )
    extract.OUT = HERE / "real.json"
    extract.main()
    assert extract.OUT.read_bytes() == (PREV / "real.json").read_bytes()
    old = json.loads((extract.M22 / "results.json").read_bytes())
    raw = json.loads((extract.M22 / "chart-source.json").read_bytes())["raw"]
    index = {bar["utc"]: bar["x"] for bar in raw}
    real = {}
    evidence = {}
    for key, d in old.items():
        bm, xm = key.split("_")
        mode = f"{bm[3:]}/{xm[3:]}"
        x = restore(d)
        z = scan_zhongshus(x)
        assert encode(asdict(z)) == d["result"]
        movement = scan_zoushi(x, z.centers)
        px = []
        for i, seg in enumerate(x):
            parts = d["pens"][seg.source_start : seg.source_stop]
            knots = [parts[0][:2]] + [p[2:] for p in parts]
            assert knots[0] == [seg.start_x, seg.start_price] and knots[-1] == [
                seg.end_x,
                seg.end_price,
            ]
            lo = [k for k, v in knots if v == seg.low]
            hi = [k for k, v in knots if v == seg.high]
            assert lo and hi
            assert all(seg.low == raw[k]["low"] for k in lo) and all(
                seg.high == raw[k]["high"] for k in hi
            )
            px.append(
                {
                    "i": i,
                    "a": int(seg.start_x),
                    "b": int(seg.end_x),
                    "lo": lo,
                    "hi": hi,
                    "confirmed": index[seg.confirmed_at.isoformat()],
                }
            )
        real[mode] = px
        evidence[mode] = {
            "centers": [
                [
                    t.start,
                    t.low,
                    t.high,
                    t.terminal,
                    t.confirmation,
                    index[t.confirmed_at.isoformat()] if t.closed else None,
                ]
                for t in z.centers
            ],
            "movements": [asdict(t) for t in movement.zoushi],
            "outer": [[t.low, t.high] for t in movement.outers],
            "segments": len(x),
            "extra_extreme": sum(
                t.low != min(t.start_price, t.end_price)
                or t.high != max(t.start_price, t.end_price)
                for t in x
            ),
        }
        print(
            mode,
            len(x),
            sum(t.closed for t in z.centers),
            len(z.centers),
            evidence[mode]["extra_extreme"],
        )
    for name, data in [("anchors", real), ("structures", evidence)]:
        (HERE / f"{name}.json").write_text(
            json.dumps(data, ensure_ascii=False, indent=1) + "\n"
        )
    files = [
        extract.ORIGINAL,
        extract.M22 / "baseline-hashes.json",
        extract.M22 / "results.json",
        extract.M22 / "chart-source.json",
    ]
    files += sorted(Path("src/chanlab/algo").glob("*.py"))
    files.extend(
        [
            PREV / "extract.py",
            extract.OUT,
            HERE / "anchors.json",
            HERE / "structures.json",
        ]
    )
    (HERE / "sources.sha256").write_text(
        "".join(
            f"{sha256(f.read_bytes()).hexdigest()}  {f.resolve().relative_to(Path.cwd())}\n"
            for f in files
        )
    )


if __name__ == "__main__":
    main()
