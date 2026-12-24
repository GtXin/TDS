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
  margin: (x: 22mm, y: 20mm),
  pagenumbering: "1",
  cols: 1,
  doc,
)

#set text(font: ("Times New Roman", "Liberation Serif", "Songti SC", "Noto Serif CJK SC", "WenQuanYi Zen Hei"), size: 10.6pt, lang: "en")
#set par(justify: false, leading: 0.62em)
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


= Chan\_zoushi --- 按memo041取得本级走势类型的定义（提案）
<chan_zoushi--按memo041取得本级走势类型的定义提案>
== 000 --- Scope
<000--scope>
本级走势类型需要一个能逐句裁决、能在数据上检验的定义。我们按memo041的八步程序\[1\]做了一次缩小规模的运行。对象是由memo022中枢\[2\]组成的本级走势类型：哪些中枢连成一段走势，它是盘整、上涨还是下跌，含哪些线段，此刻是否已经结束。

两名提案人各写一稿，数据检查淘汰了候选二。候选一经minimalist删减后再次进入第6步，按memo041记为第二轮，本文提出的就是这一版。它在随机路径和真实数据上从不收回“已结束”，13个案例中12个符合、1个部分符合；在40句抽样原文上留下五处冲突，另有一句两名审查者意见不一；禁连对前一段走势的回指若按memo041第003节第3问字面读法不被接受，候选一在第6步就应被拒。这些都要裁判决定。按memo041，冲突未决时不能打开封存的答疑，所以第8步没有执行，定义没有签署。

frame、案例和裁决D1--D6都由协调者代替裁判写成，不是Sid和KWX的决定。本文是#strong[提案]，状态 #strong[not ready]，不修改memo022、memo023\[3\]或共享算法。memo041原定签署之后才写memo，本文提前成文。

== 001 --- Definition (What)
<001--definition-what>
=== 001.a --- 判断对象与依赖
<001a--判断对象与依赖>
判断对象是同一级别、首尾相接、方向交替的一列已完成线段 `X[0:N]`，以及memo022在它上面找到的 `m` 个中枢 `Z0 … Z(m−1)`。对这样一列线段，定义要在最后一段处回答四件事：从第一个中枢起，中枢怎样分组成走势；每段走势的类型；每段走势含哪些线段；每段走势此刻是否已经结束。

“完成”在原文里至少有三个意思。本文只定义#strong[结束]：这段走势已经过去，下一段已经开始\[4,~L17:671, L42:106, L59:51\]。“够格”指走势已有最低限度的部件、随时可以结束\[4,~L18:40, L45:24\]，这种句子照样逐句裁决，但不决定结束与否。“可唯一分解”\[4,~L101:54\]在范围外。

memo022的中枢由三部分刻画。起段 `s` 是最早三段重合的第一段，核心 `[D,G]` 由这三段固定，单价也算。终段 `e` 是离开核心的那一段，它后面的回抽段 `q` 不回到核心时，中枢结束，触边算回到核心。中枢结束之前称为开放，开放的只可能是最后一个中枢，下一个中枢从 `e+1` 起找。

中枢从memo022继承三个已知缺陷：触边算回与第20课第三类买卖点的措辞冲突\[1\]\[4,~L20:74\]；中枢段数没有上限，而第33课说九段成更大中枢\[4,~L33:16\]；按memo022成员 `X[s:e+1]` 求外围时，相邻外围必然相交\[5\]。memo043的中枢提案\[6\]尚未就绪，本次不用。背驰和第三类买卖点不在依赖里。memo024的背驰由走势定义\[7\]，用它来定义走势的结束，就会在同一级别上绕回自身。

运行前，代理裁判写下待检验的四个命题和六项裁决：

#figure(
  align(center)[#table(
    columns: (8.2%, 91.8%),
    align: (auto,auto,),
    table.header([记号], [内容],),
    table.hline(),
    [C1], [任何走势终要结束，走势终完美\[4,~L17:29\]],
    [C2], [任何结束了的走势至少含一个中枢\[4,~L18:32\]],
    [C3], [任何走势都能分解成趋势与盘整\[4,~L17:21, L17:31\]],
    [C4], [走势的结束都由某级别的背驰造成\[4,~L33:58\]],
    [D1], [类型由中枢决定，不由高低点决定],
    [D2], [取同级别分解：中枢都在一个级别，盘整接盘整允许\[4,~L38:28\]],
    [D3], [外围重叠不算趋势；memo022的相邻核心总是分离，所以这正是核心分离而外围重叠的情形；更大中枢怎样形成在范围外\[4,~L20:38\]],
    [D4], [外围触边算重叠\[4,~L20:36\]],
    [D5], [不允许上涨接上涨、下跌接下跌，下称禁连\[4,~L19:515, L43:22\]],
    [D6], [中枢段数上限不决定，继承自中枢],
  )]
  , kind: table
  )

=== 001.b --- 定义草案：候选一第二轮
<001b--定义草案候选一第二轮>
#strong[一句话：本级走势是一个或几个相邻中枢所占的一段线段。相邻中枢的外围依次严格上移为上涨，依次严格下移为下跌，单独一个为盘整，同向趋势不能紧接同向趋势。一段走势在下一段走势出现时结束。]

