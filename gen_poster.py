#!/usr/bin/env python3
"""The World in One Day — Saturday, 5 December 2026.

Draws a single 1024x1024 newspaper front-page poster summarising the
world news of Saturday 5 December 2026, using only Pillow and shapes
drawn in code (no downloaded images, no external assets).

Every fact on the poster comes from real reporting found on
4-5 December 2026 (BBC, Associated Press, Reuters, CNN, Smithsonian,
State of California). Sources are credited on the poster and in
README.md.

Run:  python3 gen_poster.py   ->  writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (248, 243, 230)      # newsprint cream
INK = (26, 26, 26)           # near-black
RED = (163, 18, 18)          # headline accent
BLUE = (31, 78, 121)         # sea / links
GREY = (90, 86, 76)          # secondary text
RULE = (60, 58, 50)          # rules
SKY = (178, 208, 224)
SEA = (46, 96, 140)
SEA_DARK = (28, 68, 104)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill=INK, leading=None,
                 max_lines=None, align="left"):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    lines = wrap(draw, text, fnt, max_width)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        # trim the last line and add an ellipsis
        while lines and draw.textlength(lines[-1] + " ...", font=fnt) > max_width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + " ..."
    for line in lines:
        if align == "center":
            lx = x + (max_width - draw.textlength(line, font=fnt)) / 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_headline(draw, text, fnt_name, max_width, start_size, min_size=24):
    """Largest size (stepping down) whose wrap fits in two lines."""
    size = start_size
    while size > min_size:
        fnt = font(fnt_name, size)
        if len(wrap(draw, text, fnt, max_width)) <= 2:
            return fnt
        size -= 2
    return font(fnt_name, min_size)


# ---------------------------------------------------------------- icons

def draw_icon(draw, kind, x, y, s, color):
    """Tiny pictogram drawn with primitives inside a s x s box."""
    if kind == "atom":  # Sarov / nuclear centre
        cx, cy, r = x + s // 2, y + s // 2, s // 2 - 3
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)
        for ang in (0, 60, 120):
            draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2],
                     0, 360, fill=color, width=2)
    elif kind == "chip":  # Nvidia
        draw.rounded_rectangle([x + 6, y + 6, x + s - 6, y + s - 6],
                               radius=3, outline=color, width=2)
        draw.rectangle([x + 11, y + 11, x + s - 11, y + s - 11],
                       outline=color, width=1)
        for i in range(3):
            px = x + 9 + i * 6
            draw.line([px, y + 2, px, y + 6], fill=color, width=2)
            draw.line([px, y + s - 6, px, y + s - 2], fill=color, width=2)
            draw.line([x + 2, y + 9 + i * 6, x + 6, y + 9 + i * 6],
                      fill=color, width=2)
            draw.line([x + s - 6, y + 9 + i * 6, x + s - 2, y + 9 + i * 6],
                      fill=color, width=2)
    elif kind == "pin":  # Papua
        cx = x + s // 2
        draw.ellipse([cx - 8, y + 3, cx + 8, y + 19], outline=color, width=2)
        draw.ellipse([cx - 3, y + 8, cx + 3, y + 14], fill=color)
        draw.polygon([(cx - 5, y + 17), (cx + 5, y + 17), (cx, y + s - 3)],
                     fill=color)
    elif kind == "note":  # Billie Holiday
        draw.ellipse([x + 5, y + s - 11, x + 13, y + s - 4], fill=color)
        draw.rectangle([x + 12, y + 6, x + 14, y + s - 8], fill=color)
        draw.polygon([(x + 14, y + 6), (x + 24, y + 10), (x + 14, y + 14)],
                     fill=color)
    elif kind == "bars":  # US jobs
        heights = (8, 14, 6)
        for i, hh in enumerate(heights):
            bx = x + 4 + i * 8
            draw.rectangle([bx, y + s - 4 - hh, bx + 5, y + s - 4], fill=color)
    elif kind == "coin":  # Bitcoin
        cx, cy, r = x + s // 2, y + s // 2, s // 2 - 2
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)
        draw.text((cx - 5, cy - 8), "B", font=font(SANS_B, 13), fill=color)
    elif kind == "scales":  # Bolton / law
        cx = x + s // 2
        draw.line([cx, y + 4, cx, y + s - 5], fill=color, width=2)
        draw.line([x + 4, y + 8, x + s - 4, y + 8], fill=color, width=2)
        draw.polygon([(x + 3, y + 8), (x + 9, y + 8), (x + 6, y + 16)],
                     outline=color, width=2)
        draw.polygon([(x + s - 9, y + 8), (x + s - 3, y + 8),
                      (x + s - 6, y + 16)], outline=color, width=2)
        draw.line([x + 4, y + s - 4, x + s - 4, y + s - 4], fill=color, width=2)
    elif kind == "bridge":  # wildlife crossing
        draw.arc([x + 2, y + 4, x + s - 2, y + s - 2], 180, 360,
                 fill=color, width=2)
        draw.line([x + 2, y + s - 8, x + s - 2, y + s - 8], fill=color, width=2)
        for px in (x + 8, x + s // 2, x + s - 9):
            draw.line([px, y + 12, px, y + s - 8], fill=color, width=1)


# ------------------------------------------------------- lead illustration

def draw_lead_art(draw, x0, y0, x1, y1):
    """Strait of Hormuz scene: sky, jet, tanker, mines, drone boat.

    All shapes stay inside the panel [x0, y0, x1, y1]; the bottom 18 px
    are a dark caption band (the caption itself is drawn by build()).
    """
    horizon = y0 + (y1 - y0) * 2 // 5
    band_h = 18
    sea_bottom = y1 - band_h
    # sky and sea
    draw.rectangle([x0, y0, x1, horizon], fill=SKY)
    draw.rectangle([x0, horizon, x1, y1], fill=SEA)
    draw.rectangle([x0, y1 - band_h, x1, y1], fill=SEA_DARK)
    # sun
    draw.ellipse([x1 - 52, y0 + 10, x1 - 18, y0 + 44], fill=(240, 196, 90))
    # clouds
    for cx, cy in ((x0 + 40, y0 + 18), (x0 + 150, y0 + 8), (x0 + 250, y0 + 24)):
        draw.ellipse([cx, cy, cx + 46, cy + 14], fill=(235, 240, 242))
        draw.ellipse([cx + 12, cy - 7, cx + 40, cy + 8], fill=(235, 240, 242))
    # jet silhouette (nose right) with dashed flight path behind it
    jx, jy = x0 + 44, y0 + 34
    draw.polygon([(jx + 58, jy + 8), (jx + 24, jy + 2), (jx + 8, jy - 4),
                  (jx + 12, jy + 8), (jx + 4, jy + 10), (jx + 26, jy + 14),
                  (jx + 32, jy + 26), (jx + 38, jy + 12), (jx + 58, jy + 11)],
                 fill=INK)
    for i in range(4):
        draw.line([jx - 6 - i * 14, jy + 28, jx - i * 14, jy + 28],
                  fill=(255, 255, 255), width=2)
    # tanker (left, on the sea)
    tx, ty = x0 + 18, horizon + 22
    draw.polygon([(tx, ty), (tx + 150, ty), (tx + 138, ty + 26),
                  (tx + 12, ty + 26)], fill=(32, 32, 36))
    draw.rectangle([tx + 18, ty - 22, tx + 46, ty], fill=(150, 40, 32))
    draw.rectangle([tx + 52, ty - 16, tx + 78, ty], fill=(196, 148, 44))
    draw.rectangle([tx + 84, ty - 22, tx + 112, ty], fill=(60, 90, 120))
    draw.rectangle([tx + 122, ty - 30, tx + 134, ty], fill=(32, 32, 36))
    # smoke from the tanker
    for sx, sy, sr in ((tx + 128, ty - 44, 8), (tx + 140, ty - 58, 11),
                       (tx + 154, ty - 74, 13)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(120, 118, 112))
    # naval mines: spiked dots in the water, clear of the caption band
    for mx, my in ((x0 + 210, horizon + 28), (x0 + 262, horizon + 48),
                   (x0 + 300, horizon + 22)):
        draw.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=INK)
        for dx, dy in ((-7, 0), (7, 0), (0, -7), (0, 7)):
            draw.line([mx, my, mx + dx, my + dy], fill=INK, width=2)
    # drone boat (small, bottom right) with wake
    bx, by = x1 - 118, sea_bottom - 26
    draw.polygon([(bx, by), (bx + 62, by), (bx + 54, by + 12),
                  (bx + 8, by + 12)], fill=(228, 228, 222))
    draw.line([bx + 30, by, bx + 30, by - 16], fill=INK, width=2)
    draw.ellipse([bx + 26, by - 20, bx + 34, by - 12], fill=RED)
    for i in range(3):
        draw.arc([bx - 34 + i * 8, by + 4, bx - 6 + i * 8, by + 18],
                 200, 340, fill=(255, 255, 255), width=2)
    # waves (rows kept inside the sea, above the caption band)
    for wy in (horizon + 12, horizon + 44):
        for wx in range(x0 + 6, x1 - 20, 44):
            draw.arc([wx, wy, wx + 30, wy + 10], 180, 360,
                     fill=(200, 220, 235), width=2)


# ------------------------------------------------------------------ poster

LEAD_HEADLINE = "F-16 DOWN IN THE STRAIT; PILOT RESCUED BY DRONE BOAT"
LEAD_DECK = ("A week of mine strikes on tankers — and a shadow war at sea — "
             "reaches the air.")
LEAD_BODY = (
    "A U.S. F-16 went down near the Strait of Hormuz on Friday. The pilot "
    "ejected and was first pulled from the water by an unmanned U.S. Navy "
    "drone boat, then by an Air Force rescue team. The Pentagon treats the "
    "loss as a likely shootdown by Iranian missiles; the cause is not yet "
    "confirmed. Days earlier, Iran said three oil tankers struck naval "
    "mines in the strait. (CNN / AP / Washington Post)"
)

STORIES = [
    ("RUSSIA", "atom", "Blast kills five at Russian nuclear centre",
     "An explosion at the VNIIEF research centre in Sarov killed five staff "
     "on Thursday. Officials said radiation levels were normal and blamed "
     "the self-detonation of a powder charge. (BBC / AP / Reuters)"),
    ("TECHNOLOGY", "chip", "Nvidia chief grilled over chips 'smuggled to China'",
     "Jensen Huang faced a bruising U.S. Senate hearing over claims Nvidia "
     "chips reached China. He said he did not know or could not recall more "
     "than 200 times in a private interview. Nvidia shares slid. (BBC / AP)"),
    ("INDONESIA", "pin", "At least 62 killed in Papua riots",
     "Riots in Indonesia's Papua region killed at least 62 people and "
     "injured 69, police said, after rumours spread that Papuan students "
     "had been killed in Sulawesi. Over 11,000 residents were evacuated. "
     "(Reuters / AP)"),
    ("MUSIC", "note", "Trump pardons Billie Holiday, 80 years on",
     "President Trump posthumously pardoned jazz legend Billie Holiday, "
     "nearly 80 years after her narcotics conviction — one of 63 pardons "
     "and commutations signed on Thursday. (BBC / AP)"),
    ("ECONOMY", "bars", "U.S. jobs fall by 6,000 in November",
     "American employers cut 6,000 jobs in November, far below the 90,000 "
     "gain economists expected, though unemployment dipped to 4% ahead of "
     "the Federal Reserve's rate decision. (BBC / Reuters)"),
    ("MARKETS", "coin", "Bitcoin sinks to a two-year low",
     "Bitcoin tumbled to its lowest in two years as fears grew that "
     "artificial intelligence could break today's encryption, rattling "
     "crypto and tech markets alike. (BBC / AP)"),
    ("UNITED STATES", "scales", "Bolton jailed for six months",
     "Former national security adviser John Bolton was sentenced to six "
     "months in prison after pleading guilty in a classified-documents "
     "case. (AP)"),
    ("CALIFORNIA", "bridge", "World's largest wildlife crossing opens",
     "The Wallis Annenberg Wildlife Crossing opened over ten lanes of "
     "Highway 101 near Los Angeles — 1,250 feet of bridge, 13 acres, "
     "$114m — giving mountain lions a safe way across. (BBC / AP)"),
]

FOOTER = ("Sources: BBC, Associated Press, Reuters, CNN, Smithsonian, State "
          "of California — reporting of 4–5 December 2026. All illustrations "
          "drawn in code; no photographs. The World in One Day is a one-page "
          "news poster generated with Python + Pillow.")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # double border
    draw.rectangle([10, 10, W - 11, H - 11], outline=RULE, width=2)
    draw.rectangle([18, 18, W - 19, H - 19], outline=RULE, width=1)

    # ---- masthead ----
    top = "SATURDAY  •  5 DECEMBER 2026  •  ONE DAY, ONE IMAGE"
    f_top = font(SANS_B, 14)
    tw = draw.textlength(top, font=f_top)
    draw.text(((W - tw) / 2, 30), top, font=f_top, fill=GREY)

    f_title = font(SERIF_B, 58)
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=f_title)
    draw.text(((W - tw) / 2, 52), title, font=f_title, fill=INK)

    draw.line([30, 122, W - 30, 122], fill=RULE, width=2)
    draw.line([30, 126, W - 30, 126], fill=RULE, width=1)
    tag = "Vol. I — No. 1  •  All the news that fits on one page  •  Price: one read"
    f_tag = font(SANS, 12)
    tw = draw.textlength(tag, font=f_tag)
    draw.text(((W - tw) / 2, 132), tag, font=f_tag, fill=GREY)

    # ---- lead story ----
    y = 158
    f_kick = font(SANS_B, 13)
    draw.text((30, y), "LEAD STORY — THE STRAIT OF HORMUZ",
              font=f_kick, fill=RED)
    y += 22
    f_head = fit_headline(draw, LEAD_HEADLINE, SERIF_B, W - 60, 36)
    y = draw_wrapped(draw, 30, y, LEAD_HEADLINE, f_head, W - 60,
                     leading=int(f_head.size * 1.12), max_lines=2)
    y += 6
    f_deck = font(SERIF, 17)
    # deck is italicised by rendering in the serif italic face if present
    try:
        f_deck = ImageFont.truetype(
            os.path.join(FONT_DIR, "DejaVuSerif-Italic.ttf"), 17)
    except OSError:
        pass
    y = draw_wrapped(draw, 30, y, LEAD_DECK, f_deck, W - 60,
                     fill=(64, 60, 52), leading=22, max_lines=2)
    y += 8
    body_top = y
    # body text, left column; illustration, right column
    art_x0, art_y0, art_x1 = 622, body_top, W - 30
    art_y1 = 442
    f_body = font(SERIF, 15)
    draw_wrapped(draw, 30, body_top, LEAD_BODY, f_body, art_x0 - 30 - 16,
                 leading=20, max_lines=9)
    draw_lead_art(draw, art_x0, art_y0, art_x1, art_y1)
    draw.rectangle([art_x0, art_y0, art_x1, art_y1], outline=RULE, width=1)
    f_cap = font(SANS, 10)
    draw.text((art_x0 + 6, art_y1 - 15),
              "The Strait of Hormuz — tanker, jet, drone boat. Drawn in code.",
              font=f_cap, fill=(255, 255, 255))

    # ---- divider + section label ----
    draw.line([30, 458, W - 30, 458], fill=RULE, width=2)
    f_sec = font(SANS_B, 13)
    draw.text((30, 466), "THE REST OF THE DAY", font=f_sec, fill=INK)
    draw.text((W - 30 - draw.textlength("EIGHT MORE STORIES", font=f_sec),
               466), "EIGHT MORE STORIES", font=f_sec, fill=GREY)

    # ---- supporting grid: 2 columns x 4 rows ----
    gx, gy = 30, 492
    cw, ch, gapx, gapy = 472, 116, 10, 8
    f_story_kick = font(SANS_B, 11)
    f_story_head = font(SERIF_B, 17)
    f_story_body = font(SERIF, 12)
    for i, (kicker, icon, headline, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        cx = gx + col * (cw + gapx)
        cy = gy + row * (ch + gapy)
        if row > 0:
            draw.line([30, cy - 5, W - 30, cy - 5], fill=(200, 194, 178),
                      width=1)
        # icon + kicker
        draw_icon(draw, icon, cx, cy, 30, RED)
        draw.text((cx + 36, cy + 2), kicker, font=f_story_kick, fill=RED)
        # headline may need a second line
        hl_lines = wrap(draw, headline, f_story_head, cw - 36)
        hy = cy + 17
        for line in hl_lines:
            draw.text((cx + 36, hy), line, font=f_story_head, fill=INK)
            hy += 21
        by = hy + 2
        draw_wrapped(draw, cx, by, body, f_story_body, cw,
                     leading=15, max_lines=3)

    # ---- footer ----
    fy = 968
    draw.line([30, fy, W - 30, fy], fill=RULE, width=1)
    f_foot = font(SANS, 10)
    draw_wrapped(draw, 30, fy + 8, FOOTER, f_foot, W - 60,
                 fill=GREY, leading=13, max_lines=3)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print("wrote %s (%dx%d)" % (out, W, H))
    return out


if __name__ == "__main__":
    build()
