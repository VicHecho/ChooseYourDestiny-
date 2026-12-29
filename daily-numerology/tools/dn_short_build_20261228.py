# Daily Numerology · Short page builder (Holo Chrome look), 2026-12-28.
# Builds a self-contained 1080x1920 HTML page with window.seek(t) for filming, plus window.cover() for the cover.
# The day's numbers come from dn_numbers_20261228.py; on-screen words and scene voice lengths come from the script JSON
# and a durations JSON ({scene_id: seconds}). Scenes stretch to fit the voice; the promo fills the rest of 59 s.
# Usage: python3 dn_short_build_20261228.py <repo> <short-script.json> <durs.json> <out.html>
import sys, os, base64, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dn_numbers_20261228 import day as day_numbers
REPO, SCRIPT, DURS, OUT = sys.argv[1:5]
sc = json.load(open(SCRIPT)); durs = json.load(open(DURS))
N = day_numbers(REPO, sc['date'])
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
fonts = {'Bold': FD + 'Boldonse-Regular.ttf', 'Out': FD + 'Outfit-Regular.ttf', 'OutB': FD + 'Outfit-Bold.ttf',
         'PlexI': FD + 'IBMPlexSerif-Italic.ttf', 'P2P': REPO + '/tools/sky-gen/PressStart2P-Regular.ttf'}
ff = ''.join("@font-face{font-family:%s;src:url(data:font/ttf;base64,%s)}" % (k, b64(v)) for k, v in fonts.items())
SLICES = REPO + '/the-zodiac/capricorn-seagoat-test-20261222/capricorn-seagoat-slices-20261222.png'
# shared promo lineup after every show (Vic, Dec 29, 2026): Sardonyx in the shop · The Metaphysical Dayplanner · The Zodiac
SARD = REPO + '/earthy-provisions/stones/sardonyx/spin/sardonyx-spin-sheet-20261229.webp'
ORB = REPO + '/promos/cards/promo-dayplanner-orb-20261229.jpg'
# Holo Chrome palette per planetary day (Sun..Sat), same as the January 2027 plan
DAYS = [
  dict(day='SUN', ruler='SUN', stops=['#fff0b8', '#ffd6f1', '#ffe7c2', '#fffbe8'], blobs=['#ffd84a', '#ffb3d9', '#ffcf8a'], acc='#b77c00'),
  dict(day='MON', ruler='MOON', stops=['#eef3fb', '#dfe6f2', '#f3eefe', '#ffffff'], blobs=['#c9d6ea', '#e3d9ff', '#d6eef7'], acc='#5d6b86'),
  dict(day='TUE', ruler='MARS', stops=['#ffd3d3', '#ffd6f1', '#ffe4d6', '#fff4ea'], blobs=['#ff8a8a', '#ffb3d9', '#ffc1a1'], acc='#c8333b'),
  dict(day='WED', ruler='MERCURY', stops=['#ffe2c2', '#fff0c4', '#ffd6e6', '#fff8ec'], blobs=['#ffb066', '#ffe08a', '#ffb3cf'], acc='#c8620f'),
  dict(day='THU', ruler='JUPITER', stops=['#cfe6ff', '#d8d0ff', '#bff3ff', '#eef8ff'], blobs=['#7fb8ff', '#b9a8ff', '#8ae8ff'], acc='#2a68c8'),
  dict(day='FRI', ruler='VENUS', stops=['#ccffe6', '#ffd6f1', '#bff3ff', '#fff4d6'], blobs=['#7dffc0', '#ffb3e6', '#9ff0ff'], acc='#16935f'),
  dict(day='SAT', ruler='SATURN', stops=['#d9d3ff', '#c9ccff', '#ead9ff', '#f5f2ff'], blobs=['#9d8cff', '#b7a3ff', '#c9b8ff'], acc='#4d40c0'),
]
wd = (datetime.date.fromisoformat(sc['date']).weekday() + 1) % 7
# scene timings: voice starts 0.2 s into each scene; scene = voice + 0.6 s (min 3 s); promo fills to 59 s
S, t = [], 0.0
for s in sc['scenes']:
    if s['id'] == 'promo': continue
    ln = max(3.0, round(durs.get(s['id'], 0) + 0.6, 2)); S.append(dict(n=s['id'], s=round(t, 2), e=round(t + ln, 2))); t += ln
