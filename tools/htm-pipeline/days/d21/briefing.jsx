// ── day 21 (cycle two): reverse temporal stream & the architect's hand ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>rewind.exe</span><span>day 21</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>reverse temporal stream</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the architect's hand</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3, display: 'flex', justifyContent: 'flex-end' }}><div style={{ width: ((1 - clamp(prog)) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'rewinding… ' + Math.ceil((1 - clamp(prog)) * 31) : 'sequence · time · build'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'engage the fundamental code', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'of sequence and time', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="rewind" p={p} size={150} seed={2121} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'concentrate on numbers', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'running backwards', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'reverse engineer processes', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'rewind events', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'within the simulation', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>restructure timelines<br />and outcomes</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the descending<br />sequence protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['mode: rewind', 'range: 1–31', 'start: intuition'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'reverse the numerical signature', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>and the flow of<br />events follows</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 1: generate a descending sequence; numbers fall in a column, counting down, while a clock hand runs backwards
function Event21() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.4, START = 16, N = 7, k = Math.min(N - 1, Math.floor(Math.max(0, t - 0.6) / 0.55));
  const ang = -90 - 360 * (k / 12) - 30 * clamp((t - 0.6) % 0.55 / 0.55);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={700} cy={760} r={190} fill="rgba(3,10,58,.85)" stroke={ICE} strokeWidth="6" />
      {Array.from({ length: 12 }, (_, j) => { const a = (j * 30 - 90) * Math.PI / 180; return <line key={j} x1={700 + 160 * Math.cos(a)} y1={760 + 160 * Math.sin(a)} x2={700 + 178 * Math.cos(a)} y2={760 + 178 * Math.sin(a)} stroke={W9.glow} strokeWidth="5" />; })}
      <line x1={700} y1={760} x2={700 + 150 * Math.cos(ang * Math.PI / 180)} y2={760 + 150 * Math.sin(ang * Math.PI / 180)} stroke="#7dffc4" strokeWidth="8" strokeLinecap="round" />
      <path d={'M 700 540 A 220 220 0 0 0 520 640'} fill="none" stroke="#7dffc4" strokeWidth="4" strokeDasharray="12 10" strokeDashoffset={t * 40} />
      <polygon points="520,640 512,612 540,622" fill="#7dffc4" />
      <circle cx={700} cy={760} r={14} fill="#ffffff" />
    </svg>
    <div style={{ position: 'absolute', left: 120, top: 560, width: 300, height: 420, overflow: 'hidden' }}>
      {Array.from({ length: N }, (_, j) => { const y = (j - k) * 110 + 160; return <div key={j} style={{ position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', font: '400 ' + (j === k ? 120 : 72) + 'px/1 ' + W9.type, color: j === k ? '#ffffff' : W9.glow, opacity: j > k ? 0 : Math.max(0.15, 1 - (k - j) * 0.35), textShadow: '0 0 18px ' + W9.blue }}>{START - j}</div>; })}
    </div>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>range · 1–31 · the days of the month</Tag>
    <Tag x={540} y={1250} center o={w9(T, s + 3.2, 0.3)}>start · chosen by intuition</Tag>
    <Step n={1} title={<span>generate a<br />descending sequence</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'count it down: 16, 15, 14…', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2, 'trust your intuition for the start', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={54} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the hack, tuned<br />to your needs</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// steps 2 and 3: a playhead rewinds along a timeline to the turning point; then a new branch builds forward from it
function Law21() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, back = w9(T, s + 0.8, 3, Easing.easeInOutCubic), grow = w9(T, mid + 0.2, 3, Easing.easeOutCubic);
  const X0 = 150, X1 = 930, Y = 760, TURN = 420, head = lerp(X1, TURN, back);
  const MARKS = [240, 330, 420, 540, 660, 780, 880];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID21 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <line x1={X0} y1={Y} x2={X1} y2={Y} stroke={ICE} strokeWidth="6" opacity={1 - 0.6 * grow} />
      <line x1={head} y1={Y} x2={X1} y2={Y} stroke="#ff7aa8" strokeWidth="6" opacity={back * (1 - grow)} strokeDasharray="14 10" />
      {MARKS.map((x, k) => <circle key={k} cx={x} cy={Y} r={x === TURN ? 18 : 10} fill={x === TURN && back > 0.98 ? '#7dffc4' : (x > head ? 'rgba(255,122,168,.6)' : '#ffffff')} />)}
      <path d={'M ' + TURN + ' ' + Y + ' C ' + (TURN + 160) + ' ' + Y + ', ' + (TURN + 220) + ' ' + (Y - 220) + ', ' + (X1 - 20) + ' ' + (Y - 260)} fill="none" stroke="#7dffc4" strokeWidth="8" strokeLinecap="round" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - grow} />
      {grow > 0.98 && <circle cx={X1 - 20} cy={Y - 260} r={22} fill="#7dffc4" />}
      <g transform={'translate(' + head + ' ' + (Y - 70) + ')'} opacity={1 - grow}><polygon points="0,0 -22,-34 22,-34" fill="#ffffff" /><line x1={0} y1={0} x2={0} y2={60} stroke="#ffffff" strokeWidth="4" /></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{t < 5.6 ? (back < 0.98 ? 'rewinding · ' + Math.round(lerp(31, 9, back)) : 'turning point · found') : 'new timeline · building'}</Tag>
    <div style={{ opacity: out(T, mid, 0.3) }}><Step n={2} title={<span>rewind<br />the event</span>} T={T} at={s + 0.1} /></div>
    <div style={{ opacity: w9(T, mid, 0.3) }}><Step n={3} title={<span>restructure<br />the outcome</span>} T={T} at={mid} /></div>
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'run the sequence backwards', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'back to where it turned', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>then build it forward,<br />your way</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
