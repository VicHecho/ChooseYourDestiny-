// ── day 22 (cycle two): perpetual creation & the architecture of love ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>creation.exe</span><span>day 22</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>perpetual creation</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the architecture of love</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog < 1 ? ((prog * 2) % 1) * 100 : 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'regenerating… pass ' + (1 + Math.floor(Math.max(0, prog) * 2)) : 'renew · create · love'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the recursive', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'creation protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="renew" p={p} size={150} seed={2222} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'concepts that keep', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 're-creating themselves', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'focus on Eternity', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'and infinite space', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'a direct handshake', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>with the engine of<br />continuous creation</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the eternal<br />feedback loop</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['construct: eternity', 'field: infinite', 'mode: renew'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'sync with the self-regenerating', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>core of existence</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// lemniscate point at phase u (0..1), centred on (cx, cy)
const lem = (u, cx, cy, a) => { const t = u * 2 * Math.PI, d = 1 + Math.sin(t) * Math.sin(t); return [cx + a * Math.cos(t) / d, cy + a * Math.sin(t) * Math.cos(t) / d]; };
const lemPath = (cx, cy, a) => Array.from({ length: 121 }, (_, k) => { const [x, y] = lem(k / 120, cx, cy, a); return (k ? 'L ' : 'M ') + x.toFixed(1) + ' ' + y.toFixed(1); }).join(' ');

// step 1: select a self-renewing construct; an infinity loop traces itself over and over while rings of space keep regenerating outward
function Event22() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.4, cy = 760, draw = w9(T, s + 0.3, 1.4), pass = Math.floor(Math.max(0, t - 0.3) / 1.4);
  const [hx, hy] = lem(((t - 0.3) / 1.4) % 1, 540, cy, 330);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {[0, 1, 2, 3].map(k => { const r = ((t * 0.35 + k / 4) % 1); return <circle key={k} cx={540} cy={cy} r={120 + r * 420} fill="none" stroke={ICE} strokeWidth="3" opacity={(1 - r) * 0.6} />; })}
      <path d={lemPath(540, cy, 330)} fill="none" stroke={pass > 0 ? '#7dffc4' : ICE} strokeWidth="10" strokeLinecap="round" pathLength="1" strokeDasharray="1" strokeDashoffset={pass > 0 ? 0 : 1 - draw} opacity={0.9} />
      <circle cx={hx} cy={hy} r={18} fill="#ffffff" />
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{'eternity · re-created · pass ' + (pass + 1)}</Tag>
    <Tag x={540} y={1250} center o={w9(T, s + 3.2, 0.3)}>infinite space · always renewing</Tag>
    <Step n={1} title={<span>select a self-<br />renewing construct</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'concentrate on Eternity', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2, 'or infinite space', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={54} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>a concept that keeps<br />re-creating itself</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2: engage the creation stream; build the result as a glowing core, then plug it into the endless loop where it rides every pass
function Law22() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, cy = 760, buildP = w9(T, s + 0.8, 2.6, Easing.easeOutCubic), plug = w9(T, mid + 0.1, 1.2, Easing.easeInOutCubic);
  const ride = Math.max(0, T - mid - 1.3), [lx, ly] = lem((ride / 1.6) % 1, 540, cy, 330);
  const cx0 = 540, cy0 = 1060, x = plug < 1 ? lerp(cx0, 540 + 330, plug) : lx, y = plug < 1 ? lerp(cy0, cy, plug) : ly;
  const passes = Math.floor(ride / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID22 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={lemPath(540, cy, 330)} fill="none" stroke={ICE} strokeWidth="8" opacity={0.75} />
      <path d={lemPath(540, cy, 330)} fill="none" stroke="#7dffc4" strokeWidth="5" strokeDasharray="22 30" strokeDashoffset={-t * 120} opacity={0.8} />
      {[0, 1, 2, 3, 4, 5].map(k => { const a = k * Math.PI / 3 + t * 0.6, r = 70 * (1 - buildP) + 8; return <circle key={k} cx={x + Math.cos(a) * r} cy={y + Math.sin(a) * r} r={8} fill={W9.glow} opacity={1 - plug} />; })}
      <circle cx={x} cy={y} r={14 + 32 * buildP} fill={plug >= 1 ? '#7dffc4' : '#ffffff'} opacity={0.35 + 0.65 * buildP} />
      {plug >= 1 && <circle cx={x} cy={y} r={60 + 10 * Math.sin(t * 6)} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={0.6} />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{t < 5.6 ? (buildP < 0.98 ? 'building your result · ' + Math.round(buildP * 100) + '%' : 'result · held') : (plug < 1 ? 'plugging in…' : 'riding the stream · re-made x' + (passes + 1))}</Tag>
    <Step n={2} title={<span>engage the<br />creation stream</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'build your desired result', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'and hold it in your mind', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>plug your command into<br />the process that is Eternity</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
