"""Count lessons and sentences that mention 背驰/背弛 in the local lesson copy (memo045 step-2 sizing only)."""
import json, re, sys
from pathlib import Path
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("references/chan_theory")
files = sorted(p for p in root.glob("[0-9][0-9][0-9].md"))
split = re.compile(r"[。？！；?!;]")
tag = re.compile(r"<[^>]+>")
word = re.compile(r"背驰|背弛")
sub = {"背驰段": re.compile(r"背[驰弛]段"), "盘整背驰": re.compile(r"盘整背[驰弛]|盘背"), "趋势背驰": re.compile(r"趋势背[驰弛]"), "力度": re.compile(r"力度")}
total = hit = 0; lessons = []; subcounts = {k: 0 for k in sub}; force_with = 0
for f in files:
    text = tag.sub("", f.read_text(encoding="utf-8"))
    sents = [s.strip() for s in split.split(text) if len(s.strip()) >= 4]
    total += len(sents)
    h = [s for s in sents if word.search(s) or sub["盘整背驰"].search(s)]
    if h: lessons.append(f.stem)
    hit += len(h)
    for k, r in sub.items(): subcounts[k] += sum(1 for s in sents if r.search(s))
    force_with += sum(1 for s in h if sub["力度"].search(s))
out = {"lesson_files": len(files), "sentences": total, "sentences_with_beichi_or_panbei": hit,
       "lessons_with_hit": len(lessons), "sentences_by_term": subcounts, "hit_sentences_also_with_lidu": force_with,
       "note": "split at 。？！；?! ; drop <4 chars; HTML tags stripped; voices not separated"}
print(json.dumps(out, ensure_ascii=False, indent=1))
