// ── day 19 (december): entropy reversal & the eternal instant ──
const GLOWF = 'drop-shadow(0 0 12px #1238ff) drop-shadow(0 0 3px #9fd4ff)';
const Tag = ({ x, y, children, o = 1, center }) => <div style={{ position: 'absolute', left: center ? x - 260 : x, top: y, width: center ? 520 : 'auto', display: 'flex', justifyContent: center ? 'center' : 'flex-start', opacity: o }}><span style={{ font: '400 30px/1 ' + W9.type, color: W9.deep, background: W9.glow, padding: '8px 12px', whiteSpace: 'nowrap' }}>{children}</span></div>;
// a simple figure: head and shoulders, drawn in the room's line style
const Fig = ({ x, y, c = '#ffffff', o = 1, sc = 1 }) => <g opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}><circle cx={0} cy={-70} r={30} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /><path d="M -50 60 Q 0 -60 50 60 Z" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /></g>;
// hook: a loop draws itself, then breaks open as the line lands
function Hook() {
  const { T } = useComposition(); const [s, e] = S('Hook');
  const draw = w9(T, s + 0.1, 0.9), brk = w9(T, s + 1.5, 0.5, Easing.easeOutBack), cy = 820, R = 230;
  const gap = 40 * brk, a0 = (-90 + gap) * Math.PI / 180, a1 = (270 - gap) * Math.PI / 180;
  const arc = 'M ' + (540 + Math.cos(a0) * R) + ' ' + (cy + Math.sin(a0) * R) + ' A ' + R + ' ' + R + ' 0 1 1 ' + (540 + Math.cos(a1) * R) + ' ' + (cy + Math.sin(a1) * R);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e, 0.25) }}>
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={arc} fill="none" stroke={brk > 0.05 ? '#ffffff' : ICE} strokeWidth="10" strokeLinecap="round" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - draw} />
      {brk < 0.05 && <circle cx={540 + Math.cos((-90 + 360 * draw) * Math.PI / 180) * R} cy={cy + Math.sin((-90 + 360 * draw) * Math.PI / 180) * R} r={16} fill="#ffffff" />}
      {brk > 0.05 && [-1, 1].map(d => <line key={d} x1={540 + d * 18} y1={cy - R} x2={540 + d * (18 + 60 * brk)} y2={cy - R - 50 * brk} stroke="#ffffff" strokeWidth="6" strokeLinecap="round" opacity={brk} />)}
    </svg>
    <Col top={300} gap={20}>
      <Glow size={56} style={{ color: ICE }}>{typed(T, s + 0.1, 'break the cycle today', 26)}</Glow>
    </Col>
    <Col top={1180} gap={20}>
      <Serif size={66} w={700} off={7} style={{ opacity: w9(T, s + 1.1, 0.25) }}>or the loop will<br />repeat tomorrow</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}


function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.3, 0.4), prog = ((T - s - 1.8) / 1.4);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>preserve.exe</span><span>day 19</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 62px/1.05 ' + W9.serif, color: W9.white }}>entropy reversal</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the eternal instant</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'scanning for laws… ' + Math.floor(clamp(prog) * 100) + '%' : 'event · law · cohesion'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

function Brief() {
  const { T } = useComposition(); const [s, e] = S('Brief');
  const p = w9(T, s + 2.2, 2.4, Easing.easeOutCubic), A = s + 5.2;
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: W9.deep, opacity: out(T, e) }}>
    <Plate kind="blue" blur={10} opacity={0.45} drift={6} />
    <Flash T={T} t={s + 2.2} o={0.3} />
    <Flash T={T} t={s + 4.6} o={0.45} />
    <Col top={240} gap={30}>
      <Glow size={44} style={{ letterSpacing: '0.2em' }}>{typed(T, s + 0.1, 'mission brief', 22)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, "activate the", 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, "preservation protocol", 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="cohesion" p={p} size={120} seed={3119} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, "wholes fall to parts", 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, "don't accept it", 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, "find the laws", 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, "that would", 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, "prevent it", 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>command cohesion<br />over dissipation</Serif>
    </Floor>
  </div></Shot>;
}

