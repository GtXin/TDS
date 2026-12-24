# WX049 · 本级走势

[提案](../../../docs/memo/memoWX_049_Chan_zoushi.md) · [试跑表](sheet.md)（[一页 PDF](sheet.pdf)） · [任务记录](../../../mas/tasks/20261224-memo049-zoushi.md) · [程序](../../../docs/memo/memoWX_041_howToDefineAConcept.md) · [技术写作记录](writing/run-log.md) · [九项待裁问题](trials/followup/referee.md)

本目录是 041 第 005 节的十课预演。协调者代拟问题，未代替 Sid 和 KWX 作裁决。本文按用户要求先交研究提案，未满足正式签署条件。它检验给定一组中枢与某一类型是否相容。成员的终段、走势的终点、确认日和样本的最后一日分别处理。

## 记录

1. [问题](frame.md)、[前提](ground.md)、[临时选择与命题](decisions.md)、[删去例子的角色材料](protocol.md)。取 022 的中枢。023 的外围是甲案的前提，乙案另从同一批成员取值。不重选 K 线、笔和线段。
2. [开放范围](coverage.md)、[来源](sources.tsv)、[图表](charts.txt)、[保管人切句](sentences.csv)。17、18、19、20、33、38、42、45、47、53 课。第 47 课问答预留。两人分开看完 2,625 条及七张图版。均报告七处串话，[改标](voice.py)后 [公开表](open.csv) 为正文 529、答复 1,015、提问 914、编注 167。L53:40–44 存疑，不独立定案。试题文件含刻意改动的句子，引用以原课为准。
3. [读者一](one-notes.md)和[读者二](two-notes.md)分别选 757 和 759 张。共同选 710，合并 [806 张](cards.csv)。[义项](senses.md)按 [join.py](join.py) 保留两列，未裁定全部分歧。
4. [12 题](cases.csv)取 [fixture.py](fixture.py) 的端点链，预计答案为协调者按甲案采用的上游口径预拟，不能作为独立的原文金标准。[来源和留题](constraints.md)、[提案前校验](before-proposals.sha256)。[逐卡对照](case-trace.csv)的 413 条中，按原行关联到相似路径的仅 28 条。其余 385 条在此表只有语境。两位读者的另列例题见各自笔记，[可复算的补充路径](trials/extra.json)单列。未满足每一张定义和实例卡均有独立案例的要求。
5. 同一份[提案说明](propose.md)、[输入格式](interface.md)和冻结材料交给两个隔离角色。甲按项目外围写[定义](candidates/A-rule.md)和[检测](candidates/A-test.md)。乙用同向 Z 段写[定义](candidates/B-rule.md)和[检测](candidates/B-test.md)。比较两个方向不属于给走势命名以外的预测。
6. [六问](candidates/cut.md)保留两案。末段删除资格和同向段取价都能单独改变结果。简式仅作对照，未改原案。

## 事后补查

[相邻两枢与逐卡整理](trials/followup/README.md)核对了两案都给相同区间的十四段题 T、确认段至多跳过一段以及两种极端取价。补表按分句合读 413 张卡，保留原来整行关联的局限。各题有来源和所能说明的范围。另把 142 条需处置的句案记录按 74 个原句片段合并为[九项待裁问题](trials/followup/referee.md)。这些补查只为下一轮准备，没有改动原题表或盲测评分。主程序和补查各有复算命令。

## 复算

要核对全部结果，可从 TDS 根目录运行 `.venv/bin/python -B artifacts/mas/define-zoushi-049/trials/recheck.py`。[复算程序](trials/recheck.py)只向临时目录写入，先确认没有结果文件。它从冻结输入、提交的判词和补查说明重建 13 份试验结果、8 份文字核对表和汇总、4 份补查表。此次 25 份与留存文件逐字节一致，见[输出和摘要](build/recheck.log)。重建判词统计不等于重新阅读课文。

