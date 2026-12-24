"""Write the four real segment lists with positions, for drawing. Usage: PYTHONPATH=src:. .venv/bin/python export_segments.py"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
from real import MODES, load  # noqa: E402

out = {m: [[s.start_x, s.end_x, s.start_price, s.end_price, s.low, s.high, s.start_time.isoformat()] for s in load(m)] for m in MODES}
(HERE / "trials/real_segments.json").write_text(json.dumps(out))
print({m: len(v) for m, v in out.items()})
