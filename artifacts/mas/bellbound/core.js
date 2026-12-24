// Logical units are independent of the backing buffer and display zoom.
const canvas = document.querySelector("#game"),
  live = document.querySelector("#live");
let ctx = canvas.getContext("2d", { alpha: false }),
  W = 1440,
  H = 810,
  S = 1,
  touch = matchMedia("(pointer:coarse)").matches;
const P = Math.PI,
  TAU = 2 * P,
  { sin, cos, abs, min, max, sqrt, floor, ceil, round, pow } = Math;
const clamp = (x, a, b) => min(max(x, a), b),
  mix = (a, b, t) => a + (b - a) * t;
const approach = (a, b, d) => a + clamp(b - a, -d, d);
function seeded(n) {
  let a = n >>> 0;
  return () => {
    a = (Math.imul(a, 1664525) + 1013904223) >>> 0;
    return a / 4294967296;
  };
}
const between = (r, a, b) => mix(a, b, r()),
  pick = (r, a) => a[floor(r() * a.length)];
const months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
function dateLabel(d, yr = false) {
  const [y, m, n] = d.split("-");
  return months[+m - 1] + " " + +n + (yr ? ", " + y : "");
}
const sampleSet = { rows: sessions, symbol: "AAPL", local: false };
function cash(n) {
  if (!level?.source?.local) return "$" + n.toFixed(2);
  return n >= 1e7
    ? n.toExponential(3)
    : n < 0.01
      ? Number(n.toPrecision(4)).toString()
      : n.toFixed(n < 1 ? 4 : 2);
}
function prettyVolume(n) {
  return n < 1000 ? String(n) : n < 1e6 ? (n / 1e3).toFixed(1) + "K" : (n / 1e6).toFixed(1) + "M";
}
function say(s) {
  live.textContent = s;
}
const conf = [
  {
    name: "Thimble Peaks",
    sky: ["#469dbe", "#8dd7dd", "#ffeab7"],
    cloud: "#fff4d8",
    rim: "#e7d9b6",
    peak: "#80b8ba",
    peakShade: "#669ba6",
    snow: "#f4efdb",
    far: "#549997",
    near: "#326e71",
    pine: "#21545c",
    leaf: "#468962",
    accent: "#f58248",
    sun: "#fff4bc",
    haze: "#daf1ce",
  },
  {
    name: "Lantern Sound",
    sky: ["#69528f", "#ec887b", "#ffdc93"],
    cloud: "#ffdbad",
    rim: "#e3a780",
    peak: "#c58184",
    peakShade: "#98617b",
    snow: "#ffe4b4",
    far: "#995577",
    near: "#673f66",
    pine: "#493756",
    leaf: "#b34e48",
    accent: "#f3ce54",
    sun: "#ffedaa",
    haze: "#ffc58f",
  },
  {
    name: "Starlace Pass",
    sky: ["#162452", "#324c87", "#61a7af"],
    cloud: "#b7cce1",
    rim: "#8dacca",
    peak: "#5275a1",
    peakShade: "#384d82",
    snow: "#c9ebf1",
    far: "#34527a",
    near: "#20375e",
    pine: "#14223e",
    leaf: "#447896",
    accent: "#fd9793",
    sun: "#ffebbb",
    haze: "#91dad6",
  },
];
let lift = 0,
  time = 0,
  age = 0,
  mode = "run",
  theme,
  biome = 0,
  chapter = 0,
  level,
  hero,
  cam = 0,
  fx = [],
  message = null,
  screenFlash = 0,
  shake = 0;
let screen = "title",
  lens = false,
  sound = true,
  music = true,
  quiet = matchMedia("(prefers-reduced-motion: reduce)").matches;
let input = { left: false, right: false, jump: false },
  jumpBuffer = 0,
  jumpReleased = false;
let pointer = { x: -1, y: -1 },
  targets = [],
  focusKey = null,
  keys = new Set(),
  fingers = new Map(),
  chartAt = 0;
