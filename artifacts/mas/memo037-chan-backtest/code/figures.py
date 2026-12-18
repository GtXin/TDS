"""Figures of memo037 and the picture book with one window per trade. Reads results/ only."""
from __future__ import annotations

import csv
import json
import sys
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle

RUN = Path(__file__).resolve().parents[1]
RES, OUT = RUN / "results", RUN.parents[2] / "docs/memo/memoWX_037_ChanBacktest"
plt.rcParams.update({"font.family": ["Arial", "Hiragino Sans GB"], "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.unicode_minus": False, "svg.fonttype": "path", "pdf.fonttype": 3})
warnings.filterwarnings("error", message=r".*[Gg]lyph.*missing.*")
INK, GREY, BLUE, ORANGE, UP, DOWN = "#1f2933", "#8a94a0", "#1f5fa8", "#c2571a", "#c0392b", "#2e8b57"
CASES = [("m15", "stroke"), ("jm5", "stroke"), ("jm1", "stroke"), ("m15", "segment"), ("jm5", "segment")]
NAME = {"m15": "豆粕15分钟", "jm5": "焦煤5分钟", "jm1": "焦煤1分钟", "stroke": "笔", "segment": "线段"}
KIND, SIDE = {1: "第一类", 2: "第二类", 3: "第三类"}, {1: "买点", -1: "卖点"}
WHY = {"opposite": "出现反向信号", "invalid": "跌破或升破失效价", "end of data": "数据结束"}


def title(c: tuple[str, str]) -> str:
    return f"{NAME[c[0]]}，{NAME[c[1]]}级别"


def path(c: tuple[str, str]) -> dict:
    with (RES / f"path_{c[0]}_{c[1]}.csv").open() as f:
        rows = list(csv.DictReader(f))
    d = {k: np.array([float(r[k]) for r in rows]) for k in ("open", "high", "low", "close", "pos", "net", "hind")}
    d["time"] = [r["time"][:16] for r in rows]
    return d


