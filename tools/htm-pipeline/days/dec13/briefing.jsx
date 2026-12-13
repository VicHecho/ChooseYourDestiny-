// ── day 13 (december): structural analysis & creator's blueprint ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>decompile.exe</span><span>day 13</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 62px/1.05 ' + W9.serif, color: W9.white }}>structural analysis</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; creator's blueprint</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'decompiling… ' + Math.floor(clamp(prog) * 100) + '%' : 'parts · links · command'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'decompile protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="decompile" p={p} size={120} seed={3113} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'take it apart in your mind', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'see how the parts connect', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'then rebuild reality', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'according to', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'your will', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>a core skill of<br />reality hacking</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the connection<br />matrix</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['scan: parts', 'map: links', 'inject: command'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'read its source code', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>then recompile it<br />with a new command</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 1, select and decompile: a tree (never a person) splits apart into its separate parts
function Event13() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.2, split = w9(T, s + 1.6, 1.8, Easing.easeInOutCubic), cx = 540, cy = 760;
  const parts = [[0, 80, 48, 160, 'trunk'], [0, -90, 260, 180, 'crown'], [-70, 170, 90, 26, 'root'], [70, 170, 90, 26, 'root'], [-120, 10, 90, 24, 'branch'], [120, 10, 90, 24, 'branch']];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.35} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {parts.map(([dx, dy, w, h, k], i) => { const ex = dx * (1 + 1.6 * split), ey = dy * (1 + 0.6 * split); return <g key={i}><rect x={cx + ex - w / 2} y={cy + ey - h / 2} width={w} height={h} rx={k === 'crown' ? h / 2 : 6} fill="rgba(3,10,58,.85)" stroke={split > 0.98 ? '#7dffc4' : ICE} strokeWidth="4" strokeDasharray={split > 0.05 ? '14 8' : 'none'} />{split > 0.6 && <text x={cx + ex} y={cy + ey + h / 2 + 34} textAnchor="middle" style={{ font: '400 26px ' + W9.type, fill: ICE, opacity: (split - 0.6) / 0.4 }}>{k}</text>}</g>; })}
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{split < 0.3 ? 'pick an object' : 'see its parts'}</Tag>
    <Step n={1} title={<span>select and<br />decompile</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'a truck, a tree, a stone', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'never a human being', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>not one form, but<br />connected parts</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2, map the connections and inject the new command: links light up between the parts, then a stream runs through the whole matrix
function Law13() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.8, link = w9(T, s + 0.8, 2.2), inj = w9(T, s + 3.4, 1.6), cx = 540, cy = 800;
  const N = [[540, 560], [330, 700], [750, 700], [400, 930], [680, 930], [540, 1060], [540, 790]];
  const L = [[0, 6], [1, 6], [2, 6], [3, 6], [4, 6], [5, 6], [0, 1], [0, 2], [1, 3], [2, 4], [3, 5], [4, 5]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID12 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {L.map(([a, b], i) => { const on = clamp(link * L.length - i); return on > 0 ? <line key={i} x1={N[a][0]} y1={N[a][1]} x2={lerp(N[a][0], N[b][0], on)} y2={lerp(N[a][1], N[b][1], on)} stroke={inj > 0.05 ? '#7dffc4' : ICE} strokeWidth={inj > 0.05 ? 5 : 3} strokeDasharray={inj > 0.05 ? '12 10' : 'none'} strokeDashoffset={-t * 70} /> : null; })}
      {N.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={i === 6 ? 34 : 24} fill={inj > 0.98 ? 'rgba(125,255,196,.3)' : 'rgba(3,10,58,.9)'} stroke={inj > 0.05 ? '#7dffc4' : '#ffffff'} strokeWidth="5" />)}
      {inj > 0.98 && <circle cx={cx} cy={cy} r={330 + 10 * Math.sin(t * 4)} fill="none" stroke="#7dffc4" strokeWidth="3" />}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{inj < 0.05 ? 'mapping links…' : (inj < 0.98 ? 'streaming the command…' : 'repurposed, not broken')}</Tag>
    <Step n={2} title={<span>map it, then<br />inject the command</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'find what binds the parts', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'stream your result through it', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>repurpose the<br />structure</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
