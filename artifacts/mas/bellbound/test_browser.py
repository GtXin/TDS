"""Offline Chrome regression checks. Run after the packer and node check_routes.cjs --save."""

import json
from datetime import date, timedelta
from pathlib import Path

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
cases = json.loads((root / "routes.json").read_text())
game = (root / "index.html").read_text()
hooks = """
window.probe=s=>eval(s);
window.advance=count=>{
 for(let i=0;i<count&&mode==='run';i++){time+=STEP;runWorld(STEP)}
 draw();
};
"""


def instrument(target):
    # Disable only the wall clock. Test inputs still go through the normal event handlers.
    target.set_content(
        game.replace("fibers();", hooks + "fibers();").replace(
            "requestAnimationFrame(frame);", ""
        )
    )
    return lambda s: target.evaluate("(s)=>probe(s)", s)


def check():
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="chrome", headless=True)
        log = []

        def page(w, h, touch=False):
            p = b.new_page(
                viewport={"width": w, "height": h},
                has_touch=touch,
                device_scale_factor=1.5 if touch else 1,
            )
            p.set_default_timeout(5000)
            p.on("pageerror", lambda e: log.append(str(e)))
            p.on(
                "request",
                lambda req: (
                    log.append(req.url)
                    if req.url.startswith(("http:", "https:"))
                    else None
                ),
            )
            p.context.set_offline(True)
            return p

        p = page(1366, 768)
        p.goto((root / "index.html").as_uri())
        p.keyboard.down("ArrowRight")
        p.wait_for_timeout(330)
        p.keyboard.press("Space", delay=135)
        p.keyboard.up("ArrowRight")
        p.keyboard.press("Escape")
        p.wait_for_timeout(120)
        p.keyboard.press("Tab")
        assert "Thimble" in p.locator("#live").inner_text(), p.locator(
            "#live"
        ).inner_text()
        p.keyboard.press("Escape")
        p.keyboard.press("c")
        p.keyboard.press("ArrowRight")
        assert "close" in p.locator("#live").inner_text()
        p.close()
        print("Offline file, real-time keyboard, pause and map passed.")

        p = page(1440, 810)
        probe = instrument(p)

        def tick(n):
            p.evaluate("(n)=>advance(n)", n)

        def press(k):
            p.keyboard.press(k)
            tick(0)

        def ui(key):
            x, y = (
                probe(f"""(()=>{{let a=targets.find(t=>t.key==={json.dumps(key)});let r=canvas.getBoundingClientRect();
              return [r.left+(a.x+a.w/2)*r.width/W,r.top+(a.y+a.h/2)*r.height/H]}})()""")
            )
            p.mouse.click(x, y)
            tick(0)

        assert probe("screen") == "title"
        p.keyboard.down("Space")
        tick(38)
        assert probe("hero.jumps===1&&hero.y<level.days[0].y-130")
        p.keyboard.up("Space")
        p.keyboard.down("Space")
        tick(24)
        p.keyboard.up("Space")
        assert probe("hero.jumps===2&&hero.y<level.days[0].y-218")
        press("r")
        p.keyboard.down("d")
        tick(260)
        p.keyboard.up("d")
        assert probe("level.tries===1"), probe("[hero.x,hero.y,level.tries]")
        tick(180)
        assert probe("level.cp===0&&hero.grounded&&hero.x===level.days[0].x")
        ui("sound")
        assert probe("!sound&&master.gain.value<=.51")
        ui("sound")
        press("p")
        ui("music")
        assert probe("!music")
        ui("music")
        ui("quiet")
        assert probe("quiet===true")
        ui("quiet")
        ui("market")
        assert probe('mode==="chart"')
        ui("nextBar")
        assert probe("chartAt===1")
        ui("course")
        assert probe('mode==="atlas"')
        ui("nudge3")
        ui("nudge2")
        assert probe("chartSource===51")
        ui("playNew")
        assert probe("level.start===51")
        press("l")
        assert probe("lens===true")
        press("l")
        press("c")
        ui("toggleLens")
        assert probe('lens&&mode==="run"')
        press("l")
        press("Escape")
        ui("level0")
        print(
            "Jump, flutter, failure, retry, sound, preferences, chart, remix, lens and menu passed."
        )

        def finish_case(case):
            down = p.keyboard.down
            up = p.keyboard.up
            down("ArrowRight")
            for f in range(case["frames"]):
                if f in case["controls"]:
                    down("Space")
                if f - 3 in case["controls"]:
                    up("Space")
                tick(case["period"])
            up("Space")
            up("ArrowRight")
            tick(170)
            assert probe("mode") == "finish"
            assert probe("[level.stars,level.buttons,level.cp,level.tries]") == [
                3,
                case["buttons"],
                33,
                0,
            ]

        for case in cases:
            index = case["index"]
            assert probe("chapter") == index
            finish_case(case)
            print("Finished course", index + 1, probe("[level.stars,level.buttons]"))
            if index < 2:
                ui("next")
        ui("retry")
        press("Escape")
        ui("level0")
        p.keyboard.down("ArrowRight")
        for f in range(79):
            if f in cases[0]["controls"]:
                p.keyboard.down("Space")
            if f - 3 in cases[0]["controls"]:
                p.keyboard.up("Space")
            tick(12)
        p.keyboard.up("ArrowRight")
        p.keyboard.up("Space")
        assert probe("level.cp===16")
        press("r")
        assert probe("hero.x===level.days[16].x&&level.buttons>0")
        print("Flag return keeps collected items.")
        press("c")
        ui("course")

        def upload(name, data, expected):
            with p.expect_file_chooser() as fc:
                ui("loadCsv")
            fc.value.set_files({"name": name, "mimeType": "text/csv", "buffer": data})
            p.wait_for_function("s=>probe('fileStatus').includes(s)", arg=expected)
            tick(0)

        upload(
            "plotly.csv",
            (root.parent / "market-workshop" / "finance-charts-apple.csv").read_bytes(),
            "506 sessions",
        )
        ui("playNew")
        assert probe(
            "level.source.local&&courseStart===456&&level.source.symbol==='AAPL'"
        )
        press("p")
        ui("restart")
        assert probe("level.source.local&&courseStart===456")
        press("c")
        ui("course")
        header = "Date,Open,High,Low,Close,Volume"
        flat = [
            str(date(2025, 1, 1) + timedelta(days=i * 6)) + ',11,11,11,11,"1,234"'
            for i in range(50)
        ]

        def sample(lines):
            return ("\ufeff" + header + "\r\n" + "\r\n".join(lines)).encode()

        upload("short.csv", sample(flat[:44]), "at least 50")
        upload("bad.csv", sample(flat + flat[-1:]), "Duplicate")
        upload("wrong.csv", sample(["2022-01-01,7,5,6,6,12"] + flat), "consistent")
        upload("wrong.csv", sample(["2022-02-31,7,8,6,6,12"] + flat), "valid YYYY")
        # Exercise replay for a start beyond the embedded sample, with real first-course inputs.
        old = [
            str(date(2010, 1, 1) + timedelta(days=i)) + ",1,1,1,1,0" for i in range(510)
        ]
        source = (
            root.parent / "market-workshop" / "finance-charts-apple.csv"
        ).read_text()
        chapter = [",".join(line.split(",")[:6]) for line in source.splitlines()[1:51]]
        upload("long.csv", sample(old + chapter), "560 sessions")
        ui("playNew")
        finish_case(cases[0])
        ui("retry")
        assert probe(
            "level.source.symbol==='LONG'&&level.start===510&&level.days[0].date==='2015-02-17'"
        )
        press("c")
        ui("course")
        upload("static.csv", sample(flat[::-1]), "50 sessions")
        ui("playNew")
        assert probe(
            "level.source.symbol==='STATIC'&&level.days.every(x=>x.v===1234&&x.up===null&&Number.isFinite(x.y))"
        )
        assert probe("level.days[1].lx-level.days[0].rx===174")
        press("l")
        press("c")
        ui("course")
        ui("sample")
        ui("playNew")
        assert probe("!level.source.local")
        print(
            "Local CSV, prefixed and standard headers, descending dates, flat session, sparse dates, validation and sample restore passed."
        )
        p.close()

        for w, h in [(390, 844), (844, 390), (768, 1024), (320, 640)]:
            p = page(w, h, True)
            probe = instrument(p)
            assert probe(
                "touch&&canvas.offsetWidth<=innerWidth&&canvas.offsetHeight<=innerHeight"
            )
            cdp = p.context.new_cdp_session(p)

            def fingers(kind, names, probe=probe, cdp=cdp):
                pts = []
                for key, idx in names:
                    x, y = (
                        probe(f"""(()=>{{let a=targets.find(t=>t.key==={json.dumps(key)});let r=canvas.getBoundingClientRect();
                    return [r.left+(a.x+a.w/2)*r.width/W,r.top+(a.y+a.h/2)*r.height/H]}})()""")
                    )
                    pts.append({"x": x, "y": y, "id": idx})
                cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": pts})

            fingers("touchStart", [("touch-right", 0)])
            tick(37)
            fingers("touchStart", [("touch-right", 0), ("touch-jump", 1)])
            tick(32)
            assert probe("hero.x>440&&!hero.grounded&&hero.jumps===1&&input.right")
            fingers("touchEnd", [])
            tick(1)
            assert probe("!input.jump&&!input.right")
            ui("pause")
            ui("market")
            ui("course")
            ui("returnMap")
            ui("backChart")
            assert probe('mode==="run"')
            p.close()
            print("Touch passed", w, h)
        b.close()
        assert not log, log
        print("No page errors or external network requests.")


if __name__ == "__main__":
    check()
