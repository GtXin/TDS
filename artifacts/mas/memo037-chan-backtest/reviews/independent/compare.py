import json
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).parent; R = H.parent.parent / "results"; M = json.loads((H / "mine.json").read_text())["runs"]
for k, v in M.items():
    k2 = k[:-1]; s = pd.read_csv(R / f"signals_{k2}.csv"); t = pd.read_csv(R / f"trades_{k2}.csv"); p = pd.read_csv(R / f"path_{k2}.csv")
    a = {(x["kind"], x["side"], x["anchor"]): (x["t"], x["price"], x["level"]) for x in v["signals"]}
    b = {(x.kind, x.side, x.point): (x.known, x.price, x.invalid) for x in s.itertuples()}
    d = [(q, a.get(q), b.get(q)) for q in sorted(set(a) | set(b)) if q not in a or q not in b or not np.allclose(a[q], b[q], rtol=1e-12)]
    print(k, "signals mine/theirs", len(a), len(b), "differences", d)
    ta = {(x["entry"], x["side"]): (x["exit"], x["kind"], x["why"], x["gross_bars"] - x["cost"]) for x in v["trades"]}
    tb = {(x.entry, x.side): (x.exit, x.kind, x.why, x.net) for x in t.itertuples()}
    for q in sorted(set(ta) | set(tb)):
        x, y = ta.get(q), tb.get(q)
        if x is None or y is None or x[0] != y[0] or x[1] != y[1] or abs(x[3]-y[3]) > 1e-12: print("  trade", q, x, y)
    print("  trades", len(ta), len(tb), "| mine simple gross/net", round(v["summary"]["gross"], 6), round(v["summary"]["net"], 6),
          "| mine bar-sum gross/net", round(v["summary"]["gross_bars"], 6), round(sum(x[3] for x in ta.values()), 6), "| theirs", round(p.gross.sum(), 6), round(p.net.sum(), 6))
