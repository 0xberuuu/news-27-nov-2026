#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up the world
news of Friday 27 November 2026. Everything is drawn with PIL primitives;
no photographs or outside artwork are used."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (20, 36, 62)
RED = (178, 34, 24)
GOLD = (201, 162, 39)
BLUE = (30, 64, 140)
LIGHT_BLUE = (214, 226, 243)
GREY = (90, 90, 90)
CARD = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def draw_stars(draw, cx, cy, r, n=12, color=GOLD, size=7):
    import math
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        draw_star(draw, sx, sy, size, color)


def draw_star(draw, cx, cy, r, color):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + math.pi * i / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def hero_art(draw, x, y, w, h):
    """EU summit scene: blue hall, circle of gold stars, table, flags, NO DEAL stamp."""
    draw.rectangle([x, y, x + w, y + h], fill=BLUE)
    draw.rectangle([x, y, x + w, y + 8], fill=GOLD)
    # circle of stars
    cx, cy = x + w // 2, y + h // 2 - 40
    draw_stars(draw, cx, cy, 80, color=GOLD, size=11)
    # summit table
    draw.ellipse([cx - 150, cy + 78, cx + 150, cy + 128], fill=(16, 42, 96))
    draw.rectangle([cx - 150, cy + 100, cx + 150, cy + 112], fill=(120, 140, 180))
    # flags on the table: small EU + member flags
    for i, col in enumerate([(0, 51, 153), (200, 16, 46), (0, 0, 0),
                             (255, 205, 0), (0, 122, 61)]):
        fx = cx - 120 + i * 60
        draw.line([fx, cy + 100, fx, cy + 52], fill=(230, 230, 230), width=3)
        draw.rectangle([fx, cy + 52, fx + 34, cy + 76], fill=col)
        draw.rectangle([fx, cy + 52, fx + 34, cy + 60], fill=(255, 255, 255)
                       if col == (0, 0, 0) else col)
    # red NO DEAL stamp, rotated look via thick outline box
    sx0, sy0, sx1, sy1 = x + 22, y + h - 108, x + 208, y + h - 44
    draw.rectangle([sx0, sy0, sx1, sy1], outline=RED, width=6)
    draw.rectangle([sx0 + 6, sy0 + 6, sx1 - 6, sy1 - 6], outline=RED, width=2)
    f = font(SANS_B, 34)
    draw.text((sx0 + 24, sy0 + 12), "NO DEAL", font=f, fill=(255, 235, 230))
    # euro symbol bottom right
    f2 = font(SERIF_B, 58)
    draw.text((x + w - 92, y + h - 96), "\u20ac", font=f2, fill=GOLD)


def drone_art(draw, x, y, w, h):
    import math
    draw.rectangle([x, y, x + w, y + h], fill=(38, 44, 58))
    # jagged explosion burst, right side
    cx, cy = x + w - 78, y + 52
    pts = []
    for i in range(16):
        ang = -math.pi / 2 + 2 * math.pi * i / 16
        rr = 46 if i % 2 == 0 else 26
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=(255, 176, 32))
    draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(255, 240, 200))
    # large drone silhouette, left side
    bx, by = x + 26, y + 34
    draw.rectangle([bx, by, bx + 96, by + 18], fill=(12, 12, 14))
    draw.ellipse([bx + 38, by + 4, bx + 58, by + 14], fill=(255, 90, 40))
    draw.line([bx + 6, by + 9, bx - 16, by - 8], fill=(12, 12, 14), width=5)
    draw.line([bx + 90, by + 9, bx + 112, by - 8], fill=(12, 12, 14), width=5)
    draw.ellipse([bx - 26, by - 16, bx - 4, by - 6], fill=(170, 170, 170))
    draw.ellipse([bx + 100, by - 16, bx + 122, by - 6], fill=(170, 170, 170))
    draw.line([bx + 48, by + 18, bx + 48, by + 30], fill=(12, 12, 14), width=4)
    # ground line
    draw.rectangle([x, y + h - 16, x + w, y + h], fill=(20, 22, 30))


