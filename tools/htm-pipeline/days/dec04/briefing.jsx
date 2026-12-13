// ── day 4 (december): data sphere & unified worldconstruct ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>sphere.exe</span><span>day 4</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>data sphere</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; unified worldconstruct</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'caching… ' + Math.floor(clamp(prog) * 100) + '%' : 'core · sphere · input'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'crystal data cache', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="crystal" p={p} size={150} seed={3104} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'nature’s original', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'data storage', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'a crystal, a stone', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'or one grain', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'of sand', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>stable, structured<br />and enduring</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the information<br />sphere protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['core: mineral', 'field: sphere', 'mode: control'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'build a reality bubble', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>around a<br />mineral core</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a crystal: a hexagonal prism seen from the side, with facet lines; glow fills it
const Crystal4 = ({ x, y, sc = 1, c = '#ffffff', glow = 0 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} fill={'rgba(125,255,196,' + (0.06 + 0.3 * glow) + ')'} stroke={c} strokeWidth="5" strokeLinejoin="round">
  <path d="M 0 -120 L 50 -70 L 50 70 L 0 120 L -50 70 L -50 -70 Z" />
  <path d="M -50 -70 L 0 -30 L 50 -70 M 0 -30 L 0 120" fill="none" strokeWidth="3" />
</g>;

// step 1, select your mineral core: a crystal, a stone and a grain of sand; the crystal is chosen and moves to the centre
function Event4() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, pick = w9(T, s + 2.6, 1.2, Easing.easeInOutCubic), cy = 780;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Crystal4 x={lerp(260, 540, pick)} y={cy} sc={lerp(0.9, 1.4, pick)} c={pick > 0.98 ? '#7dffc4' : '#ffffff'} glow={pick} />
      <ellipse cx={540} cy={cy + 40} rx={90} ry={60} fill="rgba(3,10,58,.9)" stroke={ICE} strokeWidth="5" opacity={1 - pick} />
      <circle cx={820} cy={cy + 60} r={14} fill={ICE} opacity={1 - pick} />
    </svg>
    {pick < 0.3 && [['crystal', 260], ['stone', 540], ['sand', 820]].map(([w, x]) => <div key={w} style={{ position: 'absolute', left: x - 120, width: 240, top: 960, textAlign: 'center', font: '400 30px/1 ' + W9.type, color: ICE, opacity: w9(T, s + 0.8, 0.3) * (1 - pick / 0.3) }}>{w}</div>)}
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{pick < 0.5 ? 'a crystal · a stone · a grain of sand' : 'your mineral core'}</Tag>
    <Step n={1} title={<span>select your<br />mineral core</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'nature’s data storage', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'stable and enduring', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>even one grain<br />of sand works</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// steps 2-3, the sphere: light and data form a sphere around the crystal, and the result is placed inside it
function Law4() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, grow = w9(T, s + 0.6, 1.6, Easing.easeOutBack), place = w9(T, s + 3, 1.4, Easing.easeInOutCubic), cy = 830, R = 265;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID4 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={540} cy={cy} r={R * grow} fill="rgba(125,255,196,.08)" stroke="#ffffff" strokeWidth="5" />
      {grow > 0.5 && Array.from({ length: 14 }, (_, i) => { const a = i / 14 * Math.PI * 2 + t * (i % 2 ? 0.6 : -0.4), rr = R * (0.55 + 0.3 * ((i * 7) % 5) / 5); return <text key={i} x={540 + Math.cos(a) * rr} y={cy + Math.sin(a) * rr} textAnchor="middle" style={{ font: '400 26px ' + W9.type, fill: ICE, opacity: 0.7 }}>{(i * 3) % 2}</text>; })}
      <Crystal4 x={540} y={cy + 60} sc={0.8} c="#7dffc4" glow={0.5} />
      {place > 0.02 && <g transform={'translate(' + lerp(900, 640, place) + ' ' + lerp(460, cy - 120, place) + ') scale(' + lerp(1, 0.7, place) + ')'}><circle r={70} fill="rgba(125,255,196,.18)" stroke="#ffffff" strokeWidth="5" /><path d="M -28 0 L -6 22 L 32 -22" fill="none" stroke="#7dffc4" strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" /></g>}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{place < 0.5 ? 'a sphere of light and information' : 'your result · placed inside'}</Tag>
    <Step n={2} title={<span>build the sphere,<br />place your result</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'a localized reality editor', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'assemble your result inside', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>you’re not wishing,<br />you’re placing</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
