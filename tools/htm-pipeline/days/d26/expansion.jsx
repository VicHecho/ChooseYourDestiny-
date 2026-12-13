function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>engine.exe</span><span>day 26</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the architect of eternity</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'expanding… ' + Math.floor(prog * 100) + '%' : 'continue · create · expand'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const lemE = (u, cx, cy, a) => { const t = u * 2 * Math.PI, d = 1 + Math.sin(t) * Math.sin(t); return [cx + a * Math.cos(t) / d, cy + a * Math.sin(t) * Math.cos(t) / d]; };
const lemD = (cx, cy, a) => Array.from({ length: 81 }, (_, k) => { const [x, y] = lemE(k / 80, cx, cy, a); return (k ? 'L ' : 'M ') + x.toFixed(1) + ' ' + y.toFixed(1); }).join(' ');

// the continuum of development: one unbroken line draws on, and each object it passes lights up as eternal
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, draw = clamp((t - 0.4) / 3.6);
  const LINE = 'M 120 900 C 260 640, 380 1000, 540 760 S 820 560, 960 700';
  const O = [[0.22, 300, 830], [0.5, 540, 760], [0.78, 790, 640]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={LINE} fill="none" stroke="#7dffc4" strokeWidth="8" strokeLinecap="round" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - draw} />
      {O.map(([u, x, y], k) => { const on = draw > u, c = on ? '#7dffc4' : ICE; return <g key={k} transform={'translate(' + x + ' ' + (y - 110) + ')'}>{k === 0 ? <rect x={-40} y={-40} width={80} height={80} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /> : k === 1 ? <polygon points="0,-48 44,30 -44,30" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /> : <circle r={42} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" />}{on && <text y={86} textAnchor="middle" style={{ font: '400 26px ' + W9.type, fill: '#7dffc4' }}>eternal</text>}</g>; })}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>development · continuous · unbroken</Tag>
    <Header T={T} s={s} kicker="the continuum of" title="development" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'one unbroken process', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'occupy yourself with the eternal', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>every action is eternal,<br />every object Eternity</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the path of the creator: many small eternity loops drift together and become one large one, shared by all
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, cy = 760, m = w9(T, s + 1, 2.6, Easing.easeInOutCubic);
  const SM = [[250, 560], [830, 560], [220, 960], [860, 960], [540, 1020], [540, 500]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {SM.map(([x, y], k) => <path key={k} d={lemD(lerp(x, 540, m), lerp(y, cy, m), lerp(70, 300, m))} fill="none" stroke={m > 0.98 ? '#7dffc4' : ICE} strokeWidth={m > 0.98 ? 8 : 4} opacity={m > 0.98 ? (k === 0 ? 1 : 0) : 0.9} />)}
      {m > 0.98 && <circle cx={lemE((t * 0.4) % 1, 540, cy, 300)[0]} cy={lemE((t * 0.4) % 1, 540, cy, 300)[1]} r={16} fill="#ffffff" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{m < 0.98 ? 'diverse Eternities' : 'one Eternity · for all'}</Tag>
    <Header T={T} s={s} kicker="the path of the" title="creator" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'from one Eternity to many', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'there is one Eternity for all', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>you are the creator of<br />whatever you need</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// applied creation: three panels light in turn; an object assembles, a body restores, one person helps another
function Time26() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, p = k => w9(T, s + 0.6 + k * 1.2, 0.8, Easing.easeOutCubic), cy = 780;
  const X = [200, 540, 880];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {X.map((x, k) => <rect key={k} x={x - 150} y={cy - 220} width={300} height={400} rx={16} fill="rgba(3,10,58,.6)" stroke={p(k) > 0.98 ? '#7dffc4' : 'rgba(159,212,255,.4)'} strokeWidth="4" />)}
      <g transform={'translate(' + X[0] + ' ' + cy + ')'}>{[[-30, 30], [30, 30], [0, -24]].map(([dx, dy], j) => <rect key={j} x={dx - 28 - (1 - p(0)) * (j - 1) * 80} y={dy - 28 - (1 - p(0)) * 90} width={56} height={56} fill="rgba(3,10,58,.9)" stroke={p(0) > 0.98 ? '#7dffc4' : '#ffffff'} strokeWidth="5" opacity={0.3 + 0.7 * p(0)} />)}</g>
      <g transform={'translate(' + X[1] + ' ' + (cy + 20) + ')'}><Me x={0} y={0} c={p(1) > 0.98 ? '#7dffc4' : 'rgba(159,212,255,.5)'} /><circle cx={0} cy={-10} r={60 + 50 * p(1)} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={p(1)} /></g>
      <g transform={'translate(' + X[2] + ' ' + (cy + 20) + ')'}><Me x={-50} y={0} c="#ffffff" sc={0.8} /><Me x={50} y={0} c={p(2) > 0.98 ? '#7dffc4' : 'rgba(159,212,255,.5)'} sc={0.8} /><line x1={-14} y1={-6} x2={20} y2={-6} stroke="#7dffc4" strokeWidth="4" strokeDasharray="6 6" opacity={p(2)} /></g>
    </svg>
    {['objects', 'the body', 'others'].map((x, k) => <div key={x} style={{ position: 'absolute', left: X[k] - 150, width: 300, top: cy + 200, textAlign: 'center', font: '400 30px/1 ' + W9.type, color: p(k) > 0.5 ? '#7dffc4' : ICE, opacity: w9(T, s + 0.4, 0.3) }}>{x}</div>)}
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{t < 4 ? 'applied creation' : 'every re-creation · levels you up'}</Tag>
    <Header T={T} s={s} kicker="applied" title="creation" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'create any object', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'your body restores itself', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the recreation of anything<br />levels you up</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the ultimate directive: terminal; do more good, bring more joy; overtake Eternity? Y; you are the creator of Eternity; white out
function Now26() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; do more good</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; bring more joy</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; create where Eternity begins</div>
      <div style={{ color: '#ffffff', fontSize: 44, marginTop: 24 }}>{typed(T, s + 2.8, '> overtake Eternity?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the ultimate" title="directive" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>you are the creator<br />of Eternity</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>and Eternity will<br />obey you, always</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
