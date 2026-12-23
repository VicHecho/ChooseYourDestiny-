# Hack The Matrix · January 2027 format example (Day 1 Briefing), 2026-12-22.
# Week look rotates (week 1 = Phosphor); the colour follows the day's planetary ruler;
# the Wired background (panning code field, flower of life, affirmation pops) stays;
# the spinning pixel sea-goat replaces the spinning book as a cross-promo for The Zodiac.
# Usage: python3 build_htm2027_example_20261222.py <repo> <slices.png> <out.html> [weekday 0-6]
import sys, base64, json
REPO, SLICES, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
fonts = {'JBM': FD + 'JetBrainsMono-Regular.ttf', 'JBMB': FD + 'JetBrainsMono-Bold.ttf',
         'PlexI': FD + 'IBMPlexSerif-Italic.ttf', 'P2P': REPO + '/tools/sky-gen/PressStart2P-Regular.ttf'}
ff = ''.join("@font-face{font-family:%s;src:url(data:font/ttf;base64,%s)}" % (k, b64(v)) for k, v in fonts.items())
# day colours by planetary ruler (Sun..Sat): gold, silver, red, orange, blue, green, indigo
DAYCOL = [
  {'day': 'SUN', 'ruler': 'SUN', 'fg': '#ffd34a', 'dim': '#8a6a10'},
  {'day': 'MON', 'ruler': 'MOON', 'fg': '#e6eef8', 'dim': '#6f7a88'},
  {'day': 'TUE', 'ruler': 'MARS', 'fg': '#ff4a3c', 'dim': '#8a1d16'},
  {'day': 'WED', 'ruler': 'MERCURY', 'fg': '#ff9a2e', 'dim': '#8a4c0c'},
  {'day': 'THU', 'ruler': 'JUPITER', 'fg': '#4aa8ff', 'dim': '#164a8a'},
  {'day': 'FRI', 'ruler': 'VENUS', 'fg': '#39ff88', 'dim': '#137a3c'},
  {'day': 'SAT', 'ruler': 'SATURN', 'fg': '#9a8cff', 'dim': '#3e3480'},
]
WD = int(sys.argv[4]) if len(sys.argv) > 4 else 5   # Fri Jan 1, 2027 = Venus
cfg = dict(col=DAYCOL[WD], day=1, of=31, module='FOUNDATION', sub='THE ANCHORED POINT',
           codes=['1845421', '845132489'], date=['SUN','MON','TUE','WED','THU','FRI','SAT'][WD] + ' JAN 1 · ' + DAYCOL[WD]['ruler'])
html = r'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>HTM 2027 example · Day 1 Briefing</title>
<style>%FONTS%
html,body{margin:0;background:#000}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#020403;font-family:JBM,monospace;color:var(--fg)}
.abs{position:absolute}
#field{left:-700px;top:-900px;width:2600px;height:3800px}
.num{position:absolute;white-space:nowrap;letter-spacing:.18em;font-family:JBM}
#pops,#scan,#vig{inset:0}
#scan{background:repeating-linear-gradient(0deg,rgba(0,0,0,.28) 0 2px,transparent 2px 5px);mix-blend-mode:multiply;pointer-events:none}
#vig{background:radial-gradient(ellipse 80% 60% at 50% 48%,transparent 55%,rgba(0,0,0,.82) 100%);pointer-events:none}
.glow{text-shadow:0 0 6px var(--fg),0 0 22px var(--fg),0 0 50px var(--dim)}
.line{white-space:pre-wrap}
#top{left:70px;right:70px;top:92px;font-size:26px;letter-spacing:.22em;white-space:nowrap}
#bar{left:70px;right:70px;top:150px;height:10px;border:2px solid var(--dim)}
#barin{height:100%;background:var(--fg)}
canvas{image-rendering:pixelated}
</style></head><body><div id="stage">
<div id="field" class="abs"></div><div id="pops" class="abs"></div>
<div id="scenes" class="abs" style="inset:0"></div>
<div id="top" class="abs glow"></div><div id="bar" class="abs"><div id="barin"></div></div>
<div id="scan" class="abs"></div><div id="vig" class="abs"></div>
</div>
<script>
const CFG = %CFG%;
const SLICES = 'data:image/png;base64,%SLICES%';
const FG = CFG.col.fg, DIM = CFG.col.dim;
document.documentElement.style.setProperty('--fg', FG); document.documentElement.style.setProperty('--dim', DIM);
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const k = (t, s, d) => ease(clamp((t - s) / d, 0, 1));
const RNG = seed => { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); };
// ---- Wired background: panning code field + flower of life (recoloured to the day) ----
(() => { const R = RNG(7), c = ['1845421', '845132489', '318 798', '71931', '8888 888', '91 371 919', '5207 418', '1888 948', '814 418 719'];
  const f = $('field'); f.style.background = `repeating-linear-gradient(0deg, ${DIM}33 0 2px, transparent 2px 64px), repeating-linear-gradient(90deg, ${DIM}33 0 2px, transparent 2px 64px)`;
  for (let i = 0; i < 60; i++) { const d = document.createElement('div'); d.className = 'num'; d.textContent = c[i % c.length];
    d.style.cssText = `left:${Math.floor(R() * 2500)}px;top:${Math.floor(R() * 3700)}px;font-size:${30 + Math.floor(R() * 40)}px;color:${FG};opacity:.11`; f.appendChild(d); }
  const pts = [[550, 550]]; for (let q = 0; q < 6; q++) { const a = q * Math.PI / 3; pts.push([550 + 150 * Math.cos(a), 550 + 150 * Math.sin(a)]); }
  for (let q = 0; q < 6; q++) { const a = q * Math.PI / 3 + Math.PI / 6; pts.push([550 + 259.8 * Math.cos(a), 550 + 259.8 * Math.sin(a)]); }
  f.insertAdjacentHTML('beforeend', `<svg id="fol" width="1100" height="1100" viewBox="0 0 1100 1100" style="position:absolute;left:900px;top:1200px;opacity:.16" fill="none" stroke="${FG}" stroke-width="2">${pts.map(([x, y]) => `<circle cx="${x}" cy="${y}" r="150"/>`).join('')}<circle cx="550" cy="550" r="450"/><circle cx="550" cy="550" r="470"/></svg>`); })();
