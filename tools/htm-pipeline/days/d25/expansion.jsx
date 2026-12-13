function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>observer.exe</span><span>day 25</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the view from nowhere</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'observing… ' + Math.floor(prog * 100) + '%' : 'within · without · eternal'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

// a figure for these scenes
const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;

// the introspective turn: thoughts drift outward, then turn and come back inside; a reflection of the figure appears in a mirror line
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 760, turn = w9(T, s + 1.8, 1.6, Easing.easeInOutCubic), refl = w9(T, s + 3, 1);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <line x1={540} y1={480} x2={540} y2={1060} stroke={ICE} strokeWidth="4" strokeDasharray="14 10" opacity={refl} />
      <Me x={370} y={cy + 40} c="#ffffff" sc={1.4} />
      <g transform={'translate(1080 0) scale(-1 1)'}><Me x={370} y={cy + 40} c="#7dffc4" sc={1.4} o={refl * 0.7} /></g>
      {[0, 1, 2, 3, 4].map(k => { const a = (k / 5 * 2 * Math.PI) + t * 0.8, r = lerp(70 + ((t * 60 + k * 30) % 160), 20, turn); return <circle key={k} cx={370 + r * Math.cos(a)} cy={cy - 60 + r * Math.sin(a)} r={10} fill="#7dffc4" opacity={0.9} />; })}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{turn < 0.98 ? 'thoughts · about yourself' : 'thoughts · inside · your reflection'}</Tag>
    <Header T={T} s={s} kicker="the introspective" title="turn" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'come to your thoughts about', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'yourself, inside yourself', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>grasp them as your<br />own reflection</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// unify your perspective: one viewing frame passes over another person, then over you; the same calm tag reads on both
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, cy = 780, u = w9(T, s + 1, 2.6, Easing.easeInOutCubic), fx = lerp(300, 780, u);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Me x={300} y={cy} c={ICE} sc={1.2} />
      <Me x={780} y={cy} c={u > 0.98 ? '#7dffc4' : '#ffffff'} sc={1.2} />
      <rect x={fx - 130} y={cy - 210} width={260} height={320} fill="none" stroke="#7dffc4" strokeWidth="5" />
      {[[-130, -210], [130, -210], [-130, 110], [130, 110]].map(([dx, dy], k) => <circle key={k} cx={fx + dx} cy={cy + dy} r={8} fill="#7dffc4" />)}
    </svg>
    <div style={{ position: 'absolute', left: 120, top: cy + 160, width: 360, textAlign: 'center', font: '400 30px/1.2 ' + W9.type, color: ICE, opacity: w9(T, s + 0.8, 0.3) }}>another</div>
    <div style={{ position: 'absolute', left: 600, top: cy + 160, width: 360, textAlign: 'center', font: '400 30px/1.2 ' + W9.type, color: ICE, opacity: w9(T, s + 0.8, 0.3) }}>you</div>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>seen with · objective compassion</Tag>
    <Header T={T} s={s} kicker="unify your" title="perspective" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'see yourself the same way', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'you see others', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>with the compassion<br />you'd offer anyone</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// become a natural phenomenon: a branch, a leaf, a drop of dew, snow on a windowsill, and you among them, all seen the same
function Time25() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 760, on = k => w9(T, s + 0.6 + k * 0.7, 0.4);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <g opacity={on(0)} stroke={ICE} strokeWidth="6" fill="none"><path d="M 120 540 L 420 600" /><path d="M 260 568 L 300 500" /><path d="M 340 584 L 390 650" /></g>
      <g opacity={on(1)} transform="translate(760 560)"><path d="M 0 -60 C 50 -30 50 30 0 60 C -50 30 -50 -30 0 -60 Z" fill="rgba(3,10,58,.9)" stroke={ICE} strokeWidth="5" /><line x1={0} y1={-50} x2={0} y2={70} stroke={ICE} strokeWidth="4" /></g>
      <g opacity={on(2)} transform="translate(250 860)"><path d="M 0 -50 C 30 -10 40 20 0 40 C -40 20 -30 -10 0 -50 Z" fill="rgba(159,212,255,.3)" stroke="#ffffff" strokeWidth="5" /><circle cx={-10} cy={10} r={6} fill="#ffffff" /></g>
      <g opacity={on(3)} transform="translate(790 900)"><rect x={-120} y={0} width={240} height={20} fill="rgba(3,10,58,.9)" stroke={ICE} strokeWidth="5" /><path d="M -110 0 Q -60 -40 0 -20 Q 60 -44 110 0 Z" fill="#ffffff" /></g>
      <g opacity={on(4)}><Me x={540} y={cy + 20} c={t > mid - s ? '#7dffc4' : '#ffffff'} sc={1.1} /></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{['a branch', 'a leaf', 'morning dew', 'snow on the sill', 'you · a natural phenomenon'][Math.max(0, Math.min(4, Math.floor((t - 0.6) / 0.7)))]}</Tag>
    <Header T={T} s={s} kicker="a natural" title="phenomenon" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'see yourself as you see', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'a leaf, the morning dew', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>become a natural<br />phenomenon in your own eyes</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the eternal realization: terminal; see what has always been before you? Y; you will see that you are eternal; white out
function Now25() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; observer · unified</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; others · you · the same view</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; before you · always</div>
      <div style={{ color: '#ffffff', fontSize: 44, marginTop: 24 }}>{typed(T, s + 2.8, '> see what is eternal?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the eternal" title="realization" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>what has always been<br />before you</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>you will see that<br />you are eternal</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
