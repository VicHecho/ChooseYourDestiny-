# Day 20 · Distant Awakening / The Steward · pages 119–124 · codes 1538416 / 891543219
# built from the Day 19 drop (daily/2026-11-19)
PREV_DAY, DAY = 19, 20
PREV_DIR = '/home/claude/chooseyourdestiny-/daily/2026-11-19'
OUT_DIR = '/home/claude/htm/pipeline/out/d20'
WALLPAPER = '/home/claude/htm/d20/cyd-htm-day-20.jpg'
WALL_QUALITY = 80
PAGES_PREV = 'day 19 · pages 113–118'
PAGES_NEW = 'day 20 · pages 119–124'

BS = chr(92)  # a literal backslash: the page stores these as \\u escapes
COMMON = [
    ('"day":19}/*EDITMODE-END*/', '"day":20}/*EDITMODE-END*/'),
    ('const FP_DAY = "19";', 'const FP_DAY = "20";'),
    ('const FP_PAGES = "day 19 ' + BS + 'u00b7 pages 113' + BS + 'u2013118";', 'const FP_PAGES = "day 20 ' + BS + 'u00b7 pages 119' + BS + 'u2013124";'),
    ('const FP_CODES = ["1254312", "158431985"];', 'const FP_CODES = ["1538416", "891543219"];'),
    ("const code = ['1254312', '158431985'];", "const code = ['1538416', '891543219'];"),
    ('GRID19', 'GRID20'),
]

