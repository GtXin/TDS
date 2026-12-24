# Genshin Impact (原神) visual and UI design language, and miHoYo art philosophy

Research date: 2026-12-23. About 30 search and fetch calls. Several key pages could not be fetched: the Fandom wiki returned HTTP 402; Game8, gameuidatabase.com, Siliconera and font.download returned HTTP 403. The Moegirl colour template returned an empty body. So many of the concrete UI values below come from search snippets or are marked unverified. Evidence levels: **[OFFICIAL]** means a miHoYo or HoYoverse speaker or document, including press reports of official talks. **[FAN]** means community reverse-engineering or analysis. **[UNVERIFIED]** means common knowledge that this session did not confirm against a source.

## Q1. What has miHoYo said in public about its rendering and art goals?

### Takeaway
There are two confirmed primary talks. Cai Haoyu's GDC 2021 talk "'Genshin Impact': Crafting an Anime Style Open World" covers art philosophy, art pillars, the character pipeline and NPR tricks. Zhenzhong Yi (弋振中) gave the Unite Seoul 2020 talk "From Mobile to Console: Genshin Impact's rendering technology on Console", which was later rerun at Unity Dojo 2021 in Japan; it covers the engine-level pipeline. A talk titled "Crafting an Anime-Style Character Renderer" was **not found**. The prompt's title seems to merge these two talks. Most detailed toon-shader knowledge (ramps, lightmap channels, SDF face shadows) is **fan reverse-engineering**, not official.

