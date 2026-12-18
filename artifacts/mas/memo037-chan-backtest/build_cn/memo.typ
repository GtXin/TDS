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

#set text(font: ("Times New Roman", "Songti SC"), size: 11pt, lang: "zh", region: "cn")
#set par(justify: false, leading: 0.8em)
#set heading(numbering: none)
#show heading: set block(above: 1.3em, below: 0.7em, sticky: true)
#show figure: set figure(supplement: none)
#show figure.where(kind: table): set block(breakable: true)
#show table: set text(size: 9.5pt)
#show table.cell: set align(left)
#show table.cell.where(y: 0): set text(weight: "bold")
#set table(inset: 5pt, stroke: 0.4pt + rgb("#b8c0ca"))
#show link: set text(fill: rgb("#1f5a99"))


= 缠论三类买卖点回测：用 TDS 现有数据
<缠论三类买卖点回测用-tds-现有数据>
#box(image("/docs/memo/memoWX_037_ChanBacktest/Eyegorithm_logo_crop.png", width: 2.29167in))

== 000 --- 结论
<000--结论>
memo036 讲清了三类买卖点的定义，也指出原文没有用数据检验过
\[1\]。本备忘录用 TDS
里现有的两份行情补上这一步，看照着定义做能不能赚钱。

#strong[在这两份数据上，没有看到能稳定赚钱的证据。]

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (23.4%, 10.64%, 6.38%, 10.64%, 10.64%, 10.64%, 27.66%),
    align: (auto,auto,auto,auto,auto,auto,auto,),
    table.header([主方案], [交易笔数], [胜率], [扣成本前], [扣成本后], [最大回撤], [随便挪动也不比它差的比例],),
    table.hline(),
    [豆粕15分钟，笔级别], [40], [38%], [+4.0%], [-0.1%], [21.2%], [42%],
    [焦煤5分钟，笔级别], [34], [29%], [+10.6%], [+7.4%], [20.6%], [30%],
    [焦煤1分钟，笔级别], [163], [21%], [-23.5%], [-38.6%], [45.0%], [83%],
    [豆粕15分钟，线段级别], [5], [0%], [-19.8%], [-20.2%], [24.5%], [93%],
    [焦煤5分钟，线段级别], [7], [14%], [-34.3%], [-34.9%], [42.3%], [97%],
  )]
  , kind: table
  )

]
收益是各笔相加，每笔本金相同，不加杠杆，也不复利。最后一列的算法见004节。比例越小，越难用运气解释。

- 唯一赚钱的是焦煤5分钟，但几乎全靠8月的一笔交易，去掉它就亏15.0%。把笔的最小距离放宽一根，也会从赚7.4%变成亏12.4%。所以这个盈利不能算数。
- 事后看图，笔级别三组都赚25%到39%。差别在于买卖点要等后面的走势走出来才能确认，确认时价格已经走掉一截。
- 第一类和第二类买卖点太少，五组加起来只有30个，这次下不了结论。
- 这次只说明，按这里写死的规则，在这两份数据上没有看出效果，不能说明缠论整体有没有用。数据少，波动又大，笔级别扣成本前大约要赚到36%到43%，才能和运气分开；效果小一些，这次看不出来。

每一笔交易都单独画了图，共249张，可以自己逐笔检查：#link("memoWX_037_ChanBacktest/memoWX_037_windows.pdf")[逐笔窗口图]。

== 001 --- 窗口怎样一根一根打开
<001--窗口怎样一根一根打开>
回测最容易犯的错是偷看后面的数据。缠论尤其要小心，因为笔和线段会随着新K线改画，事后看图，转折点早就定好了。这次的做法是从左到右，每次只打开一根K线。

- 走到第 t 根时，只用第1根到第 t 根重新画分型、笔、线段和中枢。
- 最新完成的一段如果构成买卖点，就记下来，在第 t+1 根的开盘价成交。
- 再打开下一根。后来图改画了，信号消失了，这笔交易照样算数。

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_037_ChanBacktest/f01_windows.svg", width: 100.0%))

