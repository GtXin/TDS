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

#set text(font: ("Times New Roman", "Liberation Serif", "Songti SC", "Noto Serif CJK SC", "WenQuanYi Zen Hei"), size: 10.8pt, lang: "en")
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


= Chan Charts in Game Styles: miHoYo and LittleBigPlanet as Skins for Structure
<chan-charts-in-game-styles-mihoyo-and-littlebigplanet-as-skins-for-structure>
== 000 --- Background
<000--background>
A Chan chart carries more structure than a plain candle chart, and most tools draw that structure with thin lines and orange boxes that look alike at every level. The user asked for a deep study of two game styles, miHoYo's anime worlds and Media Molecule's LittleBigPlanet 小小大星球, and for thoughts on how their skins and their thinking could show stock data in Chan terms. We read what the studios and their critics have said on record, and we drew sixteen pictures of our own, fourteen of them on real data, to test each idea.

The memo is a proposal for discussion. Nothing in it is implemented in the website or in `src/chanlab/algo/`, and no game asset is copied: every picture is drawn by our script, and every colour is our own approximation. Labels inside the pictures are in Chinese. The data are 15-minute bars of DCE soybean meal, the continuous contract KQ.m\@m, from 2024-10-28 to 2026-08-19, with strokes 笔 and segments 线段 from the memo031 run \[1, 2\]. Centers 中枢 come from the memo022 scanner \[3\]. The divergence 背驰 windows and the buy point 买卖点 candidates in the pictures are chosen by hand for the drawing, since the project's rules for both are still open \[4, 5\].

== 001 --- The Claim
<001--the-claim>
A skin may change what a mark is made of. It must never change where the mark is. Both studios we studied spend their style on deciding what the eye notices first and on making a complicated system feel safe to enter \[6, 7\]. If a Chan chart borrows that habit, the style can carry meaning the plain chart already holds but hides: which structure is confirmed and which can still change, which level a mark belongs to, why a buy point exists, and what sits inside what.

The baseline we restyle is drawn in the manner of chan.py, which draws strokes thin and black, segments thick and green, centers as orange outlined boxes, and MACD in its own pane \[8\]. Candles follow the China convention, red for up. The window runs from bar 430 to bar 1040, 611 bars over 27 calendar dates from 2024-11-22 to 2024-12-30 in Beijing time, and it has no jump between one close and the next open larger than 50 points. It holds 32 strokes. Three stroke-level centers step down, Z1 at 2778 to 2798, Z2 at 2647 to 2682 and Z3 at 2555 to 2586, through two falling segments that end at a low of 2549 on bar 872. A rising segment follows, with Z4 at 2615 to 2634.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig01_baseline.png", width: 82.0%))

#strong[Figure 1.] Baseline in chan.py colours. Four stroke-level centers, the segments clipped at the window edges, three hand-placed buy point candidates, and the MACD windows A and C used later.

]
The memo022 rule closes a center with the stroke that leaves it, so Z3 runs from bar 831 to bar 910 and takes in the first rising stroke after the low. That is a property of the rule applied to strokes, not of the skins, and every picture keeps it.

Every analysis pane in this memo keeps the seven rules below. They are the whole contract between the art and the analysis, and the rest of the memo is a set of materials laid on top of them.

#[#show figure.where(kind: table): set block(breakable: false)
#figure(
  align(center)[#table(
    columns: (38.4%, 61.6%),
    align: (auto,auto,),
    table.header([Rule], [What it protects],),
    table.hline(),
    [Anchors are exact in the analysis pane], [Open, high, low and close, stroke endpoints, center top ZG and bottom ZD sit on a linear or labelled log price axis],
    [Overview views hand off to the flat chart], [A star map, a TV wall, a comic panel with its own scale, a depth view or a planet is for finding things, and any price is read on the flat chart],
    [Confirmed and provisional look different], [The last stroke or segment that can still change never looks finished],
    [Up and down colours are a user setting], [Red is up in mainland China and Japan and down in the West, so structure hues avoid red and green],
    [One toggle per layer per level], [Each structure can be hidden on its own at each level],
    [Divergence is shown as numbers], [The MACD comparison is a ratio or aligned bars, never a textured area],
    [Nothing celebrates], [No confetti, sound or reward on a buy or sell signal],
  )]
  , kind: table
  )

]
== 002 --- What miHoYo Does
<002--what-mihoyo-does>
The pictures below are our own sketches of the game patterns we borrow. Appendix A links to the real screens.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig00_patterns.png", width: 82.0%))

