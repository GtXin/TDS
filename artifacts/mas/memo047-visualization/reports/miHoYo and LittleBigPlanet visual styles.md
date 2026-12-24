# Skin Chan charts with art direction

HoYoverse games and LittleBigPlanet can both skin a Chan theory chart, and the reason is the same in each case. Their art direction is disciplined and readable, and that is the part worth borrowing. The decoration is not. miHoYo's own talks describe a style in which artists override physics so that key things stay readable: face-shadow masks, a minimum brightness for trees, and single-tint grass ([Famitsu](https://www.famitsu.com/news/202107/23228135.html)). Media Molecule's founders describe LittleBigPlanet as a "disarming" craft box. They kept the game coherent by cutting things away, for example reducing background layers from "nearly unlimited" to **three** ([Game Developer](https://www.gamedeveloper.com/game-platforms/in-depth-media-molecule-on-i-lbp-i-s-genesis-and-future); [PlayStation Blog](https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/)). Applied to Chan structures (merged K-lines, 分型, 笔, 线段, 中枢, 走势类型, 背驰, 买卖点 and multi-level 区间套), these philosophies give each game element a job in the chart. Genshin's element hues become categorical colour, and its rarity tiers become a level ladder. Star Rail's star-map drill-down becomes level navigation. LittleBigPlanet's nested microchips become containment, its stickers become point annotations, and its three depth planes become level layering. Zenless Zone Zero's comic panels become trend replay. The integrity constraint does not bend. Every price-bearing coordinate stays exact on a linear or labelled log axis: OHLC, stroke endpoints, and the 中枢 top and bottom (ZG/ZD). Provisional structure must look provisional. No celebration may attach to buy or sell signals, a feature regulators have already punished ([MA consent order](https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf)). The research has gaps. HoYoverse has published no UI style guide or hex palette. Several HSR and ZZZ conventions below come from observing the games, not from a source. Every skin mapping is a design proposal, not something a developer has endorsed.

## miHoYo's art direction puts readability ahead of physical accuracy

The founding statement of HoYoverse style is Cai Haoyu's GDC 2021 talk, "'Genshin Impact': Crafting an Anime Style Open World". Its abstract sets the game against "the photorealistic game world" and promises the "art core pillars" behind the choice of an anime style ([GDC Vault](https://gdcvault.com/play/1027538/-Genshin-Impact-Crafting-an)). Cai presents anime rendering as a **cross-cultural common language**: Liyue's Chinese motifs are built so that players unfamiliar with them still find something to discover. He also admits that stylisation was partly practical, because realistic weather and lighting were judged too difficult ([Famitsu](https://www.famitsu.com/news/202107/23228135.html)). The technical claims in the talk all follow one principle. Physics gives way wherever it hurts readability:

- **Faces:** custom shadow masks respond to light direction, because standard shading produced the wrong face shadows.
- **Trees:** foliage gets a minimum light intensity so it never reads too dark.
- **Grass:** each patch carries a single tintable base colour.
- **Clouds:** clouds are keyframed silhouettes with rim-highlight maps, which keeps them consistent across the 24-hour cycle.

All of these come from the talk as reported by [Famitsu](https://www.famitsu.com/news/202107/23228135.html). The engine-level talk by Zhenzhong Yi covers a conventional AAA stack: 8-cascade shadow maps, clustered deferred lights, and HDR tone mapping through a colour LUT to simulate hue shift ([Docswell slides](https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi); [summary](https://nugglet.github.io/posts/2022/12/console_graphics_rendering_pipeline_genshin_impact)). The well-known toon details are **fan reverse-engineering, not official**. They include a 10-row ramp texture with warm day rows and cool night rows, lightmap channels that encode material ID, and SDF face-shadow threshold maps ([Juejin](https://juejin.cn/post/7207631397094948920); [URPSimpleGenshinShaders](https://github.com/NoiRC256/URPSimpleGenshinShaders)). The ramp's day/night split is still a useful idea for chart themes: a dark mode can change hue, not only lightness.

Genshin's UI vocabulary is less well documented than its rendering. The font is reported to be a modified **HYWenHei-85W**, but that claim is fan-sourced, and HoYoverse has published no UI font specification ([madegooddesigns](https://madegooddesigns.com/genshin-impact-font/)). Design commentary describes a palette of creams, golds and deep blues with elemental accents, legible sans-serif type for data and serif type for titles ([madegooddesigns](https://madegooddesigns.com/?p=9268)). Only three hex values turned up, all from a search snippet that was not fetched and verified: **Pyro #EC4923**, text brown **#C8A079** and 1★ grey **#85949C** ([Moegirl](https://en.moegirl.org.cn/Template:Genshincolor)). The gacha reveal offers the most transferable principle. A star's colour announces its rarity before the item's identity appears, following the genre rule that "low rarity is cool and quiet, the mid rarity warms up, and the top rarity is gold" ([HostedGG](https://hostedgg.com/blog/gacha-pull-reveal-color-culture)). Damage numbers take their element's colour, with Physical shown in white ([Game8](https://game8.co/games/Genshin-Impact/archives/384388)). Genshin's design system therefore gives a chart two ready-made encodings: one fixed categorical hue per concept, reused on every surface, and an ordinal warm-up ladder for significance.

Star Rail and Zenless Zone Zero take this logic in different directions. Star Rail's lead designer Chengnan An says the aim is a game "light and easy to start while providing rich content". He uses palette reduction as a narrative state: Acheron's screen filter leaves "only three colors... white, black, and red" ([Anime News Network](https://animenewsnetwork.com/interview/2025-04-28/honkai-star-rail-lead-game-designer-chengnan-an-on-creating-an-immersive-world/.223853)). Coverage of his GDC 2025 talk reports the design principles "Simple" and "Expandable". That comes from a search snippet; the third principle was not confirmed ([GamersHeroes](https://www.gamersheroes.com/features/honkai-star-rail-gdc-2025-interview-chengnan-an-discusses-creation-community-and-more/)). HoYoverse also carried Star Rail's battle UI into Honkai Impact 3rd, which shows it treats a UI language as a brand asset that can move between games ([Siliconera](https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/)).

ZZZ producer Zhenyu Li comes from packaging and graphic design. He explains that a city setting has no natural landscape, so signage and brand graphics carry the identity. The team used "high-quality visual packaging with minimal animated transitions". The character screen keeps the left side relaxed to balance dense information on the right ([HoYoLAB Creator Notes](https://www.hoyolab.com/article/27972591)). ZZZ won a **CEDEC AWARDS 2025 Visual Arts excellence award**, uses dynamic comic panels as a key storytelling device, and designs faction silhouettes as groups before adding detail ([Denfaminicogamer](https://news.denfaminicogamer.jp/interview/250819z/1); [Icy Veins](https://www.icy-veins.com/zenless-zone-zero/news/how-zenless-zone-zero-build-its-storytelling-and-cutscenes/)).

ZZZ's UI also gives a warning. A GCORES critic measured pure **#000000** backgrounds behind pure **#FFFFFF** text, accents at **100% HSB saturation**, and an extra-bold display face (probably 印品鸿蒙体) used for body text. The critic called the UI unprofessional and noted halation on OLED screens. Related posts criticise buttons that pulse to the music and flashing effects that carry no meaning ([GCORES 185722](https://www.gcores.com/articles/185722); [GCORES 186000](https://www.gcores.com/articles/186000)). Honkai Impact 3rd is the lineage contrast. He Jia's Unite Beijing 2018 talk reportedly presented its mobile toon pipeline, and miHoYo reportedly holds patents on cartoon light/shadow and outline rendering. Both claims come from a secondary source ([Tencent Cloud](https://cloud.tencent.com/developer/news/659874)). Its angular cyan mecha HUD is described only from observation of the game.

## LittleBigPlanet makes complex systems approachable through physical constraint

Media Molecule talks about the look in emotional terms rather than technical ones. Kareem Ettouney and Mark Healey wanted the style to be **"disarming"**, so that players would stop worrying about not being creative. "Creativity is taboo, for some reason," Ettouney said. Alex Evans wrote shaders so that materials "looked as real as they behaved" under real-time physics ([PlayStation Blog](https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/)). At Develop 2009, Ettouney called the game a **"craft box"** of tools, fabrics and widgets that could hold styles "from ancient woodblock prints to high-tech architecture". He credited camcorder-like post-processing, depth of field and motion blur for the **miniature, handmade** feel. Healey added that programmers built technical features to serve the art vision, not for their own sake ([Game Developer, Develop 2009](https://gamedeveloper.com/game-platforms/develop-2009-i-littlebigplanet-i-s-cohesive-chaos)).

The design rule is **constraint produces coherence**. Evans cut the background layers to three, and the artists nearly killed him for it ([Game Developer](https://www.gamedeveloper.com/game-platforms/in-depth-media-molecule-on-i-lbp-i-s-genesis-and-future)). At Paris GDC 2008 he said "the more we removed, the more people were willing to play" ([Game Developer](https://www.gamedeveloper.com/game-platforms/paris-gdc-media-molecule-on-making-i-littlebigplanet-i-)). The team also built levels in full 3D first. They then said the 2.5D restriction was "entirely a game design decision", because each restriction they imposed improved quality ([Engadget](https://www.engadget.com/2010/08/19/media-molecule-toyed-with-full-3d-level-design-in-first-littlebi/)).

LBP1 and LBP2 keep three playable depth layers, and LBP3 opened **16** to creators ([Wikipedia LBP1](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game)); [Wikipedia LBP3](https://en.wikipedia.org/wiki/LittleBigPlanet_3)). Players can stamp stickers on any object. The Popit menu pops up above Sackboy's head to give access to tools and materials ([Wikipedia LBP1](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game)); [PlayStation Blog](https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/)). A fan guide reports that score bubbles are worth 10 points and prize bubbles 50, and that every 5 consecutive bubbles adds +1 to a multiplier capped at ×100 ([Supercheats](https://www.supercheats.com/guides/little-big-planet/bubbles)). The specific material list (cardboard, sponge, felt, dark matter and others) and the UI typeface were **not confirmed** by any source fetched for this report.

LBP2's logic editor is the most direct precedent for showing nested structure. Gadgets such as AND, OR, XOR and NOT gates, counters, timers and sensors sit on a **microchip**. The microchip opens into a circuit board whose size is independent of the object it is attached to, and the board can hold further microchips ([WonderHowTo](https://ps3.wonderhowto.com/how-to/use-basic-logic-tools-littlebigplanet-2-422987); [GameSpot](https://gamespot.com/articles/little-big-planet-2-hands-on/1100-6261823/)). Media Molecule admitted that "endless microchips nested within each other" become "very complicated". Its official advice was: "use the notes tool! Comment your code!" ([Media Molecule blog](https://www.mediamolecule.com/blog/article/emails_from_the_molecule_help)). Wires are visible dependencies, and logic nodes exist "to neaten up your circuit boards" ([TCRF](https://tcrf.net/LittleBigPlanet_2)). In Chan terms, a 线段 can be a closed chip that opens into its 笔, and a 中枢 can be a chip that opens into its overlapping sub-level moves. A wire can run from a 背驰 comparison to the 买卖点 sticker it justifies. The chart then shows why a point exists, not only where it is.

The "tiny planet" diorama look adds appeal but carries a measurable cost to accuracy. Little-planet photos are stereographic projections of a 360°×180° panorama. The projection is **conformal**, so local angles survive, but it preserves neither lengths nor areas, and stretching grows toward the rim ([Paul Bourke](https://paulbourke.net/panorama/littleplanet)). Nintendo's Koizumi valued Super Mario Galaxy's spheres for their "unity of surface" and "connectedness": players never get lost ([kottke.org](https://kottke.org/07/11/nice-interview-with-nintendo-game-designer-yoshiaki); [Iwata Asks](https://iwataasks.nintendo.com/interviews/wii/super_mario_galaxy/1/1)). Miniature perception is backed by peer-reviewed work. Held et al. (2010) showed that a **linear blur gradient aligned with the scene's distance gradient** makes full-size scenes look miniature, while misaligned gradients have weak effects ([PMC3088122](https://pmc.ncbi.nlm.nih.gov/articles/PMC3088122)). A planet view therefore suits an overview mode that shows the whole history as one closed world. Recent data should sit at the low-distortion centre, and the view should not be used for comparing price moves across radii.

## Chart integrity sets the limits for every skin

Chan structure is mostly positional data, and position on a common scale is the most accurate perceptual channel. It ranks above length, angle, area and colour in Cleveland and McGill's ordering, which Heer and Bostock replicated ([Cleveland & McGill](https://vis.pku.edu.cn/course/visclass_f25/material/Graphical_perception.pdf); [Heer & Bostock](https://homes.cs.washington.edu/~jheer/files/jheer-crowdflower.pdf)). A skin may therefore restyle how marks look: stroke texture, fill, outline, glow and badge shape. It must never move where the marks are. That rules out wobble at anchors, curved strokes, perspective tilt and radial wrapping in the analysis pane.

Embellishment itself is defensible. Bateman et al. found no significant loss of interpretation accuracy for Nigel Holmes-style embellished charts, and better recall after 2–3 weeks. The authors still declined to recommend embellishment in general ([Bateman et al. 2010](https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf)). Borkin et al. found that recognisable pictograms raise memorability and warned that memorable is not the same as good ([Harvard VCG](https://vcg.seas.harvard.edu/publications/20130101-what-makes-a-visualization-memorable)). The decisive constraint for 背驰 comes from sketchy rendering: **relative area judgement is compromised by sketchiness**, depending on shape. Sketchiness also signals that a result is provisional and invites annotation ([Wood et al. 2012](https://openaccess.city.ac.uk/id/eprint/1274/1/wood_sketchy_2012.pdf)). MACD-area divergence comparisons therefore need a numeric ratio or aligned bars, never textured felt or hatched fills that the eye must compare by area. The provisional connotation, though, gives sketchy style a semantic job. Commercial Chan scripts already draw confirmed structure solid and still-changing structure dashed ([TradingView Zizai Pro](https://in.tradingview.com/script/Tk4aMdCC/)). Every skin should map that distinction onto its own material: inked versus pencil, stitched felt versus loose thread, a solid CRT tile versus static.

Three further rules carry over from finance practice. First, the up/down colour convention must be a **user setting**, not part of the art. Mainland China and Japan use red for advances, and Hong Kong reportedly uses the Western scheme ([Benzinga](https://www.benzinga.com/general/education/21/10/23258001/did-you-know-you-dont-want-to-be-in-the-green-if-youre-trading-in-china-japan-or-taiwan)). This matters in practice: Genshin's Pyro red and Dendro green would collide with candle colours, so element-style category hues should come from the non-red, non-green part of the wheel. Second, existing tools set the layer semantics users already read. chan.py draws 笔 thin black, 线段 green at width 5 and 中枢 as orange outlined boxes, puts MACD in a separate pane, and gives each layer its own toggle, set per level for 区间套 views ([chan.py](https://github.com/Vespa314/chan.py)). Line weight should grow with level in every skin. Third, Robinhood removed first-trade confetti in 2021 ([CNBC](https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html)). In 2024 it paid **$7.5M** to Massachusetts under an order that bans celebratory imagery for accounts in that state ([MA consent order](https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf)). The SEC's related rule proposal was withdrawn in June 2025 ([Paul Hastings](https://www.paulhastings.com/thought-leadership/sec-withdraws-14-pending-rule-proposals)), so the remaining risk sits mainly with state regulators and with reputation. Genshin-style "ceremony" should therefore apply to structure confirmation in learning and replay modes, never to trade actions. 买卖点 should be labelled as analytical classifications.

The rendering architecture follows from these rules. Candles and MACD go on a fast Canvas 2D base: lightweight-charts handles about 40k bars smoothly on an M1 ([lightweight-charts #1192](https://github.com/tradingview/lightweight-charts/discussions/1192)), and czsc already exports lightweight-charts HTML with multi-period views ([czsc](https://github.com/waditu/czsc)). Chan structures go on an overlay that shares the same price-to-pixel transform. That overlay can use rough.js for hand-drawn strokes, with options for roughness, bowing and hachure fill ([rough.js](https://github.com/rough-stuff/rough)). Whether rough.js can redraw deterministically from a seed is unverified, so pin a per-object seed or cache the paths so strokes do not "boil" on pan. The overview can use three.js `MeshToonMaterial`, which takes a stepped `gradientMap`, and `OutlineEffect` ([three.js docs](https://threejs.org/docs/pages/MeshToonMaterial.html); [OutlineEffect](https://threejs.org/docs/pages/OutlineEffect.html)) for cel-shaded 3D views. Paper or felt textures belong on one background layer, not on each element.

## Six skins assign each Chan structure a specific visual job

All six skins share the same invariants:

- Anchors are exact.
- Confirmed and provisional structure look different.
- Up/down colours come from user settings.
- Each layer has a toggle per level.
- 背驰 is shown as numbers.
- Nothing celebrates.

What differs is the material each structure is made from. Every mapping below is a design inference drawn from the sources above. HSR, ZZZ and HI3 details marked † rest on observation of the games and should be checked against screenshots before they are presented as faithful to the source.

### Genshin "Teyvat" skin uses element hues and a rarity ladder

The governing ideas are one categorical hue per concept class, the cool-to-gold ladder for significance, cream panels with dark text for dense numbers, and art-directed contrast clamping.

| Chan structure | Visual element |
|---|---|
| Merged K-line (包含处理) | Raw candles drawn faintly; the merged bar is an outlined translucent "glass" body enclosing them, toggled like chan.py's `plot_kline_combine` |
| 分型 (top/bottom fractal) | Small element-glyph diamonds above tops and below bottoms in a fixed non-red/green hue (e.g. Anemo-style teal for top, Geo-style amber for bottom) |
| 笔 (stroke) | Thin ink line with a soft rim-light halo that stays at a minimum brightness on any background (the "minimum tree brightness" rule) |
| 线段 (segment) | Heavier line in a darker tone of the same hue family, with diamond-star dividers at segment endpoints |
| 中枢 (pivot zone) | Parchment-cream box exactly spanning ZG–ZD with thin gold filigree border; label card in brown text |
| 走势类型 (盘整/趋势) | Region-style banner strip along the time axis: one muted band for 盘整 (one 中枢), a stronger band for 趋势 (two or more same-direction 中枢) |
| 背驰 (divergence) | Cream stat card in the "artifact panel" layout: main stat = MACD-area ratio in large numerals, sub-stats = duration, slope, amplitude; no textured area fill |
| 买卖点 (types 1/2/3) | Star badges whose star count is the type; badge colour uses the level ladder; colour-first fade-in when a point is confirmed, in replay only |
| 区间套 (multi-level) | Rarity ladder for level: grey (lowest) → green → blue → purple → gold (highest); the nesting is read by matching hues across stacked panes |

### Star Rail "Astral Express" skin turns levels into a navigable star map

The governing ideas are "simple + expandable" (a minimal base plus modular level overlays), dark translucent navy panels with gold and white accents†, and Acheron's palette reduction as a focus state.

| Chan structure | Visual element |
|---|---|
| Merged K-line | Candles as thin "rail ties"; merged bars bracketed by a subtle orbit-arc outline (outline only, no geometry change) |
| 分型 | Small planet dots at the extreme price of each fractal |
| 笔 | Thin white rail line connecting planet dots |
| 线段 | Gold double-rail line, the "Express route" |
| 中枢 | Translucent navy "station" rectangle between ZG and ZD, with a docked label chip |
| 走势类型 | Route classification in the Interastral-map sidebar: 盘整 as one station loop, 趋势 as a chain of stations |
| 背驰 | Relic-panel card† (one main stat = area ratio, four sub-stats, pips = sub-segment count) |
| 买卖点 | Path-style monochrome glyphs on dark circular badges†, one glyph per type; blue/purple/gold tiers for confidence or level |
| 区间套 | Planet → zone → area drill-down: clicking a higher-level 线段 opens its sub-level chart; an action-order chip queue† at the edge lists pending, unconfirmed events (the next fractal, the last open stroke); "Acheron mode" desaturates everything except the active level to white/black/one accent |

### Zenless Zone Zero "Hollow" skin shows trend history as a comic

The governing ideas are graphic-design packaging around a calm plot, a relaxed visual area beside a dense information column, comic panels for narrative, and corrections for ZZZ's own legibility failures. Use near-black, not pure black. Use off-white, not pure white. Lower the saturation. Keep the heavy display face for headers only, and use tabular figures on axes.

| Chan structure | Visual element |
|---|---|
| Merged K-line | Thick black-outlined candle bodies (outline is stroke-only, centred on true edges) |
| 分型 | Sticker tags rotated a few degrees, placed at the extreme with a leader line to the exact price |
| 笔 | Bold black ink line with a thin yellow inner stroke |
| 线段 | Black-and-yellow caution-tape line, solid when confirmed and with broken tape when provisional |
| 中枢 | CRT "TV tile" block spanning ZG–ZD with faint scanlines; unconfirmed 中枢 shows static texture inside (fill only, edges crisp) |
| 走势类型 | Comic-strip replay mode: each panel = one 中枢 or connecting move, gutters at exact boundaries, captions name 盘整/趋势 |
| 背驰 | Onomatopoeia-style label ("背驰!") in a caption box, anchored to the comparison window, with the numeric ratio printed beneath |
| 买卖点 | Sticker badges numbered 1/2/3; caution stripes shade invalidation zones beyond the stop level |
| 区间套 | TV-wall grid†: each tile a mini-chart of one level for the same window, so the user sees every level of a nested interval at once; no music-synced pulsing |

### Honkai Impact 3rd "Valkyrie HUD" skin is a contrast for live monitoring

HI3's angular cyan frames, chevrons and hexagons† suit a real-time watch view and nothing else. Use thin cyan outlines for live 中枢 boxes and chevron markers for 分型. Use hexagonal badges for 买卖点 and a combo-counter-style tally of consecutive same-direction 笔. Show multi-level state as stacked HP-bar-like gauges for how far price sits inside each level's 中枢 (position within ZD–ZG). The HUD's density is the risk: limit it to two levels, and keep the gauges positional rather than area-based.

### LittleBigPlanet "Craftworld" skin makes nesting tangible

The governing ideas are a disarming craft box, a small fixed material set, three depth planes, stickers, chips and wires, and annotation as a first-class feature.

| Chan structure | Visual element |
|---|---|
| Merged K-line | Raw candles as thin cardboard slips; the merged bar as a single sponge block cut to exact OHLC |
| 分型 | Push-pin stickers stamped at the extreme |
| 笔 | Taut string between pins (string stays straight; slack would move positions) |
| 线段 | Wooden rod over the strings, bolted at endpoints; provisional segments drawn as loose dashed thread |
| 中枢 | Felt panel with stitched border exactly at ZG–ZD, placed on the back plane so candles stay in front |
| 走势类型 | Cardboard level-sign hung above each section ("盘整" / "趋势") |
| 背驰 | Microchip gadget wired to the two compared moves; opening it shows a circuit board with the MACD-area values and the comparison result as a lit or unlit wire |
| 买卖点 | Prize-bubble stickers numbered 1/2/3, wired back to the 背驰 chip or 中枢 that justifies them; no score or multiplier on trades |
| 区间套 | Three depth planes: higher-level 中枢 on the back plane, current-level bars and strokes in the play plane, annotations in front; any 线段 or 中枢 is a chip that opens into its sub-level board, and a notes tool attaches comments to chips |

### "Tiny planet" overview skin serves orientation only

Wrap the full history so that time is the angle and price is the radius, put the most recent data at the centre, and add a blur gradient aligned with the radius so the result reads as a miniature. 中枢 become rings or plateaus and 买卖点 become flags planted on the surface. This view navigates. It does not measure: the projection preserves neither length nor area, so price comparisons across radii are invalid. Clicking the planet returns to the exact 2D pane. Weber et al. show that spirals help find periodic structure ([Weber et al. 2001](https://vis.pku.edu.cn/course/datavis_f23/material/Visualizing_Time-Series_on_Spirals.pdf)), but Chan structure is not periodic, so no analytic benefit should be claimed for this view.

## Reference images and sources, grouped by game

Most entries are pages that host images, not direct image files, and none was downloaded. Check licences before reusing any of them.

**Genshin Impact**
- GDC Vault, Cai Haoyu 2021 talk (members-only video/slides): https://gdcvault.com/play/1027538/-Genshin-Impact-Crafting-an
- Famitsu GDC 2021 report with slide photos (clouds, terrain, the Xiao pipeline): https://www.famitsu.com/news/202107/23228135.html
- Zhenzhong Yi console-rendering deck: https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi (mirror: https://www2.slideshare.net/UnityTechnologiesJapan/210617-unity-dojo20211mihoyozhenzhongyi; video: https://www.youtube.com/watch?v=00QugD5u1CU)
- Interface In Game, about 190 mobile UI screens (Wish, Constellation, Attributes, Inventory, Map): https://www.interfaceingame.com/games/genshin-impact/
- Official site: https://genshin.hoyoverse.com/en/
- Gematsu gallery, 23 Oct 2026: https://www.gematsu.com/gallery/genshin-impact/october-23-2026/
- RPGFan artwork gallery: https://www.rpgfan.com/gallery/genshin-impact-artwork/
- Fan shader breakdowns with ramp, lightmap and SDF images: https://juejin.cn/post/7207631397094948920 · https://github.com/NoiRC256/URPSimpleGenshinShaders · https://github.com/Melioli/HoyoToon/wiki/Using-the-Genshin-Shader · https://bjayers.artstation.com/blog/category/5 · https://techartnomad.tistory.com/124
- Colour template (unverified): https://en.moegirl.org.cn/Template:Genshincolor

**Honkai: Star Rail**
- Official site: https://hsr.hoyoverse.com/
- Gematsu official screenshots (combat action-order bar, menus): https://www.gematsu.com/gallery/honkai-star-rail
- HSR UI transplanted into HI3 (comparison of the two UI languages): https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/
- Icon glossary with screenshots: https://techwiser.com/what-do-all-icons-and-symbols-mean-in-honkai-star-rail/
- Fan recreation of panel, button and title-bar shapes: https://acrock.itch.io/star-rail-ui-elements-pack2-ac/devlog/530898/honkai-star-rail-style-theme-ui-elements-pack-button-title-text-box-panel-vtuber-creator

**Zenless Zone Zero**
- Official site: https://zenless.hoyoverse.com/
- Ridu Creator Notes Vol. 1 (character-screen layout, relaxed left and dense right): https://www.hoyolab.com/article/27972591
- Gematsu galleries: https://www.gematsu.com/gallery/zenless-zone-zero/november-4-2023 (beta, likely TV mode) · https://www.gematsu.com/gallery/zenless-zone-zero/august-3-2024/ · https://www.gematsu.com/gallery/zenless-zone-zero/february-28-2025 · https://www.gematsu.com/gallery/zenless-zone-zero/may-22-2025 · https://www.gematsu.com/gallery/zenless-zone-zero/december-11-2025 · https://www.gematsu.com/gallery/zenless-zone-zero/january-30-2026
- TV-mode Hollow imagery: https://www.pockettactics.com/zenless-zone-zero/tv-mode
- Annotated UI colour and font critique: https://www.gcores.com/articles/185722
- Icon glossary: https://techwiser.com/all-zenless-zone-zero-icons-and-symbols-meaning-complete-guide/

**Honkai Impact 3rd**
- Same Siliconera comparison as above: https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/
- No dedicated HI3 image source was collected.

**Cross-title**
- Game UI Database (blocked during research; search it by title): https://www.gameuidatabase.com/

**LittleBigPlanet and Sackboy**
- Alex Evans, SIGGRAPH 2009 slides and video: https://advances.realtimerendering.com/s2009/final_alex_siggraph.ppt · https://advances.realtimerendering.com/s2009/spritelight1.mp4
- "Voxels in LBP2" deck (direct link returned 404; try the course index https://advances.realtimerendering.com/s2011): https://www.advances.realtimerendering.com/s2011/Evans,%20Kirczenow%20-%20Voxels%20in%20LBP2%20(Siggraph%202011%20Advances%20in%20Real-Time%20Rendering%20Course).pdf
- Evans 2006 lighting notes: https://advances.realtimerendering.com/s2006/Evans-Fast_Approximations_for_Lighting_of_Dynamic_Scenes-print.pdf
- PlayStation Blog retrospective with prototype images: https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/
- Wikipedia files: https://en.wikipedia.org/wiki/File:LittleBigPlanetOfficialUKBoxArt.png · https://en.wikipedia.org/wiki/File:Littlebigplanetscreen814_screen.jpg
- Fan wiki cover: https://littlebigplanet.fandom.com/wiki/File:LittleBigPlanet_UK_cover.png
- Giant Bomb gallery: https://giantbomb.com/wiki/Games/LittleBigPlanet/Images
- Prerelease and unused content (logic-tool icons): https://tcrf.net/Prerelease:LittleBigPlanet · https://tcrf.net/LittleBigPlanet_2
- Art book feature: https://kotaku.com/the-art-of-littlebigplanet-never-compromise-5186059
- Sackboy: A Big Adventure media: https://opencritic.com/game/10519/-/media

**Tiny planet and diorama**
- Tearaway: https://blog.playstation.com/2013/02/06/piecing-together-the-weird-world-of-tearaway/ · https://blog.playstation.com/?p=190010
- Little-planet method: https://paulbourke.net/panorama/littleplanet
- NPR little-planets gallery: https://www.npr.org/sections/pictureshow/2009/03/little_planets.html
- Iwata Asks, Super Mario Galaxy: https://iwataasks.nintendo.com/interviews/wii/super_mario_galaxy/1/1
- Townscaper: https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making
- Held et al. tilt-shift figures: https://pmc.ncbi.nlm.nih.gov/articles/PMC3088122

**Chan chart baselines (for comparison)**
- chan.py README images: https://github.com/Vespa314/chan.py (`Image/chan.py_image_5.png`, `Image/chan.py_image_6.gif`)
- czsc demo: https://github.com/waditu/czsc/raw/master/docs/images/czsc-demo.gif

## Conclusion

The research reframes what "skinning" means here. Neither studio's lesson is surface decoration. Both studios spend style on two things: deciding what the eye notices first, and making a complicated system feel safe to enter. Genshin clamps contrast so key forms never disappear. LittleBigPlanet cuts tools and depth until a novice dares to build. Applied to Chan theory, style earns its place by encoding semantics the plain charts already carry but hide: confirmed versus provisional, level, causal links from 背驰 to 买卖点, and containment across 区间套. The skins worth building assign those meanings to materials (ink versus pencil, felt versus string, chip versus board, rarity hue versus level) and leave every price coordinate untouched.

Three items remain open. A sourced colour table is needed: sample Interface In Game or Game UI Database screenshots for element and rarity hex values, and recheck the † conventions. The skins need validation: run a small accuracy test of ZG/ZD and endpoint reading under each skin against the plain chan.py baseline, because no study has measured candlestick reading under stylised rendering. The regulatory scan is incomplete: China's CSRC and Hong Kong's SFC rules on gamified trading interfaces were not checked. Settle these before any skin becomes a default view rather than an opt-in learning mode.