function Hack() {
  const { T } = useComposition(); const [s, e] = S('Hack');
  const scan = 1 - (((T - s) * 0.35) % 1);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Flash T={T} t={s + 0.5} o={0.35} />
    <Col top={200} gap={20}>
      <Glow size={44} style={{ letterSpacing: '0.2em' }}>{typed(T, s + 0.1, 'primary hack', 18)}</Glow>
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>unity<br />preservation</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {["watch: breakup", "find: the law", "apply: unity"].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, "reverse the code of loss", 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>find the code<br />of preservation</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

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

// a cloud breaks into raindrops and a tree crown sheds its leaves: a whole into scattered parts
function Event19() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2;
  const br = w9(T, s + 0.8, 3), drops = Array.from({ length: 10 }, (_, i) => [200 + i * 26, 640 + ((t * 220 + i * 61) % 380)]), leaves = Array.from({ length: 9 }, (_, i) => [700 + (i % 3) * 70 + 30 * Math.sin(t * 2 + i), 560 + ((t * 120 + i * 47) % 480)]);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <ICloud x={320} y={560} sc={0.9} o={1 - 0.5 * br} />
      {br > 0.1 && drops.map(([x, y], i) => <line key={'d' + i} x1={x} y1={y} x2={x - 6} y2={y + 26} stroke={ICE} strokeWidth="4" strokeLinecap="round" opacity={br} />)}
      <ITree x={780} y={1020} leaves={1 - 0.7 * br} />
      {br > 0.1 && leaves.map(([x, y], i) => <ellipse key={'l' + i} cx={x} cy={y} rx={16} ry={8} fill="none" stroke="#7dffc4" strokeWidth="3" transform={'rotate(' + (t * 90 + i * 40) + ' ' + x + ' ' + y + ')'} opacity={br} />)}
    </svg>

    <Tag x={540} y={1170} center o={w9(T, s + 0.8, 0.3)}>{t < 3.4 ? 'a cloud into rain' : 'a crown into leaves'}</Tag>
    <Step n={1} title={<span>select an<br />entropic event</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, "a cloud breaking into rain", 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, "a tree shedding its leaves", 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>a whole into<br />scattered parts</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the law is found and the scatter runs backward: drops rise into the cloud, leaves return to the crown
function Law19() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8;
  const law = w9(T, s + 0.6, 2.4), rev = w9(T, s + 3.4, 2.6, Easing.easeInOutCubic), done = rev > 0.98;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <ICloud x={320} y={560} sc={0.9} c={done ? '#7dffc4' : ICE} />
      {Array.from({ length: 10 }, (_, i) => { const x = 200 + i * 26, y0 = 980 - (i * 37) % 300, y = lerp(y0, 600, rev); return rev < 0.98 ? <line key={'d' + i} x1={x} y1={y} x2={x - 6} y2={y + 26} stroke={ICE} strokeWidth="4" strokeLinecap="round" /> : null; })}
      <ITree x={780} y={1020} leaves={0.3 + 0.7 * rev} c={done ? '#7dffc4' : ICE} />
      {Array.from({ length: 9 }, (_, i) => { const a = i / 9 * Math.PI * 2, hx = 780 + Math.cos(a) * 80, hy = 880 + Math.sin(a) * 80, fx = 640 + (i % 3) * 110, fy = 1050, x = lerp(fx, hx, rev), y = lerp(fy, hy, rev); return <ellipse key={'l' + i} cx={x} cy={y} rx={16} ry={8} fill="none" stroke="#7dffc4" strokeWidth="3" transform={'rotate(' + (i * 40) + ' ' + x + ' ' + y + ')'} />; })}
    </svg>

    <Tag x={540} y={1170} center o={w9(T, s + 0.8, 0.3)}>{law < 0.98 ? 'searching for the law…' : (done ? 'cohesion held' : 'reversing…')}</Tag>
    <Step n={2} title={<span>find the<br />law of unity</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, "what would keep it whole?", 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, "apply the anti-entropic law", 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>controlled,<br />harmonious stability</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

