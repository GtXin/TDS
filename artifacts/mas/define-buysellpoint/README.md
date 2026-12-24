# WX050　买卖点试跑记录

2026 年 12 月 24 日。按 [WX041 第 005 节](../../../docs/memo/memoWX_041_howToDefineAConcept.md) 选十课，各步只演练一遍，不签署。两案均未过第七步。不能把第八步的练习当成过关，也不能由两份程序给出相同答复便决定哪一种读法对。一页[试跑单](sheet.md)（[PDF](sheet.pdf)）列出取舍与待裁项。完整例子见[研究提案](../../../docs/memo/memoWX_050_Chan_buysellpoint.md)和[排印本](../../../docs/memo/memoWX_050_Chan_buysellpoint.pdf)。

## 八步留下的材料

|步|做了什么|原件和结果|
|---|---|---|
|1|把买卖点当作结构中的一个位置，指定级别、分解、所依转折或中枢后逐类逐向问。统筹代拟范围和事实口径，未代裁判签字。|[范围](frame.md)、[上游](ground.md)、[题面](query.md)、[删例手册](protocol.md)|
|2|第 17、42、45 课按程序保留。另读 18、20、21、53、61、101，保管人抽中 14 并移出其问答、附图及别课重句。两名读者各读公开材料及图，合并异读，改正署名。|[抽课与切分](coverage.md)、[原课来源](sources.tsv)、[首表](sentences.csv)、[声部](voices.md)、[署名复核](attribution.md)、[公开母表](public.csv)。最终按 500 句正文、770 句答复审，480 句提问、164 句编注作语境。53 处图位，47 份不同图。|
|3|按义分开均线法、交易动作、借称、跨级关系与本题的结构位置。原读分歧与最后归类分存。|[两本原稿](reading/join.md)、[合读表](reading/joined.csv)、[义项](senses.md)、[731 张作者卡](cards.csv)|
|4|在提案前列题和主张。保留无价图和层级不明的例子，未替原课补造行情。|[命题](claims.md)、[代拟取舍](decisions.md)、[题集](cases.csv)、[328 句去向](case-trace.csv)、[两册 41 和 33 组](trials/casebook.md)。其中 21 句由程序题直接引用。另核 107 题次，无权更改冻结题。|
|5|两位提案者各自写定义和检验步骤。甲取首次成功，乙从成枢后按方向记首次合格离开。第二类采用的转折依据、取极值或取末端也有别。|[甲规则](candidates/A-rule.md)、[甲步骤](candidates/A-test.md)、[乙规则](candidates/B-rule.md)、[乙步骤](candidates/B-test.md)|
|6|第三人查依赖、概念、删条及更短的算法。两案都只能在给定事实的范围内试。|[六问](candidates/cut.md)、[简式待核项](trials/simpler.md)、[条件组合](trials/shorter.json)、[删换对照](trials/effects.csv)、[所用例子](trials/witnesses.json)|
|7|两席互审原文，两席各写一份程序。每案 55 个有明确对照的问项只合 54。H74a 同列归属不合，另换左端的 H74c 不能替它。|[原文对照](trials/text/checks/report.md)、[未决 59 项](trials/text/checks/pending.csv)、[数据](trials/data.md)、[逐题回答](trials/outcomes.csv)、[逐根复算](inputs/README.md)|
|8|只取编号条文较少的甲作演练。一位新人复述并手判五题。另两位新人按原文审查规则读留卷。|[复述、手判与题底](trials/review/report.md)。第 3、4 题须另给阶段才能断言二卖。[第 14 课留卷](trials/seal/checks/report.md)共 198 句作者文字，日评 30 句、回复栏 168 句。196 句同判，其中双方都判题外 179 句。另 2 句只计数。无新增冲突。|

## 先裁哪几处

[九个待裁问题](trials/referee.md)按题列出 59 个未决句案，各一次。可从复判号查双方的理由，再从题号看两案实际给出的答案。

- 同列从哪里接起。第 61 课指认 71 和 74 的归属。按 WX022 从确认段重启时，69 早了一段。把起点移到终段，可以恢复例中的两项指认，也会改变别处已有的归属。[两种接续的对照](trials/restart.json)。
- 触边、四段和首次要分开。第 54 课另作旁证，不计入十课。第 101 课把第三类与中枢破坏相联。若保留五段和 WX022 的结束条件，四段的结束便没有第三类点。只改等号解决不了这个冲突。第 20 课用同向两段求界还涉及段内实高低。[取界对照](trials/bounds.json)。
- 转折、阶段和背驰能否由同一列独立产生。把几项事实直接给齐可判一、二类，不能证明这些事实由该段链生成。若坚持一个末枢、一次结束，WX024 的结束方向会排除第 21 课的一种二三重合读法。若只从本级背驰推出第一类，还须处理阶段和位置。[互审仍异的八项](trials/text/checks/split.csv)。
- 何时可报待定。段链续接可取有限小数。若另限整格，离开末价与边界只差一格时，任何回试都会至少触边。[两份程序的逐项重算](trials/prices.json)。这项限制不追加入原题。

## 可复核的范围

同一模型的空上下文角色依路径分工。工作区共用，没有操作系统级隔离，同源模型也可能共享错误。除保管人外，没有向试跑角色交付留卷原件或控制答案。主要分工为两位读者、两位提案者、一位删验者、两位原文审查者、两位程序审查者、一位新读者、两位留卷审查者。试封前的留卷与控制题答案由保管人另存。统筹只编审公开材料、数据复算及成文，不行裁决权。技术文稿另按[写作记录](writing/run-log.md)审阅。正式试验不得将这十课再当新抽签，除保管人和裁判外须换人。Sid 与 KWX 尚未裁定题域、例外、上游及冲突。若正式试验也遇到两案均未过关，须由该次提案者修订后回第六步。

## 复核入口

在 TDS 根目录执行。仓库 Python 使用 3.11，排版及 PDF 校对用技术写作环境。前三个命令只读公开证据，分别核底稿、表内数据与交付文件。第四个重跑数据试验，会覆盖本试验的同名计算输出，末尾逐件与交付哈希对比。原始 K 线、读卡、题目、程序原稿和两份答卷都不改。

```sh
.venv/bin/python artifacts/mas/define-buysellpoint/checks.py
.venv/bin/python artifacts/mas/define-buysellpoint/check_tables.py
../obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python artifacts/mas/define-buysellpoint/check_pdf.py --published
sh artifacts/mas/define-buysellpoint/reproduce.sh
```

[前置 48 项](before-proposals.sha256)、[二次 9 项](before-trials.sha256)、[两份程序与说明](programs.sha256)、[数据源及代码版本](inputs/sources.sha256)、[输出对照](outputs.sha256)。复跑用已存的逐段证据，完整的原始构造见[数据准备](inputs/README.md)。文中原始行从 0 数，截长从 1 数，行情时刻为 UTC。固定段前缀的单调性不能移到逐根重选线段的结果上。
