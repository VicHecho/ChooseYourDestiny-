function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>field.exe</span><span>day 1</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the sensory field</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'expanding… ' + Math.floor(prog * 100) + '%' : 'sense · stream · harmony'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
// four objects around the figure: a tree, a house, a cloud and a stone
const OBJ1 = [[200, 560, 'tree'], [880, 560, 'house'], [200, 1020, 'cloud'], [880, 1020, 'stone']];
const Obj1 = ({ x, y, k, c = ICE }) => <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5">{k === 'tree' ? <g><rect x={x - 10} y={y} width={20} height={60} /><circle cx={x} cy={y - 20} r={50} /></g> : k === 'house' ? <path d={'M ' + (x - 60) + ' ' + (y + 60) + ' L ' + (x - 60) + ' ' + y + ' L ' + x + ' ' + (y - 60) + ' L ' + (x + 60) + ' ' + y + ' L ' + (x + 60) + ' ' + (y + 60) + ' Z'} /> : k === 'cloud' ? <path d={'M ' + (x - 70) + ' ' + (y + 30) + ' a 35 35 0 0 1 20 -60 a 45 45 0 0 1 80 -10 a 35 35 0 0 1 40 70 Z'} /> : <ellipse cx={x} cy={y + 20} rx={70} ry={40} />}</g>;

// expand your sensory field: rings widen from the figure until they take in every object around it
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 790, grow = w9(T, s + 0.8, 2.8, Easing.easeInOutCubic);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {[0.4, 0.7, 1].map((k, i) => <circle key={i} cx={540} cy={cy} r={(120 + 290 * grow) * k + 4 * Math.sin(t * 3 + i)} fill="none" stroke={grow > 0.98 ? '#7dffc4' : ICE} strokeWidth={i === 2 ? 5 : 3} strokeDasharray={i === 2 ? 'none' : '16 10'} />)}
      {OBJ1.map(([x, y, k]) => <Obj1 key={k} x={x} y={y} k={k} c={grow > 0.85 ? '#7dffc4' : 'rgba(159,212,255,.5)'} />)}
      <Me x={540} y={cy + 20} c="#ffffff" sc={1} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{grow < 0.85 ? 'widen your awareness' : 'every object · in your field'}</Tag>
    <Header T={T} s={s} kicker="expand your" title="sensory field" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'concentrate on the World', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'on every object in it', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>all of it, at once,<br />in your awareness</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a partition of your ego: the figure's core light splits and a fragment of it settles inside every object
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, go = w9(T, s + 1.4, 2, Easing.easeInOutCubic), cy = 790;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {OBJ1.map(([x, y, k]) => <g key={k}><Obj1 x={x} y={y} k={k} c={go > 0.98 ? '#7dffc4' : ICE} /><line x1={540} y1={cy - 60} x2={lerp(540, x, go)} y2={lerp(cy - 60, y, go)} stroke="#ffffff" strokeWidth="2" strokeDasharray="6 8" opacity={0.5} /><circle cx={lerp(540, x, go)} cy={lerp(cy - 60, y, go)} r={14} fill="#ffffff" opacity={go > 0.02 ? 1 : 0} /></g>)}
      <Me x={540} y={cy + 20} c="#ffffff" />
      <circle cx={540} cy={cy - 60} r={22 + 4 * Math.sin(t * 4)} fill="#ffffff" />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{go < 0.98 ? 'your core consciousness' : 'a fragment of you · in everything'}</Tag>
    <Header T={T} s={s} kicker="a partition of" title="your ego" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'feel that every object', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'holds a part of you', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>every object, a part<br />of your core self</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// phase 1, the data stream: wind lines flow in from every object, and one of them carries a small spark, the hint of a solution
function Time1() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 790, spark = w9(T, s + 2.4, 1.2);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {OBJ1.map(([x, y, k], i) => <g key={k}><Obj1 x={x} y={y} k={k} /><path d={'M ' + x + ' ' + y + ' Q ' + ((x + 540) / 2 + (i % 2 ? 80 : -80)) + ' ' + ((y + cy) / 2) + ' 540 ' + (cy - 60)} fill="none" stroke={ICE} strokeWidth="3" strokeDasharray="14 12" strokeDashoffset={t * 60} opacity={0.8} /></g>)}
      <Me x={540} y={cy + 20} c={spark > 0.98 ? '#7dffc4' : '#ffffff'} />
      {spark > 0.02 && <circle cx={lerp(200, 540, spark)} cy={lerp(560, cy - 60, spark)} r={16 + 6 * Math.sin(t * 8)} fill="#7dffc4" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{spark < 0.98 ? 'a data stream · from every object' : 'a hint of a solution'}</Tag>
    <Header T={T} s={s} kicker="phase 1" title="the data stream" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'a breath of wind', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'from every object', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>carrying the hint<br />of a solution</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// phase 2, terminal: every object a fragment of you; enter ultimate harmony? Y; the default state of the Source Code; white out
function Now1() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; every object · a fragment of you</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; the default state</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; of the Source Code</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> enter ultimate harmony?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="phase 2" title="ultimate harmony" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>the default state of<br />the Source Code</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>bestowed upon us<br />by The Creator</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
