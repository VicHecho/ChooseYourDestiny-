# Content for HTM December Days 14-20 (book pages: Day N = pages 6N-1 .. 6N+1).
PREV13 = {'vault_word': 'Blueprint', 'title_pair': ['Structural Analysis', "Creator's Blueprint"],
          'glitch': {'stills': [('GTruck',), ('GParts',), ('GLinks',), ('GArchitect',), ('GServe',)]}}

# ── vault code 01 visuals (7 digits): n digits in, N = 7, c = colour, lock when done, t = time in scene
SCAN = {
 'dominoes': '''      <line x1={170} y1={822} x2={910} y2={822} stroke={ICE} strokeWidth="3" opacity={0.5} />
      {Array.from({ length: N }, (_, k) => { const x = 220 + k * 96, tip = k < n; return <rect key={k} x={x} y={620} width={36} height={200} rx={6} fill="rgba(3,10,58,.85)" stroke={tip ? c : 'rgba(159,212,255,.35)'} strokeWidth={tip ? 6 : 3} transform={'rotate(' + (tip ? 58 : 0) + ' ' + (x + 36) + ' 820)'} />; })}''',
 'reticle': '''      {Array.from({ length: N }, (_, k) => { const r = 300 - k * 38, on = k < n; return <rect key={k} x={540 - r} y={WY - r} width={r * 2} height={r * 2} fill="none" stroke={on ? c : 'rgba(159,212,255,.22)'} strokeWidth={on ? 5 : 2} strokeDasharray={on ? 'none' : '8 10'} transform={'rotate(' + (k * 7) + ' 540 ' + WY + ')'} />; })}
      <circle cx={540} cy={WY} r={lock ? 18 : 10} fill={c} />''',
 'bars': '''      {Array.from({ length: N }, (_, k) => { const on = k < n, h = on ? 160 + 90 * Math.abs(Math.sin(t * 3 + k)) : 30, x = 225 + k * 95; return <rect key={k} x={x} y={860 - h} width={60} height={h} rx={8} fill={on ? 'rgba(125,255,196,.25)' : 'rgba(3,10,58,.85)'} stroke={on ? c : 'rgba(159,212,255,.35)'} strokeWidth={on ? 5 : 2} />; })}
      <line x1={190} y1={866} x2={890} y2={866} stroke={ICE} strokeWidth="3" opacity={0.5} />''',
 'orbits': '''      {Array.from({ length: N }, (_, k) => { const r = 70 + k * 40, on = k < n, a = t * (1.6 - k * 0.15) + k; return <g key={k}><circle cx={540} cy={WY} r={r} fill="none" stroke={on ? 'rgba(125,255,196,.6)' : 'rgba(159,212,255,.2)'} strokeWidth="2" strokeDasharray={on ? 'none' : '6 10'} />{on && <circle cx={540 + Math.cos(a) * r} cy={WY + Math.sin(a) * r} r={12} fill={c} />}</g>; })}
      <circle cx={540} cy={WY} r={34} fill="rgba(3,10,58,.85)" stroke="#ffe9a8" strokeWidth="5" />''',
 'ladder': '''      <line x1={420} y1={940} x2={420} y2={360} stroke={ICE} strokeWidth="5" />
      <line x1={660} y1={940} x2={660} y2={360} stroke={ICE} strokeWidth="5" />
      {Array.from({ length: N }, (_, k) => { const y = 900 - k * 80, on = k < n; return <line key={k} x1={420} y1={y} x2={660} y2={y} stroke={on ? c : 'rgba(159,212,255,.3)'} strokeWidth={on ? 7 : 3} strokeDasharray={on ? 'none' : '8 10'} />; })}''',
 'stack': '''      {Array.from({ length: N }, (_, k) => { const on = k < n, x = on ? 540 : 540 + ((k * 137) % 360) - 180, y = on ? 900 - k * 72 : 380 + ((k * 53) % 220), r = on ? 0 : (t * 40 + k * 30); return <rect key={k} x={x - 130} y={y - 30} width={260} height={60} rx={10} fill={on ? 'rgba(125,255,196,.2)' : 'rgba(3,10,58,.85)'} stroke={on ? c : '#ff7aa8'} strokeWidth="4" transform={'rotate(' + r + ' ' + x + ' ' + y + ')'} />; })}''',
 'rays': '''      {Array.from({ length: N }, (_, k) => { const a = Math.PI + (k + 0.5) * Math.PI / N, on = k < n, L = on ? 420 + 20 * Math.sin(t * 4 + k) : 140; return <line key={k} x1={540} y1={920} x2={540 + Math.cos(a) * L} y2={920 + Math.sin(a) * L} stroke={on ? c : 'rgba(159,212,255,.3)'} strokeWidth={on ? 7 : 3} strokeLinecap="round" />; })}
      <circle cx={540} cy={920} r={30} fill={c} />''',
}

# ── vault code 02 visuals (9 digits): n, N = 9, full, t, ly (centre is 540, ly - 60)
HARM = {
 'rays9': '''      {Array.from({ length: N }, (_, k) => { const a = k / N * Math.PI * 2 - Math.PI / 2, on = k < n, L = on ? 260 + 20 * Math.sin(t * 3 + k) : 120; return <line key={k} x1={540 + Math.cos(a) * 70} y1={ly - 60 + Math.sin(a) * 70} x2={540 + Math.cos(a) * L} y2={ly - 60 + Math.sin(a) * L} stroke={on ? '#ffe9a8' : 'rgba(159,212,255,.25)'} strokeWidth={on ? 8 : 3} strokeLinecap="round" />; })}
      <circle cx={540} cy={ly - 60} r={56} fill="rgba(3,10,58,.85)" stroke={full ? '#7dffc4' : '#ffffff'} strokeWidth="6" />''',
 'petals': '''      {Array.from({ length: N }, (_, k) => { const a = k * 360 / N, on = k < n, sc = on ? 1 : 0.35; return <ellipse key={k} cx={540} cy={ly - 60 - 130 * sc} rx={44 * sc + 6} ry={120 * sc} fill={on ? 'rgba(255,122,168,.25)' : 'rgba(3,10,58,.6)'} stroke={on ? '#ff7aa8' : 'rgba(159,212,255,.3)'} strokeWidth="4" transform={'rotate(' + a + ' 540 ' + (ly - 60) + ')'} />; })}
      <circle cx={540} cy={ly - 60} r={40} fill={full ? 'rgba(125,255,196,.5)' : 'rgba(3,10,58,.85)'} stroke="#ffffff" strokeWidth="5" />''',
 'waves9': '''      {Array.from({ length: n }, (_, k) => { const r = 60 + ((t * 60 + k * 40) % 360); return <circle key={k} cx={540} cy={ly - 60} r={r} fill="none" stroke={k % 2 ? '#ff7aa8' : (full ? '#7dffc4' : ICE)} strokeWidth="4" opacity={1 - r / 420} />; })}
      <IFig x={540} y={ly - 40} sc={0.7} c={full ? '#7dffc4' : '#ffffff'} />''',
 'constellation': '''      {(() => { const P = [[170, 900], [270, 780], [390, 830], [470, 690], [600, 720], [690, 590], [800, 640], [880, 520], [950, 430]]; return <g>{P.map(([x, y], k) => k > 0 && k < n ? <line key={'l' + k} x1={P[k - 1][0]} y1={P[k - 1][1]} x2={x} y2={y} stroke="#7dffc4" strokeWidth="4" /> : null)}{P.map(([x, y], k) => <IStar key={k} x={x} y={y} r={k < n ? 26 : 12} c={k < n ? '#ffffff' : 'rgba(159,212,255,.4)'} />)}</g>; })()}''',
 'bricks': '''      <circle cx={540} cy={ly - 60} r={60 + 160 * n / N} fill="rgba(255,255,255,.18)" />
      {Array.from({ length: N }, (_, k) => { const r = Math.floor(k / 3), q = k % 3, on = k < n; return <rect key={k} x={335 + q * 140} y={ly - 265 + r * 140} width={130} height={130} fill={on ? 'rgba(125,255,196,.06)' : 'rgba(3,10,58,.95)'} stroke={on ? '#7dffc4' : ICE} strokeWidth={on ? 3 : 5} strokeDasharray={on ? '6 10' : 'none'} />; })}''',
 'gather': '''      <circle cx={540} cy={ly - 60} r={160} fill="none" stroke={full ? '#7dffc4' : 'rgba(159,212,255,.3)'} strokeWidth="3" strokeDasharray="4 14" />
      {Array.from({ length: N }, (_, k) => { const a = k / N * Math.PI * 2, on = k < n, hx = 540 + Math.cos(a) * 160, hy = ly - 60 + Math.sin(a) * 160, fx = 540 + Math.cos(a * 1.7 + 1) * (330 + (k % 3) * 40), fy = ly - 60 + Math.sin(a * 2.3) * 260, x = on ? hx : fx + 12 * Math.sin(t * 2 + k), y = on ? hy : fy; return <rect key={k} x={x - 30} y={y - 30} width={60} height={60} rx={10} fill={on ? 'rgba(125,255,196,.3)' : 'rgba(3,10,58,.85)'} stroke={on ? '#7dffc4' : '#ff7aa8'} strokeWidth="4" transform={'rotate(' + (on ? k * 40 : t * 60 + k * 30) + ' ' + x + ' ' + y + ')'} />; })}''',
 'web': '''      {Array.from({ length: N }, (_, k) => { const a = k / N * Math.PI * 2 - Math.PI / 2, x = 540 + Math.cos(a) * 250, y = ly - 60 + Math.sin(a) * 250, on = k < n, a2 = a + 2 * Math.PI / N, x2 = 540 + Math.cos(a2) * 250, y2 = ly - 60 + Math.sin(a2) * 250, cc = on ? '#7dffc4' : 'rgba(159,212,255,.4)'; return <g key={k}>{on && <line x1={540} y1={ly - 60} x2={x} y2={y} stroke="#7dffc4" strokeWidth="3" />}{on && k + 1 < n && <line x1={x} y1={y} x2={x2} y2={y2} stroke={ICE} strokeWidth="3" />}<circle cx={x} cy={y - 18} r={14} fill="rgba(3,10,58,.85)" stroke={cc} strokeWidth="4" /><path d={'M ' + (x - 22) + ' ' + (y + 22) + ' Q ' + x + ' ' + (y - 14) + ' ' + (x + 22) + ' ' + (y + 22) + ' Z'} fill="rgba(3,10,58,.85)" stroke={cc} strokeWidth="4" /></g>; })}
      <circle cx={540} cy={ly - 60} r={40} fill="rgba(3,10,58,.85)" stroke="#ffffff" strokeWidth="5" />''',
}

