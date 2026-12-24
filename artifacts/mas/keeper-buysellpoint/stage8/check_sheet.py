"""Read-only one-page layout and linked evidence check for the keeper's Markdown sheet."""
import re,html,csv
from pathlib import Path
import pymupdf
D=Path(__file__).resolve().parents[2]/'define-buysellpoint'
sheet=(D/'sheet.md').read_text()
links=re.findall(r'\]\(([^)]+)\)',sheet)
assert links and all((D/name).is_file() for name in links)
def formatted(text):
    text=html.escape(text)
    text=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"<span>\1</span>",text)
    return re.sub(r"\*\*([^*]+)\*\*",r"<b>\1</b>",text)
body=[]
for group in sheet.split("\n\n"):
    if group.startswith("# "):
        body.append("<h1>"+formatted(group[2:])+"</h1>")
    elif group.startswith("|"):
        body.append("<table>")
        for i,line in enumerate(group.splitlines()):
            if i==1:
                continue
            tag="th" if i==0 else "td"
            body.append("<tr>"+"".join("<"+tag+">"+formatted(c)+"</"+tag+">" for c in line.strip("|").split("|"))+"</tr>")
        body.append("</table>")
    else:
        body.append("<p>"+formatted(group)+"</p>")
css="""body {font-family: sans-serif; font-size: 10.5pt; line-height: 1.35; margin:0}
p {margin: 6pt 0;} table { border-spacing: 0; width: 100%;} td,th {padding: 2pt; border-bottom: .3pt solid #999;}
th:first-child,td:first-child { width: 25%; } h1 { font-size: 15pt; margin: 0 0 6pt;} span { color: #214768;}"""
box=pymupdf.paper_rect("a4")+(42,42,-42,-42)
story=pymupdf.Story(html="".join(body),user_css=css)
more,filled=story.place(box)
print("A4 10.5pt, 42pt margins",filled,"room",box,"fits 1 page",not more,"links",len(links))
assert not more
def rows(name):
    with (D/name).open() as f:return list(csv.DictReader(f))
assert len(rows('trials/text/checks/comparison.csv'))==2540
assert len(rows('trials/text/checks/pending.csv'))==59
assert len(rows('trials/text/checks/inherited-pending.csv'))==18
s=rows('trials/seal/checks/comparison.csv')
assert len(s)==198 and sum(r['left']!=r['right'] for r in s)==2
data=rows('trials/outcomes.csv')
for cand in ('A','B'):
    assert sum(r['rank'] in ('anchors','owner','check') for r in data)==55
    assert [r['case'] for r in data if r['rank'] in ('anchors','owner','check') and r['comparison']!=r[cand]]==['H74a']
