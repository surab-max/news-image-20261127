#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026 (news-image-20261127).

One 1024x1024 PNG, drawn entirely in code with Pillow — no network, no
randomness, no timestamps, so repeated runs are byte-identical.

Layout (top to bottom): date kicker + masthead, one big drawn scene of the
lead story (drone strike on Kuwait), a giant two-line lead headline, a
one-line deck, three smaller story panels, and a briefs strip.

Stories (all verified against reporting read on 27 Nov 2026; see SOURCES.md):
  LEAD  - Two Italian Rheinmetall technicians killed in a drone strike on
          an air-defence site in Kuwait; Italy and Kuwait blame Iran,
          Tehran denies it (deaths confirmed / reported Friday 27 Nov).
  MAYON - Mount Mayon, Philippines, erupts on Friday; ash 3,000 m up.
  GAZA  - Israel kills 10 people in Gaza; Hamas weighs its response.
  STORM - Thanksgiving storm: Macy's parade postponed for the first time
          in 100 years; 600,000+ homes lose power.
Briefs: NZ coalition one seat short; UK migration lowest since 1997;
Depardieu to stand trial; tanker sinks off Ibiza, one dead; Duterte's
ICC trial starts Monday.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (251, 247, 238)
INK = (17, 17, 17)
RED = (163, 22, 22)
GREY = (90, 86, 78)
RULE = (40, 40, 40)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(path, text, max_w, start, minimum=10):
    """Largest font size (<= start) at which text fits max_w."""
    size = start
    while size > minimum:
        f = font(path, size)
        if f.getlength(text) <= max_w:
            return f
        size -= 1
    return font(path, minimum)