#strong[图1.]
豆粕15分钟上的两笔第三类买点，一赚一亏。盈利和亏损的交易分别按收益排序，各取接近正中间的一笔，没有挑选。橙框是中枢，蓝线是笔，圆圈是买点，红三角买入，绿三角卖出，虚线是失效价。

]
从图1可以看到，圆圈和红三角之间隔着一段。圆圈是真正的低点，可是当时还不知道它是低点，要等后面向上的一笔出来才能确认。笔级别的信号，从低点到确认，中位数是11到13根K线，这时价格一般已经走掉0.4%到0.6%。线段级别更慢，要41到53根，走掉1.7%到2.4%。

== 002 --- 数据
<002--数据>
TDS 里真实的行情只有两份，其余都是它们的副本。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (26.68%, 27.96%, 45.36%),
    align: (auto,auto,auto,),
    table.header([], [豆粕主力连续 \[2\]], [焦煤主力连续 \[3\]],),
    table.hline(),
    [周期], [15分钟], [1分钟，另外合成了5分钟],
    [时间], [2024-10-28 到 2026-08-19], [2026-04-27 到 2026-11-09],
    [K线数], [10,060], [44,375；合成后8,876],
    [笔、线段级别的中枢], [59个、8个], [5分钟59个、8个；1分钟笔级别236个],
  )]
  , kind: table
  )

]
焦煤的1分钟和5分钟是同一段行情，不能当成两份独立的证据。焦煤1分钟没有做线段级别，因为逐根重算太慢。

#strong[换月跳空。]主力合约换月时，连续图上会跳一下，这个差价赚不到。这里把换月后的价格整体缩放，让跳空变成零，所以图上的价格和行情软件里的不完全一样。文件里没有合约代码，换月的位置是从日期和跳空推断的：豆粕6处，焦煤1处，列在
`plan.md` 里
\[4\]。焦煤2026年8月18日的跳空最大，有12.9%。豆粕2025年4月7日的8.2%可能有一部分是真实行情，也一起去掉了。

#strong[涨跌停。]封板时不能按涨停价买，也不能按跌停价卖。数据里没有涨跌停价，所以把价格连续30分钟一动不动当作封板，共三次：焦煤2026年5月25日和6月9日，豆粕2026年3月9日。判断封板用到了随后30分钟的价格，但只影响能不能成交，不影响信号。这次只推迟了两笔平仓，结果都变差了。

== 003 --- 规则
<003--规则>
买卖点、进出场和成本的规则，在看到结果之前就写进了 `plan.md`
\[4\]。看到首轮结果后又改了几处，见006节。合并K线、分型、线段和中枢直接用
TDS
现有的程序。笔为了能逐根更新，重写了一遍，抽查结果和现有程序一致。主方案用的是笔和线段的强模式，TDS
的默认设置是弱模式。买卖点的判断是新写的，TDS 里原来没有。

=== 级别
<级别>
原文里最低级别的中枢由线段构成
\[1\]。这样做信号很少，所以又做了一组用笔构成中枢的。后者是常见的做法，不是原文的定义。

=== 三类买点
<三类买点>
卖点方向相反，规则相同。

- #strong[第一类。]下跌中先后有两个互不重叠的中枢，离开第二个中枢的走势创出新低，力度却比两个中枢之间那一段弱。力度用
  MACD 柱子的面积来比。跌破这个低点就失效。
- #strong[第二类。]第一类买点之后，第一次回落没有跌破那个低点。失效价相同。
- #strong[第三类。]价格向上离开中枢，回落时没有碰到中枢上沿 ZG。收盘跌破
  ZG 就失效。

=== 进出场和成本
<进出场和成本>
- 出现买点就做多，出现卖点就做空。
- 出现反向信号，或者收盘越过失效价，就在下一根开盘离场。如果是反向信号，同时反手；这个信号自己也已经失效时，只平仓，不反手。
- 每次买或卖，成本算一跳再加万分之一。持仓跨过换月时，多算一次平仓和开仓。这是假设，不是你的真实费率。

