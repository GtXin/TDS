"""Print frame with both weekends visible, captured during the first jump.

The 1,520 by 810 viewport includes every date label from Feb 19 to Mar 2.
"""

from course import instrument, output, sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(
        viewport={"width": 1520, "height": 810}, device_scale_factor=1.5
    )
    page.context.set_offline(True)
    probe = instrument(page)
    page.keyboard.down("ArrowRight")
    page.evaluate("advance(148)")
    page.keyboard.down("Space")
    page.evaluate("advance(36)")
    page.keyboard.up("Space")
    page.evaluate("advance(16)")
    assert probe("level.days[2].x - cam > 45 && level.days[9].x - cam < W - 45")
    assert probe("!hero.grounded && level.tries===0 && hero.jumps===1")
    assert probe(
        "level.days[4].lx-level.days[3].rx===116 && level.days[9].lx-level.days[8].rx===116"
    )
    print(
        "Tick 200. Airborne. Visible dates and coordinates",
        probe("level.days.slice(2,10).map(d=>[d.date,d.x-cam,d.y])"),
    )
    page.screenshot(path=str(output / "jump.jpg"), type="jpeg", quality=94)
    page.evaluate("advance(36)")
    assert probe("hero.grounded && level.tries===0 && hero.ground.date==='2015-02-23'")
    print("Landed on the Monday platform with no retry.")
    browser.close()
