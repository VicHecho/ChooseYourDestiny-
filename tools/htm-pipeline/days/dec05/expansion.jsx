function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>source.exe</span><span>day 5</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the source protocol</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'syncing… ' + Math.floor(prog * 100) + '%' : 'binaries · infinity · handshake'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const World5 = ({ x, y, r, c, spin = 0 }) => <g fill="none" stroke={c}><circle cx={x} cy={y} r={r} strokeWidth="6" fill="rgba(3,10,58,.85)" />{[-0.5, 0, 0.5].map(k => <ellipse key={'a' + k} cx={x} cy={y + k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.12} strokeWidth="2" />)}{[0, 60, 120].map(k => <ellipse key={'b' + k} cx={x} cy={y} rx={Math.abs(r * Math.cos((k + spin) * Math.PI / 180))} ry={r} strokeWidth="2" />)}</g>;

// the fundamental binaries: sky above and Earth below, then they turn round and trade places, two halves of one system
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 790, rot = 180 * w9(T, s + 1.6, 2, Easing.easeInOutCubic);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <g transform={'rotate(' + rot + ' 540 ' + cy + ')'}>
        <path d={'M 260 ' + cy + ' A 280 280 0 0 1 820 ' + cy} fill="rgba(159,212,255,.08)" stroke={ICE} strokeWidth="6" />
        <path d={'M 260 ' + cy + ' A 280 280 0 0 0 820 ' + cy} fill="rgba(125,255,196,.08)" stroke="#7dffc4" strokeWidth="6" />
        <text x={540} y={cy - 120} textAnchor="middle" style={{ font: '400 40px ' + W9.type, fill: ICE }} transform={'rotate(' + (-rot) + ' 540 ' + (cy - 130) + ')'}>sky</text>
        <text x={540} y={cy + 150} textAnchor="middle" style={{ font: '400 40px ' + W9.type, fill: '#7dffc4' }} transform={'rotate(' + (-rot) + ' 540 ' + (cy + 140) + ')'}>Earth</text>
      </g>
      <line x1={220} y1={cy} x2={860} y2={cy} stroke="#ffffff" strokeWidth="3" />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{rot < 170 ? 'the sky implies the Earth' : 'below can be above'}</Tag>
    <Header T={T} s={s} kicker="perceive the" title="binaries" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'not opposites', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'but linked variables', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>one single<br />system</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the infinity patch: an infinity loop draws itself around the World, and the World renders as infinite
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, draw = w9(T, s + 0.8, 2, Easing.easeInOutCubic), cy = 800;
  const INF = 'M 540 ' + cy + ' C 640 ' + (cy - 200) + ', 920 ' + (cy - 200) + ', 920 ' + cy + ' S 640 ' + (cy + 200) + ', 540 ' + cy + ' C 440 ' + (cy - 200) + ', 160 ' + (cy - 200) + ', 160 ' + cy + ' S 440 ' + (cy + 200) + ', 540 ' + cy;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={INF} fill="none" stroke={draw > 0.98 ? '#7dffc4' : ICE} strokeWidth="8" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - draw} />
      <World5 x={540} y={cy} r={110} c={draw > 0.98 ? '#7dffc4' : '#ffffff'} spin={t * 30} />
      {draw > 0.98 && [0, 1, 2].map(k => <circle key={k} cx={540} cy={cy} r={130 + ((t * 70 + k * 70) % 210)} fill="none" stroke="#7dffc4" strokeWidth="2" opacity={1 - ((t * 70 + k * 70) % 210) / 210} />)}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{draw < 0.98 ? 'apply infinity to the World' : 'the World · renders infinite'}</Tag>
    <Header T={T} s={s} kicker="apply the" title="infinity patch" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'walk the path of your spirit', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'apply infinity to the World', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>admin rights:<br />co-creator</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the source handshake: a hand reaches out, and the Source turns out to be close, a light right beside it, radiating
function Time5() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 760, reach = w9(T, s + 0.8, 1.6, Easing.easeInOutCubic), near = w9(T, s + 2, 1.6, Easing.easeInOutCubic);
  const lx = lerp(900, 660, near), ly = lerp(420, cy - 40, near);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <div style={{ position: 'absolute', left: lx - 150, top: ly - 150, width: 300, height: 300, borderRadius: '50%', background: 'radial-gradient(circle,#ffffff,rgba(207,232,255,.6) 35%,transparent 70%)', transform: 'scale(' + (0.6 + 0.4 * near + 0.05 * Math.sin(t * 3)) + ')' }}></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {near > 0.5 && [0, 1, 2].map(k => <circle key={k} cx={lx} cy={ly} r={100 + ((t * 60 + k * 50) % 150)} fill="none" stroke="#ffd37a" strokeWidth="3" opacity={(1 - ((t * 60 + k * 50) % 150) / 150) * near} />)}
      <path d={'M 180 1080 Q 260 ' + (cy + 120) + ' ' + lerp(300, 520, reach) + ' ' + lerp(cy + 160, cy, reach)} fill="none" stroke="#ffffff" strokeWidth="14" strokeLinecap="round" />
      <circle cx={lerp(300, 520, reach)} cy={lerp(cy + 160, cy, reach)} r={34} fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="6" />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{near < 0.98 ? 'extend your access request' : 'the Source · close · radiating love'}</Tag>
    <Header T={T} s={s} kicker="source" title="handshake" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'not a distant server', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'a local, accessible process', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the Universe<br />is your ally</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// elevated privileges: terminal; correction tool, creation tool, an eternity; run co_creator.exe? Y; white out
function Now5() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; correction tool · debug anytime</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; creation tool · compile anywhere</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; time · an eternity</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> run co_creator.exe?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="elevated" title="privileges" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>create as<br />The Source creates</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>harmony for your<br />entire system</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
