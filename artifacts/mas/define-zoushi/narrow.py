"""Keeper, step 2 scaled: cut the open text into sentences and keep those on movement types, each with the sentence before it.
Writes open/sent_<k>.txt in four chunks of about equal size, and sentences.csv with every kept sentence."""
import csv, re, pathlib
RUN = pathlib.Path(__file__).resolve().parent
core = r"走势类型|走势.{0,10}(完成|完美|结束|走完)|(完成|完美|结束|走完).{0,6}走势|走势终完美|[上下][涨跌]\+|\+[上下][涨跌]"
ctx = r"中枢|背驰|第三类|三买|三卖|级别|走势"
rows = []
for p in ("open/part1.txt", "open/part2.txt"):
    t = (RUN / p).read_text(encoding="utf-8")
    for b in re.split(r"\n(?=\[L\d+:)", t):
        m = re.match(r"\[(L\d+:\d+) \| ([^\]]+)\]\n(?:   \(before: .*\)\n)?(.*)", b, re.S)
        if not m:
            continue
        src, voice, body = m.group(1), m.group(2), m.group(3).strip()
        parts = re.split(r"\s=+\s", " " + body)
        if len(parts) > 1:
            body, voice = parts[-1].strip(), "reply"
        elif re.search(r"匿名|新浪网友|\d{4}-\d\d-\d\d \d\d:", body):
            continue
        sents = [s for s in re.split(r"(?<=[。？！；?!;])", body) if len(re.sub(r"\W", "", s)) >= 4]
        for i, s in enumerate(sents):
            if re.search(core, s) or (re.search(r"盘整|趋势", s) and re.search(ctx, s)):
                rows.append((f"{src}-{i+1}", voice, sents[i-1].strip() if i else "", s.strip()))
with open(RUN / "sentences.csv", "w", encoding="utf-8-sig", newline="") as h:
    w = csv.writer(h); w.writerow(["id", "voice", "before", "text"]); w.writerows(rows)
total = sum(len(r[2]) + len(r[3]) for r in rows); acc = 0; chunk = 1; out = {1: []}
for r in rows:
    if acc > total * chunk / 4 and chunk < 4 and r[0].split(":")[0] != out[chunk][-1][0].split(":")[0]:
        chunk += 1; out[chunk] = []
    out[chunk].append(r); acc += len(r[2]) + len(r[3])
for k, rs in out.items():
    (RUN / f"open/sent_{k}.txt").write_text("\n".join(f"[{a} | {v}]\n" + (f"  (before: {b[-150:]})\n" if b else "") + t + "\n" for a, v, b, t in rs), encoding="utf-8")
    print(k, len(rs), rs[0][0], rs[-1][0], sum(len(r[2]) + len(r[3]) for r in rs))
print("kept sentences", len(rows))
