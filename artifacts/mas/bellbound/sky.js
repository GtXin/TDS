// A shallow, layered proscenium. The moving parts sit between paper layers.
let skyCache = null,
  artCache = {};
function resetSky() {
  skyCache = null;
}
function cloud(x, y, s, c, edge, style = 0) {
  stack(x, y, 0, s);
  const d = style
    ? "M-142 0 Q-145 -32 -100 -30 C-91 -61 -50 -62 -30 -50 C-19 -122 75 -99 70 -45 Q107 -49 113 -23 Q142 -29 152 0Z"
    : "M-127 0 Q-124 -31 -88 -26 C-92 -59 -55 -69 -36 -55 C-14 -112 63 -86 58 -42 C81 -63 111 -43 104 -25 Q136 -24 134 0Z";
  const p = path(d);
  stack(3, 7);
  cut(p, edge, 10);
  pop();
  fill(p, c);
  texture(p, "weave");
  pen(p, "#fff7d69e", 2);
  stack(0, -4, 0, 0.93, 0.86);
  stitch(p, "#8d765644", 1.8, [5, 6]);
  pop();
  pop();
}
function paperSun(x, y) {
  stack(x, y);
  let r = biome === 2 ? 67 : 86;
  glow(0, 0, r * 2.5, biome === 2 ? "#fbe9ae50" : "#fff4b2ab");
  stack(0, 0, biome * 0.4);
  for (let i = 0; i < (biome === 2 ? 0 : 20); i++) {
    stack(0, 0, (i * TAU) / 20);
    let h = r + (i % 2 ? 24 : 45);
    fill(poly([-5, -r - 8, 0, -h, 5, -r - 8]), "#fff2b88c");
    pop();
  }
  pop();
  pen(oval(0, 0, r + 12), "#fff2c291", 1.6, [2, 7]);
  const disk = oval(0, 0, r);
  cut(disk, theme.sun, 5);
  texture(disk, "paper", 0.66);
  pen(oval(0, 0, r - 7), "#d5974f74", 1.8, [5, 5]);
  if (biome === 2) {
    for (const [a, b, c] of [
      [-32, 12, 14],
      [-14, 34, 7],
      [26, -36, 11],
      [32, -15, 4],
      [-39, -4, 5],
    ])
      dot(a, b, c, "#ca986e55");
  } else {
    pen(oval(0, 0, r - 16), "#fffbddbd", 2);
    dot(-21, -24, 18, "#fffbe354", 9, -0.67);
  }
  pop();
}
function peaks(x, y, w, h, r) {
  stack(x, y);
  const snow = theme.snow;
  let left = -w * (0.39 + r() * 0.18),
    right = w + left;
  let p = poly([
    left,
    h,
    left * 0.53,
    h * 0.48,
    left * 0.46,
    h * 0.44,
    left * 0.31,
    h * 0.28,
    left * 0.19,
    h * 0.24,
    0,
    0,
    right * 0.33,
    h * 0.29,
    right * 0.43,
    h * 0.33,
    right * 0.66,
    h * 0.65,
    right * 0.81,
    h * 0.76,
    right,
    h,
  ]);
  cut(p, theme.peak, 7);
  stack();
  ctx.clip(p);
  fill(
    poly([0, -3, 5, h * 0.25, -w * 0.07, h * 0.61, w * 0.04, h, w * 0.76, h, w * 0.4, 0]),
    theme.peakShade,
  );
  fill(
    poly([0, 0, left * 0.13, h * 0.4, left * 0.16, h * 0.36, left * 0.55, h * 0.92, left * 0.53, h * 0.52]),
    "#fffdd837",
  );
  fill(poly([right * 0.12, h * 0.14, right * 0.6, h * 0.83, right * 0.44, h * 0.7]), "#24436629");
  let cap = poly([
    -w * 0.3,
    h * 0.46,
    -w * 0.17,
    h * 0.28,
    -w * 0.123,
    h * 0.34,
    -w * 0.064,
    h * 0.22,
    -w * 0.032,
    h * 0.263,
    0,
    h * 0.168,
    w * 0.04,
    h * 0.315,
    w * 0.06,
    h * 0.27,
    w * 0.126,
    h * 0.36,
    w * 0.135,
    h * 0.28,
    w * 0.26,
    h * 0.42,
    w * 0.3,
    -5,
    -w * 0.3,
    -5,
  ]);
  fill(cap, snow);
  stack();
  ctx.clip(cap);
  fill(poly([0, 0, 0, h * 0.18, w * 0.05, h * 0.4, w * 0.35, h * 0.51, w * 0.33, -4]), "#547aa943");
  pop();
  for (let i = 0; i < 9; i++) {
    let v = between(r, 0.05, 0.4);
    line(-w * v, h * (v * 2 + 0.09), -w * (v + 0.055), h * (v * 2 + 0.25), "#fff8e23b", 1 + r() * 3);
  }
  texture(p, "paper");
  pop();
  pen(p, "#fffeea3d", 1.5);
  pop();
}
function paperFir(x, y, s, col, accent, r, detail = true) {
  stack(x, y, between(r, -0.075, 0.075), s);
  if (detail) box(-5, -41, 10, 43, 2, "#645248");
  const pine = path(
    "M0 -135 L-25 -88 L-13 -90 L-39 -51 L-23 -55 L-49 -12 Q-4 -5 49 -13 L28 -54 L41 -53 L16 -91 L28 -89 Z",
  );
  if (detail) cut(pine, col, 4);
  else fill(pine, col);
  stack();
  ctx.clip(pine);
  fill(poly([0, -138, 3, -8, 76, -5, 51, -103]), accent);
  if (detail) {
    texture(pine, "weave", 0.72);
    if (biome === 2) {
      fill(poly([-28, -77, -26, -100, 1, -141, 32, -81, 4, -105, -7, -94, -9, -103]), "#b0d9e3");
      pen("M-38 -51 Q1 -43 40 -53", "#b0d9e3", 6);
    }
    line(0, -118, 2, -17, "#fff5cc60", 1.8, [4, 4]);
    for (let i = 0; i < 4; i++) {
      let v = -85 + i * 18;
      line(-13 - i * 3, v - 6, -7, v + 1, "#f9ffd944", 2.2);
    }
  }
  pop();
  pop();
}
function cottage(x, y, s, color, r) {
  stack(x, y, 0, s);
  rect(-29, -57, 58, 58, "#ffe5ac");
  rect(10, -54, 22, 55, "#c7926a");
  rect(-18, -73, 9, 28, "#a5574c");
  cut(poly([-40, -42, -10, -82, 15, -82, 43, -41]), color, 3);
  fill(poly([-28, -42, -9, -72, 10, -42]), "#ffe5ac");
  fill(poly([-9, -82, 12, -43, 42, -41, 14, -82]), "#672f4859");
  if (biome === 2) pen("M-40 -43 L-10 -82 H15 L43 -41", "#e0e4da", 6);
  rect(-15, -24, 12, 26, "#694353");
  for (let i = 0; i < 3; i++) {
    let xx = -23 + 19 * i;
    box(xx, -38, 9, 11, 2, "#873e36");
    rect(xx + 1, -37, 7, 8, biome ? "#ffc95a" : "#f0bf65");
    line(xx + 4, -37, xx + 4, -29, "#874d42", 1);
  }
  dot(-10, -53, 4, biome ? "#ffce64" : "#63606c");
  pop();
}
function ridge(w, layer, r) {
  const base = [485, 560, 676][layer],
    amp = [65, 88, 81][layer];
  function y(x) {
    return (
      base +
      amp *
        (sin(((x * TAU) / w) * 3 + layer * 1.7) * 0.56 +
          cos(((x * TAU) / w) * 5 + 0.22) * 0.34 +
          cos(((x * TAU) / w) * 2 + 2 * layer) * 0.35)
    );
  }
  const p = new Path2D();
  p.moveTo(-5, y(0));
  for (let x = 0; x <= w; x += 5) p.lineTo(x, y(x));
  p.lineTo(w + 3, 1300);
  p.lineTo(-5, 1300);
  p.closePath();
  if (layer === 1 && biome !== 1) {
    for (let i = 0; i < 5; i++) {
      let x = 200 + i * 400 + r() * 60 + (i === 0 ? 131 : 0);
      for (let j = 0; j < 5; j++) {
        let xx = x + j * 42;
        cottage(xx, y(xx) + 5, between(r, 0.56, 0.98), pick(r, ["#a94d49", "#d47445", "#905264"]), r);
      }
    }
  }
  const color = [theme.far, theme.near, theme.pine][layer];
  for (let x = 10; x < w - 10; x += 16 + r() * 41) {
    if (layer === 1 && r() < 0.5) continue;
    if (biome === 1 && layer < 2) {
      dot(x, y(x) + 4, 25, color, 23);
      continue;
    }
    let s = between(r, 0.16, 0.48) * (1 + layer * 0.56);
    paperFir(x, y(x) + 7, s, color, "#15294633", r, false);
  }
  cut(p, color, 9);
  texture(p, layer === 2 ? "felt" : "paper", 0.73);
  stack();
  ctx.clip(p);
  let seam = new Path2D();
  for (let x = 0; x <= w; x += 5) seam.lineTo(x, y(x) + 13);
  pen(seam, "#fff9ce44", 2, [6, 6]);
  pen(p, "#fff6c83a", 6);
  for (let i = 0; i < 260; i++) {
    let x = r() * w,
      yy = y(x) + between(r, 20, 180);
    line(x, yy, x + 6, yy - 4, "#fff6cf29", 3.8);
  }
  pop();
}
function airship(x, y, s, a) {
  stack(x, y, a, s);
  // An embroidered balloon and hanging basket.
  line(-32, 36, -17, 99, "#6d5040", 2.4);
  line(32, 36, 17, 99, "#6d5040", 2.4);
  line(-8, 51, -6, 94, "#734640", 1.6);
  line(8, 51, 6, 94, "#734640", 1.6);
  let p = path("M-16 63 C-89 -5 -56 -65 0 -65 C56 -65 89 -5 16 63Z");
  cut(p, "#b84340", 7);
  stack();
  ctx.clip(p);
  fill("M-9 68 C-55 -13 -28 -61 0 -65 C-48 -62 -60 3 -17 62 Z", "#ffe3a0");
  fill("M9 68 C55 -13 28 -61 0 -65 C48 -62 60 3 17 62 Z", "#ffe3a0");
  fill("M0 -65 C-21 -45 -19 21 0 68 C19 21 21 -45 0 -65", "#f7c868");
  fill(p, grad(-56, 0, 48, 0, ["#fff6c64f", "#ffffdf10", "#5b23474d"]));
  texture(p, "weave");
  pen("M-56 -7 Q0 26 56 -7", "#fee6a5", 2, [4, 3]);
  pop();
  box(-19, 54, 38, 11, 4, "#6d4942");
  box(-18, 90, 36, 20, 4, "#8d5532");
  for (let i = 0; i < 3; i++) line(-16, 94 + i * 6, 16, 94 + i * 6, "#dfa859", 2.5);
  spark(0, 1, 10, "#fff9d2");
  pop();
}
function windmill(x, y, s, t) {
  stack(x, y, 0, s);
  cut(poly([-53, 0, -28, -162, 28, -162, 53, 0]), "#f8ddaa", 8);
  fill(poly([25, -161, 4, -161, 9, 0, 53, 0]), "#c9805b66");
  for (let j = 0; j < 3; j++) box(-11, -82 + j * 32, 16, 23, 5, "#704544");
  cut(poly([-46, -147, -28, -179, 0, -203, 32, -175, 47, -145]), "#a84a41", 5);
  stack(0, -129, t);
  for (let j = 0; j < 4; j++) {
    stack(0, 0, (j * P) / 2);
    cut(poly([4, -31, 6, -129, 34, -126, 22, -41]), "#fff0cf", 3);
    for (let k = 0; k < 6; k++) line(6, -46 - k * 14, 22 + k * 1.95, -43 - k * 14, "#c48856", 2);
    line(0, 5, 5, -132, "#7b4644", 5);
    pop();
  }
  brass(0, 0, 11);
  pop();
  pop();
}
function buildSky() {
  const r = seeded(466 + biome),
    w = 2100;
  const fixed = render(2060, 1100, () => {
    rect(0, 0, 2060, 1100, vgrad(0, 640, ...theme.sky));
    rect(0, 0, 2060, 1100, fabrics.paper);
    if (biome === 2) {
      for (let j = 0; j < 3; j++) {
        const p = new Path2D();
        for (let i = 0; i < 2150; i += 8)
          p.lineTo(i, 184 + sin(i * 0.004 + j) * 84 + cos(i * 0.009) * 36 + j * 60);
        p.lineTo(2150, 0);
        p.lineTo(0, 0);
        p.closePath();
        fill(p, vgrad(18, 364, "#3ce7cb00", "#58efdc18", "#31facf3e"));
      }
      for (let i = 0; i < 350; i++) {
        let x = r() * 2060,
          y = r() * 500;
        dot(x, y, 0.6 + r() * 1.35, "#fff3cf9a");
        if (i % 14 === 0) spark(x, y, 5);
      }
    }
    paperSun(clamp(W * 0.76, 405, 1610), 196);
  });
  const front = render(w, 940, () => {
    for (let j = 0; j < 9; j++) {
      let x = 120 + (j * w) / 9 + r() * 26;
      cloud(x, between(r, 176, 357), between(r, 0.37, 0.78), theme.cloud, theme.rim, j % 2);
    }
  });
  // Keep each full silhouette across tile joins, with matching companion copies.
  const mts = render(w, 860, () => {
    for (let j = 0; j < 8; j++) {
      let xx = 111 + (j * w) / 8,
        yy = between(r, 218, 384);
      let ww = between(r, 524, 824),
        hh = 760 - yy;
      for (let k = -1; k <= 1; k++)
        if (xx + k * w + ww * 0.65 > 0 && xx + k * w - ww * 0.65 < w)
          peaks(xx + k * w, yy, ww, hh, seeded(412 + j));
    }
  });
  const hills = [0, 1, 2].map((k) => render(w, 1230, () => ridge(w, k, seeded(33991 + k))));
  const drift = render(w, 550, () => {
    for (const [x, y, s] of [
      [215, 264, 0.94],
      [582, 122, 0.63],
      [1224, 268, 0.92],
      [1560, 156, 0.83],
      [1880, 325, 1.15],
    ]) {
      cloud(x, y, s, theme.cloud, theme.rim, 1);
    }
  });
  return { fixed, front, mts, hills, drift };
}
function strip(a, shift, y, opacity = 1) {
  let x = -(shift % a.w);
  stack();
  fade(opacity);
  while (x < W) {
    stamp(a, x, y, a.w + 0.4, a.h);
    x += a.w;
  }
  pop();
}
function sky() {
  if (!skyCache) skyCache = buildSky();
  let B = skyCache,
    o = horizon() + lift * 0.14,
    t = quiet ? 0 : time;
  // The picture extends into taller mobile compositions.
  rect(0, 0, W, H, theme.sky[0]);
  stamp(B.fixed, 0, o);
  if (o > 0) {
    rect(0, 0, W, o + 1, theme.sky[0]);
    rect(0, 0, W, o + 1, fabrics.paper);
  }
  strip(B.front, cam * 0.032 + t * 0.95, o, 0.62);
  strip(B.mts, cam * 0.072, o);
  strip(B.drift, cam * 0.115 + t * 2.3, o, biome === 0 ? 0.95 : 0.67);
  strip(B.hills[0], cam * 0.15, o, 0.91);
  specialSky(t, o);
  for (let j = 0; j < 4; j++) {
    let xx = 896 + j * 805 - cam * 0.184;
    if (xx > -190 && xx < W + 195) {
      if (biome === 1) tower(xx, 584 + o, 0.87 + (j % 2) * 0.34);
      else if (biome === 2) {
        if (j % 2 === 0) orrery(xx, 574 + o, 0.93, t);
        else airship(xx, 304 + o + sin(t * 0.4) * 15, 0.72, sin(t * 0.41) * 0.075);
      } else if (j % 2 === 1) windmill(xx, 566 + o, 0.8, sin(j) + t * 0.38);
      else airship(xx, 230 + o + sin(t * 0.65 + j) * 9, 0.82, 0.045 * sin(t * 0.75 + j));
    }
  }
  strip(B.hills[1], cam * 0.226, o);
  rect(0, 245 + o, W, 435, vgrad(245 + o, 705 + o, "#fff8df00", theme.haze + "42", theme.haze + "12"));
  strip(B.hills[2], cam * 0.348, o);
  for (let j = 0; j < 10; j++) {
    let xx = ((((j * 191 + 730 + t * 14 - cam * 0.095) % 2170) + 2170) % 2170) - 120;
    let yy = 160 + o + 37 * sin(j * 26 + t * 0.35);
    if (xx > W + 24) continue;
    const flap = 3 + 4 * sin(t * 4 + j);
    pen(
      poly([xx - 9, yy - flap, xx, yy, xx + 9, yy - flap], false),
      biome === 2 ? "#fff4cf9f" : "#1d445683",
      2.5,
    );
  }
  for (let j = 0; j < 65; j++) {
    let xx = ((((j * 251 + t * (6 + (j % 5)) - cam * 0.5) % 2260) + 2260) % 2260) - 30;
    let yy = 92 + o + ((j * 101) % 584) + sin(j + t * 0.65) * 15;
    stack();
    fade(0.45 + 0.32 * sin(t * 1.9 + j));
    if (j % 7 === 0) spark(xx, yy, 5);
    else dot(xx, yy, 1 + (j % 3) * 0.45, "#fffada");
    pop();
  }
}