def wrap(draw, text, f, max_w):
    """Greedy word wrap into lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centre(draw, y, text, f, fill=INK, x0=0, x1=W):
    w = draw.textlength(text, font=f)
    draw.text(((x0 + x1 - w) / 2, y), text, font=f, fill=fill)
    return f.getbbox(text)[3]


def rule(draw, y, x0=32, x1=992, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_scene(canvas):
    """Dusk over a Gulf skyline: drones, an explosion burst, smoke.

    Drawn on its own image (960x336) and pasted, so nothing spills
    past the scene's edges.
    """
    SW, SH = 960, 336
    scene = Image.new("RGB", (SW, SH), (16, 22, 48))
    draw = ImageDraw.Draw(scene)
    x0, y0, x1, y1 = 0, 0, SW, SH
    # Sky: horizontal bands, deep navy at top to burnt orange at the horizon.
    bands = [
        ((16, 22, 48), 0.00), ((30, 34, 74), 0.18), ((58, 52, 96), 0.36),
        ((110, 66, 84), 0.55), ((178, 92, 52), 0.74), ((226, 138, 58), 0.88),
        ((240, 178, 92), 1.00),
    ]
    h = y1 - y0
    for i in range(h):
        t = i / h
        for j in range(len(bands) - 1):
            c0, t0 = bands[j]
            c1, t1 = bands[j + 1]
            if t0 <= t <= t1:
                f = 0 if t1 == t0 else (t - t0) / (t1 - t0)
                col = tuple(int(c0[k] + (c1[k] - c0[k]) * f) for k in range(3))
                break
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=col)
    # Low sun glow behind the skyline.
    for r, col in ((120, (255, 196, 110)), (80, (255, 214, 140)), (46, (255, 232, 180))):
        draw.ellipse([668 - r, 300 - r, 668 + r, 300 + r], fill=col)
    # Skyline silhouette (towers with spheres, Kuwait-style).
    base = y1
    draw.rectangle([x0, base - 4, x1, base], fill=(12, 12, 20))
    towers = [
        (28, 120, 300), (118, 150, 250), (208, 96, 330), (298, 170, 210),
        (788, 130, 300), (868, 170, 240),
    ]
    for tx, tw, th in towers:
        draw.rectangle([tx, base - th, tx + tw, base], fill=(12, 12, 20))
    # Two slender towers topped with spheres.
    for tx in (438, 528):
        draw.rectangle([tx, base - 260, tx + 14, base], fill=(12, 12, 20))
        draw.ellipse([tx - 16, base - 300, tx + 30, base - 254], fill=(12, 12, 20))
        draw.rectangle([tx + 4, base - 330, tx + 10, base - 300], fill=(12, 12, 20))
    # Windows: tiny warm dots on the towers.
    for wx in range(48, 948, 26):
        for wy in range(base - 280, base - 20, 30):
            if (wx * 7 + wy * 13) % 5 == 0:
                draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 196, 110))
    # Explosion burst, right of centre.
    cx, cy = 668, 168
    for r, col in ((96, (255, 120, 20)), (70, (255, 170, 40)), (44, (255, 220, 90))):
        pts = []
        for k in range(24):
            ang = math.pi * 2 * k / 24
            rr = r if k % 2 == 0 else r * 0.62
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.85))
        draw.polygon(pts, fill=col)
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(255, 244, 200))
    # Smoke plumes rising from the burst.
    smoke = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    sd = ImageDraw.Draw(smoke)
    for sx, sy, sr, a in (
        (608, 98, 46, 150), (668, 63, 58, 160), (728, 96, 44, 150),
        (640, 23, 52, 140), (692, 3, 40, 130),
    ):
        sd.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(60, 58, 58, a))
    scene = Image.alpha_composite(scene.convert("RGBA"), smoke).convert("RGB")
    draw = ImageDraw.Draw(scene)
    # Three drone silhouettes with red lights, upper left.
    for dx, dy, s in ((150, 60, 1.5), (270, 100, 1.2), (80, 150, 1.0)):
        arm = int(30 * s)
        draw.line([(dx - arm, dy), (dx + arm, dy)], fill=(10, 10, 14), width=int(6 * s))
        draw.line([(dx, dy - arm // 2), (dx, dy + arm // 2)], fill=(10, 10, 14), width=int(6 * s))
        for rx, ry in ((-arm, -10 * s), (arm, -10 * s), (-arm, 10 * s), (arm, 10 * s)):
            draw.ellipse([dx + rx - 13 * s, dy + ry - 4 * s, dx + rx + 13 * s, dy + ry + 4 * s],
                         fill=(10, 10, 14))
        draw.ellipse([dx - 9 * s, dy - 6 * s, dx + 9 * s, dy + 6 * s], fill=(10, 10, 14))
        draw.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=(255, 40, 40))
    # Caption inside the scene, bottom-left, white on dark.
    draw.text((14, SH - 30), "DRONES OVER THE GULF — KUWAIT, FRIDAY",
              font=font(SANS_B, 17), fill=(255, 255, 255))
    canvas.paste(scene, (32, 162))


def panel_icon(draw, kind, x, y, w, h):
    """Small drawn icon at the top of a story panel."""
    cx = x + w // 2
    if kind == "volcano":
        # Ash plume.
        for px, py, pr in ((cx - 26, y + 22, 20), (cx, y + 10, 26), (cx + 26, y + 22, 20),
                           (cx - 10, y + 34, 18), (cx + 12, y + 34, 16)):
            draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(120, 118, 112))
        # Cone.
        draw.polygon([(x + 20, y + h), (cx - 14, y + 52), (cx + 14, y + 52),
                      (x + w - 20, y + h)], fill=(52, 44, 40))
        draw.polygon([(cx - 14, y + 52), (cx, y + 44), (cx + 14, y + 52)],
                     fill=(255, 110, 30))
        draw.rectangle([x, y + h - 4, x + w, y + h], fill=INK)
    elif kind == "gaza":
        # Broken skyline under smoke.
        for bx, bw, bh in ((x + 16, 44, 70), (x + 72, 52, 96), (x + 136, 48, 60),
                           (x + 196, 56, 84), (x + 252, 40, 52)):
            draw.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(52, 50, 48))
        draw.polygon([(x + 72, y + h - 96), (x + 98, y + h - 112), (x + 124, y + h - 96)],
                     fill=(52, 50, 48))
        for px, py, pr in ((cx - 40, y + 30, 26), (cx + 10, y + 16, 30), (cx + 48, y + 34, 22)):
            draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(140, 138, 132))
        draw.ellipse([cx - 8, y + 52, cx + 8, y + 68], fill=RED)
    else:  # storm / parade
        # Dark storm cloud, rain, and a small parade balloon below it.
        for px, py, pr in ((cx - 52, y + 34, 30), (cx, y + 20, 36), (cx + 52, y + 34, 30),
                           (cx - 24, y + 44, 28), (cx + 24, y + 44, 28)):
            draw.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(58, 62, 78))
        for rx in range(x + 30, x + w - 20, 26):
            draw.line([(rx, y + 76), (rx - 6, y + 96)], fill=(90, 110, 160), width=3)
        draw.ellipse([cx - 34, y + h - 26, cx + 34, y + h - 2], fill=RED)
        draw.line([(cx, y + h - 2), (cx, y + h)], fill=RED, width=2)


def build():
    global img
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- Masthead ---
    draw.text((0, 0), "", font=font(SANS_B, 10))  # warm the font cache
    kicker = "FRIDAY 27 NOVEMBER 2026"
    kf = font(SANS_B, 24)
    centre(draw, 20, kicker, kf, fill=RED)
    mast = fit(SERIF_B, "THE WORLD", 940, 118)
    centre(draw, 46, "THE WORLD", mast)
    rule(draw, 152, width=4)
    rule(draw, 158, width=1)

    # --- Lead scene ---
    draw_scene(img)
    draw = ImageDraw.Draw(img)

    # --- Lead headline (giant, two lines) ---
    y = 514
    for line in ("DRONES KILL TWO", "ITALIANS IN KUWAIT"):
        f = fit(SERIF_B, line, 940, 78)
        centre(draw, y, line, f)
        y += 82
    deck = ("Italy and Kuwait blame Iran for the strike on an air-defence site. "
            "Tehran denies any role.")
    df = font(SERIF_I, 25)
    for line in wrap(draw, deck, df, 920):
        centre(draw, y + 4, line, df)
        y += 32
    rule(draw, y + 14, width=2)

    # --- Three story panels ---
    py = y + 30
    pw, gap = 304, 16
    stories = [
        ("volcano", "MAYON ERUPTS",
         "Philippines volcano blasts ash 3,000 metres into the sky; alert raised."),
        ("gaza", "10 KILLED IN GAZA",
         "Israel strikes Gaza; Hamas weighs its response."),
        ("storm", "STORM STOPS PARADE",
         "Macy's parade put off for the first time in 100 years; 600,000 lose power."),
    ]
    for i, (kind, head, deck_text) in enumerate(stories):
        x = 32 + i * (pw + gap)
        if i:
            draw.line([(x - gap // 2, py), (x - gap // 2, py + 178)], fill=GREY, width=1)
        panel_icon(draw, kind, x, py, pw, 96)
        hf = fit(SERIF_B, head, pw, 34)
        centre(draw, py + 100, head, hf, x0=x, x1=x + pw)
        sf = font(SERIF, 19)
        ly = py + 138
        for line in wrap(draw, deck_text, sf, pw):
            centre(draw, ly, line, sf, x0=x, x1=x + pw)
            ly += 23
    rule(draw, py + 196, width=2)

    # --- Briefs strip ---
    by = py + 210
    bf = font(SANS_B, 17)
    draw.text((32, by), "ALSO TODAY", font=bf, fill=RED)
    briefs = ("New Zealand coalition one seat short of a majority  •  "
              "UK net migration lowest since 1997  •  "
              "Depardieu to stand trial  •  "
              "Tanker sinks off Ibiza, one dead  •  "
              "Duterte ICC trial starts Monday")
    tf = font(SERIF, 19)
    ly = by + 2
    for line in wrap(draw, briefs, tf, 992 - 150):
        draw.text((182, ly), line, font=tf, fill=INK)
        ly += 24

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")
    out = os.path.normpath(out)
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out} {W}x{H} {size} bytes")
    assert size <= 1048576, "over 1 MiB cap"
    return out


if __name__ == "__main__":
    build()
