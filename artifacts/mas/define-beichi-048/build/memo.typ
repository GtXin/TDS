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
    paper: paper,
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
  margin: (x: 20mm, y: 18mm),
  pagenumbering: "1",
  cols: 1,
  doc,
)

#set text(font: ("Times New Roman", "Liberation Serif", "Songti SC", "Noto Serif CJK SC", "WenQuanYi Zen Hei"), size: 10.6pt, lang: "zh", region: "cn")
#set par(justify: false, leading: 0.70em)
#set heading(numbering: none)
#show heading: set block(above: 1.3em, below: 0.7em, sticky: true)
#show figure: set figure(supplement: none)
#show figure.where(kind: table): set block(breakable: true)
#show table: set text(size: 9.5pt)
#show table.cell: set align(left)
#show table.cell.where(y: 0): set text(weight: "bold")
#set table(inset: 5pt, stroke: 0.4pt + rgb("#b8c0ca"))
#show link: set text(fill: rgb("#1f5a99"))
#show raw: set text(font: ("DejaVu Sans Mono", "Noto Sans Mono CJK SC", "Songti SC", "WenQuanYi Zen Hei Mono"))


= Chan\_beichi --- 趋势背驰比哪两段（提案）
<chan_beichi--趋势背驰比哪两段提案>
#box(image("/artifacts/mas/define-beichi-048/writing/memoWX_048_Chan_beichi/Eyegorithm_logo_crop.png", width: 2.29167in))

== 000 --- 范围
<000--范围>
图 1 中，价格在两个价带里先后反复，最后从 19 涨到 21，创了新高。两个蓝框标出两个中枢的共同价带。我们比较进入和离开第二个中枢的两次上涨。横轴上每根原始 K 线占一柱，每柱按收盘价序列另算一个有正负的指标值。上涨只加正值。按线段起点取柱，离开的总和较大。改从矩形边界取柱，离开的总和反而较小。#strong[建议先固定比较的两段和极值的位置，保留两套柱和。两者相反时，记录分歧。]本文按 memo041 第 005 节和 memo040 的五项条件试跑十课，沿用 memo043 的提案体例。\[1\]\[2\]\[3\] 原义力度和次级别结构仍有缺口，本文未签署。

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/artifacts/mas/define-beichi-048/writing/memoWX_048_Chan_beichi/01-path.png", width: 99.0%))

图 1　自造的十条线段。价格先在 P 内反复，涨到 19 后在 Z 内反复，再涨到 21。要比较的是进入 Z 的 E 和离开 Z 的 X。X 包含中间从 20.5 回到 19 的一段。

]
=== 000-a --- 预览
<000-a--预览>
给定两个中枢和一列指标值，我们只问离开时的同向柱和有没有变小。图 1 的例子按段起点切，甲答否，按矩形边切，乙答是。两者都还不能证实原义背驰。先读 001 认出两段，再读 002.d 复算。要看实图上当时能知道什么，读 004。

#block(breakable: false)[
```text
同一处新高，为什么会得到相反的比较结果
├─ 000 范围　000-a 预览
├─ 001 定义　从原文到可检验的位置
│  ├─ 001.a 原文怎样选段
│  ├─ 001.b 在图上固定位置
│  └─ 001.c 两个候选
├─ 002 算法　从价格到两行答案
│  ├─ 002.a 算法问题　002.b 计算次序　002.c 判断顺序
│  └─ 002.d 从 19 涨到 21　002.e 怎样得到柱值　002.f 伪代码
├─ 003 论证　哪些柱改变答案，为什么只问下一段，待怎样续接
├─ 004 检验　豆粕图的三个时刻、人工题和随机路径、十课试跑
├─ 005 未决事项　还缺哪些证据
└─ 附录 A 原文与原图　附录 B 代码核对　参考文献
```

]
#pagebreak(weak: true)
== 001 --- 定义
<001--定义>
=== 001.a --- 原文怎样选段
<001a--原文怎样选段>
#strong[趋势背驰的候选位置在同级趋势的最后一次离开上。离开须顺势创新高或新低，力度比进入最后中枢时小。]这句话给出要比较的对象。要据此判出一处背驰，还需查明走势层级、离开段的内部结构和力度。\[4\]\[5\]\[6\]

第 37 课把走势写成 `a+A+b+B+c`。先有中枢 A，经过 b 到中枢 B，再经 c 离开。按比较位置，第 24 课的 A、B、C 对应这里的 b、B、c。第 24 课还要求前后是两段同向趋势。下文统一写成 P、E、Z、X，依次指前枢、进入段、后枢、离开段。第 64 课指出，震荡内部的一段不能代替进入段。\[5\]\[6\]\[7\]

