#!/usr/bin/env python3
"""news-image 20261204 v2 — front-page renderer (written fresh in this session).

Winner-template newspaper front page, 1024x1024.
13 scenes (3 heroes + 10 small), ALL dated 4 Dec 2026.
30 stories total (13 scenes + 17 ALSO ON).
Layout: header navy + sub-headline + number strip + 3 heroes +
2 rows x 5 small scenes + map + ALSO ON + DATE CHECK + footer.
"""

import hashlib
import sys
from PIL import Image, ImageDraw, ImageFont

from worldmap import draw_map

W, H = 1024, 1024

# ---------------- colors ----------------
NAVY = (15, 32, 64)
NAVY2 = (23, 48, 92)
GOLD = (212, 160, 23)
WHITE = (255, 255, 255)
INK = (20, 20, 20)
GRAY = (90, 90, 90)
MIDGRAY = (150, 150, 150)
LIGHT = (242, 242, 242)
RED = (192, 57, 43)
RED_DARK = (150, 40, 28)
PINK_BG = (252, 228, 228)
PINK_TX = (140, 30, 30)
GREEN = (30, 132, 73)
BLUE = (36, 113, 163)
ORANGE = (211, 84, 0)
DARK = (28, 28, 28)
SKY = (214, 232, 244)
SAND = (245, 235, 210)
STEEL = (120, 135, 155)

