# WX049 图稿核对

印刷宽 160 mm，PNG 宽 2400 像素，381 dpi，字级 8.5 至 12 pt。A4 矢量校样 [figures.pdf](figures.pdf) 按下表顺序每页一图。路线为示意，价格图按序号与价格等距绘制，横坐标不代表日历时间。

| 节 | 图 | 高度（mm） | 核对结果 |
|---|---|---:|---|
| 000-a | [路线](../images/route.png) | 39 | 五节与 base.md 的 001 至 005 对应。 |
| 001 | [三枢](../images/chain.png) | 86 | A、B、C 的核心取首三段交集，箭头比较外围。X9 在右界外，两种分法分别切在端点 6 与 3。 |
| 002 | [回抽](../images/return.png) | 94 | 开放、回到 4、回到 8 后再跌至 2 升至 3。两条续接各画到确认，分别到端点 7、9。下方分列 023 的 B 外围、甲案必含范围、固定 AB 的类型和点 6 是否切开 B。 |
| 003 | [跨界](../images/cut.png) | 74 | 两图共用坐标尺度和前五段。r=4 后，末价 9 使三段交于 9 至 10，末价 11 与前两段共同价格相离。 |
| 004 | [下跌](../images/falls.png) | 86 | 弱笔、强线段第 5 至 8 号枢，按段内高低重取外围。2988 − 2976 = 12。WX023 分组取自试算，WX044 的禁连对照按其第 45–48、81 行标示。 |

来源为本次运行的 `cases.csv`、`trials/{baseline,bound,partitions,data}.json`，样本外围另查 `artifacts/mas/define-zhongshu-043/inputs/real.json`。初次检查取错分组索引，改用零起 `groups[4:6]` 后核对通过。五项图稿均有对应图。

已逐图查看 PNG 及 A4 校样绘图区。脚本检查 180 个文字框的边界和相交情况，核对图中端点、两条分界和样本条端价像素。检查通过。PyMuPDF 查得校样共五页，均有文字和矢量路径，无嵌入位图。Ruff 检查通过。重复输出的五张 PNG 与 [校验清单](figures.sha256) 一致。

首版另查 2026-12-24 05:36（本地时间）生成的合版试样 `build/check.pdf`。前五页各一图，顺序同上，均宽 162.68 mm。用 PyMuPDF 抽出五图，RGB 像素与 PNG 完全相同。逐页查看这五页预览，未见图被截断或与正文相压。文稿目录内五张 PNG 亦逐字节相同。后续合版另查。

按 [首轮教学复核第 2 项](../p1.md) 只改回抽图下表。图宽不变，高度由 86 增至 94 mm。读至 X5，023 暂列 [1, 10]，甲案必含 [7, 10]，AB 待定，点 6 等待 X6。两条确认分支依次给出“与上涨相容、未切开”和“不合三类、切开”。由 cases.csv 的 open、rise、extended 取段复算价格范围和越界，AB 类型与 trials/data.json 中预期及甲案两套实现一致。新版 PNG 和矢量校样第 3 页均已目检。以首版逐像素比对，上方 900 行（60 mm）差异为零。重绘的其余四图逐字节不变，未覆盖原件。合版与正文目录的替换由协调者另查。

在 TDS 根目录复现，图中文字使用本机微软雅黑。

```sh
D=artifacts/mas/define-zoushi-049/writing
../obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python -B "$D/figures.py" --proof
shasum -a 256 -c "$D/qa/figures.sha256"
.venv/bin/ruff check --no-cache "$D/figures.py"
```
