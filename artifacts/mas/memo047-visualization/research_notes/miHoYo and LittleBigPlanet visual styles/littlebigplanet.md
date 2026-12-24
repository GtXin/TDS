# LittleBigPlanet visual style and the "tiny planet" diorama aesthetic: fact sheet for Chan-theory chart skins

Scope: Media Molecule's LittleBigPlanet (LBP1 2008, LBP2 2011, LBP3 2014 by Sumo Digital, LBP Karting), Sackboy: A Big Adventure (Sumo Digital, 2020), and briefly the tiny-planet look (stereographic photos, Super Mario Galaxy, Tearaway, Townscaper/Tiny Glade).
Evidence labels: **[OFFICIAL]** = developer statement or developer-run channel; **[PRESS]** = journalist reporting or paraphrase of a talk; **[FAN]** = fan wiki or guide; **[UNVERIFIED]** = from background knowledge, not confirmed by a source fetched in this session. Research date: 2026-12-23.

## Q1. What did Media Molecule founders and artists say publicly about the look and philosophy?

### Takeaway
On record, the team called the look a "disarming" **craft box**: familiar handmade materials that make non-artists feel allowed to create, with every technical feature (physics, shaders, post-processing) serving that vision. They also said that cutting things away (layers, tools, a full-3D design) made the game better. The main technical primary source is Alex Evans's SIGGRAPH 2009 talk "Graphics Engine Postmortem from LittleBigPlanet". Its slides (.ppt) and a video are online, but their contents were not read in this session.

### Cited Findings
**Talks and dated statements**
- **SIGGRAPH 2009 [OFFICIAL]:** "Graphics Engine Postmortem from LittleBigPlanet", Alex Evans (Technical Director, Media Molecule). It was part of the Advances in Real-Time Rendering course, Monday 3 Aug 2009. Slides: https://advances.realtimerendering.com/s2009/final_alex_siggraph.ppt; video: https://advances.realtimerendering.com/s2009/spritelight1.mp4 — [Advances in RTR 2009 course page](https://advances.realtimerendering.com/s2009/)
  - The course page's abstract under Evans's entry appears to be copied from a Bungie talk, so don't rely on it — [search summary of course page](https://advances.realtimerendering.com/s2009/)
