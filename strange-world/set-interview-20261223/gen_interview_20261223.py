#!/usr/bin/env python3
"""A Strange World · the interview room · 2026-12-23      [DESIGN], from Vic's direction of Dec 23

A dim wood-panel wall, a brown, red and orange sofa, a table with a lamp. One room for every informant:
  silhouette   when the book does not describe the person. The lights skip them completely, so they are a true black shape
  visible      when the book does describe them. They lean forward into the lamplight

  python3 gen_interview_20261223.py [OUT_DIR]      (default: scene)      needs numpy, scipy, Pillow and setkit_20261223.py

The figure is a STAND-IN: the River Woman (SW-P03) seated by seat_character_20261223.py. She is not Julia. Put Julia's own
shape in before the silhouette is used with her words. Put elder-lean.glb and elder-still.glb in OUT_DIR.
Units are metres. The panelled wall is at z = 0, the room is toward +z, +x is right as the camera sees it.
"""
import json, math, os, sys
import numpy as np
from PIL import Image
import setkit_20261223 as K
from setkit_20261223 import Model, board, box, tube, cushion, lathe, wood, cloth, field, write_glb

OUT = sys.argv[1] if len(sys.argv) > 1 else 'scene'
os.makedirs(OUT, exist_ok=True); K.seed(1975); R = K.R; X, Y, Z = np.eye(3); M = Model()
FPS, DUR = 24, 8

# ---------------------------------------------------------------- the wall: dark panelling with uneven grooves, a rail and a baseboard
x = -3.2
while x < 3.2:
    w = float(R.choice([0.075, 0.10, 0.15, 0.20])); board(M, 'panel', (x + w / 2, 1.32, -0.006), 2.66, w - 0.005, 0.012, Y, X, Z, segs=2, uvscale=(1.9, 1.0)); x += w
box(M, 'shell', (0, 1.32, -0.03), (6.6, 2.8, 0.02)); board(M, 'trim', (0, 0.06, 0.012), 6.4, 0.12, 0.022, X, Y, Z, segs=1); board(M, 'trim', (0, 2.62, 0.02), 6.4, 0.07, 0.04, X, Y, Z, segs=1)
box(M, 'carpet', (0, -0.01, 2.2), (6.6, 0.02, 4.6), uv=0.5)

# ---------------------------------------------------------------- the sofa
SX, SW, SZ, SEAT = -0.10, 1.80, 0.58, 0.43
cushion(M, 'sofa', (SX, 0.20, SZ - 0.06), (SW + 0.16, 0.24, 0.72), r=0.04, puff=0.004)
for k in (-1, 0, 1): cushion(M, 'sofa', (SX + k * SW / 3, SEAT - 0.075, SZ), (SW / 3 - 0.006, 0.17, 0.66), r=0.05, puff=0.028, wob=0.005)
for k in (-1, 0, 1): cushion(M, 'sofa', (SX + k * SW / 3, 0.67, SZ - 0.30), (SW / 3 - 0.006, 0.45, 0.18), r=0.07, puff=0.035, wob=0.007, tilt=-11)
cushion(M, 'sofa', (SX, 0.53, 0.14), (SW + 0.10, 0.68, 0.16), r=0.06, puff=0.008, tilt=-4)
for s in (-1, 1): cushion(M, 'sofa', (SX + s * (SW / 2 + 0.10), 0.36, SZ - 0.05), (0.18, 0.48, 0.76), r=0.075, puff=0.014)
for s in (-1, 1):
    for z in (SZ - 0.32, SZ + 0.22): board(M, 'trim', (SX + s * (SW / 2 + 0.05), 0.045, z), 0.09, 0.05, 0.05, Y, X, Z, segs=1)
cushion(M, 'pillow', (SX - 0.66, 0.64, SZ - 0.10), (0.42, 0.40, 0.13), r=0.05, puff=0.05, tilt=-20)

