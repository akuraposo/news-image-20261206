#!/usr/bin/env python3
"""news-image-20261206 — entry C: 'The World in 13 Scenes'.

Draws a one-page newspaper front page for Sunday 6 December 2026:
a lead hero panel (Bitcoin crash) plus a gallery of 12 illustrated
scene panels, then a two-column list of 23 further stories.
36 stories, 10+ regions, 13 drawn illustrations, 1024x1024 PNG.

Deterministic: fixed palette, fixed geometry, no randomness, no
timestamps, no network. Runs twice -> byte-identical output.
If Pillow is unavailable, falls back to copying the bundled entry.png.
"""

import os
import shutil
import sys
from pathlib import Path

W, H = 1024, 1024

PAPER = (247, 243, 234)
INK = (20, 24, 31)
RED = (179, 32, 44)
RED_DK = (140, 22, 32)
NAVY = (16, 32, 56)
NAVY_LT = (28, 52, 88)
GOLD = (232, 178, 54)
WHITE = (255, 255, 255)
GREY = (90, 96, 106)
LINE = (200, 192, 176)

FONT_DIR = "/usr/share/fonts/truetype"


def find_font(name):
    for base in ("/usr/share/fonts/truetype/liberation",
                 "/usr/share/fonts/truetype/dejavu"):
        p = os.path.join(base, name)
        if os.path.exists(p):
            return p
    return name


BOLD = find_font("LiberationSans-Bold.ttf")
REG = find_font("LiberationSans-Regular.ttf")


# ---------------------------------------------------------------- scenes
def draw_bitcoin(d, x, y, w, h):
    """Lead art: red falling chart on dark navy, orange B coin."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    # gridlines
    for i in range(1, 4):
        gy = y + h * i // 4
        d.line([x + 8, gy, x + w - 8, gy], fill=(44, 70, 110), width=1)
    # falling line + area
    pts = [(x + 14, y + 18), (x + 70, y + 30), (x + 120, y + 26),
           (x + 170, y + 52), (x + 220, y + 48), (x + 270, y + 78),
           (x + 320, y + 92), (x + 370, y + 128), (x + w - 14, y + h - 16)]
    area = pts + [(x + w - 14, y + h - 6), (x + 14, y + h - 6)]
    d.polygon(area, fill=(179, 32, 44))
    d.line(pts, fill=(255, 92, 92), width=4, joint="curve")
    for px, py in pts[1:-1:2]:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=GOLD)
    # coin
    cx, cy, r = x + 66, y + h - 52, 34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
              outline=(255, 210, 120), width=3)
    d.text((cx, cy), "B", font=_font(44, True), fill=WHITE, anchor="mm")


def draw_fort_hood(d, x, y, w, h):
    """US flag + rifle silhouette."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 38, 66))
    for i in range(7):
        yy = y + h - 8 - i * 7
        if i % 2 == 0:
            d.rectangle([x, yy - 3, x + w, yy + 3], fill=(178, 34, 52))
    d.rectangle([x, y, x + w * 0.42, y + h * 0.52], fill=(24, 38, 66))
    for r in range(3):
        for c in range(4):
            sx = x + 12 + c * 26
            sy = y + 8 + r * 13
            d.polygon([(sx, sy - 4), (sx + 1.2, sy - 1.2), (sx + 4, sy),
                       (sx + 1.2, sy + 1.2), (sx, sy + 4), (sx - 1.2, sy + 1.2),
                       (sx - 4, sy), (sx - 1.2, sy - 1.2)], fill=WHITE)
    # rifle silhouette, held horizontal across the stripes
    rx, ry = x + w * 0.52, y + h * 0.58
    d.line([rx + 60, ry, rx + 138, ry], fill=(12, 14, 18), width=5)
    d.rectangle([rx, ry - 4, rx + 62, ry + 5], fill=(12, 14, 18))
    d.polygon([(rx, ry - 4), (rx - 26, ry - 12), (rx - 18, ry + 10),
               (rx + 4, ry + 8)], fill=(12, 14, 18))
    d.line([rx + 30, ry + 5, rx + 38, ry + 16], fill=(12, 14, 18), width=4)
    d.rectangle([rx + 138, ry - 2, rx + 148, ry + 2], fill=(12, 14, 18))


