// ── day 1 (cycle three, december): foundation & the anchored point ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>anchor.exe</span><span>day 1</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>foundation</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the anchored point</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'anchoring… ' + Math.floor(clamp(prog) * 100) + '%' : 'anchor · build · run'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'foundation protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="anchor" p={p} size={150} seed={3101} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'a new cycle starts today', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'take the red pill', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'one anchored point', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'build any reality', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'from the ground up', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>31 days, 31 exercises,<br />starting right here</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the anchored<br />point protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['point: right foot', 'mode: build', 'runs: many'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'contemplate the principle', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>from one anchored point,<br />any reality</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a right foot seen from below: sole, heel and five toes
const Sole1 = ({ x, y, c = '#ffffff', glow = 0, sc = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}>
  <path d="M -10 -150 C 70 -150 90 -60 80 10 C 72 80 60 150 10 160 C -40 168 -70 120 -64 60 C -58 0 -90 -60 -70 -110 C -60 -140 -40 -150 -10 -150 Z" fill={'rgba(125,255,196,' + (0.06 + 0.3 * glow) + ')'} stroke={c} strokeWidth="5" />
  {[[-52, -186, 20], [-12, -196, 16], [22, -190, 14], [50, -178, 12], [72, -160, 10]].map(([tx, ty, r], i) => <circle key={i} cx={tx} cy={ty} r={r} fill={'rgba(125,255,196,' + (0.06 + 0.3 * glow) + ')'} stroke={c} strokeWidth="4" />)}
</g>;

// step 1, method A (the deep hack): one anchored point on the ground, and a structure builds up from it, block by block
function Event1() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, gy = 1000, N = 10, k = Math.min(N, Math.floor(Math.max(0, t - 1.2) / 0.28));
  const rows = [4, 3, 2, 1], blocks = []; let idx = 0;
  rows.forEach((n, r) => { for (let i = 0; i < n; i++) blocks.push([540 + (i - (n - 1) / 2) * 120, gy - 60 - r * 100, idx++]); });
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <line x1={80} y1={gy} x2={1000} y2={gy} stroke={ICE} strokeWidth="4" />
      {blocks.map(([x, y, i]) => i < k ? <rect key={i} x={x - 54} y={y - 44} width={108} height={88} fill="rgba(3,10,58,.9)" stroke={k >= N ? '#7dffc4' : ICE} strokeWidth="4" /> : null)}
      <circle cx={540} cy={gy} r={18 + 6 * Math.sin(t * 5)} fill="#ffffff" />
      <circle cx={540} cy={gy} r={40} fill="none" stroke="#ffffff" strokeWidth="3" opacity={0.5} />
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{k < 1 ? 'one anchored point' : (k < N ? 'building · from the ground up' : 'any reality')}</Tag>
    <Step n={1} title={<span>method A:<br />the deep hack</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'contemplate one principle', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'from one anchored point', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>you can construct<br />any reality</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2, method B (quick execute): the sole of the right foot lights up, the result appears above, and the run counter climbs
function Law1() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, glow = w9(T, s + 0.8, 1), see = w9(T, s + 2.2, 1, Easing.easeOutBack), runs = Math.min(3, 1 + Math.floor(Math.max(0, t - 4) / 1.2));
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID1 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Sole1 x={380} y={880} c={glow > 0.5 ? '#7dffc4' : '#ffffff'} glow={glow * (0.7 + 0.3 * Math.sin(t * 4))} sc={1.05} />
      {see > 0.05 && <g opacity={see}><line x1={470} y1={700} x2={640} y2={560} stroke="#7dffc4" strokeWidth="3" strokeDasharray="8 8" strokeDashoffset={-t * 40} /><circle cx={760} cy={520} r={110 * see} fill="rgba(125,255,196,.15)" stroke="#ffffff" strokeWidth="5" /><path d={'M 715 520 L 750 555 L 815 485'} fill="none" stroke="#7dffc4" strokeWidth="10" strokeLinecap="round" strokeLinejoin="round" opacity={see} /></g>}
    </svg>
    {t > 4 && <div style={{ position: 'absolute', left: 660, top: 760, font: '400 90px/1 ' + W9.type, color: '#7dffc4', textShadow: '0 0 30px #7dffc4' }}>×{runs}</div>}
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{see < 0.5 ? 'the sole of your right foot' : (t < 4 ? 'see your result' : 'run it again · and again')}</Tag>
    <Step n={2} title={<span>method B:<br />quick execute</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'focus on your right sole', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'while you see your result', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>run it many times<br />today</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
