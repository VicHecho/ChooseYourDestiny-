// ── day 28 (cycle two): recursive evolution & the creator's gaze ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>recurse.exe</span><span>day 28</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>recursive evolution</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the creator's gaze</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'recursing… x' + (1 + Math.floor(clamp(prog) * 2)) : 'repeat · multiply · deepen'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the iterative', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'depth protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="deepen" p={p} size={150} seed={2828} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'return to day 8', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'the consequence engine', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, '28 is 2 x 8', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'not a copy', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'an amplified hack', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>mastery is reinventing<br />what you already have</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the amplified<br />wake protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['source: day 8', 'mode: x2', 'layer: new'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'revisit the consequences', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>from an evolved<br />perspective</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a boat moving right to left at (bx, by), leaving a V-shaped wake behind it; layers = how many echo lines each arm carries
const Wake = ({ bx, by, t, layers = 1, c = ICE, deep = 0 }) => <g>
  {Array.from({ length: layers }, (_, L) => [-1, 1].map(d => <path key={L + '' + d} d={'M ' + (bx + 60) + ' ' + by + ' L ' + (bx + 520 + L * 40) + ' ' + (by + d * (150 + L * 60))} fill="none" stroke={L ? '#7dffc4' : c} strokeWidth={L ? 3 : 5} strokeDasharray="18 12" strokeDashoffset={t * 60} opacity={L ? 0.5 + 0.5 * deep : 0.9} />))}
  {deep > 0 && [0, 1, 2].map(k => <ellipse key={'r' + k} cx={bx + 260 + k * 110} cy={by} rx={40 + k * 30 + 10 * Math.sin(t * 3 + k)} ry={14 + k * 8} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={deep * 0.7} />)}
  <path d={'M ' + (bx - 70) + ' ' + by + ' L ' + (bx + 60) + ' ' + (by - 30) + ' L ' + (bx + 60) + ' ' + (by + 30) + ' Z'} fill="rgba(3,10,58,.95)" stroke="#ffffff" strokeWidth="5" />
</g>;

// step 1: re-initiate the wake protocol; a boat crosses the water and the focus box sits on its wake, not the boat
function Event28() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.4, bx = lerp(560, 260, clamp(t / 7)), by = 780, box = w9(T, s + 1.6, 0.5);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {[620, 700, 860, 940].map(y => <line key={y} x1={60} y1={y} x2={1020} y2={y} stroke="rgba(159,212,255,.18)" strokeWidth="2" />)}
      <Wake bx={bx} by={by} t={t} />
      <rect x={bx + 190} y={by - 160} width={260} height={320} fill="none" stroke="#7dffc4" strokeWidth="5" opacity={box} />
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{box < 0.5 ? 'an event · a moving boat' : 'focus · the wake, not the boat'}</Tag>
    <Step n={1} title={<span>re-initiate the<br />wake protocol</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'go back to day 8', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'focus on the consequences', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the wake of a boat,<br />a fallen leaf</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2: apply the multiplier; the same wake is seen again, and a second layer and deeper ripples appear inside it
function Law28() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, deep = w9(T, s + 1.6, 2.6, Easing.easeInOutCubic), bx = 300, by = 780;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID28 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Wake bx={bx} by={by} t={t} layers={deep > 0.05 ? 3 : 1} deep={deep} />
    </svg>
    <div style={{ position: 'absolute', left: 760, top: 470, font: '400 120px/1 ' + W9.type, color: '#7dffc4', opacity: deep, textShadow: '0 0 30px #7dffc4' }}>×2</div>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{deep < 0.5 ? 'layer 1 · the wake' : (t < 5.6 ? 'layer 2 · a deeper connection' : 'your perception · expanded')}</Tag>
    <Step n={2} title={<span>apply the<br />multiplier effect</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'change your angle of perception', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'find a new layer of meaning', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>the reinterpretation<br />is the multiplier</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
