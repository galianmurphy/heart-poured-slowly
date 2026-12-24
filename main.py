# Entry for make.fun "Shiba Barista Latte Art Sprint". One square
# picture, standard library only: a focused Shiba Inu in an apron
# and cap, pouring a milk pitcher into a ceramic cup so the latte
# art forms a heart. Writes /output/entry.png.
# Locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def span(y, x0, x1, c):
    x0 = max(0, int(x0)); x1 = min(W - 1, int(x1))
    if x1 < x0 or not (0 <= y < H):
        return
    i = (y * W + x0) * 3
    px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            span(y, cx - dx, cx + dx, c)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0), int(y1) + 1):
        span(y, x0, x1, c)


def tri(ax, ay, bx, by, cx, cy, c):
    lo = int(min(ay, by, cy)); hi = int(max(ay, by, cy))
    for y in range(lo, hi + 1):
        xs = []
        for (x1, y1, x2, y2) in ((ax, ay, bx, by), (bx, by, cx, cy), (cx, cy, ax, ay)):
            if y1 == y2:
                continue
            if min(y1, y2) <= y <= max(y1, y2):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        if len(xs) >= 2:
            span(y, min(xs), max(xs), c)


def line(x0, y0, x1, y1, w, c):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(steps + 1):
        t = i / steps
        ellipse(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w, w, c)


# cosy cafe: cream wall, teal tiles, hanging lamps
rect(0, 0, W, 660, (244, 228, 200))
rect(0, 660, W, H, (96, 64, 42))
for x in range(0, W, 86):
    rect(x, 470, x + 3, 660, (120, 168, 160))
rect(0, 470, W, 473, (120, 168, 160))
rect(0, 566, W, 569, (120, 168, 160))
rect(0, 463, W, 660, (150, 196, 186))
for x in range(0, W, 86):
    rect(x, 463, x + 3, 660, (120, 168, 160))
rect(0, 556, W, 559, (120, 168, 160))
for lx in (180, 512, 844):
    rect(lx - 3, 0, lx + 3, 96, (70, 56, 44))
    tri(lx - 62, 160, lx + 62, 160, lx, 88, (52, 92, 88))
    ellipse(lx, 168, 20, 14, (252, 214, 120))
# menu board with chalk cup doodles (no lettering)
rect(64, 196, 300, 420, (58, 66, 64))
rect(64, 196, 300, 210, (140, 96, 58))
for i, y in enumerate((252, 308, 364)):
    rect(96, y, 96 + 130 - i * 22, y + 9, (232, 238, 230))
    ellipse(252, y + 6, 20, 12, (232, 238, 230))
# shelf of cups, right
rect(724, 400, 972, 416, (140, 96, 58))
for cx in (770, 846, 922):
    rect(cx - 26, 356, cx + 26, 400, (250, 248, 242))
    ellipse(cx + 32, 378, 12, 14, (250, 248, 242))
    ellipse(cx + 32, 378, 6, 8, (244, 228, 200))

SHIBA = (222, 140, 70)
DARK = (186, 104, 48)
CREAM = (252, 240, 222)
# body behind the counter, apron on
ellipse(430, 700, 190, 210, SHIBA)
tri(330, 560, 530, 560, 580, 880, (64, 96, 120))
tri(330, 560, 280, 880, 580, 880, (64, 96, 120))
rect(330, 560, 530, 596, (52, 78, 100))
rect(392, 740, 468, 812, (52, 78, 100))
ellipse(430, 776, 22, 16, (240, 196, 84))
# head: pointy ears, cream cheeks, focused downward gaze
tri(300, 400, 330, 216, 420, 348, SHIBA)
tri(560, 400, 530, 216, 440, 348, SHIBA)
tri(326, 372, 342, 268, 396, 348, (244, 176, 168))
tri(534, 372, 518, 268, 464, 348, (244, 176, 168))
ellipse(430, 430, 168, 148, SHIBA)
ellipse(430, 492, 116, 88, CREAM)
ellipse(340, 452, 46, 40, CREAM)
ellipse(520, 452, 46, 40, CREAM)
# barista cap
ellipse(430, 300, 150, 62, (64, 96, 120))
rect(282, 292, 578, 322, (52, 78, 100))
ellipse(430, 262, 26, 16, (240, 196, 84))
# eyes looking down at the cup, brows of concentration
ellipse(362, 430, 17, 21, (38, 30, 26))
ellipse(498, 430, 17, 21, (38, 30, 26))
ellipse(368, 444, 6, 6, (255, 255, 255))
ellipse(504, 444, 6, 6, (255, 255, 255))
line(330, 394, 392, 406, 7, DARK)
line(530, 394, 468, 406, 7, DARK)
ellipse(430, 486, 26, 18, (44, 34, 32))
line(430, 504, 430, 520, 4, (140, 96, 64))
line(430, 520, 406, 530, 4, (140, 96, 64))
line(430, 520, 454, 530, 4, (140, 96, 64))
ellipse(322, 500, 26, 15, (244, 168, 150))
ellipse(538, 500, 26, 15, (244, 168, 150))

# counter
rect(0, 820, W, 856, (168, 116, 70))
rect(0, 856, W, H, (120, 80, 48))
for x in range(40, W, 170):
    rect(x, 880, x + 110, 986, (104, 68, 40))
# saucer and ceramic cup, centre-right
ellipse(700, 836, 150, 26, (236, 232, 224))
tri(596, 736, 804, 736, 764, 838, (250, 248, 242))
tri(596, 736, 636, 838, 764, 838, (250, 248, 242))
ellipse(700, 736, 104, 30, (250, 248, 242))
ellipse(700, 736, 88, 23, (146, 92, 52))
# latte-art heart in the crema
ellipse(676, 730, 24, 15, (252, 244, 226))
ellipse(724, 730, 24, 15, (252, 244, 226))
tri(654, 734, 746, 734, 700, 756, (252, 244, 226))
# cup handle
for a in range(-70, 75, 4):
    t = math.radians(a)
    ellipse(812 + 34 * math.cos(t), 786 + 42 * math.sin(t), 10, 10, (250, 248, 242))
# steam curls
for sx in (652, 706, 754):
    for i in range(22):
        t = i / 21
        ellipse(sx + 16 * math.sin(t * 5.2), 696 - 92 * t, 7, 10, (255, 255, 255))
# arm reaching over with the milk pitcher, tilted, pouring
line(540, 690, 668, 600, 34, SHIBA)
ellipse(676, 596, 34, 30, CREAM)
tri(640, 540, 736, 566, 700, 652, (196, 204, 212))
tri(640, 540, 612, 616, 700, 652, (170, 180, 190))
ellipse(688, 554, 52, 17, (226, 232, 238))
ellipse(688, 554, 40, 12, (252, 250, 244))
line(650, 568, 700, 722, 6, (252, 250, 244))   # the milk stream
# other paw steadying the saucer
line(330, 720, 560, 812, 32, SHIBA)
ellipse(572, 814, 36, 24, CREAM)
# coffee beans scattered on the counter
for (x, y) in ((150, 842), (210, 850), (880, 844), (940, 852), (500, 848)):
    ellipse(x, y, 17, 12, (92, 58, 36))
    line(x - 12, y, x + 12, y, 3, (64, 38, 22))

out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))


def chunk(tag, data):
    return (struct.pack('>I', len(data)) + tag + data
            + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))


png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
with open(os.path.join(out, 'entry.png'), 'wb') as f:
    f.write(png)
print(f'wrote entry.png {len(png)} bytes')
