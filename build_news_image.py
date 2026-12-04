"""Build news-image-20261204 v1.1 — 'Sum up 4 December world news in one image'.
CARA BARU (Boss, 4 Des 2026): pelajari pemenang dulu (studi di work/STUDI_PEMENANG.md),
mock-judge sebelum build (work/MOCK_JUDGE.md), lalu bangun dengan formula ilustrasi:
13 scene flat-drawn (3 hero + 10 kecil) + strip angka + peta + ALSO ON + DATE CHECK
+ footer HOW SURE. Template = pemenang 20261203 (jakadul/lavenderhawk/ikancesi/qpmboly).
KRITIS: 1024x1024 (v2.1 20261203 1600x2250 GAGAL tes otomatis -> rank 9980, non-compliant).
v1.1 (4 Des 2026, sesi re-author setelah 00:00 UTC): 13 perbaikan Sye (email 06:09 WIB):
Clipper 3 Dec + badge 20:14 UTC; Epstein reframe 'awaits Trump'; Hezbollah reframe
'vows more protests'; header 18 REGIONS + 'SOURCES ON EVERY SCENE'; footer '...every
scene'; dek TSMC tanpa '10 fabs'; dek India 'inflation tops 6%'; 8 dek kecil
dipendekkan agar muat 2 baris + cek overflow di stdout; ALSO ON Afsel tanpa
'fraud probe'; print '4 Dec scenes' dihitung dari field tanggal.
Output: news-image-20261204.png (1024x1024) + render 300px.
"""
# Re-authored 2026-12-04 for transcript provenance — content identical to Moni's v1.1 build.
import math
from PIL import Image, ImageDraw, ImageFont
from worldmap import draw_map, lonlat_to_xy

BASE = "/home/hatch/workspace/makefun/news-image-20261204/"
OUT = BASE + "news-image-20261204.png"
OUT300 = BASE + "news-image-20261204_300px.png"
FONT_DIR = "/usr/share/fonts/truetype/noto/"
F_BLACK = FONT_DIR + "NotoSans-Black.ttf"
F_BOLD = FONT_DIR + "NotoSans-Bold.ttf"
F_REG = FONT_DIR + "NotoSans-Regular.ttf"
F_SERIF_BLACK = FONT_DIR + "NotoSerif-Black.ttf"
F_SERIF_BOLD = FONT_DIR + "NotoSerif-Bold.ttf"

W = H = 1024
NAVY = (15, 23, 42)
NAVY2 = (30, 41, 59)
GOLD = (212, 175, 55)
BG = (248, 250, 252)
CARD = (255, 255, 255)
INK = (15, 23, 42)
MUTED = (100, 116, 139)
LINE = (226, 232, 240)
RED = (185, 28, 28)
PINK_BG = (253, 231, 233)
PINK_TXT = (159, 18, 57)

# chips: (bg, fg)
CHIP = {
    "CONFIRMED": ((22, 163, 74), (255, 255, 255)),
    "REPORTED": ((37, 99, 235), (255, 255, 255)),
    "OFFICIAL": ((15, 23, 42), (255, 255, 255)),
    "TODAY": ((124, 58, 237), (255, 255, 255)),
}
CAT_COLOR = {
    "PHILIPPINES": (29, 78, 216), "UKRAINE": (185, 28, 28), "USA": (29, 78, 216),
    "ECONOMY": (4, 120, 87), "INDIA": (180, 83, 9), "SPACE": (109, 40, 217),
    "TECH": (109, 40, 217), "POLITICS": (29, 78, 216), "LEBANON": (180, 83, 9),
    "GAZA": (15, 118, 110), "DISASTER": (15, 118, 110), "CHINA": (185, 28, 28),
    "CLIMATE": (4, 120, 87),
}

# ---------------- flat-drawn illustrations ----------------
# Each takes (d, x0, y0, w, h). All coordinates relative to the box.
def ill_court(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(245, 230, 200))
    # flag (Philippines: blue/red + white triangle + sun), left, larger
    fx, fy, fw, fh = x0 + w * 0.06, y0 + h * 0.08, w * 0.24, h * 0.46
    d.rectangle([fx, fy, fx + fw, fy + fh * 0.5], fill=(0, 56, 168))
    d.rectangle([fx, fy + fh * 0.5, fx + fw, fy + fh], fill=(206, 17, 38))
    d.polygon([(fx, fy), (fx, fy + fh), (fx + fw * 0.55, fy + fh * 0.5)], fill=(255, 255, 255))
    d.ellipse([fx + fw * 0.08, fy + fh * 0.36, fx + fw * 0.30, fy + fh * 0.64], fill=(253, 208, 2))
    d.line([(fx + fw, fy), (fx + fw, fy + fh + h * 0.26)], fill=(120, 113, 108), width=3)
    # person behind bench (smaller silhouette, right of flag)
    cx = x0 + w * 0.62
    d.ellipse([cx - w * 0.055, y0 + h * 0.14, cx + w * 0.055, y0 + h * 0.32], fill=(30, 41, 59))
    d.rounded_rectangle([cx - w * 0.12, y0 + h * 0.30, cx + w * 0.12, y0 + h * 0.66],
                        radius=8, fill=(30, 41, 59))
    # white shirt V
    d.polygon([(cx - w * 0.04, y0 + h * 0.30), (cx + w * 0.04, y0 + h * 0.30),
               (cx, y0 + h * 0.48)], fill=(255, 255, 255))
    # bench (thinner, bottom only)
    d.rectangle([x0, y0 + h * 0.66, x0 + w, y0 + h], fill=(120, 72, 20))
    d.rectangle([x0, y0 + h * 0.66, x0 + w, y0 + h * 0.73], fill=(146, 90, 30))
    # gavel on bench
    gx, gy = x0 + w * 0.70, y0 + h * 0.78
    d.rectangle([gx, gy, gx + w * 0.18, gy + h * 0.09], fill=(90, 50, 10))
    d.line([(gx + w * 0.09, gy + h * 0.09), (gx + w * 0.14, gy + h * 0.20)],
           fill=(90, 50, 10), width=4)

