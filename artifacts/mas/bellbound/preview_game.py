"""Initial visual checks and local browser profiling."""

from pathlib import Path

from playwright.sync_api import sync_playwright

base = Path(__file__).resolve().parent


def launch(pw):
    return pw.chromium.launch(
        channel="chrome", headless=True, args=["--allow-file-access-from-files"]
    )


def debug(page):
    page.set_default_timeout(3000)
    page.on("pageerror", lambda error: print(error, error.stack))
    # Only the test harness can alter state directly.
    h = (base / "index.html").read_text()
    page.set_content(h.replace("fibers();", "window.probe=src=>eval(src);fibers();"))


def run():
    with sync_playwright() as pw:
        b = launch(pw)
        p = b.new_page(viewport={"width": 1440, "height": 810})
        debug(p)

        def snap(n, e):
            p.evaluate("s=>probe(s)", e + ";draw()")
            p.screenshot(path="/tmp/bell-" + n + ".png")

        snap("title", 'screen="title"')
        snap(
            "play",
            "startRunning();hero.x=1300;hero.y=level.days[6].y-145;hero.vy=-125;hero.grounded=false;cam=cameraGoal()",
        )
        snap("atlas", "openChart()")
        snap("menu", "resume();pause()")
        for i in [1, 2]:
            snap(
                "b" + str(i),
                "begin("
                + str(i)
                + ");hero.x=level.days[18].x;hero.y=level.days[18].y;cam=cameraGoal()",
            )
        p.set_viewport_size({"width": 390, "height": 844})
        snap("phone", "touch=true;resize();begin(0,0,true)")
        b.close()


if __name__ == "__main__":
    run()
