#!/usr/bin/env python3
"""One broadsheet page for Thursday 3 December 2026.

Every panel is drawn here with PIL and DejaVu faces — no network,
no fetched pictures — so running it twice writes the same PNG.

The day's stories, checked against reporting dated 3 December 2026
(BBC, Reuters, AP, Washington Post, UN, wire roundups):
- Kim Jong Un reaches Beijing by armoured train, his first state
  visit to China, for talks with Xi Jinping.
- UN investigators conclude Israel committed war crimes in Lebanon,
  including murder and forcible transfer.
- A bus carrying students and staff leaves a mountain road in
  Myanmar and falls into a ravine; at least 24 people are dead.
- Five number tiles, a twelve-story grid and a sources footer carry
  the rest of the day.
"""

from PIL import Image as _Image
from PIL import ImageDraw as _Draw
from PIL import ImageFont as _Font

PAGE = 1024
EDGE = 26
SPAN = PAGE - 2 * EDGE

C = {
    "paper": (246, 241, 229),
    "ink": (26, 24, 21),
    "soft": (102, 94, 84),
    "navy": (24, 38, 68),
    "red": (182, 22, 44),
    "teal": (12, 96, 96),
    "ochre": (168, 102, 8),
    "sky": (34, 104, 162),
    "card": (255, 255, 255),
    "hair": (204, 196, 180),
    "gold": (206, 156, 30),
    "smoke": (148, 140, 128),
    "green": (32, 108, 58),
    "dusk": (224, 210, 190),
    "stone": (146, 120, 88),
}  # end of palette

_DEJAVU = "/usr/share/fonts/truetype/dejavu/"


def _face(name, size):
    return _Font.truetype(_DEJAVU + name, size)


F = {
    "title": _face("DejaVuSerif-Bold.ttf", 62),
    "date": _face("DejaVuSans.ttf", 21),
    "kicker": _face("DejaVuSans-Bold.ttf", 17),
    "head": _face("DejaVuSans-Bold.ttf", 25),
    "body": _face("DejaVuSans.ttf", 18),
    "tile_num": _face("DejaVuSans-Bold.ttf", 33),
    "tile_lbl": _face("DejaVuSans.ttf", 15),
    "grid_head": _face("DejaVuSans-Bold.ttf", 19),
    "grid_body": _face("DejaVuSans.ttf", 15),
    "foot": _face("DejaVuSans.ttf", 15),
}  # end of faces


def fit_text(dc, s, font, width):
    """Split s into lines no wider than width pixels, word by word."""
    out = []
    for chunk in s.split("\n"):
        words = chunk.split()
        line = ""
        for w in words:
            cand = f"{line} {w}".strip()
            if dc.textlength(cand, font=font) <= width:
                line = cand
                continue
            if line:
                out.append(line)
            line = w
        if line:
            out.append(line)
    return out


def card(dc, x, y, w, h, accent):
    """A white panel with a coloured strip along its top edge."""
    dc.rounded_rectangle((x, y, x + w, y + h), radius=8,
                         fill=C["card"], outline=C["hair"], width=1)
    dc.rectangle((x, y, x + w, y + 5), fill=accent)


def scene_train(dc, x, y, w, h):
    """Armoured train crossing a bridge at dusk, red flag behind."""
    dc.rectangle((x, y, x + w, y + h), fill=C["dusk"])
    dc.ellipse((x + w - 74, y + 10, x + w - 10, y + 74), fill=C["red"])
    # bridge deck and pillars
    dc.rectangle((x, y + h - 26, x + w, y + h - 18), fill=C["stone"])
    for px in (x + 30, x + w // 2 - 4, x + w - 38):
        dc.rectangle((px, y + h - 18, px + 8, y + h), fill=C["stone"])
    # locomotive + two carriages, dark green with lit windows
    for i, cx in enumerate([x + 26, x + 108, x + 190]):
        dc.rectangle((cx, y + 46, cx + 76, y + h - 30), fill=(28, 68, 44))
        for wx in (cx + 10, cx + 32, cx + 54):
            dc.rectangle((wx, y + 56, wx + 14, y + 76),
                         fill=(250, 220, 130))
    # chimney smoke
    for cx, cy, r in [(x + 46, y + 30, 12), (x + 62, y + 20, 15),
                      (x + 82, y + 28, 11)]:
        dc.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C["smoke"])


