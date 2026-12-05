#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024 PNG).

Drawn with Pillow. All text is set with DejaVu fonts; all pictures are
simple flat illustrations drawn with ImageDraw. No external assets.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (178, 34, 34)
BLUE = (38, 84, 124)
GREY = (90, 90, 90)
RULE = (60, 60, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    return para(draw, x, y, text, fnt, max_w, leading)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer frame ----
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=4)
d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

# ---- masthead ----
d.text((W // 2, 30), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
       fill=INK, anchor="ma")
d.line([60, 108, W - 60, 108], fill=RULE, width=2)
d.text((W // 2, 118), "SATURDAY, 5 DECEMBER 2026", font=font(SANS_B, 30),
       fill=RED, anchor="ma")
d.text((W // 2, 152), "WORLD NEWS  •  ONE DAY  •  ONE PAGE",
       font=font(SANS, 15), fill=GREY, anchor="ma")
d.line([28, 178, W - 28, 178], fill=INK, width=3)

# ---- lead story: F-16 ----
# illustration panel (left)
px0, py0, px1, py1 = 28, 192, 500, 428
d.rectangle([px0, py0, px1, py1], outline=INK, width=2)
# sky
d.rectangle([px0 + 2, py0 + 2, px1 - 2, py0 + 130], fill=(178, 210, 232))
d.ellipse([px0 + 60, py0 + 30, px0 + 102, py0 + 72], fill=(250, 214, 120))
# sea
d.rectangle([px0 + 2, py0 + 130, px1 - 2, py1 - 2], fill=(38, 84, 124))
for yy in (py0 + 155, py0 + 185, py0 + 215):
    d.arc([px0 + 20, yy, px0 + 120, yy + 22], 180, 360, fill=(247, 242, 231), width=3)
    d.arc([px0 + 150, yy, px0 + 250, yy + 22], 180, 360, fill=(247, 242, 231), width=3)
# jet silhouette diving (nose right)
d.polygon([(px0 + 110, py0 + 62), (px0 + 300, py0 + 100), (px0 + 288, py0 + 112),
           (px0 + 140, py0 + 84)], fill=(60, 60, 60))
d.polygon([(px0 + 276, py0 + 94), (px0 + 322, py0 + 82), (px0 + 324, py0 + 96),
           (px0 + 284, py0 + 106)], fill=(60, 60, 60))
d.polygon([(px0 + 150, py0 + 66), (px0 + 168, py0 + 42), (px0 + 184, py0 + 68)],
          fill=(60, 60, 60))
# parachute
d.arc([px0 + 380, py0 + 30, px0 + 440, py0 + 80], 180, 360, fill=(178, 34, 34), width=4)
d.line([px0 + 410, py0 + 55, px0 + 398, py0 + 92], fill=INK, width=2)
d.line([px0 + 410, py0 + 55, px0 + 422, py0 + 92], fill=INK, width=2)
# rescue boat (right side, clear of the label)
d.polygon([(px0 + 300, py1 - 46), (px0 + 392, py1 - 46), (px0 + 380, py1 - 20),
           (px0 + 312, py1 - 20)], fill=(232, 98, 40))
d.rectangle([px0 + 332, py1 - 62, px0 + 358, py1 - 46], fill=(232, 98, 40))
d.text((px0 + 8, py0 + 8), "STRAIT OF HORMUZ", font=font(SANS_B, 13), fill=INK)

# lead text (right)
tx = 520
d.text((tx, 196), "LEAD STORY  •  MIDDLE EAST", font=font(SANS_B, 15), fill=RED)
y = headline(d, tx, 222, "F-16 DOWN OVER THE GULF",
             font(SERIF_B, 40), 476, 46)
para(d, tx, y + 8,
     "A US fighter jet crashes into the Strait of Hormuz. "
     "The pilot is rescued — with help from an uncrewed boat.",
     font(SANS, 19), 476, 26)
d.line([28, 442, W - 28, 442], fill=INK, width=2)

# ---- row 2: two stories ----
def story_icon_court(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 238), outline=INK, width=2)
    # courthouse: pediment + columns
    d.polygon([(x0 + 30, y0 + 42), (x0 + 110, y0 + 42), (x0 + 70, y0 + 18)],
              fill=(38, 84, 124))
    for cx in (x0 + 38, x0 + 62, x0 + 86):
        d.rectangle([cx, y0 + 46, cx + 8, y0 + 82], fill=(38, 84, 124))
    d.rectangle([x0 + 28, y0 + 82, x0 + 112, y0 + 90], fill=(38, 84, 124))


def story_icon_flags(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(226, 232, 238), outline=INK, width=2)
    # US flag (simplified)
    d.rectangle([x0 + 14, y0 + 22, x0 + 66, y0 + 58], outline=INK, width=1)
    for i in range(4):
        d.rectangle([x0 + 14, y0 + 22 + i * 9, x0 + 66, y0 + 26 + i * 9],
                    fill=(178, 34, 34))
    d.rectangle([x0 + 14, y0 + 22, x0 + 34, y0 + 40], fill=(38, 84, 124))
    # Russian tricolour
    d.rectangle([x0 + 74, y0 + 22, x0 + 126, y0 + 34], fill=(247, 242, 231),
                outline=INK, width=1)
    d.rectangle([x0 + 74, y0 + 34, x0 + 126, y0 + 46], fill=(38, 84, 124))
    d.rectangle([x0 + 74, y0 + 46, x0 + 126, y0 + 58], fill=(178, 34, 34))
    d.line([x0 + 70, y0 + 14, x0 + 70, y0 + 78], fill=INK, width=2)
    d.line([x0 + 130, y0 + 14, x0 + 130, y0 + 78], fill=INK, width=2)


def row2_story(x0, w, icon_fn, kicker, head, deck):
    story_icon_court(x0, 452, x0 + 140, 452 + 108) if icon_fn == "court" \
        else story_icon_flags(x0, 452, x0 + 140, 452 + 108)
    tx = x0 + 152
    d.text((tx, 452), kicker, font=font(SANS_B, 14), fill=RED)
    y = headline(d, tx, 474, head, font(SERIF_B, 25), w - 152, 28)
    para(d, tx, y + 4, deck, font(SANS, 16), w - 152, 20)


row2_story(28, 484, "court", "UNITED STATES",
           "FORT HOOD SHOOTER TO FACE FIRING SQUAD",
           "Court refuses to halt Nidal Hasan's execution — "
           "the first since 1961.")
row2_story(540, 456, "flags", "FLORIDA SUMMIT",
           "PUTIN TO SKIP TRUMP'S G20",
           "Russia's president will not attend the G20 summit in "
           "Florida; Moscow will send a top official instead.")
d.line([28, 604, W - 28, 604], fill=INK, width=2)

# ---- row 3: three stories ----
def mini_icon(x0, y0, kind):
    d.rectangle([x0, y0, x0 + 64, y0 + 64], fill=(226, 232, 238), outline=INK, width=2)
    if kind == "globe":
        d.ellipse([x0 + 10, y0 + 10, x0 + 54, y0 + 54], outline=BLUE, width=3)
        d.ellipse([x0 + 26, y0 + 10, x0 + 38, y0 + 54], outline=BLUE, width=2)
        d.line([x0 + 10, y0 + 32, x0 + 54, y0 + 32], fill=BLUE, width=2)
    elif kind == "gavel":
        d.rectangle([x0 + 12, y0 + 16, x0 + 44, y0 + 28], fill=BLUE)
        d.line([x0 + 28, y0 + 28, x0 + 46, y0 + 52], fill=INK, width=4)
        d.rectangle([x0 + 14, y0 + 52, x0 + 52, y0 + 58], fill=GREY)
    else:  # chart
        for i, h in enumerate((16, 26, 36, 22)):
            d.rectangle([x0 + 10 + i * 12, y0 + 54 - h, x0 + 19 + i * 12, y0 + 54],
                        fill=RED if i == 3 else BLUE)


def row3_story(x0, w, kind, kicker, head, deck):
    mini_icon(x0, 618, kind)
    tx = x0 + 76
    d.text((tx, 618), kicker, font=font(SANS_B, 13), fill=RED)
    y = headline(d, tx, 638, head, font(SERIF_B, 21), w - 76, 24)
    para(d, tx, y + 4, deck, font(SANS, 14), w - 76, 18)


row3_story(28, 312, "globe", "ECONOMY",
           "LAGARDE TO LEAD WORLD FORUM",
           "Outgoing ECB chief is elected to chair the World Economic Forum.")
row3_story(356, 312, "gavel", "WASHINGTON",
           "BOLTON JAILED FOR SIX MONTHS",
           "Sentenced over classified material kept for his memoir.")
row3_story(684, 312, "chart", "JOBS",
           "US JOBS FALL BY 6,000",
           "November payrolls miss expectations as the labour market cools.")
d.line([28, 760, W - 28, 760], fill=INK, width=2)

# ---- briefs strip ----
d.text((28, 774), "AROUND THE WORLD IN BRIEF", font=font(SANS_B, 17), fill=INK)
d.line([28, 802, W - 28, 802], fill=RULE, width=1)


def brief(x0, y0, w, head, deck):
    d.text((x0, y0), "■ ", font=font(SANS_B, 14), fill=RED)
    d.text((x0 + 18, y0), head, font=font(SANS_B, 15), fill=INK)
    para(d, x0 + 18, y0 + 20, deck, font(SANS, 14), w - 18, 19)


brief(28, 812, 468, "PAPUA RIOTS KILL 62",
      "Protests over self-rule turn deadly in Indonesia.")
brief(528, 812, 468, "JAPAN RECOGNISES OVERSEAS SAME-SEX MARRIAGES",
      "A court ruling hailed by campaigners for equality.")
brief(28, 884, 468, "CONGO–RWANDA FIGHTING RESUMES",
      "Hours after a US-mediated peace treaty is signed in Washington.")
brief(528, 884, 468, "CHINA TESTS SATELLITE WEAPON",
      "First known attempt to shoot down a missile from orbit, sources say.")
d.line([28, 956, W - 28, 956], fill=RULE, width=1)
d.text((W // 2, 966), "Kim Jong-un returns to North Korea after a visit to China  •  "
       "Germany passes a new military service law",
       font=font(SANS, 14), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/entry-news-image-20261205/entry.png",
         optimize=True)
print("saved entry.png")
