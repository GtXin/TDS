"""Draw 40 author sentences by lot (seed 4404) for the step-7 text trial; reader questions are screened out by markers (approximate)."""
import csv, random, re, pathlib
RUN = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(RUN / "sentences.csv", encoding="utf-8-sig")))
reader = r"请问|请教|楼主|缠姐|缠MM|缠mm|禅主|老大|博主|对吗|对否|是不是|吗？|娇注|注：|\?|？"
pool = [r for r in rows if not re.search(reader, r["text"] + r["before"][-30:])]
random.seed(4404)
pick = sorted(random.sample(pool, 40), key=lambda r: tuple(map(int, re.findall(r"\d+", r["id"]))))
with open(RUN / "trials/sample40.csv", "w", encoding="utf-8-sig", newline="") as h:
    w = csv.writer(h); w.writerow(["row", "id", "before", "text"])
    for i, r in enumerate(pick, 1): w.writerow([i, r["id"], r["before"][-200:], r["text"]])
print(len(rows), len(pool))
