function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>gaze.exe</span><span>day 28</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the vision alignment</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'aligning… ' + Math.floor(prog * 100) + '%' : 'see · align · create'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const Eye28 = ({ x, y, c = '#ffffff', sc = 1, look = 0 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}><path d="M -90 0 Q 0 -60 90 0 Q 0 60 -90 0 Z" fill="rgba(3,10,58,.95)" stroke={c} strokeWidth="5" /><circle cx={look * 30} cy={0} r={22} fill={c} /></g>;

// assume the macro-view: the World turns, then the figure is seen inside it the same way, one whole, all at once
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 760, spin = t * 18, inside = w9(T, s + 1.6, 1.6, Easing.easeInOutCubic);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={540} cy={cy} r={270} fill="rgba(3,10,58,.85)" stroke={inside > 0.98 ? '#7dffc4' : ICE} strokeWidth="6" />
      {[-50, -15, 15, 50].map(lat => <ellipse key={lat} cx={540} cy={cy + lat * 3} rx={270 * Math.cos(lat * Math.PI / 180 * 0.95)} ry={20} fill="none" stroke={W9.glow} strokeWidth="2" opacity={0.5} />)}
      {[0, 45, 90, 135].map(k => <ellipse key={k} cx={540} cy={cy} rx={Math.abs(270 * Math.cos((k + spin) * Math.PI / 180))} ry={270} fill="none" stroke={W9.glow} strokeWidth="2" opacity={0.5} />)}
      <Me x={lerp(900, 540, inside)} y={lerp(cy - 320, cy + 30, inside)} c={inside > 0.98 ? '#7dffc4' : '#ffffff'} sc={lerp(0.8, 1.6, inside)} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{inside < 0.98 ? 'the World · one whole' : 'you · one whole · all at once'}</Tag>
    <Header T={T} s={s} kicker="assume the" title="macro-view" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'see the whole World at once', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'then see yourself that way', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>a unified,<br />simultaneous whole</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// align with the divine mission: two eyes face each other, then both turn to the distant phenomena, which settle into calm rings
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, turn = w9(T, s + 1.8, 1, Easing.easeInOutCubic), calm = w9(T, s + 3, 2.4);
  const PH = [[200, 1000], [400, 1040], [680, 1040], [880, 1000]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Eye28 x={300} y={620} c="#ffffff" look={1 - turn} />
      <Eye28 x={780} y={620} c="#7dffc4" look={-(1 - turn)} />
      {turn > 0.5 && PH.map(([x, y], k) => <g key={'g' + k}><line x1={300} y1={660} x2={x} y2={y - 40} stroke="#ffffff" strokeWidth="2" strokeDasharray="8 8" opacity={0.4} /><line x1={780} y1={660} x2={x} y2={y - 40} stroke="#7dffc4" strokeWidth="2" strokeDasharray="8 8" opacity={0.4} /></g>)}
      {PH.map(([x, y], k) => calm * 4 > k ? <circle key={k} cx={x} cy={y} r={40} fill="rgba(125,255,196,.2)" stroke="#7dffc4" strokeWidth="5" /> : <path key={k} d={'M ' + (x - 40) + ' ' + y + ' q 13 -34 26 0 t 26 0 t 26 0'} fill="none" stroke="#ff7aa8" strokeWidth="5" transform={'rotate(' + (Math.sin(t * 6 + k) * 12) + ' ' + x + ' ' + y + ')'} />)}
    </svg>
    <div style={{ position: 'absolute', left: 150, width: 300, top: 700, textAlign: 'center', font: '400 28px/1 ' + W9.type, color: ICE, opacity: w9(T, s + 0.6, 0.3) }}>you</div>
    <div style={{ position: 'absolute', left: 630, width: 300, top: 700, textAlign: 'center', font: '400 28px/1 ' + W9.type, color: '#7dffc4', opacity: w9(T, s + 0.6, 0.3) }}>The Creator</div>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{turn < 0.5 ? 'see The Creator as it sees you' : (calm < 0.98 ? 'the gaze · distant phenomena' : 'every phenomenon · harmonious')}</Tag>
    <Header T={T} s={s} kicker="the divine" title="mission" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'perceive the divine gaze', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'on the distant phenomena', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>make any phenomenon<br />harmonious</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the path of the co-creator: a path already laid from a great light; a figure follows it, then creates a second figure beside it
function Time28() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, walk = w9(T, s + 0.6, 3, Easing.easeInOutCubic), make = w9(T, mid + 0.2, 1.2, Easing.easeOutBack), cy = 760;
  const PATH = 'M 540 470 C 420 600, 700 700, 540 820 S 380 980, 540 1060';
  const fy = lerp(1060, 820, walk), fx = 540 + (walk > 0.5 ? -1 : 1) * 30 * Math.sin(walk * Math.PI);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <div style={{ position: 'absolute', left: 390, top: 320, width: 300, height: 300, borderRadius: '50%', background: 'radial-gradient(circle,#ffffff,rgba(207,232,255,.6) 35%,transparent 70%)' }}></div>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={PATH} fill="none" stroke={ICE} strokeWidth="6" strokeDasharray="16 12" />
      <Me x={fx} y={fy} c="#7dffc4" sc={0.9} />
      <Me x={fx + 150} y={fy + 20} c="#ffffff" sc={0.7 * make} o={make} />
      {make > 0.1 && <line x1={fx + 40} y1={fy - 20} x2={fx + 110} y2={fy - 10} stroke="#7dffc4" strokeWidth="3" strokeDasharray="6 6" opacity={make} />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{make < 0.5 ? 'the pattern · already set' : 'create yourself · create others'}</Tag>
    <Header T={T} s={s} kicker="the path of the" title="co-creator" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'the pattern is already set', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'made in its image', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>create yourself,<br />create others</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the ultimate purpose: terminal; always create for creation? Y; anything you do, you create for Creation; white out
function Now28() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; universal wellbeing</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; prosperity · for all</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; for The Creator · for creation</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> create for Creation?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the ultimate" title="purpose" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>the World intended<br />for you, for all</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>whatever you do,<br />you create for Creation</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