### Cited Findings
**GDC 2021, Cai Haoyu (蔡浩宇), "'Genshin Impact': Crafting an Anime Style Open World" [OFFICIAL]**
- GDC Vault session 1027538, Advanced Graphics Summit track, tagged Visual Arts. Speaker: Haoyu "Hugh" Cai, Producer of Genshin Impact and CEO of miHoYo. The description opens: "Differentiating from the photorealistic game world, Genshin Impact presents a non-realistic anime-style open world." It promises "the fundamental logic of choosing the anime art style and art core pillars", character and setting design, the pipeline for an anime-style open world, and key features that support game design. — [GDC Vault](https://gdcvault.com/play/1027538/-Genshin-Impact-Crafting-an); see also [GDC news](https://gdconf.com/news/learn-about-making-genshin-impacts-open-world-gdc-2021) and [Game Developer preview](https://gamedeveloper.com/design/learn-about-the-making-of-i-genshin-impact-s-i-open-world-at-gdc-2021)
- Delivered online on 22 July 2021 (US time). Famitsu's Japanese report is dated 23 July 2021. — [Famitsu](https://www.famitsu.com/news/202107/23228135.html)
- Cai frames the art style as a tool for cultural collaboration: anime-style rendering lets diverse cultural elements combine into a shared sense of beauty. Liyue draws on Chinese culture but is designed so players unfamiliar with it can discover something new. — [Famitsu](https://www.famitsu.com/news/202107/23228135.html)
- The team went stylised rather than realistic partly because fully reproducing realistic weather, lighting and environments was judged too difficult. — [Famitsu](https://www.famitsu.com/news/202107/23228135.html)
- Character creation is collaborative. Ideas can come from the design, NPR or IP teams, and there is no single art or creative director. Pipeline: check the world setting and home region, group discussion, concept art, then a 3D model with tessellation, topology and texture standards, integration with movement and gameplay, and testing in-world. Xiao was the case study. — [Famitsu](https://www.famitsu.com/news/202107/23228135.html); "a collective effort between a handful of team members" per [Siliconera coverage](https://www.siliconera.com/genshin-impact-gdc-2021-character-designs/), seen as a search snippet because the page returned 403
- Rendering statements from the talk:
  - Standard shading could not give the desired face shadows, so the team built custom shadow masks that respond to light direction, plus dynamic lightmaps.
  - Characters and scenes use separate rendering passes.
  - There is no fixed light: a 24-hour cycle drives lighting, street lamps act as direct and indirect light at night, and tree shadows fall across moving characters. — [Famitsu](https://www.famitsu.com/news/202107/23228135.html)
- Environment statements from the talk:
  - Terrain blends up to 8 layers, with a custom colour-tone function for variety.
  - Grass carries one base colour that artists tint, which lightens the mobile load.
  - Cliffs blend 3 textures by viewing distance.
  - Trees get specular tweaks and a minimum light intensity so they never read too dark.
  - Clouds are silhouettes with keyframed growth, converted to gradient maps, with rim-highlight maps for consistency across the day; their colour shifts with time and weather. — [Famitsu](https://www.famitsu.com/news/202107/23228135.html)
- The specific names of the "art core pillars" were not found. The Vault recording is members-only. — [GDC Vault](https://gdcvault.com/play/1027538/-Genshin-Impact-Crafting-an)

**GDC 2021, Shuo Xu, "'Genshin Impact': Building a Scalable AI System" [OFFICIAL]**
- An AI and navmesh talk; it has no art content. It notes mobile optimisation: distant NPC meshes are hidden and their AI paused. — [Famitsu](https://www.famitsu.com/news/202107/22228078.html); [GDC Vault 1027539](https://www.gdcvault.com/play/1027539)

**Unite Seoul 2020, Zhenzhong Yi, "From Mobile to Console: Genshin Impact's rendering technology on Console" [OFFICIAL]**
- Yi is a miHoYo technical director and Genshin's console development lead. He previously worked at Microsoft Xbox, Avalanche Studios and Ubisoft Shanghai, and joined miHoYo in early 2019. The slides state that Genshin has two different custom render pipelines and that a Sony NDA ruled out hardware-level details. The Japanese rerun is titled 「原神」におけるコンソールプラットフォーム開発 (Unity Dojo 2021, 17 June 2021). — [Docswell slides (Unity Japan)](https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi); [SlideShare mirror](https://www2.slideshare.net/UnityTechnologiesJapan/210617-unity-dojo20211mihoyozhenzhongyi); [Tencent Cloud news (CN)](https://cloud.tencent.com/developer/news/659874)
- Techniques, per a blog summary of the video:
  - Shadows: cascaded shadow maps with 8 cascades and shadow caching; Poisson soft shadows computed only in penumbra areas via a mask.
  - Lighting and probes: clustered deferred local lights with compressed baked local-light shadows; reflection probes with runtime relighting and BC6H compression; SH ambient probes.
  - Ambient occlusion: HBAO, precomputed AO volumes, and capsule AO for characters.
  - Post effects: SSR, volumetric fog with a separate god-ray pass, and HDR tone mapping with a colour LUT to simulate hue shift.
  - The talk does **not** cover toon ramps, outlines or face shading. — [nugglet.github.io summary](https://nugglet.github.io/posts/2022/12/console_graphics_rendering_pipeline_genshin_impact); [YouTube recording](https://www.youtube.com/watch?v=00QugD5u1CU)

**Other official context**
- The Wikipedia development section, citing *PASH!* (2021), says the developers' biggest challenge was combining all contributors' ideas and conveying each character's background through visual design. The elemental reaction system was inspired by real chemical reactions, and Gnosticism was the setting's core foundation. — [Wikipedia](https://en.wikipedia.org/wiki/Genshin_Impact)
- Cai has cited Nintendo's Breath of the Wild GDC 2017 talk as an influence; miHoYo's motto is "Tech otakus save the world". — search snippet attributed to [PC Gamer](https://www.pcgamer.com/how-chinese-free-to-play-rpg-genshin-impact-conquered-the-world) (page not fetched)
- A GDC session page exists for "Genshin Impact: Miliastra Wonderland — Co-creating a Virtual World with Users". Its content and year were not checked. — [GDC schedule](https://schedule.gdconf.com/session/genshin-impact-miliastra-wonderland-co-creating-a-virtual-world-with-users/917205)

**Fan reverse-engineering of the character shader [FAN]**
- Juejin repost by ShaderJoy (March 2023) of a Zhihu article whose author is not named. The look was rebuilt from visual observation, not by decompiling the game's shaders.
  - Lightmap channels:
    - R: specular intensity (Blinn-Phong; pure white adds a metal matcap).
    - G: shadow weight, combined with vertex colour R.
    - B: highlight mask (author unsure).
    - A: material ID, about 0 for hard/emissive/silk, 77 soft, 128 metal, 179 tights, 255 skin.
  - Ramp texture: 10 rows, rows 1–5 warm day shadows and rows 6–10 cool night shadows. It is sampled horizontally by half-Lambert and the row is chosen by material ID.
  - Face shadow: the light is flattened to the horizontal plane and a face shadow map is sampled with left and right UVs, plus a power curve.
  - Outline: back-face extrusion with skin-coloured outlines; vertex alpha sets the thickness.
  - Rim light: the game is believed to use a screen-space depth rim.
  - Emission: base-map alpha acts as an emission mask, with bloom on top. — [Juejin](https://juejin.cn/post/7207631397094948920)
- The light-to-shadow edge is not extremely hard, and a small outer shadow band in a different colour is added. The face shadow texture encodes coverage for light angles 0–180° on the XZ plane (an SDF-style threshold map). — [URPSimpleGenshinShaders (GitHub)](https://github.com/NoiRC256/URPSimpleGenshinShaders)
- SDF face shadows: artists paint a few key shadow shapes, and the in-between angles are interpolated by SDF. Ramp maps let artists art-direct shadow colour and softness. — [wellstsai.com toon overview (zh-TW)](https://wellstsai.com/single-page-conclusion/%E5%8D%A1%E9%80%9A%E6%B8%B2%E6%9F%93(%E4%B8%89%E6%B8%B2%E4%BA%8C)%E6%8A%80%E8%A1%93%E6%A6%82%E8%A6%BD-%E8%BC%AA%E5%BB%93%E7%B7%9A%E8%88%87%E8%B3%BD%E7%92%90%E7%8F%9E%E5%85%89%E5%BD%B1.html); a guide to making SDF face maps from several smoothed thresholds is at [TECHARTNOMAD (KR)](https://techartnomad.tistory.com/124)
- Community shader recreations: [HoyoToon (Unity)](https://github.com/Melioli/HoyoToon/wiki/Using-the-Genshin-Shader); [Blender NPR recreation](https://bjayers.artstation.com/blog/category/5); [Unreal recreation](https://www.github.com/xcupsilon/unreal-genshin-character-shader); [Godot shader](https://godotshaders.com/shader/toon-shader-inspired-of-genshin-impact/)

### Inferences
- The official story is "anime style as a cross-cultural common language, art-directed rather than physically correct". The Breath of the Wild influence is acknowledged.
- The technically notable official claim is that the art team overrode physics where it hurt readability: face-shadow masks, a minimum tree brightness, and tinted single-colour grass. This "art-directed lighting over physical lighting" principle carries over to chart skins: clamp contrast so key marks never become illegible.
- The ramp's day-warm and night-cool split, according to fan analysis, implies two sets of shadow colours keyed to time of day. This is a useful precedent for light and dark chart themes that change hue, not only lightness.

### Gaps
- The names of Cai's art pillars and the GDC 2021 slides were not obtained (the Vault is members-only; the Siliconera article returned 403).
- No official miHoYo talk dedicated to the character toon shader was found: no GDC "character renderer" talk and no CEDEC talk. The Unite Shanghai 2019 or 2020 Chinese talks and miHoYo technical-artist posts on Zhihu or Bilibili were not located in this session.
- The Unity China PDF 走近卡通渲染–关于Trick的两三事 (雷宇航) turned up, but whether the author has a miHoYo affiliation was not checked. — [Unity China PlasticHub](https://plastichub.unity.cn/unity-tech-cn/UnityDa-Ka-Zuo-Ke-Qia-Tong-Xuan-Ran-Zhuan-Chang-PPT-Fen-Xiang/raw/branch/main...%e5%8d%a1%e9%80%9a%e6%b8%b2%e6%9f%93/%e8%b5%b0%e8%bf%91%e5%8d%a1%e9%80%9a%e6%b8%b2%e6%9f%93-%e5%85%b3%e4%ba%8eTrick%e7%9a%84%e4%b8%a4%e4%b8%89%e4%ba%8b%20%e9%9b%b7%e5%ae%87%e8%88%aa.pdf)

## Q2. What are the concrete UI conventions (palette, rarity, element colours, panels, fonts, icons)?

### Takeaway
The primary font is widely reported to be a miHoYo-modified **HYWenHei-85W (汉仪文黑-85W)**. This is fan-reported, not officially specified. Rarity follows the genre convention of grey, green, blue, purple and gold. Each element has a fixed hue that is reused for damage numbers, icons and text. Documented hex values were mostly not retrievable this session; only a few are sourced.

### Cited Findings
- **Font [FAN]:** the main typeface is said to be a modified HYWenHei-85W (Extra Bold) from Hanyi Fonts, adapted by miHoYo, including for Japanese text. — [Google Groups post](https://groups.google.com/g/siltortloter/c/2qzkjbcLQyM), [font.download listing](https://font.download/font/hywenhei) (snippet only). One guide says HoYoverse has published no official UI font spec. — [madegooddesigns](https://madegooddesigns.com/genshin-impact-font/). A fan project collects HoYo game glyph fonts. — [HoYo-Glyphs](https://speedyorc-c.github.io/HoYo-Glyphs/README_en.html)
- **Typography and palette description [FAN]:** a clean, highly legible sans-serif for menus, dialogue, item descriptions and stats, with a decorative serif mainly for titles and key moments. Brand palette: "soft, refined palettes, creams, golds, deep blues and elemental accent colors". — [madegooddesigns](https://madegooddesigns.com/?p=9268)
- **Hex values found [FAN]:** Moegirl's `Template:Genshincolor` lists Pyro **#EC4923**, a brown text colour **#C8A079**, and 1★ grey **#85949C**. These come from a search snippet; fetching the page returned no body, so verify before use. — [Moegirl Template:Genshincolor](https://en.moegirl.org.cn/Template:Genshincolor)
- **Damage number colours [FAN]:** Pyro red, Cryo light blue, Hydro blue, Electro purple, Dendro green, Physical white. Anemo and Geo were not given in the snippet. — [Game8](https://game8.co/games/Genshin-Impact/archives/384388) (snippet only, page returned 403)
- **Wish rarity colours:** a gacha-design essay says Genshin's wish is "a star streaks across a night sky and its color is the tell", in a genre grammar where "low rarity is cool and quiet, the mid rarity warms up, and the top rarity is gold". — [HostedGG](https://hostedgg.com/blog/gacha-pull-reveal-color-culture). The explicit mapping gold = 5★, purple = 4★, blue = 3★ was confirmed this session only for the similar Wuthering Waves. — [Samurai Gamers](https://samurai-gamers.com/wuthering-waves/wuwa-wish-rarity-indicator-guide/)
- **Menu metaphors:** Genshin presents menus through visual metaphors, such as star maps or constellations, and is cited as a reference for abstract UI. — [PocketGamer.biz](https://Www.pocketgamer.biz/news/81990/the-magic-that-makes-mobile-ui-look-good-and-feel-great/)
- **Rich-text colour tags** exist for player bios and chat, which shows the engine uses colour markup in text. — [Sportskeeda](https://sportskeeda.com/esports/genshin-impact-text-color-size-trick-bio-chat-messages)

### Inferences (commonly observed, [UNVERIFIED] this session — verify against screenshots before quoting)
- Rarity card backgrounds are gradients: 1★ grey, 2★ green, 3★ blue, 4★ purple, 5★ orange-gold. Star glyphs are yellow-gold.
- Element icons are seven distinct glyph silhouettes (flame, droplet, swirl, lightning, leaf/sprout, snowflake, rock/diamond) in their element colours:
  - Pyro: red-orange
  - Hydro: blue
  - Anemo: teal or mint
  - Electro: violet
  - Dendro: green
  - Cryo: pale cyan
  - Geo: amber or gold
- The same hue is applied to the Vision gem, damage numbers, elemental status auras over enemies, and keyword text in descriptions.
- Panels: semi-transparent dark navy or slate overlays for in-world HUD; cream or parchment panels with dark brown text and thin gold filigree trim for menus and detail cards; rounded-corner item cards; diamond and star ornaments as dividers.
- Region identity is carried through emblems and palettes: Mondstadt blue-green and wind; Liyue gold, crimson and jade; Inazuma violet and plum; Sumeru green and gold; Fontaine blue and white; Natlan warm reds and volcanic tones. **No source on regional palettes was obtained this session.**

### Gaps
- No complete, sourced hex table for the seven elements or for rarity backgrounds. Fandom (402) and Game8 (403) were blocked. Next step: read the wiki templates (Fandom `Template:Element colors`, the Moegirl template source) or sample colours from Game UI Database or Interface In Game screenshots.
- No official HoYoverse UI style guide or font license statement was found.
- Regional palette descriptions: no design-analysis source was retrieved.

## Q3. How does the UI encode categories, hierarchy, progress and state changes?

### Takeaway
Categories are encoded by colour: element hue and rarity tier, each consistent across every surface. Progress and state changes are staged as short ceremonies, with the colour shown **before** identity (the wish star). The world map reveals regions as they unlock. Sourced detail here is thin; much is first-hand game knowledge, marked unverified.

### Cited Findings
- Colour arrives before information in the wish reveal: the star's colour tells the rarity first, and the identity follows. "The color arrives before the information". The design holds the player "in the one frame where hope is purest", and only the rare pull "earn[s] the full cinematic descent". — [HostedGG](https://hostedgg.com/blog/gacha-pull-reveal-color-culture)
- The elemental reaction system was modelled on real chemical reactions. — [Wikipedia](https://en.wikipedia.org/wiki/Genshin_Impact)
- Damage numbers are colour-coded by element, with Physical in white. — [Game8](https://game8.co/games/Genshin-Impact/archives/384388) (snippet)
- Interface In Game's screen taxonomy for Genshin (mobile) gives a sense of UI breadth: Character 18, Dialogue 3, In game 12, Inventory 28, Loading 3, Map 1, Menu 44, Overlay 11, Progress 14, Quest 4, Settings 7, Skill tree 6, Start screen 1, Stats 27, Store 5, Tutorial 8. Captured screens include Wish, Constellation, Attributes, Combat Talent, Adventure Rank rewards and Enhance. — [Interface In Game](https://www.interfaceingame.com/games/genshin-impact/)
- Spiral Abyss UI: a 2.4 leak describes "Opponents' Details" added beside Elemental Resonance. — [Sportskeeda](https://www.sportskeeda.com/esports/genshin-impact-2-4-leaks-reveal-much-needed-ui-improvements) (leak, historical)
- Usability critique: one critic says navigating the menus is "almost slower than the regeneration of your stamina bar", especially on console. — [blog](https://publish.obsidian.md/taniynquest/02+The+Atelier/The+Archive/The+Forgotten+Tombs/2021-01-25-why-i-hate-genshin-impact) (opinion)

### Inferences ([UNVERIFIED] first-hand conventions, to check against screenshots)
- **Reaction popups:** reaction names (Vaporize, Melt, Overloaded, Swirl and so on) appear as text near the hit, coloured by the triggering element pair. Crits are larger and heavier, and amplified reactions show a bigger number. Hierarchy comes from size, colour and motion such as pop and fade-up.
- **Spiral Abyss:** stars are tallied as 3 per chamber, 9 per floor and 36 across Floors 9–12. Each star is tied to a stated condition, so the tally works as a compact progress encoding.
- **Map:** regions stay dimmed until the player activates a Statue of the Seven, Teleport Waypoints are lit up, and the map uses a parchment-cartographic style. The fog-of-war mechanism is described from player knowledge, not a source.
- **Stat screens:** a two-column label/value list, main stat highlighted, sub-stats in smaller type, bonus values in green or teal and additions in a different colour. Artifact panels show the main stat large, four sub-stats as bullets, the set bonus in green when active and grey when inactive, and the level as a "+20"-style badge.
- **Carry-overs for Chan theory chart skins:**
  1. One categorical hue per concept class (as with elements), reused across every mark type.
  2. Ordinal tiers (like rarity) on a cool-to-warm, grey → green → blue → purple → gold ladder for level or significance, such as segment, stroke, pivot level (中枢) and buy/sell point grade.
  3. Ceremony that scales with importance: a minor state change is a fade, a major one (a confirmed buy/sell point or divergence) gets a brief colour-first reveal.
  4. Cream panels with dark text for dense numbers, keeping saturated colour for category accents only.
  5. Art-directed clamping in the spirit of the minimum tree brightness: keep key marks legible regardless of background.

### Gaps
- No source on how the elemental reaction text is animated (timing or easing), on Spiral Abyss star UI specifics, or on the map unlock and fog mechanics.
- No Medium, Behance or ArtStation UI case study on Genshin turned up through search.

## Q4. What do UI/UX design analyses credit as the key traits?

### Takeaway
Few rigorous public UI analyses were found. The available sources credit metaphor-driven menus (constellations, spellbooks), a cream, gold and deep-blue palette with elemental accents, and legible sans-serif typography. Critics note slow, deep menu navigation. Academic work exists but was not read.

### Cited Findings
- Genshin is listed among abstract or metaphor UI references (spellbooks on mobile, star maps on console). — [PocketGamer.biz](https://Www.pocketgamer.biz/news/81990/the-magic-that-makes-mobile-ui-look-good-and-feel-great/)
- Creams, golds, deep blues and elemental accents; a legible sans-serif for data and a serif for titles. — [madegooddesigns](https://madegooddesigns.com/?p=9268)
- The art style is often compared to Breath of the Wild's "breezy watercolour palette". — [TheGamer](https://www.thegamer.com/genshin-impact-art-style-ray-tracing/) (snippet); IGN's Travis Northup noted similarities in overworld, art style and mechanics — [Wikipedia](https://en.wikipedia.org/wiki/Genshin_Impact)
- Academic work: Haoning Li (DiGRA) analyses interface elements to study how Genshin prioritises characters. Not read. — [DiGRA PDF](https://dl.digra.org/index.php/dl/article/download/2556/2549/2585). Other possibly relevant theses: [DiVA](https://www.diva-portal.org/smash/get/diva2:1669147/FULLTEXT01.pdf), [UnB TCC 2023](https://bdm.unb.br/bitstream/10483/37969/1/2023_PedroMonneratGoergen_tcc.pdf), [KoreaScience](https://koreascience.kr/article/JAKO202218852222810.do), and [game-wisdom, "Genshin Impact Is an Evolution For Mobile Design"](https://game-wisdom.com/?p=25386). None were read.
- Russian CG-lab breakdown of the game's visual side (not read): [VK cglab](https://vk.ru/@cglab-genshin-impact)

### Inferences
- The key trait for information display is **character-first hierarchy**: the large character art dominates, and stats are a secondary column, per the DiGRA paper's framing (findings unread). For charts, the analogue is price action dominating, with indicators and annotations in secondary panels.

### Gaps
- gameuidatabase.com returned 403, so its Genshin screen list and tags were not obtained. No Medium or Behance case study was located.

## Q5. Image references (URLs only, not downloaded)

### Takeaway
Fifteen candidate reference URLs follow. Most are pages that host the images or slides, not direct image files. Verify before linking in the memo.

### Cited Findings
1. GDC Vault, Cai Haoyu's 2021 talk page (video and slides, members-only) — [link](https://gdcvault.com/play/1027538/-Genshin-Impact-Crafting-an)
2. Unity Japan Docswell deck for Zhenzhong Yi's console rendering pipeline talk (slides with render screenshots) — [link](https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi)
3. SlideShare mirror of the same deck — [link](https://www2.slideshare.net/UnityTechnologiesJapan/210617-unity-dojo20211mihoyozhenzhongyi)
4. YouTube recording of the Unite Seoul 2020 talk — [link](https://www.youtube.com/watch?v=00QugD5u1CU)
5. Interface In Game: about 190 captured Genshin mobile screens (Wish, Constellation, Attributes, Inventory, Map and others) — [link](https://www.interfaceingame.com/games/genshin-impact/)
6. Game UI Database search for Genshin (blocked this session; the URL pattern is an assumption) — [link](https://www.gameuidatabase.com/)
7. Official site: hero art and the region and character pages — [link](https://genshin.hoyoverse.com/en/)
8. Gematsu gallery dated 23 October 2026 (official screenshots for a recent version) — [link](https://www.gematsu.com/gallery/genshin-impact/october-23-2026/)
9. RPGFan official artwork gallery — [link](https://www.rpgfan.com/gallery/genshin-impact-artwork/)
10. Juejin shader breakdown with lightmap, ramp and face-shadow texture images — [link](https://juejin.cn/post/7207631397094948920)
11. HoyoToon wiki on using the Genshin shader (images of material setup and results) — [link](https://github.com/Melioli/HoyoToon/wiki/Using-the-Genshin-Shader)
12. Blender NPR Genshin shader recreation blog (comparison renders) — [link](https://bjayers.artstation.com/blog/category/5)
13. URPSimpleGenshinShaders README (face SDF and ramp demos) — [link](https://github.com/NoiRC256/URPSimpleGenshinShaders)
14. TECHARTNOMAD SDF face-shadow map construction (step images) — [link](https://techartnomad.tistory.com/124)
15. Famitsu GDC 2021 report (includes talk slide photos: clouds, terrain, Xiao pipeline) — [link](https://www.famitsu.com/news/202107/23228135.html)

### Inferences
- The Famitsu report and the Docswell deck are the most citable official-visual references for the rendering philosophy. Interface In Game is the best source for UI screens to sample colours from.

### Gaps
- No HoYoverse press-kit URL was found, and the official site's navigation did not render through the fetch. Direct image URLs for the rarity cards, element icons, wish animation and the Spiral Abyss star screen were not collected.
