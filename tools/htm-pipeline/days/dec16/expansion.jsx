// ── icons for this day's scenes (line style, drawn in SVG) ──
const ICloud = ({ x, y, c = ICE, sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o}><path d="M -110 40 Q -122 -8 -72 -20 Q -60 -72 0 -62 Q 50 -92 92 -42 Q 142 -40 132 8 Q 144 46 92 48 Z" fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" /></g>;
const IRain = ({ x, y, t, c = ICE, h = 320, n = 6, w = 160, o = 1 }) => <g opacity={o}>{Array.from({ length: n * 2 }, (_, i) => { const xx = x - w / 2 + (i % n) * (w / (n - 1)), yy = y + ((t * 300 + i * 97) % h); return <line key={i} x1={xx} y1={yy} x2={xx - 7} y2={yy + 30} stroke={c} strokeWidth="4" strokeLinecap="round" />; })}</g>;
const IBird = ({ x, y, f = 0, c = '#ffffff', sc = 1 }) => <path d={'M ' + (x - 40 * sc) + ' ' + (y - f) + ' Q ' + (x - 20 * sc) + ' ' + (y - 10 * sc) + ' ' + x + ' ' + y + ' Q ' + (x + 20 * sc) + ' ' + (y - 10 * sc) + ' ' + (x + 40 * sc) + ' ' + (y - f)} fill="none" stroke={c} strokeWidth="6" strokeLinecap="round" />;
const ISun = ({ x, y, r = 60, c = '#ffe9a8', t = 0, o = 1 }) => <g opacity={o}><circle cx={x} cy={y} r={r} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="6" />{Array.from({ length: 10 }, (_, i) => { const a = i * Math.PI / 5 + t * 0.4; return <line key={i} x1={x + Math.cos(a) * (r + 16)} y1={y + Math.sin(a) * (r + 16)} x2={x + Math.cos(a) * (r + 44)} y2={y + Math.sin(a) * (r + 44)} stroke={c} strokeWidth="5" strokeLinecap="round" />; })}</g>;
const IMoon = ({ x, y, r = 56, c = '#ffffff', o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y - r) + ' A ' + r + ' ' + r + ' 0 1 0 ' + x + ' ' + (y + r) + ' A ' + (r * 0.7) + ' ' + r + ' 0 1 1 ' + x + ' ' + (y - r) + ' Z'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />;
const IWind = ({ x, y, t, c = ICE, o = 1 }) => <g opacity={o}>{[0, 1, 2].map(i => { const yy = y + i * 46, dx = (t * 120 + i * 60) % 120; return <path key={i} d={'M ' + (x - 120 + dx) + ' ' + yy + ' Q ' + (x - 60 + dx) + ' ' + (yy - 22) + ' ' + (x + dx) + ' ' + yy + ' T ' + (x + 120 + dx) + ' ' + yy} fill="none" stroke={c} strokeWidth="5" strokeLinecap="round" />; })}</g>;
const IDrop = ({ x, y, s = 1, c = ICE, o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y - 60 * s) + ' Q ' + (x + 46 * s) + ' ' + (y + 6 * s) + ' ' + x + ' ' + (y + 34 * s) + ' Q ' + (x - 46 * s) + ' ' + (y + 6 * s) + ' ' + x + ' ' + (y - 60 * s) + ' Z'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />;
const IMount = ({ x, y, c = ICE, o = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" strokeLinejoin="round"><path d={'M ' + (x - 130) + ' ' + y + ' L ' + (x - 40) + ' ' + (y - 130) + ' L ' + (x + 20) + ' ' + (y - 50) + ' L ' + (x + 60) + ' ' + (y - 100) + ' L ' + (x + 130) + ' ' + y + ' Z'} /><line x1={x - 160} y1={y} x2={x + 160} y2={y} /></g>;
const ITree = ({ x, y, c = ICE, o = 1, leaves = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 16} y={y - 70} width={32} height={110} rx={6} /><circle cx={x} cy={y - 140} r={95} strokeDasharray={leaves < 1 ? '10 ' + (10 + 30 * (1 - leaves)) : 'none'} /></g>;
const IHouse = ({ x, y, c = ICE, o = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 80} y={y - 200} width={160} height={200} />{[0, 1, 2].map(r => [0, 1].map(k => <rect key={r + '-' + k} x={x - 50 + k * 60} y={y - 175 + r * 55} width={40} height={34} />))}</g>;
const ITable = ({ x, y, c = ICE, o = 1 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 110} y={y - 110} width={220} height={24} rx={6} /><line x1={x - 90} y1={y - 86} x2={x - 90} y2={y} /><line x1={x + 90} y1={y - 86} x2={x + 90} y2={y} /></g>;
const IHand = ({ x, y, c = ICE, sc = 1, o = 1 }) => <g opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={-70} y={-60} width={140} height={150} rx={40} />{[[-58, -150, 70], [-22, -190, 110], [14, -196, 116], [50, -176, 96]].map(([fx, fy, fh], i) => <rect key={i} x={fx - 14} y={fy} width={30} height={fh + 10} rx={15} />)}<rect x={60} y={-40} width={30} height={92} rx={15} transform="rotate(-38 75 0)" /></g>;
const IHeart = ({ x, y, s = 1, c = '#ff7aa8', o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y + 60 * s) + ' C ' + (x - 110 * s) + ' ' + (y - 10 * s) + ' ' + (x - 60 * s) + ' ' + (y - 90 * s) + ' ' + x + ' ' + (y - 40 * s) + ' C ' + (x + 60 * s) + ' ' + (y - 90 * s) + ' ' + (x + 110 * s) + ' ' + (y - 10 * s) + ' ' + x + ' ' + (y + 60 * s) + ' Z'} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5" />;
const IStar = ({ x, y, r = 22, c = '#ffffff', o = 1 }) => <path opacity={o} d={'M ' + x + ' ' + (y - r) + ' L ' + (x + r * 0.28) + ' ' + (y - r * 0.28) + ' L ' + (x + r) + ' ' + y + ' L ' + (x + r * 0.28) + ' ' + (y + r * 0.28) + ' L ' + x + ' ' + (y + r) + ' L ' + (x - r * 0.28) + ' ' + (y + r * 0.28) + ' L ' + (x - r) + ' ' + y + ' L ' + (x - r * 0.28) + ' ' + (y - r * 0.28) + ' Z'} fill={c} />;
const IEye = ({ x, y, w = 300, open = 1, c = ICE }) => <g fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="6"><path d={'M ' + (x - w / 2) + ' ' + y + ' Q ' + x + ' ' + (y - w * 0.42 * open) + ' ' + (x + w / 2) + ' ' + y + ' Q ' + x + ' ' + (y + w * 0.42 * open) + ' ' + (x - w / 2) + ' ' + y + ' Z'} />{open > 0.3 && <circle cx={x} cy={y} r={w * 0.15 * open} fill={c} opacity={0.9} />}</g>;
const IChip = ({ x, y, c = ICE, o = 1, on = 0 }) => <g opacity={o} fill="rgba(3,10,58,.85)" stroke={c} strokeWidth="5"><rect x={x - 110} y={y - 110} width={220} height={220} rx={14} /><rect x={x - 60} y={y - 60} width={120} height={120} rx={8} fill={on ? 'rgba(125,255,196,.35)' : 'rgba(3,10,58,.85)'} />{[-75, -25, 25, 75].map(k => <g key={k}><line x1={x + k} y1={y - 110} x2={x + k} y2={y - 145} /><line x1={x + k} y1={y + 110} x2={x + k} y2={y + 145} /><line x1={x - 110} y1={y + k} x2={x - 145} y2={y + k} /><line x1={x + 110} y1={y + k} x2={x + 145} y2={y + k} /></g>)}</g>;
const ILock = ({ x, y, open = 0, c = ICE, o = 1 }) => <g opacity={o} fill="none" stroke={c} strokeWidth="6"><path d={'M ' + (x - 34) + ' ' + (y - 10 - 30 * open) + ' L ' + (x - 34) + ' ' + (y - 50 - 30 * open) + ' A 34 34 0 0 1 ' + (x + 34) + ' ' + (y - 50 - 30 * open) + ' L ' + (x + 34) + ' ' + (y - 30 - 30 * open)} /><rect x={x - 54} y={y - 10} width={108} height={84} rx={10} fill="rgba(3,10,58,.85)" /><circle cx={x} cy={y + 30} r={9} fill={c} /></g>;
const IWall = ({ x, y, cols = 6, rows = 5, o = 1, c = ICE }) => <g opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="4">{Array.from({ length: rows }, (_, r) => Array.from({ length: cols }, (_, k) => <rect key={r + '-' + k} x={x + k * 100 + (r % 2 ? 50 : 0) - cols * 50} y={y + r * 60 - rows * 30} width={96} height={56} />))}</g>;
const IGlobe = ({ x, y, r = 170, c = ICE, spin = 0, draw = 1 }) => <g fill="none" stroke={c}><circle cx={x} cy={y} r={r} strokeWidth="6" fill="rgba(3,10,58,.85)" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - draw} />{draw > 0.5 && [-0.5, 0, 0.5].map(k => <ellipse key={'a' + k} cx={x} cy={y + k * r} rx={r * Math.sqrt(1 - k * k)} ry={r * 0.12} strokeWidth="2" opacity={(draw - 0.5) * 2} />)}{draw > 0.5 && [0, 60, 120].map(k => <ellipse key={'b' + k} cx={x} cy={y} rx={Math.abs(r * Math.cos((k + spin) * Math.PI / 180))} ry={r} strokeWidth="2" opacity={(draw - 0.5) * 2} />)}</g>;
const IFig = ({ x, y, c = '#ffffff', o = 1, sc = 1 }) => <g opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}><circle cx={0} cy={-70} r={30} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /><path d="M -50 60 Q 0 -60 50 60 Z" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /></g>;
// a moving dashed stream from one point to another
const IStream = ({ x1, y1, x2, y2, t, p = 1, c = '#7dffc4', bend = 0 }) => <path d={'M ' + x1 + ' ' + y1 + ' Q ' + ((x1 + x2) / 2 + bend) + ' ' + ((y1 + y2) / 2) + ' ' + (x1 + (x2 - x1) * p) + ' ' + (y1 + (y2 - y1) * p)} fill="none" stroke={c} strokeWidth="5" strokeDasharray="12 10" strokeDashoffset={-t * 70} strokeLinecap="round" />;

function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>harmony.exe</span><span>day 16</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 56px/1.05 ' + W9.serif, color: W9.white }}>the omnipresent harmony</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? "tuning to harmony…" + ' ' + Math.floor(prog * 100) + '%' : "feel · generate · become"}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;

// points of harmony light up everywhere across the field: where it was, where it is, where it will be
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6;
  const pts = Array.from({ length: 24 }, (_, i) => [140 + (i * 137) % 800, 470 + (i * 211) % 580]), k = Math.floor(clamp((t - 0.5) / 3) * pts.length);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {pts.map(([x, y], i) => <g key={i} opacity={i < k ? 1 : 0.15}><circle cx={x} cy={y} r={8 + 4 * Math.sin(t * 3 + i)} fill={i % 3 === 0 ? '#7dffc4' : ICE} />{i < k && <circle cx={x} cy={y} r={20 + 10 * Math.sin(t * 2 + i)} fill="none" stroke={ICE} strokeWidth="2" opacity={0.5} />}</g>)}
      {['where it was', 'where it is', 'where it will be'].map((l, i) => <text key={l} x={[230, 540, 850][i]} y={1100} textAnchor="middle" style={{ font: '400 28px ' + W9.type, fill: ICE, opacity: w9(T, s + 1 + i * 0.8, 0.3) }}>{l}</text>)}
    </svg>

    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{k < 24 ? 'harmony everywhere' : 'the harmony of growth'}</Tag>
    <Header T={T} s={s} kicker={"feel the"} title={"ubiquitous harmony"} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, "where it is, where it was", 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, "and where it will be", 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the harmony of<br />your growth</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}


// waves of love and joy ring outward from the figure; you are generating harmony
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4;
  const gen = w9(T, s + 0.8, 1.6), on = gen > 0.98;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {Array.from({ length: 6 }, (_, i) => { const p = ((t * 0.3) + i / 6) % 1; return <circle key={i} cx={540} cy={790} r={80 + 380 * p} fill="none" stroke={i % 2 ? '#7dffc4' : '#ff7aa8'} strokeWidth="4" opacity={(1 - p) * gen} />; })}
      <Me x={540} y={820} c={on ? '#7dffc4' : '#ffffff'} sc={0.9} />
    </svg>

    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{on ? 'you are generating it' : 'waves of love and joy'}</Tag>
    <Header T={T} s={s} kicker={"become a source of"} title={"harmonious waves"} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, "waves of love and joy", 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, "flow from your harmony", 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>not finding harmony,<br />generating it</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}


// the harmony of metamorphosis: three rings slide together into one
function Time16() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, cy = 780, join = w9(T, s + 0.8, 2, Easing.easeInOutCubic), one = join > 0.98;
  const R = [["was not", -90], ["is not", 30], ["will be", 150]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {R.map(([l, a], i) => { const d = 170 * (1 - join), x = 540 + Math.cos(a * Math.PI / 180) * d, y = cy + Math.sin(a * Math.PI / 180) * d; return <g key={i}><circle cx={x} cy={y} r={150} fill="none" stroke={one ? '#7dffc4' : [ICE, '#ffffff', W9.glow][i]} strokeWidth="5" />{!one && <text x={x + Math.cos(a * Math.PI / 180) * 60} y={y + Math.sin(a * Math.PI / 180) * 60 + 10} textAnchor="middle" style={{ font: '400 28px ' + W9.type, fill: ICE, opacity: 1 - join }}>{l}</text>}</g>; })}
      {one && <circle cx={540} cy={cy} r={230 + 8 * Math.sin(t * 4)} fill="none" stroke="#ffffff" strokeWidth="3" strokeDasharray="4 12" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{one ? "metamorphosis" : "change · transform · become"}</Tag>
    <Header T={T} s={s} kicker={"the harmony of"} title={"metamorphosis"} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, "change and transformation", 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, "into eternal life", 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the World,<br />harmonious forever</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// final directive: terminal; then the answer, white out
function Now16() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>{"> battle · won"}</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>{"> role · benevolent warrior"}</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>{"> task · eternal faith for all"}</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, "> accept the role?", 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker={"identity update"} title={"benevolent warrior"} />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>you are a warrior,<br />your battle is won</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>enjoy The Source's<br />eternal benevolence</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
