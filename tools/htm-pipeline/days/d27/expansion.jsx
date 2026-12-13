function Boot() {
  const { T } = useComposition(); const [s, e] = S('Boot');
  const flick = T - s < 0.5 ? (Math.floor(T * 30) % 2) * 0.6 + 0.2 : 1;
  const box = w9(T, s + 1.4, 0.4), prog = clamp((T - s - 1.9) / 1.6);
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: flick * out(T, e) }}>
    <Plate kind="pix" blur={0} opacity={0.14} drift={2} />
    <Stars T={T} n={60} o={0.5} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center' }}><Glow size={130}>{typed(T, s + 0.2, 'hack the matrix', 12)}<Caret T={T} /></Glow></div>
    <div style={{ position: 'absolute', left: 110, right: 110, top: 760, opacity: box, transform: 'scaleY(' + (0.2 + 0.8 * box) + ')', border: '3px solid ' + W9.glow, background: 'rgba(3,10,58,.85)', boxShadow: '0 0 40px ' + W9.blue + ', inset 0 0 30px rgba(18,56,255,.5)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '18px 28px', background: W9.glow, font: '400 36px/1 ' + W9.type, color: W9.deep }}><span>network.exe</span><span>day 27</span></div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 28, padding: '44px 40px' }}>
        <div style={{ font: '700 66px/1.05 ' + W9.serif, color: W9.white }}>the network of creation</div>
        <div style={{ font: '400 46px/1.2 ' + W9.type, color: ICE }}>advanced exercise</div>
        <div style={{ height: 22, border: '2px solid ' + W9.glow, padding: 3 }}><div style={{ width: (prog * 100) + '%', height: '100%', background: W9.glow, boxShadow: '0 0 18px ' + W9.blue }}></div></div>
        <div style={{ font: '400 36px/1 ' + W9.type, color: W9.glow }}>{prog < 1 ? 'connecting… ' + Math.floor(prog * 100) + '%' : 'help · create · harmonize'}</div>
      </div>
    </div>
  </div></BlueRoom></Shot>;
}

const Me = ({ x, y, c = '#ffffff', sc = 1, o = 1 }) => <g transform={'translate(' + x + ' ' + y + ') scale(' + sc + ')'} opacity={o} fill="rgba(3,10,58,.9)" stroke={c} strokeWidth="5"><circle cx={0} cy={-70} r={30} /><path d="M -50 60 Q 0 -60 50 60 Z" /></g>;
const HeartP = 'M 0 40 C -50 10 -60 -20 -40 -40 C -20 -56 0 -40 0 -24 C 0 -40 20 -56 40 -40 C 60 -20 50 10 0 40 Z';

// the mandate of help: a heart in the centre sends help to four corners, those who need it, those who don't, and yourself both ways
function Control() {
  const { T } = useComposition(); const [s, e] = S('Control');
  const t = Math.max(0, T - s), mid = s + 4.6, cy = 780, on = k => w9(T, s + 0.8 + k * 0.7, 0.4);
  const Q = [[250, 560, 'who need help'], [830, 560, "who don't"], [250, 1000, 'yourself, in need'], [830, 1000, 'yourself, not']];
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={50} o={0.4} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {Q.map(([x, y], k) => <line key={'l' + k} x1={540} y1={cy} x2={x} y2={y} stroke="#7dffc4" strokeWidth="4" strokeDasharray="12 10" strokeDashoffset={-t * 50} opacity={on(k)} />)}
      {Q.map(([x, y], k) => <Me key={k} x={x} y={y + 20} c={on(k) > 0.5 ? '#7dffc4' : ICE} sc={0.8} />)}
      <g transform={'translate(540 ' + cy + ') scale(' + (1.6 + 0.1 * Math.sin(t * 5)) + ')'}><path d={HeartP} fill="#ff7aa8" /></g>
    </svg>
    {Q.map(([x, y, l], k) => <div key={k} style={{ position: 'absolute', left: x - 200, width: 400, top: y + 90, textAlign: 'center', font: '400 28px/1 ' + W9.type, color: ICE, opacity: on(k) }}>{l}</div>)}
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>help · kindness in action</Tag>
    <Header T={T} s={s} kicker="the mandate of" title="help" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, "help those who need it", 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.9, "and those who don't", 28)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>you are kind, so you help;<br />a creator, so you can</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the reciprocal creation loop: you make things one by one, and each thing you made sends help back to you
function Merge() {
  const { T } = useComposition(); const [s, e] = S('Merge');
  const t = Math.max(0, T - s), mid = s + 4.4, cy = 780, R = 300, N = 6;
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {Array.from({ length: N }, (_, k) => { const a = (k / N * 360 - 90) * Math.PI / 180, x = 540 + R * Math.cos(a), y = cy + R * 0.85 * Math.sin(a), made = w9(T, s + 0.6 + k * 0.45, 0.4), back = w9(T, s + 3.4 + k * 0.15, 0.4);
        return <g key={k}><line x1={540} y1={cy} x2={x} y2={y} stroke="#ffffff" strokeWidth="3" strokeDasharray="10 8" strokeDashoffset={-t * 40} opacity={made * (1 - back)} /><line x1={x} y1={y} x2={540} y2={cy} stroke="#7dffc4" strokeWidth="4" strokeDasharray="10 8" strokeDashoffset={t * 40} opacity={back} /><g transform={'translate(' + x + ' ' + y + ')'} opacity={made}>{k % 3 === 0 ? <rect x={-36} y={-36} width={72} height={72} fill="rgba(3,10,58,.9)" stroke={back > 0.5 ? '#7dffc4' : '#ffffff'} strokeWidth="5" /> : k % 3 === 1 ? <polygon points="0,-42 40,30 -40,30" fill="rgba(3,10,58,.9)" stroke={back > 0.5 ? '#7dffc4' : '#ffffff'} strokeWidth="5" /> : <circle r={38} fill="rgba(3,10,58,.9)" stroke={back > 0.5 ? '#7dffc4' : '#ffffff'} strokeWidth="5" />}</g></g>; })}
      <Me x={540} y={cy + 30} c="#ffffff" sc={1} />
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{t < 3.4 ? 'you create' : 'what you create · helps you back'}</Tag>
    <Header T={T} s={s} kicker="the reciprocal" title="creation loop" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'every act of creation helps you', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, 'you have infinite helpers', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>everything you create<br />becomes a helper</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the state of universal harmony: a web of people lights up link by link, and the homes around them glow
function Time27() {
  const { T } = useComposition(); const [s, e] = S('Time');
  const t = T - s, mid = s + 4.2, o = w9(T, s + 0.6, 3, Easing.easeInOutCubic), cy = 780;
  const PPL = [[540, 600], [300, 680], [780, 680], [380, 900], [700, 900], [540, 1000], [180, 880], [900, 880]];
  const L = []; PPL.forEach((_, i) => PPL.forEach((__, j) => { if (j > i && ((i + j) % 3 !== 0)) L.push([i, j]); }));
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={80} o={0.3 + 0.4 * o} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
      {L.map(([i, j], k) => <line key={k} x1={PPL[i][0]} y1={PPL[i][1]} x2={PPL[j][0]} y2={PPL[j][1]} stroke="#7dffc4" strokeWidth="3" opacity={o * L.length > k ? 0.6 : 0} />)}
      {PPL.map(([x, y], k) => <Me key={k} x={x} y={y + 20} c={o > 0.98 ? '#7dffc4' : '#ffffff'} sc={0.55} />)}
      {[[150, 520], [930, 520]].map(([x, y], k) => <g key={'h' + k} transform={'translate(' + x + ' ' + y + ')'}><path d="M -50 40 L -50 -10 L 0 -50 L 50 -10 L 50 40 Z" fill={o > 0.98 ? 'rgba(125,255,196,.35)' : 'rgba(3,10,58,.9)'} stroke={o > 0.98 ? '#7dffc4' : ICE} strokeWidth="5" /></g>)}
    </svg>
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{o < 0.98 ? 'mutual aid · connecting' : 'wellbeing · prosperity · harmony'}</Tag>
    <Header T={T} s={s} kicker="universal" title="harmony" />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, 'use this network of mutual aid', 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.6, 'for wellbeing and prosperity', 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>give happiness to all</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}

// the mechanics of eternal life: terminal; make every deed create Eternity? Y; you were already created for this; white out
function Now27() {
  const { T } = useComposition(); const [s, e] = S('Now');
  const m1 = s + 5, white = w9(T, e - 0.9, 0.8), y = w9(T, s + 4.4, 0.3);
  return <Shot from={s} to={e}><div style={{ position: 'absolute', inset: 0, background: '#01020c' }}>
    <Stars T={T} n={90} o={0.6} />
    <div style={{ position: 'absolute', left: 90, right: 90, top: 500, font: '400 36px/1.7 ' + W9.type, color: W9.glow }}>
      <div style={{ opacity: w9(T, s + 0.4, 0.3) }}>&gt; created · and re-created</div>
      <div style={{ opacity: w9(T, s + 1.2, 0.3) }}>&gt; forever · already begun</div>
      <div style={{ opacity: w9(T, s + 2, 0.3), color: '#7dffc4' }}>&gt; nothing special to start</div>
      <div style={{ color: '#ffffff', fontSize: 42, marginTop: 24 }}>{typed(T, s + 2.8, '> make every deed eternal?', 24)}</div>
      <div style={{ display: 'flex', gap: 24, marginTop: 24 }}>{['Y', 'N'].map((k, i) => <span key={k} style={{ font: '400 56px/1 ' + W9.type, padding: '18px 34px', border: '3px solid ' + (i === 0 && y > 0.5 ? '#7dffc4' : W9.glow), color: i === 0 && y > 0.5 ? '#01020c' : W9.glow, background: i === 0 && y > 0.5 ? '#7dffc4' : 'transparent', boxShadow: i === 0 && y > 0.5 ? '0 0 30px #7dffc4' : 'none' }}>{k}</span>)}</div>
    </div>
    <Header T={T} s={s} kicker="the mechanics of" title="eternal life" />
    <Col top={1320} gap={18} style={{ opacity: out(T, m1 + 1, 0.3) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, s + 4.8, 0.4) }}>you were already<br />created for this</Serif>
    </Col>
    <Col top={1320} gap={14} style={{ opacity: out(T, e - 0.9) }}>
      <Serif size={52} w={700} style={{ opacity: w9(T, m1 + 1.6, 0.4) }}>every thought, move and deed<br />can create Eternity</Serif>
    </Col>
    <div style={{ position: 'absolute', inset: 0, background: HTM.white, opacity: white }}></div>
  </div></Shot>;
}
