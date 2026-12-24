# WX048　背驰十课试跑

[提案](../../../docs/memo/memoWX_048_Chan_beichi.md) · [任务](../../../mas/tasks/20261224-memo048-beichi.md) · [程序](../../../docs/memo/memoWX_041_howToDefineAConcept.md) · [试验表](sheet.md) · [写作记录](writing/run-log.md)

本目录保存未签署的一次程序演练。判断对象为给定本层段及同向权重后，回试紧接的一段是否给出一次比较证据。原义力度和次级别证据没有独立定义。两者分开报告。全书正式裁定和交易表现均不在本次检验内。

## 查阅顺序

1. frame.md、ground.md、query.md 给出范围和两个可独立检验的时段。protocol.md 是分工用的节本。保管人另存问答和校验题的原键。分工通过独立上下文、限定读写清单执行，没有系统级读权限隔离。
2. coverage.md、sources.tsv、charts.txt、sentences.csv 和 views/ 是原包。两读各自看过同一批图，见 reader1.md、reader2.md 及同名 CSV。保管人按报告处理夹注和图题，保留原文件，复核稿为 corrected.csv。cards.csv 依原序合并。课文中断开的价格如 2。92 只能连读。没有据文字补造 K 线。
3. senses.md、case-index.csv 保留异读及工作标签。正文、答复先分声，再按用途取卡。标签分歧是工作分类差异，不能直接用作对理论的分歧率。
4. decisions.md、cases.csv、make_cases.py。先冻结 26 道有条件答案的题、10 道观察题、语料和随机序列摘要，见 before-proposals.sha256。case_index.py 只是逐卡索引，50 张依课文段落注明对应题型或定性缺口，不等于 50 个已重建行情。其余 458 张缺独立配价。题由协调者按统一接口制作，未完成读者逐卡列径的要求。
5. candidates/ 各含提案和检验步骤。两案由独立上下文按指定方向起草。只让进入和离开边界不同，保留其余相同选择，故为受控对照。与 memo024、045 全套规则均有区别。
6. candidates/cut.md 逐问审查。提前停止的非负性不适用于正负相抵的累计量。回看从 P.e 开始和去掉交点顺序保护各有证明，benchmark.py 在三组全路径上均断言等价。按 041 正式采用会开启新一轮，本轮保留原案。
7. trials/text1、text2、text3 保留含校验题的原判。trials/scoring/ 由保管人剔除校验题后计数。数据方面从两案条文和两个测试步骤各独立编程一份，见 trials/from_rule.py 和 from_test.py。compare.py 另与 benchmark.py 比较。三份共用上游和 h，不能证明上游或 MACD 正确。
8. trials/seal/ 留复述和留出试验记录。原义未过第 7 步，按 005 仅走一次流程，不选胜者、不签字。取无交点依赖的甲演练。五题由第一读者先列，抽题与作答分存。五题全合，不能据此填平数据缺口。

## 复算

从 TDS 根目录运行。使用现有 .venv 的 Python 3.11，断言须开启。提取和实图逐柱重放分开。live.py 连续重算 x=0 至 999 及 5497、5498、5499、10059 四个指定截面，未连续重算后 9060 根。live.json 只存段表变化及指定截面。传给扫描器的等距时间戳只保留柱顺序，日历时间由行情样本另查。实图的每档完整段和中枢须与冻结样本相等。

```sh
D=artifacts/mas/define-beichi-048
export PYTHONPATH=src:.
.venv/bin/python -B "$D/inputs/extract.py" --check
.venv/bin/python -B "$D/inputs/live.py"
.venv/bin/python -B "$D/common.py"
.venv/bin/python -B "$D/make_cases.py"
.venv/bin/python -B "$D/case_index.py"
(cd "$D" && shasum -a 256 -c before-proposals.sha256)
.venv/bin/python -B "$D/benchmark.py"
.venv/bin/python -B "$D/compare.py"
.venv/bin/python -B "$D/checks.py"
```

compare.py 对每一段前缀都重扫中枢。每个待各造两条续段。每个快照记录的历史行在新增已确认段时只许由待转出。原始 K 线新增导致的改选单列。live.json 在首千柱四档中分别有 19、19、19、18 次既有段表改变（包括单改证据时刻），只有弱弱一档出现一次行数减少。

## 输出如何解读

- trials/comparison.json 统计逐段前缀、输出行、续接见证和逐柱重算。trials/real-rows.json、cases-rows.json 给每个终态各对的首个停步原因，进入计算时才列取柱和差额。
- trials/sensitivity.json 中的 A、B 是两案。点号后为输出，斜线分开两案。下划线为首个分支。叹号后是只改一项时输出改变的对数，含缺测和待。全路径只看末截面，数值不相加。未出现的键为零。
- strict 放宽外围相触，move 在外围不分离时沿离开方向继续，direction 去掉离开方向门槛，own 去掉末端等于实极值，record 去掉越前极值，tie 容许平价，power 去掉完整段强弱比较，equal 仅在已见 i 的终判容许柱和相等，early 推迟余量用尽的否，signed 改为有符号相抵，left 计入左端所在柱，right 删除截至右端所取最后一柱，endpoints 只看历史段端价，shorter 从 P.e 起看，ordered 删除乙进入区间非正保护。变式只作单项诊断，未作为替代规则送审。
- 随机路径用固定种子 480041，后续权重自由。真实 MACD 柱不能独立改变。试验只回答不同切法可否区分、在同一查询上能否得到相同输出。

## 复判与补充检查

[复判及试拟取舍](trials/adjudication.md)保留原判、替补及校验题缺口。公共文稿只给剔除对照后的计数。正式运行须重新选择未接触本轮内容的人。本轮同模型及共享文件系统可能带来相关错误，书面访问限制不等于物理隔离。两次读稿的写作审查与原义通过与否分开。

```sh
D=artifacts/mas/define-beichi-048
PYTHONPATH=src:$D .venv/bin/python -B "$D/trials/borders.py"
PYTHONPATH=src:$D .venv/bin/python -B "$D/trials/floors.py"
.venv/bin/python -B "$D/trials/merge_rereads.py"
../obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python "$D/pdf_check.py"
```

补查的 5 条路径保存在 trials/borders.json，另列且不提高试题通过数。分数交点独立向下取整后与上游给定的切点逐一比对，在末截面可定位的 45,157 个随机、139 个人工和 83 个实图交点上都一致。一般输入的浮点边界并无此保证，正式算法须准确比较整数柱号，特别是交点恰落在整数上时。盲审材料的校验题与留出答复不重复用于新试验。引用来自十课外的历史提案只供写作，不作为本次盲审证据。

[各条件单独改动](trials/sensitivity.md)列出三类样本每一项改变的对数。用 `.venv/bin/python -B artifacts/mas/define-beichi-048/trials/counts_check.py` 可另查卡片覆盖、复判与留出计数。等量的诊断只对末截面已见 i 的行放宽。若整套判断都改用小于等于，则只见 q 时须把“达到或超过”改成“超过”。随机末截面另有甲 12、乙 7 对恰好在 q 处相等，原规则立即否，此变式会先待。这一变式没有替代原判断。
