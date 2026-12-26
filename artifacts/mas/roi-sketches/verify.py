"""Audit the comparison math and as-of data independently of the UI.

From the repository root, use
PYTHONPATH=src .venv/bin/python -B artifacts/mas/roi-sketches/verify.py
"""

import itertools
import json
import math
import subprocess
from collections import Counter
from decimal import Decimal
from pathlib import Path

from build import assemble

from data import prices, snapshot

HERE = Path(__file__).resolve().parent
rows = json.loads((HERE / "apple.json").read_text())
assert [r[:6] for r in rows] == prices
assert (HERE / "strategy-playground.html").read_text() == assemble()
assert all(r[6:] == [0, -1] for r in rows[:24])
# Re-derive every usable prefix, also checking the warmup and terminal snapshot.
for n in range(25, len(rows) + 1):
    assert snapshot(n) == rows[n - 1][6:]
    assert rows[n - 1][7] < n - 1

# Read the actual JS engine results using a separate process. Perturb the
# entire unseen suffix of each sample to catch accidental look-ahead.
PROBE = """
const fs=require('node:fs'), assert=require('node:assert/strict');
const lab=Function(fs.readFileSync('returns.js','utf8')+'; return historicalLab')();
const raw=require('./apple.json'), L=lab(raw), paths={}, races=[], puzzle=[];
for (const cost of [0,10,25]) {
  for (let w=0;w<8;w++) {
    const start=L.start(w);
    for (let rule=0;rule<4;rule++) {
      for(let gate=-1;gate<3;gate++) {
        if(rule===3&&gate!==-1) continue;
        const key=[w,rule,gate,cost].join(',');
        const series=L.path(w,rule,gate,cost);
        paths[key]=series;
        if(rule===3||gate<0) continue;
        for(const other of [-1,0,1,2]){
          if(rule===other)continue;
          const z=L.compare(w,rule,gate,cost,other);
          races.push({w,rule,gate,cost,other,delta:z.delta,sections:z.forks.map(k=>[k,L.untilRejoin(z,k)])});
        }
      }
    }
  }
}
for(let rule=0;rule<3;rule++)for(let gate=0;gate<3;gate++) {
  const eligible=L.choices(rule,gate), courses=L.courses(rule,gate), tests=[];
  for(const cost of [0,10,25]) {
    const sample=eligible.map(i=>L.puzzle(i,cost));
    const tally=courses.map(list=>Array.from({length:2**list.length},(_,m)=>
      L.tally(list,list.map((v,j)=>(m>>j)&1?'stock':'cash'),cost)));
    tests.push({cost,sample,tally});
  }
  puzzle.push({rule,gate,eligible,courses,tests});
}
for (let i=25;i<505;i++) {
  const altered=raw.slice(0,i).concat([raw[i].map((x,j)=>j===0||j===1?x:0)]);
  const stop=lab(altered);
  assert.deepEqual(stop.features[i-1],L.features[i-1]);
}
process.stdout.write(JSON.stringify({paths,races,puzzle}));
"""
computed = json.loads(
    subprocess.run(
        ["node", "-e", PROBE],
        cwd=HERE,
        text=True,
        check=True,
        capture_output=True,
    ).stdout
)


def close(a, b):
    assert abs(a - b) < 1e-9, (a, b)


def dec(v):
    return Decimal(str(v))


def logic(index: int) -> tuple:
    """Evaluate the exact decimal thresholds up to the preceding close."""
    last = rows[index - 1]
    avg10 = sum(dec(x[4]) for x in rows[index - 10 : index]) / 10
    avg20 = sum(dec(x[4]) for x in rows[index - 20 : index]) / 20
    prev10 = rows[index - 11 : index - 1]
    c = dec(last[4])
    entry = (
        c > avg10,
        c * 100 <= avg10 * 98,
        all(c > dec(x[2]) for x in prev10),
        True,
    )
    exit_rule = (
        c <= avg10,
        c >= avg10,
        all(c < dec(x[3]) for x in rows[index - 6 : index - 1]),
        False,
    )
    gate = (
        10 * last[5] > sum(x[5] for x in prev10),
        c > avg20,
        last[6] == 1,
    )
    return entry, exit_rule, gate