#strong[Figure 2.] Our sketches, not screenshots: Genshin's wish star and element colours, Star Rail's turn-order bar, ZZZ's TV grid, LittleBigPlanet 2's chips and wires, and LittleBigPlanet's three depth layers.

]
=== 002.a Genshin Impact: Readability Before Physics
<002a-genshin-impact-readability-before-physics>
Genshin Impact is an open-world game in an anime style, set in a land called Teyvat \[9\]. The founding statement of its look is Cai Haoyu's GDC 2021 talk, "Genshin Impact: Crafting an Anime Style Open World" \[10\]. He presented anime rendering as a common language across cultures and set art direction ahead of physical accuracy. Two of his examples are about readability: shadow masks on faces that follow the light, and a minimum brightness for trees so they never read too dark \[6\]. The engine talk by Zhenzhong Yi covers the console renderer, its shadows, lighting and post-processing \[11\]. The well-known toon tricks, a ramp texture with warm day rows and cool night rows and a signed distance map for face shadows, come from fans who took the shaders apart, not from miHoYo \[12, 13\].

The game sorts its magic into seven elements, among them Pyro, fire, and Dendro, plants, and each has its own colour. Players see that colour on icons and on the damage numbers that pop up in a fight, and a fan guide lists the damage colours for most elements, seen by us only in a search summary \[14\]. The font is reported by fans to be a modified HYWenHei-85W 汉仪文黑, and we found no published style guide or hex palette from HoYoverse \[15\]. Three values turned up in a fan colour template that we could not open, Pyro \#EC4923, a brown text colour \#C8A079 and a one-star grey \#85949C, so we treat them as unverified \[16\]. The clearest borrowable habit comes from the wish screen, where players draw new characters: the colour of a falling star announces the rarity before the item appears, following a genre ladder in which low rarity is cool and quiet and the top is gold \[17\].

Two encodings carry over to a Chan chart, and they cannot share one channel. One fixed hue per concept is reused on every surface, the way an element colour marks the same element everywhere. Level is the other encoding, and if it also used hue, blue could mean both a segment and the 15-minute level. We give hue to concepts and give level to the rarity stars and to frame weight. A stroke-level center carries three stars and a thin frame, a segment-level center four stars and a thick frame. Buy point classes use Roman numerals, so stars always mean level. Red and green stay with the candles, and Pyro and Dendro are set aside.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig02_teyvat_board.png", width: 82.0%))

#strong[Figure 3.] Teyvat style board, our approximations. Hue marks the concept; stars and frame weight mark the level.

]
The Teyvat skin puts this board on the baseline window. Each center becomes a cream parchment panel with a gold frame that sits exactly on ZG and ZD, and a cream card lists the prices of all four. The stroke gets a pale halo that keeps a minimum brightness on any background, the same rule as the trees. Top and bottom fractals 分型 become small diamonds in teal and amber, centred on the extreme price. The merged K-lines 包含处理 are the 167 merged groups of two or more bars in the window, taken as they are from the run031 records, and drawn as pale glass bodies over the raw candles. The trend type 走势类型 is a banner, and a buy point candidate is an umber badge with its class in Roman numerals.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig03_teyvat_chart.png", width: 82.0%))

#strong[Figure 4.] Teyvat skin. Same window, same coordinates; only the materials change.

]
The level rule shows its worth on a wider span. From bar 150 to bar 1180 the chart holds one whole segment-level center, part of a second, and seven stroke-level ones. The thick four-star frames and the thin three-star frames separate the two levels without a second colour, so the reader can still use colour for the concepts.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig03b_teyvat_levels.png", width: 82.0%))

#strong[Figure 5.] Two levels on one chart, bars 150 to 1180. Thick frames are segment-level centers, thin frames stroke-level centers.

]
Divergence is where a decorated chart can lie. From familiarity with the game, not from a source, Genshin's equipment panel gives one main stat in large numerals and a few sub-stats in a list, and that shape fits a divergence check. It needs checking against the screens linked in Appendix A. We compare the negative MACD histogram area of window A, bars 603 to 634, the first fall into Z2, with window C, bars 831 to 872, the last fall to the low. A is 105.6 over a fall of 121 points, and C is 37.1 over a fall of 71, so C/A is 0.35. The card shows the ratio as the main stat and puts both areas on aligned bars that share one baseline, since position and length rank above area in Cleveland and McGill's ordering of what people read accurately \[18\].

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig04_divergence_card.png", width: 82.0%))

#strong[Figure 6.] Divergence card. The ratio is the main stat; the bars compare lengths, not textured areas. Windows A and C are chosen for the drawing and follow no project rule yet.

]
=== 002.b Honkai: Star Rail: A Map of Levels
<002b-honkai-star-rail-a-map-of-levels>
Star Rail is a turn-based space fantasy in which the player's crew travels between worlds on a train. Its lead game designer Chengnan An describes the aim as a game light and easy to start while carrying rich content \[19\]. A search summary of coverage of his GDC 2025 talk gives two of its principles as Simple and Expandable, and we could not confirm the third \[20\]. In the same interview he describes one character, Acheron, whose screen filter leaves only white, black and red, palette reduction used as a state of the game \[19\]. HoYoverse also moved Star Rail's battle interface into Honkai Impact 3rd for one character, which shows it treats an interface language as a portable asset \[21\].

