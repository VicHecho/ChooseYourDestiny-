// ── day 23 (cycle two): divine actualization & the unified field ──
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
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>gardener.exe</span><span>day 23</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 70px/1.05 ' + W9.serif, color: W9.white }}>divine actualization</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>&amp; the unified field</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (clamp(prog) * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'evolving… ' + Math.floor(clamp(prog) * 100) + '%' : 'nurture · evolve · unify'}</div>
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
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 0.8, 'activate the purpose-driven', 26)}</Glow>
      <Glow size={46} style={{ color: ICE }}>{typed(T, s + 1.5, 'evolution protocol', 26)}</Glow>
    </Col>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 640, opacity: w9(T, s + 2, 0.3) }}><Converge text="evolve" p={p} size={150} seed={2323} ax={900} ay={360} /></div>
    <Col top={930} style={{ opacity: out(T, A, 0.3) }}><Glow size={42}>{typed(T, s + 2.8, 'develop every element', 30)}</Glow><Glow size={42}>{typed(T, s + 3.8, 'toward its divine purpose', 30)}</Glow></Col>
    <Col top={930}><Glow size={42}>{typed(T, A + 0.1, 'no longer just a user', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 0.9, 'you are becoming', 26)}</Glow><Glow size={42} style={{ color: ICE }}>{typed(T, A + 1.8, 'a gardener of reality', 26)}</Glow></Col>
    <Floor top={1270} gap={8} fade={0.3}>
      <Serif size={58} w={700} style={{ opacity: w9(T, s + 7.4, 0.4) }}>nurturing all code toward<br />its highest expression</Serif>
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
      <Serif size={74} w={700} off={7} style={{ opacity: w9(T, s + 0.5, 0.3), lineHeight: 1.05 }}>the holistic<br />development protocol</Serif>
    </Col>
    <div style={{ position: 'absolute', left: 140, right: 140, top: 700, height: 586, overflow: 'hidden', border: '3px solid ' + W9.glow, boxShadow: '0 0 40px ' + W9.blue, opacity: w9(T, s + 1, 0.4) }}>
      <Wall style={{ left: -140, top: 0, width: W, height: 586, backgroundSize: W + 'px auto', backgroundPosition: '0 -878px', backgroundRepeat: 'no-repeat' }} />
      <Tint o={0.6} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586 - 3, height: 6, background: ICE, boxShadow: '0 0 30px ' + ICE }}></div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: scan * 586, bottom: 0, background: 'rgba(18,56,255,.25)' }}></div>
    </div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1302, display: 'flex', justifyContent: 'center', gap: 10 }}>
      {['view: panoramic', 'field: all', 'mode: evolve'].map((x, i) => <div key={i} style={{ whiteSpace: 'nowrap', font: '400 26px/1 ' + W9.type, color: ICE, background: 'rgba(3,10,58,.85)', padding: '10px 12px', border: '2px solid ' + W9.glow, opacity: w9(T, s + 1.8 + i * 0.6, 0.2) }}>{x}</div>)}
    </div>
    <Col top={1420} gap={24}>
      <Glow size={44}>{typed(T, s + 2, 'become a conscious agent of', 26)}</Glow>
      <Serif size={56} style={{ opacity: w9(T, s + 3.4, 0.4) }}>the Universe's<br />evolutionary impulse</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// a sprout at (x, y) grown to g (0..1)