DAYS = {}

# ═══════════════════════════ DAY 14 ═══════════════════════════
DAYS[14] = dict(codes=('5831421', '999888776'), vault_word='Why', title_pair=['Causality Analysis', 'The Light of Source'],
 briefing=dict(EXE='why.exe', T1='causality analysis', T2='& the light of source', PROG='interrogating events…', DONE='observe · ask why · inject',
  B1='activate the', B2='why protocol', CONV='why', B3='beyond what happens', B4='to why it happens', B5='read the', B6='source code', B7='of causality',
  B8='the key to<br />dynamic event control', H1='the inquiry<br />filter', HTAGS=['observe: motion', 'ask: why?', 'inject: command'],
  H2='what is the script', H3='behind the<br />animation?',
  event=dict(note='a cloud drifts, rain falls and a bird flies across with motion trails; watch something move',
   vars="const f = 18 * Math.sin(t * 10), bx = 140 + t * 120, by = 900 - 40 * Math.sin(t * 1.3);",
   svg='''      <ICloud x={260 + t * 40} y={560} />
      <line x1={110 + t * 40} y1={556} x2={20 + t * 40} y2={556} stroke={ICE} strokeWidth="3" strokeDasharray="10 10" opacity={0.6} />
      <ICloud x={780} y={520} sc={0.8} />
      <IRain x={780} y={580} t={t} w={180} h={300} />
      <path d={'M ' + (bx - 70) + ' ' + (by + 6) + ' L ' + (bx - 320) + ' ' + (by + 30)} stroke={ICE} strokeWidth="2" strokeDasharray="6 10" opacity={0.5} />
      <IBird x={bx} y={by} f={f} />''',
   tag="t < 3 ? 'watch it move' : 'a cloud · rain · a bird'",
   title='engage active<br />observation', g1="a cloud's drift, the rain", g2='a bird in flight', serif='every motion<br />has a script'),
  law=dict(note='why? tags pop over the cloud, the rain and the bird; streams run from the figure into each event; running in its own script',
   vars="const ask = w9(T, s + 0.5, 2.4), inj = w9(T, s + 3.6, 2.2), done = inj > 0.98, P = [[280, 680], [780, 660], [540, 930]], f = 14 * Math.sin(t * 10);",
   svg='''      <ICloud x={280} y={680} sc={0.8} c={done ? '#7dffc4' : ICE} />
      <ICloud x={780} y={630} sc={0.7} c={done ? '#7dffc4' : ICE} />
      <IRain x={780} y={680} t={t} w={150} h={140} n={5} c={done ? '#7dffc4' : ICE} />
      <IBird x={540} y={930} f={f} c={done ? '#7dffc4' : '#ffffff'} />
      {P.map(([x, y], i) => { const a = clamp(ask * 3 - i), by = i === 2 ? y - 120 : y - 150; return a > 0 ? <g key={'q' + i} opacity={a}><rect x={x - 60} y={by - 40} width={120} height={58} rx={10} fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="4" /><text x={x} y={by + 1} textAnchor="middle" style={{ font: '400 34px ' + W9.type, fill: '#ffffff' }}>why?</text></g> : null; })}
      {inj > 0 && P.map(([x, y], i) => <IStream key={'s' + i} x1={540} y1={1040} x2={x} y2={y + 30} t={t} p={inj} bend={(i - 1) * 140} />)}
      <IFig x={540} y={1090} sc={0.55} c={done ? '#7dffc4' : '#ffffff'} />''',
   tag="ask < 0.98 ? 'asking why…' : (done ? 'running in its own script' : 'streaming the result…')",
   title='ask why, then<br />inject the command', g1='hold the why of the event', g2='stream your result into it', serif='command the<br />causal layer')),
 vault=dict(scan='dominoes', scan_label='causality analysis', scan_note='each digit tips one more domino of a chain of causes', scan_done='cause mapped', scan_unit='cause',
  im1='causality analysis', im2='and the light of source', th=['why', 'light'],
  harm='rays9', harm_label='the light of source', harm_note='each digit lights one more ray of a central light', hs1='your hands reflect it', hs2='the light of<br />The Source'),
 expansion=dict(XEXE='eternity.exe', XT1='the light of eternity', XPROG='opening the channel…', XDONE='beacon · channel · freedom',
  control=dict(note='rays grow out of the figure and two open hands; a light of love, goodness and health for all beings',
   vars="const glow = w9(T, s + 0.8, 2.4), on = glow > 0.98;",
   svg='''      {Array.from({ length: 16 }, (_, i) => { const a = i * Math.PI / 8 + t * 0.2, r0 = 150, r1 = 150 + 260 * glow; return <line key={i} x1={540 + Math.cos(a) * r0} y1={760 + Math.sin(a) * r0} x2={540 + Math.cos(a) * r1} y2={760 + Math.sin(a) * r1} stroke={on ? '#ffe9a8' : ICE} strokeWidth="4" strokeLinecap="round" opacity={0.3 + 0.7 * glow} />; })}
      <circle cx={540} cy={760} r={140 + 6 * Math.sin(t * 4)} fill="rgba(255,233,168,.08)" stroke={on ? '#ffe9a8' : ICE} strokeWidth="3" strokeDasharray="4 12" />
      <IHand x={330} y={840} sc={0.55} c={on ? '#ffe9a8' : ICE} />
      <IHand x={750} y={840} sc={0.55} c={on ? '#ffe9a8' : ICE} />
      <Me x={540} y={800} c={on ? '#ffe9a8' : '#ffffff'} sc={0.9} />''',
   tag="on ? 'a light for all beings' : 'hands as reflectors'", kicker='become a', title='beacon',
   g1='see your hands reflect', g2='the light of The Source', serif='love, goodness<br />and health for all'),
  merge=dict(note='a channel of light opens from the figure up to a star, the Architect; open every day, in any condition',
   vars="const open = w9(T, s + 0.8, 1.6, Easing.easeInOutCubic), on = open > 0.98;",
   svg='''      <line x1={505} y1={920} x2={505} y2={920 - 440 * open} stroke={ICE} strokeWidth="4" />
      <line x1={575} y1={920} x2={575} y2={920 - 440 * open} stroke={ICE} strokeWidth="4" />
      {on && <IStream x1={540} y1={900} x2={540} y2={500} t={t} />}
      <IStar x={540} y={450} r={on ? 46 + 4 * Math.sin(t * 4) : 30} c={on ? '#ffffff' : ICE} />
      <Me x={540} y={990} c={on ? '#7dffc4' : '#ffffff'} sc={0.85} />''',
   tag="on ? 'open every day' : 'opening the channel'", kicker='the eternal', title='channel is open',
   g1='address the Architect', g2='in any condition', serif='ask for what<br />you need'),
  time=dict(note='turn inward', R=['within', 'received', 'shared'], one='one knowing', many='learn · use · share', kicker='turn', title='inward',
   g1='learn what you have', g2='already received', serif='connect at any point<br />in the timeline'),
  now=dict(lines=['> law · eternal freedom', '> you · as free as always', '> spread · all around you'], q='> make it your law?', kicker='final realization',
   title='eternal freedom', s1='you are not<br />in Eternity', s2='you are<br />Eternity itself')),
 glitch=dict(stills=[('GWatch', 'Watch', 'watch', 'causality analysis', 'Watch something move: a cloud, the rain, a bird.'),
  ('GWhy', 'Why', 'why', 'the why protocol', 'Ask why. What is the script behind the animation?'),
  ('GStream', 'Stream', 'stream', 'inquiry filter', 'Hold the why, and stream your result into the event.'),
  ('GBeacon', 'Beacon', 'beacon', 'light of eternity', 'See your hands reflect the light of The Source.'),
  ('GFree', 'Free', 'free', 'eternal freedom', 'You are free. You are not in Eternity. You are Eternity.')]),
 posts=dict(
  bc="Watch something move: a cloud drifting, rain falling, a bird in flight. Ask why. What's the script behind it? Hold that why, and stream your desired result into the event.",
  bv="Today you move beyond what happens, to why it happens. Watch something move: a cloud drifting, rain falling, a bird in flight. For each movement, ask why. What is the information that drives it, the script behind the animation? Then, holding that why in your mind, stream your desired result into the event, so your command runs inside its own framework.",
  xt='The Light of Eternity',
  xc="See your hands as reflectors of the light of life, a light of love, goodness and health for all beings. The channel to the Architect is open every day. You are free. You are not in Eternity; you are Eternity itself.",
  xv="See your hands as reflectors of the light of life. See your body shining with the light of The Source, a light of love, goodness and health for all beings. The channel is open every day, in any condition: address the Architect in your thoughts and ask for what you need. You are free, as free as you have always been. You are not in Eternity. You are Eternity itself.",
  gc="Watch something move and ask why. Hold the why, and stream your result into the event. See your hands reflect the light of The Source. You are free.",
  gv="Watch something move and ask why. Hold that why, and stream your result into the event. See your hands reflect the light of The Source. You are free.")
)