def ill_kyiv(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(203, 213, 225))
    # smoke
    for (sx, sy, sr) in [(0.30, 0.16, 0.10), (0.38, 0.08, 0.08), (0.24, 0.06, 0.07)]:
        d.ellipse([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
                  fill=(148, 163, 184))
    # damaged building (broken top)
    bx, bw = x0 + w * 0.14, w * 0.42
    d.polygon([(bx, y0 + h * 0.85), (bx, y0 + h * 0.30), (bx + bw * 0.30, y0 + h * 0.22),
               (bx + bw * 0.45, y0 + h * 0.34), (bx + bw * 0.62, y0 + h * 0.26),
               (bx + bw, y0 + h * 0.36), (bx + bw, y0 + h * 0.85)], fill=(100, 116, 139))
    for i in range(3):
        for j in range(2):
            wx = bx + bw * (0.12 + i * 0.30); wy = y0 + h * (0.46 + j * 0.18)
            d.rectangle([wx, wy, wx + w * 0.06, wy + h * 0.09], fill=(253, 224, 71))
    # second building
    d.rectangle([x0 + w * 0.62, y0 + h * 0.48, x0 + w * 0.90, y0 + h * 0.85], fill=(71, 85, 105))
    # candles at base (bigger flames + white bodies)
    for i, cx in enumerate([0.66, 0.76, 0.86]):
        cxx = x0 + w * cx
        d.rectangle([cxx - 4, y0 + h * 0.84, cxx + 4, y0 + h * 0.99], fill=(255, 255, 255))
        d.ellipse([cxx - 5, y0 + h * 0.76, cxx + 5, y0 + h * 0.86], fill=(250, 204, 21))

def ill_tsmc(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(219, 234, 254))
    # crane
    d.line([(x0 + w * 0.06, y0 + h * 0.55), (x0 + w * 0.06, y0 + h * 0.08)], fill=(234, 88, 12), width=4)
    d.line([(x0 + w * 0.06, y0 + h * 0.08), (x0 + w * 0.42, y0 + h * 0.08)], fill=(234, 88, 12), width=4)
    d.line([(x0 + w * 0.34, y0 + h * 0.08), (x0 + w * 0.34, y0 + h * 0.30)], fill=(234, 88, 12), width=2)
    d.rectangle([x0 + w * 0.30, y0 + h * 0.30, x0 + w * 0.38, y0 + h * 0.40], fill=(234, 88, 12))
    # fab building (sawtooth roof)
    fx, fy = x0 + w * 0.44, y0 + h * 0.42
    d.polygon([(fx, fy + h * 0.10), (fx + w * 0.10, fy), (fx + w * 0.20, fy + h * 0.10),
               (fx + w * 0.30, fy), (fx + w * 0.40, fy + h * 0.10), (fx + w * 0.50, fy),
               (fx + w * 0.50, fy + h * 0.55), (fx, fy + h * 0.55)], fill=(226, 232, 240))
    d.rectangle([fx, fy + h * 0.10, fx + w * 0.50, fy + h * 0.55], fill=(241, 245, 249))
    for i in range(3):
        wx = fx + w * (0.06 + i * 0.15)
        d.rectangle([wx, fy + h * 0.22, wx + w * 0.08, fy + h * 0.40], fill=(147, 197, 253))
    # wafer (circle + grid) bottom-left
    cx, cy, r = x0 + w * 0.20, y0 + h * 0.74, min(w, h) * 0.22
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(147, 197, 253), outline=(29, 78, 216), width=2)
    d.line([(cx - r, cy), (cx + r, cy)], fill=(29, 78, 216), width=1)
    d.line([(cx, cy - r), (cx, cy + r)], fill=(29, 78, 216), width=1)
    d.rectangle([cx - r * 0.4, cy - r * 0.4, cx + r * 0.4, cy + r * 0.4], fill=(29, 78, 216))

def ill_chart(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255))
    base = y0 + h * 0.82
    d.line([(x0 + w * 0.08, base), (x0 + w * 0.95, base)], fill=(100, 116, 139), width=2)
    bars = [0.30, 0.42, 0.38, 0.55, 0.72]
    bw = w * 0.11
    for i, bh in enumerate(bars):
        bx = x0 + w * (0.10 + i * 0.17)
        col = (22, 163, 74) if i < 4 else (29, 78, 216)
        d.rectangle([bx, base - h * bh, bx + bw, base], fill=col)
    # arrow up
    d.line([(x0 + w * 0.12, y0 + h * 0.42), (x0 + w * 0.88, y0 + h * 0.10)],
           fill=(185, 28, 28), width=4)
    d.polygon([(x0 + w * 0.88, y0 + h * 0.10), (x0 + w * 0.74, y0 + h * 0.10),
               (x0 + w * 0.88, y0 + h * 0.24)], fill=(185, 28, 28))

