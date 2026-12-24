"""Keyword inventory of buy/sell-point sentences in the local lessons (memo046).

Sentence cut follows memo041 step 2 rule 1 (。？！； and line breaks, drop scraps under
four characters). This is a search, not a reading: it counts sentences that carry
the word, split by a few surface markers of the senses named in memo046 001.c.
Run from the repository root: python3 artifacts/mas/memo046-buysellpoint/corpus_search.py
"""
import glob, json, os, re

ROOT = "references/chan_theory"
WORD = re.compile(r"买卖点|买点|卖点")
KIND = {"第一类": re.compile(r"第一类(买|卖)|一买|一卖"),
        "第二类": re.compile(r"第二类(买|卖)|二买|二卖"),
        "第三类": re.compile(r"第三类(买|卖)|三买|三卖")}
MARK = {"均线/吻": re.compile(r"均线|吻|男上位|女上位"),
        "中枢震荡": re.compile(r"中枢震荡"),
        "类第一类": re.compile(r"类第一类"),
        "安全/盈利": re.compile(r"安全|赢利|盈利"),
        "背驰": re.compile(r"背驰|背弛")}

def sentences(text):
    text = re.sub(r"<[^>]+>", "", text)
    return [s.strip() for s in re.split(r"[。？！；?!;\n]", text) if len(s.strip()) >= 4]

rows, total, files = {}, 0, 0
kind_tot = {k: 0 for k in KIND}; mark_tot = {k: 0 for k in MARK}
for path in sorted(glob.glob(os.path.join(ROOT, "[0-9][0-9][0-9].md"))):
    files += 1
    hits = [s for s in sentences(open(path, encoding="utf-8").read()) if WORD.search(s)]
    if not hits:
        continue
    lesson = os.path.basename(path)[:3]
    row = {"sentences": len(hits)}
    for k, p in KIND.items():
        n = sum(1 for s in hits if p.search(s)); row[k] = n; kind_tot[k] += n
    for k, p in MARK.items():
        n = sum(1 for s in hits if p.search(s)); row[k] = n; mark_tot[k] += n
    rows[lesson] = row; total += row["sentences"]

out = {"lesson_files": files, "lessons_with_word": len(rows), "sentences_with_word": total,
       "by_kind": kind_tot, "by_marker": mark_tot, "per_lesson": rows,
       "note": "keyword search only; copies of replies inside other lessons are counted again; not a reading"}
json.dump(out, open("artifacts/mas/memo046-buysellpoint/corpus-search.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "per_lesson"}, ensure_ascii=False))