- **Renderer lineage [OFFICIAL, from Evans & Kirczenow's SIGGRAPH 2011 "Voxels in LBP2" deck, as summarised in search results; the PDF itself returned 404 when fetched]:**
  - LBP0 (SIGGRAPH 2006): irradiance volumes sliced in screen space.
  - LBP1 (SIGGRAPH 2009): light pre-pass renderer with "2 layers of depth for transparency", Z/N pre-pass at 2x MSAA.
  - LBP2 (SIGGRAPH 2011): dynamically voxelized scene with a world-space irradiance volume.
  - Sources: [Evans & Kirczenow 2011 PDF](https://www.advances.realtimerendering.com/s2011/Evans,%20Kirczenow%20-%20Voxels%20in%20LBP2%20(Siggraph%202011%20Advances%20in%20Real-Time%20Rendering%20Course).pdf); earlier work: [Evans, SIGGRAPH 2006 "Fast Approximations for Lighting of Dynamic Scenes"](https://advances.realtimerendering.com/s2006/Evans-Fast_Approximations_for_Lighting_of_Dynamic_Scenes-print.pdf)
- **Paris GDC opening keynote, 23 June 2008, Mark Healey and Alex Evans [PRESS]:**
  - Healey: "We settled on a small team, maybe 30 at max, and decided to get everyone else in the world to make the content for us."
  - Evans: the aim was to "blur the line between making and playing games"; "the more we removed, the more people were willing to play."
  - Players were confined to "a narrow band of play space", which raised level quality.
  - An early plan to build with physical in-world tools (e.g., hair dryers) was dropped as tedious in favour of a simpler on-screen editor.
  - Source: [Game Developer, Paris GDC](https://www.gamedeveloper.com/game-platforms/paris-gdc-media-molecule-on-making-i-littlebigplanet-i-)
- **Gamasutra/Game Developer "In Depth", 7 Nov 2008, Alex Evans [PRESS w/ quotes]:**
  - Evans cut the background layers from "nearly unlimited" (bounded only by PS3 memory) down to **three**: "I can't tell you how many times I was almost killed by the artists because I would continuously cut back on features."
  - "Dave communicates through prototypes."
  - David Smith wanted to "keep things simple and physical" so players relate to the building materials (paraphrase).
  - The limited-3D style came from a Smith video showing 3D shapes moving in a 2D environment with camera movement (paraphrase).
  - Source: [Game Developer In Depth](https://www.gamedeveloper.com/game-platforms/in-depth-media-molecule-on-i-lbp-i-s-genesis-and-future)
- **Develop 2009 (Brighton), Kareem Ettouney (art director) and Mark Healey (creative director) [PRESS]:**
  - Ettouney called LBP a "creative tool" and a **"craft box" full of different tools, fabrics and widgets**, which let them mix art styles "from ancient woodblock prints to high-tech architecture."
  - Healey said the handmade style shaped the whole philosophy, not just the art: the creation tools use "nuts and bolts" rather than "pivot points". He also said: "Everyone's used a cardboard box as a castle, or a car, or a space ship."
  - Ettouney said post-processing gives a **camcorder-like** effect, and field-of-view/depth and motion-blur effects support the **miniature, handmade look**.
  - Healey said programmers added technical features to serve the art vision, not for their own sake.
  - Sackboy was the hardest element: an iconic yet blank-canvas character, refined around a recognisable silhouette.
  - Sony preferred a simple "sponge world" prototype; the lesson was not to make prototypes look too finished.
  - Sources: [Game Developer, Develop 2009 "Cohesive chaos"](https://gamedeveloper.com/game-platforms/develop-2009-i-littlebigplanet-i-s-cohesive-chaos); also [MCV Develop '09](https://www.mcvuk.com/littlebigplanets-design-secrets-revealed/). Healey said there the 2D-vs-3D choice caused "bitterness and arguing" and that pre-visualisation settled it.
- **PlayStation Blog "Extended Play", Alex Wiltshire, 3 Mar 2017 (retrospective, developer interviews) [OFFICIAL channel / PRESS]:**
  - Ettouney and Healey wanted the look to be **"disarming"** so players would drop worries about not being creative. Ettouney: "Creativity is taboo, for some reason."
  - The aim was a familiar, warm, nostalgic feel, like making sets for school plays. Real-time physics made objects behave like cardboard and wood, and **Evans wrote shaders so materials looked as real as they behaved**.
  - Visual lineage: Healey's Rag Doll Kung Fu, with its "dreamy side-on visual style".
  - Origins: David Smith's 2005 "Yellowhead" physics-character prototype; Smith also developed the "stamp-shape" modelling method.
  - Popit history: Sackboy was first to have a zip opening onto "a moon inside him where all his stuff would be". It couldn't be animated, so the zip stayed and the **Popit** was developed from an abandoned "magic paintbrush" idea. Ettouney called it "a more contentious element."
  - Ettouney on Siobhan Reddy: "Siobhan could make stuff into a story, into a culture."
  - Source: [PlayStation Blog, 2017](https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/)
- **Credits [PRESS/encyclopedic]:** art director Kareem Ettouney; creative director Mark Healey; technical directors Alex Evans and David Smith. The game was designed around the tagline **"Play, Create, Share"** — [Wikipedia LBP1](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game))
- **Why 2.5D [PRESS]:** Evans said the lack of 3D platforming was "entirely a game design decision", not a technical one. Levels were first built in full 3D (Ratchet & Clank-like), and a designer said "each restriction they imposed improved the game's quality" — [Engadget 2010](https://www.engadget.com/2010/08/19/media-molecule-toyed-with-full-3d-level-design-in-first-littlebi/)
- **Ettouney on art in general [PRESS]:** he defines art as "identity first, then craftsmanship" — [Kill Screen](https://killscreen.com/kareem-ettouney/)

**Other primary sources located but not read**
- Kotaku piece on the art book *The Art of LittleBigPlanet* ("Never Compromise") — [Kotaku](https://kotaku.com/the-art-of-littlebigplanet-never-compromise-5186059)
- GameSpot "Media Molecule on the Art of Little Big Planet" (returned 403) — [GameSpot](https://gamespot.com/articles/media-molecule-on-the-art-of-little-big-planet/1100-6213416/)
- GamesBeat Q&A with Ettouney — [GamesBeat](https://gamesbeat.com/qa-with-kareem-ettouney-on-sonys-great-hope-littlebigplanet-for-the-playstation-3/)
- Edge interview with Ettouney, reposted on mediamolecule.com — [MM blog](https://www.mediamolecule.com/blog/article/private_kareem_ettouney_the_edge_interview)
- Healey and Evans, GDC 2009 talk on "saying goodbye to ideas" — referenced in [Game Developer](https://gamedeveloper.com/game-platforms/gdc-little-big-developers-the-formation-of-media-molecule); not opened.

### Inferences
- The stated design rule is **constraint → coherence**: three layers, few tools, and familiar materials. For a chart skin, this argues for a small fixed set of depth planes and materials rather than free 3D.
- "Disarming" is the key emotional target. The material choices exist to make complex systems feel approachable, which fits a goal of making Chan structure (笔/线段/中枢) feel friendly rather than technical.

### Gaps
- The contents of the SIGGRAPH 2009 slides and video were not read (a .ppt binary was not fetched). Specific claims about LBP1 depth-of-field or bokeh implementation are therefore **[UNVERIFIED]** beyond Ettouney's Develop 2009 remark.
- No direct public quote from Siobhan Reddy about the visual style was found this session.
- The art-book contents (*The Art of LittleBigPlanet*) were not read.

## Q2. What are the concrete visual conventions (materials, depth layers, camera, lighting, stickers, UI shapes, fonts)?

### Takeaway
LBP is a side-on 2.5D physics world. LBP1/2 have **three** playable depth layers, and LBP3 gave creators **16**. It is built from real-looking craft materials (cardboard, sponge, wood, felt and fabric, metal, glass, stone) that behave physically. Players decorate it with stamped stickers and decorations, collect it through floating bubbles, and it is lit like a tabletop miniature shot on a camcorder.

### Cited Findings
- **Depth layers:** Sackboy moves between "the three layers of the game's '2.5D plane'" — [Wikipedia LBP1](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game)). LBP2 keeps the "three-layer, 2.5D nature" — [Wikipedia LBP2](https://en.wikipedia.org/wiki/LittleBigPlanet_2). LBP3 lets creators use **16 layers** — [Wikipedia LBP3](https://en.wikipedia.org/wiki/LittleBigPlanet_3). Layers were cut from near-unlimited to three by Evans — [Game Developer 2008](https://www.gamedeveloper.com/game-platforms/in-depth-media-molecule-on-i-lbp-i-s-genesis-and-future)
- **Rendering of transparency:** LBP1 used two depth layers for transparency in a light pre-pass renderer [OFFICIAL deck, via search summary] — [Evans & Kirczenow 2011](https://www.advances.realtimerendering.com/s2011/Evans,%20Kirczenow%20-%20Voxels%20in%20LBP2%20(Siggraph%202011%20Advances%20in%20Real-Time%20Rendering%20Course).pdf)
- **Materials and physics:** LBP1 is "a physics-based platform game". Players build from basic material shapes, Sackboy can grab objects of "certain material", and objects are "normally governed by the physics engine" — [Wikipedia LBP1](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game)). Physics made objects behave like cardboard and wood, and shaders made them look equally real — [PlayStation Blog 2017](https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/)
- **Material inventory [UNVERIFIED in this session]:**
  - Basic LBP1 materials: cardboard, wood, sponge (grabbable), polystyrene, metal, stone, glass, rubber, plus "dissolve" and "dark matter" (floats, unaffected by gravity).
  - Costume and character fabrics: sackcloth (Sackboy's knitted burlap, zip, stitched seams), felt, wool.
  - Connectors: string, rods, elastic, springs, winches, pistons, bolts.
- **Stickers and decorations:** "Stickers can be stamped on any object" — [Wikipedia LBP1](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game)). Prize bubbles contain new stickers, decorations, materials and objects; in story mode the Popit gives only stickers and costume customising [FAN] — [LBP Fandom wiki, Popit Menu](https://littlebigplanet.fandom.com/wiki/Popit_Menu?oldid=7302)
- **Camera and post-processing:** camcorder-like post-processing, depth/field-of-view and motion blur supporting a **miniature** look — [Develop 2009 via Game Developer](https://gamedeveloper.com/game-platforms/develop-2009-i-littlebigplanet-i-s-cohesive-chaos). The camera is side-on — [PlayStation Blog 2017](https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/)
- **LBP2 look:** major upgrades to lighting and particles. Eurogamer called it "achingly pretty"; PlayStation Universe called the style "moody with a vaudevillian flair" — [Wikipedia LBP2](https://en.wikipedia.org/wiki/LittleBigPlanet_2)
- **World/story premise:**
  - LBP2 is set in **Craftworld**, with six worlds each built around a "Creator Curator", threatened by the Negativitron — [Wikipedia LBP2](https://en.wikipedia.org/wiki/LittleBigPlanet_2)
  - LBP3 is set in **Bunkum**, reached by wormhole, with heroes sealed in a tea tin. New characters: OddSock (fast, wall-jump), Swoop (flies), Toggle (big/heavy ↔ small/light) — [Wikipedia LBP3](https://en.wikipedia.org/wiki/LittleBigPlanet_3)
  - Sackboy: A Big Adventure has **3D movement and a range of perspectives** instead of side-scrolling. It is set in Craftworld (village of Loom, Tree of Imagination), the villain is Vex (Richard E. Grant), and it released 12 Nov 2020 (PS4/PS5) — [Wikipedia Sackboy: ABA](https://en.wikipedia.org/wiki/Sackboy:_A_Big_Adventure)
  - Ettouney: the art drew on styles from all of history and world cultures — [Develop 2009](https://gamedeveloper.com/game-platforms/develop-2009-i-littlebigplanet-i-s-cohesive-chaos). The Wikipedia LBP1 article illustrates real-world inspirations: Tudor buildings in Sandwich, a giraffe, a calavera, NYC subway, the Jimokuji pagoda, the Rani ki vav stepwell — [Wikipedia LBP1](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game))
- **Narrator and tone:** Stephen Fry narrates LBP1, LBP2 and LBP3; LBP3 is fully voice-acted — [Wikipedia LBP2](https://en.wikipedia.org/wiki/LittleBigPlanet_2), [Wikipedia LBP3](https://en.wikipedia.org/wiki/LittleBigPlanet_3). Reviewers described Sackboy: ABA as "gentle, charming and imaginative" (Eurogamer) and "cute" (VG247) — [Wikipedia Sackboy: ABA](https://en.wikipedia.org/wiki/Sackboy:_A_Big_Adventure)
- **UI: Popit:** a menu that pops up above Sackboy's head and gives access to tools, objects, materials and options — [PlayStation Blog 2017](https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/). It is opened with the square button at any time [FAN] — [LBP Fandom](https://littlebigplanet.fandom.com/wiki/Popit_Menu?oldid=7302). LBP3 has a dedicated "Popit cursor" tutorial — [Prima LBP3 guide, Popit Academy](https://primagames.com/eguides/little-big-planet-3-signature-series-strategy-guide/welcome-to-the-popit-academy/popit-cursor). LBP3 also added a "Popit Puzzles" tutorial world hosted by Larry Da Vinci and Victoria von Bathysphere — [Wikipedia LBP3](https://en.wikipedia.org/wiki/LittleBigPlanet_3)
- **UI: score and prize bubbles [FAN, single-guide precision]:**
  - Score bubbles are small orbs worth 10 points; prize bubbles are larger, worth 50 points, and hold a collectable the first time.
  - Every 5 consecutive bubbles adds +1 multiplier, up to ×100 (495 bubbles in a row) — [Supercheats guide](https://www.supercheats.com/guides/little-big-planet/bubbles). Prize bubbles are often hidden or hard to reach — [Wikipedia LBP1 (via search)](https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game))
  - Trophies exist for 2×, 8× and 20× multipliers — [StrategyWiki](https://strategywiki.org/wiki/LittleBigPlanet/Trophies)
  - In LBP2's Danger Tweaker, bubbles give no points and multipliers have no effect — [search summary, Gamepressure](https://www.gamepressure.com/littlebigplanet2/items-and-prizes/zc2aa8)
- **UI shapes and appearance [UNVERIFIED]:**
  - Popit: a round, segmented "bubble" menu in the player's colour. The cursor is a circular colour blob matching the player colour.
  - The end-of-level scoreboard is a physical board or podium.
  - Menus use rounded, puffy, sticker-like shapes and hand-lettered/rounded typography.
  - The UI and HUD font is not identified in any source found.

### Inferences
- Skin primitives that map well:
  - **Three planes:** background, play, foreground. For example, the higher level 中枢 behind, current-level bars in the middle, and annotations in front.
  - Physical **materials** distinguish categories, e.g. cardboard for structure, felt for zones, string for links.
  - **Stickers** for point annotations (买卖点).
  - **Bubbles and multipliers** for confirmations or counts.
- A Popit-style radial popup above the cursor is the native LBP metaphor for contextual controls.

### Gaps
- No primary source this session gives the exact LBP1 material list, sticker categories, or UI typeface. These items are marked **[UNVERIFIED]**.
- **"Imagisphere"** as the LBP1 world name is not in the Wikipedia LBP1 article. It appears in fan usage only, so treat it as **[UNVERIFIED]**.
- The narrator of Sackboy: A Big Adventure was not confirmed; the Wikipedia page does not mention one.
- LBP Karting visual specifics were not researched beyond a PlayStation Blog customisation tips page — [PS Blog 2012](https://blog.eu.playstation.com/2012/12/13/littlebigplanet-karting-expert-customisation-tips-and-tricks/)

## Q3. How does LBP's logic/wiring editor visualise systems, and what lessons does it offer for drawing nested structure?

### Takeaway
LBP2 made logic **physical and spatial**. Gadgets (switches, sensors, gates, timers, counters) are objects with input and output ports, joined by visible **wires**, and placed on a **microchip**. A microchip opens onto a resizable **circuit board** that can hold other microchips, so nesting is unbounded. Media Molecule acknowledged that this nesting gets "very complicated" and advised players to annotate their logic.

### Cited Findings
- **Gadgets:** basic logic includes microchips and AND, OR, XOR and NOT gates — [WonderHowTo tutorial](https://ps3.wonderhowto.com/how-to/use-basic-logic-tools-littlebigplanet-2-422987). An early build's logic list includes Microchip, Battery, Randomizer, Counter, Timer, Impact Sensor and Score Giver — [TCRF LBP2](https://tcrf.net/LittleBigPlanet_2)
- **Circuit board:** attaching a microchip to an object opens a board for gadgets. The chip can be hidden in Play mode, and the board can be as large or small as needed without changing the object's size — [search summary of GameSpot/GamesRadar hands-on](https://gamespot.com/articles/little-big-planet-2-hands-on/1100-6261823/)
- **Wiring to controls (Controlinator):** you open the control seat's chip, attach wires from each Sixaxis button or tilt output, and run them to anything in the level. A car is a few wires from seat to motor — [GameSpot LBP2 hands-on](https://gamespot.com/articles/little-big-planet-2-hands-on/1100-6261823/). The Controlinator can also drive Sackboy and Sackbots directly — [Wikipedia LBP2](https://en.wikipedia.org/wiki/LittleBigPlanet_2)
- **Wire routing:** the early-build tooltip "Use Logic Nodes to neaten up your circuit boards by making the wires go where you want them to!" — [TCRF LBP2](https://tcrf.net/LittleBigPlanet_2)
- **Nesting and annotation [OFFICIAL]:** LBP2 allows "endless microchips nested within each other", which can grow "very complicated". MM's advice: "use the notes tool! Comment your code!" A sequencer tool would also have helped — [Media Molecule blog, 27 Aug 2010](https://www.mediamolecule.com/blog/article/emails_from_the_molecule_help)
- **Expressive power [OFFICIAL]:** MM programmer "Chris" (email 24 Jul 2010) described an 8-bit parallel-access store, integer units and a light-grid "pixel" display. He said "Unlike the calculator level in LBP1, this allows you to create sequential instructions that operate on cycles", making it "effectively a CPU" — [MM blog, 20 Aug 2010](https://www.mediamolecule.com/blog/article/emails_from_the_molecule_how_powerful_is_lbp_electronics); see also [MM calculator post](https://www.mediamolecule.com/blog/article/emails_from_the_molecule_can_you_make_a_calculator_with_lbp2_logic)
- **Sensor reliability [FAN]:** impact sensors misfire on very fast objects or when crowded — [foofles blog, Nov 2010](https://foofles.blogspot.com/2010/11)
- **Further sensors and signals [UNVERIFIED]:**
  - LBP2 also has Player, Tag/Tag Sensor, Grab and Proximity sensors.
  - Signals are analog (0–100%) or digital, and on/off states show visually on wires and ports.
  - A microchip is rendered as a small green PCB-like tile, and its board overlays the scene as a translucent grid.

### Inferences (design lessons for nested Chan structure)
- **Containment = opening a chip.** Each nested level (笔 inside 线段 inside 中枢 inside higher-level 走势) can be drawn as a closed "chip" that expands into its own board on demand. This keeps the main view readable, and the board's size is independent of the object it is attached to.
- **Wires as explicit dependencies.** Visible connections between a structural object and its derived signals (e.g., 背驰 comparison → 买卖点 sticker) show causality. Routing nodes keep them tidy.
- **Annotate.** MM's own fix for complexity was notes and comments. Labels attached to chips or boards are first-class.
- **Show signal state on the wire.** A lit wire or port for active conditions is a cheap, legible status cue (if the [UNVERIFIED] state-display detail holds).

### Gaps
- No official manual page describing the exact microchip or wire visuals, colours, or analog-signal rendering was retrieved; the Fandom microchip page returned HTTP 402.
- No GDC talk specific to LBP2 logic tool design was found. A related piece exists on the *Dreams* toolset — [Game Developer](https://gamedeveloper.com/design/how-media-molecule-designed-a-fun-and-robust-toolset-for-i-dreams-i-) (not read).

## Q4. What makes "tiny planet" visuals legible and appealing, and what are their known distortions?

### Takeaway
A tiny planet reads as a cute toy for three reasons: a closed, connected surface you can see whole; a strong blur gradient and high viewpoint that the visual system reads as "small and near"; and recognisable objects bent onto a curve. Stereographic projection is conformal, so local shapes survive. Area and scale, however, blow up toward the rim, verticals splay radially, and the projection cannot preserve lengths.

### Cited Findings
- **How little-planet photos are made:**
  - Start from a 360°×180° equirectangular panorama mapped to a sphere.
  - Project stereographically from the north pole onto a plane tangent at the south pole, so the nadir (ground under the camera) sits at the image centre.
  - The result is conformal (angle-preserving) but preserves neither lengths nor areas; points near the north pole are stretched toward the rim.
  - Subjects with strong, recognisable structures work best.
  - Source: [Paul Bourke, "Little Planet" Photographs](https://paulbourke.net/panorama/littleplanet)
- **Distortion profile:** any sphere-to-plane mapping must distort. Under stereographic projection, small regions near the tangency point show little distortion and radial distortion grows outward. The panorama wraps to a circle, typically via a Polar Coordinates filter — [search summary of Bourke / Hugin manual / DPS](https://hugin.sourceforge.io/docs/manual/Stereographic_Projection.html); [Digital Photography School](https://digital-photography-school.com/how-to-make-a-wee-planet/). Hugin considers stereographic generally superior to fisheye for this — [Hugin manual](https://hugin.sourceforge.io/docs/manual/Stereographic_Projection.html)
- **Inferred geometry [follows from projection; Bourke does not spell it out]:**
  - The horizon becomes a circle.
  - Vertical lines (meridians) become radial lines from the centre.
  - The sky fills the outer ring.
  - Seams appear if the panorama isn't seamless.
- **Why blur makes things look miniature (peer-reviewed):**
  - Held, Cooper, O'Brien & Banks (2010), "Using blur to affect perceived distance and size", *ACM TOG* 29(2):19, doi:10.1145/1731047.1731057.
  - Blur gradients make full-size scenes look miniature, and a small aperture does the reverse.
  - A **linear blur gradient aligned with the scene's distance gradient** reproduces tilt-shift blur, and most blur-diameter differences were under 7%.
  - Aligned gradients change perceived size and distance systematically; **misaligned (e.g., horizontal-uncorrelated) gradients have weak effects**.
  - Source: [PMC3088122](https://pmc.ncbi.nlm.nih.gov/articles/PMC3088122)
  - Follow-up performance-based evidence: Meese, Baker & Summers, PLoS ONE 2023 — [Aston PDF](https://research.aston.ac.uk/files/105169329/pone.0285423.pdf); [St Andrews news](https://news.st-andrews.ac.uk/archive/why-its-all-a-blur/)
- **Other miniature cues:** a washed-out, low-detail look (Ray Phinney) and a high, looking-down angle — [Discover](https://discovermagazine.com/mind/how-tilt-shift-photography-tricks-your-brain-into-seeing-things-tiny); [Wikipedia "Miniature faking"](https://en.wikipedia.org/wiki/Miniature_faking)
- **Super Mario Galaxy [OFFICIAL]:**
  - Koizumi: "A spherical shape would be best understood as a planet, so we put that in outer space and added gravity" — [Iwata Asks SMG](https://iwataasks.nintendo.com/interviews/wii/super_mario_galaxy/1/1)
  - Koizumi valued the spheres' "unity of surface" and "connectedness": players don't get lost or need to adjust the camera — [kottke.org summary](https://kottke.org/07/11/nice-interview-with-nintendo-game-designer-yoshiaki)
  - The idea of Mario running on spheres traces to Miyamoto about five years earlier — [Nintendo Life](https://www.nintendolife.com/news/2007/11/the_road_to_super_mario_galaxy)
  - Stage designer Shirai thought about "planets that would look great floating in space" — [Iwata Asks SMG index](https://iwataasks.nintendo.com/interviews/wii/super_mario_galaxy/0/0)
  - Jumping and stomping on spheres is hard (source text garbled; tentative).
- **Tearaway (Media Molecule, 2013) [OFFICIAL, from search excerpts]:**
  - Lead creator Rex Crowle said paper was chosen as a playful intersection of the game world and the real world; rewards are printable real papercraft.
  - Crowle argued that limits produce a distinctive style, and that many games treat papercraft as just "low polygon count" without celebrating paper's properties.
  - The team moved from low-poly to fully realistic paper treatment.
  - Sources: [Game Informer 2013](https://gameinformer.com/b/news/archive/2013/03/28/media-molecule-talks-about-crafting-the-world-of-tearaway.aspx); [PocketGamer.biz](https://www.pocketgamer.biz/unfolding-story-the-making-of-tearaway/); [PS Blog](https://blog.playstation.com/2013/02/06/piecing-together-the-weird-world-of-tearaway/)
- **Townscaper (Oskar Stålberg) [PRESS w/ quotes]:**
  - Its worlds are generated with the wave function collapse algorithm on a deliberately "weird" (irregular) grid, as part of an "ongoing exploration of tile-based procedural generation".
  - Stålberg: "I tend to oscillate between making climates and small architectural dioramas."
  - Sources: [MCV](https://mcvuk.com/business-news/when-we-made-townscaper); [Game Developer](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making)

### Inferences (for chart skins)
- **Wrapping a price line around a sphere:** a polar or stereographic wrap of time (angle) and price (radius) gives a closed "planet" view of a full history. Because the mapping is conformal, local candle shapes and angles survive. Radius-dependent scale, though, exaggerates whichever end sits on the rim. Map **recent data near the centre (low distortion)** or label scale explicitly, and never compare areas or lengths across radii.
- **Miniature feel cheaply:** add a vertical blur gradient aligned with the "depth" axis (sharp band on the current bar, blurred past/future), plus a slightly elevated camera and gently desaturated far planes. Avoid misaligned blur; per Held et al. it doesn't read as miniature.
- **Legibility:** the appeal comes from seeing a *whole closed world* at once (Galaxy's "unity of surface"). This suits overview or "minimap" modes, not precise reading.

### Gaps
- Tiny Glade (Pounce Light, 2024) was not researched; no sources were retrieved.
- No empirical study of stereographic little-planet *perceived cuteness* was found. The appeal claims rely on the blur/miniature literature plus designer statements.

## Image references (URLs only; not downloaded; check licence before reuse)

1. https://advances.realtimerendering.com/s2009/final_alex_siggraph.ppt — Alex Evans, SIGGRAPH 2009 "Graphics Engine Postmortem from LittleBigPlanet" slides (official; contents not reviewed).
2. https://advances.realtimerendering.com/s2009/spritelight1.mp4 — video accompanying Evans's 2009 talk (official).
3. https://www.advances.realtimerendering.com/s2011/Evans,%20Kirczenow%20-%20Voxels%20in%20LBP2%20(Siggraph%202011%20Advances%20in%20Real-Time%20Rendering%20Course).pdf — "Voxels in LBP2" deck with LBP renderer screenshots (official; URL listed by search, but 404 on direct fetch; try the course index https://advances.realtimerendering.com/s2011).
4. https://advances.realtimerendering.com/s2006/Evans-Fast_Approximations_for_Lighting_of_Dynamic_Scenes-print.pdf — Evans 2006 lighting notes (pre-LBP "LBP0" lighting).
5. https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/ — PlayStation Blog retrospective with official screenshots and prototype images.
6. https://en.wikipedia.org/wiki/File:LittleBigPlanetOfficialUKBoxArt.png — LBP1 UK box art (filename confirmed on the Wikipedia page; File-page URL constructed by convention).
7. https://en.wikipedia.org/wiki/File:Littlebigplanetscreen814_screen.jpg — LBP1 gameplay screenshot used in Wikipedia (filename confirmed; URL constructed).
8. https://littlebigplanet.fandom.com/wiki/File:LittleBigPlanet_UK_cover.png — UK cover on the fan wiki.
9. https://giantbomb.com/wiki/Games/LittleBigPlanet/Images — Giant Bomb LBP screenshot gallery (costumes, stickers, levels).
10. https://tcrf.net/Prerelease:LittleBigPlanet — prerelease and prototype screenshots (early art direction).
11. https://tcrf.net/LittleBigPlanet_2 — LBP2 unused content, including logic-tool tooltips and icons.
12. https://kotaku.com/the-art-of-littlebigplanet-never-compromise-5186059 — Kotaku feature on the LBP art book (concept-art images).
13. https://opencritic.com/game/10519/-/media — Sackboy: A Big Adventure official screenshots and trailers.
14. https://blog.playstation.com/2013/02/06/piecing-together-the-weird-world-of-tearaway/ — Tearaway papercraft-world official images.
15. https://blog.playstation.com/?p=190010 — "Tearaway: Eight Unseen Concepts" concept art (PS Blog; short-link form from search).
16. https://paulbourke.net/panorama/littleplanet — Paul Bourke's stereographic little-planet examples and method diagrams.
17. https://www.npr.org/sections/pictureshow/2009/03/little_planets.html — NPR Picture Show "little planets" photo gallery (2009).
18. https://iwataasks.nintendo.com/interviews/wii/super_mario_galaxy/1/1 — Iwata Asks: Super Mario Galaxy, with development images of the spherical-planet prototype.
19. https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making — Townscaper diorama and irregular-grid illustrations.
20. https://pmc.ncbi.nlm.nih.gov/articles/PMC3088122 — Held et al. 2010 figures: real vs. fake tilt-shift miniature examples.
