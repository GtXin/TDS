# WX049　从确认段重找下一枢

[图稿](../images/bridge.png) · [阅读预览](bridge-preview.png) · [绘图脚本](../bridge.py) · [样例 T](../../trials/followup/examples.json) · [构造出处第 5 节](../../candidates/cut.md)

按点号等距画 14 段，构造价每单位 3.9 mm。三条绿色带横跨 X0–X3、X5–X8、X9–X12，核心依次为 [1, 3]、[12, 13]、[5, 6]。X4 从 10 到 7，X4 至 X6 的下界最大值 12 超过上界最小值 10，B 从 X5 起。X9 从 5 到 6，X9 至 X11 共同覆盖 [5, 6]，C 从 X9 起。

复算首三段交集和首次离开确认均与 T 一致。含离开段的包络为 [0, 10]、[5, 14]、[3, 6]，相邻两对分别交于 [5, 10] 和 [5, 6]。图中 X4 所走的 [7, 10] 只占第一处交集的一部分。图示仅核对这个构造例，一般结论另需证明。

成图 2400 × 1110 像素，381 dpi，160 × 74 mm。首版端价 10 与文字相挤，已移开。两次核心上边采样落在引线或折线上，改取无遮挡处。定稿 41 个文字框、15 个端点、14 个段中点及 9 个核心带像素检查通过。另从 PNG 复查全体端点和每段四分之一、中点、四分之三的位置及颜色。原图及 605 × 280 预览均已目检，未见文字遮挡。两次定稿出图与预览的 SHA-256 各自相同，原五图校验通过。正式 PDF 合版由协调者另查。

在 TDS 根目录以本机微软雅黑复现。

```sh
D=artifacts/mas/define-zoushi-049/writing
../obisidianCodex2MD/multi-agent-system/temp/tech-writing/venv/bin/python -B "$D/bridge.py" --preview
.venv/bin/ruff check --no-cache "$D/bridge.py"
.venv/bin/ruff format --check --no-cache "$D/bridge.py"
shasum -a 256 -c "$D/qa/figures.sha256"
shasum -a 256 "$D/images/bridge.png"
```

成图 SHA-256 为 `d66e586cb99d505bed4f8df21ede240c1550ee57cc1814ed0fbc5743dba7f461`。
