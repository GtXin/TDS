"""Independent input, mapping, upstream and selected-pair checks for memo034."""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path, PureWindowsPath
from typing import Any

from compare import INPUT, ROOT, independent_geometry, read, signature


def upstream_reference(
    raw: list[dict[str, str]], merged: list[dict[str, Any]], fx: list[dict[str, Any]]
) -> dict[str, int]:
    """Scan ranges and all strict three-bar turns without detector helpers."""
    expected: list[dict[str, Any]] = []
    for i, row in enumerate(raw):
        low, high = float(row["low"]), float(row["high"])
        if expected:
            tail = expected[-1]
            included = (low <= tail["low"] and high >= tail["high"]) or (
                low >= tail["low"] and high <= tail["high"]
            )
            if included:
                direction = tail["direction"] or "up"
                choose = max if direction == "up" else min
                tail.update(
                    low=choose(low, tail["low"]),
                    high=choose(high, tail["high"]),
                    raw_stop=i + 1,
                    direction=direction,
                )
                continue
            direction = "up" if low > tail["low"] and high > tail["high"] else "down"
        else:
            direction = None
        expected.append(
            {
                "low": low,
                "high": high,
                "direction": direction,
                "raw_start": i,
                "raw_stop": i + 1,
            }
        )
    assert expected == [{k: r[k] for k in expected[0]} for r in merged]
    expected_fx = []
    for i in range(1, len(merged) - 1):
        a, b, c = merged[i - 1 : i + 2]
        kind = None
        if all(b[k] > a[k] and b[k] > c[k] for k in ("low", "high")):
            kind = "top"
        elif all(b[k] < a[k] and b[k] < c[k] for k in ("low", "high")):
            kind = "bottom"
        if kind:
            field = "high" if kind == "top" else "low"
            price = b[field]
            anchor = next(
                j
                for j in range(b["raw_start"], b["raw_stop"])
                if float(raw[j][field]) == price
            )
            expected_fx.append((i - 1, i + 2, kind, price, anchor))
    assert expected_fx == [
        (r["source_start"], r["source_stop"], r["kind"], r["price"], r["anchor"])
        for r in fx
    ]
    return {
        "merged_records": len(expected),
        "complete_fractal_windows": len(merged) - 2,
        "fractal_records": len(expected_fx),
    }


def mapping_checks(rows: list[dict[str, str]]) -> dict[str, Any]:
    """Check selected foreign ID memberships and markers against their sidecars."""
    data = json.loads((INPUT / "features.json").read_text())
    with (INPUT / "context.csv").open() as stream:
        context = dict(list(csv.reader(stream))[1:])
    selected = json.loads(context["selected_series"])
    output: dict[str, Any] = {}
    for series in data["series"]:
        kind = series["kind"]
        if selected.get(kind) != series["key"]:
            continue
        expected: dict[str, list[list[int]]] = {
            k: [[] for _ in rows]
            for k in (f"{kind}_ids", f"{kind}_start_ids", f"{kind}_end_ids")
        }
        if kind == "fx":
            expected["fx_anchor_ids"] = [[] for _ in rows]
        for record in series["records"]:
            a, b, identity = record["raw_start"], record["raw_stop"], record["id"]
            for i in range(a, b):
                expected[f"{kind}_ids"][i].append(identity)
            expected[f"{kind}_start_ids"][a].append(identity)
            expected[f"{kind}_end_ids"][b - 1].append(identity)
            if kind == "fx":
                expected["fx_anchor_ids"][record["anchor_raw_index"]].append(identity)
        mismatches = []
        for column, values in expected.items():
            for i, ids in enumerate(values):
                actual = json.loads(rows[i][column]) if rows[i][column] != "NA" else []
                if actual != ids:
                    mismatches.append(
                        {
                            "column": column,
                            "raw_index": i,
                            "expected": ids,
                            "actual": actual,
                        }
                    )
        output[kind] = {
            "cells_checked": len(rows) * len(expected),
            "mismatches": mismatches,
        }
        scalar_keys = {
            "mk": {"mk_direction": "direction"},
            "fx": {"fx_kind": "kind"},
            "bi": {"bi_direction": "direction"},
            "xd": {"xd_direction": "direction"},
            "zs": {"zs_lower": "lower", "zs_upper": "upper"},
            "zou": {"zou_kind": "kind"},
        }[kind]
        scalar_errors = []
        for column, value_key in scalar_keys.items():
            scalar_values: list[Any] = ["NA"] * len(rows)
            for record in series["records"]:
                index = (
                    record["anchor_raw_index"] if kind == "fx" else record["raw_start"]
                )
                scalar_values[index] = record["values"][value_key]
            for i, expected_value in enumerate(scalar_values):
                actual_value: Any = rows[i][column]
                if expected_value != "NA" and column in ("zs_lower", "zs_upper"):
                    actual_value = float(actual_value)
                if str(actual_value) != str(expected_value):
                    scalar_errors.append(
                        {
                            "column": column,
                            "raw_index": i,
                            "actual": actual_value,
                            "expected": expected_value,
                        }
                    )
        output[kind]["scalar_cells_checked"] = len(rows) * len(scalar_keys)
        output[kind]["scalar_mismatches"] = scalar_errors
    return output


