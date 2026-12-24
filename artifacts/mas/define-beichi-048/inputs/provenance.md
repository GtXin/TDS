# WX048 实图输入

[real.json](real.json) 记录同一份 CC 豆粕 15 分钟样本在四组笔／线段参数下的结果。每组各有 10,060 根原始 K 线，四组共享行情。文件不含背驰标签。

## 来源与重建

- [原始快照](../../../../references/proj009data/dce-kqm-m-15m.csv)与[来源记录](../../../../references/proj009data/provenance.json)保留项目 proj009 的版本及 SHA-256。品种为 `dce:KQ.m@m`，首末 UTC 标签为 2024-10-28 05:45 和 2026-08-19 06:45。[样本说明](../../../../samples/chan_table/README.md)尚未确认这些标签是否表示每根 K 线的开盘时刻。
- 用 [WX022 校验清单](../../memo022-zs/baseline-hashes.json)核对 ChanTable 样本及[四份 WX031 快照](../../xianduan-family/run031/full/)的表和上下文。逐行比对原始行情、样本和各快照，核对 [WX022 图源](../../memo022-zs/chart-source.json)中的原始序号、UTC、OHLC 和 3,027 个分型。
- 从已保存的 WX031 路线重新[投影](../../../../src/chanlab/algo/_zhongshu_input.py)已确认线段，排除候选尾段。用[共享 WX022 扫描器](../../../../src/chanlab/algo/_zhongshu_scan.py)重算中枢，再用[共享 WX023 扫描器](../../../../src/chanlab/algo/_zoushi_scan.py)取 `before_terminal` 外围。上游选路沿用固定快照，新增 K 线后可能改选。本次没有重跑上游选路或逐根回测。

在仓库根目录用 Python 3.11.16 执行下列命令。第一条重建文件，第二条只复算并逐字节核对。脚本会拒绝关闭断言的运行方式。

```sh
PYTHONPATH=src:. .venv/bin/python -B artifacts/mas/define-beichi-048/inputs/extract.py
PYTHONPATH=src:. .venv/bin/python -B artifacts/mas/define-beichi-048/inputs/extract.py --check
```

## 字段与时序

顶层对象的四个键见下表，斜线前为笔，后为线段。每个值仅含以下三个数组，各下标从 0 开始。所有价格均经无损整数检查。用 `X` 表示本组的 `segments`。

| 数组 | 单项及类型 | 含义 |
|---|---|---|
| `bars` | `[high, low, close]`，三个整数 | 下标为原始 K 线位置 `x=0…10059`。跨休市期也只前进一个位置。 |
| `segments` | `[a, b, lo, hi, start_x, end_x, confirmed_x]`，七个整数 | 起止价、全部组成笔的最低与最高价、两端原始锚点、线段完成证据的 UTC 标签对应的原始位置。下标即本组线段 ID。 |
| `centers` | 对象含整数 `s,d,g,dd,gg`，整数或 `null` 的 `e,q`，实数或 `null` 的 `left,right` | 起段 `s`，固定核心 `[d,g]`，外围 `[dd,gg]`，终段 `e`，确认回抽段 `q=e+1`，端点直线的左右交点横坐标。 |

- [WX022](../../../../docs/memo/memoWX_022_Chan_zhongshu.md)的已结束成员含终段，范围为 `X[s:e+1]`，回抽另列。[WX023](../../../../docs/memo/memoWX_023_Chan_zoushi.md)的默认外围取 `X[s:e]` 的 `min(lo), max(hi)`，这一成员口径仍待确认。开放中枢的 `e,q,right` 为空，临时外围取 `X[s:]` 全部可用段。
- `left,right` 沿原始端点直线插值，可为小数，不能当作观察或确认位置。中枢形成证据取 `X[s:s+3]` 的最大 `confirmed_x`，结束证据取 `X[s:q+1]` 的最大 `confirmed_x`。本样本中线段完成证据比几何终点晚 20 至 507 根原始 K 线。固定快照证据不能证明当时可实时选出同一路线。

## 复核结果

| 笔／线段 | 已确认线段 | 已结束中枢 | 开放中枢 | 可定位交点 | 已核对前缀 |
|---|---:|---:|---:|---:|---:|
| `strong/strong` | 53 | 8 | 0 | 16 | 54 |
| `strong/weak` | 57 | 8 | 0 | 16 | 58 |
| `weak/strong` | 79 | 11 | 1 | 23 | 80 |
| `weak/weak` | 89 | 14 | 1 | 28 | 90 |
| 合计 | 278 | 41 | 2 | 83 | 282 |

- 278 条线段的投影字段、43 个中枢的全部字段及交点、231 条判定和未形成区间均与 [WX022 记录](../../memo022-zs/results.json)一致。各段极值另与两端分型中心之间的合并 K 线核对。20 条线段的实际范围超出端点价区间。[独立参考](../../../../experiments/zhongshu022/reference.py)核对全部固定线段前缀及有理数直线交点。四组默认外围及分组全量比对 [WX023 记录](../../memo023-zs/results.json)通过。
- `weak/weak` 的 Z0 为 `s=0,e=2,q=3`，核心为 `[3005,3083]`。起段实际范围为 `[2952,3116]`，端点从 3026 降到 3005，不能与 3083 相交。保留 `left=null` 及已有右交点。41 个已结束中枢有 40 个能画完整矩形。另有 `weak/strong` 的 Z11 和 `weak/weak` 的 Z14 开放。
- 两次生成结果逐字节相同。文件长 698,975 字节，SHA-256 为 `8ea30998c751343a50ba93ad19fa41c52f4807c823e437c0001629d73d4bb67b`。