const Sprout = ({ x, y, g, c = '#7dffc4', sc = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={Math.min(1, g * 3)}><line x1={0} y1={0} x2={0} y2={-70 * g} stroke={c} strokeWidth="5" strokeLinecap="round" />{g > 0.4 && <ellipse cx={-16} cy={-40 * g} rx={16 * g} ry={7 * g} fill={c} transform={'rotate(-30 -16 ' + (-40 * g) + ')'} />}{g > 0.6 && <ellipse cx={16} cy={-56 * g} rx={16 * g} ry={7 * g} fill={c} transform={'rotate(30 16 ' + (-56 * g) + ')'} />}{g > 0.9 && <circle cx={0} cy={-74} r={10} fill="#ffffff" />}</g>;
const FIELD = Array.from({ length: 21 }, (_, k) => [150 + (k % 7) * 130 + (Math.floor(k / 7) % 2) * 60, 600 + Math.floor(k / 7) * 180, (k * 37 % 11) / 11]);

// step 1: engage the panoramic view; a whole field of seeds, and every one grows toward its purpose at once
function Event23() {
  const { T } = useComposition(); const [s, e] = S('Event');
  const t = Math.max(0, T - s), mid = s + 4.4, g = k => clamp((t - 0.8 - FIELD[k][2] * 1.2) / 2.2), all = w9(T, s + 0.6, 3.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {FIELD.map(([x, y], k) => <g key={k}><ellipse cx={x} cy={y + 4} rx={30} ry={8} fill="rgba(159,212,255,.25)" /><Sprout x={x} y={y} g={g(k)} c={g(k) > 0.95 ? '#7dffc4' : ICE} /></g>)}
    </svg>
    <Tag x={540} y={1150} center o={w9(T, s + 0.8, 0.3)}>{'all of reality · evolving · ' + Math.round(all * 100) + '%'}</Tag>
    <Tag x={540} y={1250} center o={w9(T, s + 3.2, 0.3)}>every element · its divine purpose</Tag>
    <Step n={1} title={<span>engage the<br />panoramic view</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'concentrate on all of reality', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2, 'every element, evolving', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={54} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>toward its<br />divine purpose</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step 2: integrate the command stream; your result streams down into the field and blooms as one part of it
function Law23() {
  const { T } = useComposition(); const [s, e] = S('Law');
  const t = Math.max(0, T - s), mid = s + 5.6, hold = w9(T, s + 0.8, 2.4, Easing.easeOutCubic), go = w9(T, mid + 0.1, 1.4, Easing.easeInOutCubic), bloom = w9(T, mid + 1.5, 1.2, Easing.easeOutBack);
  const tx = FIELD[10][0], ty = FIELD[10][1], y = lerp(470, ty - 70, go);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <div style={{ position: 'absolute', inset: 0, background: GRID23 }}></div>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {FIELD.map(([x, yy], k) => k === 10 ? null : <Sprout key={k} x={x} y={yy} g={1} c={ICE} sc={0.8} />)}
      <line x1={tx} y1={470} x2={tx} y2={y} stroke="#7dffc4" strokeWidth="4" strokeDasharray="12 10" strokeDashoffset={-t * 60} opacity={go > 0 && go < 1 ? 0.9 : 0} />
      {go < 1 && <circle cx={tx} cy={y} r={16 + 20 * hold} fill="#ffffff" opacity={0.4 + 0.6 * hold} />}
      {go >= 1 && <g transform={'translate(' + tx + ' ' + ty + ') scale(' + (0.6 + 1.2 * bloom) + ')'}><Sprout x={0} y={0} g={1} c="#7dffc4" />{Array.from({ length: 6 }, (_, j) => <ellipse key={j} cx={0} cy={-90} rx={8} ry={18} fill="#7dffc4" transform={'rotate(' + j * 60 + ' 0 -74)'} />)}</g>}
      {go >= 1 && [0, 1].map(k => <circle key={k} cx={tx} cy={ty - 60} r={80 + ((t * 70 + k * 90) % 180)} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={0.5 - ((t * 70 + k * 90) % 180) / 400} />)}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{go < 1 ? (hold < 0.98 ? 'your result · forming' : 'result · held in the field') : 'your result · part of the unfolding'}</Tag>
    <Step n={2} title={<span>integrate the<br />command stream</span>} T={T} at={s + 0.1} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.7, 'hold the whole field in focus', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 2.4, 'and stream your result into it', 28)}</Glow>
    </Col>
    <Col top={1400} gap={20}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.4, 0.4) }}>your goal becomes part of<br />the universal unfolding</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
