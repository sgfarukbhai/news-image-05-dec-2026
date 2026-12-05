#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page.

A single-page newspaper: masthead, dateline, one lead story with a
drawn scene, then smaller stories with their own drawn scenes, and a
ticker of the day's other headlines along the foot.

Everything is drawn with Pillow primitives and the DejaVu fonts that
ship with the system. No network, no random numbers, no timestamps:
running this twice writes byte-identical PNGs.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (178, 34, 34)
NAVY = (18, 38, 74)
GREY = (90, 90, 90)
LIGHT = (233, 227, 211)
ORANGE = (214, 96, 24)
GOLD = (198, 154, 38)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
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


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped text, return the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, fill=INK):
    """Centred headline, possibly several lines; returns bottom y."""
    lines = wrap(draw, text, fnt, max_w)
    leading = int(fnt.size * 1.08)
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text((x + (max_w - w) / 2, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, weight=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=weight)


def double_rule(draw, x0, y, x1):
    rule(draw, x0, y, x1, 3)
    rule(draw, x0, y + 5, x1, 1)


# ---------------------------------------------------------------- scenes

def scene_mine(d, x, y, w, h):
    """Reko Diq: desert mountains, open pit, headframe, trucks."""
    sky = (222, 226, 232)
    d.rectangle([x, y, x + w, y + h], fill=sky)
    # sun
    d.ellipse([x + w - 90, y + 14, x + w - 34, y + 70], fill=(240, 200, 90))
    # mountain ridge
    d.polygon(
        [
            (x, y + h),
            (x, y + h - 96),
            (x + w * 0.22, y + h - 168),
            (x + w * 0.42, y + h - 92),
            (x + w * 0.62, y + h - 150),
            (x + w * 0.82, y + h - 84),
            (x + w, y + h - 120),
            (x + w, y + h),
        ],
        fill=(146, 120, 96),
    )
    d.polygon(
        [
            (x + w * 0.18, y + h - 156),
            (x + w * 0.22, y + h - 168),
            (x + w * 0.27, y + h - 150),
        ],
        fill=(245, 245, 245),
    )
    # pit floor
    d.rectangle([x, y + h - 78, x + w, y + h], fill=(196, 164, 120))
    # terraced pit wall
    for i, (tx, ty, tw) in enumerate([(0, 0, 0)]):
        pass
    d.polygon(
        [
            (x, y + h - 78),
            (x + w * 0.30, y + h - 78),
            (x + w * 0.24, y + h - 40),
            (x, y + h - 40),
        ],
        fill=(168, 134, 92),
    )
    # headframe (mine tower), scaled to the scene height
    bx = x + w * 0.66
    d.rectangle([bx, y + h - 108, bx + 46, y + h - 78], fill=(70, 70, 70))
    d.polygon(
        [(bx - 8, y + h - 108), (bx + 54, y + h - 108), (bx + 23, y + h - 138)],
        fill=(52, 52, 52),
    )
    d.line(
        [(bx + 23, y + h - 138), (bx + 23, y + h - 108)],
        fill=(52, 52, 52),
        width=3,
    )
    # conveyor line: pit floor up to the headframe
    d.line(
        [(x + w * 0.10, y + h - 30), (bx + 23, y + h - 100)],
        fill=(60, 60, 60),
        width=6,
    )
    # haul trucks
    for tx in (0.08, 0.30):
        px = x + w * tx
        py = y + h - 34
        d.rectangle([px, py - 16, px + 56, py], fill=(214, 140, 32))
        d.rectangle([px + 38, py - 28, px + 56, py - 16], fill=(214, 140, 32))
        d.ellipse([px + 8, py - 7, px + 20, py + 5], fill=(30, 30, 30))
        d.ellipse([px + 34, py - 7, px + 46, py + 5], fill=(30, 30, 30))
    # red location tag
    d.rectangle([x + 10, y + 10, x + 236, y + 38], fill=RED)
    d.text((x + 20, y + 15), "REKO DIQ, BALOCHISTAN", font=font(SANS_B, 16), fill=(255, 255, 255))


def scene_tunnel(d, x, y, w, h):
    """Highway tunnel mouth with fire glow inside."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 62, 70))
    # rock face
    d.polygon(
        [(x, y), (x + w, y), (x + w, y + h * 0.42), (x, y + h * 0.55)],
        fill=(112, 108, 96),
    )
    # tunnel arch
    cx, cy = x + w / 2, y + h * 0.62
    rx, ry = w * 0.34, h * 0.52
    d.pieslice([cx - rx, cy - ry, cx + rx, cy + ry], 180, 360, fill=(12, 12, 14))
    # fire glow
    d.ellipse([cx - 52, cy - 26, cx + 52, cy + 40], fill=ORANGE)
    d.ellipse([cx - 30, cy - 8, cx + 30, cy + 34], fill=(255, 196, 60))
    # flame tongues
    d.polygon(
        [
            (cx - 26, cy + 18),
            (cx - 12, cy - 34),
            (cx - 2, cy + 6),
            (cx + 10, cy - 28),
            (cx + 26, cy + 18),
        ],
        fill=(255, 120, 30),
    )
    # road
    d.polygon(
        [(cx - rx * 0.55, y + h), (cx + rx * 0.55, y + h), (cx + 26, cy + 34), (cx - 26, cy + 34)],
        fill=(40, 40, 44),
    )
    d.line([(cx, cy + 44), (cx, y + h)], fill=(240, 200, 60), width=3)


def scene_court(d, x, y, w, h):
    """Courthouse columns with a gavel."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 222, 210))
    # pediment
    d.polygon(
        [(x + 14, y + 52), (x + w - 14, y + 52), (x + w / 2, y + 12)],
        fill=(178, 168, 140),
    )
    d.line([(x + 14, y + 52), (x + w / 2, y + 12), (x + w - 14, y + 52)], fill=(120, 110, 88), width=2)
    # columns with shaded sides
    for i in range(4):
        cx = x + 34 + i * ((w - 68) / 3)
        d.rectangle([cx - 11, y + 56, cx + 11, y + h - 52], fill=(245, 242, 230))
        d.rectangle([cx + 5, y + 56, cx + 11, y + h - 52], fill=(205, 198, 178))
        d.rectangle([cx - 15, y + 52, cx + 15, y + 60], fill=(178, 168, 140))
        d.rectangle([cx - 15, y + h - 56, cx + 15, y + h - 48], fill=(178, 168, 140))
    # door between the middle columns
    d.rectangle([x + w / 2 - 14, y + h - 48, x + w / 2 + 14, y + h - 40], fill=(70, 70, 70))
    d.rectangle([x, y + h - 48, x + w, y + h - 40], fill=(178, 168, 140))
    # gavel
    gx, gy = x + w * 0.72, y + h - 26
    d.rectangle([gx - 26, gy - 6, gx + 26, gy + 6], fill=(90, 60, 30))
    d.rectangle([gx + 22, gy - 3, gx + 52, gy + 3], fill=(120, 84, 44))
    d.ellipse([gx - 30, gy + 2, gx + 30, gy + 14], fill=(70, 70, 70))


def scene_whitehouse(d, x, y, w, h):
    """White House silhouette with flag (all elements inside the scene)."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    d.ellipse([x + w - 64, y + 12, x + w - 20, y + 56], fill=(240, 200, 90))
    # main block
    d.rectangle([x + 18, y + h - 56, x + w - 18, y + h - 10], fill=(250, 250, 246))
    # portico, peak kept inside the scene
    d.polygon(
        [(x + w * 0.32, y + h - 56), (x + w * 0.68, y + h - 56), (x + w / 2, y + 16)],
        fill=(238, 238, 230),
    )
    for i in range(4):
        cx = x + w * 0.36 + i * (w * 0.093)
        d.rectangle([cx - 5, y + h - 56, cx + 5, y + h - 10], fill=(226, 226, 218))
    # windows
    for i in range(5):
        wx = x + 30 + i * ((w - 60) / 5)
        d.rectangle([wx, y + h - 48, wx + 12, y + h - 28], fill=NAVY)
    # small flag on the portico peak
    fx = x + w / 2
    d.line([(fx, y + 16), (fx, y + 4)], fill=INK, width=3)
    d.polygon([(fx, y + 4), (fx + 22, y + 9), (fx, y + 14)], fill=RED)
    # lawn
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(96, 150, 88))


def scene_chart(d, x, y, w, h):
    """Falling market chart with a red arrow."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 244))
    # grid
    for i in range(1, 4):
        gy = y + h * i / 4
        d.line([(x + 8, gy), (x + w - 8, gy)], fill=(210, 212, 218), width=1)
    # bars falling
    vals = [0.86, 0.78, 0.82, 0.66, 0.70, 0.52, 0.58, 0.34]
    bw = (w - 24) / len(vals)
    for i, v in enumerate(vals):
        bx = x + 12 + i * bw
        bh = h * 0.72 * v
        d.rectangle([bx + 2, y + h - 18 - bh, bx + bw - 2, y + h - 18], fill=RED)
    # arrow
    d.line(
        [(x + 16, y + 22), (x + w - 22, y + h - 30)],
        fill=(150, 20, 20),
        width=5,
    )
    d.polygon(
        [(x + w - 22, y + h - 30), (x + w - 44, y + h - 34), (x + w - 26, y + h - 52)],
        fill=(150, 20, 20),
    )
    d.text((x + w - 118, y + 6), "$42,000", font=font(SANS_B, 20), fill=(150, 20, 20))


def scene_pier(d, x, y, w, h):
    """Floating pier on the sea with a missile streak overhead."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 216, 232))
    # sea
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(46, 96, 148))
    for wy in (0.62, 0.74, 0.88):
        for wx in range(0, 6):
            d.arc(
                [x + 8 + wx * (w / 6), y + h * wy, x + 8 + (wx + 1) * (w / 6), y + h * wy + 14],
                180,
                360,
                fill=(180, 210, 235),
                width=2,
            )
    # pier
    d.polygon(
        [(x + 16, y + h * 0.52), (x + w - 16, y + h * 0.52), (x + w - 40, y + h - 8), (x + 40, y + h - 8)],
        fill=(120, 92, 60),
    )
    for px in (0.25, 0.5, 0.75):
        d.line(
            [(x + w * px, y + h * 0.52), (x + w * px, y + h - 8)],
            fill=(96, 72, 44),
            width=3,
        )
    # missile streak + burst
    d.line([(x + 14, y + 26), (x + w * 0.62, y + 66)], fill=(255, 120, 40), width=4)
    d.ellipse([x + w * 0.62 - 16, y + 50, x + w * 0.62 + 16, y + 82], fill=(255, 180, 60))
    d.ellipse([x + w * 0.62 - 8, y + 58, x + w * 0.62 + 8, y + 74], fill=(255, 240, 180))


# ---------------------------------------------------------------- page

def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26  # margin
    inner = W - 2 * M

    # frame
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=2)

    y = 22
    # masthead
    f_mast = font(SERIF_B, 62)
    t = "THE WORLD TODAY"
    tw = d.textlength(t, font=f_mast)
    d.text(((W - tw) / 2, y), t, font=f_mast, fill=INK)
    y += 76
    double_rule(d, M, y, W - M)
    y += 10
    # dateline
    f_date = font(SANS_B, 26)
    t = "SATURDAY, 5 DECEMBER 2026"
    tw = d.textlength(t, font=f_date)
    d.text(((W - tw) / 2, y), t, font=f_date, fill=RED)
    y += 34
    f_sub = font(SANS, 16)
    t = "WORLD NEWS IN ONE PAGE  •  THE DAY'S BIGGEST STORIES, DRAWN"
    tw = d.textlength(t, font=f_sub)
    d.text(((W - tw) / 2, y), t, font=f_sub, fill=GREY)
    y += 22
    rule(d, M, y, W - M, 2)
    y += 10

    # ---- lead headline
    f_lead = font(SERIF_B, 46)
    y = headline(d, M, y, "HOSTAGES SEIZED AT PAKISTAN MINE", f_lead, inner)
    y += 4
    f_dek = font(SERIF, 22)
    y = para(
        d,
        M,
        y,
        "Militants storm the Reko Diq copper-gold site at dawn; 20 workers held, "
        "including Australians. PM Sharif says freeing them is the \u201ctop priority\u201d.",
        f_dek,
        inner,
    )
    y += 6
    # lead scene
    scene_h = 160
    scene_mine(d, M, y, inner, scene_h)
    y += scene_h + 10
    rule(d, M, y, W - M, 2)
    y += 10

    # ---- second row: two stories
    col_w = (inner - 24) // 2
    x2 = M + col_w + 24
    y_row = y
    f_h2 = font(SERIF_B, 28)
    # left: tunnel fire
    yy = headline(d, M, y_row, "TUNNEL FIRE KILLS 26 IN CHINA", f_h2, col_w)
    yy += 3
    yy = para(
        d, M, yy,
        "A truck caught fire in a highway tunnel in Fujian; the toll is put at 26.",
        font(SERIF, 19), col_w,
    )
    yy += 5
    scene_tunnel(d, M, yy, col_w, 120)
    # right: Bolton
    yy2 = headline(d, x2, y_row, "BOLTON JAILED FOR SIX MONTHS", f_h2, col_w)
    yy2 += 3
    yy2 = para(
        d, x2, yy2,
        "Ex-national security adviser sentenced for keeping classified papers.",
        font(SERIF, 19), col_w,
    )
    yy2 += 5
    scene_court(d, x2, yy2, col_w, 120)
    y = max(yy, yy2) + 120 + 10
    rule(d, M, y, W - M, 2)
    y += 10

    # ---- third row: three stories
    col3 = (inner - 48) // 3
    xs = [M, M + col3 + 24, M + 2 * (col3 + 24)]
    f_h3 = font(SERIF_B, 22)
    stories = [
        ("WALTZ NAMED PRESS SECRETARY", "Trump picks UN envoy Mike Waltz; starts 1 January.", scene_whitehouse),
        ("BITCOIN TUMBLES TO $42,000", "Crypto sheds $400bn in two days as markets slide.", scene_chart),
        ("HOUTHIS HIT SAUDI PIER", "Missile strikes a floating pier at Farasan Port.", scene_pier),
    ]
    bottom = y
    for (head, dek, scene), sx in zip(stories, xs):
        yy = headline(d, sx, y, head, f_h3, col3)
        yy += 3
        yy = para(d, sx, yy, dek, font(SERIF, 16), col3)
        yy += 4
        scene(d, sx, yy, col3, 84)
        bottom = max(bottom, yy + 84)
    y = bottom + 8
    rule(d, M, y, W - M, 2)
    y += 8

    # ---- ticker: the day's other headlines, wrapped to two lines
    tick_h = 44
    d.rectangle([M, y, W - M, y + tick_h], fill=NAVY)
    f_tick = font(SANS_B, 13)
    ticker = (
        "RUSSIA EXPANDS BASES NEAR FINLAND  •  CHINA TESTS SATELLITE WEAPON  •  "
        "WORLD BANK $5BN MINERALS PACT WITH INDIA  •  INDIA\u2013EU TRADE DEAL IN 10 DAYS  •  "
        "SAUDI INTERCEPTS MISSILE AIMED AT RIYADH  •  NVIDIA DELAYS FILING AMID HUANG PROBE"
    )
    lines = wrap(d, ticker, f_tick, inner - 16)
    ty = y + 5
    for line in lines[:2]:
        lw = d.textlength(line, font=f_tick)
        d.text((M + (inner - lw) / 2, ty), line, font=f_tick, fill=(255, 255, 255))
        ty += 18
    return img


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img = draw()
    img.save(out, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
