function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>viewport.exe</span><span>day 2</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the creator’s viewport</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'opening… ' + Math.floor(prog * 100) + '%' : 'was · will be · now'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
// a simple World: circle with latitude and longitude lines; tone sets the colour, dash makes it faded
const World2 = ({ x, y, r, c, dash = 'none', spin = 0 }) => <g fill="none" stroke={c} strokeDasharray={dash}><circle cx={x} cy={y} r={r} strokeWidth="6" fill="rgba(3,10,58,.85)" />{[-0.5, 0, 0.5].map(k => <ellipse key={'a' + k} cx={x} cy={y + k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.12} strokeWidth="2" />)}{[0, 60, 120].map(k => <ellipse key={'b' + k} cx={x} cy={y} rx={Math.abs(r * Math.cos((k + spin) * Math.PI / 180))} ry={r} strokeWidth="2" />)}</g>;

// see what was: the World, drawn faded and dashed, with soft echo rings trailing behind it
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 790, f = w9(T, s + 0.8, 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {[3, 2, 1].map(k => <circle key={k} cx={540 - k * 60 * f} cy={cy} r={260} fill="none" stroke="rgba(159,212,255,.25)" strokeWidth="2" strokeDasharray="6 10" />)}
      <World2 x={540} y={cy} r={260} c="rgba(159,212,255,.7)" dash="10 8" spin={t * 8} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>the image · of what was</Tag>
    <Header T={T} s={s} kicker="look at the World" title="see what was" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at the World', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'see the image of what was', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the creator’s<br />viewport</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// see what will be: the same World, now bright, with lines of light running ahead of it
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, f = w9(T, s + 0.8, 1.6), cy = 790;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {[1, 2, 3].map(k => <circle key={k} cx={540 + k * 60 * f} cy={cy} r={260} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={0.5 / k} />)}
      <World2 x={540} y={cy} r={260} c="#7dffc4" spin={t * 20} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>the image · of what will be</Tag>
    <Header T={T} s={s} kicker="look again" title="see what will be" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at the World again', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'see what will be', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the World ahead<br />of you</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// your own portrait: a frame comes down over the World, and inside it the figure of what you now are
function Time2() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 790, f = w9(T, s + 0.6, 1.4, Easing.easeOutBack);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <World2 x={540} y={cy} r={300} c="rgba(159,212,255,.35)" spin={t * 10} />
      <rect x={540 - 170 * f} y={cy - 220 * f} width={340 * f} height={440 * f} fill="rgba(3,10,58,.92)" stroke="#ffffff" strokeWidth="8" />
      <rect x={540 - 150 * f} y={cy - 200 * f} width={300 * f} height={400 * f} fill="none" stroke="#7dffc4" strokeWidth="3" />
      {f > 0.8 && <Me x={540} y={cy + 40} c="#7dffc4" sc={1.3} />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>your portrait · what you are now</Tag>
    <Header T={T} s={s} kicker="look once more" title="your own portrait" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'see your own portrait', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'what you now are', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>was, will be,<br />and now</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// terminal: you are co-creating it in every moment; see the World eternal? Y; white out
function Now2() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; was · will be · now</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; co-creating · every moment</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; as the Source Code was written</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> see the World eternal?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="you are" title="co-creating" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>you are co-creating it<br />in every moment</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>the World, everlasting<br />and eternal</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
