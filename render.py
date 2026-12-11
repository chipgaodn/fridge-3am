#!/usr/bin/env python3
"""Draw the make.fun entry image: "The Fridge at 3 A.M." (1024x1024 PNG).

The joke, in one picture: it is 3 a.m. inside a dark fridge. The big
chocolate cake in the middle has a huge bite taken out of it and is wearing
a tiny fake moustache, pretending nothing happened -- "wasn't me." The milk
carton stands guard at the left edge like a night-shift security guard,
shining a little flashlight beam at the cake. On the shelf below, the
leftover Tupperware containers hold a secret midnight meeting, one of them
standing on a butter tub, mid-speech ("shh!"). A small clock on the back
wall reads 3:00.

Everything is drawn by hand with Pillow. No web images, no downloads, no
external assets, no randomness -- every coordinate is fixed, so running
this script twice produces byte-identical output.

    python3 render.py        # writes entry.png next to this script
"""

import math
import os
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


# ---------------------------------------------------------------- palette
WALL_TOP = (13, 27, 46)       # dark navy fridge interior, top
WALL_BOT = (24, 44, 66)       # slightly lighter toward the floor
GLOW = (255, 214, 138)        # warm fridge-bulb light
SHELF = (148, 168, 188)       # shelf edge
SHELF_DARK = (96, 114, 134)
CAKE = (92, 51, 23)           # chocolate cake body
CAKE_DARK = (70, 36, 15)
FROST = (146, 94, 43)         # frosting
CREAM = (245, 222, 179)       # plate / cake-board cream
MILK_WHITE = (240, 244, 248)
MILK_BLUE = (46, 110, 190)
INK = (24, 28, 36)            # outlines / text


def vgrad(size, top, bottom):
    """Vertical gradient, deterministic."""
    w, h = size
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return img


def rounded_rect(draw, box, radius, **kw):
    draw.rounded_rectangle(box, radius=radius, **kw)


