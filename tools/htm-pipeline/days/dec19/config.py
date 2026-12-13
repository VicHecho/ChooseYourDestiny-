# December Day 19 · Entropy Reversal / The Eternal Instant · codes 1254312 / 158431985 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    19,
    prev={'vault_word': 'Meaning', 'brief_comps': ['Event18', 'Law18'], 'exp_comps': ['Time18', 'Now18'], 'glitch_comps': ['GTarget', 'GDecode', 'GPeople', 'GFriction', 'GLight']},
    vault_word='Instant',
    title_pair=['Entropy Reversal', 'The Eternal Instant'],
    prev_title_pair=['Objective Meaning', 'Transcending Resistance'],
    date='2026-12-19', prev_date='2026-12-18', wall='/home/claude/htm/wall/2026-12-19.jpg', out_name='dec19',
    briefing={'comps': ['Event19', 'Law19'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "preserve.exe boots: entropy reversal & the eternal instant; event · law · cohesion"),
        ("Brief", "Mission brief: activate the preservation protocol; the word cohesion assembles; wholes fall to parts, don't accept it; then find the laws that would prevent it"),
        ("Hack", "Primary hack, unity preservation: scanner reads the Day 19 wallpaper; watch: breakup, find: the law, apply: unity; reverse the code of loss"),
        ("Event", "Step 1, select an entropic event: a cloud breaks into raindrops and a tree crown sheds its leaves: a whole into scattered parts"),
        ("Law", "Step 2, find the law of unity: the law is found and the scatter runs backward: drops rise into the cloud, leaves return to the crown"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 19 types on; Entropy Reversal · The Eternal Instant, centred on two lines"),
        ("Growth", "Code 01, entropy reversal: each digit pulls one more scattered block back into a single column"),
        ("Focus", "Two gates, two codes; entropy reversal and the eternal instant; dive in"),
        ("Through", "Tunnel; cohesion / now"),
        ("Network", "Code 02, eternal instant: each digit brings one more fragment home to the ring"),
        ("Light", "Frequency accessed: every part returns; the eternal instant; white out"),
        ("Wallpaper", "Day 19 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time19', 'Now19'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "merge.exe boots: the consciousness merge, advanced exercise; mind · merge · eternity"),
        ("Control", "the fruit of the struggle: a processor comes under control: its core lights and three sliders settle into place"),
        ("Merge", "the universal merger: a small ring around the figure widens until it merges with a great ring of points: universal consciousness"),
        ("Time", "the transcendence of time: time, space, Eternity slide together into one ring; time retreats before your awareness"),
        ("Now", "Terminal: final directive the eternal now; feel the eternal now? Y; already part of your life"),
    ]},
    glitch={'comps': ['GBreak', 'GLeaves', 'GGather', 'GMind', 'GNow'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['cloudrain', 'leaves', 'gather', 'chip', 'hourglass']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 19, Entropy Reversal · The Eternal Instant centred on two lines"),
        ("Break", "Pixel cloudrain: Watch a whole break apart: a cloud into rain."),
        ("Leaves", "Pixel leaves: A crown sheds its leaves. What law would hold them?"),
        ("Gather", "Pixel gather: Find the law of unity and apply it. Command cohesion."),
        ("Mind", "Pixel chip: Spirit and soul in place: your mind is yours to run."),
        ("Now", "Pixel hourglass: Every instant of your time is eternal. Feel it now."),
        ("Codes", "Both codes for day 19 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL18 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-18.jpg?v=1790570234';",
                             "const WALL19 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-19.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec18'
