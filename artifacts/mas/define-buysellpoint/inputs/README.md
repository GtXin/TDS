# 四档线段和逐根复算

样本为 [原始 CSV 与来源](../../../../references/proj009data/)，符号 `dce:KQ.m@m`，15 分钟，共 10,060 根。原始行号从 0 计，时刻用 UTC。截长 n 只含第 0 到 n−1 行。档名先笔后线段，合并初向 UP。四种设置取自[同一幅图](../../memo022-zs/)，没有增加样本数。未改行情与共享算子。

## 固定快照

[restore.py](restore.py) 核对来源哈希，借用固定版本的 [WX043 提取器](../../define-zhongshu-043/inputs/extract.py) 重跑分型、笔和 XD030-E。对照 WX031 的表与上下文、WX022 逐笔与逐段数据、价格、时间、区间及中枢全量输出。[real.json](real.json) 为四元组列表，[anchors.json](anchors.json) 记每条段的高低价全部源笔锚和证据行，[structures.json](structures.json) 为现行中枢与走势记录。相关版本取 [sources.sha256](sources.sha256)。原始栏位、实际取价和各档记录分别对齐，不用端点连线代替段内极值。

## 逐根重算为何可以复用

1. 前缀每次只加一根。新原始行能延长最后一个合并单元，不能回改更早的单元。这个样本的每一对相邻合并单元，后一单元首行的高低均已沿最终方向越过前者的高低。合并延续时两界只向这个方向移动。[prefixes.py](prefixes.py) 逐对核验。故右邻刚出现就可判断其中间单元是不是分型。允许随右邻增长的是证据所用的尾行。按分型存价格、原始锚、首次可见截长以及右邻最终截长。
2. 两档的第 0、1 号分型已经可连成笔，前面没有可行笔。最早起点不再换。以某分型为终点的递推只查到该中心为止的资料，不用未来分型。因而保留最优前驱，并在每个截点取当时可达的最晚分型，反向还原该截点的笔。不能把终样的笔或线段直接截短。最早起点若会改变，这个简化不适用。
3. 对 1,194 和 1,428 个可达末端各算两档线段，共 5,244 个组合。仅在笔价整串和线段档均相同时复用一次生产 recognize 的解，共算 5,030 次。每段存所用笔的起、止及破坏证据所依的笔端下标。按各自的笔路线回填实际极值和所有原始位置，不复用别的截点的时间。证据是所依分型的右邻在当时覆盖的最末原始行。[prefixes.json.gz](prefixes.json.gz) 保留全部复算必需量。临时断点经 [逐项核对](checkpoint_audit.py) 后无损压缩到 build。
4. [replay.py](replay.py) 枚举 40,240 个截点，投影字段顺序为首价、末价、实低、实高、首行、末行、最低各行、最高各行、证据行、源笔起和源笔止。最后一项是开端点。先与 WX043 前 500 根四档原价逐段比对。再用 [check_direct.py](check_direct.py) 从截断的原始 K 线独立调用每级公开工厂，33 个预选长度及 25 个例题长度，逐条对笔与全部投影字段。另由 [audit_events.py](audit_events.py) 对下述每次变化及前一截点都跑一次完整工厂，和上述长度去重。
5. [rerun.py](../trials/rerun.py) 单独观察 WX022 每次结束时的回试点。每档用方向、原始极值行、价位识别，另记 s、e、q、上下沿、三段首锚及回试末端。只要极值行不换，即使回试末端另移也不重复计出现。消失再回来的另计一次。核点、段和枢的坐标变化，单纯确认证据时刻移动另存。与甲乙命名分开，特别是只有四段的情形。输出 [逐次出现](../trials/appeared.csv)、[末段移动](../trials/changed-end.csv)及[终样与首见](../trials/final-visibility.csv)。[trace.py](../trials/trace.py) 逐层追索文中两例的证据。

## 复跑

在 TDS 根目录，使用仓库 Python 运行下列命令。计算会更新本次试验的同名输出，需要留存原结果时请先复制工作树。若使用现存的压缩解，可跳过 prefixes.py 和 checkpoint_audit.py。完整求解支持按未压缩的临时断点接续。压缩后的时刻不用于判断。

```sh
export D=artifacts/mas/define-buysellpoint
export PYTHONPATH=src
export PYTHONDONTWRITEBYTECODE=1
.venv/bin/python "$D/inputs/restore.py"
.venv/bin/python "$D/inputs/check_direct.py"
.venv/bin/python "$D/inputs/check_direct.py" $(cat "$D/inputs/extra-n.txt")
.venv/bin/python "$D/inputs/prefixes.py" 4
.venv/bin/python "$D/inputs/checkpoint_audit.py"
.venv/bin/python "$D/inputs/replay.py"
.venv/bin/python "$D/trials/diagnostics.py"
.venv/bin/python "$D/trials/ownership.py"
.venv/bin/python "$D/trials/compare-owners.py"
.venv/bin/python "$D/trials/rerun.py"
.venv/bin/python "$D/trials/visibility_table.py"
.venv/bin/python "$D/trials/trace.py"
.venv/bin/python "$D/inputs/audit_events.py" 3
```

核查见 [基础输出](restore.log)、[逐根对照](replay-check.json)、[完整复算截点](event-checks.json)。audit_events.py 已有整套输出时仅复核已存的工厂结果。若要从头再生成事件截点，先在复制出的工作树移开 events-direct.json.gz。脚本在当前版本和本行情上核过这些等式，不保证任意行情也能这样加速。
