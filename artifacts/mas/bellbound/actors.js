// Purl, a small fox entrusted with the closing bell.
function foxHead(blink) {
  // The ears and muzzle are separate pieces of felt.
  for (const s of [-1, 1]) {
    stack(s * 21, -16, s * 0.12, s, 1);
    cloth("M-15 0 Q-2 -16 11 -28 Q16 -31 15 -18 L13 12Z", "#ac492a", 3.5);
    fill("M-6 -1 L10 -21 L8 5Z", "#ffb779");
    pen("M4 -15 L11 -23 L11 -12", "#572f2e", 4);
    pop();
  }
  const mask = path(
    "M-31 -9 Q-25 -31 0 -28 Q27 -27 31 -9 L36 6 L30 5 L36 11 Q24 24 0 26 Q-22 25 -35 12 L-29 8 L-35 6Z",
  );
  cloth(mask, vgrad(-28, 21, "#ffac45", "#ec692e", "#b4442f"), 3);
  const white = path(
    "M-35 6 Q-21 -2 -6 8 L5 13 L13 7 Q26 -2 35 5 L31 8 L37 11 Q23 24 2 25 Q-21 25 -35 11 L-29 8Z",
  );
  cloth(white, "#fff2c9", 1);
  stitch("M-27 13 Q-14 22 1 21 Q19 21 29 12", "#c79069", 1, [3, 3]);
  for (let s of [-1, 1]) {
    const xx = 4 + s * 15;
    if (blink) pen(poly([xx - 4, 3, xx, 1, xx + 4, 3], false), "#362331", 3);
    else {
      dot(xx, 1, 5, "#823c24", 6.8);
      dot(xx, 0, 4.7, "#251e28", 6.2);
      dot(xx + 1, -2.2, 1.9, "#fff9ec");
      dot(xx - 1, 3.2, 0.85, "#92bdb9");
    }
    dot(xx + s * 4, 9, 4.8, "#ec9d73", 2.1);
  }
  fill("M0 9 Q5 7 11 9 Q10 15 6 15 Q2 15 0 9", "#362431");
  pen("M6 14 Q8 18 12 15", "#492d2b", 1.65);
  // A miniature teal aviator's cap and brass lenses.
  cloth("M-31 -10 Q-27 -35 0 -34 Q27 -34 31 -11 Q2 -19 -31 -10", "#176579", 2.5, "weave");
  pen("M-29 -15 Q0 -25 29 -15", "#6a3826", 7);
  for (let s of [-1, 1]) {
    stack(2 + s * 13, -19, s * 0.12);
    dot(0, 1, 11.7, "#55342c", 10.7);
    dot(0, 0, 11, "#ffce63", 10);
    dot(0, -0.2, 8.5, "#16364a", 7.5);
    dot(0, -1, 7, vgrad(-7, 5, "#51b4b6", "#256281", "#16364a"), 6);
    pen("M-5 -2 L-2 -5 M-1 -2 L1 -4", "#fff5ce", 1.7);
    pop();
  }
}
function paw(x, y, a, boot = true) {
  stack(x, y, a);
  if (boot) {
    box(-6, -16, 13, 19, 6, "#64332a");
    cloth(roundPath(-8, -10, 22, 12, 6), "#482834", 1.8);
    line(-3, -8, 5, -8, "#c77c43", 2.5);
    line(-5, 1, 10, 1, "#eca254", 2);
  } else {
    box(-6, -17, 13, 19, 6, "#e67731");
    dot(0, 0, 7.7, "#60332b", 7.4);
    line(-4, -4, 4, -4, "#e89959", 1.8);
  }
  pop();
}
function makeHead(closed) {
  return render(
    98,
    93,
    () => {
      stack(48, 52);
      foxHead(closed);
      pop();
    },
    1.6,
  );
}
function fox(x, y, dir, run, phase, air, vy, t, squash = 0, preview = 1) {
  stack(x, y, 0, dir * preview, preview);
  const stride = sin(phase),
    bob = air ? 0 : run * abs(cos(phase)) * 4 + sin(t * 3.5) * 1.6;
  const scale = squash * 0.11;
  ctx.scale(1 + scale, 1 - scale);
  if (air) ctx.rotate(clamp(vy / 7200, -0.115, 0.105));
  stack(0, -bob);
  stack(-11, -22, -0.08 + 0.19 * sin(phase * 0.52) * run + 0.17 * sin(t * 3) + (air ? vy * 0.00026 : 0));
  cloth("M4 0 C-34 23 -51 6 -62 -19 Q-60 -18 -55 -17 L-59 -26 C-27 -28 -9 -21 4 0Z", "#d6602c", 3);
  cloth(
    "M-59 -26 Q-46 -27 -34 -22 L-40 -18 L-31 -15 L-39 -11 L-31 -6 L-43 -3 L-39 3 Q-55 -4 -62 -19 L-55 -17 Z",
    "#fff1c9",
    0.8,
  );
  stitch("M-27 4 Q-17 5 -8 0", "#f6a954", 1.25, [3, 3]);
  pop();
  const speedStep = run * stride;
  for (const sign of [1, -1]) {
    let a = -sign * speedStep * 0.78;
    paw(
      sign * 9 + speedStep * sign * 12,
      air ? (sign > 0 ? -5 : -13) : -max(-sign * cos(phase) * run, 0) * 10 + bob * 0.45,
      air ? (sign > 0 ? -0.39 : 0.86) : a * 0.64,
    );
  }
  paw(18 + speedStep * 8, -26 - (air ? 10 : 0), air ? -0.6 : -0.3);
  cloth("M-15 -39 Q0 -48 14 -39 L18 -16 Q3 -9 -16 -14Z", "#276678", 3, "weave");
  stitch("M-11 -20 Q0 -16 12 -20", "#91c1bc", 1.4, [3, 3]);
  line(-10, -38, 13, -20, "#513227", 6);
  line(-10, -39, 13, -21, "#c78247", 3.6);
  patch(-24, -34, 21, 22, 6, "#a96337", 2);
  brass(-14, -23, 3.4);
  paw(-14 - speedStep * 11, -23 - (air ? 9 : 0), air ? 0.97 : speedStep * 0.7, false);
  stack(-10, -39, 0.05 * sin(t * 5));
  const d = 42 + run * 16,
    off = sin(t * 9) * 4;
  let scarf = new Path2D();
  scarf.moveTo(0, -6);
  scarf.bezierCurveTo(-d * 0.4, -4, -d * 0.6, -17 + off, -d, -6 + off);
  scarf.lineTo(-d + 9, off);
  scarf.lineTo(-d - 1, 7 + off);
  scarf.bezierCurveTo(-d * 0.6, -2 + off, -d * 0.3, 12, 0, 4);
  scarf.closePath();
  cloth(scarf, "#e44936", 2);
  pen(poly([-d + 16, -8 + off, -d + 16, 3 + off], false), "#ffc78a", 3);
  pop();
  cloth(roundPath(-20, -47, 41, 14, 7), "#ce382e", 2.5);
  pen("M-15 -37 Q0 -31 16 -37", "#ff835d", 2.5);
  stack(1.3 + run * 4, -60, 0.044 * sin(t * 3.4) + run * 0.07 + (air ? vy * 0.00013 : 0));
  let closed = t % 4.7 > 4.52;
  let k = "head" + closed;
  stamp(artCache[k] ?? (artCache[k] = makeHead(closed)), -48, -52);
  pop();
  pop();
  pop();
}
function windbug(x, y, t, phase) {
  stack(x, y);
  let r = sin(t * 13 + phase);
  for (let i = -1; i <= 1; i += 2) {
    stack(i * 13, -4 + min(r * i * 3, 0), r * i * 0.35);
    box(-8, -6, 16, 10, 5, "#4c2930");
    pop();
  }
  stack(0, -22 + r * 1.4);
  stack(0, -14, 0.2 * cos(t * 5 + phase));
  line(0, -4, 0, -21, "#ab5f2c", 5);
  for (let s of [-1, 1]) {
    pen(oval(6 * s, -21, 6, 5), "#74302a", 5);
    pen(oval(6 * s, -22, 6, 5), "#ffc557", 3.2);
  }
  pop();
  let p = path("M-27 14 Q-30 -15 -7 -20 Q17 -25 25 -3 L29 14Z");
  cloth(p, vgrad(-19, 13, "#754456", "#382536", "#291e30"), 4);
  stitch("M-24 0 Q-4 -10 24 -2", "#c08980", 1.6, [3, 4]);
  for (let i of [-1, 1]) {
    dot(i * 10, 3, 7.4, "#ffdc8a", 8.4);
    dot(i * 10 + 1.5, 5, 3.45, "#211628", 4.8);
    line(i * 2, 0, i * 17, -7, "#35212e", 5);
  }
  box(-27, 11, 56, 5, 2, "#b84b40");
  pop();
  pop();
}
function buttonCoin(x, y, size, t, staticIcon = false) {
  const s = staticIcon ? 1 : 0.27 + 0.73 * abs(cos(t));
  stack(x, y, 0, size);
  if (!staticIcon) glow(0, 0, 27, "#ffe36063");
  stack(0, 0, 0, s, 1);
  dot(2, 3, 15.7, "#873c1a");
  dot(0, 0, 16, "#9e541b");
  dot(0, -1, 14.8, vgrad(-16, 12, "#fff5a1", "#ffd548", "#f2a225"));
  dot(0, 0, 11.9, "#c37a22");
  dot(0, 1, 11.1, "#ffc533");
  dot(0, -1, 9.8, "#ffdb4c");
  for (let a of [-1, 1])
    for (let b of [-1, 1]) {
      dot(a * 3.7, b * 3.7 + 1, 2.3, "#fff6a4");
      dot(a * 3.7, b * 3.7, 2.3, "#83451b");
    }
  pen("M-12 -6 Q-9 -12 -4 -12", "#fff7c6", 2.8);
  pop();
  if (!staticIcon && sin(t * 2.1) > 0.66) spark(7, -11, 7, "#fff6d1");
  pop();
}
function volumeStar(x, y, r, t, on = true, world = false) {
  stack(x, y, sin(t * 2) * 0.09);
  if (world) glow(0, 0, r * 1.75, "#fff17d82");
  let p = starPath(0, 0, r, 5, 0.6);
  if (on) {
    cut(p, "#7c4933", 4);
    pen(p, "#904d27", 5);
    fill(p, vgrad(-r, r, "#fff9a4", "#ffbe38", "#ef8133"));
    pen(p, "#ffed90", 3.1);
    stitch(starPath(0, 0, r * 0.78, 5, 0.61), "#b464298e", 1.5, [3, 3]);
    const tiny = starPath(0, 0, r * 0.43, 4, 0.55);
    fill(tiny, "#3c9288");
    pen(tiny, "#fff7be", 2.6);
    if (world) spark(r * 0.55, -r * 0.57, 6 + sin(t * 5) * 3);
  } else {
    fill(p, "#142c36");
    pen(p, "#fff2ce81", 1.75, [3, 3]);
  }
  pop();
}
function tokens() {
  for (const b of level.coins) {
    if (!b.got && b.x > cam - 38 && b.x < cam + W + 38)
      buttonCoin(b.x, b.y + sin(time * 3 + b.x) * 3, 0.97, quiet ? 0 : time * 2 + b.x * 0.004);
  }
  for (const p of level.pins)
    if (!p.taken && p.x > cam - 50 && p.x < cam + W + 50)
      volumeStar(p.x, p.y + sin(time * 2 + p.i) * 5, 29, time, true, true);
}
function poof(x, y, color, count = 7, speed = 1, shape = "paper") {
  for (let i = 0; i < (quiet ? min(count, 4) : count); i++) {
    let a = Math.random() * TAU,
      v = between(Math.random, 70, 239) * speed,
      span = between(Math.random, 0.27, 0.66);
    fx.push({
      x,
      y,
      dx: v * cos(a),
      dy: v * sin(a) - 95,
      life: span,
      span,
      color: Array.isArray(color) ? pick(Math.random, color) : color,
      size: between(Math.random, 2.2, 6.8),
      shape,
      rot: a,
    });
  }
}
function particles() {
  for (let b of fx) {
    stack(b.x, b.y, b.rot + b.life * 9);
    fade(min(1, b.life * 5));
    if (b.shape === "spark") spark(0, 0, b.size * 1.7, b.color);
    else if (b.shape === "dust") dot(0, 0, b.size, b.color);
    else rect(-b.size, -b.size * 0.5, b.size * 2, b.size, b.color);
    pop();
  }
}
function castShadow() {
  let y = 1e3,
    x = hero.x;
  for (let d of level.days.concat(level.skyPads))
    if (x >= d.lx - 5 && x <= d.rx + 5 && d.y >= hero.y - 1) y = min(y, d.y);
  if (y > 820) return;
  stack();
  fade(0.72 * clamp(1 - (y - hero.y) / 310, 0.08, 1));
  dot(x, y + 4, 30, "#211b2e8a", 5);
  dot(x, y + 1, 19, "#29162b80", 3.5);
  pop();
}
