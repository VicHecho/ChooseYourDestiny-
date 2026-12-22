#!/usr/bin/env python3
"""Strange World character cards (1080x1350, case-file style).

python3 make_character_cards_20261211.py            -> cards/<ID>-card-<date>.png for every character
Uses <ID>/<ID>-portrait-*.png (from the fal build stage) as the art when it exists;
otherwise draws a stand-in silhouette marked ART PENDING.
"""
import datetime, json, math, random, textwrap
from pathlib import Path
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
CAST = json.loads((HERE / "characters-20261211.json").read_text())
DATE = datetime.datetime.now().strftime("%Y%m%d")
W, H, ART_H = 1080, 1350, 880
BG = (11, 14, 22)
INK = (236, 230, 216)
DIM = (150, 150, 158)
RED = (178, 58, 46)
FONTS = "/usr/share/fonts/truetype"

def font(name, size):
    hits = list(Path("/usr/share/fonts").rglob(name))
    return ImageFont.truetype(str(hits[0]), size)

SERIF = lambda s: font("Cardo-Regular.ttf", s)
ITAL = lambda s: font("CrimsonText-Italic.ttf", s)
TYPE = lambda s: font("AnonymousPro-Regular.ttf", s)
TYPEB = lambda s: font("AnonymousPro-Bold.ttf", s)

def hex_rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

# ---------- stand-in art (cairo) ----------
def silhouette(ctx, cid):
    ctx.set_source_rgb(0.02, 0.025, 0.04)
    if cid == "SW-P01":           # tall man, long coat, wide hat
        ctx.save(); ctx.translate(540, 0)
        ctx.save(); ctx.scale(1, 0.22); ctx.arc(0, 330 / 0.22, 120, 0, 2 * math.pi); ctx.restore(); ctx.fill()
        ctx.rectangle(-55, 250, 110, 85); ctx.fill()
        ctx.arc(0, 375, 42, 0, 2 * math.pi); ctx.fill()
        ctx.move_to(-62, 410); ctx.line_to(62, 410); ctx.line_to(118, 760); ctx.line_to(-118, 760); ctx.close_path(); ctx.fill()
        for x in (-48, 22):
            ctx.rectangle(x, 750, 28, 130); ctx.fill()
        ctx.move_to(-66, 420); ctx.line_to(-96, 650); ctx.line_to(-78, 655); ctx.line_to(-52, 470); ctx.fill()
        ctx.move_to(66, 420); ctx.line_to(96, 650); ctx.line_to(78, 655); ctx.line_to(52, 470); ctx.fill()
        ctx.restore()
    elif cid == "SW-P02":         # young man holding a guitar at his side
        ctx.save(); ctx.translate(520, 0)
        ctx.arc(0, 360, 40, 0, 2 * math.pi); ctx.fill()
        ctx.rectangle(-55, 405, 110, 230); ctx.fill()
        ctx.rectangle(-50, 630, 42, 250); ctx.fill(); ctx.rectangle(8, 630, 42, 250); ctx.fill()
        ctx.move_to(-55, 415); ctx.line_to(-82, 610); ctx.line_to(-62, 614); ctx.line_to(-40, 470); ctx.fill()
        ctx.move_to(55, 415); ctx.line_to(95, 600); ctx.line_to(75, 606); ctx.line_to(42, 470); ctx.fill()
        ctx.save(); ctx.translate(120, 720); ctx.rotate(0.38)
        ctx.arc(0, 0, 52, 0, 2 * math.pi); ctx.fill(); ctx.arc(0, -70, 40, 0, 2 * math.pi); ctx.fill()
        ctx.rectangle(-9, -250, 18, 190); ctx.fill(); ctx.rectangle(-14, -285, 28, 40); ctx.fill()
        ctx.restore(); ctx.restore()
        ctx.set_source_rgba(1.0, 0.72, 0.35, 0.9); ctx.arc(436, 636, 11, 0, 2 * math.pi); ctx.fill()
    else:                          # elder in a rocking chair
        ctx.save(); ctx.translate(540, 0)
        ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-80, 860); ctx.curve_to(-20, 885, 80, 885, 170, 850); ctx.stroke()
        ctx.move_to(-60, 870); ctx.line_to(-90, 380); ctx.stroke(); ctx.move_to(120, 860); ctx.line_to(110, 690); ctx.stroke()
        ctx.move_to(-80, 690); ctx.line_to(130, 690); ctx.stroke()
        ctx.arc(-15, 450, 40, 0, 2 * math.pi); ctx.fill()
        ctx.arc(-20, 418, 34, math.pi, 2 * math.pi); ctx.fill()
        ctx.move_to(-70, 495); ctx.line_to(40, 495); ctx.line_to(70, 690); ctx.line_to(-80, 690); ctx.close_path(); ctx.fill()
        ctx.rectangle(-60, 660, 200, 50); ctx.fill()
        ctx.rectangle(100, 690, 40, 170); ctx.fill()
        ctx.set_line_width(8); ctx.move_to(150, 600); ctx.line_to(175, 870); ctx.stroke()
        ctx.restore()