Two features of the game shape the Astral skin. The map lets the player go from a world to a zone to a scene, and a turn-order bar at the edge of the battle screen shows who acts next. These descriptions come from general familiarity with the game, not from a source, and need checking against the screenshots linked in Appendix A. In the skin, the top layer draws all 53 segments of the series as a route, with the segments of our window in gold. Below it the window opens into its 32 strokes as stations, with Z1 to Z4 as blue platforms. A row of chips at the bottom, in the manner of the turn-order bar, queues the events that are still pending: the next fractal, the last open stroke, whether price leaves the current center. The chips have dashed borders, since nothing in that row is confirmed yet.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig05_starmap.png", width: 82.0%))

#strong[Figure 7.] Astral skin as a star map. Level 1 is every segment; level 2 is the strokes and centers of the window; the queue holds pending events.

]
On the price chart the segment becomes a gold double rail and the stroke a thin white line between planet dots, on a dark navy ground. Acheron's filter becomes a focus mode: the ground goes black, the candles fade to grey, the segment goes neutral, and only the stroke level keeps white with one violet accent on its centers. The accent is never red or green, so the user's candle setting stays free.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig06_astral_chart.png", width: 82.0%))

#strong[Figure 8.] Astral skin, normal and focus mode.

]
=== 002.c Zenless Zone Zero: The Trend as a Comic
<002c-zenless-zone-zero-the-trend-as-a-comic>
Zenless Zone Zero, ZZZ, is an action game set in a modern city. Its producer Zhenyu Li comes from packaging and graphic design. He has said that a city has no natural landscape, so signs and brand graphics carry the look, and that the character screen keeps one side calm to balance dense numbers on the other \[22\]. The game won a CEDEC AWARDS 2025 prize for visual arts and tells much of its story in comic panels \[23, 24\]. A GCORES critic measured the interface and found pure black behind pure white, an accent sampled at full saturation and an extra-bold display face used even for body text, and called the result hard to read \[25\]. We take the panel and the sign from ZZZ and leave the contrast behind.

The Hollow skin replays a trend as four comic panels. The panels cut the window at bars 600, 830 and 915, so each panel starts on the bar where the last one ended, adjacent panels share only that bar, and together they cover the window. Each caption names one event: Z1 forms, price falls out of Z1 into Z2, a new low forms Z3 with less force, and price turns. The divergence label sits in a speech box pointing at the last fall, with its ratio printed beneath. Strokes are black ink with a yellow core, centers are dark tiles with scanlines, and the buy point candidates are yellow stickers.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig07_comic.png", width: 82.0%))

#strong[Figure 9.] Hollow skin as a comic replay. Each panel has its own price scale on its left edge.

]
In early versions the player explored a Hollow, a sealed-off disaster zone, through a grid of old TV screens; the description of how it played comes from familiarity with the game. That grid gives the second idea. Each tile shows one level for the same moment, and a yellow frame in each tile marks the span the next tile enlarges: the segment level over the whole history, the strokes of the window, the bars around Z3, and the MACD of the window with A and C. The developers took TV mode out of the main story, and they said the complaints were about how much of it there was and how it was shown, not the idea \[26, 27\]. The grid belongs in an overview, not in every view. Its tiles carry no price axis, so it falls under the hand-off rule.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig08_tvwall.png", width: 82.0%))

#strong[Figure 10.] Hollow skin as a TV wall. Yellow frames link each tile to the one that enlarges it.

]
=== 002.d Honkai Impact 3rd: A Contrast
<002d-honkai-impact-3rd-a-contrast>
Honkai Impact 3rd is the older line. A secondary source reports a Unite Beijing 2018 talk on its mobile toon pipeline \[28\]. From familiarity with the game, not from a source, its interface uses angular cyan frames and chevrons. That look suits a live watch view, with thin cyan outlines on live centers and gauges that show where price sits between ZD and ZG at each level. We did not draw it. Its density is the risk, and two levels on one screen is the most it should carry.

== 003 --- What LittleBigPlanet Does
<003--what-littlebigplanet-does>
=== 003.a A Craft Box That Disarms
<003a-a-craft-box-that-disarms>
LittleBigPlanet is a side-on platform game in which players build their own levels from cloth, cardboard and wood, and share them. Media Molecule wanted the look to be disarming, so players would stop worrying that they were not creative \[7\]. Kareem Ettouney called the game a craft box of tools, fabrics and widgets at Develop 2009, and he credited the camcorder-like blur and depth of field for its miniature, handmade feel \[29\]. Alex Evans cut the background layers from nearly unlimited to three \[30\]. The team built levels in full 3D first and then called the 2.5D restriction, a flat play area with a few layers of depth, entirely a game design decision, and a designer said each restriction improved the game's quality \[31\]. LittleBigPlanet 1 and 2 keep three playable layers, and LittleBigPlanet 3 opened sixteen to creators \[32, 33\].

