const strategies = ["Trend", "Dip", "Breakout"];
const filters = ["Volume", "20-day mean", "Chan bottom"];
const rules = [
  "Enter above the 10-close mean. Exit at or below it.",
  "Enter 2% or more below the 10-close mean. Exit at or above the mean.",
  "Enter above the prior 10 highs. Exit below the prior 5 lows.",
];
const conditions = [
  "Volume above the prior 10-day mean.",
  "Close above the 20-close mean.",
  "Latest visible Chan fractal is a bottom (provisional).",
];
// Start with the first complete group whose opening fork is inside level 3.
// Course selection uses dates, never the subsequent return.
function openingCourse(rule, gate) {
  const sets = lab.courses(rule, gate);
  const ix = sets.findIndex(
    (part) => part.length === 5 && part[0] >= lab.start(2) && part[0] < lab.start(3),
  );
  return Math.max(0, ix);
}
const fees = [0, 10, 25];
const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const dateOf = (i, year = true) => {
  const [y, m, d] = apple[i][0].split("-");
  return Number(d) + " " + months[Number(m) - 1] + (year ? " " + y : "");
};
const period = (w) => {
  const i = lab.start(w);
  return dateOf(i, apple[i][0].slice(0, 4) !== apple[i + 60][0].slice(0, 4)) + " – " + dateOf(i + 60);
};
const signed = (v, digits = 2) =>
  (Math.abs(v) < 0.5 * 10 ** -digits ? "" : v > 0 ? "+" : "−") + Math.abs(v).toFixed(digits);