def stand_in(cid):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, ART_H)
    ctx = cairo.Context(s)
    day = cid == "SW-P03"
    g = cairo.LinearGradient(0, 0, 0, ART_H)
    if day:
        g.add_color_stop_rgb(0, 0.32, 0.25, 0.20); g.add_color_stop_rgb(0.7, 0.55, 0.40, 0.26); g.add_color_stop_rgb(1, 0.20, 0.15, 0.11)
    else:
        g.add_color_stop_rgb(0, 0.03, 0.05, 0.10); g.add_color_stop_rgb(0.72, 0.10, 0.13, 0.19); g.add_color_stop_rgb(1, 0.05, 0.06, 0.09)
    ctx.set_source(g); ctx.paint()
    if not day:
        glow = cairo.RadialGradient(800, 200, 0, 800, 200, 260)
        glow.add_color_stop_rgba(0, 0.8, 0.85, 1, 0.25); glow.add_color_stop_rgba(1, 0.8, 0.85, 1, 0)
        ctx.set_source(glow); ctx.paint()
        ctx.set_source_rgb(0.92, 0.93, 0.96); ctx.arc(800, 200, 62, 0, 2 * math.pi); ctx.fill()
    else:
        ctx.set_source_rgba(0.12, 0.09, 0.07, 1); ctx.rectangle(0, 860, W, 20); ctx.fill()
        ctx.set_source_rgba(0.10, 0.07, 0.05, 0.35)
        for y in range(140, 700, 46):
            ctx.rectangle(0, y, W, 4); ctx.fill()
        glow = cairo.RadialGradient(860, 330, 0, 860, 330, 300)
        glow.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.35); glow.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
        ctx.set_source(glow); ctx.paint()
        ctx.set_source_rgba(0.12, 0.09, 0.07, 1); ctx.rectangle(0, 610, W, 16); ctx.fill()
    silhouette(ctx, cid)
    fog = cairo.LinearGradient(0, 700, 0, ART_H)
    fog.add_color_stop_rgba(0, 0.6, 0.65, 0.75, 0); fog.add_color_stop_rgba(1, 0.6, 0.65, 0.75, 0.18 if not day else 0.05)
    ctx.set_source(fog); ctx.paint()
    im = Image.frombuffer("RGBA", (W, ART_H), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    d = ImageDraw.Draw(im)
    d.text((56, 150), "ART PENDING · stand-in until fal", font=TYPE(20), fill=(200, 200, 205))
    return im

def cover(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (img.width - w) // 2, max(0, int((img.height - h) * 0.25))
    return img.crop((x, y, x + w, y + h))

# ---------- card ----------
def card(c):
    folder = HERE / c["id"]
    portraits = sorted(folder.glob(f"{c['id']}-portrait-*.png")) if folder.exists() else []
    art = cover(Image.open(portraits[-1]).convert("RGB"), W, ART_H) if portraits else stand_in(c["id"])
    im = Image.new("RGB", (W, H), BG)
    im.paste(art, (0, 0))
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for y in range(500, ART_H + 1):
        fd.line([(0, y), (W, y)], fill=int(255 * ((y - 500) / (ART_H - 500)) ** 1.6))
    fd.rectangle([0, ART_H, W, H], fill=255)
    for y in range(0, 150):
        fd.line([(0, y), (W, y)], fill=int(150 * (1 - y / 150)))
    im = Image.composite(Image.new("RGB", (W, H), BG), im, fade)
    d = ImageDraw.Draw(im)

    # header
    d.text((56, 52), "STRANGE WORLD", font=TYPEB(26), fill=INK)
    d.text((56, 86), "CHARACTER FILE", font=TYPE(20), fill=DIM)
    tag = c["id"]
    tw = d.textlength(tag, font=TYPEB(28))
    d.rectangle([W - 56 - tw - 28, 48, W - 56, 96], outline=RED, width=3)
    d.text((W - 56 - tw / 2 - 14, 72), tag, font=TYPEB(28), fill=RED, anchor="mm")
    d.text((W - 56, 112), f"FILE {c['ch_tag']}", font=TYPE(18), fill=DIM, anchor="ra")

    # name + role
    size = 84
    while d.textlength(c["name"], font=SERIF(size)) > W - 112 and size > 54:
        size -= 2
    d.text((56, 770), c["name"], font=SERIF(size), fill=INK, anchor="ls")
    d.text((58, 822), c["role"], font=ITAL(36), fill=(214, 200, 176), anchor="ls")
    d.line([(56, 862), (W - 56, 862)], fill=(70, 72, 84), width=2)

    # facts
    def fact(x, y, label, value, width):
        d.text((x, y), label, font=TYPEB(20), fill=DIM)
        lines = textwrap.wrap(value, width)
        for i, ln in enumerate(lines[:2]):
            d.text((x, y + 30 + i * 34), ln, font=TYPE(27), fill=INK)
    fact(56, 890, "ERA", c["era"], 28)
    fact(570, 890, "FIRST SEEN", c["first_seen"], 28)
    fact(56, 1000, "VOICE", c["voice"], 60)

    # aura
    aura = c["aura"]
    d.text((56, 1108), "AURA (LAYER 3)", font=TYPEB(20), fill=DIM)
    col = hex_rgb(aura["hex"])
    glow = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([30, 30, 90, 90], fill=col + (255,))
    glow = glow.filter(ImageFilter.GaussianBlur(10))
    im.paste(glow, (23, 1103), glow)
    d.ellipse([70, 1150, 96, 1176], fill=col)
    label = aura["name"] + ("  (proposed)" if aura.get("status") == "proposed" else "")
    d.text((116, 1163), label, font=TYPE(27), fill=INK, anchor="lm")

    # traits
    d.text((570, 1108), "TRAITS", font=TYPEB(20), fill=DIM)
    y = 1140
    for t in c["traits"]:
        d.text((570, y), "· " + t, font=TYPE(26), fill=INK)
        y += 34

    # footer
    d.line([(56, 1258), (W - 56, 1258)], fill=(70, 72, 84), width=1)
    for i, ln in enumerate(textwrap.wrap(CAST["source_credit"], 70)[:2]):
        d.text((56, 1274 + i * 24), ln, font=TYPE(18), fill=DIM)
    d.text((W - 56, 1300), "chooseyourdestiny.us", font=TYPEB(20), fill=INK, anchor="ra")

    # grain + vignette
    rnd = random.Random(c["id"])
    noise = Image.effect_noise((W // 2, H // 2), 28).resize((W, H)).convert("RGB")
    im = Image.blend(im, noise, 0.035)
    vig = Image.radial_gradient("L").resize((W, H)).point(lambda v: int(v * 0.55))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, vig)
    return im

def main():
    out = HERE / "cards"; out.mkdir(exist_ok=True)
    for c in CAST["characters"]:
        p = out / f"{c['id']}-card-{DATE}.png"
        card(c).save(p)
        print(p.relative_to(HERE))

if __name__ == "__main__":
    main()
