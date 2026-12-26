// The engine only reads information up through close i-1 for the action at open i.
function historicalLab(data) {
  const avg = (i, n, field) => data.slice(i - n + 1, i + 1).reduce((s, r) => s + r[field], 0) / n;
  const features = data.map((row, i) => {
    if (i < 20) return null;
    const c = row[4],
      ma = avg(i, 10, 4),
      slow = avg(i, 20, 4),
      vol = avg(i - 1, 10, 5);
    const high = Math.max(...data.slice(i - 10, i).map((r) => r[2]));
    const low = Math.min(...data.slice(i - 5, i).map((r) => r[3]));
    return {
      entry: [c > ma, c <= 0.98 * ma, c > high, true],
      exit: [c <= ma, c >= ma, c < low, false],
      pass: [row[5] > vol, c > slow, row[6] === 1],
      c,
      ma,
      slow,
      vol,
      high,
      low,
    };
  });
  const start = (part) => 25 + 60 * part;
  const cache = new Map();
  function path(part, rule, gate, cost) {
    const id = [part, rule, gate, cost].join(".");
    if (cache.has(id)) return cache.get(id);
    const first = start(part),
      out = [],
      f = cost / 10000;
    let cash = 100,
      qty = 0,
      high = 100,
      deepest = 0,
      fees = 0,
      buys = 0;
    for (let k = 0; k <= 60; k++) {
      const i = first + k,
        info = features[i - 1],
        open = data[i][1];
      let act = "flat";
      if (qty > 0) {
        if (info.exit[rule] || k === 60) {
          cash = qty * open * (1 - f);
          fees += qty * open * f;
          qty = 0;
          act = "exit";
        } else act = "held";
      } else if (info.entry[rule] && k < 60) {
        if (gate < 0 || info.pass[gate]) {
          qty = cash / (open * (1 + f));
          fees += open * qty * f;
          cash = 0;
          buys++;
          act = "enter";
        } else act = "blocked";
      }
      const balance = cash + qty * open;
      high = Math.max(high, balance);
      const dd = 100 * (balance / high - 1);
      deepest = Math.min(deepest, dd);
      out.push({ i, k, act, held: qty > 0, roi: balance - 100, peak: high, dd, deepest, buys, fees });
    }
    cache.set(id, out);
    return out;
  }
  function compare(part, rule, gate, cost, rival = -1) {
    const a = path(part, rule, gate, cost),
      h = path(part, 3, -1, cost);
    const b = rival < 0 ? path(part, rule, -1, cost) : path(part, rival, gate, cost);
    const forks = a
      .filter((p, k) => p.held !== b[k].held && (!k || a[k - 1].held === b[k - 1].held))
      .map((x) => x.k);
    return { a, b, h, forks, delta: a[60].roi - b[60].roi };
  }
  function untilRejoin({ a, b }, k) {
    let end = k;
    while (end < 60 && a[end].held !== b[end].held) end++;
    // Include the fees paid at the opening of the split. When both routes
    // were invested beforehand, use the current open before executing trades.
    function change(track) {
      const prior = k ? track[k - 1] : null;
      const market = prior?.held ? data[track[k].i][1] / data[prior.i][1] : 1;
      const start = (100 + (prior?.roi || 0)) * market;
      return 100 * ((100 + track[end].roi) / start - 1);
    }
    return { end, left: change(a), right: change(b) };
  }
  // Short, isolated decision puzzles. Draw candidates from the past-visible entry and
  // feature conditions, never from their payoff. This is a fixed horizon, separate
  // from the strategy replays, and the cash alternative stays flat throughout.
  function choices(rule, gate) {
    const list = [];
    for (let i = 25; i + 5 < data.length; i++) {
      const f = features[i - 1];
      if (f.entry[rule] && !f.pass[gate]) list.push(i);
    }
    return list;
  }
  function puzzle(i, cost) {
    const f = cost / 10000,
      units = 100 / (data[i][1] * (1 + f));
    const points = data.slice(i, i + 6).map((r, k) => units * r[1] * (k === 5 ? 1 - f : 1) - 100);
    return { roi: points[5], points, price: data[i][1], end: data[i + 5][1] };
  }
  function courses(rule, gate) {
    // Use the earliest available disagreement. Stay flat for at least one
    // open-to-open interval after exiting. New courses start afresh at $100.
    const picks = [];
    for (const i of choices(rule, gate)) {
      if (!picks.length || i > picks[picks.length - 1] + 5) picks.push(i);
    }
    const groups = [];
    for (let j = 0; j < picks.length; j += 5) groups.push(picks.slice(j, j + 5));
    return groups;
  }
  function tally(list, moves, cost) {
    let player = 100,
      base = 100;
    moves.forEach((side, j) => {
      const factor = 1 + puzzle(list[j], cost).roi / 100;
      if (side === "stock") player *= factor;
      base *= factor;
    });
    return { player: player - 100, base: base - 100 };
  }
  return { data, features, path, compare, choices, puzzle, start, courses, tally, untilRejoin };
}
