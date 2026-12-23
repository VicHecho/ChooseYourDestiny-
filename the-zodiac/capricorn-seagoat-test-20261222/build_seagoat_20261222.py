# The Zodiac · Capricorn: sprite-stacked pixel sea-goat (test), 2026-12-22.
# Sculpts the goat-fish in voxels with ply2d's sprite-stacking helpers (VoxelVolume,
# MIT, github.com/danielwh2/ply2d) and writes a slice strip: ground slice on the left.
# Usage: python3 build_seagoat_20261222.py <ply2d skill scripts dir> <out dir>
import sys, math
from pathlib import Path
import numpy as np
sys.path.insert(0, sys.argv[1])
from articulate import VoxelVolume
from PIL import Image

OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
W = L = 88; H = 66
v = VoxelVolume(W, L, H)
CX, CY = 44, 44          # turntable centre
def P(x, y, z):          # creature coords (y forward) -> volume, centred on the turntable
    return (CX + x, CY + y - 38, z)

# Capricorn palette (from the Capricorn pixel wallpapers)
SLATE = (138, 150, 170); SLATE_D = (104, 114, 134); CREAM = (219, 217, 209); HORN_D = (170, 160, 140)
TEAL = (43, 170, 186); TEAL_D = (28, 124, 140); TEAL_L = (125, 200, 200); HOOF = (34, 30, 36)
STONE = (96, 104, 116); STONE_D = (70, 76, 88); SNOW = (232, 234, 238); WATER = (20, 92, 110); CREST = (110, 200, 205)
EYE = (232, 176, 64); RED = (168, 50, 60)

# --- base: a pool of dark water with a rocky summit rising out of it
zz, yy, xx = np.mgrid[0:H, 0:L, 0:W]
r = np.hypot(xx - CX + 0.5, yy - CY + 0.5)
pool = (zz <= 2) & (r <= 33)
v.occ[pool] = True; v.rgb[pool] = WATER
ang = np.arctan2(yy - CY, xx - CX)
crest = pool & (zz == 2) & ((((np.abs(r - 15.5) < 0.9) | (np.abs(r - 24) < 0.9)) & (np.sin(ang * 5 + r * 0.3) > -0.2)) | (r > 31.6))
v.rgb[crest] = CREST
rx, ry = P(0, 50, 0)[:2]
for i, (rr, h) in enumerate([(12, 5), (9, 10), (6.5, 14), (4.5, 16.5)]):
    v.ellipsoid(rx + (i % 2) * 0.6, ry - i * 0.8, 2, rr, rr * 0.9, h, STONE if i % 2 == 0 else STONE_D)
v.ellipsoid(rx, ry - 2.4, 17.5, 4.2, 3.8, 2.6, SNOW)
SUMMIT = 18.5

# --- goat half
v.ellipsoid(*P(0, 50, 33), 8.5, 12.5, 9.5, SLATE)              # chest and shoulders
v.ellipsoid(*P(0, 43, 31), 7.5, 9, 8.5, SLATE)                 # barrel
v.tapered_limb(P(0, 57, 37), P(0, 63, 47), 6.2, 4.6, SLATE)    # neck
v.ellipsoid(*P(0, 66, 49), 4.8, 6.2, 4.6, SLATE)               # skull
v.ellipsoid(*P(0, 71.5, 47), 3.2, 3.8, 3.1, SLATE_D)           # muzzle
v.tapered_limb(P(0, 71, 44), P(0, 70, 38.5), 1.6, 1.2, SLATE_D)  # beard
for s in (-1, 1):
    v.tapered_limb(P(3.6 * s, 63, 52), P(7.5 * s, 61.5, 51), 1.4, 1.1, SLATE_D)   # ears
    pts = [(2.4 * s, 64.5, 53), (3.4 * s, 61, 58), (4.4 * s, 56.5, 60), (5.2 * s, 52.5, 58.5), (5.2 * s, 51.5, 55), (4.6 * s, 53.5, 52.5)]
    rad = [2.2, 2.0, 1.8, 1.55, 1.35, 1.2]
    for k in range(len(pts) - 1):                                          # horns sweep back and curl
        v.tapered_limb(P(*pts[k]), P(*pts[k + 1]), rad[k], rad[k + 1], CREAM if k % 2 == 0 else HORN_D)
    ex, ey, ez = P(4.0 * s, 68.4, 50.2)
    v.box(ex - 0.4, ex + 0.4, ey - 0.6, ey + 0.4, ez - 0.4, ez + 0.4, EYE)   # eyes
# front legs: one folded under, one reaching for the summit
v.tapered_limb(P(-4, 55, 27), P(-4.5, 61, 21), 2.8, 2.2, SLATE)
v.tapered_limb(P(-4.5, 61, 21), P(-4.5, 56, 18.5), 2.1, 1.8, SLATE)
v.ellipsoid(*P(-4.5, 54.6, 18.5), 1.9, 1.6, 1.4, HOOF)
v.tapered_limb(P(4, 55, 27), P(4.5, 57, 21), 2.8, 2.3, SLATE)
v.tapered_limb(P(4.5, 57, 21), P(4.5, 55, SUMMIT + 1.5), 2.2, 1.9, SLATE)
v.ellipsoid(*P(4.5, 55, SUMMIT + 0.8), 2.0, 1.9, 1.3, HOOF)

# --- fish half: the tail curls down into the water and back up
path = [(0, 38, 30), (0, 31, 25), (0, 25, 18), (0, 19, 11), (0, 13.5, 8), (0, 8.5, 10), (0, 5.5, 16), (0, 5.5, 23), (0, 8.5, 29), (0, 13, 32)]
radii = [8.2, 7.4, 6.4, 5.5, 4.8, 4.2, 3.6, 3.0, 2.6, 2.2]
for k in range(len(path) - 1):
    v.tapered_limb(P(*path[k]), P(*path[k + 1]), radii[k], radii[k + 1], TEAL if k % 2 == 0 else TEAL_D)
# tail fin (two lobes) and a small dorsal ridge
end = P(0, 13, 32)
v.ellipsoid(end[0], end[1] + 3.5, end[2] + 4.5, 1.6, 4.8, 2.8, TEAL_L)
v.ellipsoid(end[0], end[1] + 5.0, end[2] - 1.0, 1.6, 4.4, 2.4, TEAL_L)
for k, (y, z) in enumerate([(36, 39.5), (31.5, 35), (27, 29)]):
    v.ellipsoid(*P(0, y, z), 1.3, 2.6, 2.2, TEAL_L)

v.shade_surface(warm_top=1.12, cool_shadow=0.74, z_ao_min=0.9)
vol = v.to_rgba_volume()                                    # [H, L, W, 4]
strip = np.concatenate([vol[z] for z in range(H)], axis=1)  # each slice L x W, ground first
Image.fromarray(strip, 'RGBA').save(OUT / 'capricorn-seagoat-slices-20261222.png')
np.save(OUT / 'capricorn-seagoat-vol-20261222.npy', vol)
print('slices', H, 'slice', W, 'x', L, 'voxels', int(v.occ.sum()))