把一段走势放大，里面还有更小的走势。这里的“同级”指同一层的结构，“次级别”指紧下一层。离开后，下一层走势回试而未回到核心，是原文所说第三类点要核查的位置。图 1 没给这些内部走势。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (14.89%, 48.94%, 36.17%),
    align: (auto,auto,auto,),
    table.header([要查的事], [课文给出的限制], [本轮能核对的部分],),
    table.hline(),
    [趋势], [P、Z 同级，属于同一趋势。第一枢后不能判趋势背驰], [两个相邻本层中枢的外围严格分离],
    [级别], [X 为次级别，E 的级别不高于 X], [用同一张图的线段定位],
    [离开], [X 至少含 Z 的一个第三类点，内部至少有两个次级别中枢], [只核离开后回试未回到核心],
    [新极值], [上涨创新高，下跌创新低], [固定一个段末和一段回看范围],
    [力度], [第 24 课在 C 的走势类型完成时比较面积，也谈提前估计], [在指定位置按已知柱比较，未认定 C 完成],
  )]
  , kind: table
  )

]
第 24 课用指标的红柱表示正值。上海五分钟图里，第一组红柱出现时价格未创新高，第二组出现时 C 内未成枢，第三组才作比较。原文把这一例归在盘整背驰。趋势的内部要求另见第 37 课。第 27 课把已经构成背驰或盘整背驰的那段走势类型称为背驰段。本轮保留这个称呼。原文要求而输入无法证明的条件，单列为未答。\[4\]\[5\]\[6\]

平滑异同移动平均线指标（MACD）有 DIF、DEA 两条线，常画成黄白两色。柱值取自两线之差。第 24 课说中间的震荡“一般”把这两条线拉回零轴附近。第 25 课第 616 行和第 27 课第 476 行答疑把回抽说成用 MACD 判断的必要条件。两案都没有检验这一条，也没有把“附近”定成数值。连续一字涨停时，短周期指标还会反复振荡。\[6\]\[8\]\[4\] 我们把同向柱总量当作可复算的观测量。它与原义力度的关系单独检验。

第 42 课用背驰判断趋势走完。\[9\] 若先靠背驰找出本级走势的终点，又要先知道这个终点才能取下一次的比较范围，判断就会在同级兜圈。本轮从给定的两个中枢起算，留下“二者属于同一趋势”这项待证条件。

=== 001.b --- 在图上固定位置
<001b--在图上固定位置>
选定一张基本图。同一时刻保存的整张图叫一份快照。每条线段由若干更小的折线单位“笔”组成。把这份快照内已确认的线段按时间从 0 编号。第 j 段从原始柱 `u[j]` 走到 `v[j]`，起止价为 `a[j]、b[j]`。`L[j]、H[j]` 是所含各笔的实低、实高，段内可以越过端价。`w[j]` 是该快照给出的确认证据柱。段首尾相接，方向交替。\[10\]

按 memo022 找最早连续三段的公共价带，单价也算。记起段为 s，三段实低的最大值为 D，实高的最小值为 G。以后核心 `[D,G]` 固定。从第三段起，找首条触及核心又向上收在 G 之上、且下一整段的实低仍高于 G 的线段 e。向下时改为收在 D 之下、下一整段的实高低于 D。两方向同扫，谁先满足就取谁。下一段 `q=e+1` 证实离开。再从 q 起找下一枢。若回试只碰到边界，继续找 e。\[11\]

外围 `[DD,GG]` 取从 s 到 e 前一段的最低实低和最高实高。前枢 P 的 GG 低于后枢 Z 的 DD 为上移，Z 的 GG 低于 P 的 DD 为下移。相触并入重叠。这里沿用 memo023 的试用口径。实图上，六对相邻中枢上移，按走势分组却没有一个上涨组。单凭上移无法补齐 001.a 的趋势条件。\[12\]

#pagebreak(weak: true)
=== 001.c --- 两个候选
<001c--两个候选>
每对相邻的 P、Z 在 `Z.q` 确认时立一题，甲乙各答一行。只问回试后紧接的一段 `i=Z.q+1`。#strong[位置取 i 的末柱和末价，答案只属于这一处。]选择这一段，是为了在新枢最早可能形成之前检验一次。上移只加正柱，下移只加负柱的绝对值。每柱取整数，可直接给定或按 002.e 算出。是和否只回答这一处的比较题。