== 004 --- 结果
<004--结果>
#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_037_ChanBacktest/f02_equity.svg", width: 100.0%))

#strong[图2.]
蓝线是逐根推进的结果。灰线用的是最后定下来的图，并假设在转折点后的下一根就成交，这在当时做不到。两条线的差距就是偷看未来带来的虚假收益。

]
豆粕笔级别大部分时间在零线以下。焦煤5分钟到8月中旬才稳定在零线以上，而且几乎全靠一笔交易：8月4日做多，9月1日离场，赚22.4%。去掉这一笔，合计是亏15.0%。这笔交易中间跨过8月18日的换月，12.9%的换月跳空已经扣掉，没有算进收益。

线段级别的主方案事后看也亏，可能不只是确认得晚。不过每组只有5到7笔，换个设置事后看又有赚的，所以下不了结论。

=== 会不会只是运气
<会不会只是运气>
行情本身有涨有跌，随便持有一段也可能赚钱，所以要有一个对照。做法是保留同一套买卖节奏，把它整体往后挪一根、两根、三根，直到挪遍全部数据，挪出末尾的部分接回开头，看有多少种挪法赚得不比原来少（不计成本）。

豆粕笔级别有42%，焦煤5分钟有30%，焦煤1分钟有83%。一般要低于5%，才值得认真对待，这里没有一组接近。

=== 换一种做法，结果还在不在
<换一种做法结果还在不在>
#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_037_ChanBacktest/f03_variants.svg", width: 100.0%))

#strong[图3.] 深蓝是主方案，灰色是每次只改一处设置的结果。笔弱模式是 TDS
里笔的另一种设置，两个分型之间的最小距离放宽一根；它不是原文的新笔。线段弱模式是
TDS 里线段的另一种设置。

]
豆粕换成笔弱模式，从不赚不亏变成赚10.6%，焦煤5分钟却从赚变亏。焦煤1分钟怎么设都亏。如果只挑好看的那个报告，就会得出错误的结论。规则要是真有用，改这么一点不会就由赚变亏。

“不等下一笔确认”是提前进场的做法，看到首轮结果之前没有写进计划，是后来加的对照。三组都更差。信号早了，但约六成的信号后来消失了；主方案里，笔级别消失的只有6%到9%。

== 005 --- 分三类来看
<005--分三类来看>
交易的盈亏受进出场规则影响，所以再单独看买卖点本身。

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (47.83%, 17.39%, 17.39%, 17.39%),
    align: (auto,auto,auto,auto,),
    table.header([主方案的信号数], [第一类], [第二类], [第三类],),
    table.hline(),
    [豆粕15分钟，笔级别], [3], [2], [64],
    [焦煤5分钟，笔级别], [2], [1], [64],
    [焦煤1分钟，笔级别], [12], [9], [248],
    [豆粕15分钟，线段级别], [0], [0], [8],
    [焦煤5分钟，线段级别], [1], [0], [7],
  )]
  , kind: table
  )

]
=== 第三类
<第三类>
原文说，第三类买点之后会出现更高的价格
\[1\]。这里检验一个具体的说法：信号确认以后，价格会先越过离开段的高点，还是先跌回中枢。

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_037_ChanBacktest/f04_race.svg", width: 100.0%))

#strong[图4.]
右边的数字是成功次数和总次数。确认时价格已经越过端点或已经跌回中枢的，不算在内；笔级别三组里，确认时已经越过端点的依次有10次、10次和45次。最下面两行的灰带很宽，是因为次数太少。

]
成功率有六成多，看起来不错。可是确认的时候，价格离高点往往比离中枢近，毫无规律的价格也能有六成多。豆粕应有37.0次，实际36次；焦煤5分钟应有33.3次，实际33次；焦煤1分钟应有120.9次，实际124次。差别都在正常波动之内。所以六成多的成功率，光凭起点的位置就能解释，看不出第三类买点另外有预测能力。