+ #strong[外围区间。] 已结束的中枢 `Zi`，外围 `[DD_i, GG_i]` 取 `X[s_i]` 到 `X[e_i−1]` 的最低价和最高价，终段不算。开放的中枢取 `X[s_i]` 到 `X[N−2]`，最后一段不算；开放中枢只有三段时，外围只取前两段。这是我们的选择，依据是第20课“围绕中枢的波动”\[4,~L20:36\]。第20课的GG、DD只取与中枢方向一致的Z段\[4,~L20:66\]，本文的 `GG`、`DD` 取全部成员段，两者一般不同。
+ #strong[相邻关系。] `DD_{i+1} > GG_i` 为上移，`GG_{i+1} < DD_i` 为下移，其余为重叠，触边算重叠\[4,~L17:1155, L20:36, L20:38\]。
+ #strong[分组。] 从 `Z0` 起，每段走势从第一个尚未归属的中枢 `Za` 开始。
  - 如果 `Za` 到 `Za+1` 上移或下移，记方向为 `d`，并且禁连不阻止，这段走势就是趋势，取从 `Za` 起关系一直为 `d` 的最长一串中枢。`d` 为上移是上涨，为下移是下跌\[4,~L17:53, L35:16\]。禁连指前一段走势是方向 `d` 的趋势时，`Za` 不能再开一段同向趋势\[4,~L19:515, L43:22\]。禁连只在一段走势开头检查一次。
  - 其余情况，`Za` 单独成一段盘整\[4,~L17:51\]。最后一个中枢之后还没有中枢时也是这样，这时盘整是暂定的类型，后面来了中枢可能变成趋势\[4,~L17:553\]。
+ #strong[线段归属。] 一段走势从其第一个中枢的起段开始，到下一段走势第一个中枢起段的前一段为止。最后一段走势到 `X[N−1]`。第一个中枢之前的线段不属于任何走势。这是我们的选择。这样分界，趋势常常不在自己的极值处结束：真实数据中8段已结束的趋势全都以一段反向线段收尾。
+ #strong[结束。] 下一段走势一出现，这段走势就已结束；下一段还没有出现，就尚未结束。第35课说，最低级别的上涨“只要也只有”出现第N个中枢不再高于第N−1个，才可说结束\[4,~L35:16\]。

#strong[为什么“已结束”不会收回。] 关键在第1条和memo022的两条事实：开放的只有最后一个中枢，下一个中枢要到前一个结束后才开始找。所以 `Zi+1` 出现时，`Zi` 已经结束，外围不再变。`Zi+1` 开放期间，它的外围只增不减：每多一段，原来的最后一段进入外围；memo022在回抽段完成时结束中枢，回抽段是新的最后一段，终段恰是此前的最后一段，不进入外围。于是重叠、不上移、不下移一经成立就不再改变，上移和下移在后一个中枢结束前都还可能变成重叠。

设第 `k` 段走势的最后一个中枢是 `Zb`，下一个中枢是 `Zc`。如果第 `k` 段是方向 `d` 的趋势，而 `Zc` 到 `Zb` 仍可能是方向 `d`，`Zc` 按第3条并入第 `k` 段，第 `k` 段尚未结束。第 `k` 段是单个中枢、`Zc` 到它仍为上移或下移、禁连又不阻止时，也是这样。`Zc` 另起一段，只有三种原因：第 `k` 段是方向 `d` 的趋势而 `Zc` 已经不再是方向 `d`；第 `k` 段是单个中枢的盘整而关系为重叠；或禁连阻止，禁连只看更早的走势。第一种里“不是方向 `d`”一经成立就不再变，第二种的重叠也不再变，第三种所依赖的走势已经定下。所以“已结束”一旦给出就不会收回。在10,000条随机路径的每个前缀上检查，收回次数为0\[8\]。

#strong[检测步骤]，在已经存在的线段上运行：

+ 没有中枢，就还没有走势。
+ 按第1、2条求外围和相邻关系。
+ 按第3条从左向右分组。
+ 第 `k` 段走势：第 `k+1` 段存在就答“已结束”，否则答“尚未结束”。

这个定义只答“已结束”和“尚未结束”。开放中枢的关系仍可能沿前一段趋势的方向时，它归前一段走势；关系已与该方向相反或重叠时，它另起一段，前一段随即结束。所以只有最后一段可能尚未结束。最后一段的类型也是暂定的：盘整可能变成趋势，尚未结束的趋势也可能在开放中枢的外围变大后退回盘整。

“已结束不会收回”只对在固定的线段列表后追加已完成线段成立。memo030的线段在新K线到来时可能重画，那时中枢和走势都要按新的线段重算。C1作为待检验的命题保留，不由措辞决定。