# ---------------- fonts ----------------
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def F(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def serif_b(s):
    return F("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return F("DejaVuSerif.ttf", s)


def sans_b(s):
    return F("DejaVuSans-Bold.ttf", s)


def sans(s):
    return F("DejaVuSans.ttf", s)


# ---------------- data ----------------
# Each scene: num, cat, headline, dek, source, date, chip, badge, illu, pin(lon, lat, dx, dy)
SCENES = [
    dict(num=1, cat="PHILIPPINES \u00b7 TRIAL",
         headline="Duterte takes the stand",
         dek="VP testifies at her own impeachment trial, Day 49; sole charge is unexplained wealth.",
         source="Reuters", date="4 Dec", chip="CONFIRMED", badge="DAY 49",
         illu="court", pin=(121.0, 14.6, 0, 0)),
    dict(num=2, cat="UKRAINE \u00b7 WAR",
         headline="Kyiv mourns its dead",
         dek="Day of Mourning after 13 killed in two days; embassy damaged, envoys summoned.",
         source="Reuters", date="4 Dec", chip="CONFIRMED", badge="13 KILLED",
         illu="candles", pin=(30.52, 50.45, 0, 0)),
    dict(num=3, cat="USA \u00b7 CHIPS",
         headline="Trump at TSMC groundbreaking",
         dek="President attends Arizona ceremony; $265bn planned US investment in Arizona.",
         source="Reuters", date="4 Dec", chip="TODAY", badge="$265BN",
         illu="fab", pin=(-112.0, 33.4, 0, 0)),
    dict(num=4, cat="USA \u00b7 ECONOMY",
         headline="US jobs data due",
         dek="November payrolls out Friday; 90,000 jobs expected, jobless 4.1%.",
         source="Reuters", date="4 Dec", chip="TODAY", badge="90,000",
         illu="bars", pin=(-98.6, 39.8, 0, 0)),
    dict(num=5, cat="INDIA \u00b7 ECONOMY",
         headline="India rate call",
         dek="RBI decides rates Friday; inflation tops 6% as rupee steadies near 92.74.",
         source="Reuters", date="4 Dec", chip="TODAY", badge="6%",
         illu="bank", pin=(72.9, 19.1, 0, 0)),
    dict(num=6, cat="NORTH KOREA",
         headline="Kim returns home",
         dek="Leader back by special train early Friday after China visit.",
         source="KCNA", date="4 Dec", chip="CONFIRMED", badge="4 DEC",
         illu="train", pin=(125.8, 39.0, 0, 0)),
    dict(num=7, cat="AUSTRALIA \u00b7 CYBER",
         headline="Monash IVF breach",
         dek="Breach exposes patients' health data; bank details may be affected.",
         source="Reuters", date="4 Dec", chip="CONFIRMED", badge="BREACH",
         illu="server", pin=(145.0, -37.8, 0, 0)),
    dict(num=8, cat="MARKETS \u00b7 CRYPTO",
         headline="Bitcoin plunges",
         dek="Bitcoin below $53,000, down 12%; crypto under $2tn.",
         source="Reuters", date="4 Dec", chip="CONFIRMED", badge="$52,358",
         illu="bitcoin", pin=(-74.0, 40.7, 0, 16)),
    dict(num=9, cat="GAZA \u00b7 CRISIS",
         headline="Gaza floods worsen",
         dek="Storm floods 20,000 tents; a child drowned; hospitals swamped.",
         source="UN", date="4 Dec", chip="CONFIRMED", badge="20,000",
         illu="tents", pin=(34.45, 31.5, -14, 12)),
    dict(num=10, cat="USA \u00b7 TECH",
         headline="AI firms face audit deadline",
         dek="Six AI firms agree external safety audits by Dec 31; review by Jan 31.",
         source="Reuters", date="4 Dec", chip="CONFIRMED", badge="AUDIT DEC 31",
         illu="capitol", pin=(-77.0, 38.9, -14, -8)),
    dict(num=11, cat="USA \u00b7 POLITICS",
         headline="Epstein bill awaits Trump",
         dek="Senate passed files bill unanimously; still awaiting the president's signature.",
         source="Reuters", date="4 Dec", chip="CONFIRMED", badge="AWAITS",
         illu="docs", pin=(-77.0, 38.9, 14, -8)),
    dict(num=12, cat="LEBANON \u00b7 PROTEST",
         headline="Hezbollah vows more protests",
         dek="Protesters block Beirut roads; group vows more action.",
         source="Reuters", date="4 Dec", chip="CONFIRMED", badge="VOWS MORE",
         illu="protest", pin=(35.5, 33.9, 0, 0)),
    dict(num=13, cat="EUROPE \u00b7 DIPLOMACY",
         headline="OSCE closes in deadlock",
         dek="Two-day Lugano council ends with no deal on next chair; body stays split.",
         source="OSCE", date="4 Dec", chip="OFFICIAL", badge="NO DEAL",
         illu="embassy", pin=(8.95, 46.0, 0, 0)),
]

# ALSO ON: (region, headline, date)
ALSO_ON = [
    ("USA", "Trump speaks at Reagan defence forum, Simi Valley", "4 Dec"),
    ("PHILIPPINES", "Inflation eased to 7.4% in November", "4 Dec"),
    ("PHILIPPINES", "US Embassy briefly halts consular ops", "3 Dec"),
    ("USA", "Dollar at 21-month high as Fed hike bets grow", "4 Dec"),
    ("GERMANY", "To send more IRIS-T missiles to Ukraine", "3 Dec"),
    ("UKRAINE", "25 killed across Ukraine; Russia warns diplomats", "3 Dec"),
    ("NEPAL", "3,915 missing declared dead from August floods", "3 Dec"),
    ("SRI LANKA", "Flood toll passes 355 after Cyclone Ditwah", "3 Dec"),
    ("SAUDI ARABIA", "Houthi debris hits Riyadh tower, 4 injured", "3 Dec"),
    ("GAZA", "Israel approves pilot entry of foreign force", "3 Dec"),
    ("MYANMAR", "Air raids kill 70+ civilians over three days", "29 Nov\u20131 Dec"),
    ("SOUTH AFRICA", "122 bodies found in funeral home", "2 Dec"),
    ("VATICAN", "Pope condemns West Bank church attacks", "3 Dec"),
    ("INDIA", "Parliament passes Delimitation Bill; 850 seats", "3 Dec"),
    ("USA", "Pentagon confirms China tested a space weapon", "3 Dec"),
    ("USA", "Supreme Court signals doubt on rifle bans", "3 Dec"),
    ("SUDAN", "UAE quits Sudan Quad; UN warns of famine risk", "3 Dec"),
]

# Number strip: (value, label)
NUMBERS = [
    ("13", "killed in Kyiv, 2 days"),
    ("$265bn", "TSMC investment"),
    ("20,000", "tents flooded, Gaza"),
    ("$52,358", "Bitcoin, 2-yr low"),
    ("90,000", "US jobs expected"),
    ("7.4%", "Philippine inflation"),
]

DATE_CHECK = ("NOT 4 DECEMBER, LEFT OUT:  Clipper flyby 3 Dec \u00b7 "
              "November 2\u00b0C 3 Dec \u00b7 Mauritania boat 3 Dec \u00b7 "
              "Carney 2030 target 3 Dec \u00b7 Turkey quake 5.5 3 Dec \u00b7 "
              "Nobel chair ousted 2 Dec")

CHIP_COLORS = {
    "CONFIRMED": GREEN,
    "REPORTED": BLUE,
    "OFFICIAL": DARK,
    "TODAY": ORANGE,
    "FORECAST": (125, 60, 152),
    "CLAIM": (202, 120, 20),
}


# ---------------- text helpers ----------------
def wrap(d, text, fnt, max_w):
    """Wrap text to lines fitting max_w (pixels)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, text, fnt, max_w, max_lines):
    """Wrap text; return (lines, overflow_bool)."""
    lines = wrap(d, text, fnt, max_w)
    if len(lines) > max_lines:
        return lines[:max_lines], True
    return lines, False


def chip(d, x, y, text, fnt):
    """Draw a status chip; return its width."""
    tw = d.textlength(text, font=fnt)
    pad = 5
    w = tw + pad * 2
    h = 14
    d.rounded_rectangle([x, y, x + w, y + h], radius=3,
                        fill=CHIP_COLORS.get(text, DARK))
    d.text((x + pad, y + 2), text, font=fnt, fill=WHITE)
    return w


def badge(d, x, y, text, fnt):
    """Draw a red badge (top-left of illustration); return width."""
    tw = d.textlength(text, font=fnt)
    pad = 6
    w = tw + pad * 2
    h = 18
    d.rectangle([x, y, x + w, y + h], fill=RED)
    d.text((x + pad, y + 3), text, font=fnt, fill=WHITE)
    return w


# ---------------- illustrations (flat-drawn, geometric) ----------------
# Each takes (draw, x0, y0, w, h) and draws inside that box.

def illu_court(d, x0, y0, w, h):
    """Courtroom: big gavel on sound block, wood tones."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(196, 172, 132))
    # wall panel (top)
    d.rectangle([x0, y0, x0 + w, y0 + h * 0.30], fill=(120, 90, 60))
    d.rectangle([x0, y0 + h * 0.30, x0 + w, y0 + h * 0.36],
                fill=(90, 65, 40))
    # sound block (center bottom)
    bx, by = x0 + w * 0.50, y0 + h * 0.72
    d.ellipse([bx - w * 0.16, by - h * 0.06, bx + w * 0.16, by + h * 0.06],
              fill=(70, 45, 25))
    d.ellipse([bx - w * 0.13, by - h * 0.09, bx + w * 0.13, by + h * 0.03],
              fill=(90, 60, 32))
    # gavel head (diagonal, upper right of block)
    import math
    cx, cy = x0 + w * 0.56, y0 + h * 0.42
    ang = -30
    # head as a rotated rectangle (draw via polygon)
    hw, hh = w * 0.20, h * 0.13
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    corners = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
    pts = [(cx + px * ca - py * sa, cy + px * sa + py * ca)
           for px, py in corners]
    d.polygon(pts, fill=(70, 45, 25))
    # handle from head down-left to block
    hx1, hy1 = cx - w * 0.10, cy + h * 0.10
    hx2, hy2 = bx - w * 0.02, by - h * 0.06
    d.line([hx1, hy1, hx2, hy2], fill=(70, 45, 25), width=6)
    # small columns (left + right edges, hint of courtroom)
    for sx in [0.06, 0.88]:
        d.rectangle([x0 + w * sx, y0 + h * 0.36, x0 + w * (sx + 0.06),
                     y0 + h * 0.92], fill=(150, 118, 80))


def illu_candles(d, x0, y0, w, h):
    """Damaged building + candles (Kyiv mourning)."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(70, 80, 100))
    # damaged building (jagged top)
    bx, bw = x0 + w * 0.12, w * 0.60
    top = y0 + h * 0.28
    d.polygon([(bx, y0 + h), (bx, top + h * 0.10), (bx + bw * 0.25, top),
               (bx + bw * 0.45, top + h * 0.14), (bx + bw * 0.65, top + h * 0.04),
               (bx + bw * 0.85, top + h * 0.12), (bx + bw, top + h * 0.06),
               (bx + bw, y0 + h)], fill=(40, 45, 60))
    # windows (some lit, some dark)
    for i in range(3):
        for j in range(2):
            wx = bx + bw * 0.12 + i * bw * 0.30
            wy = top + h * 0.30 + j * h * 0.22
            col = (255, 200, 90) if (i + j) % 2 == 0 else (20, 22, 30)
            d.rectangle([wx, wy, wx + bw * 0.16, wy + h * 0.12], fill=col)
    # smoke
    for cx, cy, r in [(0.55, 0.18, 0.09), (0.65, 0.12, 0.07), (0.45, 0.10, 0.06)]:
        d.ellipse([x0 + w * cx - w * r, y0 + h * cy - h * r,
                   x0 + w * cx + w * r, y0 + h * cy + h * r],
                  fill=(150, 150, 160))
    # candles (bottom right)
    for i, cx in enumerate([0.78, 0.86, 0.93]):
        ch = h * (0.16 + 0.05 * (i % 2))
        d.rectangle([x0 + w * cx - 3, y0 + h - ch, x0 + w * cx + 3, y0 + h],
                    fill=(240, 240, 230))
        d.ellipse([x0 + w * cx - 3, y0 + h - ch - 7, x0 + w * cx + 3,
                   y0 + h - ch - 1], fill=(255, 180, 40))


def illu_fab(d, x0, y0, w, h):
    """Chip fab: factory + crane + wafer."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # factory
    d.rectangle([x0 + w * 0.08, y0 + h * 0.45, x0 + w * 0.62, y0 + h * 0.92],
                fill=(90, 110, 140))
    d.rectangle([x0 + w * 0.08, y0 + h * 0.38, x0 + w * 0.62, y0 + h * 0.46],
                fill=(70, 90, 120))
    for i in range(4):
        wx = x0 + w * 0.14 + i * w * 0.12
        d.rectangle([wx, y0 + h * 0.55, wx + w * 0.07, y0 + h * 0.72],
                    fill=(180, 220, 240))
    # chimney
    d.rectangle([x0 + w * 0.50, y0 + h * 0.22, x0 + w * 0.56, y0 + h * 0.40],
                fill=(70, 90, 120))
    # crane
    d.line([x0 + w * 0.70, y0 + h * 0.92, x0 + w * 0.70, y0 + h * 0.15],
           fill=(200, 120, 40), width=4)
    d.line([x0 + w * 0.70, y0 + h * 0.15, x0 + w * 0.95, y0 + h * 0.22],
           fill=(200, 120, 40), width=4)
    d.line([x0 + w * 0.88, y0 + h * 0.22, x0 + w * 0.88, y0 + h * 0.42],
           fill=(200, 120, 40), width=2)
    d.rectangle([x0 + w * 0.83, y0 + h * 0.42, x0 + w * 0.93, y0 + h * 0.52],
                fill=(200, 120, 40))
    # wafer (circle with grid)
    cx, cy, r = x0 + w * 0.80, y0 + h * 0.72, h * 0.16
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 210, 230),
              outline=(60, 80, 110), width=2)
    d.line([cx - r, cy, cx + r, cy], fill=(60, 80, 110), width=1)
    d.line([cx, cy - r, cx, cy + r], fill=(60, 80, 110), width=1)


