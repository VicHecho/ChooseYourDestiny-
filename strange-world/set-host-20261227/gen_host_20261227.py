#!/usr/bin/env python3
"""The host walks out of the mist at the crossroads and talks to us.   2026-12-27
  python3 gen_host_20261227.py xr-set.json scene/          writes scene/host-arrives.json (16:9) and host-arrives-tall.json (9:16)
xr-set.json is the Crossroads set as trailer v1 uses it. The performance is inside SW-H01-arrives-20261227.glb (host_performance_20261227.py):
he walks 4.2 m and stops where the file is placed.
"""
import copy, json, math, os, sys
S = json.load(open(sys.argv[1])); OUT = sys.argv[2]; DUR = round(3 * 240 / 85, 4)
END = [0.35, 0.0, 4.55]; FACE = [END[0], 1.68, END[2] + 0.17]
MIST = 0.060                                                    # the set's own mist is 0.03


def write(name, res, cam, to, aim, lens):
    N = copy.deepcopy(S['nodes']); M = copy.deepcopy(S['mats'])
    for n in N:
        if n['name'] == 'sky': n['medium']['inputs'].update(density=MIST, falloff=0.9)
        if n['name'] == 'moonlight': n['energy'] = 0.55
    N.append({'type': 'asset', 'name': 'host', 'file': 'SW-H01-arrives-20261227.glb', 'translation': END, 'rotation': {'euler': [0, -0.04, 0]}})
    # his lights: a warm one like a second lantern, high on his right; the faint green that is his alone, close behind him so his body hides the lamp
    N.append({'type': 'light', 'name': 'host_key', 'shape': 'point', 'translation': [FACE[0] - 1.35, 2.15, FACE[2] + 1.55], 'energy': 330, 'radius': 0.22, 'color': [1.0, 0.72, 0.44]})
    N.append({'type': 'light', 'name': 'host_edge', 'shape': 'point', 'translation': [FACE[0] + 0.12, 1.42, FACE[2] - 1.15], 'energy': 20, 'radius': 0.2, 'color': [0.42, 1.0, 0.62]})
    N.append({'type': 'camera', 'name': 'cam', 'translation': cam, 'target': aim, 'material': {'program': 'std/camera', 'inputs': {'lens': lens, 'use_dof': False}}})
    fl = [k for k in S['flicker'] if k[0] <= DUR + 0.26]
    sc = {'version': 2, 'render': {'resolution': res, 'fps': 24, 'duration': DUR, 'camera': 'cam'}, 'materials': M, 'nodes': N,
          'animation': [{'tracks': [{'path': ['nodes', 'lantern_light', 'energy'], 'keys': fl}, {'path': ['nodes', 'cam', 'translation'], 'interpolation': 'CUBICSPLINE', 'keys': [[0, cam], [DUR, to]]}]},
                        {'clip': {'target': 'host', 'index': 0}, 'loop': False}]}
    json.dump(sc, open(os.path.join(OUT, name + '.json'), 'w'), indent=1)


write('host-arrives', [1920, 1080], [0.05, 1.42, 7.75], [0.12, 1.46, 7.20], [0.38, 1.38, 4.4], 40)
write('host-arrives-tall', [1080, 1920], [0.05, 1.42, 7.9], [0.12, 1.46, 7.35], [0.36, 1.30, 4.4], 30)
