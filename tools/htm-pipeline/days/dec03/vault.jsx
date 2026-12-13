// code 01: reflection; a flower sits in the centre and each digit adds one more ray of light reflecting off it
const WY = 640;
function Scan() {
  const { T } = useComposition(); const [s, e] = S('Growth');
  const code = D3.num, start = s + 1.4, step = 0.6, n = digitsIn(T, start, step, code.length), lock = n >= code.length && T > start + step * code.length;
  const t = T - s, N = code.length;
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: ROOM }}>
    <div style={{ position: 'absolute', inset: 0, background: GRIDBG }}></div>
    <Stars T={T} n={50} o={0.4} />
    <div style={{ ...label, position: 'absolute', top: 140, left: 0, right: 0 }}>{typed(T, s + 0.2, 'code 01 · reflection', 18)}<Caret T={T} /></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: w9(T, s + 0.4, 0.4) * out(T, e, 0.4), filter: 'drop-shadow(0 0 12px #1238ff)' }}>
      {Array.from({ length: N }, (_, k) => { const a = (-160 + k * (140 / (N - 1))) * Math.PI / 180, on = k < n; return <line key={k} x1={540 + Math.cos(a) * 110} y1={WY + Math.sin(a) * 110} x2={540 + Math.cos(a) * 330} y2={WY + Math.sin(a) * 330} stroke={on ? (lock ? '#7dffc4' : '#ffffff') : 'rgba(159,212,255,.15)'} strokeWidth={on ? 5 : 2} strokeDasharray="14 10" strokeDashoffset={-t * 50} />; })}
      {Array.from({ length: 8 }, (_, i) => <ellipse key={i} cx={540} cy={WY - 50} rx={30} ry={70} fill={'rgba(125,255,196,' + (0.05 + 0.04 * n) + ')'} stroke={lock ? '#7dffc4' : ICE} strokeWidth="4" transform={'rotate(' + (i * 45) + ' 540 ' + WY + ')'} />)}
      <circle cx={540} cy={WY} r={28} fill="#ffffff" />
    </svg>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1110, display: 'flex', justifyContent: 'center', font: '400 40px/1 ' + W9.type, letterSpacing: '0.14em', color: lock ? ICE : W9.glow, opacity: w9(T, s + 0.8, 0.3) * out(T, e, 0.4) }}>{lock ? 'reflected · rendered' : 'ray ' + n + ' / ' + N}</div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1200, display: 'flex', justifyContent: 'center', opacity: w9(T, s + 0.4, 0.4) * out(T, e, 0.4) }}>
      <Keypad code={code} start={start} step={step} size={110} gap={14} disp={48} />
    </div>
  </div></Shot>;
}

function Immerse() {
  const { T } = useComposition(); const [s, e] = S('Focus');
  const curl = w9(T, s + 0.2, 2.2), push = w9(T, s + 3.4, e - s - 3.4, Easing.easeInCubic);
  const lines = ['two gates, two codes', 'reflected reality', 'and world selection'];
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
    {[[220, 1, 'reflect'], [1500, -1, 'select']].map(([y, d, w], i) => <div key={i} style={{ position: 'absolute', top: y, left: d > 0 ? -700 + t * 380 : 900 - t * 380 }}><Smear n={4} dx={-28 * d}><Glow size={120} style={{ whiteSpace: 'nowrap' }}>{w}</Glow></Smear></div>)}
    <div style={{ position: 'absolute', inset: 0, background: HTM.mint, opacity: 1 - MOTION.draw(T, s, 0.7) }}></div>
  </div></Shot>;
}

// code 02: world selection; nine worlds float in the field, each digit lights one, and the last is chosen and pulled close
function HarmonyStage() {
  const { T, CUES } = useComposition(); const s = CUES.Network, w = CUES.Light, e = CUES.Wallpaper;
  const code = D3.sec, start = s + 1.2, step = 0.55, n = digitsIn(T, start, step, code.length), full = n >= code.length && T > start + step * code.length;
  const glow = w9(T, w, 3.2), white = w9(T, w + 3.6, 1), cy = 640, t = T - s, N = code.length, ly = 700;
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: ROOM, opacity: w9(T, s, 0.6) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRIDBG }}></div>
    <Stars T={T} n={80} o={0.55} />
    <div style={{ ...label, position: 'absolute', top: 140, left: 0, right: 0, opacity: out(T, s + 6.4) }}>{typed(T, s + 0.3, 'code 02 · select a world', 18)}<Caret T={T} /></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: 'drop-shadow(0 0 10px #1238ff)', opacity: 1 - glow * 0.5 }}>
      {Array.from({ length: N }, (_, k) => { const x = 220 + (k % 3) * 320, y = ly - 180 + Math.floor(k / 3) * 130, on = k < n, pick = full && k === 4; const px = pick ? 540 : x, py = pick ? ly - 50 : y, r = pick ? 120 + 6 * Math.sin(t * 4) : 46; return <circle key={k} cx={px} cy={py} r={r} fill={pick ? 'rgba(125,255,196,.25)' : (on ? 'rgba(125,255,196,.1)' : 'none')} stroke={pick ? '#7dffc4' : (on ? ICE : 'rgba(159,212,255,.2)')} strokeWidth={pick ? 6 : 3} opacity={full && !pick ? 0.35 : 1} />; })}
      {code.split('').map((d, k) => k < n ? <text key={'d' + k} x={140 + k * 100} y={330} textAnchor="middle" style={{ font: '400 48px ' + W9.type, fill: '#ffffff', opacity: 1 - glow, filter: 'drop-shadow(0 0 8px #9fd4ff)' }}>{d}</text> : null)}
    </svg>
    <div style={{ position: 'absolute', left: 340, top: cy - 200, width: 400, height: 400, borderRadius: '50%', background: 'radial-gradient(circle,#ffffff 0%,' + ICE + ' 25%,rgba(95,168,255,.6) 50%,transparent 72%)', opacity: glow, transform: 'scale(' + (0.6 + 2.4 * glow + 0.05 * Math.sin(T * 3)) + ')' }}></div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1140, display: 'flex', justifyContent: 'center', opacity: w9(T, s + 0.6, 0.4) * out(T, s + 6.6, 0.5) }}>
      <Keypad code={code} start={start} step={step} size={100} gap={14} disp={44} />
    </div>
    <Col top={1200} gap={20} style={{ opacity: w9(T, s + 6.8, 0.3) * out(T, w + 3.4) }}>
      <Glow size={42} style={{ color: ICE }}>{typed(T, s + 6.8, 'choose the world you need', 26)}</Glow>
      <Fringe off={7} style={{ marginTop: 10, font: '700 66px/1.15 ' + W9.serif, color: W9.white, textAlign: 'center', opacity: w9(T, w + 0.2, 0.4) }}>and pull it<br />closer</Fringe>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
