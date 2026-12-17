# December Day 30 · Harmonic Foundation / The Unity Cycle · codes 1852143 / 185219351 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    30,
    prev={'vault_word': 'Sphere', 'brief_comps': ['Event29', 'Law29'], 'exp_comps': ['Time29', 'Now29'], 'glitch_comps': ['GCompress', 'GPlatform', 'GSenses', 'GEnvelop', 'GSource']},
    vault_word='Cycle',
    title_pair=['Harmonic Foundation', 'The Unity Cycle'],
    prev_title_pair=['Synthesis Sphere', 'The Eternal Platform'],
    date='2026-12-30', prev_date='2026-12-29', wall='/home/claude/htm/wall/2026-12-30.jpg', out_name='dec30',
    briefing={'comps': ['Event30', 'Law30'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "ignite.exe boots: harmonic foundation & the unity cycle; boot · admire · acknowledge"),
        ("Brief", "Mission brief: activate the platform ignition; the word launch assembles; boot from, yesterday's sphere; then see the harmony of the World"),
        ("Hack", "Primary hack, harmony recognition: scanner reads the Day 30 wallpaper; boot: sphere, see: harmony, feel: awe; a perfect Creator, a seamless order"),
        ("Event", "Step 1, boot from your synthesis sphere: yesterday's sphere lifts off its platform line, trailing a beam"),
        ("Law", "Step 2, admire the harmony: twelve ellipses turn into a slow, symmetric mandala around a gold centre"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 30 types on; Harmonic Foundation · The Unity Cycle, centred on two lines"),
        ("Growth", "Code 01, harmonic foundation: each digit sets one more stone of the foundation"),
        ("Focus", "Two gates, two codes; harmonic foundation and the unity cycle; dive in"),
        ("Through", "Tunnel; harmony / cycle"),
        ("Network", "Code 02, the unity cycle: each digit closes one more part of the cycle"),
        ("Light", "Frequency accessed: one common origin; an eternal cycle, not a broken line; white out"),
        ("Wallpaper", "Day 30 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time30', 'Now30'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "cycle.exe boots: the eternal cycle, advanced exercise; see · find · know"),
        ("Control", "not a broken line, a cycle: the 31 days of the month light around a ring; day 30 and day 1 glow gold"),
        ("Merge", "find the common origin: lines from scattered points all trace back to one gold star, the common origin"),
        ("Time", "complete this cycle: see, comprehend, feel slide together into one ring; you will see, comprehend, feel"),
        ("Now", "Terminal: the unifying principle one common origin; prepare the next? Y; complete the cycle, begin the next"),
    ]},
    glitch={'comps': ['GLaunch', 'GAdmire', 'GCycle', 'GOrigin', 'GNext'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['beacon', 'flower', 'hourglass', 'rays', 'steps']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 30, Harmonic Foundation · The Unity Cycle centred on two lines"),
        ("Launch", "Pixel beacon: Launch today's session from yesterday's sphere."),
        ("Admire", "Pixel flower: Find the harmony of the World in every detail."),
        ("Cycle", "Pixel hourglass: Day 30 joins the 1st through February."),
        ("Origin", "Pixel rays: Find the common origin in everything."),
        ("Next", "Pixel steps: This knowing completes the cycle and prepares the next."),
        ("Codes", "Both codes for day 30 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL29 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-29.jpg?v=1790570234';",
                             "const WALL30 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-30.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec29'
