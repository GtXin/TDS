// Tactile materials. Every texture, shape and character is drawn here.
function stack(x = 0, y = 0, a = 0, sx = 1, sy = sx) {
  ctx.save();
  ctx.translate(x, y);
  if (a) ctx.rotate(a);
  if (sx !== 1 || sy !== 1) ctx.scale(sx, sy);
}
function pop() {
  ctx.restore();
}
function fade(a) {
  ctx.globalAlpha *= clamp(a, 0, 1);
}
function path(d) {
  return typeof d === "string" ? new Path2D(d) : d;
}
function fill(p, c) {
  ctx.fillStyle = c;
  ctx.fill(path(p));
}
function pen(p, c, w = 1, dash = null) {
  ctx.lineWidth = w;
  ctx.strokeStyle = c;
  ctx.lineCap = "round";
  ctx.lineJoin = "round";
  if (dash) ctx.setLineDash(dash);
  ctx.stroke(path(p));
  if (dash) ctx.setLineDash([]);
}
function rect(x, y, w, h, c) {
  ctx.fillStyle = c;
  ctx.fillRect(x, y, w, h);
}
function roundPath(x, y, w, h, r = 0) {
  const p = new Path2D();
  if (p.roundRect) p.roundRect(x, y, w, h, r);
  else p.rect(x, y, w, h);
  return p;
}
function box(x, y, w, h, r, c) {
  fill(roundPath(x, y, w, h, r), c);
}
function oval(x, y, rx, ry = rx, a = 0) {
  const p = new Path2D();
  p.ellipse(x, y, rx, ry, a, 0, TAU);
  return p;
}
function dot(x, y, r, c, ry = r, a = 0) {
  fill(oval(x, y, r, ry, a), c);
}
function line(x, y, xx, yy, c, w, dash) {
  const p = new Path2D();
  p.moveTo(x, y);
  p.lineTo(xx, yy);
  pen(p, c, w, dash);
}
function poly(points, close = true) {
  let p = new Path2D();
  p.moveTo(points[0], points[1]);
  for (let i = 2; i < points.length; i += 2) p.lineTo(points[i], points[i + 1]);
  if (close) p.closePath();
  return p;
}
function starPath(x, y, r, n = 5, ratio = 0.5, a = -P / 2) {
  let p = new Path2D();
  for (let i = 0; i < 2 * n; i++) {
    let rr = i % 2 ? r * ratio : r,
      theta = a + (i * P) / n;
    p.lineTo(x + cos(theta) * rr, y + sin(theta) * rr);
  }
  p.closePath();
  return p;
}
function shade(c, x, y, b) {
  ctx.shadowColor = c;
  ctx.shadowOffsetX = x;
  ctx.shadowOffsetY = y;
  ctx.shadowBlur = b;
}
function noShade() {
  shade("transparent", 0, 0, 0);
}
function cut(p, color, b = 5) {
  shade("#13253846", b * 0.42, b, b * 1.3);
  fill(p, color);
  noShade();
}
function grad(x, y, xx, yy, colors) {
  let g = ctx.createLinearGradient(x, y, xx, yy);
  colors.forEach((c, i) => g.addColorStop(i / (colors.length - 1), c));
  return g;
}
function vgrad(y, yy, ...colors) {
  return grad(0, y, 0, yy, colors);
}
function glow(x, y, r, c) {
  let g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, c);
  g.addColorStop(1, c.slice(0, 7) + "00");
  dot(x, y, r, g);
}
const fonts = {
  body: '"Arial Rounded MT Bold","Trebuchet MS",Arial,sans-serif',
  display: '"Arial Rounded MT Bold","Trebuchet MS",Arial,sans-serif',
  serif: 'Georgia, "Times New Roman",serif',
  mono: '"SF Mono",Menlo,Consolas,monospace',
};
function txt(t, x, y, size, color, align = "center", font = "body", weight = 800, limit = 5000) {
  ctx.font = weight + " " + size + "px " + fonts[font];
  ctx.textAlign = align;
  ctx.textBaseline = "middle";
  ctx.fillStyle = color;
  ctx.fillText(t, x, y, limit);
}
function labelSpacing(t, x, y, size, c, spacing = 2, align = "center") {
  stack();
  if ("letterSpacing" in ctx) ctx.letterSpacing = spacing + "px";
  txt(t, x, y, size, c, align);
  pop();
}
function render(w, h, draw, density = 1) {
  const el = document.createElement("canvas");
  el.width = ceil(w * density);
  el.height = ceil(h * density);
  let original = ctx;
  ctx = el.getContext("2d");
  ctx.scale(density, density);
  try {
    draw();
  } finally {
    ctx = original;
  }
  return { img: el, w, h };
}
function stamp(a, x = 0, y = 0, w = a.w, h = a.h) {
  ctx.drawImage(a.img, x, y, w, h);
}
let fabrics = {};
function fibers() {
  let rand = seeded(8011);
  for (let name of ["paper", "felt", "weave", "wood", "grain"]) {
    const N = 256,
      tile = render(N, N, () => {
        let map = ctx.createImageData(N, N),
          d = map.data;
        for (let y = 0; y < N; y++)
          for (let x = 0; x < N; x++) {
            let k = (x + N * y) * 4,
              u = rand() - 0.5;
            let amt = u * 52;
            if (name === "weave")
              amt += sin((x * P) / 2) * 13 + cos((y * P) / 2) * 10 + sin(((x - y) * P) / 4) * 9;
            if (name === "wood")
              amt = u * 32 + 10 * cos(y * 0.73 + cos(x * 0.043) + sin(y * 0.09)) * sin(y * 1.47);
            if (name === "felt") amt = u * 73 + sin(x * 2 + y * 0.9) * 8;
            d[k] = d[k + 1] = d[k + 2] = amt > 0 ? 255 : 0;
            d[k + 3] = abs(amt) * (name === "paper" ? 0.52 : name === "weave" ? 0.65 : 0.72);
          }
        ctx.putImageData(map, 0, 0);
        if (name !== "grain") {
          const n = name === "felt" ? 2050 : name === "wood" ? 160 : 460;
          for (let i = 0; i < n; i++) {
            const x = rand() * N,
              y = rand() * N,
              a = rand() * TAU;
            line(
              x,
              y,
              x + (name === "wood" ? rand() * 50 : cos(a) * rand() * 7),
              y + (name === "wood" ? 0.6 : sin(a) * rand() * 5),
              rand() < 0.5 ? "#fffce332" : "#2f161421",
              rand() * 0.95 + 0.25,
            );
          }
        }
      });
    fabrics[name] = ctx.createPattern(tile.img, "repeat");
  }
}
function texture(p, name = "paper", alpha = 0.75) {
  stack();
  fade(alpha);
  fill(p, fabrics[name]);
  pop();
}
function cloth(p, c, depth = 4, mat = "felt", detail = true) {
  if (depth > 0) {
    stack(0, depth * 0.7);
    fill(p, "#26323b80");
    pop();
    cut(p, c, depth);
  } else fill(p, c);
  if (detail) texture(p, mat, 0.86);
  pen(p, "#23192329", 1.6);
}
function stitch(p, c = "#fff5da", w = 1.9, d = [5, 5]) {
  stack(0, 1.3);
  pen(p, "#2b172546", w + 1.15, d);
  pop();
  pen(p, c, w, d);
}
function thread(p, c, w = 3) {
  pen(p, "#14213259", w + 1.6);
  pen(p, c, w);
  pen(p, "#fff9db96", w * 0.32, [3, 4]);
}
function brass(x, y, r = 5) {
  dot(x + 1, y + 1, r + 1, "#3e1d1899");
  dot(x, y, r, vgrad(y - r, y + r, "#fff4bd", "#df9c3b", "#935018"));
  dot(x - 1, y - r * 0.32, r * 0.55, "#fff4c4", r * 0.25, -0.2);
}
function patch(x, y, w, h, r, c, d = 4, edge = "#ffffff87") {
  const p = roundPath(x, y, w, h, r);
  cloth(p, c, d, "weave");
  stitch(roundPath(x + 5, y + 5, w - 10, h - 10, max(1, r - 5)), edge, 1.45, [4, 4]);
}
function cross(x, y, r, c = "#e7d1a0") {
  line(x - r, y - r, x + r, y + r, "#20192766", 3);
  line(x + r, y - r, x - r, y + r, "#20192766", 3);
  line(x - r, y - r - 1, x + r, y + r - 1, c, 2);
  line(x + r, y - r - 1, x - r, y + r - 1, c, 2);
}
function spark(x, y, size, c = "#fff4a0") {
  fill(starPath(x, y, size, 4, 0.24), c);
}
function paperPlant(x, y, size, r, leaf, flower) {
  stack(x, y, 0, size);
  for (let i = 0; i < 5; i++) {
    let a = between(r, -1.3, 1.3),
      l = between(r, 10, 26);
    stack(0, 0, a);
    const p = oval(0, -l / 2, 4.2, l / 2);
    fill(p, i % 2 ? leaf : "#5c9c66");
    line(0, -3, 0, -l * 0.8, "#fff0bf82", 1);
    pop();
  }
  if (flower) {
    let a = r() * 0.7 - 0.35;
    stack(0, 0, a);
    line(0, 1, 0, -22, leaf, 2);
    for (let i = 0; i < 6; i++) dot(cos((i * TAU) / 6) * 5, -22 + sin((i * TAU) / 6) * 5, 4.2, flower);
    dot(0, -22, 3.5, "#fcb537");
    pop();
  }
  pop();
}
