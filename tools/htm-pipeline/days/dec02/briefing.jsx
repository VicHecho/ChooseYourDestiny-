// ── day 2 (december): precision focus & reality molding ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>calibrate.exe</span><span>day 2</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>precision focus</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; reality molding</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'calibrating… ' + Math.floor(clamp(prog) * 100) + '%' : 'focus · move · trust'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'detailed input protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="precise" p={p} size={150} seed={3102} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'from the macro', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'to the micro', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'one point', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'of precise', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'control', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>creation meets<br />precision</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the calibration<br />point</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['point: little finger', 'hand: right', 'runs: 1–10x'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'channel your intent', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>through a single,<br />focused output</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a right hand, back view: palm and five fingers; the little finger (rightmost) can glow and tap
const Hand2 = ({ x, y, glow = 0, tap = 0, c = '#ffffff' }) => {
  const F = [[-120, 40, 150, -40], [-62, -30, 190, 0], [-4, -50, 210, 0], [54, -30, 190, 0], [112, 10, 150, 0]];
  return <g transform={'translate(' + x + ' ' + y + ')'}>
    <rect x={-150} y={60} width={300} height={260} rx={70} fill="rgba(3,10,58,.9)" stroke="rgba(159,212,255,.6)" strokeWidth="5" />
    {F.map(([fx, fy, h, rot], i) => { const little = i === 4, dy = little ? -18 * tap : 0; return <rect key={i} x={fx - 24} y={fy - h + 90 + dy} width={48} height={h} rx={24} fill={little ? 'rgba(125,255,196,' + (0.1 + 0.4 * glow) + ')' : 'rgba(3,10,58,.9)'} stroke={little ? c : 'rgba(159,212,255,.5)'} strokeWidth={little ? 6 : 4} transform={'rotate(' + rot + ' ' + fx + ' ' + (fy + 90) + ')'} />; })}
  </g>;
};

// step 1, singular focus: all awareness goes to the little finger of the right hand, while the result is held above
function Event2() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, glow = w9(T, s + 1, 1.2), hold = w9(T, s + 2.4, 1, Easing.easeOutBack);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Hand2 x={460} y={700} glow={glow * (0.7 + 0.3 * Math.sin(t * 4))} c={glow > 0.5 ? '#7dffc4' : '#ffffff'} />
      {hold > 0.05 && <g opacity={hold}><line x1={572} y1={620} x2={790} y2={580} stroke="#7dffc4" strokeWidth="3" strokeDasharray="8 8" strokeDashoffset={-t * 40} /><circle cx={865} cy={580} r={75 * hold} fill="rgba(125,255,196,.15)" stroke="#ffffff" strokeWidth="5" /><path d="M 835 580 L 858 603 L 898 557" fill="none" stroke="#7dffc4" strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" /></g>}
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{hold < 0.5 ? 'the little finger · right hand' : 'hold the final result'}</Tag>
    <Step n={1} title={<span>initiate<br />singular focus</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'all awareness on one finger', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'hold the result in mind', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>one precise point<br />of control</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2, dynamic calibration: the finger moves and taps, and the signal running from it smooths from noise into a clean wave
function Law2() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, clean = w9(T, s + 1.8, 2.6, Easing.easeInOutCubic), tap = Math.max(0, Math.sin(t * 5)), y0 = 530;
  const pts = Array.from({ length: 80 }, (_, i) => { const x = 120 + i * 10.5, n = Math.sin(i * 1.7 + t * 9) * 40 + Math.sin(i * 3.1 - t * 7) * 30, w = Math.sin(i * 0.25 - t * 4) * 60; return x + ' ' + (y0 + lerp(n, w, clean)); }).join(' L ');
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID2 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={'M ' + pts} fill="none" stroke={clean > 0.98 ? '#7dffc4' : (clean > 0.5 ? ICE : '#ff7aa8')} strokeWidth="5" />
      <Hand2 x={540} y={830} glow={0.6 + 0.4 * tap} tap={tap} c="#7dffc4" />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{clean < 0.5 ? 'move it · touch · feel' : (clean < 0.98 ? 'no signal interference' : 'a clean, harmonious stream')}</Tag>
    <Step n={2} title={<span>engage dynamic<br />calibration</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'you don’t need to stay still', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'once, twice or ten times', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>trust your<br />intuition.exe</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
