"""Use the game controls to look up the dated bars in the WX051 worked case."""

from course import instrument, output, sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 720})
    page.context.set_offline(True)
    probe = instrument(page)
    page.keyboard.down("ArrowRight")
    page.evaluate("advance(148)")
    page.keyboard.down("Space")
    page.evaluate("advance(36)")
    page.keyboard.up("Space")
    page.evaluate("advance(52)")
    page.keyboard.up("ArrowRight")
    page.keyboard.press("c")
    page.evaluate("advance(0)")
    assert probe('mode === "chart" && chartAt===4')
    x = probe("hero.x")
    page.keyboard.press("ArrowLeft")
    for i in range(3, 10):
        if i > 3:
            page.keyboard.press("ArrowRight")
        page.evaluate("advance(20)")
        assert probe("hero.x") == x
        row = probe(
            "[chartAt, level.days[chartAt].date, cash(level.days[chartAt].o), cash(level.days[chartAt].c), prettyVolume(level.days[chartAt].v)]"
        )
        assert row[0] == i
        print(*row)
        if i == 7:
            assert row[1:] == ["2015-02-26", "$128.79", "$130.42", "91.3M"]
        if i == 9:
            assert row[1:] == ["2015-03-02", "$129.25", "$129.09", "48.1M"]
            page.screenshot(path=str(output / "march2-map.png"))
    page.keyboard.press("c")
    page.evaluate("advance(0)")
    assert probe('mode==="run"')
    print("C paused play, Left and Right selected sessions, C returned to play.")
    browser.close()