def window(ax, d: dict, w: dict, big: bool = False) -> None:
    """Left of the line: only what was known at the signal bar. Right of it: what came later."""
    t, end = w["signal"], w["exit"]
    start = w["centers"][-1][0] if w["centers"] else w["pieces"][0][0]
    if w["kind"] != 3 and len(w["centers"]) > 1:
        start = w["centers"][-2][0]
    a = int(max(0, min(start, t - 60) - 15))
    b = int(min(len(d["open"]) - 1, max(end + 10, t + (t - a) // 3)))
    x = np.arange(a, b + 1)
    o, h, l, c = (d[k][a:b + 1] for k in ("open", "high", "low", "close"))
    col = np.where(c >= o, UP, DOWN)
    many = len(x) > 260
    ax.add_collection(LineCollection([[(i, p), (i, q)] for i, p, q in zip(x, l, h)], colors=col, lw=0.5 if many else 0.8, zorder=2))
    ax.add_collection(LineCollection([[(i, p), (i, q)] for i, p, q in zip(x, o, c)], colors=col, lw=0.9 if many else min(3.2, 300 / len(x)), zorder=2))
    ax.axvspan(t + 0.5, b + 1, color="#eef1f5", zorder=0)
    ax.axvline(t + 0.5, color=INK, lw=0.9, zorder=3)
    route = [(i, p) for i, p in w["strokes"] if i >= a - 200]
    ax.plot([i for i, _ in route], [p for _, p in route], color=BLUE, lw=1.0, zorder=4)
    if max(abs(p[2] - p[0]) for p in w["pieces"]) and len(w["pieces"]) < len(w["strokes"]) - 3:
        ax.plot([w["pieces"][0][0]] + [p[2] for p in w["pieces"]], [w["pieces"][0][1]] + [p[3] for p in w["pieces"]], color=INK, lw=1.5, zorder=4)
    for x0, x1, low, high, closed in w["centers"]:
        if x1 >= a:
            ax.add_patch(Rectangle((x0, low), x1 - x0, high - low, fc=ORANGE, alpha=0.16, ec="none", zorder=1))
            ax.add_patch(Rectangle((x0, low), x1 - x0, high - low, fc="none", ec=ORANGE, lw=1.0, zorder=4))
    ax.hlines(w["invalid"], t, end, color=GREY, ls="--", lw=1.0, zorder=4)
    ax.plot(w["point"], w["price"], "o", mfc="white", mec=INK, ms=6, mew=1.3, zorder=6)
    for i, p, buy in ((w["entry"], w["entry_price"], w["side"] > 0), (end, w["exit_price"], w["side"] < 0)):
        ax.plot(i, p, "^" if buy else "v", color=UP if buy else DOWN, mec="white", mew=0.7, ms=9, zorder=7)
    lo, hi = min(l.min(), w["invalid"]), max(h.max(), w["invalid"])
    ax.set_xlim(a - 1, b + 1)
    ax.set_ylim(lo - 0.06 * (hi - lo), hi + 0.10 * (hi - lo))
    ax.text(t - 0.01 * (b - a), hi + 0.09 * (hi - lo), "当时能看到的", ha="right", va="top", fontsize=8, color=INK)
    ax.text(t + 0.5 + 0.01 * (b - a), hi + 0.09 * (hi - lo), "后来的走势", ha="left", va="top", fontsize=8, color=INK)
    at = [a + (b - a) // 8, t, b - (b - a) // 10] if b - t > (b - a) // 4 else [a + (b - a) // 8, t]
    ax.set_xticks(at, [d["time"][i][2:] for i in at], fontsize=7.5)
    ax.tick_params(axis="y", labelsize=7.5)
    head = f"第{w['n']}笔  {KIND[w['kind']]}{SIDE[w['side']]}，{'做多' if w['side'] > 0 else '做空'}  净收益 {100 * w['net']:+.2f}%"
    ax.set_title(head, loc="left", fontsize=10 if big else 9, color=UP if w["net"] > 0 else DOWN, fontweight="bold")
    ax.set_xlabel(f"进 {w['entry_time'][2:]}，{w['entry_price']:.1f}    出 {w['exit_time'][2:]}，{w['exit_price']:.1f}    {WHY[w['why']]}", fontsize=8, color=INK)


def save(fig, name: str) -> None:
    fig.savefig(OUT / f"{name}.svg")
    fig.savefig(RUN / "preview" / f"{name}.png", dpi=130)
    plt.close(fig)


def legend_line() -> str:
    return "蓝线：笔。黑粗线：线段。橙框：中枢。圆圈：买卖点。虚线：失效价。▲买入，▼卖出。"


def fig_windows(data: dict, wins: dict) -> None:
    """One good and one bad third-kind trade, chosen by a fixed rule: the median winner and the median loser."""
    c = ("m15", "stroke")
    ws = sorted((w for w in wins[c] if w["kind"] == 3), key=lambda w: w["net"])
    good, bad = [w for w in ws if w["net"] > 0], [w for w in ws if w["net"] <= 0]
    fig, ax = plt.subplots(2, 1, figsize=(7.4, 7.6), layout="constrained")
    window(ax[0], data[c], good[len(good) // 2], True)
    window(ax[1], data[c], bad[len(bad) // 2], True)
    save(fig, "f01_windows")


def fig_equity(data: dict) -> None:
    fig, axes = plt.subplots(3, 2, figsize=(7.4, 7.8), layout="constrained")
    for ax, c in zip(axes.flat, CASES):
        d = data[c]
        x = np.arange(len(d["net"]))
        live, hind = 100 * np.cumsum(d["net"]), 100 * np.cumsum(d["hind"])
        ax.axhline(0, color=GREY, lw=0.7)
        ax.plot(x, hind, color=GREY, lw=1.1)
        ax.plot(x, live, color=BLUE, lw=1.5)
        ax.set_title(title(c), loc="left", fontsize=9.5, fontweight="bold")
        ax.set_xlim(0, len(x) * 1.2)
        gap = (max(live.max(), hind.max()) - min(live.min(), hind.min())) * 0.09
        y1, y2 = live[-1], hind[-1]
        if abs(y1 - y2) < gap:
            y1, y2 = (y1 - gap / 2, y2 + gap / 2) if y1 < y2 else (y1 + gap / 2, y2 - gap / 2)
        ax.text(len(x) * 1.01, y1, f"{live[-1]:+.1f}", color=BLUE, va="center", fontweight="bold")
        ax.text(len(x) * 1.01, y2, f"{hind[-1]:+.1f}", color="#5f6873", va="center")
        at = [0, len(x) // 2, len(x) - 1]
        ax.set_xticks(at, [d["time"][i][2:7] for i in at])
        ax.set_ylabel("累计净收益（%）", fontsize=8)
    ax = axes.flat[-1]
    ax.axis("off")
    ax.plot([0.05, 0.2], [0.72, 0.72], color=BLUE, lw=2, transform=ax.transAxes)
    ax.text(0.25, 0.72, "逐根推进，当时能做到的", va="center", transform=ax.transAxes)
    ax.plot([0.05, 0.2], [0.52, 0.52], color=GREY, lw=1.5, transform=ax.transAxes)
    ax.text(0.25, 0.52, "事后看图，在转折点成交\n（做不到，只作对比）", va="center", transform=ax.transAxes)
    save(fig, "f02_equity")


def fig_variants(rows: list[dict]) -> None:
    label = {"primary": "主方案", "weak strokes": "笔弱模式", "weak segments": "线段弱模式", "open stroke": "不等下一笔确认", "unadjusted": "不处理换月跳空"}
    fig, ax = plt.subplots(figsize=(7.4, 5.6), layout="constrained")
    y, ticks, names = 0.0, [], []
    for c in CASES:
        ax.text(-60, y, title(c), fontweight="bold", va="center")
        y -= 1
        for key, text in label.items():
            r = next((r for r in rows if r["label"] == key and (r["data"], r["level"]) == c), None)
            if r:
                v = 100 * r["all"]["base"]["total"]
                ax.plot([0, v], [y, y], color=BLUE if key == "primary" else "#b8c4d3", lw=2)
                ax.plot(v, y, "o", color=BLUE if key == "primary" else "#7d8ea3", ms=7)
                ax.text(v + (1.5 if v >= 0 else -1.5), y, f"{v:+.1f}", va="center", ha="left" if v >= 0 else "right", fontsize=8.5)
                ticks.append(y)
                names.append(f"{text}（{r['all']['trades']}笔）")
                y -= 1
        y -= 0.5
    ax.axvline(0, color=INK, lw=0.8)
    ax.set_yticks(ticks, names)
    ax.set_xlim(-60, 40)
    ax.set_ylim(y + 0.6, 0.8)
    ax.set_xlabel("净收益合计（%），已扣成本")
    save(fig, "f03_variants")


def fig_race(rows: list[dict]) -> None:
    fig, ax = plt.subplots(figsize=(7.4, 2.9), layout="constrained")
    for y, c in enumerate(CASES[::-1]):
        q = next(r for r in rows if r["label"] == "primary" and (r["data"], r["level"]) == c)["kind3"]["race"]
        n = q["n"]
        exp, sd, hit = 100 * q["expected"] / n, 100 * q["sd"] / n, 100 * q["hit"] / n
        ax.plot([max(0, exp - 2 * sd), min(100, exp + 2 * sd)], [y, y], color="#c5ccd5", lw=9, solid_capstyle="butt")
        ax.plot([exp, exp], [y - 0.2, y + 0.2], color=INK, lw=1.5)
        ax.plot(hit, y, "o", color=BLUE, ms=8, zorder=5)
        ax.text(112, y, f"{q['hit']}/{n}", va="center", ha="right")
    ax.set_yticks(range(5), [title(c) for c in CASES[::-1]])
    ax.set_xlim(0, 113)
    ax.set_xticks(range(0, 101, 20))
    ax.set_xlabel("先越过离开段端点、没有先碰回中枢的比例（%）")
    ax.set_title("蓝点：实际。黑竖线：纯随机价格的理论值。灰带：理论值上下两个标准差。", loc="left", fontsize=8.5)
    save(fig, "f04_race")


def book(data: dict, wins: dict) -> int:
    pages = 0
    with PdfPages(OUT / "memoWX_037_windows.pdf") as pdf:
        for c in CASES:
            ws = wins[c]
            for k in range(0, len(ws), 3):
                fig, axes = plt.subplots(3, 1, figsize=(8.27, 11.69))
                fig.subplots_adjust(left=0.08, right=0.97, top=0.91, bottom=0.05, hspace=0.36)
                fig.suptitle(f"{title(c)}    第{k + 1}到{min(k + 3, len(ws))}笔，共{len(ws)}笔", x=0.08, y=0.972, ha="left", fontsize=13, fontweight="bold")
                fig.text(0.08, 0.94, legend_line(), fontsize=8.5, color="#4a5560")
                for ax, w in zip(axes, ws[k:k + 3]):
                    window(ax, data[c], w)
                for ax in axes[len(ws[k:k + 3]):]:
                    ax.axis("off")
                pdf.savefig(fig)
                if pages in (0, 7, 30):
                    fig.savefig(RUN / "preview" / f"book_{pages + 1}.png", dpi=90)
                plt.close(fig)
                pages += 1
    return pages


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (RUN / "preview").mkdir(exist_ok=True)
    results = json.loads((RES / "results.json").read_text())
    data = {c: path(c) for c in CASES}
    wins = {c: json.loads((RES / f"windows_{c[0]}_{c[1]}.json").read_text()) for c in CASES}
    for c in CASES:
        total = sum(w["net"] for w in wins[c])
        assert abs(total - data[c]["net"].sum()) < 1e-6, (c, total, data[c]["net"].sum())  # pictures and curve agree
    fig_windows(data, wins)
    fig_equity(data)
    fig_variants(results)
    fig_race(results)
    if "book" in sys.argv:
        print("pages", book(data, wins))
