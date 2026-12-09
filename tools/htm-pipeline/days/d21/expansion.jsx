function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>builder.exe</span><span>day 21</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the eternal builder</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'building… ' + Math.floor(prog * 100) + '%' : 'see · build · act'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

// the unity of perception and creation: a stream runs down a mountain; an eye traces the flow, then a mind traces the same flow
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, draw = w9(T, s + 0.3, 1.6), eye = w9(T, s + 1.6, 0.6), mind = w9(T, s + 3.2, 0.6);
  const STREAM = 'M 560 470 C 520 560, 600 620, 540 700 S 470 820, 560 900 S 640 980, 600 1040';
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <path d="M 150 1060 L 420 640 L 560 440 L 700 620 L 930 1060 Z" fill="rgba(3,10,58,.9)" stroke={ICE} strokeWidth="5" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - draw} />
      <path d="M 500 520 L 560 440 L 620 520 L 590 510 L 560 540 L 530 505 Z" fill="#ffffff" opacity={draw} />
      <path d={STREAM} fill="none" stroke={W9.glow} strokeWidth="14" strokeLinecap="round" opacity={draw * 0.6} />
      <path d={STREAM} fill="none" stroke="#7dffc4" strokeWidth="6" strokeLinecap="round" strokeDasharray="20 28" strokeDashoffset={-t * 90} opacity={draw} />
      <g transform="translate(250 560)" opacity={eye}><path d="M -70 0 Q 0 -50 70 0 Q 0 50 -70 0 Z" fill="none" stroke="#ffffff" strokeWidth="5" /><circle cx={0} cy={0} r={18} fill="#7dffc4" /></g>
      <g transform="translate(830 560)" opacity={mind}><circle cx={0} cy={0} r={58} fill="none" stroke="#ffffff" strokeWidth="5" />{[0, 1, 2].map(k => <circle key={k} cx={0} cy={0} r={(20 + ((t * 30 + k * 18) % 54))} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={0.7} />)}</g>
      <line x1={320} y1={560} x2={500} y2={640} stroke="#ffffff" strokeWidth="3" strokeDasharray="8 8" opacity={eye} />
      <line x1={772} y1={560} x2={600} y2={640} stroke="#7dffc4" strokeWidth="3" strokeDasharray="8 8" opacity={mind} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{mind < 0.5 ? 'perception · the eyes' : 'perception · the mind · the same'}</Tag>
    <Header T={T} s={s} kicker="perception and" title="creation" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'watch a stream or melting snow', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'with your eyes, then your mind', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>your thoughts are no<br />different than your eyes</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the eternal feedback loop: a loop cycles around a figure; each pass adds one more layer of light to it
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, laps = clamp((t - 0.6) / 3.6) * 5, L = Math.floor(laps), cy = 760;
  const a = (laps % 1) * 2 * Math.PI - Math.PI / 2;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <ellipse cx={540} cy={cy} rx={320} ry={260} fill="none" stroke={ICE} strokeWidth="4" strokeDasharray="16 12" opacity={0.6} />
      <circle cx={540 + 320 * Math.cos(a)} cy={cy + 260 * Math.sin(a)} r={20} fill="#7dffc4" />
      {Array.from({ length: 5 }, (_, k) => <ellipse key={k} cx={540} cy={cy + 10} rx={70 + k * 26} ry={120 + k * 26} fill="none" stroke="#7dffc4" strokeWidth="4" opacity={k < L ? 0.25 + 0.15 * k : 0} />)}
      <g transform={'translate(540 ' + (cy + 40) + ')'}><circle cx={0} cy={-70} r={30} fill="rgba(3,10,58,.9)" stroke={L >= 5 ? '#7dffc4' : '#ffffff'} strokeWidth="5" /><path d="M -50 60 Q 0 -60 50 60 Z" fill="rgba(3,10,58,.9)" stroke={L >= 5 ? '#7dffc4' : '#ffffff'} strokeWidth="5" /></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{L < 5 ? 'moment ' + (L + 1) + ' · building you' : 'perpetual · effortless'}</Tag>
    <Header T={T} s={s} kicker="the eternal" title="feedback loop" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'create Eternity out of the moment', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'and build your own self', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>effortless, perpetual<br />creation</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the mandate of creation: wheat, bread, a gear and a home light up one by one around the center, each joined to it
