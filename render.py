# render.py — renders the news-image-20261127 front page (1024x1024 PNG).
# Deterministic: fixed fonts, fixed layout, no timestamps, no randomness.
# Output: entry.png next to this script (main.ts copies it to /output).
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (26, 26, 26)
RED = (178, 34, 34)
BLUE = (29, 78, 216)
GOLD = (212, 175, 55)
CARD = (255, 255, 255)
MUTED = (90, 86, 76)
RULE = (26, 26, 26)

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

# ---------------- icon drawings (flat, simple shapes) ----------------

def icon_storm(d, x, y, s):
    # dark cloud + rain + lightning bolt
    d.ellipse([x + 8, y + 8, x + 62, y + 48], fill=(70, 80, 95))
    d.ellipse([x + 30, y + 0, x + 92, y + 46], fill=(70, 80, 95))
    d.ellipse([x + 58, y + 12, x + 108, y + 50], fill=(70, 80, 95))
    d.rectangle([x + 8, y + 34, x + 108, y + 52], fill=(70, 80, 95))
    for i, rx in enumerate([18, 44, 70, 96]):
        d.line([x + rx, y + 62, x + rx - 6, y + 82], fill=BLUE, width=5)
    d.polygon([(x + 62, y + 52), (x + 46, y + 86), (x + 60, y + 86),
               (x + 50, y + 108), (x + 76, y + 70), (x + 62, y + 70)],
              fill=(245, 197, 66))

def icon_eu(d, x, y, s):
    # blue disc, circle of 12 gold stars
    d.ellipse([x, y, x + 118, y + 118], fill=(0, 51, 153))
    import math
    cx, cy, r = x + 59, y + 59, 42
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 7), (sx + 2, sy - 2), (sx + 7, sy - 2),
                   (sx + 3, sy + 2), (sx + 5, sy + 7), (sx, sy + 4),
                   (sx - 5, sy + 7), (sx - 3, sy + 2), (sx - 7, sy - 2),
                   (sx - 2, sy - 2)], fill=GOLD)

def icon_drone(d, x, y, s):
    # quadcopter silhouette + burst
    d.rectangle([x + 28, y + 52, x + 90, y + 66], fill=INK)
    d.rectangle([x + 52, y + 44, x + 66, y + 74], fill=INK)
    d.ellipse([x + 6, y + 42, x + 34, y + 52], fill=INK)
    d.ellipse([x + 84, y + 42, x + 112, y + 52], fill=INK)
    d.ellipse([x + 6, y + 66, x + 34, y + 76], fill=INK)
    d.ellipse([x + 84, y + 66, x + 112, y + 76], fill=INK)
    d.line([x + 30, y + 58, x + 88, y + 58], fill=INK, width=4)
    for dx, dy in [(0, -14), (14, -10), (20, 0), (14, 10), (0, 14),
                   (-14, 10), (-20, 0), (-14, -10)]:
        d.line([x + 59, y + 96, x + 59 + dx, y + 96 + dy], fill=RED, width=4)

def icon_ballot(d, x, y, s):
    # ballot box + tick
    d.rectangle([x + 14, y + 46, x + 104, y + 106], fill=(240, 238, 228),
                outline=INK, width=4)
    d.rectangle([x + 44, y + 38, x + 74, y + 48], fill=INK)
    d.rectangle([x + 14, y + 46, x + 104, y + 62], fill=RED)
    d.line([x + 30, y + 88, x + 48, y + 104], fill=(34, 139, 34), width=7)
    d.line([x + 48, y + 104, x + 88, y + 62], fill=(34, 139, 34), width=7)
    d.rectangle([x + 26, y + 8, x + 92, y + 40], fill=(255, 255, 255),
                outline=INK, width=3)
    d.line([x + 34, y + 26, x + 46, y + 34], fill=INK, width=3)
    d.line([x + 46, y + 34, x + 80, y + 14], fill=INK, width=3)

def icon_bag(d, x, y, s):
    # shopping bag with % tag
    d.polygon([(x + 22, y + 34), (x + 96, y + 34), (x + 104, y + 108),
               (x + 14, y + 108)], fill=RED)
    d.arc([x + 40, y + 8, x + 78, y + 52], 180, 360, fill=INK, width=5)
    d.ellipse([x + 62, y + 56, x + 108, y + 102], fill=GOLD,
              outline=INK, width=3)
    d.text((x + 71, y + 62), "%", font=font(SANS_B, 30), fill=INK)

