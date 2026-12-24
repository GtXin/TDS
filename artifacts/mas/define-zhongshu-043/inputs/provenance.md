# Fixed paths for the memo022 chart

From the repository root, run with Python 3.11 and assertions enabled.

```sh
PYTHONPATH=src .venv/bin/python -B artifacts/mas/define-zhongshu-043/inputs/extract.py
```

`real.json` stores four views of **one** 15-minute `dce:KQ.m@m` snapshot. Each row is `[start_price, end_price, low, high]` in completed segment order. Low and high include all member Bi endpoints. Segment indices and Bi indices start at zero. Bi slices include the first index and exclude the last. The unconfirmed tail is excluded.

| Bi/XD | All Bi | Covered Bi slice | Completed XD | XD indices with a Bi price outside the two XD endpoints |
|---|---:|---|---:|---|
| strong/strong | 480 | [1, 460) | 53 | 0, 12, 38 |
| strong/weak | 480 | [1, 460) | 57 | 0, 14, 20, 40 |
| weak/strong | 682 | [1, 654) | 79 | 0, 20, 26, 47, 49 |
| weak/weak | 682 | [2, 663) | 89 | 0, 1, 20, 21, 29, 52, 55, 67 |

## Checks performed

1. Verified the original CSV against `references/proj009data/provenance.json`. Its recorded upstream revision is `0c5f5125983c09b43394a6e9b2a48152866bb05c`. Compared all 10,060 rows with `samples/chan_table/` by symbol, period, UTC timestamp, epoch and OHLCV. Verified both sample file hashes and all eight memo031 table/context file hashes against `artifacts/mas/memo022-zs/baseline-hashes.json`.
2. Rebuilt the sample through the shared implementations with UP initialization, memo019 fractals, memo029 Bi and memo030-E XD. Matched the raw bars, 6,200 merged bars, 3,027 fractals, Bi, completed XD and candidate tails against the four snapshots in `artifacts/mas/xianduan-family/run031/full/bi-<mode>_xd-<mode>/`. Verified every fractal price at its raw anchor and every raw chart point and fractal against `artifacts/mas/memo022-zs/chart-source.json`.
3. Applied `project_xianduans` with each context CSV's SHA-256 as its snapshot ID. For all 278 XD, checked confirmation, ordered membership, continuity in Bi indices, raw anchor, time and price, direction alternation and all member Bi extrema. All Bi coordinates and full segment records matched the `pens` and `segments` fields of `artifacts/mas/memo022-zs/results.json`. No center labels enter this extraction.

The run used Python 3.11.16 and repository code at `854470191f920a2c95720fdfe9e6f0eff6ca87ff`. Two table modules differ from the memo022 source hash list, `src/chanlab/algo/chan_table.py` and `src/chanlab/data/feature_table.py`. The input projection matches its recorded hash. The full replay verifies the frozen paths with the shared implementation. It provides no independent test of the upstream recognition rules.

## SHA-256

| Repository path | Hash |
|---|---|
| `references/proj009data/dce-kqm-m-15m.csv` | `fc2e6a5c711b6a81cd78583896087e0d5b2d07097f55135cdb480b786a124e2d` |
| `artifacts/mas/memo022-zs/baseline-hashes.json` | `0ab429f5752c1e31b2f85cbe2715995116fc5c0fb000d42e4d2625f9bbf473fb` |
| `artifacts/mas/memo022-zs/chart-source.json` | `2231ec1fc466e10aab7029298cc15400d6966adbb728ff26672d2d9fac988210` |
| `artifacts/mas/memo022-zs/results.json` | `8663912d78e927893103be08d7cb9bbe6feedc1293d13ac941f6ae47e54fda9e` |
| `src/chanlab/algo/_zhongshu_input.py` | `f9468ba6f844d220e87a28e5d777394dda4e700c93b3185c6cdd6746b686ebbe` |
| `artifacts/mas/define-zhongshu-043/inputs/extract.py` | `90f08be9467843ed8cb5ad761324f1114b404b426a8bf1e97aaeedbe372e2b61` |
| `artifacts/mas/define-zhongshu-043/inputs/real.json` | `4302d14bb7d84fceb30f86b6e847adfaa053617fc1efe6c661fa66794aae1832` |
