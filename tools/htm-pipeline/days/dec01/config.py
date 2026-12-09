# December Day 1 · Foundation / The Anchored Point · pages 5–10 · codes 1845421 / 845132489
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    1,
    prev={'vault_word': 'Cycle', 'brief_comps': ['Event30', 'Law30'], 'exp_comps': ['Time30', 'Now30'],
          'glitch_comps': ['GIgnite', 'GHarmony', 'GAwe', 'GCycle', 'GOrigin']},
    vault_word='Anchor',
    title_pair=['Foundation', 'The Anchored Point'],
    prev_title_pair=['Harmonic Foundation', 'The Unity Cycle'],
    date='2026-12-01', prev_date='2026-11-30', wall='/home/claude/htm/wall/2026-12-01.jpg', out_name='dec01',
    briefing={'comps': ['Event1', 'Law1'], 'scenes': [
        ('Hook', 'Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow'),
        ('Boot', 'anchor.exe boots: foundation & the anchored point; anchor, build, run'),
        ('Brief', 'Mission brief: activate the foundation protocol; the word anchor assembles; a new cycle starts today, take the red pill; one anchored point builds any reality from the ground up'),
        ('Hack', 'Primary hack, the Anchored Point Protocol: scanner reads the Day 1 wallpaper; point right foot, mode build, runs many; from one anchored point, any reality'),
        ('Event', 'Step 1, method A, the deep hack: one point on the ground, and a structure builds up from it block by block; any reality'),
        ('Law', 'Step 2, method B, quick execute: the sole of the right foot lights up, the result appears above it, and the run counter climbs; run it many times today'),
    ]},
    vault={'scenes': [
        ('Hook', 'Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do'),
        ('Open', 'Day 1 types on; Foundation · The Anchored Point, centred on two lines'),
        ('Growth', 'Code 01, the anchor: each digit lays one more block on a column rising from a single point'),
        ('Focus', 'Two gates, two codes; the anchored point and quiet resonance; dive in'),
        ('Through', 'Tunnel; anchor / resonate'),
        ('Network', 'Code 02, let it resonate: each digit sends one more ripple out from the point'),
        ('Light', 'Frequency accessed: do not force it; simply observe their presence; white out'),
        ('Wallpaper', 'Day 1 wallpaper glitches in: save the wallpaper'),
    ]},
    expansion={'comps': ['Time1', 'Now1'], 'scenes': [
        ('Hook', 'Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend'),
        ('Boot', 'field.exe boots: the sensory field, advanced exercise; sense, stream, harmony'),
        ('Control', 'Expand your sensory field: rings widen from the figure until they take in a tree, a house, a cloud and a stone'),
        ('Merge', 'A partition of your ego: the core light splits and a fragment settles inside every object'),
        ('Time', 'Phase 1, the data stream: wind lines flow in from every object, one carrying a spark, the hint of a solution'),
        ('Now', 'Phase 2 terminal: every object a fragment of you; enter ultimate harmony? Y; the default state of the Source Code, bestowed upon us by The Creator'),
    ]},
    glitch={'comps': ['GAnchor', 'GSole', 'GRipple', 'GField', 'GWind'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['anchor', 'sole', 'ripple', 'field', 'wind']},
            'scenes': [
        ('Hook', 'Hook: next year; a year ring races to full, snaps and restarts at now; starts right now'),
        ('Boot', 'Blue CRT boot: hack the matrix, day 1, Foundation · The Anchored Point centred on two lines'),
        ('Anchor', 'Pixel point with blocks built up from it: from one anchored point, build any reality'),
        ('Sole', 'Pixel right sole with a result: focus on the sole of your right foot'),
        ('Ripple', 'Pixel ripples: let the codes resonate, don’t force them'),
        ('Field', 'Pixel figure linked to four objects: every object holds a fragment of you'),
        ('Wind', 'Pixel wind lines with a spark: a breath of wind, carrying the hint of a solution'),
        ('Codes', 'Both codes for day 1 glitch in; say them out loud, project them nearby, use them in mind speak'),
    ]},
))
