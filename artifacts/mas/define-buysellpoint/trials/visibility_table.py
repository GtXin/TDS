"""Explicit evidence for the visibility figures used in WX050. Indices begin at zero, n at one."""

import csv
import json
from statistics import median

from rerun import D, Replay, tag

p = D / "trials"
r = Replay()
run = json.loads((p / "visibility.json").read_text())["settings"]
rows = []
full = []
changed = []
extra = {}
for mode, s in run.items():
    stats = s["stats"]
    assert not any(t["before"][:-1] != t["after"][:-1] for t in s["owner_changes"])
    for n, vis, own, ev in s["first"]:
        side, t, price = vis
        start, e, q, d, g, raw_s, raw_e, raw_q, stop = own
        x = r.at(mode, n)[q]
        assert t == x[6 if side == "B" else 7][0] and stop == x[5]
        assert price == x[2 if side == "B" else 3]
        rows.append(
            [
                mode,
                n,
                tag(n - 1),
                side,
                t,
                tag(t),
                price,
                start,
                e,
                q,
                d,
                g,
                raw_s,
                raw_e,
                raw_q,
                stop,
                x[1],
                ev,
                tag(ev),
                int(stop != t),
            ]
        )
    for v in s["final"]:
        side, t, price = v["visible"]
        full.append(
            [
                mode,
                side,
                t,
                price,
                v["visible_n"][0],
                v["ownership_n"][0],
                v["evidence"],
                v["gap_from_price"],
                v["gap_from_final_evidence"],
                v["owner_gap_from_final_evidence"],
            ]
        )
    for v in s["owner_changes"]:
        changed.append(
            [mode, v["at_n"], *v["visible"], v["before"][-1], v["after"][-1]]
        )


def write(stem, keys, items):
    with (p / (stem + ".csv")).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(keys.split())
        w.writerows(items)


write(
    "appeared",
    "mode n bar_utc side raw_point point_utc price s e q D G raw_s raw_e raw_q raw_q_stop q_end evidence evidence_utc interior",
    rows,
)
write(
    "final-visibility",
    "mode side raw_point price first_n first_exact_n final_evidence delay_to_first first_minus_final_evidence first_exact_minus_final_evidence",
    full,
)
write("changed-end", "mode n side raw_point price old_end new_end", changed)
out = {
    "initial_or_reappearance": len(rows),
    "same_label_changed_q_end": len(changed),
    "first_interior": sum(x[-1] for x in rows),
    "in_last": len(full),
    "first_before_final_evidence": sum(v[-2] < 0 for v in full),
    "first_full_shape_before_final_evidence": sum(v[-1] < 0 for v in full),
}
for col, label in [(-3, "delay"), (-2, "offset"), (-1, "exact_offset")]:
    values = [a[col] for a in full]
    out[label] = [min(values), median(values), max(values)]
assert (len(rows), len(full), len(changed)) == (48, 41, 16)
assert sum(t[-1] for t in rows) == 3
assert sum(t[-2] < 0 for t in full) == 25
assert [t[6] for t in rows if t[0] == "weak/weak" and t[9] == 66] == [2958, 2933, 2958]
assert [t[1] for t in rows if t[0] == "weak/weak" and t[9] == 66] == [8110, 8199, 8250]
print(out)
(p / "visibility-summary.json").write_text(json.dumps(out, indent=1) + "\n")