def storm_art(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(52, 68, 92))
    # houses, dark windows
    for i, hx in enumerate([x + 18, x + 108, x + 198]):
        draw.rectangle([hx, y + h - 52, hx + 72, y + h], fill=(28, 32, 44))
        draw.polygon([(hx - 6, y + h - 52), (hx + 36, y + h - 78),
                      (hx + 78, y + h - 52)], fill=(18, 20, 28))
        draw.rectangle([hx + 12, y + h - 38, hx + 28, y + h - 20],
                       fill=(30, 30, 34))
        draw.rectangle([hx + 44, y + h - 38, hx + 60, y + h - 20],
                       fill=(30, 30, 34))
    # cloud
    cx, cy = x + w // 2, y + 34
    for ox, oy, r in [(-52, 8, 26), (-18, -6, 32), (22, 4, 28), (52, 12, 22)]:
        draw.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r],
                     fill=(210, 214, 222))
    # lightning bolt
    draw.polygon([(cx + 30, cy + 22), (cx + 6, cy + 66), (cx + 20, cy + 66),
                  (cx + 2, cy + 104), (cx + 34, cy + 58), (cx + 20, cy + 58)],
                 fill=(255, 214, 64))


def ebola_art(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(238, 226, 205))
    # simplified Africa outline
    pts = [(x + 150, y + 12), (x + 205, y + 18), (x + 228, y + 42),
           (x + 218, y + 78), (x + 186, y + 96), (x + 168, y + 76),
           (x + 138, y + 82), (x + 112, y + 58), (x + 118, y + 28)]
    draw.polygon(pts, fill=(196, 120, 60), outline=(120, 60, 20))
    # red hotspot dot over Congo (west-central)
    draw.ellipse([x + 148, y + 52, x + 172, y + 76], fill=RED,
                 outline=(255, 255, 255), width=2)
    # medical cross badge
    cx, cy = x + 52, y + 62
    draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(255, 255, 255),
                 outline=RED, width=3)
    draw.rectangle([cx - 8, cy - 20, cx + 8, cy + 20], fill=RED)
    draw.rectangle([cx - 20, cy - 8, cx + 20, cy + 8], fill=RED)


def hunger_art(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(243, 230, 196))
    # empty bowl
    cx, cy = x + w // 2, y + h - 34
    draw.polygon([(cx - 78, cy - 34), (cx + 78, cy - 34),
                  (cx + 52, cy + 8), (cx - 52, cy + 8)], fill=(178, 34, 24))
    draw.ellipse([cx - 78, cy - 42, cx + 78, cy - 26], fill=(140, 20, 14))
    draw.ellipse([cx - 66, cy - 40, cx + 66, cy - 28], fill=(90, 12, 8))
    # wheat stalk
    wx = x + 52
    draw.line([wx, y + 18, wx, y + 78], fill=(160, 120, 40), width=4)
    for k in range(4):
        wy = y + 26 + k * 14
        draw.ellipse([wx - 16, wy - 6, wx - 2, wy + 8], fill=(201, 162, 39))
        draw.ellipse([wx + 2, wy - 6, wx + 16, wy + 8], fill=(201, 162, 39))
    # small globe hint
    gx, gy = x + w - 62, y + 30
    draw.ellipse([gx - 26, gy - 26, gx + 26, gy + 26], fill=(90, 140, 200),
                 outline=(20, 36, 62), width=2)
    draw.arc([gx - 26, gy - 26, gx + 26, gy + 26], 200, 340, fill=(20, 36, 62),
             width=2)
    draw.arc([gx - 26, gy - 26, gx + 26, gy + 26], 20, 160, fill=(20, 36, 62),
             width=2)


def spain_art(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(250, 240, 214))
    # ballot box
    bx, by = x + 96, y + 44
    draw.rectangle([bx, by, bx + 130, by + 56], fill=(178, 34, 24))
    draw.rectangle([bx + 14, by - 14, bx + 116, by], fill=(120, 20, 14))
    # ballot paper going in, with a cross
    draw.polygon([(bx + 44, by - 62), (bx + 92, by - 62), (bx + 84, by - 12),
                  (bx + 52, by - 12)], fill=(255, 255, 255),
                 outline=(60, 60, 60))
    draw.line([bx + 58, by - 52, bx + 78, by - 26], fill=RED, width=5)
    draw.line([bx + 78, by - 52, bx + 58, by - 26], fill=RED, width=5)
    # Spanish flag stripes behind
    draw.rectangle([x, y, x + 26, y + h], fill=(178, 34, 24))
    draw.rectangle([x + 26, y, x + 52, y + h], fill=(255, 205, 0))
    draw.rectangle([x + 52, y, x + 78, y + h], fill=(178, 34, 24))


