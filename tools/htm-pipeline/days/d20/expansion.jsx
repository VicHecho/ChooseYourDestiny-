function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>steward.exe</span><span>day 20</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the steward's vision</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'seeing… ' + Math.floor(prog * 100) + '%' : 'see · step · create'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

// view and create the World anew: a wireframe World draws itself, still being made; red marks of false understanding turn to light as they are redirected
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = T - s, mid = s + 4.6, draw = w9(T, s + 0.4, 2.4), fix = w9(T, s + 3, 2.6, Easing.easeInOutCubic);
  const MARKS = [[-0.45, -0.35], [0.35, -0.5], [0.55, 0.15], [-0.2, 0.3], [0.1, -0.05], [-0.6, 0.1], [0.3, 0.55]];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
      <Globe cx={540} cy={720} R={260} p={draw} T={T} spin={0.12} bright={fix} />
      <g style={{ filter: GLOWF }}>{MARKS.map(([x, y], k) => { const on = fix * MARKS.length > k; return on ? <circle key={k} cx={540 + x * 260} cy={720 + y * 260} r={14} fill="#7dffc4" opacity={draw} /> : <g key={k} opacity={draw}><line x1={540 + x * 260 - 12} y1={720 + y * 260 - 12} x2={540 + x * 260 + 12} y2={720 + y * 260 + 12} stroke="#ff7aa8" strokeWidth="6" /><line x1={540 + x * 260 + 12} y1={720 + y * 260 - 12} x2={540 + x * 260 - 12} y2={720 + y * 260 + 12} stroke="#ff7aa8" strokeWidth="6" /></g>; })}</g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{fix < 0.98 ? 'the World · still being created' : 'status quo · redirected'}</Tag>
    <Header T={T} s={s} kicker="view the World" title="anew" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'from your highest consciousness', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'with profound care for all', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>not fighting vices:<br />redirecting toward creation</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// step into universal righteousness: a point climbs a stair of light toward the core; each step it takes, the World under it brightens
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = T - s, mid = s + 4.4, climb = w9(T, s + 0.8, 3.6, Easing.easeInOutCubic), N = 6;
  const stepXY = k => [300 + k * 96, 1000 - k * 80];
  const pos = climb * (N - 1), k0 = Math.floor(pos), f = pos - k0, a = stepXY(k0), b = stepXY(Math.min(N - 1, k0 + 1));
  const me = [lerp(a[0], b[0], f), lerp(a[1], b[1], f) - 50 - 30 * Math.sin(f * Math.PI)];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <Core cx={880} cy={440} size={300 + 120 * climb} o={0.5 + 0.5 * climb} T={T} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {Array.from({ length: N }, (_, k) => { const [x, y] = stepXY(k), on = pos >= k - 0.01; return <rect key={k} x={x - 60} y={y - 14} width={120} height={28} rx={6} fill={on ? 'rgba(125,255,196,.55)' : 'rgba(3,10,58,.9)'} stroke={on ? '#7dffc4' : ICE} strokeWidth="4" />; })}
    </svg>
    <You x={me[0]} y={me[1]} T={T} size={54} />
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{climb < 0.98 ? 'one step · toward it' : 'righteousness · everywhere'}</Tag>
    <Header T={T} s={s} kicker="step into universal" title="righteousness" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'the World as The Source intended', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'righteousness is everywhere', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>take a step toward it,<br />always and forever</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// assume your role as a co-creator: you stand at the center; lines of help reach the people around you and each one lights
function Time20() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, o = w9(T, s + 1.0, 2.8, Easing.easeInOutCubic), N = 8;
  const fig = (x, y, a, c, sc = 1, key) => <g key={key} opacity={a} transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'}><circle cx={0} cy={-46} r={20} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /><path d="M -34 40 Q 0 -40 34 40 Z" fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5" /></g>;
  const P = Array.from({ length: N }, (_, k) => { const a = -Math.PI / 2 + k * (2 * Math.PI / N) + 0.2; return [540 + 330 * Math.cos(a), 740 + 280 * Math.sin(a)]; });
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={90} o={0.3 + 0.4 * o} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {P.map(([x, y], k) => { const on = o * N > k; return <line key={'l' + k} x1={540} y1={740} x2={lerp(540, x, on ? 1 : 0)} y2={lerp(740, y, on ? 1 : 0)} stroke="#7dffc4" strokeWidth="3" strokeDasharray="12 10" strokeDashoffset={-t * 30} opacity={on ? 0.8 : 0} />; })}
      {P.map(([x, y], k) => fig(x, y, 0.9, o * N > k ? '#7dffc4' : ICE, 0.9, 'f' + k))}
      {fig(540, 760, 1, '#ffffff', 1.4)}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{o < 0.98 ? 'steward · of The Creator' : 'helper · for all people'}</Tag>
    <Header T={T} s={s} kicker="assume your role as" title="co-creator" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'a steward of The Creator', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'and a helper for all people', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the Universe<br />becomes yours</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the final realization: terminal; share this light? Y; eternal life is you; white out into the light
function Now20() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 38px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; your soul · sees the World</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; your thought · the World's thought</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; eternal life · always is</div>
      <div style={{ color: '#ffffff', fontSize: 46, marginTop: 24 }}>{typed(T, s + 2.8, '> share this light?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the final" title="realization" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>eternal life is you</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>it has always<br />been with you</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
