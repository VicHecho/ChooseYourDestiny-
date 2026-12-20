#!/usr/bin/env python3
"""A Strange World · trailer v1 · vork scenes for the real shots · 2026-12-20

Writes one vork scene file per 3D cut of the trailer (36 of them) into scenes/, plus scenes/index.json.
The set is the proven Crossroads pilot set (built by ../pilot-crossroads-20261211/gen_crossroads_20261211.py);
the people are the real rigged characters with their walk and run clips, and baked standing poses.
Two small "void" sets stand in where a set is not built yet: a warm one for the Informant (her porch) and a
green one for the Narrator.

Every cut has the same id and the same length as in the storyboard (make_storyboard_20261220.py), so a rendered
cut drops straight into its place: python3 make_storyboard_20261220.py ... --renders renders

Usage:  python3 gen_trailer_scenes_20261220.py [OUT_DIR]        (default: scenes)
First test on the Mac mini (Dec 20, 4:07 AM ET, vork 0.9.0): the 19 scenes without a standing figure rendered and were
framed as meant; the 17 with one failed to load (fixed in bake_stand_20261220.py). Second test (5:10 AM ET): all 36 render;
the Informant and the Narrator were too dark, so their two empty sets got more light (not yet re-tested). Always run the test pass
(render_trailer_mac_20261220.sh test) and look at the stills before the long render.
"""
import json, math, os, runpy, shutil, sys, copy

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'scenes')
os.makedirs(OUT, exist_ok=True)
FPS = 24
BAR = 240.0 / 85.0
bar = lambda b, s=0: b * BAR + s * BAR / 16                      # time of sixteenth-note step s in bar b of the score
PI = math.pi

# ------------------------------------------------------------------ the Crossroads set, taken from the pilot generator as is
_argv = sys.argv; sys.argv = ['gen_crossroads', os.path.join(OUT, '_pilot')]
pilot = runpy.run_path(os.path.join(HERE, '..', 'pilot-crossroads-20261211', 'gen_crossroads_20261211.py'), run_name='pilot')
sys.argv = _argv
shutil.rmtree(os.path.join(OUT, '_pilot'), ignore_errors=True)
XR_NODES = [n for n in pilot['N'] if not n['name'].startswith('fig_') and n['type'] != 'camera']      # no stand-in figure, no pilot cameras
XR_MATS = pilot['M']
FLICKER = [t for t in pilot['scene']['animation'][0]['tracks'] if t['path'] == ['nodes', 'lantern_light', 'energy']][0]['keys']
L = [2.6, 1.43, 4.0]                                             # the lantern
F = [0.2, 0.0, -0.6]                                             # where the Man stands, at the crossing
SIGN = [-2.1, 2.1, -2.2]                                         # the signpost boards


def void(floor, key_pos, key_col, key_energy, rim_col, rim_energy, fog_col, front=0.0, fog=0.02):
    mats = {'floor': {'inputs': {'base_color': floor, 'specular_roughness': 0.7}}}
    nodes = [{'type': 'mesh', 'name': 'floor', 'geometry': {'std': 'grid', 'size': [80, 80], 'segments': [1, 1]}, 'materials': ['floor'], 'translation': [0, 0, 0]},
             {'type': 'light', 'name': 'key', 'shape': 'point', 'translation': key_pos, 'energy': key_energy, 'radius': 0.25, 'color': key_col},
             {'type': 'light', 'name': 'rim', 'shape': 'sun', 'translation': [-6, 6, -14], 'target': [0, 1.2, -3], 'energy': rim_energy, 'angle': 0.03, 'color': rim_col},
             {'type': 'light', 'name': 'sky', 'shape': 'environment', 'energy': 0.006, 'color': fog_col,
              'medium': {'program': 'std/height_fog', 'inputs': {'density': fog, 'falloff': 1.2, 'base_height': 0.0, 'color': fog_col, 'anisotropy': 0.5}}}]
    if front:                                                    # a soft light from the camera side, so a face walking toward us is not a silhouette
        nodes.append({'type': 'light', 'name': 'front', 'shape': 'sun', 'translation': [3, 5, 9], 'target': [0, 1.2, -4], 'energy': front, 'angle': 0.06, 'color': key_col})
    return nodes, mats