// Scenic landmarks are decorative. Active platforms always have a cream, stitched rim.
function lantern(x, y, s, t) {
  stack(x, y, 0.08 * sin(t * 0.7 + s), s);
  glow(0, 0, 78, "#ffb24587");
  let p = path("M-29 -34 Q-1 -41 29 -34 Q35 -9 17 31 H-17 Q-35 -9 -29 -34Z");
  cloth(p, vgrad(-36, 31, "#bb4937", "#f78a36", "#ffda79"), 4, "paper");
  for (let u of [-1, 1]) {
    pen(poly([u * 15, -36, u * 9, 31], false), "#ae432d91", 2);
    pen(poly([u * 16, 32, 0, 44, u * 2, 49], false), "#97362a", 2);
  }
  pen("M-17 32 H17", "#742d29", 4);
  dot(0, 24, 6, "#fff3b0", 12);
  spark(0, -6, 9, "#fff2b6");
  pop();
}
function tower(x, y, s) {
  stack(x, y, 0, s);
  for (let i = 0; i < 4; i++) {
    stack(0, -i * 55, 0, 1 - i * 0.135, 1);
    fill(poly([-57, -66, 57, -66, 66, 0, -66, 0]), "#763849");
    rect(-50, -50, 100, 44, "#fa9f48");
    for (let k = -3; k <= 3; k++) rect(k * 16 - 3, -54, 5, 52, "#9c4b35");
    line(-50, -21, 50, -21, "#bbb069", 3);
    line(-50, -12, 50, -12, "#883141", 5);
    cut("M-100 -79 Q-54 -64 -16 -111 L16 -111 Q54 -64 100 -79 L81 -57 Q4 -45 -81 -57 Z", "#662f42", 4);
    pen("M-98 -78 Q-50 -64 -16 -110 H16 Q50 -64 98 -78", "#e8a05c", 4);
    for (let u of [-1, 1]) {
      line(86 * u, -59, 86 * u, -42, "#733332", 2);
      dot(86 * u, -40, 4.5, "#ffca69", 6);
    }
    pop();
  }
  line(0, -281, 0, -312, "#622940", 4);
  brass(0, -303, 7);
  pop();
}
function blossom(x, y, s, r) {
  stack(x, y, 0, s);
  const branch = "M0 2 Q-10 -86 -21 -99 M-7 -63 Q36 -93 25 -121 M-19 -92 L-50 -106 M17 -94 L49 -102";
  pen(branch, "#623047", 10);
  pen(branch, "#90424a", 5);
  for (let j = 0; j < 5; j++) {
    let xx = [-44, 36, 5, -10, 49][j],
      yy = [-98, -122, -146, -116, -96][j],
      rr = between(r, 28, 46);
    let p = oval(xx, yy, rr, rr * 0.77);
    cut(p, ["#b54d59", "#cc6d6c", "#ef9381", "#d65559", "#f59474"][j], 4);
    texture(p, "felt");
    for (let i = 0; i < 12; i++) {
      let a = (i * TAU) / 12;
      dot(xx + cos(a) * rr * 0.8, yy + sin(a) * rr * 0.63, 3, "#ffd496b0", 1.7, a);
    }
  }
  pop();
}
function orrery(x, y, s, t) {
  stack(x, y, 0, s);
  let p = poly([-80, 0, -41, -156, 42, -156, 80, 0]);
  cloth(p, "#344e70", 6, "weave");
  for (let j = 0; j < 3; j++) {
    stack((j - 1) * 27, -92 + abs(j - 1) * 13);
    box(-7, 0, 14, 33, 6, "#ffda7d");
    rect(-7, 12, 14, 4, "#846240");
    pop();
  }
  pen("M-67 -130 H67 M-52 -150 H52", "#9d7252", 9);
  line(0, -146, 0, -190, "#be8443", 14);
  stack(0, -224);
  for (let k = 0; k < 2; k++) {
    stack(0, 0, k ? -0.41 : 0.48);
    pen(oval(0, 0, 124, 51), "#70503b", 6);
    pen(oval(0, 0, 124, 51), "#eab976", 2.75);
    let a = t * (0.47 + k * 0.31) + k * 3;
    dot(124 * cos(a), 51 * sin(a), k ? 11 : 16, k ? "#81dddd" : "#e88e66");
    pop();
  }
  stack(0, 0, t * 0.12);
  pen(oval(0, 0, 80), "#eac380", 3.3, [11, 4]);
  pen(oval(0, 0, 72), "#a77a4a", 4);
  for (let j = 0; j < 12; j++) spark(80 * cos((j * P) / 6), 80 * sin((j * P) / 6), j % 3 ? 5 : 11, "#ffe89e");
  pop();
  dot(0, 0, 40, "#ffe59c");
  glow(0, 0, 77, "#fff6b393");
  spark(0, 0, 27, "#fffce3");
  pop();
  pop();
}
function mobileStar(x, y, n, t) {
  let a = 0.1 * sin(t * 0.88 + n),
    r = 16 + (n % 4) * 3;
  stack(x, y, a);
  thread(poly([0, -560, 0, 0], false), "#bf915a", 1.8);
  for (let i = 1; i < 4; i++) dot(0, -i * 29, 3.6, "#fee6bc");
  const p = starPath(0, 0, r, 4, 0.46);
  cloth(p, "#aae3ef", 4, "weave");
  pen(p, "#fff5d6", 1.3);
  spark(0, 0, r * 0.51, "#fffced");
  pop();
}
function specialSky(t, o) {
  if (biome === 1) {
    for (let j = 0; j < 16; j++) {
      let x = ((((j * 391 + 63 - cam * 0.124 + sin(t * 0.41 + j) * 14) % 2290) + 2290) % 2290) - 92;
      if (x > W + 60) continue;
      let y = 501 - ((j * 109 + t * (7 + (j % 6))) % 586);
      lantern(x, y + o, 0.37 + (j % 4) * 0.127, t + j * 0.41);
    }
  }
  if (biome === 2) {
    for (let j = 0; j < 8; j++) {
      let x = j * 295 + 90 - ((cam * 0.155) % 2360);
      if (x < -44) x += 2360;
      if (x > W + 46) continue;
      mobileStar(x, 122 + o + sin(j * 12.45) * 62 + cos(j * 1.7) * 48, j, t);
    }
  }
}
function airBits(t) {
  if (biome === 0) return;
  for (let i = 0; i < 40; i++) {
    let x =
      ((((i * 461 + 21 - cam * (0.18 + (i % 6) * 0.12) + t * ((i % 9) + 13)) % 2275) + 2275) % 2275) - 36;
    if (x > W + 32) continue;
    let y = ((t * (27 + (i % 8) * 4) + i * 542) % (H + 54)) - 20;
    stack(x + sin(t + i) * 21, y, t * 0.76 + i);
    if (biome === 1) dot(0, 0, 2.1 + (i % 3), "#ffd49ebd", 6 + (i % 2));
    else if (i % 5 === 0) {
      for (let n = 0; n < 3; n++) {
        ctx.rotate(P / 3);
        line(-6, 0, 6, 0, "#e8ffffa3", 1.3);
      }
    } else dot(0, 0, 1 + (i % 3), "#ebf8ffa6");
    pop();
  }
}
