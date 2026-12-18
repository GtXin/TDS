import json
from pathlib import Path
H = Path(__file__).parent
choices = [
 "Newest fractal becomes known at the close of the raw bar that opens its right-hand merged bar; signal there, fill at next open.",
 "Newest completed stroke = second-last stroke of the DP route; the last one is incomplete.",
 "Signal identity = (kind, side, raw anchor of the end point); only the first sighting counts, a reappearance does not.",
 "DD/GG use all pieces from center start to the piece before the leaving piece (the plan), not Z segments only (memo036).",
 "b starts with the leaving piece of center A and stops before the first piece of B; empty b = no signal.",
 "New extreme: end price strictly beyond every piece since the start of A.",
 "Second kind: the CURRENT route with its last two completed pieces removed must give a first kind; the first kind need not have been emitted earlier.",
 "MACD: adjust=False averages started at the first close of the file; adjusted closes; (start anchor, end anchor]; area c strictly below area b.",
 "Two kinds at the same bar: level from the lowest kind number (variant: highest).",
 "Level check on closes from the entry bar on; a signal already past its level at the signal bar is still entered (variant skip_dead).",
 "After a level exit, a same-side signal at that same bar is ignored (variant reenter).",
 "Gross = simple return exit/entry-1 with notional fixed at entry; alternatives: log, sum of bar returns (constant notional re-set every bar).",
 "Cost uses the unadjusted open at the fill: tick/price + 1bp. Roll cost two sides at the flagged open if entry bar < flagged bar < exit bar.",
 "Entry at the last open is not made; open position closed at the last open.",
 "Segments: recognize is fed the whole stroke route including its last, incomplete stroke (as production does).",
 "Segments: low/high are the extremes of member strokes; end price decides new extreme, second-kind test and level.",
 "Contract scaling on jm1 before joining to 5 min."]
runs = {}
for f in sorted(H.glob("mine_*.json")): runs[f.stem[5:]] = json.loads(f.read_text())
(H / "mine.json").write_text(json.dumps(dict(choices=choices, runs=runs), indent=1))
for k, v in runs.items(): print(k, v["kinds"], v["summary"], {a: round(b["net"], 5) for a, b in v["variants"].items()})
