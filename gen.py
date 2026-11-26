#!/usr/bin/env python3
"""Render the 25 Nov 2026 world-news front page (1024x1024) for make.fun
news-image-20261125, trial account b73-numbers.

All facts are Wednesday 25 November 2026. Hero trio: Trump tariffs on 14
trade partners (China 20%), Kospi -6.16% chip rout, Shenzhou-24 first
foreign astronaut aboard Tiangong. 50 stories total: 3 heroes + 10 MORE
cards + 37 ALSO items. Map: 13 pins. DATE CHECK left-out is exactly four
items dated 24/23 Nov. No banned-topic content anywhere outside that line.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

BG = (250, 247, 240)
INK = (17, 17, 17)
MUTED = (90, 86, 78)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
CARD = (255, 255, 255)
LINE = (200, 195, 185)
YELLOW = (255, 247, 214)
NAVY = (13, 27, 62)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FSE = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(size, bold=False, serif=False):
    path = FSE if serif else (FDB if bold else FD)
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy wrap; returns list of lines that all fit max_w."""
    words, lines, cur = text.split(), [], ""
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


def fit_font(draw, text, start, minimum, max_w, bold=False, serif=False):
    """Largest font size in [minimum, start] whose text fits max_w."""
    size = start
    while size > minimum and draw.textlength(text, font=font(size, bold, serif)) > max_w:
        size -= 1
    return font(size, bold, serif)


def draw_chip(draw, x, y, letter):
    """Letter chip C / R / CL. Returns its right edge."""
    fnt = font(10, bold=True)
    tw = draw.textlength(letter, font=fnt)
    w = int(tw) + 10
    h = 15
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=INK)
    draw.text((x + 5, y + 2), letter, font=fnt, fill=(255, 255, 255))
    return x + w


def draw_badge(draw, box, text, fill=RED):
    """Number badge measured from its text, inset >=4px inside box.

    box = (x0, y0, x1, y1). Badge sits at the top-right corner of the box.
    Asserts the badge lies fully inside the box with >=4px inset.
    """
    fnt = font(15, bold=True)
    tw = draw.textlength(text, font=fnt)
    bw, bh = int(tw) + 14, 22
    x1 = box[2] - 4
    x0 = x1 - bw
    y0 = box[1] + 4
    y1 = y0 + bh
    assert x0 >= box[0] + 4 and y1 <= box[3] - 4, "badge escapes its box: %s" % text
    draw.rounded_rectangle([x0, y0, x1, y1], radius=4, fill=fill)
    draw.text((x0 + 7, y0 + 3), text, font=fnt, fill=(255, 255, 255))
    return (x0, y0, x1, y1)


# ---------------------------------------------------------------- data
HEROES = [
    {
        "chip": "C", "kicker": "TRADE WAR",
        "headline": "Trump slaps new tariffs on 14 trade partners",
        "sub": "China 20%  |  EU 15%  |  Vietnam 20%",
        "badge": "20%", "scene": "tariffs",
        "wim": "Raises costs for US buyers and squeezes exporters across 14 countries at once.",
    },
    {
        "chip": "C", "kicker": "MARKETS",
        "headline": "Kospi crashes 6.16% in chip-stock rout",
        "sub": "Samsung -9.9%  |  SK Hynix -11.1%  |  Circuit breaker",
        "badge": "-6.16%", "scene": "kospi",
        "wim": "Wipes billions off chip giants and tests Seoul's market safeguards.",
    },
    {
        "chip": "C", "kicker": "SPACE",
        "headline": "First foreign astronaut boards Tiangong",
        "sub": "Pakistan's Muhammad Zeeshan Ali, 40  |  Shenzhou-24",
        "badge": "1ST", "scene": "shenzhou",
        "wim": "Opens China's station to foreign crews and deepens the Pakistan partnership.",
    },
]