function Time21() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, o = w9(T, s + 0.8, 3, Easing.easeInOutCubic), cy = 740;
  const P = [[300, 560], [780, 560], [300, 930], [780, 930]];
  const on = k => o * 4 > k;
  const c = k => on(k) ? '#7dffc4' : ICE;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.3 + 0.4 * o} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {P.map(([x, y], k) => <line key={'l' + k} x1={540} y1={cy} x2={x} y2={y} stroke="#7dffc4" strokeWidth="3" strokeDasharray="12 10" strokeDashoffset={-t * 30} opacity={on(k) ? 0.8 : 0} />)}
      <g transform={'translate(' + P[0][0] + ' ' + P[0][1] + ')'}>{[-24, 0, 24].map((dx, i) => <g key={i}><line x1={dx} y1={70} x2={dx} y2={-40} stroke={c(0)} strokeWidth="5" />{[0, 1, 2, 3].map(j => <ellipse key={j} cx={dx + (j % 2 ? 8 : -8)} cy={-40 + j * 16} rx={7} ry={12} fill={c(0)} />)}</g>)}</g>
      <g transform={'translate(' + P[1][0] + ' ' + P[1][1] + ')'}><path d="M -80 40 Q -84 -40 0 -44 Q 84 -40 80 40 Z" fill="rgba(3,10,58,.9)" stroke={c(1)} strokeWidth="6" />{[-36, 0, 36].map(dx => <line key={dx} x1={dx - 12} y1={-24} x2={dx + 12} y2={0} stroke={c(1)} strokeWidth="5" />)}</g>
      <g transform={'translate(' + P[2][0] + ' ' + P[2][1] + ') rotate(' + (t * 30) + ')'}><circle cx={0} cy={0} r={46} fill="rgba(3,10,58,.9)" stroke={c(2)} strokeWidth="6" />{Array.from({ length: 8 }, (_, j) => { const a = j * Math.PI / 4; return <rect key={j} x={-9} y={-70} width={18} height={24} fill={c(2)} transform={'rotate(' + (j * 45) + ')'} />; })}<circle cx={0} cy={0} r={14} fill={c(2)} /></g>
      <g transform={'translate(' + P[3][0] + ' ' + P[3][1] + ')'}><path d="M -70 60 L -70 -10 L 0 -70 L 70 -10 L 70 60 Z" fill="rgba(3,10,58,.9)" stroke={c(3)} strokeWidth="6" /><rect x={-18} y={10} width={36} height={50} fill={c(3)} /></g>
      <g transform={'translate(540 ' + (cy + 30) + ') scale(1.3)'}><circle cx={0} cy={-46} r={20} fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="5" /><path d="M -34 40 Q 0 -40 34 40 Z" fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="5" /></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{o < 0.98 ? 'wheat · bread · tools · home' : 'built with the consciousness of The Source'}</Tag>
    <Header T={T} s={s} kicker="the mandate of" title="creation" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'create joy', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'plant wheat and bake bread', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>build new tools<br />that do no harm</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// final directive: terminal; go and take action? Y; in harmony with your own self; white out into the light
function Now21() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 38px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; you · a creator and a maker</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; harmony · with the whole World</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; with all of Creation · always</div>
      <div style={{ color: '#ffffff', fontSize: 46, marginTop: 24 }}>{typed(T, s + 2.8, '> go and take action?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the final" title="directive" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>move forward in harmony</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>and in harmony with<br />your own self</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