const pct = (v) => signed(v) + "%";
const diff = (v) => signed(v) + " pp";
const usd = (v) => "$" + v.toFixed(2);
const million = (v) => (v / 1000000).toFixed(2) + "M";
const fill = (id, v) => (by(id).textContent = v);
const ink = (v) => (Math.abs(v) < 0.005 ? "var(--ink)" : v > 0 ? "var(--ok)" : "var(--down)");
function output(id, v) {
  fill(id, pct(v));
  by(id).style.color = ink(v);
}
function options(ids, labels, values = labels.map((_, i) => i)) {
  ids.forEach((id) =>
    by(id).replaceChildren(...labels.map((label, i) => new Option(label, String(values[i])))),
  );
}
options(["strat", "bstrat"], strategies);
options(["gate", "bgate", "mgate"], filters);
options(
  ["world"],
  Array.from({ length: 8 }, (_, w) => {
    const [y, m] = apple[lab.start(w)][0].split("-");
    return "L" + (w + 1) + " · " + months[Number(m) - 1] + " ’" + y.slice(2);
  }),
);
options(
  ["cost", "mcost", "bcost"],
  fees.map((f) => (f / 100).toFixed(2) + "%"),
  fees,
);
options(["tide"], ["Off", "3%", "5%", "10%"], [0, 3, 5, 10]);
const initial = {
  rule: 0,
  gate: 0,
  rival: -1,
  part: 2,
  cost: 10,
  tide: 5,
  k: 60,
  metric: 0,
  brule: 0,
  bgate: 0,
  bcost: 10,
  course: openingCourse(0, 0),
  moves: [],
  show: false,
};
function loadState(snapshot) {
  const input = snapshot?.privateContent?.version === 1 ? snapshot.privateContent.s : null;
  const fresh = { ...initial, moves: [] };
  if (!input) return fresh;
  for (const key of ["rule", "gate", "part", "k", "metric", "brule", "bgate", "course"]) {
    const v = input[key],
      limit = { part: 7, k: 60, course: 100 }[key] ?? 2;
    if (Number.isInteger(v) && v >= 0 && v <= limit) fresh[key] = v;
  }
  for (const key of ["cost", "bcost"]) if (fees.includes(input[key])) fresh[key] = input[key];
  if ([0, 1, 2].includes(input.rival) && input.rival !== fresh.rule) fresh.rival = input.rival;
  if ([0, 3, 5, 10].includes(input.tide)) fresh.tide = input.tide;
  const cs = lab.courses(fresh.brule, fresh.bgate);
  if (fresh.course >= cs.length) fresh.course = 0;
  const total = cs[fresh.course].length;
  if (
    Array.isArray(input.moves) &&
    input.moves.length <= total &&
    input.moves.every((side) => side === "stock" || side === "cash")
  ) {
    fresh.moves = input.moves.slice();
    fresh.show = !!fresh.moves.length && (input.show === true || input.moves.length === total);
  }
  return fresh;
}
let s = loadState(window.openai?.widgetState);
function persist() {
  const v = lab.tally(course(), s.moves, s.bcost);
  const record = {
    jump: {
      strategy: strategies[s.brule],
      filter: filters[s.bgate],
      costBps: s.bcost,
      completed: s.moves.length,
      playerNetROI: pct(v.player),
    },
    race: {
      strategy: strategies[s.rule],
      filter: filters[s.gate],
      opponent: strategies[s.rival] || "No filter",
      level: s.part + 1,
      costBps: s.cost,
      asOf: apple[lab.start(s.part) + s.k][0],
      tidePct: s.tide,
    },
    map: ["Filter effect", "Net ROI", "Max drawdown"][s.metric],
  };
  window.openai
    ?.setWidgetState?.({
      modelContent: record,
      privateContent: { version: 1, s: { ...s, moves: [...s.moves] } },
    })
    ?.catch(() => {});
}
const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
function evidence(i, rule, gate) {
  const v = lab.features[i - 1],
    row = apple[i - 1];
  const trigger = ["Close > 10-day mean", "Close ≤ 98% of 10-day mean", "Close > prior 10 highs"][rule];
  const cut = [v.ma, 0.98 * v.ma, v.high][rule];
  const decimal = Math.abs(v.c - cut) < 0.01 ? 4 : 2;
  const proof = "$" + v.c.toFixed(decimal) + (rule === 1 ? " ≤ " : " > ") + "$" + cut.toFixed(decimal);
  const test = ["Volume vs. prior 10-day mean", "Close vs. 20-day mean", "Latest visible fractal"][gate];
  const relation = (v, limit) => (v > limit ? " > " : v < limit ? " < " : " = ");
  const signal = [
    million(row[5]) + relation(row[5], v.vol) + million(v.vol),
    usd(v.c) + relation(v.c, v.slow) + usd(v.slow),
    row[6] ? (row[6] === 1 ? "Bottom" : "Top") + " · " + dateOf(row[7], false) : "None",
  ][gate];
  return { trigger, proof, test, signal, pass: v.pass[gate] };
}
function course() {
  return lab.courses(s.brule, s.bgate)[s.course];
}
function situation() {
  const list = course(),
    count = s.moves.length - (s.show ? 1 : 0),
    i = list[count];
  return { list, count, i, choice: s.show ? s.moves[count] : null, outcome: lab.puzzle(i, s.bcost) };
}
let jumpRequest = 0,
  pending = null,
  phase = 0;
