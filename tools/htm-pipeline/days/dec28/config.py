# December Day 28 · Recursive Evolution / The Creator's Gaze · codes 1854512 / 195814210 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    28,
    prev={'vault_word': 'Help', 'brief_comps': ['Event27', 'Law27'], 'exp_comps': ['Time27', 'Now27'], 'glitch_comps': ['GNear', 'GGrow', 'GHelp', 'GNet', 'GAll']},
    vault_word='Deeper',
    title_pair=['Recursive Evolution', "The Creator's Gaze"],
    prev_title_pair=['Dynamic Evolution', 'The Ecology of Help'],
    date='2026-12-28', prev_date='2026-12-27', wall='/home/claude/htm/wall/2026-12-28.jpg', out_name='dec28',
    briefing={'comps': ['Event28', 'Law28'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "recurse.exe boots: recursive evolution & the creator's gaze; return · multiply · deepen"),
        ("Brief", "Mission brief: activate the iterative depth; the word deepen assembles; not a copy, a multiplier; then reinvent the techniques you already have"),
        ("Hack", "Primary hack, amplified wake: scanner reads the Day 28 wallpaper; return: day 8, apply: × 2, find: new layer; mastery is reinventing, not repeating"),
        ("Event", "Step 1, return to the wake: a small boat leaves a widening wake of chevrons behind it"),
        ("Law", "Step 2, apply the multiplier: rings multiply outward, one, two, four, eight, as the exercise is amplified"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 28 types on; Recursive Evolution · The Creator's Gaze, centred on two lines"),
        ("Growth", "Code 01, recursive evolution: each digit climbs one rung deeper into the hack"),
        ("Focus", "Two gates, two codes; recursive evolution and the creator's gaze; dive in"),
        ("Through", "Tunnel; deepen / gaze"),
        ("Network", "Code 02, the creator's gaze: each digit aligns one more line of the vision"),
        ("Light", "Frequency accessed: create harmonious Worlds; create for Creation; white out"),
        ("Wallpaper", "Day 28 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time28', 'Now28'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "gaze.exe boots: the vision alignment, advanced exercise; see · align · create"),
        ("Control", "assume the macro-view: a globe widens around the figure until it holds the whole World"),
        ("Merge", "make every phenomenon harmonious: an eye above looks toward scattered stars, which settle into one harmonious line"),
        ("Time", "create yourself, create others: yourself, others, Worlds slide together into one ring; The Creator created itself, and you"),
        ("Now", "Terminal: the ultimate purpose create for Creation; create for Creation? Y; you always create for Creation"),
    ]},
    glitch={'comps': ['GWake', 'GTimes', 'GWhole', 'GGaze', 'GCreate'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['waves', 'reticle', 'globe', 'eye', 'sun']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 28, Recursive Evolution · The Creator's Gaze centred on two lines"),
        ("Wake", "Pixel waves: Return to the wake of a boat and go deeper."),
        ("Times", "Pixel reticle: Not a copy. Change your angle and find a new layer."),
        ("Whole", "Pixel globe: See yourself as the whole World at once."),
        ("Gaze", "Pixel eye: Look at The Creator the way The Creator sees you."),
        ("Create", "Pixel sun: Create wellbeing and prosperity for all."),
        ("Codes", "Both codes for day 28 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL27 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-27.jpg?v=1790570234';",
                             "const WALL28 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-28.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec27'
