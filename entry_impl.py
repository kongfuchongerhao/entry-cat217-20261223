"""Cat Crime Scene: a wordless gag illustration rendered with Pillow.

A proud orange tabby sits bolt upright beside the flowerpot it plainly
knocked over: soil paw-prints lead straight to its raised, muddy paw,
blank evidence markers dot the scene, a leaf sits on its head like a
hat, and a slightly crooked halo sells the innocent act. No text.
"""
import math
import os
import random

from PIL import Image, ImageDraw

S = 2  # supersample, then downscale for smooth edges
W = H = 1024
rng = random.Random(217)

img = Image.new("RGB", (W * S, H * S), (238, 228, 205))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return [x * S for x in v]


def ell(box, **kw):
    d.ellipse(sc(box), **kw)


def poly(pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def line(pts, fill, width=4):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S,
           joint="curve")


def arc(box, a0, a1, fill, width=5):
    d.arc(sc(box), a0, a1, fill=fill, width=width * S)


def rrect(box, r, **kw):
    d.rounded_rectangle(sc(box), radius=r * S, **kw)


def blob(cx, cy, r, fill):
    pts = []
    for i in range(14):
        a = i / 14 * 2 * math.pi
        rr = r * rng.uniform(0.72, 1.12)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.62))
    poly(pts, fill=fill)


# ---------------------------------------------------------------- room
d.rectangle(sc([0, 0, 1024, 640]), fill=(222, 214, 186))          # wall
for x in range(0, 1024, 128):                                     # wallpaper stripes
    d.rectangle(sc([x, 0, x + 58, 640]), fill=(228, 220, 196))
d.rectangle(sc([0, 612, 1024, 648]), fill=(250, 246, 236))        # baseboard
d.rectangle(sc([0, 612, 1024, 620]), fill=(198, 188, 164))
d.rectangle(sc([0, 648, 1024, 1024]), fill=(176, 124, 82))        # floor
for i, y in enumerate(range(690, 1030, 62)):                      # planks
    line([(0, y), (1024, y)], (146, 98, 62), 4)
    for x in range((i * 190) % 420, 1024, 420):
        line([(x, y - 60), (x, y)], (146, 98, 62), 3)
# window light shaft
poly([(70, 60), (360, 60), (700, 900), (300, 900)], fill=(255, 244, 200, 52))

# crooked picture frame (also a victim) with a fish silhouette
poly([(96, 96), (330, 128), (306, 332), (74, 296)], fill=(120, 82, 52))
poly([(116, 120), (308, 146), (288, 308), (96, 278)], fill=(196, 222, 228))
poly([(150, 226), (212, 182), (272, 214), (214, 252)], fill=(238, 150, 84))
poly([(262, 214), (296, 188), (292, 240)], fill=(238, 150, 84))
ell([176, 208, 192, 224], fill=(50, 50, 60))
for i in range(4):
    arc([150 + i * 34, 150 + i * 4, 190 + i * 34, 196 + i * 4], 200, 340,
        (150, 190, 205), 4)

# rug
ell([70, 700, 970, 1006], fill=(168, 74, 70))
ell([104, 722, 936, 984], fill=(190, 96, 86))
ell([150, 748, 890, 958], fill=(214, 158, 120))
for x in range(190, 880, 72):
    poly([(x, 852), (x + 20, 830), (x + 40, 852), (x + 20, 874)],
         fill=(190, 96, 86, 160))

# ------------------------------------------------- overturned flowerpot
ell([96, 806, 470, 876], fill=(0, 0, 0, 55))                      # shadow
# pot body lying on its side, mouth facing the cat (right)
poly([(150, 686), (372, 660), (392, 812), (168, 838)], fill=(196, 104, 66))
poly([(150, 686), (372, 660), (380, 716), (158, 744)], fill=(214, 124, 80))
poly([(158, 744), (380, 716), (392, 812), (168, 838)], fill=(178, 90, 56))
for t in (0.22, 0.5, 0.78):                                       # pot bands
    x0, y0 = 150 + 222 * t, 686 - 26 * t
    line([(x0, y0), (x0 + 20, y0 + 152)], (160, 76, 46), 6)
