"""Check the landing before Purl runs onto the next platform. Timing is in 120 Hz ticks."""

from course import instrument, sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1520, "height": 810})
    page.context.set_offline(True)
    for tick in (135, 140, 143, 145, 148, 150, 155, 160, 164):
        probe = instrument(page)
        page.keyboard.down("ArrowRight")
        page.evaluate("(t) => advance(t)", tick)
        origin = probe("[hero.ground?.date, hero.x-level.days[3].x]")
        assert origin[0] == "2015-02-20"
        page.keyboard.down("Space")
        page.evaluate("advance(1)")
        assert probe("!hero.grounded")
        landing = page.evaluate("""() => {
            let t = 1;
            while (!probe("hero.grounded") && t < 115) {
                advance(1);
                t++;
            }
            return [t,probe("hero.ground?.date")];
        }""")
        assert landing[1] == ("2015-02-23" if tick <= 155 else "2015-02-24")
        assert probe("!level.tries")
        print(
            f"Start {tick}, {origin[1]:+.2f} units from Friday centre. Landed {landing[1]} after {landing[0]} ticks."
        )
        page.keyboard.up("Space")
        page.keyboard.up("ArrowRight")
    browser.close()