+ 上移时，Z 须向上离开。下移时，Z 须向下离开。外围重叠或离开方向不符，立即答否。
+ 取下表一行，定进入段 E 和离开段 X 的时间。甲沿用 memo045 的段起点，乙借用 memo024 的矩形边。这里仅取两份提案的切点。memo045 追踪截至当时的最高价，memo024 允许新枢形成前撤销重判。本轮固定 i，两案只换切点。\[13\]\[14\]
+ 若 i 未确认，先把 X 算到回试末端。离开同向和已追平或超过进入同向和，答否。仍小才答待。
+ 见到 i 后，上移时，i 的末价须等于本段实高，并严格高于从 P.s 到 Z.q 的每一段实高。下移时改为本段实低，并严格低于此前各段实低。平前高或平前低均答否。
+ 记同向和为 F。须有 `F(X) < F(E)`。相等也答否。第 2 步能取齐且其余条件都成立才答是。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (28.57%, 37.5%, 33.93%),
    align: (auto,auto,auto,),
    table.header([取柱方法], [E 从哪里到哪里], [X 从哪里到哪里],),
    table.hline(),
    [甲　段起点], [P.e 起点至 Z.s 起点], [Z.e 起点至 i 末端],
    [乙　矩形边], [P 右边至 Z 左边], [Z 右边至 i 末端],
  )]
  , kind: table
  )

]
两端一律排起计终，复用 KWX012 的逐柱约定。\[15\] 矩形左边在 s 的端点连线上，上升取 D，下降取 G。右边在 e 的连线上，上升取 G，下降取 D。实际高低触及边界，端点直线仍可能交不到。乙在第 2 步缺任一所需交点就记“缺测”，即使第 4 步能单独排除也保留这个标记。甲照常判。

== 002 --- 算法
<002--算法>
=== 002.a --- 算法问题
<002a--算法问题>
给定同一快照截至某段的全部已确认线段、中枢和同一时间轴上的柱值，为每个已立的问题返回甲、乙两行结果。核对时每行可列出两枢的起段、方向、取柱范围、两项柱和及首个未通过的条件。未见 Z.q 时没有这道题。

=== 002.b --- 计算次序
<002b--计算次序>
先看方向和交点，再把 X 累加到回试末柱。如果已经追平 E，后面添再多同向柱都不能使 X 较小，立即答否。若仍小且还没见到 i，才答“待”。这表示下一段能把本行续成是，也能续成否。此处只给到回试末端的柱值，后续允许自由续接。实图的证据到得较晚，004 另查。

=== 002.c --- 判断顺序
<002c--判断顺序>
#block(breakable: false)[
```text
Z 的回试已确认
├─ 外围没有分开，或离开方向不合 → 否
└─ 方向相合
   ├─ 乙所需的交点不全 → 乙缺测
   └─ 本案可以取柱
      ├─ 尚未见下一段 → 已追平就否，否则待
      └─ 已见下一段
         ├─ 末价未创严格新极值，或本段内部越过末价 → 否
         └─ 末价合格 → 离开柱和较小才是，否则否
```

]
=== 002.d --- 从 19 涨到 21
<002d--从-19-涨到-21>
图 1 的端价依次为 15、11、14、13、19、16、18.5、17、20.5、19、21。从第 0 柱起每隔 24 柱取一点，柱间的收盘价按直线等分。段内高低取两端。为分开端点和确认，假设每段在末端后一柱确认。这里给定线段，未从这些收盘价反推笔和线段。

第 0 至 2 段重合于 \[13,14\]，第 3 段涨到 19，第 4 段只回到 16。第 4 至 6 段重合于 \[17,18.5\]，第 7 段涨到 20.5，第 8 段只回到 19。P 的 `s,e,q` 为 0、3、4，Z 的为 4、7、8。两枢外围分别是 \[11,15\]、\[16,19\]。15 小于 16，Z 向上离开。第 9 段末价 21 高于此前实高 20.5。

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/artifacts/mas/define-beichi-048/writing/memoWX_048_Chan_beichi/02-cuts.png", width: 99.0%))

