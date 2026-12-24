#let ink = rgb("#19344b")
#let accent = rgb("#006c70")
#let rule = rgb("#b8c9ce")
#let cinnamon = rgb("#89471e")
#let han = ("PingFang SC", "Heiti SC")
#let book = ("Times New Roman", "Songti SC", "PingFang SC")
#set document(date: none, title: "买卖点的位置与依据", author: "TDS · WX050")
#set page(paper: "a4", margin: (x: 21mm, top: 20mm, bottom: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(size: 8.1pt, font: han, fill: ink, weight: "medium")
    TDS #h(3mm) WX050 #h(3mm) 买卖点 #h(1fr) 十课试跑 #h(3mm) 研究提案
    #v(-.45em)
    #line(length: 100%, stroke: 0.5pt + rule)
  ],
  footer: context [
    #set text(size: 8.4pt, font: han, fill: ink)
    #line(length: 100%, stroke: 0.45pt + rule)
    #v(-.4em)
    缠论结构研究 #h(1fr) #counter(page).display("1 / 1", both: true)
  ])
#set text(font: book, size: 10.5pt, lang: "zh", region: "cn", fill: rgb("#132536"))
#set par(justify: true, leading: 0.635em, spacing: 0.86em)
#set heading(numbering: none)
#show heading: set block(above: 1.15em, below: 0.6em, sticky: true)
#show heading: set par(justify: false)
#show heading: set text(font: han, fill: ink, weight: "semibold")
#show heading.where(level: 1): set text(size: 19.1pt)
#show heading.where(level: 2): set text(size: 15.3pt)
#show heading.where(level: 3): set text(size: 12.25pt, fill: accent)
#show heading.where(level: 4): set text(size: 10.8pt)
#show strong: set text(weight: "bold", fill: ink)
#show link: set text(fill: rgb("#125980"))
#show raw: set text(font: ("Menlo", "PingFang SC"), size: 9.1pt)
#show raw.where(block: true): it => block(fill: rgb("#f2f6f7"), width: 100%, radius: 2pt, inset: 8pt, breakable: false)[#set par(leading: 0.415em, justify: false); #it]
#show figure: set figure(supplement: none)
#show figure.where(kind: table): set block(breakable: true)
#show table: set text(size: 9.5pt)
#show table: set par(justify:false, leading: 0.55em)
#show table.cell.where(y: 0): set text(font: han, weight: "medium", fill: ink)
#set table(inset: (x: 5pt,y: 4.35pt), stroke: (x: none, y: 0.33pt + rule), fill: (_, y) => if y == 0 { rgb("#dfedef") } else if calc.even(y) { rgb("#f5f8f9") })
#set enum(spacing: 0.52em)
#set list(spacing: 0.52em)
#let caption(body) = block(width: 100%, above: 4pt, below: 5pt)[
    #set text(font: han, size: 9pt, fill: ink)
    #set par(justify: false, leading: 0.57em)
    #body
]

= 买卖点的位置与依据
<买卖点的位置与依据>
#block(above: 1pt, below: 7pt)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/Eyegorithm_logo_crop.png", width: 2.29167in))

]
== 000 --- 范围
<000--范围>
我们把每个买卖点连同它所依据的转折或中枢一起记下。第 61 课把同一个 74 号点称作第二类卖点和第三类卖点。\[1\] 只给位置和价格，看不出它属于哪个中枢。我们固定级别和分解，按 WX022 取一列中枢，分别查两个名称成立的条件。\[2\] 按 WX041 的十课试跑，两案都未通过。本文是未签署的研究提案。\[3\]\[4\]

=== 000-a --- 读图次序
<000-a--读图次序>
从第 61 课的 72 号点跌到 73，再反弹到 74。我们把折回的这一段叫作回试。先看 001 中的三类位置。熟悉三类买卖点，可以直接从 002.d 的整数例读起。

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/guide.svg", width: 100.0%))

]
#caption[
#strong[图 1]　查 74 是不是第二类卖点，从转折起数。查第三类卖点，从中枢起数。

]
]
已确认的线段可用来查第三类，第一、二类还要另证转折和阶段。用原图点号另配整数，从 66 顺着算，两案都漏掉了作者给 74 指定的中枢，都没通过。#linebreak()最后用同一份行情逐根重算，分开看点落在哪里，何时才认得出它。

#pagebreak(weak: true)
== 001 --- 三类买卖点
<001--三类买卖点>
=== 001.a --- 线段的三个时刻
<001a--线段的三个时刻>
一段从 20 回落到 18，途中到过 17。要标出这段的低点，点就落在 17。要确认这一段在 18 结束，还得等后面的价格给出证据。

所查的级别叫作本级，低一级的一段完整走势叫作次级别部件。本次在最低层用已确认的线段作部件。K 线按包含关系合并，分型标出局部顶底，选出的相邻顶底连成笔，若干笔组成线段。\[5\]\[6\] 按 WX029 取笔，按 WX030 取线段。相邻段首尾相接，方向交替，断档另起一列。\[7\]\[8\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/position.svg", width: 100.0%))

]
#caption[
#strong[图 2]　买侧先到 17，末价 18。卖侧先到 13，末价 12。圆点和方点各有自己的时刻。#linebreak()图中只列部分笔端，不能据这三条连线确认线段。

]
]
从 0 给一列线段编号，X\[i\] 从 i 号点走到下一点。首价 a 和末价 b 决定方向。全段笔端的最低价叫实低 L，最高价叫实高 H，实区间为 \[L,H\]。只连两端会漏掉图中的 17 和 13。若按极值取点，两案都取最后一次达到该价的笔端，保留它在原始 K 线上的位置。\[4\]\[8\]

