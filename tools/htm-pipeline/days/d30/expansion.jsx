function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>cycle.exe</span><span>day 30</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the eternal cycle</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'closing the loop… ' + Math.floor(prog * 100) + '%' : 'see · comprehend · feel'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;

// the unifying principle: thirty day marks sit on a straight line, then the line bends round into a circle
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 780, bend = w9(T, s + 1.8, 2, Easing.easeInOutCubic), R = 280;
  const pos = i => { const lx = 120 + i * 29, ly = cy, a = (i / 30) * Math.PI * 2 - Math.PI / 2; return [lerp(lx, 540 + Math.cos(a) * R, bend), lerp(ly, cy + Math.sin(a) * R, bend)]; };
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {Array.from({ length: 30 }, (_, i) => { const [x, y] = pos(i), [x2, y2] = pos((i + 1) % 30); return <g key={i}>{(i < 29 || bend > 0.98) && <line x1={x} y1={y} x2={x2} y2={y2} stroke={bend > 0.98 ? '#7dffc4' : ICE} strokeWidth="4" />}<circle cx={x} cy={y} r={i === 0 || i === 29 ? 14 : 7} fill={i === 0 || i === 29 ? '#ffffff' : ICE} /></g>; })}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{bend < 0.98 ? 'thirty days · one line' : 'one principle · one cycle'}</Tag>
    <Header T={T} s={s} kicker="the unifying" title="principle" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'one principle runs every day', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'now it is fundamental', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>an eternal cycle,<br />not a broken line</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// eternity in the pattern: a calendar; in a short month the 30th slides over and lands on the 1st and 2nd of the next
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, slide = w9(T, s + 1.8, 1.6, Easing.easeInOutCubic);
  const cell = (x, y, n, c, o = 1) => <g key={n + '-' + x} opacity={o}><rect x={x} y={y} width={120} height={100} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="4" /><text x={x + 60} y={y + 66} textAnchor="middle" style={{ font: '400 48px ' + W9.type, fill: c }}>{n}</text></g>;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <text x={290} y={560} textAnchor="middle" style={{ font: '400 32px ' + W9.type, fill: ICE }}>february</text>
      <text x={790} y={560} textAnchor="middle" style={{ font: '400 32px ' + W9.type, fill: ICE }}>march</text>
      {[27, 28].map((n, i) => cell(110 + i * 130, 600, n, W9.glow))}
      {cell(lerp(240, 660, slide), lerp(720, 600, slide), 30, slide > 0.98 ? '#7dffc4' : '#ffffff')}
      {[1, 2].map((n, i) => cell(660 + i * 130, 720, n, slide > 0.98 ? '#7dffc4' : W9.glow))}
      {slide > 0.98 && <path d="M 300 900 Q 540 1040 780 900" fill="none" stroke="#7dffc4" strokeWidth="4" strokeDasharray="10 8" strokeDashoffset={-t * 40} />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{slide < 0.98 ? 'a shorter month' : 'day 30 · unites with 1 and 2'}</Tag>
    <Header T={T} s={s} kicker="eternity in" title="the pattern" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'in shorter months, day 30', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'moves to the 1st or 2nd', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the unity and common<br />origin of all things</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the ultimate search: shapes all over the field trace a line back to one shared point of origin
function Time30() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 780, trace = w9(T, s + 1, 2.6), P = [[180, 560, 'c'], [900, 560, 's'], [160, 1020, 't'], [920, 1000, 'c'], [540, 470, 's'], [540, 1090, 't']];
  const shape = (x, y, k) => k === 'c' ? <circle cx={x} cy={y} r={40} /> : k === 's' ? <rect x={x - 38} y={y - 38} width={76} height={76} /> : <path d={'M ' + x + ' ' + (y - 44) + ' L ' + (x + 44) + ' ' + (y + 36) + ' L ' + (x - 44) + ' ' + (y + 36) + ' Z'} />;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {P.map(([x, y], i) => <line key={'l' + i} x1={x} y1={y} x2={lerp(x, 540, trace)} y2={lerp(y, cy, trace)} stroke="#7dffc4" strokeWidth="3" strokeDasharray="8 8" strokeDashoffset={-t * 40} />)}
      <g fill="rgba(3,10,58,.9)" stroke={ICE} strokeWidth="5">{P.map(([x, y, k], i) => <g key={i}>{shape(x, y, k)}</g>)}</g>
      <circle cx={540} cy={cy} r={20 + 30 * trace + 6 * Math.sin(t * 4)} fill="rgba(255,255,255,.3)" stroke="#ffffff" strokeWidth="5" opacity={trace} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{trace < 0.98 ? 'in every element' : 'one common origin'}</Tag>
    <Header T={T} s={s} kicker="the ultimate" title="search" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'find the common origin', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'in everything', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>in the obvious<br />and the hidden</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// terminal: the seen and the unseen; find the common origin? Y; you will see, comprehend, feel; white out
function Now30() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; every element of information</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; the obvious · the hidden</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; the seen · the unseen</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> complete this cycle?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="you will" title="see" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>you will comprehend,<br />you will feel</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>completing this cycle,<br />preparing the next</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
