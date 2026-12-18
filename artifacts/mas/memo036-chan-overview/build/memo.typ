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

#set text(font: ("Times New Roman", "Songti SC"), size: 11pt, lang: "en")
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


= Chan Theory: An Overview from the Original Lessons
<chan-theory-an-overview-from-the-original-lessons>
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/Eyegorithm_logo_crop.png", width: 2.29167in))

== 000 --- Background
<000--background>
Chan theory (缠论) is a set of rules for dividing a price chart into
parts. Its author, who signed as 缠中说禅, published it as 108 blog
lessons between June 2006 and August 2008 under the title
《教你炒股票》. This memo explains the whole theory in English for an
engineer who has never met it. It starts from ordinary price bars and
ends with three kinds of buy and sell point, and with a list of what the
lessons leave open.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f01_memo_tree.svg", width: 100.0%))

#strong[Figure 1.] The memo as a tree. Sections 002 to 006 build one
object on top of another. Sections 007 to 009 show how the objects are
used. Sections 010 to 013 ask how far the results can be trusted.

]
The answer in short:

- A chart is cut into parts by fixed rules. Three overlapping parts make
  a center (中枢), and centers make a movement type (走势类型), which is
  either a trend or a consolidation.
- The same rule is applied again to the finished parts, so the chart
  gets levels (级别), from small to large.
- Buying and selling are considered only where a part ends. The lessons
  name three kinds of such points.
- The geometry is well defined up to a short list of gaps. The measure
  of strength is left approximate, and no lesson proves that the method
  is profitable.

What to read first:

+ Section 001 gives the whole idea on one picture.
+ Sections 003 and 006 hold the two ideas that everything else depends
  on, the center and the three points.
+ Section 010 separates what is claimed from what is shown.

=== Sources and how they are cited
<sources-and-how-they-are-cited>
The main source is the local copy of the lessons \[1\]. It lacks the
lesson text of 86, 87, 90, 91, 93, 98 and 104 to 108, has another
article in place of 103, opens 88 and 102 in the middle, and shortens
\99. The author's own blog still holds these texts, except 87, an
anecdote without theory \[2\].

- `[1, L17:45]` means lesson 17, line 45 of the local file.
- `R` in place of `L` means a comment or a reply by the author, which is
  weaker evidence.
- `[2, W91:10]` means paragraph 10 of lesson 91 on the author's blog.

Four words carry the weight of the evidence:

- "Defines" marks a definition in the lessons.
- "Argues" marks a statement given with some reasoning.
- "Claims" marks a statement given without proof.
- "This memo" marks our own inference or arithmetic.

This memo describes a theory and gives no trading advice.

== 001 --- The Theory on One Chart
<001--the-theory-on-one-chart>
A price chart is a long line of ups and downs with no obvious parts. Two
people can look at the same chart and disagree about where a fall began,
whether it is over, and which of the small moves matter. Chan theory
tries to remove that disagreement with three ideas.

+ #strong[Build the parts by rule.] Bars are joined into strokes (笔)
  and strokes into segments (线段). A segment is the smallest piece that
  the rest of the theory uses.
+ #strong[Repeat one rule upward.] Where three pieces in a row share a
  price range, that shared range is a center (中枢), a zone where buyers
  and sellers keep meeting. A stretch built around centers is a movement
  type (走势类型). Finished movement types then act as the pieces for
  the next larger level (级别).
+ #strong[Act only where a part ends.] A place where a part ends, or
  where a center is left for good, is a buy or sell point (买卖点).
  Everywhere else there is nothing to do at that level.

=== One example, used in the whole memo
<one-example-used-in-the-whole-memo>
Figure 2 shows a made-up price path. It falls from 100 to 52 and then
rises to 88. Each straight line stands for a whole segment, and its
strokes are not drawn. The prices have no unit. We chose the lengths of
the sixteen segments as 12, 8, 8, 8, 10, 6, 5, 6, 12, 6, 14, 10, 8, 12,
5 and 10 bars.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f02_one_chart.svg", width: 100.0%))

#strong[Figure 2.] The worked example. The fall has two centers, A and
B. The three kinds of buy point come after it, at 52, 57 and 76.

]
- The price falls from 100 to 80, then swings between 80 and 92. The
  zone shared by those swings is center A.
- It drops from 92 to 66 and swings again between 66 and 76. That is
  center B, entirely below A. Two centers, one below the other, make a
  falling trend (趋势).
- It drops once more, from 76 to 52. This last drop is weaker than the
  drop before it. It takes 32 bars to fall 24, where the earlier one
  fell 26 in 10 bars. The theory calls that divergence (背驰), and the
  low at 52 is the first kind of buy point.
- The price rises to 70 and falls back to 57. The end of that first
  pullback is the second kind.
- It rises to 80 and falls back only to 76, which is still above both
  zones in which price had been swinging since 66. They have been left
  upward, and 76 is the third kind.

=== The view behind it
<the-view-behind-it>
The author's view of the market is to classify, not to predict. He
writes that nothing can be predicted, but that the possible forms can be
listed with clear borders, and that the trader lets the market choose
among them \[1,~L45:28\].

He also splits the theory into two parts \[1,~L72:35\]. Morphology
(形态学) is the geometry: strokes, segments, centers and movement types.
Dynamics (动力学) is everything that compares strength, which includes
divergence \[1,~L72:47\]. He says that the geometry needs no assumption
about the market, and that dynamics needs two \[1,~L72:39\]. Trades must
stand once they are made, and traders must not all make the same trade
at the same moment \[1,~L30:27\] \[1,~L30:35\].

This split matters later. The geometry can be checked like a drawing.
The dynamics cannot, as long as strength has no exact measure.

== 002 --- From Bars to Segments
<002--from-bars-to-segments>
A bar (K线) gives four prices, and the theory keeps only two of them,
the high and the low \[1,~L62:28\]. The aim of this section is a clean
zigzag of segments (线段), built in three steps: fractals, strokes,
segments.

=== Merging bars and finding fractals
<merging-bars-and-finding-fractals>
The problem with raw bars is that one bar often lies inside its
neighbour, and such a pair has no direction. The lessons call this
inclusion (包含关系) and define a merge \[1,~L62:38\].

- When the move is up, the merged bar takes the higher high and the
  higher low.
- When the move is down, it takes the lower high and the lower low.
- The direction comes from the bar before the pair \[1,~L65:37\], and
  bars are merged one by one from left to right \[1,~L65:33\].
- One equal end is enough for inclusion \[1,~R75:80\].

Take four bars, written as \[low, high\]: \[10, 14\], \[12, 18\], \[13,
16\], \[11, 15\]. The third lies inside the second, and the second is
higher than the first, so the direction is up and the pair becomes \[13,
18\]. With a downward direction it would have become \[12, 16\].

Once no inclusion is left, three neighbouring bars can show a turn. A
top fractal (顶分型) is three merged bars in which the middle one has
both the highest high and the highest low. A bottom fractal (底分型) is
the mirror image \[1,~L62:32\]. The bars \[10, 14\], \[13, 18\], \[11,
15\] form a top fractal, and its top is 18. The word has nothing to do
with the fractals of mathematics, which are 分形 in Chinese
\[1,~L82:28\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f03_inclusion_fractal.svg", width: 100.0%))

#strong[Figure 3.] Inclusion and merging. Left, the four raw bars, with
the third inside the second. Right, the three merged bars, which form a
top fractal at 18.

]
=== Strokes
<strokes>
A stroke (笔) joins a neighbouring top and bottom, and the moves between
them are ignored \[1,~L62:36\]. Two fractals that sit too close together
would produce strokes from noise, so a minimum distance is needed. The
lessons give two versions.

- #strong[Old stroke.] At least one merged bar between the two fractals
  belongs to neither of them \[1,~L77:49\].
