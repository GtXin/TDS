"""Make memo 042 from memo042_source.md: cut the quotations from the lessons, number the references. Usage: build_memo.py"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LESSONS = ROOT / "references/chan_theory"
OUT = ROOT / "docs/memo/memoWX_042_Chan_zhongshu.md"
text = (HERE / "memo042_source.md").read_text(encoding="utf-8")

QUOTES = [
    ("第17课：中枢的定义", 17, [45]),
    ("第18课：区间的算法与完成条件", 18, [24]),
    ("第18课：中枢的破坏", 18, [64]),
    ("第20课：趋势中的中枢不能重叠", 20, [36]),
    ("第20课：第三类买卖点定理", 20, [74]),
    ("第24课：三段的方向", 24, [62]),
    ("第25课答疑：上升中为什么是下上下", 25, [244]),
    ("第33课：九段与多义性", 33, [16]),
    ("第35课：没有站在2911之上", 35, [46]),
    ("第38课答疑：第三类买卖点与延伸结束是一回事", 38, [114]),
    ("第52课答疑：只看前三段", 52, [284]),
    ("第54课：图例，触到边界仍是震荡", 54, [27, 31]),
    ("第54课：另一种分法与一个价位", 54, [39, 41]),
    ("第54课：两个中枢之间的连接", 54, [45]),
    ("第54课答疑：一个价位也算重叠", 54, [169]),
    ("第61课：74点是哪个中枢的第三类卖点", 61, [56]),
    ("第78课：线段的标准化", 78, [70, 72]),
]


def clean(line):
    return re.sub(r"</?[a-zA-Z][^>]*>", "", line).rstrip()


parts = []
for n, (title, lesson, rows) in enumerate(QUOTES, 1):
    lines = (LESSONS / f"{lesson:03}.md").read_text(encoding="utf-8").splitlines()
    body = "\n>\n".join("> " + clean(lines[r - 1]).replace("==", "\\=\\=") for r in rows)
    where = "、".join(str(r) for r in rows)
    parts.append(f"### A.{n} — {title}\n\n出处：{lesson:03}.md，{where}行。[@L{lesson}]\n\n{body}")
text = text.replace("APPENDIX_A", "\n\n".join(parts))

SOURCES = {
    "m022": "memoWX_022_Chan_zhongshu. [memoWX_022_Chan_zhongshu.md](memoWX_022_Chan_zhongshu.md)",
    "m023": "memoWX_023_Chan_zoushi. [memoWX_023_Chan_zoushi.md](memoWX_023_Chan_zoushi.md)",
    "m038": "memoWX_038_zhongshuGapAnalysis. [memoWX_038_zhongshuGapAnalysis.md](memoWX_038_zhongshuGapAnalysis.md)",
    "m040": "memoWX_040_definitionAboutDefinition，005节. "
            "[memoWX_040_definitionAboutDefinition.md](memoWX_040_definitionAboutDefinition.md)",
    "m041": "memoWX_041_howToDefineAConcept. [memoWX_041_howToDefineAConcept.md](memoWX_041_howToDefineAConcept.md)",
    "k010": "memoKWX_010_Chan_zhongshu，001节. [memoKWX_010_Chan_zhongshu.md](memoKWX_010_Chan_zhongshu.md)",
    "run": "本轮的范围、卡片、案例、裁定、两份候选、程序和检查记录. "
           "[artifacts/mas/define-zhongshu/](../../artifacts/mas/define-zhongshu/)",
}


def source(key):
    if key in SOURCES:
        return SOURCES[key]
    n = int(key[1:])
    title = clean((LESSONS / f"{n:03}.md").read_text(encoding="utf-8").splitlines()[0]).lstrip("# ").strip()
    return f"缠中说禅. {title}. [{n:03}.md](../../references/chan_theory/{n:03}.md)"


order = list(dict.fromkeys(re.findall(r"\[@(\w+)\]", text)))
for i, key in enumerate(order, 1):
    text = text.replace(f"[@{key}]", f"[{i}]")
text = text.replace("REFERENCES", "\n".join(f"{i}. {source(k)}" for i, k in enumerate(order, 1)))
OUT.write_text(text, encoding="utf-8")
missing = [t for t in re.findall(r"\]\(([^)]+)\)", text) if not t.startswith("http") and not (OUT.parent / t).exists()]
print("references", len(order), "| characters", len(re.sub(r"\s", "", text)), "| missing links", missing)
