"""Simplified Chinese edition of the 19 figures of memoWX_036.

Run:  python figures_cn.py            writes f01 ... f19 as SVG beside this file
      python figures_cn.py f05 f07    writes only those

Data, geometry, colours and layout come from ../memoWX_036_ChanTheoryOverview/figures.py,
which is imported and not changed. This file only swaps the text of each finished
figure through the table CN, then runs the layout check of figures.py.

The run stops if
- a label has no translation, or a Latin word outside ALLOWED is left in one;
- an entry of CN matches no label (the English figure has changed);
- the numbers of a label differ between the two languages;
- a glyph is missing, or the layout check finds a problem;
- a file in the English folder has changed during the run.
"""
import hashlib
import re
import sys
import warnings
from pathlib import Path

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ENGLISH = OUT.parent / "memoWX_036_ChanTheoryOverview"
assert OUT != ENGLISH
sys.path.insert(0, str(ENGLISH))
import figures as F  # noqa: E402

F.HERE = OUT                      # nothing in figures.py can write to the English folder from here
plt = F.plt
plt.rcParams["font.family"] = ["Arial", "Hiragino Sans GB"]       # Hiragino has a real bold cut (W6)
warnings.filterwarnings("error", message=r".*[Gg]lyph.*missing.*")

# Latin text that may stay. K线 and TDS are parts of fixed terms.
ALLOWED = {"DIF", "DEA", "MACD", "f1", "f2", "ZD", "ZG", "DD", "GG", "A", "B", "a", "b", "c", "K", "TDS"}

PRICE = {"price (no unit)": "价格（无单位）"}
BARNO = {"bar number": "K线序号"}

