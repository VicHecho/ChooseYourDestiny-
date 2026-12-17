# December Day 26 · Holonic Perception / The Eternity Engine · codes 1584321 / 485617891 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    26,
    prev={'vault_word': 'Pattern', 'brief_comps': ['Event25', 'Law25'], 'exp_comps': ['Time25', 'Now25'], 'glitch_comps': ['GSort', 'GPair', 'GShelf', 'GMirror', 'GSnow']},
    vault_word='Holon',
    title_pair=['Holonic Perception', 'The Eternity Engine'],
    prev_title_pair=['Combinatorial Logic', 'The Eternal Observer'],
    date='2026-12-26', prev_date='2026-12-25', wall='/home/claude/htm/wall/2026-12-26.jpg', out_name='dec26',
    briefing={'comps': ['Event26', 'Law26'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "holon.exe boots: holonic perception & the eternity engine; whole · part · both"),
        ("Brief", "Mission brief: activate the macro-micro interface; the word holon assembles; the forest, and the tree; then the herd and the single cow"),
        ("Hack", "Primary hack, dual-scale protocol: scanner reads the Day 26 wallpaper; whole: forest, part: one tree, focus: both; the system and the part, at once"),
        ("Event", "Step 1, see the forest and the tree: a forest of twelve trees; a gold ring closes in on one of them while the rest stay in view"),
        ("Law", "Step 2, hold two levels of focus: an anthill swarms with moving ants; one ant is picked out in green while the colony keeps moving"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 26 types on; Holonic Perception · The Eternity Engine, centred on two lines"),
        ("Growth", "Code 01, holonic perception: each digit zooms one more frame closer"),
        ("Focus", "Two gates, two codes; holonic perception and the eternity engine; dive in"),
        ("Through", "Tunnel; whole / eternity"),
        ("Network", "Code 02, the eternity engine: each digit adds one more ray of eternity"),
        ("Light", "Frequency accessed: you are the creator of eternity; eternity obeys you; white out"),
        ("Wallpaper", "Day 26 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time26', 'Now26'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "architect.exe boots: the architect of eternity, advanced exercise; develop · create · overtake"),
        ("Control", "a continuous unbroken process: one unbroken line draws itself across the screen: development as a continuous process"),
        ("Merge", "from one to many eternities: five coloured rings, many eternities, slide together into one"),
        ("Time", "apply it to everything: objects, body, others slide together into one ring; it has always been created by you"),
        ("Now", "Terminal: the ultimate directive eternity obeys you; create where it begins? Y; eternity obeys you"),
    ]},
    glitch={'comps': ['GForest', 'GHill', 'GLine', 'GJoy', 'GEngine'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['tree', 'crowd', 'path', 'sun', 'rays']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 26, Holonic Perception · The Eternity Engine centred on two lines"),
        ("Forest", "Pixel tree: See the whole forest and one tree at once."),
        ("Hill", "Pixel crowd: Hold the colony and one ant in the same focus."),
        ("Line", "Pixel path: Your development is one continuous process."),
        ("Joy", "Pixel sun: Do more good. Bring more joy."),
        ("Engine", "Pixel rays: You are the creator of eternity. It obeys you."),
        ("Codes", "Both codes for day 26 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL25 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-25.jpg?v=1790570234';",
                             "const WALL26 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-26.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec25'
