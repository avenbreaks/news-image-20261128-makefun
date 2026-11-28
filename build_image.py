#!/usr/bin/env python3
"""Front page for Saturday 28 November 2026, drawn with PIL.

Seven stories on one page. The lead is the blast beside a school in
Kunar, Afghanistan: 10 people dead, most of them pupils, about 110 hurt.
Below it: Taiwan's local elections while Chinese jets circle, the record
drone night over Ukraine and Russia, the missile stopped over Riyadh,
two MSF staff killed in Gaza, Labor's defeat in Victoria, and the
Shakahola cult verdict in Kenya. All pictures are PIL shapes, no photos.
"""
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
EDGE = PAGE - MARGIN
PAPER = (247, 243, 233)
INK = (20, 20, 20)
ACCENT = (165, 30, 30)
NAVY = (26, 60, 110)
MUTED = (105, 100, 90)
GOLD = (232, 178, 44)

FONTS = {
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "serif_r": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def T(kind, size):
    return ImageFont.truetype(FONTS[kind], size)


def fit_lines(drw, text, fnt, width):
    """Split text into lines that fit width, keeping manual breaks."""
    out = []
    for chunk in text.split("\n"):
        current = ""
        for word in chunk.split():
            trial = f"{current} {word}".strip()
            if drw.textlength(trial, font=fnt) <= width or not current:
                current = trial
            else:
                out.append(current)
                current = word
        if current:
            out.append(current)
    return out


def text_block(drw, x, y, text, fnt, width, lead=4, fill=INK):
    for line in fit_lines(drw, text, fnt, width):
        drw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + lead
    return y


def rule(drw, y, x0=MARGIN, x1=EDGE, weight=2):
    drw.line([(x0, y), (x1, y)], fill=INK, width=weight)


canvas = Image.new("RGB", (PAGE, PAGE), PAPER)
drw = ImageDraw.Draw(canvas)

drw.rectangle([10, 10, PAGE - 11, PAGE - 11], outline=INK, width=3)
drw.rectangle([18, 18, PAGE - 19, PAGE - 19], outline=INK, width=1)

# ---- masthead ----
title = "THE WORLD TODAY"
tf = T("serif", 62)
drw.text(((PAGE - drw.textlength(title, font=tf)) / 2, 34), title,
         font=tf, fill=INK)
rule(drw, 118, MARGIN, EDGE, 3)
rule(drw, 124, MARGIN, EDGE, 1)
dateline = "SATURDAY  •  28 NOVEMBER 2026  •  ONE DAY, ONE PAGE"
df = T("sans_b", 18)
drw.text(((PAGE - drw.textlength(dateline, font=df)) / 2, 136), dateline,
         font=df, fill=INK)
rule(drw, 168, MARGIN, EDGE, 1)

# ---- lead story ----
y = 182
kick = T("sans_b", 16)
drw.text((MARGIN, y), "KUNAR, AFGHANISTAN — DISASTER", font=kick, fill=ACCENT)
y += 26
y = text_block(drw, MARGIN, y,
               "Blast beside a school kills 10 pupils in Afghanistan",
               T("serif", 42), EDGE - MARGIN, lead=2)
y += 6
y = text_block(
    drw, MARGIN, y,
    "An explosion at a depot of mining explosives next to a middle school in "
    "Asadabad kills 10 people — most of them students — and wounds about 110. "
    "Officials blame negligence at the depot, and warn the toll may still rise.",
    T("sans", 16), EDGE - MARGIN, lead=3, fill=(52, 50, 46))
y += 12
# wide art band: dusk ridge, schoolhouse, smoke
ax0, ay0, ax1, ay1 = MARGIN, y, EDGE, y + 118
drw.rectangle([ax0, ay0, ax1, ay1], fill=(44, 40, 58))
drw.ellipse([ax1 - 132, ay0 + 18, ax1 - 76, ay0 + 74], fill=(232, 148, 64))
drw.polygon([(ax0, ay1), (ax0 + 220, ay0 + 84), (ax0 + 430, ay1)],
            fill=(30, 32, 50))
drw.polygon([(ax0 + 330, ay1), (ax0 + 560, ay0 + 66), (ax0 + 780, ay1)],
            fill=(24, 26, 44))
# schoolhouse, left of centre
sx, sy = ax0 + 110, ay1
drw.rectangle([sx, sy - 66, sx + 168, sy], fill=(222, 208, 182))
drw.polygon([(sx - 12, sy - 66), (sx + 84, sy - 100), (sx + 180, sy - 66)],
            fill=ACCENT)
drw.rectangle([sx + 70, sy - 36, sx + 98, sy], fill=(60, 44, 34))
for wx in (sx + 20, sx + 124):
    drw.rectangle([wx, sy - 52, wx + 26, sy - 30], fill=GOLD)
drw.line([sx + 84, sy - 100, sx + 84, sy - 126], fill=PAPER, width=3)
drw.polygon([(sx + 84, sy - 126), (sx + 116, sy - 118), (sx + 84, sy - 110)],
            fill=ACCENT)
# smoke column, right of the schoolhouse
for cx, cy, r in [(ax0 + 420, ay0 + 96, 20), (ax0 + 444, ay0 + 78, 24),
                  (ax0 + 472, ay0 + 58, 28), (ax0 + 502, ay0 + 38, 22)]:
    drw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(170, 162, 150))
