# December Day 27 · Dynamic Evolution / The Ecology of Help · codes 1854342 / 185431201 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    27,
    prev={'vault_word': 'Holon', 'brief_comps': ['Event26', 'Law26'], 'exp_comps': ['Time26', 'Now26'], 'glitch_comps': ['GForest', 'GHill', 'GLine', 'GJoy', 'GEngine']},
    vault_word='Help',
    title_pair=['Dynamic Evolution', 'The Ecology of Help'],
    prev_title_pair=['Holonic Perception', 'The Eternity Engine'],
    date='2026-12-27', prev_date='2026-12-26', wall='/home/claude/htm/wall/2026-12-27.jpg', out_name='dec27',
    briefing={'comps': ['Event27', 'Law27'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "evolve.exe boots: dynamic evolution & the ecology of help; compress · evolve · integrate"),
        ("Brief", "Mission brief: upgrade the range compression; the word evolve assembles; near and far, as one; then inject the essence of evolution"),
        ("Hack", "Primary hack, evolving unity: scanner reads the Day 27 wallpaper; near = far, add: growth, result: woven in; the unified field keeps upgrading"),
        ("Event", "Step 1, bring the far into the near: a small far star travels in until it is large and near; near and far become the same"),
        ("Law", "Step 2, add continuous development: a row of bars keeps rising and moving while a gold line of growth climbs above them"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 27 types on; Dynamic Evolution · The Ecology of Help, centred on two lines"),
        ("Growth", "Code 01, dynamic evolution: each digit pushes one more ray of growth outward"),
        ("Focus", "Two gates, two codes; dynamic evolution and the ecology of help; dive in"),
        ("Through", "Tunnel; evolve / help"),
        ("Network", "Code 02, the ecology of help: each digit brings one more helper home"),
        ("Light", "Frequency accessed: kindness in action; everyone helps you; white out"),
        ("Wallpaper", "Day 27 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time27', 'Now27'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "network.exe boots: the network of creation, advanced exercise; help · create · harmonize"),
        ("Control", "help those who need it, and who don't: two people; help flows from one to the other and back again"),
        ("Merge", "all you create becomes a helper: lines light up from the centre to ten small figures: everything you create becomes a helper"),
        ("Time", "bring society to wellbeing: helper, helped, creator slide together into one ring; The Creator is everything created around you"),
        ("Now", "Terminal: the mechanics of eternal life you were made for this; begin? Y; every deed creates eternity"),
    ]},
    glitch={'comps': ['GNear', 'GGrow', 'GHelp', 'GNet', 'GAll'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['star', 'steps', 'finger', 'broadcast', 'sunmoon']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 27, Dynamic Evolution · The Ecology of Help centred on two lines"),
        ("Near", "Pixel star: Bring the farthest reach into the near."),
        ("Grow", "Pixel steps: See the unified field keep upgrading."),
        ("Help", "Pixel finger: Help those who need it, and those who don't."),
        ("Net", "Pixel broadcast: Everything you create becomes a helper."),
        ("All", "Pixel sunmoon: Give happiness to all and find universal harmony."),
        ("Codes", "Both codes for day 27 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL26 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-26.jpg?v=1790570234';",
                             "const WALL27 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-27.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec26'