CN = {
    "f01": {
        "Background": "背景",
        "The Theory on One Chart": "一张图看懂全部理论",
        "From Bars to Segments": "从K线到线段",
        "The Center": "中枢",
        "Movement Types and Levels": "走势类型与级别",
        "Divergence": "背驰",
        "The Three Kinds of Buy and Sell Point": "三类买卖点",
        "After a Turn": "转折之后",
        "One Chart, Several Readings": "一张图，几种读法",
        "How the Author Uses It": "作者怎么用",
        "What Is Claimed and What Is Shown": "哪些是说法，哪些有论证",
        "How the Book Changed Its Own Rules": "书中规则的改动",
        "What TDS Has Built": "TDS 已经做了什么",
        "Open Questions for the Specification": "写规格前要定的问题",
        "words for evidence": "表示证据强弱的用词",
        "names of the parts": "各部分的名称",
        "segments": "线段",
        "centers with edges": "有上下沿的中枢",
        "trends": "趋势",
        "the last weak move": "最后一段弱走势",
        "points": "买卖点",
        "undecided stages": "方向未定的阶段",
        "a choice of level": "选定的级别",
        "rules to judge": "待评判的规则",
        "statements to trace": "要追查的说法",
        "versions in force": "现行的版本",
        "what code still lacks": "代码还缺什么",
        "How does\nChan theory\ndivide a chart,\nand how far can\nthe result\nbe trusted?": "缠论怎样\n划分一张图？\n结果能信到\n什么程度？",
        "Start": "入门",
        "Build\nthe parts": "搭建各部分",
        "Use them": "使用",
        "Judge them": "评判",
        "References": "参考文献",
        "Terms": "术语表",
    },
    "f02": PRICE | BARNO | {
        "center A (中枢)": "中枢A",
        "center B (中枢)": "中枢B",
        "falling trend (下跌趋势)": "下跌趋势",
        "last drop, weaker": "最后一跌，力度较弱",
        "circled number: kind of buy point": "圆圈数字：第几类买点",
    },
    "f03": PRICE | {
        "Four raw bars": "四根原始K线",
        "After merging bars 2 and 3": "第2、3根合并之后",
        "direction up": "方向向上",
        "bar 3 is inside\nits neighbour": "第3根包含在\n前一根之内",
        "higher high 18": "高点取高者：18",
        "higher low 13": "低点取高者：13",
        "top fractal (顶分型), top 18": "顶分型，顶为18",
        "bar": "K线序号",
        "merged bar": "合并K线序号",
    },
    "f04": PRICE | {
        "Old rule: one free bar": "旧规则：有一根独立的K线",
        "New rule only: no free bar": "只符合新规则：没有独立的K线",
        "bar": "K线序号",
        "free\nbar": "独立的\nK线",
        "bottom fractal\n(底分型)": "底分型",
        "top fractal\n(顶分型)": "顶分型",
        "bars 3 and 4\nmerge to [13, 18]": "第3、4根\n合并为 [13, 18]",
        "3 original bars\nbetween": "中间有3根\n原始K线",
    },
    "f05": PRICE | {
        "Case 1: the first two elements overlap": "第一种情况：前两个元素重叠",
        "Case 2: a gap between the first two elements": "第二种情况：前两个元素之间有缺口",
        "overlap 16–18": "重叠 16–18",
        "gap 16–18": "缺口 16–18",
        "segment ends here": "线段在此结束",
        "second sequence: bottom fractal": "第二个序列：底分型",
        "downward stroke, first sequence (特征序列)": "向下的笔，第一个序列（特征序列）",
        "upward stroke after 24, second sequence": "24之后向上的笔，第二个序列",
    },
    "f06": PRICE | BARNO | {
        "GG = 76, highest high": "GG = 76，最高点",
        "ZG = 74, upper edge": "ZG = 74，上沿",
        "ZD = 68, lower edge": "ZD = 68，下沿",
        "DD = 66, lowest low": "DD = 66，最低点",
        "first": "第一",
        "second": "第二",
        "third": "第三",
        "entering segment 92→66,\nnot counted": "进入中枢的线段 92→66，\n不计入",
        "next move": "下一段",
        "center B (中枢)": "中枢B",
        "return stops at 64, below 68:\nB is finished": "只回到64，低于68：\n中枢B结束",
    },
    "f07": PRICE | {
        "Extension (延伸)": "延伸",
        "New center (新生)": "新生",
        "Expansion (扩展)": "扩展",
        "later swings still\ntouch the box": "后面的波动\n仍接触方框",
        "the swing ranges\nstay apart": "两个波动区间\n互不接触",
        "the swing ranges\ntouch": "两个波动区间\n有接触",
        "later GG = 64": "后一个中枢\nGG = 64",
        "later GG = 70": "后一个中枢\nGG = 70",
        "one larger center": "更大级别的中枢",
    },
    "f08": PRICE | {
        "Nine segments, in three groups": "九条线段，分成三组",
        "Three lines, one level up": "三条线，高一个级别",
        "group 1\n[66, 76]": "第1组\n[66, 76]",
        "group 2\n[65, 76]": "第2组\n[65, 76]",
        "group 3\n[65, 75]": "第3组\n[65, 75]",
        "first three segments\nalone: box [68, 74]": "只看前三条线段：\n方框 [68, 74]",
        "box\n[66, 75]": "方框\n[66, 75]",
    },
    "f09": PRICE | {
        "Consolidation\n(盘整)": "盘整",
        "Trend (趋势), here a fall": "趋势（这里是下跌）",
        "One larger center": "更大级别的中枢",
        "two centers, swing ranges apart": "两个中枢，波动区间互不接触",
        "two centers, swing\nranges touch": "两个中枢，\n波动区间有接触",
        "one center": "一个中枢",
        "DD of A = 80": "A的DD = 80",
        "GG of B = 76": "B的GG = 76",
        "GG of B = 81": "B的GG = 81",
        "gap": "间隔",
    },
    "f10": {
        "built once by $f_1$": "由 $f_1$ 搭一次",
        "bars (K线)": "K线",
        "fractals (分型)": "分型",
        "strokes (笔)": "笔",
        "segments (线段)": "线段",
        "lowest center": "最低级别的中枢",
        "“1-minute”": "“1分钟”",
        "“5-minute”": "“5分钟”",
        "“30-minute”": "“30分钟”",
        "repeated by $f_2$": "由 $f_2$ 重复",
        "Each later stair takes three overlapping\nfinished pieces from the stair below.\nThe range they share is the new center (中枢).":
            "后面每级台阶都取前一级台阶上\n三段已完成、互相重叠的走势。\n它们共有的价格区间就是新的中枢。",
        "The level (级别) names are names of steps, not lengths of time. Pieces schematic.":
            "级别的名称是台阶的名称，不表示时间长短。图中各段走势为示意。",
    },
    "f11": PRICE | BARNO | {
        "MACD (price units)": "MACD（单位同价格）",
        "area 14.42\ngreatest height 2.03": "面积 14.42\n最大柱高 2.03",
        "area 8.13 (6.36 + 1.77)\ngreatest height 1.02": "面积 8.13（6.36 + 1.77）\n最大柱高 1.02",
        "histogram": "MACD柱",
        "groups of b and c": "从b、c开始的几组柱子",
    },
    "f12": PRICE | BARNO | {
        "strong: 26 down in 10 bars": "力度强：10根K线跌26",
        "weaker, though the low is new:\n14 down in 14 bars": "创了新低，力度却较弱：\n14根K线跌14",
        "one center (中枢)": "一个中枢",
        "back inside\nthe box": "回到\n方框内",
    },
    "f13": {
        "1.  The rise from 65 is weaker than the rise from 55 to 60.": "1.  从65起的上涨，弱于从55到60的上涨。",
        "2.  Inside it, the rise from 69 is weaker than the one from 65 to 66.": "2.  在这段里面，从69起的上涨，弱于从65到66的上涨。",
        "3.  Inside that, the rise from 71 is weaker than the one from 69 to 70.": "3.  再往里，从71起的上涨，弱于从69到70的上涨。",
        "4.  Inside the rise from 71, its own last push is weaker again.": "4.  从71起的上涨里面，最后一冲又更弱。",
        "start schematic": "起点为示意",
        "all end\nat 72": "都在72\n结束",
        "number of the turning point in lesson 61 (order only, not time)": "第61课中转折点的编号（只表示先后，不表示时间）",
        "weaker last move": "较弱的最后一段",
        "earlier move it is compared with": "与它比较的前面一段",
    },
    "f14": PRICE | {
        "General": "一般",
        "Strongest": "最强",
        "Weakest": "最弱",
        "1, 2 and 3 rise\none after the other": "1、2、3\n依次抬高",
        "2 and 3 are the\nsame point": "2和3是\n同一个点",
        "2 lies below 1,\nno 3 so far": "2低于1，\n目前还没有3",
        "upper edge 64": "上沿 64",
        "upper edge 74": "上沿 74",
        "buy point, with its kind": "买点，数字表示第几类",
        "sell point, with its kind": "卖点，数字表示第几类",
    },
    "f15": PRICE | {
        "Rebound to 70": "反弹到70",
        "Rebound to 63": "反弹到63",
        "Rebound to 63 again": "同样反弹到63",
        "it passes 66 and reaches\nthe range of B": "越过66，\n进入B的波动区间",
        "highest point 64 lies below 66,\na third center:\nB was not the last": "最高点64低于66，\n出现第三个中枢：\nB不是最后一个中枢",
        "67 lies above 66, ranges touch:\nno separate third center, and\nthe rebound does not reach 66":
            "67高于66，波动区间有接触：\n没有独立的第三个中枢，\n反弹也没有到66",
    },
    "f16": PRICE | BARNO | {
        "stage in between (中阴)": "中阴阶段",
        "from 52 to 76": "从52到76",
        "DD of B = 66": "B的DD = 66",
        "later center": "后一个中枢",
        "growing into one larger center": "正在长成更大级别的中枢",
    },
    "f17": PRICE | BARNO | {
        "finished falling trend (趋势)": "已完成的下跌趋势",
        "new movement": "新的走势",
        "finished piece": "已完成的一段",
        "part of a larger center (中枢), one level up": "更大级别的中枢的一部分",
        "first reading: cut at 52": "第一种读法：在52处划分",
        "second reading: cut at 66": "第二种读法：在66处划分",
    },
    "f18": {
        "upward stroke\nextending": "向上笔\n延伸中",
        "top fractal\nforming": "顶分型\n形成中",
        "downward stroke\nextending": "向下笔\n延伸中",
        "bottom fractal\nforming": "底分型\n形成中",
        "a top begins to form": "开始形成顶分型",
        "the rise goes on": "继续上涨",
        "a bottom begins to form": "开始形成底分型",
        "the fall goes on": "继续下跌",
        "the stroke turns down": "转为向下笔",
        "the stroke turns up": "转为向上笔",
        "bars are\nschematic": "K线\n仅为示意",
    },
    "f19": {
        "17: center (中枢), trend,\nconsolidation": "17：中枢、趋势、\n盘整",
        "62–67: exact fractal (分型),\nstroke (笔), segment (线段)": "62–67：分型、笔、线段\n的精确定义",
        "72: geometry and\ndynamics": "72：形态学与\n动力学",
        "84: two functions\nf1 and f2": "84：两个函数\nf1和f2",
        "99–102: larger\ncenter, unique\ndivision": "99–102：\n更大级别的中枢、\n唯一的划分",
        "11–16: moving averages,\nhighs and lows\n(later replaced)": "11–16：均线、\n高点与低点\n（后来被取代）",
        "20: edges,\nthird kind": "20：上下沿、\n第三类\n买卖点",
        "24–27: divergence,\nnesting": "24–27：背驰、\n区间套",
        "29: outcomes after\na divergence": "29：背驰之后的\n几种结果",
        "37: conditions\nfor divergence": "37：背驰的\n条件",
        "71, 78: additions\nto the segment rule": "71、78：\n线段规则的补充",
        "81: new stroke": "81：新笔",
        "92: midpoint\nmonitor": "92：用中点\n监视震荡",
        "lesson 1": "第1课",
        "main change": "主要改动",
        "other step": "其他步骤",
        "lesson text missing in the local copy": "本地版本缺少课文",
    },
}
# Small moves in points, where the Chinese label is wider than the English one.
NUDGE = {("f06", "first"): (3, 0), ("f06", "third"): (-2, 0)}

