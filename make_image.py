#!/usr/bin/env python3
"""Draw the Tiny Robot Coffee Buddy artwork deterministically with PIL.

Draws at 4x supersampling then downscales to 1024x1024 for clean edges.
Writes entry.png next to this script. No randomness.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw

SS = 4
SIZE = 1024
W = SIZE * SS
OUT = Path(__file__).resolve().parent / "entry.png"

# warm cozy palette
OUTLINE = (92, 61, 46)
CREAM = (255, 248, 238)
BG_TOP = (255, 241, 220)
BG_BOT = (246, 195, 154)
GLOW = (255, 232, 165)
SWEATER = (242, 168, 92)
SWEATER_D = (224, 140, 70)
SCARF = (96, 172, 160)
SCARF_D = (74, 148, 138)
METAL = (214, 228, 224)
METAL_D = (168, 188, 182)
MUG = (255, 255, 255)
COFFEE = (110, 68, 41)
COFFEE_L = (150, 100, 62)
BLUSH = (255, 170, 165)
HEART = (232, 110, 110)
SHOE = (146, 90, 62)


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_heart(d, cx, cy, size, fill):
    """Simple heart centred at (cx, cy) in final-image units."""
    r = size * 0.32
    d.ellipse(box(cx - size * 0.5, cy - size * 0.42, cx, cy + size * 0.12), fill=fill)
    d.ellipse(box(cx, cy - size * 0.42, cx + size * 0.5, cy + size * 0.12), fill=fill)
    d.polygon(
        [(s(cx - size * 0.48), s(cy - size * 0.02)),
         (s(cx + size * 0.48), s(cy - size * 0.02)),
         (s(cx), s(cy + size * 0.55))],
        fill=fill,
    )


def wavy_steam(d, cx, top_y, height, amp, color, width):
    pts = []
    steps = 40
    for i in range(steps + 1):
        t = i / steps
        y = top_y + height * t
        x = cx + amp * math.sin(t * math.pi * 2.2)
        pts.append((s(x), s(y)))
    d.line(pts, fill=color, width=s(width), joint="curve")


def main():
    img = Image.new("RGB", (W, W), BG_TOP)
    d = ImageDraw.Draw(img, "RGBA")

    # background vertical gradient
    for y in range(W):
        t = y / (W - 1)
        d.line([(0, y), (W, y)], fill=lerp(BG_TOP, BG_BOT, t))

    # soft glow circle behind the robot (window light)
    d.ellipse(box(512 - 350, 430 - 350, 512 + 350, 430 + 350), fill=GLOW + (255,))
    d.ellipse(box(512 - 300, 430 - 300, 512 + 300, 430 + 300), fill=(255, 240, 195, 255))

    # string lights across the top (subtle, cozy cafe feel), kept clear of the antenna
    d.arc(box(-180, -430, 1204, 120), start=15, end=165, fill=OUTLINE + (140,), width=s(4))
    for lx, ly in [(110, 48), (285, 70), (739, 70), (914, 48)]:
        d.line([(s(lx), s(ly - 26)), (s(lx), s(ly))], fill=OUTLINE + (140,), width=s(4))
        d.ellipse(box(lx - 13, ly, lx + 13, ly + 26), fill=(255, 205, 110, 255),
                  outline=OUTLINE + (255,), width=s(3))

    # floor shadow
    d.ellipse(box(512 - 300, 845, 512 + 300, 915), fill=(180, 110, 70, 90))

    # ---- robot feet / shoes ----
    for fx in (408, 616):
        d.rounded_rectangle(box(fx - 62, 828, fx + 62, 882), radius=s(26),
                            fill=SHOE + (255,), outline=OUTLINE + (255,), width=s(7))

    # ---- body (cozy sweater) ----
    d.rounded_rectangle(box(512 - 185, 545, 512 + 185, 855), radius=s(70),
                        fill=SWEATER + (255,), outline=OUTLINE + (255,), width=s(9))
    # sweater ribbing lines
    for ry in (795, 822):
        d.line([(s(512 - 150), s(ry)), (s(512 + 150), s(ry))], fill=SWEATER_D + (255,), width=s(6))

    # ---- sweater cuffs peeking out behind the hands (arms implied, icon-clean) ----
    for cx in (512 - 138, 512 + 138):
        d.ellipse(box(cx - 36, 652, cx + 36, 724), fill=SWEATER_D + (255,),
                  outline=OUTLINE + (255,), width=s(7))

    # ---- head ----
    # ear knobs
    for ex in (512 - 222, 512 + 222):
        d.ellipse(box(ex - 34, 370, ex + 34, 438), fill=METAL + (255,),
                  outline=OUTLINE + (255,), width=s(7))
        d.ellipse(box(ex - 13, 391, ex + 13, 417), fill=METAL_D + (255,))
    # antenna (short, so its light sits below the string-lights wire)
    d.line([(s(512), s(215)), (s(512), s(172))], fill=OUTLINE + (255,), width=s(10))
    d.ellipse(box(512 - 24, 126, 512 + 24, 174), fill=(255, 205, 110, 255),
              outline=OUTLINE + (255,), width=s(7))
    # head shell (extra round for a soft, buddy-like silhouette)
    d.rounded_rectangle(box(512 - 218, 195, 512 + 218, 565), radius=s(120),
                        fill=CREAM + (255,), outline=OUTLINE + (255,), width=s(10))
    # face panel (soft screen)
    d.rounded_rectangle(box(512 - 168, 252, 512 + 168, 500), radius=s(85),
                        fill=(255, 241, 222, 255), outline=(232, 200, 165, 255), width=s(4))

    # bright open eyes with highlights (awake, friendly buddy)
    for ex in (512 - 78, 512 + 78):
        d.ellipse(box(ex - 26, 325, ex + 26, 392), fill=OUTLINE + (255,))
        d.ellipse(box(ex - 12, 338, ex + 8, 362), fill=(255, 255, 255, 255))
        d.ellipse(box(ex + 4, 366, ex + 16, 380), fill=(255, 255, 255, 220))
    # small happy smile
    d.arc(box(512 - 40, 392, 512 + 40, 448), start=15, end=165,
          fill=OUTLINE + (255,), width=s(11))
    # blush cheeks
    for bx in (512 - 125, 512 + 125):
        d.ellipse(box(bx - 36, 405, bx + 36, 445), fill=BLUSH + (200,))

    # ---- scarf band around the neck ----
    d.rounded_rectangle(box(512 - 150, 528, 512 + 150, 588), radius=s(28),
                        fill=SCARF + (255,), outline=OUTLINE + (255,), width=s(7))
    for fx in (512 - 90, 512 - 30, 512 + 30, 512 + 90):
        d.line([(s(fx), s(540)), (s(fx), s(576))], fill=SCARF_D + (255,), width=s(5))

    # ---- coffee mug held in front (two-handed cup; coffee top + steam sell it) ----
    # mug body
    d.rounded_rectangle(box(512 - 115, 615, 512 + 115, 775), radius=s(28),
                        fill=MUG + (255,), outline=OUTLINE + (255,), width=s(9))
    # coffee surface
    d.ellipse(box(512 - 100, 605, 512 + 100, 650), fill=COFFEE + (255,),
              outline=OUTLINE + (255,), width=s(6))
    d.ellipse(box(512 - 55, 614, 512 + 20, 640), fill=COFFEE_L + (255,))
    # heart on the mug
    draw_heart(d, 512, 700, 62, HEART + (255,))
    # hands gripping the mug sides
    for hx in (512 - 122, 512 + 122):
        d.ellipse(box(hx - 30, 665, hx + 30, 725), fill=METAL + (255,),
                  outline=OUTLINE + (255,), width=s(7))
    # steam curls above the mug
    wavy_steam(d, 512 - 45, 520, 70, 12, (255, 255, 255, 235), 9)
    wavy_steam(d, 512 + 45, 520, 70, 12, (255, 255, 255, 235), 9)
    wavy_steam(d, 512, 505, 80, 14, (255, 255, 255, 235), 9)

    # tiny sparkles
    for sx, sy in [(185, 300), (840, 320), (225, 520), (800, 540)]:
        d.line([(s(sx - 16), s(sy)), (s(sx + 16), s(sy))], fill=(255, 255, 255, 220), width=s(6))
        d.line([(s(sx), s(sy - 16)), (s(sx), s(sy + 16))], fill=(255, 255, 255, 220), width=s(6))

    final = img.resize((SIZE, SIZE), Image.LANCZOS)
    final.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} size={OUT.stat().st_size}")


if __name__ == "__main__":
    main()