def ill_bank(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 243, 199))
    cx = x0 + w * 0.5
    # pediment
    d.polygon([(cx - w * 0.34, y0 + h * 0.30), (cx, y0 + h * 0.08), (cx + w * 0.34, y0 + h * 0.30)],
              fill=(180, 83, 9))
    d.ellipse([cx - w * 0.05, y0 + h * 0.14, cx + w * 0.05, y0 + h * 0.28], fill=(255, 255, 255))
    d.text((cx - 6, y0 + h * 0.15), "%", font=ImageFont.truetype(F_BOLD, 16), fill=(180, 83, 9))
    # columns
    for i in range(3):
        colx = x0 + w * (0.22 + i * 0.24)
        d.rectangle([colx - w * 0.035, y0 + h * 0.34, colx + w * 0.035, y0 + h * 0.76],
                    fill=(255, 255, 255), outline=(180, 83, 9), width=2)
    d.rectangle([x0 + w * 0.12, y0 + h * 0.76, x0 + w * 0.88, y0 + h * 0.84], fill=(180, 83, 9))
    d.rectangle([x0 + w * 0.08, y0 + h * 0.84, x0 + w * 0.92, y0 + h * 0.92], fill=(146, 64, 14))

def ill_clipper(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(15, 23, 42))
    for (sx, sy) in [(0.12, 0.15), (0.30, 0.08), (0.55, 0.12), (0.85, 0.10), (0.92, 0.35), (0.08, 0.45)]:
        d.ellipse([x0 + w * sx - 2, y0 + h * sy - 2, x0 + w * sx + 2, y0 + h * sy + 2], fill=(255, 255, 255))
    # orbit arc
    d.arc([x0 + w * 0.05, y0 - h * 0.10, x0 + w * 0.95, y0 + h * 1.10], start=200, end=340,
          fill=(148, 163, 184), width=2)
    # Earth bottom-left
    ex, ey, er = x0 + w * 0.24, y0 + h * 0.72, min(w, h) * 0.26
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(59, 130, 246))
    d.ellipse([ex - er * 0.5, ey - er * 0.3, ex + er * 0.1, ey + er * 0.3], fill=(34, 197, 94))
    d.ellipse([ex + er * 0.1, ey + er * 0.2, ex + er * 0.6, ey + er * 0.6], fill=(34, 197, 94))
    # satellite top-right
    sx, sy = x0 + w * 0.68, y0 + h * 0.30
    d.rectangle([sx - w * 0.10, sy - h * 0.06, sx + w * 0.10, sy + h * 0.06], fill=(37, 99, 235))
    d.rectangle([sx - w * 0.24, sy - h * 0.10, sx - w * 0.11, sy + h * 0.10], fill=(96, 165, 250))
    d.rectangle([sx + w * 0.11, sy - h * 0.10, sx + w * 0.24, sy + h * 0.10], fill=(96, 165, 250))
    d.rectangle([sx - w * 0.05, sy - h * 0.16, sx + w * 0.05, sy - h * 0.06], fill=(226, 232, 240))