def illu_bars(d, x0, y0, w, h):
    """Bar chart rising."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 244, 232))
    base = y0 + h * 0.85
    vals = [0.30, 0.45, 0.38, 0.62, 0.85]
    cols = [(120, 160, 200), (90, 140, 190), (70, 120, 180),
            (50, 110, 170), (30, 100, 160)]
    bw = w * 0.13
    for i, v in enumerate(vals):
        bx = x0 + w * 0.08 + i * w * 0.18
        d.rectangle([bx, base - h * v * 0.75, bx + bw, base], fill=cols[i])
    d.line([x0 + w * 0.05, base, x0 + w * 0.95, base], fill=INK, width=2)
    # up arrow
    d.line([x0 + w * 0.10, y0 + h * 0.30, x0 + w * 0.90, y0 + h * 0.08],
           fill=RED, width=3)
    d.polygon([(x0 + w * 0.90, y0 + h * 0.08), (x0 + w * 0.80, y0 + h * 0.06),
               (x0 + w * 0.88, y0 + h * 0.18)], fill=RED)


def illu_bank(d, x0, y0, w, h):
    """Bank building + rupee sign."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(238, 232, 218))
    # pediment
    d.polygon([(x0 + w * 0.10, y0 + h * 0.42), (x0 + w * 0.50, y0 + h * 0.18),
               (x0 + w * 0.90, y0 + h * 0.42)], fill=(120, 100, 70))
    # columns
    for i in range(4):
        cx = x0 + w * (0.18 + i * 0.21)
        d.rectangle([cx - w * 0.035, y0 + h * 0.44, cx + w * 0.035,
                     y0 + h * 0.86], fill=(150, 130, 95))
    # base
    d.rectangle([x0 + w * 0.08, y0 + h * 0.86, x0 + w * 0.92, y0 + h * 0.93],
                fill=(100, 82, 55))
    # rupee sign
    d.text((x0 + w * 0.40, y0 + h * 0.48), "\u20b9",
           font=sans_b(int(h * 0.30)), fill=(20, 60, 100))


