function pause() {
  if (level.ring || mode === "finish") return;
  if (mode === "run") {
    changeMode("pause");
    say("Paused. Tab through the route book or press Escape to resume.");
  } else resume();
}
function resume() {
  changeMode("run");
  say("Back on the route.");
}
function openChart() {
  if (level.ring || mode === "finish") return;
  if (mode === "chart") resume();
  else {
    changeMode("chart");
    say("Market map. Use the arrows to read each daily candle.");
  }
}
async function fullscreen() {
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else if (document.documentElement.requestFullscreen) await document.documentElement.requestFullscreen();
    else toast("Full screen unavailable");
  } catch (e) {
    toast("Full screen unavailable");
  }
}
function sync() {
  let old = input.jump;
  const held = (a, b, k) => keys.has(a) || keys.has(b) || [...fingers.values()].includes(k);
  input.left = held("ArrowLeft", "KeyA", "left");
  input.right = held("ArrowRight", "KeyD", "right");
  input.jump = held("ArrowUp", "KeyW", "jump") || keys.has("Space");
  if (!old && input.jump) aimJump();
  else if (old && !input.jump) jumpReleased = true;
  if (mode === "run" && (input.right || input.left)) startRunning();
}
function activate(t) {
  if (!t) return;
  unlock();
  focusKey = null;
  if (t.key !== "sound") sfx("ui");
  t.action();
}
function tabCycle(dir) {
  if (!targets.length) draw();
  let arr = targets.filter((t) => !t.key.startsWith("touch"));
  if (!arr.length) return;
  const i = arr.findIndex((t) => t.key === focusKey);
  const active = arr[i < 0 ? (dir > 0 ? 0 : arr.length - 1) : (i + dir + arr.length) % arr.length];
  focusKey = active.key;
  say(active.label);
}
const allowed = [
  "KeyA",
  "KeyD",
  "KeyW",
  "ArrowLeft",
  "ArrowRight",
  "ArrowUp",
  "Space",
  "Tab",
  "Enter",
  "Escape",
  "KeyP",
  "KeyL",
  "KeyC",
  "KeyR",
  "KeyF",
  "KeyM",
];
window.addEventListener("keydown", (e) => {
  if (e.ctrlKey || e.metaKey || e.altKey || !allowed.includes(e.code)) return;
  e.preventDefault();
  if (e.repeat) return;
  const k = e.code;
  unlock();
  if (k === "Tab") {
    tabCycle(e.shiftKey ? -1 : 1);
    return;
  }
  if (k === "Enter" && focusKey) {
    activate(targets.find((q) => q.key === focusKey));
    return;
  }
  if (k === "KeyF") {
    fullscreen();
    return;
  }
  if (k === "KeyM") {
    mute(!sound);
    return;
  }
  if (mode === "finish") {
    if (k === "Enter" || k === "Space") activate(targets.find((t) => t.key === "next"));
    return;
  }
  if (k === "KeyP" || k === "Escape") {
    if (mode === "atlas") openChart();
    else pause();
    return;
  }
  if (k === "KeyC") {
    openChart();
    return;
  }
  if (k === "KeyL") {
    lens = !lens;
    if (mode !== "run") resume();
    return;
  }
  if (k === "KeyR" && !level.ring) {
    resume();
    resetAtFlag();
    return;
  }
  if (mode === "chart") {
    if (k === "ArrowLeft" || k === "ArrowRight") {
      chartAt = clamp(chartAt + (k === "ArrowLeft" ? -1 : 1), 0, 49);
      const d = level.days[chartAt];
      say(dateLabel(d.date) + ", close " + cash(d.c));
    }
    if (k === "Enter") resume();
    return;
  }
  if (mode !== "run") {
    if (k === "Enter") resume();
    return;
  }
  if (k === "Enter") {
    startRunning();
    return;
  }
  focusKey = null;
  keys.add(k);
  sync();
});
window.addEventListener("keyup", (e) => {
  keys.delete(e.code);
  sync();
});
function cursor(e) {
  let b = canvas.getBoundingClientRect();
  return { x: ((e.clientX - b.left) / b.width) * W, y: ((e.clientY - b.top) / b.height) * H };
}
canvas.addEventListener("pointerdown", (e) => {
  e.preventDefault();
  focusKey = null;
  canvas.focus({ preventScroll: true });
  if (e.pointerType === "touch" && !touch) {
    touch = true;
    draw();
  }
  const q = cursor(e);
  pointer = q;
  unlock();
  try {
    canvas.setPointerCapture(e.pointerId);
  } catch (_) {}
  const a = under(q.x, q.y);
  if (a && a.key.startsWith("touch-")) {
    fingers.set(e.pointerId, a.key.slice(6));
    sync();
  } else if (a) activate(a);
  else if (mode === "chart" && chartRegion && q.y >= chartRegion.y1 - 40 && q.y <= chartRegion.y2)
    chartPick(q.x);
  else if (mode === "run" && !level.ring) {
    if (screen === "title") {
      startRunning();
      return;
    }
    fingers.set(e.pointerId, "jump");
    sync();
  }
});
canvas.addEventListener("pointermove", (e) => {
  pointer = cursor(e);
  focusKey = null;
  if (mode === "chart" && chartRegion && pointer.y >= chartRegion.y1 - 40 && pointer.y <= chartRegion.y2)
    chartPick(pointer.x);
  if (["left", "right"].includes(fingers.get(e.pointerId))) {
    const a = under(pointer.x, pointer.y);
    if (a && ["touch-left", "touch-right"].includes(a.key)) {
      fingers.set(e.pointerId, a.key.slice(6));
      sync();
    }
  }
});
function releasePointer(e) {
  fingers.delete(e.pointerId);
  sync();
  if (e.pointerType !== "mouse") pointer.x = pointer.y = -1;
}
for (let ev of ["pointerup", "pointercancel", "lostpointercapture"])
  canvas.addEventListener(ev, releasePointer);
canvas.addEventListener("pointerleave", () => {
  pointer.x = pointer.y = -1;
});
canvas.addEventListener("contextmenu", (e) => e.preventDefault());
function idle() {
  releaseAll();
  if (mode === "run" && screen !== "title" && !level.ring) pause();
  if (ac && ac.state === "running") ac.suspend().catch(() => {});
}
window.addEventListener("blur", idle);
document.addEventListener("visibilitychange", () => {
  if (document.hidden) idle();
});
window.addEventListener("resize", resize);
let stampLast = 0;
function frame(now) {
  const dt = stampLast ? min(0.09, (now - stampLast) / 1000) : 0;
  stampLast = now;
  if (!document.hidden) {
    if (mode === "run") {
      time += dt;
      accumulator += dt;
      while (accumulator >= STEP && mode === "run") {
        accumulator -= STEP;
        runWorld(STEP);
      }
      score();
    }
    draw();
  }
  requestAnimationFrame(frame);
}
fibers();
resize();
begin(0, 0, true);
draw();
requestAnimationFrame(frame);
