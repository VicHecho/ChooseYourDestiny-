# December Day 18 · Objective Meaning / Transcending Resistance · codes 1854212 / 185321945 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    18,
    prev={'vault_word': 'Eternity', 'brief_comps': ['Event17', 'Law17'], 'exp_comps': ['Time17', 'Now17'], 'glitch_comps': ['GAnchor', 'GUpload', 'GEye', 'GPath', 'GHer']},
    vault_word='Meaning',
    title_pair=['Objective Meaning', 'Transcending Resistance'],
    prev_title_pair=['Macro Cosmic Alignment', 'The Path of Eternity'],
    date='2026-12-18', prev_date='2026-12-17', wall='/home/claude/htm/wall/2026-12-18.jpg', out_name='dec18',
    briefing={'comps': ['Event18', 'Law18'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "decoder.exe boots: objective meaning & transcending resistance; target · essence · intent"),
        ("Brief", "Mission brief: activate the semantic decoder; the word meaning assembles; from the cosmic, to the deeply personal; then decode what the simulation holds for you"),
        ("Hack", "Primary hack, meaning extraction: scanner reads the Day 18 wallpaper; pick: still, read: essence, hold: intent; a building, a table, a tree"),
        ("Event", "Step 1, select a stationary target: a building, a table and a tree; a scan line sweeps across, then the tree is picked"),
        ("Law", "Step 2, decode its personal meaning: purpose, memory and meaning tags decode around the tree; the intent stream engages on its own"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 18 types on; Objective Meaning · Transcending Resistance, centred on two lines"),
        ("Growth", "Code 01, objective meaning: each digit lights one more rung of a ladder"),
        ("Focus", "Two gates, two codes; objective meaning and transcending resistance; dive in"),
        ("Through", "Tunnel; meaning / through"),
        ("Network", "Code 02, resistance: each digit turns one more brick of a wall transparent, and light shows through"),
        ("Light", "Frequency accessed: see it and it weakens; resistance falls; white out"),
        ("Wallpaper", "Day 18 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time18', 'Now18'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "presence.exe boots: the path of presence, advanced exercise; people · events · friction"),
        ("Control", "the directive of engagement: the figure leaves its corner and joins the people, into the flow of events"),
        ("Merge", "transmute resistance: a wall of resistance turns transparent as it is recognized; the eternal World shows through"),
        ("Time", "the eternal victory condition: wealth, freedom, life slide together into one ring; under a higher purpose, resistance falls"),
        ("Now", "Terminal: so shall it be forever; receive the light? Y; the light of eternal life"),
    ]},
    glitch={'comps': ['GTarget', 'GDecode', 'GPeople', 'GFriction', 'GLight'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['house', 'tree', 'crowd', 'wall', 'rays']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 18, Objective Meaning · Transcending Resistance centred on two lines"),
        ("Target", "Pixel house: Pick something still: a building, a table, a tree."),
        ("Decode", "Pixel tree: Decode what it means to you, in your own story."),
        ("People", "Pixel crowd: Go where people are. Go where things happen."),
        ("Friction", "Pixel wall: Work where there's resistance. Friction is a catalyst."),
        ("Light", "Pixel rays: Under a higher purpose, the resistance falls."),
        ("Codes", "Both codes for day 18 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL17 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-17.jpg?v=1790570232';",
                             "const WALL18 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-18.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec17'