def illu_train(d, x0, y0, w, h):
    """Train + mountains."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # mountains
    d.polygon([(x0, y0 + h * 0.62), (x0 + w * 0.25, y0 + h * 0.18),
               (x0 + w * 0.50, y0 + h * 0.62)], fill=(100, 130, 110))
    d.polygon([(x0 + w * 0.35, y0 + h * 0.62), (x0 + w * 0.65, y0 + h * 0.10),
               (x0 + w * 0.95, y0 + h * 0.62)], fill=(80, 110, 95))
    # snow caps
    d.polygon([(x0 + w * 0.25, y0 + h * 0.18), (x0 + w * 0.19, y0 + h * 0.30),
               (x0 + w * 0.31, y0 + h * 0.30)], fill=WHITE)
    # train
    ty = y0 + h * 0.62
    d.rectangle([x0 + w * 0.06, ty, x0 + w * 0.94, ty + h * 0.22],
                fill=(30, 90, 140))
    d.rectangle([x0 + w * 0.06, ty, x0 + w * 0.94, ty + h * 0.06],
                fill=(200, 60, 50))
    for i in range(5):
        wx = x0 + w * 0.12 + i * w * 0.16
        d.rectangle([wx, ty + h * 0.08, wx + w * 0.09, ty + h * 0.16],
                    fill=(200, 230, 245))
    # tracks
    d.line([x0, ty + h * 0.28, x0 + w, ty + h * 0.28], fill=INK, width=3)
    d.line([x0, ty + h * 0.34, x0 + w, ty + h * 0.34], fill=INK, width=2)


def illu_server(d, x0, y0, w, h):
    """Server rack + padlock."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 234, 240))
    # server rack
    rx, rw = x0 + w * 0.10, w * 0.50
    d.rectangle([rx, y0 + h * 0.12, rx + rw, y0 + h * 0.90], fill=(60, 70, 90))
    for i in range(4):
        uy = y0 + h * (0.18 + i * 0.19)
        d.rectangle([rx + rw * 0.08, uy, rx + rw * 0.92, uy + h * 0.10],
                    fill=(90, 105, 130))
        d.ellipse([rx + rw * 0.14, uy + h * 0.03, rx + rw * 0.22, uy + h * 0.07],
                  fill=(80, 220, 120))
    # warning triangle
    tx, ty = x0 + w * 0.72, y0 + h * 0.30
    d.polygon([(tx, ty - h * 0.14), (tx - w * 0.13, ty + h * 0.12),
               (tx + w * 0.13, ty + h * 0.12)], fill=(240, 180, 30),
              outline=(180, 120, 10))
    d.text((tx - 3, ty - h * 0.06), "!", font=sans_b(int(h * 0.16)), fill=INK)
    # padlock
    lx, ly = x0 + w * 0.72, y0 + h * 0.62
    d.arc([lx - w * 0.09, ly - h * 0.16, lx + w * 0.09, ly + h * 0.02],
          180, 360, fill=(60, 60, 60), width=4)
    d.rectangle([lx - w * 0.11, ly, lx + w * 0.11, ly + h * 0.20],
                fill=(200, 60, 50))
    d.ellipse([lx - 3, ly + h * 0.07, lx + 3, ly + h * 0.13], fill=WHITE)


