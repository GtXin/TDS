from pathlib import Path
p=Path(__file__).parent
sections='opening definition algorithm proof real tests trial gaps appendix refs'.split()
text='\n\n'.join((p/(name+'.md')).read_text().strip() for name in sections)+'\n'
(p/'memoWX_048_Chan_beichi.md').write_text(text)