# ---------------------------------------------------------------- the table and the lamp
TX, TZ, TH = 1.32, 0.50, 0.56
for k in range(4): board(M, 'trim', (TX - 0.195 + 0.13 * k, TH - 0.014, TZ), 0.52, 0.128, 0.026, Z, X, Y, segs=1)
board(M, 'trim', (TX, 0.17, TZ), 0.46, 0.42, 0.018, Z, X, Y, segs=1)
for dx in (-0.23, 0.23):
    for dz in (-0.22, 0.22): board(M, 'trim', (TX + dx, TH / 2 - 0.01, TZ + dz), TH - 0.03, 0.04, 0.04, Y, X, Z, segs=1)
    board(M, 'trim', (TX + dx, TH - 0.06, TZ), 0.44, 0.07, 0.018, Z, Y, X, segs=1)
LX, LZ = TX + 0.03, TZ - 0.06
lathe(M, 'glaze', (LX, TH, LZ), [(0.0, 0.0), (0.075, 0.0), (0.08, 0.012), (0.05, 0.03), (0.055, 0.05), (0.098, 0.10), (0.112, 0.15), (0.10, 0.20), (0.062, 0.25), (0.032, 0.29), (0.026, 0.31), (0.034, 0.32), (0.0, 0.322)])
tube(M, 'brass', [(LX, TH + y, LZ) for y in (0.32, 0.36, 0.40)], [0.010, 0.010, 0.016], 14)
lathe(M, 'doily', (TX, TH + 0.001, TZ), [(0.0, 0.0015), (0.19, 0.0015), (0.20, 0.0)], 40)
lathe(M, 'glassware', (TX - 0.15, TH, TZ + 0.14), [(0.0, 0.004), (0.030, 0.004), (0.036, 0.11), (0.033, 0.11), (0.028, 0.012), (0.0, 0.012)], 32)
SHADE = [(0.215, 0.40), (0.200, 0.47), (0.175, 0.56), (0.140, 0.655)]                    # radius, height above the table

# ---------------------------------------------------------------- a framed landscape, painted in code
PX, PY = -0.98, 1.60
for (cx, cy, w, h) in ((0, 0.235, 0.74, 0.05), (0, -0.235, 0.74, 0.05), (-0.345, 0, 0.05, 0.42), (0.345, 0, 0.05, 0.42)): board(M, 'trim', (PX + cx, PY + cy, 0.030), max(w, h), min(w, h), 0.03, X if w > h else Y, Y if w > h else X, Z, segs=1)
M.add('picture', [(PX - .32, PY - .21, .02), (PX + .32, PY - .21, .02), (PX + .32, PY + .21, .02), (PX - .32, PY + .21, .02)], [Z] * 4, [(0, 1), (1, 1), (1, 0), (0, 0)], [0, 1, 2, 0, 2, 3])