def markets_art(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(226, 240, 226))
    # bars
    base = y + h - 18
    heights = [18, 30, 24, 44, 38, 62]
    for i, hh in enumerate(heights):
        bx = x + 30 + i * 44
        draw.rectangle([bx, base - hh, bx + 28, base], fill=(34, 139, 34))
    # rising arrow line
    pts = [(x + 30, base - 18), (x + 74, base - 30), (x + 118, base - 24),
           (x + 162, base - 44), (x + 206, base - 38), (x + 252, base - 62)]
    draw.line(pts, fill=(0, 100, 0), width=6, joint="curve")
    # arrowhead
    draw.polygon([(x + 252, base - 62), (x + 228, base - 66),
                  (x + 244, base - 40)], fill=(0, 100, 0))
    # +3.7% tag, top left clear of the arrow
    f = font(SANS_B, 30)
    draw.text((x + 14, y + 8), "+3.7%", font=f, fill=(0, 100, 0))


def card(draw, x, y, w, h, kicker, headline, art_fn):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=(180, 175, 160),
                   width=2)
    art_fn(draw, x + 2, y + 2, w - 4, 104)
    draw.text((x + 12, y + 112), kicker, font=font(SANS_B, 17), fill=RED)
    f = font(SANS_B, 21)
    lines = wrap(draw, headline, f, w - 24)
    text_block(draw, x + 12, y + 136, lines[:3], f, INK, leading=24)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((W // 2, 14), "THE WORLD TODAY", font=font(SERIF_B, 62),
           fill=(255, 255, 255), anchor="ma")
    d.rectangle([0, 118, W, 126], fill=GOLD)
    d.rectangle([0, 126, W, 166], fill=RED)
    d.text((W // 2, 132), "FRIDAY  27  NOVEMBER  2026",
           font=font(SANS_B, 30), fill=(255, 255, 255), anchor="ma")
    d.line([24, 182, W - 24, 182], fill=INK, width=3)

    # ---- Hero: EU summit ----
    hx, hy, hw, hh = 24, 196, 976, 330
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=CARD,
                outline=(180, 175, 160), width=2)
    hero_art(d, hx + 2, hy + 2, 430, hh - 4)
    tx = hx + 452
    d.text((tx, hy + 16), "EUROPE", font=font(SANS_B, 20), fill=RED)
    f_head = font(SERIF_B, 50)
    lines = wrap(d, "EU summit ends with no deal on Ukraine aid",
                 f_head, hw - 452 - 24)
    text_block(d, tx, hy + 44, lines, f_head, INK, leading=56)
    sub_y = hy + 44 + len(lines) * 56 + 8
    f_sub = font(SANS, 24)
    sub = ("Leaders fail to agree a \u20ac45bn loan and the "
           "2028\u20132034 budget. Talks resume in December.")
    text_block(d, tx, sub_y, wrap(d, sub, f_sub, hw - 452 - 24),
               f_sub, (60, 60, 60), leading=30)

    # ---- Six stories, 2 rows x 3 cols ----
    cards = [
        ("MIDDLE EAST", "Kuwait summons Iran envoy after deadly drone strike",
         drone_art),
        ("UNITED STATES", "Thanksgiving storms cut power to 800,000+ homes",
         storm_art),
        ("AFRICA", "Ebola cases pass 12,000 as Congo outbreak grows",
         ebola_art),
        ("HUNGER", "UN warns 16 hunger hotspots face famine risk",
         hunger_art),
        ("SPAIN", "Spain votes Sunday; conservatives lead polls",
         spain_art),
        ("MARKETS", "China stocks jump 3.7%, best day in two years",
         markets_art),
    ]
    cw, ch, gap = 317, 210, 12
    x0, y0 = 24, 538
    for i, (kick, head, art) in enumerate(cards):
        cx = x0 + (i % 3) * (cw + gap)
        cy = y0 + (i // 3) * (ch + gap)
        card(d, cx, cy, cw, ch, kick, head, art)

    # ---- Footer ----
    fy = y0 + 2 * ch + gap + 12
    d.line([24, fy, W - 24, fy], fill=INK, width=3)
    d.text((W // 2, fy + 8),
           "FRIDAY 27 NOVEMBER 2026  \u00b7  THE DAY IN SEVEN STORIES",
           font=font(SANS_B, 20), fill=(60, 60, 60), anchor="ma")

    img.save("entry.png", "PNG", optimize=True)


if __name__ == "__main__":
    main()
