// ── day 24 (cycle two): form transmutation & the love imperative ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>alchemy.exe</span><span>day 24</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>form transmutation</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the love imperative</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'transmuting… ' + Math.floor(clamp(prog) * 100) + '%' : 'select · analyze · translate'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the morphological', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'translation protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="alchemy" p={p} size={140} seed={2424} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'deconstruct the human form', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'into its elemental essence', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'use it as raw material', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'to compile new objects', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'conscious alchemy', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>reinterpret one form<br />to manifest another</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the essence<br />translation protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['target: object', 'source: human', 'mode: translate'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'find the shared source code', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>between one form<br />and another</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a figure outline, drawn large
const BigFig = ({ x, y, c, o = 1, sc = 1 }) => <g opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-150} r={42} /><path d="M -60 -90 L 60 -90 L 70 60 L 40 60 L 30 180 L -30 180 L -40 60 L -70 60 Z" /><line x1={-60} y1={-80} x2={-110} y2={40} /><line x1={60} y1={-80} x2={110} y2={40} /></g>;
const TARGETS = [
  (c) => <g>{Array.from({ length: 6 }, (_, j) => <ellipse key={j} cx={0} cy={-46} rx={20} ry={44} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" transform={'rotate(' + j * 60 + ')'} />)}<circle r={20} fill={c} /></g>,
  (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><rect x={-14} y={-20} width={28} height={130} /><rect x={-60} y={-90} width={120} height={70} rx={10} /></g>,
  (c) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><polygon points="0,-110 60,-30 40,90 -40,90 -60,-30" /><polyline points="-60,-30 0,0 60,-30" fill="none" /><line x1={0} y1={0} x2={0} y2={90} /><line x1={0} y1={-110} x2={0} y2={0} /></g>,
];

// steps 1 and 2: select a target object (flower, tool, crystal cycle, then settle on the crystal); then a scan line reads the human form
function Event24() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 3.5, pick = t < 2.4 ? Math.floor(t / 0.8) % 3 : 2, scan = ((t - 3.5) * 0.5) % 1, cy = 760;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <g transform={'translate(800 ' + cy + ') scale(1.2)'}>{TARGETS[pick](t > 2.4 ? '#7dffc4' : ICE)}</g>
      <BigFig x={290} y={cy + 20} c={t > mid - s ? '#ffffff' : 'rgba(159,212,255,.35)'} o={1} />
      {t > mid - s && <line x1={150} y1={cy - 200 + scan * 400} x2={430} y2={cy - 200 + scan * 400} stroke="#7dffc4" strokeWidth="6" />}
    </svg>
    <Tag x={800} y={1000} center o={w9(T, s + 0.4, 0.3)}>{['target · a flower', 'target · a tool', 'target · a crystal'][pick]}</Tag>
    <Tag x={290} y={1000} center o={w9(T, mid, 0.3)}>{'reading the human form · ' + Math.round(clamp((t - 3.5) / 3) * 100) + '%'}</Tag>
    <div style={{ opacity: out(T, mid, 0.3) }}><Step n={1} title={<span>select a<br />target object</span>} T={T} at={s + 0.1} /></div>
    <div style={{ opacity: w9(T, mid, 0.3) }}><Step n={2} title={<span>analyze the<br />human form</span>} T={T} at={mid} /></div>
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'choose something non-human', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'a flower, a tool, a crystal', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>concentrate on the<br />human form</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 3: morphological cross-reference; a bone in the arm lights and maps onto a pen; then blood flow maps onto a reel of tape
function Law24() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, a = w9(T, s + 1, 2.4, Easing.easeInOutCubic), b = w9(T, mid + 0.2, 2.4, Easing.easeInOutCubic), cy = 760;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID24 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <BigFig x={290} y={cy + 20} c={ICE} />
      <line x1={230} y1={cy - 60} x2={180} y2={cy + 60} stroke="#ffffff" strokeWidth="14" strokeLinecap="round" opacity={a > 0 && b < 0.5 ? 1 : 0.2} />
      <path d={'M 290 ' + (cy - 40) + ' L 290 ' + (cy + 160)} stroke="#ff7aa8" strokeWidth="6" strokeDasharray="10 10" strokeDashoffset={-t * 60} opacity={b} />
      <path d={'M 230 ' + (cy - 60) + ' C 450 ' + (cy - 300) + ', 640 ' + (cy - 300) + ', 800 ' + (cy - 180)} fill="none" stroke="#7dffc4" strokeWidth="4" strokeDasharray="12 10" pathLength="1" strokeDashoffset={1 - a} opacity={b < 0.5 ? 1 : 0.3} />
      <g transform={'translate(800 ' + (cy - 150) + ') rotate(-30)'} opacity={a}><rect x={-14} y={-90} width={28} height={180} rx={6} fill="rgba(3,10,58,.9)" stroke="#7dffc4" strokeWidth="5" /><polygon points="-14,90 14,90 0,130" fill="#7dffc4" /></g>
      <path d={'M 300 ' + (cy + 80) + ' C 480 ' + (cy + 260) + ', 640 ' + (cy + 260) + ', 760 ' + (cy + 160)} fill="none" stroke="#ff7aa8" strokeWidth="4" strokeDasharray="12 10" pathLength="1" strokeDashoffset={1 - b} />
      <g transform={'translate(830 ' + (cy + 150) + ')'} opacity={b}>{[-60, 60].map(dx => <g key={dx} transform={'translate(' + dx + ' 0) rotate(' + t * 90 + ')'}><circle r={46} fill="rgba(3,10,58,.9)" stroke="#ff7aa8" strokeWidth="5" /><circle r={12} fill="#ff7aa8" />{[0, 120, 240].map(r => <line key={r} x1={0} y1={0} x2={0} y2={-34} stroke="#ff7aa8" strokeWidth="4" transform={'rotate(' + r + ')'} />)}</g>)}<line x1={-60} y1={46} x2={60} y2={46} stroke="#ff7aa8" strokeWidth="4" /></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{t < 5.6 ? 'bone · structure → pen' : 'blood · flow → tape'}</Tag>
    <Step n={3} title={<span>cross-reference<br />the forms</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'how does a bone', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'inform the shape of a pen?', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>find what they share, and<br />you can transmute it</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