图 2　上图价格不变。下图只改动进入段开头和末尾、离开段开头三处取柱范围。零线下方的柱对这次向上比较贡献为零。

]
甲取第 3、4、7 段的起点，柱号分别为 72、96、168。乙将三处换成端点直线与核心边界的交点。第一处，价格从 13 走到 19 要 24 柱，走到 14 用 4 柱。其余两处同算。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (20.43%, 49.36%, 30.21%),
    align: (auto,auto,auto,),
    table.header([交点], [算式], [结果],),
    table.hline(),
    [P 右边], [$72 + 24 \( 14 - 13 \) \/ \( 19 - 13 \)$], [76],
    [Z 左边], [$96 + 24 \( 19 - 18.5 \) \/ \( 19 - 16 \)$], [100],
    [Z 右边], [$168 + 24 \( 18.5 - 17 \) \/ \( 20.5 - 17 \)$], [$1248 \/ 7$，在 178 与 179 之间],
  )]
  , kind: table
  )

]
第 216 柱的回试由第 217 柱确认。算到 216，甲的 X 是 5,880,976，乙是 4,753,465，都比各自的 E 小。第 216 柱只是计算截止处。第 217 柱同时是回试证据和第 9 段首根计入 X 的柱。第 217 至 240 柱新增正柱和 2,802,162。第 240 柱达到 21，第 241 柱才有第 9 段的证据。最后一柱不计入 X。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (12.05%, 18.07%, 18.07%, 19.28%, 18.07%, 14.46%),
    align: (auto,auto,right,auto,right,auto,),
    table.header([切法], [E 柱号], [F(E)], [X 柱号], [F(X)], [X 较小],),
    table.hline(),
    [甲], [73 至 96], [8,463,132], [169 至 240], [8,683,138], [否],
    [乙], [77 至 100], [8,966,179], [179 至 240], [7,555,627], [是],
  )]
  , kind: table
  )

]
=== 002.e --- 怎样得到柱值
<002e--怎样得到柱值>
用第 25 课所举的常用周期 12、26、9。\[8\] 对一串数取指数移动平均 EMA，首值用序列第一项。周期为 n 时，每来一项，就把新值与原平均之差乘 $2 \/ \( n + 1 \)$ 加到原平均上。对收盘价算 12 柱和 26 柱的 EMA，前者减后者得 DIF。再对 DIF 算 9 柱的 EMA，得 DEA。第 0 柱的 DIF 和 DEA 都为零。两段共用从第 0 柱起的同一列数。

#block(breakable: false)[
本轮用双精度递推。每柱将 $2 \( upright(D I F) - upright(D E A) \)$ 乘一百万，取最近整数，正好居中取偶数，得 h。系数 2 和逐柱量化是本轮选择。柱和的一个单位相当于百万分之一报价单位乘一柱。把时段起止柱号记作 $l \, r$。给定方向 $delta$，向上取 1，向下取 $- 1$。于是

$ F_delta \( l \, r \) = sum_(l < x lt.eq r) max \( delta h \[ x \] \, 0 \) . $

]
x 只取整数。切点用未舍入的柱号，落在整数柱上时按左开右闭处理。例中 Z 右边后第一柱为 179。若下跌时三根柱依次是 $- 5 \, 2 \, - 3$，则同向和为 8。

=== 002.f --- 伪代码
<002f--伪代码>
#block(breakable: false)[
```text
对每对相邻中枢 P、Z，且 Z.q 已确认
    q ← Z.q，i ← q + 1
    对甲、乙分别处理，输出后结束本行
        方向 ← 两枢外围的移动方向
        若重叠或 Z.e 方向不合，输出 否
        按 001.c 取 E 两端和 X 左端，乙缺交点则输出 缺测
        入 ← E 的同向和
        若未见 i
            出 ← X 左端到 v[q] 的同向和
            若 出 ≥ 入，输出 否，否则输出 待
        若 i 末价不满足 001.c 第 4 条，输出 否
        出 ← X 左端到 v[i] 的同向和
        若 出 < 入，输出 是，否则输出 否
```

]
== 003 --- 论证
<003--论证>
=== 哪些柱足以改变答案
<哪些柱足以改变答案>
设方向和极值均合格，三个交点齐全。甲的差额记为 $m = F \( E \) - F \( X \)$。交点都在相应段的起点或其右侧。改用乙，E 开头少一截，末尾多一截，X 开头少一截。把三截的同向和依次记作 $alpha \, beta \, gamma$。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (21.31%, 26.23%, 26.23%, 26.23%),
    align: (auto,auto,auto,right,),
    table.header([图 2 的改动], [柱号], [其中的正柱], [差额增减],),
    table.hline(),
    [E 去掉开头], [73 至 76], [75、76], [−129,025],
    [E 添上末尾], [97 至 100], [97 至 99], [+632,072],
    [X 去掉开头], [169 至 178], [172 至 178], [+1,127,511],
  )]
  , kind: table
  )

]
乙的差额是 $m + k$，其中 $k = beta + gamma - alpha$。两案都只在差额为正时答是。因此，从否变是恰在 #box[$- k < m lt.eq 0$]，从是变否恰在 #box[$0 < m lt.eq - k$]。两边对零的处理由严格小于决定。

