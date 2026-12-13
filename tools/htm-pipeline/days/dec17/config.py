# December Day 17 · Macro Cosmic Alignment / The Path of Eternity · codes 1045421 / 891000111 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    17,
    prev={'vault_word': 'Harmony', 'brief_comps': ['Event16', 'Law16'], 'exp_comps': ['Time16', 'Now16'], 'glitch_comps': ['GSun', 'GAir', 'GWater', 'GEarth', 'GWaves']},
    vault_word='Eternity',
    title_pair=['Macro Cosmic Alignment', 'The Path of Eternity'],
    prev_title_pair=['Sensory Immersion', 'The Harmony of Change'],
    date='2026-12-17', prev_date='2026-12-16', wall='/home/claude/htm/wall/2026-12-17.jpg', out_name='dec17',
    briefing={'comps': ['Event17', 'Law17'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "cosmos.exe boots: macro cosmic alignment & the path of eternity; anchor · sync · upload"),
        ("Brief", "Mission brief: activate the celestial interface; the word cosmos assembles; scale your focus, to the cosmic level; then anchor your results in the eternal"),
        ("Hack", "Primary hack, the constant anchor: scanner reads the Day 17 wallpaper; select: anchor, sync: presence, upload: result; the sun, the moon, a star"),
        ("Event", "Step 1, select a celestial anchor: the sun, the moon and a constellation; a selection box tries each, then locks on the moon"),
        ("Law", "Step 2, sync, then upload the event stream: sync rings pulse around the moon; the result streams up from the figure; the upload bar fills; anchored in the eternal"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 17 types on; Macro Cosmic Alignment · The Path of Eternity, centred on two lines"),
        ("Growth", "Code 01, cosmic alignment: each digit sets one more planet moving on its orbit"),
        ("Focus", "Two gates, two codes; macro cosmic alignment and the path of eternity; dive in"),
        ("Through", "Tunnel; cosmos / eternity"),
        ("Network", "Code 02, path of eternity: each digit lights one more star of a path"),
        ("Light", "Frequency accessed: a path drawn in stars; the path of eternity; white out"),
        ("Wallpaper", "Day 17 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time17', 'Now17'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "allseeing.exe boots: the all-seeing eye, advanced exercise; witness · path · Her"),
        ("Control", "witness the eternal reconstruction: an eye opens; inside it the World redraws itself: the reconstruction is happening now"),
        ("Merge", "navigate the path of delight: a winding path draws itself toward a bright light; the figure starts walking it"),
        ("Time", "know your Creator: love, humility, trust slide together into one ring; She is your Creator, She shows the way"),
        ("Now", "Terminal: final navigation follow Her path; follow Her path? Y; She shows you the way"),
    ]},
    glitch={'comps': ['GAnchor', 'GUpload', 'GEye', 'GPath', 'GHer'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['sunmoon', 'upload', 'eye', 'path', 'star']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 17, Macro Cosmic Alignment · The Path of Eternity centred on two lines"),
        ("Anchor", "Pixel sunmoon: Pick a constant: the sun, the moon, a star."),
        ("Upload", "Pixel upload: Hold it in mind and upload your desired result."),
        ("Eye", "Pixel eye: The World's perfect reconstruction is happening now."),
        ("Path", "Pixel path: Take the path that calls you, and delight in it."),
        ("Her", "Pixel star: Big Mama shows the way. Her path is your path too."),
        ("Codes", "Both codes for day 17 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL16 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-16.jpg?v=1790570232';",
                             "const WALL17 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-17.jpg?v=1790570232';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec16'
