#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page.

The submitted program is main.py (standard library only); this script is the
local drawing step that produces the entry.png main.py copies. Every headline
traces to a dated source listed in the entry notes.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "entry.png"
W = H = 1024

PAPER = (247, 241, 227)
INK = (17, 24, 39)
MUTED = (71, 85, 105)
CARD = (255, 252, 245)
RED = (185, 28, 28)
TEAL = (13, 110, 110)
GOLD = (146, 96, 10)
NAVY = (30, 58, 95)
GREEN = (22, 101, 52)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def tw(d, text, font):
    b = d.textbbox((0, 0), text, font=font)
    return b[2] - b[0]


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if tw(d, trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrap(d, x, y, text, font, fill, max_w, leading, max_lines=4):
    for line in wrap(d, text, font, max_w)[:max_lines]:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def card(d, box, accent):
    d.rounded_rectangle(box, radius=14, fill=CARD, outline=(210, 198, 170), width=2)
    d.rounded_rectangle([box[0], box[1], box[0] + 12, box[3]], radius=6, fill=accent)


def kicker(d, x, y, text, color):
    d.text((x, y), text, font=f(SANS_B, 20), fill=color)


def icon_dam(d, cx, cy, c):
    d.rectangle([cx - 52, cy - 30, cx + 52, cy + 6], outline=c, width=7)
    for dx in (-32, -10, 12, 34):
        d.line([cx + dx, cy - 28, cx + dx, cy + 4], fill=c, width=5)
    for dy in (18, 32, 46):
        d.arc([cx - 48, cy + dy - 12, cx - 8, cy + dy + 12], 0, 180, fill=c, width=5)
        d.arc([cx + 8, cy + dy - 12, cx + 48, cy + dy + 12], 0, 180, fill=c, width=5)


def icon_star(d, cx, cy, c):
    d.polygon([(cx, cy - 34), (cx + 10, cy - 10), (cx + 34, cy - 10), (cx + 15, cy + 5),
               (cx + 21, cy + 30), (cx, cy + 15), (cx - 21, cy + 30), (cx - 15, cy + 5),
               (cx - 34, cy - 10), (cx - 10, cy - 10)], fill=c)


def icon_pick(d, cx, cy, c):
    d.arc([cx - 40, cy - 34, cx + 40, cy + 26], 200, 340, fill=c, width=8)
    d.line([cx, cy - 8, cx, cy + 34], fill=c, width=8)


def icon_jet(d, cx, cy, c):
    d.polygon([(cx - 42, cy + 6), (cx + 8, cy - 8), (cx + 42, cy - 26), (cx + 30, cy + 8),
               (cx + 42, cy + 28), (cx + 6, cy + 16), (cx - 22, cy + 28), (cx - 16, cy + 12)], fill=c)


def icon_eye(d, cx, cy, c):
    d.ellipse([cx - 40, cy - 22, cx + 40, cy + 22], outline=c, width=7)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=c)


def icon_ball(d, cx, cy, c):
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=c, width=7)
    d.polygon([(cx, cy - 13), (cx + 13, cy - 4), (cx + 8, cy + 12), (cx - 8, cy + 12), (cx - 13, cy - 4)], fill=c)


def small_card(d, box, accent, kick, headline, caption, icon):
    card(d, box, accent)
    x = box[0] + 30
    y = box[1] + 16
    icon(d, box[2] - 62, box[1] + 52, accent)
    kicker(d, x, y, kick, accent)
    y += 30
    y = draw_wrap(d, x, y, headline, f(SERIF_B, 27), INK, box[2] - x - 110, 32, max_lines=3)
    y += 4
    draw_wrap(d, x, y, caption, f(SANS, 20), MUTED, box[2] - x - 24, 25, max_lines=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 10], fill=INK)
    d.text((40, 24), "THE WORLD TODAY", font=f(SERIF_B, 58), fill=INK)
    d.text((42, 92), "Saturday 5 December 2026", font=f(SANS_B, 30), fill=RED)
    d.text((W - 42 - tw(d, "One day · six stories", f(SANS_B, 22)), 98),
           "One day · six stories", font=f(SANS_B, 22), fill=MUTED)
    d.line([40, 138, W - 40, 138], fill=INK, width=4)

    # Lead story
    box = [40, 156, W - 40, 452]
    card(d, box, RED)
    icon_dam(d, W - 150, 250, RED)
    kicker(d, 70, 176, "UKRAINE · LEAD STORY", RED)
    draw_wrap(d, 70, 206, "12 killed as Russia hits Kyiv and Dnipro dam",
              f(SERIF_B, 44), INK, 660, 52, max_lines=3)
    draw_wrap(d, 70, 330,
              "Missiles targeted Kyiv and the Kaniv hydroelectric dam on the Dnipro, Ukrainian officials said. The dam road was closed.",
              f(SANS, 22), MUTED, 880, 28, max_lines=3)
    d.text((70, 402), "25 cruise missiles · 123 long-range drones, officials said",
           font=f(SANS_B, 20), fill=RED)

    # Four cards
    y0, y1 = 470, 680
    small_card(d, [40, y0, 500, y1], NAVY, "UNITED STATES",
               "First U.S. military execution since 1961",
               "Nidal Hasan was executed by firing squad at Fort Hood, Texas.", icon_star)
    small_card(d, [524, y0, W - 40, y1], GOLD, "PAKISTAN",
               "8 killed in Reko Diq mine attack",
               "Gunmen stormed the copper-gold camp in Balochistan; all attackers were killed.", icon_pick)

    y0, y1 = 696, 906
    small_card(d, [40, y0, 500, y1], TEAL, "STRAIT OF HORMUZ",
               "Iran: U.S. F-16 downed by U.S. jet",
               "The pilot was rescued. The U.S. had not said what caused the crash.", icon_jet)
    small_card(d, [524, y0, W - 40, y1], (109, 40, 140), "DOHA FORUM",
               "MI6 chief warns of AI risks",
               "Blaise Metreweli warned of \u201cpotentially catastrophic\u201d AI risks.", icon_eye)

    # Sport strip
    box = [40, 922, W - 40, 1006]
    card(d, box, GREEN)
    icon_ball(d, W - 110, 964, GREEN)
    kicker(d, 70, 928, "SPORT · WOMEN'S WORLD CUP PLAYOFFS", GREEN)
    draw_wrap(d, 70, 952, "Ghana & South Africa near 2027 World Cup",
              f(SERIF_B, 25), INK, 800, 30, max_lines=1)
    d.text((70, 982), "Ghana 7-0 Papua New Guinea · South Africa 3-0 Uzbekistan",
           font=f(SANS, 17), fill=MUTED)

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()
