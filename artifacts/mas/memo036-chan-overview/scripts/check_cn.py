"""Compare the Chinese edition with the English memo, section by section."""
import collections
import pathlib
import re

M = pathlib.Path("/Users/coder/Public/EngineGit/TDS/docs/memo")
en = (M / "memoWX_036_ChanTheoryOverview.md").read_text(encoding="utf-8")
p = M / "memoWX_036_ChanTheoryOverview_CN.md"
cn = p.read_text(encoding="utf-8")
if cn.rstrip().endswith("## 参考文献"):
    refs = en.split("## References\n")[1]
    for a, b in [("local copy with editor's notes", "本地版本，带编者注"), (", lessons 1–108", "，第1–108课"),
                 ("Lessons missing or incomplete in the local copy, author's blog, 2007–2008. Accessed December 16, 2026. Lessons ",
                  "本地版本缺失或不完整的各课，作者博客，2007–2008年。2026年12月16日访问。课次："),
                 ("Lesson 87 is available only in an [archive copy]", "第87课只有[存档版本]")]:
        assert refs.count(a) == 1, a
        refs = refs.replace(a, b)
    cn = cn.rstrip() + "\n" + refs
    p.write_text(cn, encoding="utf-8")


def parts(t):
    out = {}
    for s in re.split(r"^## ", t, flags=re.M)[1:]:
        k = re.match(r"\d{3}", s)
        if k:
            out[k[0]] = s
    return out


E, C = parts(en), parts(cn)
assert list(E) == list(C), (list(E), list(C))
bad = 0
for k in E:
    for name, pat in (("citations", r"\[\d+, [LRW]\d+:\d+\]"), ("refs", r"\[\d+\](?!\()"), ("subheads", r"^### "), ("figures", r"f\d\d_\w+\.svg"),
                      ("table rows", r"^\|"), ("bullets", r"^(?:- |\d+\. )"), ("formulas", r"\$+[^$]+\$+"),
                      ("intervals", r"\[\d+, \d+\]"), ("paths", r"\d+(?:→\d+)+"), ("decimals", r"−?\d+\.\d\d")):
        a = collections.Counter(re.findall(pat, E[k], re.M))
        b = collections.Counter(re.findall(pat, C[k], re.M))
        if a != b:
            bad += 1
            print(k, name, "only EN:", dict(a - b), "only CN:", dict(b - a))
    num = lambda s: collections.Counter(re.findall(r"(?<![\d.,])\d[\d,]*(?:\.\d+)?", re.sub(r"\[\d+, [LRW]\d+:\d+\]|\(memoWX[^)]*\)", "", s)))
    a, b = num(E[k]), num(C[k])
    if a != b:
        print("  ", k, "numbers EN-CN", dict(a - b), "CN-EN", dict(b - a))
for x in re.findall(r"\]\(([^)]+)\)", cn) + re.findall(r'src="([^"]+)"', cn):
    if not x.startswith("http") and not (p.parent / x).exists():
        print("missing:", x)
print("differences:", bad)
