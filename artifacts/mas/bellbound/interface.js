// The HUD, play cards, and paused data map are part of the same cloth set.
const cream = "#ffefc6",
  navy = "#1b3a47",
  pine = "#13716b";
function hotspot(key, x, y, w, h, action, label = key) {
  targets.push({ key, x, y, w, h, action, label });
  return (pointer.x >= x && pointer.x <= x + w && pointer.y >= y && pointer.y <= y + h) || focusKey === key;
}
function under(x, y) {
  return [...targets].reverse().find((t) => x >= t.x && x < t.x + t.w && y >= t.y && y < t.y + t.h);
}
function icon(key, x, y, s, c) {
  stack(x, y, 0, s);
  if (key === "pause") {
    for (const k of [-1, 1]) box(k * 6 - 3.2, -11, 6.4, 22, 2.5, c);
  } else if (key === "play") fill(poly([-7, -12, 12, 0, -7, 12]), c);
  else if (key === "chart") {
    for (let i = -1; i <= 1; i++) {
      let u = i * 9,
        v = [3, -4, 0][i + 1];
      line(u, v - 10, u, v + 10, c, 1.95);
      box(u - 2.9, v - 6, 5.8, 12, 1.5, c);
    }
  } else if (key === "sound" || key === "mute") {
    fill("M-13 -4 L-8 -4 L-1 -11 L-1 11 L-8 4 H-13Z", c);
    if (key === "sound") pen("M4 -6 Q11 0 4 6 M8 -10 Q19 0 8 10", c, 2.8);
    else pen("M4 -5 L13 5 M4 5 L13 -5", c, 2.8);
  } else if (key === "close") pen("M-8 -8 L8 8 M-8 8 L8 -8", c, 3);
  else if (key === "restart") pen("M-11 0 A11 11 0 1 1 -7 8 M-12 -8 L-11 1 L-3 -2", c, 3);
  else if (key === "left" || key === "right" || key === "jump") {
    ctx.rotate(key === "left" ? -P / 2 : key === "right" ? P / 2 : 0);
    pen("M-10 2 L0 -9 L10 2 M0 -9 V11", c, 4.2);
  }
  pop();
}
function roundButton(key, x, y, r, kind, action, name) {
  const over = hotspot(key, x - r - 3, y - r - 3, r * 2 + 6, r * 2 + 6, action, name);
  stack(x, y, 0, over ? 1.06 : 1);
  cloth(oval(0, 0, r), over ? "#da572e" : navy, 4, "weave");
  stitch(oval(0, 0, r - 5), "#fff2c6a1", 1.4, [4, 4]);
  icon(kind, 0, 0, r / 28, cream);
  pop();
}
function hud() {
  const tight = compact(),
    side = tight ? 18 : 30,
    top = tight ? 20 : 23;
  const d = level.days[sessionUnder(hero.x)],
    a = tight ? 245 : 305,
    h = tight ? 77 : 86;
  patch(side, top, a, h, 19, navy, 5);
  let cx = side + 17;
  if (!tight) {
    const med = starPath(cx + 30, top + 42, 34, 12, 0.9);
    fill(med, "#b86734");
    pen(med, "#fbd277", 2.4);
    pen(oval(cx + 30, top + 42, 23), "#ffd685", 1.8);
    txt("0" + (chapter + 1), cx + 30, top + 43, 23, "#fff5c8");
    cx += 76;
  }
  txt(
    theme.name,
    cx,
    top + (tight ? 25 : 30),
    tight ? 22 : 23,
    cream,
    "left",
    "display",
    800,
    a - (cx - side) - 14,
  );
  txt(
    level.source.symbol + "   " + dateLabel(d.date) + "   " + cash(d.c),
    cx,
    top + (tight ? 51 : 57),
    tight ? 15 : 14,
    "#a7e5d2",
    "left",
    "mono",
    700,
    a - (cx - side) - 14,
  );
  const sx = tight ? side : W / 2 - 131,
    sy = tight ? top + h + 12 : top + 3,
    ss = tight ? 0.82 : 1;
  stack(sx, sy, 0, ss);
  patch(0, 0, 262, 65, 26, navy, 4);
  buttonCoin(33, 33, 1.08, 0, true);
  txt(String(level.buttons).padStart(2, "0"), 76, 34, 25, "#ffefbd");
  line(109, 12, 109, 54, "#d6ebd347", 1.5, [3, 4]);
  for (let i = 0; i < 3; i++) volumeStar(137 + i * 44, 32, 19, 0, level.pins[i].taken);
  pop();
  let y = top + 33,
    step = tight ? 66 : 74,
    r = tight ? 27 : 29;
  roundButton("map", W - side - r - step * 2, y, r, "chart", openChart, "Market map · C");
  roundButton(
    "sound",
    W - side - r - step,
    y,
    r,
    sound ? "sound" : "mute",
    () => mute(!sound),
    "Toggle sound · M",
  );
  roundButton("pause", W - side - r, y, r, "pause", pause, "Pause · Escape");
  if (!tight && screen !== "title") {
    let bx = W / 2 - 115,
      by = top + 81;
    line(bx, by, bx + 230, by, "#3b495577", 7);
    line(bx, by, bx + 230, by, "#d5be91", 4);
    const f = clamp((hero.x - level.days[0].x) / (level.end - level.days[0].x), 0, 1);
    line(bx, by, bx + f * 230, by, "#ffdb65", 4);
    for (let j of [16, 33])
      brass(bx + ((level.days[j].x - level.days[0].x) / (level.end - level.days[0].x)) * 230, by, 4.8);
    dot(bx + f * 230, by, 7, "#15374d");
    dot(bx + f * 230, by, 4.3, "#fff2ac");
  }
  if (message && !lens) {
    let y = tight ? 200 : 149;
    stack(W / 2, y);
    fade(min(1, message.left * 3, (message.total - message.left) * 7));
    patch(-203, -21, 406, 42, 13, navy, 3);
    txt(message.str, 0, 1, 17, cream, "center", "body", 700, 375);
    pop();
  }
}
function brand() {
  let x = compact() ? W * 0.48 : W * 0.344,
    y = compact() ? 231 + horizon() * 0.58 : 219;
  let s = clamp(W / 1410, 0.64, 1.12),
    swing = quiet ? 0 : 0.012 * sin(time * 1.5);
  stack(x, y, swing, s);
  for (let k of [-1, 1]) thread(poly([k * 226, -69, k * 262, -505], false), "#b88b59", 4);
  // A cut-paper mail ribbon hanging from the sky.
  const tail = poly([-281, 2, -354, -18, -330, 22, -358, 61, -271, 48]);
  for (let i of [-1, 1]) {
    stack(0, 0, 0, i, 1);
    cloth(tail, "#b84330", 5);
    stitch("M-282 11 L-342 -8 L-323 22 L-344 51 L-281 40", "#ffd09b", 1.75, [4, 4]);
    pop();
  }
  const banner = path(
    "M-295 -54 Q-294 -67 -278 -69 Q0 -105 278 -69 Q294 -67 295 -54 L295 41 Q293 52 275 54 Q0 23 -275 54 Q-295 53 -295 41Z",
  );
  cloth(banner, "#1d4657", 9, "weave");
  stack(0, -1, 0, 0.966, 0.86);
  stitch(banner, "#ffce83", 2.25, [7, 6]);
  pop();
  for (let k of [-1, 1]) brass(k * 225, -65, 7);
  const name = "BELLBOUND",
    widths = [59, 54, 50, 49, 60, 68, 61, 63, 60];
  let px = -widths.reduce((a, b) => a + b, 0) * 0.5;
  for (let j = 0; j < name.length; j++) {
    const w = widths[j],
      c = name[j];
    stack(px + w / 2, -14 + pow((j - 4) / 4, 2) * 10, 0.035 * sin(j * 4.5) - 0.014 * (j - 4));
    shade("#211a2ea1", 1, 4, 3);
    txt(c, 1, 5, 84, "#694134", "center", "display", 1000, w - 2);
    noShade();
    txt(c, 0, 2.4, 84, "#ce7e3e", "center", "display", 1000, w - 2);
    txt(c, 0, -1.5, 84, j === 5 ? "#ffd369" : "#fff0c5", "center", "display", 1000, w - 2);
    if (j === 5) {
      dot(0, -3, 13, "#184453");
      spark(0, -3, 10, "#ffc359");
    }
    pop();
    px += w;
  }
  patch(-191, 40, 382, 47, 14, "#bd4933", 5, "#ffc797");
  labelSpacing("RING THE CLOSING BELL", 0, 64, 18, "#fff5ce", 1.65);
  pop();
}
function startHints() {
  if (touch) return;
  let s = min(1, (W - 30) / 746);
  stack(W / 2, H - 56, 0, s);
  patch(-365, -28, 730, 58, 21, "#1a3744", 4);
  const keycap = (x, t, width = 38) => {
    box(x, -14, width, 32, 6, "#a88961");
    box(x, -16, width, 30, 6, "#fff0c9");
    txt(t, x + width / 2, 0, 16, navy);
  };
  keycap(-345, "←");
  keycap(-302, "→");
  txt("Run", -253, 1, 18, cream, "left");
  keycap(-189, "Space", 73);
  txt("Jump twice", -104, 1, 18, cream, "left");
  keycap(27, "C");
  txt("Chart", 77, 1, 18, cream, "left");
  keycap(164, "L");
  txt("Price lens", 214, 1, 18, cream, "left");
  pop();
}
function mobileKeys() {
  if (!touch) return;
  const base = H - (W < 900 ? 97 : 87),
    r = clamp(H * 0.07, 54, 76);
  for (const [key, x] of [
    ["left", 28 + r],
    ["right", 53 + 3 * r],
    ["jump", W - 34 - r],
  ]) {
    let active = [...fingers.values()].includes(key);
    let k = key === "jump" ? 1.12 : 1;
    hotspot("touch-" + key, x - r * k - 10, base - r * k - 12, 2 * r * k + 20, 2 * r * k + 24, () => {}, key);
    stack(x, base, 0, k * (active ? 0.92 : 1));
    fade(active ? 0.99 : 0.86);
    cloth(oval(0, 0, r), key === "jump" ? "#cc4c32" : "#163a49", 5, "felt");
    stitch(oval(0, 0, r - 8), cream, 2, [7, 6]);
    icon(key, 0, 0, r / 23, cream);
    pop();
  }
  if (screen === "title") {
    stack(W / 2, H - 2 * r - 113);
    patch(-214, -23, 428, 46, 14, navy, 3);
    txt("Hold → to run    •    Tap ↑ twice to soar", 0, 1, 18, cream);
    pop();
  }
}
function priceLens() {
  // A local linear axis shares the platform transform. Landings never change.
  const ds = level.days;
  rect(cam, 129, W, 599, "#14263c8f");
  let step = (level.top - level.bot) / 6;
  if (!level.source.local) step = level.top - level.bot > 22 ? 5 : 2;
  for (
    let start = ceil(level.bot / step) * step, j = 0, v = start;
    v <= level.top && j < 12;
    j++, v = start + j * step
  ) {
    let y = level.fy(v);
    line(cam, y, cam + W, y, "#fff6d85a", 1.45, [7, 6]);
    box(cam + 9, y - 13, 59, 26, 6, navy);
    txt(level.source.local ? cash(v) : "$" + v, cam + 39, y, 15, cream, "center", "mono", 700, 55);
  }
  let curve = new Path2D();
  for (const d of ds) {
    curve.lineTo(d.x, d.y);
    if (d.x < cam - 55 || d.x > cam + W + 55) continue;
    const y = level.fy(d.o),
      c = d.up === null ? "#c8d3ee" : d.up ? "#9affd2" : "#ffa382";
    line(d.x, level.fy(d.h), d.x, level.fy(d.l), c, 3);
    rect(d.x - 13, min(y, d.y), 26, max(abs(y - d.y), 1.45), c);
    dot(d.x, d.y, 5, "#fff4b1");
  }
  pen(curve, "#273041a8", 7);
  pen(curve, "#ffed9b", 3.75);
  stack(cam + W / 2, 182);
  patch(-218, -24, 436, 48, 13, navy, 3);
  txt(
    "Daily closes  ·  OHLC candles  ·  " + (level.source.local ? level.source.symbol : "USD"),
    0,
    1,
    19,
    cream,
    "center",
    "body",
    800,
    405,
  );
  pop();
}
function backdrop(w, h) {
  rect(0, 0, W, H, "#0f203a87");
  stack(W / 2, H / 2, 0, min(1, (W - 34) / w, (H - 36) / h));
  const p = roundPath(-w / 2, -h / 2, w, h, 34);
  cloth(p, "#f9edcf", 14, "paper");
  stitch(roundPath(-w / 2 + 11, -h / 2 + 11, w - 22, h - 22, 26), "#9462479c", 2, [7, 6]);
}
function panelButton(key, x, y, w, h, title, fn, primary = false, small = false) {
  // Preserve the CSS hit region even when the whole card is reduced for touch.
  const z = ctx.getTransform(),
    sx = z.a / S,
    sy = z.d / S;
  const bx = (z.e + z.a * x) / S,
    by = (z.f + z.d * y) / S;
  let hover = hotspot(key, bx, by, w * sx, h * sy, fn, title);
  patch(x, y - (hover ? 2 : 0), w, h, 15, hover ? "#b9482c" : primary ? pine : navy, hover ? 6 : 3);
  txt(
    title,
    x + w / 2,
    y + h / 2 + 1 - (hover ? 2 : 0),
    small ? 16 : 21,
    cream,
    "center",
    "body",
    800,
    w - 17,
  );
}
function titleLine(head, tag, y) {
  labelSpacing(tag, 0, y, 15, "#985035", 2.4);
  txt(head, 0, y + 43, 38, navy, "center", "display", 800, 651);
  for (let s of [-1, 1]) {
    line(145 * s, y, 217 * s, y, "#b38150", 1.5);
    spark(222 * s, y, 8, "#b38150");
  }
}
function paused() {
  if (pocket()) return smallPause();
  backdrop(759, 692);
  titleLine("Sky Post", "ROUTE BOOK", -303);
  for (let i = 0; i < 3; i++) {
    let x = -328 + i * 222;
    const pc = conf[i],
      s = sessions[i * 50],
      e = sessions[i * 50 + 49],
      has = options[i + "@" + i * 50];
    stack(x, -197);
    let bg = roundPath(0, 0, 211, 137, 16);
    cut(bg, vgrad(0, 137, ...pc.sky), 3);
    stack();
    ctx.clip(bg);
    dot(153, 39, 23, pc.sun);
    fill(poly([0, 115, 68, 39, 138, 122, 170, 75, 222, 116, 222, 140, 0, 140]), pc.peakShade);
    fill(poly([46, 64, 68, 39, 92, 68, 70, 57, 64, 67, 56, 58]), pc.snow);
    fill(poly([-12, 115, 26, 90, 98, 134, 183, 78, 235, 127, 235, 148, -12, 148]), pc.near);
    texture(bg);
    pop();
    stitch(roundPath(6, 6, 199, 125, 12), "#fff5d1b2", 1.5, [5, 5]);
    txt("0" + (i + 1), 24, 24, 21, i === 2 ? cream : navy);
    if (has?.clear) for (let j = 0; j < 3; j++) volumeStar(126 + j * 27, 20, 12, 0, j < has.stars);
    txt(dateLabel(s[0]) + " – " + dateLabel(e[0]), 105, 110, 15, cream);
    pop();
    panelButton(
      "level" + i,
      x,
      -49,
      211,
      50,
      pc.name,
      () => begin(i),
      !level.source.local && i === biome && courseStart === i * 50,
      true,
    );
  }
  txt("One platform per trading session. The top is the closing price.", 0, 36, 18, navy);
  txt("Mint closed up, coral down, slate flat. Market closures make gaps.", 0, 64, 18, navy);
  txt("Jump on the wind-up bugs. Gold spools launch you to the high path.", 0, 92, 18, navy);
  txt("Each star marks the busiest session in its section by share volume.", 0, 120, 18, navy);
  panelButton(
    "music",
    -328,
    153,
    211,
    48,
    "Music  " + (music ? "on" : "off"),
    () => mixMusic(!music),
    false,
    true,
  );
  panelButton(
    "quiet",
    -106,
    153,
    211,
    48,
    quiet ? "Less motion" : "Full motion",
    () => {
      quiet = !quiet;
      saveOptions();
    },
    false,
    true,
  );
  panelButton(
    "lens",
    116,
    153,
    211,
    48,
    lens ? "Hide price lens" : "Show price lens",
    () => {
      lens = !lens;
      resume();
    },
    false,
    true,
  );
  panelButton("resume", -328, 218, 211, 55, "Resume", resume, true);
  panelButton("restart", -106, 218, 211, 55, "Restart", () => begin(biome, courseStart, false, level.source));
  panelButton("market", 116, 218, 211, 55, "Market map", openChart);
  txt(
    "R   Last flag     ·     M   Sound     ·     F   Full screen     ·     Esc   Back",
    0,
    303,
    15,
    "#554434",
    "center",
    "body",
    700,
    671,
  );
  pop();
}
let chartRegion = null,
  chartSource = 0;