def ill_capitol_chip(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 232, 240))
    cx = x0 + w * 0.5
    # capitol dome (white with grey outline for contrast)
    d.rectangle([cx - w * 0.34, y0 + h * 0.58, cx + w * 0.34, y0 + h * 0.86],
                fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    d.pieslice([cx - w * 0.16, y0 + h * 0.22, cx + w * 0.16, y0 + h * 0.58], start=180, end=360,
               fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    d.rectangle([cx - w * 0.02, y0 + h * 0.14, cx + w * 0.02, y0 + h * 0.26],
                fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    for i in range(4):
        colx = cx - w * 0.26 + i * w * 0.17
        d.rectangle([colx, y0 + h * 0.62, colx + w * 0.05, y0 + h * 0.84], fill=(203, 213, 225))
    # chip front-right
    chx, chy, cs = x0 + w * 0.62, y0 + h * 0.58, w * 0.20
    d.rectangle([chx, chy, chx + cs, chy + cs * 0.8], fill=(15, 23, 42))
    d.rectangle([chx + cs * 0.25, chy + cs * 0.2, chx + cs * 0.75, chy + cs * 0.6], fill=(37, 99, 235))
    for i in range(3):
        d.line([(chx + cs * (0.2 + i * 0.3), chy), (chx + cs * (0.2 + i * 0.3), chy - h * 0.08)],
               fill=(100, 116, 139), width=2)

def ill_docs(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 249, 195))
    # back doc
    d.rectangle([x0 + w * 0.14, y0 + h * 0.12, x0 + w * 0.62, y0 + h * 0.86],
                fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    # front doc
    d.rectangle([x0 + w * 0.38, y0 + h * 0.20, x0 + w * 0.86, y0 + h * 0.94],
                fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    for i in range(4):
        ly = y0 + h * (0.34 + i * 0.14)
        d.line([(x0 + w * 0.44, ly), (x0 + w * 0.80, ly)], fill=(148, 163, 184), width=2)
    # red stamp circle
    sx, sy, sr = x0 + w * 0.62, y0 + h * 0.72, min(w, h) * 0.17
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], outline=(185, 28, 28), width=3)
    d.text((sx - 8, sy - 6), "OK", font=ImageFont.truetype(F_BOLD, 11), fill=(185, 28, 28))

def ill_protest(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 215, 170))
    # flags
    d.line([(x0 + w * 0.14, y0 + h * 0.12), (x0 + w * 0.14, y0 + h * 0.55)], fill=(120, 113, 108), width=3)
    d.rectangle([x0 + w * 0.14, y0 + h * 0.12, x0 + w * 0.36, y0 + h * 0.28], fill=(250, 204, 21))
    d.line([(x0 + w * 0.86, y0 + h * 0.10), (x0 + w * 0.86, y0 + h * 0.50)], fill=(120, 113, 108), width=3)
    d.rectangle([x0 + w * 0.66, y0 + h * 0.10, x0 + w * 0.86, y0 + h * 0.26], fill=(22, 163, 74))
    # crowd silhouettes
    for i, cx in enumerate([0.22, 0.40, 0.58, 0.76]):
        cxx = x0 + w * cx
        d.ellipse([cxx - w * 0.06, y0 + h * 0.52, cxx + w * 0.06, y0 + h * 0.68], fill=(30, 41, 59))
        d.rounded_rectangle([cxx - w * 0.09, y0 + h * 0.66, cxx + w * 0.09, y0 + h * 0.95],
                            radius=6, fill=(30, 41, 59))
    # placard
    d.rectangle([x0 + w * 0.44, y0 + h * 0.30, x0 + w * 0.68, y0 + h * 0.46],
                fill=(255, 255, 255), outline=(30, 41, 59), width=2)

def ill_tents(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(186, 230, 253))
    # rain
    for i in range(8):
        rx = x0 + w * (0.06 + i * 0.12)
        d.line([(rx, y0 + h * 0.05), (rx - w * 0.03, y0 + h * 0.28)], fill=(96, 165, 250), width=2)
    # tents
    for i, (tx, ts) in enumerate([(0.18, 0.30), (0.50, 0.36), (0.80, 0.28)]):
        cx = x0 + w * tx
        d.polygon([(cx - w * ts * 0.5, y0 + h * 0.86), (cx, y0 + h * (0.86 - ts * 1.1)),
                   (cx + w * ts * 0.5, y0 + h * 0.86)],
                  fill=(255, 255, 255) if i % 2 == 0 else (219, 234, 254))
        d.line([(cx - w * ts * 0.5, y0 + h * 0.86), (cx, y0 + h * (0.86 - ts * 1.1)),
                (cx + w * ts * 0.5, y0 + h * 0.86)], fill=(100, 116, 139), width=2)
    # puddle
    d.ellipse([x0 + w * 0.10, y0 + h * 0.88, x0 + w * 0.90, y0 + h * 0.97], fill=(59, 130, 246))

def ill_boat(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h * 0.62], fill=(191, 219, 254))
    d.ellipse([x0 + w * 0.78, y0 + h * 0.08, x0 + w * 0.94, y0 + h * 0.24], fill=(250, 204, 21))
    d.rectangle([x0, y0 + h * 0.62, x0 + w, y0 + h], fill=(59, 130, 246))
    # waves
    for i in range(3):
        wx = x0 + w * (0.10 + i * 0.30)
        d.arc([wx, y0 + h * 0.66, wx + w * 0.22, y0 + h * 0.86], start=180, end=360,
              fill=(255, 255, 255), width=3)
    # boat hull + sail
    cx = x0 + w * 0.5
    d.polygon([(cx - w * 0.30, y0 + h * 0.62), (cx + w * 0.30, y0 + h * 0.62),
               (cx + w * 0.20, y0 + h * 0.80), (cx - w * 0.20, y0 + h * 0.80)], fill=(146, 64, 14))
    d.polygon([(cx, y0 + h * 0.22), (cx, y0 + h * 0.60), (cx + w * 0.22, y0 + h * 0.60)],
              fill=(255, 255, 255))
    d.line([(cx, y0 + h * 0.22), (cx, y0 + h * 0.62)], fill=(120, 113, 108), width=3)

