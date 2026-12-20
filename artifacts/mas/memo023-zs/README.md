# Memo023 version-zero trend types (ZS023)

Groups memo022 centers into current-level trend types per memo023 001 version zero: one center is consolidation; two or more centers whose adjacent outer ranges are strictly separated in one direction form an up/down trend; overlapping outer ranges never join a trend. No recursion. The outer-range member set is a policy: default `X[s:e]` (memo022 members without the terminal segment), compared with `X[s:e+1]`, `X[s+1:e]` and the core.

Input: the same 10,060 raw 15-minute bars and memo031 four-combo completed segments as memo022; centers are recomputed with the shared memo022 scanner.

| Bi / XD | Segments | Centers (closed+open) | up/down/overlap | Up | Down | Consolidation |
|---|---:|---:|---:|---:|---:|---:|
| strong / strong | 53 | 8+0 | 1/2/4 | 0 | 2 | 4 |
| strong / weak | 57 | 8+0 | 1/2/4 | 0 | 2 | 4 |
| weak / strong | 79 | 11+1 | 2/3/6 | 0 | 3 | 6 |
| weak / weak | 89 | 14+1 | 2/5/7 | 0 | 3 | 7 |

- `results.json`: per mode, centers and full results for all four member policies.
- `validation.json`: counts per policy, segment coverage, and prefix stability (282 prefixes; 805 completed trend types, 0 revised; every prefix equals the independent reference).
- `charts/`: four-combo overview and the numbered example (also copied into the memo image folder).

Code: [scanner](../../../src/chanlab/algo/_zoushi_scan.py), [experiment](../../../experiments/zoushi023/), [tests](../../../tests/test_zoushi_scan.py) (306 directed/random tests; full suite 828 passed).

## Reproduce from repository root

```sh
PYTHONPATH=src:. uv run pytest -q tests/test_zoushi_scan.py
PYTHONPATH=src:. uv run python experiments/zoushi023/run.py
PYTHONPATH=src:. uv run --with matplotlib python experiments/zoushi023/plot.py artifacts/mas/memo023-zs/charts docs/memo/memoWX_023_Chan_zoushi
```
