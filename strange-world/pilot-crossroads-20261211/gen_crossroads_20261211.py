"""Strange World pilot · "The Crossroads" (20261211)
A moonlit dirt crossroads in the rural South. A lantern hangs on a fence post.
Low ground mist. The camera creeps down the road; halfway through, a figure in a
wide-brim hat is standing where the roads cross. ~30 s, 16:9 (and a 9:16 camera).
Everything is built in code (no downloads). Usage: python3 gen_crossroads_20261211.py [out_dir]
"""
import json, math, os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else 'generated'
os.makedirs(OUT, exist_ok=True)
R = random.Random(11)
DUR, FPS = 30, 24

M = {  # materials
  'grass':  {'inputs': {'base_color': [0.035, 0.045, 0.03], 'specular_roughness': 0.9}},
  'dirt':   {'inputs': {'base_color': [0.11, 0.085, 0.06], 'specular_roughness': 0.95}},
  'wood':   {'inputs': {'base_color': [0.09, 0.07, 0.05], 'specular_roughness': 0.85}},
  'bark':   {'inputs': {'base_color': [0.05, 0.045, 0.04], 'specular_roughness': 0.9}},
  'iron':   {'inputs': {'base_color': [0.05, 0.05, 0.05], 'base_metalness': 1.0, 'specular_roughness': 0.45}},
  'flame':  {'inputs': {'base_color': [0, 0, 0], 'emission_color': [1.0, 0.55, 0.18], 'emission_luminance': 80}},
  'moon':   {'inputs': {'base_color': [0, 0, 0], 'emission_color': [0.85, 0.9, 1.0], 'emission_luminance': 30}},
  'cloth':  {'inputs': {'base_color': [0.02, 0.02, 0.022], 'specular_roughness': 0.8, 'geometry_opacity': 0.0}},
  'sign':   {'inputs': {'base_color': [0.16, 0.13, 0.09], 'specular_roughness': 0.9}},
}
N = []

def mesh(name, geo, mat, t=(0,0,0), rot=None, scale=None, **kw):
    n = {'type': 'mesh', 'name': name, 'geometry': geo, 'materials': [mat], 'translation': list(t)}
    if rot is not None: n['rotation'] = {'euler': list(rot)}
    if scale is not None: n['scale'] = list(scale)
    n.update(kw); N.append(n); return n

# --- ground and the two roads (cross at the origin; main road runs along Z toward the camera)
mesh('ground', {'std': 'grid', 'size': [240, 240], 'segments': [1, 1]}, 'grass')
mesh('road_ns', {'std': 'box', 'size': [3.2, 0.04, 200]}, 'dirt', (0, 0.0, 0))
mesh('road_ew', {'std': 'box', 'size': [200, 0.04, 3.2]}, 'dirt', (0, 0.001, 0))
# wheel ruts: two darker strips on the main road
for x in (-0.8, 0.8):
    mesh(f'rut_{x}', {'std': 'box', 'size': [0.35, 0.02, 200]}, 'bark', (x, 0.03, 0))

# --- split-rail fences along the near road, stopping short of the crossing
def fence(side, z0, z1, step=3.0):
    x = side * 2.6; z = z0; i = 0
    while z <= z1:
        lean = R.uniform(-0.05, 0.05)
        mesh(f'post_{side}_{i}', {'std': 'box', 'size': [0.14, 1.3, 0.14]}, 'wood', (x, 0.65, z), rot=(lean, 0, lean * 0.5))
        if z + step <= z1:
            for h in (0.55, 1.0):
                mesh(f'rail_{side}_{i}_{h}', {'std': 'box', 'size': [0.07, 0.1, step]}, 'wood', (x, h + R.uniform(-0.04, 0.04), z + step / 2))
        z += step; i += 1
fence(-1, 4, 40); fence(1, 4, 40)

# --- signpost at the far-left corner of the crossing
mesh('sign_post', {'std': 'box', 'size': [0.16, 2.6, 0.16]}, 'wood', (-2.4, 1.3, -2.4))
mesh('sign_a', {'std': 'box', 'size': [1.4, 0.26, 0.05]}, 'sign', (-1.85, 2.25, -2.4), rot=(0, 0.05, -0.04))
mesh('sign_b', {'std': 'box', 'size': [0.05, 0.26, 1.3]}, 'sign', (-2.4, 1.9, -1.9), rot=(0.03, 0, 0))

# --- dead oak behind the crossing (stylized: tapered swept limbs)
def limb(name, pts, r0, r1):
    n = len(pts); sc = [r0 + (r1 - r0) * i / (n - 1) for i in range(n)]
    prof = [[math.cos(a) * 1.0, math.sin(a) * 1.0] for a in [i * 2 * math.pi / 8 for i in range(8)]] ; prof.append(prof[0])
    mesh(name, {'std': 'sweep', 'profile': prof, 'path': pts, 'scale': sc, 'caps': True}, 'bark')
def grow(name, base, direction, length, radius, depth):
    pts = [base]; d = list(direction); p = list(base)
    for k in range(5):
        d = [d[0] + R.uniform(-0.25, 0.25), d[1] + R.uniform(-0.1, 0.15), d[2] + R.uniform(-0.25, 0.25)]
        l = math.sqrt(sum(c * c for c in d)); d = [c / l for c in d]
        p = [p[i] + d[i] * length / 5 for i in range(3)]; pts.append(list(p))
    limb(name, pts, radius, radius * 0.35)
    if depth > 0:
        for j in range(2 if depth < 2 else 3):
            k = R.randint(2, 4)
            nd = [d[0] + R.uniform(-1, 1), d[1] + R.uniform(0.1, 0.6), d[2] + R.uniform(-1, 1)]
            grow(f'{name}_{j}', pts[k], nd, length * 0.6, radius * 0.45, depth - 1)