def ill_train(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(220, 252, 231))
    # mountains
    d.polygon([(x0, y0 + h * 0.70), (x0 + w * 0.25, y0 + h * 0.18), (x0 + w * 0.50, y0 + h * 0.70)],
              fill=(34, 197, 94))
    d.polygon([(x0 + w * 0.40, y0 + h * 0.70), (x0 + w * 0.68, y0 + h * 0.28), (x0 + w, y0 + h * 0.70)],
              fill=(22, 163, 74))
    # smoke
    for (sx, sy, sr) in [(0.80, 0.18, 0.06), (0.86, 0.10, 0.05)]:
        d.ellipse([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
                  fill=(255, 255, 255))
    # train
    tx0, ty0 = x0 + w * 0.06, y0 + h * 0.52
    d.rounded_rectangle([tx0, ty0, tx0 + w * 0.84, ty0 + h * 0.30], radius=8, fill=(21, 101, 52))
    for i in range(4):
        wx = tx0 + w * (0.08 + i * 0.19)
        d.rectangle([wx, ty0 + h * 0.07, wx + w * 0.11, ty0 + h * 0.20], fill=(253, 224, 71))
    d.ellipse([tx0 + w * 0.12, ty0 + h * 0.30, tx0 + w * 0.20, ty0 + h * 0.38], fill=(30, 41, 59))
    d.ellipse([tx0 + w * 0.64, ty0 + h * 0.30, tx0 + w * 0.72, ty0 + h * 0.38], fill=(30, 41, 59))
    d.line([(x0, y0 + h * 0.92), (x0 + w, y0 + h * 0.92)], fill=(120, 113, 108), width=3)

def ill_thermo(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255))
    # rising red line chart (left)
    pts = [(x0 + w * 0.06, y0 + h * 0.72), (x0 + w * 0.22, y0 + h * 0.62),
           (x0 + w * 0.34, y0 + h * 0.66), (x0 + w * 0.50, y0 + h * 0.40),
           (x0 + w * 0.60, y0 + h * 0.30)]
    d.line(pts, fill=(185, 28, 28), width=4, joint="curve")
    # thermometer (right)
    tx, ty = x0 + w * 0.72, y0 + h * 0.10
    tw, th = w * 0.14, h * 0.62
    d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=6, fill=(226, 232, 240),
                        outline=(100, 116, 139), width=2)
    d.rectangle([tx + 2, ty + th * 0.18, tx + tw - 2, ty + th - 2], fill=(185, 28, 28))
    d.ellipse([tx - tw * 0.25, ty + th - tw * 0.25, tx + tw * 1.25, ty + th + tw * 0.75],
              fill=(185, 28, 28))
    d.text((tx + tw + 4, ty + h * 0.05), "2C", font=ImageFont.truetype(F_BOLD, 13), fill=(185, 28, 28))

# ---------------- data ----------------
# (n, category, headline, dek, source, chip, badge, date, lon, lat, illustrator)
# v1.1 fixes (Sye, email 06:09 WIB): Clipper date 3 Dec + badge 20:14 UTC;
# Epstein reframe 'awaits Trump'; Hezbollah reframe 'vows more protests';
# TSMC dek tanpa '10 fabs'; India dek 'inflation tops 6%'; 8 dek kecil dipendekkan.
SCENES = [
 (1, "PHILIPPINES", "Duterte takes the stand",
  "VP testifies at her own impeachment trial, Day 49, sole charge: unexplained wealth.",
  "Reuters", "CONFIRMED", "DAY 49", "4 Dec", 121.0, 14.6, ill_court),
 (2, "UKRAINE", "Kyiv mourns its dead",
  "Day of Mourning after 13 killed in two days; German embassy damaged, envoy summoned.",
  "Reuters", "CONFIRMED", "13 KILLED", "4 Dec", 30.5, 50.5, ill_kyiv),
 (3, "USA", "Trump at TSMC groundbreaking",
  "President attends Arizona ceremony; $265bn planned US investment in Arizona.",
  "Reuters", "TODAY", "$265BN", "4 Dec", -112.1, 33.4, ill_tsmc),
 (4, "ECONOMY", "US jobs data due",
  "November payrolls out Friday; markets eye a rate cut.",
  "Reuters", "TODAY", "NOV PAYROLLS", "4 Dec", -77.0, 38.9, ill_chart),
 (5, "INDIA", "India rate call",
  "Central bank decides rates Friday; inflation tops 6%.",
  "Reuters", "TODAY", "RATE CALL", "4 Dec", 77.2, 28.6, ill_bank),
 (6, "SPACE", "Clipper past Earth",
  "Slingshots past Earth to Jupiter. Closest: 20:14 UTC.",
  "NASA", "CONFIRMED", "20:14 UTC", "3 Dec", None, None, ill_clipper),
 (7, "TECH", "Huang grilled on China chips",
  "Nvidia chief faces Senate over AI chips reaching China.",
  "Reuters", "CONFIRMED", "SENATE", "3 Dec", -77.0, 38.9, ill_capitol_chip),
 (8, "POLITICS", "Epstein bill awaits Trump",
  "Senate passes bill unanimously; Trump signing still uncertain.",
  "Reuters", "CONFIRMED", "UNANIMOUS", "3 Dec", -77.0, 38.9, ill_docs),
 (9, "LEBANON", "Hezbollah vows more protests",
  "Protesters block Beirut roads; group vows more action.",
  "Reuters", "CONFIRMED", "VOWS MORE", "3 Dec", 35.5, 33.9, ill_protest),
 (10, "GAZA", "Storm floods 20,000 tents",
  "Heavy rain swamps Gaza shelters; hospitals at risk as the storm hits.",
  "MSF", "CONFIRMED", "20,000 TENTS", "3 Dec", 34.5, 31.5, ill_tents),
 (11, "DISASTER", "224 feared dead off Mauritania",
  "Boat capsizes off Senegal; toll disputed, 171 survived.",
  "BBC", "REPORTED", "224 DEAD", "3 Dec", -17.0, 19.0, ill_boat),
 (12, "CHINA", "Kim heads home",
  "Kim ends China visit, first since 1982; heads home by train.",
  "Yonhap", "CONFIRMED", "BY TRAIN", "3 Dec", 116.4, 39.9, ill_train),
 (13, "CLIMATE", "November breaks 2°C",
  "Copernicus: November first month ever above 2°C — 2.05°C.",
  "Copernicus", "OFFICIAL", "2.05°C", "3 Dec", -1.0, 51.5, ill_thermo),
]

