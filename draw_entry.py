#!/usr/bin/env python3
"""Draw 'The World in One Day — Thursday 3 December 2026' as a 1024x1024 broadsheet.

Deterministic: fixed layout, fixed palette, no randomness, no network.
Run: python3 draw_entry.py  -> writes entry.png beside this file.
Every fact was opened and date-checked on 3 December 2026; see SOURCES.md.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/"
SERIF_B = FD + "dejavu/DejaVuSerif-Bold.ttf"
SERIF = FD + "dejavu/DejaVuSerif.ttf"
SANS_B = FD + "dejavu/DejaVuSans-Bold.ttf"
SANS = FD + "dejavu/DejaVuSans.ttf"
LIB_SERIF_BI = FD + "liberation/LiberationSerif-BoldItalic.ttf"

PAPER = (250, 247, 240)
INK = (24, 24, 28)
NAVY = (16, 34, 74)
RED = (178, 24, 32)
GOLD = (214, 172, 66)
GREY = (92, 92, 96)
LINE = (180, 174, 162)
SEA = (196, 216, 228)
LAND = (226, 214, 184)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, size)


def text_w(s, font):
    return d.textlength(s, font=font)


def center_text(y, s, font, fill):
    d.text(((W - text_w(s, font)) / 2, y), s, font=font, fill=fill)


def wrap(s, font, max_w, max_lines):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines[:max_lines]


def badge(x, y, label):
    f = F(SANS_B, 10)
    w = text_w(label, f) + 10
    colors = {"REPORTED": (32, 92, 160), "CLAIM": (176, 92, 16),
              "CONFIRMED": (24, 116, 64), "PENDING": (110, 70, 150),
              "FORECAST": (90, 90, 90)}
    d.rounded_rectangle([x, y, x + w, y + 15], 3, fill=colors.get(label, GREY))
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


# ---------- scene painters (each: sky/ground + >=3 elements + 1 accent) ----------
def sc_kyiv(x, y, w, h):
    # night city, shopping centre roof hit, missile-drone arc, smoke
    d.rectangle([x, y, x + w, y + h], fill=(26, 30, 52))
    for bx, bh in [(0.04, 0.46), (0.22, 0.62), (0.42, 0.38), (0.60, 0.56), (0.80, 0.44)]:
        d.rectangle([x + w * bx, y + h * (1 - bh), x + w * bx + 16, y + h], fill=(52, 58, 84))
        d.rectangle([x + w * bx + 3, y + h * (1 - bh) + 5, x + w * bx + 7, y + h * (1 - bh) + 9], fill=(250, 220, 120))
        d.rectangle([x + w * bx + 9, y + h * (1 - bh) + 12, x + w * bx + 13, y + h * (1 - bh) + 16], fill=(250, 220, 120))
    # mall block centre with broken roof + fire
    mx, my = x + w * 0.34, y + h * 0.52
    d.rectangle([mx, my, mx + w * 0.34, y + h], fill=(210, 204, 190), outline=INK)
    d.polygon([(mx, my), (mx + w * 0.12, my - h * 0.10), (mx + w * 0.22, my), (mx + w * 0.34, my - h * 0.06), (mx + w * 0.34, my)], fill=(120, 110, 96))
    for fx in [0.42, 0.50, 0.58]:
        d.polygon([(x + w * fx, my), (x + w * (fx + 0.03), my - h * 0.22), (x + w * (fx + 0.06), my)], fill=(240, 110, 20))
    d.ellipse([x + w * 0.42, y + h * 0.10, x + w * 0.64, y + h * 0.34], fill=(96, 92, 92))
    # incoming drone arc
    d.arc([x + w * 0.02, y - h * 0.28, x + w * 0.92, y + h * 0.72], 205, 315, fill=(250, 160, 60), width=2)
    d.ellipse([x + w * 0.78, y + h * 0.18, x + w * 0.78 + 8, y + h * 0.18 + 8], fill=(250, 200, 80))


def sc_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(250, 214, 170))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(40, 96, 140))
    d.polygon([(x, y + h * 0.55), (x + w * 0.22, y + h * 0.30), (x + w * 0.30, y + h * 0.55)], fill=(150, 118, 84))
    d.polygon([(x + w, y + h * 0.55), (x + w * 0.78, y + h * 0.26), (x + w * 0.70, y + h * 0.55)], fill=(150, 118, 84))
    d.polygon([(x + w * 0.30, y + h * 0.62), (x + w * 0.72, y + h * 0.62), (x + w * 0.66, y + h * 0.74), (x + w * 0.36, y + h * 0.74)], fill=(52, 52, 58))
    d.rectangle([x + w * 0.60, y + h * 0.46, x + w * 0.70, y + h * 0.62], fill=(230, 230, 230), outline=INK)
    for fx in [0.38, 0.46, 0.54]:
        d.polygon([(x + w * fx, y + h * 0.62), (x + w * (fx + 0.03), y + h * 0.38), (x + w * (fx + 0.06), y + h * 0.62)], fill=(240, 110, 20))
    d.ellipse([x + w * 0.40, y + h * 0.16, x + w * 0.62, y + h * 0.40], fill=(96, 92, 92))
    for mx in [0.16, 0.82, 0.90]:
        cx, cy = x + w * mx, y + h * 0.86
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(20, 20, 24))
        for dx, dy in [(-9, 0), (9, 0), (0, -9), (0, 9)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=(20, 20, 24), width=2)
    # escort jet silhouette top right
    d.polygon([(x + w * 0.78, y + h * 0.12), (x + w * 0.94, y + h * 0.16), (x + w * 0.82, y + h * 0.20)], fill=(40, 40, 48))


def sc_elnino(x, y, w, h):
    # Pacific band warming: cool left to hot right, sun, thermometer, flood/drought halves
    d.rectangle([x, y, x + w, y + h * 0.62], fill=(252, 226, 170))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(40, 110, 170))
    # hot band across ocean
    d.rectangle([x + w * 0.30, y + h * 0.66, x + w * 0.96, y + h * 0.86], fill=(216, 60, 30))
    d.rectangle([x + w * 0.30, y + h * 0.70, x + w * 0.96, y + h * 0.82], fill=(240, 110, 20))
    # sun with rays
    sx, sy = x + w * 0.80, y + h * 0.26
    d.ellipse([sx - 16, sy - 16, sx + 16, sy + 16], fill=(246, 184, 28), outline=(200, 120, 10))
    for dx, dy in [(-24, 0), (24, 0), (0, -24), (0, 24), (-17, -17), (17, 17), (-17, 17), (17, -17)]:
        d.line([sx, sy, sx + dx, sy + dy], fill=(200, 120, 10), width=2)
    # thermometer left
    tx = x + w * 0.12
    d.rectangle([tx, y + h * 0.10, tx + 12, y + h * 0.56], fill=(255, 255, 255), outline=INK)
    d.rectangle([tx + 2, y + h * 0.16, tx + 10, y + h * 0.56], fill=RED)
    d.ellipse([tx - 3, y + h * 0.54, tx + 15, y + h * 0.54 + 18], fill=RED, outline=INK)
    # cracked dry earth strip + rain cloud
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(196, 164, 110))
    d.line([x + w * 0.20, y + h * 0.88, x + w * 0.30, y + h], fill=(120, 90, 50), width=2)
    d.line([x + w * 0.55, y + h * 0.88, x + w * 0.48, y + h], fill=(120, 90, 50), width=2)
    d.ellipse([x + w * 0.34, y + h * 0.08, x + w * 0.58, y + h * 0.30], fill=(120, 130, 145))


def sc_hearing(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 244))
    # long hearing table + seated figures + microphones
    d.rectangle([x + w * 0.08, y + h * 0.60, x + w * 0.92, y + h * 0.76], fill=(120, 84, 48))
    for i in range(4):
        cx = x + w * (0.18 + i * 0.18)
        d.ellipse([cx, y + h * 0.36, cx + 13, y + h * 0.52], fill=INK)
        d.rectangle([cx + 1, y + h * 0.52, cx + 12, y + h * 0.62], fill=NAVY)
        d.line([cx + 6, y + h * 0.62, cx + 12, y + h * 0.50], fill=INK, width=2)
    # witness alone facing them + chip icon
    wx = x + w * 0.44
    d.ellipse([wx, y + h * 0.78, wx + 12, y + h * 0.78 + 12], fill=INK)
    d.rectangle([wx + 1, y + h * 0.78 + 12, wx + 11, y + h * 0.98], fill=(52, 52, 58))
    d.rectangle([x + w * 0.78, y + h * 0.10, x + w * 0.78 + 20, y + h * 0.10 + 20], fill=(24, 24, 28), outline=GOLD)
    d.rectangle([x + w * 0.78 + 6, y + h * 0.10 + 6, x + w * 0.78 + 14, y + h * 0.10 + 14], fill=GOLD)
    # flags row
    for i, c in enumerate([(178, 24, 32), (16, 34, 74), (178, 24, 32)]):
        fx = x + 10 + i * 22
        d.rectangle([fx, y + 6, fx + 2, y + 30], fill=(90, 70, 50))
        d.rectangle([fx + 2, y + 6, fx + 16, y + 16], fill=c)


def sc_bitcoin(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 244, 238))
    # falling bars + down arrow
    heights = [0.72, 0.58, 0.44, 0.26]
    for i, hh in enumerate(heights):
        bx = x + 8 + i * (w - 44) / 4
        d.rectangle([bx, y + h * (1 - hh) - 4, bx + (w - 44) / 4 - 5, y + h - 4], fill=(32, 92, 160) if i < 3 else RED)
    d.line([x + 8, y + h * 0.22, x + w - 34, y + h * 0.62], fill=RED, width=3)
    d.polygon([(x + w - 34, y + h * 0.62), (x + w - 44, y + h * 0.56), (x + w - 32, y + h * 0.50)], fill=RED)
    # coin + cracked padlock
    cx, cy = x + w - 24, y + h * 0.30
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(246, 184, 28), outline=(160, 110, 10), width=2)
    d.text((cx - 4, cy - 7), "B", font=F(SANS_B, 13), fill=(120, 80, 5))
    d.line([cx - 10, cy - 12, cx + 2, cy, cx - 4, cy + 12], fill=(60, 40, 10), width=2)


def sc_nepal(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 242))
    # Himalaya peaks with snow caps
    for px, ph in [(0.05, 0.62), (0.30, 0.82), (0.58, 0.70)]:
        d.polygon([(x + w * px, y + h * 0.72), (x + w * (px + 0.16), y + h * (0.72 - ph * 0.55)), (x + w * (px + 0.32), y + h * 0.72)], fill=(120, 126, 134))
        d.polygon([(x + w * (px + 0.11), y + h * (0.72 - ph * 0.38)), (x + w * (px + 0.16), y + h * (0.72 - ph * 0.55)), (x + w * (px + 0.21), y + h * (0.72 - ph * 0.38))], fill=(255, 255, 255))
    # flooded river + washed homes
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(40, 110, 170))
    for hx in [0.18, 0.48, 0.74]:
        d.rectangle([x + w * hx, y + h * 0.74, x + w * hx + 16, y + h * 0.88], fill=(240, 236, 226), outline=INK)
        d.polygon([(x + w * hx - 2, y + h * 0.74), (x + w * hx + 8, y + h * 0.66), (x + w * hx + 18, y + h * 0.74)], fill=RED)
    for r in range(2):
        yy = y + h * (0.82 + r * 0.10)
        d.arc([x + 6, yy, x + w * 0.5, yy + 10], 0, 180, fill=(220, 240, 250), width=2)


def sc_india(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 240, 220))
    # parliament dome + columns
    d.rectangle([x + w * 0.16, y + h * 0.44, x + w * 0.84, y + h * 0.92], fill=(240, 232, 214), outline=INK)
    d.arc([x + w * 0.34, y + h * 0.10, x + w * 0.66, y + h * 0.52], 180, 360, fill=(170, 30, 30), width=4)
    d.line([x + w * 0.50, y + h * 0.10, x + w * 0.50, y + h * 0.02], fill=INK, width=2)
    d.rectangle([x + w * 0.50, y + h * 0.02, x + w * 0.50 + 14, y + h * 0.02 + 7], fill=(246, 140, 28))
    for i in range(5):
        cx = x + w * (0.24 + i * 0.13)
        d.rectangle([cx, y + h * 0.54, cx + 6, y + h * 0.92], fill=(200, 190, 170), outline=(150, 140, 120))
    # ballot box with check
    d.rectangle([x + w * 0.40, y + h * 0.68, x + w * 0.60, y + h * 0.90], fill=NAVY)
    d.line([x + w * 0.44, y + h * 0.79, x + w * 0.49, y + h * 0.84, x + w * 0.57, y + h * 0.73], fill=(255, 255, 255), width=3)


def sc_jets(x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.58], fill=(200, 220, 236))
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=(40, 110, 170))
    # island chain
    for ix, iw in [(0.10, 0.20), (0.44, 0.14), (0.68, 0.18)]:
        d.polygon([(x + w * ix, y + h * 0.62), (x + w * (ix + iw / 2), y + h * 0.50), (x + w * (ix + iw), y + h * 0.62)], fill=(110, 150, 90))
    # bomber + two recon + scrambled fighter (silhouettes)
    def jet(cx, cy, s, col):
        d.polygon([(cx - 14 * s, cy), (cx + 14 * s, cy - 3 * s), (cx + 10 * s, cy + 4 * s), (cx - 8 * s, cy + 4 * s)], fill=col)
        d.polygon([(cx - 2 * s, cy), (cx + 4 * s, cy - 9 * s), (cx + 8 * s, cy)], fill=col)
    jet(x + w * 0.32, y + h * 0.22, 1.0, (40, 40, 48))
    jet(x + w * 0.52, y + h * 0.14, 0.7, (90, 90, 100))
    jet(x + w * 0.64, y + h * 0.28, 0.7, (90, 90, 100))
    jet(x + w * 0.82, y + h * 0.18, 0.8, RED)
    d.line([x + w * 0.74, y + h * 0.30, x + w * 0.40, y + h * 0.30], fill=(250, 210, 40), width=2)


def sc_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 240, 214))
    d.rectangle([x, y + h * 0.74, x + w, y + h], fill=(196, 164, 110))
    # tents row
    for i, tx in enumerate([0.08, 0.36, 0.64]):
        d.polygon([(x + w * tx, y + h * 0.74), (x + w * (tx + 0.11), y + h * 0.42), (x + w * (tx + 0.22), y + h * 0.74)], fill=(240, 236, 226), outline=INK)
        d.polygon([(x + w * (tx + 0.08), y + h * 0.74), (x + w * (tx + 0.11), y + h * 0.56), (x + w * (tx + 0.14), y + h * 0.74)], fill=(90, 80, 70))
    # three flags of contributing nations (abstract stripes) + watchtower
    for i, c in enumerate([(200, 30, 30), (16, 34, 74), (24, 116, 64)]):
        fx = x + 8 + i * 20
        d.rectangle([fx, y + 6, fx + 2, y + 28], fill=(90, 70, 50))
        d.rectangle([fx + 2, y + 6, fx + 14, y + 15], fill=c)
    d.rectangle([x + w * 0.86, y + h * 0.30, x + w * 0.86 + 10, y + h * 0.74], fill=(120, 100, 80))
    d.rectangle([x + w * 0.86 - 3, y + h * 0.22, x + w * 0.86 + 13, y + h * 0.32], fill=(90, 70, 50))


def sc_riyadh(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 190))
    # office tower with debris scar
    d.rectangle([x + w * 0.38, y + h * 0.14, x + w * 0.68, y + h], fill=(210, 216, 224), outline=INK)
    for r in range(4):
        for c in range(3):
            d.rectangle([x + w * (0.42 + c * 0.08), y + h * (0.22 + r * 0.16), x + w * (0.42 + c * 0.08) + 8, y + h * (0.22 + r * 0.16) + 8], fill=(90, 120, 160))
    d.ellipse([x + w * 0.48, y + h * 0.34, x + w * 0.62, y + h * 0.52], fill=(60, 56, 52))
    d.polygon([(x + w * 0.52, y + h * 0.34), (x + w * 0.56, y + h * 0.20), (x + w * 0.60, y + h * 0.34)], fill=(240, 110, 20))
    # intercept burst + falling debris
    d.ellipse([x + w * 0.14, y + h * 0.14, x + w * 0.30, y + h * 0.34], fill=(250, 210, 40), outline=(200, 140, 10))
    d.arc([x + w * 0.20, y + h * 0.30, x + w * 0.52, y + h * 0.52], 0, 140, fill=(120, 120, 120), width=2)
    for dx, dy in [(0.30, 0.44), (0.36, 0.54), (0.72, 0.40)]:
        d.rectangle([x + w * dx, y + h * dy, x + w * dx + 5, y + h * dy + 5], fill=(60, 56, 52))
    d.rectangle([x + w * 0.08, y + h * 0.62, x + w * 0.26, y + h], fill=(190, 184, 170), outline=INK)
    d.rectangle([x + w * 0.76, y + h * 0.56, x + w * 0.94, y + h], fill=(190, 184, 170), outline=INK)


def sc_visa(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 244))
    # border booth + passport with stamps + queue barrier
    d.rectangle([x + w * 0.10, y + h * 0.30, x + w * 0.48, y + h * 0.92], fill=(240, 236, 226), outline=INK)
    d.rectangle([x + w * 0.16, y + h * 0.40, x + w * 0.42, y + h * 0.62], fill=(140, 180, 210), outline=INK)
    d.rectangle([x + w * 0.08, y + h * 0.22, x + w * 0.50, y + h * 0.32], fill=NAVY)
    # passport booklet
    px, py = x + w * 0.58, y + h * 0.24
    d.rectangle([px, py, px + 30, py + 42], fill=(120, 30, 40), outline=INK)
    d.ellipse([px + 9, py + 8, px + 21, py + 20], outline=GOLD, width=2)
    d.line([px + 6, py + 28, px + 24, py + 28], fill=(255, 255, 255), width=2)
    d.line([px + 6, py + 34, px + 24, py + 34], fill=(255, 255, 255), width=2)
    # red DENIED stamp slash
    d.line([px + 2, py + 40, px + 28, py + 4], fill=RED, width=3)
    # barrier arm
    d.rectangle([x + w * 0.52, y + h * 0.80, x + w * 0.96, y + h * 0.86], fill=RED)
    d.rectangle([x + w * 0.52, y + h * 0.80, x + w * 0.52 + 8, y + h * 0.98], fill=INK)


def sc_ransom(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 242))
    # hospital block with cross + school + power pylon, big padlock
    d.rectangle([x + w * 0.06, y + h * 0.36, x + w * 0.44, y + h * 0.92], fill=(240, 236, 226), outline=INK)
    cx, cy = x + w * 0.25, y + h * 0.52
    d.rectangle([cx - 3, cy - 10, cx + 3, cy + 10], fill=RED)
    d.rectangle([cx - 10, cy - 3, cx + 10, cy + 3], fill=RED)
    d.rectangle([x + w * 0.50, y + h * 0.52, x + w * 0.74, y + h * 0.92], fill=(240, 226, 190), outline=INK)
    d.polygon([(x + w * 0.48, y + h * 0.52), (x + w * 0.62, y + h * 0.38), (x + w * 0.76, y + h * 0.52)], fill=(150, 90, 50))
    # pylon
    d.line([x + w * 0.86, y + h * 0.92, x + w * 0.90, y + h * 0.30, x + w * 0.94, y + h * 0.92], fill=INK, width=2)
    d.line([x + w * 0.80, y + h * 0.44, x + w * 1.0, y + h * 0.44], fill=INK, width=2)
    # padlock foreground
    lx, ly = x + w * 0.56, y + h * 0.10
    d.arc([lx, ly, lx + 22, ly + 20], 180, 360, fill=(60, 60, 66), width=4)
    d.rectangle([lx - 3, ly + 10, lx + 25, ly + 30], fill=(246, 184, 28), outline=INK)
    d.ellipse([lx + 8, ly + 16, lx + 14, ly + 24], fill=INK)


def sc_court(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 244))
    # courthouse columns + scales + gas mask silhouette (Ghouta charge)
    d.polygon([(x + w * 0.10, y + h * 0.30), (x + w * 0.50, y + h * 0.12), (x + w * 0.90, y + h * 0.30)], fill=(200, 190, 170), outline=INK)
    for i in range(4):
        cx = x + w * (0.18 + i * 0.18)
        d.rectangle([cx, y + h * 0.34, cx + 9, y + h * 0.78], fill=(240, 236, 226), outline=(150, 140, 120))
    d.rectangle([x + w * 0.10, y + h * 0.78, x + w * 0.90, y + h * 0.86], fill=(200, 190, 170), outline=INK)
    # scales centre
    sx = x + w * 0.50
    d.line([sx, y + h * 0.34, sx, y + h * 0.62], fill=INK, width=2)
    d.line([sx - 18, y + h * 0.40, sx + 18, y + h * 0.40], fill=INK, width=2)
    d.arc([sx - 24, y + h * 0.40, sx - 12, y + h * 0.52], 0, 180, fill=INK, width=2)
    d.arc([sx + 12, y + h * 0.40, sx + 24, y + h * 0.52], 0, 180, fill=INK, width=2)
    # gas mask bottom right
    mx, my = x + w * 0.76, y + h * 0.58
    d.ellipse([mx, my, mx + 20, my + 24], fill=(70, 80, 70), outline=INK)
    d.ellipse([mx + 3, my + 6, mx + 9, my + 12], fill=(200, 220, 230))
    d.ellipse([mx + 11, my + 6, mx + 17, my + 12], fill=(200, 220, 230))
    d.ellipse([mx + 6, my + 14, mx + 14, my + 22], fill=(50, 56, 50))


def sc_nyala(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 190))
    d.rectangle([x, y + h * 0.76, x + w, y + h], fill=(196, 164, 110))
    # aid guesthouse with UN-blue roof stripe + tents
    d.rectangle([x + w * 0.28, y + h * 0.42, x + w * 0.72, y + h * 0.76], fill=(240, 236, 226), outline=INK)
    d.polygon([(x + w * 0.24, y + h * 0.42), (x + w * 0.50, y + h * 0.26), (x + w * 0.76, y + h * 0.42)], fill=(32, 92, 160))
    d.rectangle([x + w * 0.46, y + h * 0.58, x + w * 0.54, y + h * 0.76], fill=(90, 70, 50))
    for tx in [0.06, 0.80]:
        d.polygon([(x + w * tx, y + h * 0.76), (x + w * (tx + 0.07), y + h * 0.56), (x + w * (tx + 0.14), y + h * 0.76)], fill=(240, 236, 226), outline=INK)
    # drone top + night strike flash
    dx, dy = x + w * 0.50, y + h * 0.14
    d.rectangle([dx - 8, dy - 3, dx + 8, dy + 3], fill=INK)
    for ox, oy in [(-14, -6), (14, -6), (-14, 6), (14, 6)]:
        d.ellipse([dx + ox - 5, dy + oy - 2, dx + ox + 5, dy + oy + 2], fill=(90, 90, 96))
    d.line([dx, dy + 4, x + w * 0.50, y + h * 0.40], fill=(250, 210, 40), width=2)
    d.ellipse([x + w * 0.44, y + h * 0.36, x + w * 0.56, y + h * 0.46], fill=(240, 110, 20))


def sc_mercosur(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 244))
    # summit table with four flags (BR green, AR sky, UY sky/white, PY red/white/blue abstract)
    flag_cols = [(0, 150, 70), (110, 180, 220), (240, 240, 240), (200, 30, 30)]
    for i, c in enumerate(flag_cols):
        fx = x + 10 + i * (w - 20) / 4
        d.rectangle([fx, y + 6, fx + 2, y + 32], fill=(90, 70, 50))
        d.rectangle([fx + 2, y + 6, fx + 18, y + 18], fill=c, outline=(150, 150, 150))
    d.rectangle([x + w * 0.08, y + h * 0.60, x + w * 0.92, y + h * 0.74], fill=(120, 84, 48))
    for i in range(4):
        cx = x + w * (0.20 + i * 0.18)
        d.ellipse([cx, y + h * 0.40, cx + 13, y + h * 0.54], fill=INK)
        d.rectangle([cx + 1, y + h * 0.54, cx + 12, y + h * 0.62], fill=NAVY)
    # crack down the middle of the table (rift)
    d.line([x + w * 0.50, y + h * 0.60, x + w * 0.46, y + h * 0.68, x + w * 0.52, y + h * 0.74], fill=(255, 255, 255), width=2)
    # document + pen
    d.rectangle([x + w * 0.14, y + h * 0.78, x + w * 0.34, y + h * 0.94], fill=(255, 255, 255), outline=INK)
    d.line([x + w * 0.17, y + h * 0.83, x + w * 0.31, y + h * 0.83], fill=GREY, width=1)
    d.line([x + w * 0.17, y + h * 0.88, x + w * 0.31, y + h * 0.88], fill=GREY, width=1)


# ---------- content (every fact opened + date-checked; see SOURCES.md) ----------
LEADS = [
    dict(n=1, scene=sc_kyiv, kicker="EUROPE · UKRAINE WAR", loc="KYIV, UKRAINE",
         head="Kyiv mall hit: 4 dead as strikes kill 24+",
         body="At least 24 killed, 90 wounded across Ukraine Thursday; mall roof hit in Obolon.",
         src="Euronews via 8to5", cert="REPORTED"),
    dict(n=2, scene=sc_hormuz, kicker="MIDDLE EAST · SHIPPING", loc="STRAIT OF HORMUZ",
         head="Tanker burns after mine strike, Iran says",
         body="IRGC Navy: tanker exploded on 'unauthorized' route under US escort. Unverified.",
         src="Reuters / AP", cert="CLAIM"),
    dict(n=3, scene=sc_elnino, kicker="WORLD · CLIMATE", loc="GENEVA / PACIFIC",
         head="Strongest El Niño on record; Nov tops +2°C",
         body="WMO: 'off the charts', to last into 2027. Nov +2.05°C beats 1.78°C record.",
         src="WMO / BBC", cert="CONFIRMED"),
]

SECONDARY = [
    dict(n=4, scene=sc_hearing, tag="TECH · WASHINGTON", head="Huang grilled in first public Senate hearing",
         line="3 hours under oath on China chips.", cert="REPORTED"),
    dict(n=5, scene=sc_bitcoin, tag="MARKETS · CRYPTO", head="Bitcoin plunges >10% to ~$52,850",
         line="NSA quantum warning rattles wallets.", cert="REPORTED"),
    dict(n=6, scene=sc_nepal, tag="ASIA · NEPAL", head="Nepal declares 3,915 flood-missing dead",
         line="3,292 Nepali + 623 foreigners.", cert="CONFIRMED"),
    dict(n=7, scene=sc_india, tag="ASIA · INDIA", head="India passes women's quota 177–65",
         line="Lok Sabha ceiling 550 to 850.", cert="CONFIRMED"),
    dict(n=8, scene=sc_jets, tag="ASIA · EAST CHINA SEA", head="Japan scrambles jets over China patrols",
         line="H-6 bomber + 2 Y-9 detected Wed.", cert="REPORTED"),
    dict(n=9, scene=sc_gaza, tag="MIDDLE EAST · GAZA", head="500 Gaza troops could deploy in 60 days",
         line="Morocco, Kosovo, Albania agreed.", cert="FORECAST"),
    dict(n=10, scene=sc_riyadh, tag="MIDDLE EAST · SAUDI", head="Missile debris hits Riyadh tower, 4 hurt",
         line="Saudi: Houthi cruise missile.", cert="CLAIM"),
    dict(n=11, scene=sc_visa, tag="EUROPE · BRUSSELS", head="EU to curb Russian visas 'to minimum'",
         line="Ministers cite hybrid attacks.", cert="REPORTED"),
    dict(n=12, scene=sc_ransom, tag="EUROPE · LONDON", head="UK to ban hospitals paying ransoms",
         line="Sanctions planned for payers.", cert="PENDING"),
    dict(n=13, scene=sc_court, tag="EUROPE · PARIS", head="Assad adviser extradited on Ghouta charges",
         line="Bassam Hassan in French custody.", cert="REPORTED"),
    dict(n=14, scene=sc_nyala, tag="AFRICA · SUDAN", head="Drone hits UN guesthouse in Nyala",
         line="Staff inside, night of 2–3 Dec.", cert="REPORTED"),
    dict(n=15, scene=sc_mercosur, tag="AMERICAS · MONTEVIDEO", head="Mercosur summit amid Brazil–Canada rift",
         line="Lula to challenge partners Dec 3–4.", cert="REPORTED"),
]

ALSO_ON = [
    (16, "Germany summons Russian envoy"),
    (17, "Denmark–France nuclear deal"),
    (18, "Mackay quake, no tsunami"),
    (19, "Spain: Sánchez inquiry sought"),
    (20, "France: hottest year on record"),
    (21, "Trump signs 63 pardons"),
    (22, "Senate vessel rules 51–46"),
    (23, "Ford recalls ~704,000 vehicles"),
    (24, "Europa Clipper buzzes Earth"),
    (25, "Brazil GDP −0.4% in Q3"),
    (26, "Ohio recount: 2,500 ballots"),
    (27, "4 Syrian officers killed, Saudi"),
    (28, "Gaza oxygen stops, no diesel"),
    (29, "China LDMF stealth models"),
    (30, "Nvidia chips, Iranian satellite"),
    (31, "South Sudan: 20+ killed"),
    (32, "UAE quits Sudan Quad"),
    (33, "Ethiopia lifts Reporter ban"),
    (34, "WBBL Scorchers Super Over win"),
    (35, "Doncic 45-pt triple-double"),
    (36, "NZ $20m+ for Pacific drought"),
]

# map pin positions (x, y) as fractions of the map box, stories 1-15
PINS = {1: (0.575, 0.22), 2: (0.625, 0.40), 3: (0.86, 0.52), 4: (0.255, 0.31),
        5: (0.205, 0.38), 6: (0.71, 0.35), 7: (0.685, 0.42), 8: (0.83, 0.30),
        9: (0.56, 0.36), 10: (0.595, 0.48), 11: (0.50, 0.27), 12: (0.46, 0.20),
        13: (0.478, 0.32), 14: (0.545, 0.56), 15: (0.30, 0.74)}

# ---------- header ----------
y = 0
d.rectangle([0, 0, W, 28], fill=NAVY)
d.text((14, 6), "THE WORLD IN ONE DAY", font=F(SANS_B, 15), fill=(255, 255, 255))
rt = "36 STORIES · 7 REGIONS · EVERY ONE DATED THURSDAY"
d.text((W - 14 - text_w(rt, F(SANS_B, 13)), 7), rt, font=F(SANS_B, 13), fill=GOLD)
y = 28

center_text(y + 6, "Thursday 3 December 2026", F(SERIF_B, 56), INK)
y += 66
center_text(y, "Kyiv mall hit  ·  Tanker burns in Hormuz  ·  Record El Niño tops +2°C", F(LIB_SERIF_BI, 20), RED)
y += 28
d.line([14, y, W - 14, y], fill=INK, width=2)
y += 4

# ---------- numbers strip ----------
nums = [("24+", "killed in Ukraine"), ("3,915", "Nepal missing dead"), ("+2.05°C", "November heat"),
        ("$52,850", "Bitcoin, −10%+"), ("177–65", "India quota vote"), ("500", "Gaza troops / 60d")]
colw = (W - 28) / 6
for i, (big, lab) in enumerate(nums):
    cx = 14 + i * colw
    f_big = F(SERIF_B, 30)
    d.text((cx + (colw - text_w(big, f_big)) / 2, y), big, font=f_big, fill=RED)
    f_lab = F(SANS, 12)
    d.text((cx + (colw - text_w(lab, f_lab)) / 2, y + 34), lab, font=f_lab, fill=GREY)
y += 52
d.line([14, y, W - 14, y], fill=LINE, width=1)
y += 3

# ---------- region bar ----------
regions = [("EUROPE 8", (32, 92, 160)), ("MIDDLE EAST 5", (176, 92, 16)), ("AMERICAS 8", (24, 116, 64)),
           ("ASIA-PACIFIC 4", (110, 70, 150)), ("AFRICA 4", (178, 24, 32)), ("OCEANIA 3", (16, 130, 140)),
           ("WORLD 4", (90, 90, 90))]
x = 14
f_reg = F(SANS_B, 12)
for label, c in regions:
    wlab = text_w(label, f_reg) + 18
    d.rounded_rectangle([x, y, x + wlab, y + 19], 3, fill=c)
    d.text((x + 9, y + 3), label, font=f_reg, fill=(255, 255, 255))
    x += wlab + 6
y += 23

# ---------- UTC timeline ----------
tl = "THURSDAY IN UTC — 06:29 Paris custody · 07:01 El Niño record · 12:07 Mercosur rift · 16:59 EU visa curb · evening Huang grilled"
d.text((14, y), tl, font=F(SANS, 12), fill=GREY)
y += 20
d.line([14, y, W - 14, y], fill=INK, width=2)
y += 6

# ---------- lead row ----------
lead_top = y
lead_bottom = y
colw3 = (W - 28 - 16) / 3
for i, s in enumerate(LEADS):
    x = 14 + i * (colw3 + 8)
    s["scene"](x, y, colw3, 104)
    d.rectangle([x, y, x + colw3, y + 104], outline=INK, width=1)
    d.ellipse([x + 6, y + 6, x + 28, y + 28], fill=RED)
    fn = F(SANS_B, 13)
    d.text((x + 17 - text_w(str(s["n"]), fn) / 2, y + 9), str(s["n"]), font=fn, fill=(255, 255, 255))
    yy = y + 108
    d.text((x, yy), s["kicker"], font=F(SANS_B, 11), fill=RED)
    yy += 15
    d.text((x, yy), s["loc"], font=F(SANS_B, 11), fill=GREY)
    yy += 16
    for ln in wrap(s["head"], F(SERIF_B, 21), colw3, 2):
        d.text((x, yy), ln, font=F(SERIF_B, 21), fill=INK)
        yy += 24
    for ln in wrap(s["body"], F(SANS, 13), colw3, 2):
        d.text((x, yy), ln, font=F(SANS, 13), fill=(48, 48, 52))
        yy += 16
    yy += 2
    bw = badge(x, yy, s["cert"])
    d.text((x + bw + 6, yy + 1), s["src"], font=F(SANS, 11), fill=GREY)
    lead_bottom = max(lead_bottom, yy + 17)
y = lead_bottom + 8
d.line([14, y, W - 14, y], fill=LINE, width=1)
y += 6

# ---------- secondary grid 3 x 4 ----------
sec_top = y
cell_h = 80
for idx, s in enumerate(SECONDARY):
    r, c = divmod(idx, 3)
    x = 14 + c * (colw3 + 8)
    yy = sec_top + r * cell_h
    s["scene"](x, yy, 92, 62)
    d.rectangle([x, yy, x + 92, yy + 62], outline=INK, width=1)
    d.ellipse([x + 4, yy + 4, x + 22, yy + 22], fill=NAVY)
    fn = F(SANS_B, 11)
    d.text((x + 13 - text_w(str(s["n"]), fn) / 2, yy + 6), str(s["n"]), font=fn, fill=(255, 255, 255))
    tx = x + 98
    tw = colw3 - 98
    d.text((tx, yy), s["tag"], font=F(SANS_B, 10), fill=RED)
    bw2 = text_w(s["cert"], F(SANS_B, 10)) + 10
    badge(x + colw3 - bw2, yy - 1, s["cert"])
    ty = yy + 14
    for ln in wrap(s["head"], F(SERIF_B, 15), tw, 2):
        d.text((tx, ty), ln, font=F(SERIF_B, 15), fill=INK)
        ty += 17
    for ln in wrap(s["line"], F(SANS, 11), tw, 1):
        d.text((tx, ty), ln, font=F(SANS, 11), fill=(48, 48, 52))
        ty += 13
y = sec_top + 4 * cell_h + 4
d.line([14, y, W - 14, y], fill=LINE, width=1)
y += 6

# ---------- map + also-on ----------
map_top = y
map_w, map_h = 470, 128
d.text((14, y), "WHERE IT HAPPENED — pins match story numbers", font=F(SANS_B, 12), fill=NAVY)
my = y + 18
d.rectangle([14, my, 14 + map_w, my + map_h], fill=SEA, outline=INK)
continents = [
    [(0.03, 0.22), (0.16, 0.10), (0.30, 0.14), (0.32, 0.30), (0.26, 0.44), (0.20, 0.40), (0.12, 0.46), (0.05, 0.36)],
    [(0.22, 0.50), (0.32, 0.52), (0.34, 0.68), (0.28, 0.86), (0.24, 0.70), (0.21, 0.58)],
    [(0.45, 0.16), (0.55, 0.10), (0.60, 0.20), (0.56, 0.32), (0.48, 0.34), (0.44, 0.26)],
    [(0.47, 0.38), (0.60, 0.36), (0.63, 0.52), (0.57, 0.74), (0.51, 0.78), (0.47, 0.58)],
    [(0.58, 0.12), (0.82, 0.08), (0.92, 0.20), (0.88, 0.38), (0.76, 0.46), (0.68, 0.38), (0.60, 0.30)],
    [(0.76, 0.60), (0.90, 0.58), (0.93, 0.72), (0.82, 0.80), (0.75, 0.72)],
]
for poly in continents:
    d.polygon([(14 + px * map_w, my + py * map_h) for px, py in poly], fill=LAND, outline=(150, 138, 110))
for n, (px, py) in PINS.items():
    cx, cy = 14 + px * map_w, my + py * map_h
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255))
    fn = F(SANS_B, 9)
    d.text((cx - text_w(str(n), fn) / 2, cy - 5), str(n), font=fn, fill=(255, 255, 255))

ax = 14 + map_w + 16
d.text((ax, y), "ALSO ON THURSDAY — 21 MORE STORIES", font=F(SANS_B, 12), fill=NAVY)
ay = y + 18
half = (len(ALSO_ON) + 1) // 2
col_w2 = (W - 14 - ax) / 2
for j, (n, txt) in enumerate(ALSO_ON):
    cx = ax + (j // half) * col_w2
    cy = ay + (j % half) * 12
    d.text((cx, cy), f"{n}.", font=F(SANS_B, 9), fill=RED)
    d.text((cx + 20, cy), txt, font=F(SANS, 9), fill=(40, 40, 44))
y = map_top + 18 + map_h + 6
d.line([14, y, W - 14, y], fill=LINE, width=1)
y += 5

# ---------- date-check + sources + bottom bar ----------
dc = "DATE CHECK — left out as Wednesday's news: Supreme Court gun arguments · Epstein-files vote · Kenya first oil launch · Haaland's 100th home goal"
d.text((14, y), dc, font=F(SANS, 11), fill=GREY)
y += 16
src = "Sources: Reuters · AP · BBC · WMO · Euronews · Hindu BusinessLine   |   REPORTED = carried by wires · CLAIM = one side's account · FORECAST/PENDING = still to happen"
d.text((14, y), src, font=F(SANS, 10.5), fill=GREY)
y += 18
d.rectangle([0, H - 22, W, H], fill=NAVY)
center_text(H - 18, "THE WORLD IN ONE DAY · THURSDAY 3 DECEMBER 2026 · ONE PAGE", F(SANS_B, 12), (255, 255, 255))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