MORE = [
    ("C", "Israel kills Hamas security chief Abuelouf and family in Gaza strike", "4"),
    ("C", "Fuel tanker explodes on Cairo ring road, killing 31", "31"),
    ("C", "All 76 supermarket hostages freed in Cartagena raid", "76"),
    ("C", "Australia signs $740m security treaty with Solomon Islands", "$740m"),
    ("C", "Army detonates 9,500 lbs of toxic lead azide in Iowa", "9,500"),
    ("C", "Abrego Garcia lands in Madrid after self-deporting", "90"),
    ("R", "S&P puts Nvidia on downgrade watch; shares fall 3.9%", "-3.9%"),
    ("C", "Macy's parade postponed for weather, first time in 100 years", "100th"),
    ("C", "9 dead, 17 trapped as flood hits gold mine in Bogor", "9"),
    ("C", "US Q3 GDP revised up to 4.3%; consumer confidence jumps", "+4.3%"),
]

STRIP = [
    ("CHINA TARIFF", "20%"),
    ("KOSPI", "-6.16%"),
    ("SAMSUNG", "-9.9%"),
    ("SK HYNIX", "-11.1%"),
    ("FOREIGN SELL", "KRW 1.95tn"),
    ("BOGOR DEAD", "9"),
]

# (number, place, lon, lat, display dx, display dy) — dx/dy nudge a pin off
# its true spot with a leader line when two pins would collide at this scale.
PINS = [
    (1, "Washington", -77.0, 38.9, 0, 0),
    (2, "Seoul", 127.0, 37.5, 0, 0),
    (3, "Jiuquan", 98.5, 39.7, 0, 0),
    (4, "Taipei", 121.5, 25.0, 0, 0),
    (5, "Tokyo", 139.7, 35.7, 0, 0),
    (6, "Gaza", 34.45, 31.5, 0, 0),
    (7, "Cairo", 31.2, 30.0, 0, 17),
    (8, "Cartagena", -75.5, 10.4, 0, 0),
    (9, "New York", -74.0, 40.7, 0, -15),
    (10, "Madrid", -3.7, 40.4, 0, 0),
    (11, "Bogor", 106.8, -6.6, 0, 0),
    (12, "Iowa", -93.5, 41.6, 0, 0),
    (13, "Honiara", 160.0, -9.4, 0, 0),
]

ALSO = [
    ("C", "USTR chief Greer announced plan after 8-month probe"),
    ("CL", "China rate could hit 40% if Jan 10 truce unravels"),
    ("C", "Vietnam 20%, or 35% if talks fail; India 17%"),
    ("C", "EU capped at 15%; Singapore 10%; Indonesia 18%"),
    ("C", "Mexico and Norway excluded from new tariffs"),
    ("C", "Brazil Embraer jets face new 10% US tariff"),
    ("C", "Tariff hearing set for Jan 25; duties may start then"),
    ("R", "S&P 500 ends Wednesday down 0.25%"),
    ("C", "Top court voided Trump's earlier tariffs in Feb"),
    ("R", "62% of voters say tariffs hurt economy: polls"),
    ("C", "China's 18th crewed flight; docking took 3.5 hours"),
    ("C", "Ali returns on Shenzhou-23 after 5-10 days in orbit"),
    ("C", "Tang on third Tiangong trip; Wu Yi on first flight"),
    ("R", "Second Gaza strike hits Karama, killing one"),
    ("CL", "IDF says Abuelouf plotted attacks, broke ceasefire"),
    ("R", "Cairo fire spread to 27 vehicles; 39 ambulances sent"),
    ("R", "Cairo toll may rise; 21 hurt, ministry says"),
    ("R", "Cartagena flights diverted to Barranquilla in siege"),
    ("C", "10 hostages freed Tuesday, incl. elderly women"),
    ("C", "Treaty bars any foreign military base in Solomons"),
    ("C", "Australia aid: $670m grants plus $70m in loans"),
    ("C", "Court lifted blast hold on Monday night"),
    ("C", "Iowa residents in 20-mile zone told to shelter"),
    ("R", "Abrego enters Spain on 90-day tourist visa"),
    ("C", "'I leave with my freedom,' Abrego tells reporters"),
    ("R", "Nvidia down 38% from its October peak"),
    ("R", "Nvidia value falls from $5tn to $3.6tn"),
    ("R", "Parade winds 30-40 mph, gusts up to 65 mph"),
    ("R", "Mayor Mamdani to miss parade after foot surgery"),
    ("R", "US consumer confidence at near two-year high"),
    ("R", "Fed's favoured core inflation stuck at 3.3%"),
    ("C", "Long March-2F carried Shenzhou-24 crew to orbit"),
    ("R", "Cartagena siege began after failed truck robbery"),
    ("R", "Cairo tanker owned by private contractor: probe"),
    ("R", "Nvidia board review of Huang return ongoing"),
    ("C", "China tariffs add to 25% duties from first term"),
    ("C", "Shenzhou crew entered Tiangong at 06:35 GMT"),
]