def main():
    img = vgrad((W, H), WALL_TOP, WALL_BOT)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- warm glow from the fridge bulb at the top centre -----------------
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([180, -260, 844, 520], fill=GLOW + (110,))
    gd.ellipse([330, -160, 694, 330], fill=GLOW + (120,))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- fridge bulb fixture ----------------------------------------------
    d.rounded_rectangle([462, 16, 562, 52], radius=14, fill=(255, 236, 180, 255),
                        outline=(255, 250, 220, 255), width=3)
    d.line([462, 34, 562, 34], fill=(214, 164, 90, 255), width=3)

    # ---- clock on the back wall: 3:00 --------------------------------------
    cx, cy, r = 150, 168, 56
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(235, 238, 242, 255),
              outline=INK, width=5)
    for ang in range(0, 360, 30):  # hour ticks
        a = math.radians(ang)
        x1 = cx + (r - 10) * math.sin(a)
        y1 = cy - (r - 10) * math.cos(a)
        x2 = cx + (r - 4) * math.sin(a)
        y2 = cy - (r - 4) * math.cos(a)
        d.line([x1, y1, x2, y2], fill=INK, width=3)
    d.line([cx, cy, cx, cy - r + 16], fill=INK, width=6)   # minute hand -> 12
    d.line([cx, cy, cx + r - 16, cy], fill=INK, width=6)   # hour hand -> 3
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=INK)

    # ---- shelves ------------------------------------------------------------
    for sy in (620, 842):
        d.rectangle([0, sy, W, sy + 14], fill=SHELF)
        d.rectangle([0, sy + 14, W, sy + 18], fill=SHELF_DARK)
    # soft shadows under the shelves
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.rectangle([0, 638, W, 660], fill=(0, 0, 0, 90))
    sd.rectangle([0, 860, W, 882], fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    img.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- milk carton: night-shift security guard, left edge -----------------
    # body
    d.polygon([(78, 400), (198, 400), (222, 344), (54, 344)], fill=(214, 224, 234, 255),
              outline=INK)
    d.rectangle([78, 400, 198, 618], fill=MILK_WHITE, outline=INK, width=4)
    # cap
    d.rectangle([118, 318, 158, 346], fill=(200, 52, 52, 255), outline=INK, width=3)
    # label band + MILK
    d.rectangle([78, 470, 198, 540], fill=MILK_BLUE)
    d.text((138, 505), "MILK", font=font(30), fill=(255, 255, 255, 255),
           anchor="mm")
    # little guard badge star on the chest
    d.regular_polygon((138, 585, 14), 5, rotation=-90, fill=(255, 205, 60, 255),
                      outline=INK)
    # arm + flashlight pointing at the cake
    d.line([198, 500, 232, 486], fill=INK, width=10)
    d.rounded_rectangle([228, 470, 262, 500], radius=8, fill=(60, 66, 76, 255),
                        outline=INK, width=3)
    d.ellipse([258, 474, 268, 496], fill=(255, 240, 170, 255), outline=INK, width=2)

    # ---- flashlight beam (soft cone from the torch to the cake) -------------
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(262, 478), (262, 496), (430, 540), (430, 420)],
               fill=(255, 232, 150, 110))
    beam = beam.filter(ImageFilter.GaussianBlur(6))
    img.paste(beam, (0, 0), beam)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- the cake: big, central, bitten, moustached -------------------------
    cake = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cake)
    ccx, ccy, cr = 600, 452, 188
    # soft shadow on the plate
    cd.ellipse([ccx - 200, 596, ccx + 200, 640], fill=(0, 0, 0, 110))
    # plate
    cd.ellipse([ccx - 215, 592, ccx + 215, 648], fill=CREAM + (255,),
               outline=INK + (255,), width=4)
    # cake body
    cd.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=CAKE + (255,),
               outline=INK + (255,), width=5)
    # frosting cap with a wavy drip edge, clipped to the cake's round
    # silhouette so the top stays a clean dome, not a flat-topped block
    frost = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frost)
    top = ccy - cr
    wave = []
    for x in range(ccx - cr, ccx + cr + 1, 12):
        t = (x - (ccx - cr)) / (2 * cr)
        edge = top + 92 + 26 * math.sin(t * math.pi * 5.0)
        wave.append((x, edge))
    frost_poly = [(ccx - cr, top)] + wave + [(ccx + cr, top)]
    fd.polygon(frost_poly, fill=FROST + (255,))
    fd.line(wave, fill=CAKE_DARK + (255,), width=4)
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=255)
    # clip the frosting layer to the cake circle by intersecting alphas,
    # then paste using the frosting's own alpha so the cake body survives
    frost.putalpha(ImageChops.multiply(frost.split()[3], mask))
    cake.paste(frost, (0, 0), frost)
    cd = ImageDraw.Draw(cake)
    # cherry on top
    cd.ellipse([ccx - 22, top - 26, ccx + 22, top + 18], fill=(198, 32, 48, 255),
               outline=INK + (255,), width=3)
    cd.ellipse([ccx - 12, top - 18, ccx + 2, top - 4], fill=(255, 120, 130, 255))
    # face: two worried eyes + a tiny fake moustache
    for ex in (ccx - 62, ccx + 62):
        cd.ellipse([ex - 20, 420, ex + 20, 460], fill=(255, 255, 255, 255),
                   outline=INK + (255,), width=3)
        cd.ellipse([ex - 7, 436, ex + 7, 450], fill=INK + (255,))
    # moustache: two drooping handlebar wings meeting in the middle --
    # deliberately oversized so it reads as a fake moustache, not a smile
    cd.polygon([(ccx - 92, 484), (ccx, 496), (ccx - 4, 516), (ccx - 44, 514),
                (ccx - 82, 530), (ccx - 96, 508)], fill=(30, 20, 12, 255))
    cd.polygon([(ccx + 92, 484), (ccx, 496), (ccx + 4, 516), (ccx + 44, 514),
                (ccx + 82, 530), (ccx + 96, 508)], fill=(30, 20, 12, 255))
    # THE BITE: two overlapping circles erased from the cake's upper-right
    # silhouette, so a chunk of the outline is visibly missing and the dark
    # fridge wall shows through -- the cake really was eaten.
    cd.ellipse([706, 292, 846, 432], fill=(0, 0, 0, 0))
    cd.ellipse([748, 372, 838, 462], fill=(0, 0, 0, 0))
    # crumbs on the plate where the bite landed
    for (bx, by, br) in [(742, 606, 7), (768, 614, 5), (720, 618, 5), (788, 606, 6)]:
        cd.ellipse([bx - br, by - br, bx + br, by + br], fill=CAKE_DARK + (255,))
    img.paste(cake, (0, 0), cake)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- speech bubble: "wasn't me." ---------------------------------------
    # size the text to fit inside the bubble with padding, never overflowing
    bubble_text = "wasn't me."
    bx0, by0, bx1, by1 = 648, 96, 992, 216
    bsize = 52
    while font(bsize).getlength(bubble_text) > (bx1 - bx0) - 36 and bsize > 20:
        bsize -= 2
    d.polygon([(742, by1 - 6), (700, 300), (800, by1 - 6)], fill=(255, 255, 255, 255))
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=26, fill=(255, 255, 255, 255),
                        outline=INK, width=5)
    d.text(((bx0 + bx1) // 2, (by0 + by1) // 2), bubble_text,
           font=font(bsize), fill=INK, anchor="mm")

    # ---- midnight meeting: Tupperware circle on the lower shelf -------------
    tub_colors = [(214, 72, 72), (72, 160, 90), (66, 110, 210), (232, 140, 40),
                  (146, 96, 190)]
    tub_x = [330, 420, 700, 790, 640]
    for x, col in zip(tub_x, tub_colors):
        d.rounded_rectangle([x, 782, x + 66, 840], radius=10, fill=col + (255,),
                            outline=INK, width=3)
        d.rounded_rectangle([x - 4, 770, x + 70, 788], radius=8,
                            fill=(240, 240, 236, 255), outline=INK, width=3)
    # butter tub in the middle + one container standing on it, mid-speech
    d.rounded_rectangle([520, 800, 620, 840], radius=10, fill=(255, 205, 60, 255),
                        outline=INK, width=3)
    d.text((570, 822), "BUTTER", font=font(17), fill=INK, anchor="mm")
    d.rounded_rectangle([532, 736, 608, 798], radius=10, fill=(66, 110, 210, 255),
                        outline=INK, width=3)
    d.rounded_rectangle([528, 724, 612, 742], radius=8, fill=(240, 240, 236, 255),
                        outline=INK, width=3)
    # tiny arms thrown up mid-speech
    d.line([536, 760, 516, 736], fill=INK, width=5)
    d.line([604, 760, 624, 736], fill=INK, width=5)
    # tiny speech bubble: "shh!"
    d.polygon([(566, 700), (556, 722), (586, 700)], fill=(255, 255, 255, 255))
    d.rounded_rectangle([516, 656, 632, 702], radius=16, fill=(255, 255, 255, 255),
                        outline=INK, width=4)
    d.text((574, 679), "shh!", font=font(30), fill=INK, anchor="mm")

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
