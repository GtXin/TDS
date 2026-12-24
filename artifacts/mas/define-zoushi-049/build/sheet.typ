
#set page(paper:"a4",margin:(x:18mm,top:16mm,bottom:18mm))
#set text(lang:"zh",font:("PingFang SC","Songti SC"),size:11.5pt,fill:rgb("#17394b"))
#set par(leading:0.66em)
#let green=rgb("#066762")
#let blue=rgb("#195b98")
#let orange=rgb("#963c17")
#text(size:9pt,fill:green,weight:"bold")[WX 049    /    本级走势] #h(1fr) #text(size:9pt)[WX 041    ·    第 005 节    /    十课预演]
#v(2mm)
#text(size:21pt,weight:"bold")[走势类型相容性] #h(1fr) #text(size:12pt,fill:orange,weight:"bold")[提案未签署]
#v(1.3mm)
#line(length:100%,stroke:1.4pt + green)
#v(0.5mm)
#show table.cell.where(x:0): set text(weight:"bold",fill:green)
#show table.cell.where(y:12): set text(weight:"bold",fill:orange)
#table(columns:(27mm,1fr),align:(left+horizon,left+horizon),
  stroke:(x,y)=>(bottom:0.45pt + rgb("#c7d9d9")),
  fill:(x,y)=> if y == 12 {rgb("#fff1e8")} else if x==0 {rgb("#eaf5f4")},
  inset:(x:6pt,y:7.8pt),
[用途],[#("课文称“走势类型”。给定分解，检验本级一段与上涨、下跌或盘整是否相容。分界是否合法，走势是否结束，另取证据。")],
[对象],[#("一组连续的 022 中枢，按起段号固定首末两枢，不跳枢，不添入后来的枢。见" + link("decisions.md",text(fill: blue,"临时选择 D1")) + "。")],
[规则一],[#("已查定的空组排除，未知清单另记。单枢只与盘整相容。多枢须每一对相邻外围都严格上移或都严格下移，才与上涨或下跌相容。仅碰一点也排除。见 L17:51、53，L20:36、38、72。")],
[规则二],[#("甲从起段取到离开段的前一段。乙取与起段同向的段，离开段同向也取。各取所选段的实低最小值与实高最大值。成员选择待裁。见 L20:66、D2。")],
[检测],[#("末枢开放时只用最终必含的范围。甲只暂扣有可能被下一段确认为离开段的末段。乙保留已见同向段，反向末段若不能离开，下一同向段还包含它的终价。多枢若两个方向都不通就排除整组，否则暂记待定。见" + link("candidates/A-test.md",text(fill: blue,"甲案")) + "和" + link("candidates/B-test.md",text(fill: blue,"乙案")) + "。")],
[依赖],[#("已确认线段实区间、方向和顺序，022 核心、离开及回抽。只在固定输入上可用。上游重选、起算层与延伸口径仍有问题。见" + link("ground.md",text(fill: blue,"前提")) + "。")],
[正反例],[#("0、4、2、10、7、9、1，甲待定。接 4，按甲，前两枢与上涨相容。按乙，排除。改接 8、2、3，甲也排除。空组、单价、换向与逐条删验见" + link("cases.csv",text(fill: blue,"题表")) + "和" + link("candidates/cut.md",text(fill: blue,"六问")) + "。")],
[决定],[#("未推翻原句，未删待验命题。逐例配题未齐。协调者暂拟范围，未代签。见" + link("trials/followup/referee.md",text(fill: blue,"待裁问题")) + "。")],
[有根、明确],[#("给定部件可判，层内没有回指。前段何时结束仍缺判据。")],
[保守、忠实],[#("未发现把待验命题写成必然。按项目外围预拟的 12 题，甲合 12 题，乙合 8 题。两案均与正文有冲突。")],
[可检验],[#("每案两程序逐前缀同答，定论未撤回。每一待定均试两种续接，限于可插入有理价的线段。")],
[一轮],[#("两人各按两案判读 1,544 条，每案同判题外 1,130 条。初判分歧甲 93、乙 91。复判各剩 69 项，影响处置的各 16 项。新读者按甲案答对 5 题。预留的第 47 课已用，81 条原答中 79 条题外、2 条相容，未能选案。")],
[状态],[#("两案均未通过，未签署。 待裁外围、六段分解与结束证据，不能直接用于递归。")],
)
#v(2mm)
#text(size:9pt,fill:blue)[#link("../../../docs/memo/memoWX_049_Chan_zoushi.pdf")[阅读全文]   ·   #link("README.md")[试验记录]   ·   #link("trials/followup/README.md")[逐卡补查]] #h(1fr) #text(size:9pt)[2026 年 12 月 24 日]
