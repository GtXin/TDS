# KWX 005 — 缠论概念范式

## 000 — 背景

首批从包含处理扩展到买卖点，以八份临时稿和范式安排006–013的讨论与成稿。[1] 014–016 补充区间套、力度、小转大。022–025 补充级别与递归、走势必完美、走势分解与组合、多级别联立，共协调十五篇概念稿。

## 001 — 共用原则

各篇将定义和算法分开写，并标明缠论原文、CC 的实现选择和 KWX 的决定。014–016先整理讨论稿，定义和项目算法逐项确认后写定。022–025 先写 §001 定义草案，§002–005 及附录留待补充。

## 002 — 概念与范式

| 概念 | 范式 | 研究底稿 | 正式稿 |
|---|---|---|---|
| S1 包含处理／合并K线 | [包含范式](memoKWX_005_batchConcept1to11/S1_Chan_mergedkline.md) | [临时003](memoKWX_temp_003_Chan_mergedkline.md) | [006 包含处理／合并K线](memoKWX_006_Chan_mergedkline.md) |
| S2 分型 | [分型范式](memoKWX_005_batchConcept1to11/S2_Chan_fenxing.md) | [临时004](memoKWX_temp_004_Chan_fenxing.md) | [007 分型](memoKWX_007_Chan_fenxing.md) |
| S3 笔 | [笔范式](memoKWX_005_batchConcept1to11/S3_Chan_bi.md) | [临时005](memoKWX_temp_005_Chan_bi.md) | [008 笔](memoKWX_008_Chan_bi.md) |
| S4 线段 | [线段范式](memoKWX_005_batchConcept1to11/S4_Chan_xianduan.md) | [临时006](memoKWX_temp_006_Chan_xianduan.md) | [009 线段](memoKWX_009_Chan_xianduan.md) |
| S5 中枢 | [中枢范式](memoKWX_005_batchConcept1to11/S5_Chan_zhongshu.md) | [临时007](memoKWX_temp_007_Chan_zhongshu.md) | [010 中枢](memoKWX_010_Chan_zhongshu.md) |
| S6 走势 | [走势范式](memoKWX_005_batchConcept1to11/S6_Chan_zoushi.md) | [临时008](memoKWX_temp_008_Chan_zoushi.md) | [011 走势](memoKWX_011_Chan_zoushi.md) |
| S7 背驰 | [背驰范式](memoKWX_005_batchConcept1to11/S7_Chan_beichi.md) | [临时009](memoKWX_temp_009_Chan_beichi.md) | [012 背驰](memoKWX_012_Chan_beichi.md) |
| S8 买卖点 | [买卖点范式](memoKWX_005_batchConcept1to11/S8_Chan_buysellpoint.md) | [临时010](memoKWX_temp_010_Chan_buysellpoint.md) | [013 买卖点](memoKWX_013_Chan_buysellpoint.md) |
| S9 区间套 | 沿用003节共用结构 | 本次原文与源码整理，见014附录 | [014 区间套](memoKWX_014_Chan_intervalNesting.md) |
| S10 力度 | 沿用003节共用结构 | 本次原文与源码整理，见015附录 | [015 力度](memoKWX_015_Chan_strength.md) |
| S11 小转大 | 沿用003节共用结构 | 本次原文与源码整理，见016附录 | [016 小转大](memoKWX_016_Chan_smallToLarge.md) |
| S12 级别与递归 | 沿用003节共用结构 | 原文出处见022文末 | [022 级别与递归（定义草案）](memoKWX_022_Chan_级别与递归.md) |
| S13 走势必完美 | 沿用003节共用结构 | 原文出处见023文末 | [023 走势必完美（定义草案）](memoKWX_023_Chan_走势必完美.md) |
| S14 走势分解与组合 | 沿用003节共用结构 | 原文出处见024文末 | [024 走势分解与组合（定义草案）](memoKWX_024_Chan_走势分解与组合.md) |
| S15 多级别联立 | 沿用003节共用结构 | 原文出处见025文末 | [025 多级别联立（定义草案）](memoKWX_025_Chan_多级别联立.md) |

## 003 — 成稿安排

各篇沿用 WX014 的章节次序，统一使用 000 范围、001 定义（是什么）、002 算法（怎么做）、003 原理（为什么）、004 其他说明、005 待确认事项。[2]

002.a–d 依次为算法树、逻辑演示、辅助函数和伪代码，展开方式参照 WX015。文末依次为附录 A 缠论原文与原图、附录 B CC 源码与实现核对和 References。未决规则只列待确认问题，证据缺口注明所查范围。[3]

首次成稿逐篇核对范式、底稿、[本地缠论原文](../../references/chan_theory/)及 `D:/Codex/CC` 的实际源码，注明出处、版本和已读范围。交叉复核或回原件重复核验条件、例外、修订、正反例和篇间依赖，发现遗漏后补齐并复验。[4]

首批八篇使用006–013，区间套、力度和小转大依次使用014、015、016。新增四篇使用022–025。各篇按 `memoKWX_<三位编号>_Chan_<概念后缀>.md` 命名，014–016 和 022–025 沿用本节结构。先核对索引、文件和同名目录，遇到占用先确认处理方式。图片放各篇同名目录。按本节逐篇核对章节标题文字、括注和顺序，以及正文、出处和链接。修改既有稿前先备份，验收后更新索引及上表。批次登记与中断接续见[任务记录](../../mas/tasks/20261111-kwx005-invocation.md#批次登记与接续)。[5]

## References

[1] [WX018 — 概念2–8批量处理](memoWX_018_batchConcept2to8.md)，000–003。

[2] [WX014 — 缠论公理语法](memoWX_014_ChanAxiomSyntax.md)，000–005、附录 A/B。

[3] [WX015 — 缠论合并K线](memoWX_015_Chan_mergedkline.md)，002.a–002.d。

[4] [WX016 — 缠论原文与代码研究](memoWX_016_Skill_chan_source_code_study.md)。

[5] [WX006 — Memo 写作指南](memoWX_006_memoWritingGuide.md)，命名、索引、备份与配图。
