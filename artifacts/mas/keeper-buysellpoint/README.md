# 保管人工作底稿

封包独立于公开目录。第 14 课第 78 行起的排版切分在 sealed.csv，图片清单在 sealed_charts.txt。copies.csv 是另两处重复的短句。overlap.tsv 中有一处封存句复述本课先前正文，保留上下文，开封时不计为新证据。句表中的 reply 同时包括作者的日评、补述及问中引答，不能把句数或行数当成答疑次数。

从本次抽签时的仓库根目录依次执行以下命令。compare 会刷新抽签时的备忘录清单，extract 会重写公开句表，后续轮次请在独立副本核验。

```sh
K=artifacts/mas/keeper-buysellpoint
python3 -B "$K/draw.py"
python3 -B "$K/compare.py"
python3 -B "$K/extract.py"
python3 -B "$K/audit.py"
```

首签合格。active_memos.tsv 固定核对的文档版本。matches.tsv 保留前六签八字重合初筛，只有首签需要判断。第 14 课的实际引用在 WX046，位置为 43 和 45 行正文。八字以上的答复重合只有通用术语和常见表达，最长十字的两处在 KWX012 第 117 行与 WX024 第 192 行，所引作者段落均另有所出。short_matches.tsv 复查全部答问整句，没有命中。对公开文本再逐对检查整句相等、包含与十二字共同片段。封存图片与公开图片没有内容哈希重合。原书中转引的多层问答按排版、人称、复现原句拆分，局限见公开覆盖说明。

早期输入元数据附着正文导致片段核验中止，改为在时间戳处分段后逐条检查并通过。尺寸核对用系统 sips。审查记录见 audit.txt 和 dimensions.txt。
