"""Replace [@key; @key] citations in the memo047 draft by AMA numbers in order of first appearance."""
import re, sys, pathlib
SRC = {
 "run031": ("Run031 strokes and segments, bi-strong_xd-strong table and context (DCE KQ.m@m, 15m)", "../../artifacts/mas/xianduan-family/run031/full/bi-strong_xd-strong/context.csv"),
 "memo031": ("memoWX_031 Xianduan family implementation plan", "memoWX_031_xianduanFamily.md"),
 "memo022": ("memoWX_022 Chan_zhongshu", "memoWX_022_Chan_zhongshu.md"),
 "memo024": ("memoWX_024 Chan_beichi", "memoWX_024_Chan_beichi.md"),
 "memo025": ("memoWX_025 Chan_buysellpoint", "memoWX_025_Chan_buysellpoint.md"),
 "famitsu": ("Famitsu. Report on Cai Haoyu, GDC 2021, Genshin Impact anime-style open world. 2021", "https://www.famitsu.com/news/202107/23228135.html"),
 "psblog": ("PlayStation Blog. Extended Play: how LittleBigPlanet made everyone a game maker. 2017", "https://blog.playstation.com/archive/2017/03/03/extended-play-how-littlebigplanet-made-everyone-a-game-maker/"),
 "chanpy": ("Vespa314. chan.py, README and plot configuration", "https://github.com/Vespa314/chan.py"),
 "gdcvault": ("Cai H. 'Genshin Impact': Crafting an Anime Style Open World. GDC 2021, GDC Vault", "https://gdcvault.com/play/1027538/-Genshin-Impact-Crafting-an"),
 "yi": ("Yi Z. From Mobile to Console: Genshin Impact's rendering technology on console. Unite Seoul 2020 / Unity Dojo 2021, slides", "https://www.docswell.com/s/UnityJapan/KWRPQ5-210617-unity-dojo20211mihoyozhenzhongyi"),
 "juejin": ("Juejin repost of a Zhihu fan breakdown of Genshin toon shading (unofficial)", "https://juejin.cn/post/7207631397094948920"),
 "font": ("Made Good Designs. Genshin Impact font (fan-reported)", "https://madegooddesigns.com/genshin-impact-font/"),
 "moegirl": ("Moegirlpedia. Template:Genshincolor (seen as a search snippet only; unverified)", "https://en.moegirl.org.cn/Template:Genshincolor"),
 "gacha": ("HostedGG. Gacha pull reveal colour culture", "https://hostedgg.com/blog/gacha-pull-reveal-color-culture"),
 "cleveland": ("Cleveland WS, McGill R. Graphical perception. J Am Stat Assoc. 1984", "https://vis.pku.edu.cn/course/visclass_f25/material/Graphical_perception.pdf"),
 "ann": ("Anime News Network. Honkai: Star Rail lead game designer Chengnan An interview. 2025-04-28", "https://animenewsnetwork.com/interview/2025-04-28/honkai-star-rail-lead-game-designer-chengnan-an-on-creating-an-immersive-world/.223853"),
 "gdc2025": ("Gamers Heroes. Honkai: Star Rail GDC 2025 interview with Chengnan An", "https://www.gamersheroes.com/features/honkai-star-rail-gdc-2025-interview-chengnan-an-discusses-creation-community-and-more/"),
 "siliconera": ("Siliconera. Honkai Impact 3rd Sparkle battlesuit uses Honkai: Star Rail UI", "https://www.siliconera.com/honkai-impact-3rd-sparkle-battlesuit-uses-honkai-star-rail-ui/"),
 "hoyolab": ("Li Z. Ridu Creator Notes Vol. 1, Zenless Zone Zero. HoYoLAB. 2024", "https://www.hoyolab.com/article/27972591"),
 "cedec": ("Denfaminicogamer. Interview on Zenless Zone Zero visual arts, CEDEC AWARDS 2025", "https://news.denfaminicogamer.jp/interview/250819z/1"),
 "gcores": ("KaKira. Critique of Zenless Zone Zero UI colour and type. GCORES. 2024-07-26", "https://www.gcores.com/articles/185722"),
 "starrailzzz": ("Siliconera. Zenless Zone Zero to lose TV mode in main story", "https://www.siliconera.com/zenless-zone-zero-to-lose-tv-mode-in-main-story/"),
 "tencent": ("Tencent Cloud. Secondary report on Honkai Impact 3rd toon rendering, Unite Beijing 2018", "https://cloud.tencent.com/developer/news/659874"),
 "develop2009": ("Game Developer. Develop 2009: LittleBigPlanet's cohesive chaos", "https://gamedeveloper.com/game-platforms/develop-2009-i-littlebigplanet-i-s-cohesive-chaos"),
 "lbpdepth": ("Game Developer. In-depth: Media Molecule on LBP's genesis and future", "https://www.gamedeveloper.com/game-platforms/in-depth-media-molecule-on-i-lbp-i-s-genesis-and-future"),
 "engadget": ("Engadget. Media Molecule toyed with full 3D level design in first LittleBigPlanet. 2010", "https://www.engadget.com/2010/08/19/media-molecule-toyed-with-full-3d-level-design-in-first-littlebi/"),
 "lbp3": ("Wikipedia. LittleBigPlanet 3", "https://en.wikipedia.org/wiki/LittleBigPlanet_3"),
 "lbplogic": ("WonderHowTo. Use the basic logic tools in LittleBigPlanet 2", "https://ps3.wonderhowto.com/how-to/use-basic-logic-tools-littlebigplanet-2-422987"),
 "mmblog": ("Media Molecule blog. Emails from the Molecule: help", "https://www.mediamolecule.com/blog/article/emails_from_the_molecule_help"),
 "bourke": ("Bourke P. Little planets", "https://paulbourke.net/panorama/littleplanet"),
 "held": ("Held RT, Cooper EA, O'Brien JF, Banks MS. Using blur to affect perceived distance and size. ACM Trans Graph. 2010", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3088122"),
 "iwata": ("Iwata Asks. Super Mario Galaxy", "https://iwataasks.nintendo.com/interviews/wii/super_mario_galaxy/1/1"),
 "weber": ("Weber M, Alexa M, Müller W. Visualizing time-series on spirals. IEEE InfoVis. 2001", "https://vis.pku.edu.cn/course/datavis_f23/material/Visualizing_Time-Series_on_Spirals.pdf"),
 "bateman": ("Bateman S, et al. Useful junk? The effects of visual embellishment on comprehension and memorability of charts. CHI. 2010", "https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf"),
 "borkin": ("Borkin MA, et al. What makes a visualization memorable? IEEE TVCG. 2013", "https://vcg.seas.harvard.edu/publications/20130101-what-makes-a-visualization-memorable"),
 "wood": ("Wood J, Isenberg P, Isenberg T, Dykes J, Boukhelifa N, Slingsby A. Sketchy rendering for information visualization. IEEE TVCG. 2012", "https://openaccess.city.ac.uk/id/eprint/1274/1/wood_sketchy_2012.pdf"),
 "tradingview": ("TradingView. Zizai Pro Chan script", "https://in.tradingview.com/script/Tk4aMdCC/"),
 "benzinga": ("Benzinga. Red and green conventions in China, Japan and Taiwan. 2021", "https://www.benzinga.com/general/education/21/10/23258001/did-you-know-you-dont-want-to-be-in-the-green-if-youre-trading-in-china-japan-or-taiwan"),
 "cnbc": ("CNBC. Robinhood gets rid of confetti feature amid scrutiny over gamification. 2021-03-31", "https://www.cnbc.com/2021/03/31/robinhood-gets-rid-of-confetti-feature-amid-scrutiny-over-gamification.html"),
 "maorder": ("Massachusetts Securities Division. Robinhood consent order. 2024", "https://www.sec.state.ma.us/divisions/securities/download/RH-Consent-Order.pdf"),
 "sec": ("Paul Hastings. SEC withdraws 14 pending rule proposals. 2025", "https://www.paulhastings.com/thought-leadership/sec-withdraws-14-pending-rule-proposals"),
 "lwc": ("lightweight-charts discussion #1192 on large datasets", "https://github.com/tradingview/lightweight-charts/discussions/1192"),
 "czsc": ("waditu. czsc", "https://github.com/waditu/czsc"),
 "rough": ("rough-stuff. rough.js", "https://github.com/rough-stuff/rough"),
 "three": ("three.js documentation. MeshToonMaterial", "https://threejs.org/docs/pages/MeshToonMaterial.html"),
 "iig": ("Interface In Game. Genshin Impact screens", "https://www.interfaceingame.com/games/genshin-impact/"),
 "game8": ("Game8. Genshin Impact damage number colours (fan guide)", "https://game8.co/games/Genshin-Impact/archives/384388"),
 "urpshaders": ("NoiRC256. URPSimpleGenshinShaders (fan shader reproduction)", "https://github.com/NoiRC256/URPSimpleGenshinShaders"),
 "icyveins": ("Icy Veins. How Zenless Zone Zero builds its storytelling and cutscenes", "https://www.icy-veins.com/zenless-zone-zero/news/how-zenless-zone-zero-build-its-storytelling-and-cutscenes/"),
 "tvmode": ("Siliconera. Zenless Zone Zero to lose TV mode in main story", "https://www.siliconera.com/zenless-zone-zero-to-lose-tv-mode-in-main-story/"),
 "lbp1": ("Wikipedia. LittleBigPlanet (2008 video game)", "https://en.wikipedia.org/wiki/LittleBigPlanet_(2008_video_game)"),
 "gamespot": ("GameSpot. LittleBigPlanet 2 hands-on", "https://gamespot.com/articles/little-big-planet-2-hands-on/1100-6261823/"),
 "kottke": ("kottke.org. Interview with Nintendo game designer Yoshiaki Koizumi. 2007", "https://kottke.org/07/11/nice-interview-with-nintendo-game-designer-yoshiaki"),
 "roughwiki": ("rough-stuff. rough.js wiki, options", "https://github.com/rough-stuff/rough/wiki"),
 "genshin": ("HoYoverse. Genshin Impact official site", "https://genshin.hoyoverse.com/en/"),
 "gamesradar": ("GamesRadar. Zenless Zone Zero developers on the future of TV mode", "https://gamesradar.com/games/action-rpg/for-update-1-4-zenless-zone-zero-devs-weigh-in-on-the-future-of-tv-mode-the-games-young-team-its-growing-roster-of-sexy-characters-and-roguelike-fun"),
 "memo045": ("memoWX_045 Chan_beichi proposal", "memoWX_045_Chan_beichi.md"),
 "memo046": ("memoWX_046 Chan_buysellpoint proposal", "memoWX_046_Chan_buysellpoint.md"),
}
src, out = map(pathlib.Path, sys.argv[1:3])
text = src.read_text()
order = []
def rep(m):
    keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
    nums = []
    for k in keys:
        if k not in SRC: raise SystemExit(f"unknown key {k}")
        if k not in order: order.append(k)
        nums.append(order.index(k) + 1)
    return "[" + ", ".join(map(str, sorted(nums))) + "]"
text = re.sub(r"\[(@[^\]]+)\]", rep, text)
refs = "\n".join(f"{i}. {SRC[k][0]}. [{SRC[k][1].split('/')[-1] if not SRC[k][1].startswith('http') else SRC[k][1]}]({SRC[k][1]})" for i, k in enumerate(order, 1))
unused = [k for k in SRC if k not in order]
text = text.rstrip() + "\n\n## References\n\n" + refs + "\n"
out.write_text(text)
print(len(order), "references; unused:", unused)