S.append(dict(n='promo', s=round(t, 2), e=59.0))
assert 59.0 - t >= 5.0, 'voice too long for 59 s: %.1f s' % t
cfg = dict(d=DAYS[wd], N=N, scr=sc['screen'], S=S)
html = r'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Daily Numerology · Day %DAY% Short</title>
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
.chip{display:inline-block;width:104px;height:124px;border-radius:30px;background:rgba(255,255,255,.62);border:2.5px solid rgba(255,255,255,.95);box-shadow:0 10px 26px rgba(90,79,138,.18);font:700 74px/124px OutB;text-align:center;color:#2a2540}
canvas{image-rendering:pixelated}
</style></head><body><div id="stage">
<div id="bg" class="abs"></div><div id="field" class="abs"></div><div id="pops" class="abs"></div>
<div id="scenes" class="abs" style="inset:0"></div>
<div class="abs lab" style="left:70px;top:92px;font-size:24px" id="top"></div>
<div class="abs" id="prog" style="right:70px;top:80px"></div>
<div class="abs lab" style="left:0;right:0;bottom:70px;text-align:center;font-size:22px" id="foot">CHOOSE YOUR DESTINY</div>
</div>
<script>
const CFG = %CFG%, D = CFG.d, N = CFG.N, SCR = CFG.scr, S = CFG.S;
const SLICES = 'data:image/png;base64,%SLICES%';
const SARD = 'data:image/webp;base64,%SARD%';
const ORB = 'data:image/jpeg;base64,%ORB%';
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const k = (t, s, d) => ease(clamp((t - s) / d, 0, 1));
const RNG = seed => { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); };
const pad = n => String(n).padStart(2, '0');
$('bg').style.background = `linear-gradient(160deg,${D.stops[0]} 0%,${D.stops[1]} 35%,${D.stops[2]} 70%,${D.stops[3]} 100%)`;
const BL = [[-200, 100, 0], [500, 700, 1], [-100, 1300, 2]];
$('bg').innerHTML = BL.map(([x, y, c], i) => `<div class="blob" id="b${i}" style="left:${x}px;top:${y}px;background:${D.blobs[c]}"></div>`).join('');
// Wired background, recoloured: panning number field + grid, flower of life
(() => { const R = RNG(7), c = [N.codes[0].code, N.codes[1].code, String(N.date_sum), '11', '2027', String(N.codes[0].sum), String(N.codes[1].sum), '1 1 2 0 2 7', '7 · 8 · 4'];
  const f = $('field'); f.style.background = 'repeating-linear-gradient(0deg, rgba(255,255,255,.35) 0 2px, transparent 2px 64px), repeating-linear-gradient(90deg, rgba(255,255,255,.35) 0 2px, transparent 2px 64px)';
  for (let i = 0; i < 60; i++) { const d = document.createElement('div'); d.className = 'num'; d.textContent = c[i % c.length];
    d.style.cssText += `left:${Math.floor(R() * 2500)}px;top:${Math.floor(R() * 3700)}px;font-size:${30 + Math.floor(R() * 40)}px`; f.appendChild(d); }
  const pts = [[550, 550]]; for (let q = 0; q < 6; q++) { const a = q * Math.PI / 3; pts.push([550 + 150 * Math.cos(a), 550 + 150 * Math.sin(a)]); }
  for (let q = 0; q < 6; q++) { const a = q * Math.PI / 3 + Math.PI / 6; pts.push([550 + 259.8 * Math.cos(a), 550 + 259.8 * Math.sin(a)]); }
  f.insertAdjacentHTML('beforeend', `<svg id="fol" width="1100" height="1100" viewBox="0 0 1100 1100" style="position:absolute;left:900px;top:1200px;opacity:.55" fill="none" stroke="#ffffff" stroke-width="3">${pts.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="150"/>`).join('')}<circle cx="550" cy="550" r="450"/><circle cx="550" cy="550" r="470"/></svg>`); })();
const AFF = ['I am guided', 'I choose', 'doors open for me', 'my intuition is clear', 'I am aligned', 'abundance finds me', 'I trust the signs', 'my destiny is mine', 'I see clearly', 'I am becoming', 'the numbers line up', 'luck follows me', 'today responds to me', 'I attract what I am', 'I am safe to expand', 'I know', 'it is already done', 'I am the signal'];
function pops(t) { const step = .62, life = 2.1; let h = '';
  for (let i = Math.max(0, Math.floor((t - life) / step)); i * step <= t; i++) { const u = t - i * step; if (u < 0 || u > life) continue; const R = RNG(1000 + i * 31);
    const x = 40 + R() * 700, y = 220 + R() * 1550, sz = 44 + R() * 40, rot = (R() - .5) * 8, dx = (R() - .5) * 90;
    const op = (u < .18 ? u / .18 : u > life - .5 ? (life - u) / .5 : 1) * (.16 + R() * .12), gl = u < .16 ? Math.round((R() - .5) * 30) : 0;
    const sh = u < .25 ? `8px 0 rgba(255,90,200,.7),-8px 0 rgba(60,200,255,.8)` : `0 0 18px rgba(255,255,255,.9)`;
    h += `<div class="abs" style="left:${x + gl + dx * u / life}px;top:${y}px;font:italic ${sz}px PlexI;opacity:${op};transform:rotate(${rot}deg);white-space:nowrap;color:#2a2540;text-shadow:${sh}">${AFF[(i * 7) % AFF.length]}</div>`; }
  $('pops').innerHTML = h; }
// spinning pixel sea-goat (The Zodiac cross-promo)
const GOAT = { img: null, n: 66, w: 88, ready: false };
let LOADS = 0; const loaded = () => { if (++LOADS === 3) window.__ready = true; };
(() => { const im = new Image(); im.onload = () => { GOAT.img = im; GOAT.ready = true; loaded(); }; im.src = SLICES; })();
[SARD, ORB].forEach(src => { const im = new Image(); im.onload = loaded; im.src = src; });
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
const DUR = 59.0;
const words = (t, s, txt, gap = .09) => txt.split(' ').map((w, i) => { const q = k(t, s + i * gap, .35); return `<span style="display:inline-block;opacity:${q};transform:translateY(${(1 - q) * 30}px)">${w}</span>`; }).join(' ');
const panelIn = (u, at) => `opacity:${k(u, at, .5)};transform:translateY(${(1 - k(u, at, .5)) * 40}px)`;
function codeScene(t, u, c, which) {
  const ds = c.code.split(''), step = .3, t0 = .5, fs = ds.length > 7 ? 92 : 112, gap = ds.length > 7 ? 104 : 128;
  const shown = clamp(Math.floor((u - t0) / step) + 1, 0, ds.length), run = ds.slice(0, shown).reduce((a, b) => a + (+b), 0);
  const done = t0 + ds.length * step, x0 = (1080 - gap * ds.length) / 2;
  const shine = `background-position:0 ${Math.sin(t * 1.3) * 18}px`;
  return `<div class="abs lab" style="left:0;right:0;top:250px;text-align:center">TODAY'S ${which} CODE</div>
    ${ds.map((d, i) => `<div class="abs" style="left:${x0 + i * gap}px;top:340px;width:${gap}px;text-align:center;font:700 ${fs}px OutB;color:${i < shown ? '#2a2540' : 'rgba(42,37,64,.15)'};transform:translateY(${i < shown ? 0 : 20}px)">${d}</div>`).join('')}
    <div class="abs" style="left:0;right:0;top:530px;text-align:center"><span class="pill light" style="font-size:36px">running total · <b style="color:${D.acc};min-width:60px;display:inline-block">${run}</b></span></div>
    <div class="abs" style="left:0;right:0;top:625px;text-align:center;font:700 80px OutB;opacity:${k(u, done, .4)}">${c.chain.join('  →  ')}</div>
    <div class="abs chrome" style="left:0;right:0;top:790px;text-align:center;font-size:330px;${shine};opacity:${k(u, done + .5, .5)}">${c.root}</div>
    <div class="glass" style="left:70px;right:70px;top:1300px;padding:44px 52px;${panelIn(u, done + .9)}">
      <div style="font:700 70px OutB">${c.root} · ${c.word}</div><div style="font:400 42px Out;color:#4a4468;margin-top:10px">${c.keys}</div></div>`;
}
function scene(t) {
  const c = S.find(q => t >= q.s && t < q.e) || S[S.length - 1], u = t - c.s, len = c.e - c.s;
  const o = Math.min(k(u, 0, .25), 1 - k(u, len - .35, .35));
  const shine = `background-position:0 ${Math.sin(t * 1.3) * 18}px`;
  let h = '';
  if (c.n === 'hook') {
    h = `<div class="abs" style="left:80px;top:600px"><span class="pill dark" style="font-size:26px;padding:12px 26px">✧ day ${pad(N.day)} · daily numerology</span></div>
      <div class="abs" style="left:80px;right:90px;top:700px;font:700 96px/1.16 OutB;color:#2a2540">${words(t, c.s + .2, SCR.hook, .14)}</div>`;
  } else if (c.n === 'date') {
    const dd = N.date_digits, t0 = 2.6, st = .38;
    h = `<div class="abs chrome" style="left:70px;top:250px;font-size:170px;${shine}">${N.month_name} ${pad(N.day)}</div>
      <div class="abs" style="left:76px;top:530px;display:flex;gap:14px;align-items:center">${dd.map((d, i) => `${i ? `<span style="font:700 46px OutB;color:#5a4f8a;opacity:${k(u, t0 + i * st, .3)}">+</span>` : ''}<span class="chip" style="opacity:${k(u, t0 + i * st, .3)};transform:translateY(${(1 - k(u, t0 + i * st, .3)) * 30}px)">${d}</span>`).join('')}</div>
      <div class="abs" style="left:80px;top:830px;font:700 110px OutB;opacity:${k(u, t0 + dd.length * st + .3, .4)}">= ${N.date_sum} →</div>
      <div class="abs chrome" style="left:600px;top:705px;font-size:330px;${shine};opacity:${k(u, t0 + dd.length * st + .9, .5)}">${N.universal_day}</div>
      <div class="glass" style="left:70px;right:70px;top:1180px;padding:44px 52px;${panelIn(u, t0 + dd.length * st + 1.6)}">
        <div style="font:700 70px OutB">${N.universal_day} · ${N.day_word}</div><div style="font:400 42px Out;color:#4a4468;margin-top:10px">${N.day_keys}</div></div>
      <div class="abs" style="left:70px;top:1500px;${panelIn(u, t0 + dd.length * st + 2.4)}"><span class="pill dark" style="font-size:30px">2027 = ${N.universal_year} · master year of ${N.year_word.toLowerCase()}</span></div>`;
  } else if (c.n === 'code1') { h = codeScene(t, u, N.codes[0], 'FIRST');
  } else if (c.n === 'code2') { h = codeScene(t, u, N.codes[1], 'SECOND');
  } else if (c.n === 'read') {
    h = `<div class="abs" style="left:0;right:0;top:250px;display:flex;justify-content:center;gap:40px">${[[N.universal_day, 'THE DAY'], [N.codes[0].root, 'CODE 1'], [N.codes[1].root, 'CODE 2']].map(([n, l], i) => `<div style="text-align:center;opacity:${k(u, .1 + i * .25, .4)};transform:translateY(${(1 - k(u, .1 + i * .25, .4)) * 30}px)"><div class="glass" style="position:relative;width:250px;height:250px;border-radius:50%;display:flex;align-items:center;justify-content:center"><span class="chrome" style="font-size:150px;line-height:1;${shine}">${n}</span></div><div class="lab" style="margin-top:22px;font-size:24px">${l}</div></div>`).join('')}</div>
      <div class="glass" style="left:70px;right:70px;top:700px;padding:56px 56px 64px">
        <div class="lab">TODAY'S READING</div>
        <div style="font:700 74px/1.2 OutB;margin-top:26px">${words(t, c.s + .3, SCR.read_big, .12)}</div>
        <div style="font:400 50px/1.35 Out;color:#4a4468;margin-top:34px;opacity:${k(u, 2.0, .6)}">${SCR.read_line}</div></div>
      <div class="abs" style="left:90px;right:90px;top:1360px;opacity:${k(u, 2.6, .6)}"><div class="lab" style="font-size:22px">${SCR.book_label}</div>
        <div style="font:italic 46px/1.35 PlexI;color:#2a2540;margin-top:16px">“${SCR.book_line}”</div></div>`;
  } else if (c.n === 'exercise') {
    const pulse = .5 + .5 * Math.sin(t * 5), anc = SCR.anchor || 'the sole of your right foot';
    const ring = `<svg class="abs" style="left:340px;top:330px" width="400" height="400" viewBox="0 0 40 40">
        <defs><linearGradient id="ch2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#9aa3c7"/><stop offset=".52" stop-color="#ffffff"/><stop offset="1" stop-color="#6f789e"/></linearGradient></defs>
        <circle cx="20" cy="20" r="17" fill="none" stroke="url(#ch2)" stroke-width="3"/><circle cx="20" cy="20" r="11" fill="none" stroke="url(#ch2)" stroke-width="2.4"/>
        <circle cx="20" cy="20" r="${2.2 + pulse}" fill="${D.acc}"/><circle cx="20" cy="20" r="${4 + pulse * 12}" fill="none" stroke="${D.acc}" stroke-width=".7" opacity="${1 - pulse}"/></svg>
      <div class="abs" style="left:80px;right:80px;top:745px;text-align:center;font:700 40px OutB;color:${D.acc};opacity:${k(u, .6, .4)}">anchor · ${anc}</div>`;
    if (!/foot/i.test(anc)) { h = `<div class="abs lab" style="left:80px;top:250px">TODAY'S CONCENTRATION EXERCISE</div>` + ring; } else
    h = `<div class="abs lab" style="left:80px;top:250px">TODAY'S CONCENTRATION EXERCISE</div>
      <svg class="abs" style="left:380px;top:320px" width="300" height="430" viewBox="0 0 32 46">
        <defs><linearGradient id="ch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#9aa3c7"/><stop offset=".52" stop-color="#ffffff"/><stop offset="1" stop-color="#6f789e"/></linearGradient></defs>
        <g fill="url(#ch)" stroke="rgba(60,50,110,.55)" stroke-width=".35"><ellipse cx="14.5" cy="38" rx="6.2" ry="6.8"/><ellipse cx="15.5" cy="20" rx="9" ry="8"/>
        <path d="M 9.5 22 Q 8.8 31 9.2 36 L 20 37 Q 19.5 30 22.5 23 Z"/>
        <ellipse cx="9.2" cy="7.8" rx="3.1" ry="3.8"/><ellipse cx="14.6" cy="6.2" rx="2.1" ry="2.6"/><ellipse cx="18.8" cy="7" rx="1.9" ry="2.3"/>
        <ellipse cx="22.4" cy="8.9" rx="1.7" ry="2.0"/><ellipse cx="25.2" cy="11.6" rx="1.5" ry="1.7"/></g>
        <circle cx="14.5" cy="38" r="${1.6 + pulse * .8}" fill="${D.acc}"/><circle cx="14.5" cy="38" r="${3 + pulse * 8}" fill="none" stroke="${D.acc}" stroke-width=".6" opacity="${1 - pulse}"/>
      </svg>
      <div class="abs" style="left:690px;top:700px;font:700 30px OutB;color:${D.acc};opacity:${k(u, .6, .4)}">← anchor point</div>`;
    h += `${SCR.exercise.map((s, i) => `<div class="glass" style="left:70px;right:70px;top:${860 + i * 230}px;padding:34px 40px;display:flex;align-items:center;gap:30px;${panelIn(u, .8 + i * 2.2)}">
        <div style="flex:none;width:84px;height:84px;border-radius:50%;background:#2a2540;color:#fff;font:700 44px/84px OutB;text-align:center">${i + 1}</div>
        <div style="font:700 48px/1.2 OutB">${s}</div></div>`).join('')}
      <div class="abs" style="left:0;right:0;top:1580px;text-align:center;font:700 40px OutB;letter-spacing:.1em;color:#5a4f8a;opacity:${k(u, 6.0, .5)}">${N.codes[0].code} · ${N.codes[1].code}</div>`;
  } else if (c.n === 'sign') {
    h = `<div class="abs chrome" style="left:40px;right:40px;top:560px;text-align:center;font-size:120px;line-height:1.5;${shine}">${SCR.sign}</div>
      <div class="abs" style="left:0;right:0;top:1130px;display:flex;justify-content:center;gap:22px;opacity:${k(u, .4, .4)}"><span class="pill dark">new numbers daily ✦</span><span class="pill light">chooseyourdestiny.us</span></div>`;
  } else if (c.n === 'promo') {
    // three cards, the same after every show: Sardonyx · The Metaphysical Dayplanner · The Zodiac
    const len = c.e - c.s, part = len / 3, q = Math.min(2, Math.floor(u / part)), v = u - q * part;
    h = `<div class="abs" style="left:0;right:0;top:250px;text-align:center"><span class="pill light" style="font-size:26px">✧ also on Choose Your Destiny</span></div>
      <div class="glass" style="left:60px;right:60px;top:370px;height:1260px;background:rgba(8,12,18,.78);border-color:rgba(255,255,255,.55)"></div>`;
    if (q === 0) h += `<div class="abs chrome" style="left:0;right:0;top:420px;text-align:center;font-size:96px;opacity:${k(v, .05, .3)}">SARDONYX</div>
      <div class="abs" style="left:0;right:0;top:590px;text-align:center;font:30px P2P;color:#7fffff;opacity:${k(v, .15, .3)}">IN THE SHOP NOW</div>
      <div id="sst" class="abs" style="left:250px;top:660px;width:580px;height:580px;background:url(${SARD}) 0 0/4640px 3480px no-repeat;opacity:${k(v, .05, .3)}"></div>
      <div class="abs" style="left:0;right:0;top:1290px;text-align:center;font:700 64px OutB;color:#fff;opacity:${k(v, .25, .3)}">$24.99 · tumbled sardonyx</div>`;
    else if (q === 1) h += `<div class="abs chrome" style="left:0;right:0;top:420px;text-align:center;font-size:66px;line-height:1.35;opacity:${k(v, .05, .3)}">THE METAPHYSICAL<br>DAYPLANNER</div>
      <img class="abs" src="${ORB}" style="left:90px;top:720px;width:900px;border-radius:28px;border:4px solid #fff;opacity:${k(v, .15, .3)}">
      <div class="abs" style="left:0;right:0;top:1250px;text-align:center;font:700 60px OutB;color:#fff;opacity:${k(v, .25, .3)}">$3.33 a month · members</div>
      <div class="abs" style="left:0;right:0;top:1350px;text-align:center;font:400 40px Out;color:#cfd3e6;opacity:${k(v, .35, .3)}">codes · the loop · the oracle orb · check-ins</div>`;
    else h += `<div class="abs" style="left:0;right:0;top:440px;text-align:center;font:44px P2P;color:#dbd9d1;opacity:${k(v, .05, .3)}">THE ZODIAC</div>
      <div class="abs" style="left:0;right:0;top:520px;text-align:center;font:26px P2P;color:#8a96aa;opacity:${k(v, .15, .3)}">EVERY SIGN · INTERACTIVE · FREE</div>
      <canvas id="gc" class="abs" style="left:${(1080 - 132 * 6) / 2}px;top:560px;width:${132 * 6}px;height:${166 * 6}px;opacity:${k(v, .05, .3)}" width="132" height="166"></canvas>
      <div class="abs" style="left:0;right:0;top:1500px;text-align:center;font:26px P2P;color:#dbd9d1;opacity:${k(v, .3, .3)}">NEW EPISODE DAILY · 6 PM ET</div>`;
    h += `<div class="abs" style="left:0;right:0;top:1680px;text-align:center"><span class="pill dark">chooseyourdestiny.us</span></div>`;
  }
  const sc = $('scenes'); sc.innerHTML = h; sc.style.opacity = c.n === 'promo' && t > DUR - .4 ? 1 : o;
  if (c.n === 'promo' && $('sst')) { const f = Math.floor(t * 16) % 48; $('sst').style.backgroundPosition = (-(f % 8) * 580) + 'px ' + (-Math.floor(f / 8) * 580) + 'px'; }
  if (c.n === 'promo' && GOAT.ready && $('gc')) { const g = $('gc').getContext('2d'); g.clearRect(0, 0, 132, 166); g.drawImage(goat(t * 0.75 + 0.6), 0, 0); }
  $('pops').style.opacity = c.n === 'promo' ? 0 : 1;
}
function chrome(t) {
  BL.forEach(([x, y], i) => { const el = $('b' + i); el.style.transform = `translate(${Math.sin(t * .35 + i * 2) * 120}px, ${Math.cos(t * .28 + i) * 90}px)`; });
  $('field').style.transform = `translate(${-t * 22}px, ${-t * 13}px)`; const fol = document.getElementById('fol'); if (fol) fol.style.transform = `rotate(${t * 4}deg)`;
  $('top').innerHTML = 'DAILY NUMEROLOGY ✧ 2027';
  $('prog').innerHTML = `<span class="pill light" style="font-size:22px;padding:10px 22px">${N.month_name} ${pad(N.day)} · ${D.day} · ${D.ruler}</span>`;
}
function seek(t) { t = clamp(t, 0, DUR - 1e-3); chrome(t); pops(t); scene(t); }
// cover: one composed card (9x16)
function cover() {
  chrome(6); $('pops').innerHTML = ''; const sh = 'background-position:0 6px';
  $('scenes').style.opacity = 1;
  $('scenes').innerHTML = `<div class="abs" style="left:0;right:0;top:300px;text-align:center"><span class="pill dark" style="font-size:30px">✧ daily numerology</span></div>
    <div class="abs chrome" style="left:0;right:0;top:420px;text-align:center;font-size:150px;${sh}">${N.month_name} ${pad(N.day)}</div>
    <div class="abs chrome" style="left:0;right:0;top:640px;text-align:center;font-size:520px;line-height:1.1;${sh}">${N.universal_day}</div>
    <div class="abs" style="left:0;right:0;top:1300px;display:flex;justify-content:center;gap:24px">${N.codes.map(c => `<span class="pill light" style="font-size:44px">code → ${c.root}</span>`).join('')}</div>
    <div class="glass" style="left:110px;right:110px;top:1460px;padding:34px 40px;text-align:center"><div style="font:700 56px OutB">${N.day_word} DAY</div><div style="font:400 36px Out;color:#4a4468;margin-top:8px">2027 · ${N.universal_year} year</div></div>`;
}
window.seek = seek; window.cover = cover; window.DUR = DUR; window.SCENES = S;
if (!/film/.test(location.hash)) { let t0 = null; const loop = ts => { if (t0 === null) t0 = ts; seek(((ts - t0) / 1000) % DUR); requestAnimationFrame(loop); }; requestAnimationFrame(loop); }
else seek(0);
</script></body></html>'''
html = html.replace('%FONTS%', ff).replace('%CFG%', json.dumps(cfg)).replace('%SLICES%', b64(SLICES)).replace('%SARD%', b64(SARD)).replace('%ORB%', b64(ORB)).replace('%DAY%', str(N['day']))
tmp = OUT + '.tmp'; open(tmp, 'w').write(html); os.replace(tmp, OUT)
print('ok', len(html) // 1024, 'KB', [(s['n'], s['s'], s['e']) for s in S])
