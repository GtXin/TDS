// Run with Node. Only the data, geometry and actual simulation are loaded.
// No coordinate or immunity overrides. The planner searches jump timings while holding right.
"use strict";
const fs = require("node:fs"),
  path = require("node:path");
const read = (file) => fs.readFileSync(path.join(__dirname, file), "utf8");
const rows = JSON.parse(read("index.html").match(/const sessions=(\[.*\]);/)[1]);
const test = String.raw`
const document={querySelector:()=>({getContext:()=>({})})},matchMedia=()=>({matches:false});
const saveRecord=()=>{},resetSky=()=>{},sfx=()=>{},poof=()=>{},ac=null;
${read("core.js")}
${read("play.js")}
function route(index,start,breadth){
  begin(index,start); input.right=true;
  startRunning();
  let data=level,states=[],period=12, furthest=0;
  const stock=data.days;
  let snapshot=(presses,last,merit,mark)=>({
    p:{...hero},presses,last,merit,mark,stars:data.stars,buttons:data.buttons,cp:data.cp,age,
    dead:data.foes.reduce((a,f,i)=>a+(f.dead?(1<<i):0),0),
    taken:data.pins.map(p=>p.taken),got:data.coins.map(b=>b.got),pads:data.skyPads.map(p=>p.y),
    jumps:jumpBuffer,old:jumpReleased
  });
  function load(st){
   hero={...st.p};age=st.age;data.elapsed=age;data.stars=st.stars;data.buttons=st.buttons;data.cp=st.cp;
   data.foes.forEach((f,i)=>f.dead=!!(st.dead&(1<<i)));data.pins.forEach((b,i)=>b.taken=st.taken[i]);
   data.coins.forEach((b,i)=>b.got=st.got[i]);data.skyPads.forEach((b,i)=>b.y=st.pads[i]);
   jumpBuffer=st.jumps;jumpReleased=st.old;data.ring=0;
  }
  states.push(snapshot([],-99,0,0));
  for(let frame=0;frame<355;frame++){
   let candidates=new Map();
   for(const st of states){
    const elapsed=frame-st.last;
    const canJump=(st.p.grounded||st.p.grace>0||st.p.jumps<2)&&elapsed>=4;
    for(let action=0;action<=(canJump?1:0);action++){
     load(st);
     if(action)aimJump();else if(elapsed===3)jumpReleased=true;
     for(let t=0;t<period;t++){runWorld(STEP);if(hero.defeat||data.ring)break}
     if(hero.defeat||hero.y>698||hero.vx===0&&frame>4&&!action)continue;
     const press=action?[...st.presses,frame]:st.presses;
     if(data.ring){
      return {index,start,controls:press,period,frames:frame+1,stars:data.stars,buttons:data.buttons,total:data.coins.length}
     }
     const k=round(hero.y/36)+','+round(hero.vy/230)+','+hero.jumps+','+min(action?0:elapsed,4)+','+round(hero.x/30);
     const merit=data.stars*50+data.buttons*1.6+data.foes.filter(b=>b.dead).length*2-press.length*.65;
     const mark=merit+hero.x*.053+(hero.grounded?1.6:0)-(hero.jumps===2?.95:0)-max(0,hero.y-stock[sessionUnder(hero.x)].y)/50;
     if(!candidates.has(k)||candidates.get(k).mark<mark)candidates.set(k,snapshot(press,action?frame:st.last,merit,mark));
     furthest=max(furthest,hero.x)
    }
   }
   states=[...candidates.values()].sort((a,b)=>b.mark-a.mark).slice(0,breadth);
   if(!states.length)break;
  }
  return {index,start,failedAt:sessionUnder(furthest),furthest}
}
function validate(r){
 begin(r.index,r.start);input.right=true;startRunning();
 let seen=[0],lastLaunch=-99,cleared=0,launched=0;
 for(let frame=0;frame<r.frames+23;frame++){
  if(r.controls.includes(frame)){if(lastLaunch>=frame-3)throw Error('insufficient release time');aimJump();lastLaunch=frame}
  if(frame===lastLaunch+3)jumpReleased=true;
  for(let i=0;i<r.period;i++){
   let old=hero.vy;runWorld(STEP);
   if(old>=0&&hero.vy<=-1000)launched++;
   if(!seen.includes(level.cp))seen.push(level.cp);
   if(hero.defeat||level.tries)throw Error('replay failed at '+frame+' in '+r.start);
   if(level.ring){cleared++;break}
  }
  if(cleared)break;
 }
 if(!cleared||seen.length!==3||r.stars!==level.stars||r.buttons!==level.buttons)throw Error('replay mismatch '+r.start+' '+JSON.stringify([seen,level.stars,level.buttons]));
 return {flags:seen,springs:launched,stomps:level.foes.filter(b=>b.dead).length}
}
return {route,validate,makeCourse};
`;
const env = Function("sessions", test)(rows),
  assert = require("node:assert/strict");
function precision() {
  let ranges = 0,
    bars = 0,
    largest = 0,
    smallest = 100;
  for (let start = 0; start <= 456; start++) {
    const a = env.makeCourse(start, start % 3);
    ranges++;
    assert.equal(a.days.length, 50);
    for (const [i, d] of a.days.entries()) {
      const [date, o, h, l, c, v] = rows[start + i];
      bars++;
      assert.deepEqual([d.date, d.o, d.h, d.l, d.c, d.v], [date, o, h, l, c, v]);
      assert.ok(Math.abs(((660 - d.y) / 222) * (a.top - a.bot) + a.bot - c) < 1e-8);
      if (i > 0) {
        let prev = a.days[i - 1];
        const miss = (Date.parse(date) - Date.parse(prev.date)) / 86400000 - 1;
        assert.equal(d.lx - prev.rx, 58 * miss);
        largest = Math.max(largest, d.lx - prev.rx);
        if (miss) smallest = Math.min(smallest, d.lx - prev.rx);
      }
    }
    for (let k = 0; k < 3; k++)
      assert.equal(a.days[a.pins[k].i].v, Math.max(...a.days.slice(k * 17, k * 17 + 17).map((d) => d.v)));
  }
  console.log({ ranges, bars, largest, smallest });
}
precision();
let result = [];
for (let i = 0; i < 3; i++) {
  let r = env.route(i, i * 50, 36);
  if (!r.controls) throw Error("no route " + JSON.stringify(r));
  Object.assign(r, env.validate(r));
  result.push(r);
  console.log(r);
}
if (process.argv.includes("--save"))
  fs.writeFileSync(path.join(__dirname, "routes.json"), JSON.stringify(result, null, 2) + "\n");
if (process.argv.includes("--all")) {
  let pass = 0,
    retry = 0,
    failed = [];
  const n = Number(process.argv[process.argv.indexOf("--all") + 1]) || 0;
  for (let j = n; j < 1371; j += Number(process.env.STRIDE || 1)) {
    let r = env.route(j % 3, Math.floor(j / 3), 5);
    if (!r.controls) {
      retry++;
      r = env.route(j % 3, Math.floor(j / 3), 21);
    }
    if (r.controls) {
      env.validate(r);
      pass++;
    } else {
      failed.push(r);
      console.log("FAIL", r);
    }
    if ((pass + failed.length) % 50 === 0) console.log({ pass, retry, failure: failed.length });
  }
  console.log("SUMMARY", pass, retry, JSON.stringify(failed));
  if (failed.length) process.exitCode = 1;
}
