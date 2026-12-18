"""Run every case of plan.md and save results/results.json, signals.csv, trades.csv."""
from __future__ import annotations

import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

import engine as E
import trade as T

OUT = Path(__file__).resolve().parents[1] / "results"
DAY = {"m15": 23, "jm5": 69, "jm1": 345}  # bars of a normal trading day
PRIMARY = [("m15", "stroke"), ("m15", "segment"), ("jm5", "stroke"), ("jm5", "segment"), ("jm1", "stroke")]


def cases() -> list[dict]:
    base = dict(stroke_mode="strong", seg_mode="strong", early=False, adjust=True)
    out = [dict(base, data=d, level=v, label="primary") for d, v in PRIMARY]
    for d, v in PRIMARY:
        out.append(dict(base, data=d, level=v, label="unadjusted", adjust=False))
        out.append(dict(base, data=d, level=v, label="weak strokes", stroke_mode="weak"))
        if v == "segment":
            out.append(dict(base, data=d, level=v, label="weak segments", seg_mode="weak"))
        else:
            out.append(dict(base, data=d, level=v, label="open stroke", early=True))
    return out


def summary(d: pd.DataFrame, signals: list, tick: float, kinds=(1, 2, 3)) -> dict:
    pos, trades = T.positions(d, signals, kinds)
    out = {"trades": len(trades), "in_market": float(np.mean(pos != 0)), "long_share": float(np.mean(pos > 0)), "reasons": {}}
    for x in trades:
        out["reasons"][x["why"]] = out["reasons"].get(x["why"], 0) + 1
    for name, ticks, fee in (("gross", 0, 0), ("base", 1, 1), ("double", 2, 1)):
        rate = T.cost_rate(d, tick, ticks, fee)
        net, each = T.pnl(d, pos, rate), T.trade_returns(d, trades, rate)
        assert abs(net.sum() - each.sum()) < 1e-9
        out[name] = {"total": float(net.sum()), "drawdown": T.drawdown(net), "win": float(np.mean(each > 0)) if len(each) else None,
                     "mean": float(each.mean()) if len(each) else None,
                     "se": float(each.std(ddof=1) / np.sqrt(len(each))) if len(each) > 1 else None}
    out["p_shift"], null = T.shift_test(d, pos)
    out["null_sd"], out["null_mean"] = float(null.std()), float(null.mean())
    return out, pos, trades


def one(case: dict) -> dict:
    d = E.load(case["data"], case["adjust"])
    r = E.run(d, case["level"], case["stroke_mode"], case["seg_mode"], case["early"])
    tick, day = E.TICK[case["data"].rstrip("0123456789")], DAY[case["data"]]
    fired, final = r["fired"], r["final"]
    out = dict(case, bars=len(d), strokes=r["strokes"], pieces=len(r["pieces"]), centers=len(r["centers"]), rewrites=r["rewrites"],
               hold=float(d.open.iloc[-1] / d.open.iloc[0] - 1), hold_sum=float(T.bar_returns(d).sum()))
    out["count"] = {f"{k}{'B' if s > 0 else 'S'}": sum(x.kind == k and x.side == s for x in fired) for k in (1, 2, 3) for s in (1, -1)}
    out["final_count"] = {f"{k}{'B' if s > 0 else 'S'}": sum(x.kind == k and x.side == s for x in final) for k in (1, 2, 3) for s in (1, -1)}
    out["all"], pos, trades = summary(d, fired, tick)
    out["no_limits"] = summary(d.assign(locked=0), fired, tick)[0]["base"]["total"]
    out["hindsight"], hpos, _ = summary(d, final, tick)
    ids = {(x.kind, x.side, x.point) for x in final}
    out["kept"] = float(np.mean([(x.kind, x.side, x.point) in ids for x in fired])) if fired else None
    out["final_seen_live"] = float(np.mean([(x.kind, x.side, x.point) in {(y.kind, y.side, y.point) for y in fired} for x in final])) if final else None
    out["delay"] = float(np.median([x.known - x.point for x in fired])) if fired else None
    c = d.close.to_numpy(float)
    out["missed"] = float(np.median([x.side * (c[x.known] / x.price - 1) for x in fired])) if fired else None
    for k in (1, 2, 3):
        sub = [x for x in fired if x.kind == k]
        out[f"kind{k}"], _, _ = summary(d, fired, tick, (k,))
        out[f"kind{k}"]["forward"] = {}
        for name, h in (("third", round(day / 3)), ("one", day), ("two", 2 * day), ("five", 5 * day)):
            f, p = T.forward(d, sub, h)
            out[f"kind{k}"]["forward"][name] = {"bars": h, "n": len(f), "mean": float(f.mean()) if len(f) else None, "p": p}
        races = [T.race(d, x, tick) for x in sub]
        done = [(a == "target", b) for a, b in races if a in ("target", "failed", "same bar")]
        out[f"kind{k}"]["race"] = {"n": len(done), "hit": sum(a for a, _ in done), "expected": float(sum(b for _, b in done)),
                                   "sd": float(np.sqrt(sum(b * (1 - b) for _, b in done))),
                                   "already_won": sum(a == "already won" for a, _ in races), "already_lost": sum(a == "already lost" for a, _ in races), "open": sum(a == "open" for a, _ in races),
                                   "same_bar": sum(a == "same bar" for a, _ in races)}
    out["all"]["forward"] = {}
    for name, h in (("third", round(day / 3)), ("one", day), ("two", 2 * day), ("five", 5 * day)):
        f, p = T.forward(d, fired, h)
        out["all"]["forward"][name] = {"bars": h, "n": len(f), "mean": float(f.mean()) if len(f) else None, "p": p}
    if case["label"] == "primary":
        rate = T.cost_rate(d, tick, 1, 1)
        key = f"{case['data']}_{case['level']}"
        pd.DataFrame({"time": d.cst, "open": d.open, "high": d.high, "low": d.low, "close": d.close, "pos": pos, "net": T.pnl(d, pos, rate),
                      "gross": T.pnl(d, pos, 0 * rate), "ret": T.bar_returns(d), "hind": T.pnl(d, hpos, rate)}).to_csv(OUT / f"path_{key}.csv", index=False)
        each = T.trade_returns(d, trades, rate)
        pd.DataFrame([dict(x, net=e, entry_time=d.cst.iloc[x["entry"]], exit_time=d.cst.iloc[x["exit"]]) for x, e in zip(trades, each)]).to_csv(OUT / f"trades_{key}.csv", index=False)
        pd.DataFrame([dict(vars(x) if hasattr(x, "__dict__") else {k: getattr(x, k) for k in x.__dataclass_fields__}, known_time=d.cst.iloc[x.known],
                           in_final=(x.kind, x.side, x.point) in ids) for x in fired]).to_csv(OUT / f"signals_{key}.csv", index=False)
        pd.DataFrame([{"x0": q.start_x, "x1": q.end_x, "p0": q.start_price, "p1": q.end_price} for q in r["pieces"]]).to_csv(OUT / f"pieces_{key}.csv", index=False)
        pd.DataFrame([{"x0": r["pieces"][z.start].start_x, "x1": r["pieces"][z.observed_stop - 1].end_x, "low": z.low, "high": z.high, "closed": z.closed} for z in r["centers"]]).to_csv(OUT / f"centers_{key}.csv", index=False)
    return out


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    with ProcessPoolExecutor(12) as pool:
        rows = list(pool.map(one, cases()))
    (OUT / "results.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    print("cases", len(rows))
