# December Day 15 · Precision Calibration / The Love Protocol · codes 7788001 / 532145891 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    15,
    prev={'vault_word': 'Why', 'brief_comps': ['Event14', 'Law14'], 'exp_comps': ['Time14', 'Now14'], 'glitch_comps': ['GWatch', 'GWhy', 'GStream', 'GBeacon', 'GFree']},
    vault_word='Love',
    title_pair=['Precision Calibration', 'The Love Protocol'],
    prev_title_pair=['Causality Analysis', 'The Light of Source'],
    date='2026-12-15', prev_date='2026-12-14', wall='/home/claude/htm/wall/2026-12-15.jpg', out_name='dec15',
    briefing={'comps': ['Event15', 'Law15'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "calibrate.exe boots: precision calibration & the love protocol; point · focus · command"),
        ("Brief", "Mission brief: advanced body interface protocol; the word focus assembles; return to day two, with a new interface; then and sync with creative, benevolent love"),
        ("Hack", "Primary hack, the expanded interface: scanner reads the Day 15 wallpaper; pick: a point, focus: precise, hold: result; one point, one result"),
        ("Event", "Step 1, select a new body interface: a hand; the reticle starts on the little finger from Day 2, then moves to another finger; your choice"),
        ("Law", "Step 2, execute the precision hack: pulses ring out from the chosen fingertip; a stream carries the held result to a target; new pathways light up"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 15 types on; Precision Calibration · The Love Protocol, centred on two lines"),
        ("Growth", "Code 01, precision calibration: each digit locks one more frame of a reticle onto a single point"),
        ("Focus", "Two gates, two codes; precision calibration and the love protocol; dive in"),
        ("Through", "Tunnel; focus / love"),
        ("Network", "Code 02, the love protocol: each digit opens one more petal of a flower"),
        ("Light", "Frequency accessed: creative, benevolent love; you are the love; white out"),
        ("Wallpaper", "Day 15 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time15', 'Now15'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "gratitude.exe boots: the gratitude cascade, advanced exercise; bliss · love · creator"),
        ("Control", "receive the World's love: a tree, a bird and people send streams of gratitude to the heart; then love flows back to them"),
        ("Merge", "you are the love: a heart grows around the figure while waves of love ring outward; you are the love"),
        ("Time", "experience divine bliss: gratitude, bliss, The Source slide together into one ring; it reflects the whole cosmos"),
        ("Now", "Terminal: navigation directive follow The Source; follow The Source? Y; made eternal, as the World is"),
    ]},
    glitch={'comps': ['GPoint', 'GFocus', 'GGrateful', 'GLove', 'GFollow'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['finger', 'reticle', 'flower', 'heart', 'steps']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 15, Precision Calibration · The Love Protocol centred on two lines"),
        ("Point", "Pixel finger: Pick a new point of focus: a finger, a nail, a toe."),
        ("Focus", "Pixel reticle: Focus on that single point and hold your result."),
        ("Gratitude", "Pixel flower: Feel the gratitude of plants, animals and people."),
        ("Love", "Pixel heart: You are the manifestation of The Creator's love."),
        ("Follow", "Pixel steps: Go where The Source is. It is everywhere."),
        ("Codes", "Both codes for day 15 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL14 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-14.jpg?v=1790570232';",
                             "const WALL15 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-15.jpg?v=1790537918';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec14'