VIDEOS = [
    {
        'src': 'HTM Day 19 Wired Briefing 20261119.html',
        'out': 'HTM Day 20 Wired Briefing 20261120.html',
        'blocks': [('// ── day 19 (cycle two): entropy reversal & the eternal instant ──', '// ── std: promos after the book', 'briefing.jsx')],
        'replace': [
            ('<title>HTM Day 19 Wired Briefing</title>', '<title>HTM Day 20 Wired Briefing</title>'),
            ('data-src="htm-day-19-briefing.jsx"', 'data-src="htm-day-20-briefing.jsx"'),
            ('WALL19', 'WALL20'),
            ('<Event19 /><Law19 />', '<Event20 /><Law20 />'),
            ('HTMDay19Briefing', 'HTMDay20Briefing'),
        ],
        'scenes': [
            ('Hook', 'Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow'),
            ('Boot', "salvation.exe boots: distant awakening & the steward's call; awakening; distant, soul, signal"),
            ('Brief', 'Mission brief: use the distant reaches of your consciousness, not for personal gain but to wake others; you become a node in the network of universal salvation; the word awaken assembles; a catalyst for their awakening'),
            ('Hack', 'Primary hack, the Inherent Knowledge Protocol: scanner reads the Day 20 wallpaper; mode: conduit, link: soul, stream: awakening; not teaching but reminding, not uploading but unlocking'),
            ('Event', 'Step 1, access distant consciousness: awareness rings ripple out from a figure until they reach and light the far stars'),
            ('Law', 'Steps 2 and 3: a soul-to-soul link lights a key already inside the other person; then the awakening signal broadcasts and every point on a wireframe World lights up; success for everyone, wherever they are'),
        ],
    },
    {
        'src': 'HTM Vault Day 19 Instant 20261119.html',
        'out': 'HTM Vault Day 20 Steward 20261120.html',
        'blocks': [('// code 01: unity preserved', "const WALL = '", 'vault.jsx')],
        'replace': [
            ('<title>HTM Vault Day 19 Instant</title>', '<title>HTM Vault Day 20 Steward</title>'),
            ('data-src="htm-vault-instant-d19.jsx"', 'data-src="htm-vault-steward-d20.jsx"'),
            ('alt="Day 19 wallpaper"', 'alt="Day 20 wallpaper"'),
            ('HTMVaultInstant19', 'HTMVaultSteward20'),
        ],
        'scenes': [
            ('Hook', 'Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do'),
            ('Open', 'Day 20 types on; Distant Awakening · The Steward'),
            ('Growth', 'Code 01, distant reach: awareness ripples outward and each digit links one far star to the center'),
            ('Focus', "Two gates, two codes; the distant awakening and the steward's call; dive in"),
            ('Through', 'Tunnel; awaken / steward'),
            ('Network', "Code 02, the steward's call: a wireframe World turns and each digit lights one more place on it"),
            ('Light', 'Frequency accessed: not teaching, but reminding; universal awakening and stewardship; white out'),
            ('Wallpaper', 'Day 20 wallpaper glitches in: save the wallpaper'),
        ],
    },
    {
        'src': 'HTM Day 19 Wired Expansion 20261119.html',
        'out': 'HTM Day 20 Wired Expansion 20261120.html',
        'blocks': [('function Boot() {', 'const GRID19 =', 'expansion.jsx')],
        'replace': [
            ('<title>HTM Day 19 Wired Expansion</title>', '<title>HTM Day 20 Wired Expansion</title>'),
            ('<Time19 /><Now19 />', '<Time20 /><Now20 />'),
            ('HTMDay19Expansion', 'HTMDay20Expansion'),
        ],
        'scenes': [
            ('Hook', 'Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend'),
            ('Boot', "steward.exe boots: the steward's vision, advanced exercise; see, step, create"),
            ('Control', 'View the World anew: a wireframe World draws itself, still being created; red marks of false understanding turn to light as they are redirected toward creation'),
            ('Merge', 'Step into universal righteousness: a point climbs a stair of light toward the core; righteousness is everywhere; take a step toward it, always and forever'),
            ('Time', 'Assume your role as a co-creator: you stand at the center and lines of help reach the people around you; a steward of The Creator, a helper for all people; the Universe becomes yours'),
            ('Now', 'The final realization terminal: your soul sees the World; your thought is the World’s thought; share this light? Y; eternal life is you; it has always been with you'),
        ],
    },
    {
        'src': 'HTM Day 19 Wired Glitch 20261119.html',
        'out': 'HTM Day 20 Wired Glitch 20261120.html',
        'blocks': [('const GCloud = ', '\nconst GDIGC', 'glitch.jsx')],
        'stills': {'distant': 'stills/gs_distant.jpg', 'soul': 'stills/gs_soul.jpg', 'signal': 'stills/gs_signal.jpg', 'celestial': 'stills/gs_celestial.jpg', 'light': 'stills/gs_light.jpg'},
        'replace': [
            ('<title>HTM Day 19 Wired Glitch</title>', '<title>HTM Day 20 Wired Glitch</title>'),
            ("typed(T, s + 0.9, 'day 19', 8)", "typed(T, s + 0.9, 'day 20', 8)"),
            ('Entropy Reversal · The Eternal Instant', 'Distant Awakening · The Steward'),
            ('<GCloud /><GLeaves /><GSphere /><GMerge /><GHour />', '<GDistant /><GSoul /><GSignal /><GCelest /><GLight />'),
            ('HTMDay19Glitch', 'HTMDay20Glitch'),
        ],
        'scenes': [
            ('Hook', 'Hook: next year; a year ring races to full, snaps and restarts at now; starts right now'),
            ('Boot', 'Blue CRT boot: hack the matrix, day 20, Distant Awakening · The Steward slides across'),
            ('Distant', 'Pixel figure with awareness rippling out to far stars: project your awareness to the distant reaches'),
            ('Soul', 'Pixel figures linked, a key already inside the second: not teaching but reminding, not uploading but unlocking'),
            ('Signal', 'Pixel tower broadcasting: your signal reaches everyone, wherever they are'),
            ('Celestial', 'Pixel Sun, planet and stars: read the Sun and the stars for what they know'),
            ('Light', 'Pixel heart radiating: share this light, eternal life is you'),
            ('Codes', 'Both codes for day 20 glitch in; say them out loud, project them nearby, use them in mind speak'),
        ],
    },
]
