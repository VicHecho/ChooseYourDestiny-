// ── day 5 (december): network resonance & co-creator sync ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>relay.exe</span><span>day 5</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>network resonance</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; co-creator sync</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'relaying… ' + Math.floor(clamp(prog) * 100) + '%' : 'focus · trace · inject'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'causal chain protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="cascade" p={p} size={150} seed={3105} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'hack the cascade', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'of reality', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'every interaction', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'changes the code', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'cause and effect', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>trace the stream,<br />inject your command</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the secondary<br />relay protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['node: primary', 'relay: secondary', 'mode: cascade'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'target the echo', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>of your own<br />energy signature</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the network: one primary node in the middle and five secondary nodes around it
const NODES5 = [[260, 640], [820, 620], [180, 980], [900, 1000], [540, 1060]];
const PN5 = [540, 800];

// step 1, the primary node: your attention uploads into an object, and it starts broadcasting to the nodes around it
function Event5() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, up = w9(T, s + 0.8, 1.2), relay = w9(T, s + 2.4, 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {NODES5.map(([x, y], i) => <g key={i}>{relay > 0.05 && <line x1={PN5[0]} y1={PN5[1]} x2={lerp(PN5[0], x, relay)} y2={lerp(PN5[1], y, relay)} stroke={ICE} strokeWidth="3" strokeDasharray="10 8" strokeDashoffset={-t * 50} />}<circle cx={x} cy={y} r={30} fill="rgba(3,10,58,.9)" stroke={relay > 0.98 ? ICE : 'rgba(159,212,255,.4)'} strokeWidth="4" /></g>)}
      <rect x={PN5[0] - 60} y={PN5[1] - 60} width={120} height={120} fill={'rgba(125,255,196,' + (0.05 + 0.25 * up) + ')'} stroke={up > 0.98 ? '#7dffc4' : '#ffffff'} strokeWidth="6" transform={'rotate(45 ' + PN5[0] + ' ' + PN5[1] + ')'} />
      {up > 0.02 && up < 0.98 && <circle cx={lerp(540, PN5[0], up)} cy={lerp(520, PN5[1], up)} r={14} fill="#7dffc4" />}
      {relay > 0.05 && [0, 1].map(k => <circle key={k} cx={PN5[0]} cy={PN5[1]} r={90 + ((t * 80 + k * 60) % 140)} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={1 - ((t * 80 + k * 60) % 140) / 140} />)}
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{relay < 0.5 ? 'your attention · uploads into it' : 'it becomes a relay'}</Tag>
    <Step n={1} title={<span>establish the<br />primary node</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'focus on any object', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'trace where your data flows', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>it broadcasts you<br />to everything nearby</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2, the cascade hack: focus on the streams themselves; the result rides out along them and every node turns green
function Law5() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, inj = w9(T, s + 1.6, 0.8, Easing.easeOutBack), ride = w9(T, s + 2.6, 2.2, Easing.easeInOutCubic);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID5 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {NODES5.map(([x, y], i) => <g key={i}><line x1={PN5[0]} y1={PN5[1]} x2={x} y2={y} stroke={ride > 0.98 ? '#7dffc4' : ICE} strokeWidth="4" strokeDasharray="10 8" strokeDashoffset={-t * 60} />{ride > 0.02 && ride < 0.98 && <circle cx={lerp(PN5[0], x, ride)} cy={lerp(PN5[1], y, ride)} r={12} fill="#7dffc4" />}<circle cx={x} cy={y} r={30} fill={ride > 0.98 ? 'rgba(125,255,196,.3)' : 'rgba(3,10,58,.9)'} stroke={ride > 0.98 ? '#7dffc4' : ICE} strokeWidth="4" /></g>)}
      <rect x={PN5[0] - 50} y={PN5[1] - 50} width={100} height={100} fill="rgba(125,255,196,.2)" stroke="#7dffc4" strokeWidth="5" transform={'rotate(45 ' + PN5[0] + ' ' + PN5[1] + ')'} />
      {inj > 0.02 && <g transform={'translate(' + PN5[0] + ' ' + PN5[1] + ') scale(' + inj * 0.8 + ')'}><path d="M -28 0 L -6 22 L 32 -22" fill="none" stroke="#ffffff" strokeWidth="10" strokeLinecap="round" strokeLinejoin="round" /></g>}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{ride < 0.05 ? 'focus on the stream itself' : (ride < 0.98 ? 'your result · riding the echo' : 'your command · in the network')}</Tag>
    <Step n={2} title={<span>execute the<br />cascade hack</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'focus on the data stream', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'hold your result in mind', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>executed through the<br />system’s own channels</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
