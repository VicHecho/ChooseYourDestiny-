// ── day 6 (december): remote rendering & null zone protocol ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>remote.exe</span><span>day 6</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>remote rendering</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; null zone protocol</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'targeting… ' + Math.floor(clamp(prog) * 100) + '%' : 'lock · stream · nullify'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'non-local compilation', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="distance" p={p} size={140} seed={3106} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'project beyond', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'local space-time', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'distance becomes', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'your targeting', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'system', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>you are becoming a<br />non-local operator</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the remote<br />targeting protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['target: any place', 'method: A or B', 'range: far'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'compile events anywhere', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>the further out,<br />the more you get</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 1, remote targeting: a horizon with distant hills; a reticle locks on far away, the event streams out to it,
// and a range bar shows The Universe adding more the further the target is
function Event6() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, lock = w9(T, s + 0.6, 1.4, Easing.easeInOutCubic), stream = w9(T, s + 2.2, 2), hy = 860;
  const tx = lerp(540, 800, lock), ty = lerp(980, hy - 40, lock), rr = lerp(90, 46, lock);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d={'M 60 ' + hy + ' L 260 ' + (hy - 110) + ' L 420 ' + (hy - 40) + ' L 620 ' + (hy - 150) + ' L 820 ' + (hy - 60) + ' L 1020 ' + (hy - 120)} fill="none" stroke={ICE} strokeWidth="4" />
      <line x1={60} y1={hy} x2={1020} y2={hy} stroke="rgba(159,212,255,.4)" strokeWidth="2" />
      {[0, 1, 2, 3].map(k => <line key={k} x1={540} y1={1080} x2={300 + k * 160} y2={hy} stroke="rgba(159,212,255,.18)" strokeWidth="2" />)}
      <circle cx={tx} cy={ty} r={rr} fill="none" stroke={lock > 0.98 ? '#7dffc4' : '#ffffff'} strokeWidth="5" />
      {[[0, -1], [0, 1], [-1, 0], [1, 0]].map(([dx, dy], i) => <line key={i} x1={tx + dx * (rr + 20)} y1={ty + dy * (rr + 20)} x2={tx + dx * (rr - 14)} y2={ty + dy * (rr - 14)} stroke={lock > 0.98 ? '#7dffc4' : '#ffffff'} strokeWidth="4" />)}
      {stream > 0.02 && <path d={'M 540 1080 Q 640 ' + (hy + 60) + ' ' + tx + ' ' + ty} fill="none" stroke="#7dffc4" strokeWidth="4" strokeDasharray="12 10" strokeDashoffset={-t * 70} opacity={stream} />}
    </svg>
    <div style={{ position: 'absolute', left: 240, right: 240, top: 1080, height: 18, border: '2px solid ' + W9.glow, padding: 2, opacity: w9(T, s + 2.2, 0.3) }}><div style={{ width: (stream * 100) + '%', height: '100%', background: '#7dffc4' }}></div></div>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{stream < 0.3 ? 'acquire target lock' : 'the further, the more is added'}</Tag>
    <Step n={1} title={<span>lock on and<br />stream your event</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'pick the exact place', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'see it or picture it clearly', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>stream your event<br />to that location</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2, the null zone: an unwanted knot of red at one spot; awareness unfocuses there, it thins to scattered dots, and is gone
function Law6() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, blur = w9(T, s + 1.6, 1.2), thin = w9(T, s + 2.6, 2.4, Easing.easeInCubic), cx = 540, cy = 800;
  const knot = Array.from({ length: 10 }, (_, i) => { const a = i / 10 * Math.PI * 2; return (cx + Math.cos(a) * (90 + 30 * Math.sin(i * 3 + t * 4))) + ' ' + (cy + Math.sin(a) * (90 + 30 * Math.cos(i * 2 + t * 4))); }).join(' L ');
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID6 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {thin < 0.6 && <path d={'M ' + knot + ' Z'} fill="rgba(255,122,168,.15)" stroke="#ff7aa8" strokeWidth="5" opacity={1 - thin / 0.6} />}
      {thin > 0.05 && Array.from({ length: 24 }, (_, i) => { const a = i * 2.4, d = 60 + thin * 320 * ((i % 5) + 1) / 5; return <circle key={i} cx={cx + Math.cos(a) * d} cy={cy + Math.sin(a) * d} r={6} fill="#ff7aa8" opacity={Math.max(0, 1 - thin)} />; })}
      {blur > 0.02 && <circle cx={cx} cy={cy} r={220} fill="none" stroke="#ffffff" strokeWidth="3" strokeDasharray="4 16" opacity={blur * (1 - thin * 0.5)} transform={'rotate(' + (t * 20) + ' ' + cx + ' ' + cy + ')'} />}
      {thin > 0.98 && <circle cx={cx} cy={cy} r={220} fill="none" stroke="#7dffc4" strokeWidth="4" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{blur < 0.5 ? 'an unwanted situation' : (thin < 0.98 ? 'unfocus · it rarefies' : 'deleted from the simulation')}</Tag>
    <Step n={2} title={<span>deploy the<br />null zone</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'unfocus your awareness there', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'a vacuum, not a fight', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>a firewall made<br />of unfocus</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