- #strong[New stroke.] The two fractals share no bar, and at least three
  original bars lie between the highest and the lowest bar
  \[1,~L81:117\].

Both stay in use. The author allows readers to use the new one, since
bar counts differ less between software packages, and says he keeps the
old one himself \[1,~R81:171\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f04_stroke.svg", width: 100.0%))

#strong[Figure 4.] Two smallest strokes. Left, the old rule, with one
free bar between the fractals. Right, a pair that passes only the new
rule. It has no free bar, but three original bars lie between the
extremes.

]
If several tops follow each other, a higher later top replaces the
earlier one \[1,~L77:65\]. The author argues from these rules that the
strokes of a given chart are unique \[1,~L77:59\].

=== Segments and how they end
<segments-and-how-they-end>
A segment (线段) has at least three strokes, and its first three strokes
must share a price range \[1,~L65:61\]. The number of strokes is odd, so
a segment that starts upward also ends upward \[1,~L77:73\].

A single stroke against the segment does not end it. Only another
segment does \[1,~L64:39\]. The exact test looks at the strokes that run
against the segment, which form its feature sequence (特征序列)
\[1,~L67:20\]. In an upward segment these are the downward strokes. Each
of them is treated like a bar, with a low and a high, and the sequence
is searched for a top fractal. Two cases follow.

- #strong[Case 1, no gap.] The first two elements of the fractal
  overlap. The segment ends at the top \[1,~L67:30\].
- #strong[Case 2, gap.] The first two elements do not overlap. The
  segment ends at the top only if the upward strokes after the top form
  a bottom fractal of their own \[1,~L67:34\]. They are the feature
  sequence of a possible downward segment.

Case 2 exists because a gap means that the turn against the old move is
weak, and the lessons ask for a second sign before they call the old
move over \[1,~L78:66\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f05_segment_end.svg", width: 100.0%))

#strong[Figure 5.] The two ways a segment ends. Left, case 1 ends at 22.
Right, case 2 has a gap from 16 to 18 and ends at 24 only when the
second sequence turns. The horizontal spacing is schematic.

]
- Case 1 uses the strokes 10→18→14→22→16→20→12. The downward strokes are
  \[14, 18\], \[16, 22\] and \[12, 20\]. The first two overlap, the
  middle one is highest, and the segment ends at 22.
- Case 2 uses 10→16→13→24→18→22→15→20→16→23. The first three downward
  strokes are \[13, 16\], \[18, 24\] and \[15, 22\], with a gap between
  16 and 18. The upward strokes after 24 are \[18, 22\], \[15, 20\] and
  \[16, 23\], and the middle one is lowest. That second fractal confirms
  the end at 24.

In practice a turning point is assumed first and then tested against the
two cases. If neither holds, the old segment goes on \[1,~L71:50\]. Two
rules on merging complete the test. Bars of the sequence are not merged
across the assumed turning point \[1,~L71:54\], but the second sequence
of case 2 is merged strictly \[1,~L78:66\]. If price passes the assumed
top before that second sequence turns, the old segment simply goes on
\[1,~L78:64\].

The extreme price of a segment can lie inside it and not at its end.
Before segments are used as pieces, each one is standardized, so that
its low and its high sit at its two ends \[1,~L78:70\]. The result is
one broken line like the one in Figure 2.

== 003 --- The Center
<003--the-center>
A center (中枢) marks a price range in which the market stayed for a
while. It is the range shared by at least three pieces in a row. At the
lowest level (级别) the pieces are segments (线段) \[1,~L63:23\], and we
use segments in this section. On higher levels the pieces are finished
movement types (走势类型) of the next lower level \[1,~L17:45\], which
section 004 explains.

Every later statement is about a piece entering a center, staying around
it or leaving it.

=== Its edges
<its-edges>
Center B in the example has the segments 66→74, 74→68 and 68→76. The
second one starts where the first ends and ends where the third starts,
so its two ends are already counted, and the first and the third are
enough. The lessons call them Z segments. They run in the direction in
which the center formed \[1,~L20:66\], here upward.

Let $d_1$ and $g_1$ be the low and the high of the first segment, and
$d_2$ and $g_2$ those of the third, which is the second Z segment. The
edges are

$ Z D = max \( d_1 \, d_2 \) \, #h(2em) Z G = min \( g_1 \, g_2 \) $

and the center is the interval \[ZD, ZG\] \[1,~L20:68\]. Two more
numbers describe how far price has swung around it. DD is the lowest low
and GG the highest high of all Z segments, and we call \[DD, GG\] the
swing range. The letters are the book's own names.

For center B the Z segments are \[66, 74\] and \[68, 76\]. This gives ZD
\= 68, ZG = 74, DD = 66 and GG = 76. Center A, from 80→90→82→92, gives
ZD = 82, ZG = 90, DD = 80 and GG = 92.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f06_center_anatomy.svg", width: 100.0%))

#strong[Figure 6.] The parts of center B. The filled box is \[68, 74\].
The dashed lines at 66 and 76 mark the full swing. The segments in grey
are not counted. The last of them shows the end of the center, because
the return stops at 64, below 68.

]
Which segment comes first matters. In a fall we start counting with the
first upward segment, so 92→66 belongs to the drop and not to the
center. The author confirms this in replies for a rise, where the center
is counted from the high and runs down, up, down \[1,~R25:244\]. A fall
is the mirror image. He adds that this holds in the standard division,
since a chart can have other readings (section 008) \[1,~R64:531\].

=== How a center ends
<how-a-center-ends>
A center ends when one piece leaves it and the next piece, coming back,
does not return inside \[1,~L18:64\]. In the example the fall 76→58
leaves center B, the return 58→64 stops below 68, and B is finished.

=== What can happen next
<what-can-happen-next>
The interval \[ZD, ZG\] is fixed by the first three segments. After
that, only three things can happen \[1,~L20:70\] \[1,~L20:72\]. We say
that two ranges touch when they share at least one price.

+ #strong[Extension (延伸).] Later Z segments still touch \[ZD, ZG\],
  and the center goes on \[1,~L20:70\].
+ #strong[New center (新生).] The price leaves, and a new center of the
  same size forms whose swing range does not touch the old one
  \[1,~L20:36\].
+ #strong[Expansion (扩展).] A second center forms, but the two swing
  ranges touch. The two become part of one center of the next level
  \[1,~L20:72\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f07_center_futures.svg", width: 100.0%))

#strong[Figure 7.] Three futures of a center. The right panel is the
worked example itself. The test between the second and the third
compares the full swing ranges, not the boxes. The dotted outline groups
the two centers and shows no price range. The horizontal spacing is
schematic, as it is in Figures 8, 9, 14 and 15.

]
=== Nine pieces make a larger center
<nine-pieces-make-a-larger-center>
There is a second road to a larger center. An extension cannot grow
without limit at one level. Six more pieces after the first three make
nine, and nine pieces count as a center of the next level \[1,~L33:16\].
They are grouped three by three \[1,~L57:44\], and each group is treated
as one line with one low and one high \[1,~L54:61\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f08_nine_pieces.svg", width: 100.0%))

#strong[Figure 8.] Nine pieces, grouped three by three. The groups cover
\[66, 76\], \[65, 76\] and \[65, 75\], and they share \[66, 75\]. This
is the box of the next level, while the first three segments alone give
\[68, 74\].

]
Different groupings can give different edges for the same chart, as the
author shows in lesson 54 \[1,~L54:61\] \[1,~L54:65\].

=== Touching the edge
<touching-the-edge>
A return that stops exactly at the edge needs a rule. Lesson 20 counts
it as outside, since the low only has to be "not below ZG"
\[1,~L20:74\]. A worked case in lesson 54 counts it as still inside
\[1,~L54:31\]. We use the later reading, so a return must stay strictly
outside to end the center.