def draw_christmas_drone(d, x, y, w, h):
    """Christmas tree with a drone above it, night sky."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 34, 54))
    for i in range(28):
        sx = x + (i * 37) % w
        sy = y + (i * 23) % (h // 2)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 225, 235))
    cx = x + w // 2
    # tree tiers
    for k, (tw, ty0, ty1) in enumerate([(84, 16, 32), (108, 27, 45),
                                        (132, 38, 58)]):
        d.polygon([(cx, y + ty0), (cx - tw // 2, y + ty1),
                   (cx + tw // 2, y + ty1)], fill=(18, 110, 58))
    d.rectangle([cx - 7, y + h - 9, cx + 7, y + h - 2], fill=(120, 72, 32))
    # ornaments
    for ox, oy in [(-26, 30), (22, 32), (-36, 44), (32, 46), (-12, 42), (10, 52)]:
        d.ellipse([cx + ox - 3, y + oy - 3, cx + ox + 3, y + oy + 3],
                  fill=GOLD)
    d.polygon([(cx, y + 2), (cx + 3, y + 9), (cx, y + 15), (cx - 3, y + 9)],
              fill=GOLD)
    # drone top-right
    dx, dy = x + w - 48, y + 14
    d.rectangle([dx - 11, dy - 4, dx + 11, dy + 4], fill=(200, 205, 212))
    d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=RED)
    for sx in (-18, 18):
        d.ellipse([dx + sx - 8, dy - 8, dx + sx + 8, dy + 8],
                  outline=(200, 205, 212), width=2)
        d.line([dx + sx - 11, dy, dx + sx + 11, dy], fill=(200, 205, 212),
               width=2)
    d.line([dx - 11, dy, dx + 18, dy + 26], fill=(255, 210, 90), width=2)


def draw_gaza_flood(d, x, y, w, h):
    """Flooded tents, rain, grey-blue sky."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 82, 104))
    for i in range(14):
        rx = x + (i * 53) % w
        ry = y + 6 + (i * 11) % 20
        d.line([rx, ry, rx - 4, ry + 10], fill=(180, 200, 220), width=2)
    # tents half-submerged: steep triangles with a door slit
    for tx, tw, th, col in [(x + 12, 84, 30, (210, 200, 170)),
                            (x + 110, 100, 34, (190, 178, 148)),
                            (x + 224, 78, 28, (214, 204, 176))]:
        base = y + h - 18
        d.polygon([(tx, base), (tx + tw // 2, base - th),
                   (tx + tw, base)], fill=col,
                  outline=(120, 108, 84))
        d.polygon([(tx + tw // 2 - 5, base), (tx + tw // 2, base - 14),
                   (tx + tw // 2 + 5, base)], fill=(90, 80, 64))
    # water
    for wy, col in [(y + h - 18, (38, 110, 150)), (y + h - 10, (52, 132, 172))]:
        pts = []
        for i in range(13):
            px = x + i * (w // 12)
            py = wy + (4 if i % 2 else -2)
            pts.append((px, py))
        pts += [(x + w, y + h), (x, y + h)]
        d.polygon(pts, fill=col)


def draw_f16(d, x, y, w, h):
    """F-16 jet over the sea, orange blast below."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 150, 178))
    d.ellipse([x + w - 60, y + 8, x + w - 18, y + 30], fill=(235, 240, 245))
    d.ellipse([x + 20, y + 16, x + 52, y + 32], fill=(240, 244, 248))
    # sea
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(24, 68, 110))
    for i in range(5):
        wx = x + 10 + i * 62
        d.line([wx, y + h - 12, wx + 34, y + h - 12], fill=(120, 180, 220),
               width=2)
    # jet silhouette (side view, nose right)
    cx, cy = x + w // 2, y + h // 2 - 4
    d.polygon([(cx - 95, cy + 2), (cx - 40, cy - 4), (cx + 60, cy - 6),
               (cx + 105, cy), (cx + 60, cy + 6), (cx - 40, cy + 6)],
              fill=(70, 78, 88))
    d.polygon([(cx - 30, cy - 4), (cx + 6, cy - 26), (cx + 22, cy - 4)],
              fill=(70, 78, 88))
    d.polygon([(cx - 55, cy + 6), (cx - 20, cy + 26), (cx - 2, cy + 6)],
              fill=(58, 66, 76))
    d.polygon([(cx - 88, cy - 2), (cx - 70, cy - 14), (cx - 58, cy - 2)],
              fill=(58, 66, 76))
    # blast
    bx, by = x + w - 46, y + h - 30
    d.polygon([(bx, by - 18), (bx + 8, by - 4), (bx + 18, by - 8),
               (bx + 10, by + 2), (bx + 16, by + 10), (bx, by + 6),
               (bx - 14, by + 10), (bx - 8, by), (bx - 16, by - 8),
               (bx - 6, by - 4)], fill=(247, 147, 26))


def draw_tunnel_fire(d, x, y, w, h):
    """Tunnel arch with flames and a truck."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 36))
    d.rectangle([x, y, x + w, y + 10], fill=(52, 52, 60))
    # tunnel mouth
    d.pieslice([x + w * 0.18, y + 8, x + w * 0.82, y + h + 30], 180, 360,
               fill=(8, 8, 10))
    d.arc([x + w * 0.18, y + 8, x + w * 0.82, y + h + 30], 180, 360,
          fill=(120, 120, 130), width=4)
    # flames
    fx = x + w // 2
    for (fw, fh, col) in [(70, 52, (247, 90, 20)), (46, 36, (255, 170, 30)),
                          (24, 22, (255, 220, 90))]:
        d.polygon([(fx - fw // 2, y + h - 6), (fx - fw // 4, y + h - fh),
                   (fx, y + h - fh - 12), (fx + fw // 4, y + h - fh),
                   (fx + fw // 2, y + h - 6)], fill=col)
    # truck
    tx, ty = x + 18, y + h - 30
    d.rectangle([tx, ty, tx + 64, ty + 22], fill=(180, 40, 40))
    d.rectangle([tx + 64, ty + 8, tx + 88, ty + 22], fill=(200, 60, 50))
    d.ellipse([tx + 10, ty + 18, tx + 26, ty + 30], fill=(15, 15, 15))
    d.ellipse([tx + 66, ty + 18, tx + 82, ty + 30], fill=(15, 15, 15))
    # smoke
    for sx, sy, sr in [(x + w - 60, y + 16, 10), (x + w - 44, y + 10, 13),
                       (x + w - 78, y + 24, 8)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(110, 110, 116))


def draw_chess(d, x, y, w, h):
    """Chessboard with king and queen pieces."""
    d.rectangle([x, y, x + w, y + h], fill=(34, 46, 66))
    cell = 16
    bx, by = x + 12, y + 2
    for r in range(4):
        for c in range(4):
            col = (232, 222, 200) if (r + c) % 2 == 0 else (60, 74, 96)
            d.rectangle([bx + c * cell, by + r * cell,
                         bx + (c + 1) * cell, by + (r + 1) * cell],
                        fill=col)
    # king (white) and queen (black) standing right of the board
    kx, ky = x + 130, y + h - 4
    d.polygon([(kx - 17, ky), (kx - 10, ky - 26), (kx + 10, ky - 26),
               (kx + 17, ky)], fill=(245, 240, 228))
    d.ellipse([kx - 13, ky - 36, kx + 13, ky - 14], fill=(245, 240, 228))
    d.rectangle([kx - 2, ky - 46, kx + 2, ky - 34], fill=(245, 240, 228))
    d.rectangle([kx - 8, ky - 41, kx + 8, ky - 37], fill=(245, 240, 228))
    qx, qy = x + w - 56, y + h - 4
    d.polygon([(qx - 17, qy), (qx - 10, qy - 26), (qx + 10, qy - 26),
               (qx + 17, qy)], fill=(16, 16, 20))
    d.ellipse([qx - 13, qy - 36, qx + 13, qy - 14], fill=(16, 16, 20))
    for dx in (-10, 0, 10):
        d.ellipse([qx + dx - 3, qy - 46, qx + dx + 3, qy - 40],
                  fill=(16, 16, 20))


def draw_f1(d, x, y, w, h):
    """Red F1 car, side profile, chequered flag."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 26, 44))
    # track
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(40, 44, 52))
    for i in range(6):
        d.rectangle([x + 8 + i * 54, y + h - 12, x + 34 + i * 54, y + h - 8],
                    fill=(240, 240, 240))
    # car body
    cx, cy = x + w // 2 - 10, y + h // 2 + 6
    d.polygon([(cx - 120, cy + 8), (cx - 90, cy - 6), (cx - 20, cy - 10),
               (cx + 60, cy - 4), (cx + 108, cy + 2), (cx + 120, cy + 10),
               (cx + 90, cy + 12), (cx - 100, cy + 12)], fill=(210, 20, 30))
    d.polygon([(cx - 30, cy - 10), (cx - 6, cy - 26), (cx + 22, cy - 10)],
              fill=(160, 12, 22))
    d.polygon([(cx + 100, cy - 2), (cx + 128, cy - 22), (cx + 132, cy + 2)],
              fill=(160, 12, 22))
    d.polygon([(cx - 128, cy + 2), (cx - 118, cy - 14), (cx - 104, cy + 2)],
              fill=(160, 12, 22))
    for wx in (cx - 78, cx + 78):
        d.ellipse([wx - 20, cy - 6, wx + 20, cy + 26], fill=(12, 12, 14))
        d.ellipse([wx - 9, cy + 5, wx + 9, cy + 15], fill=(200, 200, 205))
    d.text((cx - 60, cy - 2), "1", font=_font(16, True), fill=WHITE)
    # chequered flag top-right
    fx, fy = x + w - 58, y + 8
    for r in range(3):
        for c in range(4):
            col = (20, 20, 20) if (r + c) % 2 == 0 else WHITE
            d.rectangle([fx + c * 11, fy + r * 11, fx + (c + 1) * 11,
                         fy + (r + 1) * 11], fill=col)
    d.line([fx, fy, fx, fy + 44], fill=(200, 200, 200), width=3)


def draw_mine(d, x, y, w, h):
    """Open-pit mine: terraced brown pit, truck, gold nuggets."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 178, 120))
    d.ellipse([x + w - 66, y + 8, x + w - 22, y + 34], fill=(255, 226, 150))
    # terraced pit
    for k, col in enumerate([(150, 104, 62), (128, 86, 48), (104, 68, 38)]):
        y0 = y + 14 + k * 22
        d.polygon([(x, y0), (x + w, y0), (x + w, y + h), (x, y + h)],
                  fill=col)
        d.line([x, y0, x + w, y0], fill=(90, 58, 30), width=2)
    # haul truck
    tx, ty = x + 30, y + h - 40
    d.polygon([(tx, ty + 18), (tx, ty), (tx + 70, ty), (tx + 80, ty + 18)],
              fill=(232, 178, 54))
    d.rectangle([tx + 78, ty + 2, tx + 100, ty + 18], fill=(200, 120, 30))
    d.ellipse([tx + 14, ty + 14, tx + 30, ty + 28], fill=(20, 20, 20))
    d.ellipse([tx + 62, ty + 14, tx + 78, ty + 28], fill=(20, 20, 20))
    # gold nuggets
    for nx, ny in [(x + w - 40, y + h - 18), (x + w - 62, y + h - 12),
                   (x + w - 26, y + h - 30)]:
        d.polygon([(nx, ny - 6), (nx + 6, ny), (nx, ny + 6), (nx - 6, ny)],
                  fill=(255, 210, 60))


def draw_spicejet(d, x, y, w, h):
    """Airliner parked on the runway, red cross of grounding."""
    d.rectangle([x, y, x + w, y + h], fill=(168, 196, 224))
    d.ellipse([x + 30, y + 10, x + 70, y + 26], fill=WHITE)
    d.ellipse([x + w - 90, y + 6, x + w - 46, y + 20], fill=WHITE)
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(52, 56, 64))
    for i in range(5):
        d.rectangle([x + 10 + i * 64, y + h - 12, x + 40 + i * 64, y + h - 8],
                    fill=(240, 200, 60))
    # plane side view
    cx, cy = x + w // 2, y + h // 2 - 6
    d.polygon([(cx - 120, cy), (cx - 60, cy - 10), (cx + 70, cy - 10),
               (cx + 128, cy - 2), (cx + 70, cy + 8), (cx - 60, cy + 8)],
              fill=(245, 245, 248))
    d.polygon([(cx - 20, cy - 10), (cx + 10, cy - 26), (cx + 30, cy - 10)],
              fill=(220, 60, 40))
    d.polygon([(cx - 70, cy + 8), (cx - 40, cy + 30), (cx - 18, cy + 8)],
              fill=(220, 60, 40))
    d.polygon([(cx - 118, cy - 4), (cx - 100, cy - 20), (cx - 88, cy - 4)],
              fill=(220, 60, 40))
    for wx in (cx - 60, cx + 60):
        d.ellipse([wx - 8, cy + 8, wx + 8, cy + 20], fill=(20, 20, 22))
    # red grounding cross
    gx, gy = x + w - 34, y + h - 44
    d.line([gx - 10, gy - 10, gx + 10, gy + 10], fill=RED, width=6)
    d.line([gx - 10, gy + 10, gx + 10, gy - 10], fill=RED, width=6)


def draw_ebola(d, x, y, w, h):
    """Red spiky virus ball on pale background."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 216))
    cx, cy, r = x + w // 2, y + h // 2 + 2, 20
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        x1 = cx + int(r * 0.9 * math.cos(a))
        y1 = cy + int(r * 0.9 * math.sin(a))
        x2 = cx + int((r + 10) * math.cos(a))
        y2 = cy + int((r + 10) * math.sin(a))
        d.line([x1, y1, x2, y2], fill=(160, 20, 30), width=4)
        d.ellipse([x2 - 3, y2 - 3, x2 + 3, y2 + 3], fill=(160, 20, 30))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(196, 30, 44))
    d.ellipse([cx - r + 6, cy - r + 5, cx - r + 16, cy - r + 15],
              fill=(232, 90, 100))
    # small virus
    sx, sy = x + 32, y + 16
    d.ellipse([sx - 9, sy - 9, sx + 9, sy + 9], fill=(196, 30, 44))
    sx2, sy2 = x + w - 34, y + h - 18
    d.ellipse([sx2 - 7, sy2 - 7, sx2 + 7, sy2 + 7], fill=(196, 30, 44))


def draw_elnino(d, x, y, w, h):
    """Blazing sun over a warming ocean."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 214, 130))
    cx, cy = x + w // 2, y + h // 2 - 6
    import math
    for k in range(12):
        a = math.radians(k * 30)
        x1 = cx + int(24 * math.cos(a))
        y1 = cy + int(24 * math.sin(a))
        x2 = cx + int(32 * math.cos(a))
        y2 = cy + int(32 * math.sin(a))
        d.line([x1, y1, x2, y2], fill=(230, 110, 20), width=4)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(247, 147, 26),
              outline=(255, 220, 120), width=2)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(255, 190, 60))
    # ocean
    for wy, col in [(y + h - 24, (30, 110, 170)), (y + h - 14, (52, 140, 200))]:
        pts = []
        for i in range(13):
            px = x + i * (w // 12)
            py = wy + (4 if i % 2 else -3)
            pts.append((px, py))
        pts += [(x + w, y + h), (x, y + h)]
        d.polygon(pts, fill=col)


def draw_white_house(d, x, y, w, h):
    """White House: portico, columns, dome."""
    d.rectangle([x, y, x + w, y + h], fill=(22, 42, 74))
    for i in range(20):
        sx = x + (i * 41) % w
        sy = y + (i * 29) % (h // 3)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 225, 235))
    cx = x + w // 2
    # dome
    d.pieslice([cx - 26, y + 2, cx + 26, y + 36], 180, 360,
               fill=(240, 238, 230))
    d.rectangle([cx - 26, y + 18, cx + 26, y + 40], fill=(240, 238, 230))
    # main block
    d.rectangle([cx - 96, y + 40, cx + 96, y + h - 4], fill=(240, 238, 230))
    # pediment + columns
    d.polygon([(cx - 52, y + 40), (cx, y + 26), (cx + 52, y + 40)],
              fill=(228, 226, 216))
    for k in range(-2, 3):
        colx = cx + k * 20
        d.rectangle([colx - 4, y + 40, colx + 4, y + h - 10],
                    fill=(210, 208, 198))
    d.rectangle([cx - 96, y + h - 10, cx + 96, y + h - 4],
                fill=(210, 208, 198))
    # windows
    for wx in (cx - 78, cx + 64):
        d.rectangle([wx, y + 46, wx + 13, y + h - 16], fill=(22, 42, 74))
    # flag on dome
    d.line([cx, y + 2, cx, y - 4], fill=(200, 200, 200), width=2)


SCENES = [
    ("FORT HOOD FIRING SQUAD", "NORTH AMERICA", "5 DEC", draw_fort_hood,
     (24, 38, 66)),
    ("DRONE HITS CHRISTMAS TREE", "EUROPE", "5 DEC", draw_christmas_drone,
     (18, 34, 54)),
    ("GAZA FLOODS: 20,000 TENTS", "MIDDLE EAST", "5 DEC", draw_gaza_flood,
     (58, 82, 104)),
    ("F-16 DOWN NEAR HORMUZ", "MIDDLE EAST", "4 DEC", draw_f16,
     (120, 150, 178)),
    ("TUNNEL FIRE KILLS 26", "EAST ASIA", "5 DEC", draw_tunnel_fire,
     (30, 30, 36)),
    ("GUKESH TRAILS 3.5-5.5", "SPORT", "5 DEC", draw_chess, (34, 46, 66)),
    ("HADJAR TAKES FIRST POLE", "SPORT", "5 DEC", draw_f1, (12, 26, 44)),
    ("REKO DIQ MINE ATTACK", "SOUTH ASIA", "5 DEC", draw_mine,
     (214, 178, 120)),
    ("SPICEJET GROUNDS ALL FLIGHTS", "SOUTH ASIA", "5 DEC", draw_spicejet,
     (168, 196, 224)),
    ("EBOLA PASSES 12,500 CASES", "AFRICA", "5 DEC", draw_ebola,
     (238, 228, 216)),
    ("STRONGEST EL NINO ON RECORD", "SCIENCE", "5 DEC", draw_elnino,
     (255, 214, 130)),
    ("TRUMP NAMES WALTZ SPOKESMAN", "NORTH AMERICA", "5 DEC",
     draw_white_house, (22, 42, 74)),
]

MORE_STORIES = [
    ("EUROPE", "MI6: 600,000+ Russian troops dead in Ukraine", "5 DEC"),
    ("EUROPE", "Ukraine hit by nationwide blackout after strikes", "5 DEC"),
    ("EUROPE", "Witkoff-Umerov talks in Miami called productive", "5 DEC"),
    ("SOUTH ASIA", "Putin meets Modi, vows fuel supply to India", "5 DEC"),
    ("EUROPE", "ICC: Putin arrest warrant stands despite amnesty", "5 DEC"),
    ("EUROPE", "EU sends EUR 1.79bn for Ukraine air defence", "5 DEC"),
    ("MIDDLE EAST", "Gaza displacement sites declared disaster zone", "4 DEC"),
    ("MIDDLE EAST", "Saudi-led coalition strikes Houthis after threats", "5 DEC"),
    ("MIDDLE EAST", "Israel approves pilot Gaza stabilisation force", "4 DEC"),
    ("MIDDLE EAST", "UN: Israel, Hezbollah may have committed war crimes", "5 DEC"),
    ("EAST ASIA", "China tests satellite-based missile intercept", "5 DEC"),
    ("EAST ASIA", "Kim Jong Un ends state visit to China", "5 DEC"),
    ("EAST ASIA", "South Korea cuts Yoon sentence to 23 years", "5 DEC"),
    ("SOUTHEAST ASIA", "Duterte defence ends; verdict due 17 Dec", "5 DEC"),
    ("ASIA-PACIFIC", "Malaysia-Singapore push joint economic zone", "5 DEC"),
    ("SOUTH ASIA", "Delhi air stays very poor, AQI 314", "5 DEC"),
    ("SOUTH ASIA", "Nepal flood death toll tops 5,000", "5 DEC"),
    ("AFRICA", "Gambia votes; Barrow seeks a third term", "5 DEC"),
    ("AFRICA", "DR Congo rebels seize Luvungi, push to Uvira", "5 DEC"),
    ("AFRICA", "Sudan drone strike kills 7 displaced civilians", "5 DEC"),
    ("LATIN AMERICA", "Gonzalez returns to Venezuela after 27 months", "5 DEC"),
    ("LATIN AMERICA", "El Salvador-Haiti retake Carrefour from gangs", "5 DEC"),
    ("GLOBAL", "Pope condemns attacks on Palestinian churches", "5 DEC"),
]

_font_cache = {}


def _font(size, bold=False):
    key = (size, bold)
    if key not in _font_cache:
        from PIL import ImageFont
        _font_cache[key] = ImageFont.truetype(BOLD if bold else REG, size)
    return _font_cache[key]


def fit_font(draw, text, size, bold, max_w, floor=15):
    """Largest font size <= size whose width fits max_w."""
    while size > floor:
        f = _font(size, bold)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return _font(floor, bold)


def render():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top red rule
    d.rectangle([0, 0, W, 7], fill=RED)

    # ---- masthead
    d.text((W // 2, 22), "THE WORLD IN ONE PAGE", font=_font(15, True),
           fill=RED, anchor="ma")
    d.text((W // 2, 58), "SUNDAY 6 DECEMBER 2026", font=_font(42, True),
           fill=INK, anchor="ma")
    d.text((W // 2, 96), "36 STORIES  \u00b7  10 REGIONS  \u00b7  THE WORLD IN 13 SCENES",
           font=_font(15, True), fill=GREY, anchor="ma")

    # ---- lead hero panel
    lx, ly, lw, lh = 16, 112, 992, 158
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=NAVY)
    draw_bitcoin(d, lx + 10, ly + 10, 400, lh - 20)
    tx = lx + 430
    d.text((tx, ly + 16), "LEAD STORY  \u00b7  MARKETS  \u00b7  5 DEC",
           font=_font(14, True), fill=GOLD)
    d.text((tx, ly + 40), "BITCOIN CRASHES", font=_font(34, True), fill=WHITE)
    d.text((tx, ly + 78), "BELOW $42,000", font=_font(34, True), fill=WHITE)
    d.text((tx, ly + 120),
           "Lowest since January 2024 \u2014 $3.8bn liquidated as",
           font=_font(15), fill=(205, 214, 228))
    d.text((tx, ly + 140),
           "spot ETF outflows hit $1.25bn in two days.",
           font=_font(15), fill=(205, 214, 228))

    # ---- gallery of 12 scene panels
    gx, gy = 16, 282
    pw, ph, gap = 320, 122, 8
    for i, (headline, region, date, fn, bg) in enumerate(SCENES):
        col, row = i % 3, i // 3
        px = gx + col * (pw + gap)
        py = gy + row * (ph + gap)
        # card
        d.rectangle([px, py, px + pw, py + ph], fill=WHITE,
                    outline=(208, 200, 184), width=1)
        # scene art
        fn(d, px + 1, py + 1, pw - 2, 66)
        # headline
        f = fit_font(d, headline, 22, True, pw - 16, floor=17)
        d.text((px + 8, py + 72), headline, font=f, fill=INK)
        # region + date tag
        d.text((px + 8, py + 100), region + "  \u00b7  " + date,
               font=_font(11, True), fill=RED)

    # ---- more stories list
    ly2 = 800
    d.rectangle([16, ly2, 1008, ly2 + 2], fill=RED)
    d.text((16, ly2 + 8), "MORE OF THE DAY \u2014 23 MORE STORIES",
           font=_font(15, True), fill=INK)
    d.text((1008, ly2 + 8), "ALL DATED 4\u20135 DECEMBER 2026",
           font=_font(12, True), fill=GREY, anchor="ra")
    rows = 12
    rh = 14
    y0 = ly2 + 30
    for i, (region, story, date) in enumerate(MORE_STORIES):
        col = 0 if i < rows else 1
        r = i if i < rows else i - rows
        x0 = 16 if col == 0 else 524
        yy = y0 + r * rh
        tag = region + " \u2014 "
        d.text((x0, yy), tag, font=_font(13, True), fill=RED)
        tw = d.textlength(tag, font=_font(13, True))
        d.text((x0 + tw, yy), story + "  \u00b7  " + date,
               font=_font(13), fill=INK)

    # ---- footer
    d.rectangle([0, 1000, W, H], fill=NAVY)
    d.text((W // 2, 1012), "THE WORLD IN ONE PAGE \u2014 6 DECEMBER 2026",
           font=_font(13, True), fill=WHITE, anchor="mm")
    return img


def main():
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.png"
    out_path = Path(out)
    try:
        from PIL import Image  # noqa: F401  (checked for availability)
    except ImportError:
        here = Path(__file__).resolve().parent
        bundled = here / "entry.png"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(bundled, out_path)
        return 0
    img = render()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