# ═══════════════════════════ DAY 15 ═══════════════════════════
DAYS[15] = dict(codes=('7788001', '532145891'), vault_word='Love', title_pair=['Precision Calibration', 'The Love Protocol'],
 briefing=dict(EXE='calibrate.exe', T1='precision calibration', T2='& the love protocol', PROG='calibrating…', DONE='point · focus · command',
  B1='advanced body', B2='interface protocol', CONV='focus', B3='return to day two', B4='with a new interface', B5='and sync with', B6='creative,', B7='benevolent love',
  B8='calibration and<br />connection', H1='the expanded<br />interface', HTAGS=['pick: a point', 'focus: precise', 'hold: result'],
  H2='one point, one result', H3='expand your<br />neural pathways',
  event=dict(note='a hand; the reticle starts on the little finger from Day 2, then moves to another finger; your choice',
   vars="const hx = 540, hy = 860, sc = 1.3, A = [-57, -150], B = [15, -196], m = w9(T, s + 2.6, 0.8, Easing.easeInOutCubic), rx = hx + sc * lerp(A[0], B[0], m), ry = hy + sc * lerp(A[1], B[1], m), lockp = w9(T, s + 4.4, 0.4);",
   svg='''      <IHand x={540} y={860} sc={1.3} c={ICE} />''',
   html='''    <Reticle x={rx} y={ry} r={60} lock={lockp} T={T} />''',
   tag="m < 0.05 ? 'day 2: the little finger' : 'today: your choice'",
   title='select a new<br />body interface', g1='another finger, a nail, a toe', g2='your choice', serif='one precise<br />point'),
  law=dict(note='pulses ring out from the chosen fingertip; a stream carries the held result to a target; new pathways light up',
   vars="const tip = [540 + 1.3 * 15, 860 - 1.3 * 196], pulse = (t * 0.9) % 1, hold = w9(T, s + 3, 2), done = hold > 0.98;",
   svg='''      <IHand x={540} y={860} sc={1.3} c={done ? '#7dffc4' : ICE} />
      {[0, 1, 2].map(i => { const p = (pulse + i / 3) % 1; return <circle key={i} cx={tip[0]} cy={tip[1]} r={20 + 120 * p} fill="none" stroke="#ffffff" strokeWidth="3" opacity={1 - p} />; })}
      <circle cx={tip[0]} cy={tip[1]} r={12} fill="#ffffff" />
      {hold > 0 && <IStream x1={tip[0]} y1={tip[1]} x2={870} y2={560} t={t} p={hold} bend={-80} />}
      <circle cx={870} cy={560} r={54} fill={done ? 'rgba(125,255,196,.3)' : 'rgba(3,10,58,.85)'} stroke={done ? '#7dffc4' : ICE} strokeWidth="5" strokeDasharray={done ? 'none' : '10 8'} />
      <text x={870} y={650} textAnchor="middle" style={{ font: '400 26px ' + W9.type, fill: ICE }}>result</text>
      {done && [0, 1, 2, 3].map(i => <path key={i} d={'M 540 1040 Q ' + (420 + i * 80) + ' 1090 ' + (300 + i * 160) + ' 1120'} fill="none" stroke="#7dffc4" strokeWidth="3" strokeDasharray="8 8" strokeDashoffset={-t * 50} />)}''',
   tag="hold < 0.05 ? 'focusing…' : (done ? 'pathways expanded' : 'holding the result…')",
   title='execute the<br />precision hack', g1='focus on that single point', g2='hold your desired result', serif='precision builds<br />control')),
 vault=dict(scan='reticle', scan_label='precision calibration', scan_note='each digit locks one more frame of a reticle onto a single point', scan_done='point locked', scan_unit='lock',
  im1='precision calibration', im2='and the love protocol', th=['focus', 'love'],
  harm='petals', harm_label='the love protocol', harm_note='each digit opens one more petal of a flower', hs1='creative, benevolent love', hs2='you are<br />the love'),
 expansion=dict(XEXE='gratitude.exe', XT1='the gratitude cascade', XPROG='opening the cascade…', XDONE='bliss · love · creator',
  control=dict(note="a tree, a bird and people send streams of gratitude to the heart; then love flows back to them",
   vars="const inflow = w9(T, s + 0.8, 2.2), back = w9(T, s + 4.4, 1.6), on = back > 0.98, P = [[240, 620], [850, 560], [230, 1000], [860, 1000]];",
   svg='''      <ITree x={240} y={760} />
      <IBird x={850} y={560} f={14 * Math.sin(t * 10)} />
      <IFig x={230} y={1010} sc={0.7} />
      <IFig x={860} y={1010} sc={0.7} />
      {P.map(([x, y], i) => <IStream key={'i' + i} x1={x} y1={y} x2={540} y2={790} t={t} p={inflow} c="#ff7aa8" />)}
      {back > 0 && P.map(([x, y], i) => <IStream key={'b' + i} x1={540} y1={790} x2={x} y2={y} t={t} p={back} bend={40} />)}
      <IHeart x={540} y={800} s={on ? 1.1 + 0.05 * Math.sin(t * 5) : 0.8} c={on ? '#ff7aa8' : '#ffffff'} />''',
   tag="on ? 'your love flows back' : 'their gratitude flows in'", kicker='receive the', title="World's love",
   g1='plants, animals, people', g2='their gratitude, toward you', serif='creative,<br />benevolent love'),
  merge=dict(note='a heart grows around the figure while waves of love ring outward; you are the love',
   vars="const grow = w9(T, s + 0.8, 2.4, Easing.easeInOutCubic), on = grow > 0.98;",
   svg='''      {Array.from({ length: 5 }, (_, i) => { const p = ((t * 0.35) + i / 5) % 1; return <circle key={i} cx={540} cy={780} r={120 + 300 * p} fill="none" stroke="#ff7aa8" strokeWidth="3" opacity={(1 - p) * grow} />; })}
      <IHeart x={540} y={760} s={0.9 + 1.1 * grow} c={on ? '#ff7aa8' : '#ffffff'} />
      <Me x={540} y={820} sc={0.6} c={on ? '#ffffff' : ICE} />''',
   tag="on ? 'you are the love' : 'love that builds'", kicker='you are', title='the love',
   g1='this love is The Creator', g2='embodied as you', serif='a creator,<br />created by Creation'),
  time=dict(note='experience divine bliss', R=['gratitude', 'bliss', 'The Source'], one='one bliss', many='gratitude · bliss · Source', kicker='experience', title='divine bliss',
   g1='Universal Reason feels it', g2='gratitude for existing', serif='it reflects<br />the whole cosmos'),
  now=dict(lines=['> source · everywhere', '> call · from everywhere', '> you · in its movement'], q='> follow The Source?', kicker='navigation directive',
   title='follow The Source', s1='follow in the footsteps<br />of its deeds', s2='made eternal,<br />as the World is')),
 glitch=dict(stills=[('GPoint', 'Point', 'finger', 'precision calibration', 'Pick a new point of focus: a finger, a nail, a toe.'),
  ('GFocus', 'Focus', 'reticle', 'expanded interface', 'Focus on that single point and hold your result.'),
  ('GGrateful', 'Gratitude', 'flower', 'gratitude cascade', 'Feel the gratitude of plants, animals and people.'),
  ('GLove', 'Love', 'heart', 'the love protocol', "You are the manifestation of The Creator's love."),
  ('GFollow', 'Follow', 'steps', 'follow the source', 'Go where The Source is. It is everywhere.')]),
 posts=dict(
  bc="Remember the little finger from Day 2? Today pick a new point: another finger, a fingernail, a toe. Focus on that single point while you hold your desired result. Precision builds control.",
  bv="Today is calibration and connection. Remember the little finger exercise from day two? Now choose a new point on your body: another finger, a fingernail, a toe. Your choice. Run the same concentration exercise through that one point, and hold your desired result in your consciousness at the same time. This practice expands your neural pathways for control.",
  xt='The Gratitude Cascade',
  xc="Tap into the bliss Universal Reason feels: gratitude for its own existence. Feel the gratitude of plants, animals and people flowing toward you, and your love flowing back. This love is The Creator, and you are its manifestation.",
  xv="Tap into the bliss that Universal Reason itself feels, a deep gratitude to The Source for its own existence. Now feel the gratitude of plants, animals and people flowing toward you, and feel your own love flowing back to them. This is creative, benevolent love. This love is The Creator, and you are its manifestation. Go where The Source is. It is everywhere.",
  gc="Pick a new point of focus and hold your result. Feel the gratitude of plants, animals and people. You are the manifestation of The Creator's love. Follow The Source; it is everywhere.",
  gv="Pick a new point of focus: a finger, a nail, a toe, and hold your result there. Feel the gratitude of plants, animals and people. You are the manifestation of The Creator's love.")
)