WARM = void([0.05, 0.035, 0.025], [1.3, 2.2, 1.9], [1.0, 0.62, 0.30], 240, [1.0, 0.7, 0.4], 0.10, [0.9, 0.6, 0.35], front=0.2, fog=0.008)   # second Mac test: she was too dark
GREEN = void([0.01, 0.014, 0.011], [2.5, 3.0, 3.5], [0.7, 0.85, 1.0], 25, [0.2, 1.0, 0.4], 0.30, [0.25, 0.9, 0.45], front=0.9, fog=0.004)   # second Mac test: still a silhouette, so more front light, less fog
SETS = {'xr': (XR_NODES, XR_MATS), 'warm': WARM, 'green': GREEN}

CHAR = {'seeker': 'SW-P02', 'man': 'SW-P01', 'elder': 'SW-P03', 'host': 'SW-H01'}
USED = set()


def who(name, mode, pos, yaw=0.0, to=None):
    """mode: 'stand' (baked pose, arms lowered), 'walk' or 'run' (the rigged file with its clip, looping). to = where they get to by the end."""
    tag = CHAR[name]; f = '%s-%s-%s.glb' % (tag, mode, '20261220' if mode == 'stand' else '20261212'); USED.add((tag, f))
    return {'name': name, 'file': f, 'pos': list(pos), 'to': list(to) if to else None, 'yaw': yaw, 'clip': mode != 'stand'}


INDEX = []


def scene(cid, t0, t1, set_name, cam, target, lens, cast=(), cam_to=None, tracks=()):
    dur = round(t1 - t0, 4)
    nodes, mats = copy.deepcopy(SETS[set_name][0]), copy.deepcopy(SETS[set_name][1])
    tr = [dict(t) for t in tracks]; layers = []
    if set_name == 'xr' and not any(t['path'] == ['nodes', 'lantern_light', 'energy'] for t in tr):
        tr.append({'path': ['nodes', 'lantern_light', 'energy'], 'keys': [k for k in FLICKER if k[0] <= dur + 0.26]})
    for c in cast:
        nodes.append({'type': 'asset', 'name': c['name'], 'file': c['file'], 'translation': c['pos'], 'rotation': {'euler': [0, c['yaw'], 0]}})
        if c['to']:
            tr.append({'path': ['nodes', c['name'], 'translation'], 'keys': [[0, c['pos']], [dur, c['to']]]})
        if c['clip']:
            layers.append({'clip': {'target': c['name'], 'index': 0}, 'loop': True})
    nodes.append({'type': 'camera', 'name': 'cam', 'translation': list(cam), 'target': list(target), 'material': {'program': 'std/camera', 'inputs': {'lens': lens, 'use_dof': False}}})
    if cam_to:
        tr.append({'path': ['nodes', 'cam', 'translation'], 'interpolation': 'CUBICSPLINE', 'keys': [[0, list(cam)], [dur, list(cam_to)]]})
    sc = {'version': 2, 'render': {'resolution': [1920, 1080], 'fps': FPS, 'duration': dur, 'camera': 'cam'}, 'materials': mats, 'nodes': nodes,
          'animation': ([{'tracks': tr}] if tr else []) + layers}
    json.dump(sc, open(os.path.join(OUT, cid + '.json'), 'w'), indent=1)
    INDEX.append({'id': cid, 'start': round(t0, 3), 'end': round(t1, 3), 'seconds': dur, 'frames': max(1, round(dur * FPS)), 'mid': round(dur / 2, 3), 'set': set_name, 'cast': [c['name'] for c in cast]})


