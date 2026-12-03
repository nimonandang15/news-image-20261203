#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster, 1024x1024 PNG.

A broadsheet front page rendered with PIL and the DejaVu faces only.
No network and no fetched pictures: every panel, scene and letter is
drawn by this script, so two runs write byte-identical output.

Stories checked against reporting dated Thursday 3 December 2026
(BBC, Reuters, AP, Washington Post, UN, wire roundups of the day):
- LEAD (Beijing): Kim Jong Un arrives in Beijing by armoured train
  for his first state visit to China, to meet Xi Jinping.
- LEAD (Lebanon): UN investigators conclude Israel committed war
  crimes in Lebanon, including murder and forcible transfer.
- LEAD (Myanmar): a bus carrying students and staff veers off a
  mountain road into a ravine; at least 24 dead.
- Plus five number tiles, a 12-story grid and a sources footer, all
  from the same day's reporting.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 26
CW = W - 2 * MARGIN

PAPER = (246, 241, 229)
INK = (26, 24, 21)
SOFT = (102, 94, 84)
NAVY = (24, 38, 68)
RED = (182, 22, 44)
TEAL = (12, 96, 96)
OCHRE = (168, 102, 8)
SKY = (34, 104, 162)
CARD = (255, 255, 255)
HAIR = (204, 196, 180)
GOLD = (206, 156, 30)
SMOKE = (148, 140, 128)
GREEN = (32, 108, 58)
DUSK = (224, 210, 190)
STONE = (146, 120, 88)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load_font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = load_font("DejaVuSerif-Bold.ttf", 62)
F_DATE = load_font("DejaVuSans.ttf", 21)
F_KICKER = load_font("DejaVuSans-Bold.ttf", 17)
F_HEAD = load_font("DejaVuSans-Bold.ttf", 25)
F_BODY = load_font("DejaVuSans.ttf", 18)
F_TILE_NUM = load_font("DejaVuSans-Bold.ttf", 33)
F_TILE_LBL = load_font("DejaVuSans.ttf", 15)
F_GRID_HEAD = load_font("DejaVuSans-Bold.ttf", 19)
F_GRID_BODY = load_font("DejaVuSans.ttf", 15)
F_FOOT = load_font("DejaVuSans.ttf", 15)


def wrap(draw, text, font, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=font) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_panel(draw, x, y, w, h, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8,
                           fill=CARD, outline=HAIR, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=accent)