function night() {
  const q = situation();
  jumpArt(
    by("night"),
    q.outcome,
    pending || q.choice,
    pending ? phase : s.show ? 1 : 0,
    s.moves.slice(0, q.count),
    q.list.length,
  );
}
function clues() {
  const { i } = situation();
  clueArt(by("closes"), i, false, s.brule, s.bgate);
  clueArt(by("feature"), i, true, s.brule, s.bgate);
}
function showJump() {
  const { i, list, count, choice, outcome: q } = situation();
  const { trigger, proof, test, signal } = evidence(i, s.brule, s.bgate);
  fill("case", dateOf(i - 1) + " close");
  fill("index", "Fork " + (count + 1) + " of " + list.length);
  fill("probe", trigger);
  fill("rule", proof);
  fill("check", test);
  fill("block", signal);
  clues();
  by("actions").hidden = s.show;
  by("round").hidden = !s.show;
  by("take").disabled = by("wait").disabled = !!pending;
  const totals = lab.tally(list, s.moves, s.bcost);
  output("user", totals.player);
  output("base", totals.base);
  let alt = "Purl stands between stock on the left and cash on the right. Both results are hidden.";
  if (s.show) {
    const end = count === list.length - 1;
    const chosen = choice === "stock";
    const result =
      (chosen ? "Stock " : "Cash ") +
      pct(chosen ? q.roi : 0) +
      " · " +
      (chosen ? "Cash " : "Stock ") +
      pct(chosen ? 0 : q.roi);
    fill("result", "You chose " + (chosen ? "stock" : "cash") + " · " + pct(chosen ? q.roi : 0));
    fill(
      "settle",
      "AAPL opens · " +
        dateOf(i, false) +
        " " +
        usd(q.price) +
        " → " +
        dateOf(i + 5, false) +
        " " +
        usd(q.end),
    );
    const n = lab.courses(s.brule, s.bgate).length;
    fill("next", end ? (s.course === n - 1 ? "Restart" : "New run") : "Next fork");
    fill("puzzle-note", (end ? "Run complete · " : "This jump · ") + result);
    alt = result + ". You chose " + choice + ". Cumulative net ROI " + pct(totals.player) + ".";
  } else {
    fill("result", "");
    fill("settle", "");
    fill(
      "puzzle-note",
      s.bgate === 2
        ? "Provisional top. The filter requires a bottom. Cash between forks."
        : "Last 10 sessions · Dashes mark today’s thresholds. Cash between forks.",
    );
  }
  by("night").setAttribute("aria-label", alt);
  night();
}
function stopJump() {
  cancelAnimationFrame(jumpRequest);
  jumpRequest = 0;
  phase = 0;
  pending = null;
}
function land() {
  s.moves = [...s.moves, pending];
  s.show = true;
  stopJump();
  showJump();
  if (by("night").getBoundingClientRect().width) by("next").focus({ preventScroll: true });
  persist();
}
function jump(side) {
  if (pending || s.show) return;
  pending = side;
  if (reduced()) {
    land();
    return;
  }
  by("take").disabled = by("wait").disabled = true;
  const start = performance.now();
  const frame = (t) => {
    phase = clamp((t - start) / 650, 0, 1);
    if (phase >= 1) {
      land();
      return;
    }
    night();
    jumpRequest = requestAnimationFrame(frame);
  };
  jumpRequest = requestAnimationFrame(frame);
}
by("take").addEventListener("click", () => jump("stock"));
by("wait").addEventListener("click", () => jump("cash"));
function island(e) {
  const box = by("night").getBoundingClientRect();
  const x = (e.clientX - box.left) / box.width,
    y = (e.clientY - box.top) / box.height;
  if (s.show || pending || y < 0.11 || y > 0.74) return null;
  if (x > 0.035 && x < 0.415) return "stock";
  if (x > 0.585 && x < 0.965) return "cash";
  return null;
}
by("night").addEventListener("click", (ev) => {
  const side = island(ev);
  if (side) jump(side);
});
by("night").addEventListener("pointermove", (ev) => {
  by("night").style.cursor = island(ev) ? "pointer" : "default";
});
host.querySelector(".cosmos").addEventListener("keydown", (ev) => {
  if (
    ev.target.tagName === "SELECT" ||
    ev.altKey ||
    ev.metaKey ||
    ev.ctrlKey ||
    s.show ||
    pending ||
    ev.repeat
  )
    return;
  if (ev.key === "ArrowLeft" || ev.key === "ArrowRight") {
    ev.preventDefault();
    ev.stopPropagation();
    jump(ev.key === "ArrowLeft" ? "stock" : "cash");
  }
});
by("next").addEventListener("click", () => {
  if (s.moves.length === course().length) {
    s.course = (s.course + 1) % lab.courses(s.brule, s.bgate).length;
    s.moves = [];
  }
  s.show = false;
  showJump();
  by("take").focus({ preventScroll: true });
  persist();
});
function raceData() {
  return lab.compare(s.part, s.rule, s.gate, s.cost, s.rival);
}
let animation = 0,
  progress = 0;
