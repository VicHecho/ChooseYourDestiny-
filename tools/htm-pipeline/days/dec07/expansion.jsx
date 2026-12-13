function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>goodcode.exe</span><span>day 7</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the greater good algorithm</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'compiling… ' + Math.floor(prog * 100) + '%' : 'for the general good'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const World7 = ({ x, y, r, c, spin = 0 }) => <g fill="none" stroke={c}><circle cx={x} cy={y} r={r} strokeWidth="6" fill="rgba(3,10,58,.85)" />{[-0.5, 0, 0.5].map(k => <ellipse key={'a' + k} cx={x} cy={y + k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.12} strokeWidth="2" />)}{[0, 60, 120].map(k => <ellipse key={'b' + k} cx={x} cy={y} rx={Math.abs(r * Math.cos((k + spin) * Math.PI / 180))} ry={r} strokeWidth="2" />)}</g>;

// the World in your image: a figure stands below a small World; as each deed lights up, the World grows and takes its colour
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 720, grow = w9(T, s + 0.8, 2.6, Easing.easeInOutCubic);
  const deeds = Math.min(3, Math.floor(Math.max(0, t - 0.8) / 0.9));
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <World7 x={540} y={cy} r={lerp(110, 230, grow)} c={grow > 0.98 ? '#7dffc4' : ICE} spin={t * 20} />
      {[0, 1, 2].map(k => <rect key={k} x={380 + k * 130} y={1010} width={60} height={60} fill={k < deeds ? '#7dffc4' : 'none'} stroke={k < deeds ? '#7dffc4' : ICE} strokeWidth="4" transform={'rotate(45 ' + (410 + k * 130) + ' 1040)'} />)}
      <Me x={540} y={cy + lerp(200, 330, grow) - 40} sc={0.6} c={grow > 0.98 ? '#7dffc4' : '#ffffff'} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{deeds < 3 ? 'deeds · ' + deeds + ' / 3' : 'by the merit of your deeds'}</Tag>
    <Header T={T} s={s} kicker="the world in" title="your image" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'the World develops in your image', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'by the merit of your deeds', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>in alignment with<br />The Universe's Will</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// program your deeds: wobbling grid lines straighten into one stable construct as the deed is programmed for the general good
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, fix = w9(T, s + 1, 2.4, Easing.easeInOutCubic), cy = 790;
  const line = (i, vert) => { const p = Array.from({ length: 13 }, (_, j) => { const w = (1 - fix) * 40 * Math.sin(j * 1.3 + i * 2 + t * 3); return vert ? (300 + i * 60 + w) + ' ' + (590 + j * 33.3) : (300 + j * 40) + ' ' + (590 + i * 50 + w); }); return 'M ' + p.join(' L '); };
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {Array.from({ length: 9 }, (_, i) => <g key={i}><path d={line(i, false)} fill="none" stroke={fix > 0.98 ? '#7dffc4' : ICE} strokeWidth="3" /><path d={line(i, true)} fill="none" stroke={fix > 0.98 ? '#7dffc4' : ICE} strokeWidth="3" /></g>)}
      {fix > 0.98 && <circle cx={540} cy={cy} r={60 + 6 * Math.sin(t * 4)} fill="rgba(255,255,255,.25)" stroke="#ffffff" strokeWidth="4" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{fix < 0.98 ? 'programming the deed…' : 'stable reality construct'}</Tag>
    <Header T={T} s={s} kicker="program your" title="deeds" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'when you wish to change the World', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'program your deeds for the general good', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>and reality<br />holds steady</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// universal benefit: three rings close round the figure, stable reality, core vitality, collective harmony
function Time7() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 790, L = ['stable reality', 'core vitality', 'collective harmony'], k = Math.min(3, Math.floor(Math.max(0, t - 0.6) / 0.8));
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {L.map((w, i) => i < k ? <g key={w}><circle cx={540} cy={cy} r={140 + i * 80 + 4 * Math.sin(t * 3 + i)} fill="none" stroke={k >= 3 ? '#7dffc4' : ICE} strokeWidth={i === 1 ? 6 : 3} strokeDasharray={i === 1 ? 'none' : '14 10'} /><text x={540} y={cy - 150 - i * 80} textAnchor="middle" style={{ font: '400 28px ' + W9.type, fill: k >= 3 ? '#7dffc4' : ICE }}>{w}</text></g> : null)}
      <Me x={540} y={cy + 40} c={k >= 3 ? '#7dffc4' : '#ffffff'} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{k < 3 ? 'deeds for universal benefit' : 'aligned'}</Tag>
    <Header T={T} s={s} kicker="universal" title="benefit" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'deeds for the good of all', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'build stable constructs', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>and improve your<br />core vitality</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// terminal: self-only deed unstable, general-good deed stable; run the greater good algorithm? Y; white out
function Now7() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3), color: '#ff7aa8' }}>&gt; deed for self alone · unstable</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3), color: '#ff7aa8' }}>&gt; deed for the general good · stable</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; collective harmony · online</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> run the greater good algorithm?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the ultimate" title="code" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>the general good is<br />the ultimate code</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>eternally and<br />forever</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