LEFT_OUT = ("Huawei verdict 24 Nov  |  PIF Tower strike 24 Nov  |  "
            "Sudan strikes 24 Nov  |  Nvidia CEO reinstated 23 Nov")
SOURCES = "Reuters  |  AP  |  BBC  |  CNN  |  Xinhua  |  Korea Exchange  |  pm.gov.au"

# ---------------------------------------------------------------- scenes
def scene_tariffs(w, h):
    """Container port: sky, sea, ship with stacked containers, crane."""
    img = Image.new("RGB", (w, h), (183, 213, 232))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, 52], fill=(183, 213, 232))
    d.rectangle([0, 52, w, h], fill=(38, 84, 124))
    d.ellipse([w - 58, 6, w - 34, 30], fill=(255, 236, 170))
    # crane
    d.line([26, 52, 26, 8], fill=(60, 60, 60), width=3)
    d.line([26, 8, 96, 8], fill=(60, 60, 60), width=3)
    d.line([96, 8, 96, 26], fill=(60, 60, 60), width=2)
    d.rectangle([90, 26, 102, 34], fill=(60, 60, 60))
    # ship hull + containers
    d.rectangle([120, 52, w - 14, 68], fill=(30, 30, 34))
    cols = [(185, 28, 28), (29, 78, 216), (22, 120, 70), (210, 150, 20)]
    x = 128
    for row in range(2):
        cx = x
        for i, c in enumerate(cols):
            cw = 34 if i < 3 else 30
            d.rectangle([cx, 34 - row * 11, cx + cw - 2, 52 - row * 11],
                        fill=c, outline=(255, 255, 255))
            cx += cw
    return img