本例 $m = - 220006$，$k = 1630558$，乙的差额为 1,410,552。只移 E 的两端，差额已是 283,041。只移 X 的起点，差额是 907,505。两处单独改动都够。即使知道哪几根柱改变了结果，也还要从原文另找根据才能选定切法。

=== 为什么只问下一段
<为什么只问下一段>
Z 离开后，新枢最早从 q 起，须等到 `q+2` 才满三段。`q+1` 是回试之后、最早成枢之前唯一的一段。图 1 再接 19.5 和 21.5，第 8 至 10 段已在 \[19.5,20.5\] 重合。第 11 段的 21.5 另有上下文。若新枢迟迟不成，后面还有创新高的机会，本轮也不会替那些位置作答。

回看还能缩短。从 P.s 到 P.e 之前的实高都不超过 P.GG。上移时，这些实高低于 Z.DD，已经被 Z.s 的实高超过。因此从 P.e 查到 q 足够。若直接从 Z.s 起查，就会漏掉两枢之间的高价。把图 1 第 3 段的实高改为 22，端价仍为 19，21 就不再是新高。向下时将高低反过来。

#pagebreak(weak: true)
=== 每一个待都有两种续接
<每一个待都有两种续接>
X 每多一柱，同向和只增不减。若算到 q 末时 X 仍比 E 少 d，就让下一段沿原方向超过此前所有实高或实低，并让末价达到该极值。新柱权重全给零，得到是。价格保持不变，只给一根新柱同向权重，绝对值恰为 d，得到否。证明只固定旧段和截至回试末端的旧柱。它允许把新段末价任意拉远，未来各柱可独立给任意有限整数权重，不要求原始 K 线能生成这条线段。给定真实收盘价后，不能再任选 MACD 柱值。

在已确认段保持不变的前提下，方向、交点和先前的极值都固定。读到 i 后两段的柱号也固定。追加线段不会改写旧答案。若新 K 线让先前的笔或线段重画，须重建这一行。

== 004 --- 检验
<004--检验>
=== 豆粕图上的三个时刻
<豆粕图上的三个时刻>
用 memo022 同一份豆粕 15 分钟样本的 10,060 根 K 线，笔和线段各取强、弱两档。\[11\]\[16\] 四组共有 43 个中枢、39 对相邻中枢。两对的 Z 尚未确认离开。余下 37 对中，19 对外围重叠，12 对离开方向不合，4 对未创新极值。最后两对都在弱笔、弱线段一组，都创出新低，两种切法的离开柱和都较大。#strong[四组均无一处答是。]四组使用同一份行情，不能当作四份独立样本。\[17\]

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/artifacts/mas/define-beichi-048/writing/memoWX_048_Chan_beichi/03-soymeal.png", width: 99.0%))

图 3　弱笔、弱线段的第一对。前枢左边缺交点，乙只需它的右边。图中的证据柱来自整张图保存的线段。横轴按原始柱编号。\[16\]

]
第 7 段从 2616 回到 2655，第 8 段再跌到 2549。甲取第 271 至 324 柱与第 489 至 872 柱，负柱绝对值之和分别为 404,871,338 和 529,087,535。乙改取第 286 至 324 柱与第 510 至 872 柱，分别为 375,142,048 和 479,752,083。

若只给到回试末柱 800，乙的离开柱和为 366,467,098，还差 8,674,950 才追平。等整图记录的回试证据到第 849 柱，若把离开段延算到此，已有 477,286,238。那时还不知道下一段会落在哪一柱。把 800 处的“待”直接报给 849 处的读者，会把这 49 根已知柱当作可任选的未来。

#pagebreak(weak: true)
我们又从第一根开始，每添一根 K 线重算一遍，连续重算到第 999 柱，四档都重做。\[17\] 弱笔、弱线段在第 729 柱曾给出另一条回试，至第 744 柱消失。后来这对段的三个时刻如下。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (16.88%, 20.78%, 38.96%, 23.38%),
    align: (auto,right,right,right,),
    table.header([对象], [端点所在柱], [此端点首次作为该确认段可见], [整图所记证据柱],),
    table.hline(),
    [回试至 2655], [800], [837], [849],
    [再跌至 2549], [872], [903], [911],
  )]
  , kind: table
  )

]
另一对的回试段与下一段在整图里同记第 5498 柱为证据。逐段输入会在二者之间停一次，按这份证据同时读入就没有这个间隔。不能用逐段试验推断当时可用的等待时间。