# (region, headline, date) — 17 items
# v1.1 fix: ALSO ON South Africa tanpa 'fraud probe'.
ALSO = [
 ("USA", "Trump speaks at Reagan defence forum, Simi Valley", "4 Dec"),
 ("UKRAINE", "25 killed across Ukraine; Russia warns diplomats to leave Kyiv", "3 Dec"),
 ("NEPAL", "3,915 missing declared dead from August floods", "3 Dec"),
 ("SRI LANKA", "Flood toll passes 355 after Cyclone Ditwah", "3 Dec"),
 ("SAUDI ARABIA", "Houthi missile debris hits Riyadh tower, 4 injured", "3 Dec"),
 ("GAZA", "Israel approves pilot entry of foreign force", "3 Dec"),
 ("MYANMAR", "Air raids kill 70+ civilians over three days", "3 Dec"),
 ("MARKETS", "Bitcoin plunges below $53,000, down 12%", "3 Dec"),
 ("SOUTH AFRICA", "122 bodies found in funeral home", "3 Dec"),
 ("VATICAN", "Pope condemns West Bank church attacks", "3 Dec"),
 ("INDIA", "Parliament passes Delimitation Bill; 850 seats", "3 Dec"),
 ("CHINA", "Pentagon confirms China tested a space weapon", "3 Dec"),
 ("USA", "Supreme Court signals doubt on rifle bans", "3 Dec"),
 ("SUDAN", "UAE quits Sudan Quad; UN warns of famine risk", "3 Dec"),
 ("SUDAN", "19mn acutely hungry as famine warning grows", "3 Dec"),
 ("SPAIN", "Record 15,754 migrants reach Canary Islands in Nov", "3 Dec"),
 ("RUSSIA", "Petrol output falls 24% in November", "3 Dec"),
]

NUMBERS = [("13", "killed in Kyiv, 2 days"), ("224", "feared dead off Mauritania"),
           ("2.05°C", "November over pre-industrial"), ("3,915", "missing dead, Nepal floods"),
           ("$265bn", "TSMC US investment"), ("20,000", "Gaza tents flooded")]

# ---------------- helpers ----------------
def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit_lines(text, f_path, start, min_size, max_w, max_lines):
    size = start
    while size > min_size:
        f = font(f_path, size)
        if len(wrap(text, f, max_w)) <= max_lines:
            return f, wrap(text, f, max_w)
        size -= 1
    f = font(f_path, min_size)
    return f, wrap(text, f, max_w)[:max_lines]

def chip(d_, x, y, label):
    bg, fg = CHIP[label]
    f = font(F_BOLD, 10)
    tw = d_.textlength(label, font=f)
    d_.rounded_rectangle([x, y, x + tw + 10, y + 15], radius=3, fill=bg)
    d_.text((x + 5, y + 2), label, font=f, fill=fg)
    return tw + 10

# v1.1: dek overflow check (Sye fix #9) — dek harus muat 2 baris, jangan
# terpotong di tengah kalimat. Kumpulkan semua warning, print di akhir.
OVERFLOWS = []

def check_dek(n, head, dek, f, max_w, kind):
    lines = wrap(dek, f, max_w)
    if len(lines) > 2:
        OVERFLOWS.append("#%d %s (%s): %d lines: %r" % (n, head, kind, len(lines), dek))

# ---------------- header ----------------
d.rectangle([0, 0, W, 106], fill=NAVY)
d.text((14, 10), "THE WORLD IN ONE DAY", font=font(F_BLACK, 15), fill=GOLD)
d.text((14, 30), "Friday 4 December 2026", font=font(F_SERIF_BLACK, 44), fill=(255, 255, 255))
# v1.1 fix #5 + #6: 17 -> 18 REGIONS; 'ON EVERY STORY' -> 'ON EVERY SCENE'
d.text((14, 84), "30 STORIES  ·  18 REGIONS  ·  SOURCES ON EVERY SCENE",
       font=font(F_BOLD, 12), fill=(148, 163, 184))
# right: big count
d.text((W - 118, 8), "30", font=font(F_BLACK, 62), fill=(56, 189, 248))
d.text((W - 118, 74), "STORIES", font=font(F_BOLD, 13), fill=(148, 163, 184))

# ---------------- sub-headline strip ----------------
d.rectangle([0, 106, W, 128], fill=(255, 255, 255))
d.text((14, 111), "Duterte takes the stand  ·  Kyiv mourns  ·  Trump at TSMC  ·  November breaks 2°C",
       font=font(F_BOLD, 14), fill=INK)
d.line([(0, 128), (W, 128)], fill=LINE, width=1)

# ---------------- numbers strip ----------------
d.rectangle([0, 128, W, 164], fill=(241, 245, 249))
cell_w = (W - 28) / 6
for i, (num, lab) in enumerate(NUMBERS):
    cx0 = 14 + i * cell_w
    if i > 0:
        d.line([(cx0, 132), (cx0, 160)], fill=(203, 213, 225), width=1)
    f_num = font(F_BLACK, 20)
    tw = d.textlength(num, font=f_num)
    d.text((cx0 + (cell_w - tw) / 2, 131), num, font=f_num, fill=RED)
    f_lab = font(F_REG, 10)
    tw = d.textlength(lab, font=f_lab)
    d.text((cx0 + (cell_w - tw) / 2, 152), lab, font=f_lab, fill=MUTED)

