# December Day 13 · Structural Analysis / Creator's Blueprint · pages 77–79 · codes 1538448 / 154321915
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    13,
    prev={'vault_word': 'Restore', 'brief_comps': ['Event12', 'Law12'], 'exp_comps': ['Time12', 'Now12'],
          'glitch_comps': ['GFeather', 'GLeaf12', 'GWhole', 'GDeeds', 'GLoop']},
    vault_word='Blueprint',
    title_pair=['Structural Analysis', "Creator's Blueprint"],
    prev_title_pair=['Restore Point', 'Holistic Integrity'],
    date='2026-12-13', prev_date='2026-12-12', wall='/home/claude/htm/wall/2026-12-13.jpg', out_name='dec13',
    briefing={'comps': ['Event13', 'Law13'], 'scenes': [
        ('Hook', 'Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow'),
        ('Boot', 'decompile.exe boots: structural analysis & creator’s blueprint; parts, links, command'),
        ('Brief', 'Mission brief: activate the decompile protocol; the word decompile assembles; take it apart in your mind, see how the parts connect; then rebuild reality according to your will'),
        ('Hack', 'Primary hack, the Connection Matrix: scanner reads the Day 13 wallpaper; scan parts, map links, inject command; read its source code, then recompile it'),
        ('Event', 'Step 1, select and decompile: a tree splits into trunk, crown, roots and branches; a truck, a tree, a stone, never a human being'),
        ('Law', 'Step 2, map it and inject the command: links light up between the parts and a stream runs through the matrix; repurpose the structure'),
    ]},
    vault={'scenes': [
        ('Hook', 'Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do'),
        ('Open', 'Day 13 types on; Structural Analysis · Creator’s Blueprint, centred on two lines'),
        ('Growth', 'Code 01, structural analysis: each digit draws one more beam of a blueprint frame'),
        ('Focus', 'Two gates, two codes; structural analysis and the creator’s blueprint; dive in'),
        ('Through', 'Tunnel; parts / blueprint'),
        ('Network', 'Code 02, blueprint: nine loose nodes drift in the field and each digit links one into the frame'),
        ('Light', 'Frequency accessed: every link connects; built by The Source; white out'),
        ('Wallpaper', 'Day 13 wallpaper glitches in: save the wallpaper'),
    ]},
    expansion={'comps': ['Time13', 'Now13'], 'scenes': [
        ('Hook', 'Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend'),
        ('Boot', 'legacy.exe boots: the founder’s legacy, advanced exercise; logs, code, co-architect'),
        ('Control', 'Access the pre-boot logs: a log window scrolls through the World’s first builds; you were always there'),
        ('Merge', 'The Source in all code: one base-code stream runs through a leaf and a gear; you are embodied in all you see'),
        ('Time', 'Become a co-architect: soul, personality and The Creator slide together into one ring; the foundation of World harmony'),
        ('Now', 'Terminal: emulate The Source; create for you and for all? Y; in a way that serves everybody'),
    ]},
    glitch={'comps': ['GTruck', 'GParts', 'GLinks', 'GArchitect', 'GServe'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['truck', 'parts', 'links', 'architect', 'serve']},
            'scenes': [
        ('Hook', 'Hook: next year; a year ring races to full, snaps and restarts at now; starts right now'),
        ('Boot', 'Blue CRT boot: hack the matrix, day 13, Structural Analysis · Creator’s Blueprint centred on two lines'),
        ('Object', 'Pixel truck: pick an object, never a person'),
        ('Parts', 'Pixel truck in pieces: see the connected parts'),
        ('Links', 'Pixel connection matrix: map what binds them'),
        ('Architect', 'Pixel compass: The Source is the base code'),
        ('Serve', 'Pixel hub with spokes: create in a way that serves everybody'),
        ('Codes', 'Both codes for day 13 glitch in; say them out loud, project them nearby, use them in mind speak'),
    ]},
))
# Day 12's Glitch carries a (unused) WALL12 URL constant; point it at Day 13's wallpaper so verify.py stays clean.
VIDEOS[3]['replace'].append(("const WALL12 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-12.jpg?v=13049606226304532365';",
                             "const WALL13 = 'https://chooseyourdestiny.us/cdn/shop/files/cyd-htm-day-13.jpg?v=1790537918';"))