=== 001.c --- 候选二与淘汰原因
<001c--候选二与淘汰原因>
候选一前后有两版，另加001.b的两句说明。“定稿”是提案人交出的最后一稿，第7步的数据和原文检查都在定稿上进行；minimalist的报告随后删去定稿中的七处语句，不加条款，得到“第二轮”，即001.b；第二轮又单独重跑了数据检查，原文检查没有重跑。定稿与第二轮的答案只在第5条不同，第二轮还删去了几句推论和重复：定稿的“已结束”另有一个限定，即下一段首中枢不在待定状态，并附有转变条件。001.b在第二轮文件之外加了两句说明，即禁连只在开头检查一次、最后一段的盘整是暂定类型，没有经审查者判过。

两名提案人分开写稿，定稿都加了禁连，第3条的分组规则写法不同、内容相同，但第1条的外围取法不同，分组仍可能不同\[9\]。候选一只答“尚未结束”或“已结束”。候选二多一种答案“没有结束”，在最后一段只有一个开放中枢时给出，意思是这段走势的结束点必在已有线段之后。另外两处差别是：候选二开放中枢的外围含最后一段，走势在两中枢之间的极值点分界。“推翻”指答了“没有结束”之后，这段走势的分界点后来落在当时已有的线段里。

候选二有两个独立的失败。第一个来自外围：开放中枢的最后一段后来可能成为终段，中枢一结束，终段被剔出外围，外围反而缩小，原来的重叠可能变成下移，分组随之改变，已答的“已结束”被收回。第二个来自“没有结束”这一答案和极值点分界：分界点常落在开放中枢之前已有的线段里，“没有结束”的说法随之落空。

002.d的例三是minimalist找到的一条路径\[10\]：候选二先答Z0所在的盘整“已结束”，再加一段，又改成Z0--Z1的下跌尚未结束，按第1条的答案在这条延续上始终是这段下跌。若下一端点不是16而是13，Z1的外围长到与Z0重叠，按第1条也会把尚未结束的下跌改成两段盘整；第1条保证的只是“已结束”不收回，最后一段的类型仍是暂定的。

在10,000条随机路径的每个前缀上，候选二给出的“已结束”被收回376次，“没有结束”被后来的分界点推翻8,686次。这里按答案次数计，一段走势在多个前缀上各算一次。四组真实数据上，同样按答案次数，每组各收回2次、推翻5到9次\[8\]。只把候选二的外围改成第1条的取法，随机路径上收回降为0，推翻仍有8,214次\[8\]；所以只修外围救不了候选二。按memo041，这是数据检查4的失败。候选二没有修复，留在记录里。

=== 001.d --- 与memo023的差别
<001d--与memo023的差别>
候选一的分组与memo023的默认分组差在两处：禁连，以及开放中枢的外围不含最后一段。在10,000条随机路径上，把这两处都关掉，分组与memo023完全相同；两处都在时，157条路径的分组与memo023不同。以第二轮自身为基准，单去掉禁连，35条路径的分组改变；单把开放中枢改回含最后一段，126条改变；两处在4条路径上同时起作用\[8\]。

禁连在真实数据上起作用。我们重跑memo023扫描器，weak/strong与weak/weak两组都分出了两段相连的下跌\[8\]。候选一把第二段下跌的两个中枢各记为一段盘整。第19课说“下跌+下跌还是下跌，只能算一个走势类型”\[4,~L19:515\]，意思是两段下跌合成一段；禁连没有把两段下跌合成一段：在真实数据上，它把第二段下跌拆成两段盘整；在第24句那类路径上，它把一段连续的下跌切成下跌、盘整、下跌。两种结果都不是该句要的合并，列入005。

结束条件也不同。memo023要等下一段的首中枢结束，候选一只要下一段出现。memo023的条件是为追加线段不改写而设，候选一用第1条的外围取法得到同样的稳定性；在两者分组相同的路径上，候选一的答案更早。

== 002 --- Algorithm (How)
<002--algorithm-how>
=== 002.a --- 算法问题陈述
<002a--算法问题陈述>
本节是取得定义的程序和检查，不是生产实现计划。目标是一个有独立证据、没有开放冲突的本级走势定义，而不是画出最多的趋势，也不是提高收益。运行目录为 `artifacts/mas/define-zoushi/`，运行记录逐步列出实际做了什么和与memo041的偏差\[11\]。

=== 002.b --- 八步执行记录
<002b--八步执行记录>
#figure(
  align(center)[#table(
    columns: (4.49%, 32.63%, 62.87%),
    align: (auto,auto,auto,),
    table.header([memo041步骤], [本次所做], [结果],),
    table.hline(),
    [1 Frame], [写frame与ground，列C1--C4], [代理裁判所写，未经确认],
    [2 Read], [13课进入抽签，封存其中8课的22条答疑；开放原文取含走势类型诸词的1,090行，再筛出1,138句；两名读者分开做卡片], [519行有卡片：两人都做424行，只A做49行，只B做46行],
    [3 Split], [分开“结束”“够格”“可唯一分解”三义], [只定义“结束”],
    [4 List], [13个价格路径案例，中枢都用memo022扫描器核对；D1--D6], [案例由协调者写，不是读者],
    [5 Propose], [两名提案人分开写稿], [分组相同，结束与分界不同],
    [6 Cut], [minimalist按六问审查两稿], [候选一删去七处语句，不加条款；指出候选二自相矛盾],
    [7 Data], [两个候选、候选一第二轮与memo023扫描器跑案例、10,000条随机路径和四组真实数据], [候选二收回与推翻，不通过；候选一两轮都没有收回，案例12部分符合；memo041检查3要求“尚未结束”能被更长路径变成“没有结束”，候选一不答“没有结束”，此项未满足；检查1只有一个程序；逐前缀按整段线段加长，不是按单根K线],
    [7 Text], [抽签40句，两名审查者按候选一定稿分开裁决，分歧行互看理由再判], [冲突五处，分组未变，第二轮照样承受],
    [8 Seal], [未执行], [冲突未决，封存不开],
  )]
  , kind: table
  )