const AFF = ['I am guided', 'I choose', 'doors open for me', 'my intuition is clear', 'I am aligned', 'abundance finds me', 'I trust the signs', 'my destiny is mine', 'I see clearly', 'I am becoming', 'the code is working', 'luck follows me', 'today responds to me', 'I attract what I am', 'I am safe to expand', 'I know', 'it is already done', 'I am the signal'];
function pops(t) { const step = .62, life = 2.1; let h = '';
  for (let i = Math.max(0, Math.floor((t - life) / step)); i * step <= t; i++) { const u = t - i * step; if (u < 0 || u > life) continue; const R = RNG(1000 + i * 31);
    const x = 40 + R() * 700, y = 220 + R() * 1550, sz = 44 + R() * 40, rot = (R() - .5) * 8, dx = (R() - .5) * 90;
    const op = (u < .18 ? u / .18 : u > life - .5 ? (life - u) / .5 : 1) * (.12 + R() * .12), gl = u < .16 ? Math.round((R() - .5) * 30) : 0;
    const sh = u < .25 ? `8px 0 rgba(232,32,42,.8),-8px 0 rgba(95,168,255,.9)` : `0 0 18px ${DIM}`;
    h += `<div class="abs" style="left:${x + gl + dx * u / life}px;top:${y}px;font:italic ${sz}px PlexI;opacity:${op};transform:rotate(${rot}deg);white-space:nowrap;color:${FG};text-shadow:${sh}">${AFF[(i * 7) % AFF.length]}</div>`; }
  $('pops').innerHTML = h; }
// ---- spinning pixel sea-goat (sprite stack: rotate, squash, lift, outline once) ----
const GOAT = { img: null, n: 66, w: 88, ready: false };
(() => { const im = new Image(); im.onload = () => { GOAT.img = im; GOAT.ready = true; window.__ready = true; }; im.src = SLICES; })();
const art = document.createElement('canvas'); art.width = 132; art.height = 166; const ag = art.getContext('2d');
function goat(turn) {
  ag.setTransform(1, 0, 0, 1, 0, 0); ag.clearRect(0, 0, art.width, art.height); ag.imageSmoothingEnabled = false;
  const cx = art.width / 2, base = art.height - 50;
  for (let z = 0; z < GOAT.n; z++) { ag.setTransform(1, 0, 0, .72, cx, base - z); ag.rotate(turn);
    ag.drawImage(GOAT.img, z * GOAT.w, 0, GOAT.w, GOAT.w, -GOAT.w / 2, -GOAT.w / 2, GOAT.w, GOAT.w); }
  ag.setTransform(1, 0, 0, 1, 0, 0);
  const d = ag.getImageData(0, 0, art.width, art.height), p = d.data, W = art.width, H = art.height, a = new Uint8Array(W * H);
  for (let i = 0; i < W * H; i++) a[i] = p[i * 4 + 3] > 0 ? 1 : 0;
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (a[i]) { p[i * 4 + 3] = 255; continue; }
    if (a[i - 1] || a[i + 1] || a[i - W] || a[i + W] || a[i - W - 1] || a[i - W + 1] || a[i + W - 1] || a[i + W + 1]) { p[i * 4] = 6; p[i * 4 + 1] = 10; p[i * 4 + 2] = 14; p[i * 4 + 3] = 255; } }
  ag.putImageData(d, 0, 0); return art; }
