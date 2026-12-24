# HoYoverse visual/UI language: Honkai: Star Rail, Zenless Zone Zero (+ Honkai Impact 3rd, Tears of Themis contrast)

Scope: research notes for designing Chan-theory stock-chart skins. Compiled 2026-12-23, using 17 web search and fetch calls.
Label convention: **[OFFICIAL]** means a developer said it or HoYoverse published it. **[PRESS]** means a journalist's paraphrase or a review. **[FAN]** means community or third-party analysis. **[UNSOURCED-OBS]** means a description of in-game UI from general familiarity with the games. These items have no citation in this note, so check them against screenshots before relying on them.

Overall limitation: I found **no public GDC, Unite or SIGGRAPH talk devoted to HSR or ZZZ UI**. The developer material is mostly producer and lead-designer interviews plus HoYoverse's own "Creator Notes". gameuidatabase.com returned HTTP 403 to automated fetches, so I could not confirm its screen counts.

## Q1. What have developers said publicly about art and UI goals?

### Takeaway
Public developer statements cover high-level goals, not UI specifications. Star Rail's stated goals are "light and easy to start" with "rich content", plus the GDC 2025 principles "Simple" and "Expandable". ZZZ's are an urban, graphic-design-led identity rooted in the producer's packaging and graphic-design background, "high-quality visual packaging with minimal animated transitions", and comics as a storytelling device. The UI-specific technical talks I found are Honkai Impact 3rd toon-rendering talks, which predate both games, and an HI3→HSR UI-reuse presentation.

