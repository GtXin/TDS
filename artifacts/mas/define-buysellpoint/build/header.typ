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