== 004 --- Movement Types and Levels
<004--movement-types-and-levels>
A center (中枢) alone does not say where price is going. The number of
centers does. A movement type (走势类型) is a finished stretch of price,
and there are two sorts.

- A consolidation (盘整) contains exactly one center \[1,~L17:51\].
- A trend (趋势) contains two or more centers in one direction
  \[1,~L17:53\]. A rising trend is called 上涨 and a falling one 下跌.

The centers of a trend must be truly apart. Their full swing ranges may
not touch at all \[1,~L20:36\]. For a fall, the later GG must lie below
the earlier DD \[1,~L20:72\]. In the example GG of B is 76 and DD of A
is 80, so the stretch from 100 to 52 is a falling trend.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f09_movement_types.svg", width: 100.0%))

#strong[Figure 9.] One center makes a consolidation, two separate
centers make a trend, and two centers whose swing ranges touch make one
larger center. The dotted outline shows no price range.

]
The counting start from section 003 decides this result. If the count of
B started with 92→66, the edges would stay at 68 and 74, but the Z
segments would be the downward ones. GG would rise to 92, the swing
ranges would touch, and the same prices would give a larger center in
place of a trend.

A consolidation is not a sideways market. Price could fall from 10,000
to 0 and still be in one consolidation, as long as only one center lies
on the way \[1,~L89:65\].

=== Two principles and two theorems
<two-principles-and-two-theorems>
- #strong[Principle 1.] Every movement type must end (走势终完美)
  \[1,~L17:29\], and then it turns into another type \[1,~L17:43\].
- #strong[Principle 2.] Every finished movement type contains at least
  one center \[1,~L17:59\].
- #strong[Theorem 1.] Any movement can be divided into consolidations,
  rises and falls of one level \[1,~L17:63\].
- #strong[Theorem 2.] Any movement type consists of at least three
  pieces of the next lower level \[1,~L17:65\].

The lessons argue principle 2 from the statement that up, down and up
again always produce a center at some level \[1,~L17:57\]. Three pieces
in a row need not overlap at their own level, however. In the example
82→92, 92→66 and 66→74 share no price. The proofs of the two theorems
are left to the reader \[1,~L17:67\].

=== Levels by repetition
<levels-by-repetition>
The definitions look circular. Centers are made of movement types, and
movement types are made of centers. The answer is the level (级别)
\[1,~L35:14\]. The smaller pieces are finished first, the larger ones
are built from them, and the process starts at a lowest level that is
defined separately. Lesson 84 writes this as two functions
\[1,~L84:65\].

- $f_1 \( a_0 \) = a_1$ turns the raw start into the lowest center and
  movement type. Bars, fractals (分型), strokes (笔) and segments (线段)
  belong here.
- $f_2 \( a_n \) = a_(n + 1)$ turns finished movement types of level n
  into centers and movement types of level n+1. It is the same at every
  step.

The author says that $f_1$ can be replaced, as long as it gives one
unique division of the chart \[1,~L84:63\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f10_levels.svg", width: 100.0%))

#strong[Figure 10.] How levels grow. The first stair is built once.
Every later stair repeats the same rule, three overlapping finished
pieces make one center.

]
The levels have names like 1-minute, 5-minute and 30-minute
\[1,~L63:23\]. These are names for steps of the ladder and not
statements about time. The chart on the screen is like a microscope, and
the center is the thing seen through it \[1,~L63:21\]. A movement could
run for a hundred years without growing to a higher level \[1,~L84:71\].

All pieces in our example are segments, so A and B are centers of the
lowest level.

== 005 --- Divergence
<005--divergence>
A trend (趋势) must end at some point, and the geometry alone cannot say
which new low is the last one. The theory adds a comparison of strength.
Divergence (背驰) means that the last drop of a falling trend reaches a
new low with less strength than the drop before it.

=== The structure comes first
<the-structure-comes-first>
The lessons write a finished trend with two centers as a + A + b + B +
c. Capital letters are centers (中枢), small letters are the moves that
connect them, and the plus sign means one after the other. In the
example a is 100→80, b is 92→66, and c is 76→58→64→52. Before any
strength is compared, four conditions must hold.

+ A and B are centers of the same level (级别), so the whole is a trend
  \[1,~L37:18\].
+ c contains a third-kind point of B \[1,~L37:20\]. Here it is a sell
  point. Price leaves B downward, and the first return, to 64, stays
  below the lower edge at 68. Section 006 treats this kind of point in
  full.
+ b is not of a higher level than c \[1,~L37:20\].
+ c makes a new extreme, a new low in a fall \[1,~L37:22\].

All four hold here. A and B are both built from segments and stand
apart, b is one segment while c has three, and 52 is below 66.

=== Comparing strength
<comparing-strength>
The lessons compare b and c with an indicator called MACD, the moving
average convergence/divergence. It is built from two smoothed averages
of the closing price, a fast one over 12 bars and a slow one over 26.

- DIF is the fast average minus the slow one.
- DEA is a 9-bar smoothing of DIF.
- The histogram is DIF minus DEA, drawn as bars above and below zero.

A strong fall pulls DIF down fast and leaves a large area of histogram
bars below zero. We call an unbroken run of such bars a group. The
averages react late, so a group goes on after the move has ended. Move b
has one group and move c has two.

The main test compares the area of the groups \[1,~L24:24\]. The height
of the histogram and the depth of DIF are also named as signs
\[1,~L25:34\].

#figure(
  align(center)[#table(
    columns: (37.48%, 18.82%, 18.51%, 25.19%),
    align: (auto,auto,auto,auto,),
    table.header([Measure below zero], [Move b, 92→66], [Move c,
      76→52], [c weaker],),
    table.hline(),
    [Histogram area, whole groups], [14.42], [8.13], [yes, by about
    44%],
    [Histogram area, cut at the end of the move], [8.07], [7.88], [yes,
    by about 2%],
    [Greatest histogram height], [2.03], [1.02], [yes, by about half],
    [Lowest DIF], [−5.25], [−4.14], [yes],
  )]
  , kind: table
  )

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f11_divergence_macd.svg", width: 100.0%))

#strong[Figure 11.] Divergence in the example. Move c reaches a lower
price than b, with a smaller histogram area and half the height. The
dark bars belong to the groups that start in b and in c.

]
The second row of the table stops counting at the last bar of each move,
and there the difference nearly vanishes. The lessons count whole groups
\[1,~L24:36\], and for a group that is still growing lesson 24 gives a
shortcut, twice the area seen when the bars stop growing quickly
\[1,~L24:28\].

One more condition belongs to the test. Center B should pull DIF and DEA
back near zero between the two moves \[1,~L24:24\]. In the example DIF
comes back from −5.25 to −1.38 and DEA only to −1.98. This meets the
condition loosely at best, and the lessons give no number for "near".

=== How much the settings matter
<how-much-the-settings-matter>
With averages of 24 and 52 bars in place of 12 and 26, the signs
disagree on the same prices.

- The whole groups still show c as weaker, with 11.82 for b and 5.23 for
  c.
- The areas cut at the end of the move show c as stronger, with 3.80 and
  4.91.
- The lowest DIF also shows c as stronger, with −5.91 and −6.17.

Moreover DIF comes back only to −4.56 and DEA to −4.62. The author would
then say that the condition fails and that the test does not apply
\[1,~R27:476\]. So the settings decide not only the result but also
whether the test may be used. All these values come from a script that
places the closing prices on the straight lines of Figure 2 and starts
the averages at 100. They show how the test works and prove nothing
about markets.

The author calls MACD an aid that is convenient but not exact
\[1,~L24:14\]. The order of work is fixed: centers first, then the two
moves to compare, and the indicator last \[1,~L50:20\]. Lesson 15
defines two other measures from a short and a long moving average, the
area between them and that area divided by time \[1,~L15:50\]
\[1,~L15:54\], but it leaves the lengths of the averages open. Asked
about the second of these, the author calls his own indicator exact but
laborious to program \[1,~R28:416\]. In another reply he says that an
exact definition of divergence exists and needs measure theory, but he
does not give it \[1,~R29:331\].

