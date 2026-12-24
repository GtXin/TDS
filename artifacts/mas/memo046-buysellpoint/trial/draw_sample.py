"""Draw 12 third-kind sentences by lot (seed 46) with neighbours, for the memo046 verdict trial."""
import glob, json, os, random, re
PAT = re.compile(r"第三类(买|卖)|三买|三卖")
pool = []
for path in sorted(glob.glob("references/chan_theory/[0-9][0-9][0-9].md")):
    lines = open(path, encoding="utf-8").read().split("\n")
    sents = []
    for ln, line in enumerate(lines, 1):
        line = re.sub(r"<[^>]+>", "", line)
        for s in re.split(r"[。？！；?!;]", line):
            if len(s.strip()) >= 4:
                sents.append((ln, s.strip()))
    for i, (ln, s) in enumerate(sents):
        if PAT.search(s):
            pool.append({"id": f"L{os.path.basename(path)[:3].lstrip('0')}:{ln}", "text": s,
                         "before": sents[i - 1][1] if i else "", "after": sents[i + 1][1] if i + 1 < len(sents) else ""})
rng = random.Random(46)
sample = rng.sample(pool, 12)
for k, x in enumerate(sample, 1):
    x["n"] = k
json.dump({"pool": len(pool), "seed": 46, "sample": sample}, open("artifacts/mas/memo046-buysellpoint/trial/sample.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(pool))
for x in sample: print(x["n"], x["id"], x["text"][:120])