// ---- scenes ----
const S = [
  { n: 'hook', s: 0, e: 3.4 }, { n: 'day', s: 3.4, e: 7.4 }, { n: 'brief', s: 7.4, e: 14.6 },
  { n: 'hack', s: 14.6, e: 23.2 }, { n: 'sign', s: 23.2, e: 26.0 }, { n: 'promo', s: 26.0, e: 34.0 }];
const DUR = 34.0;
const typed = (t, s, txt, cps = 26) => txt.slice(0, Math.max(0, Math.floor((t - s) * cps)));
const caret = t => (Math.floor(t * 3) % 2 ? '_' : ' ');
function scene(t) {
  const c = S.find(q => t >= q.s && t < q.e) || S[S.length - 1], u = t - c.s, len = c.e - c.s;
  const fadeOut = 1 - k(u, len - .35, .35), fadeIn = k(u, 0, .25), o = Math.min(fadeIn, fadeOut);
  let h = '';
  if (c.n === 'hook') {
    const q = 'What if your whole year stands on one point you haven\'t picked yet?';
    h = `<div class="abs glow line" style="left:80px;right:80px;top:700px;font:700 76px/1.22 JBMB">&gt; ${typed(t, .2, q, 30)}${caret(t)}</div>`;
  } else if (c.n === 'day') {
    h = `<div class="abs glow" style="left:0;right:0;top:560px;text-align:center;font:700 64px JBMB;letter-spacing:.2em;opacity:${k(u, 0, .4)}">DAY</div>
      <div class="abs glow" style="left:0;right:0;top:640px;text-align:center;font:700 300px/1 JBMB">${String(CFG.day).padStart(2, '0')}<span style="font-size:110px;color:${DIM}">/${CFG.of}</span></div>
      <div class="abs glow" style="left:0;right:0;top:1010px;text-align:center;font:700 64px JBMB;letter-spacing:.12em;opacity:${k(u, .5, .5)}">${CFG.module}</div>
      <div class="abs" style="left:0;right:0;top:1100px;text-align:center;font:400 40px JBM;letter-spacing:.2em;color:${DIM};opacity:${k(u, .8, .5)}">${CFG.sub}</div>
      <div class="abs glow" style="left:0;right:0;top:1250px;text-align:center;font:400 34px JBM;letter-spacing:.24em;opacity:${k(u, 1.2, .5)}">31-DAY CHALLENGE · START TODAY</div>`;
  } else if (c.n === 'brief') {
    h = `<div class="abs" style="left:80px;top:430px;font:400 34px JBM;letter-spacing:.24em;color:${DIM}">// MISSION BRIEF</div>
      <div class="abs glow line" style="left:80px;right:80px;top:510px;font:700 70px/1.25 JBMB">${typed(t, c.s + .3, 'FROM ONE ANCHORED POINT, YOU CAN CONSTRUCT ANY REALITY.', 22)}</div>
      <div class="abs glow line" style="left:80px;right:80px;top:1080px;font:400 50px/1.35 JBM;opacity:${k(u, 3.4, .6)}">You build from the ground up.\nLiterally.</div>`;
  } else if (c.n === 'hack') {
    const steps = ['FOCUS ON THE SOLE OF YOUR RIGHT FOOT', 'SEE YOUR RESULT IN YOUR MIND\'S EYE', 'RUN IT AS MANY TIMES AS YOU LIKE TODAY'];
    const pulse = .5 + .5 * Math.sin(t * 5);
    h = `<div class="abs" style="left:80px;top:300px;font:400 34px JBM;letter-spacing:.24em;color:${DIM}">// QUICK EXECUTE</div>
      <svg class="abs" style="left:380px;top:380px" width="320" height="460" viewBox="0 0 32 46">
        <g fill="${DIM}"><ellipse cx="14.5" cy="38" rx="6.2" ry="6.8"/><ellipse cx="15.5" cy="20" rx="9" ry="8"/>
        <path d="M 9.5 22 Q 8.8 31 9.2 36 L 20 37 Q 19.5 30 22.5 23 Z"/>
        <ellipse cx="9.2" cy="7.8" rx="3.1" ry="3.8"/><ellipse cx="14.6" cy="6.2" rx="2.1" ry="2.6"/><ellipse cx="18.8" cy="7" rx="1.9" ry="2.3"/>
        <ellipse cx="22.4" cy="8.9" rx="1.7" ry="2.0"/><ellipse cx="25.2" cy="11.6" rx="1.5" ry="1.7"/></g>
        <circle cx="14.5" cy="38" r="${1.6 + pulse * .8}" fill="${FG}"/><circle cx="14.5" cy="38" r="${3 + pulse * 8}" fill="none" stroke="${FG}" stroke-width=".5" opacity="${1 - pulse}"/>
      </svg>
      <div class="abs" style="left:690px;top:760px;font:400 30px JBM;color:${FG};opacity:${k(u, .6, .4)}">← ANCHOR POINT</div>
      ${steps.map((s, i) => `<div class="abs glow line" style="left:80px;right:80px;top:${930 + i * 190}px;font:700 52px/1.2 JBMB;opacity:${k(u, 1 + i * 1.6, .5)};transform:translateX(${(1 - k(u, 1 + i * 1.6, .5)) * -40}px)"><span style="color:${DIM}">${i + 1} </span>${s}</div>`).join('')}`;
  } else if (c.n === 'sign') {
    h = `<div class="abs glow" style="left:0;right:0;top:760px;text-align:center;font:700 92px/1.15 JBMB">BREAK THE<br>CYCLE TODAY.</div>
      <div class="abs line" style="left:110px;right:110px;top:1100px;text-align:center;font:400 38px/1.4 JBM;color:${FG};opacity:${k(u, .6, .5)}">Run it in The Metaphysical Dayplanner,\nHack The Matrix web app</div>`;
  } else if (c.n === 'promo') {
    h = `<div class="abs" style="left:0;right:0;top:300px;text-align:center;font:24px P2P;letter-spacing:.1em;color:#7dc8c8;opacity:${k(u, 0, .4)}">ALSO ON CHOOSE YOUR DESTINY</div>
      <div class="abs" style="left:0;right:0;top:370px;text-align:center;font:44px P2P;color:#dbd9d1;opacity:${k(u, .2, .4)}">THE ZODIAC</div>
      <div class="abs" style="left:0;right:0;top:450px;text-align:center;font:26px P2P;color:#8a96aa;opacity:${k(u, .4, .4)}">CAPRICORN · THE SEA-GOAT</div>
      <canvas id="gc" class="abs" style="left:${(1080 - 132 * 7) / 2}px;top:500px;width:${132 * 7}px;height:${166 * 7}px;opacity:${k(u, .1, .4)}" width="132" height="166"></canvas>
      <div class="abs" style="left:0;right:0;top:1640px;text-align:center;font:26px P2P;color:#dbd9d1;opacity:${k(u, .8, .4)}">NEW EPISODE DAILY · 6 PM ET</div>
      <div class="abs" style="left:0;right:0;top:1700px;text-align:center;font:22px P2P;color:#7dc8c8;opacity:${k(u, 1, .4)}">CHOOSEYOURDESTINY.US</div>`;
  }
  const sc = $('scenes'); sc.innerHTML = h; sc.style.opacity = o;
  if (c.n === 'promo' && GOAT.ready) { const g = $('gc').getContext('2d'); g.clearRect(0, 0, 132, 166); g.drawImage(goat(t * 0.75 + 0.6), 0, 0); }
  const isPromo = c.n === 'promo';
  $('field').style.opacity = isPromo ? 0.35 : 1; $('pops').style.opacity = isPromo ? 0 : 1;
  $('scan').style.opacity = isPromo ? .5 : 1;
}
function seek(t) {
  t = clamp(t, 0, DUR - 1e-3);
  $('field').style.transform = `translate(${-t * 22}px, ${-t * 13}px)`; const fol = document.getElementById('fol'); if (fol) fol.style.transform = `rotate(${t * 4}deg)`;
  pops(t);
  $('top').innerHTML = `HACK_THE_MATRIX // DAY ${String(CFG.day).padStart(2, '0')}/${CFG.of} · ${CFG.date}`;
  $('barin').style.width = (100 * CFG.day / CFG.of) + '%';
  const flick = .94 + .06 * Math.sin(t * 61.0) * Math.sin(t * 7.3);
  $('stage').style.filter = `brightness(${flick})`;
  scene(t);
}
window.seek = seek; window.DUR = DUR;
if (!/film/.test(location.hash)) { let t0 = null; const loop = ts => { if (t0 === null) t0 = ts; seek(((ts - t0) / 1000) % DUR); requestAnimationFrame(loop); }; requestAnimationFrame(loop); }
else seek(0);
</script></body></html>'''
html = html.replace('%FONTS%', ff).replace('%CFG%', json.dumps(cfg)).replace('%SLICES%', b64(SLICES))
open(OUT, 'w').write(html)
print('ok', len(html) // 1024, 'KB')
