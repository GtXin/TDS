// Exercise stated rules when the sample has no such case. No price or game writes.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const base = path.join(__dirname, '..', '..', 'bellbound');
const read = name => fs.readFileSync(path.join(base, name), 'utf8');
const html = read('index.html');
const code = read('core.js');
assert(html.includes(code));
const sessions = JSON.parse(html.match(/const sessions=(\[.*\]);/)[1]);
// Use the source file in the same way as the game's check_routes.cjs.
const make = Function('sessions', `
  const document={querySelector:()=>({getContext:()=>({})})};
  const matchMedia=()=>({matches:false});
  ${code}
  return makeCourse;
`)(sessions);
const game = make(0, 0);
assert.equal(game.days[4].lx - game.days[3].rx, 116);
assert.equal(game.days[9].lx - game.days[8].rx, 116);
const stars = game.pins.map(p => game.days[p.i].date);
assert.deepEqual(stars, ['2015-02-26', '2015-03-20', '2015-04-28']);
console.log('Sample peaks', stars);
console.log('Sample gaps and rise', [4,9].map(i => [game.days[i].lx-game.days[i-1].rx, game.days[i-1].y-game.days[i].y]));
const raw = sessions.slice(0, 50);
const variant = raw.map((r, i) => [
  new Date(Date.UTC(2015, 1, 17 + i + (i >= 4 ? 6 : 0))).toISOString().slice(0,10),
  20, 22, 18, [20,21,19][i%3], [7, 8, 16, 17, 18, 33, 34, 49].includes(i) ? 25 : 20
]);
const control = make(0, 0, {rows:variant, symbol:'CONTROL', local:true});
assert.deepEqual(control.days.slice(0,3).map(r=>r.up), [null,true,false]);
assert.equal(control.days[4].lx - control.days[3].rx, 3*58);
assert.equal(control.days[3].lx - control.days[2].rx, 0);
assert.deepEqual(control.pins.map(p=>p.i), [7,17,34]);
console.log('Synthetic controls passed. Unchanged, up, down. Six missing dates capped at three. Group maxima tied across boundaries resolve to days 8, 18, 35.');