=== 002.c --- Algorithm Tree
<002c--algorithm-tree>
#block(breakable: false)[
```text
冻结语料、frame、ground、案例与候选版本
├─ 第2步 封存22条答疑 → 两读者分开做卡片 → 合并519行
├─ 第3–4步 分义 → 13个案例 → D1–D6，代理裁判
├─ 第5步 两名提案人分开写稿
├─ 第6步 minimalist六问
│  ├─ 候选一：删七处，形成第二轮
│  └─ 候选二：外围取法与“已结束不再收回”的说法矛盾
├─ 第7步 数据：案例、随机路径、真实数据，收回或推翻即失败
│  ├─ 候选二：收回376次、推翻8,686次 → 淘汰
│  └─ 候选一与第二轮：0次收回；案例12部分符合，检查2未满足；检查3、检查1未满足
├─ 第7步 原文：40句抽样，分歧互看
│  └─ 候选一：五处冲突 → 送裁判
├─ 裁判决定五处冲突 → 修复或接受，再跑一轮全文
└─ 第8步 新读者复述与封存答疑 → 签署sheet，否则not ready
```

]
=== 002.d --- Detailed Implementation Logic and Numerical Examples
<002d--detailed-implementation-logic-and-numerical-examples>
下面例子的中枢由memo022扫描器算出，相邻端点之间各是一段线段，下标从0开始。例一、例二分别是运行案例表的案例1和案例9\[12\]。

#box(image("/docs/memo/memoWX_044_Chan_zoushi/f1-three-cases.png", width: 82.0%))

#strong[图1] 实色块是核心的价格区间，只画在起段起的三段上，不是memo022的时间---价格矩形；零高度的核心画成一条线。虚线框的高是第1条的外围，宽是参与计算外围的线段。底色和颜色表示中枢所属的走势，图中文字是该走势的类型和此刻是否结束。右图点线是候选二含最后一段时的外围。

#strong[例一]，端点 `12,10,13,11,20,16,19,17,28,24,27,25,35,31`：

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (16.95%, 22.03%, 30.51%, 30.51%),
    align: (auto,auto,auto,auto,),
    table.header([中枢], [核心], [外围，不含终段], [与前一个的关系],),
    table.hline(),
    [Z0], [`[11,12]`], [`[10,13]`], [---],
    [Z1], [`[17,19]`], [`[16,20]`], [`16 > 13`，上移],
    [Z2], [`[25,27]`], [`[24,28]`], [`24 > 20`，上移],
  )]
  , kind: table
  )

]
三个中枢连成一段上涨。后面没有新的走势，答“尚未结束”。若外围含终段，Z0的外围变为 `[10,20]`，与Z1重叠，上涨就不存在了。这就是第1条去掉终段的原因\[5\]。

#strong[例二]，端点 `26,28,26,33,24,27,18,22,13,16,9,18,9,14,9,11,7,9,2,5,3,6,3`：

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (22.37%, 20.77%, 28.11%, 28.76%),
    align: (auto,auto,auto,auto,),
    table.header([中枢], [核心], [外围], [与前一个的关系],),
    table.hline(),
    [Z0], [`[26,28]`], [`[24,33]`], [---],
    [Z1], [`[13,16]`], [`[9,22]`], [`22 < 24`，下移],
    [Z2], [`[9,9]`], [`[7,11]`], [与Z1重叠],
    [Z3，开放], [`[3,5]`], [`[2,6]`，取 `X18` 到 `X20`], [`6 < 7`，下移],
  )]
  , kind: table
  )

]
分组按第3条逐个进行。从Z0开始，Z0到Z1下移，前面没有走势，是一段下跌；Z1到Z2重叠，下跌停在Z1。从Z2开始，Z2到Z3下移，但前一段是下跌，禁连阻止，Z2单独成盘整。从Z3开始，后面没有中枢，Z3暂为盘整。结果是下跌Z0--Z1已结束，盘整Z2已结束，Z3所在的走势尚未结束。不加禁连时，Z2与Z3会连成第二段下跌，出现下跌接下跌。Z3开放，它到Z2的下移还没定下来；以后即使变成重叠，Z2也仍然单独成盘整，答案不变。