function chartPick(x) {
  if (!chartRegion) return;
  let cc = chartRegion;
  chartAt = clamp(round((x - cc.left) / cc.step), 0, 49);
}
function marketMap() {
  if (pocket()) return smallChart();
  backdrop(954, 691);
  const d = level.days[chartAt];
  titleLine(level.source.symbol + "   /   " + theme.name, "MARKET MAP", -302);
  let x0 = -388,
    x1 = 402,
    dx = (x1 - x0) / 49,
    yTop = -152,
    yEnd = 70;
  const z = ctx.getTransform();
  chartRegion = {
    left: (z.e + x0 * z.a) / S,
    step: (z.a * dx) / S,
    y1: (z.f + z.d * yTop) / S,
    y2: (z.f + z.d * 153) / S,
  };
  txt(
    dateLabel(d.date, true) +
      "      O " +
      cash(d.o) +
      "    H " +
      cash(d.h) +
      "    L " +
      cash(d.l) +
      "    C " +
      cash(d.c) +
      "    Vol " +
      prettyVolume(d.v),
    0,
    -212,
    17,
    navy,
    "center",
    "mono",
    700,
    856,
  );
  const y = (v) => yTop + ((level.top - v) / (level.top - level.bot)) * (yEnd - yTop);
  box(-437, -184, 874, 342, 15, navy);
  for (let i = 0; i < 5; i++) {
    let n = mix(level.top, level.bot, i * 0.25),
      yy = y(n);
    line(x0 - 16, yy, x1 + 11, yy, "#d9eddfa1", 0.84, [2, 6]);
    txt(n.toFixed(1), -402, yy, 12, "#d1e7de", "right", "mono", 600, 30);
  }
  line(x0 - 10, 83, x1 + 10, 83, "#e5f6ea36", 1.3);
  let p = new Path2D();
  for (let i = 0; i < 50; i++) {
    const v = level.days[i],
      xx = x0 + i * dx,
      clr = v.up === null ? "#bcd7de" : v.up ? "#7dd4b7" : "#ff967b";
    if (i === chartAt) {
      box(xx - 7.5, yTop - 15, 15, 303, 5, "#fff3c42e");
      line(xx, yTop - 17, xx, 133, cream, 0.85, [3, 3]);
    }
    if (i === sessionUnder(hero.x)) {
      fill(poly([xx - 6, yTop - 24, xx + 6, yTop - 24, xx, yTop - 15]), "#ffd654");
    }
    line(xx, y(v.l), xx, y(v.h), clr, 1.65);
    rect(xx - 4, min(y(v.o), y(v.c)), 8, max(1.35, abs(y(v.o) - y(v.c))), clr);
    let high = v.ratio * 45;
    rect(xx - 4.5, 132 - high, 9, high, "#80b1b4");
    if (level.pins.some((b) => b.i === i)) fill(starPath(xx, 131 - high, 7.4), "#ffce58");
    if ([0, 10, 20, 30, 40, 49].includes(i)) txt(dateLabel(v.date), xx, 144, 12.6, "#e9e1c9");
    p.lineTo(xx, y(v.c));
  }
  pen(p, "#ffe197", 1.65);
  txt("Close line   ·   Gold pointer = fox   ·   Stars = section volume peaks", 0, 185, 17, navy);
  txt(
    level.source.local
      ? "One candle per session. Gaps are capped at three missing days."
      : "One day per candle here. On the course, each closed day adds a gap.",
    0,
    213,
    16,
    navy,
  );
  panelButton("prevBar", -415, 240, 97, 51, "←", () => (chartAt = max(0, chartAt - 1)));
  panelButton("nextBar", -309, 240, 97, 51, "→", () => (chartAt = min(49, chartAt + 1)));
  panelButton("course", -198, 240, 209, 51, "New dates", atlasView);
  panelButton("toggleLens", 24, 240, 187, 51, lens ? "Lens off" : "Lens on", () => {
    lens = !lens;
    resume();
  });
  panelButton("backChart", 224, 240, 190, 51, "Resume", resume, true);
  txt(
    level.source.local
      ? "Your CSV   ·   Daily OHLCV in the original units   ·   Historical replay"
      : "Daily OHLCV in USD and shares   ·   Plotly Apple sample   ·   Historical replay",
    0,
    315,
    14,
    "#644932",
  );
  pop();
}
function atlasView() {
  draft = level.source;
  fileStatus = "";
  chartSource = courseStart;
  changeMode("atlas");
}
function atlas() {
  if (pocket()) return smallAtlas();
  backdrop(820, 716);
  titleLine("Cut a new trail", draft.symbol + "  /  50 SESSIONS", -311);
  const raw = draft.rows.slice(chartSource, chartSource + 50),
    closes = raw.map((d) => d[4]),
    a = min(...closes),
    b = max(...closes);
  txt(dateLabel(raw[0][0], true) + "   —   " + dateLabel(raw.at(-1)[0], true), 0, -216, 23, pine);
  stack(0, -90);
  box(-354, -98, 708, 165, 16, navy);
  for (let i = 0; i < 50; i++) {
    let x = -335 + i * 13.47,
      high = b === a ? 75 : 22 + (100 * (closes[i] - a)) / (b - a);
    box(
      x,
      43 - high,
      11,
      high,
      3,
      raw[i][4] === raw[i][1] ? "#c3d7e4" : raw[i][4] > raw[i][1] ? "#79d3b1" : "#f9846c",
    );
    box(x, 43 - high, 11, 3, 1, "#fff6c9");
  }
  pop();
  txt("Choose a starting session   ·   " + (chartSource + 1) + " of " + draft.rows.length, 0, 7, 17, navy);
  for (let [i, k] of [-50, -1, 1, 50].entries()) {
    panelButton(
      "nudge" + i,
      -347 + 175 * i,
      33,
      164,
      49,
      (k < 0 ? "−" : "+") + abs(k) + (abs(k) > 1 ? " days" : " day"),
      () => (chartSource = clamp(chartSource + k, 0, draft.rows.length - 50)),
    );
  }
  panelButton("loadCsv", -347, 107, 334, 50, "Open my CSV", chooseFile);
  panelButton("sample", -2, 107, 349, 50, "Use Apple sample", () => {
    draft = sampleSet;
    chartSource = biome * 50;
    fileStatus = "";
    loadSerial++;
  });
  txt(
    "Daily CSV   ·   Date (YYYY-MM-DD), Open, High, Low, Close, Volume",
    0,
    187,
    17,
    navy,
    "center",
    "body",
    700,
    704,
  );
  txt(
    fileStatus || "50 or more rows. Your file stays on this device.",
    0,
    215,
    16,
    fileStatus ? "#954127" : pine,
    "center",
    "body",
    700,
    704,
  );
  panelButton("returnMap", -347, 255, 198, 50, "Back", openChart);
  panelButton(
    "playNew",
    -136,
    255,
    483,
    50,
    "Play these dates   ·   " + theme.name,
    () => begin(biome, chartSource, false, draft),
    true,
  );
  pop();
}
function delivered() {
  backdrop(736, 606);
  const last = chapter === 2 && courseStart === 100 && !level.source.local;
  titleLine(last ? "Starlace delivered!" : "Closing bell rung!", theme.name.toUpperCase(), -253);
  for (let i = 0; i < 3; i++) volumeStar((i - 1) * 108, -108, 46, time + i, level.pins[i].taken);
  txt(dateLabel(level.days[0].date, true) + "   —   " + dateLabel(level.last.date, true), 0, -28, 20, navy);
  buttonCoin(-184, 20, 1, 0, true);
  txt(
    level.buttons + " / " + level.coins.length + " buttons     •     " + level.tries + " retries",
    20,
    22,
    21,
    navy,
  );
  txt(
    "You crossed 50 trading days and " + level.days.filter((d) => d.closed).length + " market breaks.",
    0,
    69,
    18,
    navy,
  );
  txt(
    "First close   " + cash(level.days[0].c) + "      Last close   " + cash(level.last.c),
    0,
    104,
    18,
    pine,
    "center",
    "mono",
  );
  let ordinary = courseStart === chapter * 50 && !level.source.local;
  const advance = () => {
    if (ordinary) begin((chapter + 1) % 3);
    else
      begin(
        chapter,
        courseStart + 50 <= level.source.rows.length - 50 ? courseStart + 50 : 0,
        false,
        level.source,
      );
  };
  panelButton(
    "next",
    -297,
    146,
    594,
    57,
    last
      ? "Back to Thimble Peaks"
      : ordinary
        ? "Next   ·   " + conf[(chapter + 1) % 3].name
        : courseStart + 100 <= level.source.rows.length
          ? "Next 50 sessions"
          : "Back to the first 50",
    advance,
    true,
  );
  panelButton("retry", -297, 216, 288, 49, "Play again", () =>
    begin(chapter, courseStart, false, level.source),
  );
  panelButton("mapFinish", 5, 216, 292, 49, "Route book", () => {
    begin(chapter, courseStart, false, level.source);
    pause();
  });
  pop();
}
function draw() {
  ctx.setTransform(S, 0, 0, S, 0, 0);
  targets = [];
  renderCourse();
  if (mode === "run") {
    if (screen === "title") {
      brand();
      startHints();
    }
    hud();
    mobileKeys();
    let t = under(pointer.x, pointer.y);
    if (t && !touch && t.label && !t.key.startsWith("touch")) {
      let x = clamp(t.x + t.w / 2, 92, W - 94);
      box(x - 89, t.y + t.h + 10, 178, 30, 12, navy);
      txt(t.label, x, t.y + t.h + 26, 15, cream);
    }
  } else if (mode === "pause") paused();
  else if (mode === "chart") marketMap();
  else if (mode === "atlas") atlas();
  else if (mode === "finish") delivered();
  canvas.style.cursor = under(pointer.x, pointer.y) ? "pointer" : "default";
}
