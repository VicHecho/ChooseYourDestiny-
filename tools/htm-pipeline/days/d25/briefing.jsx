// ── day 25 (cycle two): combinatorial logic & the eternal observer ──
const GLOWF = 'drop-shadow(0 0 12px #1238ff) drop-shadow(0 0 3px #9fd4ff)';
const Tag = ({ x, y, children, o = 1, center }) => <div style={{ position: 'absolute', left: center ? x - 260 : x, top: y, width: center ? 520 : 'auto', display: 'flex', justifyContent: center ? 'center' : 'flex-start', opacity: o }}><span style={{ font: '400 30px/1 ' + W9.type, color: W9.deep, background: W9.glow, padding: '8px 12px', whiteSpace: 'nowrap' }}>{children}</span></div>;
// a simple figure: head and shoulders, drawn in the room's line style
const Fig = ({ x, y, c = '#ffffff', o = 1, sc = 1 }) => <g opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}><circle cx={0} cy={-70} r={30} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /><path d="M -50 60 Q 0 -60 50 60 Z" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /></g>;
// hook: a loop draws itself, then breaks open as the line lands
function Hook() {
  const { T } = useComposition(); const [s, e] = S('Hook');
  const draw = w9(T, s + 0.1, 0.9), brk = w9(T, s + 1.5, 0.5, Easing.easeOutBack), cy = 820, R = 230;
  const gap = 40 * brk, a0 = (-90 + gap) * Math.PI / 180, a1 = (270 - gap) * Math.PI / 180;
  const arc = 'M ' + (540 + Math.cos(a0) * R) + ' ' + (cy + Math.sin(a0) * R) + ' A ' + R + ' ' + R + ' 0 1 1 ' + (540 + Math.cos(a1) * R) + ' ' + (cy + Math.sin(a1) * R);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e, 0.25) }}>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={arc} fill="none" stroke={brk > 0.05 ? '#ffffff' : ICE} strokeWidth="10" strokeLinecap="round" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - draw} />
      {brk < 0.05 && <circle cx={540 + Math.cos((-90 + 360 * draw) * Math.PI / 180) * R} cy={cy + Math.sin((-90 + 360 * draw) * Math.PI / 180) * R} r={16} fill="#ffffff" />}
      {brk > 0.05 && [-1, 1].map(d => <line key={d} x1={540 + d * 18} y1={cy - R} x2={540 + d * (18 + 60 * brk)} y2={cy - R - 50 * brk} stroke="#ffffff" strokeWidth="6" strokeLinecap="round" opacity={brk} />)}
    </svg>
    <Col top={300} gap={20}>
      <Glow size={56} style={{ color: ICE }}>{typed(T, s + 0.1, 'break the cycle today', 26)}</Glow>
    </Col>
    <Col top={1180} gap={20}>
      <Serif size={66} w={700} off={7} style={{ opacity: w9(T, s + 1.1, 0.25) }}>or the loop will<br />repeat tomorrow</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}


function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.3, 0.4), prog = ((T - s - 1.8) / 1.4);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>grouping.exe</span><span>day 25</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>combinatorial logic</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the eternal observer</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'grouping… ' + Math.floor(clamp(prog) * 100) + '%' : 'select · group · regroup'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

function Brief() {
  const { T } = useComposition(); const [s, e] = S('Brief');
  const p = w9(T, s + 2.2, 2.4, Easing.easeOutCubic), A = s + 5.2;
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: W9.deep, opacity: out(T, e) }}>
    <Plate kind="blue" blur={10} opacity={0.45} drift={6} />
    <Flash T={T} t={s + 2.2} o={0.3} />
    <Flash T={T} t={s + 4.6} o={0.45} />
    <Col top={240} gap={30}>
      <Glow size={44} style={{ letterSpacing: '0.2em' }}>{typed(T, s + 0.1, 'mission brief', 22)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the pattern', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'recognition engine', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="group" p={p} size={150} seed={2525} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'move beyond', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'single-point focus', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'group objects by', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'what connects them', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'combinatorial control', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>see the networks<br />that make up reality</Serif>
    </Floor>
  </div></Shot>;
}