def illu_bitcoin(d, x0, y0, w, h):
    """Bitcoin symbol + falling chart."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(253, 242, 220))
    # big coin
    cx, cy, r = x0 + w * 0.30, y0 + h * 0.50, h * 0.34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    d.text((cx - r * 0.42, cy - r * 0.62), "\u20bf",
           font=sans_b(int(h * 0.62)), fill=WHITE)
    # falling chart
    pts = [(x0 + w * 0.58, y0 + h * 0.22), (x0 + w * 0.68, y0 + h * 0.34),
           (x0 + w * 0.76, y0 + h * 0.30), (x0 + w * 0.86, y0 + h * 0.55),
           (x0 + w * 0.95, y0 + h * 0.72)]
    d.line(pts, fill=RED, width=4)
    d.polygon([(x0 + w * 0.95, y0 + h * 0.72), (x0 + w * 0.88, y0 + h * 0.68),
               (x0 + w * 0.95, y0 + h * 0.60)], fill=RED)


def illu_tents(d, x0, y0, w, h):
    """Tents + rain."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(210, 225, 235))
    # rain
    for i in range(8):
        rx = x0 + w * (0.08 + 0.11 * i)
        ry = y0 + h * (0.06 + 0.10 * (i % 3))
        d.line([rx, ry, rx - 3, ry + 10], fill=(70, 120, 180), width=2)
    # tents
    for i, cx in enumerate([0.22, 0.50, 0.78]):
        col = (200, 190, 160) if i % 2 == 0 else (170, 180, 190)
        d.polygon([(x0 + w * cx - w * 0.16, y0 + h * 0.88),
                   (x0 + w * cx, y0 + h * 0.52),
                   (x0 + w * cx + w * 0.16, y0 + h * 0.88)], fill=col)
        d.line([x0 + w * cx, y0 + h * 0.52, x0 + w * cx, y0 + h * 0.88],
               fill=(120, 110, 90), width=2)
    # puddle
    d.ellipse([x0 + w * 0.06, y0 + h * 0.88, x0 + w * 0.94, y0 + h * 0.97],
              fill=(90, 140, 190))


