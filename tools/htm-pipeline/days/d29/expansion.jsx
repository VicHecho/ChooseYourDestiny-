function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>panorama.exe</span><span>day 29</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the panoramic self</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'widening… ' + Math.floor(prog * 100) + '%' : 'eyes · feelings · being'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const Eye29 = ({ x, y, c = '#ffffff', sc = 1, look = 0 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}><path d="M -90 0 Q 0 -60 90 0 Q 0 60 -90 0 Z" fill="rgba(3,10,58,.95)" stroke={c} strokeWidth="5" /><circle cx={look * 30} cy={0} r={22} fill={c} /></g>;

// the total gaze: one eye, then rings widen around it: your eyes, your feelings, every cell, your entire being
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 760, L = ['eyes', 'feelings', 'every cell', 'entire being'];
  const k = Math.min(4, Math.floor(Math.max(0, t - 0.8) / 0.9));
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {L.map((w, i) => i < k ? <circle key={w} cx={540} cy={cy} r={110 + i * 75 + 4 * Math.sin(t * 3 + i)} fill="none" stroke={i === 3 ? '#7dffc4' : ICE} strokeWidth={i === 3 ? 6 : 3} strokeDasharray={i === 3 ? 'none' : '16 10'} /> : null)}
      <Eye29 x={540} y={cy} c={k >= 4 ? '#7dffc4' : '#ffffff'} sc={0.9} look={Math.sin(t * 1.5) * 0.6} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{k < 1 ? 'look at the World' : 'with your ' + L[Math.min(3, k - 1)]}</Tag>
    <Header T={T} s={s} kicker="the total" title="gaze" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look with your own eyes', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'then feelings, then every cell', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>with everything<br />you are</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the introspective universe: a figure looks out and in, and the World closes around it until it envelops you
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, wrap = w9(T, s + 1.6, 2.2, Easing.easeInOutCubic), cy = 780;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={540} cy={cy} r={lerp(520, 260, wrap)} fill={'rgba(18,56,255,' + (0.08 + 0.2 * wrap) + ')'} stroke={wrap > 0.98 ? '#7dffc4' : ICE} strokeWidth="6" />
      {[-40, 0, 40].map(lat => <ellipse key={lat} cx={540} cy={cy + lat * 2.4 * lerp(2, 1, wrap)} rx={lerp(500, 250, wrap)} ry={18} fill="none" stroke={W9.glow} strokeWidth="2" opacity={0.45} />)}
      <Me x={540} y={cy + 20} c={wrap > 0.98 ? '#7dffc4' : '#ffffff'} sc={1.3} />
      {wrap > 0.98 && <circle cx={540} cy={cy - 20} r={34 + 6 * Math.sin(t * 4)} fill="rgba(255,255,255,.25)" stroke="#ffffff" strokeWidth="3" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{wrap < 0.98 ? 'look at the World · and at yourself' : 'the World · envelops you'}</Tag>
    <Header T={T} s={s} kicker="the introspective" title="universe" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look within yourself', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'the World envelops you', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the reality that grants<br />you life and Eternity</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the singular reality: the eye looks left, right, up, and wherever it looks there is the same one reality
function Time29() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 780, dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]], k = Math.min(4, Math.floor(Math.max(0, t - 0.6) / 0.8));
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {dirs.map(([dx, dy], i) => i < k ? <g key={i}><line x1={540 + dx * 110} y1={cy + dy * 80} x2={540 + dx * 330} y2={cy + dy * 260} stroke="#7dffc4" strokeWidth="3" strokeDasharray="8 8" strokeDashoffset={-t * 40} /><circle cx={540 + dx * 380} cy={cy + dy * 300} r={44 + 4 * Math.sin(t * 4)} fill="rgba(125,255,196,.2)" stroke="#7dffc4" strokeWidth="5" /></g> : null)}
      <Eye29 x={540} y={cy} c={k >= 4 ? '#7dffc4' : '#ffffff'} look={k < 4 ? (k % 2 ? 1 : -1) : 0} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{k < 4 ? 'wherever you look' : 'one reality · this one'}</Tag>
    <Header T={T} s={s} kicker="the singular" title="reality" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'wherever you look', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'there is only this one', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>no other reality<br />but this one</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the source acknowledged: terminal; she sees you as you see yourself, and as you don't; acknowledge? Y; white out
function Now29() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; creator of this reality</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; creator of eternal life</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; she sees you · as you are</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> acknowledge the Source?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the source" title="acknowledged" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>she sees you as you<br />don't see yourself</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>The Great Mother,<br />Source of All Creation</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
