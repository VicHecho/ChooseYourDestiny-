# December Day 21 · Reverse Temporal Stream / The Architect's Hand · codes 8153517 / 589148542 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    21,
    prev={'vault_word': 'Steward', 'brief_comps': ['Event20', 'Law20'], 'exp_comps': ['Time20', 'Now20'], 'glitch_comps': ['GReach', 'GUnlock', 'GSignal', 'GStars', 'GSteward']},
    vault_word='Rewind',
    title_pair=['Reverse Temporal Stream', "The Architect's Hand"],
    prev_title_pair=['Distant Awakening', "The Steward's Call"],
    date='2026-12-21', prev_date='2026-12-20', wall='/home/claude/htm/wall/2026-12-21.jpg', out_name='dec21',
    briefing={'comps': ['Event21', 'Law21'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "countdown.exe boots: reverse temporal stream & the architect's hand; descend · rewind · restructure"),
        ("Brief", "Mission brief: activate the countdown protocol; the word rewind assembles; run the sequence, backwards; then reverse engineer events inside the simulation"),
        ("Hack", "Primary hack, descending sequence: scanner reads the Day 21 wallpaper; start: intuition, range: 1 to 31, count: down; restructure the timeline"),
        ("Event", "Step 1, run the numbers backwards: a clock hand sweeps backwards while the numbers 16 down to 10 light one by one"),
        ("Law", "Step 2, restructure the timeline: a marker slides back along the timeline to a turning point, and a new branch grows from there to a star"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 21 types on; Reverse Temporal Stream · The Architect's Hand, centred on two lines"),
        ("Growth", "Code 01, reverse temporal stream: each digit rewinds one more rung of the timeline"),
        ("Focus", "Two gates, two codes; reverse temporal stream and the architect's hand; dive in"),
        ("Through", "Tunnel; rewind / build"),
        ("Network", "Code 02, the architect's hand: each digit sets one more block in place"),
        ("Light", "Frequency accessed: a creator and a maker; move in harmony; white out"),
        ("Wallpaper", "Day 21 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time21', 'Now21'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "builder.exe boots: the eternal builder, advanced exercise; observe · build · act"),
        ("Control", "observe the mountain stream: a mountain stream runs down; an eye opens above it; first the eyes, then the mind"),
        ("Merge", "create joy plant wheat, bake bread: wheat stalks grow and ripen; a loaf of bread appears above them"),
        ("Time", "eternity from the moment: creator, maker, builder slide together into one ring; effortless creation is eternal life"),
        ("Now", "Terminal: final directive harmonious action; move forward? Y; go and take action"),
    ]},
    glitch={'comps': ['GCount', 'GRewind', 'GStream', 'GBread', 'GBuilder'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['hourglass', 'watch', 'stream', 'leaves', 'steps']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 21, Reverse Temporal Stream · The Architect's Hand centred on two lines"),
        ("Count", "Pixel hourglass: Count backwards. Trust your intuition for where to start."),
        ("Rewind", "Pixel watch: Rewind the event inside the simulation."),
        ("Stream", "Pixel stream: Watch a mountain stream, then see it with your mind."),
        ("Bread", "Pixel leaves: Plant wheat and bake bread. Create joy."),
        ("Builder", "Pixel steps: You are a creator and a maker. Go and take action."),
        ("Codes", "Both codes for day 21 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL20 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-20.jpg?v=1790570234';",
                             "const WALL21 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-21.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec20'
