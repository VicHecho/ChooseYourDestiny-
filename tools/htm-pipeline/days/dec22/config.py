# December Day 22 · Perpetual Creation / The Architecture of Love · codes 8153485 / 198516789 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    22,
    prev={'vault_word': 'Rewind', 'brief_comps': ['Event21', 'Law21'], 'exp_comps': ['Time21', 'Now21'], 'glitch_comps': ['GCount', 'GRewind', 'GStream', 'GBread', 'GBuilder']},
    vault_word='Renewal',
    title_pair=['Perpetual Creation', 'The Architecture of Love'],
    prev_title_pair=['Reverse Temporal Stream', "The Architect's Hand"],
    date='2026-12-22', prev_date='2026-12-21', wall='/home/claude/htm/wall/2026-12-22.jpg', out_name='dec22',
    briefing={'comps': ['Event22', 'Law22'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "eternity.exe boots: perpetual creation & the architecture of love; select · engage · hold"),
        ("Brief", "Mission brief: activate the recursive creation; the word renew assembles; focus on eternity, and infinite space; then a handshake with the engine of continuous creation"),
        ("Hack", "Primary hack, eternal feedback loop: scanner reads the Day 22 wallpaper; select: eternity, engage: stream, hold: result; it re-creates itself, endlessly"),
        ("Event", "Step 1, focus on eternity: an infinity loop draws itself and a point of light runs around it"),
        ("Law", "Step 2, plug in your desired result: points of light circle in an endless stream; a gold star, your result, joins the orbit"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 22 types on; Perpetual Creation · The Architecture of Love, centred on two lines"),
        ("Growth", "Code 01, perpetual creation: each digit adds one more orbit of renewal"),
        ("Focus", "Two gates, two codes; perpetual creation and the architecture of love; dive in"),
        ("Through", "Tunnel; renew / love"),
        ("Network", "Code 02, the architecture of love: each digit opens one more petal of the flower"),
        ("Light", "Frequency accessed: love is the foundation; an eternally blooming flower; white out"),
        ("Wallpaper", "Day 22 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time22', 'Now22'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "blueprint.exe boots: the soul's blueprint, advanced exercise; observe · love · give"),
        ("Control", "observe the re-creatable soul: a faint figure is drawn again over itself, a heart growing above it; the soul re-created by love"),
        ("Merge", "give the gift of eternity: streams of love flow from the figure to six people around it"),
        ("Time", "look with eternal eyes: eyes, body, vision slide together into one ring; the love that belongs to you is you"),
        ("Now", "Terminal: final reality update you will live; give the gift? Y; your happiness will never end"),
    ]},
    glitch={'comps': ['GLoop', 'GSpace', 'GLove', 'GGift', 'GBloom'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['waves', 'star', 'heart', 'gather', 'flower']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 22, Perpetual Creation · The Architecture of Love centred on two lines"),
        ("Loop", "Pixel waves: Focus on eternity and plug your result into it."),
        ("Space", "Pixel star: Infinite space re-creates itself. So can your command."),
        ("Love", "Pixel heart: Love brings light. Love is the foundation of the World."),
        ("Gift", "Pixel gather: Give the gift of eternity to everyone dear to you."),
        ("Bloom", "Pixel flower: The World blossoms with an eternally blooming flower."),
        ("Codes", "Both codes for day 22 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL21 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-21.jpg?v=1790570234';",
                             "const WALL22 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-22.jpg?v=1790537918';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec21'
