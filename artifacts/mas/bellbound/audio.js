// Web Audio only. No remote samples or autoplay.
let ac = null,
  master = null,
  bus = null,
  nextBeat = 0,
  beat = 0,
  noise = null;
function unlock() {
  if (!sound) return;
  try {
    if (!ac) {
      ac = new (window.AudioContext || window.webkitAudioContext)();
      master = ac.createGain();
      master.gain.value = 0.5;
      master.connect(ac.destination);
      bus = ac.createGain();
      bus.gain.value = music ? 0.58 : 0;
      bus.connect(master);
      noise = ac.createBuffer(1, ac.sampleRate * 0.25, ac.sampleRate);
      let r = seeded(711),
        d = noise.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = r() * 2 - 1;
      nextBeat = ac.currentTime + 0.12;
    }
    if (ac.state === "suspended") ac.resume().catch(() => {});
  } catch (e) {
    sound = false;
  }
}
function mute(on) {
  sound = on;
  if (on) unlock();
  if (ac) master.gain.setTargetAtTime(on ? 0.5 : 0, ac.currentTime, 0.025);
  saveOptions();
}
function mixMusic(on) {
  music = on;
  if (on && !sound) mute(true);
  if (bus) bus.gain.setTargetAtTime(music ? 0.58 : 0, ac.currentTime, 0.025);
  saveOptions();
}
function note(f, d = 0.2, v = 0.15, w = "sine", delay = 0, to = 0, dest = master) {
  if (!sound || !ac || ac.state !== "running" || !dest) return;
  let osc = ac.createOscillator(),
    g = ac.createGain(),
    t = ac.currentTime + delay;
  osc.type = w;
  osc.frequency.setValueAtTime(f, t);
  if (to) osc.frequency.exponentialRampToValueAtTime(to, t + d * 0.84);
  g.gain.setValueAtTime(0.0001, t);
  g.gain.linearRampToValueAtTime(v, t + 0.011);
  g.gain.exponentialRampToValueAtTime(0.0001, t + d);
  osc.connect(g);
  g.connect(dest);
  osc.start(t);
  osc.stop(t + d + 0.02);
}
function puff(v = 0.085, delay = 0, dest = master, freq = 1300) {
  if (!sound || !ac || !noise || !dest) return;
  let source = ac.createBufferSource(),
    filter = ac.createBiquadFilter(),
    g = ac.createGain(),
    t = ac.currentTime + delay;
  source.buffer = noise;
  filter.type = "bandpass";
  filter.frequency.value = freq;
  g.gain.setValueAtTime(v, t);
  g.gain.exponentialRampToValueAtTime(0.0001, t + 0.12);
  source.connect(filter);
  filter.connect(g);
  g.connect(dest);
  source.start(t);
  source.stop(t + 0.13);
}
function chime(f, delay = 0, v = 0.2, d = 0.65, dest = master) {
  note(f, d, v, "sine", delay, 0, dest);
  note(f * 2.01, d * 0.6, v * 0.26, "sine", delay, 0, dest);
  note(f * 3.004, d * 0.33, v * 0.13, "sine", delay, 0, dest);
}
function sfx(which) {
  switch (which) {
    case "hop":
      puff(0.06);
      note(245, 0.19, 0.2, "triangle", 0, 530);
      note(390, 0.15, 0.085, "sine", 0.032, 810);
      break;
    case "flutter":
      puff(0.13);
      note(382, 0.23, 0.14, "triangle", 0, 890);
      chime(1046, 0.064, 0.1, 0.24);
      break;
    case "touch":
      puff(0.12, 0, master, 575);
      note(135, 0.09, 0.1, "sine", 0, 65);
      break;
    case "spring":
      note(139, 0.33, 0.23, "triangle", 0, 920);
      chime(780, 0.09, 0.12, 0.3);
      break;
    case "button":
      chime([659, 784, 880, 1046, 1174][level.buttons % 5], 0, 0.135, 0.32);
      break;
    case "star":
      [587, 740, 880, 1174].forEach((f, i) => chime(f, i * 0.07, 0.155));
      break;
    case "flag":
      [440, 554, 659].forEach((f, i) => chime(f, i * 0.1, 0.15));
      break;
    case "bonk":
      note(238, 0.18, 0.3, "triangle", 0, 65);
      puff(0.18);
      break;
    case "oops":
      note(327, 0.27, 0.24, "triangle", 0, 163);
      note(228, 0.36, 0.2, "sine", 0.16, 115);
      break;
    case "bell":
      [392, 587, 784, 988, 1175, 1568].forEach((f, i) => chime(f, i * 0.12, 0.19, 1.55));
      break;
    case "ui":
      chime(695, 0, 0.095, 0.18);
      break;
  }
}
const tunes = [
  [
    4,
    null,
    7,
    9,
    11,
    null,
    9,
    7,
    2,
    null,
    4,
    7,
    9,
    null,
    null,
    null,
    0,
    2,
    4,
    null,
    7,
    4,
    2,
    null,
    -3,
    null,
    0,
    2,
    4,
    null,
    null,
    null,
  ],
  [
    4,
    7,
    null,
    9,
    12,
    null,
    11,
    7,
    9,
    null,
    4,
    2,
    0,
    null,
    2,
    4,
    5,
    null,
    9,
    12,
    16,
    null,
    14,
    12,
    11,
    7,
    4,
    null,
    2,
    null,
    null,
    null,
  ],
  [
    0,
    null,
    3,
    null,
    7,
    10,
    null,
    12,
    7,
    null,
    5,
    null,
    3,
    null,
    2,
    null,
    -2,
    null,
    2,
    5,
    10,
    null,
    7,
    null,
    5,
    null,
    3,
    null,
    2,
    null,
    null,
    null,
  ],
];
function score() {
  if (!ac || !sound || !music || ac.state !== "running" || mode !== "run" || screen === "title") return;
  if (nextBeat < ac.currentTime - 0.16) nextBeat = ac.currentTime + 0.06;
  while (nextBeat < ac.currentTime + 0.13) {
    let dt = max(0.002, nextBeat - ac.currentTime),
      k = beat % 32,
      b = beat % 8;
    let base = [293.665, 261.626, 246.942][biome],
      freq = (a) => base * pow(2, a / 12);
    let root = [
      [0, 7, -3, 5],
      [0, -3, 5, 7],
      [0, -4, -2, -5],
    ][biome][floor(k / 8)];
    if (b === 0 || b === 4) note(freq(root - 12 + (b === 4 ? 7 : 0)), 0.56, 0.147, "triangle", dt, 0, bus);
    if (b === 2 || b === 6) {
      note(freq(root), 0.29, 0.075, "sine", dt, 0, bus);
      note(freq(root + 7), 0.35, 0.075, "triangle", dt + 0.018, 0, bus);
    }
    if (b % 2 === 1) puff(0.038, dt, bus, 5900);
    let lead = tunes[biome][k];
    if (lead !== null && floor(beat / 32) % 3 !== 2) chime(freq(lead), dt, 0.105, 0.49, bus);
    if (b === 0 && floor(beat / 32) % 3 === 2) chime(freq(root + 12), dt, 0.07, 1.1, bus);
    beat++;
    nextBeat += 60 / [111, 124, 94][biome] / 2;
  }
}
