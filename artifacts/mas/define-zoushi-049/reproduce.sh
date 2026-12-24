#!/bin/sh
# Run from the TDS root with the workspace Python 3.11 environment.
set -eu
d=artifacts/mas/define-zoushi-049
export PYTHONPATH=src
(cd "$d" && shasum -a 256 -c before-proposals.sha256)
for job in paths trials/partition trials/cuts trials/bound trials/ground043 trials/six trials/outer trials/extra trials/compare trials/variations trials/interior trials/witness trials/witness_b trials/simple trials/counts; do
    .venv/bin/python -B "$d/$job.py"
done
