// ── day 20 (cycle two): distant awakening & the steward's call ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>salvation.exe</span><span>day 20</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 76px/1.05 ' + W9.serif, color: W9.white }}>distant awakening</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the steward's call</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'awakening… ' + Math.floor(clamp(prog) * 100) + '%' : 'distant · soul · signal'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'use the distant reaches', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'of your consciousness', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="awaken" p={p} size={150} seed={2020} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'not for personal gain', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'but to wake others', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'you become a node', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'in the network of', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'universal salvation', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>a catalyst for<br />their awakening</Serif>
    </Floor>
  </div></Shot>;
}

function Hack() {
  const { T } = useComposition(); const [s, e] = S('Hack');
  const scan = ((T - s) * 0.35) % 1;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Flash T={T} t={s + 0.5} o={0.35} />
    <Col top={200} gap={20}>
      <Glow size={44} style={{ letterSpacing: '0.2em' }}>{typed(T, s + 0.1, 'primary hack', 18)}</Glow>
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the inherent<br />knowledge protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: scan * 586, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['mode: conduit', 'link: soul', 'stream: awakening'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'not teaching, but reminding', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>not uploading,<br />but unlocking</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 1: access distant consciousness; awareness rings ripple out from a figure until they reach the far stars and light them
function Event20() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.4, reach = w9(T, s + 0.8, 3.2);
  const FAR = Array.from({ length: 14 }, (_, k) => { const a = k * 2.39996 + 0.4, r = 300 + 90 * ((k * 5) % 3); return [540 + r * Math.cos(a), 720 + r * Math.sin(a) * 0.8, r]; });
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {[0, 1, 2, 3].map(k => { const ph = ((t * 0.35 + k / 4) % 1), r = 60 + ph * 460 * reach; return <ellipse key={k} cx={540} cy={740} rx={r} ry={r * 0.8} fill="none" stroke={ICE} strokeWidth={4} strokeDasharray="14 12" opacity={(1 - ph) * reach} />; })}
      {FAR.map(([x, y, r], k) => { const on = reach * 520 > r; return <circle key={k} cx={x} cy={y} r={on ? 14 : 8} fill={on ? '#7dffc4' : 'rgba(159,212,255,.5)'} />; })}
      <Fig x={540} y={790} />
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>awareness · projected</Tag>
    <Tag x={540} y={1250} center o={w9(T, s + 3.2, 0.3)}>distant reaches · online</Tag>
    <Step n={1} title={<span>access distant<br />consciousness</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'project your awareness', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2, 'to the distant reaches', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={54} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>far past where<br />your body stands</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// steps 2 and 3: a soul-to-soul link lights a key that was already inside the other person; then the signal broadcasts and every point on the World lights up
function Law20() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, link = w9(T, s + 0.8, 1.6), key = w9(T, s + 2.6, 1.2), wave = w9(T, mid + 0.2, 3.2);
  const DOTS = Array.from({ length: 26 }, (_, k) => { const a = k * 2.39996, r = 210 * Math.sqrt(((k * 7) % 26) / 26); return [540 + r * Math.cos(a), 720 + r * Math.sin(a), Math.hypot(r * Math.cos(a), r * Math.sin(a))]; });
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID20 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <g opacity={1 - w9(T, mid - 0.3, 0.5)}>
        <Fig x={300} y={780} />
        <Fig x={780} y={780} c={key > 0.5 ? '#7dffc4' : ICE} />
        <line x1={330} y1={740} x2={lerp(330, 750, link)} y2={740} stroke="#7dffc4" strokeWidth="5" strokeDasharray="16 10" strokeDashoffset={-t * 40} />
        <circle cx={780} cy={760} r={14 + 26 * key} fill={'rgba(125,255,196,' + (0.25 + 0.6 * key) + ')'} stroke="#ffffff" strokeWidth="4" />
        <circle cx={780} cy={760} r={60 * key} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={1 - key * 0.6} />
      </g>
      <g opacity={w9(T, mid, 0.5)}>
        <circle cx={540} cy={720} r={240} fill="rgba(18,56,255,.15)" stroke={ICE} strokeWidth="5" />
        <ellipse cx={540} cy={720} rx={110} ry={240} fill="none" stroke={W9.glow} strokeWidth="3" />
        <ellipse cx={540} cy={720} rx={240} ry={60} fill="none" stroke={W9.glow} strokeWidth="3" />
        {[0, 1, 2].map(k => { const ph = (t * 0.4 + k / 3) % 1; return <circle key={k} cx={540} cy={720} r={20 + ph * 300 * wave} fill="none" stroke="#7dffc4" strokeWidth="4" opacity={(1 - ph) * wave} />; })}
        {DOTS.map(([x, y, d], k) => <circle key={k} cx={x} cy={y} r={8} fill={wave * 260 > d ? '#7dffc4' : 'rgba(159,212,255,.5)'} />)}
      </g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{t < 5.6 ? 'soul-to-soul · key already inside' : 'awakening signal · non-local · everyone'}</Tag>
    <div style={{ opacity: out(T, mid, 0.3) }}><Step n={2} title={<span>soul-to-soul<br />interface</span>} T={T} at={s + 0.1} /></div>
    <div style={{ opacity: w9(T, mid, 0.3) }}><Step n={3} title={<span>broadcast the<br />awakening signal</span>} T={T} at={mid} /></div>
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'help them recognize', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'what their soul already knows', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>success for everyone,<br />wherever they are</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