The Craftworld skin, named after the world of the later games, uses a small, fixed set of materials, each with one job. Centers are blue felt panels with a stitched border on ZG and ZD, all in one felt, since the centers are one concept. Fractals are brass push pins, strokes are taut string between them, and the segment is a wooden rod bolted at its ends. Buy point candidates are bubbles marked with their class, and the trend type is a hanging wooden sign. The string stays straight, since a slack string would move the line between two exact prices.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig09_craftworld.png", width: 82.0%))

#strong[Figure 11.] Craftworld skin. Felt centers, pin fractals, string strokes, a wooden segment and bubble buy points.

]
=== 003.b Chips and Wires
<003b-chips-and-wires>
LittleBigPlanet 2 puts logic gadgets, gates, counters, timers and sensors, on a microchip \[34\]. The chip opens into a circuit board whose size does not depend on the object it is attached to, and the board can hold more chips \[35\]. Media Molecule admitted that chips nested inside chips get complicated fast, and its advice was to use the notes tool and comment the circuit \[36\].

This is the most direct model we found for nested Chan structure. The falling trend is a chip that opens into a board. Inside, the chips for Z2 and Z3 feed a comparator chip that holds the two MACD areas and the ratio, and a lit wire runs from the comparator to the class I candidate at 2549. A wire runs from class I to class II at 2608, and a Z4 chip feeds class III at 2662, the pullback that stays above Z4's ZG of 2634. The chart then shows why a point exists, not only where it is, and a note on the board says which parts are still illustrative.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig10_microchip.png", width: 82.0%))

#strong[Figure 12.] The falling trend opened as a circuit board. Wires are evidence: class I comes from the comparator, class II from class I, class III from Z4.

]
The three layers give the same nesting in depth. The back layer holds the level above, the segments and their centers. The middle layer holds the current level, and the front layer holds only notes, stickers and wires, joined by dotted lines to the prices they refer to. A tilted plane distorts prices, so this view is for finding things, and reading a price means turning back to the flat chart.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig11_planes.png", width: 82.0%))

#strong[Figure 13.] Three depth planes, one level each, with notes in front. Schematic projection.

]
=== 003.c The Tiny Planet
<003c-the-tiny-planet>
The game's name puts a small planet at its center, but we found no source on how its menus use one, so the planet view borrows from little-planet photos and Super Mario Galaxy instead. A little planet photo is a stereographic projection of a full panorama. It keeps local angles, but it keeps neither length nor area, and stretching grows toward the rim \[37\]. Things look like toys when the blur follows the depth of the scene, as Held and colleagues showed for tilt-shift pictures \[38\]. Nintendo's Koizumi has said he liked the round worlds of Super Mario Galaxy since players don't get lost on them \[39\].

Our picture is a simpler polar wrap, not a stereographic projection. Time is the angle, starting at the top and running clockwise, and price is the radius. The eight segment-level centers become blue rings and the lows of falling segments become yellow flags. The planet shows the whole history as one small world, and it is a good door into the other views. It cannot be used to compare: the same price move at two radii has the same radial length, but a center of the same height and length covers more area further out. Spirals help find repeating patterns in time \[40\], and Chan structure does not repeat on a clock, so we claim no analytic gain for this view.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig12_tinyplanet.png", width: 82.0%))

#strong[Figure 14.] Tiny planet overview of all 10,060 bars, and why it cannot compare.

]
== 004 --- Rules Every Skin Keeps
<004--rules-every-skin-keeps>
=== 004.a Position Comes First
<004a-position-comes-first>
Chan structure is mostly position, and position on a common scale ranks first in Cleveland and McGill's ordering, ahead of length, angle, area and colour \[18\]. A skin can change texture, fill, outline, glow and badge shape. It cannot wobble an anchor, curve a stroke, tilt the analysis pane or wrap it around a circle. The figure below draws the bars around Z3 with the real layers of three skins and lays the same stroke endpoints and the ZG and ZD lines of Z3 over each. It shows the rule. It does not test it: both are drawn from the same numbers, and a pixel test of rendered skins is still to be done.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig13_integrity.png", width: 82.0%))

#strong[Figure 15.] Stroke endpoints in magenta and ZG and ZD of Z3 as dotted lines, over the real layers of the baseline, Teyvat and Craftworld.

]
Decoration is not the enemy, and it is not a free pass. Bateman and colleagues found that embellished charts were read about as accurately as plain ones and remembered better two to three weeks later, and they still did not recommend embellishment in general \[41\]. Borkin and colleagues found that recognisable pictures make a chart memorable, and they warned that memorable is not the same as good \[42\]. Wood and colleagues found that a sketchy, hand-drawn style makes area judgements worse, and they argue that it also tells the reader a result is not final \[43\]. That settles two choices at once. Divergence is never judged from a textured area, and the sketchy look is kept for the one job it does well, which is marking what can still change.