反向段破坏这一段后，才能确认这一段结束，有时还要用到再下一段。\[8\] 另记极值所在时刻、段末时刻和所用证据的最晚时刻。只给四个价格，不能还原这三个时刻。

=== 001.b --- 第三类与中枢
<001b--第三类与中枢>
从给定左端找最早有共同价的连续三段。若前三段没有共同价，就后移一段再试。设起段为 X\[s\]，把三段实区间的交集固定为中枢的核心 \[D,G\]。下沿 D 取三个实低中的最高价，上沿 G 取三个实高中的最低价。两者相等时只交于一价。第 20 课把两条边记作 ZD、ZG，取界简式见附录 A.1。\[2\]\[9\]\[10\]

一段向上走出核心，下一段向下回试。若整段留在上沿以上，就查回试低点能否称为第三类买点，简称三买。向下离开后反弹，查第三类卖点，简称三卖。两案都要三段成枢，再有一离一返。\[1\]\[4\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/third.svg", width: 99.0%))

]
#caption[
#strong[图 3]　买侧从 13 升到 20，回试低点 17 比上沿 16 高一格。卖侧从 17 跌到 10，回试高点 13 比下沿 14 低一格。

]
]
#pagebreak(weak: true)
设离开段为 X\[e\]，紧接的回试段为 X\[q\]，q=e+1。离开段的实区间须与核心相交。用整段的极值检查回试，可以把途中碰边的情形也查出来。\[2\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (14.29%, 34.01%, 34.01%, 17.69%),
    align: (auto,auto,auto,auto,),
    table.header([方向], [离开段], [回试整段留在外面], [点价],),
    table.hline(),
    [三买], [向上，末价高于 G], [实低高于 G], [回试实低],
    [三卖], [向下，末价低于 D], [实高低于 D], [回试实高],
  )]
  , kind: table
  )

]
满足第二栏且实区间与核心相交的段叫作合格离开。WX022 从成枢第三段起，两向一起查，取首次也满足第三栏的合格离开。此时 e 是终段，q 确认这个中枢结束。下一枢从 q 开始找。若第三段就离开，第四段已能确认结束。两案照此接续，只有四段时都不给第三类点。\[2\]\[4\]

两案都只查紧跟离开的这次回试。甲取使中枢结束的那一次，只要段数足够就给点。乙从成枢后的第四段起，上下两个方向各只认第一次合格离开，回试失败也算用过一次。\[4\]\[10\]

=== 001.c --- 第一类与第二类
<001c--第一类与第二类>
第一类买点，简称一买，标在本级下跌结束的转折处。第 21 课把它放在下跌确立后的中枢下方。第 53 课还要求本级背驰。第一类卖点反过来查，取本级上涨结束时中枢上方的顶背驰转折。\[9\]\[11\]\[12\]

新低本身不能证明底背驰。按 WX023，下跌至少有两个同级中枢。把围绕一枢波动的整个价格范围叫作外围，下跌中后一枢的外围最高价低于前一枢的外围最低价。\[13\] 按 WX024 的提议，还得比较进入和离开末枢的两段下跌。离开后价格创新低，向下的力度却比进入时小。顶背驰把方向反过来。外围取哪些段和力度怎样量，仍属上游提案。\[14\]

第 88 课把转折后围绕先前中枢震荡、新走势还未确立的这段时间叫作中阴。第 101 课把一买和二买限在回升的中阴阶段。\[15\] 这个阶段从哪一点起算仍须另定。

设本级下跌在 8 结束，最近同级中枢的下沿为 13，8 处另有本级底背驰。若给定 8 已在回升中阴，8 就是一买。由 8 升到 12，第一次回试从 12 到 9。若两段都已完成，9 仍在这个阶段，且最低价就在末端，9 就是二买。\[9\]\[15\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/turns.svg", width: 100.0%))

]
#caption[
#strong[图 4]　买侧从 8 起先上后下。卖侧从 22 起先下后上。虚线只改变第二段的末价。

]
]
卖侧本级上涨在 22 顶背驰转折，最近中枢上沿为 17。随后跌到 18，反弹到 21，最高价就在反弹的末端。若 22 和 21 都在回落的中阴阶段，22 是一卖，21 是二卖。两案都只数转折后的头两段。第 101 课允许把二买与三买之间的震荡买点也叫二买，两案都不给这种较晚的回试二类名称。\[4\]\[15\]

若只把买侧的 9 换成 7，二买就低于一买。第 101 课允许这种走法，说这时一般有盘整背驰。盘整背驰比较围绕一个中枢的两次同向运动。只给 7 或卖侧的 23，都读不出这种力度关系。\[14\]\[15\] 已有本级背驰转折时，两案仍保留这次回试，不要求另有盘整背驰。\[4\]

小级别背驰有时会引起本级转折，简称小转大。第 53 课允许此时本级没有一类点，仍有二类点。把卖侧 22 处的条件换成已另证小转大、本级没有顶背驰。若阶段不变，反弹到 21 没创新高，两案都给二卖。若到 23，还须有反弹的盘整背驰。按第 44 课，小转大向下转折，最后一个次级别中枢须有三卖，向上转折须有三买。单有这个点推不出本级转折。\[9\]\[12\]\[14\]\[16\]

#pagebreak(weak: true)
=== 001.d --- 74 的两项依据
<001d--74-的两项依据>
第 61 课用四重背驰定位 72。由 72 下到 73，再从 73 反弹到 74，反弹是转折后的第二段。作者把 74 叫作二卖，又把它叫作一个一分钟中枢的三卖。\[1\]\[14\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/order.svg", width: 100.0%))

]
#caption[
#strong[图 5]　横轴数字都是点号。第一行列出作者给 71 指定的中枢，供顺扫时核对。#linebreak()从 72 数到 74 有两段，从 69 数有五段，从 70 数只有四段。

]
]
查三卖时，作者从 69 数。69 到 72 的三段成枢，72 到 73 向下离开，73 到 74 回试。若从 70 数，72 到 73 还在成枢的三段里。作者明确排除了 70 到 73 这个中枢。\[1\]

