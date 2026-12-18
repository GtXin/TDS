"""Index, task record, run log and event log for the Chinese edition. Run once."""
import datetime
import pathlib
import shutil
from zoneinfo import ZoneInfo

R = pathlib.Path("/Users/coder/Public/EngineGit/TDS")
now = datetime.datetime.now(ZoneInfo("America/Los_Angeles"))
index = R / "docs/memo/README.md"
backup = R / "docs/memo/backups" / f"README__{now:%Y%m%d_%H%M%S_%f}.md"


def sub(path, a, b):
    t = path.read_text(encoding="utf-8")
    assert t.count(a) == 1, (path, t.count(a))
    path.write_text(t.replace(a, b), encoding="utf-8")


assert "Overview_CN" not in index.read_text(encoding="utf-8")
shutil.copy2(index, backup)
sub(index, "([PDF](memoWX_036_ChanTheoryOverview.pdf)) |",
    "([PDF](memoWX_036_ChanTheoryOverview.pdf)); [Chinese edition](memoWX_036_ChanTheoryOverview_CN.md) ([PDF](memoWX_036_ChanTheoryOverview_CN.pdf)) |")
sub(R / "mas/tasks/20261216-memo036-chan-overview.md", "- **Records:** `artifacts/mas/memo036-chan-overview/`",
    "- **Chinese edition:** `docs/memo/memoWX_036_ChanTheoryOverview_CN.md`, `.pdf` (26 pages) and sibling folder with 19 relabelled figures. The English memo is the source: change it first, then the Chinese text. Not separately reviewed.\n"
    "- **Records:** `artifacts/mas/memo036-chan-overview/`")
with (R / "artifacts/mas/memo036-chan-overview/run-log.md").open("a", encoding="utf-8") as f:
    f.write("""
## Chinese edition
- Text translated by the coordinator from the final English memo; `scripts/check_cn.py` compares citations, formulas, intervals, paths, table rows and figures section by section. About 50 cited source lines printed by `scripts/cn_phrases.py` and compared with the Chinese wording.
- Figures: `tech-visuals`, `figures_cn.py` imports the English `figures.py` and swaps only the labels; English folder checksums unchanged.
- PDF: `build_pdf.py` with Chinese mode, work folder `build_cn/`; 26 pages, all opened.
- No separate reviewer read the Chinese text.
""")
iso = now.isoformat(timespec="seconds")
with (R / "logXW.md").open("a", encoding="utf-8") as f:
    f.write(f"\n- **{iso} | Claude Code | Memo036 Chinese edition** — At the user's request, translated memo036 into Chinese: `docs/memo/memoWX_036_ChanTheoryOverview_CN.md`, its PDF (26 pages) and `docs/memo/memoWX_036_ChanTheoryOverview_CN/` (19 figures with Chinese labels, label script). "
            f"Verified: citations, formulas and numbers compared with the English memo section by section; about 50 cited source lines compared with the Chinese wording; every PDF page opened; no separate review of the Chinese text. Backed up the index to `docs/memo/backups/{backup.name}` and added the links; updated the task record and run log. The English memo is unchanged. No commit or push.\n")
print(iso)