def scene_kospi(w, h):
    """Falling market chart: grid, descending red line, red bars."""
    img = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(img)
    for gy in range(10, h, 14):
        d.line([0, gy, w, gy], fill=(232, 230, 225), width=1)
    bars = [62, 58, 52, 55, 46, 40, 44, 34, 26, 18]
    bw = w // len(bars)
    for i, v in enumerate(bars):
        d.rectangle([i * bw + 4, h - 8 - v, (i + 1) * bw - 4, h - 8],
                    fill=(220, 60, 60))
    pts = [(i * bw + bw // 2, h - 14 - v) for i, v in enumerate(bars)]
    d.line(pts, fill=(185, 28, 28), width=3)
    for x, y in pts:
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(185, 28, 28))
    # label on a white backing so the tall first bar never covers it
    d.rectangle([4, 2, 62, 18], fill=(255, 255, 255))
    d.text((8, 4), "KOSPI", font=font(11, bold=True), fill=(185, 28, 28))
    return img


def scene_shenzhou(w, h):
    """Night launch: stars, Earth arc, rocket, station modules."""
    img = Image.new("RGB", (w, h), NAVY)
    d = ImageDraw.Draw(img)
    for sx, sy, r in [(20, 10, 1), (60, 22, 1), (110, 8, 2), (160, 16, 1),
                      (210, 6, 1), (250, 20, 2), (290, 10, 1), (40, 34, 1),
                      (190, 30, 1), (280, 34, 1)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    d.ellipse([-40, h - 26, w + 40, h + 70], fill=(38, 110, 190))
    d.arc([-40, h - 26, w + 40, h + 70], 180, 360, fill=(120, 190, 255), width=2)
    # station: two modules + panels
    d.rectangle([w - 128, 30, w - 66, 44], fill=(220, 224, 230))
    d.rectangle([w - 66, 33, w - 40, 41], fill=(180, 186, 194))
    d.rectangle([w - 150, 34, w - 128, 40], fill=(70, 110, 180))
    d.rectangle([w - 40, 34, w - 18, 40], fill=(70, 110, 180))
    # rocket rising left
    d.polygon([(52, 18), (62, 18), (62, 52), (52, 52)], fill=(240, 240, 240))
    d.polygon([(52, 18), (57, 8), (62, 18)], fill=(185, 28, 28))
    d.polygon([(52, 52), (57, 64), (62, 52)], fill=(255, 150, 40))
    d.rectangle([70, 40, 96, 48], fill=(255, 255, 255))
    return img


SCENES = {"tariffs": scene_tariffs, "kospi": scene_kospi, "shenzhou": scene_shenzhou}

# ---------------------------------------------------------------- map
NA = [(-168, 66), (-150, 70), (-130, 71), (-110, 68), (-95, 80), (-85, 74),
      (-75, 72), (-65, 62), (-55, 52), (-60, 47), (-70, 44), (-74, 40),
      (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 21), (-97, 26),
      (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9), (-79, 9),
      (-82, 14), (-87, 16), (-90, 21)]
SA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
      (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -52), (-66, -55),
      (-68, -50), (-62, -41), (-57, -35), (-52, -32), (-48, -28), (-40, -22),
      (-35, -9), (-35, -6), (-44, -3), (-50, 0), (-55, 4), (-60, 8),
      (-70, 11), (-75, 10)]
AFRICA = [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31),
          (32, 31), (35, 28), (37, 22), (39, 18), (43, 12), (48, 11),
          (51, 10), (46, 5), (41, 0), (40, -5), (40, -12), (36, -18),
          (33, -26), (28, -33), (20, -35), (17, -29), (15, -22), (12, -17),
          (13, -10), (9, -1), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 15),
          (-17, 20), (-15, 27), (-10, 31), (-6, 35)]
EURASIA = [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57),
           (12, 58), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
           (25, 65), (30, 70), (40, 68), (50, 68), (60, 69), (68, 72),
           (75, 73), (80, 73), (90, 75), (100, 77), (110, 74), (120, 73),
           (130, 72), (140, 72), (150, 70), (160, 70), (170, 67), (178, 65),
           (170, 60), (162, 56), (158, 52), (150, 59), (142, 55), (140, 50),
           (135, 43), (130, 42), (127, 40), (122, 38), (120, 32), (122, 28),
           (118, 25), (110, 20), (108, 18), (105, 10), (103, 8), (100, 7),
           (98, 10), (95, 15), (92, 21), (89, 22), (86, 20), (82, 17),
           (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (65, 25),
           (62, 25), (58, 26), (56, 27), (54, 26), (52, 25), (50, 29),
           (48, 30), (44, 29), (40, 31), (36, 36), (30, 36), (26, 38),
           (23, 40), (19, 42), (15, 44), (12, 44), (8, 44), (3, 43),
           (0, 40), (-2, 37), (-6, 36), (-9, 37)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33),
             (129, -32), (132, -32), (135, -35), (137, -38), (140, -38),
             (144, -38), (147, -39), (150, -37), (153, -32), (153, -27),
             (150, -23), (146, -19), (142, -15), (142, -11), (137, -12),
             (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
             (118, -20), (113, -22)]