# ═══════════════════════════ DAY 16 ═══════════════════════════
DAYS[16] = dict(codes=('1843212', '123567091'), vault_word='Harmony', title_pair=['Sensory Immersion', 'The Harmony of Change'],
 briefing=dict(EXE='elements.exe', T1='sensory immersion', T2='& the harmony of change', PROG='handshaking…', DONE='sun · air · water · earth',
  B1='activate the', B2='elemental interface', CONV='touch', B3='a handshake with', B4='sun, air, water, earth', B5='not passive,', B6='an active', B7='data exchange',
  B8='reconnect with<br />the planet', H1='tactile<br />awareness', HTAGS=['scan: senses', 'talk: elements', 'stream: result'],
  H2='feel it on your skin', H3='your face in winter,<br />your body in summer',
  event=dict(note='sun, air, water and earth light up one at a time; feel each touch',
   vars="const k = Math.min(3, Math.floor(Math.max(0, t - 0.6) / 1.2)), names = ['sun: warmth', 'air: breath', 'water: contact', 'earth: support'];",
   svg='''      <ISun x={300} y={620} r={58} t={t} o={k === 0 ? 1 : 0.45} />
      <IWind x={790} y={580} t={t} c={k === 1 ? '#ffffff' : ICE} o={k === 1 ? 1 : 0.45} />
      <IDrop x={300} y={930} s={1.4} c={k === 2 ? '#ffffff' : ICE} o={k === 2 ? 1 : 0.45} />
      <IMount x={790} y={1010} c={k === 3 ? '#ffffff' : ICE} o={k === 3 ? 1 : 0.45} />
      {[[300, 620], [790, 620], [300, 910], [790, 910]].map(([x, y], i) => i === k ? <rect key={i} x={x - 160} y={y - 150} width={320} height={290} fill="none" stroke="#7dffc4" strokeWidth="4" strokeDasharray="14 10" /> : null)}''',
   tag="names[k]", title='initiate the<br />sensory scan', g1='sun on your skin, a breeze', g2='water, the ground below', serif='feel each<br />touch'),
  law=dict(note='the four elements stream into the figure; a ring of harmony spreads out from it',
   vars="const ex = w9(T, s + 0.6, 2.4), inj = w9(T, s + 4, 1.8), done = inj > 0.98, P = [[260, 620], [820, 610], [260, 990], [820, 990]];",
   svg='''      <ISun x={260} y={620} r={44} t={t} />
      <IWind x={820} y={570} t={t} />
      <IDrop x={260} y={1000} s={1} />
      <IMount x={820} y={1060} />
      {P.map(([x, y], i) => <IStream key={i} x1={x} y1={y} x2={540} y2={790} t={t} p={ex} c={ICE} />)}
      {inj > 0 && <circle cx={540} cy={790} r={60 + 200 * inj} fill="none" stroke="#7dffc4" strokeWidth="5" opacity={1 - 0.5 * inj} />}
      <IFig x={540} y={820} sc={0.9} c={done ? '#7dffc4' : '#ffffff'} />''',
   tag="ex < 0.98 ? 'acknowledging…' : (done ? 'in harmony' : 'streaming the result…')",
   title='dialogue, then<br />stream the command', g1='acknowledge the exchange', g2='hold your desired result', serif='harmony ensures<br />manifestation')),
 vault=dict(scan='bars', scan_label='sensory immersion', scan_note='each digit raises one more level of sensory input', scan_done='senses open', scan_unit='sense',
  im1='sensory immersion', im2='and the harmony of change', th=['touch', 'harmony'],
  harm='waves9', harm_label='harmony of change', harm_note='each digit sends one more wave of harmony out from the figure', hs1='waves of love and joy', hs2='harmony,<br />everywhere'),
 expansion=dict(XEXE='harmony.exe', XT1='the omnipresent harmony', XPROG='tuning to harmony…', XDONE='feel · generate · become',
  control=dict(note='points of harmony light up everywhere across the field: where it was, where it is, where it will be',
   vars="const pts = Array.from({ length: 24 }, (_, i) => [140 + (i * 137) % 800, 470 + (i * 211) % 580]), k = Math.floor(clamp((t - 0.5) / 3) * pts.length);",
   svg='''      {pts.map(([x, y], i) => <g key={i} opacity={i < k ? 1 : 0.15}><circle cx={x} cy={y} r={8 + 4 * Math.sin(t * 3 + i)} fill={i % 3 === 0 ? '#7dffc4' : ICE} />{i < k && <circle cx={x} cy={y} r={20 + 10 * Math.sin(t * 2 + i)} fill="none" stroke={ICE} strokeWidth="2" opacity={0.5} />}</g>)}
      {['where it was', 'where it is', 'where it will be'].map((l, i) => <text key={l} x={[230, 540, 850][i]} y={1100} textAnchor="middle" style={{ font: '400 28px ' + W9.type, fill: ICE, opacity: w9(T, s + 1 + i * 0.8, 0.3) }}>{l}</text>)}''',
   tag="k < 24 ? 'harmony everywhere' : 'the harmony of growth'", kicker='feel the', title='ubiquitous harmony',
   g1='where it is, where it was', g2='and where it will be', serif='the harmony of<br />your growth'),
  merge=dict(note='waves of love and joy ring outward from the figure; you are generating harmony',
   vars="const gen = w9(T, s + 0.8, 1.6), on = gen > 0.98;",
   svg='''      {Array.from({ length: 6 }, (_, i) => { const p = ((t * 0.3) + i / 6) % 1; return <circle key={i} cx={540} cy={790} r={80 + 380 * p} fill="none" stroke={i % 2 ? '#7dffc4' : '#ff7aa8'} strokeWidth="4" opacity={(1 - p) * gen} />; })}
      <Me x={540} y={820} c={on ? '#7dffc4' : '#ffffff'} sc={0.9} />''',
   tag="on ? 'you are generating it' : 'waves of love and joy'", kicker='become a source of', title='harmonious waves',
   g1='waves of love and joy', g2='flow from your harmony', serif='not finding harmony,<br />generating it'),
  time=dict(note='the harmony of metamorphosis', R=['was not', 'is not', 'will be'], one='metamorphosis', many='change · transform · become', kicker='the harmony of', title='metamorphosis',
   g1='change and transformation', g2='into eternal life', serif='the World,<br />harmonious forever'),
  now=dict(lines=['> battle · won', '> role · benevolent warrior', '> task · eternal faith for all'], q='> accept the role?', kicker='identity update',
   title='benevolent warrior', s1='you are a warrior,<br />your battle is won', s2="enjoy The Source's<br />eternal benevolence")),
 glitch=dict(stills=[('GSun', 'Sun', 'sun', 'sensory immersion', 'Feel the touch and warmth of sunlight on your skin.'),
  ('GAir', 'Air', 'wind', 'tactile awareness', 'Feel the air: a breeze, a gust, a still day.'),
  ('GWater', 'Water', 'drop', 'elemental interface', "In the shower or the sea, feel the water's touch."),
  ('GEarth', 'Earth', 'mountain', 'harmony of change', "Feel the ground's solid support under your feet."),
  ('GWaves', 'Waves', 'waves', 'harmonious waves', 'Hold your result. You are generating harmony.')]),
 posts=dict(
  bc="Shake hands with the elements. Feel the sun's warmth on your skin, the breath of the air, water on contact, the earth under your feet. Acknowledge the exchange and hold your desired result.",
  bv="Today is a deep, sensory handshake with the core elements: sun, air, water and earth. Feel the warmth of sunlight on your skin. Feel the air, a breeze, a gust, a still day. Feel water when you wash or swim, and the solid ground under your feet. This is a conscious dialogue, not passive feeling. Hold your desired result while you're immersed, and harmony carries it.",
  xt='The Omnipresent Harmony',
  xc="Harmony is everywhere. Feel it where it is, where it was and where it will be. You aren't just finding harmony; you're generating it, in waves of love and joy. You are a warrior, and your battle is already won.",
  xv="Harmony is everywhere. It is the harmony of The Creator. Feel it where it is, where it was, and where it will be. Now feel it where it was not, but where it will always be: the harmony of metamorphosis into eternal life. You are not just finding harmony, you are generating it, in waves of love and joy. You are a warrior, and your battle is won.",
  gc="Feel the sun, the air, the water and the earth. Acknowledge the exchange and hold your result. You aren't finding harmony; you're generating it.",
  gv="Feel the sun on your skin, the air, the water and the ground under your feet. Acknowledge the exchange and hold your result. You are not finding harmony. You are generating it.")
)