=== Divergence around one center
<divergence-around-one-center>
The same comparison can be made around a single center. A move that
leaves the center with less strength than an earlier one tends to fall
back into it. This weaker form is called consolidation divergence
(盘整背驰) \[1,~L27:16\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f12_consolidation_divergence.svg", width: 100.0%))

#strong[Figure 12.] Consolidation divergence. The second drop reaches a
new low at 62, but more slowly than the first, and price returns into
the center.

]
=== Narrowing the point
<narrowing-the-point>
Divergence of a large move says only that the end lies somewhere in c.
Interval nesting (区间套) narrows it. Inside c, the theory looks for the
last weaker move of the next lower level, then inside that one again,
down to the lowest level \[1,~L27:42\]. The number of levels is limited,
so the result is a small range and never one exact point \[1,~L27:46\].

Lesson 61 carries this through on an index chart with numbered turning
points \[1,~L61:40\] \[1,~L61:44\].

+ The rise from point 65 is weaker than the rise from 55 to 60.
+ Inside it, the rise from 69 is weaker than the one from 65 to 66.
+ Inside that, the rise from 71 is weaker than the one from 69 to 70.
+ Inside the rise from 71, its own last push is weaker again.

All four end at point 72, and the author takes that as the exact
divergence point \[1,~L61:46\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f13_nesting.svg", width: 100.0%))

#strong[Figure 13.] Interval nesting in lesson 61. Each bracket is the
weaker last move inside the one above it. All four close at point 72.

]
In our example one more step is possible. Inside c, the leg 64→52 has a
histogram area of 1.52 against 3.96 for the leg 76→58. Below the lowest
level this is only a likeness of divergence, which the lessons call
类背驰 \[1,~L65:107\].

== 006 --- The Three Kinds of Buy and Sell Point
<006--the-three-kinds-of-buy-and-sell-point>
The parts are now defined, and their ends can be named. The theory has
three kinds of buy and sell point (买卖点). We describe the buy side in
a fall that turns up, and the sell side is the mirror image.

#figure(
  align(center)[#table(
    columns: (21.84%, 60.93%, 17.23%),
    align: (auto,auto,auto,),
    table.header([Kind], [Where it is], [In the example],),
    table.hline(),
    [First (第一类)], [at the divergence (背驰) that ends a falling
    trend (趋势) \[1,~L101:22\]], [52],
    [Second (第二类)], [at the end of the first pullback after the first
    kind \[1,~L101:24\]], [57],
    [Third (第三类)], [at the end of the first return that stays outside
    the center (中枢) after price has left it \[1,~L20:74\]], [76],
  )]
  , kind: table
  )

Each kind answers a different question. The first says that the old
trend has run out of strength. The second gives a second chance. The
third says that a center is finished.

=== The third kind in detail
<the-third-kind-in-detail>
- One piece of the next lower level must leave the center, and one piece
  must return \[1,~L58:36\].
- Only the first return counts \[1,~L20:76\].
- The test uses the nearest center of that level \[1,~L58:36\].
- What follows is either a new center further on or a larger center, and
  the point alone does not say which \[1,~L21:30\].

In the example we first need the nearest center. After B, the segments
58→64, 64→52 and 52→70 overlap. The upward ones are \[58, 64\] and \[52,
70\], so ZD = 58 and ZG = 64. This later center is the one that counts
when price leaves upward with 57→80. The pullback 80→76 stays above 64,
so 76 is its third-kind buy point. The pullback also clears 74, the
upper edge of B, and lesson 101 counts all three kinds from the swings
that began at the last center of the fall \[1,~L101:42\].

On the way down there were two third-kind sell points. Price left center
A with 92→66, and the return to 74 stayed below 82. It left center B
with 76→58, and the return to 64 stayed below 68.

=== The second kind has three cases
<the-second-kind-has-three-cases>
Lesson 101 separates the cases by strength.

- #strong[Strongest.] The first rise goes straight through the last
  center, and the pullback stays above it. The second and the third kind
  are then one and the same point \[1,~L101:30\].
- #strong[General.] The three points rise one after the other, as 52, 57
  and 76 do \[1,~L101:40\].
- #strong[Weakest.] The pullback goes below the first point. This is
  allowed, and the pullback then normally shows consolidation divergence
  (盘整背驰) \[1,~L101:34\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f14_three_points.svg", width: 100.0%))

#strong[Figure 14.] The three kinds of buy point and the three cases of
the second kind. Left, the worked example, with the third-kind sell
point of B at 64 and the later center from 58 to 64. Middle, the second
and third kind fall together at 76. Right, the second point at 49 lies
below the first at 52.

]
On one level and for the same center, the first and the third kind can
never be the same point, since one lies below the center and the other
above it \[1,~L21:40\]. Across levels they can. If the whole fall to 52
were the first return to an older, larger center whose upper edge is 50,
then 52 would be a first-kind point of the small level and a third-kind
point of the large one.

=== One kind underneath
<one-kind-underneath>
The author says that all three kinds are first-kind points, only at
different levels (级别) \[1,~L53:28\]. The pullback from 70 to 57 is
itself a small fall, and its end is a first-kind point of some lower
level. Three names are kept so that a trader can stay on one level and
still see all the turns.

He also argues that the list is complete. Every point from which the
market must yield a profit is one of the three \[1,~L21:52\], and every
rise and every fall begins and ends at one of them \[1,~L21:56\]. The
argument goes through the cases one by one, and section 010 comes back
to it.

== 007 --- After a Turn
<007--after-a-turn>
A first-kind point, the end of a trend (趋势) by divergence (背驰), says
that the old movement is over. It does not say what comes next, and the
lessons are more careful here than their tone suggests.

=== What a divergence leads to
<what-a-divergence-leads-to>
Lesson 29 states three outcomes for a trend that ends by divergence
\[1,~L29:35\]:

+ the last center (中枢) grows into a larger one;
+ a consolidation (盘整) of a higher level follows;
+ a trend in the opposite direction follows, of the same or a higher
  level.

What is argued to be certain is much less, namely a minimum return.
After a fall, the rebound must at least reach DD, the lowest point of
the swings around the last center \[1,~L29:41\]. We use this rule,
because lesson 29 is the only place that gives an argument for it.

The argument can be followed with the example. The last center is B, and
its DD is 66. Suppose that the rebound from 52 had stopped at 63. The
moves 58→64, 64→52 and 52→63 would then share the range 58 to 63, with a
highest point of 64. This would be a third center, entirely below B, so
B would not have been the last center, as was assumed. A rebound to 70
raises no such difficulty.

The argument has two gaps.

- A rebound that stops below 58 forms no center at once, and one has to
  wait for further pieces.
- The return before the last push matters as well. If it had reached 67
  in place of 64, it would still be a third-kind sell point, because 67
  is below 68. With a rebound to 63 the new center would be \[58, 63\],
  but its highest point of 67 would touch the swing range of B. By the
  rule of section 003 this is an expansion of B and not a third center.
  The rebound has then stopped below 66, and nothing contradicts it.
  This counterexample is ours.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f15_minimum_return.svg", width: 100.0%))

#strong[Figure 15.] The argument for the minimum return, and a path that
escapes it. Left, the rebound passes 66. Middle, it stops at 63, and a
third separate center appears. Right, it stops at 63 again, but the new
center touches the range of B, so it is not a separate third center.

]
The lessons do not agree on the distance either. A later comment again
names the swing range \[1,~R88:170\], while other passages promise a
return into the center itself \[1,~L25:30\] \[1,~L70:40\]. Lesson 98
says that a return to the original center is the only thing the theory
can guarantee \[2,~W98:3\].

