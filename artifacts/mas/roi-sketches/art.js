// Original stage artwork. All measurements below are CSS pixels.
const PI = Math.PI,
  TAU = PI * 2;
const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const art = { stars: true, flags: true, stitches: true };
const dark = () =>
  getComputedStyle(host).colorScheme === "dark" ||
  (getComputedStyle(host).colorScheme !== "light" && matchMedia("(prefers-color-scheme: dark)").matches);
function surface(canvas, paint) {
  const { width: w, height: h } = canvas.getBoundingClientRect();
  if (!w || !h) return;
  const ratio = clamp(window.devicePixelRatio || 1, 1, 3);
  const bw = Math.round(w * ratio),
    bh = Math.round(h * ratio);
  if (canvas.width !== bw || canvas.height !== bh) {
    canvas.width = bw;
    canvas.height = bh;
  }
  const c = canvas.getContext("2d");
  c.setTransform(bw / w, 0, 0, bh / h, 0, 0);
  c.clearRect(0, 0, w, h);
  c.save();
  c.lineCap = "round";
  c.lineJoin = "round";
  paint(c, w, h, dark());
  c.restore();
}
function dice(seed = 1281) {
  return () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
}
function paintPath(c, p, fill, stroke, weight = 1) {
  if (fill) {
    c.fillStyle = fill;
    c.fill(p);
  }
  if (stroke) {
    c.strokeStyle = stroke;
    c.lineWidth = weight;
    c.stroke(p);
  }
}
function xy(c, points, fill, stroke, width, closed = true) {
  const p = new Path2D();
  p.moveTo(...points[0]);
  points.slice(1).forEach((q) => p.lineTo(...q));
  if (closed) p.closePath();
  paintPath(c, p, fill, stroke, width);
}
function shape(c, d, fill, stroke, width) {
  paintPath(c, new Path2D(d), fill, stroke, width);
}
function oval(c, x, y, r, t, fill, stroke, width = 1, tilt = 0) {
  const p = new Path2D();
  p.ellipse(x, y, r, t, tilt, 0, TAU);
  paintPath(c, p, fill, stroke, width);
}
function rect(c, x, y, w, h, r, fill, stroke, width) {
  const p = new Path2D();
  p.roundRect(x, y, w, h, r);
  paintPath(c, p, fill, stroke, width);
}
function shade(c, top, bottom, colors) {
  const g = c.createLinearGradient(0, top, 0, bottom);
  colors.forEach((v, i) => g.addColorStop(i / (colors.length - 1), v));
  return g;
}
function halo(c, x, y, r, inner, outer) {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, inner);
  g.addColorStop(1, outer);
  oval(c, x, y, r, r, g);
}
function note(c, s, x, y, size, fill, weight = 600, align = "center") {
  c.font = weight + " " + size + 'px -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif';
  c.textAlign = align;
  c.textBaseline = "middle";
  c.fillStyle = fill;
  c.fillText(s, x, y);
}
function star(c, x, y, r, col) {
  xy(
    c,
    [
      [x, y - r * 1.45],
      [x + r * 0.25, y - r * 0.24],
      [x + r, y],
      [x + r * 0.25, y + r * 0.24],
      [x, y + r * 1.45],
      [x - r * 0.25, y + r * 0.24],
      [x - r, y],
      [x - r * 0.25, y - r * 0.24],
    ],
    col,
  );
}
function runner(c, x, y, size = 1, flip = 1, stride = 0) {
  // Purl's origin is the point between the two feet.
  c.save();
  c.translate(x, y);
  c.scale(size * flip, size);
  const line = "#5b3430",
    light = "#fff1c9",
    gold = "#e68332",
    red = "#b43538";
  c.save();
  c.translate(-7, -12);
  c.rotate(0.18 * stride);
  shape(
    c,
    "M4 4 Q-10 14 -23 6 Q-34 1 -31 -12 Q-28 -20 -20 -21 Q-26 -11 -16 -11 Q-4 -11 4 4Z",
    gold,
    line,
    2.3,
  );
  shape(c, "M-26 2 Q-35 -9 -22 -19 Q-25 -11 -19 -10 L-21 -6 L-24 -8 Z", light);
  shape(c, "M-19 3 Q-12 6 -7 1", null, "#ffb554", 2);
  c.restore();
  c.save();
  c.translate(-2, -19);
  c.rotate(0.12 * stride);
  shape(c, "M-7 -4 Q-18 -10 -32 -4 L-26 -2 L-30 3 Q-22 1 -7 3Z", red, line, 1.6);
  shape(c, "M-12 -2 L-23 -3", null, "#ffd788", 1.3);
  c.restore();
  [-1, 1].forEach((d) => {
    const fx = d * (6 + stride * 3);
    oval(c, fx, -4 + stride * d * 1.5, 5.3, 3.8, line);
    oval(c, fx + 2, -3.8 + stride * d * 1.5, 3.2, 2.1, "#a65d35");
  });
  oval(c, 0, -13, 10, 11, "#20565e", line, 2);
  oval(c, 4, -13, 5, 7, "#fff3cc");
  shape(c, "M-11 -15 Q-13 -9 -6 -8 Q-3 -11 -6 -16Z", gold, line, 1.8);
  oval(c, 10, -13 - stride, 3, 4, gold, line, 1.5);
  shape(c, "M-14 -25 Q0 -21 13 -24 L11 -18 Q-1 -14 -13 -19 Z", red, line, 1.9);
  oval(c, 5, -18, 2.5, 2.5, "#ffce61", line, 1);
  c.translate(1, -1 - Math.abs(stride) * 1.3);
  shape(
    c,
    "M-16 -33 Q-20 -40 -18 -54 Q-10 -53 -4 -45 Q3 -47 7 -44 Q12 -51 19 -52 Q21 -43 17 -34 L21 -30 L17 -29 L20 -27 Q13 -18 0 -19 Q-13 -19 -20 -28 L-16 -29 L-20 -33Z",
    gold,
    line,
    2.4,
  );
  shape(c, "M-15 -49 L-14 -39 L-7 -43 Z M16 -47 L10 -42 L16 -39 Z", "#833e36");
  shape(c, "M-16 -30 Q-10 -36 -4 -29 Q0 -23 4 -28 Q12 -35 17 -29 Q12 -20 0 -20 Q-10 -20 -16 -30Z", light);
  shape(c, "M-9 -44 Q-2 -47 4 -44", null, "#ffbd60", 1.8);
  [-7, 10].forEach((ex) => {
    oval(c, ex, -34.7, 6.9, 6.3, "#fbd373", line, 1.8);
    oval(c, ex, -34.7, 5.15, 4.85, "#174854");
    oval(c, ex + 1.8, -36.1, 1.6, 1.4, "#f4fffb");
    oval(c, ex - 2, -33, 0.8, 0.8, "#81c8b5");
  });
  shape(c, "M0 -35 Q2 -37 3.5 -35", null, line, 2);
  shape(c, "M0 -28 Q2 -30 5 -28 Q3 -23 0 -28Z", line);
  shape(c, "M2 -26 Q4 -23 7 -25", null, line, 1.3);
  c.restore();
}
function spirit(c, x, y, s = 1, flip = 1) {
  c.save();
  c.translate(x, y);
  c.scale(flip * s, s);
  shape(
    c,
    "M-14 -11 Q-26 -29 -35 -21 Q-34 -10 -19 -10 Q-31 -6 -20 -3 L-8 -8 M13 -12 Q25 -26 30 -18 Q30 -8 12 -7",
    "#cbfbff",
    "#135470",
    2,
  );
  shape(
    c,
    "M-20 0 Q-17 -7 -17 -19 C-17 -42 17 -42 18 -21 L21 -2 L12 -6 L6 0 L0 -5 Q-5 0 -10 -5Z",
    "#c2fff6",
    "#125671",
    2.6,
  );
  oval(c, 1, -20, 13.5, 11, "#28677b");
  for (const dx of [-3, 7]) oval(c, dx, -20, 2.6, 3.8, "#ffedae");
  star(c, -4, -35, 5, "#ffd477");
  c.restore();
}
function skyIsle(c, x, y, s, chosen, kind) {
  c.save();
  c.translate(x, y);
  c.scale(s, s);
  const edge = kind === "cash" ? "#83f8ff" : "#ffd18b";
  if (chosen) halo(c, 0, -3, 84, kind === "cash" ? "#77edff83" : "#ffd19580", "#c48aef00");
  shape(
    c,
    "M-53 0 L-45 17 L-31 21 L-27 33 L-14 29 L-5 52 L10 46 L17 26 L31 21 L39 9 L50 6 L53 -2Z",
    shade(c, 0, 48, ["#60487f", "#2b2d65", "#1c2451"]),
    "#292556",
    1.2,
  );
  shape(c, "M-44 7 L-31 20 L-25 9 L-17 26 L-12 13 L-3 44 L3 35 L6 6Z", "#8171a3");
  shape(c, "M8 9 L16 23 L29 18 L24 10 L16 12 L15 5Z M-37 6 L-27 11 L-27 6Z", "#403664");
  shape(
    c,
    "M-50 1 Q-43 9 -31 4 L-27 10 L-16 6 L-5 10 L6 6 L10 8 L23 5 Q43 11 51 0 L44 -6 L-43 -6Z",
    "#28617c",
  );
  oval(c, 0, -1, 53, 6, shade(c, -7, 7, ["#90d2cf", "#449ca9"]), edge, 1.8);
  oval(c, 0, 0, 40, 3.5, "#395c82", edge, 1);
  if (chosen) oval(c, 0, -2, 48, 5, null, "#fffcdd", 1.7);
  [-44, -37, 37, 43].forEach((z, j) => {
    c.save();
    c.translate(z, -1);
    c.scale(Math.sign(z), 1);
    c.rotate(0.1 * j);
    shape(c, "M0 1 Q-6 -9 1 -13 Q4 -9 0 1 M1 0 Q5 -13 13 -10 Q10 -4 1 0", "#3e738b", "#9fdfd7", 0.9);
    oval(c, 2, -9, 1.8, 1.8, edge);
    c.restore();
  });
  for (const [a, b] of [
    [-34, 30],
    [32, 36],
    [41, 17],
    [-19, 40],
  ]) {
    shape(c, "M" + a + " 4 q4 5 0 11 t0 " + (b - 12), null, "#529ba6", 1.3);
    star(c, a, b + 5, 2.3, edge);
  }
  shape(c, "M-4 59 L0 55 L4 59 L0 68Z", edge);
  c.restore();
}
function summit(c, x, y, w, h, color, lit, snow) {
  c.save();
  c.translate(x, y);
  c.scale(w, h);
  shape(c, "M-.74 1 L-.33 .47 L-.18 .36 L0 0 L.22 .32 L.31 .37 L.64 1Z", color);
  shape(c, "M0 0 L.22 .32 L.31 .37 L.64 1 L.18 .74 L.18 .59 L.12 .54 L.04 .2Z", lit);
  if (snow) shape(c, "M-.18 .36 L0 0 L.22 .32 L.08 .23 L.07 .32 L-.03 .16 L-.09 .32 L-.1 .25Z", snow);
  c.restore();
}
function temple(c, x, y, s) {
  c.save();
  c.translate(x, y);
  c.scale(s, s);
  const shadow = "#393665",
    trim = "#ffca97";
  shape(
    c,
    "M-38 0 L-27 -10 L-15 -10 L-14 -27 L-10 -27 L-11 -50 L-7 -50 L-6 -75 L-18 -77 L-12 -78 L-2 -87 L0 -102 L2 -87 L12 -78 L18 -77 L6 -75 L7 -50 L11 -50 L10 -27 L14 -27 L15 -10 L26 -10 L38 0Z",
    shadow,
  );
  shape(
    c,
    "M-22 -49 Q-4 -51 0 -67 Q6 -50 22 -49 L12 -46 L-12 -46Z M-28 -24 Q-8 -27 0 -42 Q8 -27 28 -24 L14 -20 L-14 -20Z",
    shadow,
  );
  for (let j = 0; j < 3; j++) {
    rect(c, -1.8, -71 + 24 * j, 3.6, 11, 1.8, trim);
  }
  c.restore();
}
function evening(c, w, h, isDark) {
  const r = dice(829),
    peak = w * (w < 420 ? 0.5 : 0.56),
    moon = h * 0.285;
  c.fillStyle = shade(
    c,
    0,
    h,
    isDark
      ? ["#121937", "#292865", "#644979", "#ad7295", "#634877"]
      : ["#22244e", "#3d4587", "#826db2", "#f0a6a0", "#5d538c"],
  );
  c.fillRect(0, 0, w, h);
  halo(c, w * 0.49, h * 0.66, h * 0.7, "#ffae8185", "#9a77ba00");
  if (art.stars) {
    for (let n = 0; n < w * 0.28; n++) {
      const x = r() * w,
        y = r() * h * 0.66;
      oval(c, x, y, 0.4 + r() * 0.85, 0.46 + r() * 0.66, n % 3 ? "#f9e5d6ad" : "#e0efff73");
      if (n % 12 === 1) star(c, x, y, 1 + r() * 3, "#ffefc9");
    }
  }
  for (let j = 0; j < 3; j++) {
    c.save();
    c.translate(w * (0.07 + j * 0.32), h * (0.24 + 0.12 * (j % 2)));
    c.rotate(-0.36);
    const g = c.createLinearGradient(0, 0, w * 0.18, 0);
    g.addColorStop(0, "#fff2ae99");
    g.addColorStop(1, "#ffe3ba00");
    xy(
      c,
      [
        [0, 0],
        [w * 0.18, -1],
        [w * 0.18, 1],
      ],
      g,
    );
    star(c, 0, 0, 1.5, "#ffedce");
    c.restore();
  }
  halo(c, peak, moon, 75, "#ffdba795", "#ffccae00");
  for (let n = 1; n <= 3; n++)
    oval(c, peak, moon, h * (0.093 + 0.026 * n), h * (0.093 + 0.026 * n), null, "#ffdeab55", 0.8);
  const rad = h * 0.09;
  oval(c, peak, moon, rad, rad, shade(c, moon - rad, moon + rad, ["#fff7cb", "#ffce9e"]));
  oval(c, peak + rad * 0.32, moon - rad * 0.18, rad * 0.77, rad * 0.77, "#8474ac");
  star(c, peak + rad * 0.27, moon - rad * 0.21, rad * 0.37, "#ffefbb");
  for (let n = 0; n < 18; n++) {
    const x = r() * w,
      y = (0.32 + r() * 0.38) * h;
    oval(c, x, y, 25 + r() * 63, 0.5 + 1.7 * r(), "#ffd5bd35", null, 1, -0.08);
  }
  for (let k = 0; k < 2; k++)
    for (let n = 0; n < 9; n++) {
      const x = (n * w) / 8 + (r() - 0.5) * 40,
        y = h * (0.45 + k * 0.16 + r() * 0.2);
      summit(
        c,
        x,
        y,
        w * (0.15 + r() * 0.3),
        h - y,
        k ? "#4f4a83" : "#796097",
        k ? "#655286" : "#9876a3",
        "#fddab773",
      );
    }
  temple(c, w * 0.465, h * 0.62, h / 425);
  temple(c, w * 0.399, h * 0.685, h / 670);
  temple(c, w * 0.605, h * 0.73, h / 560);
  for (let j = 0; j < 2; j++) {
    c.save();
    if (j) {
      c.translate(w, 0);
      c.scale(-1, 1);
    }
    xy(
      c,
      [
        [0, h * 0.54],
        [w * 0.08, h * 0.72],
        [w * 0.13, h * 0.7],
        [w * 0.31, h * 0.95],
        [w * 0.4, h * 0.9],
        [w * 0.61, h],
        [0, h],
      ],
      "#2c2c5d",
    );
    for (let m = 0; m < 12; m++) {
      c.save();
      const vx = w * r() * 0.41,
        vy = h * 0.75 + vx * 0.33;
      c.translate(vx, vy);
      const s = ((0.45 + 0.7 * r()) * h) / 300;
      c.scale(s, s);
      shape(
        c,
        "M0 -48 L-7 -29 L-4 -29 L-11 -15 L-7 -16 L-16 0 L0 -3 L16 0 L8 -15 L11 -15 L5 -28 L7 -27Z",
        "#262952",
      );
      rect(c, -1, 0, 3, 55, 0, "#262952");
      c.restore();
    }
    const length = Math.min(w * 0.17, 94);
    shape(c, "M-5 31 Q" + length + " 30 " + (length + 58) + " -5", null, "#151c40", 2.5);
    for (let n = 0; n < 4; n++) {
      const px = length * (n * 0.33 + 0.17),
        py = 29 - n * n * 1.7,
        end = py + (n % 2 ? 11 : 22);
      xy(
        c,
        [
          [px, py],
          [px, end + 11],
        ],
        null,
        "#28254a",
        1,
        false,
      );
      halo(c, px, end, 16, "#ffae6266", "#ffae6200");
      shape(
        c,
        "M" + (px - 3) + " " + (end - 4) + " l3 -3 3 3 0 7 -3 3 -3 -3Z",
        "#ffd491",
        "#b5605a",
        0.65,
      );
      rect(c, px - 0.6, end + 6, 1.2, 5, 0, "#f7b483");
    }
    c.restore();
  }
  c.fillStyle = shade(c, h * 0.72, h, ["#53487800", "#182149cd"]);
  c.fillRect(0, h * 0.72, w, h * 0.28);
}
// Show only completed bars ending at the decision close. The dotted horizontal
// line is the current threshold, not a historical projection of the rule.
function clueArt(canvas, i, feature, rule, gate) {
  const last = apple[i - 1],
    info = lab.features[i - 1];
  const volume = feature && gate === 0,
    fractal = feature && gate === 2;
  const limit = feature ? (volume ? info.vol : info.slow) : [info.ma, info.ma * 0.98, info.high][rule];
  const start = fractal && last[7] >= 0 ? Math.min(i - 10, last[7]) : i - 10;
  const rows = apple.slice(start, i);
  const values = rows.map((p) => p[volume ? 5 : 4]);
  const domain = fractal ? rows.flatMap((row) => [row[2], row[3]]) : [...values, limit];
  const min = volume ? 0 : Math.min(...domain),
    max = Math.max(...domain);
  const what = volume ? "Volume in millions" : fractal ? "High and low" : "Daily close";
  const numbers = fractal
    ? rows.map((row) => usd(row[2]) + " to " + usd(row[3]))
    : values.map(volume ? million : usd);
  canvas.setAttribute(
    "aria-label",
    what +
      " from " +
      dateOf(start) +
      " through " +
      dateOf(i - 1) +
      ", " +
      numbers.join(", ") +
      (fractal
        ? ". Provisional fractal marked at " + dateOf(last[7])
        : ". Dashed threshold " + (volume ? million(limit) : usd(limit))),
  );
  surface(canvas, (c, w, h, d) => {
    const ink = feature ? (d ? "#98e5f9" : "#1d617a") : d ? "#ffd088" : "#945024";
    const muted = d ? "#bcbbe0" : "#505774";
    const span = (w - 8) / values.length;
    const mapX = (k) => 4 + span * (k + 0.5);
    const mapY = (v) => 4 + ((max - v) / Math.max(max - min, 0.00001)) * (h - 8);
    if (volume) {
      values.forEach((v, k) => {
        c.globalAlpha = k === values.length - 1 ? 1 : 0.46;
        rect(c, mapX(k) - span * 0.33, mapY(v), span * 0.66, h - 3 - mapY(v), 1.8, ink);
      });
      c.globalAlpha = 1;
    } else if (fractal) {
      rows.forEach((bar, k) => {
        const x = mapX(k),
          mark = k === last[7] - start;
        const y = mapY(bar[2]);
        xy(
          c,
          [
            [x, y],
            [x, mapY(bar[3])],
          ],
          null,
          mark ? ink : muted,
          mark ? 3 : 1.25,
          false,
        );
        if (mark) oval(c, x, last[6] === 1 ? mapY(bar[3]) : y, 3, 3, ink);
      });
      return;
    } else {
      const points = values.map((v, k) => [mapX(k), mapY(v)]);
      xy(c, points, null, ink, 2, false);
    }
    c.save();
    c.setLineDash([3, 3]);
    xy(
      c,
      [
        [0, mapY(limit)],
        [w, mapY(limit)],
      ],
      null,
      muted,
      1.35,
      false,
    );
    c.restore();
    if (!volume) oval(c, mapX(values.length - 1), mapY(values.at(-1)), 3.6, 3.6, ink);
  });
}
function jumpArt(canvas, puzzle, move, phase, moves, steps) {
  surface(canvas, (c, w, h, d) => {
    evening(c, w, h, d);
    const s = Math.min(1.24, w / 348, h / 205),
      middle = w * 0.5,
      floor = h * 0.868,
      baseline = h * 0.572;
    const px = w * 0.225,
      qx = w * 0.775;
    const change = clamp(puzzle.roi * 7, -h * 0.127, h * 0.127);
    const reveal = move ? clamp((phase - 0.59) / 0.41, 0, 1) : 0;
    const stockY = baseline - (change * (1 - Math.cos(reveal * PI))) / 2;
    const shown = move && phase >= 1;
    const gap = Math.min(28, w / 14);
    const first = middle - (gap * (steps - 1)) / 2;
    xy(
      c,
      [
        [first, 20],
        [first + (steps - 1) * gap, 20],
      ],
      null,
      "#e5deef99",
      1.5,
      false,
    );
    for (let j = 0; j < steps; j++) {
      const x = first + j * gap,
        active = j === moves.length && !shown;
      const icon = moves[j] || (j === moves.length && shown ? move : null);
      const color = icon ? (icon === "stock" ? "#ffd887" : "#a2f6f6") : active ? "#fffcd9" : "#53537e";
      oval(c, x, 20, active ? 6 : 4.3, active ? 6 : 4.3, color, "#fff3c0", 1.3);
      if (active) star(c, x, 20, 3.4, "#5d4283");
    }
    c.save();
    c.setLineDash([1, 5]);
    for (const x of [px, qx]) {
      const destY = x === px ? stockY : baseline;
      const p = new Path2D();
      p.moveTo(middle, floor - 9);
      p.quadraticCurveTo((middle + x) * 0.5, h * 0.275, x, destY - 3);
      paintPath(c, p, null, "#fff8dda1", 1.65);
    }
    c.restore();
    skyIsle(c, middle, floor, Math.min(s * 0.81, 1), false, "stock");
    for (const [kind, x, y] of [
      ["stock", px, stockY],
      ["cash", qx, baseline],
    ]) {
      const col = kind === "stock" ? "#ffdc96" : "#a1f9ff";
      skyIsle(c, x, y, s, move === kind && shown, kind);
      const bw = Math.min(130, w * 0.36),
        bh = shown ? 44 : 32,
        py = shown ? Math.max(30, h * 0.125) : Math.max(32, h * 0.164);
      rect(c, x - bw / 2, py, bw, bh, 11, "#172449f5", col, 1);
      const label = kind === "stock" ? "Stock" : "Cash";
      if (shown) {
        note(c, label + (move === kind ? " · You" : ""), x, py + 12, 11.5, col, 500);
        note(
          c,
          kind === "stock" ? pct(puzzle.roi) : "0.00%",
          x,
          py + 29.5,
          w < 355 ? 15 : 17,
          "#fff9e2",
          700,
        );
      } else {
        note(c, label + "   ?", x, py + 16.5, 15, col, 700);
      }
    }
    let x = middle,
      y = floor,
      dir = 1,
      stride = 0;
    if (move) {
      dir = move === "stock" ? -1 : 1;
      const t = clamp(phase / 0.81, 0, 1);
      x = middle + (move === "stock" ? px - middle : qx - middle) * t;
      y = floor + ((move === "stock" ? stockY : baseline) - floor) * t - 4 * t * (1 - t) * h * 0.198;
      stride = Math.sin(t * PI);
      const otherY = move === "stock" ? baseline : stockY;
      const otherX = move === "stock" ? qx : px;
      if (t > 0) {
        c.save();
        c.globalAlpha = 0.35 + 0.65 * t;
        spirit(
          c,
          middle + (otherX - middle) * t,
          floor + (otherY - floor) * t - 4 * t * (1 - t) * h * 0.184 - 2,
          s * 0.76,
          dir,
        );
        c.restore();
      }
      if (t < 1)
        for (let j = 1; j < 9; j++) {
          const u = Math.max(0, t - j * 0.029);
          const xx = middle + (move === "stock" ? px - middle : qx - middle) * u;
          const yy =
            floor + ((move === "stock" ? stockY : baseline) - floor) * u - 4 * u * (1 - u) * h * 0.198;
          star(c, xx, yy - 7 + Math.sin(j) * 4, (9 - j) * 0.49, "#ffe6a9");
        }
    }
    const limit = shown ? Math.max(30, h * 0.125) + 44 : h * 0.164 + 32;
    const zoom = Math.min(s * 1.14, (y - 35) / 58, move ? Math.max(0.45, (y - limit - 7) / 56) : 1.38);
    oval(c, x, y - 1, zoom * 15, zoom * 3, "#1516335e");
    runner(c, x, y - 2, zoom, dir, stride);
  });
}
