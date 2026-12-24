#let horizontalrule = line(start: (25%,0%), end: (75%,0%))

#show terms.item: it => block(breakable: false)[
  #text(weight: "bold")[#it.term]
  #block(inset: (left: 1.5em, top: -0.4em))[#it.description]
]

#set table(
  inset: 6pt,
  stroke: none
)

#show figure.where(
  kind: table
): set figure.caption(position: top)

#show figure.where(
  kind: image
): set figure.caption(position: bottom)

#let content-to-string(content) = {
  if content.has("text") {
    content.text
  } else if content.has("children") {
    content.children.map(content-to-string).join("")
  } else if content.has("body") {
    content-to-string(content.body)
  } else if content == [ ] {
    " "
  }
}
#let conf(
  title: none,
  subtitle: none,
  authors: (),
  keywords: (),
  date: none,
  abstract-title: none,
  abstract: none,
  thanks: none,
  cols: 1,
  margin: (x: 1.25in, y: 1.25in),
  paper: "us-letter",
  lang: "en",
  region: "US",
  font: none,
  fontsize: 11pt,
  mathfont: none,
  codefont: none,
  linestretch: 1,
  sectionnumbering: none,
  linkcolor: none,
  citecolor: none,
  filecolor: none,
  pagenumbering: "1",
  doc,
) = {
  set document(
    title: title,
    keywords: keywords,
  )
  set document(
      author: authors.map(author => content-to-string(author.name)).join(", ", last: " & "),
  ) if authors != none and authors != ()
  set page(
    paper: paper, header: [#set text(size: 8pt, fill: rgb("#527585"))
WX 049    /    走势 #h(1fr) TDS    ·    研究提案
#line(length: 100%, stroke: 0.45pt + rgb("#8dabad"))],
    margin: margin,
    numbering: pagenumbering,
    columns: cols
  )

  set par(
    justify: true,
    leading: linestretch * 0.65em
  )
  set text(lang: lang,
           region: region,
           size: fontsize)

  set text(font: font) if font != none
  show math.equation: set text(font: mathfont) if mathfont != none
  show raw: set text(font: codefont) if codefont != none

  set heading(numbering: sectionnumbering)

  show link: set text(fill: rgb(content-to-string(linkcolor))) if linkcolor != none
  show ref: set text(fill: rgb(content-to-string(citecolor))) if citecolor != none
  show link: this => {
    if filecolor != none and type(this.dest) == label {
      text(this, fill: rgb(content-to-string(filecolor)))
    } else {
      text(this)
    }
  }

  block(below: 1em, width: 100%)[
    #if title != none {
      align(center, block[
          #text(weight: "bold", size: 1.5em, hyphenate: false)[#title #if thanks != none {
              footnote(thanks, numbering: "*")
              counter(footnote).update(n => n - 1)
            }]
          #(
            if subtitle != none {
              parbreak()
              text(weight: "bold", size: 1.25em, hyphenate: false)[#subtitle]
            }
           )])
    }

    #if authors != none and authors != [] {
      let count = authors.len()
      let ncols = calc.min(count, 3)
      grid(
        columns: (1fr,) * ncols,
        row-gutter: 1.5em,
        ..authors.map(author => align(center)[
          #author.name \
          #author.affiliation \
          #author.email
        ])
      )
    }

    #if date != none {
      align(center)[#block(inset: 1em)[
          #date
        ]]
    }

    #if abstract != none {
      block(inset: 2em)[
        #text(weight: "semibold")[#abstract-title] #h(1em) #abstract
      ]
    }
  ]

  doc
}
#show: doc => conf(
  abstract-title: [Abstract],
  paper: "a4",
  margin: (x: 22mm, y: 20mm),
  pagenumbering: "1",
  cols: 1,
  doc,
)