=== 人工题和随机路径
<人工题和随机路径>
图 2 只画出指标柱。用同一列收盘价另算黄白线。DIF 在第 115 与 116 柱之间从正变负，DEA 在第 119 与 120 柱之间从正变负。两次过零都落在两案共同的中间时段，柱和比较仍相反。\[17\]

试验前固定 26 道有预定答案的条件题和 10 道只观察差异的题。两人分别据规则和检验步骤编程，共用上游线段和中枢。26 题两案都符合预定答案。把图 1 各段改成四柱，只给第 15 柱权重 8、第 39 柱权重 4，其余为零，两案都答是。将第 39 柱改成 8，或只把 21 改成 20.5，两案都答否。把各价从 40 中减去，权重变号，原题变成向下的同一道题。\[17\]

再造 10,000 条方向交替的整数价路径，每条 7 至 40 段，每段四柱。一半允许段内越过端价。每柱独立取 −3 至 3 的整数权重。共 6,098 条有题可判。下表按最终各对计，同一路径可有多对。\[17\]

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (21.54%, 13.85%, 18.46%, 12.31%, 15.38%, 18.46%),
    align: (auto,right,right,right,right,right,),
    table.header([甲 ＼ 乙], [是], [否], [待], [缺测], [合计],),
    table.hline(),
    [是], [78], [10], [0], [0], [88],
    [否], [53], [13,066], [13], [114], [13,246],
    [待], [0], [3], [25], [3], [31],
    [合计], [131], [13,079], [38], [117], [13,365],
  )]
  , kind: table
  )

]
两案有 196 对答案不同。其中 63 对是与否相反，16 对是一方还在等，117 对是乙缺测。单看两案至少一方答是的 141 对，只有 78 对都答是。这组比例取决于造题办法。

把每条路径截在每个段末，连同空前缀共 246,443 次。另查 36 题的 387 个前缀和实图四档的 282 个固定段前缀。两程序逐行一致，已答是或否的行没有撤回。随机路径上，甲的 413 次待和乙的 484 次待都各续出了是和否。在已见 i 的题里，允许两和相等会使甲 32 对、乙 35 对由否变是。只把回看起点缩到 P.e，两案都没有改变。

=== 十课试跑的边界
<十课试跑的边界>
按 memo041 第 005 节试一次。公开材料来自第 12、17、24、25、27、29、37、42、45、64 课，先留出第 12 课的问答。两人按顺序阅读 2,944 条，复核夹注后有 1,916 条正文或作者答复。合并出 929 张卡，保留只由一人摘出的 68 张。\[17\]

两人中至少一人标作定义或实例的有 508 张。50 张定位到相应的条件题或文字辨析，458 张没有单独配成价格路径。第 4 步未完成。协调者为两案预先固定同一个观察位置和不同的切法，检验限于这一对选择。

每案都有两人逐条审阅。交换理由复判后，每案仍有 15 条两人都判冲突，36 条都判规则未答，另有 11 条在是否漏答上意见不同。没有发现把待验后果写成必然的条款。\[17\]

第 64 课原图从转折点 110 跌到 111（附录 A.3 图 4）。若把这次下跌当作一条独立的离开段，我们要等回试再等下一段，就不能把 111 作为答案。若把它看成含有内部结构的较大一段，又缺内部线段和时标。两种读法都要保留。第 37 课的次级别要求仍未答。

文本盲审还发现，若交点缺失而末价又未创新高，按乙应先报缺测，单看价格却已能排除。这项次序也要单独裁定。#strong[两案都未通过原义检验。]

第 8 步仅用甲演练。新读者复述后答对五题。两人独立审阅留出的 48 条答疑，47 条在范围外，1 条相容，没有一条能据此证实甲案。判词和复核记录见试验表。\[17\]

#pagebreak(weak: true)
== 005 --- 未决事项
<005--未决事项>
#strong[建议把甲保留为每处都可取柱的基准，乙保留为边界对照。]两案同答是，说明结论经得住这两种切法。要把它写成趋势背驰，还需补上三项。

