# 保管人内部交接

正式材料已在本目录 release 私下预备。仅按统筹通知依次发各步 paper，不得一次发完，禁止覆盖既发卷。draft 只供首次排版回验。不要把此目录、脚本或草卷交给审稿人。原十课中间正切在同一段内，跨批留前后两句。同课内保留正文和答复间全部提问和编注。pages.md 连排，跨页复示邻文，text.csv 每条另附 before、after。两份外观只在代号和分页上不同。卷上去掉原句编号、公开原始长度、页数总计和登记命题的出处表。可从收到的文件本身数出当批待判行数，不能由此获知母表长度。

## 此次已做

在本目录执行过 `python3 -B papers.py draft` 和 `python3 -B check_draft.py`。后者可重复运行，校验左右两侧各两批的顺序、相邻原文、644 条上下文、不同代号及空答表。内存中的虚拟字段测试不含真实题文。重复、缺失、陌生代号、非法判词、继承标志、漏理由、错题计数和重新分派条件均已测。正式材料另经 verify.py 核对。

## 已分卷

以两份冻结规则正文为准，compose.py 清除作者标签与原行号，保留原编号、约定和限制。两次单案各有一处拟句，专问被删条件，私卷另记拟句所据底本，严禁作为作者原话引用。其他题文保持原样。两侧单案次序对调，题序不同。主段每人各 635 条原句两次，另有当段插入的核查句，邻文随编排。

保管人已调用 compose.py、papers.py prepare、deliver.py stage 各一次，已保存 inputs/schedule.json、release/private-setup.json、release/paper-hashes.json，不能重置。发卷用 python3 -B deliver.py 加当前步骤名。发后用 python3 -B verify.py 核已发副本及全部私卷。每次均须收到统筹明确通知，勿读未交齐的答卷。

## 设置和评分

仅保管人读取已交齐且经删审的材料，拟定 `inputs/schedule.json`。顶层 stage 为 step6_complete，controls 按 first、second 两批排列，每批十项。项内 after 是拟紧接的作者句，source 记录改写出处，text 是改文，A、B 及 why_A、why_B 是两案各自判词和依据。两案都应有 follows、conflicts、outside 三种。逐项通读落点及上下邻句，排除近处原句复现、叙述人称跳变及数字冲突。改文混入同一连续文本，再生成左右不同代号，所以上下文也显示改文。

calibrations 下按 left、right 以及 first、second 分页，每阶段一份匿名单案，也支持两份。每份用 anonymous_rule 及 items，items 含十个不同 source、V 及 reason。去掉一条有效条件，另写入一条登记命题，分别核对一处 silent、一处 swallowed，核验其余八题无其他失真。匿名正文不要留下案名、作者、原句编号、删改痕迹或题数。正式材料要另作人工复核，程序只核结构。

1. 执行 `python3 -B papers.py prepare` 生成私下待发材料。仅在输入完整时一次性建立 release，绝不覆盖已分配的代号。正式两案本身、共同地基和题面由统筹去标识后按阶段给出，校准阶段只给该页的匿名单案和必要共同材料。
2. 每人按 first-page1、first、second-page1、second 依次处理。只交当前步骤 `release/<side>/<task>/paper/` 的副本，邻级文件不可见。校准若两份，page2 也须在对应主卷前完成。开卷与中段校准都须独立发现两处错误。失败后的替换与重读依 WX041 处理，不给审稿人原答或成绩明细。
3. 主卷交稿为 `token,A,A_inherited,A_reason,B,B_inherited,B_reason`，校准页交 `token,V,V_inherited,V_reason`。判词用规定英文，继承填 0 或 1，非 outside 和所有继承项必须有理由。另存原稿，不改代号。用 `python3 -B score.py grade <side> <task> <交稿.csv>` 逐卷验收。改句以出错句数计，同句两案都错也只算一处，多于一处该批不通过，同时保留分案错数。判词键不判继承位。校准只以两处故障是否都发现作门槛。交稿哈希供取用。
4. 双方全部通过后在 `inputs/accepted.json` 按 side、task 记录交稿哈希。执行 `python3 -B score.py compare`，自动剥离改句并恢复母表编号，核对左右各 1,270 句次序相同，另列差异、需互读项与继承异常。互读只交有关题的另一方理由，裁决留给统筹。
