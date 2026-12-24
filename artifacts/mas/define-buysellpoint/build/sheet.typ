#let ink = rgb("#19344b")
#let accent = rgb("#006c70")
#let rule = rgb("#b8c9ce")
#let cinnamon = rgb("#89471e")
#let han = ("PingFang SC", "Heiti SC")
#let book = ("Times New Roman", "Songti SC", "PingFang SC")
#set document(date: none, title: "买卖点　十课试跑单", author: "TDS · WX050")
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
    TDS   WX050   试跑记录　未签署 #h(1fr) #counter(page).display("1 / 1", both: true)
  ])
#set text(font: book, size: 11.6pt, lang: "zh", region: "cn", fill: rgb("#132536"))
#set par(justify: true, leading: 0.73em, spacing: 1.25em)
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
#show table: set text(size: 11.5pt)
#show table: set par(justify:false, leading: 0.55em)
#show table.cell.where(y: 0): set text(font: han, weight: "medium", fill: ink)
#set table(inset: (x: 5pt,y: 8.25pt), stroke: (x: none, y: 0.33pt + rule), fill: (_, y) => if y == 0 { rgb("#dfedef") } else if calc.even(y) { rgb("#f5f8f9") })
#set enum(spacing: 0.52em)
#set list(spacing: 0.52em)
#let caption(body) = block(width: 100%, above: 4pt, below: 5pt)[
    #set text(font: han, size: 9pt, fill: ink)
    #set par(justify: false, leading: 0.57em)
    #body
]

= 买卖点　十课试跑单
<买卖点-十课试跑单>
#strong[2026-12-24　保管人汇录　两案均未通过第七步，未定稿、未签署。] #link("../../../docs/memo/memoWX_041_howToDefineAConcept.md")[WX041 §005] 只演练一轮。第八步用条文较少的原甲案试封，不选胜，结果不得用于签署。

#strong[#link("frame.md")[题域]]　买卖点是结构中的价格位置。固定快照、级别、分解与左端，逐向逐类问指定转折或回试，分别核点价、原始位置及确认时刻，才能问二、三类是否重合。#link("senses.md")[均线法、借称及操作另列]。

#figure(
  align(center)[#table(
    columns: (23.91%, 76.09%),
    align: (center,left,),
    table.header([规则、原句及自选项], [定位和检验],),
    table.hline(),
    [#link("candidates/A-rule.md")[甲 1--13] · #link("candidates/A-test.md")[步骤]], [1--2 取回试实极值，同价取末次。3--5 查首次成功离返。6--13 查阶段和转折，二类常规转折外另收小转大。],
    [#link("candidates/B-rule.md")[乙 1--22] · #link("candidates/B-test.md")[步骤]], [1--13 二类还收本级趋势结束，取回试末价。14--21 只认成枢后该向首次合格离开，回试失败也计。22 核同位。],
    [#link("query.md")[共同题面] · #link("cards.csv")[依据卡]], [一类须中阴内、同级趋势在枢外背驰结束。二类查中阴内首次完整回试，例外另须未破前极值或有盘背。三类至少五段，紧接回试须全在核外，取实极值。],
  )]
  , kind: table
  )

#strong[#link("cases.csv")[正反例]]　18→12→16→13→20，枢为 \[13,16\]。回至 17 是三买，至 15 否，末段未给待定（T01、T04、T08）。条件题缺必要事实另报缺项。#strong[删条]　#link("candidates/cut.md")[逐条手核] · #link("trials/effects.csv")[程序变答表] · #link("trials/witnesses.json")[见证]。

#figure(
  align(center)[#table(
    columns: (14.29%, 85.71%),
    align: (center,left,),
    table.header([五项条件], [本轮证据与缺口],),
    table.hline(),
    [有据], [#link("ground.md")[上游 1--4]供已确认段与枢列。5--6 暂拟，背驰、阶段、小转大及跨层同源仍缺独立算法。],
    [明确], [#link("trials/data.md")[两路程序]同案同答，无沉默。触边、首次、点价及同列归属#link("decisions.md")[未裁]。],
    [只命名], [#link("claims.md")[P1--P10]另验。L17:535-2 是否吞入 P7 的特例仍有#link("trials/text/checks/split.csv")[分歧]。],
    [忠实], [#link("trials/outcomes.csv")[明确题]各合 54/55。H74a 要在同列兼容 71 与 74，从确认段重启会漏 69 起枢。另起左端不补原题。],
    [可检验], [万条随机链与四档实图固定段前缀未见旧是、否变答，待定均有两种有限小数续路。逐根重算甲 7、乙 5 次变化均涉#link("trials/rewrites.csv")[上游改段]。],
  )]
  , kind: table
  )

#strong[#link("trials/text/checks/report.md")[公开卷]]　每案 1,270 句，左、右判题外 925、962。甲乙原判词差 70、69，复判后各余 4 项需裁，另有 49、48 项只计数。共同冲突甲 27、乙 24，各另有单侧冲突 3、吞句 1。#link("trials/text/checks/pending.csv")[未决]共 59 项，含#link("trials/text/checks/inherited-pending.csv")[继承意见]18 项。

#strong[#link("trials/seal/checks/report.md")[第 14 课留卷已用]]　#link("trials/review/report.md")[新人复述及五题]未见漏条，第 3、4 题二卖缺阶段。两席各审 198 句，含日评 30、回复栏 168。题外 179、181，相容 18、16，支持各 1。两处异判只计数，无新增行动意见。

#strong[正式试验另开]　排除本次十课，除保管人、裁判外全部换人。若正式试验也遇到两案均未过关，才由该次裁判处理争点、该次提案者修订后回第六步。
