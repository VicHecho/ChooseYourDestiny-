// ── day 7 (december): cloud compute & universal alignment ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>cloud.exe</span><span>day 7</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>cloud compute</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; universal alignment</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'connecting… ' + Math.floor(clamp(prog) * 100) + '%' : 'observe · upload · compile'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate high-speed', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'processing protocols', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="servers" p={p} size={150} seed={3107} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'the farthest, most powerful', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'servers of your mind', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'distant clouds and leaves', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'run at maximum', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'processing speed', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>nature is your<br />processing network</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the cloud<br />compute protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['unit: cloud or leaf', 'method: A or B', 'speed: max'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'nature runs no destructive code', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>fast and<br />harmonious</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 1, cloud upload: a distant cloud drifts above the horizon; the reticle locks onto it and your event uploads to it
const Cloud = ({ x, y, sc = 1, c = '#ffffff', o = 1, fill = 'rgba(3,10,58,.85)' }) => <path opacity={o} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} d="M -120 30 Q -130 -20 -80 -24 Q -70 -70 -20 -60 Q 10 -100 60 -66 Q 110 -70 110 -24 Q 150 -10 130 30 Z" fill={fill} stroke={c} strokeWidth={5 / sc} />;
function Event7() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, lock = w9(T, s + 0.6, 1.4, Easing.easeInOutCubic), up = w9(T, s + 2.2, 2), hy = 900;
  const cx = 760 + Math.sin(t * 0.6) * 20, cy = 560;
  const tx = lerp(540, cx, lock), ty = lerp(1000, cy - 10, lock), rr = lerp(110, 150, lock);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={'M 60 ' + hy + ' L 260 ' + (hy - 70) + ' L 420 ' + (hy - 30) + ' L 620 ' + (hy - 90) + ' L 820 ' + (hy - 40) + ' L 1020 ' + (hy - 80)} fill="none" stroke="rgba(159,212,255,.5)" strokeWidth="3" />
      <Cloud x={260} y={620} sc={0.6} c="rgba(159,212,255,.45)" />
      <Cloud x={cx} y={cy} sc={1} c={up > 0.98 ? '#7dffc4' : '#ffffff'} fill={up > 0.98 ? 'rgba(125,255,196,.18)' : 'rgba(3,10,58,.85)'} />
      <circle cx={tx} cy={ty} r={rr} fill="none" stroke={lock > 0.98 ? '#7dffc4' : '#ffffff'} strokeWidth="4" strokeDasharray="10 8" />
      {up > 0.02 && <path d={'M 540 1060 Q 560 ' + (hy - 100) + ' ' + cx + ' ' + (cy + 30)} fill="none" stroke="#7dffc4" strokeWidth="4" strokeDasharray="12 10" strokeDashoffset={t * 70} opacity={up * (1 - (up > 0.98 ? 0.5 : 0))} />}
      {up > 0.02 && Array.from({ length: 5 }, (_, k) => { const f = ((t * 0.7 + k / 5) % 1); return <rect key={k} x={lerp(540, cx, f) - 8} y={lerp(1060, cy + 30, f) - 8} width={16} height={16} fill="#7dffc4" opacity={up} />; })}
    </svg>
    <div style={{ position: 'absolute', left: 240, right: 240, top: 1080, height: 18, border: '2px solid ' + W9.glow, padding: 2, opacity: w9(T, s + 2.2, 0.3) }}><div style={{ width: (up * 100) + '%', height: '100%', background: '#7dffc4' }}></div></div>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{up < 0.3 ? 'link to a distant cloud' : (up < 0.98 ? 'uploading your event…' : 'event uploaded')}</Tag>
    <Step n={1} title={<span>upload your event<br />to the cloud</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at a distant cloud or leaf', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'or see one clearly in your mind', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>project your event<br />onto it, see it form</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2, harmonious compilation: a scan sweeps the cloud for destructive code, finds none, and the event compiles cleanly
function Law7() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, scan = w9(T, s + 1.2, 2.2), comp = w9(T, s + 3.6, 1.6), cx = 540, cy = 780;
  const found = Math.floor(scan * 2048);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID7 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <Cloud x={cx} y={cy} sc={1.9} c={comp > 0.98 ? '#7dffc4' : '#ffffff'} fill={'rgba(125,255,196,' + (0.05 + 0.2 * comp) + ')'} />
      {scan > 0.02 && scan < 0.99 && <line x1={cx - 260} y1={lerp(cy - 210, cy + 70, scan)} x2={cx + 260} y2={lerp(cy - 210, cy + 70, scan)} stroke={ICE} strokeWidth="5" />}
      {comp > 0.02 && [0, 1, 2].map(k => <circle key={k} cx={cx} cy={cy - 60} r={(120 + k * 70) * comp} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={(1 - comp * 0.6) * (1 - k * 0.25)} />)}
    </svg>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1040, display: 'flex', justifyContent: 'center', font: '400 34px/1 ' + W9.type, color: scan > 0.98 ? '#7dffc4' : ICE, opacity: w9(T, s + 1.2, 0.3) }}>{scan < 0.98 ? 'scanning ' + found + ' blocks…' : 'destructive code found: 0'}</div>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{comp < 0.98 ? 'nature carries no destructive code' : 'harmonious compilation'}</Tag>
    <Step n={2} title={<span>execute a harmonious<br />compilation</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'the farthest reaches', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'process the fastest', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>your reality compiles<br />in harmony</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