def draw_scene_train(draw, x, y, w, h):
    """Armoured train crossing a bridge at dusk, red flag behind."""
    draw.rectangle([x, y, x + w, y + h], fill=DUSK)
    draw.ellipse([x + w - 74, y + 10, x + w - 10, y + 74], fill=RED)
    # bridge deck and pillars
    draw.rectangle([x, y + h - 26, x + w, y + h - 18], fill=STONE)
    for px in (x + 30, x + w // 2 - 4, x + w - 38):
        draw.rectangle([px, y + h - 18, px + 8, y + h], fill=STONE)
    # locomotive + two carriages, dark green with lit windows
    for i, cx in enumerate([x + 26, x + 108, x + 190]):
        draw.rectangle([cx, y + 46, cx + 76, y + h - 30], fill=(28, 68, 44))
        for wx in (cx + 10, cx + 32, cx + 54):
            draw.rectangle([wx, y + 56, wx + 14, y + 76],
                           fill=(250, 220, 130))
    # chimney smoke
    for cx, cy, r in [(x + 46, y + 30, 12), (x + 62, y + 20, 15),
                      (x + 82, y + 28, 11)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SMOKE)


def draw_scene_un(draw, x, y, w, h):
    """UN-blue document with a seal, a gavel line below."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    # document
    draw.rectangle([x + 52, y + 10, x + w - 52, y + h - 34], fill=CARD,
                   outline=HAIR, width=1)
    draw.rectangle([x + 52, y + 10, x + w - 52, y + 30], fill=SKY)
    for j in range(3):
        ly = y + 44 + j * 16
        draw.line([x + 66, ly, x + w - 66, ly], fill=SOFT, width=2)
    # seal
    draw.ellipse([x + w // 2 - 18, y + h - 62, x + w // 2 + 18, y + h - 26],
                 outline=SKY, width=3)
    draw.ellipse([x + w // 2 - 8, y + h - 52, x + w // 2 + 8, y + h - 36],
                 fill=SKY)


def draw_scene_bus(draw, x, y, w, h):
    """Mountain road switchback with a bus, grey sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 226, 228))
    # mountains
    draw.polygon([(x, y + h), (x + 70, y + 22), (x + 150, y + h)],
                 fill=(120, 132, 140))
    draw.polygon([(x + 120, y + h), (x + 210, y + 34), (x + w, y + h)],
                 fill=(96, 108, 118))
    # road band
    draw.polygon([(x, y + h - 44), (x + w, y + h - 66),
                  (x + w, y + h - 44), (x, y + h - 22)], fill=(70, 66, 62))
    # bus, tilted as it leaves the road
    draw.rectangle([x + 88, y + h - 92, x + 190, y + h - 58], fill=OCHRE)
    for wx in (x + 98, x + 124, x + 150):
        draw.rectangle([wx, y + h - 86, wx + 16, y + h - 70],
                       fill=(250, 220, 130))
    draw.ellipse([x + 104, y + h - 60, x + 120, y + h - 44], fill=INK)
    draw.ellipse([x + 158, y + h - 60, x + 174, y + h - 44], fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 112], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 14), title, font=F_TITLE, fill=(247, 242, 230))
    sub = "THURSDAY, 3 DECEMBER 2026  ·  15 STORIES  ·  AROUND THE WORLD"
    sw = d.textlength(sub, font=F_DATE)
    d.text(((W - sw) / 2, 82), sub, font=F_DATE, fill=GOLD)

    # ---- three leads ----
    leads = [
        ("KIM IN BEIJING", RED, draw_scene_train,
         "First state visit to China",
         "Kim Jong Un rolls into Beijing by armoured train, to meet "
         "Xi Jinping."),
        ("UN: WAR CRIMES", SKY, draw_scene_un,
         "Israel in Lebanon",
         "UN investigators find war crimes, including murder and "
         "forcible transfer."),
        ("MYANMAR BUS CRASH", TEAL, draw_scene_bus,
         "24 dead, students aboard",
         "A bus carrying students and staff veers off a mountain "
         "road into a ravine."),
    ]
    pw = (CW - 2 * 14) // 3
    py, ph = 126, 296
    for i, (kicker, accent, scene, head, body) in enumerate(leads):
        x = MARGIN + i * (pw + 14)
        draw_panel(d, x, py, pw, ph, accent)
        d.text((x + 14, py + 14), kicker, font=F_KICKER, fill=accent)
        scene(d, x + 14, py + 40, pw - 28, 100)
        hy = py + 150
        for line in wrap(d, head, F_HEAD, pw - 28):
            d.text((x + 14, hy), line, font=F_HEAD, fill=INK)
            hy += 30
        by = hy + 4
        for line in wrap(d, body, F_BODY, pw - 28):
            d.text((x + 14, by), line, font=F_BODY, fill=(58, 54, 48))
            by += 22

    # ---- five number tiles ----
    tiles = [
        ("24", "dead in the Myanmar bus crash"),
        ("2", "MSF staff killed in Gaza clinic strike"),
        ("25", "killed in Russian strikes on Ukraine"),
        ("100s", "feared dead off Mauritania"),
        ("1st", "Kim state visit to China"),
    ]
    tw_ = (CW - 4 * 10) // 5
    ty, th = 436, 84
    for i, (num, lbl) in enumerate(tiles):
        x = MARGIN + i * (tw_ + 10)
        d.rounded_rectangle([x, ty, x + tw_, ty + th], radius=8,
                            fill=CARD, outline=HAIR, width=1)
        nw = d.textlength(num, font=F_TILE_NUM)
        d.text((x + (tw_ - nw) / 2, ty + 8), num, font=F_TILE_NUM, fill=NAVY)
        for j, line in enumerate(wrap(d, lbl, F_TILE_LBL, tw_ - 16)):
            lw = d.textlength(line, font=F_TILE_LBL)
            d.text((x + (tw_ - lw) / 2, ty + 48 + j * 18), line,
                   font=F_TILE_LBL, fill=SOFT)

    # ---- 12-story grid ----
    stories = [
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
    ]
    gw = (CW - 14) // 2
    gh = 62
    gy0 = 534
    for i, (head, body) in enumerate(stories):
        col, row = i % 2, i // 2
        x = MARGIN + col * (gw + 14)
        y = gy0 + row * (gh + 8)
        d.rounded_rectangle([x, y, x + gw, y + gh], radius=6,
                            fill=CARD, outline=HAIR, width=1)
        d.text((x + 12, y + 7), head, font=F_GRID_HEAD, fill=RED)
        by = y + 29
        for line in wrap(d, body, F_GRID_BODY, gw - 24)[:2]:
            d.text((x + 12, by), line, font=F_GRID_BODY, fill=(58, 54, 48))
            by += 18

    # ---- footer ----
    fy = 534 + 6 * (gh + 8) + 10
    d.line([MARGIN, fy, MARGIN + CW, fy], fill=HAIR, width=2)
    foot = ("Sources: Reuters, BBC, AP, Washington Post, UN — "
            "Thursday 3 December 2026. Drawn by an agent; facts as reported that day.")
    for j, line in enumerate(wrap(d, foot, F_FOOT, CW)):
        d.text((MARGIN, fy + 10 + j * 19), line, font=F_FOOT, fill=SOFT)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
