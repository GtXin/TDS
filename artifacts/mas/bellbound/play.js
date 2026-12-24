// Fixed 120 Hz simulation. Feet are the contact point, including on a one-way ribbon.
const STEP = 1 / 120,
  grav = 2040,
  maxVx = 415;
let accumulator = 0;
function releaseAll() {
  keys.clear();
  fingers.clear();
  jumpBuffer = 0;
  jumpReleased = false;
  input.left = input.right = input.jump = false;
}
function changeMode(next) {
  mode = next;
  focusKey = null;
  targets = [];
  releaseAll();
  pointer.x = pointer.y = -1;
  if (mode === "chart") chartAt = sessionUnder(hero.x);
  if (ac && bus) bus.gain.setTargetAtTime(mode === "run" && music ? 0.58 : 0, ac.currentTime, 0.07);
}
function makeHero(index) {
  const d = level.days[index];
  return {
    x: d.x,
    y: d.y,
    vx: 0,
    vy: 0,
    dir: 1,
    grounded: true,
    ground: d,
    grace: 0.108,
    jumps: 0,
    phase: 0,
    squash: 0,
    safe: index > 0 ? 1.3 : 0,
    dust: 0,
    padDelay: 0,
    defeat: 0,
  };
}
function begin(index = 0, at = index * 50, title = false, source = sampleSet) {
  age = 0;
  lift = 0;
  time = max(time, 0);
  chapter = index;
  courseStart = at;
  biome = index;
  theme = conf[index];
  level = makeCourse(at, index, source);
  hero = makeHero(0);
  cam = 0;
  fx = [];
  screenFlash = 0;
  shake = 0;
  message = null;
  accumulator = 0;
  screen = title ? "title" : "playing";
  artCache = {};
  resetSky();
  changeMode("run");
  beat = 0;
  if (ac) nextBeat = ac.currentTime + 0.1;
  say(theme.name + ". Run right to the closing bell.");
}
function startRunning() {
  if (screen === "title") {
    screen = "playing";
    age = 0;
    unlock();
    say("Go! Double jump to reach the stars.");
  }
}
function aimJump() {
  if (mode !== "run" || hero.defeat || level.ring > 0) return;
  startRunning();
  jumpBuffer = 0.138;
  jumpReleased = false;
}
function leap(force, kind) {
  hero.grounded = false;
  hero.ground = null;
  hero.grace = 0;
  hero.vy = force;
  hero.squash = -0.9;
  jumpBuffer = 0;
  sfx(kind);
  poof(
    hero.x,
    hero.y - 4,
    kind === "flutter" ? ["#fff2b2", "#ffcb45"] : "#fff3d9ad",
    kind === "flutter" ? 10 : 6,
    0.6,
    kind === "flutter" ? "spark" : "dust",
  );
}
function toast(str, sec = 2) {
  message = { str, left: sec, total: sec };
  say(str);
}
function resetAtFlag() {
  lift = 0;
  hero = makeHero(level.cp);
  hero.safe = 1.75;
  cam = cameraGoal();
  fx = [];
  message = null;
  shake = 0;
  screenFlash = 0;
  age = max(age, 2);
  releaseAll();
  level.ring = 0;
  screen = "playing";
  say("Back at " + dateLabel(level.days[level.cp].date) + ".");
}
function fall() {
  if (hero.defeat || level.ring) return;
  hero.defeat = 0.75;
  hero.grounded = false;
  hero.vx = -hero.dir * 95;
  hero.vy = -383;
  level.tries++;
  sfx("oops");
  shake = quiet ? 0 : 7;
  screenFlash = 0.3;
  poof(hero.x, hero.y - 45, ["#fff5c6", "#e95b3a", "#f89952"], 15, 1.15);
  jumpBuffer = 0;
}
function complete() {
  level.ring = 0.001;
  hero.vx = 0;
  hero.vy = 0;
  sfx("bell");
  hero.ground = level.last;
  hero.grounded = true;
  hero.y = level.last.y;
  poof(level.end, level.last.y - 118, ["#ffca38", "#fff3bc", "#ec725a", "#38af98"], 54, 1.82);
  const key = biome + "@" + courseStart,
    best = options[key] || {};
  if (!level.source.local)
    options[key] = {
      stars: max(best.stars || 0, level.stars),
      buttons: max(best.buttons || 0, level.buttons),
      clear: true,
    };
  saveOptions();
  say("Mail delivered. " + level.buttons + " buttons and " + level.stars + " stars.");
}
function tickFx(dt) {
  for (let b of fx) {
    b.life -= dt;
    b.x += b.dx * dt;
    b.y += b.dy * dt;
    b.dy += 537 * dt;
  }
  if (fx.length) fx = fx.filter((b) => b.life > 0);
  shake = max(shake - 44 * dt, 0);
  screenFlash = max(0, screenFlash - dt);
  if (message) {
    message.left -= dt;
    if (message.left <= 0) message = null;
  }
}
function runWorld(dt) {
  age += dt;
  tickFx(dt);
  for (let b of level.skyPads) {
    const old = b.y;
    b.y = b.base + b.shift * sin(age * 1.9 + b.i);
    if (hero.ground === b) hero.y += b.y - old;
  }
  for (let s of level.springs) s.squash = approach(s.squash, 0, dt * 4.6);
  for (let f of level.foes) {
    if (f.dead) f.die = max(0, f.die - dt * 3.8);
    else f.x = f.home + sin(age * (1.6 + biome * 0.42) + f.phase) * f.amplitude;
  }
  if (level.ring) {
    level.ring += dt;
    if (level.ring > 1.28) changeMode("finish");
    return;
  }
  if (screen === "title") return;
  level.elapsed += dt;
  const p = hero;
  if (p.defeat) {
    p.defeat = max(0, p.defeat - dt);
    p.vy += grav * dt;
    p.y += p.vy * dt;
    p.x += p.vx * dt;
    if (p.defeat <= 0) resetAtFlag();
    return;
  }
  p.safe = max(0, p.safe - dt);
  p.padDelay = max(0, p.padDelay - dt);
  let intent = (input.right ? 1 : 0) - (input.left ? 1 : 0);
  if (intent) p.dir = intent;
  let accel = p.grounded ? 3150 : 2150;
  p.vx = approach(p.vx, maxVx * intent, (intent ? accel : p.grounded ? 3550 : 1910) * dt);
  p.squash = approach(p.squash, 0, dt * 6.7);
  if (p.grounded) {
    p.grace = 0.105;
    p.jumps = 0;
  } else p.grace = max(p.grace - dt, 0);
  if (jumpBuffer > 0) {
    if (p.grace > 0) {
      p.jumps = 1;
      leap(-824, "hop");
    } else if (p.jumps < 2) {
      p.jumps = 2;
      leap(-738, "flutter");
    }
  }
  jumpBuffer = max(0, jumpBuffer - dt);
  if (jumpReleased) {
    if (p.vy < -372 && p.padDelay <= 0) p.vy = -372;
    jumpReleased = false;
  }
  const oldY = p.y,
    oldX = p.x,
    wasGround = p.grounded;
  let nextX = clamp(p.x + p.vx * dt, 50, level.end + 4);
  // Felt steps below the ankle can be crossed on foot. Larger rises need a jump.
  let near = sessionUnder(nextX),
    ds = level.days;
  let lo = max(near - 2, 0),
    hi = min(49, near + 2);
  for (let j = lo; j <= hi; j++) {
    const d = ds[j];
    if (p.y > d.y + 24 && p.y < d.y + 550) {
      if (oldX <= d.lx - 11 && nextX > d.lx - 11) {
        nextX = d.lx - 11;
        p.vx = 0;
      }
      if (oldX >= d.rx + 11 && nextX < d.rx + 11) {
        nextX = d.rx + 11;
        p.vx = 0;
      }
    }
  }
  p.x = nextX;
  p.vy = min(p.vy + grav * dt, 1230);
  let nextY = p.y + p.vy * dt;
  p.grounded = false;
  p.ground = null;
  if (p.vy >= 0) {
    let landing = null;
    // Favor the current surface until crossing the physical edge.
    for (let j = lo; j <= hi; j++) {
      const d = ds[j];
      if (p.x < d.lx || p.x > d.rx) continue;
      if ((oldY <= d.y + 1 && nextY >= d.y) || (wasGround && abs(oldY - d.y) <= 24.001)) landing = d;
    }
    if (!landing)
      for (let j = lo; j <= hi; j++) {
        const d = ds[j];
        if (p.x >= d.lx - 9 && p.x <= d.rx + 9 && oldY <= d.y + 0.1 && nextY >= d.y) {
          landing = d;
          break;
        }
      }
    for (let d of level.skyPads) {
      if (p.x < d.lx - 8 || p.x > d.rx + 8) continue;
      if (oldY <= d.y + 0.7 && nextY >= d.y && (!landing || landing.y > d.y)) landing = d;
    }
    if (landing) {
      if (!wasGround && p.vy > 265) {
        p.squash = min(1, p.vy / 735);
        sfx("touch");
        poof(p.x, landing.y, "#fff1d995", 6, 0.48, "dust");
      }
      nextY = landing.y;
      p.grounded = true;
      p.ground = landing;
      p.vy = 0;
      p.jumps = 0;
      p.grace = 0.105;
    }
  }
  p.y = nextY;
  if (p.grounded) {
    p.phase += (abs(p.vx) * dt) / 14.7;
    p.dust -= dt;
    if (p.dust <= 0 && abs(p.vx) > 275) {
      poof(p.x - p.dir * 16, p.y - 2, "#fae6c488", 2, 0.28, "dust");
      p.dust = 0.133;
    }
  } else if (!p.grace && p.jumps === 0) p.jumps = 1;
  for (let b of level.springs)
    if (abs(p.x - b.x) < 43 && p.y >= b.y - 45 && oldY <= b.y + 6 && p.vy >= 0 && !p.padDelay) {
      p.y = b.y - 42;
      p.padDelay = 0.32;
      p.jumps = 1;
      b.squash = 1;
      leap(-1050, "spring");
    }
  for (let b of level.wind) {
    if (abs(p.x - b.x) < 43 && p.y > b.y - 174 && p.y <= b.y + 5 && p.vy > -650 && !p.padDelay) {
      p.jumps = 1;
      p.padDelay = 0.44;
      leap(-869, "flutter");
    }
  }
  for (let f of level.foes) {
    if (f.dead || abs(p.x - f.x) > 42 || p.y < f.y - 45 || p.y > f.y + 72) continue;
    if (p.vy > 32 && oldY <= f.y - 23) {
      f.dead = true;
      f.die = 1;
      p.jumps = 1;
      p.y = f.y - 44;
      leap(-589, "bonk");
      poof(f.x, f.y - 30, ["#985235", "#ffd57e", "#563248"], 11, 1.1);
      shake = quiet ? 0 : 2;
    } else if (!p.safe && p.y > f.y - 37) {
      fall();
      return;
    }
  }
  if (p.y > 875) {
    fall();
    return;
  }
  for (let b of level.coins) {
    if (!b.got && abs(p.x - b.x) < 40 && b.y > p.y - 102 && b.y < p.y + 13) {
      b.got = true;
      level.buttons++;
      sfx("button");
      poof(b.x, b.y, ["#ffdc4d", "#fff5be"], 5, 0.6, "spark");
    }
  }
  for (let b of level.pins) {
    if (!b.taken && abs(p.x - b.x) < 53 && b.y > p.y - 116 && b.y < p.y + 24) {
      b.taken = true;
      level.stars++;
      poof(b.x, b.y, ["#faffce", "#ffde61", "#91ecca"], 19, 1.1, "spark");
      sfx("star");
      const bar = level.days[b.i];
      toast(dateLabel(bar.date) + "   ·   Peak volume  " + prettyVolume(bar.v), 2.25);
    }
  }
  for (let i of level.checkpoints) {
    if (i > level.cp && p.x >= ds[i].x - 17 && p.y < ds[i].y + 16) {
      level.cp = i;
      poof(ds[i].x, ds[i].y - 134, ["#fff5cf", "#dff0a2"], 13, 0.86, "spark");
      sfx("flag");
      toast("Checkpoint   ·   " + dateLabel(ds[i].date));
    }
  }

  if (p.x > level.end - 32 && p.y <= level.last.y + 1) complete();
  let topRoom = max(0, 226 - p.y - horizon() - min(0, p.vy) * 0.082);
  lift = mix(lift, min(205, topRoom), 1 - Math.exp(-dt * (topRoom > lift ? 14 : 4.8)));
  let target = cameraGoal();
  cam = mix(cam, target, 1 - Math.exp(-dt * 8.65));
  if (abs(target - cam) < 0.02) cam = target;
}
function renderCourse() {
  sky();
  stack(-cam, horizon() + lift);
  if (!quiet && shake) ctx.translate(sin(time * 103) * shake, cos(time * 150) * shake * 0.62);
  ground();
  if (cam < 221) signBoard(126, level.days[0].y);
  for (let i of level.checkpoints)
    if (i && level.days[i].x > cam - 120 && level.days[i].x < cam + W + 80)
      postFlag(level.days[i], i <= level.cp);
  sideRoutes();
  gate();
  for (let f of level.foes)
    if (f.x > cam - 58 && f.x < cam + W + 58 && (!f.dead || f.die > 0)) {
      stack(f.x, f.y, 0, 1, f.dead ? f.die * 0.48 : 1);
      windbug(0, 0, age, f.phase);
      pop();
    }
  tokens();
  castShadow();
  if (lens) priceLens();
  stack(hero.x, hero.y, hero.defeat ? sin(hero.defeat * 8) * 0.41 : 0);
  if (hero.safe && sin(time * 31) < 0) fade(0.62);
  fox(0, 0, hero.dir, abs(hero.vx) / maxVx, hero.phase, !hero.grounded, hero.vy, time, hero.squash);
  pop();
  particles();
  pop();
  airBits(quiet ? 0 : time);
  if (screenFlash) rect(0, 0, W, H, "rgba(255,226,207," + screenFlash * 0.6 + ")");
}
