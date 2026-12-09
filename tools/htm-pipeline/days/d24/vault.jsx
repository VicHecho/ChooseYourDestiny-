// code 01: fluid form; a shape that gains one more side with each digit, from a triangle until it flows into a circle
const WY = 640;
function Scan() {
  const { T } = useComposition(); const [s, e] = S('Growth');
  const code = D3.num, start = s + 1.4, step = 0.6, n = digitsIn(T, start, step, code.length), lock = n >= code.length && T > start + step * code.length;
  const sides = 3 + n * 2, R = 250, rot = (T - s) * 15;
  const pts = Array.from({ length: lock ? 72 : sides }, (_, k) => { const a = (k / (lock ? 72 : sides) * 360 - 90 + rot) * Math.PI / 180; return (540 + R * Math.cos(a)).toFixed(1) + ',' + (WY + R * Math.sin(a)).toFixed(1); }).join(' ');
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: ROOM }}>
    <div style={{ position: 'absolute', inset: 0, background: GRIDBG }}></div>
    <Stars T={T} n={50} o={0.4} />
    <div style={{ ...label, position: 'absolute', top: 140, left: 0, right: 0 }}>{typed(T, s + 0.2, 'code 01 · fluid form', 18)}<Caret T={T} /></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: w9(T, s + 0.4, 0.4) * out(T, e, 0.4), filter: 'drop-shadow(0 0 12px #1238ff)' }}>
      <polygon points={pts} fill={lock ? 'rgba(125,255,196,.15)' : 'rgba(3,10,58,.85)'} stroke={lock ? '#7dffc4' : '#ffffff'} strokeWidth="7" strokeLinejoin="round" />
      <circle cx={540} cy={WY} r={18 + 6 * Math.sin(T * 4)} fill="#ffffff" />
    </svg>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1110, display: 'flex', justifyContent: 'center', font: '400 40px/1 ' + W9.type, letterSpacing: '0.14em', color: lock ? ICE : W9.glow, opacity: w9(T, s + 0.8, 0.3) * out(T, e, 0.4) }}>{lock ? 'form · fluid' : 'sides ' + sides + ' · ' + n + ' / ' + code.length}</div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1200, display: 'flex', justifyContent: 'center', opacity: w9(T, s + 0.4, 0.4) * out(T, e, 0.4) }}>
      <Keypad code={code} start={start} step={step} size={110} gap={14} disp={48} />
    </div>
  </div></Shot>;
}

function Immerse() {
  const { T } = useComposition(); const [s, e] = S('Focus');
  const curl = w9(T, s + 0.2, 2.2), push = w9(T, s + 3.4, e - s - 3.4, Easing.easeInCubic);
  const lines = ['two gates, two codes', 'fluid form', 'and creative essence'];
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: ROOM }}>
    <div style={{ position: 'absolute', inset: 0, transformOrigin: '540px ' + WY + 'px', transform: 'scale(' + (1 + push * 8) + ')' }}>
      <div style={{ position: 'absolute', inset: 0, background: GRIDBG }}></div>
      <Stars T={T} n={50} o={0.4} />
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: 'drop-shadow(0 0 12px #1238ff)' }}>
        {[0, 1, 2].map(i => { const r = lerp(230, 90 + i * 60, curl) + 6 * Math.sin(-T * 4 + i); return <circle key={i} cx={540} cy={WY} r={r} fill="none" stroke={i === 1 ? ICE : W9.glow} strokeWidth={i === 1 ? 6 : 3} strokeDasharray={i === 1 ? 'none' : '18 14'} transform={'rotate(' + (-T * 40 * (i + 1)) + ' 540 ' + WY + ')'} opacity={i === 2 ? 1 : curl} />; })}
      </svg>
      <div style={{ position: 'absolute', left: 390, top: WY - 150, width: 300, height: 300, borderRadius: '50%', background: 'radial-gradient(circle,#ffffff,rgba(207,232,255,.6) 35%,transparent 70%)', opacity: curl, transform: 'scale(' + (0.5 + 0.4 * curl + 0.05 * Math.sin(T * 4)) + ')' }}></div>
    </div>
    <Col top={1120} gap={18} style={{ opacity: out(T, s + 3.4) }}>
      {lines.map((l, i) => <Glow key={l} size={46} style={{ color: ICE, opacity: w9(T, s + 0.4 + i * 0.9, 0.2) }}>{typed(T, s + 0.4 + i * 0.9, l, 24)}</Glow>)}
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.mint, opacity: push * push }}></div>
  </div></Shot>;
}

