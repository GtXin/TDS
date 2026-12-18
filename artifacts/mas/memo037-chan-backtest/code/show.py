"""Print results.json as plain tables."""
import json
from pathlib import Path

rows = json.loads((Path(__file__).resolve().parents[1] / "results/results.json").read_text())
pc = lambda x: "   –  " if x is None else f"{100 * x:+7.2f}"
for r in rows:
    a, h = r["all"], r["hindsight"]
    print(f"\n{r['label']:14} {r['data']} {r['level']:8} bars {r['bars']} strokes {r['strokes']} pieces {r['pieces']} centers {r['centers']} rewrites {r['rewrites']} hold {pc(r['hold'])}")
    print("   signals", r["count"], "final", r["final_count"])
    print(f"   kept {r['kept']} final seen live {r['final_seen_live']} delay {r['delay']} missed {pc(r['missed'])}")
    for name in ("gross", "base", "double"):
        print(f"   {name:6} total {pc(a[name]['total'])} dd {pc(a[name]['drawdown'])} win {a[name]['win']} mean {pc(a[name]['mean'])} se {pc(a[name]['se'])} | hindsight {pc(h[name]['total'])}")
    print(f"   trades {a['trades']} in market {a['in_market']:.2f} p {a['p_shift']:.3f} null sd {pc(a['null_sd'])} reasons {a['reasons']} | hindsight trades {h['trades']} p {h['p_shift']:.3f}")
    print("   base total if limit prices could be traded", pc(r["no_limits"]))
    print("   forward all", {k: (v["n"], pc(v["mean"]), round(v["p"], 3)) for k, v in a["forward"].items()})
    if r["label"] == "primary":
        for k in "123":
            q = r["kind" + k]
            print(f"   kind {k}: trades {q['trades']} gross {pc(q['gross']['total'])} base {pc(q['base']['total'])} p {q['p_shift']:.3f} race {q['race']}")
            print("          forward", {k2: (v["n"], pc(v["mean"]), round(v["p"], 3)) for k2, v in q["forward"].items()})