# The same numbers must stand in both languages; here the Chinese writes them as words.
NUMBER_IN_WORDS = {"Case 1: the first two elements overlap", "Case 2: a gap between the first two elements"}


def latin_words(s):
    """Latin words of a label that are not allowed to stay."""
    s = s.replace("$", "").replace("_", "")
    return [w for w in re.findall(r"[A-Za-z][A-Za-z0-9]*", s) if w not in ALLOWED]


def numbers(s):
    return sorted(re.findall(r"\d+(?:\.\d+)?", re.sub(r"\$f_\d\$|f[12]", "", s)))


def translate(fig, key):
    """Swap every text of the figure. Returns the problems found."""
    table, used, found = CN[key], set(), []
    fig.canvas.draw()                                   # tick labels exist only after a draw
    for t in fig.findobj(F.matplotlib.text.Text):
        s = t.get_text()
        if s in table:
            used.add(s)
            new = table[s]
            if numbers(s) != numbers(new) and s not in NUMBER_IN_WORDS:
                found.append(f"numbers differ: {s!r} and {new!r}")
            t.set_text(new)
            if (key, s) in NUDGE:
                t.set_position(NUDGE[key, s])           # offset from the data point, (0, 0) in figures.py
            t.set_style("normal")                       # Chinese type has no italic
            if "$" in new or "“" in new:                # formula text takes one font only; quotes in Chinese width
                t.set_fontfamily(["Hiragino Sans GB"])
        elif re.search(r"[一-鿿]", s):
            found.append(f"mixed label without translation: {s!r}")
        if latin_words(t.get_text()):
            found.append(f"no translation: {t.get_text()!r}")
    found += [f"unused entry: {s!r}" for s in table.keys() - used]
    for f in found:
        print(f"  {key}: {f}")
    return found


