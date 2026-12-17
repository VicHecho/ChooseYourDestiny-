# December Day 24 · Form Transmutation / The Love Imperative · codes 5184325 / 189543210 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    24,
    prev={'vault_word': 'Purpose', 'brief_comps': ['Event23', 'Law23'], 'exp_comps': ['Time23', 'Now23'], 'glitch_comps': ['GView', 'GGarden', 'GTask', 'GWhy', 'GWithin']},
    vault_word='Alchemy',
    title_pair=['Form Transmutation', 'The Love Imperative'],
    prev_title_pair=['Divine Actualization', 'The Unified Field'],
    date='2026-12-24', prev_date='2026-12-23', wall='/home/claude/htm/wall/2026-12-24.jpg', out_name='dec24',
    briefing={'comps': ['Event24', 'Law24'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "transmute.exe boots: form transmutation & the love imperative; select · analyze · translate"),
        ("Brief", "Mission brief: activate the form translation; the word alchemy assembles; deconstruct, the human form; then compile entirely new objects"),
        ("Hack", "Primary hack, essence translation: scanner reads the Day 24 wallpaper; target: object, source: human form, find: common code; one code under every form"),
        ("Event", "Step 1, choose a target object: the human figure fades as a flower opens in its place"),
        ("Law", "Step 2, find the common code: parts of the body link across to objects: bone to pen, blood to data, breath to wind"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 24 types on; Form Transmutation · The Love Imperative, centred on two lines"),
        ("Growth", "Code 01, form transmutation: each digit tips one more form into the next"),
        ("Focus", "Two gates, two codes; form transmutation and the love imperative; dive in"),
        ("Through", "Tunnel; form / love"),
        ("Network", "Code 02, the love imperative: each digit sends one more wave of love out"),
        ("Light", "Frequency accessed: love is life, life is love; your deeds are love; white out"),
        ("Wallpaper", "Day 24 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time24', 'Now24'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "love.exe boots: the manifestation of love, advanced exercise; review · observe · act"),
        ("Control", "look back at the path: a spiral path of points lights from Day 1 to today, ending in a pink point"),
        ("Merge", "see love as eternally created: a heart pulses at the centre while rings of love keep spreading out from it"),
        ("Time", "manifest love through action: lover, creator, maker slide together into one ring; it needs no words, not even feelings"),
        ("Now", "Terminal: the directive your deeds are love; create today? Y; this is love"),
    ]},
    glitch={'comps': ['GForm', 'GFlower', 'GCode', 'GHeart', 'GDeeds'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['crowd', 'flower', 'chip', 'heart', 'finger']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 24, Form Transmutation · The Love Imperative centred on two lines"),
        ("Form", "Pixel crowd: Study the human form, the most complex structure."),
        ("Flower", "Pixel flower: Choose a flower, a tool, a crystal to create."),
        ("Code", "Pixel chip: Find what a bone and a pen have in common."),
        ("Heart", "Pixel heart: The Creator made you a loving being."),
        ("Deeds", "Pixel finger: Wherever you are creating, that is love."),
        ("Codes", "Both codes for day 24 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL23 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-23.jpg?v=1790570234';",
                             "const WALL24 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-24.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec23'
