"""PDF page, reference destination and raster integrity. Use the existing tech-writing runtime."""
import hashlib,re,sys
from pathlib import Path
import pymupdf
r=Path(__file__).resolve().parent
memo=r.parents[2]/'docs/memo'
where=r/'writing' if '--draft' in sys.argv else memo
stem='memoWX_048_Chan_beichi'
with pymupdf.open(where/(stem+'.pdf')) as doc:
    assert len(doc)==10
    files=set()
    imgs=[]
    for k,page in enumerate(doc,1):
        assert len(page.get_text())>400
        assert '�' not in page.get_text()
        assert all(b[0]>=35 and b[2]<page.rect.width-35 for b in page.get_text('blocks'))
        files.update(x['file'] for x in page.get_links())
        if page.get_images(): imgs.append((k,len(page.get_images())))
        preview=r/'build/pages'/('page-%03d.png'%k)
        assert preview.read_bytes()==page.get_pixmap(matrix=pymupdf.Matrix(1.24,1.24)).tobytes('png')
    assert imgs==[(1,2),(4,1),(6,1),(9,1)],imgs
    expected=set(re.findall(r'\]\(([^)]+)\)',(where/(stem+'.md')).read_text().split('## References')[1]))
    assert files==expected,(files-expected,expected-files)
    assert len(files)==30 and all((memo/x).exists() for x in files)
print('Ten PDF pages checked. All 30 targets, 5 images, bounding boxes and saved previews verified.')