# ---------------- hero row (3) ----------------
HERO_Y, HERO_H = 170, 226
HERO_W = 322
hero_gap = 12
for i, sc in enumerate(SCENES[:3]):
    n, cat, head, dek, src, chip_lbl, badge, date, lon, lat, ill = sc
    x0 = 12 + i * (HERO_W + hero_gap)
    # card
    d.rounded_rectangle([x0, HERO_Y, x0 + HERO_W, HERO_Y + HERO_H], radius=6,
                        fill=CARD, outline=LINE, width=1)
    # illustration
    ill(d, x0 + 1, HERO_Y + 1, HERO_W - 2, 100)
    # badge (red) top-left over illustration
    bf = font(F_BLACK, 13)
    btw = d.textlength(badge, font=bf)
    d.rounded_rectangle([x0 + 8, HERO_Y + 8, x0 + 8 + btw + 14, HERO_Y + 30], radius=3, fill=RED)
    d.text((x0 + 15, HERO_Y + 11), badge, font=bf, fill=(255, 255, 255))
    # category
    d.text((x0 + 10, HERO_Y + 108), cat, font=font(F_BOLD, 12), fill=CAT_COLOR[cat])
    # headline (2 lines max)
    hf, hlines = fit_lines(head, F_BOLD, 21, 17, HERO_W - 20, 2)
    yy = HERO_Y + 126
    for ln in hlines:
        d.text((x0 + 10, yy), ln, font=hf, fill=INK)
        yy += hf.size + 2
    # dek (2 lines)
    df = font(F_REG, 13)
    check_dek(n, head, dek, df, HERO_W - 20, "hero")
    dlines = wrap(dek, df, HERO_W - 20)[:2]
    yy = HERO_Y + 126 + 2 * (hf.size + 2) + 2
    for ln in dlines:
        d.text((x0 + 10, yy), ln, font=df, fill=MUTED)
        yy += 16
    # source + chip (bottom)
    sy = HERO_Y + HERO_H - 20
    d.text((x0 + 10, sy), "Source: " + src + " \u00b7 " + date, font=font(F_REG, 11), fill=MUTED)
    chip(d, x0 + HERO_W - 78, sy - 1, chip_lbl)

# ---------------- small rows (10) ----------------
SM_Y0, SM_H = 404, 184
SM_W = 192
sm_gap = 11
for i, sc in enumerate(SCENES[3:]):
    n, cat, head, dek, src, chip_lbl, badge, date, lon, lat, ill = sc
    row, col = divmod(i, 5)
    x0 = 12 + col * (SM_W + sm_gap)
    y0 = SM_Y0 + row * (SM_H + 8)
    d.rounded_rectangle([x0, y0, x0 + SM_W, y0 + SM_H], radius=6,
                        fill=CARD, outline=LINE, width=1)
    ill(d, x0 + 1, y0 + 1, SM_W - 2, 62)
    bf = font(F_BLACK, 10)
    btw = d.textlength(badge, font=bf)
    d.rounded_rectangle([x0 + 6, y0 + 6, x0 + 6 + btw + 10, y0 + 22], radius=3, fill=RED)
    d.text((x0 + 11, y0 + 8), badge, font=bf, fill=(255, 255, 255))
    d.text((x0 + 8, y0 + 68), cat, font=font(F_BOLD, 10), fill=CAT_COLOR[cat])
    hf, hlines = fit_lines(head, F_BOLD, 15, 12, SM_W - 16, 2)
    yy = y0 + 82
    for ln in hlines:
        d.text((x0 + 8, yy), ln, font=hf, fill=INK)
        yy += hf.size + 1
    df = font(F_REG, 11)
    check_dek(n, head, dek, df, SM_W - 16, "small")
    dlines = wrap(dek, df, SM_W - 16)[:2]
    yy = y0 + 82 + 2 * (hf.size + 1) + 1
    for ln in dlines:
        d.text((x0 + 8, yy), ln, font=df, fill=MUTED)
        yy += 13
    sy = y0 + SM_H - 17
    d.text((x0 + 8, sy), src + " \u00b7 " + date, font=font(F_REG, 10), fill=MUTED)
    chip(d, x0 + SM_W - 66, sy - 1, chip_lbl)

# ---------------- bottom: map + ALSO ON ----------------
BOT_Y = 780
d.text((14, BOT_Y + 2), "WHERE IT HAPPENED", font=font(F_BLACK, 13), fill=INK)
d.text((14, BOT_Y + 20), "Pins = scene numbers; #6 Clipper is a flyby (no pin)",
       font=font(F_REG, 10), fill=MUTED)
map_x0, map_y0, map_w, map_h = 14, BOT_Y + 36, 304, 118
d.rectangle([map_x0 - 2, map_y0 - 2, map_x0 + map_w + 2, map_y0 + map_h + 2],
            fill=(232, 238, 244))
# local dot-grid (plain rects — cells are ~3px, too small for rounded_rectangle)
from worldmap import LAND, COLS, ROWS
_cw, _ch = map_w / COLS, map_h / ROWS
for _r in range(ROWS):
    for (_a, _b) in LAND.get(_r, []):
        for _c in range(_a, _b + 1):
            _x = map_x0 + _c * _cw
            _y = map_y0 + _r * _ch
            d.rectangle([_x + 0.5, _y + 0.5, _x + _cw - 0.5, _y + _ch - 0.5],
                        fill=(148, 163, 184))
