"""Mall World loop v2, ALL VIDEO (2026-12-20). Vic, 1:23 AM: "the videos might be the finished version of my slides
and we may only need to pair bumps and audio and post production to finish."
Every slide is one of Vic's videos (no stills). 31 bumps + 31 videos, 5 s each, strict alternation = 310 s loop.
Vic, 1:44 AM: series title MALLWORLD, episode Amenti; dowsing and cobra king stay in (cobra king = an avatar of Ananta).
Dowsing (clip33) is a near-white room, so it gets a dim lavender grade (DIMWHITE). clip34 is its repeat take.
Repeats left out: clip02 (= clip01 take b), clip15 (= clip09 take b), clip21/22 (same room as clip18, sign text garbles).
Daylight desert clips get a dusk grade (NIGHT) plus low luma for sleep.
Uses the v1 builder's cards, grades and encoder (mall_world_loop_20261220.py).
Dec 20, 7:10 AM: every bump carries the neon angel (top) and the Choose Your Destiny glow logo (bottom).
Usage: python3 mall_world_loop_v2_videos_20261220.py <workdir> <bed-330s.m4a> <out.mp4> [--sheet]
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mall_world_loop_20261220 as M

NIGHT = ('colorbalance=rs=-0.12:gs=-0.10:bs=0.10:rm=-0.12:gm=-0.12:bm=0.06:rh=-0.10:gh=-0.10:bh=0.0,'
         'eq=saturation=0.8:gamma=0.82')
# Fake AI 'signatures' sit in the bottom-right corner of the cineplex/festival/library/Ma'at series (seen in clips 29, 30,
# 32, 35). A 91% crop anchored near top-left keeps x,y < 92.5% so the corner never shows; applied to that whole series.
SIG = 'crop=iw*0.91:ih*0.91:iw*0.015:ih*0.015'
DIMWHITE = SIG + (',colorbalance=rs=-0.06:gs=-0.14:bs=0.06:rm=-0.10:gm=-0.16:bm=0.04:rh=-0.12:gh=-0.20:bh=-0.04,'
                  'eq=saturation=0.9:gamma=0.72')
C = lambda n, d: f'mall-world-vic-clip{n}-{d}-20261220.mp4'

# (bump text, clip, wanted in-point s, luma scale, prefilter)
ORDER = [
 # the crossing: desert at dusk
 ("MALLWORLD|AMENTI|full moon in cancer",            C('01', 'hand-up-cliff-a'), 0, 0.62, NIGHT),
 ("the longest nights|the brightest moon",     C('06', 'lightning-runners-valley'), 0, 0.90, ''),
 ("I move fast|I move free",                   C('07', 'speed-run-dunes'), 0, 0.58, NIGHT),
 ("my body rests|my spirit runs",              C('05', 'run-desert-b'), 0, 0.58, NIGHT),
 ("joy is how I travel",                       C('04', 'parkour-desert-a'), 0, 0.58, NIGHT),
 ("everyone here|has a gift",                  C('08', 'caped-speedsters-road'), 0, 0.62, NIGHT),
 ("a hand reaches down|I take it",             C('11', 'hand-up-egypt-outlet-mall'), 2.5, 0.60, NIGHT),
 ("the doors stay open|after hours",           C('03', 'arrival-white-complex'), 2.5, 0.60, NIGHT),
 # inside the mall
 ("YOU ARE HERE",                              C('10', 'grand-stair-tag'), 1.5, 0.74, ''),
 ("I follow my guide|I am never lost",         C('09', 'escher-stairs-chase-portrait'), 2.5, 0.86, 'crop=1396:785:0:349'),
 ("lost & found|everyone I love",              C('37', 'hologram-plaza-portal-reunion'), 4.9, 0.80, ''),
 # telepath wing
 ("I rise out of my body|light and easy",      C('18', 'levitation-telepath-chamber'), 4.9, 0.70, ''),
 ("my psychic senses|open wider every night",  C('17', 'orb-room-telepaths'), 4.5, 0.80, ''),
 ("I see clearly|I hear clearly|I know",       C('19', 'light-whips-telepath-chamber'), 2.5, 0.70, ''),
 ("my inner compass|always points home",       C('33', 'dowsing-white-room'), 2.5, 0.42, DIMWHITE),
 # library
 ("the library never closes",                  C('39', 'library-gate'), 2.5, 0.86, ''),
 ("I download what I need|I remember it when I wake", C('40', 'library-moon-goddess'), 2.5, 0.84, ''),
 # cineplex
 ("now showing|my next chapter",               C('25', 'cineplex-exterior-push'), 0.5, 0.86, ''),
 ("my ticket is already paid",                 C('26', 'cineplex-lobby-walk'), 1.0, 0.82, ''),
 ("I watch my future|and I like it",           C('27', 'cineplex-theater-galaxy'), 0.5, 0.82, ''),
 ("I am the projector|I choose the film",      C('28', 'cineplex-projection-booth'), 2.0, 0.80, ''),
 ("the gods shop here too",                    C('29', 'cineplex-popcorn-lion'), 3.5, 0.84, ''),
 ("refill|divine energy|always free",          C('30', 'cineplex-popcorn-concession'), 1.0, 0.80, ''),
 # arena
 ("player two|has entered the lobby",          C('13', 'spiral-stairs-laser-tag'), 1.5, 0.86, ''),
 ("I play to win|I play for fun",              C('14', 'temple-stairs-laser-tag'), 1.5, 0.84, ''),
 # festival
 ("the ancestors celebrate|with me",           C('36', 'festival-giants'), 2.0, 0.78, ''),
 ("every night|a new world",                   C('38', 'crystal-canyon-fireworks'), 2.0, 0.74, ''),
 ("both gates are open tonight",               C('35', 'festival-dragon-fireworks'), 0.5, 0.74, ''),
 # hall of judgment
 ("my heart is light|as a feather",            C('42', 'hall-of-maat-portal'), 2.5, 0.90, ''),
 ("Hermes holds the map|Anubis holds the lantern", C('43', 'hall-of-maat-anubis'), 2.5, 0.90, ''),
 ("I rest on Ananta|the endless one",           C('41', 'cobra-king'), 2.5, 0.86, ''),
 # the way home
 ("I come back to my body|rested and whole",   C('32', 'drive-in-double-decker'), 0.5, 0.84, ''),
 ("see you at the mall",                       C('31', 'drive-in-obelisk'), 4.9, 0.82, ''),
]
assert len(ORDER) == 33


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


BRAND = os.path.join(HERE, "..", "..", "subliminals", "mall-world-cancer-fullmoon-20261223", "brand")


def brand_marks(angel_h=230, logo_w=290, angel_dim=0.72):
    """Vic, Dec 20: the angel and the glow logo (sword + flower) on every bump, in this project's own versions
    (mallworld_brand_20261220.py). The angel is dimmed for sleep; the logo is as bright as the words."""
    from PIL import Image
    import numpy as np
    an = Image.open(os.path.join(BRAND, "mallworld-angel-neon-20261220.png")).convert("RGBA")
    an = an.resize((round(an.width * angel_h / an.height), angel_h), Image.LANCZOS)
    a = np.asarray(an).astype(np.float32); a[..., :3] *= angel_dim
    an = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    lg = Image.open(os.path.join(BRAND, "mallworld-cyd-glow-logo-20261220.png")).convert("RGBA")
    lg = lg.resize((logo_w, round(lg.height * logo_w / lg.width)), Image.LANCZOS)
    return an, lg


if __name__ == '__main__':
    work = sys.argv[1]
    M.DECO_TOP, M.DECO_BOTTOM = brand_marks()
    M.FLANK = True   # Vic, 7:28 AM: a sword to the left and a flower to the right of the text on every bump
    rows = []
    for b, clip, ss, y, pre in ORDER:
        p = f'{work}/clips/{clip}'
        assert os.path.exists(p), p
        ss = max(0.0, min(ss, dur(p) - M.SEG - 0.06))   # always 5 full seconds of picture
        if not pre and int(clip[19:21]) >= 25: pre = SIG
        rows.append((b, 'clip', clip, ss, y, pre))
    M.ORDER = rows
    M.main()
