#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news poster (1024x1024 PNG).

Written from scratch in this session. Six stories, each verified against
reporting dated 29 November 2026 (or, for the South Sudan extension, the
official notice whose new window opens on 29 November).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 241, 227)
INK = (24, 28, 44)
NAVY = (18, 38, 76)
GOLD = (198, 148, 44)
CARD = (255, 253, 247)
MUTED = (92, 96, 110)
RULE = (210, 200, 170)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_ballot(d, x, y, s, color):
    # simple ballot box with a tick
    d.rectangle([x, y + s * 0.35, x + s, y + s], outline=color, width=4)
    d.rectangle([x + s * 0.28, y, x + s * 0.72, y + s * 0.38], fill=color)
    d.line([(x + s * 0.25, y + s * 0.62), (x + s * 0.45, y + s * 0.82),
            (x + s * 0.80, y + s * 0.40)], fill=color, width=5)


def draw_barrel(d, x, y, s, color):
    d.rounded_rectangle([x + s * 0.15, y, x + s * 0.85, y + s], radius=8,
                        outline=color, width=4)
    d.line([(x + s * 0.15, y + s * 0.28), (x + s * 0.85, y + s * 0.28)],
           fill=color, width=3)
    d.line([(x + s * 0.15, y + s * 0.72), (x + s * 0.85, y + s * 0.72)],
           fill=color, width=3)
    d.text((x + s * 0.5, y + s * 0.5), "OIL", font=font(SANS_B, 22),
           fill=color, anchor="mm")


def draw_cross(d, x, y, s, color):
    d.rectangle([x + s * 0.38, y, x + s * 0.62, y + s], fill=color)
    d.rectangle([x, y + s * 0.38, x + s, y + s * 0.62], fill=color)


def draw_tally(d, x, y, s, color):
    for i in range(4):
        xx = x + i * s * 0.2
        d.line([(xx, y + s), (xx + s * 0.08, y)], fill=color, width=5)
    d.line([(x - s * 0.05, y + s * 0.15), (x + s * 0.85, y + s * 0.75)],
           fill=color, width=5)


def draw_ball(d, x, y, s, color):
    d.ellipse([x, y + s * 0.2, x + s, y + s * 0.8], outline=color, width=5)
    d.line([(x + s * 0.28, y + s * 0.2), (x + s * 0.72, y + s * 0.8)],
           fill=color, width=3)
    d.line([(x + s * 0.72, y + s * 0.2), (x + s * 0.28, y + s * 0.8)],
           fill=color, width=3)


def draw_calendar(d, x, y, s, color):
    d.rounded_rectangle([x, y + s * 0.15, x + s, y + s], radius=6,
                        outline=color, width=4)
    d.line([(x, y + s * 0.38), (x + s, y + s * 0.38)], fill=color, width=3)
    d.line([(x + s * 0.3, y), (x + s * 0.3, y + s * 0.3)], fill=color, width=4)
    d.line([(x + s * 0.7, y), (x + s * 0.7, y + s * 0.3)], fill=color, width=4)
    d.text((x + s * 0.5, y + s * 0.68), "29", font=font(SANS_B, 30),
           fill=color, anchor="mm")


STORIES = [
    ("EUROPE · SPAIN", "Spain votes in snap election",
     "S\u00e1nchez seeks another term as polls tip the PP and Vox to a majority of 176 seats.",
     (178, 34, 34), draw_ballot),
    ("ENERGY · OPEC+", "OPEC+ decides its 2027 oil plan",
     "Ministers meet on Sunday; output targets set to stay flat for the first quarter of 2027.",
     (32, 92, 64), draw_barrel),
    ("EUROPE · SWITZERLAND", "Swiss vote on four questions",
     "Fireworks, arms exports, pension funding and the marriage tax \u2014 all on one ballot.",
     (198, 148, 44), draw_cross),
    ("AUSTRALIA · VICTORIA", "Victoria count goes on",
     "The Coalition wins a majority; Labor routed and One Nation takes about a fifth of the vote.",
     (24, 80, 130), draw_tally),
    ("SPORT · RUGBY", "France v South Africa \u2014 the final",
     "The first Nations Championship final, at Twickenham, kicks off at 16:40.",
     (90, 40, 110), draw_ball),
    ("AFRICA · SOUTH SUDAN", "Voter sign-up extended a week",
     "Registration now runs 29 Nov \u2013 5 Dec ahead of the February 2027 elections.",
     (150, 84, 20), draw_calendar),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 174], fill=GOLD)
    d.text((W // 2, 52), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 58), fill=(250, 246, 236), anchor="mm")
    d.text((W // 2, 118), "SUNDAY  29  NOVEMBER  2026",
           font=font(SANS_B, 30), fill=(232, 196, 110), anchor="mm")
    d.text((W // 2, 152), "Six stories from one Sunday, as reported that day",
           font=font(SERIF, 22), fill=(200, 208, 224), anchor="mm")

    # Story grid: 2 columns x 3 rows
    margin, gap = 28, 20
    cw = (W - 2 * margin - gap) // 2
    ch = 236
    top = 196
    for i, (kicker, head, body, color, icon) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (cw + gap)
        y = top + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD,
                            outline=RULE, width=2)
        d.rectangle([x, y, x + cw, y + 8], fill=color)
        icon(d, x + 22, y + 30, 64, color)
        d.text((x + 108, y + 28), kicker, font=font(SANS_B, 21), fill=color)
        lines = wrap(d, head, font(SERIF_B, 30), cw - 130)
        yy = y + 58
        for ln in lines[:2]:
            d.text((x + 108, yy), ln, font=font(SERIF_B, 30), fill=INK)
            yy += 36
        blines = wrap(d, body, font(SANS, 22), cw - 44)
        yy = y + 138
        for ln in blines[:3]:
            d.text((x + 22, yy), ln, font=font(SANS, 22), fill=MUTED)
            yy += 28

    # Footer
    fy = top + 3 * ch + 2 * gap + 14
    d.line([(margin, fy), (W - margin, fy)], fill=RULE, width=2)
    d.text((W // 2, fy + 22),
           "Sources: Reuters \u00b7 AP \u00b7 swissinfo \u00b7 ABC \u00b7 South Sudan National Elections Commission",
           font=font(SANS, 19), fill=MUTED, anchor="mm")
    d.text((W // 2, fy + 50), "make.fun bounty news-image-20261129 \u2014 $100 shared by the top 50 entries",
           font=font(SANS, 19), fill=MUTED, anchor="mm")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
