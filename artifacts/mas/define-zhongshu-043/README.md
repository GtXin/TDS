# WX043 · 中枢十课试跑

[提案](../../../docs/memo/memoWX_043_Chan_zhongshu.md) · [一页记录](sheet.md) · [项目任务](../../../mas/tasks/20261223-memo043-redo.md) · [程序原文](../../../docs/memo/memoWX_041_howToDefineAConcept.md)

2026-12-23 按 WX041 §005 试跑一轮。**两案未通过，未签字。** B 用于理解与封存预演。没有修改共享算法。本目录的 A、B 是本轮独立提案的编号，A 与 WX022 在试离、成员和重启上有差别。

## 原始记录

| 步骤 | 材料 | 实际范围 |
|---|---|---|
| 1 | [范围](frame.md)、[前提](ground.md)、[角色用删节材料](protocol.md) | 协调者代拟，承认上游确认与重画的限制。 |
| 2 | [来源哈希](sources.tsv)、[语料口径](coverage.md)、[逐句表](sentences.csv)、[图表](charts.txt)、[卡片](cards.csv) | 第17、18、20、33、42、45、54、60、63、83课。第60课回复封存。两位读者分别看完公开文本及图版。536 条正文、689 条回复、505 条提问、136 条编注。两人选 571、560 卡，共同 549，合并 582。 |
| 3 | [读者一](one-notes.md)、[读者二](two-notes.md)、[分义](senses.md) | 保留两人原标。统一栏优先用读者一，有 73 个角色标签分歧，未共同定案。 |
| 4 | [题目](cases.csv)、[口径与待验命题](decisions.md)、[逐卡索引](case-trace.csv)、[提案前哈希](before-proposals.sha256) | 50 道有预设答案，25 道无评分。前者只核明写的字段和清单长度。两位任一人标为定义或例子的 295 卡中，213 有相关路径，82 只有语境。按原行关联的路径只供定位。个别背景图、不同层次与部件不适配的例子缺可独立定答案的路径。 |
| 5–6 | A [定义](candidates/A-rule.md)／[检测](candidates/A-test.md)，B [定义](candidates/B-rule.md)／[检测](candidates/B-test.md)，[六问](candidates/cut.md) | 两位提案者各读相同材料。另由一人检查。等价简化仅并跑，未改动受审规则。 |
| 7 文字 | [初判](trials/review/summary.json)、[交换理由](trials/review/reread.csv)、[复判](trials/review/after.json)、[全表](trials/review/joined_after.csv)、[冲突](trials/review/actionable_after.csv)、[继承](trials/review/inherited_after.csv) | 两人各判 1,225 句 × 两案。初判各有 57 处分歧，需再判的 13 句共 23 个句案组合。复判后 A、B 仍有 48、49 处分歧，各有 3 处影响处置。每案有 8 句至少一人标为继承冲突。 |
| 7 数据 | [输入证据](inputs/provenance.md)、[接口](interface.md)、[规则实现](trials/data/from_rule.py)、[检测实现](trials/data/from_test.py)、[汇总](trials/data/summary.json) | 两人各只看自己版本。对两案分别从头实现。协调者统一跑案例、合成和实图。 |
| 8 | [五题](trials/seal/five.md)、[复述与作答](trials/seal/reader.md)、[封存初判](trials/seal/review/summary.json)、[复判](trials/seal/review/after.json) | 五题均对，第二题续点与答案不同但均满足要求。另两人判 46 条回复。唯一涉及处置的分歧为 L60:114-1，复判两人均判 fits。此批已用，不得重复充当新盲测。 |

## 怎样理解结果

- **范围与封存。** 由同一协调者整理范围、分义、题库、驱动和备忘录。协调者熟悉旧稿，未充当两位独立提案者或裁判。各执行角色用全新会话，按文件限读，共享同一磁盘和模型，未强制文件隔离。抽取、判声、按原行映射及分句可能有误。校准和插题均通过，公开校准用另造小题，封存校准用删改的 B。公开审读分两批，插题每批 10 条。封存预演共插 10 条，分两半给校准。评分钥匙与保护文本由保管人另存。
- **共同漏项。** 两人把 L33:16-3 整句视为待验命题，判 fits。WX041 第七步的例子要求单独审“本层还能否继续延伸”。B 仅记满九段并保留一般延伸记录，没有回答限段口径下的本层身份。此点另送裁判，不改两位审读者的原始计数。不能据 silent 为零判定没有漏答。
- **实图。** [实图记录](trials/data/real.json) 与 [WX022 对照](trials/probe.json) 来自同一豆粕样本的四档。WX022 对照按等距时间输入，只核起点、核心和结束位置。图与证据时间来自 [原始快照](../memo022-zs/results.json)。[外围实验](trials/data/outer.json) 保持 B 的对象不动，只换取极值的成员。没有重跑 WX023 走势分类。
- **合成。** [固定随机源](paths.py) 用种子 430041，10,000 条、9,959 条不同路径。各从 100 起，随机首向，3 至 40 段，步长 1 至 5 交替。偶数号用纯端点，奇数号两侧各可再伸 0 至 2。合成只服从接口，不能推算真实频率或保证可由 K 线生成。[逐题](trials/data/cases.json)、[差异例](trials/data/differences.json)、[另补手算核对](trials/data/worked.json) 分列。
- **改动与见证。** [单项改动](trials/data/clauses.json) 每次换一个条件，计最终有任一字段或对象数量变化的路径。不能相加。A 的成对确认简式、B 的奇偶式和两案的首尾预筛均无变化，原因见六问。[九段](trials/nine.json) 穷举限定整数端点交替的路径，不考察具体走势是否已完成。
- **前缀。** 双程序只比当前八字段。另对 B 的已见段号做[三值检查](trials/data/positions.json)，逐前缀检查已定回答不反转及 8 对正反续路。合成部分计 12,037,976 次位置发问，同一路径会重复询问。未对全部未来号或 A 的附问做双实现。真实逐 K 线回放只做头 500 根，[一次换路](trials/data/inherited.json)发生时尚未成枢。线段追加与上游重算是两种试验。

## 复查

从仓库根目录执行，使用项目 Python 3.11 环境。下列数据脚本重写对应结果，不重做独立阅读、裁决或随机抽课。最前两条重建实图输入，可在核对冻结文件后省略。绘图需要本机 STHeiti 字体和 Pillow。

```sh
D=artifacts/mas/define-zhongshu-043
PYTHONPATH=src .venv/bin/python -B "$D/inputs/extract.py"
PYTHONPATH=src .venv/bin/python -B "$D/inputs/raw_prefixes.py"
(cd "$D" && shasum -a 256 -c before-proposals.sha256)
python3 -B "$D/paths.py"
python3 -B "$D/compare.py"
python3 -B "$D/clauses.py"
python3 -B "$D/positions.py"
python3 -B "$D/consequences.py"
python3 -B "$D/nine.py"
PYTHONPATH=src .venv/bin/python -B "$D/probe.py"
PYTHONPATH=src .venv/bin/python -B "$D/worked.py"
uv run --no-project --offline --with pillow python "$D/figure.py"
uv run --no-project --offline --with pillow python "$D/figure_nine.py"
python3 -B "$D/verify.py"
```