function stopRace() {
  cancelAnimationFrame(animation);
  animation = 0;
}
function renderRace(announce = true) {
  const set = raceData(),
    k = s.k;
  const { i, act } = set.a[k],
    rival = set.b[k];
  const { test, signal } = evidence(i, s.rule, s.gate);
  const prefix = dateOf(i) + " · ",
    versus = s.rival >= 0;
  const left = versus ? strategies[s.rule] : "Filtered",
    right = versus ? strategies[s.rival] : "Base rule";
  fill("alabel", left);
  fill("blabel", right);
  const short = [
    "Trend rides closes above the 10-day mean.",
    "Dip waits for 2% below the 10-day mean, then exits at the mean.",
    "Breakout enters above 10 highs, exits below 5 lows.",
  ];
  fill(
    "logic",
    versus
      ? short[s.rule] + " " + short[s.rival] + " Both use the filter for entry only."
      : rules[s.rule] + " Entry filter · " + conditions[s.gate],
  );
  const split = set.forks.some((x) => x === k);
  const crossed = s.tide ? set.a.find((v) => v.k <= k && v.dd <= -s.tide) : null;
  by("peak").hidden = by("cross").hidden = !s.tide;
  by("cross").disabled = !crossed;
  fill("cross", crossed ? "Crossed " + dateOf(crossed.i, false) : "Clear so far");
  by("cross").setAttribute(
    "aria-label",
    crossed
      ? "Go to first drawdown of at least " + s.tide + "% on " + dateOf(crossed.i)
      : "Drawdown under " + s.tide + "% so far",
  );
  const describe = (act) =>
    ({ enter: "enter", exit: "exit", blocked: "skip", flat: "cash", held: "hold" })[act];
  let detail = left + " · " + describe(act) + " / " + right + " · " + describe(rival.act);
  if (split && !versus) detail = "Entry skipped · " + test + " " + signal;
  if (k === 60)
    detail =
      "Finish · " + set.forks.length + " split" + (set.forks.length === 1 ? "" : "s") + " · Both in cash";
  fill("at", prefix + detail);
  if (split && !animation) {
    const section = lab.untilRejoin(set, k);
    fill(
      "until",
      "Until positions match on " +
        dateOf(set.a[section.end].i, false) +
        " · " +
        left +
        " " +
        pct(section.left) +
        " / " +
        right +
        " " +
        pct(section.right),
    );
  } else if (crossed && crossed.k === k) {
    fill(
      "until",
      "Peak " + usd(crossed.peak) + " → " + usd(100 + crossed.roi) + " · Drawdown " + pct(crossed.dd),
    );
  } else {
    fill(
      "until",
      versus
        ? "Shared entry filter · " + conditions[s.gate]
        : period(s.part) + " · Flags show when the positions split.",
    );
  }
  by("time").value = String(k);
  by("time").setAttribute("aria-valuetext", prefix + detail);
  fill("play", animation ? "Pause" : k === 60 ? "Replay" : k === 0 ? "Play" : "Resume");
  by("split").disabled = !set.forks.length;
  fill(
    "split",
    !set.forks.length
      ? "No splits"
      : k === 60 || k < set.forks[0]
        ? "First split"
        : k >= set.forks.at(-1)
          ? "To finish"
          : "Next split",
  );
  const edge = set.a[k].roi - rival.roi;
  for (const id of ["a", "b", "h"]) {
    const v = set[id][k];
    output(id, v.roi);
    fill(id + "-d", pct(v.deepest));
    fill(id + "-b", v.buys);
  }
  const benefit = (versus ? "Strategy gap " : "Filter effect ") + diff(edge);
  if (announce) {
    by("edge").setAttribute("aria-live", "polite");
    by("canvas").setAttribute(
      "aria-label",
      period(s.part) +
        ". " +
        prefix +
        detail +
        ". Net returns. " +
        left +
        " " +
        pct(set.a[k].roi) +
        ", " +
        right +
        " " +
        pct(rival.roi) +
        ". " +
        benefit +
        ".",
    );
  } else by("edge").setAttribute("aria-live", "off");
  fill(
    "edge",
    benefit + " · " + (Math.abs(edge) < 0.005 ? "Even" : (edge > 0 ? left : right) + " ahead"),
  );
  runArt(by("canvas"), set, animation ? progress : k);
}
function seek(k, save = true) {
  stopRace();
  s.k = k;
  progress = k;
  renderRace();
  if (save) persist();
}
by("time").addEventListener("input", (e) => seek(e.target.valueAsNumber, false));
by("time").addEventListener("change", persist);
by("split").addEventListener("click", () => {
  const ks = raceData().forks;
  if (ks.length) seek(s.k === 60 ? ks[0] : (ks.find((x) => x > s.k) ?? 60));
});
by("cross").addEventListener("click", () => {
  const fall = raceData().a.find((v) => v.k <= s.k && v.dd <= -s.tide);
  if (s.tide && fall) seek(fall.k);
});
by("play").addEventListener("click", () => {
  if (animation) {
    seek(s.k);
    return;
  }
  const zero = s.k === 60 ? 0 : s.k,
    t0 = performance.now();
  s.k = zero;
  progress = zero;
  function frame(t) {
    progress = clamp(zero + (t - t0) / 143, 0, 60);
    if (progress === 60) {
      seek(60);
      return;
    }
    const k = Math.floor(progress);
    if (k !== s.k) {
      s.k = k;
      renderRace(false);
    } else if (!reduced()) runArt(by("canvas"), raceData(), progress);
    animation = requestAnimationFrame(frame);
  }
  animation = requestAnimationFrame(frame);
  renderRace(false);
});
const cells = [],
  globes = [];