def main() -> None:
    """Check complete raw data, independent upstream rules and available modes."""
    with (INPUT / "ChanTable.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    native = json.loads((INPUT / "cc_native_snapshot.json").read_text())
    assert len(rows) == len(native["raw_rows"])
    for index, (a, b) in enumerate(zip(rows, native["raw_rows"], strict=True)):
        assert a["raw_index"] == str(index) and a["source"] == native["source_label"]
        assert a["timestamp"] == b["datetime_utc"]
        for key in ("symbol", "period", "open", "high", "low", "close", "volume"):
            assert a[key] == b[key]
    unavailable = ("bc_ids", "bc_kind", "bsp_ids", "bsp_side", "bsp_category")
    assert all(row[key] == "NA" for row in rows for key in unavailable)
    upstream = read("upstream.json.gz")
    results: dict[str, Any] = {
        "raw_native_archive_equality": len(rows),
        "unavailable_group_cells_checked": len(rows) * len(unavailable),
        "upstream_reference": upstream_reference(rows, upstream["mk"], upstream["fx"]),
        "foreign_mappings": mapping_checks(rows),
        "modes": {},
    }
    mappings = results["foreign_mappings"]
    assert all(
        not row["mismatches"] and not row["scalar_mismatches"]
        for row in mappings.values()
    )
    results["all_41_columns_checked_cells"] = len(rows) * 41
    results["feature_cells_checked_including_unavailable"] = sum(
        row["cells_checked"] + row["scalar_cells_checked"] for row in mappings.values()
    ) + len(rows) * len(unavailable)
    kwx_fx = read("kwx-normalized.json.gz")["fx"]
    assert [signature(r, "fx") for r in kwx_fx] == [
        signature(r, "fx") for r in upstream["fx"]
    ]
    results["ordered_foreign_fractal_position_alignment"] = True
    receipt = json.loads((INPUT / "verification.json").read_text())
    receipt_checks = {}
    for name, digest in receipt["sha256"].items():
        path = INPUT / PureWindowsPath(name).name
        if path.exists():
            assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
            receipt_checks[path.name] = "PASS"
    results["published_receipt_hashes"] = receipt_checks
    for bm in ("weak", "strong"):
        bi = read(f"bi-{bm}.json.gz")
        results["modes"][f"bi-{bm}"] = independent_geometry(
            upstream, bi, {"records": [], "tail": [], "trace": []}, bm, "weak"
        )
        for xm in ("weak", "strong"):
            key = f"bi-{bm}_xd-{xm}"
            if (ROOT / f"{key}.json.gz").exists():
                results["modes"][key] = independent_geometry(
                    upstream, bi, read(f"{key}.json.gz"), bm, xm
                )
    # Evaluate KWX's selected Bi against our stricter six-element pair contract.
    data = json.loads((INPUT / "features.json").read_text())
    external = next(s for s in data["series"] if s["key"] == "cc.bi")
    fx, merged = upstream["fx"], upstream["mk"]
    violations: dict[str, Any] = {}
    for mode in ("weak", "strong"):
        findings = []
        counts: Counter[str] = Counter()
        for point in external["records"]:
            a, b = point["source_start"], point["source_stop"] - 1
            left, right = fx[a], fx[b]
            i, j = left["source_start"] + 1, right["source_start"] + 1
            top = merged[i] if left["kind"] == "top" else merged[j]
            bottom = merged[j] if left["kind"] == "top" else merged[i]
            reasons = []
            if left["kind"] == right["kind"]:
                reasons.append("same_fractal_kind")
            native_point = point["details"]["cc_native"]
            if (native_point["start_price"], native_point["end_price"]) != (
                left["price"],
                right["price"],
            ):
                reasons.append("endpoint_price")
            if j - i < (3 if mode == "weak" else 4):
                reasons.append("center_distance")
            if not (top["high"] > bottom["high"] and bottom["low"] < top["low"]):
                reasons.append("endpoint_interval_order")
            if (
                max(r["high"] for r in merged[i : j + 1]) > top["high"]
                or min(r["low"] for r in merged[i : j + 1]) < bottom["low"]
            ):
                reasons.append("whole_interval_extreme")
            if reasons:
                counts.update(reasons)
                findings.append(
                    {"kwx_id": point["id"], "fx_positions": [a, b], "reasons": reasons}
                )
        violations[mode] = {
            "failed_pairs": len(findings),
            "reason_counts": dict(counts),
            "findings": findings,
        }
    with gzip.open(ROOT / "kwx-bi-native-rule-check.json.gz", "wt") as stream:
        json.dump(violations, stream, indent=2)
    results["kwx_bi_native_rule_comparison"] = {
        mode: {k: v for k, v in row.items() if k != "findings"}
        for mode, row in violations.items()
    }
    sources = json.loads((ROOT / "source-hashes.json").read_text())
    assert all(
        hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest
        for path, digest in sources.items()
    )
    results["protected_inputs_specs_unchanged"] = True
    (ROOT / "validation.json").write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
