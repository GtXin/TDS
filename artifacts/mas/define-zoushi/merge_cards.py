"""Keeper: join the two readers' card files into cards.csv; a card made by one reader only is kept (memo 041 step 2)."""
import csv, glob, re, collections, json, pathlib
RUN = pathlib.Path(__file__).resolve().parent
H = ["reader", "source", "voice", "role", "sense", "question", "text", "says"]
def load(f):
    rows = list(csv.reader(open(f, encoding="utf-8-sig")))
    if rows and rows[0][:2] == ["reader", "source"]: rows = rows[1:]
    return [dict(zip(H, r)) for r in rows if len(r) >= 8]
line = lambda s: re.match(r"L\d+:\d+", s).group(0)
cards = collections.defaultdict(dict)
files = {}
for f in sorted(glob.glob(str(RUN / "cards/reader_*.csv"))):
    rs = load(f); files[pathlib.Path(f).name] = len(rs)
    for r in rs:
        k = line(r["source"]); who = pathlib.Path(f).name[7]
        cards[k].setdefault(who, r)
out = []
for k in sorted(cards, key=lambda s: tuple(map(int, s[1:].split(":")))):
    d = cards[k]; r = d.get("A") or d["B"]
    out.append({"source": k, "readers": "".join(sorted(d)), "role": "/".join(sorted({x["role"] for x in d.values()})),
                "sense": "/".join(sorted({x["sense"] for x in d.values() if x["sense"]})),
                "question": "/".join(sorted({x["question"] for x in d.values() if x["question"]})),
                "text": r["text"], "says": " | ".join(f"{w}: {x['says']}" for w, x in sorted(d.items()))})
with open(RUN / "cards.csv", "w", encoding="utf-8-sig", newline="") as h:
    w = csv.DictWriter(h, list(out[0])); w.writeheader(); w.writerows(out)
c = collections.Counter(x["readers"] for x in out)
summary = {"files": files, "lines_carded": len(out), "by_readers": dict(c),
           "role_agree_both": sum(1 for x in out if x["readers"] == "AB" and "/" not in x["role"])}
(RUN / "cards_summary.json").write_text(json.dumps(summary, indent=1)); print(summary)