for (let w = 0; w < 8; w++) {
  const div = document.createElement("div"),
    medallion = document.createElement("canvas");
  div.className = "period";
  medallion.setAttribute("aria-hidden", "true");
  const label = document.createElement("span");
  div.append(medallion, label);
  by("map").append(div);
  globes.push([medallion, w, label]);
  for (let j = 0; j < 3; j++) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "mapcell";
    b.addEventListener("click", () => {
      stopRace();
      s.part = w;
      s.rule = j;
      s.rival = -1;
      s.k = 60;
      syncSelects();
      renderRace();
      showMap();
      persist();
    });
    by("map").append(b);
    cells.push({ w, j, b });
  }
}
function showMap() {
  fill(
    "mapkey",
    [
      "Filtered ROI minus base ROI · percentage points (pp)",
      "Net ROI with the filter · % after fees",
      "Filtered account · worst decline from a peak at opens (%)",
    ][s.metric],
  );
  const score = [0, 0, 0];
  const compare = lab.compare(s.part, s.rule, s.gate, s.cost);
  for (const { w, j, b } of cells) {
    const { a, b: base, delta } = lab.compare(w, j, s.gate, s.cost);
    const x = [delta, a[60].roi, a[60].deepest][s.metric],
      u = s.metric ? "%" : " pp";
    if (s.rule === j) score[delta > 0.005 ? 0 : delta < -0.005 ? 1 : 2]++;
    const v = Math.round(Math.min(24, (Math.abs(x) / (s.metric === 0 ? 8 : 20)) * 24));
    const intensity = Math.abs(x) < 0.005 ? 0 : 6 + v;
    const color = ink(x);
    b.style.background = "color-mix(in srgb, " + color + " " + intensity + "%, var(--well))";
    b.style.color = color;
    b.textContent = signed(x);
    b.setAttribute("aria-pressed", String(w === s.part && j === s.rule));
    b.setAttribute(
      "aria-label",
      "Level " +
        (w + 1) +
        ", " +
        period(w) +
        ", " +
        strategies[j] +
        ", " +
        ["filter effect", "net ROI", "max drawdown"][s.metric] +
        " " +
        signed(x) +
        u +
        ". Base " +
        pct(base[60].roi) +
        ", filtered " +
        pct(a[60].roi),
    );
  }
  fill("mtitle", strategies[s.rule] + " · L" + (s.part + 1) + " · Filter " + diff(compare.delta));
  fill("mrange", period(s.part));
  fill(
    "numbers",
    "Base " +
      pct(compare.b[60].roi) +
      " → Filtered " +
      pct(compare.a[60].roi) +
      " · Buy & hold " +
      pct(compare.h[60].roi),
  );
  fill(
    "stability",
    (s.gate === 2 ? "Provisional Chan bottom" : filters[s.gate]) +
      " on " +
      strategies[s.rule] +
      " · Higher ROI in " +
      score[0] +
      ", lower in " +
      score[1] +
      ", tied in " +
      score[2] +
      ".",
  );
  for (const [c, i, label] of globes) {
    label.textContent = "L" + (i + 1) + " · " + signed(lab.path(i, 3, -1, s.cost)[60].roi);
    planet(c, i);
  }
}
const keys = {
  strat: "rule",
  gate: "gate",
  rival: "rival",
  world: "part",
  cost: "cost",
  tide: "tide",
  mgate: "gate",
  mcost: "cost",
  measure: "metric",
  bstrat: "brule",
  bgate: "bgate",
  bcost: "bcost",
};
function syncSelects() {
  if (s.rival === s.rule) s.rival = -1;
  const rivals = [0, 1, 2].filter((j) => j !== s.rule);
  options(["rival"], ["No filter", ...rivals.map((i) => strategies[i])], [-1, ...rivals]);
  for (const [id, key] of Object.entries(keys)) by(id).value = String(s[key]);
}
for (const [id, key] of Object.entries(keys)) {
  by(id).addEventListener("change", () => {
    s[key] = Number(by(id).value);
    if (key.startsWith("b")) {
      stopJump();
      if (key !== "bcost") {
        s.course = openingCourse(s.brule, s.bgate);
        s.moves = [];
        s.show = false;
      }
      showJump();
    } else {
      stopRace();
      syncSelects();
      if (key === "part") s.k = 60;
      renderRace();
      showMap();
    }
    persist();
  });
}
function redraw() {
  night();
  clues();
  runArt(by("canvas"), raceData(), animation ? progress : s.k);
  for (const [c, i] of globes) planet(c, i);
}
function paintAll() {
  syncSelects();
  renderRace();
  showMap();
  showJump();
}
paintAll();
const observer = new ResizeObserver(redraw);
for (const el of [by("canvas"), by("night"), globes[0][0]]) observer.observe(el);
matchMedia("(prefers-color-scheme: dark)").addEventListener("change", redraw);
new MutationObserver(redraw).observe(document.documentElement, {
  attributes: true,
  attributeFilter: ["class", "style", "data-theme"],
});
new MutationObserver(() => {
  if (by("canvas").closest("section").hidden && animation) seek(s.k);
  if (by("night").closest("section").hidden && pending) land();
  redraw();
}).observe(host.querySelector(".viz-carousel"), {
  subtree: true,
  attributes: true,
  attributeFilter: ["hidden"],
});
window.addEventListener("openai:set_globals", (ev) => {
  const update = ev.detail?.globals;
  if (!update || !("widgetState" in update)) return;
  const restored = loadState(update.widgetState);
  if (JSON.stringify(restored) === JSON.stringify(s)) return;
  stopJump();
  stopRace();
  s = restored;
  paintAll();
});
if (globalThis.Tweak) {
  host.querySelector(".cosmos").setAttribute("aria-label", "Blind jump");
  host.querySelector(".fabric").setAttribute("aria-label", "Ghost race");
  const t = new Tweak({ container: host.querySelector(".cosmos"), onChange: redraw });
  t.addToggle(art, "stars", { label: "Starlight" });
  const p = new Tweak({ container: host.querySelector(".fabric"), onChange: redraw });
  p.addToggle(art, "flags", { label: "Split flags" });
  p.addToggle(art, "stitches", { label: "Yarn stitches" });
}