原句给出了三卖的级别。要查同级重合，还须另证二卖的级别。固定分解后，两项依据必须同时成立，方向、价格和原始位置都相同。\[4\]

== 002 --- 判定
<002--判定>
=== 002.a --- 问项和答复
<002a--问项和答复>
先给一个可能发生转折的位置，价格为 p。第一类问 p 处能否标一买或一卖。第二类问从 p 起，到所给末段为止的这次回试能否标二买或二卖。第三类问从 s 起的中枢，指定的离开段 e 和紧接的回试能否给出所问方向的点。\[4\]\[17\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (13.89%, 86.11%),
    align: (auto,auto,),
    table.header([答复], [在给定分解中已知的事],),
    table.hline(),
    [是], [条件齐备，记点价和位置。缺原始位置时只报点价和取点办法],
    [否], [已有一项足以否定，保持已给事实不变，后续不能使这次回答变成是],
    [待定], [第三类只差紧邻的确认段，能各接一段使回答成为是和否],
    [缺项], [一、二类所需的独立事实不全，填入不同事实可能改答],
  )]
  , kind: table
  )

]
第二类只在给出了至少两个完整部件时发问。第三类只问已经读到 e 的情形，且 e 不早于 s+2。若资料不合题面，先列缺的部件，不把一段没走完的回试当成完整段来判。\[17\]\[18\]

=== 002.b --- 计算次序
<002b--计算次序>
+ 固定快照、级别、左端和价格单位，取已确认的线段及每段的原始笔端。
+ 要查第三类，从左端依次取中枢。每次结束后从确认段接着找，保留各枢的起段和第一次成功的离开。
+ 查一、二类，按转折依据取相应事实。查二类时从 p 起数，先选回试位置，再查阶段。
+ 每个类别分别定位，记下所用证据的最晚时刻。若要查重合，再把两份记录按原始位置对齐。

=== 002.c --- 第三类的判定树
<002c--第三类的判定树>
两案共用一列中枢，乙只多查同向首次。乙若答是，甲也在同一位置答是，待定同理。\[4\]

```text
从本次左端查到所问的 e
├─ s 未入列，或该枢在 e 前已结束 → 否
├─ e 是成枢第三段 → 否
├─ e 未触核、方向不合或末价未越过相应边界 → 否
├─ 乙案，成枢后在 e 前已有同方向的合格离开 → 否
└─ 只查紧接的一段
   ├─ 还没有这段 → 待定
   ├─ 碰边或进入核心 → 否
   └─ 整段留在离开的一侧 → 是，取实低或实高
```

#pagebreak(weak: true)
=== 002.d --- 从 66 算到 74
<002d--从-66-算到-74>
我们沿用第 61 课的点号，另配整数。每相邻两点间算一条已确认线段，高低价都在端点。段号沿用起点号，X\[69\] 从 69 走到 70。数字只供手算，不复原指数或背驰。\[1\]\[19\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (16.67%, 9.26%, 9.26%, 9.26%, 9.26%, 9.26%, 9.26%, 9.26%, 9.26%, 9.26%),
    align: (auto,auto,auto,auto,auto,auto,auto,auto,auto,auto,),
    table.header([点号], [66], [67], [68], [69], [70], [71], [72], [73], [74],),
    table.hline(),
    [假设价], [16], [11], [17], [10], [22], [18], [24], [10], [15],
  )]
  , kind: table
  )

]
从 66 起，前三段走过 \[11,16\]、\[11,17\]、\[10,17\]，交于 \[11,16\]。第三段跌到 10，下一段从 10 升到 22，回到核心又从上沿穿出。随后回落到 18，实低 18 高于上沿 16。两案都在 71 得到三买。

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/bases.svg", width: 100.0%))

]
#caption[
#strong[图 6]　上行从 66 顺扫。中行另从 69 开始，下行从 70 开始。后两行共用下沿 18 和上沿 22。

]
]
第一枢的终段是 X\[69\]，确认段是 X\[70\]。按 WX022，下一枢最早从 X\[70\] 起。它的三段走过 \[18,22\]、\[18,24\]、\[10,24\]，交于 \[18,22\]。第三段跌到 10，第四段反弹只到 15。这个中枢已经结束，少了第五段，两案都不给 74 三卖。\[2\]\[4\]

另从 69 起，前三段换成 \[10,22\]、\[18,22\]、\[18,24\]，交集仍是 \[18,22\]。第三段升到 24，第四段跌到 10，穿过核心。到这里，向下离开已经成立，三卖待定。第五段反弹到 15 就给三卖，改为反弹到 19 则不给。\[19\]

两次都是 X\[72\] 离开，X\[73\] 回试。从 69 数，回试是第五段，从 70 数是第四段。即使已知核心的边界和 74 的准确价格，仍须给出起段。只要 X\[70\] 仍确认 71 的三买，下一枢就不能从 X\[69\] 起。

只看其余条件都满足、单缺回试而答待定的题。保持已有段不动，原价和续价都取精确的有限小数。下离末价 b 低于 D，反弹到两者的中点，整段都在 D 以下，反弹到 D 则碰边。上离改从 b 向 G 回落。续段的极值都取在两端，每题就都有是、否两条续路。若只许整数价，相差一格就没有中间价。原始行情也未必能生成这些段。\[4\]\[17\]\[18\]

#pagebreak(weak: true)
=== 002.e --- 转折与回试的条件
<002e--转折与回试的条件>
从 72 数到 74 有两段，24→10→15。若另证本级上涨在 24 顶背驰结束，最近同级枢上沿为 22，反弹到 15 时仍在回落中阴，两案都给二卖。同枢能否兼作两项依据，另验。\[4\]\[19\]

