# December Day 16 · Sensory Immersion / The Harmony of Change · codes 1843212 / 123567091 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    16,
    prev={'vault_word': 'Love', 'brief_comps': ['Event15', 'Law15'], 'exp_comps': ['Time15', 'Now15'], 'glitch_comps': ['GPoint', 'GFocus', 'GGrateful', 'GLove', 'GFollow']},
    vault_word='Harmony',
    title_pair=['Sensory Immersion', 'The Harmony of Change'],
    prev_title_pair=['Precision Calibration', 'The Love Protocol'],
    date='2026-12-16', prev_date='2026-12-15', wall='/home/claude/htm/wall/2026-12-16.jpg', out_name='dec16',
    briefing={'comps': ['Event16', 'Law16'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "elements.exe boots: sensory immersion & the harmony of change; sun · air · water · earth"),
        ("Brief", "Mission brief: activate the elemental interface; the word touch assembles; a handshake with, sun, air, water, earth; then not passive, an active data exchange"),
        ("Hack", "Primary hack, tactile awareness: scanner reads the Day 16 wallpaper; scan: senses, talk: elements, stream: result; feel it on your skin"),
        ("Event", "Step 1, initiate the sensory scan: sun, air, water and earth light up one at a time; feel each touch"),
        ("Law", "Step 2, dialogue, then stream the command: the four elements stream into the figure; a ring of harmony spreads out from it"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 16 types on; Sensory Immersion · The Harmony of Change, centred on two lines"),
        ("Growth", "Code 01, sensory immersion: each digit raises one more level of sensory input"),
        ("Focus", "Two gates, two codes; sensory immersion and the harmony of change; dive in"),
        ("Through", "Tunnel; touch / harmony"),
        ("Network", "Code 02, harmony of change: each digit sends one more wave of harmony out from the figure"),
        ("Light", "Frequency accessed: waves of love and joy; harmony, everywhere; white out"),
        ("Wallpaper", "Day 16 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time16', 'Now16'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "harmony.exe boots: the omnipresent harmony, advanced exercise; feel · generate · become"),
        ("Control", "feel the ubiquitous harmony: points of harmony light up everywhere across the field: where it was, where it is, where it will be"),
        ("Merge", "become a source of harmonious waves: waves of love and joy ring outward from the figure; you are generating harmony"),
        ("Time", "the harmony of metamorphosis: was not, is not, will be slide together into one ring; the World, harmonious forever"),
        ("Now", "Terminal: identity update benevolent warrior; accept the role? Y; enjoy The Source's eternal benevolence"),
    ]},
    glitch={'comps': ['GSun', 'GAir', 'GWater', 'GEarth', 'GWaves'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['sun', 'wind', 'drop', 'mountain', 'waves']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 16, Sensory Immersion · The Harmony of Change centred on two lines"),
        ("Sun", "Pixel sun: Feel the touch and warmth of sunlight on your skin."),
        ("Air", "Pixel wind: Feel the air: a breeze, a gust, a still day."),
        ("Water", "Pixel drop: In the shower or the sea, feel the water's touch."),
        ("Earth", "Pixel mountain: Feel the ground's solid support under your feet."),
        ("Waves", "Pixel waves: Hold your result. You are generating harmony."),
        ("Codes", "Both codes for day 16 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL15 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-15.jpg?v=1790537918';",
                             "const WALL16 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-16.jpg?v=1790570232';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec15'