grow('oak', [5.5, -0.2, -7.5], [0.05, 1, 0.02], 7.0, 0.42, 2)

# --- lantern hanging on the near-right fence post nearest the crossing
LX, LY, LZ = 2.6, 1.45, 4.0
mesh('lantern_cap', {'std': 'cone', 'radius': 0.11, 'height': 0.1}, 'iron', (LX, LY + 0.17, LZ))
mesh('lantern_base', {'std': 'cylinder', 'radius': 0.1, 'height': 0.03}, 'iron', (LX, LY - 0.13, LZ))
for a in range(4):
    ang = a * math.pi / 2 + math.pi / 4
    mesh(f'lantern_bar_{a}', {'std': 'box', 'size': [0.015, 0.28, 0.015]}, 'iron', (LX + 0.085 * math.cos(ang), LY, LZ + 0.085 * math.sin(ang)))
mesh('lantern_flame', {'std': 'sphere', 'radius': 0.035, 'segments': 12, 'rings': 8}, 'flame', (LX, LY - 0.02, LZ), scale=(1, 1.6, 1))
N.append({'type': 'light', 'name': 'lantern_light', 'shape': 'point', 'translation': [LX - 0.15, LY, LZ], 'energy': 45,
          'radius': 0.05, 'color': [1.0, 0.58, 0.22]})

# --- the figure: long coat, wide-brim hat, standing at the crossing (fades in 12-17 s)
FX, FZ = 0.2, -0.6
mesh('fig_coat', {'std': 'cone', 'radius': 0.42, 'height': 1.45}, 'cloth', (FX, 0.74, FZ))
mesh('fig_torso', {'std': 'capsule', 'radius': 0.2, 'height': 0.75}, 'cloth', (FX, 1.45, FZ))
mesh('fig_head', {'std': 'sphere', 'radius': 0.12}, 'cloth', (FX, 1.86, FZ))
mesh('fig_brim', {'std': 'cylinder', 'radius': 0.32, 'height': 0.02}, 'cloth', (FX, 1.93, FZ))
mesh('fig_crown', {'std': 'cylinder', 'radius': 0.14, 'height': 0.14}, 'cloth', (FX, 2.0, FZ))

# --- moon low in the sky beyond the crossing, and its light
mesh('moon_disc', {'std': 'sphere', 'radius': 4.5, 'segments': 32, 'rings': 16}, 'moon', (-30, 34, -160), visible_diffuse=False, visible_shadow=False)
N.append({'type': 'light', 'name': 'moonlight', 'shape': 'sun', 'translation': [-30, 34, -160], 'target': [0, 0, 0],
          'energy': 0.35, 'angle': 0.02, 'color': [0.62, 0.72, 1.0]})
# night sky + low ground mist
N.append({'type': 'light', 'name': 'sky', 'shape': 'environment', 'energy': 0.025, 'color': [0.25, 0.32, 0.55],
          'medium': {'program': 'std/height_fog', 'inputs': {'density': 0.03, 'falloff': 1.5, 'base_height': 0.0,
                     'color': [0.75, 0.8, 0.95], 'anisotropy': 0.55}}})

# --- cameras: 16:9 dolly down the road; 9:16 tighter on the crossing
N.append({'type': 'node', 'name': 'focus_pt', 'translation': [FX, 1.4, FZ]})
cam_mat = {'program': 'std/camera', 'inputs': {'lens': 32, 'use_dof': False}}
N.append({'type': 'camera', 'name': 'cam_wide', 'translation': [0.4, 1.55, 30], 'target': [0, 1.3, -2], 'material': cam_mat})
N.append({'type': 'camera', 'name': 'cam_tall', 'translation': [0.6, 1.5, 16], 'target': [0.1, 1.35, -1], 'material': {'program': 'std/camera', 'inputs': {'lens': 30, 'use_dof': False}}})

scene = {
  'version': 2,
  'render': {'resolution': [1920, 1080], 'fps': FPS, 'duration': DUR, 'camera': 'cam_wide'},
  'materials': M,
  'nodes': N,
  'animation': [{'tracks': [
    {'path': ['nodes', 'cam_wide', 'translation'], 'interpolation': 'CUBICSPLINE',
     'keys': [[0, [0.4, 1.55, 30]], [DUR, [0.25, 1.5, 9.5]]]},
    {'path': ['nodes', 'cam_tall', 'translation'], 'interpolation': 'CUBICSPLINE',
     'keys': [[0, [0.6, 1.5, 16]], [DUR, [0.4, 1.45, 6.5]]]},
    {'path': ['materials', 'cloth', 'inputs', 'geometry_opacity'],
     'keys': [[0, 0.0], [12, 0.0], [17, 1.0], [DUR, 1.0]]},
    {'path': ['nodes', 'lantern_light', 'energy'],
     'keys': [[t / 4, 45 * (0.85 + 0.3 * R.random())] for t in range(0, DUR * 4 + 1)]},
  ]}],
}
open(os.path.join(OUT, 'scene.json'), 'w').write(json.dumps(scene, indent=1))
tall = json.loads(json.dumps(scene)); tall['render']['resolution'] = [1080, 1920]; tall['render']['camera'] = 'cam_tall'
open(os.path.join(OUT, 'scene-9x16.json'), 'w').write(json.dumps(tall, indent=1))
print('wrote', OUT, len(N), 'nodes')
