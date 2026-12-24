#!/bin/sh
# From TDS: sh artifacts/mas/define-buysellpoint/reproduce.sh
# Recompute the public data trial using the saved WX022 prefix certificates.
# The slower original-bar factory run is documented in inputs/README.md.
set -eu
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1
study=artifacts/mas/define-buysellpoint
python=.venv/bin/python
test -x "$python"
shasum -a 256 -c "$study/inputs/sources.sha256"
(cd "$study" && shasum -a 256 -c before-proposals.sha256 before-trials.sha256 programs.sha256)
for script in inputs/replay trials/diagnostics trials/ownership trials/compare-owners \
    trials/rerun trials/visibility_table trials/trace inputs/audit_events trials/verify \
    trials/ablation trials/simpler trials/book trials/label_replay trials/check_rewrites trials/restart trials/bounds trials/review/score trials/prices
do
    printf '\n%s\n' "$script"
    "$python" "$study/$script.py"
done
(cd "$study" && shasum -a 256 -c outputs.sha256)