#set text(font: ("Times New Roman", "Liberation Serif", "Songti SC", "PingFang SC", "Noto Serif CJK SC", "WenQuanYi Zen Hei"), size: 11pt, lang: "zh", region: "cn")
#set par(justify: false, leading: 0.8em)
#set heading(numbering: none)
#set text(fill: rgb("#19303f"))
#show heading: set text(font: ("Helvetica Neue", "PingFang SC", "Heiti SC"), fill: rgb("#12485a"))
#show table.cell.where(y: 0): set table.cell(fill: rgb("#e4f1f0"))
#show heading: set block(above: 1.3em, below: 0.7em, sticky: true)
#show figure: set figure(supplement: none)
#show figure.where(kind: table): set block(breakable: true)
#show table: set text(size: 9.5pt)
#show table.cell: set align(left)
#show table.cell.where(y: 0): set text(weight: "bold")
#set table(inset: 5pt, stroke: 0.4pt + rgb("#b8c0ca"))
#show link: set text(fill: rgb("#1f5a99"))
#show raw: set text(font: ("DejaVu Sans Mono", "Noto Sans Mono CJK SC", "Songti SC", "PingFang SC", "WenQuanYi Zen Hei Mono"))


= 走势的类型与分界
<走势的类型与分界>
#box(image("/docs/memo/memoWX_049_Chan_zoushi/Eyegorithm_logo_crop.png", width: 29.0%))

== 000 --- 范围
<000--范围>
用 023 的外围比较三个中枢，前一对上移，后一对下移。把中间一个归给前段，得到上涨接盘整。归给后段，得到盘整接下跌。两种分法用的是同一条价格路径。#strong[给定中枢的归属，可以检验一段走势的类型。只给类型条件，分界仍可能有两个。]

我们沿用 022 的本级中枢和 023 的默认外围，按 041 做十课试跑。\[1\]\[2\]\[3\] 这份提案未经签署。只需会读折线和比较闭区间。

=== 000-a --- 阅读路线
<000-a--阅读路线>
#box(image("/docs/memo/memoWX_049_Chan_zoushi/route.png", width: 98.0%))

从 001 的十条线段找出三个中枢。若已知一段所含的完整清单，按 002 查它与哪一类相容。若只给两端，先按 003 查分界有没有切开中枢。004 把组数减到最少，仍有不同分法并列。005 留下选择分法所缺的条件。

== 001 --- 给定一段
<001--给定一段>
第 17 课把图上走过的行情称为走势。走势有级别。把一个级别的走势分成一段段，每段归入上涨、下跌或盘整，上涨和下跌合称趋势。\[4，761--765、777 行\] 原文给盘整和趋势下定义时都加了“某完成的走势类型”这个条件。\[4，51--53 行\]

580991 从上市到 10 月 23 日走出一段日线下跌。此后又走出一段，暂时只形成一个中枢。作者说这后一段尚未完成。\[4，789 行\] 一个中枢形成后，走势随时可以结束。即使已有两个同向中枢，趋势也可以延伸。\[5，24--26 行\]\[6，42 行\] 我们先指定一段所含的全部中枢，只问这份清单跟哪一类相容。结束另取证据。

以下只在最低一层试验，用同一快照内已确认的线段作部件。取十条首尾相接、方向交替的线段，端点价依次为 `0, 4, 2, 10, 7, 9, 1, 4, 2, 10, 7`。点 0 到点 1 的一段记作 X0，以下类推。点号只表示先后。这里每段的高低只取两端。实图要取段内全部笔的极值。\[1\]

从固定左端起，最早有共同价的连续三段形成一个中枢。三段的交集叫核心，只有一个价也算。从第三段起，若一段触到核心，向上走到核心之上，下一段整段在核心之上，就确认前一段向上离开。向下同理。取第一次这样的离开，从确认段再找下一枢。已有确认段的中枢称为闭合，尚无确认段的称为开放。\[1\]\[6，64 行\]

前三段各走过 0 至 4、2 至 4、2 至 10，共同价为 2 至 4。X2 向上走到 10，X3 最低只到 7，确认 X2 离开。记起段为 s，离开段为 e，确认段为 q。成员包括从 s 到 e 的每一段。

我们去掉离开段，取余下各段的最低价 DD 和最高价 GG，称闭区间 `[DD, GG]` 为外围。这是 023 的默认选择。\[2\] 第一枢 A 只用 X0 和 X1 算外围，得 0 至 4。

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_049_Chan_zoushi/chain.png", width: 98.0%))

