// ── day 3 (december): reflected reality & world selection ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>mirror.exe</span><span>day 3</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>reflected reality</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; world selection</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'reflecting… ' + Math.floor(clamp(prog) * 100) + '%' : 'select · project · render'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'mirroring protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="reflect" p={p} size={150} seed={3103} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'nature is your', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'reflective surface', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'a flower', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'or a plant', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'real or imagined', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>you’re not an observer,<br />you’re the renderer</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the reflected<br />result protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['interface: plant', 'mode: reflect', 'method: A or B'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'render your result', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>in the light that<br />reflects off it</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a flower: stem, two leaves and a ring of petals around a centre; grow 0..1 draws it in; dash makes it imagined
const Flower3 = ({ x, y, grow = 1, c = '#ffffff', dash = 'none', glow = 0 }) => <g stroke={c} strokeDasharray={dash} fill="none">
  <path d={'M ' + x + ' ' + (y + 320) + ' C ' + (x - 30) + ' ' + (y + 220) + ' ' + (x + 30) + ' ' + (y + 120) + ' ' + x + ' ' + (y + 40)} strokeWidth="6" pathLength="1" strokeDashoffset={dash === 'none' ? 1 - clamp(grow * 2) : 0} strokeDasharray={dash === 'none' ? 1 : dash} />
  {grow > 0.4 && [-1, 1].map(d => <path key={d} d={'M ' + x + ' ' + (y + 200) + ' q ' + (d * 90) + ' -40 ' + (d * 110) + ' 30 q ' + (d * -60) + ' 10 ' + (d * -110) + ' -30 Z'} strokeWidth="4" fill="rgba(125,255,196,.08)" opacity={clamp((grow - 0.4) * 3)} />)}
  {grow > 0.6 && Array.from({ length: 8 }, (_, i) => <ellipse key={i} cx={x} cy={y - 40} rx={26} ry={62} strokeWidth="4" fill={'rgba(125,255,196,' + (0.06 + 0.25 * glow) + ')'} transform={'rotate(' + (i * 45) + ' ' + x + ' ' + y + ')'} opacity={clamp((grow - 0.6) * 3)} />)}
  {grow > 0.6 && <circle cx={x} cy={y} r={24} fill={'rgba(255,255,255,' + (0.3 + 0.5 * glow) + ')'} />}
</g>;

// step 1, select your interface: a flower draws itself, then appears again, dashed, as an imagined one; the effect is identical
function Event3() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, grow = w9(T, s + 0.6, 2), alt = w9(T, s + 3, 0.8);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Flower3 x={lerp(540, 330, alt)} y={680} grow={grow} c="#ffffff" />
      {alt > 0.05 && <g opacity={alt}><Flower3 x={760} y={680} grow={1} c="#7dffc4" dash="14 10" /></g>}
    </svg>
    {alt > 0.3 && [['real', 330], ['imagined', 760]].map(([w, x]) => <div key={w} style={{ position: 'absolute', left: x - 120, width: 240, top: 1050, textAlign: 'center', font: '400 30px/1 ' + W9.type, color: w === 'real' ? ICE : '#7dffc4', opacity: alt }}>{w}</div>)}
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{alt < 0.5 ? 'choose a flower or a plant' : 'the effect is identical'}</Tag>
    <Step n={1} title={<span>select your<br />interface</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at a real plant', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'or picture one clearly', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>in harmony with<br />the system</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// steps 2-3, projection: light hits the flower and reflects off it, and in the reflected light the result takes shape and settles
function Law3() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, rays = w9(T, s + 0.6, 1.4), form = w9(T, s + 2.2, 1.6, Easing.easeOutBack), settle = w9(T, s + 4.2, 1.2);
  const fx = 400, fy = 760;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID3 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {[-1, 0, 1].map(k => <g key={k} opacity={rays}><line x1={120} y1={480 + k * 50} x2={fx - 10} y2={fy - 40 + k * 20} stroke="#ffffff" strokeWidth="3" strokeDasharray="10 8" strokeDashoffset={-t * 50} /><line x1={fx + 20} y1={fy - 40 + k * 20} x2={lerp(fx + 20, 780, rays)} y2={lerp(fy - 40 + k * 20, 650 + k * 40, rays)} stroke="#7dffc4" strokeWidth="4" strokeDasharray="10 8" strokeDashoffset={-t * 50} /></g>)}
      <Flower3 x={fx} y={fy} grow={1} c="#ffffff" glow={rays} />
      {form > 0.02 && <g transform={'translate(800 650) scale(' + form + ')'}><circle r={100} fill="rgba(125,255,196,.15)" stroke="#ffffff" strokeWidth="5" /><path d="M -40 0 L -10 30 L 45 -30" fill="none" stroke="#7dffc4" strokeWidth="10" strokeLinecap="round" strokeLinejoin="round" /></g>}
      {settle > 0.02 && <circle cx={800} cy={650} r={135} fill="none" stroke="#7dffc4" strokeWidth="3" strokeDasharray="6 10" opacity={settle} transform={'rotate(' + (t * 30) + ' 800 650)'} />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{form < 0.5 ? 'the light off its surface' : (settle < 0.5 ? 'your result · taking shape' : 'harmonized · by the plant')}</Tag>
    <Step n={2} title={<span>project into<br />the reflection</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'see the light reflecting off it', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'your result is taking shape', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>you are<br />creating it</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
