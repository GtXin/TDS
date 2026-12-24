// Portrait layouts use the extra height for larger labels and tap targets.
function pocket() {
  return W < 880 && H > W;
}
function pocketTitle(title, sub) {
  labelSpacing(sub, 0, -464, 19, "#995132", 2);
  txt(title, 0, -416, 39, navy, "center", "body", 850, 484);
}
function smallPause() {
  backdrop(556, 1052);
  pocketTitle("Sky Post", "ROUTE BOOK");
  for (let i = 0; i < 3; i++) {
    const s = sessions[i * 50],
      e = sessions[i * 50 + 49];
    const title =
      "0" + (i + 1) + "    " + conf[i].name + "     ·     " + dateLabel(s[0]) + " – " + dateLabel(e[0]);
    panelButton(
      "level" + i,
      -237,
      -360 + i * 87,
      474,
      74,
      title,
      () => begin(i),
      i === biome && !level.source.local,
    );
  }
  txt("Each landing is one session’s close.", 0, -61, 23, navy);
  txt("Mint closed up, coral down, slate flat.", 0, -22, 22, navy);
  txt("Jump on bugs and bounce on spools.", 0, 17, 22, navy);
  txt("Stars mark each section’s volume peak.", 0, 56, 22, navy);
  panelButton("quiet", -237, 106, 229, 72, quiet ? "Less motion" : "Full motion", () => {
    quiet = !quiet;
    saveOptions();
  });
  panelButton("music", 8, 106, 229, 72, "Music  " + (music ? "on" : "off"), () => mixMusic(!music));
  panelButton("lens", -237, 192, 229, 72, lens ? "Hide price lens" : "Show price lens", () => {
    lens = !lens;
    resume();
  });
  panelButton("market", 8, 192, 229, 72, "Market map", openChart);
  panelButton("flag", -237, 278, 229, 72, "Last flag", () => {
    resume();
    resetAtFlag();
  });
  panelButton("restart", 8, 278, 229, 72, "Restart", () => begin(biome, courseStart, false, level.source));
  panelButton("resume", -237, 378, 474, 82, "Resume", resume, true);
  pop();
}
function smallChart() {
  backdrop(556, 1052);
  pocketTitle(dateLabel(level.days[chartAt].date, true), level.source.symbol + "   /   MARKET MAP");
  const d = level.days[chartAt];
  txt(
    "O " + cash(d.o) + "     H " + cash(d.h) + "     L " + cash(d.l),
    0,
    -353,
    23,
    navy,
    "center",
    "mono",
    700,
    475,
  );
  txt("Close " + cash(d.c) + "    Vol " + prettyVolume(d.v), 0, -311, 23, navy, "center", "mono", 700, 475);
  const z = ctx.getTransform(),
    x0 = -182,
    dx = 409 / 49;
  chartRegion = {
    left: (z.e + x0 * z.a) / S,
    step: (z.a * dx) / S,
    y1: (z.f - 243 * z.d) / S,
    y2: (z.f + 107 * z.d) / S,
  };
  box(-253, -267, 506, 397, 19, navy);
  const y = (v) => -230 + ((level.top - v) / (level.top - level.bot)) * 252;
  for (let j = 0; j <= 4; j++) {
    const n = mix(level.top, level.bot, j / 4),
      yy = y(n);
    line(x0 - 3, yy, 237, yy, "#d9eddf86", 1.3, [3, 5]);
    txt(n.toFixed(1), -193, yy, 17, "#d1e7de", "right", "mono", 600, 54);
  }
  const p = new Path2D(),
    at = sessionUnder(hero.x);
  for (let [i, v] of level.days.entries()) {
    const x = x0 + dx * i,
      col = v.up === null ? "#bcd7de" : v.up ? "#7dd4b7" : "#ff967b";
    if (i === chartAt) {
      box(x - 5, -245, 10, 342, 5, "#fff3c440");
      line(x, -243, x, 95, cream, 1.5, [4, 3]);
    }
    if (i === at) fill(poly([x - 7, -257, x + 7, -257, x, -247]), "#ffe79a");
    line(x, y(v.h), x, y(v.l), col, 1.4);
    rect(x - 2.6, min(y(v.o), y(v.c)), 5.2, max(1.2, abs(y(v.o) - y(v.c))), col);
    const h = v.ratio * 52;
    rect(x - 2.6, 94 - h, 5.2, h, "#7db5b7");
    if (level.pins.some((a) => a.i === i)) fill(starPath(x, 91 - h, 8), "#ffcf63");
    if ([0, 16, 33, 49].includes(i)) txt(dateLabel(v.date), x, 109, 16, cream, i === 49 ? "right" : "center");
    p.lineTo(x, y(v.c));
  }
  pen(p, "#ffe99e", 1.9);
  txt("Drag to inspect one trading day.", 0, 171, 23, navy);
  txt("Gold line = close    ·    Bars = volume", 0, 209, 20, navy);
  txt(
    level.source.local ? "Your file   ·   Source units" : "Plotly sample   ·   USD and shares",
    0,
    240,
    18,
    "#64523d",
  );
  panelButton("prevBar", -232, 284, 100, 72, "←", () => (chartAt = max(0, chartAt - 1)));
  panelButton("nextBar", -118, 284, 100, 72, "→", () => (chartAt = min(49, chartAt + 1)));
  panelButton("course", -4, 284, 236, 72, "New dates", atlasView);
  panelButton("toggleLens", -232, 373, 220, 78, lens ? "Hide lens" : "Show lens", () => {
    lens = !lens;
    resume();
  });
  panelButton("backChart", 4, 373, 228, 78, "Resume", resume, true);
  pop();
}
function smallAtlas() {
  backdrop(556, 1052);
  pocketTitle("Cut a new trail", draft.symbol + "    /    50 SESSIONS");
  const raw = draft.rows.slice(chartSource, chartSource + 50),
    v = raw.map((d) => d[4]),
    lo = min(...v),
    hi = max(...v);
  txt(dateLabel(raw[0][0], true) + " — " + dateLabel(raw[49][0], true), 0, -356, 24, pine);
  box(-234, -312, 468, 176, 16, navy);
  for (let i = 0; i < 50; i++) {
    const h = hi === lo ? 83 : 24 + (110 * (v[i] - lo)) / (hi - lo),
      x = -221 + i * 8.9;
    box(
      x,
      -154 - h,
      6.9,
      h,
      2.8,
      raw[i][4] === raw[i][1] ? "#c3d7e4" : raw[i][4] > raw[i][1] ? "#79d3b1" : "#f9846c",
    );
  }
  txt("First session   " + (chartSource + 1) + " / " + draft.rows.length, 0, -93, 21, navy);
  for (let [i, k] of [-50, -1, 1, 50].entries())
    panelButton(
      "nudge" + i,
      -234 + 119 * i,
      -51,
      111,
      68,
      (k > 0 ? "+" : "−") + abs(k),
      () => (chartSource = clamp(chartSource + k, 0, draft.rows.length - 50)),
    );
  panelButton("loadCsv", -234, 46, 228, 74, "Open my CSV", chooseFile);
  panelButton("sample", 6, 46, 228, 74, "Apple sample", () => {
    draft = sampleSet;
    chartSource = biome * 50;
    fileStatus = "";
    loadSerial++;
  });
  txt("50+ daily rows   ·   YYYY-MM-DD", 0, 166, 21, navy);
  txt("Date, Open, High, Low, Close, Volume", 0, 200, 21, navy);
  txt(
    fileStatus || "Your data stays on this device.",
    0,
    252,
    20,
    fileStatus ? "#954127" : pine,
    "center",
    "body",
    700,
    470,
  );
  panelButton(
    "playNew",
    -234,
    298,
    468,
    78,
    "Play   ·   " + theme.name,
    () => begin(biome, chartSource, false, draft),
    true,
  );
  panelButton("returnMap", -234, 391, 468, 68, "Back", openChart);
  pop();
}