+ #strong[力度。]找到在同一对 E、X 上独立给出的强弱判断，特别要收集两种面积判法相反的图。只有先定这个答案，才有办法检验柱和、相对幅度等量法。\[15\]
+ #strong[范围。]补同一趋势的划分和第 37 课的次级别证据。把第一次机会过后才出现的新极值另列为题。明确实时重画时，旧行按哪份快照保留。现行笔和线段按 memo029、030，memo028 管验证。第三类点在 memo025 仍缺可单独调用的定义。\[5\]\[10\]\[18\]\[19\]\[20\]
+ #strong[后果。]转折、回到最后中枢、趋势结束是否必有背驰、指标能否等价判定，四项各自检验。若末枢外围低点为 26，核心下缘为 31，反弹恰到 26 已触及第 29 课所说的外围，距核心还差 5。把“触及外围”和“进入核心”合成一项，会把两种后果混在一起。\[8\]\[21\]

正式试验还须逐张补足课例，按 memo041 另取未用的答疑和新人员，由 Sid、KWX 裁定范围及冲突。本文保留 memo024、043、045 和共享算法原状。

== 附录 A --- 原文与原图
<附录-a--原文与原图>
以下按本地行号摘录，去掉排版标记。保留原字“背弛”和括注，标有“娇注”的文字属编者。

=== A.1 --- 比较时点
<a1--比较时点>
第 24 课第 24、30 行。\[6\]

#quote(block: true)[
归纳上述，用MACD 判断背驰的前提是，A、B、C 段在一个大的趋势里，其中A 之前已经有一个中枢，而B 是这个大趋势的另一个中枢，这个中枢一般会把MACD 的黄白线（娇注：也就是DIFF 和DEA）回拉到0 轴附近。而C 段的走势类型完成时对应的MACD 柱子面积（娇注：向上的看红柱子，向下看绿柱子）比A 段对应的面积要小，这时候就构成标准的背弛。
]

#quote(block: true)[
上面是一种最标准的背驰判断方法。那么，背驰在盘整中有用吗？首先，为明确起见，一般不特别声明的，背驰都指最标准的趋势中形成的背驰。而盘整用，利用类似背驰的判断方法，也可以有很好的效果。
]

=== A.2 --- 级别、极值和内部结构
<a2--级别极值和内部结构>
第 37 课第 18 行开头和第 20 至 24 行。第 32 行的编者例图说明在本地没有相应图件。\[5\]

#quote(block: true)[
没有趋势，没有背驰，不是任何a+A+b+B+c形式的都有背驰的。当说a+A+b+B+c中有背驰时，首先要a+A+b+B+c是一个趋势。而一个趋势，就意味着A、B是同级别的中枢，否则，就只能看成是其中较大中枢的一个震荡。
]

#quote(block: true)[
其次，c必然是次级别的，也就是说，c至少包含对B的一个第三类买卖点，否则，就可以看成是B中枢的小级别波动，完全可以用盘整背驰来处理。而b是有可能小于次级别的，力度最大的就是连续的缺口，也就是说，b在级别上是不能大于c的。例如，如果b是次级别，而c出现连续缺口，即使c没完成，最终也延续成次级别，但c是背驰的可能性就很小了，就算是，最终也要特别留意，出现最弱走势的可能性极大（娇注：扩展后续涨续跌）

还有，如果a+A+b+B+c是上涨，c一定要创出新高；a+A+b+B+c是下跌，c一定要创出新低。否则，就算c包含B的第三类买卖点，也可以对围绕B的次级别震荡用盘整背驰的方式进行判断。

对c的内部进行分析，由于c包含B的第三类买卖点，则c至少包含两个次级别中枢，否则满足不了次级别离开后次级别回拉不重回中枢的条件。这两个中枢构成次级别趋势的关系，是最标准最常见的情况，这种情况下，就可以继续套用a+A+b+B+c的形式进行次级别分析确定c中内部结构里次级别趋势的背驰问题，形成类似区间套的状态，这样对其后的背驰就可以更精确地进行定位了。
]

#pagebreak(weak: true)
=== A.3 --- 隔着中枢找进入段
<a3--隔着中枢找进入段>
图中数字是折线转折点的编号。110 至 111 向下走。若从 110 往左找最近的一段下跌，就会选到 108 至 109。先划出 105 至 110 的震荡，才知道该比较的是进入它的 104 至 105。第 64 课第 41 行节选及第 43 行原图如下。\[7\]\[22\]