#strong[例三]，端点 `30,22,27,23,26,12,15,10,14,11,23`，见图1右，说明第1条为什么不算开放中枢的最后一段：

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (19.91%, 16.18%, 26.58%, 37.33%),
    align: (auto,auto,auto,auto,),
    table.header([中枢], [核心], [第1条的外围], [含最后一段的外围，即候选二],),
    table.hline(),
    [Z0，已结束], [`[23,27]`], [`[22,30]`], [`[22,30]`],
    [Z1，开放], [`[12,14]`], [`[10,15]`，取 `X5` 到 `X8`], [`[10,23]`，取 `X5` 到 `X9`],
  )]
  , kind: table
  )

]
按第1条，Z1在Z0之下，Z0--Z1是一段下跌，尚未结束。按候选二，Z1与Z0重叠，Z0单独成盘整，答“已结束”。再加一个端点16，Z1以 `X9` 为终段结束，外围是 `[10,15]`，两个候选都给出下跌Z0--Z1，尚未结束。候选二收回了它的“已结束”，第1条的答案在这条延续上没有变。

三个例子没有画出触边算重叠、第一个中枢之前的线段和只有三段的开放中枢，这些只由随机路径和案例表检查。

#strong[数据检查。] 随机路径取0到12之间的起点、步长1到4，10,000条中有9,691条出现重复价格，所以触边常见\[8\]。每条路径从空起逐段加长，在每个前缀上取答案，下表按答案次数计。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (34.09%, 18.18%, 29.55%, 18.18%),
    align: (auto,right,right,right,),
    table.header([检查], [候选一第二轮], [候选一定稿，按严格读法], [候选二定稿],),
    table.hline(),
    [“已结束”后来被收回], [0], [0], [376],
    [“没有结束”后来被推翻], [不答此项], [不答此项], [8,686],
    [“尚未结束”后来变成“已结束”], [75,637], [75,270], [26,096],
    [真实数据四组的收回或推翻], [0], [0], [每组7到11],
  )]
  , kind: table
  )

]
第三行是正常的转变：候选一第二轮共答“尚未结束”142,538次，其中75,637次在同一路径的更长前缀上变成“已结束”，其余到路径终点仍未结束。候选一定稿一列按协调者的严格读法计算，即下一段首中枢开放且关系为上移或下移时不答“已结束”。第二轮与这一列的分组和分界在每条路径上都相同，“已结束”的时刻在102条路径上更早。

条款见证，即改动一条后答案改变的随机路径数，候选一第二轮为：触边算重叠1,976条，外围去掉终段1,723条，开放中枢去掉最后一段126条，禁连35条。四条都有作用。

真实数据为memo022所用的10,060根15分钟K线与memo031的四组线段，四组是笔与线段各取strong或weak两种规则的组合\[13\]。候选一第二轮在四组的全长线段上都没有上涨，各有2段下跌，盘整4到9段\[14\]；在较短的前缀上，strong/strong与strong/weak曾暂定一段上涨，后来退回盘整：

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (16.83%, 9.9%, 15.84%, 29.7%, 27.72%),
    align: (auto,right,right,auto,auto,),
    table.header([Bi / XD], [线段], [中枢，含开放], [候选一第二轮], [memo023重跑],),
    table.hline(),
    [strong / strong], [53], [8], [下跌、盘整×3、下跌、盘整], [相同],
    [strong / weak], [57], [8], [下跌、盘整×3、下跌、盘整], [相同],
    [weak / strong], [79], [11＋1], [下跌、盘整×3、下跌、盘整×5], [第二段下跌后紧接一段下跌],
    [weak / weak], [89], [14＋1], [下跌、盘整×3、下跌、盘整×6], [第二段下跌后紧接一段下跌],
  )]
  , kind: table
  )

]
#strong[原文检查。] 1,138句先按标记筛去读者和编者的句子，剩830句，按种子4404从中抽出40句。审查者给每句一个标签：不是作者的话标“问题”，作者的话标memo041表中的裁决。3句被两人都标为“问题”。两名审查者按候选一定稿裁决，40句中标签相同35句；在37句作者原文上，裁决相同的先为32句，互看理由后为36句。第二轮只删去第5条的语句，分组未变，下面五处冲突都来自分组，第二轮照样承受；第7句原先靠定稿第5条中已删去的转变条件判为相符；协调者判断第二轮由第3条的暂定盘整给出同样的结论，这一点没有经两名审查者复核。两人都判为冲突的五句如下，“序号”是抽样序号：

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (5.46%, 39.89%, 54.64%),
    align: (auto,auto,auto,),
    table.header([序号], [原文], [冲突的路径],),
    table.hline(),
    [13], [第三类买点后“中枢新生，就形成一个上涨的趋势”\[4,~L21:30\]], [上涨Z0--Z1，Z2与Z1重叠，Z3在Z2之上。禁连使Z2单独成盘整，Z3另起一段，新生的Z3不与Z2连成上涨],
    [16], [“若有Zn，使得dn\>ZG或gn\<ZD，则必然产生高级别的走势中枢或趋势及延续”\[4,~L23:220\]], [同第13句],
    [18], [“连接两同向趋势的盘整中枢，当然要比那两趋势的中枢级别高”\[4,~L25:118\]], [D2取同级别分解，中间的盘整与两段趋势同级],
    [24], [第N个中枢依次低于第N−1个，就是下跌的延续\[4,~L35:16\]], [下跌Z0--Z1，Z2与Z1重叠，Z2、Z3、Z4依次下移。禁连使Z2单独成盘整，Z3--Z4另成下跌，不是一段延续的下跌],
    [30], [5分钟中枢上移再形成新中枢就构成上涨\[4,~L53:44\]], [同第13句。一名读者在报告中对这一段的说话人存疑，卡片仍记为作者答疑],
  )]
  , kind: table
  )

]
第5句是C3\[4,~L17:21\]。一人判为被定义吞没，一人判为留待检验，互看理由后两人各自改到对方原先的判断，仍然不一致，送裁判。没有一句被判为“沉默”。