The argument also begins with "B is the last center". While the chart is
still running, that is exactly what is not known.

=== The stage in between
<the-stage-in-between>
Between the end of the old movement and the clear start of a new one
there is an undecided stage. The author names it 中阴, a Buddhist word
for the state between death and rebirth, and it is called the in-between
stage here \[2,~W88:4\]. It always takes the form of an oscillation
around some part of the old movement \[1,~L88:50\].

- Lesson 99 argues that a finished movement is always followed by a
  center at least one level (级别) higher \[1,~L99:41\].
- The stage ends at a third-kind point, where the shape of the new
  movement is first established \[1,~L88:28\].
- The outcome is open. The new movement may reverse the old one or
  continue it \[1,~L88:54\].

Lesson 108 gives the stage exact ends for the case of a bottom. The
bottom is the interval from the first-kind point to the first third-kind
point of the center that it sets off. A third-kind buy point completes
the bottom, and a third-kind sell point means that it has failed
\[2,~W108:1\]. A bottom is thus known only when it is complete.

In the example we let the stage run from 52 to 76. This is the view on
the segment level. The swings after 52 also have an effect one level up.
The later center, whose swings have reached 70, touches the range of B,
so the two join in a larger center, partly from the old fall and partly
from the rebound. That larger center is still open at 76 and at 88,
because only larger pieces could leave it.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f16_in_between.svg", width: 100.0%))

#strong[Figure 16.] The stage in between. It is the shaded part, from 52
to 76. The swings after 52 reach back into the range of center B, and
only the third-kind point at 76 ends the stage.

]
Where the larger center lies is taken as a sign of health. If it stays
at the last center of the old movement, the old direction is still
healthy. If it reaches back to the center before that, the old direction
is in danger \[1,~L99:43\] \[1,~L99:45\]. In Figure 16 it forms around
B, the last center of the fall, which is the healthy case. The later
rise to 88 goes back into the range of center A. If that rise is still
counted as a swing of the larger center, the old fall is in danger by
this sign.

=== Watching an oscillation
<watching-an-oscillation>
Lesson 92 offers a simple monitor. Here every swing counts, in either
direction, and not only the Z segments. Swing n has a low $d_n$, a high
$g_n$ and a midpoint $m_n = \( d_n + g_n \) \/ 2$, and the center has
the midpoint $m = \( Z D + Z G \) \/ 2$. Swings with $m_n$ above $m$
count as strong and those below as weak \[1,~L92:36\].

#figure(
  align(center)[#table(
    columns: (33.48%, 18.6%, 47.91%),
    align: (auto,auto,auto,),
    table.header([Some swings around B, with m =
      71], [Midpoint], [Against \[68, 74\]],),
    table.hline(),
    [66→74], [70], [inside],
    [74→68], [71], [inside],
    [68→76], [72], [inside],
    [76→58], [67], [below],
    [58→64], [61], [below; 64 is the third-kind sell point],
    [80→76], [78], [above; 76 is the third-kind buy point of section
    006],
  )]
  , kind: table
  )

At a third-kind point the whole swing lies outside the center, and its
midpoint must then lie outside as well, although the converse does not
hold \[1,~L92:42\]. The swing 76→58 has its midpoint below 68, yet it
starts above the center and crosses all of it. The monitor may therefore
warn, but it cannot confirm.

=== When no divergence appears
<when-no-divergence-appears>
A large movement sometimes turns without any divergence of its own
level, after a divergence on a much smaller one. This is called
small-to-large turning (小转大). Lesson 44 gives only a necessary
condition, an opposite third-kind point at the last center of the next
lower level \[1,~L44:28\], and says plainly that no sufficient condition
exists \[1,~L44:34\]. The remedy offered is the second-kind point, since
no first-kind point of that level exists in such a case \[1,~L53:30\].

== 008 --- One Chart, Several Readings
<008--one-chart-several-readings>
The same chart can often be divided in more than one legal way. The
lessons accept this and try to limit it.

=== Regrouping
<regrouping>
Pieces can be joined in different groups, as long as their order in time
stays the same. The author compares this with the associative law, (A +
B) + C = A + (B + C), and adds that the pieces cannot be swapped
\[1,~L35:24\]. Several readings (多义性) are views of one chart under
exact rules. They are not a license to divide at will \[1,~L37:18\].

The worked example has two such readings.

- #strong[First reading.] The path 100→52 is a finished falling trend
  (趋势), and a new movement starts at 52.
- #strong[Second reading.] The path 100→66 is finished. Center (中枢) B
  and the swings after it belong to a larger center, one level up. That
  center is still open at 88, since a third-kind point of its own level
  would need larger pieces than these.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f17_two_readings.svg", width: 100.0%))

#strong[Figure 17.] Two readings of the same prices. The upper brackets
divide the chart at 52, the lower ones at 66.

]
Lesson 43 treats a case of this shape in the same two ways
\[1,~L43:46\]. A later center that overlaps the last one joins it in a
larger center, but a person who stays on the small level divides the
chart at the divergence (背驰) point. Where a general rule is needed,
lesson 99 gives a priority: secure the center first, then give the
connecting moves the most complete shape \[1,~L99:37\]. Lesson 101
nevertheless claims that every movement has exactly one division
\[1,~L101:54\], and it does not say how this fits with several readings.
Lesson 54 even gives two legal divisions on one level that differ only
in the grouping \[1,~L54:53\]. We therefore take the claim to hold only
once the level and the rule for grouping are both fixed.

=== One level at a time
<one-level-at-a-time>
Same-level decomposition (同级别分解) removes the choice. One level
(级别) is fixed, the whole chart is cut into movement types (走势类型)
of that level, and nothing above it is considered \[1,~L38:28\].
Extension is not used. Six pieces are then two consolidations (盘整) in
a row and not one extended center \[1,~L38:24\]. The author claims that
this division is unique \[1,~L38:20\] and suits mechanical work
\[1,~L38:30\].

=== Several levels at once
<several-levels-at-once>
The opposite approach looks at three levels together and lists the
possible next change on each. Lesson 100 does this for the Shanghai
index in February 2008 \[1,~L100:35\] \[1,~L100:45\].

#figure(
  align(center)[#table(
    columns: (14.59%, 40.39%, 45.02%),
    align: (auto,auto,auto,),
    table.header([Level], [State at that time], [What could change it],),
    table.hline(),
    [30-minute], [swinging around the last center], [a third-kind sell
    point of that center],
    [5-minute], [leaving its first center downward], [a return that
    fails, or one that gets back in],
    [1-minute], [a fall already formed], [a divergence that ends it],
  )]
  , kind: table
  )

The smallest level must change first. The author holds that such a list
is complete, so that every outcome has a prepared answer and no forecast
is needed \[1,~L100:31\].

=== A simpler code for one chart
<a-simpler-code-for-one-chart>
Lesson 91 describes any chart, at any time, with two numbers
\[2,~W91:10\]. The first is the direction of the current stroke (笔), 1
for up and −1 for down. The second is 1 while the stroke is extending
and 0 while a fractal (分型) is forming at its end.

#figure(
  align(center)[#table(
    columns: (16.28%, 47.55%, 36.17%),
    align: (auto,auto,auto,),
    table.header([State], [Meaning], [Can be followed by],),
    table.hline(),
    [\(1, 1)], [upward stroke extending], [\(1, 0)],
    [\(1, 0)], [top fractal forming], [\(1, 1) or (−1, 1)],
    [\(−1, 1)], [downward stroke extending], [\(−1, 0)],
    [\(−1, 0)], [bottom fractal forming], [\(−1, 1) or (1, 1)],
  )]
  , kind: table
  )

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f18_states.svg", width: 100.0%))