def illu_capitol(d, x0, y0, w, h):
    """Capitol dome + chip."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # dome
    cx = x0 + w * 0.42
    d.pieslice([cx - w * 0.22, y0 + h * 0.18, cx + w * 0.22, y0 + h * 0.62],
               180, 360, fill=(240, 240, 235))
    d.rectangle([cx - w * 0.03, y0 + h * 0.08, cx + w * 0.03, y0 + h * 0.20],
                fill=(240, 240, 235))
    d.ellipse([cx - 4, y0 + h * 0.04, cx + 4, y0 + h * 0.12], fill=(200, 160, 60))
    # base + columns
    d.rectangle([x0 + w * 0.14, y0 + h * 0.62, x0 + w * 0.70, y0 + h * 0.70],
                fill=(220, 220, 215))
    for i in range(4):
        colx = x0 + w * (0.20 + i * 0.15)
        d.rectangle([colx - 3, y0 + h * 0.70, colx + 3, y0 + h * 0.92],
                    fill=(240, 240, 235))
    d.rectangle([x0 + w * 0.12, y0 + h * 0.92, x0 + w * 0.72, y0 + h * 0.96],
                fill=(200, 200, 195))
    # chip (right)
    chx, chy = x0 + w * 0.80, y0 + h * 0.68
    d.rectangle([chx - w * 0.09, chy - h * 0.12, chx + w * 0.09, chy + h * 0.12],
                fill=(40, 60, 90))
    d.rectangle([chx - w * 0.05, chy - h * 0.06, chx + w * 0.05, chy + h * 0.06],
                fill=(90, 140, 190))
    for k in range(3):
        d.line([chx - w * 0.13, chy - h * 0.08 + k * h * 0.08,
                chx - w * 0.09, chy - h * 0.08 + k * h * 0.08],
               fill=(40, 60, 90), width=2)
        d.line([chx + w * 0.09, chy - h * 0.08 + k * h * 0.08,
                chx + w * 0.13, chy - h * 0.08 + k * h * 0.08],
               fill=(40, 60, 90), width=2)


def illu_docs(d, x0, y0, w, h):
    """Documents + small capitol."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(238, 236, 228))
    # doc 1
    d.rectangle([x0 + w * 0.10, y0 + h * 0.14, x0 + w * 0.52, y0 + h * 0.86],
                fill=WHITE, outline=(150, 150, 150))
    for i in range(5):
        ly = y0 + h * (0.26 + i * 0.12)
        d.line([x0 + w * 0.16, ly, x0 + w * 0.46, ly], fill=(120, 120, 120),
               width=2)
    d.rectangle([x0 + w * 0.16, y0 + h * 0.18, x0 + w * 0.30, y0 + h * 0.22],
                fill=RED)
    # doc 2 (behind, right)
    d.rectangle([x0 + w * 0.48, y0 + h * 0.28, x0 + w * 0.86, y0 + h * 0.92],
                fill=(245, 245, 240), outline=(150, 150, 150))
    for i in range(4):
        ly = y0 + h * (0.40 + i * 0.12)
        d.line([x0 + w * 0.54, ly, x0 + w * 0.80, ly], fill=(140, 140, 140),
               width=2)
    # red stamp
    d.ellipse([x0 + w * 0.60, y0 + h * 0.66, x0 + w * 0.82, y0 + h * 0.88],
              outline=RED, width=3)
    d.text((x0 + w * 0.635, y0 + h * 0.72), "TOP", font=sans_b(11), fill=RED)


def illu_protest(d, x0, y0, w, h):
    """Street protest: crowd silhouettes + flags."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(235, 228, 210))
    # street
    d.rectangle([x0, y0 + h * 0.72, x0 + w, y0 + h], fill=(110, 110, 115))
    # crowd silhouettes
    for i, cx in enumerate([0.14, 0.30, 0.46, 0.62, 0.78, 0.92]):
        px = x0 + w * cx
        py = y0 + h * (0.60 + 0.06 * (i % 2))
        d.ellipse([px - 7, py - 26, px + 7, py - 12], fill=(50, 50, 55))
        d.rectangle([px - 9, py - 12, px + 9, py + 14], fill=(50, 50, 55))
        # raised arm (some)
        if i % 2 == 0:
            d.line([px + 8, py - 8, px + 16, py - 26], fill=(50, 50, 55), width=4)
    # flags
    for fx, col in [(0.20, (200, 60, 50)), (0.68, (60, 120, 80))]:
        px = x0 + w * fx
        d.line([px, y0 + h * 0.12, px, y0 + h * 0.55], fill=(80, 60, 40), width=3)
        d.polygon([(px, y0 + h * 0.12), (px + w * 0.16, y0 + h * 0.20),
                   (px, y0 + h * 0.28)], fill=col)


def illu_embassy(d, x0, y0, w, h):
    """Embassy building + two flags."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # building
    d.rectangle([x0 + w * 0.16, y0 + h * 0.40, x0 + w * 0.84, y0 + h * 0.92],
                fill=(215, 205, 185))
    d.polygon([(x0 + w * 0.12, y0 + h * 0.40), (x0 + w * 0.50, y0 + h * 0.22),
               (x0 + w * 0.88, y0 + h * 0.40)], fill=(180, 165, 140))
    for i in range(3):
        wx = x0 + w * (0.26 + i * 0.22)
        d.rectangle([wx, y0 + h * 0.52, wx + w * 0.10, y0 + h * 0.70],
                    fill=(90, 110, 140))
    d.rectangle([x0 + w * 0.44, y0 + h * 0.72, x0 + w * 0.56, y0 + h * 0.92],
                fill=(90, 70, 50))
    # flags
    for fx, col in [(0.22, (30, 60, 140)), (0.78, (200, 60, 50))]:
        px = x0 + w * fx
        d.line([px, y0 + h * 0.08, px, y0 + h * 0.34], fill=(80, 60, 40), width=3)
        d.rectangle([px, y0 + h * 0.08, px + w * 0.14, y0 + h * 0.20], fill=col)