function Through() {
  const { T } = useComposition(); const [s, e] = S('Through'); const t = T - s, N = 14;
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: '#01020c', opacity: out(T, e, 0.5) }}>
    <Stars T={T} n={90} o={0.7} />
    {Array.from({ length: N }, (_, i) => {
      const z = ((i / N) + t * 0.5) % 1, sc = 0.04 + Math.pow(z, 3) * 5, op = z < 0.12 ? z / 0.12 : 1 - clamp((z - 0.8) / 0.2);
      return <div key={i} style={{ position: 'absolute', left: W / 2 - 400, top: 900 - 400, width: 800, height: 800, borderRadius: '50%', border: (i % 3 ? 4 : 10) + 'px solid ' + (i % 3 ? HTM.g : HTM.mint), boxShadow: '0 0 40px rgba(95,168,255,.6),inset 0 0 40px rgba(95,168,255,.4)', transform: 'scale(' + sc + ')', opacity: op }}></div>;
    })}
    <div style={{ position: 'absolute', left: W / 2 - 160, top: 740, width: 320, height: 320, borderRadius: '50%', background: 'radial-gradient(circle,#ffffff,rgba(207,232,255,.6) 40%,transparent 70%)' }}></div>
    {[[220, 1, 'transmute'], [1500, -1, 'love']].map(([y, d, w], i) => <div key={i} style={{ position: 'absolute', top: y, left: d > 0 ? -700 + t * 380 : 900 - t * 380 }}><Smear n={4} dx={-28 * d}><Glow size={120} style={{ whiteSpace: 'nowrap' }}>{w}</Glow></Smear></div>)}
    <div style={{ position: 'absolute', inset: 0, background: HTM.mint, opacity: 1 - MOTION.draw(T, s, 0.7) }}></div>
  </div></Shot>;
}

// code 02: creative essence; each digit sends one more stream of light from a figure into a crystal, which fills facet by facet
function HarmonyStage() {
  const { T, CUES } = useComposition(); const s = CUES.Network, w = CUES.Light, e = CUES.Wallpaper;
  const code = D3.sec, start = s + 1.2, step = 0.55, n = digitsIn(T, start, step, code.length), full = n >= code.length && T > start + step * code.length;
  const glow = w9(T, w, 3.2), white = w9(T, w + 3.6, 1), cy = 640, t = T - s;
  // crystal facets (9), centred on (720, cy)
  const C = [720, cy], P = [[720, cy - 230], [820, cy - 90], [790, cy + 170], [650, cy + 170], [620, cy - 90]];
  const F = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 2], [1, 3], [2, 4], [3, 0]];
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: ROOM, opacity: w9(T, s, 0.6) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRIDBG }}></div>
    <Stars T={T} n={80} o={0.55} />
    <div style={{ ...label, position: 'absolute', top: 140, left: 0, right: 0, opacity: out(T, s + 6.4) }}>{typed(T, s + 0.3, 'code 02 · creative essence', 18)}<Caret T={T} /></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: 'drop-shadow(0 0 10px #1238ff)', opacity: 1 - glow * 0.5 }}>
      <g transform={'translate(260 ' + (cy + 40) + ')'} fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="5"><circle cx={0} cy={-110} r={34} /><path d="M -60 140 Q 0 -90 60 140 Z" /></g>
      {F.map(([i, j], k) => { const on = k < n; return <polygon key={k} points={C.join(',') + ' ' + P[i].join(',') + ' ' + P[j].join(',')} fill={on ? (full ? 'rgba(125,255,196,.35)' : 'rgba(207,232,255,.22)') : 'none'} stroke={on ? (full ? '#7dffc4' : '#ffffff') : 'rgba(159,212,255,.3)'} strokeWidth={on ? 4 : 2} strokeDasharray={on ? 'none' : '8 8'} />; })}
      {Array.from({ length: Math.min(n, 9) }, (_, k) => <path key={'s' + k} d={'M 300 ' + (cy - 40 + k * 10) + ' C 420 ' + (cy - 160 + k * 30) + ', 540 ' + (cy - 100 + k * 20) + ', 700 ' + (cy - 20 + k * 6)} fill="none" stroke="#7dffc4" strokeWidth="3" strokeDasharray="10 10" strokeDashoffset={-t * 50} opacity={full ? 0.3 : 0.7} />)}
      {code.split('').map((d, k) => k < n ? <text key={'d' + k} x={140 + k * 100} y={300} textAnchor="middle" style={{ font: '400 48px ' + W9.type, fill: '#ffffff', opacity: 1 - glow, filter: 'drop-shadow(0 0 8px #9fd4ff)' }}>{d}</text> : null)}
    </svg>
    <div style={{ position: 'absolute', left: 520, top: cy - 200, width: 400, height: 400, borderRadius: '50%', background: 'radial-gradient(circle,#ffffff 0%,' + ICE + ' 25%,rgba(95,168,255,.6) 50%,transparent 72%)', opacity: glow, transform: 'scale(' + (0.6 + 2.4 * glow + 0.05 * Math.sin(T * 3)) + ')' }}></div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1140, display: 'flex', justifyContent: 'center', opacity: w9(T, s + 0.6, 0.4) * out(T, s + 6.6, 0.5) }}>
      <Keypad code={code} start={start} step={step} size={100} gap={14} disp={44} />
    </div>
    <Col top={1200} gap={20} style={{ opacity: w9(T, s + 6.8, 0.3) * out(T, w + 3.4) }}>
      <Glow size={44} style={{ color: ICE }}>{typed(T, s + 6.8, 'love is life, life is love', 26)}</Glow>
      <Fringe off={7} style={{ marginTop: 10, font: '700 68px/1.15 ' + W9.serif, color: W9.white, textAlign: 'center', opacity: w9(T, w + 0.2, 0.4) }}>wherever you create,<br />your deeds are love</Fringe>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
