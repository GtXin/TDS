// Shared opening dates on x, shared net account return on y.
function patchCloud(c, x, y, s, col, edge) {
  c.save();
  c.translate(x, y);
  c.scale(s, s);
  const cloud =
    "M-46 8 Q-51 -4 -33 -8 Q-28 -27 -6 -19 C7 -39 29 -27 31 -12 Q53 -10 48 6 Q47 13 33 12 L-32 13 Q-42 14 -46 8Z";
  shape(c, cloud, col);
  if (art.stitches) {
    c.setLineDash([3, 4]);
    c.scale(0.92, 0.86);
    shape(c, cloud, null, edge, 1.25);
  }
  c.restore();
}
function balloon(c, x, y, s, col, thread) {
  c.save();
  c.translate(x, y);
  c.scale(s, s);
  shape(c, "M-8 14 L-4 26 L4 26 L8 14", null, thread, 1.5);
  shape(c, "M0 20 C-38 0 -19 -21 0 -21 C21 -21 33 1 0 20Z", col, thread, 1.3);
  shape(c, "M0 19 C-14 3 -11 -21 0 -21 C10 -21 14 3 0 19Z", "#fff2ca");
  rect(c, -5, 24, 10, 7, 2, "#b36c43", thread, 1.2);
  rect(c, -8, 14, 16, 3.5, 1, "#365c5a");
  c.restore();
}
function grove(c, x, y, h, col) {
  c.save();
  c.translate(x, y);
  c.scale(h / 60, h / 60);
  rect(c, -1, -10, 3, 17, 0, col);
  shape(c, "M0 -56 L-10 -33 L-6 -33 L-15 -19 L-10 -19 L-19 -6 L17 -6 L9 -19 L15 -19 L5 -33 L9 -33Z", col);
  c.restore();
}
function valley(c, w, h, d) {
  const r = dice(380);
  c.fillStyle = shade(
    c,
    0,
    h,
    d ? ["#153448", "#265066", "#294c56", "#323e4d"] : ["#a4d7d4", "#dae9d5", "#f9edc6", "#eed4ac"],
  );
  c.fillRect(0, 0, w, h);
  const thread = d ? "#a7d3ca66" : "#699b9873";
  const sunX = w * 0.793,
    sunY = h * 0.21,
    rad = Math.min(24, w * 0.052);
  halo(c, sunX, sunY, rad * 2.6, d ? "#ecbb7030" : "#fff6bdc7", "#fff8c100");
  oval(c, sunX, sunY, rad, rad, d ? "#e7b977" : "#f8ca6b");
  c.save();
  c.setLineDash([2, 3]);
  oval(c, sunX, sunY, rad * 0.89, rad * 0.89, null, "#fff3b0", 1.3);
  c.restore();
  for (const [x, y, s] of [
    [0.16, 0.2, 0.73],
    [0.47, 0.12, 0.9],
    [0.71, 0.305, 0.53],
    [0.94, 0.15, 0.82],
    [0.3, 0.44, 0.6],
  ]) {
    patchCloud(c, x * w, h * y, s * Math.min(1.15, w / 490), d ? "#447083" : "#fff7e2", thread);
  }
  for (let i = 0; i < 6; i++) {
    summit(
      c,
      w * (i * 0.22 - 0.06),
      h * (0.37 + r() * 0.24),
      w * 0.48,
      h * 0.68,
      d ? "#2a565f" : "#bbd3bf",
      d ? "#2e6065" : "#d2dfc5",
      d ? "#527782" : "#f7f3da",
    );
  }
  for (let i = 0; i < 3; i++) {
    const wave = (x) =>
      h * (0.72 + i * 0.106) +
      Math.sin(x * 0.013 + 0.33 + i * 1.8) * h * 0.057 +
      Math.sin(0.031 * x + i * 3) * h * 0.018;
    const pts = [];
    for (let x = 0; x <= w + 6; x += 6) pts.push([x, wave(x)]);
    const color = d ? ["#29545e", "#224551", "#153944"][i] : ["#abccb5", "#81b2a9", "#528e8e"][i];
    xy(c, [[0, h], ...pts, [w, h]], color);
    if (art.stitches) {
      c.save();
      c.setLineDash([2.2, 4.5]);
      xy(
        c,
        pts.map(([x, y]) => [x, y + 5]),
        null,
        d ? "#5d8e8b" : "#f6f4cb9e",
        1.1,
        false,
      );
      c.restore();
    }
    for (let n = 0; n < w / 30; n++) {
      const x = r() * w;
      grove(c, x, wave(x) + 3, 8 + r() * (i + 1) * 9, color);
    }
  }
  c.save();
  c.globalAlpha = d ? 0.045 : 0.065;
  c.strokeStyle = d ? "#eaf7e2" : "#1f4a49";
  c.lineWidth = 0.7;
  for (let x = -h; x < w; x += 5) {
    c.beginPath();
    c.moveTo(x, 0);
    c.lineTo(x + h, h);
    c.stroke();
  }
  for (let n = 0; n < 320; n++) {
    const x = r() * w,
      y = r() * h;
    c.beginPath();
    c.moveTo(x, y);
    c.lineTo(x + 2.5, y - 2.5);
    c.stroke();
  }
  c.restore();
  const bunting = Math.min(192, w * 0.42);
  const curve = (x) => Math.sin((x / bunting) * PI) * 18 - 3;
  const rope = [];
  for (let x = 0; x <= bunting; x += 3) rope.push([x, curve(x)]);
  xy(c, rope, null, d ? "#d4b476" : "#846041", 1.45, false);
  for (let i = 1; i <= 6; i++) {
    const x = (bunting * i) / 7,
      y = curve(x),
      t = Math.min(6, bunting / 20);
    c.save();
    c.translate(x, y);
    c.rotate(Math.cos((i * PI) / 7) * 0.35);
    xy(
      c,
      [
        [-t, 0],
        [t, 0],
        [0.5, t * 2.1],
      ],
      ["#b74c38", "#e7a243", "#2f8188"][i % 3],
    );
    c.restore();
  }
  balloon(
    c,
    w * 0.29,
    h * 0.203,
    Math.min(0.68, w / 710),
    d ? "#e6aa67" : "#d57650",
    d ? "#eac58b" : "#915747",
  );
  if (w > 515) balloon(c, w * 0.65, h * 0.118, 0.415, "#3e9c96", d ? "#b9d5ce" : "#30655f");
}
function runArt(canvas, cases, pos) {
  surface(canvas, (c, w, h, d) => {
    const { a, b, forks } = cases,
      padL = w < 380 ? 40 : 49,
      padR = w < 380 ? 21 : 30;
    const threshold = (mark) => mark.peak * (1 - s.tide / 100) - 100;
    const list = [-s.tide, 0, ...a.map((x) => x.roi), ...b.map((x) => x.roi)];
    const step =
      Math.max(...list) - Math.min(...list) > 22 ? 10 : Math.max(...list) - Math.min(...list) > 8 ? 5 : 2;
    let lo = Math.floor(Math.min(...list) / step) * step,
      hi = Math.ceil(Math.max(...list) / step) * step;
    if (lo === 0) lo = -step;
    if (hi === 0) hi = step;
    const top = 48,
      bottom = h - 30;
    const X = (k) => padL + ((w - padL - padR) * k) / 60;
    const Y = (v) => top + ((hi - v) * (bottom - top)) / (hi - lo);
    const ink = d ? "#edf8e9" : "#133a43",
      face = d ? "#1c3c4e" : "#fff9e8";
    const solid = d ? "#ffa758" : "#bf5115",
      dashed = d ? "#7ee8f7" : "#155773";
    valley(c, w, h, d);
    for (let i = lo; i <= hi; i += step) {
      const y = Y(i);
      c.save();
      if (i !== 0) c.setLineDash([2, 4]);
      xy(
        c,
        [
          [padL - 3, y],
          [w - 7, y],
        ],
        null,
        i === 0 ? (d ? "#dcf0e6aa" : "#264849a8") : d ? "#f5eecd6b" : "#22505664",
        i === 0 ? 1.2 : 0.85,
        false,
      );
      c.restore();
      rect(c, 2, y - 9, padL - 7, 17, 4, face);
      note(c, (i > 0 ? "+" : "") + String(i).replace("-", "−") + "%", padL - 9, y, 11, ink, 600, "right");
    }
    c.save();
    xy(
      c,
      [
        [X(pos), 35],
        [X(pos), bottom + 4],
      ],
      null,
      d ? "#f6edc0ac" : "#3a50577a",
      1.1,
      false,
    );
    c.restore();
    function at(path) {
      const i = Math.floor(pos),
        j = Math.min(i + 1, 60);
      return Y(path[i].roi + (path[j].roi - path[i].roi) * (pos - i));
    }
    if (s.tide > 0) {
      const n = Math.floor(pos),
        firstDip = a.find((p) => p.dd <= -s.tide && p.k <= pos);
      const wake = [[X(0), Y(threshold(a[0]))]];
      for (let k = 1; k <= n; k++) {
        const y = Y(threshold(a[k]));
        wake.push([X(k), wake.at(-1)[1]], [X(k), y]);
      }
      wake.push([X(pos), wake.at(-1)[1]]);
      xy(c, [[X(0), bottom + 5], ...wake, [X(pos), bottom + 5]], d ? "#409fca56" : "#368cbc52");
      const brim = d ? "#aff6ff" : "#1a7186";
      xy(c, wake, null, brim, 1.75, false);
      for (let x = padL + 7; x < X(pos) - 6; x += 21) {
        const y = Y(threshold(a[Math.floor((60 * (x - padL)) / (w - padL - padR))])) + 4.5;
        if (y >= bottom + 1) continue;
        shape(c, "M" + x + " " + y + " q2 -2 4 0 t4 0", null, d ? "#c9fff9a1" : "#e6ffffb8", 1.35);
      }
      if (firstDip) {
        const x = X(firstDip.k),
          y = Y(firstDip.roi);
        for (let j = -1; j <= 1; j++) {
          oval(c, x + j * 6, y - 10 + (j ? 3 : 0), 1.5, 3.4, brim, face, 0.7, j * -0.65);
        }
      }
    }
    function trace(path, col, isDash) {
      const pts = path.slice(0, Math.floor(pos) + 1).map((p) => [X(p.k), Y(p.roi)]);
      pts.push([X(pos), at(path)]);
      c.save();
      if (isDash) c.setLineDash([5, 5]);
      xy(c, pts, null, face, isDash ? 4.6 : 6.2, false);
      xy(c, pts, null, col, isDash ? 2.45 : 4, false);
      if (!isDash && art.stitches) {
        c.setLineDash([1, 5]);
        xy(c, pts, null, "#ffe8b5c4", 1.2, false);
      }
      c.restore();
    }
    trace(a, solid, false);
    trace(b, dashed, true);
    let lastX = -99;
    if (art.flags)
      for (const k of forks) {
        if (k > pos) break;
        const x = X(k),
          y = Y(a[k].roi),
          near = x - lastX < 15;
        if (!near) {
          xy(
            c,
            [
              [x, y],
              [x, y - 21],
            ],
            null,
            d ? "#ffeda8" : "#69422f",
            1.4,
            false,
          );
          xy(
            c,
            [
              [x, y - 21],
              [x + 11, y - 17],
              [x, y - 13],
            ],
            d ? "#ffe08a" : "#f3b444",
            "#885328",
            0.8,
          );
          lastX = x;
        }
        oval(c, x, y, 3.3, 3.3, "#ffd971", "#9a571d", 1.25);
      }
    const xa = X(pos),
      ya = at(a),
      yb = at(b),
      zoom = Math.min(w / 670, 0.71);
    const scale = Math.max(0.47, zoom);
    const close = Math.abs(ya - yb) < 34;
    const dx = close ? (xa < 80 ? 27 : -27) : 0;
    if (close)
      xy(
        c,
        [
          [xa, yb],
          [xa + dx, yb - 4],
        ],
        null,
        dashed,
        1.3,
        false,
      );
    spirit(c, xa + dx, yb - 3, scale * 0.97);
    oval(c, xa, yb, 3.5, 3.5, dashed, face, 1.4);
    runner(c, xa, ya - 3, scale, 1, Math.sin(pos * 2.35));
    oval(c, xa, ya, 3.25, 3.25, solid, face, 1.3);
    const ticks = w < 425 ? [0, 30, 60] : [0, 15, 30, 45, 60];
    for (const k of ticks) {
      const s = dateOf(a[k].i, false),
        x = clamp(X(k), 30, w - 32);
      rect(c, x - 28, h - 21, 56, 17, 5, face);
      note(c, s, x, h - 12, 11, ink, 600);
    }
  });
}
function planet(canvas, k) {
  surface(canvas, (c, w, h, d) => {
    const seed = dice(k + 1),
      center = w / 2,
      rad = w * 0.455;
    c.save();
    c.beginPath();
    c.arc(center, h / 2, rad, 0, TAU);
    c.clip();
    const day = [
      ["#75b4bd", "#ffc990", "#40807f"],
      ["#897bb2", "#f3aa9d", "#61598d"],
      ["#e79762", "#ffdd90", "#785538"],
      ["#528da0", "#cde7dc", "#2d6572"],
      ["#84bc90", "#e8eaa6", "#408565"],
      ["#7a9fe0", "#fbc5b9", "#556190"],
      ["#d99482", "#f5cb78", "#924a5c"],
      ["#735789", "#e5acf0", "#473970"],
    ][k];
    c.fillStyle = shade(c, 0, h, [day[0], day[1]]);
    c.fillRect(0, 0, w, h);
    oval(c, center + (seed() - 0.5) * 12, h * 0.32, w * 0.13, w * 0.13, "#ffefb8");
    for (let n = 0; n < 3; n++)
      summit(
        c,
        (0.16 + n * 0.32) * w,
        (seed() * 0.26 + 0.33) * h,
        w * 0.8,
        h * 0.72,
        day[2],
        day[0],
        "#f7ecd7",
      );
    for (let j = 0; j < 6; j++) grove(c, w * seed(), h * 0.95, w * (0.17 + seed() * 0.28), day[2]);
    oval(c, center, h, w * 0.6, h * 0.22, day[2]);
    c.restore();
    oval(c, center, h / 2, rad, rad, null, d ? "#fff3bd" : "#506a65", 1);
  });
}
