"""Draw the news-image-20261127 front page (1024x1024 PNG).

Run locally with:  python3 build_image.py
Writes entry.png next to this file. Uses Pillow only at build time;
the shipped entrypoint (main.py) is stdlib-only and just copies it.
No network, no clock, no randomness at render time (the star field
uses a fixed seed, so re-runs are byte-identical).
"""

import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

PAPER = (248, 244, 236)
INK = (20, 24, 31)
NAVY = (14, 28, 52)
NAVY_LIGHT = (28, 58, 96)
RED = (179, 32, 44)
GOLD = (200, 155, 60)
GREY = (90, 92, 96)
RULE = (20, 24, 31)
WHITE = (255, 255, 255)
SEA = (24, 68, 110)
SEA_DARK = (16, 48, 82)
FLAME = (255, 140, 40)
FLAME_Y = (255, 210, 90)
SMOKE = (70, 74, 84)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    leading = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def draw_gulf_panel():
    """Lead illustration on its own panel so nothing can spill out.

    Night over the Gulf: a drone crosses a dark sky above the sea,
    an explosion bursts over a coastal facility, smoke rises, and
    the Kuwait Towers stand on the far shore.
    """
    pw, ph = 506, 372
    panel = Image.new("RGB", (pw, ph), NAVY)
    d = ImageDraw.Draw(panel)
    rng = random.Random(27)

    # Stars.
    for _ in range(70):
        x, y = rng.randint(6, pw - 6), rng.randint(6, 190)
        r = rng.choice([1, 1, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 225, 240))

    # Moon, top right.
    d.ellipse([pw - 112, 22, pw - 46, 88], fill=(235, 230, 205))
    d.ellipse([pw - 98, 40, pw - 84, 54], fill=(205, 198, 170))
    d.ellipse([pw - 78, 58, pw - 64, 72], fill=(205, 198, 170))

    # Distant shore with the Kuwait Towers, silhouetted.
    d.rectangle([0, 238, pw, 250], fill=(10, 20, 38))
    for tx in (330, 372):
        d.rectangle([tx, 178, tx + 10, 246], fill=(10, 20, 38))
        d.ellipse([tx - 6, 158, tx + 16, 182], fill=(10, 20, 38))
        d.ellipse([tx - 3, 190, tx + 13, 206], fill=(10, 20, 38))
    d.rectangle([410, 205, 470, 246], fill=(10, 20, 38))
    d.rectangle([30, 214, 110, 246], fill=(10, 20, 38))

    # Sea.
    d.rectangle([0, 250, pw, ph], fill=SEA)
    for yy in range(258, ph, 16):
        d.line([0, yy, pw, yy], fill=SEA_DARK, width=2)

    # Explosion burst over the facility, left of centre: a jagged
    # starburst, not a disc, so it reads as a blast, not a sun.
    cx, cy = 170, 192
    for r, col in [(40, (255, 90, 30)), (26, FLAME), (14, FLAME_Y)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for dx, dy in [(-64, -20), (62, -32), (-46, 30), (56, 34), (0, -70),
                   (-72, 8), (72, 10), (-24, -64), (28, 62)]:
        d.polygon([(cx, cy), (cx + dx, cy + dy), (cx + dx // 3, cy + dy // 3)],
                  fill=FLAME)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=FLAME_Y)
    # Fire glow as thin streaks on the water, below the blast.
    for wy, ww in [(258, 90), (272, 64), (288, 40)]:
        d.rectangle([cx - ww // 2, wy, cx + ww // 2, wy + 5],
                    fill=(200, 110, 40))

    # Smoke plume rising from the blast, clear of the drone.
    for i, (sx, sy, sr) in enumerate([(196, 148, 24), (214, 116, 30),
                                      (196, 82, 33), (218, 50, 28)]):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=SMOKE)

    # Drone crossing the sky, top left, with blinking lights.
    dx, dy = 72, 52
    d.line([dx - 34, dy - 10, dx + 34, dy + 10], fill=(200, 205, 215), width=3)
    d.line([dx - 34, dy + 10, dx + 34, dy - 10], fill=(200, 205, 215), width=3)
    d.ellipse([dx - 22, dy - 6, dx + 22, dy + 6], fill=(235, 238, 245))
    d.ellipse([dx - 5, dy - 4, dx + 5, dy + 4], fill=RED)
    for ex, ey in [(dx - 34, dy - 10), (dx + 34, dy + 10),
                   (dx - 34, dy + 10), (dx + 34, dy - 10)]:
        d.ellipse([ex - 7, ey - 3, ex + 7, ey + 3], fill=(180, 185, 195))
    # Small red navigation light trailing below the drone.
    d.ellipse([dx + 52, dy + 22, dx + 58, dy + 28], fill=RED)

    # Panel frame.
    d.rectangle([0, 0, pw - 1, ph - 1], outline=INK, width=3)
    return panel


def story_card(draw, x, y, w, h, tag, tag_colour, headline, body):
    """One small news card; text is wrapped to the card, never over it."""
    draw.rectangle([x, y, x + w, y + h], outline=(190, 184, 170), width=1)
    draw.line([x, y, x + w, y], fill=tag_colour, width=4)
    tx, ty = x + 14, y + 12
    tag_f = font(SANS_B, 14)
    draw.text((tx, ty), tag, font=tag_f, fill=tag_colour)
    ty += 22
    head_f = font(SERIF_B, 18)
    for line in wrap(draw, headline, head_f, w - 28)[:2]:
        draw.text((tx, ty), line, font=head_f, fill=INK)
        ty += 22
    ty += 2
    body_f = font(SANS, 14)
    for line in wrap(draw, body, body_f, w - 28)[:3]:
        draw.text((tx, ty), line, font=body_f, fill=(52, 56, 64))
        ty += 17


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)

    # ---- Masthead -------------------------------------------------
    centre(d, 26, "THE WORLD", font(SERIF_B, 70))
    centre(d, 104, "FRIDAY, 27 NOVEMBER 2026", font(SANS_B, 21))
    centre(d, 132, "THE DAY'S WORLD NEWS  —  IN ONE PICTURE",
           font(SANS, 15), fill=GREY)
    d.line([MARGIN, 158, W - MARGIN, 158], fill=RULE, width=2)
    d.line([MARGIN, 162, W - MARGIN, 162], fill=RULE, width=1)

    # ---- Lead story ----------------------------------------------
    lead_y = 176
    panel = draw_gulf_panel()
    img.paste(panel, (MARGIN, lead_y))
    # Caption under the art, inside the lead column.
    cap_f = font(SANS, 13)
    caption = ("A drone crosses the night sky over the Gulf as fire "
               "burns at a Kuwaiti facility.")
    para(d, MARGIN, lead_y + 372 + 8, caption, cap_f, 506,
         fill=GREY, leading=17)

    rx = 566
    rw = W - MARGIN - rx  # 422
    y = lead_y + 2
    d.text((rx, y), "THE GULF  •  KUWAIT", font=font(SANS_B, 16),
           fill=RED)
    y += 30
    head_f = font(SERIF_B, 44)
    for line in ["DRONES OVER", "THE GULF"]:
        d.text((rx, y), line, font=head_f, fill=INK)
        y += 52
    y += 4
    d.text((rx, y), "Two Italians killed in Kuwait strike",
           font=font(SERIF_B, 20), fill=NAVY)
    y += 32
    body = ("Drones struck a Kuwaiti air-defence site on Thursday, "
            "killing two Italian technicians and wounding two more. "
            "Italy and Kuwait blame Iran; Tehran denies any role and "
            "offers a joint inquiry into what happened.")
    y = para(d, rx, y, body, font(SANS, 15), rw, leading=20)
    y += 6
    d.line([rx, y, W - MARGIN, y], fill=(190, 184, 170), width=1)
    y += 8
    crew = ("The dead were technicians for Rheinmetall Italia, "
            "maintaining detection antennas for Kuwait's air defences.")
    para(d, rx, y, crew, font(SANS, 13), rw, fill=GREY, leading=18)

    # ---- The rest of the day --------------------------------------
    sec_y = 596
    d.line([MARGIN, sec_y, 380, sec_y], fill=RULE, width=1)
    d.line([644, sec_y, W - MARGIN, sec_y], fill=RULE, width=1)
    centre(d, sec_y - 11, "THE REST OF THE DAY", font(SANS_B, 16))

    cards = [
        ("NEW YORK", RED,
         "Thanksgiving storm cuts power to 900,000",
         "A nor'easter lashed the US East Coast; the 100th Macy's "
         "parade was postponed for the first time ever."),
        ("BANGKOK", NAVY_LIGHT,
         "Refinery blast injures nine in Bangkok",
         "An explosion at Bangchak's Phra Khanong refinery hurt nine "
         "people; all production units were shut down."),
        ("GAZA", RED,
         "Hamas weighs reply after Israel kills 10 in Gaza",
         "Hamas was weighing its response after Israeli strikes killed "
         "10 people in Gaza, Reuters reported on Friday."),
        ("PYONGYANG", NAVY_LIGHT,
         "Kim vows more nuclear weapons",
         "Kim Jong Un vowed to build more nuclear weapons, ignoring "
         "an overture from President Trump."),
        ("SPACE", (150, 110, 20),
         "SpaceX cleared for 1m AI satellites in orbit",
         "The FCC authorised SpaceX's Starmind plan: up to a million "
         "orbital data-centre satellites, first launch by 2033."),
        ("LONDON", NAVY_LIGHT,
         "UK net migration falls to lowest since 1997",
         "Net migration to Britain fell to its lowest level since 1997, "
         "excluding the pandemic years, figures showed."),
    ]
    cw = 304
    ch = 132
    gap = 20
    gx, gy = MARGIN, 622
    for i, (tag, colour, headline, body) in enumerate(cards):
        cx = gx + (i % 3) * (cw + gap)
        cy = gy + (i // 3) * (ch + 10)
        story_card(d, cx, cy, cw, ch, tag, colour, headline, body)

    # ---- Ticker ----------------------------------------------------
    ty = 908  # band top; grid row 2 ends at 896
    d.rectangle([MARGIN, ty, W - MARGIN, ty + 66], fill=NAVY)
    d.text((MARGIN + 18, ty + 8), "ALSO TODAY",
           font=font(SANS_B, 15), fill=GOLD)
    tick_f = font(SANS, 15)
    d.text((MARGIN + 18, ty + 30),
           "US growth revised up to 4.3%  •  Black Friday sales begin  •  "
           "Chess: Gukesh, Sindarov draw Game 3",
           font=tick_f, fill=WHITE)
    d.text((MARGIN + 18, ty + 48),
           "Sinner out of the Australian Open with a knee injury",
           font=tick_f, fill=(200, 210, 225))

    # ---- Credit line ------------------------------------------------
    centre(d, 982, "Sources: Reuters, BBC, CNN, AP and the "
           "27 November morning editions.",
           font(SANS, 12), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
