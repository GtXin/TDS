// Offline component tests only. Provide jsdom@26.1.0 and @napi-rs/canvas@0.1.80
// via NODE_PATH. No live host, browser, or network required.
const { JSDOM } = require("jsdom");
const { createCanvas, Path2D } = require("@napi-rs/canvas");
const { join } = require("node:path");
const { readFileSync, writeFileSync } = require("node:fs");
const assert = require("node:assert/strict");
const html = readFileSync(join(__dirname, "strategy-playground.html"), "utf8");
const out = process.argv[2];
function mount(w, dark, reduced = true) {
  const dom = new JSDOM(html, { runScripts: "outside-only" });
  const win = dom.window,
    doc = win.document,
    frames = new Map(),
    shots = new Map();
  let serial = 0,
    last;
  win.requestAnimationFrame = (fn) => {
    frames.set(++serial, fn);
    return serial;
  };
  win.cancelAnimationFrame = (id) => frames.delete(id);
  win.ResizeObserver = class {
    observe() {}
  };
  win.openai = {
    setWidgetState: (snapshot) => {
      last = snapshot;
      return Promise.resolve();
    },
  };
  win.getComputedStyle = () => ({ colorScheme: dark ? "dark" : "light" });
  win.matchMedia = (q) => ({ matches: q.includes("reduced") ? reduced : dark, addEventListener() {} });
  win.Path2D = Path2D;
  const prototype = win.HTMLCanvasElement.prototype;
  prototype.getBoundingClientRect = function () {
    if (this.closest("section").hidden) return { width: 0, height: 0 };
    const small = w < 400;
    if (!this.id) return { width: small ? 0 : 35, height: small ? 0 : 35 };
    if (this.id === "ro-closes" || this.id === "ro-feature")
      return { width: small ? 130 : 318, height: 38, left: 0, top: 0 };
    return {
      left: 0,
      top: 0,
      width: w - (small ? 20 : 42),
      height: this.id === "ro-night" ? (small ? 246 : 273) : small ? 222 : 240,
    };
  };
  prototype.getContext = function () {
    let buffer = shots.get(this);
    if (!buffer || buffer.width !== this.width || buffer.height !== this.height) {
      buffer = createCanvas(this.width, this.height);
      shots.set(this, buffer);
    }
    return buffer.getContext("2d");
  };
  const el = (id) => doc.getElementById("ro-" + id);
  function snap(id, label) {
    if (!out) return;
    const c = shots.get(el(id));
    writeFileSync(
      join(out, [w, dark ? "night" : "day", label].join("-") + ".png"),
      c.toBuffer("image/png"),
    );
  }
  function switchTo(n) {
    doc.querySelectorAll("[data-variant]").forEach((p, i) => (p.hidden = i !== n));
    el("cost").dispatchEvent(new win.Event("change"));
    el("bcost").dispatchEvent(new win.Event("change"));
  }
  function change(id, value) {
    el(id).value = String(value);
    assert.equal(el(id).value, String(value));
    el(id).dispatchEvent(new win.Event("change"));
  }
  function fire(ms) {
    const batch = [...frames.values()];
    frames.clear();
    batch.forEach((cb) => cb(win.performance.now() + ms));
  }
  function restore(saved) {
    win.dispatchEvent(
      new win.CustomEvent("openai:set_globals", { detail: { globals: { widgetState: saved } } }),
    );
  }
  const str = (id) => el(id).textContent;
  win.eval(doc.querySelector("script").textContent);
  return { dom, win, doc, el, snap, switchTo, change, fire, restore, str, saved: () => last };
}
for (const [w, dark] of [
  [736, false],
  [320, true],
  [736, true],
  [320, false],
]) {
  const { dom, win, doc, el, snap, switchTo, change, restore, str, saved } = mount(w, dark);
  assert.equal(saved(), undefined);
  assert.equal(str("case"), "9 Oct 2015 close");
  assert.equal(str("user"), "0.00%");
  assert.equal(str("result"), "");
  assert.match(el("feature").getAttribute("aria-label"), /through 9 Oct 2015/);
  assert(!el("closes").getAttribute("aria-label").includes("12 Oct 2015"));
  snap("closes", "price");
  snap("feature", "volume");
  assert.equal(el("round").hidden, true);
  assert(!el("night").getAttribute("aria-label").includes("-1.91"));
  snap("night", "choice");
  el("night").dispatchEvent(new win.MouseEvent("click", { clientX: Math.round(w * 0.71), clientY: 130 }));
  assert.equal(str("user"), "0.00%");
  assert.equal(str("base"), "−1.91%");
  assert.equal(el("actions").hidden, true);
  snap("night", "saved");
  el("next").click();
  assert.equal(str("index"), "Fork 2 of 5");
  assert.equal(str("settle"), "");
  el("take").dispatchEvent(new win.KeyboardEvent("keydown", { key: "ArrowLeft", bubbles: true }));
  assert.equal(str("user"), "+3.44%");
  snap("night", "gain");
  const before = saved();
  assert.equal(before.privateContent.s.moves.join(","), "cash,stock");
  change("bcost", 25);
  assert.notEqual(str("user"), "+3.44%");
  change("bstrat", 2);
  change("bgate", 1);
  assert.equal(str("index"), "Fork 1 of 1");
  el("take").click();
  assert.equal(str("next"), "Restart");
  el("next").click();
  assert.equal(str("user"), "0.00%");
  restore(before);
  assert.equal(str("user"), "+3.44%");
  assert.equal(str("index"), "Fork 2 of 5");
  assert.equal(str("result"), "You chose stock · +3.44%");
  for (let j = 2; j < 5; j++) {
    el("next").click();
    el("take").click();
  }
  assert.equal(str("next"), "New run");
  el("next").click();
  assert.equal(str("user"), "0.00%");
  switchTo(1);
  assert.equal(str("a"), "+1.03%");
  assert.equal(str("b"), "−5.61%");
  assert.equal(str("h"), "+0.60%");
  assert.equal(str("a-d"), "−7.35%");
  assert.equal(str("a-b"), "4");
  assert.equal(str("b-b"), "7");
  snap("canvas", "race");
  assert.equal(str("cross"), "Crossed 10 Nov");
  el("cross").click();
  assert.equal(el("time").value, "41");
  assert.equal(str("a"), "+3.53%");
  assert.equal(str("until"), "Peak $109.05 → $103.53 · Drawdown −5.06%");
  snap("canvas", "tide");
  change("tide", 10);
  assert.equal(str("cross"), "Clear so far");
  assert.equal(str("a"), "+3.53%");
  change("tide", 0);
  assert(el("cross").hidden);
  change("tide", 5);
  el("time").value = "60";
  el("time").dispatchEvent(new win.Event("input"));
  el("split").click();
  assert.equal(el("time").value, "0");
  assert.match(str("at"), /Entry skipped/);
  assert.match(str("until"), /18 Sep · Filtered −0.10% . Base rule −3.84%/);
  snap("canvas", "split");
  el("split").click();
  assert.equal(el("time").value, "9");
  el("time").value = "19";
  el("time").dispatchEvent(new win.Event("input"));
  assert.equal(el("time").value, "19");
  change("world", 4);
  assert.match(str("edge"), /−1.79 pp/);
  change("rival", 1);
  assert.equal(str("blabel"), "Dip");
  assert.equal(str("b"), "−12.53%");
  assert.match(str("edge"), /Strategy gap/);
  snap("canvas", "duel");
  change("strat", 1);
  assert.equal(el("rival").value, "-1");
  change("world", 7);
  change("strat", 1);
  assert.equal(str("a"), "0.00%");
  assert(el("split").disabled);
  snap("canvas", "flat");
  change("strat", 0);
  snap("canvas", "rally");
  switchTo(2);
  assert.equal(doc.querySelectorAll(".mapcell").length, 24);
  assert.equal(doc.querySelectorAll(".mapcell[aria-pressed=true]").length, 1);
  const buttons = doc.querySelectorAll(".mapcell");
  buttons[6].click();
  assert.equal(buttons[6].textContent, "+6.64");
  assert.equal(el("world").value, "2");
  assert.match(str("stability"), /Higher ROI in 4, lower in 4/);
  change("measure", 1);
  assert.equal(buttons[6].textContent, "+1.03");
  change("measure", 2);
  assert.equal(buttons[6].textContent, "−7.35");
  change("mgate", 2);
  change("mcost", 25);
  assert.equal(el("gate").value, "2");
  assert.equal(el("cost").value, "25");
  assert.equal(el("bstrat").value, "0");
  assert.equal(el("bcost").value, "10");
  assert.equal(el("bgate").value, "0");
  assert.equal(buttons[6].getAttribute("aria-pressed"), "true");
  restore({ privateContent: { version: 1, s: { brule: 777, k: 62, course: 90, moves: ["x"] } } });
  assert.equal(el("bstrat").value, "0");
  assert.equal(str("user"), "0.00%");
  assert.equal(el("time").value, "60");
  win.close();
  console.log("Component tests passed", w, dark ? "dark" : "light");
}
{
  const { win, el, fire, str, switchTo } = mount(736, false, false);
  el("take").click();
  el("wait").click();
  fire(150);
  assert.equal(str("result"), "");
  fire(700);
  assert.equal(str("result"), "You chose stock · −1.91%");
  switchTo(1);
  el("play").click();
  fire(1500);
  assert.equal(str("play"), "Pause");
  assert(Number(el("time").value) > 7 && Number(el("time").value) < 20);
  el("play").click();
  assert.equal(str("play"), "Resume");
  el("play").click();
  fire(10000);
  assert.equal(el("time").value, "60");
  assert.equal(str("play"), "Replay");
  win.close();
  console.log("Jump and replay frame tests passed");
}
{
  const { win, el, change, str, restore } = mount(320, false);
  const api = Function(readFileSync(join(__dirname, "returns.js"), "utf8") + "; return historicalLab")()(
    require("./apple.json"),
  );
  let jumps = 0;
  for (let brule = 0; brule < 3; brule++)
    for (let bgate = 0; bgate < 3; bgate++) {
      for (const [course, list] of api.courses(brule, bgate).entries()) {
        restore({ privateContent: { version: 1, s: { brule, bgate, course } } });
        assert.equal(str("user"), "0.00%");
        for (let i = 0; i < list.length; i++) {
          assert.equal(str("index"), "Fork " + (i + 1) + " of " + list.length);
          assert.equal(str("result"), "");
          assert(el("round").hidden && !el("actions").hidden);
          assert(!str("rule").includes("undefined") && !str("block").includes("NaN"));
          assert(!el("night").getAttribute("aria-label").match(/%/));
          el(i % 2 ? "wait" : "take").click();
          assert(!el("round").hidden && el("actions").hidden);
          assert.match(str("result"), /You chose (cash|stock)/);
          if (i + 1 < list.length) el("next").click();
          jumps++;
        }
        assert.match(str("puzzle-note"), /Run complete/);
      }
    }
  change("bgate", 0);
  change("bstrat", 0);
  assert.equal(str("case"), "9 Oct 2015 close");
  win.close();
  console.log(jumps, "decision displays reached and settled at narrow width");
}
if (process.env.VISUALIZE_KIT) {
  const kit = readFileSync(process.env.VISUALIZE_KIT, "utf8");
  const runtime = kit.split('<script id="codex-visualization-carousel">')[1].split("</script>")[0];
  const { win, doc, el, str } = mount(736, false);
  win.eval(runtime);
  const panel = () => doc.querySelector(".viz-carousel").dataset.activeVariant;
  const press = () => doc.querySelector(".viz-carousel-next").click();
  assert.equal(panel(), "Blind jump");
  el("wait").click();
  press();
  assert.equal(panel(), "Ghost race");
  press();
  assert.equal(panel(), "World map");
  doc.querySelectorAll(".mapcell")[13].click();
  press();
  assert.equal(panel(), "Blind jump");
  assert.equal(str("base"), "−1.91%");
  press();
  assert.equal(panel(), "Ghost race");
  assert.equal(el("world").value, "4");
  assert.equal(el("strat").value, "1");
  assert.equal(str("a"), "−12.53%");
  win.close();
  console.log("Carousel runtime, state retention and linked strategy selection passed");
}