只重跑原数值试验时，从 TDS 根目录运行 `sh artifacts/mas/define-zoushi-049/reproduce.sh`。使用项目 .venv 中的 Python 3.11，不加 -O。脚本更新本目录的数值试验 JSON，不覆盖原数据。源路径只用 [043 事先抽取的同一实图四档](../define-zhongshu-043/inputs/provenance.md)。[paths.py](paths.py) 先核对 real.json 哈希，再把实际端价和实区间交给共享扫描器。时间戳和横坐标为顺序占位，不用于估计时延。合成路径 10,000 条，伪随机种子 49041，起价 0，首向等概率，段数在 3 至 38 中均匀取，步长为 1 至 7 的均匀整数，方向交替。每段取两端的价格包络。每个前缀按已确认线段取，未重放原始 K 线。实图的四档共享行情，计数不可当作独立抽样。

| 问题 | 方法与结果文件 |
|---|---|
| 现行输出及手例 | [共享扫描调用](paths.py)与 [baseline](trials/baseline.json)。example_history 从一段开始。分组标识用零起枢号。 |
| 分界的上界 | [bound.py](trials/bound.py) 比较每个 r 处各枢起段、界内离开段和正式外围，跨界则只记起段与跨界。先比多看一段和两段，再与所有更长前缀比。[结果](trials/bound.json)。这是同一程序自比，证明见正文。 |
| 分法 | [partition.py](trials/partition.py) 逐组向右试，单枢总可独成一组，严格同向时可并。U、D、X 为上、下、重叠，P 为盘整。只取闭合枢。记录禁连前后总数与最少组数的全部并列方案。[结果](trials/partitions.json)。[cuts.py](trials/cuts.py) 另从每个间隙切与不切穷举，核实手例及四档。禁连和最少组数均为本次附加限制。 |
| 换中枢 | [ground043.py](trials/ground043.py) 运行 043 的两个 B 案程序，逐前缀比对 10+53+57+79+89 段。[起段和区间](trials/ground043.json)。043 B 的成员和重启条件均变，不能和 049 乙案等同。 |
| 六段 | [six.py](trials/six.py) 固定前六段分别查两组三段，再给界外一段查 022 的归属。[结果](trials/six.json)。 |
| 只换外围 | [outer.py](trials/outer.py) 对已闭合的相邻对分别取默认、核心、含离开的全部成员、含离开的同向成员。[结果](trials/outer.json)。同一对只在最终快照计一次。 |
| 独立实现 | 两个新角色分别只按[规则](trials/from_rule.py)或[检测](trials/from_test.py)写函数。协调者用 [compare.py](trials/compare.py) 逐前缀枚举每个连续的非空块，以首末起段号跟踪。检查同一答案是否在后续撤回。[记录](trials/data.json) 的 cases 每行依次为预期、甲定义、甲检测、乙定义、乙检测。随机链和实图的 blocks 是跨前缀的判断次数。 |
| 单项变化 | [程序](trials/variations.py)与[计数](trials/variations.json)。以每条路径最终闭合清单的全部非空连续块为单位，分别放宽触边、只取第一对、改取核心、纳入全体或去掉同向离开段。另用[内部极值补例](trials/interior.py)核实同端点、同核心、同项目外围也可能得到不同的乙案输出。 |
| 待定续接 | [甲](trials/witness.py)及[乙](trials/witness_b.py)的构造只用另添的有理价线段。对每一待定的原块，分别检查两条续接都使原末枢闭合、起段不变、两程序得出指定方向和排除两种结果。[甲记录](trials/witness.json)与[乙记录](trials/witness_b.json)。 |
| 六问简式 | [simple.py](trials/simple.py) 独立比较首对选向、未能离开时的末价并入 Z 包络。含 1,000 条附加内部极值路径。仅为[等价性试验](trials/simple.json)，未以新版替换候选。 |

两案均在固定线段级讨论。不得用这份复算声称某一段在实盘已结束。新的原始 K 线可以引起笔和线段重选。合成续接允许稠密有理价，未检验交易所最小跳动及相应原始 K 线能否实现。角色隔离依靠指令和空白会话，文件系统共享，不是物理隔离。

## 第七步的文字检查

两名新审查者都先判十道缺条款及偷写命题的题，读到中途再判一页。每人两页均为 10/10，两个指定问题均找到。正文按顺序放进三批，分别插入十句改句，两人各批均为 10/10。保管人另存评分键。这里只把去掉改句的结果当作原课裁决。手工读后按相同语义合并落表，不能把重复片段当作独立论据。两人的[左席记录](trials/review/left-notes.md)、[右席记录](trials/review/right-notes.md)说明核读方式、反例与局限。

