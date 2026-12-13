# Day 21 · Reverse Temporal Stream / The Architect's Hand · pages 125–130 · codes 8153517 / 589148542
# built from the Day 20 drop (daily/2026-11-20)
PREV_DAY, DAY = 20, 21
PREV_DIR = '/home/claude/chooseyourdestiny-/daily/2026-11-20'
OUT_DIR = '/home/claude/htm/pipeline/out/d21'
WALLPAPER = '/home/claude/htm/d21/cyd-htm-day-21.jpg'
WALL_QUALITY = 80
PAGES_PREV = 'day 20 · pages 119–124'
PAGES_NEW = 'day 21 · pages 125–130'

BS = chr(92)  # a literal backslash: the page stores these as \\u escapes
B0 = ('// ══ DAYBLOCK BEGIN 0 ══', '// ══ DAYBLOCK END 0 ══')
COMMON = [
    ('"day":20}/*EDITMODE-END*/', '"day":21}/*EDITMODE-END*/'),
    ('const FP_DAY = "20";', 'const FP_DAY = "21";'),
    ('const FP_PAGES = "day 20 ' + BS + 'u00b7 pages 119' + BS + 'u2013124";', 'const FP_PAGES = "day 21 ' + BS + 'u00b7 pages 125' + BS + 'u2013130";'),
    ('const FP_CODES = ["1538416", "891543219"];', 'const FP_CODES = ["8153517", "589148542"];'),
    ("const code = ['1538416', '891543219'];", "const code = ['8153517', '589148542'];"),
    ('GRID20', 'GRID21'),
]

# Title fix (from Day 21 on): the module title used to crawl in from the right on one line (left: 1080 - t*320),
# so long titles were never fully on screen and looked cut off. It is now centred on two lines (split at " · ")
# and scaled to fit the frame. Vault reads the title from D3.module; Glitch keeps a literal list (GTITLE line).
VAULT_TITLE_OLD = "    <Fringe off={7} style={{ position: 'absolute', top: 1340, left: 1080 - t * 320, font: `400 96px/1 ${W9.serif}`, color: W9.white, whiteSpace: 'nowrap', opacity: w9(T, s + 1.5, 0.2) }}>{D3.module}</Fringe>"
VAULT_TITLE_NEW = "    <div style={{ position: 'absolute', left: 60, right: 60, top: 1250, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, opacity: w9(T, s + 1.5, 0.3), transform: 'translateX(' + (1 - w9(T, s + 1.5, 0.7, Easing.easeOutCubic)) * 160 + 'px)' }}>{String(D3.module).split(' · ').map((l, i) => <Fringe key={i} off={7} style={{ font: '400 ' + Math.min(88, Math.floor(1750 / Math.max(1, l.length))) + 'px/1.1 ' + W9.serif, color: W9.white, textAlign: 'center', whiteSpace: 'nowrap' }}>{l}</Fringe>)}</div>"
GLITCH_TITLE_OLD = "    <Fringe off={7} style={{ position: 'absolute', top: 1340, left: 1080 - t * 330, font: '400 92px/1 ' + W9.serif, color: W9.white, whiteSpace: 'nowrap', opacity: w9(T, s + 1.4, 0.2) }}>Distant Awakening · The Steward</Fringe>"
GLITCH_TITLE_NEW = "    <div style={{ position: 'absolute', left: 60, right: 60, top: 1250, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, opacity: w9(T, s + 1.4, 0.3), transform: 'translateX(' + (1 - w9(T, s + 1.4, 0.7, Easing.easeOutCubic)) * 160 + 'px)' }}>{/*GTITLE*/['Reverse Temporal Stream', \"The Architect's Hand\"].map((l, i) => <Fringe key={i} off={7} style={{ font: '400 ' + Math.min(88, Math.floor(1750 / Math.max(1, l.length))) + 'px/1.1 ' + W9.serif, color: W9.white, textAlign: 'center', whiteSpace: 'nowrap' }}>{l}</Fringe>)}</div>"