WALK, RUN = 1.25, 3.3                                            # metres per second
MAN_AT_F = who('man', 'stand', F)
# 1 · cold open: three flash frames on the three toms
scene('01b', bar(0, 8), bar(0, 12), 'xr', (1.75, 1.50, 5.7), L, 60)
scene('01c', bar(0, 12), bar(0, 14), 'xr', (-0.9, 1.0, 0.6), SIGN, 35)
scene('01d', bar(0, 14), bar(1), 'xr', (0.2, 1.72, 1.0), (0.2, 1.90, -0.6), 75, [MAN_AT_F])
# 2 · the place
scene('02', bar(1), bar(3), 'xr', (0.4, 1.55, 26), (0, 1.3, -2), 32, cam_to=(0.3, 1.5, 19.5))
# 3 · details
scene('03a', bar(3), bar(4, 4), 'xr', (1.3, 1.52, 6.6), L, 55, cam_to=(1.6, 1.50, 6.0))
scene('03b', bar(4, 4), bar(4, 12), 'xr', (-0.5, 1.25, 2.4), SIGN, 40, cam_to=(-0.6, 1.25, 2.0))
scene('03c', bar(4, 12), bar(4, 14), 'xr', (1.5, 0.8, 7), (6, 5, -6), 28)                       # toward the dead oak (aim is a guess: check the still)
scene('03d', bar(4, 14), bar(5), 'xr', (1.2, 0.9, 12), (2.6, 0.8, 8.5), 50)
# 4 · the Seeker
d = bar(6, 4) - bar(5)
scene('04a', bar(5), bar(6, 4), 'xr', (0.9, 1.1, 21.5), (0.3, 1.0, 8), 40, [who('seeker', 'walk', (0.3, 0, 16), PI, to=(0.3, 0, 16 - WALK * d))], cam_to=(0.85, 1.15, 20))
d = bar(7) - bar(6, 4)
scene('04b', bar(6, 4), bar(7), 'xr', (0.55, 1.45, 6.2), (0.3, 1.4, 10), 50, [who('seeker', 'walk', (0.3, 0, 11), PI, to=(0.3, 0, 11 - WALK * d))])
# 5 · the Informant (her porch is not built: warm void)
ELDER = who('elder', 'stand', (0, 0, 0), 0.35)
scene('05a', bar(7), bar(8, 4), 'warm', (0, 1.15, 4.3), (0, 0.95, 0), 45, [ELDER], cam_to=(0, 1.15, 3.9))
scene('05b', bar(8, 4), bar(9), 'warm', (0.28, 1.42, 1.6), (0, 1.40, 0), 70, [ELDER], cam_to=(0.25, 1.42, 1.4))
# 7 · the figure appears: the same move twice, without and with the Man; the edit cross-fades between them
for cid, cast in (('07a', []), ('07b', [MAN_AT_F])):
    scene(cid, bar(12), bar(15, 8), 'xr', (0.4, 1.5, 17), (0.2, 1.3, -0.6), 35, cast, cam_to=(0.3, 1.45, 9.5))