#strong[Figure 18.] The four states. From an extending stroke there is
one way on. From a forming fractal there are two.

]
Only the states with a 0 leave a choice \[2,~W91:12\]. Three chart
periods together give 4 × 4 × 4 = 64 combined states \[2,~W91:21\].

== 009 --- How the Author Uses It
<009--how-the-author-uses-it>
This section reports the author's own rules. They are not advice, and
this memo has not tested them. A position is the amount of shares held,
and a full position uses all the money set aside for them.

#strong[Choose one level.] The chart is given, but the level (级别) at
which a person works is a choice \[1,~L35:28\]. Smaller levels offer
more turns. Trading costs, delays and settlement rules set a lower limit
\[1,~L35:30\].

#strong[Act at points only.] Buy at buy points and sell at sell points
(买点买、卖点卖) \[1,~L41:15\]. Between them, hold or stay out.

#strong[Use the position against the last center.] Lesson 49 sorts every
moment into five cases.

#figure(
  align(center)[#table(
    columns: (21.65%, 30.32%, 48.03%),
    align: (auto,auto,auto,),
    table.header([Price is], [Third-kind point so far], [What the author
      does],),
    table.hline(),
    [inside the center (中枢)], [--], [usually nothing \[1,~L49:36\]],
    [below], [no sell point yet], [compares strength with an earlier
    drop and looks for a buy point \[1,~L49:38\]],
    [below], [sell point has appeared], [stays out until a new structure
    is complete \[1,~L49:42\]],
    [above], [no buy point yet], [waits \[1,~L49:44\]],
    [above], [buy point has appeared], [may enter near it; waits once a
    weaker push shows \[1,~L49:44\]],
  )]
  , kind: table
  )

#strong[Treat the two situations differently.] Profit comes either from
a center that moves or from swings around a center that stays
\[1,~L73:19\]. While the center moves up, the author holds the full
position. While price swings, he holds less above the center and more
below it, and stops buying back after a third-kind sell point
\[1,~L49:54\].

#strong[Set the exit before the entry.] The conditions for leaving are
part of the plan \[1,~L94:40\]. A position is closed when the reason for
it has failed, whatever the profit or loss at that moment \[1,~L13:18\].

#strong[Protect the capital.] The money must be free of time pressure,
with nothing borrowed \[1,~L31:16\] \[1,~L26:72\]. The author first
brings the cost of a position down to zero, and only then tries to gain
more shares \[1,~L31:22\]. This memo adds a caution: a cost of zero is
bookkeeping about the past, and it does not change the risk of the
shares that are still held.

#strong[Be mechanical about the list.] Lesson 105 calls this mechanical
operation. Any rule for sorting the cases will do, as long as the list
is complete \[2,~W105:4\]. We read this as an answer prepared in advance
for each case, and not as a finished trading program, although lesson 91
says that a computer could trade some of its states \[2,~W91:20\].

=== Side tools
<side-tools>
Some lessons add simple aids. They are not needed for the construction
in sections 002 to 006, and the author presents them as helpers.

#figure(
  align(center)[#table(
    columns: (28.74%, 50.26%, 21%),
    align: (auto,auto,auto,),
    table.header([Tool], [What it does], [What is not given],),
    table.hline(),
    [Classes of a trading day \[1,~L46:25\]], [Sorts a day by its eight
    30-minute bars into days with one, two or no overlap zones], [--],
    [Narrowing Bollinger bands \[2,~W90:8\]], [The bands run on both
    sides of a moving average, and their width follows the recent
    variation of price. Narrow bands hint that an in-between stage is
    ending; a 5-minute stage is read on the 30-minute bands], [Band
    settings and a measure of "narrow"],
    [MACD zero line \[2,~W103:7\]], [A filter for beginners: stay away
    while both MACD lines are below zero], [--],
    [Classes by moving averages \[2,~W106:14\]], [Sorts stocks into nine
    classes by the shortest of eight averages (5, 13, 21, 34, 55, 89,
    144, 233) that a rebound has not yet conquered], [What exactly
    counts as "conquered"],
    [Sector strength index \[2,~W106:20\]], [The mean class number of
    the stocks in a sector, from 1 to 9], [Weights of the stocks],
    [Handling a rebound \[2,~W107:10\]], [A rebound of one level is
    worked in the rhythm of the level below], [--],
  )]
  , kind: table
  )

The sector index compares where stocks stand. It is not the missing
measure of strength in a divergence (背驰).

== 010 --- What Is Claimed and What Is Shown
<010--what-is-claimed-and-what-is-shown>
The lessons speak with great certainty. The theory is called a complete
mathematical axiom system \[1,~L30:41\] and the three kinds of points
"100% safe" \[1,~L21:18\]. How much of this certainty is actually
carried by an argument differs from one statement to the next.

#figure(
  align(center)[#table(
    columns: (40.43%, 15.77%, 43.8%),
    align: (auto,auto,auto,),
    table.header([Statement], [Where], [Support in the lessons],),
    table.hline(),
    [The strokes (笔) of a chart are unique], [\[1,~L77:51\]], [argued,
    if the set of valid fractals (分型) is fixed],
    [The segments (线段) are unique], [\[1,~L77:99\]], ["not hard to
    prove"\; no proof],
    [Any movement has exactly one
    division], [\[1,~L101:54\]], [claimed],
    [Every movement type (走势类型) must end], [\[1,~L17:29\]], [taken
    as a principle, without a time limit],
    [Three kinds of points are complete], [\[1,~L21:52\]], [argued by
    cases],
    [Every divergence (背驰) makes a buy or sell
    point], [\[1,~L24:18\]], [proof postponed \[1,~L24:20\]; a reply
    says it exists but cannot be given yet \[1,~R29:331\]; none found
    later],
    [Price returns to the last center (中枢)], [\[1,~L29:41\]], [outline
    of a proof, with the gaps shown in section 007],
    [A larger center follows every finished
    movement], [\[1,~L99:41\]], [argued from the way charts are divided;
    no full proof],
  )]
  , kind: table
  )

No test on data was found in the lessons. Where success rates are
quoted, the cases behind them are not given, and such rates are
therefore left out here.

=== Certainty moves into the premise
<certainty-moves-into-the-premise>
Most of the strong statements are conditional. If the fall is finished,
then the rebound reaches a known price. The second half has the gaps
shown in section 007. Even where it holds, a person at the screen needs
the first half, and the theory hands that back to judgment. The author
says so himself: the technique is exact, and the question is whether the
operator judges correctly \[1,~L24:42\].

Two live cases show how this works.

#strong[The index at 2245, August 2007.] The author wrote that, as long
as the correcting stroke did not fall below 2245, a structure like a
third-kind buy point would form on the monthly chart \[1,~L69:45\]. The
sentence stands in a list that answers the question of what can be said
with 100 percent certainty \[1,~L69:41\]. A note by the editor of the
local copy records that the index later fell to 1664 \[1,~L69:47\]. The
sentence was conditional and the condition failed, so the statement
itself is not refuted. It did not protect anyone who read it as an
expectation, either.

#strong[The index at 2990, July 2008.] The case has three parts.

- What the theory said: once the fall from 6124 was finally finished, a
  rebound above 2990 was guaranteed \[1,~R105:599\].
- What the author judged: the fall then running was the last one
  \[1,~R105:609\]. A third large center was possible only if the new low
  formed no standard nested divergence, and any reader of the lessons
  could judge this easily at the time \[1,~R105:597\].
- What happened, according to the editor: the index did not get back to
  2990, and a third center formed \[1,~R105:599\].

Again the conditional sentence is not refuted, whereas the judgment that
its condition held appears to have been wrong, and it was the author's
own judgment.

The two cases differ. The fall below 2245 could be seen at once, whereas
"finally finished" was judged at the time and turned out wrong only
afterwards. This memo concludes that the second kind of premise is the
serious one. A statement that can never fail, whatever the chart does,
places all of the risk there.

