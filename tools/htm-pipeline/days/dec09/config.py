# December Day 9 · Range Compression / Unified Impulse · pages 53–55 · codes 1843210 / 918921452
# Built from Day 7 (Day 8 was never built; prev_day=7).
import sys; sys.path.insert(0, '/home/claude/htm/pipeline')
from daycfg import build

globals().update(build(
    9,
    prev_day=7,
    prev={'vault_word': 'Cloud', 'brief_comps': ['Event7', 'Law7'], 'exp_comps': ['Time7', 'Now7'],
          'glitch_comps': ['GCloud', 'GUpload', 'GLeaf', 'GImage', 'GGood']},
    vault_word='Range',
    title_pair=['Range Compression', 'Unified Impulse'],
    prev_title_pair=['Cloud Compute', 'Universal Alignment'],
    date='2026-12-09', prev_date='2026-12-07', wall='/home/claude/htm/wall/2026-12-09.jpg', out_name='dec09',
    briefing={'comps': ['Event9', 'Law9'], 'scenes': [
        ('Hook', 'Hook: break the cycle today; a loop draws itself and breaks open; or the loop will repeat tomorrow'),
        ('Boot', 'range.exe boots: range compression & unified impulse; far, near, one signal'),
        ('Brief', 'Mission brief: activate the proximity merge protocol; the word unify assembles; merge the farthest reaches with your closest awareness; distant perception and close focus become identical; one unified data stream'),
        ('Hack', 'Primary hack, the Unifying Impulse Protocol: scanner reads the Day 9 wallpaper; far max, near max, signal one; collapse the distance to a single point of creation'),
        ('Event', 'Step 1, compress the range: a reticle locks onto the farthest cloud and its signal streams down into your closest field; far = near'),
        ('Law', 'Step 2, generate the unifying impulse: a scan compares far and near, finds them identical, and one impulse pulses out in rings; enter the state, make a wish'),
    ]},
    vault={'scenes': [
        ('Hook', 'Hook: you become; one ring traced over and over, each pass brighter, until it holds solid; what you repeatedly do'),
        ('Open', 'Day 9 types on; Range Compression · Unified Impulse, centred on two lines'),
        ('Growth', 'Code 01, range compression: each digit pulls the focus one marker closer, far to near'),
        ('Focus', 'Two gates, two codes; range compression and unified impulse; dive in'),
        ('Through', 'Tunnel; far / near'),
        ('Network', 'Code 02, positive vector: nine specks of mental noise drift in the field and each digit clears one'),
        ('Light', 'Frequency accessed: no complex thought needed; a leaning toward good is enough; white out'),
        ('Wallpaper', 'Day 9 wallpaper glitches in: save the wallpaper'),
    ]},
    expansion={'comps': ['Time9', 'Now9'], 'scenes': [
        ('Hook', 'Hook: the do’er alone; a moving point unlocks a path of locked nodes as it passes; learneth, my friend'),
        ('Boot', 'source.exe boots: the source blueprint, advanced exercise; one foundation'),
        ('Control', 'Trace your ego: the ego expands in three stages until it becomes the World; you are the World'),
        ('Merge', 'One unified foundation: wobbling grid lines settle into one source code; a molecule, a galaxy'),
        ('Time', 'See with every eye: three rings close round the figure, within, without, every eye; your soul is your sight'),
        ('Now', 'Terminal: within, without, every perspective online; look at the World with your soul? Y; you will always know the way; you are the World'),
    ]},
    glitch={'comps': ['GFar', 'GNear', 'GImpulse', 'GVector', 'GEyes'],
            'stills': {k: 'stills/gs_%s.jpg' % k for k in ['far', 'near', 'impulse', 'vector', 'eyes']},
            'scenes': [
        ('Hook', 'Hook: next year; a year ring races to full, snaps and restarts at now; starts right now'),
        ('Boot', 'Blue CRT boot: hack the matrix, day 9, Range Compression · Unified Impulse centred on two lines'),
        ('Far', 'Pixel far cloud over hills: reach the farthest point of your awareness'),
        ('Near', 'Pixel signal streaming down to the near eye: bring it into your closest field'),
        ('Impulse', 'Pixel waves merging into one line: far and near become one signal'),
        ('Vector', 'Pixel figure with one arrow through the noise: a leaning toward good'),
        ('Eyes', 'Pixel ring of eyes round one eye: your soul is your sight'),
        ('Codes', 'Both codes for day 9 glitch in; say them out loud, project them nearby, use them in mind speak'),
    ]},
))