def icon_chess(d, x, y, s):
    # 4x4 board + king silhouette
    sq = 26
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * sq, y + r * sq,
                             x + (c + 1) * sq, y + (r + 1) * sq],
                            fill=INK)
    d.rectangle([x, y, x + 4 * sq, y + 4 * sq], outline=INK, width=3)
    # king: simple crowned piece on the board's right side
    kx, ky = x + 118, y + 20
    d.polygon([(kx - 16, ky + 58), (kx - 20, ky + 18), (kx - 10, ky + 30),
               (kx, ky + 12), (kx + 10, ky + 30), (kx + 20, ky + 18),
               (kx + 16, ky + 58)], fill=GOLD, outline=INK, width=2)
    d.rectangle([kx - 18, ky + 58, kx + 18, ky + 70], fill=GOLD,
                outline=INK, width=2)

ICONS = {
    "storm": icon_storm,
    "eu": icon_eu,
    "drone": icon_drone,
    "ballot": icon_ballot,
    "bag": icon_bag,
    "chess": icon_chess,
}

PANELS = [
    ("USA  ·  STORM", RED, "storm",
     "Thanksgiving storm batters the East Coast",
     "800,000+ homes lose power; flights grounded. The 100th Macy's parade moves to Saturday."),
    ("EUROPE  ·  SUMMIT", BLUE, "eu",
     "EU leaders split over €45bn Ukraine loan",
     "Brussels stalls on the €1.58 trillion budget for 2028–34 as four states resist the Kyiv loan."),
    ("MIDDLE EAST  ·  STRIKE", RED, "drone",
     "Drone strike in Kuwait kills two Italians",
     "Kuwait blames an Iranian drone; Tehran denies it. Fears grow of a wider regional war."),
    ("NEW ZEALAND  ·  VOTE", BLUE, "ballot",
     "New Zealand's final results are in",
     "The final count, with 400,000 special votes, settles a week of waiting over the next Parliament."),
    ("ECONOMY  ·  SHOPPING", RED, "bag",
     "Black Friday: the year's biggest shop",
     "Shoppers chase deeper discounts — but many deals match prices from weeks earlier."),
    ("SPORT  ·  CHESS", BLUE, "chess",
     "Gukesh and Sindarov draw a marathon",
     "Game 3 ends level after a marathon fight. The title race stays deadlocked."),
]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2, 34), "THE WORLD IN ONE PAGE",
           font=font(SANS_B, 26), fill=INK, anchor="ma")
    d.line([24, 66, W - 24, 66], fill=RULE, width=3)
    d.text((W // 2, 82), "FRIDAY, 27 NOVEMBER 2026",
           font=font(SERIF_B, 58), fill=RED, anchor="ma")
    d.line([24, 156, W - 24, 156], fill=RULE, width=3)
    d.text((W // 2, 166),
           "Six stories that defined the day — from a storm-battered America to a split Europe",
           font=font(SANS, 21), fill=MUTED, anchor="ma")

    # ---- story grid: 2 cols x 3 rows ----
    gx, gy = 24, 200
    pw, ph, gap = 472, 236, 16
    head_f = font(SERIF_B, 25)
    body_f = font(SANS, 18)
    kick_f = font(SANS_B, 17)

    for i, (kicker, color, icon, headline, body) in enumerate(PANELS):
        col, row = i % 2, i // 2
        x0 = gx + col * (pw + gap)
        y0 = gy + row * (ph + gap)
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=CARD,
                    outline=(200, 194, 178), width=2)
        d.rectangle([x0, y0, x0 + pw, y0 + 34], fill=color)
        d.text((x0 + 12, y0 + 7), kicker, font=kick_f, fill=(255, 255, 255))
        # icon, right side
        ix, iy = x0 + pw - 132, y0 + 52
        ICONS[icon](d, ix, iy, 1)
        # headline + body, left side
        tx = x0 + 14
        tw = pw - 152
        lines = wrap(d, headline, head_f, tw)
        yy = y0 + 46
        for ln in lines[:3]:
            d.text((tx, yy), ln, font=head_f, fill=INK)
            yy += 29
        yy += 4
        for ln in wrap(d, body, body_f, tw)[:3]:
            d.text((tx, yy), ln, font=body_f, fill=(52, 50, 46))
            yy += 22

    # ---- ticker ----
    ty = gy + 3 * ph + 2 * gap + 12
    d.rectangle([24, ty, W - 24, ty + 40], fill=INK)
    d.text((W // 2, ty + 11),
           "ALSO TODAY:  UK migration lowest since 1997  •  Tanker capsizes off Ibiza  •  Steelers release Rodgers",
           font=font(SANS_B, 15), fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, ty + 50),
           "Sources: BBC · Reuters · AP · The New York Times — 27 November 2026",
           font=font(SANS, 16), fill=MUTED, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
