"""Run memo023 version-zero trend types on the four memo031 real contexts."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Any

from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo._zhongshu_scan import Segment, scan_zhongshus
from chanlab.algo._zoushi_scan import DEFAULT_MEMBERS, Members, scan_zoushi
from chanlab.algo.chan_table import ChanTable
from chanlab.algo.xianduan import XianduanSeries
from experiments.zoushi023.reference import reference_zoushi

OUT = Path("artifacts/mas/memo023-zs")
INPUT = Path("artifacts/mas/xianduan-family/run031/full")
MODES = (
    "bi-strong_xd-strong",
    "bi-strong_xd-weak",
    "bi-weak_xd-strong",
    "bi-weak_xd-weak",
)


def json_default(value: object) -> str:
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, Members):
        return value.value
    raise TypeError(f"unsupported JSON value {type(value)}")


def save(path: Path, value: object) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2, default=json_default)
    )


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def summarize(result: Any) -> dict[str, Any]:
    kinds = [r.kind for r in result.relations]
    return {
        "centers": len(result.outers),
        "relations": {k: kinds.count(k) for k in ("up", "down", "overlap")},
        "zoushi": {
            k: sum(z.kind == k for z in result.zoushi)
            for k in ("panzheng", "up", "down")
        },
        "trend_centers_max": max(
            (len(z.centers) for z in result.zoushi if z.kind != "panzheng"),
            default=0,
        ),
    }


def stability(segments: tuple[Segment, ...]) -> dict[str, int]:
    """Do completed trend types of a prefix survive unchanged in the full run?"""
    full = scan_zoushi(segments, scan_zhongshus(segments).centers)
    final = {(z.kind, z.centers, z.first_segment, z.stop_segment) for z in full.zoushi}
    checked = revised = 0
    for count in range(len(segments) + 1):
        part = segments[:count]
        res = scan_zoushi(part, scan_zhongshus(part).centers)
        assert res.zoushi == reference_zoushi(part), count
        for z in res.zoushi:
            if z.completed:
                checked += 1
                revised += (
                    z.kind,
                    z.centers,
                    z.first_segment,
                    z.stop_segment,
                ) not in final
    return {
        "prefixes": len(segments) + 1,
        "completed_checked": checked,
        "completed_revised": revised,
    }


def run() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    saved: dict[str, Any] = {}
    summary: dict[str, Any] = {
        "profile": "ZS023-version-zero",
        "default_members": DEFAULT_MEMBERS.value,
        "modes": {},
    }
    for mode in MODES:
        folder = INPUT / mode
        table = ChanTable.read_csv(folder / "table.csv", folder / "context.csv")
        series = table.feature_series[mode]
        assert isinstance(series, XianduanSeries)
        segments = project_xianduans(series, digest(folder / "context.csv"))
        centers = scan_zhongshus(segments).centers
        by_policy = {m.value: scan_zoushi(segments, centers, m) for m in Members}
        default = by_policy[DEFAULT_MEMBERS.value]
        covered = [
            i for z in default.zoushi for i in range(z.first_segment, z.stop_segment)
        ]
        start = default.lead_in[1] if default.lead_in else 0
        assert covered == list(range(start, len(segments))), mode
        saved[mode] = {
            "centers": [
                {"start": c.start, "terminal": c.terminal, "D": c.low, "G": c.high}
                for c in centers
            ],
            "policies": {k: asdict(v) for k, v in by_policy.items()},
        }
        summary["modes"][mode] = {
            "segments": len(segments),
            "closed_centers": sum(c.closed for c in centers),
            "open_centers": sum(not c.closed for c in centers),
            "policies": {k: summarize(v) for k, v in by_policy.items()},
            "coverage": {"first": start, "stop": len(segments)},
            "stability_default": stability(segments),
            "context_sha256": digest(folder / "context.csv"),
        }
        print(mode, json.dumps(summary["modes"][mode]), flush=True)
    save(OUT / "results.json", saved)
    save(OUT / "validation.json", summary)


if __name__ == "__main__":
    run()
