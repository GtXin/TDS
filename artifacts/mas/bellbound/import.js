// Local, opt-in daily OHLCV reader. Never add imported values to page markup or storage.
const csvInput = document.getElementById("choose");
let draft = sampleSet,
  fileStatus = "",
  loadSerial = 0;
function parseLine(line, n) {
  const cells = [];
  let col = "",
    quoted = false;
  for (let i = 0; i < line.length; i++) {
    let c = line[i];
    if (c === '"') {
      if (quoted && line[i + 1] === '"') {
        col += '"';
        i++;
      } else quoted = !quoted;
    } else if (c === "," && !quoted) {
      cells.push(col.trim());
      col = "";
    } else col += c;
  }
  if (quoted) throw Error("Unclosed quote on line " + n + ".");
  cells.push(col.trim());
  return cells;
}
function parsePrices(text, name) {
  let lines = text
    .replace(/^\uFEFF/, "")
    .trim()
    .split(/\r\n|\r|\n/);
  let header = parseLine(lines[0], 1);
  let series = header.map((c) => c.match(/^([a-z0-9.^_-]+)\.close$/i)).find(Boolean)?.[1];
  const fields = ["date", "open", "high", "low", "close", "volume"];
  let indices = fields.map((k) => header.findIndex((h) => h.toLowerCase() === k));
  if (series && indices.slice(1).every((i) => i === -1))
    indices = fields.map((k) =>
      header.findIndex((h) => h.toLowerCase() === (k === "date" ? k : series.toLowerCase() + "." + k)),
    );
  if (indices.includes(-1)) throw Error("Include Date, Open, High, Low, Close and Volume.");
  const data = [],
    seen = new Set();
  let ticker = header.findIndex((h) => ["symbol", "ticker"].includes(h.toLowerCase())),
    code = "";
  for (let j = 1; j < lines.length; j++) {
    if (!lines[j].trim()) continue;
    let cells = parseLine(lines[j], j + 1),
      row = indices.map((i) => cells[i]);
    const label = "Line " + (j + 1) + " needs ";
    if (ticker >= 0) {
      const now = cells[ticker]?.trim().toUpperCase();
      if (code && code !== now) throw Error("Choose daily prices for one symbol only.");
      code = now || "";
    }
    let [date, ...prices] = row;
    if (
      !/^\d{4}-\d\d-\d\d$/.test(date) ||
      !Number.isFinite(Date.parse(date)) ||
      new Date(date).toISOString().slice(0, 10) !== date
    )
      throw Error(label + "a valid YYYY-MM-DD date.");
    if (seen.has(date)) throw Error("Only one row per day. Duplicate on " + date + ".");
    seen.add(date);
    if (
      prices.some(
        (v) => !v || !/^[-+]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(v),
      )
    )
      throw Error(label + "numeric prices and volume.");
    const [o, h, l, c, v] = prices.map((x) => Number(x.replaceAll(",", "")));
    if (![o, h, l, c, v].every(Number.isFinite) || l <= 0 || h < max(o, c) || l > min(o, c) || v < 0)
      throw Error(label + "consistent OHLC and nonnegative volume.");
    data.push([date, o, h, l, c, v]);
  }
  if (data.length < 50) throw Error("Choose a file with at least 50 daily sessions.");
  data.sort((a, b) => a[0].localeCompare(b[0]));
  let sym =
    (code || series || name.replace(/\.csv$/i, ""))
      .toUpperCase()
      .replace(/[^A-Z0-9^._-]/g, "")
      .slice(0, 9) || "CSV";
  return { rows: data, symbol: sym, local: true };
}
function chooseFile() {
  csvInput.value = "";
  csvInput.click();
}
csvInput.addEventListener("change", async () => {
  const f = csvInput.files?.[0];
  if (!f) return;
  let token = ++loadSerial;
  try {
    if (f.size > 8 * 1024 * 1024) throw Error("Choose a CSV under 8 MiB.");
    const text = await f.text();
    if (mode !== "atlas" || token !== loadSerial) return;
    draft = parsePrices(text, f.name);
    chartSource = draft.rows.length - 50;
    fileStatus = "Loaded " + draft.rows.length + " sessions. Prices keep their source units.";
  } catch (error) {
    if (token === loadSerial) fileStatus = error.message;
  }
  say(fileStatus);
  canvas.focus({ preventScroll: true });
});
