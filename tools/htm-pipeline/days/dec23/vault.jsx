// ── icons for this day's scenes (line style, drawn in SVG) ──
const ICloud = ({ x, y, c = ICE, sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o}><path d="M -110 40 Q -122 -8 -72 -20 Q -60 -72 0 -62 Q 50 -92 92 -42 Q 142 -40 132 8 Q 144 46 92 48 Z" fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" /></g>;
const IRain = ({ x, y, t, c = ICE, h = 320, n = 6, w = 160, o = 1 }) => <g opacity={o}>{Array.from({ length: n * 2 }, (_, i) => { const xx = x - w / 2 + (i % n) * (w / (n - 1)), yy = y + ((t * 300 + i * 97) % h); return <line key={i} x1={xx} y1={yy} x2={xx - 7} y2={yy + 30} stroke={c} strokeWidth="4" strokeLinecap="round" />; })}</g>;
const IBird = ({ x, y, f = 0, c = '#ffffff', sc = 1 }) => <path d={'M ' + (x - 40 * sc) + ' ' + (y - f) + ' Q ' + (x - 20 * sc) + ' ' + (y - 10 * sc) + ' ' + x + ' ' + y + ' Q ' + (x + 20 * sc) + ' ' + (y - 10 * sc) + ' ' + (x + 40 * sc) + ' ' + (y - f)} fill="none" stroke={c} strokeWidth="6" strokeLinecap="round" />;
const ISun = ({ x, y, r = 60, c = '#ffe9a8', t = 0, o = 1 }) => <g opacity={o}><circle cx={x} cy={y} r={r} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="6" />{Array.from({ length: 10 }, (_, i) => { const a = i * Math.PI / 5 + t * 0.4; return <line key={i} x1={x + Math.cos(a) * (r + 16)} y1={y + Math.sin(a) * (r + 16)} x2={x + Math.cos(a) * (r + 44)} y2={y + Math.sin(a) * (r + 44)} stroke={c} strokeWidth="5" strokeLinecap="round" />; })}</g>;
const IMoon = ({ x, y, r = 56, c = '#ffffff', o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y - r) + ' A ' + r + ' ' + r + ' 0 1 0 ' + x + ' ' + (y + r) + ' A ' + (r * 0.7) + ' ' + r + ' 0 1 1 ' + x + ' ' + (y - r) + ' Z'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />;
const IWind = ({ x, y, t, c = ICE, o = 1 }) => <g opacity={o}>{[0, 1, 2].map(i => { const yy = y + i * 46, dx = (t * 120 + i * 60) % 120; return <path key={i} d={'M ' + (x - 120 + dx) + ' ' + yy + ' Q ' + (x - 60 + dx) + ' ' + (yy - 22) + ' ' + (x + dx) + ' ' + yy + ' T ' + (x + 120 + dx) + ' ' + yy} fill="none" stroke={c} strokeWidth="5" strokeLinecap="round" />; })}</g>;
const IDrop = ({ x, y, s = 1, c = ICE, o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y - 60 * s) + ' Q ' + (x + 46 * s) + ' ' + (y + 6 * s) + ' ' + x + ' ' + (y + 34 * s) + ' Q ' + (x - 46 * s) + ' ' + (y + 6 * s) + ' ' + x + ' ' + (y - 60 * s) + ' Z'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />;
const IMount = ({ x, y, c = ICE, o = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" strokeLinejoin="round"><path d={'M ' + (x - 130) + ' ' + y + ' L ' + (x - 40) + ' ' + (y - 130) + ' L ' + (x + 20) + ' ' + (y - 50) + ' L ' + (x + 60) + ' ' + (y - 100) + ' L ' + (x + 130) + ' ' + y + ' Z'} /><line x1={x - 160} y1={y} x2={x + 160} y2={y} /></g>;
const ITree = ({ x, y, c = ICE, o = 1, leaves = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 16} y={y - 70} width={32} height={110} rx={6} /><circle cx={x} cy={y - 140} r={95} strokeDasharray={leaves < 1 ? '10 ' + (10 + 30 * (1 - leaves)) : 'none'} /></g>;
const IHouse = ({ x, y, c = ICE, o = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 80} y={y - 200} width={160} height={200} />{[0, 1, 2].map(r => [0, 1].map(k => <rect key={r + '-' + k} x={x - 50 + k * 60} y={y - 175 + r * 55} width={40} height={34} />))}</g>;
const ITable = ({ x, y, c = ICE, o = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 110} y={y - 110} width={220} height={24} rx={6} /><line x1={x - 90} y1={y - 86} x2={x - 90} y2={y} /><line x1={x + 90} y1={y - 86} x2={x + 90} y2={y} /></g>;
const IHand = ({ x, y, c = ICE, sc = 1, o = 1 }) => <g opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={-70} y={-60} width={140} height={150} rx={40} />{[[-58, -150, 70], [-22, -190, 110], [14, -196, 116], [50, -176, 96]].map(([fx, fy, fh], i) => <rect key={i} x={fx - 14} y={fy} width={30} height={fh + 10} rx={15} />)}<rect x={60} y={-40} width={30} height={92} rx={15} transform="rotate(-38 75 0)" /></g>;
const IHeart = ({ x, y, s = 1, c = '#ff7aa8', o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y + 60 * s) + ' C ' + (x - 110 * s) + ' ' + (y - 10 * s) + ' ' + (x - 60 * s) + ' ' + (y - 90 * s) + ' ' + x + ' ' + (y - 40 * s) + ' C ' + (x + 60 * s) + ' ' + (y - 90 * s) + ' ' + (x + 110 * s) + ' ' + (y - 10 * s) + ' ' + x + ' ' + (y + 60 * s) + ' Z'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />;
const IStar = ({ x, y, r = 22, c = '#ffffff', o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y - r) + ' L ' + (x + r * 0.28) + ' ' + (y - r * 0.28) + ' L ' + (x + r) + ' ' + y + ' L ' + (x + r * 0.28) + ' ' + (y + r * 0.28) + ' L ' + x + ' ' + (y + r) + ' L ' + (x - r * 0.28) + ' ' + (y + r * 0.28) + ' L ' + (x - r) + ' ' + y + ' L ' + (x - r * 0.28) + ' ' + (y - r * 0.28) + ' Z'} fill={c} />;
const IEye = ({ x, y, w = 300, open = 1, c = ICE }) => <g fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="6"><path d={'M ' + (x - w / 2) + ' ' + y + ' Q ' + x + ' ' + (y - w * 0.42 * open) + ' ' + (x + w / 2) + ' ' + y + ' Q ' + x + ' ' + (y + w * 0.42 * open) + ' ' + (x - w / 2) + ' ' + y + ' Z'} />{open > 0.3 && <circle cx={x} cy={y} r={w * 0.15 * open} fill={c} opacity={0.9} />}</g>;
const IChip = ({ x, y, c = ICE, o = 1, on = 0 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 110} y={y - 110} width={220} height={220} rx={14} /><rect x={x - 60} y={y - 60} width={120} height={120} rx={8} fill={on ? 'rgba(125,255,196,.35)' : 'rgba(3,10,58,.85)'} />{[-75, -25, 25, 75].map(k => <g key={k}><line x1={x + k} y1={y - 110} x2={x + k} y2={y - 145} /><line x1={x + k} y1={y + 110} x2={x + k} y2={y + 145} /><line x1={x - 110} y1={y + k} x2={x - 145} y2={y + k} /><line x1={x + 110} y1={y + k} x2={x + 145} y2={y + k} /></g>)}</g>;
const ILock = ({ x, y, open = 0, c = ICE, o = 1 }) => <g opacity={o} fill="none" stroke={c} strokeWidth="6"><path d={'M ' + (x - 34) + ' ' + (y - 10 - 30 * open) + ' L ' + (x - 34) + ' ' + (y - 50 - 30 * open) + ' A 34 34 0 0 1 ' + (x + 34) + ' ' + (y - 50 - 30 * open) + ' L ' + (x + 34) + ' ' + (y - 30 - 30 * open)} /><rect x={x - 54} y={y - 10} width={108} height={84} rx={10} fill="rgba(3,10,58,.85)" /><circle cx={x} cy={y + 30} r={9} fill={c} /></g>;
const IWall = ({ x, y, cols = 6, rows = 5, o = 1, c = ICE }) => <g opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="4">{Array.from({ length: rows }, (_, r) => Array.from({ length: cols }, (_, k) => <rect key={r + '-' + k} x={x + k * 100 + (r % 2 ? 50 : 0) - cols * 50} y={y + r * 60 - rows * 30} width={96} height={56} />))}</g>;
const IGlobe = ({ x, y, r = 170, c = ICE, spin = 0, draw = 1 }) => <g fill="none" stroke={c}><circle cx={x} cy={y} r={r} strokeWidth="6" fill="rgba(3,10,58,.85)" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - draw} />{draw > 0.5 && [-0.5, 0, 0.5].map(k => <ellipse key={'a' + k} cx={x} cy={y + k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.12} strokeWidth="2" opacity={(draw - 0.5) * 2} />)}{draw > 0.5 && [0, 60, 120].map(k => <ellipse key={'b' + k} cx={x} cy={y} rx={Math.abs(r * Math.cos((k + spin) * Math.PI / 180))} ry={r} strokeWidth="2" opacity={(draw - 0.5) * 2} />)}</g>;
const IFig = ({ x, y, c = '#ffffff', o = 1, sc = 1 }) => <g opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}><circle cx={0} cy={-70} r={30} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /><path d="M -50 60 Q 0 -60 50 60 Z" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /></g>;
// a moving dashed stream from one point to another
const IStream = ({ x1, y1, x2, y2, t, p = 1, c = '#7dffc4', bend = 0 }) => <path d={'M ' + x1 + ' ' + y1 + ' Q ' + ((x1 + x2) / 2 + bend) + ' ' + ((y1 + y2) / 2) + ' ' + (x1 + (x2 - x1) * p) + ' ' + (y1 + (y2 - y1) * p)} fill="none" stroke={c} strokeWidth="5" strokeDasharray="12 10" strokeDashoffset={-t * 70} strokeLinecap="round" />;

// code 01: divine actualization; each digit each digit lifts one more block toward its purpose
const WY = 640;
function Scan() {
  const { T } = useComposition(); const [s, e] = S('Growth');
  const code = D3.num, start = s + 1.4, step = 0.6, n = digitsIn(T, start, step, code.length), lock = n >= code.length && T > start + step * code.length;
  const N = code.length, c = lock ? '#7dffc4' : '#ffffff', t = Math.max(0, T - s);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: ROOM }}>
    <div style={{ position: 'absolute', inset: 0, background: GRIDBG }}></div>
    <Stars T={T} n={50} o={0.4} />
    <div style={{ ...label, position: 'absolute', top: 140, left: 0, right: 0 }}>{typed(T, s + 0.2, "code 01 · divine actualization", 18)}<Caret T={T} /></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: w9(T, s + 0.4, 0.4) * out(T, e, 0.4), filter: 'drop-shadow(0 0 12px #1238ff)' }}>
      {Array.from({ length: N }, (_, k) => { const on = k < n, x = on ? 540 : 540 + ((k * 137) % 360) - 180, y = on ? 900 - k * 72 : 380 + ((k * 53) % 220), r = on ? 0 : (t * 40 + k * 30); return <rect key={k} x={x - 130} y={y - 30} width={260} height={60} rx={10} fill={on ? 'rgba(125,255,196,.2)' : 'rgba(3,10,58,.85)'} stroke={on ? c : '#ff7aa8'} strokeWidth="4" transform={'rotate(' + r + ' ' + x + ' ' + y + ')'} />; })}
    </svg>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1110, display: 'flex', justifyContent: 'center', font: '400 40px/1 ' + W9.type, letterSpacing: '0.14em', color: lock ? ICE : W9.glow, opacity: w9(T, s + 0.8, 0.3) * out(T, e, 0.4) }}>{lock ? "purpose found" : "block" + ' ' + n + ' / ' + N}</div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1200, display: 'flex', justifyContent: 'center', opacity: w9(T, s + 0.4, 0.4) * out(T, e, 0.4) }}>
      <Keypad code={code} start={start} step={step} size={110} gap={14} disp={48} />
    </div>
  </div></Shot>;
}