=== 004.b Provisional Looks Provisional
<004b-provisional-looks-provisional>
One commercial TradingView Chan script says it draws confirmed structure solid and structure that can still change dashed, a vendor claim we did not test \[44\]. Each skin carries that rule at the stroke level in its own material: ink and pencil in Teyvat, ink with a yellow core and a thin dashed line in Hollow, taut string and loose thread in Craftworld. In the picture we treat the last stroke of the window as unconfirmed only to show the style.

#block(breakable: false, above: 1.2em, below: 1.4em)[
#box(image("/docs/memo/memoWX_047_ChanVisualStyle/fig14_provisional.png", width: 82.0%))

#strong[Figure 16.] Confirmed and provisional strokes. The last stroke is marked provisional for illustration.

]
=== 004.c Colour and Celebration
<004c-colour-and-celebration>
Up and down colours are a user setting, not part of the art. Mainland China and Japan use red for up, and Hong Kong is reported to use the Western scheme \[45\]. Every skin draws its structure hues from outside red and green, so the user can flip the candles without breaking the skin.

Ceremony is the other risk. Robinhood removed its first-trade confetti in 2021 \[46\]. In 2024 it paid \$7.5M to Massachusetts under an order that bans celebratory imagery for accounts in that state \[47\]. In June 2025 the SEC withdrew its 2023 proposal on predictive data analytics in broker apps, the successor to its 2021 request for comment on digital engagement practices \[48\], so the risk now sits with state regulators and with reputation. The Genshin habit of colour first and a bigger animation for a bigger event belongs to replay and teaching, where a structure is confirmed. It never attaches to a trade, and a buy or sell point is labelled as an analytical class, not as advice.

== 005 --- The Mapping
<005--the-mapping>
The table gives one material per structure in each skin. Every row is our design proposal, and no developer has endorsed it. Items marked † are described but not drawn in this memo.

#figure(
  align(center)[#table(
    columns: (16.28%, 22.1%, 19.75%, 21.75%, 20.12%),
    align: (auto,auto,auto,auto,auto,),
    table.header([Chan structure], [Teyvat], [Astral], [Hollow], [Craftworld],),
    table.hline(),
    [Merged K-line 包含处理], [pale glass body from the run031 merged record], [outline around the merged bar †], [thick black outline on the true edges †], [one sponge block cut to the merged range †],
    [Fractal 分型], [teal diamond for a top, amber for a bottom], [planet dot at the extreme], [sticker tag with a leader line to the price †], [brass push pin],
    [Stroke 笔], [ink line with a minimum-brightness halo], [thin white line], [black ink with a yellow core], [taut string],
    [Segment 线段], [heavier blue line], [gold double rail], [caution tape, broken when provisional †], [wooden rod],
    [Center 中枢], [cream panel with gold frame on ZG and ZD], [navy platform between ZG and ZD], [dark scanline tile], [blue felt panel with stitched border],
    [Trend type 走势类型], [brown banner], [the gold route on the star map], [comic replay, one panel per event], [hanging wooden sign],
    [Divergence 背驰], [equipment-style card, ratio as main stat], [the same card in navy †], [speech box with the ratio beneath], [comparator chip wired to both moves],
    [Buy and sell point 买卖点], [umber badge with Roman numeral], [glyph on a dark badge †], [numbered sticker], [bubble wired to its evidence],
    [Nested levels 区间套], [stars and frame weight], [star map drill-down and focus mode], [TV wall, one tile per level], [three depth planes and chips that open],
  )]
  , kind: table
  )

== 006 --- How It Would Be Built
<006--how-it-would-be-built>
The candles and MACD go on a fast Canvas 2D base. lightweight-charts is reported to stay smooth up to about 40,000 bars on an M1 in Chrome \[49\], and czsc already exports lightweight-charts pages with several periods \[50\]. The Chan structures go on an overlay that uses the same price-to-pixel transform, so a skin can never move a mark. rough.js can draw the hand-made look with set roughness and hatching \[51\]. Its wiki lists a seed option, which we have not tested \[52\]. Each object needs its own stored seed or cached path, so its wobble stays the same when the user pans. The planet and the depth planes can use three.js toon materials with a stepped gradient map and an outline pass \[53\]. Paper and felt textures belong on one background layer, not on every mark.

The algorithm code stays as it is. A skin is a theme for the website, a table of materials keyed by structure and level that reads the same structure records the backend already produces. The proposal adds nothing to `src/chanlab/algo/`, as the project rules require.

== 007 --- Open Questions
<007--open-questions>
+ #strong[Which skin first.] We suggest Craftworld for teaching and Teyvat for daily reading. The chips and wires answer the question a learner asks most, why a point is there, and stars with frame weight are the cheapest way to show level to a daily user.
+ #strong[A sourced colour table.] The palettes here are ours. Sampling the Interface In Game screens, or opening the fan colour templates by hand, would give values we can cite \[16, 54\].
+ #strong[A reading test.] No study has measured candle reading under a stylised skin. A pixel test of anchors under each skin, then a small test of ZG, ZD and endpoint reading by people against the chan.py baseline, would settle whether the rules hold for readers as well as for code.
+ #strong[Divergence and buy points.] The A and C windows and the three buy point candidates are illustrative. They follow the project's rules only once memo024 and memo025, or the proposals in memo045 and memo046, are settled \[4, 5, 55, 56\].
+ #strong[Rules outside the United States.] We did not check the CSRC or the SFC on game-like features in trading apps.

