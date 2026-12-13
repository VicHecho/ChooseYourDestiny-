function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>worlds.exe</span><span>day 3</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>multi-world analysis</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'scanning… ' + Math.floor(prog * 100) + '%' : 'scan · select · consult'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const WORLDS3 = [[300, 640, 110], [560, 560, 90], [790, 680, 120], [380, 920, 95], [700, 960, 105]];

// scan: one reality splits apart into many overlapping worlds
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, sp = w9(T, s + 1, 2.2, Easing.easeInOutCubic);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {WORLDS3.map(([x, y, r], i) => <circle key={i} cx={lerp(540, x, sp) + 6 * Math.sin(t * 2 + i)} cy={lerp(790, y, sp)} r={lerp(260, r, sp)} fill="rgba(18,56,255,.12)" stroke={i % 2 ? ICE : '#ffffff'} strokeWidth="4" opacity={sp < 0.05 && i > 0 ? 0 : 1} />)}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{sp < 0.5 ? 'the reality around you' : 'not one stream · many worlds'}</Tag>
    <Header T={T} s={s} kicker="scan" title="many worlds" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'look at the reality around you', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, 'it is not a single stream', 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>it is made of<br />many worlds</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// select: one world lights up, the rest fade; a figure walks to it and puts its hands on the boundary, which glows warm
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, pick = w9(T, s + 0.8, 0.8), walk = w9(T, s + 1.8, 1.6, Easing.easeInOutCubic), warm = w9(T, s + 3.4, 1);
  const [wx, wy, wr] = WORLDS3[2];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {WORLDS3.map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={i === 2 ? r + 30 * pick : r} fill={i === 2 ? 'rgba(125,255,196,' + (0.1 + 0.2 * warm) + ')' : 'rgba(18,56,255,.1)'} stroke={i === 2 ? '#7dffc4' : 'rgba(159,212,255,.4)'} strokeWidth={i === 2 ? 6 : 3} opacity={i === 2 ? 1 : 1 - 0.6 * pick} />)}
      {warm > 0.02 && [0, 1, 2].map(k => <circle key={'w' + k} cx={wx} cy={wy} r={wr + 40 + k * 26 + 6 * Math.sin(t * 4 + k)} fill="none" stroke="#ffd37a" strokeWidth="3" opacity={warm * (0.6 - k * 0.15)} />)}
      <Me x={lerp(200, wx - wr - 90, walk)} y={lerp(1000, wy + 40, walk)} c="#ffffff" sc={0.9} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{warm < 0.5 ? 'choose the world you need' : 'feel its warmth and energy'}</Tag>
    <Header T={T} s={s} kicker="select" title="your world" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'the one aligned with your mission', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'approach it calmly', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>place your hands<br />on its boundary</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// pull it closer: the chosen world grows and slides in toward the figure until it fills the view around it
function Time3() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, pull = w9(T, s + 0.8, 2.4, Easing.easeInOutCubic);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.5} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      <circle cx={lerp(820, 540, pull)} cy={lerp(560, 780, pull)} r={lerp(110, 330, pull)} fill="rgba(125,255,196,.14)" stroke="#7dffc4" strokeWidth="6" />
      {[0.5, 0.75].map(k => <circle key={k} cx={lerp(820, 540, pull)} cy={lerp(560, 780, pull)} r={lerp(110, 330, pull) * k} fill="none" stroke="#7dffc4" strokeWidth="2" strokeDasharray="10 10" transform={'rotate(' + (t * 20) + ' ' + lerp(820, 540, pull) + ' ' + lerp(560, 780, pull) + ')'} />)}
      {pull < 0.95 && <path d={'M ' + lerp(700, 560, pull) + ' ' + lerp(640, 760, pull) + ' L 480 860'} stroke="#ffffff" strokeWidth="4" strokeDasharray="10 8" />}
      <Me x={440} y={920} c="#ffffff" sc={0.9} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{pull < 0.98 ? 'reach out · pull it in' : 'your world · close around you'}</Tag>
    <Header T={T} s={s} kicker="pull it" title="closer" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'reach out', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'and pull this world in', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={52} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>pull this world<br />closer to you</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// consult the source: terminal; look within, its Creator speaks; compare the source code; accept the instruction? Y; white out
function Now3() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; look within this world</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; its Creator · listen</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; compare the source code</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> accept the instruction?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="consult" title="the source" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>what advice does<br />its Creator have?</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={54} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>your key to the World,<br />eternal and everlasting</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