function Immerse() {
  const { T } = useComposition(); const [s, e] = S('Focus');
  const curl = w9(T, s + 0.2, 2.2), push = w9(T, s + 3.4, e - s - 3.4, Easing.easeInCubic);
  const lines = ["two gates, two codes", "divine actualization", "and the unified field"];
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
    {[[220, 1, "purpose"], [1500, -1, "unity"]].map(([y, d, w], i) => <div key={i} style={{ position: 'absolute', top: y, left: d > 0 ? -700 + t * 380 : 900 - t * 380 }}><Smear n={4} dx={-28 * d}><Glow size={120} style={{ whiteSpace: 'nowrap' }}>{w}</Glow></Smear></div>)}
    <div style={{ position: 'absolute', inset: 0, background: HTM.mint, opacity: 1 - MOTION.draw(T, s, 0.7) }}></div>
  </div></Shot>;
}

// code 02: the unified field; each digit links one more part into the whole
function HarmonyStage() {
  const { T, CUES } = useComposition(); const s = CUES.Network, w = CUES.Light, e = CUES.Wallpaper;
  const code = D3.sec, start = s + 1.2, step = 0.55, n = digitsIn(T, start, step, code.length), full = n >= code.length && T > start + step * code.length;
  const glow = w9(T, w, 3.2), white = w9(T, w + 3.6, 1), cy = 640, t = T - s, N = code.length, ly = 700;
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: ROOM, opacity: w9(T, s, 0.6) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRIDBG }}></div>
    <Stars T={T} n={80} o={0.55} />
    <div style={{ ...label, position: 'absolute', top: 140, left: 0, right: 0, opacity: out(T, s + 6.4) }}>{typed(T, s + 0.3, "code 02 · the unified field", 18)}<Caret T={T} /></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: 'drop-shadow(0 0 10px #1238ff)', opacity: 1 - glow * 0.5 }}>
      {Array.from({ length: N }, (_, k) => { const a = k / N * Math.PI * 2 - Math.PI / 2, x = 540 + Math.cos(a) * 250, y = ly - 60 + Math.sin(a) * 250, on = k < n, a2 = a + 2 * Math.PI / N, x2 = 540 + Math.cos(a2) * 250, y2 = ly - 60 + Math.sin(a2) * 250, cc = on ? '#7dffc4' : 'rgba(159,212,255,.4)'; return <g key={k}>{on && <line x1={540} y1={ly - 60} x2={x} y2={y} stroke="#7dffc4" strokeWidth="3" />}{on && k + 1 < n && <line x1={x} y1={y} x2={x2} y2={y2} stroke={ICE} strokeWidth="3" />}<circle cx={x} cy={y - 18} r={14} fill="rgba(3,10,58,.85)" stroke={cc} strokeWidth="4" /><path d={'M ' + (x - 22) + ' ' + (y + 22) + ' Q ' + x + ' ' + (y - 14) + ' ' + (x + 22) + ' ' + (y + 22) + ' Z'} fill="rgba(3,10,58,.85)" stroke={cc} strokeWidth="4" /></g>; })}
      <circle cx={540} cy={ly - 60} r={40} fill="rgba(3,10,58,.85)" stroke="#ffffff" strokeWidth="5" />
      {code.split('').map((d, k) => k < n ? <text key={'d' + k} x={140 + k * 100} y={330} textAnchor="middle" style={{ font: '400 48px ' + W9.type, fill: '#ffffff', opacity: 1 - glow, filter: 'drop-shadow(0 0 8px #9fd4ff)' }}>{d}</text> : null)}
    </svg>
    <div style={{ position: 'absolute', left: 340, top: cy - 200, width: 400, height: 400, borderRadius: '50%', background: 'radial-gradient(circle,#ffffff 0%,' + ICE + ' 25%,rgba(95,168,255,.6) 50%,transparent 72%)', opacity: glow, transform: 'scale(' + (0.6 + 2.4 * glow + 0.05 * Math.sin(T * 3)) + ')' }}></div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1140, display: 'flex', justifyContent: 'center', opacity: w9(T, s + 0.6, 0.4) * out(T, s + 6.6, 0.5) }}>
      <Keypad code={code} start={start} step={step} size={100} gap={14} disp={44} />
    </div>
    <Col top={1200} gap={20} style={{ opacity: w9(T, s + 6.8, 0.3) * out(T, w + 3.4) }}>
      <Glow size={42} style={{ color: ICE }}>{typed(T, s + 6.8, "a unified, diverse whole", 26)}</Glow>
      <Fringe off={7} style={{ marginTop: 10, font: '700 66px/1.15 ' + W9.serif, color: W9.white, textAlign: 'center', opacity: w9(T, w + 0.2, 0.4) }}>unique within<br />unity</Fringe>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
