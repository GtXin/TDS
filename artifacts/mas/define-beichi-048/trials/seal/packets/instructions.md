# 封存练习

独立完成，只评甲案。每页采用 UTF-8，字段为 token、voice、text。按出现次序阅读。判词为 outside、fits、follows、conflicts、silent 或 swallowed。具体规则按文中给定的优先次序执行。

1. 先读 check1.csv 的两条 editor 指示，仅用该页练习规则判断十条 body。保存 check1.csv，字段为 token,verdict,reason。
2. 对 part1.csv 的前 30 条数据逐句读到 78afedace9 为止，表头不计。只判 reply，参考前后文。
3. 暂停，按第 1 步的方法完成 check2.csv，使用第二页自己的规则。
4. 从第 31 条数据继续，读至末尾。chart.gif 在 52e2dec7e3 之后。整包合并为一份 part1.csv，按原序提交全部 58 条 reply 的 token,candidate,verdict,inherited,reason，candidate 填 A，inherited 填 0 或 1。每题给简短理由。结果写入指定独立目录。