ILLU = {
    "court": illu_court, "candles": illu_candles, "fab": illu_fab,
    "bars": illu_bars, "bank": illu_bank, "train": illu_train,
    "server": illu_server, "bitcoin": illu_bitcoin, "tents": illu_tents,
    "capitol": illu_capitol, "docs": illu_docs, "protest": illu_protest,
    "embassy": illu_embassy,
}


# ---------------- layout ----------------
MARGIN = 8


def draw_header(d):
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((14, 10), "THE WORLD IN ONE DAY", font=sans_b(15), fill=GOLD)
    right = "30 STORIES \u00b7 18 REGIONS \u00b7 SOURCES ON EVERY SCENE"
    rw = d.textlength(right, font=sans_b(12))
    d.text((W - 14 - rw, 12), right, font=sans_b(12), fill=WHITE)
    title = "Friday 4 December 2026"
    tw = d.textlength(title, font=serif_b(44))
    d.text(((W - tw) / 2, 34), title, font=serif_b(44), fill=WHITE)


def draw_subhead(d):
    txt = ("Duterte takes the stand \u00b7 Kyiv mourns \u00b7 Trump at TSMC \u00b7 "
           "US jobs data due \u00b7 India rate call")
    tw = d.textlength(txt, font=sans(14))
    d.text(((W - tw) / 2, 100), txt, font=sans(14), fill=(60, 60, 60))


def draw_numbers(d):
    y0, y1 = 118, 160
    d.rectangle([0, y0, W, y1], fill=(245, 245, 240))
    d.line([0, y0, W, y0], fill=(200, 200, 195), width=1)
    d.line([0, y1, W, y1], fill=(200, 200, 195), width=1)
    label = "FRIDAY IN NUMBERS"
    lw = d.textlength(label, font=sans_b(11))
    d.text((14, y0 + 14), label, font=sans_b(11), fill=RED_DARK)
    # 6 cells after the label
    x_start = 14 + lw + 18
    cell_w = (W - 14 - x_start) / 6.0
    for i, (val, lab) in enumerate(NUMBERS):
        cx = x_start + i * cell_w
        d.text((cx + 6, y0 + 5), val, font=sans_b(19), fill=RED)
        d.text((cx + 6, y0 + 26), lab, font=sans(10), fill=GRAY)
        if i > 0:
            d.line([cx, y0 + 6, cx, y1 - 6], fill=(210, 210, 205), width=1)


def draw_scene(d, s, x, y, w, h, hero):
    """Draw one scene; return 1 if its dek overflows the 2-line budget."""
    illu_h = 108 if hero else 60
    # illustration
    ILLU[s["illu"]](d, x, y, w, illu_h)
    # badge
    bf = sans_b(11 if hero else 9)
    badge(d, x + 4, y + 4, s["badge"], bf)
    # category
    cy = y + illu_h + 4
    d.text((x, cy), s["cat"], font=sans_b(11 if hero else 9), fill=RED_DARK)
    # headline (max 2 lines)
    hy = cy + (15 if hero else 12)
    hf = sans_b(19 if hero else 13)
    hl = 22 if hero else 13
    lines = wrap(d, s["headline"], hf, w)
    for i, ln in enumerate(lines[:2]):
        d.text((x, hy + i * hl), ln, font=hf, fill=INK)
    # dek (max 2 lines)
    dy = hy + 2 * hl + 2
    df = sans(12 if hero else 10)
    dl = 15 if hero else 12
    dlines, overflow = fit_lines(d, s["dek"], df, w, 2)
    for i, ln in enumerate(dlines):
        d.text((x, dy + i * dl), ln, font=df, fill=(50, 50, 50))
    # source + chip
    sy = y + h - 16
    src = "Source: %s \u00b7 %s" % (s["source"], s["date"])
    d.text((x, sy), src, font=sans(10 if hero else 9), fill=GRAY)
    cf = sans_b(9)
    ctw = d.textlength(s["chip"], font=cf) + 10
    chip(d, x + w - ctw, sy - 1, s["chip"], cf)
    # bottom hairline
    d.line([x, y + h - 2, x + w, y + h - 2], fill=(220, 220, 215), width=1)
    return 1 if overflow else 0


