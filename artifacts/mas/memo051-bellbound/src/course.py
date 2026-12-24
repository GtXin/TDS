"""Check the printed example and capture the running offline game, without editing it.

Run from TDS with Playwright and Chrome. A regular run uses the saved jump inputs.
Only the clock is driven from outside the game, via its own browser regression harness.
"""

import csv
import hashlib
import json
import sys
from datetime import date
from decimal import Decimal as D
from pathlib import Path

from playwright.sync_api import sync_playwright

run = Path(__file__).resolve().parents[1]
game = run.parent / "bellbound"
output = run / "build"
sys.path.insert(0, str(game))
sys.dont_write_bytecode = True
from test_browser import cases, instrument


def read_sample():
    path = run.parent / "market-workshop" / "finance-charts-apple.csv"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == "24c7604edfd5afe862ddb9f9535e2fd7351f43711bfc442bca52055e15e37bcd"
    with path.open() as source:
        data = list(csv.DictReader(source))
    assert len(data) == 506 and (len(data) - 50 + 1) * 3 == 1371
    rows = data[:50]
    low = min(D(x["AAPL.Low"]) for x in rows)
    high = max(D(x["AAPL.High"]) for x in rows)
    days = [3, 4, 7, 8, 9]
    sample = {
        rows[i]["Date"]: [rows[i]["AAPL." + k] for k in ["Open", "Close", "Volume"]]
        for i in days
    }
    gap = (
        date.fromisoformat(rows[4]["Date"]) - date.fromisoformat(rows[3]["Date"])
    ).days - 1
    rise = D(rows[4]["AAPL.Close"]) - D(rows[3]["AAPL.Close"])
    assert gap == 2 and rise == D("3.50")
    assert D(rows[8]["AAPL.Close"]) < D(rows[9]["AAPL.Close"]) < D(rows[9]["AAPL.Open"])
    volumes = [int(row["AAPL.Volume"]) for row in rows[:17]]
    assert volumes.index(max(volumes)) == 7 and max(volumes) == 91_287_500
    print(
        json.dumps(
            {
                "rows": len(data),
                "low": str(low),
                "high": str(high),
                "days": sample,
                "gap": gap,
                "rise": str(rise),
                "units_up": float(222 * rise / (high - low)),
                "units_across": 58 * gap,
                "first_block_end": rows[16]["Date"],
            },
            indent=2,
        )
    )
    return data, float(222 * rise / (high - low))


def capture():
    data, dy = read_sample()
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="chrome", headless=True)
        p = b.new_page(viewport={"width": 1440, "height": 810}, device_scale_factor=1.5)
        p.context.set_offline(True)
        errors = []
        p.on("pageerror", lambda exc: errors.append(str(exc)))
        probe = instrument(p)
        for i, day in enumerate(probe("level.days")):
            assert day["date"] == data[i]["Date"]
            for prop, column in zip(
                "ohlcv", ("Open", "High", "Low", "Close", "Volume")
            ):
                assert day[prop] == float(data[i]["AAPL." + column])
        assert probe("level.days[4].lx-level.days[3].rx") == 116
        assert abs(probe("level.days[3].y-level.days[4].y") - dy) < 1e-8
        assert probe("level.days[9].y<level.days[8].y && level.days[9].up===false")
        assert probe("level.pins[0].i") == 7
        print(
            "CSV agrees with game for every session on course 1. Gap, rise, colour and star verified."
        )
        case = cases[0]
        p.keyboard.down("ArrowRight")
        for i in range(case["frames"]):
            if i in case["controls"]:
                p.keyboard.down("Space")
            if i - 3 in case["controls"]:
                p.keyboard.up("Space")
            p.evaluate("(n)=>advance(n)", case["period"])
            frame = i + 1
            if frame in [14, 15, 16, 29, 30, 31, 41, 42]:
                print(
                    frame, probe("[hero.x,hero.y,cam,sessionUnder(hero.x),level.stars]")
                )
                if frame in [15, 30, 42]:
                    p.screenshot(
                        path=str(output / f"course-{frame}.jpg"),
                        type="jpeg",
                        quality=96,
                    )
                    if frame == 15:
                        p.keyboard.press("l")
                        p.evaluate("advance(0)")
                        p.screenshot(
                            path=str(output / "course-15-lens.jpg"),
                            type="jpeg",
                            quality=96,
                        )
                        p.keyboard.press("l")
        p.keyboard.up("Space")
        p.keyboard.up("ArrowRight")
        p.evaluate("advance(170)")
        assert probe("mode") == "finish"
        result = probe("[level.stars,level.buttons,level.tries]")
        assert result == [3, 69, 0] and not errors, (result, errors)
        print("First course completed. Stars, buttons, retries", result)
        b.close()


if __name__ == "__main__":
    capture()