=== Geometry says nothing about profit
<geometry-says-nothing-about-profit>
The author writes that the geometric part needs no condition at all, and
that even one person trading alone with himself could not escape it
\[1,~L72:39\]. This is a strong point in favor of the geometry as a
description. It is also a limit. If a division fits every possible price
path, then the fact that it fits cannot tell us anything about which
path comes next. The author does argue for profit from the geometry
alone. Since every movement must be completed, one more push has to
follow a second-kind point \[1,~L17:67\], and a higher price has to
follow a third-kind point even when only a consolidation (盘整) comes
\[1,~L20:76\]. He gives no size, no time limit and no cost for that
push. Whether the points are profitable is therefore a question for data
on what follows them, and the lessons contain no such data.

Statements that something "must eventually" happen have a similar
weakness. A third-kind point will appear if the time is long enough
\[1,~L54:67\]. With no time limit, no finite chart can contradict that
sentence. Lesson 18 even let an extension go on without end
\[1,~L18:40\]. Lesson 33 removes this at one level, since nine pieces
make a larger center. The same rule then applies to the larger center,
so the growth from level to level has no limit.

None of this shows that the method is useless. It shows what would be
needed to judge it: a fixed choice for every open rule, a numerical
definition of strength, a record of each signal at the moment it became
known, and results that include costs.

== 011 --- How the Book Changed Its Own Rules
<011--how-the-book-changed-its-own-rules>
The lessons were written over about two years, and they correct
themselves as they go. A reader who takes a definition from an early
lesson may therefore hold a rule that the author later replaced. Figure
19 shows the main turns, and the table lists the versions used in this
memo.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_036_ChanTheoryOverview/f19_timeline.svg", width: 100.0%))

#strong[Figure 19.] The main changes along the 108 lessons. The largest
are lesson 17, where the center replaces moving averages, and lessons 62
to 67, where exact segments replace overlapping bars.

]
#figure(
  align(center)[#table(
    columns: (26.37%, 34.99%, 38.65%),
    align: (auto,auto,auto,),
    table.header([Topic], [Earlier version], [Version used here],),
    table.hline(),
    [Rise and fall], [last two highs and lows \[1,~L15:32\]], [number
    and direction of centers (中枢) \[1,~L17:53\]],
    [Lowest center], [three overlapping bars \[1,~L17:47\]], [three
    overlapping segments (线段) \[1,~L63:23\]],
    [End of a segment], [any three overlapping strokes break it
    \[1,~L65:63\]], [feature sequence (特征序列) with two cases
    \[1,~L67:40\]],
    [Smallest stroke (笔)], [one free merged bar \[1,~L77:49\]], [both
    versions allowed \[1,~R81:171\]],
    [Long extension], [never makes a larger center \[1,~L20:50\]], [nine
    pieces make one \[1,~L33:16\]],
    [Touching the edge of a center], [counts as outside
    \[1,~L20:74\]], [counts as inside \[1,~L54:31\]],
    [Strength in a divergence (背驰)], [area between two averages
    \[1,~L15:50\]], [structure first, MACD as an aid \[1,~L37:18\]
    \[1,~L50:20\]],
    [Second point below the first], [allowed in passing
    \[1,~L53:30\]], [one of three named cases \[1,~L101:34\]],
    [After a divergence], [three outcomes \[1,~L29:35\]], [the same; we
    add that a larger center comes first \[1,~L99:41\]],
    [Start of the recursion], [one function and a free start
    \[1,~R65:189\]], [two functions, f1 and f2 \[1,~L84:65\]],
  )]
  , kind: table
  )

The segment rule and the phrase 走势必完美 need a comment.

- The segment rule is the clearest gain. Before lesson 67 the end of a
  segment was partly a matter of judgment, and the author says himself
  that the earlier wording was not strict \[1,~L72:77\].
- The phrase 走势必完美 changes its meaning. Lesson 17 has 走势终完美,
  every movement type (走势类型) must end, and lesson 21 already writes
  走势必完美 in the same sense \[1,~L21:38\]. In lesson 101 the phrase
  says that every movement has exactly one division \[1,~L101:54\].
  These are different claims, and support for one is not support for the
  other.

On the whole the geometry became sharper with time, while the comparison
of strength did not. Lesson 104 announces a treatment of energy and
structure, but it contains no rule, and the continuation it promises
does not appear among the remaining lessons \[2,~W104:9\].

== 012 --- What TDS Has Built
<012--what-tds-has-built>
TDS, the repository that holds this memo, turns part of the theory into
code. The state below comes from memo 035, a reading of the repository
on 2026-12-09 at commit 6a3ba99 \[3\]. It was not checked again for this
memo. WX and KWX are the prefixes of the two memo series.

#figure(
  align(center)[#table(
    columns: (26.19%, 22.99%, 23.29%, 27.54%),
    align: (auto,auto,auto,auto,),
    table.header([Concept], [Rule memo], [Code], [State on 2026-12-09],),
    table.hline(),
    [Merged bar (包含)], [WX 015
    \[4\]], [`merged_kline.py`], [implemented],
    [Fractal (分型)], [WX 019 \[5\]], [`fenxing.py`], [implemented],
    [Stroke (笔)], [WX 029 \[6\]], [`bi.py`], [implemented, strong and
    weak mode],
    [Segment (线段)], [WX 030 \[7\]], [`_xianduan_events.py`,
    `_xianduan_select.py`], [implemented, costly on long inputs],
    [Center (中枢)], [WX 022 \[8\]], [`_zhongshu_scan.py`], [implemented
    for the lowest level (级别) only],
    [Movement type (走势类型)], [WX 023 \[9\]], [none], [memo only],
    [Divergence (背驰)], [WX 024 \[10\], KWX 012 \[11\]], [none], [memo
    only],
    [Buy and sell points (买卖点)], [WX 025 \[12\], KWX 013
    \[13\]], [none], [memo only],
    [Interval nesting (区间套)], [KWX 014 \[14\]], [none], [memo only],
  )]
  , kind: table
  )

The code differs from the sections above, or limits them, in four ways.

- The code divides a fixed set of bars, all at once. It does not update
  bar by bar, and it makes no promise about what a live chart will show
  later \[3\].
- The strong stroke mode keeps the old distance rule. The weak mode is a
  project choice and not the author's new stroke \[6\].
- The definition sections of WX 023 and WX 025 were still empty when
  this memo was written. KWX 012 and KWX 013 hold definitions of
  divergence and of the three points.
- The center rule is the strict one, so a return that touches the edge
  counts as inside. Three segments that share a single price also make a
  center, with zero height \[8\].

On one 15-minute sample of 10,060 bars, memo 035 reports 6,200 merged
bars, 3,027 fractals, 480 strokes, 53 segments and 8 centers with the
strong settings \[3\]. Eight centers leave very little to build higher
levels from, so work on levels will need longer data.

== 013 --- Open Questions for the Specification
<013--open-questions-for-the-specification>
Code needs one answer where the lessons leave two or none. The list
holds the questions that change a result.

Questions 1, 2 and 3 come first. The first two decide whether two
centers form a trend, and so whether a divergence (背驰) and a
first-kind point can exist at all. The first and the third fix the
edges, and so the third-kind points.

+ #strong[Where does the count of a center (中枢) start?] The worked
  example is a trend if the segment entering B, 92→66, is left out of B,
  and a larger center if it is counted. The author counts from the high
  in a rise \[1,~R25:244\]. WX 022 takes the earliest three overlapping
  segments \[8\]. On the worked example both give the same two boxes,
  but WX 022 starts A one segment earlier, at 100→80. The Z segments of
  A are then the downward ones. If the leaving segment 92→66 enters its
  range, DD of A falls to 66 and the trend becomes a larger center.