=== 第一类和第二类
<第一类和第二类>
焦煤1分钟的12个第一类信号，确认后约三分之一天平均朝有利方向走了1.1%，9个第二类走了1.0%。单看这两项，靠运气做到的机会分别只有0.7%和1.6%。

全部结果里只有这里有点苗头，但还不能当真。这样的组合一共看了几十个，碰巧有一两个好看很正常。第二类又紧跟在第一类后面，两项不是独立的证据。按照交易规则单独做，10笔第一类反而亏9.3%，9笔第二类赚2.4%。要看它是不是真的，得换一份新数据再测。

== 006 --- 代码和审查
<006--代码和审查>
回测代码和你的代码分开放，`src/`、`tests/` 和原始数据都没有改。

自己做的检查，全部通过：

- 在豆粕和焦煤5分钟上取158个位置截断数据（130个随机，28个固定），从头用
  TDS 现有程序计算，笔全部一致；其中抽查的中枢也一致。
- 把某根K线以后的数据全部换掉再跑一遍，之前的信号没有变化，说明没有偷看未来。笔级别三组和豆粕线段级别都查过，焦煤5分钟线段级别没有查。随机数据只用在这类检查里，上面的成绩都来自真实行情。
- memo036
  的例子，程序给出的买点是52、57、76，卖点是74、64，和手工推导一致。
- 盈亏用两种方法计算，结果相同。

另一个 AI 代理没有看代码，只照着 `plan.md`
自己写了一遍。五组主方案的信号全部一致。豆粕和焦煤5分钟的四组，首轮的每笔交易也一致；焦煤1分钟有几笔不同，原因是对已经失效的信号处理不同。它读过代码后指出了几处问题，下面的修正是在这之后做的，由第三个代理检查过。首轮结果保存在
`first_run/` \[4\]：

- #strong[涨停时成交。]焦煤2026年5月25日白天一直封在涨停，首轮却在那里买回了空单。改正后，焦煤5分钟从赚12.5%降到赚7.4%，焦煤1分钟也多亏5%。
- #strong[反向信号。]信号出现时如果已经失效，首轮完全不理会它。现在照原计划平仓，但不反手。焦煤1分钟因此又多亏1.6%。
- #strong[概率的算法。]005节的理论值原来略高，现在把最小变动价位算进去了。

== 007 --- 局限
<007--局限>
- 数据太少。线段级别每组只有8个中枢，两个品种也代表不了整个市场。
- 两份程序都用了 TDS
  的合并K线、分型和线段程序，也照同一份规则。如果这些地方本身有错，互相核对发现不了。
- 第一类买点的判断作了简化。没有检查 MACD
  是否先回到零轴附近，也没有检查九段以上的中枢是否已经升级。按原文更严格地做，第一类会更少。
- 只用了一个级别，没有做区间套。原文强调多级别配合，这次没有检验。
- 每笔本金固定，持仓中调整手数的成本没有算。复核估计，豆粕和焦煤5分钟约0.5%，焦煤1分钟约1.2%，真实结果会再差一点。

== 008 --- 下一步
<008--下一步>
最需要的是更多数据，然后用同一套规则原样再跑，不再改动。

- 找5年以上的5分钟或15分钟数据，最好有多个品种，并带合约代码和涨跌停价。
- 重点看第一类和第二类买卖点后面的有利走势，在新数据上还会不会出现。现在这只是一个猜想。
- 换成你的真实费率。

== References
<references>
+ #link("memoWX_036_ChanTheoryOverview_CN.md")[memoWX\_036 缠论总览]：003节中枢，005节背驰，006节三类买卖点，010节说法和依据。
+ 豆粕主力连续15分钟：`references/proj009data/dce-kqm-m-15m.csv`。
+ 焦煤主力连续1分钟：`artifacts/mas/xianduan-newdata/run034/roundtrip/raw.csv`。
+ 回测文件夹 `artifacts/mas/memo037-chan-backtest/`：`plan.md`
  是规则和改动记录，`code/` 是程序，`results/`
  是全部结果，`reviews/independent/` 是独立复核。