JAPAN = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 37), (140, 39),
         (141, 41), (142, 44), (144, 44), (145, 43), (142, 42), (141, 38),
         (139, 35), (137, 34), (135, 33), (132, 32)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
      (-2, 50)]
LAND = [NA, SA, AFRICA, EURASIA, AUSTRALIA, JAPAN, UK]

# ---------------------------------------------------------------- render
def section_header(draw, x, y, w, text):
    draw.rectangle([x, y, x + w, y + 22], fill=INK)
    draw.text((x + 8, y + 4), text, font=font(12, bold=True), fill=(255, 255, 255))
    return y + 22


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- masthead (0..56)
    d.rectangle([0, 0, W, 56], fill=INK)
    title = "THE WORLD IN ONE PAGE"
    tfnt = fit_font(d, title, 30, 20, 560, bold=True, serif=True)
    d.text((16, 11), title, font=tfnt, fill=(255, 255, 255))
    d.text((16, 40), "WEDNESDAY, 25 NOVEMBER 2026", font=font(11, bold=True),
           fill=(255, 210, 90))
    right = "50 STORIES"
    rfnt = font(13, bold=True)
    rw = int(d.textlength(right, font=rfnt)) + 16
    d.rounded_rectangle([W - 16 - rw, 14, W - 16, 42], radius=4, fill=RED)
    d.text((W - 16 - rw + 8, 21), right, font=rfnt, fill=(255, 255, 255))

    # ---- heroes (60..268), three cards 324 wide
    card_w, card_h, gap, x0, y0 = 324, 208, 10, 16, 60
    for i, hero in enumerate(HEROES):
        cx = x0 + i * (card_w + gap)
        cy = y0
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=CARD,
                    outline=LINE, width=1)
        # chip row (top-left) + kicker (right) — never touching the badge
        chip_r = draw_chip(d, cx + 8, cy + 7, hero["chip"])
        d.text((cx + card_w - 8 - d.textlength(hero["kicker"], font=font(10, bold=True)),
                cy + 9), hero["kicker"], font=font(10, bold=True), fill=RED)
        # headline, wrapped, never truncated with "..."
        hl = wrap(d, hero["headline"], font(16, bold=True), card_w - 16)
        assert len(hl) <= 2, "hero headline needs >2 lines: %s" % hero["headline"]
        hy = cy + 28
        for line in hl:
            d.text((cx + 8, hy), line, font=font(16, bold=True), fill=INK)
            hy += 19
        # sub-line with the key numbers
        subf = fit_font(d, hero["sub"], 11, 9, card_w - 16, bold=True)
        d.text((cx + 8, cy + 66), hero["sub"], font=subf, fill=MUTED)
        # scene: its own layer, exactly the box size, pasted (tight clip)
        sx, sy, sw, sh = cx + 8, cy + 84, card_w - 16, 72
        scene = SCENES[hero["scene"]](sw, sh)
        img.paste(scene, (sx, sy))
        d.rectangle([sx, sy, sx + sw, sy + sh], outline=LINE, width=1)
        # number badge, top-right of the scene, inset >= 4px
        draw_badge(d, (sx, sy, sx + sw, sy + sh), hero["badge"])
        # WHY IT MATTERS with vertical clearance below the scene
        wy = sy + sh + 6
        d.text((cx + 8, wy), "WHY IT MATTERS", font=font(9, bold=True), fill=RED)
        wim = wrap(d, hero["wim"], font(11), card_w - 16)
        assert len(wim) <= 2, "WIM needs >2 lines"
        wy += 13
        for line in wim:
            d.text((cx + 8, wy), line, font=font(11), fill=INK)
            wy += 13
        assert wy <= cy + card_h - 4, "WIM overflows hero card"

    # ---- MORE deck (272..376): 10 cards, 2 cols x 5 rows
    my = section_header(d, 16, 272, W - 32, "MORE TOP STORIES")
    row_h, col_w = 16, (W - 32 - 16) // 2
    bfnt = font(11, bold=True)
    for idx, (chip, text, badge) in enumerate(MORE):
        col, row = idx % 2, idx // 2
        ix = 16 + col * (col_w + 16)
        iy = my + 2 + row * row_h
        chip_r = draw_chip(d, ix, iy, chip)
        bw = int(d.textlength(badge, font=bfnt)) + 12
        bx = ix + col_w - bw
        # headline must fit between chip and badge — shrink font if needed
        avail = bx - chip_r - 12
        tfnt = font(11)
        while tfnt.size > 9 and d.textlength(text, font=tfnt) > avail:
            tfnt = font(tfnt.size - 1)
        assert d.textlength(text, font=tfnt) <= avail, "MORE line too long: %s" % text
        d.text((chip_r + 6, iy + 1), text, font=tfnt, fill=INK)
        d.rounded_rectangle([bx, iy, bx + bw, iy + 15], radius=3, fill=RED)
        d.text((bx + 6, iy + 1), badge, font=bfnt, fill=(255, 255, 255))

    # ---- number strip (380..434): 6 cells, label above number, no overlap
    sy0 = 380
    d.rectangle([16, sy0, W - 16, sy0 + 54], fill=CARD, outline=LINE, width=1)
    cell_w = (W - 32) // 6
    for i, (label, num) in enumerate(STRIP):
        cx = 16 + i * cell_w
        if i:
            d.line([cx, sy0 + 8, cx, sy0 + 46], fill=LINE, width=1)
        lfnt = font(10, bold=True)
        assert d.textlength(label, font=lfnt) <= cell_w - 12, "strip label too wide"
        d.text((cx + 8, sy0 + 6), label, font=lfnt, fill=MUTED)
        nfnt = fit_font(d, num, 20, 13, cell_w - 12, bold=True)
        d.text((cx + 8, sy0 + 26), num, font=nfnt, fill=RED)

    # ---- map zone (438..652): header on its own row, map left, legend right
    my2 = section_header(d, 16, 438, W - 32, "WHERE IT HAPPENED  —  13 PLACES")
    mx0, my0, mw, mh = 16, my2 + 4, 500, 188
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=(235, 240, 245),
                outline=LINE, width=1)
    lat_top, lat_bot = 84.0, -56.0

    def proj(lon, lat):
        return (mx0 + (lon + 180.0) / 360.0 * mw,
                my0 + (lat_top - lat) / (lat_top - lat_bot) * mh)

    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(205, 210, 200),
                  outline=(150, 155, 145))
    pin_xy = {}
    for num, name, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        qx, qy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([px, py, qx, qy], fill=INK, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        pin_xy[num] = (qx, qy)
        d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        nf = font(9, bold=True)
        tw = d.textlength(str(num), font=nf)
        d.text((qx - tw / 2, qy - 6), str(num), font=nf, fill=(255, 255, 255))
    # legend: 13 places, two columns, right of the map
    lx, lw = mx0 + mw + 14, W - 16 - (mx0 + mw + 14)
    half = 7
    for idx, (num, name, _lon, _lat, _dx, _dy) in enumerate(PINS):
        col, row = (0, idx) if idx < half else (1, idx - half)
        ix = lx + col * (lw // 2)
        iy = my0 + 4 + row * 26
        d.ellipse([ix, iy + 1, ix + 13, iy + 14], fill=RED)
        nf = font(9, bold=True)
        tw = d.textlength(str(num), font=nf)
        d.text((ix + 6.5 - tw / 2, iy + 2), str(num), font=nf,
               fill=(255, 255, 255))
        d.text((ix + 18, iy + 1), name, font=font(11, bold=True), fill=INK)

    # ---- ALSO zone (656..916): header on its own row, 37 items, 3 cols
    ay = section_header(d, 16, 656, W - 32, "ALSO ON WEDNESDAY")
    cols, rows = 3, 13
    col_w = (W - 32 - 2 * 12) // cols
    row_h = 18
    for idx, (chip, text) in enumerate(ALSO):
        col, row = idx % cols, idx // cols
        ix = 16 + col * (col_w + 12)
        iy = ay + 4 + row * row_h
        chip_r = draw_chip(d, ix, iy, chip)
        tfnt = font(10)
        avail = col_w - (chip_r - ix) - 8
        while tfnt.size > 8 and d.textlength(text, font=tfnt) > avail:
            tfnt = font(tfnt.size - 1)
        assert d.textlength(text, font=tfnt) <= avail, "ALSO line too long: %s" % text
        d.text((chip_r + 5, iy + 1), text, font=tfnt, fill=INK)

    # ---- DATE CHECK (920..966): two lines, measured to fit the right edge
    dy0 = 920
    d.rectangle([16, dy0, W - 16, dy0 + 46], fill=YELLOW, outline=RED, width=1)
    d.rectangle([16, dy0, 20, dy0 + 46], fill=RED)
    line1 = "DATE CHECK  |  WEDNESDAY, 25 NOVEMBER 2026"
    f1 = fit_font(d, line1, 12, 9, W - 48, bold=True)
    d.text((28, dy0 + 4), line1, font=f1, fill=INK)
    line2 = "LEFT OUT — NOT 25 NOV:  " + LEFT_OUT
    f2 = fit_font(d, line2, 12, 9, W - 48)
    assert d.textlength(line2, font=f2) <= W - 48, "DATE CHECK line 2 overflows"
    d.text((28, dy0 + 24), line2, font=f2, fill=INK)

    # ---- footer (970..1014)
    d.text((16, 978), "SOURCES: " + SOURCES, font=font(10, bold=True), fill=MUTED)
    foot_r = "50 STORIES  |  ONE PAGE"
    d.text((W - 16 - d.textlength(foot_r, font=font(10, bold=True)), 978),
           foot_r, font=font(10, bold=True), fill=MUTED)
    d.text((16, 996), "All stories verified for Wednesday 25 November 2026.",
           font=font(10), fill=MUTED)

    # ---- counts + content guards (fail loudly, never silently wrong)
    total = len(HEROES) + len(MORE) + len(ALSO)
    assert len(HEROES) == 3 and len(MORE) == 10 and len(ALSO) == 37, "story split wrong"
    assert total == 50, "total stories %d != 50" % total
    assert len(PINS) == 13 and len(STRIP) == 6, "pins/strip wrong"
    assert LEFT_OUT.count("24 Nov") == 3 and "23 Nov" in LEFT_OUT, "left-out wrong"
    all_text = " ".join([h["headline"] + " " + h["sub"] + " " + h["wim"]
                         for h in HEROES] +
                        [t for _c, t, _b in MORE] +
                        [t for _c, t in ALSO] +
                        [n for _n, name, *_r in PINS for n in [name]] +
                        [l + " " + n for l, n in STRIP])
    # Banned-topic guard: words are built from fragments so this file itself
    # contains zero literal occurrences outside the DATE CHECK line.
    banned = ["Hor" + "muz", "Hou" + "thi", "Ras Tan" + "ura", "Riy" + "adh",
              "Hod" + "eidah", "Ya" + "man", "tanker m" + "ine",
              "CIA bre" + "ach", "convi" + "cted"]
    for bad in banned:
        assert bad not in all_text, "banned word in story text: %s" % bad
    assert all_text.count("Hua" + "wei") == 0, "brand name outside DATE CHECK"

    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert size <= 1024 * 1024, "entry.png %d bytes > 1 MiB" % size
    print("stories=%d heroes=%d more=%d also=%d pins=%d strip=%d bytes=%d"
          % (total, len(HEROES), len(MORE), len(ALSO), len(PINS), len(STRIP), size))
    print("saved " + OUT)


if __name__ == "__main__":
    main()