两名审查者是同一模型的两个代理，一致率偏高的成分无法排除。本次没有混入对照句，也没有做缺条款规则的抽查页。抽样前的标记筛选也筛掉了一部分作者原话，其中有第19课515行、第38课24行和第35课16行的关键句，所以五处冲突是偏少的估计。

=== 002.e --- Helper Functions / 验收合同
<002e--helper-functions--验收合同>
#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (30.38%, 69.62%),
    align: (auto,auto,),
    table.header([过程或文件], [输入与输出],),
    table.hline(),
    [`paths.py`], [端点价格 → memo022中枢与 `X[s:e]` 外围],
    [`find_cases.py`], [指定相邻关系模式 → 随机整数路径中的一例],
    [`trials/data_check.py`], [候选一定稿、候选二定稿、候选一第二轮与memo023扫描器 → 案例答案、逐前缀检查、条款见证、真实数据，写 `data_check.json`],
    [`trials/r1_cases.py`], [候选一第二轮 → 13个案例与四组真实数据的答案],
    [`trials/agreement.py`], [两份裁决 → 一致率与分歧行],
  )]
  , kind: table
  )

]
每个候选只有一个程序，由协调者照规则与检测步骤一起写成。memo041要求两人分开，一人从规则、一人从检测步骤各写一个程序，本次没有做到。

=== 002.f --- Pseudocode
<002f--pseudocode>
#block(breakable: false)[
```text
outer(Z_i):    closed → X[s_i] .. X[e_i − 1];  open → X[s_i] .. X[N − 2]
relation(i):   DD_{i+1} > GG_i → up;  GG_{i+1} < DD_i → down;  else overlap
movements = []; i = 0
while i < m:                          # centers Z_0 .. Z_(m−1)
    d = relation(i) if i + 1 < m else overlap
    if d != overlap and not (movements and movements[-1].kind == d):
        take i, i+1, … while relation stays d   → trend d
    else:
        take i alone                             → panzheng
for each movement k:
    first = s of its first center
    stop  = s of the first center of movement k+1, or N
    ended = movement k+1 exists
```

]
给定 `m` 个中枢，外围共访问 `O(N)` 段线段，关系与分组 `O(m)`。逐前缀检查是验收方法，成本 `O(N²)`，不属于定义。

== 003 --- Reasoning (Why)
<003--reasoning-why>
minimalist对候选一的六问结论如下\[10\]。

+ #strong[需要这个术语。] 没有走势，就说不出C1--C4，也说不出背驰和第一、二类买卖点所指的对象。
+ #strong[只是一个概念。] 一段带类型的线段，加上结束这一事件。
+ #strong[依赖落地，有一处待裁判。] 外围、关系与分组只用线段的高低点和memo022的 `s`、`e`、开放与否。禁连引用前一段走势，是同级别的回指。它只向时间更早的方向，第一段走势没有前一段，所以链条有底。memo041第003节第3问字面上拒绝同级别回指。若裁判按字面读，候选一在第6步就应被拒，运行要回到第5步。
+ #strong[只说它是什么。] “外围只增不减”是推论，已从条款移到001.b的说明。原第5条的转变条件是在预测之后会发生什么，已删去。
+ #strong[每条有用。] 触边、去终段、开放中枢去最后一段、禁连各有改变答案的路径，见002.d。“一个中枢只属一段走势”由第3条推出，已删去。原第5条“下一段首中枢不在待定状态”的限定，按minimalist的读法从不生效，已删去。协调者的程序当时把它读得更严，所以定稿与第二轮在102条路径上“已结束”的时刻不同，删后收回次数仍为0\[8\]。
+ #strong[没有更简单的同义条款。] 这一条是协调者的补充，minimalist第6问只比较了分界与答案的简繁。只看核心 `[D,G]` 时，memo022的下一个中枢从 `e+1` 起找，相邻核心总是分离\[3\]，相邻关系全是上移或下移，外围重叠断开趋势的情形就不存在了。案例表里核心分离、外围重叠的案例10和外围触边的案例11，答案都会改变\[12\]。

