// Level geometry and its handmade surfaces. All contact heights use unrounded closes.
function makeCliff(id, up) {
  let r = seeded(id * 450 + biome * 9211 + 332);
  const fabric =
    up === null
      ? ["#657e92", "#475568", "#a3becc", "#ced6dc"]
      : up
        ? ["#398c79", "#24615c", "#63c6a3", "#a1d997"]
        : ["#c9634c", "#90453e", "#ee8665", "#ffb678"];
  return render(
    158,
    748,
    () => {
      const cliff = roundPath(0.4, 5, 157.6, 764, 10);
      fill(cliff, vgrad(15, 440, "#754632", "#473937", "#322c34"));
      stack();
      ctx.clip(cliff);
      // Corrugated kraft paper with different plies revealed at torn edges.
      for (let k = 0; k < 13; k++) {
        let x = k * 13 + r() * 2;
        rect(x, 10, 9, 515, vgrad(8, 430, "#aa7251", "#64453e", "#433034"));
        rect(x, 10, 2.3, 485, "#edb77852");
      }
      let t = poly([
        6, 14, 152, 14, 152, 147, 136, 158, 139, 179, 116, 172, 111, 219, 94, 226, 86, 201, 64, 231, 51, 211,
        47, 248, 32, 256, 21, 227, 6, 232,
      ]);
      fill(t, vgrad(20, 310, "#b88052", "#82503c", "#513d37"));
      texture(t, "wood");
      for (let i = 0; i < 21; i++) {
        let x = r() * 150,
          y = between(r, 100, 555);
        line(x, y, x + between(r, 3, 22), y + between(r, -3, 2), "#e3af7547", 1.4);
      }
      let panel = path("M4 15 H154 V136 Q148 156 121 142 L103 146 Q78 179 48 149 L19 152 Q-1 149 4 121Z");
      cut(panel, vgrad(24, 165, fabric[1], fabric[0], fabric[1]), 8);
      texture(panel, "weave", 0.88);
      stitch(
        "M13 40 V129 Q16 149 53 140 Q80 167 99 138 L120 134 Q145 148 145 127 V39",
        "#fff2cd99",
        1.8,
        [6, 5],
      );
      // Sewn direction markers remain legible without the color cue.
      stack(79, 119, up ? 0 : P);
      pen(up === null ? "M-9 0 H9" : "M-9 5 L0 -4 L9 5", "#fff1c7af", 4);
      pop();
      for (let i = 0; i < 4; i++) brass(i % 2 ? 136 : 22, i > 1 ? 126 : 64, 3);
      rect(0, 138, 159, 590, vgrad(138, 680, "#13233108", "#15283495", "#142032"));
      texture(cliff, "grain", 0.75);
      pop();
      pen(cliff, "#260e1c67", 1.4);
      const top = roundPath(1, 2, 156, 44, 11);
      cloth(top, vgrad(2, 46, fabric[3], fabric[2], fabric[0]), 6, "felt");
      stitch("M9 19 L9 28 Q8 36 16 36 H142 Q150 36 150 28 L150 21", "#fff1cfce", 2, [6, 5]);
      box(3, 0, 152, 10, 5, "#ffebb2");
      box(5, 0, 148, 4, 2, "#fffbd7");
      for (let i = 0; i < 52; i++) {
        let x = 3 + r() * 151,
          y = r() * 8 + 2;
        line(x, y, x + r() * 4, y - 3, "#85543544", 0.9);
      }
      cross(17, 20, 3.6);
      cross(140, 20, 3.6);
      dot(78, 18, 36, "#ffffff24", 1.1);
    },
    1.18,
  );
}
function floorTile(x, y, i, up, d) {
  const key = "tile" + (up === null ? "n" : up ? "g" : "r") + (i % 4);
  const cl = artCache[key] ?? (artCache[key] = makeCliff(i % 4, up));
  stamp(cl, x - 79, y);
  if (d) {
    txt(dateLabel(d.date).toUpperCase(), x, y + 66, 14, "#fff5dc", "center", "body", 700);
    txt(cash(d.c), x, y + 91, 20, "#fffcdf", "center", "mono", 800, 124);
  }
}
function makeGarden() {
  const list = [];
  const r = seeded(9118 + biome);
  for (let i = 0; i < 9; i++) {
    list.push(
      render(240, 280, () => {
        if (i < 3 && biome === 1) {
          blossom(112, 278, 1.1 + r() * 0.27, r);
        } else if (i < 3) {
          paperFir(129, 270, 1.3 + r() * 0.54, biome === 2 ? "#39617a" : theme.leaf, "#14264143", r);
          paperFir(67, 272, 0.81 + r() * 0.28, theme.pine, "#15223266", r);
          paperFir(182, 276, 0.55 + r() * 0.39, theme.near, "#0a2f3959", r);
        }
        for (let j = 0; j < 9; j++)
          paperPlant(
            39 + r() * 167,
            276,
            0.65 + r() * 0.95,
            r,
            theme.leaf,
            j % 3 === 0 ? pick(r, ["#fff9dc", theme.accent, "#ffce56"]) : null,
          );
      }),
    );
  }
  return list;
}
function closure(d, prev) {
  let x = (prev.rx + d.lx) / 2,
    y = max(d.y, prev.y),
    w = min(d.closed, 3) * 58;
  const p = new Path2D();
  p.moveTo(prev.rx - 9, prev.y + 30);
  p.quadraticCurveTo(x, y + 87, d.lx + 9, d.y + 32);
  thread(p, "#b89761", 2.6);
  for (let i = 0; i < min(3, d.closed); i++) {
    let a = (i + 0.5) / min(3, d.closed);
    const yy = (1 - a) ** 2 * (prev.y + 30) + 2 * (1 - a) * a * (y + 87) + a * a * (d.y + 32);
    stack(prev.rx - 9 + (w + 18) * a, yy, 0.14 * sin(age * 3 + i * 2.6));
    cut(poly([-15, 0, 15, 0, 0, 30]), i % 2 ? "#d65a40" : "#eab74d", 3);
    stitch("M-10 4 L0 23 L10 4", "#fff5c8", 1.25, [3, 3]);
    pop();
  }
}
function ground() {
  let ds = level.days;
  let garden = artCache.garden ?? (artCache.garden = makeGarden());
  for (const d of ds) {
    if (d.x < cam - 355 || d.x > cam + W + 239) continue;
    if (d.i === 0) {
      stamp(garden[0], d.x - 344, d.y - 272);
      stamp(garden[4], d.x - 190, d.y - 269);
    }
    if (d.i % 7 === 6 || d.i % 11 === 3) stamp(garden[d.i % 3], d.x - 143, d.y - 271);
    else if (d.i % 3 !== 1) stamp(garden[3 + (d.i % 6)], d.x - 132, d.y - 270);
    if (d.closed) closure(d, ds[d.i - 1]);
  }
  // Draw lower adjacent blocks first, so the lip of a step remains visible.
  const visible = ds.filter((d) => d.x > cam - 95 && d.x < cam + W + 95).sort((a, b) => b.y - a.y);
  if (cam < 235) {
    floorTile(ds[0].x - 312, ds[0].y, 8, true);
    floorTile(ds[0].x - 156, ds[0].y, 7, true);
  }
  for (let i = 1; i < 5; i++)
    if (level.last.x + i * 156 < cam + W + 95) floorTile(level.last.x + i * 156, level.last.y, i, true);
  for (let d of visible) floorTile(d.x, d.y, d.i, d.up, d);
  for (const d of ds) {
    if (d.x < cam - 121 || d.x > cam + W + 121) continue;
    const r = seeded(3771 + d.i);
    if (!level.checkpoints.includes(d.i) && !level.springs.some((b) => b.i === d.i) && d.i % 2 === 0) {
      const x = d.x + (d.i % 4 === 0 ? 54 : -53);
      paperPlant(x, d.y + 1, 0.92, r, theme.leaf, d.i % 3 ? theme.accent : "#fff6cb");
    }
  }
}
function bench(x, y, width) {
  const p = roundPath(x, y, width, 26, 10);
  cloth(p, vgrad(y, y + 26, "#f6c66e", "#b7713d", "#844232"), 5, "wood");
  box(x + 2, y, width - 4, 6, 3, "#ffe59e");
  for (const u of [x + 13, x + width - 13]) brass(u, y + 15, 4.8);
  stitch(roundPath(x + 27, y + 7, width - 54, 12, 5), "#ffce8f", 1.4, [5, 6]);
}
function sideRoutes() {
  for (const b of level.skyPads) {
    if (b.rx < cam - 50 || b.lx > cam + W + 50) continue;
    const mid = (b.lx + b.rx) / 2;
    for (const sign of [-1, 1]) {
      let xx = mid + sign * (b.rx - b.lx) * 0.39;
      thread(poly([xx - sign * 14, b.y - 800, xx, b.y + 12], false), "#9b7748", 3);
      const tag = poly([xx, b.y - 25, xx - sign * 28, b.y - 39, xx, b.y - 58]);
      fill(tag, theme.accent);
    }
    bench(b.lx, b.y, b.rx - b.lx);
  }
  for (const s of level.springs) {
    if (s.x < cam - 80 || s.x > cam + W + 80) continue;
    stack(s.x, s.y, 0, 1, 1 - s.squash * 0.5);
    box(-29, -9, 58, 9, 4, "#703b31");
    box(-21, -31, 42, 24, 7, "#e8b458");
    for (let i = 0; i < 4; i++) line(-20, -27 + i * 5, 20, -25 + i * 5, "#b05a23", 3);
    patch(-34, -45, 68, 21, 9, "#eea42b", 3, "#fff8b5");
    pen("M-12 -48 L0 -56 L12 -48 M-12 -59 L0 -67 L12 -59", "#633b2c", 5);
    pen("M-12 -49 L0 -57 L12 -49 M-12 -60 L0 -68 L12 -60", "#fff6ba", 3);
    pop();
  }
  for (const b of level.wind) {
    if (b.x < cam - 65 || b.x > cam + W + 65) continue;
    stack(b.x, b.y);
    for (let j = 0; j < 8; j++) {
      const q = (age * 1.18 + b.phase + j * 0.148) % 1;
      stack();
      fade(sin(q * P) * 0.77);
      let u = sin(j * 2 + q * 9) * 28;
      pen(poly([u - 7, -q * 185 + 9, u, -q * 185, u + 7, -q * 185 + 9], false), "#cafbff", 3);
      pop();
    }
    box(-43, -10, 86, 11, 5, "#e5f6f2");
    for (let j = -3; j <= 3; j++) dot(j * 10, -4.5, 3, "#476694");
    pop();
  }
}
function signBoard(x, y) {
  stack(x, y, -0.08);
  box(-8, -100, 16, 103, 6, "#71432e");
  rect(-3, -80, 5, 78, "#ce834b");
  const p = poly([-47, -105, 26, -105, 59, -77, 26, -50, -47, -50]);
  cloth(p, vgrad(-105, -50, "#d99c5a", "#a45132"), 5, "wood");
  pen("M-25 -77 H28 M11 -92 L28 -77 L11 -62", "#fff3c5", 7);
  brass(-38, -95, 3.8);
  brass(-38, -59, 3.8);
  pop();
}
function postFlag(d, on) {
  stack(d.x, d.y);
  box(-7, -172, 14, 170, 6, vgrad(-172, 0, "#e7c078", "#a35d38"));
  brass(0, -175, 11);
  const wave = sin(age * 4 + d.i) * 5;
  let flag = poly([1, -159, 84, -156 + wave, 64, -128 + wave, 84, -98 + wave, 1, -102]);
  cloth(flag, on ? "#eb6239" : "#e5dbb4", 4, "weave");
  if (on) {
    pen("M18 -131 L30 -120 L48 -144", "#fff7d4", 6);
  } else {
    rect(15, -143, 36, 25, "#6a786c");
    pen("M16 -141 L33 -128 L50 -141", "#f8f0d7", 3);
  }
  let p = roundPath(-28, -32, 56, 31, 7);
  cloth(p, on ? "#3a9682" : "#885744", 4, "wood");
  brass(-16, -17, 4);
  brass(16, -17, 4);
  pop();
}
function bigBell(x, y, z = 1, angle = 0) {
  stack(x, y, angle, z);
  glow(0, 18, 78, "#ffe25a66");
  dot(0, 32, 12, "#743d24");
  dot(-2, 29, 9, "#ffac36");
  pen(oval(0, -42, 8), "#904829", 8);
  pen(oval(0, -42, 8), "#f7bf43", 4);
  const p = path("M-43 31 Q-49 25 -37 17 Q-29 13 -28 -8 C-26 -48 26 -48 28 -8 Q29 13 37 17 Q49 25 43 31 Z");
  cloth(p, grad(-40, 0, 40, 0, ["#ab541e", "#ffdc69", "#fff1a3", "#edac2d", "#b56117"]), 6, "paper");
  pen("M-39 20 Q0 14 39 20", "#b46522", 4);
  pen("M-38 24 Q0 18 38 24", "#fff198", 3);
  spark(-13, -10, 9, "#fffbd3");
  pop();
}
function gate() {
  const x = level.end,
    y = level.last.y;
  if (x > cam + W + 220) return;
  stack(x, y);
  for (let s of [-1, 1]) {
    let xx = s * 87;
    box(xx - 11, -240, 22, 240, 5, "#7b482b");
    rect(xx - 7, -229, 8, 214, "#b67540");
    patch(xx - 21, -47, 42, 44, 7, "#7d4437");
    brass(xx, -25, 6);
  }
  cut(poly([-131, -216, -114, -227, 0, -281, 113, -227, 131, -216, 109, -207, -108, -207]), "#843c36", 7);
  pen("M-124 -226 L0 -279 L124 -226", "#e27444", 15);
  pen("M-114 -227 L0 -274 L114 -227", "#ffd390", 3, [6, 6]);
  patch(-74, -235, 148, 38, 10, "#204657", 4);
  labelSpacing("SKY POST", 0, -215, 17, "#ffecba", 1.4);
  line(0, -195, 0, -151, "#88583a", 5);
  bigBell(0, -120, 1.27, level.ring > 0 ? sin(level.ring * 14) * 0.44 : sin(age * 1.8) * 0.08);
  thread(poly([0, -78, 0, -35], false), "#b4452f", 5);
  brass(0, -36, 9);
  pop();
}
