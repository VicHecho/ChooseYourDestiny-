function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>unified.exe</span><span>day 4</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the unified World theory</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'unifying… ' + Math.floor(prog * 100) + '%' : 'flow · create · hold'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const World4 = ({ x, y, r, c, spin = 0 }) => <g fill="none" stroke={c}><circle cx={x} cy={y} r={r} strokeWidth="6" fill="rgba(3,10,58,.85)" />{[-0.5, 0, 0.5].map(k => <ellipse key={'a' + k} cx={x} cy={y + k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.12} strokeWidth="2" />)}{[0, 60, 120].map(k => <ellipse key={'b' + k} cx={x} cy={y} rx={Math.abs(r * Math.cos((k + spin) * Math.PI / 180))} ry={r} strokeWidth="2" />)}</g>;

// observe the flow: a walk of steps; each step branches into possibilities, and one of them leads on to the next step
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, N = 5, k = Math.min(N, Math.floor(Math.max(0, t - 0.6) / 0.7));
  const P = Array.from({ length: N }, (_, i) => [160 + i * 190, 1000 - i * 110]);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {P.map(([x, y], i) => i < k ? <g key={i}>{[-1, 0, 1].map(d => <line key={d} x1={x} y1={y} x2={x + 110} y2={y - 110 + d * 70} stroke={d === 0 && i < N - 1 ? '#7dffc4' : 'rgba(159,212,255,.35)'} strokeWidth={d === 0 ? 4 : 2} strokeDasharray={d === 0 ? 'none' : '6 8'} />)}<circle cx={x} cy={y} r={22} fill="rgba(3,10,58,.9)" stroke={i === k - 1 ? '#ffffff' : '#7dffc4'} strokeWidth="5" /></g> : null)}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{k < N ? 'each step · born from the last' : 'one harmonious sequence'}</Tag>
    <Header T={T} s={s} kicker="observe" title="the flow" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'every technique flows', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'like steps in a walk', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>each born from the last,<br />leading to the next</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// personalized creation: the World forms as one continuous whole around the figure, relating only to it
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, form = w9(T, s + 0.8, 2, Easing.easeInOutCubic), cy = 800;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={540} cy={cy} r={300} fill="none" stroke={form > 0.98 ? '#7dffc4' : ICE} strokeWidth="6" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - form} transform={'rotate(-90 540 ' + cy + ')'} />
      {form > 0.98 && [0.7, 0.45].map(k => <circle key={k} cx={540} cy={cy} r={300 * k} fill="none" stroke="#7dffc4" strokeWidth="2" strokeDasharray="10 10" transform={'rotate(' + (t * 20) + ' 540 ' + cy + ')'} />)}
      <Me x={540} y={cy + 40} c={form > 0.98 ? '#7dffc4' : '#ffffff'} sc={1.2} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{form < 0.98 ? 'one continuous entity' : 'it relates only to you'}</Tag>
    <Header T={T} s={s} kicker="create" title="your World" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'create the World as one whole', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'that relates only to you', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>as if it has always<br />been yours</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// take it in your hands: two hands reach up, the World settles into them, and the hands glow as the World itself
function Time4() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 760, down = w9(T, s + 0.8, 1.8, Easing.easeInOutCubic), become = w9(T, s + 3, 1);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <World4 x={540} y={lerp(520, cy, down)} r={lerp(220, 170, down)} c={become > 0.5 ? '#7dffc4' : ICE} spin={t * 20} />
      {[-1, 1].map(d => <path key={d} d={'M ' + (540 + d * 260) + ' 1080 Q ' + (540 + d * 240) + ' ' + (cy + 60) + ' ' + (540 + d * 60) + ' ' + (cy + 190)} fill="none" stroke={become > 0.5 ? '#7dffc4' : '#ffffff'} strokeWidth="10" strokeLinecap="round" />)}
      {become > 0.02 && <circle cx={540} cy={cy} r={240} fill="none" stroke="#ffffff" strokeWidth="3" strokeDasharray="4 12" opacity={become} />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{become < 0.5 ? 'reach out and take it' : 'your hands · become the World'}</Tag>
    <Header T={T} s={s} kicker="take it" title="in your hands" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'our World exists everywhere', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'and you will arrive there', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the World<br />of Worlds</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// final directive: terminal; ideal for everyone, ideal for you, the ideal is indivisible; choose the unified field? Y; white out
function Now4() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; ideal for everyone</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; ideal for you</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; the ideal is indivisible</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> choose the unified field?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="final" title="directive" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>not a personal<br />paradise</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>the highest harmony<br />of all</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