本级走势在 p 以前的方向和在 p 是否结束，分作 T 和 E。#linebreak()K 由第二段算出，其他项由题目另给，未给的留空。\[4\]\[17\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (10.42%, 44.79%, 44.79%),
    align: (auto,auto,auto,),
    table.header([记号], [买向], [卖向],),
    table.hline(),
    [T], [p 前已有下跌], [p 前已有上涨],
    [E], [下跌在 p 结束], [上涨在 p 结束],
    [O], [p 低于最近同级中枢的 D], [p 高于最近同级中枢的 G],
    [V], [p 有本级底背驰], [p 有本级顶背驰],
    [C], [小级别在 p 引起本级向上转折], [小级别在 p 引起本级向下转折],
    [K], [第二段实低不低于 p], [第二段实高不高于 p],
    [W], [回落有相应盘整背驰], [反弹有相应盘整背驰],
    [F], [所问点在回升的中阴阶段], [所问点在回落的中阴阶段],
  )]
  , kind: table
  )

]
T、E、O、V 同时为真，记为 R。查一类，须有 R 和 p 处的 F。查二类，买向从 p 先上后下，卖向先下后上，恰好两段。先选回试位置，再取该处的 F。

查二买，甲按第 21 课取回试实低，乙按第 101 课取回试末端。\[11\]\[15\] 设 8 处有 R，从 8 升到 20，回试先到 17 再收在 18。两案都用 17 查 K。原题 S09 给两案的 F 都为真，甲在 17 答是，乙在 18 也答是。\[19\] 若到 17 尚在回升中阴，到 18 已过，须分别给出阶段。问甲时 F 为真，仍答是。问乙时 F 为假，改答否。

只要回试点的 F 成立，有 R 就够了。另两种转折都须 K 或 W 至少有一项成立。两案都接受小转大 C，不另要求 T 和 E。乙还接受 T 和 E 都为真的转折。

设下跌在 8 结束，既无本级底背驰，也没有小转大。随后走 8→15→9，第二段实低为 9，仍在回升中阴。9 没破 8，乙答二买，甲答否。若小转大改为未知，甲报缺项，乙仍答是。\[19\]

=== 002.f --- 伪代码
<002f--伪代码>
已知没有某种背驰，记假。没有资料，记未知。“且”有假即假，全真才真。“或”有真即真，全假才假。余下的记未知。一、二类最终为真答是，为假答否，未知报缺项。\[4\]\[17\]

```text
第三类，给定左端和方案，各合法问项预设为否
    从左端找最早三段交集，若找不到则结束查找
    固定起段 s 和核心，清空两个方向的离开记录
    从 s+2 逐段取 e
        若未触核或未沿本段方向出界，继续
        依上行或下行取买向或卖向
        可命名 ← e ≥ s+3 且 〔甲案 或 该方向未记录〕
        若 e ≥ s+3，记下这个方向试过一次
        若没有下一段
            若可命名，登记本题待定
            停止
        若下一段碰边或进入核心，继续循环，下一次查 e+1
        若可命名，登记是，取下一段实低或实高及最后一次所在位置
        把左端移到 e+1，回到找交集的一步
```

```text
一、二类，给定 p、方向、段和事实
    R ← T 且 E 且 O 且 V
    若问一类，返回 p 处的 F 且 R 的答复，成立时点价为 p
    若段数不等于二或方向次序不合，答否并返回
    先定位，甲取第二段买向实低或卖向实高的末次位置，乙取第二段末端
    取该位置的 F，用第二段实低或实高求 K
    甲用 C，乙用 C 或 〔T 且 E〕，记作 U
    按 F 且 〔R 或 〔U 且 〔K 或 W〕〕〕 作答，若是则报该位置和点价
```

#pagebreak(weak: true)
== 003 --- 两处限制
<003--两处限制>
=== 003.a --- 第一次与触边
<003a--第一次与触边>
图 3 的买侧从 13 升到 20，若先回落到 15，第一次回试就已进入 \[13,16\]。再升到 22，第二次回试只到 18。甲在 18 给三买，乙已经用掉第一次上离，两次都不给。#linebreak()把 18 借给从 13 到 20 的那次离开，两案都不允许。\[4\]\[19\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/retry.svg", width: 100.0%))

]
#caption[
#strong[图 7]　15 留在核心内。18 是第二次上离后的首次回试低点。

]
]
第 20 课要求第一次，未在这句话里说清从哪次离开算起。该课的“不跌破”和“不升破”按字面还容得下等号。第 21 课说不触及，所指的是二买和三买重合的情形。\[10\]\[11\] 两案把触边都算作返回。第 54 课有一处能把触边和段数分开核对的例子。\[20\]\[21\]

按 WX043 给第 54 课配的整数，从 g₀ 走 25→16→21→11，三段交于 \[16,21\]。若从 11 反弹到 16，g₂ 恰好等于下沿 d₁，作者仍算中枢震荡。再跌到 9，反弹到 13，作者在 g₃ 给三卖。\[20\]\[21\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/touch.svg", width: 100.0%))

]
#caption[
#strong[图 8]　上行的 g₂ 恰等于 16，下行的 g₂ 只到 15。两行都从 g₀ 起数，图中三卖沿用第 54 课的标法。

]
]
若第一次只反弹到 15，作者就在 g₂ 给三卖。问题在于从同一个 g₀ 数，第三段已经向下离开，g₂ 只走完第四段。按第 61 课至少五段的要求，两案都答否。把等号改掉也不能补这一段。若 g₂ 等于 16，第 54 课还允许把首段留在括号外，随后三段只共有价格 16，那是另一种分解。\[1\]\[20\]\[21\]

