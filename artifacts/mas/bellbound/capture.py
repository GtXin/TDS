"""Render a short montage from deterministic gameplay, including the game's own sound."""

import base64
import json
import subprocess
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

from test_browser import instrument

root = Path(__file__).resolve().parent
routes = json.loads((root / "routes.json").read_text())
# Start and stop are elapsed tenths of a second at full speed.
parts = [(0, 0, 82), (1, 67, 137), (2, 153, 241)]
intro = 15
duration = (intro + sum(b - a for _, a, b in parts)) / 10
fps = 60
sample_rate = 48000
js = """
let offset=0,track=new OfflineAudioContext(1,Math.ceil(48000*DURATION),48000);
ac=new Proxy(track,{get(o,k){
 if(k==='currentTime')return offset/120;
 if(k==='state')return 'running';
 const item=o[k];return typeof item==='function'?item.bind(o):item;
}});
const bind=()=>{
 master=track.createGain();master.gain.setValueAtTime(.51,offset/120);master.connect(track.destination);
 bus=track.createGain();bus.gain.value=.58;bus.connect(master);
};
bind();
noise=track.createBuffer(1,12000,48000);
const r=seeded(111),samples=noise.getChannelData(0);
for(let j=0;j<samples.length;j++)samples[j]=r()*2-1;
Math.random=seeded(7382);
let cursorTick=0,activeRoute,starting;
function simulate(){
 if(cursorTick>=0){
  if(cursorTick%12===0){
   let n=cursorTick/12;
   if(!n)keys.add('ArrowRight');
   if(activeRoute.controls.includes(n))keys.add('Space');
   if(activeRoute.controls.includes(n-3))keys.delete('Space');
   sync();
  }
 }
 if(mode==='run'){time+=STEP;runWorld(STEP);score()}
 if(hero.defeat||level.tries)throw Error('Unexpected missed jump on '+chapter+' at '+cursorTick);
 cursorTick++;
}
window.beginPart=(r,first,last)=>{
 activeRoute=r;
 bind();sound=false;
 begin(r.index,r.start,first<0);
 time=0;age=0;cursorTick=Math.min(first*12,0); 
 while(cursorTick<first*12)simulate();
 sound=true;beat=0;nextBeat=offset/120+.04;
 let stop=offset/120+(last-first)/10;
 master.gain.setValueAtTime(.51,stop-.12);
 master.gain.linearRampToValueAtTime(0,stop);
};
window.renderNext=()=>{
 for(let k=0;k<2;k++){simulate();offset++}
 draw();return canvas.toDataURL('image/jpeg',.957).split(',')[1]
};
window.soundtrack=async()=>{
 const b=await track.startRendering();
 const u=new Uint8Array(b.getChannelData(0).buffer);let out='';
 for(let i=0;i<u.length;i+=12288)out+=btoa(String.fromCharCode(...u.subarray(i,i+12288)));
 return out
};
""".replace("DURATION", str(duration))


def capture():
    with tempfile.TemporaryDirectory() as td, sync_playwright() as pw:
        tmp = Path(td)
        video = tmp / "film.mp4"
        wave = tmp / "sound.f32"
        b = pw.chromium.launch(channel="chrome", headless=True)
        p = b.new_page(viewport={"width": 1280, "height": 720})
        probe = instrument(p)
        probe(js + ";void 0")
        encoder = subprocess.Popen(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-f",
                "image2pipe",
                "-framerate",
                str(fps),
                "-vcodec",
                "mjpeg",
                "-i",
                "-",
                "-c:v",
                "libx264",
                "-crf",
                "18",
                "-threads",
                "4",
                "-preset",
                "fast",
                "-pix_fmt",
                "yuv420p",
                "-an",
                str(video),
            ],
            stdin=subprocess.PIPE,
        )
        for i, a, z in parts:
            a = -intro if i == 0 else a
            p.evaluate("([r,a,z])=>beginPart(r,a,z)", [routes[i], a, z])
            for j in range((z - a) * 6):
                frame = p.evaluate("renderNext()")
                encoder.stdin.write(base64.b64decode(frame))
                if (i, j) in {
                    (0, 48),
                    (0, 255),
                    (1, 114),
                    (2, 228),
                    (2, 411),
                    (2, 509),
                }:
                    path = root / f"shot-{i}-{j}.jpg"
                    path.write_bytes(base64.b64decode(frame))
            print("Shot", i, "frames", (z - a) * 6, "mode", probe("mode"), flush=True)
        encoder.stdin.close()
        assert encoder.wait() == 0
        wave.write_bytes(base64.b64decode(p.evaluate("soundtrack()")))
        assert wave.stat().st_size // 4 == round(sample_rate * duration)
        assert probe("mode") == "finish"
        b.close()
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-i",
                str(video),
                "-f",
                "f32le",
                "-ar",
                "48000",
                "-ac",
                "1",
                "-i",
                str(wave),
                "-c:v",
                "copy",
                "-af",
                "volume=2.8,alimiter=limit=0.9",
                "-c:a",
                "aac",
                "-b:a",
                "128k",
                "-movflags",
                "+faststart",
                str(root / "gameplay.mp4"),
            ],
            check=True,
        )
        print("Encoded", duration, "seconds.")


if __name__ == "__main__":
    capture()
