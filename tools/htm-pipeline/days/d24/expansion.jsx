function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>love.exe</span><span>day 24</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the manifestation of love</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'manifesting… ' + Math.floor(prog * 100) + '%' : 'see · create · act'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

// the journey reviewed: a winding path of 24 day-points lights up from day 1 to now; your love is endless
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, N = 24, lit = Math.floor(clamp((t - 0.6) / 3.4) * N);
  const pt = k => { const row = Math.floor(k / 6), col = k % 6, x = 170 + (row % 2 ? 5 - col : col) * 148, y = 540 + row * 150; return [x, y]; };
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <polyline points={Array.from({ length: N }, (_, k) => pt(k).join(',')).join(' ')} fill="none" stroke={ICE} strokeWidth="4" strokeDasharray="12 10" opacity={0.6} />
      {lit > 0 && <polyline points={Array.from({ length: lit }, (_, k) => pt(k).join(',')).join(' ')} fill="none" stroke="#7dffc4" strokeWidth="6" />}
      {Array.from({ length: N }, (_, k) => { const [x, y] = pt(k), on = k < lit; return <g key={k}><circle cx={x} cy={y} r={on ? 22 : 16} fill={on ? (k === N - 1 ? '#ff7aa8' : '#7dffc4') : 'rgba(3,10,58,.9)'} stroke="#ffffff" strokeWidth="3" /><text x={x} y={y + 8} textAnchor="middle" style={{ font: '400 22px ' + W9.type, fill: on ? '#01020c' : W9.glow }}>{k + 1}</text></g>; })}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{lit < N ? 'day ' + Math.max(1, lit) + ' · the path so far' : 'day 1 to now · the reality that contains you'}</Tag>
    <Header T={T} s={s} kicker="the journey" title="reviewed" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look back from day 1 to now', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'the reality that contains you', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={54} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>your love<br />is endless</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// love as the primary creative act: an eye with a heart in it looks across things, and each one warms as it is seen with love
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, cy = 820, look = clamp((t - 0.8) / 3.2), X = [200, 420, 660, 880];
  const gx = lerp(160, 920, look);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <g transform="translate(540 560)"><path d="M -150 0 Q 0 -100 150 0 Q 0 100 -150 0 Z" fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="6" /><g transform={'translate(' + (look * 120 - 60) + ' 0) scale(0.7)'}><path d="M 0 40 C -50 10 -60 -20 -40 -40 C -20 -56 0 -40 0 -24 C 0 -40 20 -56 40 -40 C 60 -20 50 10 0 40 Z" fill="#ff7aa8" /></g></g>
      <path d={'M 540 610 L ' + gx + ' ' + (cy - 40)} stroke="#ff7aa8" strokeWidth="3" strokeDasharray="10 8" opacity={look > 0 && look < 1 ? 0.8 : 0} />
      {X.map((x, k) => { const warm = gx > x - 20 || look >= 1, c = warm ? '#ff7aa8' : ICE; return <g key={k} transform={'translate(' + x + ' ' + cy + ')'}>{k === 0 ? <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><rect x={-50} y={-30} width={100} height={70} /><polygon points="-60,-30 0,-80 60,-30" /></g> : k === 1 ? <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><line x1={0} y1={60} x2={0} y2={-20} /><circle cx={0} cy={-40} r={26} /></g> : k === 2 ? <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-40} r={22} /><path d="M -40 60 Q 0 -30 40 60 Z" /></g> : <g fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={0} r={48} /><circle cx={0} cy={0} r={14} fill={c} /></g>}{warm && <circle r={78} fill="none" stroke="#ff7aa8" strokeWidth="2" opacity={0.5} />}</g>; })}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{look < 1 ? 'seen with love · warming' : 'love · eternally created'}</Tag>
    <Header T={T} s={s} kicker="love as the" title="creative act" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at the World the way', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'you look at what you love', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>know love as Eternity, and<br />merge with it forever</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// your divine core programming: a figure with a heart at its core; "love is life" and "life is love" circle it as one loop
function Time24() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, o = w9(T, s + 0.6, 2), cy = 760, beat = 1 + 0.08 * Math.max(0, Math.sin(t * 6));
  const words = 'love is life · life is love · ';
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.3 + 0.4 * o} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <defs><path id="ring24" d={'M 540 ' + (cy - 300) + ' a 300 300 0 1 1 -0.1 0'} /></defs>
      <g transform={'rotate(' + t * 20 + ' 540 ' + cy + ')'} opacity={o}><text style={{ font: '400 40px ' + W9.type, fill: '#7dffc4', letterSpacing: '0.08em' }}><textPath href="#ring24">{words + words}</textPath></text></g>
      <g transform={'translate(540 ' + (cy + 40) + ')'}><circle cx={0} cy={-120} r={50} fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="6" /><path d="M -100 150 Q 0 -150 100 150 Z" fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="6" /><g transform={'translate(0 40) scale(' + beat + ')'}><path d="M 0 40 C -50 10 -60 -20 -40 -40 C -20 -56 0 -40 0 -24 C 0 -40 20 -56 40 -40 C 60 -20 50 10 0 40 Z" fill="#ff7aa8" opacity={o} /></g></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>core programming · a loving being</Tag>
    <Header T={T} s={s} kicker="your divine core" title="programming" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'The Creator made you', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'as a loving being', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={54} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>love is life,<br />and life is love</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the directive: terminal; manifest love through action? Y; in the domain of a creator, your deeds are love; white out
function Now24() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; love · wherever you are</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; no words · no feelings needed</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; deeds · wherever you create</div>
      <div style={{ color: '#ffffff', fontSize: 44, marginTop: 24 }}>{typed(T, s + 2.8, '> manifest love through action?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the" title="directive" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>in the domain of a creator</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>your deeds<br />are love</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
