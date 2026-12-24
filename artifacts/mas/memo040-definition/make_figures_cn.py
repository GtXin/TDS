"""Draw the Chinese figures of memo 040: runs make_figures.py with translated labels, same data and checks."""
import pathlib

P = pathlib.Path(__file__).resolve().parent / "make_figures.py"
s = P.read_text(encoding="utf-8")
LABELS = {
    "First reader: a center at 10": "第一位读者：10处有中枢",
    "Second reader: no center": "第二位读者：没有中枢",
    "Four strokes": "四笔",
    "Two strokes": "两笔",
    "merged bar, fractal, stroke, segment": "合并K线、分型、笔、线段",
    "center, one level": "本级中枢",
    "movement type, one level": "本级走势类型",
    "defined, several choices still open": "已有定义，几项选择待定",
    "divergence": "背驰",
    "proposed, strength provisional": "提议中，力度量法暂定",
    "buy and sell points": "买卖点",
    "defined in KWX 013 only": "仅KWX013有定义",
    "center, higher levels": "更高级别的中枢",
    "defined in KWX 010, draft in KWX 022": "KWX010有定义，KWX022有草案",
    "upgrade": "升级",
    "not defined in TDS": "TDS没有定义",
    "Idea": "用意",
    "what the term is for,\\nclear cases in and out": "术语用来做什么，\\n明显算与不算的情形",
    "Rule": "规则",
    "the condition that decides\\nwhat falls under the term": "判定什么属于\\n这个术语的条件",
    "Test": "检验",
    "a finite procedure\\non the bars that exist": "用现有K线执行的\\n有限步骤",
    "faithful": "忠实",
    "tested by cases,\\nnever proved": "用案例检验，\\n无法证明",
    "correct": "正确",
    "can be proved": "可以证明",
    "Ground: terms that are primitive or already defined": "根基：基本项，或前面已定义的术语",
    "a center, 10 to 14": "中枢，10到14",
    "a center at the price 10": "中枢，只有价格10",
    "no center": "没有中枢",
    "Has it ended: not yet": "是否结束：尚未判定",
    "Has it ended: yes": "是否结束：是",
    "Upgrade left out: reaches a base": "不写升级：落到起点",
    "Upgrade written in: a circle": "写进升级：形成循环",
    "completed segments": "已完成的线段",
    "completed movement, level 1": "已完成的1级走势",
    "defined by what\\nit becomes": "用将来变成的\\n东西来定义",
    "built from\\nits pieces": "由各部分\\n构成",
    "segments: 27": "线段：27",
    "level {level}: {count}": "{level}级：{count}",
    "Top fractal": "顶分型",
    "Bottom fractal": "底分型",
    "One center": "一个中枢",
    "Two centers, rising": "两个中枢，依次上移",
    "One center, 15 to 20, still going": "一个中枢，15到20，仍在延续",
    "Three groups that share 14.5 to 19.5": "三组，共有14.5到19.5",
}
for a, z in LABELS.items():
    assert s.count(f'"{a}"') == 1, (s.count(f'"{a}"'), a)
    s = s.replace(f'"{a}"', f'"{z}"')
for a, z, n in (('"defined and implemented"', '"已有定义和实现"', 2), ('"center, level 1"', '"1级中枢"', 2),
                ('"center, level 2"', '"2级中枢"', 2), ('set_ylabel("price"', 'set_ylabel("价格"', None),
                ('memoWX_040_definitionAboutDefinition"', 'memoWX_040_definitionAboutDefinition_CN"', 1),
                ('["Arial", "DejaVu Sans"]', '["Arial", "Hiragino Sans GB", "Arial Unicode MS"]', 1)):
    assert s.count(a) == n or (n is None and s.count(a) > 5), (s.count(a), a)
    s = s.replace(a, z)
exec(compile(s, str(P), "exec"), {"__file__": str(P), "__name__": "__main__"})
