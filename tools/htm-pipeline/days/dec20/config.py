# December Day 20 · Distant Awakening / The Steward's Call · codes 1538416 / 891543219 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    20,
    prev={'vault_word': 'Instant', 'brief_comps': ['Event19', 'Law19'], 'exp_comps': ['Time19', 'Now19'], 'glitch_comps': ['GBreak', 'GLeaves', 'GGather', 'GMind', 'GNow']},
    vault_word='Steward',
    title_pair=['Distant Awakening', "The Steward's Call"],
    prev_title_pair=['Entropy Reversal', 'The Eternal Instant'],
    date='2026-12-20', prev_date='2026-12-19', wall='/home/claude/htm/wall/2026-12-20.jpg', out_name='dec20',
    briefing={'comps': ['Event20', 'Law20'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "awaken.exe boots: distant awakening & the steward's call; project · remind · broadcast"),
        ("Brief", "Mission brief: activate the salvation protocol; the word awaken assembles; not for personal gain, but for others; then become a node in the network of universal salvation"),
        ("Hack", "Primary hack, inherent knowledge: scanner reads the Day 20 wallpaper; project: far, unlock: within, broadcast: all; the answer is already there"),
        ("Event", "Step 1, reach a distant consciousness: a beam of awareness travels from the figure to a distant one; the lock at its heart opens"),
        ("Law", "Step 2, broadcast the awakening signal: waves broadcast from the figure; points across the field light up as the signal reaches them"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 20 types on; Distant Awakening · The Steward's Call, centred on two lines"),
        ("Growth", "Code 01, distant awakening: each digit sends one more ray of signal outward"),
        ("Focus", "Two gates, two codes; distant awakening and the steward's call; dive in"),
        ("Through", "Tunnel; awaken / steward"),
        ("Network", "Code 02, the steward's call: each digit links one more person into the network"),
        ("Light", "Frequency accessed: a helper for all people; The Creator's steward; white out"),
        ("Wallpaper", "Day 20 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time20', 'Now20'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "steward.exe boots: the steward's vision, advanced exercise; view · step · co-create"),
        ("Control", "view and create the World anew: a World draws itself, still under construction; see it as still being created"),
        ("Merge", "step into righteousness: steps rise toward a light; the figure climbs one step at a time; righteousness is everywhere"),
        ("Time", "assume your role as co-creator: steward, helper, co-creator slide together into one ring; the unity of all is your soul"),
        ("Now", "Terminal: final realization eternal life is you; share this light? Y; eternal life is you"),
    ]},
    glitch={'comps': ['GReach', 'GUnlock', 'GSignal', 'GStars', 'GSteward'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['beam', 'keyhole', 'broadcast', 'star', 'globe']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 20, Distant Awakening · The Steward's Call centred on two lines"),
        ("Reach", "Pixel beam: Project your awareness far, toward someone else."),
        ("Unlock", "Pixel keyhole: Help them recognize what their soul already knows."),
        ("Signal", "Pixel broadcast: Broadcast it. Success for everyone, everywhere."),
        ("Stars", "Pixel star: Scan the sun, planets and stars for what they hold."),
        ("Steward", "Pixel globe: You are a steward of The Creator, a helper for all."),
        ("Codes", "Both codes for day 20 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL19 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-19.jpg?v=1790570234';",
                             "const WALL20 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-20.jpg?v=1790570234';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec19'