外围去掉终段和开放中枢去掉最后一段，看起来是计算上的选择，实际决定定义是否稳定。终段要等回抽段完成才知道，在那之前，最后一段可能就是将来的终段。把它留在外围里，就会出现候选二的失败。

== 004 --- Other Notes
<004--other-notes>
- 本次是memo041的缩小规模试跑，不是全量运行。偏差逐条记在运行记录里\[11\]：开放原文按词筛选，不是逐句全读；读者A的第7--32课按行做卡片，第30--108课按句；合格课13课，协调者设定抽满8课且满二十条答疑即止，实际抽8课，memo041要抽十五课；案例由协调者写；每个候选只有一个程序；原文检查只抽40句，不是全文一轮；没有对照句；候选一在第3问的读法未定时就进入了第7步。
- 运行中读者和提案人的文件有几次晚于完成通知落盘，有的代理被误停后重派，过程记在运行记录里。本文用到的全部文件都在磁盘上核对过，候选定稿附SHA-256。
- 所有读者、提案人、minimalist和审查者都是同一模型的代理。代理可能读过原文，封存也挡不住。
- 本地课文有缺字和删节\[15\]，“全部句子”只指本地副本里的句子。

== 005 --- Gaps and Pending Items
<005--gaps-and-pending-items>
#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (4.29%, 68.24%, 27.47%),
    align: (auto,auto,auto,),
    table.header([优先], [需要裁判决定], [决定之前的边界],),
    table.hline(),
    [1], [第13、16、24、30句：保留禁连D5与外围重叠断开趋势D3，还是改分组], [候选一不能通过第7步],
    [2], [第18句与D2：同级别分解还是非同级别分解], [盘整与趋势同级，与第25、29课不合],
    [3], [第5句：C3是否被定义吞没], [若吞没，需修复或把C3移出命题表],
    [4], [禁连对前一段走势的回指是否可接受], [若不可接受，候选一在第6步被拒，回到第5步],
    [5], [案例12：上涨后接同级盘整，原文要的是更大的中间盘整], [随D2一并决定],
    [6], [禁连把相连的同向下跌拆成下跌加盘整，或下跌、盘整、下跌，第19课却要合成一段；趋势常不在极值处结束；第17课答疑说外围轻微重叠的两个中枢在本级别看成一个中枢\[4,~L17:1155\]，第2条却给出两段盘整；D2所据第38课说同级别分解不定义中枢延伸、六段即成两段盘整\[4,~L38:24\]，与D6继承memo022无上限的中枢相冲突], [这三处都不在40句抽样中，是读卡片时发现的冲突，须裁判一并决定],
    [7], [继承自中枢：触边、段数上限、成员与外围], [由中枢自己的运行解决],
  )]
  , kind: table
  )

]
裁判决定之后，候选一要在全部开放原文上再跑一轮。全文通过，再由新读者复述规则、判五个案例，并由两名新审查者裁决封存的22条答疑，然后签署。#strong[本次交付是可审阅的044提案，没有签署sheet。]

== Appendix A --- Quotes from ChanOriginal
<appendix-a--quotes-from-chanoriginal>
=== A.1 --- 第17课：盘整与趋势的定义
<a1--第17课盘整与趋势的定义>
出处：#link("../../references/chan_theory/017.md")[017.md]，正文51、53行。\[4\]

#quote(block: true)[
缠中说禅盘整：在任何级别的任何走势中，某完成的走势类型只包含一个缠中说禅走势中枢，就称为该级别的缠中说禅盘整。
]

#quote(block: true)[
缠中说禅趋势：在任何级别的任何走势中，某完成的走势类型至少包含两个以上依次同向的缠中说禅走势中枢，就称为该级别的缠中说禅趋势。
]

=== A.2 --- 第35课：最低级别上涨何时结束
<a2--第35课最低级别上涨何时结束>
出处：#link("../../references/chan_theory/035.md")[035.md]，正文16行。\[4\] 001.b第5条的依据；同一行也是002.d原文检查第24句冲突的来源。

#quote(block: true)[
有一个最低级别中枢的走势，就是最低级别的盘整走势类型；有两个最低级别中枢的走势，就是最低级别的趋势走势类型，如果第二个中枢比第一个高，那就是上涨走势类型，反之就是下跌走势类型。一般来说，假设依次存在着N（娇注：N\>2）个中枢，只要依次保持着第N个中枢比N-1个高的状态，那么就是上涨走势类型的延续；依次保持着第N个中枢比N-1个低的状态，就是下跌走势类型的延续。显然，根据上面的定义，在最低级别的上涨里，只要也只有出现依次第N个中枢不再高于、即等于或低于第N-1个的状态，才可说这最低级别的上涨结束。最低级别下跌的情况与此相反。
]

=== A.3 --- 第20课：趋势中的中枢不能有任何重叠
<a3--第20课趋势中的中枢不能有任何重叠>
出处：#link("../../references/chan_theory/020.md")[020.md]，正文36、38行。\[4\] 001.b第2条与D3、D4的依据。

#quote(block: true)[
……而在趋势里，同级别的前后缠中说禅走势中枢是不能有任何重叠的，这包括任何围绕走势中枢产生的任何瞬间波动之间的重叠……
]