### Cited Findings
**Honkai: Star Rail**
- [OFFICIAL] GDC 2025: Chengnan An (HoYoverse, HSR Lead Game Designer) gave the talk "'Honkai: Star Rail': Reimagining RPGs for Mass Audiences and Broad Appeal" on the Design track. The Vault listing does not mention UI. — [GDC Vault GDC25](https://gdcvault.com/browse/gdc-25?keyword=AI); [GamersHeroes GDC 2025 interview](https://www.gamersheroes.com/features/honkai-star-rail-gdc-2025-interview-chengnan-an-discusses-creation-community-and-more/)
- [PRESS, reported] An's GDC 2025 talk reportedly set out "three design principles" for HSR. Two of them are "Simple" and "Expandable". I did not confirm the third. — [search summary of GDC 2025 coverage](https://www.gamersheroes.com/features/honkai-star-rail-gdc-2025-interview-chengnan-an-discusses-creation-community-and-more/) *(uncertain: comes from a search snippet; I did not fetch the full article)*
- [OFFICIAL, interview 2025-04-28] An: the aim is "a game that is light and easy to start while providing rich content". He also said "we want the mechanics to work for the storyline and background stories of our characters". — [Anime News Network](https://animenewsnetwork.com/interview/2025-04-28/honkai-star-rail-lead-game-designer-chengnan-an-on-creating-an-immersive-world/.223853)
- [OFFICIAL] An: the team started combat design from "dozens of different design plans" and ran two closed betas. He called the process "more like a co-creation process". — [ANN](https://animenewsnetwork.com/interview/2025-04-28/honkai-star-rail-lead-game-designer-chengnan-an-on-creating-an-immersive-world/.223853)
- [OFFICIAL] An: Acheron has a dedicated faded screen filter in which "only three colors [are] left: white, black, and red". HSR therefore uses palette reduction as a narrative and state signal. — [ANN](https://animenewsnetwork.com/interview/2025-04-28/honkai-star-rail-lead-game-designer-chengnan-an-on-creating-an-immersive-world/.223853)
- [OFFICIAL presentation, PRESS report] HoYoverse presented how it brought Star Rail's gameplay and **HSR UI** into Honkai Impact 3rd for the Sparkle battlesuit's finisher. The UI language is treated as a recognisable brand asset that can move between games. — [Siliconera](https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/)
- [PRESS] TechRadar argues that HSR "rejuvenated turn-based RPGs with the feel of action games". — [TechRadar](https://www.techradar.com/gaming/how-honkai-star-rail-rejuvenated-turn-based-rpgs-with-the-feel-of-action-games)
- Other HSR interviews to mine, not fetched: [Push Square](https://pushsquare.com/features/interview-inside-honkai-star-rail-ps5s-biggest-and-most-ambitious-live-service-rpg); [GamesRadar on dungeon design](https://www.gamesradar.com/uk/genshin-impact-devs-on-swapping-open-worlds-and-real-time-combat-for-deftly-assembled-dungeons-in-honkai-star-rail/); a 2026-05 three-year anniversary team interview in Chinese ([QQ News](https://news.qq.com/rain/a/20260506A08MH700)); a Bilibili fan breakdown of core systems, 《崩坏：星穹铁道》核心玩法与核心系统拆解 by 迎寒 ([Bilibili](https://www.bilibili.com/opus/939436367055683603/)), labelled [FAN].

**Zenless Zone Zero**
- [OFFICIAL] *Ridu Creator Notes Vol. 1*, producer Zhenyu Li (李振宇), HoYoLAB, c. 2024-04-30 (date inferred from image uploads):
  - The urban theme "actually came from personal experience". Li specialises in packaging and graphic design.
  - An urban setting has no natural landscape, so the team relied on architectural and brand graphic design. "Numerous signs and advertisements" made good graphic design a priority.
  - The early team had about 10 people. They used "high-quality visual packaging with minimal animated transitions" in the character-development screen.
  - The character display on the left is kept relaxed to balance the dense information on the right.
  - Source: [HoYoLAB article 27972591](https://www.hoyolab.com/article/27972591)
- [OFFICIAL, PRESS paraphrase] Li: the team adopted dynamic comics as one of the key means of storytelling. — [search summary; Icy Veins coverage of a HoYoverse BTS video](https://www.icy-veins.com/zenless-zone-zero/news/how-zenless-zone-zero-build-its-storytelling-and-cutscenes/)
- [OFFICIAL] Denfaminicogamer interview (2025-08) with Li:
  - ZZZ uses an "urban art style" (都市型のアートスタイル).
  - Faction designs start from silhouettes that read as a group (via art team member "Atwo"). Details come afterwards.
  - Characters are now designed backward from animation: motion and weapon presentation first.
  - Li's background in video post-production helps him unify the tone.
  - The interviewer notes the game won the **CEDEC AWARDS 2025 Visual Arts excellence award**.
  - Source: [Denfaminicogamer](https://news.denfaminicogamer.jp/interview/250819z/1)
- [OFFICIAL] Famitsu (2024-06), Li: he admires Vanillaware's art and the detailed construction of its stories (*Oboro Muramasa*, *Odin Sphere*). The headline credits *Oboro Muramasa* as an influence on story and art, and *Street Fighter* on the action learning curve. — [Famitsu](https://www.famitsu.com/article/202406/8314)
- [OFFICIAL] On TV mode, the Hollow grid of CRT-screen tiles:
  - The team "sought to combine the concept of the Proxy with a distinctive stage design".
  - Players' complaints concern "the proportion and presentation of TV mode … rather than the concept". The team kept it and gave players a choice.
  - Sources: [GamesRadar 1.4 interview](https://gamesradar.com/games/action-rpg/for-update-1-4-zenless-zone-zero-devs-weigh-in-on-the-future-of-tv-mode-the-games-young-team-its-growing-roster-of-sexy-characters-and-roguelike-fun); [Pocket Tactics](https://www.pockettactics.com/zenless-zone-zero/tv-mode)
- [PRESS] TV mode timeline:
  - Beta 3 aimed to smooth the pace and flow of Hollow exploration. — [Pocket Tactics interview](https://pockettactics.com/zenless-zone-zero/interview-2)
  - TV mode was cut from parts of the narrative in 1.1 and dropped from main-story updates from 1.2. It remains in side content such as Hollow Zero, which gained a "Blitz" alternative. — [Siliconera](https://www.siliconera.com/zenless-zone-zero-to-lose-tv-mode-in-main-story/); [RPG Site](https://www.rpgsite.net/news/16337-zenless-zone-zero-developers-promise-further-improvements-reworking-tv-mode-early-game-experience); [GamesRadar](https://www.gamesradar.com/au/games/action-rpg/zenless-zone-zero-is-toning-down-its-divisive-tv-mode-after-a-lot-of-negative-feedback-which-means-i-can-finally-try-this-painfully-gorgeous-action-rpg/)
- [OFFICIAL, PRESS] Version 2.0 enhanced UI and added new **3D navigation maps**. — [Siliconera 2.0 interview](https://www.siliconera.com/interview-preparing-zenless-zone-zero-2-0-and-its-characters/)

**Honkai Impact 3rd (technical-art lineage)**
- [PRESS, secondary] At **Unite Beijing 2018**, miHoYo technical director and art director **贺甲 (He Jia)**, formerly at NVIDIA, presented HI3's high-quality mobile toon-rendering pipeline. The same article says miHoYo holds patents for "cartoon-style light/shadow rendering" and "outline rendering". These are secondary claims; I did not find the official agenda or video. — [Tencent Cloud](https://cloud.tencent.com/developer/news/659874)
- [PRESS] The in-house miHoYo Anime team produces HI3's short films. — [GCORES](https://www.gcores.com/articles/163503)

### Inferences
- The developers frame UI as "packaging": brand graphic design wrapped around characters and content. For a chart skin, this argues for treating chrome, labels and badges as a strong graphic identity layer while leaving the data plot calm. Li's "relaxed left, dense right" balance is a direct layout precedent: a big visual element on one side and a dense stat column on the other.
- HSR's "simple + expandable" principle maps to a skin system: a minimal base plus modular overlays for Chan levels.

### Gaps
- I found no named HSR or ZZZ UI lead and no dedicated UI talk at GDC, Unite, SIGGRAPH or CEDEC. HoYoverse CEDEC sessions may exist, since ZZZ won a CEDEC 2025 award, but I did not confirm a session title.
- I did not fetch the full GDC 2025 An talk to learn the third principle or check for UI content.
- I found no Zhihu technical-art breakdown of HSR or ZZZ UI; searches returned GCORES instead. Bilibili 技术美术 breakdowns are likely to exist but were not located.

## Q2. Concrete conventions: palettes, fonts, frames, icons, numbers, node maps, animation

### Takeaway
The only *sourced* concrete specs are ZZZ's typography and colour: a heavy display font, probably 印品鸿蒙体 (uncertain); pure #000 / #FFF contrast; saturation-100 accents; thick black outlines on UI elements. Detailed HSR conventions (Path icons, rarity colours, action bar) rest on unsourced observation and should be checked against screenshots.

### Cited Findings
- [FAN] ZZZ font analysis on GCORES, "为什么说绝区零的UI设计极其不专业 · 字体显示篇", by KaKira, 2024-07-26 — [GCORES 185722](https://www.gcores.com/articles/185722):
  - The font is most likely **印品鸿蒙体**, with the author's caveat "not certain". Only a bold weight is public.
  - An extra-bold display face meant for titles and posters is used even for body text.
  - Backgrounds are pure **#000000** and text pure **#FFFFFF**. The author warns of halation and OLED smear.
  - A sampled accent has HSB saturation **100**.
  - The author recommends softer greys and lower saturation.
- [FAN] The same author reports that the Latin letters and numerals bundled with 印品鸿蒙体 are low quality. ZZZ's overall look is close to an app "dark mode". — [GCORES search summary](https://www.gcores.com/articles/185722)
- [FAN] ZZZ UI elements are mostly outlined with a **thick black line**, which is consistent with the game style. — [GCORES series](https://www.gcores.com/users/767253/content)
- [FAN] Other UI criticisms of ZZZ:
  - Meaningless flashing light effects.
  - **Buttons that pulse to the music**.
  - Ambiguous icons.
  - A confusing agent-detail flow and a heavy, "bloated" lobby UI.
  - Sources: [GCORES 186000](https://www.gcores.com/articles/186000); [GCORES 185949](https://www.gcores.com/articles/185949); [GCORES 184788](https://www.gcores.com/articles/184788)
- [PRESS] Reviewers' descriptions of ZZZ style:
  - "Hi-Fi Rush / Jet Set Radio Future … neon-accented sci-fi urbanism", tied to VHS tapes, vinyl and golden-age hip-hop. — [PCGamesN review](https://www.pcgamesn.com/zenless-zone-zero/review)
  - Comic panels do more than static models to sell the world. — [PCGamesN review](https://www.pcgamesn.com/zenless-zone-zero/review)
  - Graffiti, posters and neon in vivid complementary colours create "controlled visual chaos". This comes from a press-release-style piece of low reliability. — [observer-reporter/worldnewswire 2026-03-27](https://stocks.observer-reporter.com/observerreporter/article/worldnewswire-2026-3-27-in-depth-analysis-of-zenless-zone-zeros-design-aesthetics)
- [PRESS] ZZZ UI tweaks made key combat stats easier to read. — [search summary of reviews](https://www.pcgamer.com/games/rpg/zenless-zone-zero-review)
- [FAN guides] The ZZZ main menu groups Options, DMs, Training and the **Inter-Knot** forum as icons, with currency at the top right. A HoYoverse "Menu Screen Guide" exists. — [Sportskeeda](https://www.sportskeeda.com/esports/zenless-zone-zero-user-interface-guide-mission-screen-dailies-vendors); [TechWiser icons guide](https://techwiser.com/all-zenless-zone-zero-icons-and-symbols-meaning-complete-guide/)
- [FAN guides] HSR icon glossary. The Path name sits under the character name at the top right, and a small icon opens the Path explainer. — [TechWiser HSR icons](https://techwiser.com/what-do-all-icons-and-symbols-mean-in-honkai-star-rail/); [Paths guides, e.g. Prydwen](https://prydwen.gg/star-rail/guides/paths)
- [FAN] Path roles: Destruction is a bruiser, Hunt is single-target DPS, Erudition is AoE. Sources disagree on the playable Path count (7 vs 8) because they date from different versions; Remembrance was added in v3.0 *(version number from memory; verify)*. — [Icy Veins](https://www.icy-veins.com/honkai-star-rail/character-paths); [theriagames](https://theriagames.com/honkai-star-rail/guides/paths)

### Inferences — [UNSOURCED-OBS] HSR conventions to verify against screenshots
- **Turn-order (action-order) bar:** a vertical column of character and enemy portrait chips on the left edge in combat. The next actor is enlarged at the top. Inserted turns and ultimates push chips in, and action-advance or delay effects slide chips with an animation.
- **Path icons:** monochrome line glyphs, one per Path (Destruction, Hunt, Erudition, Harmony, Nihility, Preservation, Abundance, Remembrance), shown on a dark circular badge. **Element (Combat Type)** colours are separate from Path, e.g. Fire red-orange, Ice cyan, Lightning purple, Wind green, Quantum indigo, Imaginary yellow, Physical grey/white.
- **Rarity colours:** 3★ blue, 4★ purple, 5★ gold. These colours also drive the **Warp** (gacha) meteor animation.
- **Light Cones:** portrait card with a slanted or angled cut frame and illustrated art. Stars and superimposition level appear as small numerals.
- **Relics:** panel with one main-stat row that is large and highlighted, plus up to four sub-stat rows with small "roll" pips or level markers. Set bonuses are listed below.
- **Typography:** clean geometric sans with condensed uppercase Latin headers and thin rule lines. Dark translucent navy panels with gold or white accents ("space luxury").
- **Star map / Interastral Map:** planets drawn as spheres on a dark starfield, linked by thin orbit or rail lines. Selecting one drills into a planet → zone → area hierarchy, three levels deep.
- **Simulated Universe:** later versions show the route as a **node map with branching choices**. Room-type icons (combat, elite, event, respite, shop, boss) are drawn on dotted connectors. Each run is tied to an **Aeon/Path** whose Blessings take Path colours.
- **The Astral Express:** the train is the hub. Its car interior serves as the home scene, and travel animates as a rail line across the starfield.
- **ZZZ TV-grid Hollow:** a grid of CRT TV screens, one tile each, with scanline and VHS noise. The Bangboo moves one tile at a time, and tile icons mark events, enemies, resources and exits. Revealed vs hidden tiles show static. The overall chrome is **black and yellow**, with caution-stripe and sticker motifs.
- **ZZZ animation:** UI transitions are snappy, with hard cuts and glitch wipes.
- **Honkai Impact 3rd:** mecha HUD with angular cyan/white frames on dark backgrounds, hexagonal and chevron motifs, and a combat-HUD focus (SP and HP bars, combo counter).
- **Tears of Themis / 未定事件簿 (contrast):** soft otome UI with pastel or ivory palettes, serif or script accents, ornamental card frames and a "case file / evidence board" deduction UI. It is the opposite pole to ZZZ's aggression.

### Gaps
- I found no official style guide, font licence statement or hex palette for either HSR or ZZZ.
- I could not source HSR font names. Fans often cite custom HoYoverse fonts, e.g. "HYWenHei" for Genshin and HSR, but I did not verify this here.
- Tears of Themis and HI3 UI: I found no design sources within budget. The descriptions above are unsourced.

## Q3. What do UI/UX analyses credit as key traits?

### Takeaway
Formal case studies are sparse. Available analyses are an academic heuristic evaluation of HSR, a fan Notion UX critique of HSR, and a GCORES series critical of ZZZ UI legibility. Reviewers credit ZZZ's style (comics, urban neon) and HSR's polish and accessibility; GCORES criticises ZZZ's readability.

### Cited Findings
- [FAN, academic] Universitas Bunda Mulia paper evaluating HSR interface design against usability heuristics. — [ojs.unimal.ac.id PDF](https://ojs.unimal.ac.id/index.php/game/article/download/19957/pdf)
- [FAN] "Independent Honkai Star Rail Mobile UX Analysis" (Notion): covers pop-ups, tutorials, reward paths, monetisation layers and cognitive load. — [Notion](https://app.notion.com/p/Independent-Honkai-Star-Rail-Mobile-UX-Analysis-21bba50a6ad4807aa6a5e286d42bd510)
- [FAN] Creators sell HSR-style UI asset packs (buttons, title bars, text boxes, panels) for streamers. This suggests the panel and frame language is distinctive enough to imitate. — [acrock itch.io](https://acrock.itch.io/star-rail-ui-elements-pack2-ac/devlog/530898/honkai-star-rail-style-theme-ui-elements-pack-button-title-text-box-panel-vtuber-creator)
- [FAN] GCORES ZZZ series (see Q2): the art is praised but the UI is called unprofessional. Criticisms are font weight, pure black/white contrast, over-saturation, flashing effects and bloat. — [GCORES user 767253 content](https://www.gcores.com/users/767253/content)
- [PRESS] ZZZ reviews: "a concrete jungle that oozes style". — [PCGamesN](https://www.pcgamesn.com/zenless-zone-zero/review); [RPG Site](https://www.rpgsite.net/feature/16080-zenless-zone-zero-stylish-high-engagement-romp-that-feels-bad-to-play-lazily)

### Inferences
- The ZZZ critique is a useful warning for chart skins. Use the bold black/yellow, outline-heavy display style for headers and badges, but keep numeric axes and tooltips in a lighter-weight, tabular-figure font with off-white on near-black.

### Gaps
- I found no HSR or ZZZ entries on interfaceingame.com, and gameuidatabase.com was blocked (403). I found no Medium, Behance or ArtStation case study by an official HoYoverse UI designer. The only ArtStation hit was a student project ([Anima Starseeker](https://mihicjosip.artstation.com/projects/wrn5AY)).

## Q4. Which elements map to hierarchical, segmented time-series (Chan) structure?

### Takeaway
Four HoYoverse metaphors fit Chan's nested structure well: the HSR star map's planet → zone → area drill-down, the Simulated Universe's branching node route, the ZZZ TV-grid Hollow's tiles, and ZZZ's comic-panel layout. The HSR action-order bar suits a "next expected event" queue. These mappings are design inferences, not developer claims.

### Cited Findings
- [OFFICIAL] ZZZ uses dynamic comic panels as a key storytelling device. — [Icy Veins](https://www.icy-veins.com/zenless-zone-zero/news/how-zenless-zone-zero-build-its-storytelling-and-cutscenes/)
- [OFFICIAL] TV mode: a Proxy-themed stage design made of screens. Its weakness was pacing and proportion, not the concept. — [GamesRadar](https://gamesradar.com/games/action-rpg/for-update-1-4-zenless-zone-zero-devs-weigh-in-on-the-future-of-tv-mode-the-games-young-team-its-growing-roster-of-sexy-characters-and-roguelike-fun)
- [OFFICIAL] A dense info column paired with a relaxed visual area. — [HoYoLAB Creator Notes](https://www.hoyolab.com/article/27972591)
- [OFFICIAL] A reduced three-colour palette (white/black/red) as a state filter. — [ANN](https://animenewsnetwork.com/interview/2025-04-28/honkai-star-rail-lead-game-designer-chengnan-an-on-creating-an-immersive-world/.223853)

### Inferences (design mapping, my own)

| Game element | Chan structure | Skin idea |
|---|---|---|
| HSR Interastral map: planet → zone → area | Level hierarchy (e.g. 30m → 5m → 1m 级别) | Zoomable "star map". Each higher-level 线段 (segment) is a planet, and clicking drills into its sub-segments. Orbit lines are 走势 (trend) links. |
| HSR Simulated Universe node route | Sequence of 笔 (strokes) / 线段 (segments) with branching 分类 (classification) alternatives | Draw confirmed segments as solid nodes and pending or alternative continuations as dotted branches. Node icon = segment type (up, down, 中枢 [pivot zone], 背驰 [divergence] candidate). |
| HSR Path icons and colours | Categorical signal types (buy/sell points 1/2/3, 中枢 types) | A monochrome glyph family on circular badges, with a colour for each category. |
| HSR rarity colours (blue/purple/gold) | Signal confidence or level significance | Three-tier ramp for strength. |
| HSR action-order bar | Queue of pending or expected events (unconfirmed 分型 [fractal], next bar close) | A vertical chip queue at the chart edge. Chips slide as state changes, like action advance and delay. |
| HSR relic panel (main stat + 4 sub-stats + pips) | Per-segment or per-中枢 detail card | Main stat = segment amplitude. Sub-stats = duration, slope, MACD area, overlap range. Pips = sub-segment count. |
| ZZZ TV-grid tiles | Fixed time buckets (sessions, days) as discrete cells; 中枢 as merged tile blocks | A heatmap-like "TV wall". Each CRT tile shows a mini-chart of a bucket, with static on unconfirmed tiles. |
| ZZZ comic-panel layout | Narrative replay of a 走势 (trend) episode | Each panel = one segment or stage, with gutters as boundaries and big onomatopoeia labels for 背驰 / 破坏 (divergence / breakdown). |
| ZZZ black-yellow caution and sticker badges | Alerts and state changes | Sticker-style tags, rotated a few degrees, for new buy/sell points. Caution stripes for invalidation zones. |
| Acheron three-colour filter | Focus or "only this level" mode | Desaturate everything except the active level, using red as the single accent. |
| HI3 mecha HUD | Real-time monitor or dashboard | Angular cyan frames for live-tick or alert overlays. |
| Tears of Themis evidence board | Annotated case review | An "evidence board" mode linking segments with string lines for teaching and annotation. |

### Gaps
- No developer has discussed using these UIs for data visualisation. All mappings above are speculative.

## Q5. Image references (URLs only, not downloaded)

### Takeaway
The safest stable references are the official sites and Gematsu's official-screenshot galleries. I could not verify specific gameuidatabase.com screen URLs because the site returned 403.

### Cited Findings
1. https://hsr.hoyoverse.com/ — HSR official site: key art and world/character pages, showing the space-luxury palette. *(I did not fetch this site; it is known to be HSR's official domain)*
2. https://zenless.hoyoverse.com/ — ZZZ official site: black-yellow and graffiti-styled web UI. *(I did not fetch this site; it is known to be ZZZ's official domain)*
3. https://www.gematsu.com/gallery/honkai-star-rail — Gematsu gallery of official HSR screenshots, including combat with the action-order bar and menus.
4. https://www.gematsu.com/gallery/zenless-zone-zero/november-4-2023 — official ZZZ screenshots from the beta era, likely including TV-mode Hollow grids *(contents not verified)*.
5. https://www.gematsu.com/gallery/zenless-zone-zero/august-3-2024/ — ZZZ screenshots from around version 1.1.
6. https://www.gematsu.com/gallery/zenless-zone-zero/february-28-2025 — ZZZ screenshots from around version 1.6.
7. https://www.gematsu.com/gallery/zenless-zone-zero/may-22-2025 — ZZZ screenshots from around version 2.0.
8. https://www.gematsu.com/gallery/zenless-zone-zero/december-11-2025 — ZZZ screenshots from late 2025 (TGA period).
9. https://www.gematsu.com/gallery/zenless-zone-zero/january-30-2026 — ZZZ screenshots from 2026.
10. https://www.hoyolab.com/article/27972591 — Ridu Creator Notes Vol. 1, with official images of the character-development UI layout (relaxed left, dense right).
11. https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/ — HSR combat UI transplanted into HI3, a side-by-side comparison of the two UI languages.
12. https://www.gcores.com/articles/185722 — annotated ZZZ UI screenshots with colour sampling and font comparisons (fan).
13. https://acrock.itch.io/star-rail-ui-elements-pack2-ac/devlog/530898/honkai-star-rail-style-theme-ui-elements-pack-button-title-text-box-panel-vtuber-creator — fan recreation of HSR panel, button and title-bar shapes.
14. https://www.pockettactics.com/zenless-zone-zero/tv-mode — article on the TV mode overhaul, with TV-grid Hollow imagery.
15. https://techwiser.com/what-do-all-icons-and-symbols-mean-in-honkai-star-rail/ — HSR icon glossary with screenshots (fan).
16. https://techwiser.com/all-zenless-zone-zero-icons-and-symbols-meaning-complete-guide/ — ZZZ icon glossary with screenshots (fan).
17. https://www.gameuidatabase.com/ — Game UI Database. Search it for "Honkai: Star Rail" and "Zenless Zone Zero". *(I could not confirm entries because the site blocked fetching)*

### Inferences
- For TV-grid and Simulated Universe node-map images specifically, the official HoYoLAB patch-preview posts and the fan wikis (honkai-star-rail.fandom.com, zenless-zone-zero.fandom.com) are the likely best sources. I did not verify them.

### Gaps
- I collected no direct image file URLs (e.g. press-kit CDN links). The HoYoverse press kits were not located.