# ---------------------------------------------------------------- cloth and paint
def plaid(name, n=1024):
    """Brown, rust, red and orange upholstery with thin cream lines, woven."""
    bands = [(0.00, 0.20, (0.17, 0.085, 0.045)), (0.20, 0.31, (0.46, 0.17, 0.045)), (0.31, 0.335, (0.62, 0.50, 0.33)), (0.335, 0.47, (0.36, 0.055, 0.035)), (0.47, 0.60, (0.17, 0.085, 0.045)), (0.60, 0.625, (0.62, 0.50, 0.33)), (0.625, 0.80, (0.58, 0.25, 0.05)), (0.80, 0.90, (0.36, 0.055, 0.035)), (0.90, 1.00, (0.13, 0.065, 0.035))]
    t = (np.arange(n) + .5) / n; line = np.zeros((n, 3))
    for a, b, c in bands: line[(t >= a) & (t < b)] = c
    u, v = np.meshgrid(np.arange(n), np.arange(n)); over = ((u // 3 + v // 3) % 2)[..., None]; c = np.where(over == 0, line[None, :, :] * np.ones((n, 1, 1)), line[:, None, :] * np.ones((1, n, 1)))
    c = 0.62 * c + 0.38 * 0.5 * (line[None] + line[:, None]); f = field(n, n, 60, 60, seed=61); g = field(n, n, 2, 2, seed=62); c = c * (1 + 0.07 * f + 0.10 * g)[..., None]
    h = 0.7 * np.sin(u * np.pi / 3) * np.sin(v * np.pi / 3) + 0.5 * g; gy, gx = np.roll(h, -1, 0) - np.roll(h, 1, 0), np.roll(h, -1, 1) - np.roll(h, 1, 1); l = np.sqrt((gx * .3) ** 2 + (gy * .3) ** 2 + 1)
    return name, dict(col=np.sqrt(np.clip(0.62 * c + 0.05 * c.mean(-1, keepdims=True), 0, 1)), mr=np.dstack([np.ones((n, n)), np.full((n, n), 0.93), np.zeros((n, n))]), nrm=np.stack([-gx * .3 / l, gy * .3 / l, 1 / l], -1) * .5 + .5)


def picture(n=512, m=336):
    y, x = np.mgrid[0:m, 0:n]; v = y / m; sky = np.stack([0.80 - 0.25 * v, 0.52 + 0.10 * v, 0.30 + 0.12 * v], -1); f = field(n, m, 60, 14, seed=71); sky += 0.05 * f[..., None]; c = sky
    for k, (base, amp, col) in enumerate(((0.55, 0.05, (0.36, 0.27, 0.25)), (0.66, 0.06, (0.27, 0.22, 0.14)), (0.80, 0.05, (0.15, 0.13, 0.07)))):
        ridge = base + amp * np.sin(x / n * (3 + 2 * k) + k * 1.7) + 0.015 * np.sin(x / 9 + k); w = np.clip((v - ridge) * 60, 0, 1)[..., None]; c = c * (1 - w) + np.array(col) * (1 + 0.12 * f[..., None]) * w
    c = c + 0.03 * field(n, m, 3, 3, seed=72)[..., None]; return dict(col=np.clip(c, 0, 1), mr=np.dstack([np.ones((m, n)), np.full((m, n), .55), np.zeros((m, n))]), nrm=np.dstack([np.full((m, n), .5), np.full((m, n), .5), np.ones((m, n))]))


cp = field(512, 512, 4, 4, seed=81); cq = field(512, 512, 90, 90, seed=82)
carpet = dict(col=np.clip(np.array([0.36, 0.23, 0.13])[None, None] * (1 + 0.28 * cp + 0.06 * cq)[..., None], 0, 1), mr=np.dstack([np.ones((512, 512)), np.ones((512, 512)), np.zeros((512, 512))]), nrm=np.dstack([.5 + .12 * np.roll(cp, 1, 1) - .12 * cp, .5 + .12 * np.roll(cp, 1, 0) - .12 * cp, np.full((512, 512), .95)]).clip(0, 1))
MATS = dict([wood('panel', (0.42, 0.25, 0.14), (0.15, 0.075, 0.04), 91, rough=(0.28, 0.50)), wood('trim', (0.31, 0.17, 0.09), (0.10, 0.05, 0.03), 92, rough=(0.25, 0.45)), plaid('sofa'), cloth('pillow', (0.55, 0.23, 0.07), 95)])
MATS.update(picture=picture(), carpet=carpet, shell=dict(tint=(0.01, 0.008, 0.006), rough=1.0), glaze=dict(tint=(0.30, 0.085, 0.022), rough=0.16), brass=dict(tint=(0.55, 0.36, 0.14), rough=0.3, metal=1.0), doily=dict(tint=(0.55, 0.50, 0.40), rough=0.95, double=True), glassware=dict(tint=(0.30, 0.30, 0.28), rough=0.05)); MATS['panel']['bump'] = 0.7
tri = write_glb(os.path.join(OUT, 'room.glb'), M, MATS)

# ---------------------------------------------------------------- vork scenes
SEATX = SX + 0.47; SITZ = 0.60                                                         # where the person sits
LIGHTS = dict(silhouette=dict(bulb=24.0, wash=9.0, key=0.0), visible=dict(bulb=20.0, wash=2.5, key=11.0)); EXPOSURE = -0.55


def scene(name, look, fig, cam, aim, lens, cam_to, size=(1920, 1080), yaw=0.22):
    L = LIGHTS[look]; dark = look == 'silhouette'; link = {'illuminates': ['room']} if dark else {}
    room = lambda d: dict(d, light_link_tags=['room'])
    N = [room({'type': 'asset', 'name': 'room', 'file': 'room.glb'}),
         room({'type': 'mesh', 'name': 'shade', 'geometry': {'std': 'revolve', 'profile': [[r, y] for r, y in SHADE], 'segments': 64}, 'materials': ['shade'], 'translation': [LX, TH, LZ]}),
         {'type': 'light', 'name': 'bulb', 'shape': 'point', 'translation': [LX, TH + 0.52, LZ], 'energy': L['bulb'], 'radius': 0.03, 'color': [1.0, 0.60, 0.28], **link},
         {'type': 'light', 'name': 'wash', 'shape': 'rectangle', 'translation': [-0.9 if dark else 0.2, 2.75, 1.5], 'target': [-0.15, 1.15, 0.0], 'size': 0.9, 'size_y': 0.4, 'spread': 1.5, 'energy': L['wash'], 'color': [1.0, 0.66, 0.38], **link},
         {'type': 'light', 'name': 'room_fill', 'shape': 'environment', 'energy': 0.006, 'color': [0.6, 0.55, 0.6], **link},
         {'type': 'asset', 'name': 'informant', 'file': fig, 'translation': [SEATX, 0, SITZ], 'rotation': {'euler': [0, yaw, 0]}, 'light_link_tags': ['person'], **({'materials': {'*': 'black'}} if dark else {})}]
    if dark: N.append({'type': 'light', 'name': 'edge', 'shape': 'point', 'translation': [SEATX + 0.62, 1.42, 0.10], 'energy': 16.0, 'radius': 0.06, 'color': [1.0, 0.60, 0.28], 'illuminates': ['person']})   # a thin line of lamplight down one side
    if L['key']: N.append({'type': 'light', 'name': 'key', 'shape': 'rectangle', 'translation': [1.55, 1.55, 1.75], 'target': [SEATX, 0.98, SITZ + 0.15], 'size': 0.5, 'spread': 1.2, 'energy': L['key'], 'color': [1.0, 0.76, 0.52]})
    N.append({'type': 'camera', 'name': 'cam', 'translation': list(cam), 'target': list(aim), 'material': {'program': 'std/camera', 'inputs': {'lens': lens, 'use_dof': False}}})
    mats = {'shade': {'inputs': {'base_color': [0.75, 0.55, 0.33], 'specular_weight': 0.0, 'geometry_thin_walled': True, 'subsurface_weight': 0.5, 'emission_color': [1.0, 0.50, 0.19], 'emission_luminance': 1.5}}, 'black': {'inputs': {'base_color': [0.002, 0.0015, 0.001], 'specular_weight': 0.22, 'specular_roughness': 0.45}}}
    json.dump({'version': 2, 'render': {'resolution': list(size), 'fps': FPS, 'duration': DUR, 'camera': 'cam'}, 'composition': {'view': {'program': 'std/agx', 'inputs': {'exposure': EXPOSURE}}}, 'materials': mats, 'nodes': N,
               'animation': [{'tracks': [{'path': ['nodes', 'cam', 'translation'], 'interpolation': 'CUBICSPLINE', 'keys': [[0, list(cam)], [DUR, list(cam_to)]]}]}, {'clip': {'target': 'informant', 'index': 0}}]}, open(os.path.join(OUT, name + '.json'), 'w'), indent=1)


scene('interview-silhouette', 'silhouette', 'elder-still.glb', (0.62, 1.10, 3.30), (0.74, 0.90, 0.4), 52, (0.57, 1.08, 3.00))
scene('interview-visible', 'visible', 'elder-lean.glb', (0.92, 1.14, 2.75), (0.72, 0.97, 0.5), 54, (0.84, 1.12, 2.45), yaw=0.30)
scene('interview-room', 'visible', 'elder-still.glb', (0.70, 1.35, 4.1), (0.22, 0.86, 0.2), 36, (0.64, 1.33, 3.9))
scene('interview-silhouette-tall', 'silhouette', 'elder-still.glb', (0.74, 1.08, 3.35), (0.80, 0.92, 0.4), 41, (0.72, 1.07, 3.1), (1080, 1920))
print('room triangles', tri, 'KB', os.path.getsize(os.path.join(OUT, 'room.glb')) // 1024)
