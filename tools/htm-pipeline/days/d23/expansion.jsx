function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>heart.exe</span><span>day 23</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the analytical heart</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'auditing… ' + Math.floor(prog * 100) + '%' : 'task · why · whole'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

// the World as a task: a globe, and the things that need doing for it tick on one by one beside it
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 740, spin = t * 18;
  const TASKS = ['clean water', 'shelter', 'healing', 'joy'];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={330} cy={cy} r={190} fill="rgba(3,10,58,.9)" stroke={ICE} strokeWidth="6" />
      {[-60, -20, 20, 60].map(lat => <ellipse key={lat} cx={330} cy={cy + lat * 2.2} rx={190 * Math.cos(lat * Math.PI / 180 * 0.9)} ry={14} fill="none" stroke={W9.glow} strokeWidth="2" opacity={0.6} />)}
      {[0, 45, 90, 135].map(k => <ellipse key={k} cx={330} cy={cy} rx={Math.abs(190 * Math.cos((k + spin) * Math.PI / 180))} ry={190} fill="none" stroke={W9.glow} strokeWidth="2" opacity={0.6} />)}
    </svg>
    <div style={{ position: 'absolute', left: 580, top: cy - 170, display: 'flex', flexDirection: 'column', gap: 26 }}>
      {TASKS.map((x, k) => { const on = w9(T, s + 1 + k * 0.8, 0.3); return <div key={x} style={{ display: 'flex', alignItems: 'center', gap: 16, opacity: on, font: '400 36px/1 ' + W9.type, color: '#ffffff', whiteSpace: 'nowrap' }}><span style={{ width: 40, height: 40, border: '3px solid #7dffc4', display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#7dffc4' }}>{T > s + 1.6 + k * 0.8 ? '✓' : ''}</span>{x}</div>; })}
    </div>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>the World · what needs to be done</Tag>
    <Header T={T} s={s} kicker="the World" title="as a task" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at the World, not as it is', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'but as what needs to be done', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>see the World by what<br />you can do for it</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the introspective audit: three "why" cards light up, and threads tie each one to the events of the day
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, Q = ['why look to the future?', 'why feel this way?', 'why this action?'];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {Q.map((q, k) => { const y = 560 + k * 200, o = w9(T, s + 1.6 + k * 0.7, 0.5); return <path key={k} d={'M 560 ' + (y + 30) + ' C 660 ' + (y - 30) + ', 700 ' + (y + 60) + ', 790 ' + 760} fill="none" stroke="#7dffc4" strokeWidth="3" strokeDasharray="10 8" strokeDashoffset={-t * 40} opacity={o * 0.8} />; })}
      <circle cx={850} cy={760} r={70} fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="5" />
      <text x={850} y={776} textAnchor="middle" style={{ font: '400 40px ' + W9.type, fill: '#7dffc4' }}>you</text>
    </svg>
    {Q.map((q, k) => <div key={k} style={{ position: 'absolute', left: 60, top: 530 + k * 200, padding: '14px 18px', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.9)', font: '400 32px/1 ' + W9.type, color: '#ffffff', whiteSpace: 'nowrap', opacity: w9(T, s + 0.8 + k * 0.7, 0.3) }}>{q}</div>)}
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>daily affairs · feelings · life's events</Tag>
    <Header T={T} s={s} kicker="the introspective" title="audit" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'examine your affairs and feelings', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'ask the fundamental why', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>see how they weave into<br />the events of your life</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the unified field: shapes set apart on two sides are drawn into one ring, each still itself
function Time23() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, u = w9(T, s + 1, 2.8, Easing.easeInOutCubic), cy = 760, R = 230, N = 8;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.3 + 0.4 * u} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {u > 0.98 && <circle cx={540} cy={cy} r={R} fill="none" stroke="#7dffc4" strokeWidth="5" />}
      {Array.from({ length: N }, (_, k) => { const side = k % 2 ? 1 : -1, x0 = 540 + side * 340, y0 = 560 + Math.floor(k / 2) * 130, a = (k / N * 360 - 90 + t * 10) * Math.PI / 180, x = lerp(x0, 540 + R * Math.cos(a), u), y = lerp(y0, cy + R * Math.sin(a), u), c = u > 0.98 ? '#7dffc4' : ICE, m = k % 4;
        return <g key={k} transform={'translate(' + x + ' ' + y + ')'}>{m === 0 ? <circle r={30} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /> : m === 1 ? <rect x={-28} y={-28} width={56} height={56} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /> : m === 2 ? <polygon points="0,-34 32,26 -32,26" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /> : <polygon points="0,-32 30,0 0,32 -30,0" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" />}</g>; })}
      <circle cx={540} cy={cy} r={20 + 20 * u} fill="#ffffff" opacity={u} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{u < 0.98 ? 'alternately · this or that' : 'one whole · diverse · unique'}</Tag>
    <Header T={T} s={s} kicker="the unified" title="field" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'no place for "alternately"', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'the World is one diverse whole', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>unique means diversity<br />within the unity</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the threefold command: terminal; body, consciousness, soul; accept? Y; all solutions are already within you; white out
function Now23() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; body · restore it in a thought</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; mind · build it to resolve it all</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; soul · it has long been here</div>
      <div style={{ color: '#ffffff', fontSize: 46, marginTop: 24 }}>{typed(T, s + 2.8, '> run the threefold command?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the threefold" title="command" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>every state of being</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>is already present<br />within you</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
