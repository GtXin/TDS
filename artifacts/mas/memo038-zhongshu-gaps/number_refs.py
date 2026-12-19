"""Replace [@key] placeholders with AMA numbers in order of first use and append References."""
import re, sys, pathlib
src, out = map(pathlib.Path, sys.argv[1:3])
R = "../../references/chan_theory/"
lesson = lambda n, t: (f"教你炒股票{int(n)}：{t}", f"{R}{n}.md")
titles = {}
for p in pathlib.Path("references/chan_theory").glob("[0-9]*.md"):
    m = re.search(r"^title:\s*(.+)$", p.read_text(encoding="utf-8"), re.M)
    if m: titles[p.stem] = m.group(1).strip()
fixed = {
 "m022": ("memoWX_022_Chan_zhongshu（中枢定义版本一）", "memoWX_022_Chan_zhongshu.md"),
 "prior": ("memo022 与原文的前一轮比较及作图脚本", "../../artifacts/mas/memo038-zhongshu-gaps/prior_comparison.md"),
 "logic": ("memo038 逻辑复核报告", "../../artifacts/mas/memo038-zhongshu-gaps/logic_review.md"),
 "math": ("memo038 数学复核报告（含脚本和输出）", "../../artifacts/mas/memo038-zhongshu-gaps/math_review.md"),
}
text = src.read_text(encoding="utf-8")
order = []
def rep(m):
    k = m.group(1)
    if k not in order: order.append(k)
    return f"[{order.index(k)+1}]"
text = re.sub(r"\[@([\w]+)\]", rep, text)
lines = []
for i, k in enumerate(order, 1):
    if k in fixed: t, path = fixed[k]
    else: t, path = titles[k], f"{R}{k}.md"
    lines.append(f"{i}. {t}. [{path.split('/')[-1]}]({path})")
out.write_text(text.rstrip() + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
print(len(order), "sources")