+ #strong[Which prices enter DD and GG?] Segment ends, standardized ends
  or every bar can give different values. DD and GG decide between a
  trend (趋势) and a larger center. It is also open whether the piece
  that leaves a center still counts for its range.
+ #strong[What are the edges of a larger center?] Two legal groupings
  can give two intervals, and with them different third-kind points.
+ #strong[What is strength?] Area, height and DIF can disagree, and the
  result can change with the place where the measurement stops, as
  section 005 shows. A specification must name one measure, its settings
  and its last bar.
+ #strong[How many lower centers must move c contain?] Lesson 37 says at
  least two \[1,~L37:24\], and lesson 44 says at least one
  \[1,~L44:22\].
+ #strong[When is a point known?] A third-kind point is confirmed only
  when the return has ended. Code should store the price and time of the
  point and, separately, the time at which it was confirmed.
+ #strong[Which stroke (笔) is official?] The old and the new rule give
  different strokes, and every later object inherits the difference.
+ #strong[How large must a price gap be to count as a segment (线段)?]
  Lesson 64 treats a sudden gap against the move as a full segment,
  without a threshold \[1,~L64:39\].
+ #strong[Where does a division start?] Uniqueness holds for a given
  start, and the lessons say little more than to begin at a recent high
  or low \[1,~L78:36\].
+ #strong[In which direction are the first two bars of a chart merged?]
  The lessons compare with the bar before, and here there is none.
+ #strong[How far must a rebound go after a divergence?] Lesson 29 says
  DD, and other passages say the center itself. Section 007 shows a path
  on which even DD is not reached.

=== Check yourself
<check-yourself>
+ In a fall the segments 40→50→44→53 form a center. What are its edges
  and its swing range?
+ Center A has DD = 80, and the center below it has GG = 81. Is this a
  trend?
+ In the worked example, suppose that the pullback from 80 had ended at
  \63. Is that a third-kind buy point?
+ Which statement comes with an argument, the minimum return or the
  single division of every movement?
+ Two programs draw the same boxes, but only one of them reports a
  trend. Which questions of the list above can explain this?

Answers: (1) \[44, 50\] and \[40, 53\]. (2) No, the ranges touch, so it
is one larger center. (3) No, 63 is back inside \[58, 64\]. (4) The
minimum return, although its argument has gaps. (5) Questions 1 and 2.

== Terms
<terms>
#figure(
  align(center)[#table(
    columns: (20.72%, 21.07%, 19.29%, 38.92%),
    align: (auto,auto,auto,auto,),
    table.header([English], [Chinese], [Pinyin], [Meaning],),
    table.hline(),
    [merged bar], [包含处理后的K线], [bāohán chǔlǐ hòu de K xiàn], [bar
    left after neighbours that contain each other are joined],
    [inclusion], [包含关系], [bāohán guānxì], [one bar lies within the
    price range of its neighbour],
    [fractal], [分型], [fēnxíng], [three merged bars that show a local
    top or bottom],
    [stroke], [笔], [bǐ], [line between a neighbouring top and bottom],
    [segment], [线段], [xiànduàn], [at least three overlapping strokes;
    smallest piece for centers],
    [feature sequence], [特征序列], [tèzhēng xùliè], [strokes that run
    against a segment],
    [center], [中枢], [zhōngshū], [price range shared by three
    consecutive pieces],
    [ZD, ZG], [--], [--], [lower and upper edge of a center],
    [DD, GG], [--], [--], [lowest and highest price of the Z segments;
    together the swing range],
    [Z segment], [Z走势段], [Z zǒushì duàn], [segment that runs in the
    direction in which the center formed],
    [extension, new center, expansion], [延伸、新生、扩展], [yánshēn,
    xīnshēng, kuòzhǎn], [three futures of a center],
    [movement type], [走势类型], [zǒushì lèixíng], [finished stretch, a
    trend or a consolidation],
    [trend], [趋势], [qūshì], [two or more separate centers in one
    direction],
    [rise, fall], [上涨、下跌], [shàngzhǎng, xiàdiē], [upward trend,
    downward trend],
    [consolidation], [盘整], [pánzhěng], [movement type with one
    center],
    [level], [级别], [jíbié], [step in the repeated construction, not a
    length of time],
    [divergence], [背驰], [bèichí], [a new extreme reached with less
    strength],
    [MACD], [--], [--], [indicator built from two moving averages, used
    as an aid to compare strength],
    [consolidation divergence], [盘整背驰], [pánzhěng bèichí], [the same
    comparison around one center],
    [interval nesting], [区间套], [qūjiān tào], [search for the end of a
    move inside smaller and smaller moves],
    [buy and sell points, three kinds], [第一、二、三类买卖点], [dì yī,
    èr, sān lèi mǎimài diǎn], [end of a trend, end of the first
    pullback, first return that stays outside],
    [in-between stage], [中阴], [zhōngyīn], [undecided stretch after a
    turn],
    [small-to-large turning], [小转大], [xiǎo zhuǎn dà], [large turn
    started by a divergence of a smaller level],
    [same-level decomposition], [同级别分解], [tóng jíbié
    fēnjiě], [division of a chart at one fixed level],
    [several readings], [多义性], [duōyìxìng], [more than one legal
    division of the same chart],
    [morphology, dynamics], [形态学、动力学], [xíngtàixué,
    dònglìxué], [the geometry, and the comparison of strength],
  )]
  , kind: table
  )

== References
<references>
+ 缠中说禅. 《教你炒股票》, lessons 1--108, local copy with editor's
  notes.
  #link("../../references/chan_theory/")[references/chan\_theory/]
+ 缠中说禅. Lessons missing or incomplete in the local copy, author's
  blog, 2007--2008. Accessed December 16, 2026. Lessons
  #link("https://blog.sina.com.cn/s/blog_486e105c01000e7a.html")[86],
  #link("https://blog.sina.com.cn/s/blog_486e105c01000edy.html")[88],
  #link("https://blog.sina.com.cn/s/blog_486e105c01000eor.html")[90],
  #link("https://blog.sina.com.cn/s/blog_486e105c01007wc1.html")[91],
  #link("https://blog.sina.com.cn/s/blog_486e105c0100869y.html")[93],
  #link("https://blog.sina.com.cn/s/blog_486e105c01008c13.html")[98],
  #link("https://blog.sina.com.cn/s/blog_486e105c01008gz2.html")[99],
  #link("https://blog.sina.com.cn/s/blog_486e105c01008lt8.html")[102],
  #link("https://blog.sina.com.cn/s/blog_486e105c01008pri.html")[103],
  #link("https://blog.sina.com.cn/s/blog_486e105c01008rxy.html")[104],
  #link("https://blog.sina.com.cn/s/blog_486e105c01008xip.html")[105],
  #link("https://blog.sina.com.cn/s/blog_486e105c01009tb9.html")[106],
  #link("https://blog.sina.com.cn/s/blog_486e105c0100a847.html")[107],
  #link("https://blog.sina.com.cn/s/blog_486e105c0100abkx.html")[108].
  Lesson 87 is available only in an
  #link("https://chzhshch.blog/stocks/087")[archive copy].
+ #link("memoWX_035_repoScanLearnings.md")
+ #link("memoWX_015_Chan_mergedkline.md")
+ #link("memoWX_019_Chan_fenxing.md")
+ #link("memoWX_029_Chan_bi.md")
+ #link("memoWX_030_Chan_xianduan.md")
+ #link("memoWX_022_Chan_zhongshu.md")
+ #link("memoWX_023_Chan_zoushi.md")
+ #link("memoWX_024_Chan_beichi.md")
+ #link("memoKWX_012_Chan_beichi.md")
+ #link("memoWX_025_Chan_buysellpoint.md")
+ #link("memoKWX_013_Chan_buysellpoint.md")
+ #link("memoKWX_014_Chan_intervalNesting.md")
