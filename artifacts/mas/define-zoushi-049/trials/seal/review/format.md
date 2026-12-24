# 未签字演练 · 新复核者

本轮只核对 A 案。各自独立，左右两人按协调者分派分别用 `left` 和 `right` 替换文件名里的 `<side>`。只看分配的题面、规则与本包，不查原课、其他试验、前轮答卷或评分材料，不把题面直接引作课文。

1. 先读 `intro.md`，交本目录的 `<side>-intro.csv`，表头为 `id,verdict,reason`。本页只用本页所给规则。通知协调者核分。
2. 顺读 `packet.csv` 第 1 至 59 个数据行，末行为 `L47:111-2`。列标题不算。前半段应已判 39 条。问句和编注只供理解邻句，均不判。
3. 再读 `midpoint.md`，交 `<side>-midpoint.csv`，格式同首张。通知协调者核分。
4. 从第 60 个数据行 `L47:111-3` 续读至第 118 行。交本目录的 `<side>.csv`，含前后共 91 条作者行，每行一次，顺序与题面一致。

正文与答复逐条按 `protocol.md` 第 7 步判，保留说话背景，用本轮 `frame.md`、`ground.md`、`decisions.md` 和 `candidates/A-rule.md`。未获图价的个案不自行补价。判定范围是给定同级别中枢块与类型的相容性。区分类型、分界、结束和上游归属。对说话人有疑问时仍按题面判明，另列疑问。

答卷用 UTF-8 CSV，表头为 `id,A,groundA,reasonA`。A 栏填 `swallowed`、`outside`、`conflicts`、`silent`、`follows` 或 `fits`。只由上游条件决定时 groundA 记 1，其余记 0。reasonA 给出简短中文理由，需处置的判断逐条写清原因。交卷后等协调者安排，不能修改规则。
