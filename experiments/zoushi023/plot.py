"""Charts for memo023: four-combo overview and the numbered example."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

from chanlab.algo._zhongshu_input import project_xianduans
from chanlab.algo._zhongshu_scan import scan_zhongshus
from chanlab.algo._zoushi_scan import Members, scan_zoushi
from chanlab.algo.chan_table import ChanTable
from experiments.zoushi023.run import INPUT, MODES
from tests.test_zoushi_scan import UP3, legs

for name in ("Noto Sans CJK SC", "WenQuanYi Zen Hei"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.sans-serif"] = [name]
        break
plt.rcParams["axes.unicode_minus"] = False
COLOR = {"up": "#c0392b", "down": "#1e8449", "panzheng": "#2e5c8a"}
LABEL = {"up": "上涨", "down": "下跌", "panzheng": "盘整"}


def draw(ax, segments, title, members=Members.BEFORE_TERMINAL, numbers=False):
    centers = scan_zhongshus(segments).centers
    res = scan_zoushi(segments, centers, members)
    xs = [segments[0].start_x] + [s.end_x for s in segments]
    ps = [segments[0].start_price] + [s.end_price for s in segments]
    ax.plot(xs, ps, color="#555", lw=0.9, zorder=2)
    for g, z in enumerate(res.zoushi):
        col = COLOR[z.kind]
        x0 = segments[z.first_segment].start_x
        x1 = segments[z.stop_segment - 1].end_x
        ax.axvspan(x0, x1, color=col, alpha=0.06, zorder=0)
        tag = f"W{g} {LABEL[z.kind]}" + ("" if z.completed else "（未完成）")
        ax.text(
            x0,
            1.01 + 0.06 * (g % 2),
            tag,
            transform=ax.get_xaxis_transform(),
            fontsize=8,
            color=col,
            va="bottom",
        )
        for i in z.centers:
            c, o = centers[i], res.outers[i]
            a = segments[c.start].start_x
            b = segments[c.terminal].end_x if c.terminal is not None else xs[-1]
            ax.add_patch(
                Rectangle(
                    (a, o.low),
                    b - a,
                    o.high - o.low,
                    fill=False,
                    ls="--",
                    lw=0.8,
                    ec=col,
                    zorder=3,
                )
            )
            ax.add_patch(
                Rectangle(
                    (a, c.low),
                    b - a,
                    c.high - c.low,
                    fc=col,
                    alpha=0.35,
                    ec=col,
                    lw=1,
                    zorder=3,
                )
            )
            if numbers:
                ax.text(
                    a,
                    o.high,
                    f" Z{i} 外围[{o.low:g},{o.high:g}]\n 核心[{c.low:g},{c.high:g}]",
                    fontsize=8,
                    va="bottom",
                    color=col,
                )
    rel = " ".join(r.kind for r in res.relations) or "—"
    ax.set_title(
        f"{title}    相邻关系: {rel}" if numbers else title,
        fontsize=9,
        loc="left",
        pad=34 if numbers else 22,
    )
    if numbers:
        low, high = ax.get_ylim()
        ax.set_ylim(low, high + 0.18 * (high - low))
    ax.tick_params(labelsize=7)
    return res


def main(out: Path, image: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    image.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(4, 1, figsize=(15, 13))
    for ax, mode in zip(axes, MODES):
        folder = INPUT / mode
        table = ChanTable.read_csv(folder / "table.csv", folder / "context.csv")
        segs = project_xianduans(table.feature_series[mode], mode)
        res = draw(ax, segs, mode)
        kinds = [z.kind for z in res.zoushi]
        ax.set_title(
            f"{mode}：{len(segs)}条线段，{len(res.outers)}个中枢，"
            f"上涨{kinds.count('up')}、下跌{kinds.count('down')}、盘整{kinds.count('panzheng')}",
            fontsize=9,
            loc="left",
            pad=22,
        )
    axes[-1].set_xlabel("原始K线位置（压缩交易空隙）")
    fig.suptitle(
        "ZS023 版本零：本级走势（实心=022核心[D,G]，虚线=外围[DD,GG]，外围取X[s:e]）",
        fontsize=11,
    )
    fig.tight_layout()
    for p in (
        out / "zs023-comparison-overview.png",
        image / "zs023-comparison-overview.png",
    ):
        fig.savefig(p, dpi=130)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    overlap = UP3[:5] + [12.5] + UP3[6:]
    draw(axes[0], legs(UP3), "例1 外围分离：上涨", numbers=True)
    draw(axes[1], legs(overlap), "例2 核心分离、外围重叠（待定）", numbers=True)
    draw(
        axes[2],
        legs(UP3),
        "例3 外围含终段 X[s:e+1]",
        Members.WITH_TERMINAL,
        numbers=True,
    )
    for ax in axes:
        ax.set_xlabel("线段序号")
    fig.tight_layout()
    for p in (out / "zs023-example.png", image / "zs023-example.png"):
        fig.savefig(p, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