| 每案 1,544 条 | 甲 | 乙 |
|---|---:|---:|
| 初判有分歧 | 93 | 91 |
| 初判至少一方要求处置 | 84 | 79 |
| 交换理由重判 | 40 | 38 |
| 复判后全部分歧 | 69 | 69 |
| 复判后双方同判冲突 | 39 | 33 |
| 复判后双方同判缺判据 | 19 | 19 |
| 复判后至少一人要求处置且两人裁决不同 | 16 | 16 |
| 复判后需处置且至少一人标为上游传入 | 34 | 34 |

最后一行与前几行有交集。未发现候选把待验命题写死的判词。初审有 41 句的 78 个句案组合需复核。[初判](trials/review/summary.json)、[交换理由](trials/review/reread.csv)、[左复判](trials/review/left-again.csv)、[右复判](trials/review/right-again.csv)、[复判统计](trials/review/after-summary.json)、[全部裁决](trials/review/after-joined.csv)、[仍需处理](trials/review/after-actions.csv)、[处置分歧](trials/review/after-reread.csv)。用 Python 3.11 跑 trials/review/diff.py，追加参数 after 生成复判结果。结论未提交为裁判决定。

- L20:66、72 的 GG 和 DD 是按 Z 段取的，甲沿用项目外围，乙也要另定同向离开段的归属。L20:36 的瞬间波动如何覆盖，不能由符号相同推出。
- L38:24 和 L42:112 的六段处理与本试验允许延伸的上游有冲突。L38:170 的前一段终点没有输入。L45:24、26 关于最弱走势能否立即结束，一方认为只要相容即可，另一方要求能给结束点。不能用“未完成”和“不相容”互换来消去分歧。
- L53:44-2 两席意见不同，且语料的署名有疑义。L33:174 和 264 的盘整相接可能涉及跨级用法。不能依票数撤销证词。

## 试跑与正式程序的距离

一次预演，未获授权签字，不作为下一轮盲测。协调者作了临时选择、构造案例、按角色输出合并并写提案。早期诊断按项目定义做，未交给提出候选的角色。手绘价格题并不是两位读者逐条共同制定的裁判表，角色限定和个别环节并行不等于完整隔离。第六步审查者先通报两案可供比较，规则程序和文字初检在六问记录定稿之前开始准备。未全读 108 课，未用新材料跑修订轮。第八步仅按 041 第 005 节演练，未宣布甲胜出。正式运行须先解决 005 的口径和缺失案例，另选读者与未使用过的封存课。

## 第八步预演

[新读者的五题](trials/seal/five.md)改自第二读者所列题，先读甲案一次、复述、再作答。[交卷](trials/seal/reader.md)与 [extra.json](trials/extra.json) 的 two1 至 two5a 和[程序答案](trials/variations.json)相符，5/5。第五题从同一末价 11 分支，不能接着 12 再走 17。

两名未参与的复核者分别核对第 47 课。两页校准与十个插入题均通过。三个表面冲突全为改句，不能计作课文。保管人导出[81 条原答](trials/seal/review/genuine.csv)和[核分结果](trials/seal/review/genuine-summary.json)。双方同判 79 条题外，2 条相容但缺少原段数据，0 条推出甲案，0 条要求处置。此包未提供能在甲乙之间作选择的强例。两人都提示 L47:139–151 可能是答复中附文，仍按原包统计。此次预留材料已用，不再作为新盲测。044 的封存材料未动。

## 成稿与排版

[正式 PDF](../../../docs/memo/memoWX_049_Chan_zoushi.pdf)及[一页试跑表](sheet.pdf)使用同一系列的中文字体。[试跑表源码](sheet.md)独立于盲测和评分记录。排版程序见 [build_pdf.py](build_pdf.py) 与 [render_sheet.py](writing/render_sheet.py)。六幅图由 [figures.py](writing/figures.py) 和 [bridge.py](writing/bridge.py) 在工作目录重画。图片来源、检查和评审轮次见[写作记录](writing/run-log.md)。