第 101 课把第三类点和中枢破坏点等同。WX024 对趋势末枢也直接把确认回抽称作第三类点。\[14\]\[15\] 若保留五段的限制，四段已能破坏中枢，却没有第三类点。下节只用 WX024 所需的结束方向和先后次序。

#pagebreak(weak: true)
=== 003.b --- 同一中枢的结束方向
<003b--同一中枢的结束方向>
第 21 课把二三买重合放在这样一条路上。一买后，第一段直接上破原下跌的最后一个中枢，第二段回试不触及这个中枢。\[11\] 若一买和三买还要用同一个末枢、同一分解和 WX024 的趋势背驰条件，这个中枢就得结束两次。

按 WX024 的下跌情形，末枢先向下结束，紧接的反弹整段低于下沿，底背驰的新低还要在这次反弹结束以后。若一买后的回试又要确认这个末枢向上结束，WX022 已在先前那次确认后转去找下一枢。卖侧交换上下，限制相同。\[2\]\[14\]

WX046 的 E7 假定 8 是底背驰点。原序列中 16→13→8 连续两段下行，不能直接送入要求方向交替的线段程序。\[22\] 为单查结束方向，我们另在 13 和 8 之间加一个 15，得到下列构造。\[23\]

`30→22→27→24→26→18→21→12→16→13→15→8→20→17`

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/sequence.svg", width: 100.0%))

]
#caption[
#strong[图 9]　上行列出底背驰所需的先后。下行从 8 升到 20，穿过核心，再回落到 17，只能确认这个中枢向上结束。

]
]
两枢依次为 \[24,27\] 和 \[13,16\]。图中只画第二枢。价格从 15 跌到 8，下一段升到 20，已回到核心并向上穿出。回落到 17，才确认这个中枢向上结束。若另给 8 处的本级底背驰转折及 17 处的回升中阴，17 可分别答成二买和三买。若要从同一个末枢生成那份底背驰证据，就缺了先前的向下结束。\[14\]\[23\]

二买低于一买时，原来的一买能否保留还取决于所读时刻。若从一买到这个新低还没有形成新中枢，WX024 会撤销原来那一个底背驰，重新比较力度。第 101 课仍允许把较低的点叫作二买。\[14\]\[15\] 一买所据的是哪个时刻的判断，必须随同二买保留。这两处限制来自项目提案合用的条件，不能据此排除原课的重合或低破。

== 004 --- 检验
<004--检验>
=== 004.a --- 例题与原文
<004a--例题与原文>
两位读者各读十课公开的 1,270 句正文和答复，合得 731 张卡。至少一人认为是定义或实例的有 328 句。两份题册保留各句的出处和所缺资料，数值题直接引用其中 21 句。\[24\]

一人按规则编程，另一人按步骤编程。两份程序对同案的 80 题答复全同。55 题有明确对照，两案各合 54。失配的 H74a 要从 66 顺扫时也把 74 归给 69 起的中枢。作者指定了归属，从 66 顺扫到底是我们加的条件。22 题允许多种读法，9 题两案异答。余下 3 题只查转折在核心边上或里面的情形。\[19\]\[25\]

另两人逐句审查，复判后共同认定与甲冲突的有 27 句，与乙冲突的有 24 句。每案另有三句仅一人判冲突，一句仅一人认为规则把待验的主张当成了定义。第 53 课说一类点“就是该级别的背驰点”，单有本级背驰是否足够，两人仍有分歧。\[12\]\[24\]

两案均未过关。为演练最后一步，另请两人按甲案审第 14 课封存的 198 句作者文字，含日评 30 句、回复栏 168 句。两人同判 196 句，其中 179 句都判在题外。\[3\]\[24\]

在 10,000 条随机整数段链上，从空链逐段加入，得到 170,429 张快照。每案问了 19,130,298 次第三类。甲有 49,766 次待定，乙有 24,402 次。每次换两条续路，都能分别得到是和否。已有段不动，原来答是或否的题没有一次改答。同案两份程序全合，两案的末表有 6,106 条链不同，计入待定。\[25\]

#pagebreak(weak: true)
=== 004.b --- 同价点的归属
<004b--同价点的归属>
豆粕 15 分钟行情共 10,060 根 K 线。强笔的两端分型中心至少相差 4 个合并单元，弱笔至少 3 个。强线段的末价还须沿段方向越过首笔末价，弱线段免此项。\[7\]\[8\] 四种组合各算同一份行情，共得 43 个中枢。表中先笔后段，买卖只计已判是的第三类。\[25\]\[26\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (18.03%, 8.58%, 15.88%, 10.3%, 10.3%, 10.3%, 10.3%, 16.31%),
    align: (auto,right,right,right,right,right,right,right,),
    table.header([笔、线段], [段数], [中枢结束], [甲买], [甲卖], [乙买], [乙卖], [每案待定],),
    table.hline(),
    [强、强], [53], [8], [5], [2], [4], [0], [0],
    [强、弱], [57], [8], [5], [2], [2], [0], [0],
    [弱、强], [79], [11], [6], [3], [2], [3], [1],
    [弱、弱], [89], [14], [6], [5], [2], [4], [0],
    [合计], [278], [41], [22], [12], [10], [7], [1],
  )]
  , kind: table
  )

]
41 次结束中有 7 次只有四段，甲余 34 个点。再扣去成枢后已有同向合格离开的 17 次，乙余 17 个。弱笔强段档的最后四段走 3100→3039→3097→3055→3230，核心 \[3055,3097\]。若下一段实低为 3100，两案都给三买，若为 3097，两案都不给。\[25\]