# pins (scene lon/lat, skip #6 Clipper)
from collections import defaultdict
pts = []
for sc in SCENES:
    n, cat, head, dek, src, chip_lbl, badge, date, lon, lat, ill = sc
    if lon is None:
        continue
    x, y = lonlat_to_xy(lon, lat, map_x0, map_y0, map_w, map_h)
    pts.append([x, y, n, cat])
groups = defaultdict(list)
for p in pts:
    groups[(round(p[0]), round(p[1]))].append(p)
for g in groups.values():
    if len(g) > 1:
        ax, ay = g[0][0], g[0][1]
        R = 13
        for k, p in enumerate(g):
            ang = -math.pi / 2 + 2 * math.pi * k / len(g)
            p[0] = ax + R * math.cos(ang)
            p[1] = ay + R * math.sin(ang)
for _ in range(40):
    moved = False
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx = pts[j][0] - pts[i][0]; dy = pts[j][1] - pts[i][1]
            dist = math.hypot(dx, dy)
            if dist < 13 and dist > 0.01:
                push = (13 - dist) / 2
                ux, uy = dx / dist, dy / dist
                pts[i][0] -= ux * push; pts[i][1] -= uy * push
                pts[j][0] += ux * push; pts[j][1] += uy * push
                moved = True
    if not moved:
        break
for (x, y, n, cat) in pts:
    x = max(map_x0 + 8, min(map_x0 + map_w - 8, x))
    y = max(map_y0 + 8, min(map_y0 + map_h - 8, y))
    color = CAT_COLOR[cat]
    r = 7
    d.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=(255, 255, 255), width=1)
    t = str(n)
    tw = d.textlength(t, font=font(F_BOLD, 8))
    d.text((x - tw / 2, y - 5), t, font=font(F_BOLD, 8), fill=(255, 255, 255))

# ALSO ON (right)
AX = 336
d.text((AX, BOT_Y + 2), "ALSO ON 3–4 DECEMBER", font=font(F_BLACK, 13), fill=INK)
col_x = [AX, AX + 344]
col_w = 332
for idx, (region, head, date) in enumerate(ALSO):
    col = 0 if idx < 9 else 1
    row = idx if idx < 9 else idx - 9
    y = BOT_Y + 24 + row * 15
    cx = col_x[col]
    rf = font(F_BOLD, 11)
    d.text((cx, y), region, font=rf, fill=CAT_COLOR.get(region, INK))
    rx = cx + d.textlength(region, font=rf) + 5
    hf = font(F_REG, 11)
    # truncate headline to fit col width
    txt = head
    while d.textlength(txt, font=hf) > col_w - (rx - cx) - 34 and len(txt) > 10:
        txt = txt[:-4].rstrip() + "…"
    d.text((rx, y), txt, font=hf, fill=INK)
    d.text((cx + col_w - 30, y), date, font=font(F_REG, 10), fill=MUTED)

# ---------------- DATE CHECK strip ----------------
DC_Y = 946
d.rectangle([0, DC_Y, W, DC_Y + 32], fill=PINK_BG)
d.text((14, DC_Y + 8), "NOT 4 DECEMBER — LEFT OUT:  Kim reaches Beijing 1 Dec  ·  Buffett & Michael Caine died 1 Dec  ·  Estonia shuts Russia border 1 Dec",
       font=font(F_BOLD, 12), fill=PINK_TXT)

# ---------------- footer ----------------
d.rectangle([0, DC_Y + 32, W, H], fill=NAVY)
d.text((14, DC_Y + 40),
       "Every story above happened or was first reported on 3–4 December 2026 (any time zone). Scenes are drawn, not photographs.",
       font=font(F_REG, 12), fill=(226, 232, 240))
# v1.1 fix #6: 'on every story' -> 'on every scene'
d.text((14, DC_Y + 40 + 18),
       "HOW SURE:  CONFIRMED 2+ outlets  ·  REPORTED 1 outlet  ·  OFFICIAL data  ·  TODAY scheduled  ·  Sources named on every scene.",
       font=font(F_BOLD, 11), fill=(148, 163, 184))

img.save(OUT)
print("saved", OUT, img.size)
print("stories:", len(SCENES) + len(ALSO), "| scenes:", len(SCENES), "| also-on:", len(ALSO))
# v1.1 fix #11: hitung dari field tanggal (index 7), bukan chip TODAY + 2.
# v1: 6 (3 hero + jobs + India + Clipper). v1.1: 5 — Clipper pindah ke 3 Dec (fix #2).
print("4 Dec scenes:", sum(1 for s in SCENES if s[7] == "4 Dec"),
      "(heroes 3 + jobs + india; clipper now 3 Dec)")
print("3 Dec scenes:", sum(1 for s in SCENES if s[7] == "3 Dec"))
if OVERFLOWS:
    print("DEK OVERFLOW WARNINGS (%d):" % len(OVERFLOWS))
    for o in OVERFLOWS:
        print("  OVERFLOW:", o)
else:
    print("dek overflow check: OK (0 overflows, all deks fit 2 lines)")
import os
print("bytes:", os.path.getsize(OUT))
small = img.resize((300, 300), Image.LANCZOS)
small.save(OUT300)
print("saved 300px:", OUT300)
