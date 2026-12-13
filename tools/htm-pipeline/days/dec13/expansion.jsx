function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>legacy.exe</span><span>day 13</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the founder's legacy</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'loading pre-boot logs… ' + Math.floor(prog * 100) + '%' : 'logs · code · co-architect'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const World13 = ({ x, y, r, c, spin = 0 }) => <g fill="none" stroke={c}><circle cx={x} cy={y} r={r} strokeWidth="6" fill="rgba(3,10,58,.85)" />{[-0.5, 0, 0.5].map(k => <ellipse key={'a' + k} cx={x} cy={y + k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.12} strokeWidth="2" />)}{[0, 60, 120].map(k => <ellipse key={'b' + k} cx={x} cy={y} rx={Math.abs(r * Math.cos((k + spin) * Math.PI / 180))} ry={r} strokeWidth="2" />)}</g>;

// pre-boot logs: a log window scrolls up through the World's first builds, with the tools of Creation drawn beside it
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, k = Math.min(5, Math.floor(Math.max(0, t - 0.5) / 0.6));
  const logs = ['> log 0000 · before you', '> architects · online', '> tools · compass, line, fire', '> world · first build', '> you · always present'];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <div style={{ position: 'absolute', left: 110, right: 110, top: 560, height: 480, border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue, padding: '30px 34px', font: '400 34px/1.7 ' + W9.type, color: W9.glow, opacity: w9(T, s + 0.3, 0.3) }}>
      {logs.slice(0, k).map((l, i) => <div key={i} style={{ color: i === 4 ? '#7dffc4' : (i === k - 1 ? '#ffffff' : W9.glow) }}>{l}</div>)}
    </div>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{k < 5 ? 'reading the pre-boot logs' : 'you were always there'}</Tag>
    <Header T={T} s={s} kicker="access the" title="pre-boot logs" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, "see the World's first architects", 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'and the tools they used', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>rebuild the tools<br />of Creation</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// The Source in all code: a leaf and a gear side by side, the same base-code stream runs through both and into the figure
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, flow = w9(T, s + 0.9, 2, Easing.easeInOutCubic), cy = 760;
  const on = flow > 0.98, c = on ? '#7dffc4' : ICE;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={'M 300 ' + (cy - 120) + ' Q 220 ' + cy + ' 300 ' + (cy + 120) + ' Q 380 ' + cy + ' 300 ' + (cy - 120) + ' Z M 300 ' + (cy - 110) + ' L 300 ' + (cy + 110)} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />
      <g transform={'rotate(' + (t * 30) + ' 780 ' + cy + ')'}><circle cx={780} cy={cy} r={70} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />{Array.from({ length: 8 }, (_, i) => { const a = i * Math.PI / 4; return <rect key={i} x={780 + Math.cos(a) * 82 - 12} y={cy + Math.sin(a) * 82 - 12} width={24} height={24} fill={c} transform={'rotate(' + (i * 45) + ' ' + (780 + Math.cos(a) * 82) + ' ' + (cy + Math.sin(a) * 82) + ')'} />; })}</g>
      {[300, 780].map(x => <path key={x} d={'M 540 420 Q ' + x + ' 520 ' + x + ' ' + (cy - 130)} fill="none" stroke="#7dffc4" strokeWidth="4" strokeDasharray="12 10" strokeDashoffset={-t * 70} opacity={flow} />)}
      <text x={540} y={400} textAnchor="middle" style={{ font: '400 34px ' + W9.type, fill: '#7dffc4', opacity: flow }}>base code</text>
      <Me x={540} y={cy + 300} c={on ? '#7dffc4' : '#ffffff'} sc={0.9} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{on ? 'natural and made, one code' : 'tracing the code'}</Tag>
    <Header T={T} s={s} kicker="The Source in" title="all code" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'The Creator is the base code', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'in the natural and the made', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>you are embodied<br />in all you see</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// co-architect: three rings (soul, personality, The Creator) slide together into one
function Time13() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 780, join = w9(T, s + 0.8, 2, Easing.easeInOutCubic), one = join > 0.98;
  const R = [['soul', -90], ['personality', 30], ['The Creator', 150]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {R.map(([l, a], i) => { const d = 170 * (1 - join), x = 540 + Math.cos(a * Math.PI / 180) * d, y = cy + Math.sin(a * Math.PI / 180) * d; return <g key={i}><circle cx={x} cy={y} r={150} fill="none" stroke={one ? '#7dffc4' : [ICE, '#ffffff', W9.glow][i]} strokeWidth="5" />{!one && <text x={x + Math.cos(a * Math.PI / 180) * 60} y={y + Math.sin(a * Math.PI / 180) * 60 + 10} textAnchor="middle" style={{ font: '400 28px ' + W9.type, fill: ICE, opacity: 1 - join }}>{l}</text>}</g>; })}
      {one && <circle cx={540} cy={cy} r={230 + 8 * Math.sin(t * 4)} fill="none" stroke="#ffffff" strokeWidth="3" strokeDasharray="4 12" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{one ? 'one' : 'soul · personality · Creator'}</Tag>
    <Header T={T} s={s} kicker="become a" title="co-architect" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'development is universal', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'see the common essence', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the foundation of<br />World harmony</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// final directive: terminal; made individually, made everyone; create for you and for all? Y; white out
function Now13() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; you · made individually</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; everyone · made at once</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; directive · emulate The Source</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> create for you and for all?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="final directive" title="emulate The Source" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>create the World<br />for your consciousness</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>in a way that<br />serves everybody</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