图中绿色带上下标出核心，横向覆盖成员所占的整段时间。022 按价格交点画出的矩形可以比它窄。\[1\]

]
#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (17.86%, 12.5%, 12.5%, 12.5%, 21.43%, 23.21%),
    align: (auto,right,right,right,auto,auto,),
    table.header([中枢], [s], [e], [q], [核心], [外围],),
    table.hline(),
    [A], [0], [2], [3], [2 至 4], [0 至 4],
    [B], [3], [5], [6], [7 至 9], [7 至 10],
    [C], [6], [8], [9], [2 至 4], [1 至 4],
  )]
  , kind: table
  )

]
图中的右界 r 在点 9，X9 只确认 C 的离开。A 的最高外围价 4 低于 B 的最低外围价 7，C 的最高外围价 4 又低于 7。若在点 6 分，A、B 归前段。若在点 3 分，B、C 归后段。B 只用一次。

== 002 --- 类型
<002--类型>
甲案沿用 023 的外围。给定同一级别、按时间连续的一组中枢，固定第一枢和最后一枢，下一枢出现也不把它添进去。首尾两枢都算，不能跳过中间一枢。\[7\]

+ 已查清的空组不合三类。恰有一枢，只与盘整相容。
+ 两枢以上，若每一对相邻中枢都满足 `前.GG < 后.DD`，与上涨相容。若每一对都满足 #box[`后.GG < 前.DD`]，与下跌相容。
+ 只碰一个价也不算分离。若有一对相交，或有的上移、有的下移，整组不合三类。\[8，36--38、72 行\]

同一对闭区间不可能既在对方之上，又在对方之下。若第一对严格分离，方向就定了。以后任何一对不合，就可排除整组。排除整组没有指定从哪里切，也没有生成高一级中枢。

末枢还开放时，只有当前末段可能在下一次回抽后被确认为离开段。从第三段起，较早的段都已查过紧跟它的下一段，均未证实离开。若末段触过核心，且向上收在核心之上或向下收在核心之下，暂时扣下它。否则保留。用余下各段的最低价和最高价作比较。以后无论怎样闭合，外围都包含这部分。相交不会再分开，已经排除的方向也不会恢复。

只指定一枢，开放也与盘整相容。指定多枢时，末枢还开放，尚有一个方向可行就记待定。在线段层，若允许在两价间插价，末枢可保持分离直到闭合，也可先回到前枢的外围。\[9\]

把 001 的图退回点 6。X5 从 9 跌到 1，B 的核心已定在 7 至 9。023 的程序把开放中枢的末段也算进去，暂列外围 1 至 10。\[10\] X5 有可能就是离开段。甲案暂扣 X5，只取 X3 和 X4，得 7 至 10。这是 B 最后一定会包含的范围。

A 的外围最高为 4，低于 7。此刻问 A 和 B 能否合成上涨，答案待定。另问点 6 有没有切开 B，也要等 X6。图中 AB 指完整的 A 和 B。

#box(image("/docs/memo/memoWX_049_Chan_zoushi/return.png", width: 98.0%))

沿绿线回到 4，X6 整段低于 7，确认 X5 离开。B 的外围定在 7 至 10。A 和 B 与上涨相容，点 6 没有切开 B。点 6 的价格是 1，整段最高价 10 早在点 3 就已出现。第 53 课也把高低点与起讫点分开。\[11，20 行\]

沿橙线回到 8，X6 重新进入核心。X5 要计入外围，点 6 切开了 B。此时 B 的外围必含 1 至 10，已与 A 相交。把 AB 合成一段，三类都不合。再跌到 2，回到 3，才由 X8 确认 X7 离开，B 的外围定在 1 至 10。若仍取开头六段，连完整的 B 都没有。

== 003 --- 分界
<003--分界>
固定扫描起点，旧线段不改，在末尾逐段追加。把界放在点 r，记从点 r 出发的线段为 `X[r]`。这段在界右，前一段 `X[r−1]` 在界左。#strong[要查这条界有没有切开中枢，最多再看两段。]\[7\]

#box(image("/docs/memo/memoWX_049_Chan_zoushi/cut.png", width: 98.0%))

界右只读一段有时不够。仍从 0、4、2、10、7 起，这次把界放在点 4。X3 已确认 A 离开，又是下一枢最早的起段。若 X4 升到 12，它与 X3 共同覆盖 7 至 10。X5 回到 9，三段共同覆盖 9 至 10，新枢从 X3 开始，跨过了界。X5 只回到 11，三段没有共同价，再往后起段至少为 4。只看 X4 分不出这两种情形。