#quote(block: true)[
因此，如果三个连续次级别走势类型的重叠区间虽然不和前面的走势中枢有任何重叠，但围绕该中枢产生的波动触及前面走势中枢延续时的某个瞬间波动区间，这时候，就不能认为该走势类型是趋势，而只是产生一个更大级别的缠中说禅走势中枢……
]

省略号处是删去的编者注。

=== A.4 --- 第19课答疑与第43课：禁连
<a4--第19课答疑与第43课禁连>
出处：#link("../../references/chan_theory/019.md")[019.md]，答疑515行；#link("../../references/chan_theory/043.md")[043.md]，正文22行。\[4\]

#quote(block: true)[
怎么可能是连续三个下跌？下跌+下跌还是 下跌，只能算一个走势类型。
]

#quote(block: true)[
由于不允许“上涨+上涨”、“下跌+下跌”的情况，所以，这定理对实际操作就很有意义了。
]

=== A.5 --- 第38课：同级别分解
<a5--第38课同级别分解>
出处：#link("../../references/chan_theory/038.md")[038.md]，正文28行。\[4\] D2的依据。

#quote(block: true)[
因此，完全合理、不违反任何理论原则的，可以制定出这样的同级别分解规则：在某级别中，不定义中枢延伸，允许该级别上的盘整+盘整连接；与此同时，规定该级别以下的所有级别，都允许中枢延伸，不允许盘整+盘整连接；至于该级别以上级别，根本不考虑，因为所有走势都按该级别给分解了。
]

=== A.6 --- 第29课与第25课答疑：非同级别分解下的盘整级别
<a6--第29课与第25课答疑非同级别分解下的盘整级别>
出处：#link("../../references/chan_theory/029.md")[029.md]，正文49行；#link("../../references/chan_theory/025.md")[025.md]，答疑118行。\[4\] 第18句冲突的来源。

#quote(block: true)[
注意，这里的盘整的中枢级别一定大于下跌中的中枢级别，否则就和下跌的延伸或第一种该趋势最后一个中枢的级别扩展搞混了。
]

#quote(block: true)[
连接两同向趋势的盘整中枢，当然要比那两趋势的中枢级别高，否则就归到其中一个趋势去了。
]

=== A.7 --- 第42课答疑：判断结束的实际办法
<a7--第42课答疑判断结束的实际办法>
出处：#link("../../references/chan_theory/042.md")[042.md]，答疑106行。\[4\] 本文把它读作识别方法，不读作定义；背驰不在依赖中。

#quote(block: true)[
这个问题说过多次，趋势看背驰，盘整看第三类买卖点。
]

== Appendix B --- Notes from CC's implementation
<appendix-b--notes-from-ccs-implementation>
本次没有重新查看CC实现。CC的走势生命周期、相邻中枢关系与递归见memo023附录B\[3\]。

== References
<references>
+ memoWX\_041\_howToDefineAConcept，第001--005节。#link("memoWX_041_howToDefineAConcept.md")
+ memoWX\_022\_Chan\_zhongshu，001版本一与002。#link("memoWX_022_Chan_zhongshu.md")
+ memoWX\_023\_Chan\_zoushi，001版本零、002.d与附录B。#link("memoWX_023_Chan_zoushi.md")
+ 缠中说禅.《教你炒股票》第1--108课，本地副本含编者注。Lxx:n 指第xx课本地文件第n行。#link("../../references/chan_theory/")[references/chan\_theory/]
+ memoWX\_038\_zhongshuGapAnalysis，N2。#link("memoWX_038_zhongshuGapAnalysis.md")
+ memoWX\_043\_Chan\_zhongshu。#link("memoWX_043_Chan_zhongshu.md")
+ memoWX\_024\_Chan\_beichi，001。#link("memoWX_024_Chan_beichi.md")
+ 第7步数据检查脚本与结果。#link("../../artifacts/mas/define-zoushi/trials/data_check.py")[data\_check.py]、#link("../../artifacts/mas/define-zoushi/trials/data_check.json")[data\_check.json]、#link("../../artifacts/mas/define-zoushi/trials/c2_attribution.py")[c2\_attribution.py]
+ 两份候选定稿与校验和。#link("../../artifacts/mas/define-zoushi/candidates/")[candidates/]
+ minimalist报告。#link("../../artifacts/mas/define-zoushi/minimalist_report.md")[minimalist\_report.md]
+ 运行目录与运行记录。#link("../../artifacts/mas/define-zoushi/run_record.md")[run\_record.md]
+ 案例表。#link("../../artifacts/mas/define-zoushi/cases.csv")[cases.csv]
+ memoWX\_031\_xianduanFamily，003。#link("memoWX_031_xianduanFamily.md")
+ 候选一第二轮的案例与真实数据答案。#link("../../artifacts/mas/define-zoushi/trials/r1_cases.json")[r1\_cases.json]
+ memoWX\_036\_ChanTheoryOverview，000。#link("memoWX_036_ChanTheoryOverview.md")