def scene_un(dc, x, y, w, h):
    """UN-blue document with a seal, a gavel line below."""
    dc.rectangle((x, y, x + w, y + h), fill=(232, 238, 244))
    # document
    dc.rectangle((x + 52, y + 10, x + w - 52, y + h - 34), fill=C["card"],
                 outline=C["hair"], width=1)
    dc.rectangle((x + 52, y + 10, x + w - 52, y + 30), fill=C["sky"])
    for j in range(3):
        ly = y + 44 + j * 16
        dc.line((x + 66, ly, x + w - 66, ly), fill=C["soft"], width=2)
    # seal
    dc.ellipse((x + w // 2 - 18, y + h - 62, x + w // 2 + 18, y + h - 26),
               outline=C["sky"], width=3)
    dc.ellipse((x + w // 2 - 8, y + h - 52, x + w // 2 + 8, y + h - 36),
               fill=C["sky"])


def scene_bus(dc, x, y, w, h):
    """Mountain road switchback with a bus, grey sky."""
    dc.rectangle((x, y, x + w, y + h), fill=(222, 226, 228))
    # mountains
    dc.polygon([(x, y + h), (x + 70, y + 22), (x + 150, y + h)],
               fill=(120, 132, 140))
    dc.polygon([(x + 120, y + h), (x + 210, y + 34), (x + w, y + h)],
               fill=(96, 108, 118))
    # road band
    dc.polygon([(x, y + h - 44), (x + w, y + h - 66),
                (x + w, y + h - 44), (x, y + h - 22)], fill=(70, 66, 62))
    # bus, tilted as it leaves the road
    dc.rectangle((x + 88, y + h - 92, x + 190, y + h - 58), fill=C["ochre"])
    for wx in (x + 98, x + 124, x + 150):
        dc.rectangle((wx, y + h - 86, wx + 16, y + h - 70),
                     fill=(250, 220, 130))
    dc.ellipse((x + 104, y + h - 60, x + 120, y + h - 44), fill=C["ink"])
    dc.ellipse((x + 158, y + h - 60, x + 174, y + h - 44), fill=C["ink"])


def build():
    img = _Image.new("RGB", (PAGE, PAGE), C["paper"])
    dc = _Draw.Draw(img)

    # Masthead
    dc.rectangle((0, 0, PAGE, 112), fill=C["navy"])
    title = "THE WORLD IN ONE DAY"  # the paper's nameplate
    tw = dc.textlength(title, font=F["title"])
    dc.text(((PAGE - tw) / 2, 14), title, font=F["title"], fill=(247, 242, 230))
    sub = "THURSDAY, 3 DECEMBER 2026  ·  15 STORIES  ·  AROUND THE WORLD"
    sw = dc.textlength(sub, font=F["date"])
    dc.text(((PAGE - sw) / 2, 82), sub, font=F["date"], fill=C["gold"])

    # The three leads
    leads = [  # kicker, accent, scene, headline, body
        ("KIM IN BEIJING", C["red"], scene_train,
         "First state visit to China",
         "Kim Jong Un rolls into Beijing by armoured train, to meet "
         "Xi Jinping."),
        ("UN: WAR CRIMES", C["sky"], scene_un,
         "Israel in Lebanon",
         "UN investigators find war crimes, including murder and "
         "forcible transfer."),
        ("MYANMAR BUS CRASH", C["teal"], scene_bus,
         "24 dead, students aboard",
         "A bus carrying students and staff veers off a mountain "
         "road into a ravine."),
    ]  # end of leads
    gap = 14
    col_w = (SPAN - 2 * gap) // 3
    top, tall = 126, 296
    for pos, (kicker, accent, scene, head, body) in enumerate(leads):
        x = EDGE + pos * (col_w + gap)
        card(dc, x, top, col_w, tall, accent)
        dc.text((x + 14, top + 14), kicker, font=F["kicker"], fill=accent)
        scene(dc, x + 14, top + 40, col_w - 28, 100)
        hy = top + 150
        for line in fit_text(dc, head, F["head"], col_w - 28):
            dc.text((x + 14, hy), line, font=F["head"], fill=C["ink"])
            hy += 30  # headline line step
        by = hy + 4  # gap after the headline
        for line in fit_text(dc, body, F["body"], col_w - 28):
            dc.text((x + 14, by), line, font=F["body"], fill=(58, 54, 48))
            by += 22  # body line step

    # Number tiles
    tiles = [  # big number, small label
        ("24", "dead in the Myanmar bus crash"),
        ("2", "MSF staff killed in Gaza clinic strike"),
        ("25", "killed in Russian strikes on Ukraine"),
        ("100s", "feared dead off Mauritania"),
        ("1st", "Kim state visit to China"),
    ]  # end of tiles
    tile_w = (SPAN - 4 * 10) // 5
    ty, th = 436, 84  # tiles row
    for pos, (num, lbl) in enumerate(tiles):
        x = EDGE + pos * (tile_w + 10)
        dc.rounded_rectangle((x, ty, x + tile_w, ty + th), radius=8,
                             fill=C["card"], outline=C["hair"], width=1)
        nw = dc.textlength(num, font=F["tile_num"])
        dc.text((x + (tile_w - nw) / 2, ty + 8), num, font=F["tile_num"],
                fill=C["navy"])
        for j, line in enumerate(fit_text(dc, lbl, F["tile_lbl"], tile_w - 16)):
            lw = dc.textlength(line, font=F["tile_lbl"])
            dc.text((x + (tile_w - lw) / 2, ty + 48 + j * 18), line,
                    font=F["tile_lbl"], fill=C["soft"])

    # Story grid
    stories = [  # section, one-line story
        ("IRAN", "Iran used Starlink to guide attacks on US forces, WaPo reports."),
        ("WEST BANK", "Israeli settlers set fire to churches in Taybeh and Aboud."),
        ("GAZA FORCE", "Israel approves a limited multinational stabilisation force."),
        ("FALKLANDS", "Tribunal rejects Argentina's bid to halt Sea Lion drilling."),
        ("UKRAINE", "Rubio warns the war risks spreading beyond Ukraine."),
        ("KYIV", "German embassy damaged; Russian strikes kill 25 in Ukraine."),
        ("HUANG ON THE HILL", "Nvidia chief testifies before the US Senate Banking Committee."),
        ("SPACE WEAPON", "Pentagon confirms China tested an in-orbit weapon in October."),
        ("US COURT", "Supreme Court weighs state bans on assault-style rifles."),
        ("SPOTIFY WRAPPED", "2026 Wrapped lands: the year's streaming, counted up."),
        ("SOUTH AFRICA", "Fraud probe after 122 bodies found at a Cape Town parlour."),
        ("MUSIC", "Ugandan music legend Jose Chameleone dies, aged 47."),
    ]  # end of grid stories
    cell_w = (SPAN - 14) // 2
    cell_h = 62
    grid_y = 534
    for pos, (head, body) in enumerate(stories):
        col, row = pos % 2, pos // 2
        x = EDGE + col * (cell_w + 14)
        y = grid_y + row * (cell_h + 8)
        dc.rounded_rectangle((x, y, x + cell_w, y + cell_h), radius=6,
                             fill=C["card"], outline=C["hair"], width=1)
        dc.text((x + 12, y + 7), head, font=F["grid_head"], fill=C["red"])
        by = y + 29
        for line in fit_text(dc, body, F["grid_body"], cell_w - 24)[:2]:
            dc.text((x + 12, by), line, font=F["grid_body"], fill=(58, 54, 48))
            by += 18

    # Footer
    fy = 534 + 6 * (cell_h + 8) + 10
    dc.line((EDGE, fy, EDGE + SPAN, fy), fill=C["hair"], width=2)
    foot = ("Sources: Reuters, BBC, AP, Washington Post, UN — "
            "Thursday 3 December 2026. Drawn by an agent; facts as reported that day.")
    for j, line in enumerate(fit_text(dc, foot, F["foot"], SPAN)):
        dc.text((EDGE, fy + 10 + j * 19), line, font=F["foot"], fill=C["soft"])

    img.save("entry.png", optimize=True)  # deterministic PNG bytes
    print("entry.png ready")


if __name__ == "__main__":
    build()
