// ── day 27 (cycle two): dynamic evolution & the ecology of help ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>iterate.exe</span><span>day 27</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>dynamic evolution</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the ecology of help</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'upgrading… v' + (1 + clamp(prog) * 0.9).toFixed(1) : 'merge · evolve · weave'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the progressive', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'iteration protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="upgrade" p={p} size={140} seed={2727} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'revisit day 9', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'range compression', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'add one new parameter', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'continuous development', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'that never stops', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>inject evolution into<br />the unified field</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the evolving<br />unity protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['range: compressed', 'field: unified', 'mode: grow'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'unify, then keep it growing', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>perpetual growth</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

const FAR = Array.from({ length: 14 }, (_, k) => { const a = k / 14 * 2 * Math.PI + 0.3; const r = 300 + (k * 53 % 5) * 24; return [Math.cos(a) * r, Math.sin(a) * r * 0.8]; });

// steps 1 and 2: range compression (far points pulled in until they sit on the near ring, the same size as near); then every point starts upgrading
function Event27() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 3.6, pull = w9(T, s + 0.6, 2.6, Easing.easeInOutCubic), grow = Math.max(0, t - 3.8), cy = 780;
  const ver = (1 + Math.floor(grow / 0.6) * 0.1).toFixed(1);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={540} cy={cy} r={180} fill="none" stroke={ICE} strokeWidth="4" strokeDasharray="12 10" />
      {FAR.map(([x, y], k) => { const a = Math.atan2(y, x), nx = Math.cos(a) * 180, ny = Math.sin(a) * 180, px = 540 + lerp(x, nx, pull), py = cy + lerp(y, ny, pull), r = lerp(6, 18, pull) + (grow > 0 ? 4 * Math.sin(grow * 4 + k) + Math.min(10, grow * 3) : 0); return <g key={k}><circle cx={px} cy={py} r={r} fill={grow > 0 ? '#7dffc4' : '#ffffff'} />{grow > 0 && <circle cx={px} cy={py} r={r + 10 + ((grow * 30 + k * 7) % 30)} fill="none" stroke="#7dffc4" strokeWidth="2" opacity={0.5} />}</g>; })}
      <circle cx={540} cy={cy} r={34} fill="#ffffff" />
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{t < 3.8 ? 'far → near · ' + Math.round(pull * 100) + '%' : 'unified field · upgrading · v' + ver}</Tag>
    <div style={{ opacity: out(T, mid, 0.3) }}><Step n={1} title={<span>re-initiate range<br />compression</span>} T={T} at={s + 0.1} /></div>
    <div style={{ opacity: w9(T, mid, 0.3) }}><Step n={2} title={<span>engage the<br />development stream</span>} T={T} at={mid} /></div>
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'pull the farthest reaches', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'into your near awareness', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>then see it all upgrading,<br />never static</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 3: integrate the command; your result threads through the ring as a glowing line, woven into the growing field
function Law27() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, weave = w9(T, s + 1, 4, Easing.easeInOutCubic), cy = 780;
  const pts = Array.from({ length: 15 }, (_, k) => { const [x, y] = k < 14 ? FAR[k] : FAR[0], a = Math.atan2(y, x); return [540 + Math.cos(a) * 180, cy + Math.sin(a) * 180]; });
  const thread = 'M 540 ' + cy + ' ' + pts.map(([x, y], k) => 'L ' + x.toFixed(1) + ' ' + y.toFixed(1) + ' L 540 ' + cy).join(' ');
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID27 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={540} cy={cy} r={180 + 8 * Math.sin(t * 2)} fill="none" stroke="#7dffc4" strokeWidth="4" />
      <path d={thread} fill="none" stroke="#ffffff" strokeWidth="3" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - weave} opacity={0.8} />
      {pts.slice(0, 14).map(([x, y], k) => <circle key={k} cx={x} cy={y} r={14 + 4 * Math.sin(t * 4 + k)} fill="#7dffc4" />)}
      <circle cx={540} cy={cy} r={30 + 14 * weave} fill="#ffffff" />
      {weave > 0.98 && [0, 1].map(k => <circle key={k} cx={540} cy={cy} r={200 + ((t * 70 + k * 90) % 180)} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={0.5 - ((t * 70 + k * 90) % 180) / 400} />)}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{weave < 0.98 ? 'weaving your result · ' + Math.round(weave * 100) + '%' : 'your result · part of the evolution'}</Tag>
    <Step n={3} title={<span>integrate<br />the command</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'weave your desired result', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'into the growing field', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>a harmonious,<br />progressive evolution</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
