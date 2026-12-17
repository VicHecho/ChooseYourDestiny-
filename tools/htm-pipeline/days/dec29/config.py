# December Day 29 · Synthesis Sphere / The Eternal Platform · codes 1852142 / 512942180 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    29,
    prev={'vault_word': 'Deeper', 'brief_comps': ['Event28', 'Law28'], 'exp_comps': ['Time28', 'Now28'], 'glitch_comps': ['GWake', 'GTimes', 'GWhole', 'GGaze', 'GCreate']},
    vault_word='Sphere',
    title_pair=['Synthesis Sphere', 'The Eternal Platform'],
    prev_title_pair=['Recursive Evolution', "The Creator's Gaze"],
    date='2026-12-29', prev_date='2026-12-28', wall='/home/claude/htm/wall/2026-12-29.jpg', out_name='dec29',
    briefing={'comps': ['Event29', 'Law29'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "synthesis.exe boots: synthesis sphere & the eternal platform; compress · condense · deploy"),
        ("Brief", "Mission brief: activate the consolidation protocol; the word sphere assembles; days 1 to 28, as one impulse; then a platform for your eternal development"),
        ("Hack", "Primary hack, unified impulse: scanner reads the Day 29 wallpaper; review: days 1 to 28, condense: sphere, deploy: line; all of it at once, as one knowing"),
        ("Event", "Step 1, compress the whole month: 28 points, one for each day, rush together into a single glowing sphere"),
        ("Law", "Step 2, deploy the eternal platform: the sphere sits at the start of a line that stretches out past December into all future time"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 29 types on; Synthesis Sphere · The Eternal Platform, centred on two lines"),
        ("Growth", "Code 01, synthesis sphere: each digit folds one more orbit into the sphere"),
        ("Focus", "Two gates, two codes; synthesis sphere and the eternal platform; dive in"),
        ("Through", "Tunnel; sphere / platform"),
        ("Network", "Code 02, the eternal platform: each digit lays one more block of the platform"),
        ("Light", "Frequency accessed: total integration; perpetual genesis; white out"),
        ("Wallpaper", "Day 29 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time29', 'Now29'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "panorama.exe boots: the panoramic self, advanced exercise; eyes · feelings · cells"),
        ("Control", "look at the World with all of you: rings light around the figure: eyes, feelings, cells, all you are"),
        ("Merge", "the World envelops you: a great circle closes in gently around the figure: the World envelops you"),
        ("Time", "the source acknowledged: eyes, feelings, being slide together into one ring; she sees you as you see yourself"),
        ("Now", "Terminal: the source acknowledged Source of All Creation; launch? Y; The Great Mother and Source"),
    ]},
    glitch={'comps': ['GCompress', 'GPlatform', 'GSenses', 'GEnvelop', 'GSource'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['gather', 'path', 'eye', 'sunmoon', 'star']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 29, Synthesis Sphere · The Eternal Platform centred on two lines"),
        ("Compress", "Pixel gather: Compress Days 1 to 28 into one impulse of knowing."),
        ("Platform", "Pixel path: Set the sphere on an infinite line into the future."),
        ("Senses", "Pixel eye: Look with your eyes, your feelings, every cell."),
        ("Envelop", "Pixel sunmoon: Acknowledge the reality that grants you life."),
        ("Source", "Pixel star: She is the Source of All Creation."),
        ("Codes", "Both codes for day 29 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL28 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-28.jpg?v=1790570234';",
                             "const WALL29 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-29.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec28'
