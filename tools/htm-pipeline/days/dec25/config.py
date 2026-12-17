# December Day 25 · Combinatorial Logic / The Eternal Observer · codes 1890000 / 012459999 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    25,
    prev={'vault_word': 'Alchemy', 'brief_comps': ['Event24', 'Law24'], 'exp_comps': ['Time24', 'Now24'], 'glitch_comps': ['GForm', 'GFlower', 'GCode', 'GHeart', 'GDeeds']},
    vault_word='Pattern',
    title_pair=['Combinatorial Logic', 'The Eternal Observer'],
    prev_title_pair=['Form Transmutation', 'The Love Imperative'],
    date='2026-12-25', prev_date='2026-12-24', wall='/home/claude/htm/wall/2026-12-25.jpg', out_name='dec25',
    briefing={'comps': ['Event25', 'Law25'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "pattern.exe boots: combinatorial logic & the eternal observer; select · group · regroup"),
        ("Brief", "Mission brief: activate the pattern recognition; the word group assembles; move beyond, single-point focus; then see the networks behind reality"),
        ("Hack", "Primary hack, relational grouping: scanner reads the Day 25 wallpaper; by function, by principle, by content; the criteria are yours to choose"),
        ("Event", "Step 1, group by what they share: scattered circles and squares slide into two groups by shape"),
        ("Law", "Step 2, change the criteria: a shelf of six books splits into two groups, fiction and non-fiction"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 25 types on; Combinatorial Logic · The Eternal Observer, centred on two lines"),
        ("Growth", "Code 01, combinatorial logic: each digit sorts one more object into its group"),
        ("Focus", "Two gates, two codes; combinatorial logic and the eternal observer; dive in"),
        ("Through", "Tunnel; pattern / observe"),
        ("Network", "Code 02, the eternal observer: each digit joins one more star of the view"),
        ("Light", "Frequency accessed: see yourself as you see others; you are eternal; white out"),
        ("Wallpaper", "Day 25 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time25', 'Now25'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "nowhere.exe boots: the view from nowhere, advanced exercise; reflect · unify · see"),
        ("Control", "come to your thoughts within: a figure stands at a mirror line; its reflection appears on the other side"),
        ("Merge", "see yourself as snow on the sill: snow falls past a window and settles on the sill; the figure fades into the scene"),
        ("Time", "unified observation: observer, observed, eternal slide together into one ring; you will see that you are eternal"),
        ("Now", "Terminal: the eternal realization you are eternal; look again? Y; you are eternal"),
    ]},
    glitch={'comps': ['GSort', 'GPair', 'GShelf', 'GMirror', 'GSnow'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['gather', 'drop', 'wall', 'eye', 'cloudrain']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 25, Combinatorial Logic · The Eternal Observer centred on two lines"),
        ("Sort", "Pixel gather: Group objects by what they share underneath."),
        ("Pair", "Pixel drop: A tape recorder and a cassette belong together."),
        ("Shelf", "Pixel wall: Two books, or fiction and non-fiction: you decide."),
        ("Mirror", "Pixel eye: See yourself with the compassion you give others."),
        ("Snow", "Pixel cloudrain: See yourself as a leaf, the dew, snow on the sill."),
        ("Codes", "Both codes for day 25 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL24 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-24.jpg?v=1790570234';",
                             "const WALL25 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-25.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec24'