强笔强段档有一段从 2953 回落到 2820。按 WX022，从 X\[4\] 起成枢，核心 \[2616,2655\]。改用 WX043 的中枢 B 案，从 X\[5\] 起成枢，核心 \[2613,2655\]。回试的低点和上沿都没动，下沿却差了 3。\[2\]\[21\]\[27\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/market.svg", width: 100.0%))

]
#caption[
#strong[图 10]　原始行从 0 计，行 1607 的 2820 落在两种核心的上方。#linebreak()细竖线是原始高低价，细折线连笔端，粗线连线段两端。

]
]
WX043 的中枢 B 案用成枢后第一段完全不碰核心的线段确认结束。触及核心的后续段成对纳入，最后一个成员与下一枢之间至少隔一段。\[21\] 这里换的是中枢的取法，甲乙两案仍只用 WX022。

只为比较归属，我们把两列中枢的每次结束都列出，不筛五段或首次。确认段在核心上方记买向，在下方记卖向。WX022 有 41 次，WX043 的 B 案有 36 次。按同档、同确认段、同向、同极值配到 35 对。再要求上下沿相同，余 27 对。连起段也相同的只有 20 对。\[27\]

若准许下一枢从终段 e 开始找，图 6 就能在一列里同时给出 71 和 74。另用这条接续办法重算四档，甲原有 34 个回试位置全保留，新增 4 个。34 个中只有 1 个保留原起段。乙原有 17 个，留 7 个，新增 5 个。这是改动上游的对照，未改原来的两案。\[28\]

#pagebreak(weak: true)
=== 004.c --- 逐根重算
<004c--逐根重算>
把同样的行情每次多给一根，笔和线段可以重选。强笔强段档读到 8,199 根时，X\[41\] 从 3204 走到 2933。它的最低笔端早在行 7980 就到过 2823。两案都在这一行标三买，末端却在行 8145，所据证据最晚到行 8198。\[26\]\[29\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/interior.svg", width: 96.0%))

]
#caption[
#strong[图 11]　同一条回试段的实低 2823 比末价 2933 低 110。只连线段的两端，会把三买移到后面。

]
]
弱笔弱段档从行 8008 的 3000 开始回试。读到 8,110 根时，X\[66\] 止于行 8060 的 2958。读到 8,199 根，回试延长到行 8145 的 2933。读到 8,250 根，程序又把 X\[66\] 的末端放回 2958。#linebreak()2933 仍在图上，已经属于 X\[67\]。\[29\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/changed.svg", width: 96.0%))

]
#caption[
#strong[图 12]　每行各算一次。第一行回试尚未确认。后面三行的核心都为 \[2823,2847\]，粗线所含的笔换了。

]
]
再查 002.d 所需的中间价。读到 6,650 根时，两档弱笔的最后一段都从 2803 跌到 2735，核心下沿为 2736。若接一段反弹到 2735.5，可以给三卖。若只许整数，反弹至少到 2736，这次三卖已经可以排除。\[25\]

#pagebreak(weak: true)
在四档共 40,240 次重算中，用档位、方向、原始极值行和价格认同一个标记。撤下后重现另记一次。甲出现 39 次、撤下 5 次，乙出现 21 次、撤下 4 次。每次撤下都能查到原来的线段已改或已不在表内。甲最后留下的 34 个点中有 21 个，乙的 17 个点中有 11 个，第一次见到标记早于终表所列的最晚证据行。\[25\]\[29\]

再查图 10 中原始行 1607 的 2820。读完 1,811 根，强笔强段档只有 X\[0\] 至 X\[8\]，三买待定。再读一根，X\[9\] 已确认，两案才标出三买。表中末行时刻用 UTC。\[26\]\[29\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (16.76%, 30.64%, 19.08%, 14.45%, 19.08%),
    align: (right,auto,right,right,right,),
    table.header([输入根数], [末行时刻], [已确认段数], [三买价], [最晚证据行],),
    table.hline(),
    [1,811], [2025-02-25 14:00], [9], [未见], [未见],
    [1,812], [2025-02-25 14:15], [11], [2820], [1811],
    [1,813], [2025-02-25 14:30], [11], [2820], [1812],
    [1,814], [2025-02-25 14:45], [11], [2820], [1812],
    [1,815], [2025-02-26 01:00], [11], [2820], [1814],
    [10,060], [2026-08-19 06:45], [53], [2820], [1814],
  )]
  , kind: table
  )

]
最初确认这段所用的后续笔端在行 1809，右邻到行 1811。后来所用的笔端换到行 1813，右邻到行 1814。三买的位置始终在行 1607。只保留终表，不能从行 1814 倒推出这个标记第一次出现的时刻。\[29\]

== 005 --- 待决的取舍
<005--待决的取舍>
我们给一个买卖点留两份记录。位置记级别、方向、类别、原始行和点价。依据记分解、所据的转折或中枢、第一次认出这个点的时刻及当时用到的证据。若从一个左端顺扫，须决定前一枢的终段能否兼作下一枢的起段。若每个左端都单独试一遍，即使至少要有五段，#linebreak()四档 42 个回试位置中仍有 39 个能找到不止一个起段。\[27\]

第三类还须裁定至少要四段还是五段，能否触边，首次从何处算起。若每个中枢在同一列里只结束一次，二三重合还须说明两份依据怎样同时产生。从行情定位第一、二类，仍缺独立的阶段、转折和背驰判据。现有试验程序能在指定段链上复算第三类，给出相应事实后也能判一、二类。