let courseStart = 0;
let options = {};
try {
  options = JSON.parse(localStorage.getItem("bellbound.v1") || "{}") || {};
} catch (e) {}
if (options.sound === false) sound = false;
if (options.music === false) music = false;
if (typeof options.quiet === "boolean") quiet = options.quiet;
function saveOptions() {
  Object.assign(options, { sound, music, quiet });
  try {
    localStorage.setItem("bellbound.v1", JSON.stringify(options));
  } catch (e) {}
}
function resize() {
  const width = innerWidth,
    height = innerHeight,
    ratio = width / height;
  H = ratio < 1.1 ? max(900, min(1360, 722 / ratio)) : 810;
  W = clamp(H * ratio, 590, 2060);
  const scale = min(width / W, height / H);
  S = clamp(scale * (devicePixelRatio || 1), 0.58, 1.65);
  S = min(S, sqrt(3600000 / (W * H)));
  canvas.width = round(W * S);
  canvas.height = round(H * S);
  canvas.style.width = widthForDisplay(W * scale);
  canvas.style.height = widthForDisplay(H * scale);
  ctx.setTransform(S, 0, 0, S, 0, 0);
  if (level) {
    cam = cameraGoal();
    resetSky();
  }
}
function widthForDisplay(v) {
  return floor(v) + "px";
}
function horizon() {
  return (H - 810) * 0.55;
}
function compact() {
  return W < 1000;
}
function camOffset() {
  return min(420, W * 0.3);
}
function cameraGoal() {
  return clamp(hero.x - camOffset(), 0, max(0, level.end + 250 - W));
}
function sessionUnder(x) {
  let a = 0,
    b = level.days.length - 1;
  while (a < b) {
    const m = floor((a + b) / 2);
    if (x > (level.days[m].x + level.days[m + 1].x) / 2) a = m + 1;
    else b = m;
  }
  return a;
}
function makeCourse(start, kind, source = sampleSet) {
  const raw = source.rows.slice(start, start + 50);
  let top = max(...raw.map((d) => d[2])),
    bot = min(...raw.map((d) => d[3]));
  if (top === bot) {
    const pad = max(top * 0.01, 0.00001);
    top += pad;
    bot -= pad;
  }
  const maxV = max(1, ...raw.map((d) => d[5]));
  const scale = 222 / (top - bot),
    fy = (v) => 660 - (v - bot) * scale;
  let x = 274;
  const days = raw.map(([date, o, h, l, c, v], i) => {
    const closed = i === 0 ? 0 : round((Date.parse(date) - Date.parse(raw[i - 1][0])) / 86400000) - 1;
    if (i) x += 156 + min(closed, 3) * 58;
    return {
      i,
      date,
      o,
      h,
      l,
      c,
      v,
      closed,
      x,
      y: fy(c),
      up: c === o ? null : c > o,
      lx: x - 78,
      rx: x + 78,
      ratio: v / maxV,
    };
  });
  const last = days.at(-1),
    end = last.x + 227;
  days[0].lx = -120;
  last.rx = end + 280;
  const checkpoints = [0, 16, 33];
  const pins = [],
    foes = [],
    springs = [],
    bounty = [],
    skyPads = [],
    wind = [];
  // Set the badge on the largest-volume session in each section.
  [0, 17, 34].forEach((a, k) => {
    const b = [17, 34, 50][k],
      d = days.slice(a, b).reduce((u, v) => (v.v > u.v ? v : u));
    pins.push({ x: d.x, y: d.y - 180 - k * 17, i: d.i, k, taken: false });
  });
  const patrol = [
    [8, 14, 21, 27, 37, 45],
    [6, 12, 19, 26, 30, 36, 41, 46],
    [5, 10, 14, 20, 24, 29, 35, 40, 44, 47],
  ][kind];
  for (let i of patrol) {
    const d = days[i];
    foes.push({
      i,
      x: d.x,
      y: d.y,
      home: d.x,
      phase: i * 1.9,
      amplitude: 34 + kind * 3,
      dead: false,
      die: 0,
    });
  }
  for (let i of [11, 25, 42]) {
    const d = days[i];
    springs.push({ i, x: d.x + 5, y: d.y, squash: 0 });
    const e = days[i + 1],
      g = days[i + 2];
    const y = min(d.y - 176, e.y - 145, g.y - 156);
    skyPads.push({ i, lx: e.x - 60, rx: g.x + 58, y, base: y, shift: kind > 0 ? 22 : 0 });
    for (let j = 0; j < 4; j++) bounty.push({ x: mix(e.x - 32, g.x + 32, j / 3), y: y - 62, got: false });
  }
  // Buttons describe a jump over each non-trading interval.
  for (let d of days) {
    if (d.closed) {
      const prev = days[d.i - 1];
      for (let j = 1; j <= 4; j++) {
        let u = j / 5;
        bounty.push({ x: mix(prev.x, d.x, u), y: mix(prev.y, d.y, u) - 65 - 90 * sin(u * P), got: false });
      }
    } else if (
      d.i > 0 &&
      !springs.some((s) => s.i === d.i) &&
      !checkpoints.includes(d.i) &&
      !days[d.i + 1]?.closed
    ) {
      const isEnemy = patrol.includes(d.i);
      bounty.push({ x: d.x, y: d.y - (isEnemy ? 122 : 61), got: false });
    }
  }
  if (kind === 2) {
    for (let i of [8, 18, 31, 43]) wind.push({ x: days[i].x, y: days[i].y, phase: i * 2 });
  }
  // A high-volume pin takes priority over any nearby button.
  const coins = bounty.filter(
    (b) =>
      !pins.some((p) => Math.hypot(p.x - b.x, p.y - b.y) < 58) &&
      !skyPads.some((s) => b.x > s.lx - 15 && b.x < s.rx + 15 && abs(s.y - b.y) < 45),
  );
  return {
    source,
    start,
    kind,
    raw,
    top,
    bot,
    fy,
    maxV,
    days,
    last,
    end,
    checkpoints,
    coins,
    pins,
    foes,
    springs,
    skyPads,
    wind,
    cp: 0,
    tries: 0,
    buttons: 0,
    stars: 0,
    ring: 0,
    elapsed: 0,
  };
}