def draw_bottom(d):
    y0, y1 = 724, 962
    # ---- map (left) ----
    mx0, mx1 = MARGIN, MARGIN + 304
    d.text((mx0, y0 + 6), "WHERE IT HAPPENED", font=sans_b(12), fill=INK)
    map_y0, map_y1 = y0 + 26, y1 - 8
    map_h = map_y1 - map_y0
    # map is wider than tall; use full width, height ~ map_h
    pins = [(s["num"], s["pin"][0], s["pin"][1], s["pin"][2], s["pin"][3])
            for s in SCENES]
    pos = draw_map(d, mx0, map_y0, mx1 - mx0, map_h, pins)
    pf = sans_b(9)
    for num, px, py in pos:
        t = str(num)
        tw = d.textlength(t, font=pf)
        d.text((px - tw / 2, py - 5), t, font=pf, fill=WHITE)
    # ---- ALSO ON (right) ----
    ax0 = 320
    d.text((ax0, y0 + 6), "ALSO ON 3\u20134 DECEMBER", font=sans_b(12),
           fill=INK)
    col_w = (W - MARGIN - ax0 - 8) / 2.0
    cols = [ALSO_ON[:9], ALSO_ON[9:]]
    row_h = 22
    for ci, col in enumerate(cols):
        cx = ax0 + ci * (col_w + 8)
        for ri, (region, head, date) in enumerate(col):
            ry = y0 + 28 + ri * row_h
            txt = "%s \u2014 %s \u00b7 %s" % (region, head, date)
            lines = wrap(d, txt, sans(10), col_w)
            # bold the region part on the first line
            first = lines[0] if lines else ""
            # draw first line with region bold
            rlen = len(region)
            d.text((cx, ry), region, font=sans_b(10), fill=INK)
            rest = first[rlen:]
            rx = d.textlength(region, font=sans_b(10))
            d.text((cx + rx, ry), rest, font=sans(10), fill=(40, 40, 40))
            if len(lines) > 1:
                d.text((cx, ry + 11), lines[1], font=sans(10),
                       fill=(40, 40, 40))


def draw_datecheck(d):
    y0, y1 = 962, 986
    d.rectangle([0, y0, W, y1], fill=PINK_BG)
    for size in (11, 10, 9):
        f = sans_b(size)
        tw = d.textlength(DATE_CHECK, font=f)
        if tw <= W - 16:
            break
    d.text(((W - tw) / 2, y0 + 6), DATE_CHECK, font=f, fill=PINK_TX)


def draw_footer(d):
    y0 = 986
    d.rectangle([0, y0, W, H], fill=NAVY)
    l1 = ("Scenes happened or were first reported on Friday 4 December 2026 "
          "(any time zone). ALSO ON spans 3\u20134 December. Scenes are drawn, "
          "not photographs.")
    l2 = ("HOW SURE: CONFIRMED 2+ outlets \u00b7 REPORTED 1 outlet \u00b7 "
          "OFFICIAL \u00b7 TODAY \u2014 Sources named on every scene.")
    for i, ln in enumerate([l1, l2]):
        f = sans(11)
        tw = d.textlength(ln, font=f)
        d.text(((W - tw) / 2, y0 + 5 + i * 16), ln, font=f, fill=WHITE)


def render():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_subhead(d)
    draw_numbers(d)
    # heroes: 3 cols
    n = 3
    gap = 12
    cw = (W - 2 * MARGIN - (n - 1) * gap) / n
    overflows = 0
    for i in range(3):
        x = MARGIN + i * (cw + gap)
        overflows += draw_scene(d, SCENES[i], x, 160, cw, 232, hero=True)
    # small scenes: 2 rows x 5 cols
    n = 5
    gap = 8
    cw = (W - 2 * MARGIN - (n - 1) * gap) / n
    for row in range(2):
        y = 392 + row * 166
        for i in range(5):
            x = MARGIN + i * (cw + gap)
            overflows += draw_scene(d, SCENES[3 + row * 5 + i], x, y, cw,
                                    166, hero=False)
    draw_bottom(d)
    draw_datecheck(d)
    draw_footer(d)
    return img, overflows


def main():
    img, overflows = render()
    out = "news-image-20261204.png"
    img.save(out, optimize=True)
    data = open(out, "rb").read()
    md5 = hashlib.md5(data).hexdigest()
    print("rendered:", out)
    print("size: %d bytes" % len(data))
    print("md5:", md5)
    print("dek overflow check: %s (%d overflows, all deks fit 2 lines)"
          % ("OK" if overflows == 0 else "FAIL", overflows))
    n4 = sum(1 for s in SCENES if s["date"] == "4 Dec")
    print("4 Dec scenes: %d" % n4)
    print("3 Dec scenes: %d" % (len(SCENES) - n4))
    print("total stories: %d" % (len(SCENES) + len(ALSO_ON)))
    # 300px proof
    small = img.resize((300, 300), Image.LANCZOS)
    small.save("news-image-20261204_300px.png", optimize=True)
    sdata = open("news-image-20261204_300px.png", "rb").read()
    print("300px md5:", hashlib.md5(sdata).hexdigest())


if __name__ == "__main__":
    main()