== 附录 A --- 原文与原图
<附录-a--原文与原图>
=== A.1 --- 转折和回试
<a1--转折和回试>
十课内的行号沿用本地整理本。第 44、54、88 课另作对照，不计入十课。#linebreak()短引只标出会改变判断的字句。\[9\]\[24\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (24.51%, 39.22%, 36.27%),
    align: (auto,auto,auto,),
    table.header([位置], [原句中的字样], [要核对的条件],),
    table.hline(),
    [第 17 课第 67 行，第 21 课第 38 行], [“第一次次级别回调制造的低点”、“第二段次级别走势低点”], [从转折起数，取回试低点 \[9\]\[11\]],
    [第 20 课第 74、76 行], [“低点不跌破ZG”、“高点不升破ZD”、“必须是第一次”], [触边和首次的起算 \[10\]],
    [第 53 课第 30 行], [“如果不创新高或盘整背驰”、“没有该级别的第一类买卖点”], [小转大时的二卖和反向的二买 \[12\]],
    [第 101 课第 22、24、34、44 行], [“第三类买卖点就是中枢破坏点”、“结束点”、“一般”、“中阴状态”], [中枢结束、回试位置和阶段 \[15\]],
  )]
  , kind: table
  )

]
第 20 课把三段的交集简写成首尾两段的交集。若高低价都在端点，第一、三段同向，首尾共有的价格必落在中间一段的两端之间。若段内另有极值，省去中间一段就可能改答。下表 X\[0\] 先到 10，末价 8。\[10\]\[24\]

#block(breakable: false, width: 100%)[
#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (18.37%, 13.61%, 13.61%, 13.61%, 13.61%, 13.61%, 13.61%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([段号], [X\[0\]], [X\[1\]], [X\[2\]], [X\[3\]], [X\[4\]], [X\[5\]],),
    table.hline(),
    [两端], [0→8], [8→4], [4→10], [10→8], [8→12], [12→9],
    [实区间], [\[0,10\]], [\[4,8\]], [\[4,10\]], [\[8,10\]], [\[8,12\]], [\[9,12\]],
  )]
  , kind: table
  )

]
前三段交于 \[4,8\]，只取首尾得 \[4,10\]。第五段从 8 升到 12，第六段回到 9。按前者有三买，按后者已回到核心。四档实图的 43 个中枢中，有 3 个用两种办法得出不同边界，未改变两案的第三类点。\[25\]

第 53 课第 30 行解释小级别背驰时，本地整理本作“并未触及”，署名网页作“并触及”。两处相差一个否定字。本轮不靠这句定案。小转大时本级可以没有一类点，另见同段末句。\[12\]\[24\]

#pagebreak(weak: true)
=== A.2 --- 第 61 课原图
<a2--第-61-课原图>
第 40 行把 71 指给 66 至 69 的一分钟中枢，第 56 行把 74 指给 69 至 72，明确排除 70 至 73。第 58 行的正文说二卖和三卖重合。点号的次序取自原课，图 6 的整数由我们另给。\[1\]\[9\]

#block(breakable: false, above: 4pt, below: 6pt)[
#align(center)[
#box(image("/artifacts/mas/define-buysellpoint/writing/memoWX_050_Chan_buysellpoint/lesson061-image001.jpg", width: 100.0%))

]
#caption[
#strong[图 13]　第 61 课整理本原图，69 至 74 在右上方。图上点号供对照，未从图上量取成交价或确认时刻。

]
]
原图的标注也需要核查。第 64 行所附图对 71 附近能否按笔成段另有疑问。本文在整数例中把相邻点之间各当一段，不能据此断定原图按 WX030 也会选出这些段。\[8\]\[9\]\[24\]

== 附录 B --- 代码边界
<附录-b--代码边界>
笔距按合并后的 K 线编号算。两端分型都取中间那个单元的位置。这里用 WX029 的笔和 WX030 的 XD030-E 线段，强弱档只改变 004.b 所列的门槛。\[7\]\[8\]

2026 年 12 月 24 日核对。TDS 的中枢扫描器从成枢第三段试离开，紧邻一段确认后从该段重启。表结构为买卖点留有字段。本次两案的判断程序只在试验目录中。\[25\]\[30\]

WX025 所引 CC 快照与补查件能查到信号字段、通知和显示。所核七份文件没有给出从价格判三类点的完整分支。这个结论只及所列快照。\[9\]\[31\]