drw.text((ax0 + 14, ay1 - 28), "ASADABAD, KUNAR  —  10 DEAD, ~110 HURT",
         font=T("sans_b", 16), fill=(250, 248, 242))
y = ay1 + 14
rule(drw, y)
y += 14

# ---- six more stories: 3 columns x 2 rows ----
CARDS = [
    ("TAIWAN", "Taiwan votes as China circles the island",
     "The Kuomintang holds Taipei and New Taipei in local elections. "
     "Beijing sends 33 warplanes and eight warships around Taiwan.",
     "vote"),
    ("UKRAINE", "A record drone night, and a ceasefire offer",
     "Russia says it downed 1,246 Ukrainian drones overnight — a record "
     "claim. Kyiv offers a Black Sea ceasefire so food exports can flow.",
     "drone"),
    ("THE GULF", "Missile aimed at Riyadh is shot down",
     "Saudi defences destroy a Houthi cruise missile bound for Riyadh, "
     "the third weapon type fired at the kingdom in 72 hours.",
     "shield"),
    ("GAZA", "Strike kills two MSF staff in Gaza City",
     "Two staff of Médecins Sans Frontières die outside a clinic. "
     "Seventeen of the charity's staff have now been killed in Gaza.",
     "cross"),
    ("AUSTRALIA", "Victoria turns after 12 years of Labor",
     "The Liberal-National coalition wins a landslide in Victoria's "
     "state election. Jess Wilson is set to become premier.", "dome"),
    ("KENYA", "Cult leader guilty over 123 deaths",
     "Paul Mackenzie is convicted of the manslaughter of 123 followers "
     "he told to fast to death in the Shakahola forest.", "gavel"),
]

CW = (EDGE - MARGIN - 2 * 22) // 3
CH = 190