line([(226, 712), (262, 752), (248, 792)], (120, 58, 38), 4)  # crack
line([(262, 752), (300, 760)], (120, 58, 38), 3)
ell([330, 648, 438, 824], fill=(226, 140, 92))                    # rim
ell([352, 670, 424, 802], fill=(74, 48, 32))                      # dark mouth
ell([366, 694, 416, 782], fill=(94, 62, 40))
# broken shard in front
poly([(452, 838), (540, 816), (566, 866), (486, 884)], fill=(204, 112, 70))
poly([(452, 838), (540, 816), (548, 842), (478, 858)], fill=(226, 140, 92))

# spilled soil: heap pouring from the mouth toward the cat
for cx, cy, r in [(420, 806, 66), (486, 830, 58), (552, 848, 46),
                  (452, 856, 52), (528, 876, 40), (612, 868, 30)]:
    blob(cx, cy, r, (92, 62, 40))
for _ in range(130):
    x, y = rng.gauss(500, 105), rng.gauss(846, 34)
    r = rng.uniform(3, 10)
    ell([x - r, y - r * 0.6, x + r, y + r * 0.6],
        fill=rng.choice([(70, 46, 30), (112, 78, 50), (128, 92, 60)]))

# uprooted plant sprawled out of the pot
line([(392, 730), (462, 702), (528, 720), (576, 696)], (74, 128, 66), 9)
line([(462, 702), (498, 652)], (74, 128, 66), 7)
line([(528, 720), (566, 672)], (74, 128, 66), 7)


def leaf(cx, cy, ang, size, fill=(92, 156, 76)):
    pts = []
    for t in [i / 12 for i in range(13)]:
        wdt = math.sin(t * math.pi) * size * 0.34
        pts.append((cx + math.cos(ang) * size * t - math.sin(ang) * wdt,
                    cy + math.sin(ang) * size * t + math.cos(ang) * wdt))
    for t in [i / 12 for i in range(12, -1, -1)]:
        wdt = math.sin(t * math.pi) * size * 0.34
        pts.append((cx + math.cos(ang) * size * t + math.sin(ang) * wdt,
                    cy + math.sin(ang) * size * t - math.cos(ang) * wdt))
    poly(pts, fill=fill)
    line([(cx, cy), (cx + math.cos(ang) * size, cy + math.sin(ang) * size)],
         (62, 116, 54), 3)


leaf(576, 696, -0.55, 88)
leaf(566, 672, -1.2, 78)
leaf(498, 652, -1.5, 82)
leaf(528, 720, 0.3, 72)
leaf(462, 702, -2.2, 66, (80, 140, 68))
leaf(452, 780, 2.7, 62, (80, 140, 68))                            # fallen leaf