凡起段 s 小于 r，最晚要查的三段是 `X[r−1]`、`X[r]`、`X[r+1]`。凡离开段 e 小于 r，确认离开最迟用到 `X[r]`。若有这样的离开段，从它的确认段重找，起段每次都向右移。若一枢从界左开始，却没有在界左离开，它就跨界。下一枢只能从界右起。

沿同一次扫描分别查两端。若从点 0 开始，左端无需再查。两端都不切枢，才把里面的完整中枢交给 002。界外两段只保证查清归属。第 38 课还要求起点是前一走势类型的结束点，第 42 课把趋势的结束交给背驰，把盘整的结束交给第三类买卖点。\[12，170 行\]\[13，106 行\] 024 的背驰已经用到本级走势。若再用这个背驰划出同一段走势，就会绕回原题。买卖点与走势完成的关系也得另验。\[14\]\[15\]

== 004 --- 检验
<004--检验>
三枢合在一起，先上移，后下移，整组不合三类中的任何一类。若每枢恰用一次，每组连续，组内通过类型检查，两个间隙至少要切一处。切一处有 001 的两种分法，AB｜C 和 A｜BC。两处都切，得到三段盘整。023 从左向右尽量延长同向的一组，才把 B 留给 A。\[2\]\[10\]

第 19 课把下跌接下跌算作一个下跌。\[16，515 行\] 我们取 022 的豆粕 15 分钟数据。强弱指上游选笔和选线段的两档条件。在弱笔、强线段这档，023 把第 5、6 号枢和第 7、8 号枢各分成一段下跌。编号从 0 起。

#box(image("/docs/memo/memoWX_049_Chan_zoushi/falls.png", width: 98.0%))

第 6 号枢的外围上界是 2976，第 7 号枢的外围下界是 2988。两组之间上移了 12 点。若合成一段，这一对就违反了逐对下移的条件。044 禁止同向趋势相接，把后两枢各分成一段盘整。\[17\] 禁连可以排除原来的分法，仍不能把四枢合成一段下跌。

四档都只保留已闭合的中枢。合并 K 线和分型按 026、027，笔按 029 的规格和 028 的实现，线段按 030 的 XD030-E。\[18\]\[19\] 020、021 的早期路线只作对照。\[20\]

每个间隙都试切和不切，保留通过类型检查的连续分组，允许盘整相接，禁止两段上涨相接或两段下跌相接。再只留组数最少的分法。\[7\]\[21\]

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (18.92%, 18.92%, 21.62%, 18.92%, 21.62%),
    align: (auto,right,right,right,right,),
    table.header([笔／线段], [闭合枢数], [禁连后分法数], [最少组数], [并列分法数],),
    table.hline(),
    [强／强], [8], [6], [6], [2],
    [强／弱], [8], [6], [6], [2],
    [弱／强], [11], [12], [9], [6],
    [弱／弱], [14], [48], [10], [6],
  )]
  , kind: table
  )

]
四档都留下了并列的分法。第 38 课在指定级别不定义中枢延伸，允许盘整接盘整，并在这套规则下主张分解唯一。\[12，24--30 行\] 取六段 `0, 8, 4, 8, 4, 8, 2`，前三段和后三段各自重叠在 4 至 8。若按课文所说的六段延伸处理，可拆成两个盘整。\[13，112 行\] 022 等到下一段回到 3，只确认了一个中枢。表中数的是 022 的中枢分组，不能用来否定第 38 课的结论。

换掉中枢的取法，连枢数也会变。按 043 的中枢 B 案重算 001 的十段，第一枢的末成员是 X2，须留出 X3 作连接。从 X4 起找，X4 至 X6 没有共同价，X5 至 X7 共同覆盖 2 至 4。X8 反向离开，X9 确认。按 043，首三段以后要成对纳入，单独一条 X8 不入列，第二枢的末成员是 X7。原来的三枢变成两枢。\[22\]\[7\]

第 20 课取与中枢形成方向一致的 Z 段求极值。\[8，66 行\] 043 只取成员中与起段同向的段。我们把这个取价办法放回 022 的三个中枢，称为乙案。线段方向交替，从起段起隔一段取一段，离开段同向也取。

