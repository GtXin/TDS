"""Rebuild WX049 numeric and review summaries in a temporary directory.

Run from TDS with .venv/bin/python -B artifacts/mas/define-zoushi-049/trials/recheck.py.
The checked material and held-out replies are never rewritten. This reproduces
the tally from submitted reviews, not the human or agent reading of a lesson.
"""

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

D = Path(__file__).resolve().parents[1]
TDS = D.parents[2]
R = D.relative_to(TDS)
programs = [
    "paths.py",
    "fixture.py",
    "trials/*.py",
    "trials/review/diff.py",
    "trials/followup/*.py",
    "reproduce.sh",
]
inputs = ["before-proposals.sha256", "open.csv", "trials/followup/annotations.txt"]
inputs.extend(
    s.split()[1] for s in (D / "before-proposals.sha256").read_text().splitlines()
)
inputs.extend(
    "trials/review/" + k + ending + ".csv"
    for k in ("left", "right")
    for ending in ("", "-again")
)
outputs = sorted(p.relative_to(D) for p in (D / "trials").glob("*.json"))
outputs.extend(
    Path("trials/review") / (prefix + n)
    for prefix in ("", "after-")
    for n in ["joined.csv", "actions.csv", "reread.csv", "summary.json"]
)
outputs.extend(
    Path("trials/followup") / n
    for n in ["cards.csv", "examples.json", "neighbors.json", "referee.csv"]
)
assert len(outputs) == 25


def stage(src, dst):
    dst.parent.mkdir(exist_ok=True, parents=True)
    shutil.copyfile(src, dst)


def main():
    (D / "build").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="recheck-", dir=D / "build") as folder:
        base = Path(folder)
        for subdir in ("src", ".venv"):
            (base / subdir).symlink_to(TDS / subdir, target_is_directory=True)
        dest = base / R
        for pattern in programs + inputs:
            paths = list(D.glob(pattern))
            assert paths, pattern
            for p in paths:
                stage(p, dest / p.relative_to(D))
        for k in (
            "inputs/real.json",
            "trials/data/from_rule.py",
            "trials/data/from_test.py",
        ):
            rel = Path("define-zhongshu-043") / k
            stage(D.parent / rel, dest.parent / rel)
        assert all(not (dest / p).exists() for p in outputs)
        jobs = [["sh", str(R / "reproduce.sh")]]
        for script, args in [
            ("review/diff", []),
            ("review/diff", ["after"]),
            ("followup/replay", []),
            ("followup/neighbors", []),
            ("followup/referee", []),
        ]:
            jobs.append(
                [sys.executable, "-B", str(R / "trials" / (script + ".py")), *args]
            )
        env = {**os.environ, "PYTHONPATH": "src", "PYTHONDONTWRITEBYTECODE": "1"}
        env.pop("PYTHONOPTIMIZE", None)
        for job in jobs:
            print(">", " ".join(job), flush=True)
            subprocess.run(
                job, cwd=base, env=env, check=True, stdout=subprocess.DEVNULL
            )
        for p in outputs:
            got = (dest / p).read_bytes()
            if got != (D / p).read_bytes():
                raise ValueError(f"Replay differs for {p}")
            print(hashlib.sha256(got).hexdigest(), p)
        print(len(outputs), "outputs identical, no previous results used as inputs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are checked.")
    main()