function Hack() {
  const { T } = useComposition(); const [s, e] = S('Hack');
  const scan = 1 - (((T - s) * 0.35) % 1);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Flash T={T} t={s + 0.5} o={0.35} />
    <Col top={200} gap={20}>
      <Glow size={44} style={{ letterSpacing: '0.2em' }}>{typed(T, s + 0.1, 'primary hack', 18)}</Glow>
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the relational<br />grouping protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['objects: many', 'mode: group', 'rule: yours'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'master the connections', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>between the parts<br />of reality</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// six objects: recorder, cassette, radio, two books (fiction, non-fiction), a leaf
const OBJ = [
  ['recorder', (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><rect x={-60} y={-40} width={120} height={80} rx={8} /><circle cx={-28} cy={0} r={18} /><circle cx={28} cy={0} r={18} /></g>],
  ['cassette', (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><rect x={-50} y={-30} width={100} height={60} rx={6} /><circle cx={-20} cy={-4} r={9} /><circle cx={20} cy={-4} r={9} /><line x1={-30} y1={20} x2={30} y2={20} /></g>],
  ['radio', (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><rect x={-56} y={-34} width={112} height={68} rx={10} /><circle cx={24} cy={0} r={20} /><line x1={-40} y1={-14} x2={-6} y2={-14} /><line x1={-40} y1={6} x2={-6} y2={6} /><line x1={-30} y1={-34} x2={-50} y2={-70} /></g>],
  ['book', (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><rect x={-36} y={-48} width={72} height={96} rx={4} /><line x1={-22} y1={-48} x2={-22} y2={48} /><text x={8} y={10} textAnchor="middle" style={{ font: '400 26px ' + W9.type, fill: c, stroke: 'none' }}>F</text></g>],
  ['book', (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><rect x={-36} y={-48} width={72} height={96} rx={4} /><line x1={-22} y1={-48} x2={-22} y2={48} /><text x={8} y={10} textAnchor="middle" style={{ font: '400 26px ' + W9.type, fill: c, stroke: 'none' }}>N</text></g>],
  ['leaf', (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><path d="M 0 -50 C 40 -30 40 30 0 50 C -40 30 -40 -30 0 -50 Z" /><line x1={0} y1={-40} x2={0} y2={60} /></g>],
];
const OBJ_AT = [[250, 580], [540, 580], [830, 580], [250, 860], [540, 860], [830, 860]];
const Hull = ({ pts, c, o }) => { const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]); return <rect x={Math.min(...xs) - 100} y={Math.min(...ys) - 90} width={Math.max(...xs) - Math.min(...xs) + 200} height={Math.max(...ys) - Math.min(...ys) + 180} rx={90} fill="none" stroke={c} strokeWidth="5" strokeDasharray="16 10" opacity={o} />; };

// steps 1 and 2: six objects appear; then system analysis groups them, first by function, then by technology
function Event25() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 3, g1 = w9(T, mid + 0.4, 0.5), g2 = w9(T, mid + 2.2, 0.5);
  const mode = t < 5.2 ? 0 : 1;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {OBJ.map(([n, f], k) => { const [x, y] = OBJ_AT[k], on = w9(T, s + 0.4 + k * 0.3, 0.3), inG = mode === 0 ? (k < 2) : (k === 0 || k === 2); return <g key={k} transform={'translate(' + x + ' ' + y + ')'} opacity={on}>{f(t > 3.4 && inG ? '#7dffc4' : ICE)}</g>; })}
      {mode === 0 && <Hull pts={[OBJ_AT[0], OBJ_AT[1]]} c="#7dffc4" o={g1} />}
      {mode === 1 && <g opacity={g2}><Hull pts={[OBJ_AT[0]]} c="#7dffc4" o={1} /><Hull pts={[OBJ_AT[2]]} c="#7dffc4" o={1} /><path d="M 250 490 C 400 430, 680 430, 830 490" fill="none" stroke="#7dffc4" strokeWidth="5" /></g>}
    </svg>
    <Tag x={540} y={1150} center o={w9(T, mid + 0.4, 0.3)}>{mode === 0 ? 'grouped by · function' : 'grouped by · electronics'}</Tag>
    <div style={{ opacity: out(T, mid, 0.3) }}><Step n={1} title={<span>select<br />multiple objects</span>} T={T} at={s + 0.1} /></div>
    <div style={{ opacity: w9(T, mid, 0.3) }}><Step n={2} title={<span>initiate<br />system analysis</span>} T={T} at={mid} /></div>
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'choose several objects', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'use what you learned before', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>group them by what<br />they share underneath</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 3: conceptual fluidity; the two books are "books", then split into fiction and non-fiction; then the rule keeps changing
function Law25() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, split = w9(T, s + 2.6, 0.8, Easing.easeInOutCubic);
  const RULES = ['by colour', 'by size', 'by meaning', 'by your rule'], r = Math.floor(Math.max(0, t - 5.8) / 1.2) % RULES.length;
  const P1 = [[lerp(470, 330, split), 720], [lerp(610, 750, split), 720]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID25 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {t < 5.6 && <g>
        {split < 0.5 ? <Hull pts={P1} c="#7dffc4" o={w9(T, s + 0.8, 0.4) * (1 - split * 2)} /> : P1.map((p, k) => <Hull key={k} pts={[p]} c={k ? '#ff7aa8' : '#7dffc4'} o={(split - 0.5) * 2} />)}
        {P1.map(([x, y], k) => <g key={k} transform={'translate(' + x + ' ' + y + ') scale(1.3)'}>{OBJ[3 + k][1]('#ffffff')}</g>)}
      </g>}
      {t >= 5.6 && OBJ.map(([n, f], k) => { const rr = Math.floor(Math.max(0, t - 5.8) / 1.2), pm = q => q < 0 ? k : (k * (q % 2 ? 5 : 1) + q + 1) % 6, j = pm(rr), [x0, y0] = OBJ_AT[pm(rr - 1)], [x1, y1] = OBJ_AT[j], u = clamp(((t - 5.8) % 1.2) / 0.5); const x = lerp(x0, x1, Easing.easeInOutCubic(u)), y = lerp(y0, y1, Easing.easeInOutCubic(u)); return <g key={k} transform={'translate(' + x + ' ' + y + ')'}>{f(j < 3 ? '#7dffc4' : ICE)}</g>; })}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{t < 5.6 ? (split < 0.5 ? 'one group · books' : 'two groups · fiction · non-fiction') : 'regrouped · ' + RULES[r]}</Tag>
    <Step n={3} title={<span>exercise conceptual<br />fluidity</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'two books are "books"', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'or fiction and non-fiction', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>the rules are limited<br />only by your perception</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
