# December Day 31 · Volumetric Unity / The Eternal Affirmation · codes 1532106 / 185214321 (built by gen7/mk7.py)
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    31,
    prev={'vault_word': 'Cycle', 'brief_comps': ['Event30', 'Law30'], 'exp_comps': ['Time30', 'Now30'], 'glitch_comps': ['GLaunch', 'GAdmire', 'GCycle', 'GOrigin', 'GNext']},
    vault_word='Eternal',
    title_pair=['Volumetric Unity', 'The Eternal Affirmation'],
    prev_title_pair=['Harmonic Foundation', 'The Unity Cycle'],
    date='2026-12-31', prev_date='2026-12-30', wall='/home/claude/htm/wall/2026-12-31.jpg', out_name='dec31',
    briefing={'comps': ['Event31', 'Law31'], 'scenes': [
        ("Hook", "Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow"),
        ("Boot", "volume.exe boots: volumetric unity & the eternal affirmation; select · isolate · unify"),
        ("Brief", "Mission brief: activate the spatial harmony; the word unify assembles; earth, tree, and air; then one field of eternal life"),
        ("Hack", "Primary hack, unified volume: scanner reads the Day 31 wallpaper; earth: below, tree: itself, air: around; one common factor: life re-created"),
        ("Event", "Step 1, choose a volume of space: a tree on its plot: the earth, then the tree, then the air around it light up as one volume"),
        ("Law", "Step 2, anchor the eternal truth: the words LIFE IS ETERNAL type out, then: yes, indeed"),
    ]},
    vault={'scenes': [
        ("Hook", "Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do"),
        ("Open", "Day 31 types on; Volumetric Unity · The Eternal Affirmation, centred on two lines"),
        ("Growth", "Code 01, volumetric unity: each digit unites one more layer of the volume"),
        ("Focus", "Two gates, two codes; volumetric unity and the eternal affirmation; dive in"),
        ("Through", "Tunnel; unify / eternal"),
        ("Network", "Code 02, the eternal affirmation: each digit adds one more ray of the affirmation"),
        ("Light", "Frequency accessed: all events are creative; life is eternal; white out"),
        ("Wallpaper", "Day 31 wallpaper glitches in: save the wallpaper"),
    ]},
    expansion={'comps': ['Time31', 'Now31'], 'scenes': [
        ("Hook", "Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend"),
        ("Boot", "resolve.exe boots: the creator's resolve, advanced exercise; be · command · continue"),
        ("Control", "concentrate upon yourself: a glow grows from the figure until it reaches the people around it"),
        ("Merge", "you are in command: four sliders fill one after another: number, length, goal, date. You set the session."),
        ("Time", "the creative feedback loop: grow, perform, develop slide together into one ring; continued development, ad infinitum"),
        ("Now", "Terminal: final transmission you are the operator; next command? Y; you are the operator"),
    ]},
    glitch={'comps': ['GVolume', 'GAffirm', 'GCommand', 'GSpiral', 'GOperator'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['tree', 'sun', 'finger', 'waves', 'chip']},
            'scenes': [
        ("Hook", "Hook: next year; a year ring races to full, snaps and restarts at now; starts right now"),
        ("Boot", "Blue CRT boot: hack the matrix, day 31, Volumetric Unity · The Eternal Affirmation centred on two lines"),
        ("Volume", "Pixel tree: Earth, tree and air: one field of eternal life."),
        ("Affirm", "Pixel sun: Yes, indeed, life is eternal."),
        ("Command", "Pixel finger: Set the number, length and goal of each session."),
        ("Spiral", "Pixel waves: The exercises grow you, and you grow them."),
        ("Operator", "Pixel chip: The system awaits your next command."),
        ("Codes", "Both codes for day 31 glitch in; say them out loud, project them nearby, use them in mind speak"),
    ]},
))
# the previous Glitch carries an (unused) WALL<prev> URL constant; point it at this day's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL30 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-30.jpg?v=1790570234';",
                             "const WALL31 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-31.jpg?v=1790537918';"))
# previous day's finished pages come from the pipeline's own out folder
PREV_DIR = '/home/claude/htm/pipeline/out/dec30'