# 8 · four toms: closer each time
scene('08a', bar(15, 8), bar(15, 12), 'xr', (0.2, 1.3, 5.4), (0.2, 1.1, -0.6), 40, [MAN_AT_F])
scene('08b', bar(15, 12), bar(15, 14), 'xr', (0.2, 1.5, 2.3), (0.2, 1.55, -0.6), 50, [MAN_AT_F])
scene('08c', bar(15, 14), bar(15, 15), 'xr', (0.2, 1.72, 1.0), (0.2, 1.90, -0.6), 75, [MAN_AT_F])
# 9 · the Narrator walks out of the dark (green void)
d = bar(18) - bar(16)
scene('09', bar(16), bar(18), 'green', (0, 1.45, 1.6), (0, 1.3, -9), 40, [who('host', 'walk', (0, 0, -9), 0.0, to=(0, 0, -9 + WALK * d))])
# 10 · face to face
scene('10', bar(18), bar(20), 'xr', (0, 1.35, 7.6), (0, 1.2, 0.2), 40, [who('seeker', 'stand', (-1.1, 0, 0.2), PI / 2), who('man', 'stand', (1.1, 0, 0.2), -PI / 2)], cam_to=(0, 1.35, 6.8))
# 11 · the Man walks at the camera, seen from low down
d = bar(22) - bar(20)
scene('11', bar(20), bar(22), 'xr', (0.5, 0.45, 8.6), (0.2, 1.5, 0), 35, [who('man', 'walk', (0.2, 0, -1.2), 0.0, to=(0.2, 0, -1.2 + WALK * d))])
# 12 · running, cut with the Informant
d = bar(22, 12) - bar(22)
scene('12a', bar(22), bar(22, 12), 'xr', (-2.0, 1.2, 3.5), (-2.0, 1.0, 0), 35, [who('seeker', 'run', (-5.5, 0, 0), PI / 2, to=(-5.5 + RUN * d, 0, 0))])   # camera inside the fence line
scene('12b', bar(22, 12), bar(23), 'warm', (0.25, 1.42, 1.4), (0, 1.40, 0), 70, [ELDER])
d = bar(23, 4) - bar(23)
scene('12c', bar(23), bar(23, 4), 'xr', (0.5, 1.3, 5), (0.3, 1.3, -2), 50, [who('seeker', 'run', (0.3, 0, -2), 0.0, to=(0.3, 0, -2 + RUN * d))])
scene('12d', bar(23, 4), bar(23, 10), 'warm', (0.18, 1.43, 1.05), (0, 1.42, 0), 85, [ELDER])
d = bar(23, 12) - bar(23, 10)
scene('12e', bar(23, 10), bar(23, 12), 'xr', (-0.2, 0.25, 4.2), (-0.4, 0.35, 2), 60, [who('seeker', 'run', (-1.0, 0, 2), PI / 2, to=(-1.0 + RUN * d, 0, 2))])
scene('12f', bar(23, 12), bar(23, 14), 'xr', (0.6, 1.2, 18), (0.3, 1.0, 8), 40, [who('seeker', 'run', (0.3, 0, 14), PI, to=(0.3, 0, 14 - RUN * d))])
scene('12g', bar(23, 14), bar(24), 'xr', (0.4, 1.2, 14), (0, 0.8, 0), 40)
# 13 · montage (13a, the guitar, has no model yet and stays a drawing)
d = bar(26) - bar(25)
scene('13b', bar(25), bar(26), 'xr', (1.85, 1.48, 5.5), L, 60, cam_to=(1.95, 1.47, 5.3), tracks=[{'path': ['nodes', 'lantern_light', 'energy'], 'keys': [[0, 30], [d, 150]]}])
SEEKER_FACE = who('seeker', 'stand', (0.3, 0, 6), PI)
scene('13c', bar(26), bar(27), 'xr', (0.42, 1.66, 4.85), (0.3, 1.64, 6), 85, [SEEKER_FACE], cam_to=(0.40, 1.66, 5.0))
scene('13d', bar(27), bar(28), 'xr', (0.2, 1.86, 0.8), (0.2, 1.88, -0.6), 75, [MAN_AT_F], cam_to=(0.2, 1.56, 0.8))
# 14 · the bargain
scene('14', bar(28), bar(31, 8), 'xr', (0, 1.4, 5.2), (0, 1.3, 0.2), 45, [who('seeker', 'stand', (-0.9, 0, 0.2), PI / 2), who('man', 'stand', (0.9, 0, 0.2), -PI / 2)], cam_to=(0, 1.4, 3.6))
# 15 · four faces
scene('15a', bar(31, 8), bar(31, 12), 'xr', (0.41, 1.66, 4.95), (0.3, 1.64, 6), 85, [SEEKER_FACE])
scene('15b', bar(31, 12), bar(31, 14), 'warm', (0.18, 1.43, 1.05), (0, 1.42, 0), 85, [ELDER])
scene('15c', bar(31, 14), bar(31, 15), 'xr', (0.2, 1.72, 1.0), (0.2, 1.90, -0.6), 75, [MAN_AT_F])
scene('15d', bar(31, 15), bar(32), 'green', (0.15, 1.72, 1.1), (0, 1.70, 0), 80, [who('host', 'stand', (0, 0, 0), 0.0)])
# 18 · out: the lantern dies
scene('18', 112.0, 120.0, 'xr', (1.4, 1.52, 6.4), L, 55, tracks=[{'path': ['nodes', 'lantern_light', 'energy'], 'keys': [[0, 45], [0.6, 45], [5.0, 0], [8.0, 0]]}])

for tag, f in sorted(USED):                                      # the model files sit next to the scene files
    shutil.copy(os.path.join(HERE, '..', 'characters', tag, f), os.path.join(OUT, f))        # always a fresh copy, so a fixed model is never missed
json.dump(INDEX, open(os.path.join(OUT, 'index.json'), 'w'), indent=1)
print('wrote %d scenes to %s: %d frames in all (%.1f s of 3D), %d model files' % (len(INDEX), OUT, sum(i['frames'] for i in INDEX), sum(i['seconds'] for i in INDEX), len(USED)))
