#!/usr/bin/env python3
"""Draw the front page of 28 November 2026 as one 1024x1024 PNG.

A newspaper front page: masthead, one lead story (a blast beside a school
in Kunar, Afghanistan, kills 10 people, most of them students, and wounds
about 110) and six more stories of the day -- Taiwan's local elections under
Chinese military pressure, the record drone night over Ukraine and Russia,
Saudi Arabia intercepting a Houthi missile aimed at Riyadh, an Israeli strike
killing two MSF staff in Gaza, Labor losing Victoria after 12 years, and the
Shakahola cult leader convicted over 123 deaths. Every illustration is drawn
from scratch with PIL primitives.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
INK = (18, 18, 18)
RED = (158, 24, 24)
BLUE = (24, 58, 110)
GREY = (96, 96, 96)
LINE = (18, 18, 18)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split():
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, spacing=4):
    x, y = xy
    for ln in wrap(draw, text, fnt, width):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, xy, text, color=RED):
    f = font(SANS_B, 15)
    draw.text(xy, text.upper(), font=f, fill=color)
    return xy[1] + 20


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- frame ---------------------------------------------------------------
d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

# ---- masthead ------------------------------------------------------------
d.text((W // 2, 44), "THE WORLD TODAY", font=font(SERIF, 66),
       fill=INK, anchor="mt")
d.line([60, 128, W - 60, 128], fill=INK, width=3)
d.line([60, 134, W - 60, 134], fill=INK, width=1)
f_date = font(SANS_B, 19)
d.text((60, 146), "SATURDAY, 28 NOVEMBER 2026", font=f_date, fill=INK)
d.text((W - 60, 146), "ONE DAY  •  ONE PAGE", font=f_date,
       fill=INK, anchor="rt")
d.line([60, 178, W - 60, 178], fill=INK, width=1)

# ---- lead story: blast beside a school in Kunar --------------------------
ly = 192
d.rectangle([60, ly, W - 60, ly + 232], outline=INK, width=2)
# illustration panel on the right: schoolhouse at dusk, blast behind it
px0, py0, px1, py1 = W - 330, ly + 12, W - 72, ly + 220
d.rectangle([px0, py0, px1, py1], fill=(52, 44, 62))
d.rectangle([px0, py1 - 40, px1, py1], fill=(38, 32, 44))
d.text((px0 + 12, py0 + 8), "ASADABAD, KUNAR", font=font(SANS_B, 15),
       fill=(250, 205, 60))
# schoolhouse: walls, roof, door, windows, flagpole
sx0, sy1 = px0 + 34, py1 - 40
d.rectangle([sx0, sy1 - 78, sx0 + 150, sy1], fill=(226, 214, 190))
d.polygon([(sx0 - 8, sy1 - 78), (sx0 + 75, sy1 - 116),
           (sx0 + 158, sy1 - 78)], fill=(158, 24, 24))
d.rectangle([sx0 + 62, sy1 - 44, sx0 + 88, sy1], fill=(58, 40, 26))
for wx in (sx0 + 14, sx0 + 116):
    d.rectangle([wx, sy1 - 62, wx + 22, sy1 - 34], fill=(250, 205, 60))
d.line([sx0 + 150, sy1 - 116, sx0 + 150, sy1 - 150], fill=INK, width=3)
d.polygon([(sx0 + 150, sy1 - 150), (sx0 + 178, sy1 - 141),
           (sx0 + 150, sy1 - 132)], fill=(158, 24, 24))
# blast burst rising behind the roofline
cx, cy = px0 + 196, py1 - 118
for r, col in [(46, (232, 116, 24)), (32, (250, 205, 60)),
               (18, (250, 240, 160))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
d.text((px0 + 12, py1 - 34), "10 DEAD  •  ~110 HURT",
       font=font(SANS_B, 19), fill=(255, 255, 255))
# lead text on the left
lx = 78
y = kicker(d, (lx, ly + 14), "Afghanistan  •  Disaster")
y = para(d, (lx, y + 2), "Blast beside Afghan\nschool kills 10,\nmost of them pupils",
         font(SERIF, 40), 590, spacing=2)
para(d, (lx, y + 8),
     "An explosion at a depot storing mining explosives beside a middle\nschool in Asadabad, Kunar, kills 10 people and wounds about 110.\nOfficials blame negligence at the depot; the toll may rise.",
     font(SANS, 15), 590, spacing=3)

# ---- six stories, 2 columns x 3 rows ------------------------------------
stories = [
    ("Taiwan", "Taiwan votes as\nChina circles",
     "The Kuomintang holds Taipei\nand New Taipei in local polls\nas 33 Chinese warplanes and\neight warships circle the island.",
     "ballot"),
    ("Ukraine", "Record drone night\nover Russia, Ukraine",
     "Moscow claims 1,246 Ukrainian\ndrones downed overnight. Kyiv\nproposes a Black Sea ceasefire\nto let food exports flow.",
     "drone"),
    ("Gulf", "Saudi Arabia stops\nmissile aimed at Riyadh",
     "Saudi defences intercept a\nHouthi cruise missile bound\nfor Riyadh -- the third weapon\ntype fired in 72 hours.",
     "shield"),
    ("Gaza", "Israeli strike kills\ntwo MSF staff in Gaza",
     "Two staff of Medecins Sans\nFrontieres die outside a clinic\nin Gaza City. MSF's toll in\nGaza reaches 17.",
     "cross"),
    ("Australia", "Labor loses Victoria\nafter 12 years",
     "Australia's conservatives win\na landslide in Victoria's state\nelection. Jess Wilson is set\nto become premier.",
     "parliament"),
    ("Kenya", "Cult leader guilty\nover 123 deaths",
     "A Mombasa court convicts Paul\nMackenzie of the manslaughter\nof 123 followers he told to\nfast to death in Shakahola.",
     "gavel"),
]

gx, gy = 60, 440
cw, chh = 442, 165
gap = 20


def draw_icon(box, kind):
    x0, y0, x1, y1 = box
    d.rectangle(box, outline=INK, width=1)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "ballot":
        d.rectangle([x0, y0, x1, y1], fill=(232, 238, 244))
        d.rectangle([x0 + 52, y0 + 34, x0 + 128, y1 - 16], fill=(24, 58, 110))
        d.rectangle([x0 + 52, y0 + 34, x0 + 128, y0 + 52], fill=(158, 24, 24))
        d.rectangle([x0 + 68, y0 + 62, x0 + 112, y0 + 72], fill=(255, 255, 255))
        d.text((x0 + 16, y0 + 8), "TAIPEI", font=font(SANS_B, 15), fill=INK)
        d.line([(x0 + 132, y0 + 60), (x0 + 146, y0 + 76), (x0 + 168, y0 + 44)],
               fill=RED, width=5)
    elif kind == "drone":
        d.rectangle([x0, y0, x1, y1], fill=(16, 22, 40))
        for sx, sy in [(x0 + 24, y0 + 20), (x1 - 30, y0 + 34), (x0 + 44, y1 - 24),
                       (x1 - 18, y1 - 30)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
        d.ellipse([cx - 26, cy - 10, cx + 26, cy + 10], fill=(120, 120, 120))
        for dx, dy in [(-30, -14), (30, -14), (-30, 14), (30, 14)]:
            d.line([(cx + dx * 0.6, cy + dy * 0.6), (cx + dx, cy + dy)],
                   fill=(200, 200, 200), width=3)
            d.ellipse([cx + dx - 9, cy + dy - 3, cx + dx + 9, cy + dy + 3],
                      outline=(255, 255, 255), width=2)
        d.text((x0 + 10, y0 + 6), "1,246", font=font(SANS_B, 17),
               fill=(250, 205, 60))
    elif kind == "shield":
        d.rectangle([x0, y0, x1, y1], fill=(24, 58, 110))
        d.polygon([(cx, y0 + 14), (cx + 44, y0 + 30), (cx + 44, cy + 6),
                   (cx, y1 - 14), (cx - 44, cy + 6), (cx - 44, y0 + 30)],
                  fill=(240, 240, 240))
        d.line([(cx - 20, cy), (cx - 6, cy + 14), (cx + 22, cy - 16)],
               fill=RED, width=5)
        d.line([(x0 + 14, y0 + 14), (x0 + 40, y0 + 30)], fill=(250, 205, 60),
               width=3)
    elif kind == "cross":
        d.rectangle([x0, y0, x1, y1], fill=(226, 214, 190))
        d.rectangle([cx - 12, y0 + 16, cx + 12, y1 - 16], fill=(255, 255, 255))
        d.rectangle([x0 + 22, cy - 12, x1 - 22, cy + 12], fill=(255, 255, 255))
        d.rectangle([cx - 12, y0 + 16, cx + 12, y1 - 16], outline=RED, width=2)
        d.rectangle([x0 + 22, cy - 12, x1 - 22, cy + 12], outline=RED, width=2)
        d.rectangle([cx - 4, y0 + 24, cx + 4, y1 - 24], fill=RED)
        d.rectangle([x0 + 30, cy - 4, x1 - 30, cy + 4], fill=RED)
    elif kind == "parliament":
        d.rectangle([x0, y0, x1, y1], fill=(232, 238, 244))
        d.polygon([(x0 + 20, y0 + 34), (cx, y0 + 12), (x1 - 20, y0 + 34)],
                  fill=(158, 24, 24))
        for px in (x0 + 26, x0 + 62, x0 + 98, x0 + 134):
            d.rectangle([px, y0 + 40, px + 12, y1 - 22], fill=(24, 58, 110))
        d.rectangle([x0 + 16, y1 - 22, x1 - 16, y1 - 12], fill=(24, 58, 110))
        d.text((x0 + 12, y0 + 6), "MELBOURNE", font=font(SANS_B, 13), fill=INK)
    elif kind == "gavel":
        d.rectangle([x0, y0, x1, y1], fill=(58, 40, 26))
        d.rectangle([x0 + 30, cy - 14, x0 + 110, cy + 2], fill=(196, 148, 96))
        d.rectangle([x0 + 96, cy - 26, x0 + 112, cy + 14], fill=(150, 108, 66))
        d.line([(x0 + 116, cy + 8), (x0 + 150, cy - 18)], fill=(196, 148, 96),
               width=8)
        d.rectangle([x0 + 40, y1 - 22, x0 + 140, y1 - 12], fill=(120, 120, 120))
        d.text((x0 + 12, y0 + 8), "123", font=font(SANS_B, 20),
               fill=(250, 205, 60))


for i, (kick, head, body, kind) in enumerate(stories):
    col, row = i % 2, i // 2
    x = gx + col * (cw + gap)
    y = gy + row * (chh + 12)
    d.rectangle([x, y, x + cw, y + chh], outline=INK, width=1)
    draw_icon((x + 10, y + 10, x + 188, y + 98), kind)
    tx = x + 200
    yy = kicker(d, (tx, y + 12), kick)
    yy = para(d, (tx, yy + 1), head, font(SERIF, 21), cw - 212, spacing=1)
    para(d, (tx, yy + 4), body, font(SANS, 13), cw - 212, spacing=2)

# ---- footer --------------------------------------------------------------
fy = gy + 3 * chh + 2 * 12 + 10
d.line([60, fy, W - 60, fy], fill=INK, width=2)
d.text((60, fy + 8),
       "THE WORLD TODAY  •  Seven stories that defined Saturday, 28 November 2026.",
       font=font(SANS, 14), fill=INK)
d.text((60, fy + 30),
       "ALSO: Spain votes in a snap election on Sunday  •  Airstrike on a Myanmar wedding kills about 20  •  Tribunal rejects Argentina's bid to halt Falklands drilling.",
       font=font(SANS, 13), fill=GREY)
d.line([60, fy + 56, W - 60, fy + 56], fill=INK, width=1)
d.text((60, fy + 64),
       "MARKETS:  S&P 500 7,297  +1.6%   •   FTSE 100 10,699  +0.8%   •   Brent crude $90.84   •   Gold $3,668",
       font=font(SANS_B, 15), fill=INK)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