#quote(block: true)[
后面这种情况，在这个实际的图形中，就是与前面104-105的下跌力度比。110-111这段，相比较的，是104-105这段，中间的中枢震荡的中枢，是105到110这个。因此，这里根本不存在与108-109对比的问题。
]

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/artifacts/mas/define-beichi-048/writing/memoWX_048_Chan_beichi/image001.jpg", width: 99.0%))

图 4　第 64 课的折线与指标。104 在画外，比较对象由上引文字给出。这张图不能独立复算进入段的全部柱和。

]
== 附录 B --- 代码核对
<附录-b--代码核对>
2026 年 12 月 24 日静查 CC 提交 `374268381a3e` 的 19 个选存文件。`engine.py` 第 474 至 477 行读取指定级别的走势结果。\[23\]\[24\]

#block(breakable: false)[
```text
def get_zoushis(self, level: ZouShiLevel) -> list[CompletedZouShi]:
    """返回指定结构级别的 frozen 历史及各连续 run 的 forming 尾项拷贝。"""
    result = self.get_level_zoushi_result(level)
    return list(result.zoushis)
```

]
在这批文件中检索 `beichi`、`背驰`、`MACD` 和 `divergence`，未找到从走势选取 E、X 并判定背驰的实现。没有运行 CC。结论限于所存文件。

TDS 的合并、分型、笔和线段分别按 memo026、027、029、030 核对。memo020、021 保留早期定义和实现记录。\[25\]\[26\]\[18\]\[10\]\[27\]\[28\] 本次用共享扫描器定位中枢和计算外围，独立比较程序放在试验目录。两程序共用柱值和上游结果，不能相互验证这些输入。\[17\]\[29\]\[30\]

#pagebreak(weak: true)
== References
<references>
+ #link("memoWX_041_howToDefineAConcept.md")[WX 041 howToDefineAConcept]
+ #link("memoWX_040_definitionAboutDefinition.md")[WX 040 definitionAboutDefinition]
+ #link("memoWX_043_Chan_zhongshu.md")[WX 043 Chan zhongshu]
+ #link("../../references/chan_theory/027.md")[《教你炒股票》第 27 课]
+ #link("../../references/chan_theory/037.md")[《教你炒股票》第 37 课]
+ #link("../../references/chan_theory/024.md")[《教你炒股票》第 24 课]
+ #link("../../references/chan_theory/064.md")[《教你炒股票》第 64 课]
+ #link("../../references/chan_theory/025.md")[《教你炒股票》第 25 课]
+ #link("../../references/chan_theory/042.md")[《教你炒股票》第 42 课]
+ #link("memoWX_030_Chan_xianduan.md")[WX 030 Chan xianduan]
+ #link("memoWX_022_Chan_zhongshu.md")[WX 022 Chan zhongshu]
+ #link("memoWX_023_Chan_zoushi.md")[WX 023 Chan zoushi]
+ #link("memoWX_045_Chan_beichi.md")[WX 045 Chan beichi]
+ #link("memoWX_024_Chan_beichi.md")[WX 024 Chan beichi]
+ #link("memoKWX_012_Chan_beichi.md")[KWX 012 Chan beichi]
+ #link("../../artifacts/mas/define-beichi-048/inputs/provenance.md")[豆粕原始图表及四组输入的校验]
+ #link("../../artifacts/mas/define-beichi-048/README.md")[十课试跑的记录和复算方法]
+ #link("memoWX_029_Chan_bi.md")[WX 029 Chan bi]
+ #link("memoWX_028_biFamily.md")[WX 028 biFamily]
+ #link("memoWX_025_Chan_buysellpoint.md")[WX 025 Chan buysellpoint]
+ #link("../../references/chan_theory/029.md")[《教你炒股票》第 29 课]
+ #link("../../references/chan_theory/064/image001.jpg")[第 64 课原图]
+ #link("../../references/cc_algo/local_snapshot/374268381a3e/README.md")[CC 本地源码选本说明]
+ #link("../../references/cc_algo/local_snapshot/374268381a3e/src/cc/algo/engine.py")[CC 走势读取方法]
+ #link("memoWX_026_MergedKlineFamily.md")[WX 026 MergedKlineFamily]
+ #link("memoWX_027_fenxingFamily.md")[WX 027 fenxingFamily]
+ #link("memoWX_020_Chan_bi.md")[WX 020 Chan bi]
+ #link("memoWX_021_Chan_xianduan.md")[WX 021 Chan xianduan]
+ #link("../../src/chanlab/algo/_zhongshu_scan.py")[TDS 中枢扫描]
+ #link("../../src/chanlab/algo/_zoushi_scan.py")[TDS 外围与分组]