def checksums():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ENGLISH.iterdir()) if p.is_file()}


def check_titles():
    """The section titles of Figure 1 must be those of the Chinese memo, once it exists."""
    memo = OUT.parent / f"{OUT.name}.md"
    if not memo.exists():
        print("section titles not compared: no", memo.name)
        return []
    heads = [re.sub(r"^## +(\d{3})?[\s—–-]*", "", l).strip()
             for l in memo.read_text(encoding="utf-8").splitlines() if l.startswith("## ")]
    want = list(CN["f01"].values())[:14] + ["术语表", "参考文献"]
    return [] if heads == want else [f"section titles differ from {memo.name}: {heads}"]


def main(names):
    before, bad = checksums(), check_titles()
    for make in F.ALL:
        key = make.__name__.split("_")[0]
        if names and key not in names:
            continue
        fig = make()
        bad += translate(fig, key) + F.check_layout(fig, make.__name__)
        fig.savefig(OUT / f"{make.__name__}.svg", metadata={"Date": None})
        plt.close(fig)
        print("wrote", make.__name__ + ".svg")
    assert checksums() == before, "a file in the English folder has changed"
    print(f"English folder unchanged ({len(before)} files)")
    if bad:
        sys.exit(f"{len(bad)} problems: " + "; ".join(bad))


if __name__ == "__main__":
    main(sys.argv[1:])