# ═══════════════════════════ DAY 17 ═══════════════════════════
DAYS[17] = dict(codes=('1045421', '891000111'), vault_word='Eternity', freq='cosmic alignment and the path of eternity', title_pair=['Macro Cosmic Alignment', 'The Path of Eternity'],
 briefing=dict(EXE='cosmos.exe', T1='macro cosmic alignment', T2='& the path of eternity', PROG='scaling up…', DONE='anchor · sync · upload',
  B1='activate the', B2='celestial interface', CONV='cosmos', B3='scale your focus', B4='to the cosmic level', B5='anchor your', B6='results in', B7='the eternal',
  B8='align with the<br />constants', H1='the constant<br />anchor', HTAGS=['select: anchor', 'sync: presence', 'upload: result'],
  H2='the sun, the moon, a star', H3='stable servers<br />for your commands',
  event=dict(note='the sun, the moon and a constellation; a selection box tries each, then locks on the moon',
   vars="const C = [[320, 900], [380, 860], [440, 880], [360, 960], [420, 1000], [480, 960]], k = t < 3.6 ? Math.floor(t / 1.2) % 3 : 1, lk = t >= 3.6;",
   svg='''      <ISun x={270} y={620} r={56} t={t} />
      <IMoon x={780} y={620} r={62} />
      {C.slice(0, 5).map(([x, y], i) => <line key={'c' + i} x1={x} y1={y} x2={C[i + 1][0]} y2={C[i + 1][1]} stroke={ICE} strokeWidth="2" opacity={0.5} />)}
      {C.map(([x, y], i) => <IStar key={i} x={x} y={y} r={14} c={ICE} />)}
      {[[270, 620], [780, 620], [400, 930]].map(([x, y], i) => i === k ? <rect key={'b' + i} x={x - 125} y={y - 125} width={250} height={250} fill="none" stroke={lk ? '#7dffc4' : '#ffffff'} strokeWidth="4" strokeDasharray={lk ? 'none' : '14 10'} /> : null)}''',
   tag="lk ? 'anchor selected' : ['the sun', 'the moon', 'a constellation'][k]",
   title='select a<br />celestial anchor', g1='something always present', g2='even the space around you', serif='a constant<br />presence'),
  law=dict(note='sync rings pulse around the moon; the result streams up from the figure; the upload bar fills; anchored in the eternal',
   vars="const sync = w9(T, s + 0.6, 2), up = w9(T, s + 3, 2.6), done = up > 0.98;",
   svg='''      <IMoon x={780} y={660} r={64} c={done ? '#7dffc4' : '#ffffff'} />
      {[0, 1, 2].map(i => { const p = (t * 0.5 + i / 3) % 1; return <circle key={i} cx={780} cy={660} r={70 + 110 * p} fill="none" stroke={ICE} strokeWidth="2" opacity={(1 - p) * sync} />; })}
      {up > 0 && <IStream x1={330} y1={930} x2={750} y2={730} t={t} p={up} bend={-120} />}
      <IFig x={320} y={1010} sc={0.9} c={done ? '#7dffc4' : '#ffffff'} />
      <rect x={560} y={980} width={360} height={30} fill="none" stroke={ICE} strokeWidth="3" />
      <rect x={565} y={985} width={350 * up} height={20} fill="#7dffc4" />
      <text x={740} y={1062} textAnchor="middle" style={{ font: '400 28px ' + W9.type, fill: ICE }}>{'upload ' + Math.floor(up * 100) + '%'}</text>''',
   tag="sync < 0.98 ? 'synchronizing…' : (done ? 'anchored in the eternal' : 'uploading the result…')",
   title='sync, then upload<br />the event stream', g1='acknowledge its presence', g2='stream your desired result', serif='the anchor holds<br />your goal')),
 vault=dict(scan='orbits', scan_label='cosmic alignment', scan_note='each digit sets one more planet moving on its orbit', scan_done='aligned', scan_unit='orbit',
  im1='macro cosmic alignment', im2='and the path of eternity', th=['cosmos', 'eternity'],
  harm='constellation', harm_label='path of eternity', harm_note='each digit lights one more star of a path', hs1='a path drawn in stars', hs2='the path<br />of eternity'),
 expansion=dict(XEXE='allseeing.exe', XT1='the all-seeing eye', XPROG='opening the eye…', XDONE='witness · path · Her',
  control=dict(note='an eye opens; inside it the World redraws itself: the reconstruction is happening now',
   vars="const op = w9(T, s + 0.6, 1.4, Easing.easeInOutCubic), dr = w9(T, s + 2, 2.4), on = dr > 0.98;",
   svg='''      <IEye x={540} y={760} w={640} open={op} c={on ? '#7dffc4' : ICE} />
      {op > 0.5 && <IGlobe x={540} y={760} r={82} c={on ? '#7dffc4' : '#ffffff'} spin={t * 40} draw={dr} />}''',
   tag="on ? 'you are in it now' : 'the World, rebuilding'", kicker='witness the', title='eternal<br />reconstruction',
   g1='not a future event', g2='the reality you are in', serif='you are in the<br />eternal World'),
  merge=dict(note='a winding path draws itself toward a bright light; the figure starts walking it',
   vars="const dr = w9(T, s + 0.6, 2.6, Easing.easeInOutCubic), on = dr > 0.98;",
   svg='''      <path d="M 540 1080 C 300 980 780 880 520 780 S 640 560 540 480" fill="none" stroke={on ? '#7dffc4' : ICE} strokeWidth="8" strokeLinecap="round" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - dr} />
      <circle cx={540} cy={460} r={on ? 40 + 6 * Math.sin(t * 4) : 18} fill="#ffffff" opacity={0.9} />
      {on && Array.from({ length: 12 }, (_, i) => { const a = i * Math.PI / 6 + t * 0.3; return <line key={i} x1={540 + Math.cos(a) * 60} y1={460 + Math.sin(a) * 60} x2={540 + Math.cos(a) * 110} y2={460 + Math.sin(a) * 110} stroke="#ffffff" strokeWidth="3" />; })}
      <Me x={540} y={1100} sc={0.6} c={on ? '#7dffc4' : '#ffffff'} />''',
   tag="on ? 'the eternal Creator' : 'the path that calls you'", kicker='navigate the', title='path of delight',
   g1='see the path that calls you', g2='and take it', serif='delight in your<br />own eternity'),
  time=dict(note='know your Creator', R=['love', 'humility', 'trust'], one='Big Mama', many='love · humility · trust', kicker='know your', title='Creator',
   g1="Big Mama's love is limitless", g2='benevolent and transparent', serif='She is your Creator,<br />She shows the way'),
  now=dict(lines=['> path · Hers', '> path · yours too', '> navigation · locked'], q='> follow Her path?', kicker='final navigation',
   title='follow Her path', s1='Her path is<br />your path too', s2='She shows<br />you the way')),
 glitch=dict(stills=[('GAnchor', 'Anchor', 'sunmoon', 'cosmic alignment', 'Pick a constant: the sun, the moon, a star.'),
  ('GUpload', 'Upload', 'upload', 'constant anchor', 'Hold it in mind and upload your desired result.'),
  ('GEye', 'Eye', 'eye', 'all-seeing eye', "The World's perfect reconstruction is happening now."),
  ('GPath', 'Path', 'path', 'path of delight', 'Take the path that calls you, and delight in it.'),
  ('GHer', 'Her', 'star', 'follow her path', 'Big Mama shows the way. Her path is your path too.')]),
 posts=dict(
  bc="Scale up to the cosmic level. Pick a constant in your sky: the sun, the moon, a constellation, even the space around you. Acknowledge its steady presence and upload your desired result to it.",
  bv="Today you scale your focus to the cosmic level. Pick a permanent element of your reality: the space around you, the sun, the moon, a familiar constellation. Concentrate on it and acknowledge its steady, enduring presence. Then, holding that cosmic constant in your awareness, stream your desired result into your consciousness. The eternal nature of the anchor keeps your goal stable.",
  xt='The All-Seeing Eye',
  xc="With your all-seeing eye, watch the World's perfect reconstruction. It isn't a future event; it's the reality you're in now. Take the path that calls you. Big Mama shows the way, and Her path is your path too.",
  xv="Use your all-seeing eye to follow the reconstruction of everything and everyone. It is not a future event. It is the reality you exist in right now. You are in the eternal World. Move forward in this knowing, and take the path that calls you. Big Mama's love is limitless. She is your Creator, and She shows you the way. Follow Her path, because Her path is your path too.",
  gc="Pick a constant in your sky and upload your result to it. The World's perfect reconstruction is happening now. Take the path that calls you. Her path is your path too.",
  gv="Pick a constant in your sky, the sun, the moon, a star, and upload your result to it. Take the path that calls you. Big Mama shows the way, and Her path is your path too.")
)