== Appendix A --- Reference Images by Game
<appendix-a--reference-images-by-game>
These pages host official or well-known images. None was downloaded. Licences need checking before any reuse.

#figure(
  align(center)[#table(
    columns: (25.71%, 31.67%, 42.62%),
    align: (auto,auto,auto,),
    table.header([Game], [Page], [What it shows],),
    table.hline(),
    [Genshin Impact], [#link("https://www.famitsu.com/news/202107/23228135.html")[Famitsu GDC 2021 report]], [slide photos of clouds, terrain and the character pipeline],
    [Genshin Impact], [#link("https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi")[Zhenzhong Yi deck]], [console rendering slides],
    [Genshin Impact], [#link("https://www.interfaceingame.com/games/genshin-impact/")[Interface In Game]], [about 190 UI screens: wish, constellation, attributes, inventory, map],
    [Genshin Impact], [#link("https://genshin.hoyoverse.com/en/")[Official site]], [key art and regions],
    [Genshin Impact], [#link("https://www.gematsu.com/gallery/genshin-impact/october-23-2026/")[Gematsu gallery]], [official screenshots],
    [Genshin Impact], [#link("https://juejin.cn/post/7207631397094948920")[Fan shader breakdown]], [ramp, lightmap and face-shadow maps],
    [Honkai: Star Rail], [#link("https://hsr.hoyoverse.com/")[Official site]], [key art and worlds],
    [Honkai: Star Rail], [#link("https://www.gematsu.com/gallery/honkai-star-rail")[Gematsu gallery]], [combat action bar and menus],
    [Honkai: Star Rail], [#link("https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/")[Siliconera]], [Star Rail battle UI inside Honkai Impact 3rd],
    [Honkai: Star Rail], [#link("https://techwiser.com/what-do-all-icons-and-symbols-mean-in-honkai-star-rail/")[Icon glossary]], [icons with screenshots],
    [Zenless Zone Zero], [#link("https://zenless.hoyoverse.com/")[Official site]], [key art and city],
    [Zenless Zone Zero], [#link("https://www.hoyolab.com/article/27972591")[Creator Notes Vol. 1]], [character screen layout, calm side and dense side],
    [Zenless Zone Zero], [#link("https://www.gematsu.com/gallery/zenless-zone-zero/august-3-2024/")[Gematsu gallery, Aug 2024]], [official screenshots],
    [Zenless Zone Zero], [#link("https://www.pockettactics.com/zenless-zone-zero/tv-mode")[TV mode]], [the Hollow TV grid],
    [Zenless Zone Zero], [#link("https://www.gcores.com/articles/185722")[GCORES critique]], [annotated UI colour and font],
    [LittleBigPlanet], [#link("https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/")[PlayStation Blog 2017]], [prototypes and the craft look],
    [LittleBigPlanet], [#link("https://advances.realtimerendering.com/s2009/final_alex_siggraph.ppt")[Alex Evans, SIGGRAPH 2009]], [renderer slides],
    [LittleBigPlanet], [#link("https://giantbomb.com/wiki/Games/LittleBigPlanet/Images")[Giant Bomb gallery]], [screenshots],
    [LittleBigPlanet], [#link("https://kotaku.com/the-art-of-littlebigplanet-never-compromise-5186059")[The Art of LittleBigPlanet]], [art book pages],
    [LittleBigPlanet 2], [#link("https://tcrf.net/LittleBigPlanet_2")[TCRF]], [logic tool icons and unused content],
    [Sackboy], [#link("https://opencritic.com/game/10519/-/media")[OpenCritic media]], [Sackboy: A Big Adventure screenshots],
    [Tiny planet], [#link("https://paulbourke.net/panorama/littleplanet")[Paul Bourke]], [how a little planet is made],
    [Tiny planet], [#link("https://www.npr.org/sections/pictureshow/2009/03/little_planets.html")[NPR little planets]], [photo gallery],
    [Tearaway], [#link("https://blog.playstation.com/2013/02/06/piecing-together-the-weird-world-of-tearaway/")[PlayStation Blog]], [Media Molecule's paper world],
    [Chan baselines], [#link("https://github.com/Vespa314/chan.py")[chan.py]], [README images of the plain Chan chart],
    [Chan baselines], [#link("https://github.com/waditu/czsc/raw/master/docs/images/czsc-demo.gif")[czsc demo]], [animated Chan chart],
  )]
  , kind: table
  )

== Appendix B --- Reproduction
<appendix-b--reproduction>
The figures are drawn by `artifacts/mas/memo047-visualization/figures/make_figures.py` with the data loader `chandata.py` beside it, run from the TDS folder with `PYTHONPATH=src:.` and a Python that has matplotlib. The computed values used in the text are written to `figures/checks.json`. Centers in the window come from `scan_zhongshus` applied to strokes, a stroke-level use of the memo022 rule. The planet and the level views use the same scanner applied to segments. Merged bars are read from the `chanlab.merged_features.v1` records of the run031 context file.

A first draft used bars 7700 to 8070. Review found that its turn rested on one jump at bar 7983, 2026-04-08 13:00 UTC, from a close of 2835 to an open of 2961. The series has eight jumps of more than 50 points between one close and the next open. We did not check whether they are contract rolls or market gaps, and the present window avoids them. The research notes and the long report are in `artifacts/mas/memo047-visualization/`.

== References
<references>
+ Run031 strokes and segments, bi-strong\_xd-strong table and context (DCE KQ.m\@m, 15m). #link("../../artifacts/mas/xianduan-family/run031/full/bi-strong_xd-strong/context.csv")[context.csv]
+ memoWX\_031 Xianduan family implementation plan. #link("memoWX_031_xianduanFamily.md")
+ memoWX\_022 Chan\_zhongshu. #link("memoWX_022_Chan_zhongshu.md")
+ memoWX\_024 Chan\_beichi. #link("memoWX_024_Chan_beichi.md")
+ memoWX\_025 Chan\_buysellpoint. #link("memoWX_025_Chan_buysellpoint.md")
+ Famitsu. Report on Cai Haoyu, GDC 2021, Genshin Impact anime-style open world. 2021. #link("https://www.famitsu.com/news/202107/23228135.html")
+ PlayStation Blog. Extended Play: how LittleBigPlanet made everyone a game maker. 2017. #link("https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/")
+ Vespa314. chan.py, README and plot configuration. #link("https://github.com/Vespa314/chan.py")
+ HoYoverse. Genshin Impact official site. #link("https://genshin.hoyoverse.com/en/")
+ Cai H. 'Genshin Impact': Crafting an Anime Style Open World. GDC 2021, GDC Vault. #link("https://gdcvault.com/play/1027538/-Genshin-Impact-Crafting-an")
+ Yi Z. From Mobile to Console: Genshin Impact's rendering technology on console. Unite Seoul 2020 / Unity Dojo 2021, slides. #link("https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi")
+ Juejin repost of a Zhihu fan breakdown of Genshin toon shading (unofficial). #link("https://juejin.cn/post/7207631397094948920")
+ NoiRC256. URPSimpleGenshinShaders (fan shader reproduction). #link("https://github.com/NoiRC256/URPSimpleGenshinShaders")
+ Game8. Genshin Impact damage number colours (fan guide). #link("https://game8.co/games/Genshin-Impact/archives/384388")
+ Made Good Designs. Genshin Impact font (fan-reported). #link("https://madegooddesigns.com/genshin-impact-font/")
+ Moegirlpedia. Template:Genshincolor (seen as a search snippet only; unverified). #link("https://en.moegirl.org.cn/Template:Genshincolor")
+ HostedGG. Gacha pull reveal colour culture. #link("https://hostedgg.com/blog/gacha-pull-reveal-color-culture")
+ Cleveland WS, McGill R. Graphical perception. J Am Stat Assoc. 1984. #link("https://vis.pku.edu.cn/course/visclass_f25/material/Graphical_perception.pdf")
+ Anime News Network. Honkai: Star Rail lead game designer Chengnan An interview. 2025-04-28. #link("https://animenewsnetwork.com/interview/2025-04-28/honkai-star-rail-lead-game-designer-chengnan-an-on-creating-an-immersive-world/.223853")
+ Gamers Heroes. Honkai: Star Rail GDC 2025 interview with Chengnan An. #link("https://www.gamersheroes.com/features/honkai-star-rail-gdc-2025-interview-chengnan-an-discusses-creation-community-and-more/")
+ Siliconera. Honkai Impact 3rd Sparkle battlesuit uses Honkai: Star Rail UI. #link("https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/")
+ Li Z. Ridu Creator Notes Vol. 1, Zenless Zone Zero. HoYoLAB. 2024. #link("https://www.hoyolab.com/article/27972591")
+ Denfaminicogamer. Interview on Zenless Zone Zero visual arts, CEDEC AWARDS 2025. #link("https://news.denfaminicogamer.jp/interview/250819z/1")
+ Icy Veins. How Zenless Zone Zero builds its storytelling and cutscenes. #link("https://www.icy-veins.com/zenless-zone-zero/news/how-zenless-zone-zero-build-its-storytelling-and-cutscenes/")
+ KaKira. Critique of Zenless Zone Zero UI colour and type. GCORES. 2024-07-26. #link("https://www.gcores.com/articles/185722")
+ Siliconera. Zenless Zone Zero to lose TV mode in main story. #link("https://www.siliconera.com/zenless-zone-zero-to-lose-tv-mode-in-main-story/")
+ GamesRadar. Zenless Zone Zero developers on the future of TV mode. #link("https://gamesradar.com/games/action-rpg/for-update-1-4-zenless-zone-zero-devs-weigh-in-on-the-future-of-tv-mode-the-games-young-team-its-growing-roster-of-sexy-characters-and-roguelike-fun")
+ Tencent Cloud. Secondary report on Honkai Impact 3rd toon rendering, Unite Beijing 2018. #link("https://cloud.tencent.com/developer/news/659874")
+ Game Developer. Develop 2009: LittleBigPlanet's cohesive chaos. #link("https://gamedeveloper.com/game-platforms/develop-2009-i-littlebigplanet-i-s-cohesive-chaos")
+ Game Developer. In-depth: Media Molecule on LBP's genesis and future. #link("https://www.gamedeveloper.com/game-platforms/in-depth-media-molecule-on-i-lbp-i-s-genesis-and-future")
+ Engadget. Media Molecule toyed with full 3D level design in first LittleBigPlanet. 2010. #link("https://www.engadget.com/2010/08/19/media-molecule-toyed-with-full-3d-level-design-in-first-littlebi/")
+ Wikipedia. LittleBigPlanet (2008 video game). #link("https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game)")
+ Wikipedia. LittleBigPlanet 3. #link("https://en.wikipedia.org/wiki/LittleBigPlanet_3")
+ WonderHowTo. Use the basic logic tools in LittleBigPlanet 2. #link("https://ps3.wonderhowto.com/how-to/use-basic-logic-tools-littlebigplanet-2-422987")
+ GameSpot. LittleBigPlanet 2 hands-on. #link("https://gamespot.com/articles/little-big-planet-2-hands-on/1100-6261823/")
+ Media Molecule blog. Emails from the Molecule: help. #link("https://www.mediamolecule.com/blog/article/emails_from_the_molecule_help")
+ Bourke P. Little planets. #link("https://paulbourke.net/panorama/littleplanet")
+ Held RT, Cooper EA, O'Brien JF, Banks MS. Using blur to affect perceived distance and size. ACM Trans Graph. 2010. #link("https://pmc.ncbi.nlm.nih.gov/articles/PMC3088122")
+ kottke.org. Interview with Nintendo game designer Yoshiaki Koizumi. 2007. #link("https://kottke.org/07/11/nice-interview-with-nintendo-game-designer-yoshiaki")
+ Weber M, Alexa M, Müller W. Visualizing time-series on spirals. IEEE InfoVis. 2001. #link("https://vis.pku.edu.cn/course/datavis_f23/material/Visualizing_Time-Series_on_Spirals.pdf")
+ Bateman S, et al. Useful junk? The effects of visual embellishment on comprehension and memorability of charts. CHI. 2010. #link("https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf")
+ Borkin MA, et al. What makes a visualization memorable? IEEE TVCG. 2013. #link("https://vcg.seas.harvard.edu/publications/20130101-what-makes-a-visualization-memorable")
+ Wood J, Isenberg P, Isenberg T, Dykes J, Boukhelifa N, Slingsby A. Sketchy rendering for information visualization. IEEE TVCG. 2012. #link("https://openaccess.city.ac.uk/id/eprint/1274/1/wood_sketchy_2012.pdf")
+ TradingView. Zizai Pro Chan script. #link("https://in.tradingview.com/script/Tk4aMdCC/")
+ Benzinga. Red and green conventions in China, Japan and Taiwan. 2021. #link("https://www.benzinga.com/general/education/21/10/23258001/did-you-know-you-dont-want-to-be-in-the-green-if-youre-trading-in-china-japan-or-taiwan")
+ CNBC. Robinhood gets rid of confetti feature amid scrutiny over gamification. 2021-03-31. #link("https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html")
+ Massachusetts Securities Division. Robinhood consent order. 2024. #link("https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf")
+ Paul Hastings. SEC withdraws 14 pending rule proposals. 2025. #link("https://www.paulhastings.com/thought-leadership/sec-withdraws-14-pending-rule-proposals")
+ lightweight-charts discussion \#1192 on large datasets. #link("https://github.com/tradingview/lightweight-charts/discussions/1192")
+ waditu. czsc. #link("https://github.com/waditu/czsc")
+ rough-stuff. rough.js. #link("https://github.com/rough-stuff/rough")
+ rough-stuff. rough.js wiki, options. #link("https://github.com/rough-stuff/rough/wiki")
+ three.js documentation. MeshToonMaterial. #link("https://threejs.org/docs/pages/MeshToonMaterial.html")
+ Interface In Game. Genshin Impact screens. #link("https://www.interfaceingame.com/games/genshin-impact/")
+ memoWX\_045 Chan\_beichi proposal. #link("memoWX_045_Chan_beichi.md")
+ memoWX\_046 Chan\_buysellpoint proposal. #link("memoWX_046_Chan_buysellpoint.md")
