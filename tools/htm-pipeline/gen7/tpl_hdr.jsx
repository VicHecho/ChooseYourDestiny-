// @@NOTE@@
function @@COMP@@() {
  const { T } = useComposition(); const [s, e] = S('@@SCENE@@');
  const t = Math.max(0, T - s), mid = s + @@MID@@;
  @@VARS@@
  return <Shot from={s} to={e}><BlueRoom><div style={{ position: 'absolute', inset: 0, opacity: out(T, e) }}>
    <Stars T={T} n={60} o={0.45} />
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, filter: GLOWF }}>
@@SVG@@
    </svg>
@@HTML@@
    <Tag x={540} y={1180} center o={w9(T, s + 1, 0.3)}>{@@TAG@@}</Tag>
    <Header T={T} s={s} kicker={@@K@@} title={@@TT@@} />
    <Col top={1400} gap={20} style={{ opacity: out(T, mid, 0.3) }}>
      <Glow size={38}>{typed(T, s + 0.6, @@G1@@, 26)}</Glow>
      <Glow size={38} style={{ color: ICE }}>{typed(T, s + 1.8, @@G2@@, 26)}</Glow>
    </Col>
    <Col top={1400} gap={18}>
      <Serif size={50} w={700} style={{ opacity: w9(T, mid + 0.3, 0.4) }}>@@SERIF@@</Serif>
    </Col>
  </div></BlueRoom></Shot>;
}
