"""Replay the adversarial review's alternate route with browser keyboard events."""

from course import instrument, sync_playwright

presses = [
    143,
    234,
    289,
    564,
    744,
    943,
    988,
    1210,
    1259,
    1464,
    1632,
    1860,
    2124,
    2208,
    2260,
    2416,
]
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 810})
    page.context.set_offline(True)
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    probe = instrument(page)
    page.keyboard.down("ArrowRight")
    tick = 0
    for start in presses:
        assert start >= tick
        page.evaluate("(n)=>advance(n)", start - tick)
        page.keyboard.down("Space")
        page.evaluate("advance(36)")
        page.keyboard.up("Space")
        tick = start + 36
    page.evaluate("(n)=>advance(n)", 2627 - tick)
    state = probe("[level.ring,level.stars,level.tries,level.cp,level.buttons]")
    print("At tick 2627, ring, stars, retries, checkpoint and buttons", state)
    page.keyboard.up("ArrowRight")
    page.evaluate("advance(200)")
    final = probe("[mode,level.stars,level.tries,level.cp]")
    print("After settling", final)
    assert final == ["finish", 0, 0, 33] and not errors, errors
    browser.close()