下表只列每种办法的前两枢。每格列出参与计算的段和所得外围。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (32.14%, 33.93%, 33.93%),
    align: (auto,auto,auto,),
    table.header([中枢及取价办法], [第一枢], [第二枢],),
    table.hline(),
    [043 中枢 B 案], [X0、X2 得 0 至 10], [X5、X7 得 1 至 9],
    [022 中枢，甲案], [X0、X1 得 0 至 4], [X3、X4 得 7 至 10],
    [022 中枢，乙案], [X0、X2 得 0 至 10], [X3、X5 得 1 至 10],
  )]
  , kind: table
  )

]
只比较末两行，中枢的起段没有动。X2 与 X0 都向上，X5 与 X3 都向下。乙案把这两条离开段也算进去，外围就相交了。原来的上涨消失了。

另取十四段，从头编号。两案算出的 A、B、C 的外围完全相同，依次为 0 至 4、7 至 14、5 至 6。两案都留下 AB｜C 和 A｜BC 两种组数最少的分法。即使定下外围，仍须决定 B 归哪一边。\[23\]

#box(image("/docs/memo/memoWX_049_Chan_zoushi/bridge.png", width: 98.0%))

X4 从 10 降到 7，确认 A 向上离开。X4、X5、X6 没有共同价。往后移一段，X5、X6、X7 共同覆盖 12 至 13，B 就从 X5 起。X9 从 5 回到 6，确认 B 向下离开。读完 X11，见 X9 至 X11 共同覆盖 5 至 6，C 直接从 X9 起。这里数的是中枢分组。点 4 和点 5 都不切枢，都给出 A｜BC。

按 022，#strong[若有下一枢，起段只能是确认段或紧接着的一段。]设前枢向上离开，从确认段起，各段依次记作 a、b、c、d，对应图中的 X4 至 X7。a 向下，整段在前核之上。若 a、b、c 有共同价，新核就在 a 内。两核分开。a 的起价就是离开段的末价，前后两枢的成员都经过这个价。

若 a、b、c 没有共同价，a 与 c 必分开。因为 b 和两边都相接，三个闭区间若两两相交，最高的下界就不会高于最低的上界。b 向上，c 的起价高于 a 的末价，故 c 只能在 a 之上。c 从 b 的末价向下走，仍高于 a，所以 c 的末价在 b 的两端之间。d 从这个价起，b、c、d 就有了共同价。没有 d，下一枢还未形成。

这时新核在 c 内，比前核高。b 的起价是 a 的末价，低于离开段的末价，又高于前核。离开段触过前核，所以也经过这个价。图中 X3、X5 同过 7。向下离开时高低互换，如 X8、X9 同过 5。

所以只比核心，相邻两枢一定分开。若用全体成员的极值，两个区间一定相交。乙案总取后枢的起段，只要也取前枢的离开段，两个外围就会相交。\[1\]\[23\]

我们另造一万条路径，每条有 3 至 38 段，方向交替，每步随机取 1 至 7 的整数。只看闭合枢，13,657 对相邻枢中，甲案有 3,793 对严格分离，乙案有 720 对。只比核心时全部分离，取全体成员时没有一对分离。豆粕同一幅图的四档共计 37 对，甲案分开 18 对，乙案一对也没有。分离次数不能决定哪种读法符合原文。\[7\]\[23\]

上述一万条路径有 184,536 个可再读两段的分界。只多读一段时，有 29,155 处还看不见后来跨界的中枢。读满两段后，与更长前缀比较 2,145,408 次，归属没有改变。\[7\] 这些检查固定了线段。若新增 K 线改变先前选出的笔或线段，须重新计算。

我们把每条路径逐段放出，每次检验当时所有连续的非空中枢组。同一组会随观察时间重复受检。两人分别按定义和检测步骤编程，合成路径共检验 801,917 次，四档实图共检验 8,387 次。同一方案的两个程序每次都给出相同答案，已定答案没有撤回。乙案保留已见的同向段，另查下一同向段是否必定破坏分离。\[24\] 合成路径中，甲案待定 23,836 次，乙案待定 4,841 次。每次都能另接两条路径，一条保留方向，一条排除整组。续接允许在两价之间插价，没有证明实际交易价格或原始 K 线可以实现。\[7\]

按 040 的五项条件，程序同答还不能说明定义忠实于原文。\[25\] 十二道构造题按项目外围拟答。甲案全合。乙案在两枢上涨、两枢下跌、三枢上涨和末枢待定四题上都排除了整组。这些题能把两案分开，不能替原文选定外围。\[7\]