#pagebreak(weak: true)
#set text(size: 10.1pt)
#set par(justify: false, leading: 0.58em, spacing: 0.62em)
== References
<references>
#block(breakable: false, above: 6pt, below: 6pt)[
\[1\] 缠中说禅．#link("https://blog.sina.com.cn/s/blog_486e105c01000b9n.html")[第 61 课，区间套定位标准图解]．#link("../../references/chan_theory/061.md#L40-L64")[整理本，第 40、56、58、64 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[2\] #link("memoWX_022_Chan_zhongshu.md")[WX022，中枢，001 与 002]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[3\] #link("memoWX_041_howToDefineAConcept.md")[WX041，定义程序，001 至 005]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[4\] WX050．#link("../../artifacts/mas/define-buysellpoint/candidates/A-rule.md")[甲案规则]及#link("../../artifacts/mas/define-buysellpoint/candidates/A-test.md")[检验步骤]，#link("../../artifacts/mas/define-buysellpoint/candidates/B-rule.md")[乙案规则]及#link("../../artifacts/mas/define-buysellpoint/candidates/B-test.md")[检验步骤]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[5\] #link("memoWX_020_Chan_bi.md")[WX020，笔]．#link("memoWX_026_MergedKlineFamily.md")[WX026，合并 K 线]．#link("memoWX_027_fenxingFamily.md")[WX027，分型]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[6\] #link("memoWX_021_Chan_xianduan.md")[WX021，线段及其确认]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[7\] #link("memoWX_029_Chan_bi.md")[WX029，笔的规格]．#link("memoWX_028_biFamily.md")[WX028，笔的实现与校验]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[8\] #link("memoWX_030_Chan_xianduan.md")[WX030，线段，XD030-E]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[9\] #link("memoWX_025_Chan_buysellpoint.md")[WX025，买卖点原文与原图，附录 A、B]．#link("../../references/chan_theory/017.md#L67")[第 17 课，第 67 行]．#link("../../references/chan_theory/018.md#L64")[第 18 课，第 64 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[10\] 缠中说禅．#link("https://blog.sina.com.cn/s/blog_486e105c010007zw.html")[第 20 课，走势中枢级别扩张及第三类买卖点]．#link("../../references/chan_theory/020.md#L66-L76")[整理本，第 66 至 76 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[11\] 缠中说禅．#link("https://blog.sina.com.cn/s/blog_486e105c0100082x.html")[第 21 课，买卖点分析的完备性]．#link("../../references/chan_theory/021.md#L24-L40")[整理本，第 24 至 40 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[12\] 缠中说禅．#link("https://blog.sina.com.cn/s/blog_486e105c01000aqw.html")[第 53 课，三类买卖点的再分辨]．#link("../../references/chan_theory/053.md#L20-L34")[整理本，第 20 至 34 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[13\] #link("memoWX_023_Chan_zoushi.md")[WX023，走势，版本零]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[14\] #link("memoWX_024_Chan_beichi.md")[WX024，背驰，001 及附录 A.7、A.11、A.14、A.16]．#link("../../references/chan_theory/044.md#L28-L34")[第 44 课，第 28 至 34 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[15\] 缠中说禅．#link("https://blog.sina.com.cn/s/blog_486e105c01008l97.html")[第 101 课，答疑 1]．#link("../../references/chan_theory/101.md#L20-L44")[整理本，第 20 至 44 行]．#link("../../references/chan_theory/088.md#L26-L54")[第 88 课，中阴与新的走势，第 26 至 54 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[16\] #link("memoKWX_013_Chan_buysellpoint.md")[KWX013，买卖点与小转大]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[17\] WX050．#link("../../artifacts/mas/define-buysellpoint/query.md")[题面及事实的取值]．#link("../../artifacts/mas/define-buysellpoint/ground.md")[上游约定]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[18\] #link("memoWX_040_definitionAboutDefinition_CN.md")[WX040，定义的五个条件]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[19\] WX050．#link("../../artifacts/mas/define-buysellpoint/cases.csv")[冻结的 80 题]．#link("../../artifacts/mas/define-buysellpoint/trials/outcomes.csv")[逐题结果]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[20\] 缠中说禅．#link("../../references/chan_theory/054.md#L31")[第 54 课，从 g₀ 数起的例子，第 31 行]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[21\] #link("memoWX_043_Chan_zhongshu.md")[WX043，中枢，001.b、002.d 及附录 A.4]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[22\] #link("memoWX_046_Chan_buysellpoint.md")[WX046，买卖点，001.g 及 E7]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[23\] WX050．#link("../../artifacts/mas/define-buysellpoint/trials/diagnostics.py")[构造例和旧序列的复算]．#link("../../artifacts/mas/define-buysellpoint/trials/diagnostics.json")[输出]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[24\] WX050．#link("../../artifacts/mas/define-buysellpoint/reading/join.md")[读卡并集]．#link("../../artifacts/mas/define-buysellpoint/trials/text/checks/report.md")[原文互审]．#link("../../artifacts/mas/define-buysellpoint/trials/casebook.md")[题册对照]．#link("../../artifacts/mas/define-buysellpoint/attribution.md")[署名及异文]．#link("../../artifacts/mas/define-buysellpoint/README.md")[试跑记录]及#link("../../artifacts/mas/define-buysellpoint/sheet.md")[试跑单]．#link("../../artifacts/mas/define-buysellpoint/trials/seal/checks/report.md")[试封]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[25\] WX050．#link("../../artifacts/mas/define-buysellpoint/trials/data.md")[数据核验及复算入口]．#link("../../artifacts/mas/define-buysellpoint/trials/verify.py")[程序对照]．#link("../../artifacts/mas/define-buysellpoint/trials/verification.json")[逐项统计]．#link("../../artifacts/mas/define-buysellpoint/trials/prices.json")[可用价位]．#link("../../artifacts/mas/define-buysellpoint/trials/bounds.json")[取界对照]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[26\] #link("../../references/proj009data/dce-kqm-m-15m.csv")[WX022，豆粕原始数据]．#link("../../artifacts/mas/define-buysellpoint/inputs/README.md")[四档的选段与逐根复算]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[27\] WX050．#link("../../artifacts/mas/define-buysellpoint/trials/matched.csv")[WX022 与 WX043 对到的 35 处]．#link("../../artifacts/mas/define-buysellpoint/trials/ownership.json")[逐一起算的归属]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[28\] WX050．#link("../../artifacts/mas/define-buysellpoint/trials/restart.py")[终段与确认段接续的对照]．#link("../../artifacts/mas/define-buysellpoint/trials/restart.json")[分档结果]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[29\] WX050．#link("../../artifacts/mas/define-buysellpoint/trials/label-events.csv")[逐次出现和撤下]．#link("../../artifacts/mas/define-buysellpoint/trials/labels-final.csv")[终表与首见]．#link("../../artifacts/mas/define-buysellpoint/trials/trace.json")[原始笔端和证据]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[30\] TDS．#link("../../src/chanlab/algo/_zhongshu_scan.py#L164-L256")[中枢扫描器]．#link("../../src/chanlab/algo/chan_table.py#L59-L61")[表字段]

]
#v(6pt)
#block(breakable: false, above: 6pt, below: 6pt)[
\[31\] CC 版本 374268381a3e．#link("../../references/cc_algo/local_snapshot/374268381a3e/manifest.json")[快照清单]．#link("../../references/cc_algo/recheck_signal_boundary/374268381a3e/manifest.json")[补查清单]

]
#v(6pt)