# muddy paw-print trail: pot -> cat (the smoking gun)
def pawprint(cx, cy, ang, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(dx, dy):
        return (cx + (dx * ca - dy * sa) * s, cy + (dx * sa + dy * ca) * s)
    pts = [rot(dx, dy) for dx, dy in
           [(-16, 6), (-8, -8), (8, -8), (16, 6), (8, 16), (-8, 16)]]
    poly(pts, fill=(80, 54, 36, 215))
    for dx, dy in [(-20, -14), (-7, -20), (7, -20), (20, -14)]:
        x, y = rot(dx, dy)
        ell([x - 6 * s, y - 8 * s, x + 6 * s, y + 8 * s], fill=(80, 54, 36, 215))


pawprint(540, 906, 0.5)
pawprint(452, 880, 0.4, 0.95)
pawprint(330, 908, 0.55, 1.0)
pawprint(620, 928, 0.45, 0.9)

# blank yellow evidence markers (no numbers: wordless)
def marker(cx, cy, s=1.0):
    poly([(cx, cy - 58 * s), (cx + 40 * s, cy), (cx - 40 * s, cy)],
         fill=(250, 204, 52))
    poly([(cx, cy - 58 * s), (cx + 40 * s, cy), (cx + 8 * s, cy)],
         fill=(232, 178, 36))
    line([(cx, cy - 58 * s), (cx - 40 * s, cy)], (170, 128, 20), 3)


marker(438, 934)
marker(252, 884, 0.82)
marker(928, 908, 0.9)

# ------------------------------------------------------------------ cat
CX = 726
ell([CX - 232, 856, CX + 246, 944], fill=(0, 0, 0, 60))           # shadow
# tail curling around the right side, cream tip resting in front
tail = [(CX + 140, 790), (CX + 216, 838), (CX + 208, 904),
        (CX + 118, 936), (CX - 8, 938)]
line(tail, (210, 112, 48), 46)
line(tail, (244, 158, 80), 34)
for x, y in [(CX + 212, 872), (CX + 160, 922)]:
    line([(x - 16, y - 8), (x + 16, y + 10)], (196, 102, 44), 10)
ell([CX - 52, 914, CX + 26, 956], fill=(250, 238, 220))           # tail tip

# haunches + sitting body (pear, chest out, very proud)
ell([CX - 196, 668, CX - 30, 918], fill=(232, 138, 62))
ell([CX + 30, 668, CX + 196, 918], fill=(232, 138, 62))
poly([(CX - 148, 880), (CX - 128, 600), (CX - 70, 500), (CX + 70, 500),
      (CX + 128, 600), (CX + 148, 880)], fill=(244, 158, 80))
ell([CX - 150, 500, CX + 150, 892], fill=(244, 158, 80))
ell([CX - 88, 560, CX + 88, 880], fill=(252, 240, 222))           # cream chest
for yy in (668, 748):                                             # side stripes
    arc([CX - 176, yy - 40, CX - 84, yy + 40], 140, 220, (210, 112, 48), 10)
    arc([CX + 84, yy - 40, CX + 176, yy + 40], 320, 40, (210, 112, 48), 10)

# planted front leg (right) with clean paw
rrect([CX + 34, 690, CX + 96, 902], 30, fill=(244, 158, 80))
ell([CX + 22, 884, CX + 112, 930], fill=(252, 240, 222))
for dx in (48, 72):
    line([(CX + dx, 896), (CX + dx, 918)], (214, 170, 140), 4)

# raised front leg (left): paw held up, pads and soil on full display
line([(CX - 78, 716), (CX - 142, 588)], (210, 112, 48), 58)
line([(CX - 78, 716), (CX - 142, 588)], (244, 158, 80), 44)
ell([CX - 196, 512, CX - 104, 616], fill=(252, 240, 222))         # paw
ell([CX - 172, 560, CX - 128, 600], fill=(244, 150, 160))         # main pad
for dx, dy in [(-182, 528), (-158, 518), (-134, 522), (-116, 538)]:
    ell([CX + dx - 11, dy - 13, CX + dx + 11, dy + 13], fill=(244, 150, 160))
for _ in range(16):                                               # soil on paw
    x, y = CX - 150 + rng.uniform(-38, 38), 560 + rng.uniform(-42, 42)
    r = rng.uniform(3, 8)
    ell([x - r, y - r, x + r, y + r], fill=(92, 62, 40))

# head
HX, HY = CX, 384
poly([(HX - 158, HY - 74), (HX - 186, HY - 216), (HX - 52, HY - 140)],
     fill=(244, 158, 80))                                          # left ear
poly([(HX + 158, HY - 74), (HX + 186, HY - 216), (HX + 52, HY - 140)],
     fill=(244, 158, 80))                                          # right ear
poly([(HX - 146, HY - 96), (HX - 162, HY - 182), (HX - 78, HY - 128)],
     fill=(250, 190, 196))
poly([(HX + 146, HY - 96), (HX + 162, HY - 182), (HX + 78, HY - 128)],
     fill=(250, 190, 196))
ell([HX - 176, HY - 150, HX + 176, HY + 158], fill=(244, 158, 80))
ell([HX - 176, HY - 60, HX - 96, HY + 120], fill=(244, 158, 80))  # cheeks
ell([HX + 96, HY - 60, HX + 176, HY + 120], fill=(244, 158, 80))
# forehead + cheek stripes
for dx, ln in [(-58, 52), (0, 62), (58, 52)]:
    line([(HX + dx, HY - 146), (HX + dx, HY - 146 + ln)], (210, 112, 48), 13)
for sgn in (-1, 1):
    line([(HX + sgn * 168, HY + 6), (HX + sgn * 122, HY + 16)],
         (210, 112, 48), 10)
    line([(HX + sgn * 164, HY + 52), (HX + sgn * 120, HY + 54)],
         (210, 112, 48), 10)

# muzzle, nose, smug little mouth
ell([HX - 92, HY + 38, HX + 92, HY + 150], fill=(252, 240, 222))
poly([(HX - 22, HY + 62), (HX + 22, HY + 62), (HX, HY + 88)],
     fill=(238, 120, 140))
arc([HX - 52, HY + 76, HX + 2, HY + 122], 15, 120, (150, 84, 60), 6)
arc([HX - 2, HY + 76, HX + 58, HY + 118], 45, 150, (150, 84, 60), 6)
for sgn in (-1, 1):                                               # whiskers
    for dy, tilt in [(58, -16), (80, 0), (100, 18)]:
        line([(HX + sgn * 62, HY + dy),
              (HX + sgn * 218, HY + dy + tilt)], (255, 252, 244), 5)

# eyes: huge, half-lidded, gazing up and away from the scene of the crime
for sgn in (-1, 1):
    ex = HX + sgn * 78
    ell([ex - 46, HY - 52, ex + 46, HY + 44], fill=(255, 255, 252))
    ell([ex - 4, HY - 58, ex + 44, HY + 8], fill=(96, 168, 110))  # iris, looking away
    ell([ex + 12, HY - 50, ex + 32, HY + 2], fill=(36, 40, 44))   # pupil
    ell([ex + 16, HY - 46, ex + 28, HY - 32], fill=(255, 255, 255))
    poly([(ex - 48, HY - 56), (ex + 48, HY - 56), (ex + 48, HY - 34),
          (ex, HY - 22), (ex - 48, HY - 34)], fill=(244, 158, 80))  # heavy lid
    arc([ex - 50, HY - 66, ex + 50, HY + 30], 185, 355, (170, 92, 42), 6)
    arc([ex - 44, HY - 104, ex + 44, HY - 52], 200, 340,
        (190, 102, 48), 8)                                         # raised brow

# collar + bell
arc([HX - 118, HY + 96, HX + 118, HY + 196], 18, 162, (196, 62, 66), 24)
ell([HX - 24, HY + 168, HX + 24, HY + 216], fill=(250, 204, 72))
line([(HX - 20, HY + 198), (HX + 20, HY + 198)], (196, 148, 32), 5)
ell([HX - 6, HY + 202, HX + 6, HY + 214], fill=(150, 108, 24))

# incriminating leaf worn as a hat + crooked halo of innocence
leaf(HX - 96, HY - 150, -2.55, 104)
leaf(HX - 84, HY - 142, -0.65, 82, (104, 168, 84))
halo = Image.new("RGBA", (340 * S, 120 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([8 * S, 26 * S, 332 * S, 94 * S], outline=(250, 208, 72, 255),
           width=13 * S)
hd.ellipse([8 * S, 26 * S, 332 * S, 94 * S], outline=(255, 236, 160, 160),
           width=5 * S)
halo = halo.rotate(9, resample=Image.BICUBIC, expand=True)
img.paste(halo, ((HX - 170) * S, (HY - 292) * S), halo)

# foreground crime-scene tape (striped, no lettering)
tape = Image.new("RGBA", (1100 * S, 54 * S), (250, 204, 52, 255))
td = ImageDraw.Draw(tape)
for x in range(-60, 1160, 92):
    td.polygon([(x * S, 54 * S), ((x + 44) * S, 0), ((x + 84) * S, 0),
                ((x + 40) * S, 54 * S)], fill=(44, 44, 52, 255))
tape = tape.rotate(1.6, resample=Image.BICUBIC, expand=True)
img.paste(tape, (-30 * S, 962 * S), tape)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
img.resize((W, H), Image.LANCZOS).save(
    os.path.join(out_dir, "entry.png"), optimize=True)
print("wrote entry.png")