十课开放材料中，两人各核了 1,544 条正文和答复。两人都指出，甲案与第 20 课按 Z 段取极值的办法有冲突。两案都不能从中枢清单指出第 38 课所要的前一段结束点。另两人判读第 47 课预留的 81 条答复，79 条与本题无关，2 条缺少完整资料，不能据此选案。逐例对照尚未齐备，两案都没有通过 041。\[7\]

== 005 --- 待决
<005--待决>
第 33 课说只用中枢也可以，不必另立盘整、趋势的名称。\[26，160 行\] 若只找中枢，确实可以省去这一步。要分别检验趋势和盘整的结束条件，就需要把两类分开。

建议保留甲案作 023 的核对办法。每次记录给定的首末枢、外围的取段办法、分界位置和读到哪一段。有多种分法并列时，保留全部并列答案。若要求单一输出，须另定转折处的中枢归谁。若改用第 38 课的分解，须先决定六段延伸是否拆开，再数中枢。

课文与项目的外围取段、走势结束的证据和同向两段能否合并，仍待 Sid 与 KWX 裁决。本文没有改变 022、023 或共享程序，也没有给上一级递归提供已完成走势。

#pagebreak(weak: true)
== References
#set par(leading: 0.92em)
#set enum(spacing: 0.62em)
<references>
+ #link("memoWX_022_Chan_zhongshu.md")[WX022　中枢，001--002]
+ #link("memoWX_023_Chan_zoushi.md")[WX023　走势，001--002]
+ #link("memoWX_041_howToDefineAConcept.md")[WX041　概念定义程序，005 十课试跑]
+ #link("../../references/chan_theory/017.md")[教你炒股票 17　走势终完美]
+ #link("../../references/chan_theory/045.md")[教你炒股票 45]
+ #link("../../references/chan_theory/018.md")[教你炒股票 18]
+ #link("../../artifacts/mas/define-zoushi-049/README.md")[WX049　十课试跑、构造路径、分界与分组复算]
+ #link("../../references/chan_theory/020.md")[教你炒股票 20　走势中枢级别扩张及第三类买卖点]
+ #link("../../artifacts/mas/define-zoushi-049/candidates/A-rule.md")[WX049　甲案的两种续接]
+ #link("../../src/chanlab/algo/_zhongshu_scan.py")[本级中枢扫描]及#link("../../src/chanlab/algo/_zoushi_scan.py")[外围比较与分组]
+ #link("../../references/chan_theory/053.md")[教你炒股票 53]
+ #link("../../references/chan_theory/038.md")[教你炒股票 38　走势类型连接的同级别分解]
+ #link("../../references/chan_theory/042.md")[教你炒股票 42]
+ #link("memoWX_024_Chan_beichi.md")[WX024　背驰，001]
+ #link("memoWX_025_Chan_buysellpoint.md")[WX025　买卖点，附录 A]
+ #link("../../references/chan_theory/019.md")[教你炒股票 19]
+ #link("memoWX_044_Chan_zoushi.md")[WX044　本级走势类型，001 与 005]
+ #link("memoWX_026_MergedKlineFamily.md")[WX026　合并 K 线]与 #link("memoWX_027_fenxingFamily.md")[WX027　分型]
+ #link("memoWX_028_biFamily.md")[WX028　笔的实现]、#link("memoWX_029_Chan_bi.md")[WX029　笔的规格]与 #link("memoWX_030_Chan_xianduan.md")[WX030　线段]
+ #link("memoWX_020_Chan_bi.md")[WX020　早期笔]与 #link("memoWX_021_Chan_xianduan.md")[WX021　早期线段]
+ #link("../../artifacts/mas/define-zhongshu-043/inputs/provenance.md")[实图出处、四档线段与原始数据核对]
+ #link("memoWX_043_Chan_zhongshu.md")[WX043　中枢 B 案，001.b]
+ #link("../../artifacts/mas/define-zoushi-049/trials/followup/README.md")[WX049　相邻两枢的取段、构造与逐卡补查]
+ #link("../../artifacts/mas/define-zoushi-049/candidates/B-test.md")[WX049　乙案的开放中枢检测]
+ #link("memoWX_040_definitionAboutDefinition_CN.md")[WX040　关于定义的定义]
+ #link("../../references/chan_theory/033.md")[教你炒股票 33]