events = {i: logic(i) for i in range(25, 506)}
records = {}
for key, series in computed["paths"].items():
    w, r, g, fee = map(int, key.split(","))
    assert len(series) == 61
    total = peak = 100.0
    fees = fall = 0.0
    entries = 0
    exposed = False
    f = fee / 10000
    record = []
    for k, p in enumerate(series):
        i = 25 + 60 * w + k
        assert (p["k"], p["i"]) == (k, i)
        enter, leave, passes = events[i]
        wanted = (not leave[r]) if exposed else (enter[r] and (g == -1 or passes[g]))
        after = bool(k < 60 and wanted)
        before = total
        if exposed != after:
            if after:
                entries += 1
                total /= 1 + f
            else:
                total *= 1 - f
            fees += before - total
        peak = max(peak, total)
        fall = min(fall, 100 * (total / peak - 1))
        assert (p["held"], p["buys"]) == (after, entries)
        close(p["fees"], fees)
        close(p["roi"], total - 100)
        close(p["peak"], peak)
        close(p["dd"], 100 * (total / peak - 1))
        close(p["deepest"], fall)
        record.append((before, total, after))
        # Move account value forward by the realized open-to-open return.
        if after:
            total *= rows[i + 1][1] / rows[i][1]
        exposed = after
    assert not exposed
    for tide in (3, 5, 10):
        crest = 100.0
        dips = []
        for k, (_, balance, _) in enumerate(record):
            crest = max(crest, balance)
            if balance <= crest * (1 - tide / 100):
                dips.append(k)
        assert dips == [p["k"] for p in series if p["dd"] <= -tide]
    records[(w, r, g, fee)] = record
assert len(records) == 312

totals = Counter()
for race in computed["races"]:
    w, r, g, f, rival = (race[k] for k in ("w", "rule", "gate", "cost", "other"))
    a = records[(w, r, g, f)]
    b = records[(w, r, -1, f) if rival == -1 else (w, rival, g, f)]
    close(race["delta"], a[-1][1] - b[-1][1])
    if rival == -1 and r == 0 and g == 0 and f == 10:
        totals["higher" if race["delta"] > 0 else "lower"] += 1
    splits = []
    for different, seq in itertools.groupby(
        enumerate(zip(a, b)), lambda q: q[1][0][2] != q[1][1][2]
    ):
        if different:
            indices = [k for k, _ in seq]
            splits.append((indices[0], indices[-1] + 1))
    assert splits == [(k, sec["end"]) for k, sec in race["sections"]]
    for k, sec in race["sections"]:
        end = sec["end"]
        for path, label in ((a, "left"), (b, "right")):
            close(sec[label], 100 * (path[end][1] / path[k][0] - 1))
        totals["spans"] += 1
assert len(computed["races"]) == 648
assert totals["higher"] == totals["lower"] == 4


def isolated(i, cost, j=5):
    rate = cost / 10000
    return rows[i + j][1] / rows[i][1] * (1 - rate * (j == 5)) / (1 + rate)


for q in computed["puzzle"]:
    r, g = q["rule"], q["gate"]
    candidates = [n for n in range(25, 501) if events[n][0][r] and not events[n][2][g]]
    assert candidates and candidates == q["eligible"]
    remaining = candidates[:]
    schedule = []
    while remaining:
        schedule.append(remaining[0])
        remaining = [n for n in remaining if n > schedule[-1] + 5]
    assert [n for batch in q["courses"] for n in batch] == schedule
    totals["courses"] += len(q["courses"])
    for item in q["tests"]:
        cost = item["cost"]
        for i, actual in zip(candidates, item["sample"], strict=True):
            close(actual["roi"], 100 * (isolated(i, cost) - 1))
            assert len(actual["points"]) == 6
            for j, point in enumerate(actual["points"]):
                close(point, 100 * (isolated(i, cost, j) - 1))
            totals["cases"] += 1
        for batch, variants in zip(q["courses"], item["tally"], strict=True):
            assert 1 <= len(batch) <= 5
            assert len(variants) == 2 ** len(batch)
            base = math.prod(isolated(i, cost) for i in batch)
            for mask, score in enumerate(variants):
                player = math.prod(
                    isolated(i, cost) for j, i in enumerate(batch) if mask & (1 << j)
                )
                close(score["player"], 100 * (player - 1))
                close(score["base"], 100 * (base - 1))
                totals["players"] += 1

print("506 source rows, 482 fractal prefixes and 480 prior-close checks matched.")
print("312 account paths, 19,032 open marks and 648 paired races matched.")
print(totals["spans"], "divergence intervals matched, including fees on both sides.")
print(totals["cases"], "five-interval returns matched at three fee settings.")
print(totals["courses"], "short runs and", totals["players"], "player paths checked.")
print(
    "Trend volume differences at 10 bps per side,",
    totals["higher"],
    "higher,",
    totals["lower"],
    "lower.",
)
for w in (2, 4, 7):
    print("Level", w + 1, "volume (base %, filtered %, effect pp)")
    for r in range(3):
        a = records[(w, r, 0, 10)][-1][1]
        b = records[(w, r, -1, 10)][-1][1]
        print(
            ("Trend", "Dip", "Breakout")[r],
            f"{b - 100:+.2f} {a - 100:+.2f} {a - b:+.2f}",
        )
