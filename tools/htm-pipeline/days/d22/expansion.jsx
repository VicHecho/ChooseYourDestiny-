function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>blueprint.exe</span><span>day 22</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the soul's blueprint</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 're-creating… ' + Math.floor(prog * 100) + '%' : 'created · re-created · love'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

// the re-creatable soul: a figure scatters into points and is re-created from them; love is the mechanism
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 760;
  const scat = w9(T, s + 0.6, 1.2, Easing.easeOutCubic) * (1 - w9(T, s + 2.6, 1.6, Easing.easeInOutCubic)), re = w9(T, s + 2.6, 1.6);
  const N = 36, pts = Array.from({ length: N }, (_, k) => { const a = k / N * 2 * Math.PI; const fx = k < 12 ? 540 + 30 * Math.cos(a * 3) : 540 + (k - 24) * 7, fy = k < 12 ? cy - 80 + 30 * Math.sin(a * 3) : cy - 10 + Math.abs(k - 24) * 6; const r = 240 + 120 * ((k * 37) % 7) / 7; return [fx + (540 + Math.cos(a * 2.3 + k) * r - fx) * scat, fy + (cy + Math.sin(a * 1.7 + k) * r - fy) * scat]; });
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {pts.map(([x, y], k) => <circle key={k} cx={x} cy={y} r={7} fill={re > 0.5 ? '#7dffc4' : '#ffffff'} opacity={0.9} />)}
      <g opacity={re}><circle cx={540} cy={cy - 80} r={34} fill="rgba(3,10,58,.9)" stroke="#7dffc4" strokeWidth="6" /><path d={'M 470 ' + (cy + 80) + ' Q 540 ' + (cy - 50) + ' 610 ' + (cy + 80) + ' Z'} fill="rgba(3,10,58,.9)" stroke="#7dffc4" strokeWidth="6" /></g>
      <path d={'M 540 ' + (cy + 250) + ' c -40 -30 -70 -50 -70 -80 c 0 -26 30 -40 50 -26 c 8 6 14 14 20 22 c 6 -8 12 -16 20 -22 c 20 -14 50 0 50 26 c 0 30 -30 50 -70 80 Z'} fill="#ff7aa8" opacity={re} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{re < 0.5 ? 'soul · created · scattered' : 'soul · re-created · through love'}</Tag>
    <Header T={T} s={s} kicker="the re-creatable" title="soul" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'created and re-creatable', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'watch it happen as you uncover', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the mechanism of<br />re-creation is love</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the identity of love: a heart and a figure draw together into one
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, cy = 760, m = w9(T, s + 0.8, 2.8, Easing.easeInOutCubic), one = m > 0.98;
  const hx = lerp(300, 540, m), fx = lerp(780, 540, m);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {one && [0, 1, 2].map(k => <circle key={k} cx={540} cy={cy} r={120 + ((t * 60 + k * 70) % 210)} fill="none" stroke="#7dffc4" strokeWidth="3" opacity={0.6 - ((t * 60 + k * 70) % 210) / 400} />)}
      <g transform={'translate(' + hx + ' ' + (cy + 20) + ') scale(' + (one ? 2.2 : 1.6) + ')'}><path d="M 0 60 C -60 20 -80 -10 -60 -40 C -40 -64 -10 -56 0 -34 C 10 -56 40 -64 60 -40 C 80 -10 60 20 0 60 Z" fill={one ? 'rgba(255,122,168,.35)' : 'rgba(3,10,58,.9)'} stroke="#ff7aa8" strokeWidth="4" /></g>
      <g transform={'translate(' + fx + ' ' + (cy + 30) + ')'}><circle cx={0} cy={-60} r={28} fill="rgba(3,10,58,.9)" stroke={one ? '#7dffc4' : '#ffffff'} strokeWidth="5" /><path d="M -46 54 Q 0 -54 46 54 Z" fill="rgba(3,10,58,.9)" stroke={one ? '#7dffc4' : '#ffffff'} strokeWidth="5" /></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{one ? 'love · you · one' : 'love · you'}</Tag>
    <Header T={T} s={s} kicker="the identity of" title="love" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'see The One Who created love', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'and you will see yourself', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the love that belongs to you<br />is you who belong to love</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the eternal gift: figures around the center each receive a line of light, then a flower blooms in the middle
function Time22() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, o = w9(T, s + 0.8, 3, Easing.easeInOutCubic), bloom = w9(T, mid, 2, Easing.easeOutBack), cy = 740;
  const P = [[260, 560], [820, 560], [220, 900], [860, 900], [540, 1030]];
  const on = k => o * 5 > k;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.3 + 0.4 * o} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {P.map(([x, y], k) => <line key={'l' + k} x1={540} y1={cy} x2={x} y2={y} stroke="#7dffc4" strokeWidth="3" strokeDasharray="12 10" strokeDashoffset={-t * 30} opacity={on(k) ? 0.8 : 0} />)}
      {P.map(([x, y], k) => <g key={k} transform={'translate(' + x + ' ' + y + ') scale(0.8)'}><circle cx={0} cy={-46} r={22} fill="rgba(3,10,58,.9)" stroke={on(k) ? '#7dffc4' : ICE} strokeWidth="5" /><path d="M -36 40 Q 0 -40 36 40 Z" fill="rgba(3,10,58,.9)" stroke={on(k) ? '#7dffc4' : ICE} strokeWidth="5" /></g>)}
      <g transform={'translate(540 ' + cy + ') scale(' + (0.3 + bloom) + ')'}>{Array.from({ length: 8 }, (_, j) => <ellipse key={j} cx={0} cy={-60} rx={26} ry={60} fill="rgba(125,255,196,.35)" stroke="#7dffc4" strokeWidth="4" transform={'rotate(' + (j * 45 + t * 10) + ')'} />)}<circle cx={0} cy={0} r={30} fill="#ffffff" /></g>
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{bloom < 0.5 ? 'the gift of eternity · given' : 'your World · the World of all people'}</Tag>
    <Header T={T} s={s} kicker="the eternal" title="gift" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at your family, all people', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'with your eternal eyes', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>the World will blossom like<br />an eternally blooming flower</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// final reality update: terminal; give the gift of eternity? Y; you will live and your happiness will never end; white out
function Now22() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 38px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; build · with love, grace and joy</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; see the joy of those around you</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; happiness · harmony · Eternity</div>
      <div style={{ color: '#ffffff', fontSize: 46, marginTop: 24 }}>{typed(T, s + 2.8, '> give the gift of eternity?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="final reality" title="update" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>you will live</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>and your happiness<br />will never end</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
