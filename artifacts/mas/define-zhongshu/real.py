"""Run both candidates and memo 022 on the four real segment lists. Usage: PYTHONPATH=src:. .venv/bin/python real.py"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from rules import candidate_1, candidate_2  # noqa: E402

from chanlab.algo._zhongshu_input import project_xianduans  # noqa: E402
from chanlab.algo._zhongshu_scan import scan_zhongshus  # noqa: E402
from chanlab.algo.chan_table import ChanTable  # noqa: E402

INPUT = pathlib.Path("artifacts/mas/xianduan-family/run031/full")
MODES = ("bi-strong_xd-strong", "bi-strong_xd-weak", "bi-weak_xd-strong", "bi-weak_xd-weak")


def load(mode):
    table = ChanTable.read_csv(INPUT / mode / "table.csv", INPUT / mode / "context.csv")
    return project_xianduans(table.feature_series[mode], mode)


if __name__ == "__main__":
    out = {}
    for mode in MODES:
        segs = load(mode)
        p = [(s.start_price, s.end_price, s.low, s.high) for s in segs]
        rows = {"022": [(z.start, z.terminal, z.confirmation, z.low, z.high) for z in scan_zhongshus(segs).centers],
                "C1": [(z["first"], z["leave"], z["ret"], z["zd"], z["zg"]) for z in candidate_1(p)],
                "C2": [(z["first"], z["leave"], z["ret"], z["zd"], z["zg"]) for z in candidate_2(p)]}
        out[mode] = rows
        spill = sum(s.low < min(s.start_price, s.end_price) or s.high > max(s.start_price, s.end_price) for s in segs)
        print(f"\n{mode}: {len(p)} segments, {spill} with an extreme inside")
        for name, r in rows.items():
            print(f"  {name:3} {len(r):2} centers:", " ".join(f"{a}-{b}/{c}[{d:g},{e:g}]" for a, b, c, d, e in r))
    pathlib.Path("artifacts/mas/define-zhongshu/trials").mkdir(exist_ok=True)
    pathlib.Path("artifacts/mas/define-zhongshu/trials/real_candidates.json").write_text(json.dumps(out, indent=1))