VIDEOS = [
    {
        'src': 'HTM Day 20 Wired Briefing 20261120.html',
        'out': 'HTM Day 21 Wired Briefing 20261121.html',
        'blocks': [B0 + ('briefing.jsx',)],
        'replace': [
            ('<title>HTM Day 20 Wired Briefing</title>', '<title>HTM Day 21 Wired Briefing</title>'),
            ('data-src="htm-day-20-briefing.jsx"', 'data-src="htm-day-21-briefing.jsx"'),
            ('WALL20', 'WALL21'),
            ('<Event20 /><Law20 />', '<Event21 /><Law21 />'),
            ('HTMDay20Briefing', 'HTMDay21Briefing'),
        ],
        'scenes': [
            ('Hook', 'Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow'),
            ('Boot', "rewind.exe boots: reverse temporal stream & the architect's hand; the bar counts down while rewinding; sequence, time, build"),
            ('Brief', 'Mission brief: engage the fundamental code of sequence and time; the word rewind assembles; concentrate on numbers running backwards; reverse engineer processes, rewind events; restructure timelines and outcomes'),
            ('Hack', 'Primary hack, the Descending Sequence Protocol: scanner reads the Day 21 wallpaper; mode: rewind, range: 1–31, start: intuition; count it down; trust your intuition for the start'),
            ('Event', 'Step 1, generate a descending sequence: numbers 16, 15, 14 fall in a column while a clock hand runs backwards; within 1–31, the days of the month'),
            ('Law', 'Steps 2 and 3: a playhead rewinds along a timeline to the turning point; then a new branch builds forward from it; restructure the outcome'),
        ],
    },
    {
        'src': 'HTM Vault Day 20 Steward 20261120.html',
        'out': 'HTM Vault Day 21 Architect 20261121.html',
        'blocks': [B0 + ('vault.jsx',)],
        'replace': [
            ('<title>HTM Vault Day 20 Steward</title>', '<title>HTM Vault Day 21 Architect</title>'),
            ('data-src="htm-vault-steward-d20.jsx"', 'data-src="htm-vault-architect-d21.jsx"'),
            ('alt="Day 20 wallpaper"', 'alt="Day 21 wallpaper"'),
            ('HTMVaultSteward20', 'HTMVaultArchitect21'),
            (VAULT_TITLE_OLD, VAULT_TITLE_NEW),
        ],
        'scenes': [
            ('Hook', 'Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do'),
            ('Open', "Day 21 types on; Reverse Temporal Stream · The Architect's Hand, centred on two lines"),
            ('Growth', 'Code 01, the descending sequence: a clock face; each digit turns the hand back one notch until the sequence is reversed'),
            ('Focus', "Two gates, two codes; the reverse stream and the architect's hand; dive in"),
            ('Through', 'Tunnel; rewind / build'),
            ('Network', "Code 02, the architect's hand: each digit sets one more block of a structure in place until it stands complete"),
            ('Light', 'Frequency accessed: create joy; you are a creator and a maker; white out'),
            ('Wallpaper', 'Day 21 wallpaper glitches in: save the wallpaper'),
        ],
    },
    {
        'src': 'HTM Day 20 Wired Expansion 20261120.html',
        'out': 'HTM Day 21 Wired Expansion 20261121.html',
        'blocks': [B0 + ('expansion.jsx',)],
        'replace': [
            ('<title>HTM Day 20 Wired Expansion</title>', '<title>HTM Day 21 Wired Expansion</title>'),
            ('<Time20 /><Now20 />', '<Time21 /><Now21 />'),
            ('HTMDay20Expansion', 'HTMDay21Expansion'),
        ],
        'scenes': [
            ('Hook', 'Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend'),
            ('Boot', 'builder.exe boots: the eternal builder, advanced exercise; see, build, act'),
            ('Control', 'The unity of perception and creation: a stream runs down a mountain; an eye, then a mind, trace the same flow; your thoughts are no different than your eyes'),
            ('Merge', 'The eternal feedback loop: a loop cycles and each pass adds one more layer to a figure; create Eternity out of the moment and build your own self'),
            ('Time', 'The mandate of creation: wheat, bread, a gear and a home light up around the center; create joy; build tools that do no harm'),
            ('Now', 'Final directive terminal: you are a creator and a maker; move in harmony with all of Creation; go and take action? Y; in harmony with your own self'),
        ],
    },
    {
        'src': 'HTM Day 20 Wired Glitch 20261120.html',
        'out': 'HTM Day 21 Wired Glitch 20261121.html',
        'blocks': [B0 + ('glitch.jsx',)],
        'stills': {'countdown': 'stills/gs_countdown.jpg', 'stream': 'stills/gs_stream.jpg', 'loop': 'stills/gs_loop.jpg', 'wheat': 'stills/gs_wheat.jpg', 'build': 'stills/gs_build.jpg'},
        'replace': [
            ('<title>HTM Day 20 Wired Glitch</title>', '<title>HTM Day 21 Wired Glitch</title>'),
            ("typed(T, s + 0.9, 'day 20', 8)", "typed(T, s + 0.9, 'day 21', 8)"),
            (GLITCH_TITLE_OLD, GLITCH_TITLE_NEW),
            # Day 20's build overwrote Day 19's entry in the shared 31-day table; put it back
            ('"module":"Distant Awakening · The Steward"},{"day":20', '"module":"Entropy Reversal · The Eternal Instant"},{"day":20'),
            ('<GDistant /><GSoul /><GSignal /><GCelest /><GLight />', '<GCount /><GStream /><GLoop /><GWheat /><GBuild />'),
            ('HTMDay20Glitch', 'HTMDay21Glitch'),
        ],
        'scenes': [
            ('Hook', 'Hook: next year; a year ring races to full, snaps and restarts at now; starts right now'),
            ('Boot', "Blue CRT boot: hack the matrix, day 21, Reverse Temporal Stream · The Architect's Hand centred on two lines"),
            ('Countdown', 'Pixel clock with numbers counting down: count backwards and rewind the event'),
            ('Stream', 'Pixel mountain with a stream running down: watch it with your eyes, then with your mind'),
            ('Loop', 'Pixel loop arrow around a figure: create Eternity out of the moment'),
            ('Wheat', 'Pixel wheat and a loaf of bread: create joy, plant wheat and bake bread'),
            ('Build', 'Pixel hand setting the last block on a tower: you are a creator and a maker, go and take action'),
            ('Codes', 'Both codes for day 21 glitch in; say them out loud, project them nearby, use them in mind speak'),
        ],
    },
]