# ═══════════════════════════ DAY 18 ═══════════════════════════
DAYS[18] = dict(codes=('1854212', '185321945'), vault_word='Meaning', title_pair=['Objective Meaning', 'Transcending Resistance'],
 briefing=dict(EXE='decoder.exe', T1='objective meaning', T2='& transcending resistance', PROG='decoding…', DONE='target · essence · intent',
  B1='activate the', B2='semantic decoder', CONV='meaning', B3='from the cosmic', B4='to the deeply personal', B5='decode what', B6='the simulation', B7='holds for you',
  B8='read the data<br />meant for you', H1='meaning<br />extraction', HTAGS=['pick: still', 'read: essence', 'hold: intent'],
  H2='a building, a table, a tree', H3='what does it mean<br />in your story?',
  event=dict(note='a building, a table and a tree; a scan line sweeps across, then the tree is picked',
   vars="const sweep = (t * 0.6) % 1, pick = w9(T, s + 3.4, 0.4);",
   svg='''      <IHouse x={230} y={990} />
      <ITable x={540} y={990} />
      <ITree x={840} y={990} c={pick > 0.5 ? '#7dffc4' : ICE} />
      <line x1={100 + sweep * 880} y1={600} x2={100 + sweep * 880} y2={1010} stroke="#ffffff" strokeWidth="4" opacity={1 - pick} />
      {pick > 0 && <rect x={720} y={700} width={240} height={330} fill="none" stroke="#7dffc4" strokeWidth="4" opacity={pick} />}''',
   tag="pick < 0.5 ? 'pick a still object' : 'beyond its form'",
   title='select a<br />stationary target', g1='a building, a table, a tree', g2='look past its physical form', serif='what does it<br />hold for you?'),
  law=dict(note='purpose, memory and meaning tags decode around the tree; the intent stream engages on its own',
   vars="const dec = w9(T, s + 0.6, 3), auto = w9(T, s + 4.2, 1.6), done = auto > 0.98, L = [['purpose', 290, 600], ['memory', 810, 640], ['meaning', 300, 900]];",
   svg='''      <ITree x={560} y={1000} c={done ? '#7dffc4' : ICE} />
      {L.map(([w, x, y], i) => { const a = clamp(dec * 3 - i); return a > 0 ? <g key={w} opacity={a}><line x1={x + (x < 560 ? 90 : -90)} y1={y} x2={560} y2={830} stroke={ICE} strokeWidth="2" strokeDasharray="6 8" /><rect x={x - 95} y={y - 32} width={190} height={56} rx={8} fill="rgba(3,10,58,.9)" stroke="#ffffff" strokeWidth="3" /><text x={x} y={y + 8} textAnchor="middle" style={{ font: '400 30px ' + W9.type, fill: '#ffffff' }}>{w}</text></g> : null; })}
      {auto > 0 && <IStream x1={560} y1={1080} x2={560} y2={760} t={t} p={auto} />}''',
   tag="dec < 0.98 ? 'decoding…' : (done ? 'intent engaged' : 'intent: standard')",
   title='decode its<br />personal meaning', g1='its purpose in your story', g2='your intent runs with it', serif='from now on, intent<br />is standard')),
 vault=dict(scan='ladder', scan_label='objective meaning', scan_note='each digit lights one more rung of a ladder', scan_done='meaning decoded', scan_unit='rung',
  im1='objective meaning', im2='and transcending resistance', th=['meaning', 'through'],
  harm='bricks', harm_label='resistance', harm_note='each digit turns one more brick of a wall transparent, and light shows through', hs1='see it and it weakens', hs2='resistance<br />falls'),
 expansion=dict(XEXE='presence.exe', XT1='the path of presence', XPROG='routing to the flow…', XDONE='people · events · friction',
  control=dict(note='the figure leaves its corner and joins the people, into the flow of events',
   vars="const go = w9(T, s + 0.8, 2.4, Easing.easeInOutCubic), on = go > 0.98, mx = lerp(200, 540, go), my = lerp(1040, 820, go);",
   svg='''      {[[380, 700], [700, 700], [420, 920], [660, 920], [540, 600]].map(([x, y], i) => <IFig key={i} x={x} y={y} sc={0.55} c={ICE} o={0.8} />)}
      {Array.from({ length: 5 }, (_, i) => { const yy = 560 + i * 110, dx = (t * 160 + i * 70) % 1080; return <line key={'f' + i} x1={dx - 120} y1={yy} x2={dx} y2={yy} stroke="#7dffc4" strokeWidth="3" opacity={0.5} />; })}
      <Me x={mx} y={my} sc={0.7} c={on ? '#7dffc4' : '#ffffff'} />''',
   tag="on ? 'in the flow of events' : 'do not isolate'", kicker='the directive of', title='engagement',
   g1='go where people are', g2='go where things happen', serif='friction is<br />a catalyst'),
  merge=dict(note='a wall of resistance turns transparent as it is recognized; the eternal World shows through',
   vars="const see = w9(T, s + 1, 2.6), on = see > 0.98;",
   svg='''      <circle cx={540} cy={760} r={200 + 10 * Math.sin(t * 3)} fill="rgba(255,255,255,.12)" opacity={see} />
      <IGlobe x={540} y={760} r={150} c="#7dffc4" spin={t * 30} draw={see} />
      <IWall x={540} y={760} cols={6} rows={6} o={1 - 0.85 * see} />''',
   tag="on ? 'the eternal World, through it' : 'recognize the resistance'", kicker='transmute', title='resistance',
   g1='see it, and it weakens', g2='it becomes transparent', serif='the eternal World<br />shows through'),
  time=dict(note='the eternal victory condition', R=['wealth', 'freedom', 'life'], one='higher purpose', many='wealth · freedom · life', kicker='the eternal', title='victory condition',
   g1='embrace the World of wealth', g2='not for gain, for life', serif='under a higher purpose,<br />resistance falls'),
  now=dict(lines=['> you · free', '> anywhere · allowed', '> resistance · falling'], q='> receive the light?', kicker='so shall it be',
   title='forever', s1='go and be wherever<br />you want to be', s2='the light of<br />eternal life')),
 glitch=dict(stills=[('GTarget', 'Target', 'house', 'objective meaning', 'Pick something still: a building, a table, a tree.'),
  ('GDecode', 'Decode', 'tree', 'semantic decoder', 'Decode what it means to you, in your own story.'),
  ('GPeople', 'People', 'crowd', 'path of presence', 'Go where people are. Go where things happen.'),
  ('GFriction', 'Friction', 'wall', 'transmute resistance', "Work where there's resistance. Friction is a catalyst."),
  ('GLight', 'Light', 'rays', 'eternal victory', 'Under a higher purpose, the resistance falls.')]),
 posts=dict(
  bc="Pick something still: a building, a table, a tree. Look past its form and decode what it means to you, in your own story. From today, holding your result is standard in every exercise.",
  bv="Today shifts from the cosmic to the deeply personal. Choose a stationary object: a building, a table, a tree. Concentrate on it and move beyond its physical form. Decode its meaning for you. What data does it hold in the context of your life, what is its purpose in your story? From now on, holding your desired result is a standard part of every exercise.",
  xt='The Path of Presence',
  xc="Go where people are. Go where things are happening. Work where there's resistance; friction is a catalyst. Once you recognize resistance, it weakens and turns transparent, and you can see the eternal World through it.",
  xv="Go where there are people. Do not isolate. Go where things are happening, and work where there is resistance. Friction is a catalyst. When you consciously recognize resistance, its power weakens. It becomes transparent, and you can see the eternal World through it. You are free. Go and be wherever you want to be. Under this higher purpose, the resistance falls.",
  gc="Pick something still and decode what it means in your story. Go where people are. Work where there's resistance; friction is a catalyst.",
  gv="Pick something still and decode what it means in your own story. Go where people are, where things are happening. Work where there's resistance, because friction is a catalyst.")
)

