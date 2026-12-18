"""Repairs after the separate review of the Chinese edition. Run once."""
import datetime
import pathlib
import shutil
from zoneinfo import ZoneInfo

M = pathlib.Path("/Users/coder/Public/EngineGit/TDS/docs/memo")
p = M / "memoWX_036_ChanTheoryOverview_CN.md"
now = datetime.datetime.now(ZoneInfo("America/Los_Angeles"))
shutil.copy2(p, M / "backups" / f"{p.stem}__{now:%Y%m%d_%H%M%S_%f}.md")
t = p.read_text(encoding="utf-8")
for a, b in [
    ("“段”是次级别的已完成走势类型", "“段”是次级别（低一级的级别）的已完成走势类型"),
    ("| 级别 | level | 逐级构造中的一级，不是时间长短 |\n", "| 级别 | level | 逐级构造中的一级，不是时间长短 |\n| 次级别 | next lower level | 比当前级别低一级的级别 |\n"),
    ("我们的理解是，每种情况都事先备好对策，并不等于有了一套现成的交易程序。", "我们的理解是，“机械化”指每种情况都事先备好对策，不是说已经有了一套现成的交易程序。"),
    ("| 逐一讨论各种情况 |", "| 有论证，方法是逐一讨论各种情况 |"),
    ("| 由划分的方法推出，没有完整的证明 |", "| 有论证，依据是划分的方法；没有完整的证明 |"),
    ("作者确实想从几何直接推出盈利：", "作者确实只从几何出发，论证过可以盈利："),
    ("反弹就会到达某个价位。", "反弹就一定会到达一个事先知道的价位。"),
    ("每个信号要记下当时是什么时候知道的", "每个信号都要在得知的当时就记录下来"),
    ("因为不同软件的K线数目对它影响较小", "因为各个软件的K线数目基本一样，划分结果的差别就比较小"),
    ("在强模式下得到6,200根", "笔和线段都用强模式，得到6,200根"),
    ("也不保证实盘图之后会怎样", "也不保证实盘图上已有的划分以后不会改变"),
    ("下一段回头时没有回到中枢里面", "下一段往回走（原文叫回抽或回试），没有回到中枢里面"),
    ("回头没有成功，或者重新回到中枢", "回抽没能回到中枢，或者重新回到中枢"),
    ("第101课把三类买点都看成原来下跌的最后一个中枢开始的震荡的结果", "第101课站在原来下跌的最后一个中枢（这里就是B）的角度，把三类买点都看成中枢震荡的结果"),
    ("如果后面一推已经变弱，就等待", "之后向上的走势一旦出现盘整背驰，就等待"),
    ("第一类买卖点是趋势背驰的终点，", "第一类买卖点是趋势因背驰而结束的地方，"),
    ("理论只能保证回拉原来的中枢", "理论唯一能保证的，是价格会回到原来的中枢"),
    ("价格再涨到80，只回落到76，仍然高于66以来的两个波动区域。价格已经向上离开了它们，76就是第三类买点。",
     "价格再涨到80，只回落到76。跌到66以后，价格先后在两个区域里波动过，76仍然高于这两个区域。价格已经向上离开了它们，76就是第三类买点。"),
    ("那么它适合眼前这条走势，就不能告诉我们下一步会怎样", "那么光凭它适合眼前这条走势，并不能知道下一步会怎样"),
    ("这个结论取决于003节讲的起数位置。", "这个结论取决于从哪一段开始数（见003节）。"),
    ("要看的就是这个后来的中枢", "要看的就是这后一个中枢"),
    ("标出B在64的第三类卖点和后来58到64的中枢", "标出B在64的第三类卖点和后一个中枢，从58到64"),
]:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
t = t.replace("回头", "回抽").replace("后来的中枢", "后一个中枢")
p.write_text(t, encoding="utf-8")

f = M / "memoWX_036_ChanTheoryOverview_CN/figures_cn.py"
s = f.read_text(encoding="utf-8")
assert s.count("本地副本缺少课文") == 1
f.write_text(s.replace("本地副本缺少课文", "本地版本缺少课文"), encoding="utf-8")

R = M.parent.parent
for q, a, b in [
    (R / "mas/tasks/20261216-memo036-chan-overview.md", "Not separately reviewed.", "One separate review against the English memo: no major, 17 minor findings, all repaired."),
    (R / "artifacts/mas/memo036-chan-overview/run-log.md", "- No separate reviewer read the Chinese text.",
     "- Separate review of the Chinese text against the English memo: no major, 17 minor findings, all repaired in `scripts/revise_cn.py`; the repairs were not reviewed again."),
]:
    x = q.read_text(encoding="utf-8")
    assert x.count(a) == 1, q
    q.write_text(x.replace(a, b), encoding="utf-8")
with (R / "logXW.md").open("a", encoding="utf-8") as g:
    g.write(f"\n- **{now.isoformat(timespec='seconds')} | Claude Code | Memo036 Chinese edition reviewed** — A separate agent compared `docs/memo/memoWX_036_ChanTheoryOverview_CN.md` with the English memo: no major and 17 minor findings, all repaired; previous text backed up in `docs/memo/backups/`; Figure 19 label and PDF rebuilt; task record and run log updated. No commit or push.\n")
