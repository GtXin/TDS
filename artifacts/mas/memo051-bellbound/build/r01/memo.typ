
#set document(title: "Bellbound", author: "TDS", keywords: ("WX051", "Bellbound", "AAPL"))
#let ink = rgb("#183441")
#let teal = rgb("#155864")
#let muted = rgb("#456873")
#let sans = ("Helvetica Neue", "Arial", "Liberation Sans")
#set page(paper: "a4", margin: (x: 19mm, top: 18mm, bottom: 18mm),
  header-ascent: 4mm, footer-descent: 5mm,
  header: [
    #set text(font: sans, size: 8.4pt, fill: muted, weight: "medium")
    WX 051 #h(.5em) / #h(.5em) BELLBOUND #h(1fr) TDS #h(.6em) · #h(.6em) 24 DEC 2026
    #v(2pt)
    #line(length: 100%, stroke: 0.55pt + rgb("#9ebcbf"))
  ],
  footer: context [
    #set text(font: sans, size: 8.5pt, fill: muted)
    #align(right)[#counter(page).display("1") #h(2pt) / #h(2pt) #counter(page).final().first()]
  ])
#set text(font: ("Times New Roman", "Liberation Serif"), size: 11.7pt, fill: ink, lang: "en")
#set par(justify: false, leading: .45em, spacing: .63em)
#set heading(numbering: none)
#show heading: set text(font: sans, fill: teal)
#show heading: set block(above: 11pt, below: 6pt, sticky: true)
#show heading.where(level: 1): set text(size: 23pt, weight: "bold")
#show heading.where(level: 2): set text(size: 15pt, weight: "bold")
#show heading.where(level: 3): set text(size: 12.3pt, weight: "bold")
#show heading.where(level: 3): set block(above: 8pt, below: 4.5pt)
#show link: set text(fill: rgb("#165e88"))
#show link: underline.with(offset: 1.5pt, stroke: 0.38pt + rgb("#7fa9bc"))
#show raw: set text(font: ("Menlo", "Liberation Mono"), size: 9.8pt)
= Bellbound
<bellbound>
#box(image("/artifacts/mas/memo051-bellbound/stage/memoWX_051_Bellbound/Eyegorithm_logo_crop.png", width: 25.0%))

== 000 --- Background
<000--background>
In Bellbound the player guides Purl, a fox courier, from Friday's closing price to Monday's in one jump~\[1\].

WX047 proposed restyling a Chan chart without moving its marks~\[2\]. In Fieldwork the player finds the prices three moves share, adds a day and checks again~\[3\]. Bellbound makes the chart the course. LittleBigPlanet suggested the stitched felt and miHoYo the colour coding~\[2\].

#link("../../artifacts/mas/bellbound/index.html")[Play Bellbound] · #link("../../artifacts/mas/bellbound/gameplay.mp4")[Watch the run]

=== 000-a --- Reading the Course
<000-a--reading-the-course>
We start with two weekends in 001. Missing dates set the gap and closing prices set the rise. The test in 002 finds a way through every sample course.

#box(image("/artifacts/mas/memo051-bellbound/stage/memoWX_051_Bellbound/route.png", width: 100.0%))

== 001 --- Two Weekends
<001--two-weekends>
=== 001-a --- The First Jump
<001-a--the-first-jump>
Thimble Peaks has one platform per trading day for 50 days of Apple stock. Closing prices set the heights on one scale~\[1\]. Each missing date adds a fixed width and one pennant to the gap, up to three~\[4\].

Apple closed at \$129.50 on Friday 20 February 2015. The player holds the right arrow to run and holds Space near the middle of Friday's platform. Purl lands on Monday 23 February at \$133.00, a rise of \$3.50~\[5\]\[6\].

#box(image("/artifacts/mas/memo051-bellbound/stage/memoWX_051_Bellbound/first-jump.jpg", width: 100.0%))

#pagebreak(weak: true)
=== 001-b --- The Second Jump
<001-b--the-second-jump>
Purl can collect the first star by touching it. It hangs over 26 February, the eighth trading day. Its volume of 91,287,500 shares was the highest in the first 17 days~\[5\]. We need nine more days after the eighth to know this. The same rule applies to days 18 to 34 and 35 to 50. Ties go to the earliest day~\[4\].

The next gap is just as wide. Apple closed at \$128.46 on Friday 27 February. On Monday 2 March it opened at \$129.25 and closed at \$129.09~\[5\]. The gain of \$0.63 from Friday's close raises the platform. The loss of \$0.16 from Monday's open makes it coral. A gain from the open gives mint and no change gives slate~\[1\].

#box(image("/artifacts/mas/memo051-bellbound/stage/memoWX_051_Bellbound/readings.png", width: 100.0%))

C pauses play. The arrow keys select a day to check its prices. Purl finishes at the bell after day 50, with or without stars~\[1\].

== 002 --- Route Check
<002--route-check>
The 506 trading days give 457 possible starts for a course of 50 days~\[5\]. A program tried different jump times for each start in three worlds~\[7\]. All 1,371 replays reached the bell~\[8\].

The test leaves open how hard players find the jumps and whether they learn to read charts. Bellbound gives no trading signals and takes no orders~\[1\].


#show heading.where(level: 2): set text(size: 12.3pt)
#set text(size: 10.5pt)
#set par(leading: .38em)
#set enum(spacing: .43em, numbering: n => [#text(fill:muted)[#n.]])

== References
<references>
+ #link("../../artifacts/mas/bellbound/README.md")[Bellbound, controls and course guide]
+ #link("memoWX_047_ChanVisualStyle.md")[WX047, Chan Charts in Game Styles]
+ #link("../../artifacts/mas/market-workshop/README.md")[Fieldwork, Making a Market Chart Playable]
+ #link("../../artifacts/mas/bellbound/core.js")[Bellbound, course construction] and #link("../../artifacts/mas/bellbound/terrain.js")[pennants]
+ #link("../../artifacts/mas/market-workshop/finance-charts-apple.csv")[Plotly, Apple daily prices and volume]
+ #link("../../artifacts/mas/memo051-bellbound/build/first-landing.log")[First jump, recorded landings]
+ #link("../../artifacts/mas/bellbound/check_routes.cjs")[Bellbound, route search and replay]
+ #link("../../artifacts/mas/memo051-bellbound/build/routes.log")[Route check, 24 December 2026]