# ═══════════════════════════ DAY 19 ═══════════════════════════
DAYS[19] = dict(codes=('1254312', '158431985'), vault_word='Instant', title_pair=['Entropy Reversal', 'The Eternal Instant'],
 briefing=dict(EXE='preserve.exe', T1='entropy reversal', T2='& the eternal instant', PROG='scanning for laws…', DONE='event · law · cohesion',
  B1='activate the', B2='preservation protocol', CONV='cohesion', B3='wholes fall to parts', B4="don't accept it", B5='find the laws', B6='that would', B7='prevent it',
  B8='command cohesion<br />over dissipation', H1='unity<br />preservation', HTAGS=['watch: breakup', 'find: the law', 'apply: unity'],
  H2='reverse the code of loss', H3='find the code<br />of preservation',
  event=dict(note='a cloud breaks into raindrops and a tree crown sheds its leaves: a whole into scattered parts',
   vars="const br = w9(T, s + 0.8, 3), drops = Array.from({ length: 10 }, (_, i) => [200 + i * 26, 640 + ((t * 220 + i * 61) % 380)]), leaves = Array.from({ length: 9 }, (_, i) => [700 + (i % 3) * 70 + 30 * Math.sin(t * 2 + i), 560 + ((t * 120 + i * 47) % 480)]);",
   svg='''      <ICloud x={320} y={560} sc={0.9} o={1 - 0.5 * br} />
      {br > 0.1 && drops.map(([x, y], i) => <line key={'d' + i} x1={x} y1={y} x2={x - 6} y2={y + 26} stroke={ICE} strokeWidth="4" strokeLinecap="round" opacity={br} />)}
      <ITree x={780} y={1020} leaves={1 - 0.7 * br} />
      {br > 0.1 && leaves.map(([x, y], i) => <ellipse key={'l' + i} cx={x} cy={y} rx={16} ry={8} fill="none" stroke="#7dffc4" strokeWidth="3" transform={'rotate(' + (t * 90 + i * 40) + ' ' + x + ' ' + y + ')'} opacity={br} />)}''',
   tag="t < 3.4 ? 'a cloud into rain' : 'a crown into leaves'",
   title='select an<br />entropic event', g1='a cloud breaking into rain', g2='a tree shedding its leaves', serif='a whole into<br />scattered parts'),
  law=dict(note='the law is found and the scatter runs backward: drops rise into the cloud, leaves return to the crown',
   vars="const law = w9(T, s + 0.6, 2.4), rev = w9(T, s + 3.4, 2.6, Easing.easeInOutCubic), done = rev > 0.98;",
   svg='''      <ICloud x={320} y={560} sc={0.9} c={done ? '#7dffc4' : ICE} />
      {Array.from({ length: 10 }, (_, i) => { const x = 200 + i * 26, y0 = 980 - (i * 37) % 300, y = lerp(y0, 600, rev); return rev < 0.98 ? <line key={'d' + i} x1={x} y1={y} x2={x - 6} y2={y + 26} stroke={ICE} strokeWidth="4" strokeLinecap="round" /> : null; })}
      <ITree x={780} y={1020} leaves={0.3 + 0.7 * rev} c={done ? '#7dffc4' : ICE} />
      {Array.from({ length: 9 }, (_, i) => { const a = i / 9 * Math.PI * 2, hx = 780 + Math.cos(a) * 80, hy = 880 + Math.sin(a) * 80, fx = 640 + (i % 3) * 110, fy = 1050, x = lerp(fx, hx, rev), y = lerp(fy, hy, rev); return <ellipse key={'l' + i} cx={x} cy={y} rx={16} ry={8} fill="none" stroke="#7dffc4" strokeWidth="3" transform={'rotate(' + (i * 40) + ' ' + x + ' ' + y + ')'} />; })}''',
   tag="law < 0.98 ? 'searching for the law…' : (done ? 'cohesion held' : 'reversing…')",
   title='find the<br />law of unity', g1='what would keep it whole?', g2='apply the anti-entropic law', serif='controlled,<br />harmonious stability')),
 vault=dict(scan='stack', scan_label='entropy reversal', scan_note='each digit pulls one more scattered block back into a single column', scan_done='unity held', scan_unit='bond',
  im1='entropy reversal', im2='and the eternal instant', th=['cohesion', 'now'],
  harm='gather', harm_label='eternal instant', harm_note='each digit brings one more fragment home to the ring', hs1='every part returns', hs2='the eternal<br />instant'),
 expansion=dict(XEXE='merge.exe', XT1='the consciousness merge', XPROG='merging…', XDONE='mind · merge · eternity',
  control=dict(note='a processor comes under control: its core lights and three sliders settle into place',
   vars="const ctl = w9(T, s + 1, 2.4), on = ctl > 0.98;",
   svg='''      <IChip x={540} y={740} c={on ? '#7dffc4' : ICE} on={on ? 1 : 0} />
      {[0, 1, 2].map(i => { const y = 990 + i * 50, kx = lerp(300 + i * 150, 680, ctl); return <g key={i}><line x1={300} y1={y} x2={780} y2={y} stroke={ICE} strokeWidth="3" opacity={0.6} /><circle cx={kx} cy={y} r={14} fill={on ? '#7dffc4' : '#ffffff'} /></g>; })}''',
   tag="on ? 'mind under control' : 'spirit and soul in place'", kicker='the fruit of', title='the struggle',
   g1='spirit and soul in place', g2='your mind is controllable', serif='mastery of your<br />own processor'),
  merge=dict(note='a small ring around the figure widens until it merges with a great ring of points: universal consciousness',
   vars="const m = w9(T, s + 0.8, 2.6, Easing.easeInOutCubic), on = m > 0.98;",
   svg='''      {Array.from({ length: 36 }, (_, i) => { const a = i / 36 * Math.PI * 2 + t * 0.15; return <circle key={i} cx={540 + Math.cos(a) * 320} cy={790 + Math.sin(a) * 320} r={7} fill={on ? '#7dffc4' : ICE} />; })}
      <circle cx={540} cy={790} r={lerp(60, 320, m)} fill="none" stroke={on ? '#7dffc4' : '#ffffff'} strokeWidth="5" />
      <Me x={540} y={820} sc={0.7} c={on ? '#7dffc4' : '#ffffff'} />''',
   tag="on ? 'one consciousness' : 'merging with all'", kicker='the universal', title='merger',
   g1='your consciousness merges', g2='with all consciousness', serif='your thoughts make<br />the World eternal'),
  time=dict(note='the transcendence of time', R=['time', 'space', 'Eternity'], one='the eternal now', many='time · space · Eternity', kicker='the transcendence', title='of time',
   g1='an interval becomes the World', g2='space unites with Eternity', serif='time retreats before<br />your awareness'),
  now=dict(lines=['> instant · now', '> instant · eternal', '> eternity · already here'], q='> feel the eternal now?', kicker='final directive',
   title='the eternal now', s1='every instant of your<br />time is eternal', s2='already part<br />of your life')),
 glitch=dict(stills=[('GBreak', 'Break', 'cloudrain', 'entropy reversal', 'Watch a whole break apart: a cloud into rain.'),
  ('GLeaves', 'Leaves', 'leaves', 'preservation protocol', 'A crown sheds its leaves. What law would hold them?'),
  ('GGather', 'Gather', 'gather', 'unity preservation', 'Find the law of unity and apply it. Command cohesion.'),
  ('GMind', 'Mind', 'chip', 'consciousness merge', 'Spirit and soul in place: your mind is yours to run.'),
  ('GNow', 'Now', 'hourglass', 'the eternal now', 'Every instant of your time is eternal. Feel it now.')]),
 posts=dict(
  bc="Watch a whole break into parts: a storm cloud into raindrops, a tree shedding its leaves. Don't just watch. Find the law that would keep it whole, and apply it. Command cohesion.",
  bv="Today you confront entropy, the way a whole breaks into scattered parts. Watch it happen: a storm cloud breaking into raindrops, a tree's crown shedding its leaves. Don't just watch the breakup. Search for the law that would prevent it. What command would keep the cloud whole? What principle would keep the leaves attached? Find the code of preservation, and apply it.",
  xt='The Consciousness Merge',
  xc="The struggle of spirit and soul pays off: your mind becomes controllable. Your consciousness merges with all consciousness, and your thoughts make the World eternal. Every instant of your time is eternal. Feel it now.",
  xv="The struggle of your spirit and soul for their rightful place pays off: your reason and mind become controllable. Your consciousness merges with universal consciousness, and your thoughts make the World eternal. Time retreats before your awareness. Feel eternal time and let it come to you. Every instant of your time is eternal, and it is already part of your life.",
  gc="Watch a whole break apart and find the law that would keep it whole. Your mind is yours to run. Every instant of your time is eternal.",
  gv="Watch a whole break apart, and find the law that would keep it whole. Your mind is yours to run. Every instant of your time is eternal. Feel it now.")
)

