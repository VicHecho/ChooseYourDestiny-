# Hack The Matrix · January 2027 · Holo Chrome look example (Day 1 Briefing), 2026-12-23.
# Same scenes and timing as the Phosphor example; pastel aurora tinted by the day's planetary ruler,
# chrome type, glass panels, pill buttons; the Wired background (code field, flower of life,
# affirmation pops) recoloured for the pastel look; the spinning sea-goat cross-promo for The Zodiac.
# Usage: python3 build_htm2027_holo_example_20261223.py <repo> <slices.png> <out.html> [weekday 0-6, 0 = Sunday]
import sys, base64, json
REPO, SLICES, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
fonts = {'Bold': FD + 'Boldonse-Regular.ttf', 'Out': FD + 'Outfit-Regular.ttf', 'OutB': FD + 'Outfit-Bold.ttf',
         'PlexI': FD + 'IBMPlexSerif-Italic.ttf', 'P2P': REPO + '/tools/sky-gen/PressStart2P-Regular.ttf'}
ff = ''.join("@font-face{font-family:%s;src:url(data:font/ttf;base64,%s)}" % (k, b64(v)) for k, v in fonts.items())
# pastel aurora per planetary day (Sun..Sat): 4 gradient stops, 3 blob colours, accent, day, ruler
DAYS = [
  dict(day='SUN', ruler='SUN', stops=['#fff0b8', '#ffd6f1', '#ffe7c2', '#fffbe8'], blobs=['#ffd84a', '#ffb3d9', '#ffcf8a'], acc='#b77c00'),
  dict(day='MON', ruler='MOON', stops=['#eef3fb', '#dfe6f2', '#f3eefe', '#ffffff'], blobs=['#c9d6ea', '#e3d9ff', '#d6eef7'], acc='#5d6b86'),
  dict(day='TUE', ruler='MARS', stops=['#ffd3d3', '#ffd6f1', '#ffe4d6', '#fff4ea'], blobs=['#ff8a8a', '#ffb3d9', '#ffc1a1'], acc='#c8333b'),
  dict(day='WED', ruler='MERCURY', stops=['#ffe2c2', '#fff0c4', '#ffd6e6', '#fff8ec'], blobs=['#ffb066', '#ffe08a', '#ffb3cf'], acc='#c8620f'),
  dict(day='THU', ruler='JUPITER', stops=['#cfe6ff', '#d8d0ff', '#bff3ff', '#eef8ff'], blobs=['#7fb8ff', '#b9a8ff', '#8ae8ff'], acc='#2a68c8'),
  dict(day='FRI', ruler='VENUS', stops=['#ccffe6', '#ffd6f1', '#bff3ff', '#fff4d6'], blobs=['#7dffc0', '#ffb3e6', '#9ff0ff'], acc='#16935f'),
  dict(day='SAT', ruler='SATURN', stops=['#d9d3ff', '#c9ccff', '#ead9ff', '#f5f2ff'], blobs=['#9d8cff', '#b7a3ff', '#c9b8ff'], acc='#4d40c0'),
]
WD = int(sys.argv[4]) if len(sys.argv) > 4 else 5
cfg = dict(d=DAYS[WD], day=1, of=31, module='Foundation', sub='the anchored point', codes=['1845421', '845132489'])
html = r'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>HTM 2027 Holo Chrome example · Day 1 Briefing</title>
<style>%FONTS%
html,body{margin:0;background:#000}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Out,sans-serif;color:#2a2540}
.abs{position:absolute}
#bg{inset:0}
.blob{position:absolute;width:900px;height:900px;border-radius:50%;filter:blur(110px);opacity:.7}
#field{left:-700px;top:-900px;width:2600px;height:3800px}
.num{position:absolute;white-space:nowrap;letter-spacing:.18em;font-family:OutB;color:#2a2540;opacity:.07}
#pops{inset:0}
.glass{position:absolute;background:rgba(255,255,255,.46);border:2.5px solid rgba(255,255,255,.92);border-radius:48px;backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);box-shadow:0 18px 50px rgba(90,79,138,.20)}
.chrome{font-family:Bold;line-height:1.28;background:linear-gradient(180deg,#ffffff 0%,#9aa3c7 45%,#ffffff 52%,#6f789e 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 5px 0 rgba(60,50,110,.55)) drop-shadow(0 0 2px rgba(60,50,110,.8))}
.pill{display:inline-flex;align-items:center;gap:16px;border-radius:999px;padding:18px 34px;font-family:OutB;font-size:32px}
.dark{background:#2a2540;color:#fff}.light{background:rgba(255,255,255,.75);color:#2a2540}
.lab{font-family:OutB;font-size:26px;letter-spacing:.32em;color:#5a4f8a}
canvas{image-rendering:pixelated}
</style></head><body><div id="stage">
<div id="bg" class="abs"></div><div id="field" class="abs"></div><div id="pops" class="abs"></div>
<div id="scenes" class="abs" style="inset:0"></div>
<div class="abs lab" style="left:70px;top:92px;font-size:24px" id="top"></div>
<div class="abs" id="prog" style="right:70px;top:80px"></div>
<div class="abs lab" style="left:0;right:0;bottom:70px;text-align:center;font-size:22px">THE METAPHYSICAL DAYPLANNER</div>
</div>
<script>
const CFG = %CFG%, D = CFG.d;
const SLICES = 'data:image/png;base64,%SLICES%';
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const k = (t, s, d) => ease(clamp((t - s) / d, 0, 1));
const RNG = seed => { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); };
// aurora background tinted to the day
$('bg').style.background = `linear-gradient(160deg,${D.stops[0]} 0%,${D.stops[1]} 35%,${D.stops[2]} 70%,${D.stops[3]} 100%)`;
const BL = [[-200, 100, 0], [500, 700, 1], [-100, 1300, 2]];
$('bg').innerHTML = BL.map(([x, y, c], i) => `<div class="blob" id="b${i}" style="left:${x}px;top:${y}px;background:${D.blobs[c]}"></div>`).join('');
// Wired background, recoloured: panning code field + grid, flower of life
(() => { const R = RNG(7), c = ['1845421', '845132489', '318 798', '71931', '8888 888', '91 371 919', '5207 418', '1888 948', '814 418 719'];
  const f = $('field'); f.style.background = 'repeating-linear-gradient(0deg, rgba(255,255,255,.35) 0 2px, transparent 2px 64px), repeating-linear-gradient(90deg, rgba(255,255,255,.35) 0 2px, transparent 2px 64px)';
  for (let i = 0; i < 60; i++) { const d = document.createElement('div'); d.className = 'num'; d.textContent = c[i % c.length];
    d.style.cssText += `left:${Math.floor(R() * 2500)}px;top:${Math.floor(R() * 3700)}px;font-size:${30 + Math.floor(R() * 40)}px`; f.appendChild(d); }
  const pts = [[550, 550]]; for (let q = 0; q < 6; q++) { const a = q * Math.PI / 3; pts.push([550 + 150 * Math.cos(a), 550 + 150 * Math.sin(a)]); }
  for (let q = 0; q < 6; q++) { const a = q * Math.PI / 3 + Math.PI / 6; pts.push([550 + 259.8 * Math.cos(a), 550 + 259.8 * Math.sin(a)]); }
  f.insertAdjacentHTML('beforeend', `<svg id="fol" width="1100" height="1100" viewBox="0 0 1100 1100" style="position:absolute;left:900px;top:1200px;opacity:.55" fill="none" stroke="#ffffff" stroke-width="3">${pts.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="150"/>`).join('')}<circle cx="550" cy="550" r="450"/><circle cx="550" cy="550" r="470"/></svg>`); })();
const AFF = ['I am guided', 'I choose', 'doors open for me', 'my intuition is clear', 'I am aligned', 'abundance finds me', 'I trust the signs', 'my destiny is mine', 'I see clearly', 'I am becoming', 'the code is working', 'luck follows me', 'today responds to me', 'I attract what I am', 'I am safe to expand', 'I know', 'it is already done', 'I am the signal'];
function pops(t) { const step = .62, life = 2.1; let h = '';
  for (let i = Math.max(0, Math.floor((t - life) / step)); i * step <= t; i++) { const u = t - i * step; if (u < 0 || u > life) continue; const R = RNG(1000 + i * 31);
    const x = 40 + R() * 700, y = 220 + R() * 1550, sz = 44 + R() * 40, rot = (R() - .5) * 8, dx = (R() - .5) * 90;
    const op = (u < .18 ? u / .18 : u > life - .5 ? (life - u) / .5 : 1) * (.16 + R() * .12), gl = u < .16 ? Math.round((R() - .5) * 30) : 0;
    const sh = u < .25 ? `8px 0 rgba(255,90,200,.7),-8px 0 rgba(60,200,255,.8)` : `0 0 18px rgba(255,255,255,.9)`;
    h += `<div class="abs" style="left:${x + gl + dx * u / life}px;top:${y}px;font:italic ${sz}px PlexI;opacity:${op};transform:rotate(${rot}deg);white-space:nowrap;color:#2a2540;text-shadow:${sh}">${AFF[(i * 7) % AFF.length]}</div>`; }
  $('pops').innerHTML = h; }
// spinning pixel sea-goat
const GOAT = { img: null, n: 66, w: 88, ready: false };
(() => { const im = new Image(); im.onload = () => { GOAT.img = im; GOAT.ready = true; window.__ready = true; }; im.src = SLICES; })();
const art = document.createElement('canvas'); art.width = 132; art.height = 166; const ag = art.getContext('2d');
function goat(turn) {
  ag.setTransform(1, 0, 0, 1, 0, 0); ag.clearRect(0, 0, art.width, art.height); ag.imageSmoothingEnabled = false;
  const cx = art.width / 2, base = art.height - 50;
  for (let z = 0; z < GOAT.n; z++) { ag.setTransform(1, 0, 0, .72, cx, base - z); ag.rotate(turn); ag.drawImage(GOAT.img, z * GOAT.w, 0, GOAT.w, GOAT.w, -GOAT.w / 2, -GOAT.w / 2, GOAT.w, GOAT.w); }
  ag.setTransform(1, 0, 0, 1, 0, 0);
  const d = ag.getImageData(0, 0, art.width, art.height), p = d.data, W = art.width, H = art.height, a = new Uint8Array(W * H);
  for (let i = 0; i < W * H; i++) a[i] = p[i * 4 + 3] > 0 ? 1 : 0;
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (a[i]) { p[i * 4 + 3] = 255; continue; }
    if (a[i - 1] || a[i + 1] || a[i - W] || a[i + W] || a[i - W - 1] || a[i - W + 1] || a[i + W - 1] || a[i + W + 1]) { p[i * 4] = 6; p[i * 4 + 1] = 10; p[i * 4 + 2] = 14; p[i * 4 + 3] = 255; } }
  ag.putImageData(d, 0, 0); return art; }
const S = [{ n: 'hook', s: 0, e: 3.4 }, { n: 'day', s: 3.4, e: 7.4 }, { n: 'brief', s: 7.4, e: 14.6 }, { n: 'hack', s: 14.6, e: 23.2 }, { n: 'sign', s: 23.2, e: 26.0 }, { n: 'promo', s: 26.0, e: 34.0 }];
const DUR = 34.0;
const words = (t, s, txt, gap = .09) => txt.split(' ').map((w, i) => { const q = k(t, s + i * gap, .35); return `<span style="display:inline-block;opacity:${q};transform:translateY(${(1 - q) * 30}px)">${w}</span>`; }).join(' ');
function scene(t) {
  const c = S.find(q => t >= q.s && t < q.e) || S[S.length - 1], u = t - c.s, len = c.e - c.s;
  const o = Math.min(k(u, 0, .25), 1 - k(u, len - .35, .35));
  const shine = `background-position:0 ${Math.sin(t * 1.3) * 18}px`;
  let h = '';
  if (c.n === 'hook') {
    h = `<div class="abs" style="left:80px;top:560px"><span class="pill dark" style="font-size:26px;padding:12px 26px">✧ day 01 · question</span></div>
      <div class="abs" style="left:80px;right:90px;top:660px;font:700 84px/1.18 OutB;color:#2a2540">${words(t, .2, "What if your whole year stands on one point you haven't picked yet?")}</div>`;
  } else if (c.n === 'day') {
    h = `<div class="abs chrome" style="left:70px;top:300px;font-size:200px;${shine}">DAY</div>
      <div class="abs chrome" style="left:70px;top:610px;font-size:330px;${shine};opacity:${k(u, .15, .4)}">01</div>
      <div class="abs" style="left:640px;top:930px;font:700 64px OutB;color:#5a4f8a;opacity:${k(u, .4, .4)}">/ 31</div>
      <div class="glass" style="left:70px;right:70px;top:1120px;padding:44px 52px;opacity:${k(u, .6, .5)};transform:translateY(${(1 - k(u, .6, .5)) * 40}px)">
        <div style="font:700 72px OutB">${CFG.module}</div><div style="font:400 40px Out;color:#4a4468;margin-top:10px">${CFG.sub}</div></div>
      <div class="abs" style="left:70px;top:1450px;opacity:${k(u, 1.1, .4)}"><span class="pill light">31-day challenge · start today ✦</span></div>`;
  } else if (c.n === 'brief') {
    h = `<div class="glass" style="left:70px;right:70px;top:430px;padding:56px 56px 64px">
        <div class="lab">MISSION BRIEF</div>
        <div style="font:700 74px/1.2 OutB;margin-top:26px">${words(t, c.s + .3, 'From one anchored point, you can construct any reality.', .12)}</div>
        <div style="font:400 48px/1.4 Out;color:#4a4468;margin-top:40px;opacity:${k(u, 3.2, .6)}">You build from the ground up. Literally.</div></div>`;
  } else if (c.n === 'hack') {
    const steps = ['Focus on the sole of your right foot', "See your result in your mind's eye", 'Run it as many times as you like today'];
    const pulse = .5 + .5 * Math.sin(t * 5);
    h = `<div class="abs lab" style="left:80px;top:250px">QUICK EXECUTE</div>
      <svg class="abs" style="left:380px;top:320px" width="300" height="430" viewBox="0 0 32 46">
        <defs><linearGradient id="ch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#9aa3c7"/><stop offset=".52" stop-color="#ffffff"/><stop offset="1" stop-color="#6f789e"/></linearGradient></defs>
        <g fill="url(#ch)" stroke="rgba(60,50,110,.55)" stroke-width=".35"><ellipse cx="14.5" cy="38" rx="6.2" ry="6.8"/><ellipse cx="15.5" cy="20" rx="9" ry="8"/>
        <path d="M 9.5 22 Q 8.8 31 9.2 36 L 20 37 Q 19.5 30 22.5 23 Z"/>
        <ellipse cx="9.2" cy="7.8" rx="3.1" ry="3.8"/><ellipse cx="14.6" cy="6.2" rx="2.1" ry="2.6"/><ellipse cx="18.8" cy="7" rx="1.9" ry="2.3"/>
        <ellipse cx="22.4" cy="8.9" rx="1.7" ry="2.0"/><ellipse cx="25.2" cy="11.6" rx="1.5" ry="1.7"/></g>
        <circle cx="14.5" cy="38" r="${1.6 + pulse * .8}" fill="${D.acc}"/><circle cx="14.5" cy="38" r="${3 + pulse * 8}" fill="none" stroke="${D.acc}" stroke-width=".6" opacity="${1 - pulse}"/>
      </svg>
      <div class="abs" style="left:690px;top:700px;font:700 30px OutB;color:${D.acc};opacity:${k(u, .6, .4)}">← anchor point</div>
      ${steps.map((s, i) => `<div class="glass" style="left:70px;right:70px;top:${860 + i * 230}px;padding:34px 40px;display:flex;align-items:center;gap:30px;opacity:${k(u, 1 + i * 1.6, .5)};transform:translateY(${(1 - k(u, 1 + i * 1.6, .5)) * 40}px)">
        <div style="flex:none;width:84px;height:84px;border-radius:50%;background:#2a2540;color:#fff;font:700 44px/84px OutB;text-align:center">${i + 1}</div>
        <div style="font:700 50px/1.2 OutB">${s}</div></div>`).join('')}`;
  } else if (c.n === 'sign') {
    h = `<div class="abs chrome" style="left:40px;right:40px;top:520px;text-align:center;font-size:112px;line-height:1.5;${shine}">BREAK THE<br>CYCLE<br>TODAY.</div>
      <div class="abs" style="left:0;right:0;top:1230px;display:flex;justify-content:center;gap:22px;opacity:${k(u, .5, .4)}"><span class="pill dark">start today ✦</span><span class="pill light">open the dayplanner</span></div>
      <div class="abs" style="left:0;right:0;top:1360px;text-align:center;font:400 34px Out;color:#4a4468;opacity:${k(u, .8, .4)}">The Metaphysical Dayplanner, Hack The Matrix web app</div>`;
  } else if (c.n === 'promo') {
    h = `<div class="abs" style="left:0;right:0;top:250px;text-align:center"><span class="pill light" style="font-size:26px">✧ also on Choose Your Destiny</span></div>
      <div class="glass" style="left:60px;right:60px;top:370px;height:1260px;background:rgba(8,12,18,.78);border-color:rgba(255,255,255,.55)"></div>
      <div class="abs" style="left:0;right:0;top:440px;text-align:center;font:44px P2P;color:#dbd9d1;opacity:${k(u, .2, .4)}">THE ZODIAC</div>
      <div class="abs" style="left:0;right:0;top:520px;text-align:center;font:26px P2P;color:#8a96aa;opacity:${k(u, .4, .4)}">CAPRICORN · THE SEA-GOAT</div>
      <canvas id="gc" class="abs" style="left:${(1080 - 132 * 6) / 2}px;top:560px;width:${132 * 6}px;height:${166 * 6}px;opacity:${k(u, .1, .4)}" width="132" height="166"></canvas>
      <div class="abs" style="left:0;right:0;top:1500px;text-align:center;font:26px P2P;color:#dbd9d1;opacity:${k(u, .8, .4)}">NEW EPISODE DAILY · 6 PM ET</div>
      <div class="abs" style="left:0;right:0;top:1680px;text-align:center;opacity:${k(u, 1, .4)}"><span class="pill dark">chooseyourdestiny.us</span></div>`;
  }
  const sc = $('scenes'); sc.innerHTML = h; sc.style.opacity = o;
  if (c.n === 'promo' && GOAT.ready) { const g = $('gc').getContext('2d'); g.clearRect(0, 0, 132, 166); g.drawImage(goat(t * 0.75 + 0.6), 0, 0); }
  $('pops').style.opacity = c.n === 'promo' ? 0 : 1;
}
function seek(t) {
  t = clamp(t, 0, DUR - 1e-3);
  BL.forEach(([x, y], i) => { const el = $('b' + i); el.style.transform = `translate(${Math.sin(t * .35 + i * 2) * 120}px, ${Math.cos(t * .28 + i) * 90}px)`; });
  $('field').style.transform = `translate(${-t * 22}px, ${-t * 13}px)`; const fol = document.getElementById('fol'); if (fol) fol.style.transform = `rotate(${t * 4}deg)`;
  pops(t);
  $('top').innerHTML = 'HACK THE MATRIX ✧ 2027';
  $('prog').innerHTML = `<span class="pill light" style="font-size:22px;padding:10px 22px">DAY 01/31 · ${D.day} · ${D.ruler}</span>`;
  scene(t);
}
window.seek = seek; window.DUR = DUR;
if (!/film/.test(location.hash)) { let t0 = null; const loop = ts => { if (t0 === null) t0 = ts; seek(((ts - t0) / 1000) % DUR); requestAnimationFrame(loop); }; requestAnimationFrame(loop); }
else seek(0);
</script></body></html>'''
html = html.replace('%FONTS%', ff).replace('%CFG%', json.dumps(cfg)).replace('%SLICES%', b64(SLICES))
open(OUT, 'w').write(html)
print('ok', len(html) // 1024, 'KB')