def pict(box, kind):
    x0, y0, x1, y1 = box
    drw.rectangle(box, outline=INK, width=1)
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    if kind == "vote":
        drw.rectangle([x0, y0, x1, y1], fill=(228, 234, 242))
        drw.rectangle([x0 + 58, y0 + 30, x0 + 136, y1 - 12], fill=NAVY)
        drw.rectangle([x0 + 58, y0 + 30, x0 + 136, y0 + 46], fill=ACCENT)
        drw.rectangle([x0 + 72, y0 + 56, x0 + 122, y0 + 66],
                      fill=(255, 255, 255))
        drw.line([(x0 + 140, y0 + 56), (x0 + 154, y0 + 72),
                  (x0 + 176, y0 + 40)], fill=ACCENT, width=5)
    elif kind == "drone":
        drw.rectangle([x0, y0, x1, y1], fill=(16, 22, 40))
        for sx, sy in [(x0 + 22, y0 + 16), (x1 - 26, y0 + 30),
                       (x0 + 40, y1 - 20), (x1 - 16, y1 - 26)]:
            drw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
        drw.ellipse([cx - 24, cy - 9, cx + 24, cy + 9], fill=(130, 130, 130))
        for dx, dy in [(-28, -12), (28, -12), (-28, 12), (28, 12)]:
            drw.line([(cx + dx, cy + dy), (cx + dx * 0.6, cy + dy * 0.6)],
                     fill=(210, 210, 210), width=3)
            drw.ellipse([cx + dx - 8, cy + dy - 2, cx + dx + 8, cy + dy + 2],
                        outline=(255, 255, 255), width=2)
    elif kind == "shield":
        drw.rectangle([x0, y0, x1, y1], fill=NAVY)
        drw.polygon([(cx, y0 + 10), (cx + 40, y0 + 24), (cx + 40, cy + 4),
                     (cx, y1 - 10), (cx - 40, cy + 4), (cx - 40, y0 + 24)],
                    fill=(244, 244, 244))
        drw.line([(cx - 18, cy), (cx - 5, cy + 12), (cx + 20, cy - 14)],
                 fill=ACCENT, width=5)
    elif kind == "cross":
        drw.rectangle([x0, y0, x1, y1], fill=(228, 216, 192))
        drw.rectangle([cx - 11, y0 + 12, cx + 11, y1 - 12],
                      fill=(255, 255, 255))
        drw.rectangle([x0 + 20, cy - 11, x1 - 20, cy + 11],
                      fill=(255, 255, 255))
        drw.rectangle([cx - 4, y0 + 20, cx + 4, y1 - 20], fill=ACCENT)
        drw.rectangle([x0 + 28, cy - 4, x1 - 28, cy + 4], fill=ACCENT)
    elif kind == "dome":
        drw.rectangle([x0, y0, x1, y1], fill=(228, 234, 242))
        drw.pieslice([cx - 34, y0 + 12, cx + 34, y0 + 52], 180, 360,
                     fill=ACCENT)
        drw.rectangle([x0 + 30, y0 + 48, x1 - 30, y0 + 56], fill=NAVY)
        for px in (x0 + 34, x0 + 68, x0 + 102, x0 + 136):
            drw.rectangle([px, y0 + 56, px + 12, y1 - 18], fill=NAVY)
        drw.rectangle([x0 + 24, y1 - 18, x1 - 24, y1 - 10], fill=NAVY)
    elif kind == "gavel":
        drw.rectangle([x0, y0, x1, y1], fill=(60, 42, 28))
        drw.rectangle([x0 + 34, cy - 12, x0 + 112, cy + 4], fill=(198, 150, 98))
        drw.rectangle([x0 + 98, cy - 24, x0 + 114, cy + 16],
                      fill=(152, 110, 68))
        drw.line([(x0 + 118, cy + 10), (x0 + 152, cy - 16)],
                 fill=(198, 150, 98), width=8)
        drw.rectangle([x0 + 44, y1 - 20, x0 + 142, y1 - 10],
                      fill=(122, 122, 122))
        drw.text((x0 + 12, y0 + 6), "123", font=T("sans_b", 20), fill=GOLD)


for i, (kick, head, body, kind) in enumerate(CARDS):
    col, row = i % 3, i // 3
    x = MARGIN + col * (CW + 22)
    yy = y + row * (CH + 14)
    pict((x, yy, x + CW, yy + 78), kind)
    ty = yy + 84
    drw.text((x, ty), kick, font=T("sans_b", 14), fill=ACCENT)
    ty += 20
    ty = text_block(drw, x, ty, head, T("serif", 19), CW, lead=1)
    text_block(drw, x, ty + 3, body, T("sans", 13), CW, lead=2,
               fill=(52, 50, 46))

y = y + 2 * CH + 14 + 8
rule(drw, y)
y += 10
drw.text((MARGIN, y),
         "THE WORLD TODAY  •  Seven stories that defined Saturday, 28 November 2026.",
         font=T("sans", 14), fill=INK)
y += 22
drw.text((MARGIN, y),
         "ALSO: Spain votes in a snap election on Sunday  •  Myanmar wedding strike kills about 20  •  Tribunal rejects Argentina's Falklands bid.",
         font=T("sans", 13), fill=MUTED)
rule(drw, y + 26, MARGIN, EDGE, 1)
drw.text((MARGIN, y + 34),
         "MARKETS:  S&P 500 7,297  +1.6%   •   FTSE 100 10,699  +0.8%   •   Brent crude $90.84   •   Gold $3,668",
         font=T("sans_b", 15), fill=INK)

canvas.save("entry.png", optimize=True)
print("saved entry.png", canvas.size)