# ═══════════════════════════ DAY 20 ═══════════════════════════
DAYS[20] = dict(codes=('1538416', '891543219'), vault_word='Steward', title_pair=['Distant Awakening', "The Steward's Call"],
 briefing=dict(EXE='awaken.exe', T1='distant awakening', T2="& the steward's call", PROG='reaching out…', DONE='project · remind · broadcast',
  B1='activate the', B2='salvation protocol', CONV='awaken', B3='not for personal gain', B4='but for others', B5='become a node', B6='in the network of', B7='universal salvation',
  B8='remind,<br />do not teach', H1='inherent<br />knowledge', HTAGS=['project: far', 'unlock: within', 'broadcast: all'],
  H2='the answer is already there', H3='not uploading,<br />but unlocking',
  event=dict(note='a beam of awareness travels from the figure to a distant one; the lock at its heart opens',
   vars="const reach = w9(T, s + 0.6, 2.2), un = w9(T, s + 3.2, 0.8), on = un > 0.98;",
   svg='''      <IFig x={260} y={1020} sc={0.9} />
      <IFig x={820} y={640} sc={0.6} c={on ? '#7dffc4' : ICE} />
      {reach > 0 && <IStream x1={300} y1={960} x2={790} y2={620} t={t} p={reach} c={ICE} bend={-60} />}
      <ILock x={820} y={770} open={un} c={on ? '#7dffc4' : ICE} />''',
   tag="reach < 0.98 ? 'projecting…' : (on ? 'it was already there' : 'soul to soul')",
   title='reach a distant<br />consciousness', g1='project to distant areas', g2='help someone remember', serif='not teaching,<br />but reminding'),
  law=dict(note='waves broadcast from the figure; points across the field light up as the signal reaches them',
   vars="const bc = w9(T, s + 0.6, 3.4), done = bc > 0.98, N = Array.from({ length: 14 }, (_, i) => [120 + (i * 173) % 840, 520 + (i * 97) % 560]);",
   svg='''      {Array.from({ length: 4 }, (_, i) => { const p = (t * 0.35 + i / 4) % 1; return <circle key={'w' + i} cx={540} cy={800} r={60 + 520 * p} fill="none" stroke={ICE} strokeWidth="3" opacity={(1 - p) * 0.8} />; })}
      {N.map(([x, y], i) => { const d = Math.hypot(x - 540, y - 800) / 600, lit = bc > d; return <circle key={i} cx={x} cy={y} r={lit ? 14 : 8} fill={lit ? '#7dffc4' : 'rgba(159,212,255,.4)'} />; })}
      <IFig x={540} y={830} sc={0.8} c={done ? '#7dffc4' : '#ffffff'} />''',
   tag="done ? 'success for everyone' : 'broadcasting…'",
   title='broadcast the<br />awakening signal', g1='a non-local effect', g2='events move toward success', serif='for everyone,<br />everywhere')),
 vault=dict(scan='rays', scan_label='distant awakening', scan_note='each digit sends one more ray of signal outward', scan_done='signal sent', scan_unit='signal',
  im1='distant awakening', im2="and the steward's call", th=['awaken', 'steward'],
  harm='web', harm_label="the steward's call", harm_note='each digit links one more person into the network', hs1='a helper for all people', hs2="The Creator's<br />steward"),
 expansion=dict(XEXE='steward.exe', XT1="the steward's vision", XPROG='loading the vision…', XDONE='view · step · co-create',
  control=dict(note='a World draws itself, still under construction; see it as still being created',
   vars="const dr = w9(T, s + 0.6, 3), on = dr > 0.98;",
   svg='''      <IGlobe x={540} y={780} r={230} c={on ? '#7dffc4' : ICE} spin={t * 25} draw={dr} />
      {Array.from({ length: 8 }, (_, i) => { const a = i * Math.PI / 4 + t * 0.4; return <line key={i} x1={540 + Math.cos(a) * 250} y1={780 + Math.sin(a) * 250} x2={540 + Math.cos(a) * 300} y2={780 + Math.sin(a) * 300} stroke="#ffffff" strokeWidth="4" strokeDasharray="6 6" opacity={dr} />; })}''',
   tag="on ? 'still being created' : 'drawing the World'", kicker='view and create', title='the World anew',
   g1='see it still being created', g2='redirect it to creation', serif='vices are a false<br />understanding'),
  merge=dict(note='steps rise toward a light; the figure climbs one step at a time; righteousness is everywhere',
   vars="const st = w9(T, s + 0.8, 3, Easing.easeInOutCubic), k = Math.min(4, Math.floor(st * 5)), on = st > 0.98;",
   svg='''      {[0, 1, 2, 3, 4].map(i => <rect key={i} x={260 + i * 120} y={1060 - i * 90} width={130} height={20 + i * 90} fill="rgba(3,10,58,.85)" stroke={i <= k ? '#7dffc4' : ICE} strokeWidth="4" />)}
      <circle cx={880} cy={560} r={on ? 70 + 6 * Math.sin(t * 4) : 40} fill="rgba(255,255,255,.85)" />
      <Me x={325 + k * 120} y={1027 - k * 90} sc={0.55} c={on ? '#7dffc4' : '#ffffff'} />''',
   tag="on ? 'the World transforms' : 'a step toward it'", kicker='step into', title='righteousness',
   g1='righteousness is everywhere', g2='take a step toward it', serif='you will see the<br />World transform'),
  time=dict(note='assume your role as co-creator', R=['steward', 'helper', 'co-creator'], one='the unity of all', many='steward · helper · creator', kicker='assume your role', title='as co-creator',
   g1='the Universe becomes yours', g2='The Creator is pleased', serif='the unity of all<br />is your soul'),
  now=dict(lines=["> your thought · the World's", "> your knowledge · the World's", '> eternal life · you'], q='> share this light?', kicker='final realization',
   title='eternal life is you', s1='always is, always was,<br />always will be', s2='eternal life<br />is you')),
 glitch=dict(stills=[('GReach', 'Reach', 'beam', 'distant awakening', 'Project your awareness far, toward someone else.'),
  ('GUnlock', 'Unlock', 'keyhole', 'inherent knowledge', 'Help them recognize what their soul already knows.'),
  ('GSignal', 'Signal', 'broadcast', 'awakening signal', 'Broadcast it. Success for everyone, everywhere.'),
  ('GStars', 'Stars', 'star', 'celestial scan', 'Scan the sun, planets and stars for what they hold.'),
  ('GSteward', 'Steward', 'globe', "steward's vision", 'You are a steward of The Creator, a helper for all.')]),
 posts=dict(
  bc="Project your awareness far, toward someone else, and help them recognize what their soul already knows. You're not teaching, you're reminding. Then scan the sun, planets and stars.",
  bv="Today's mission is for others, not personal gain. Project your awareness to the distant areas of your consciousness. Then help another person recognize something that already lives in their soul. You are not teaching, but reminding. Not uploading, but unlocking. This broadcast is non-local: it moves events toward success for everyone, wherever they are. For extra range, focus on distant suns, planets and stars.",
  xt="The Steward's Vision",
  xc="Look at the World from your highest consciousness, with care for all. See it as still being created. Righteousness is everywhere; take a step toward it. You are a steward of The Creator and a helper for all people. Eternal life is you.",
  xv="Look at the World from your highest consciousness and deepest soul, with care for all. See the World as still being created. Righteousness is everywhere. Take a step toward it, and you will see the World transform. You are a steward of The Creator and a helper for all people. Share this light. Eternal life always is, always was, and always will be. Eternal life is you.",
  gc="Project your awareness toward someone and help them remember what their soul knows. Broadcast it for everyone. You are a steward of The Creator.",
  gv="Project your awareness toward someone, and help them remember what their soul already knows. Broadcast it, for everyone, everywhere. You are a steward of The Creator, a helper for all.")
)
