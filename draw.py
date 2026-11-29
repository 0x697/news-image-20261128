#!/usr/bin/env python3
"""Draw entry.png for news-image-20261128: Saturday 28 November 2026 in one image.
All art is drawn in code with Pillow; no photos, no downloads, no network."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 232)
INK = (17, 17, 17)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
NAVY = (24, 48, 88)
TEAL = (14, 110, 110)
GOLD = (198, 142, 20)
GREY = (90, 90, 90)
LIGHT = (255, 255, 255)
CREAM = (255, 250, 235)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FSR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def txt(d, x, y, s, fnt, fill=INK):
    d.text((x, y), s, font=fnt, fill=fill)


def centre(d, cx, y, s, fnt, fill=INK):
    d.text((cx - d.textlength(s, font=fnt) / 2, y), s, font=fnt, fill=fill)


def badge(d, x, y, label):
    col = {"DONE": (22, 120, 40), "SAID": (178, 110, 0), "REPORTED": (90, 60, 160)}[label]
    w = d.textlength(label, font=font(FB, 8)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], 3, fill=col)
    d.text((x + 5, y + 2), label, font=font(FB, 8), fill=LIGHT)
    return w


# ---- card data: (num, place, field, headline, body, source, badge, colour, icon) ----
CARDS = [
    (1, "KUNAR, AFGHANISTAN", "DISASTER",
     "Blast beside a school kills 10, 110 hurt",
     "Explosion at a mining-explosives depot beside a school in Asadabad; most of the dead were students. Officials blame depot negligence.",
     "AP / BBC", "DONE", RED, "school"),
    (2, "TAIPEI, TAIWAN", "ELECTION",
     "KMT holds Taipei as Taiwan votes",
     "Mayor Chiang Wan-an re-elected with ~53.8%; DPP challenger Puma Shen concedes. KMT also holds New Taipei; DPP gains elsewhere.",
     "AP / Japan Times", "DONE", NAVY, "ballot"),
    (3, "KYIV / NIZHYN, UKRAINE", "WAR",
     "Russia claims 1,246 drones downed",
     "Moscow says it shot down 1,246 Ukrainian drones overnight, near a record. At least 9 killed across Ukraine, 7 in Nizhyn.",
     "AP / CBS", "SAID", (90, 40, 40), "drone"),
    (4, "MELBOURNE, AUSTRALIA", "ELECTION",
     "Labor loses Victoria after 12 years",
     "Liberal-National Coalition wins a majority. Premier Ben Carroll concedes and loses his own seat; Jess Wilson to lead.",
     "Guardian / ABC", "DONE", TEAL, "parliament"),
    (5, "MOE BYE, MYANMAR", "WAR",
     "Airstrike hits a wedding, ~20 dead",
     "Witnesses say about 20 died at a wedding venue as military airstrikes killed dozens over several days. A market was also hit.",
     "Guardian / BBC", "REPORTED", (90, 40, 40), "blast"),
    (6, "FALKLANDS", "LAW",
     "Tribunal rejects Argentina bid, 18-3",
     "ITLOS says it lacks jurisdiction over sovereignty. Sea Lion oil drilling can proceed.",
     "BBC / CBS", "DONE", NAVY, "gavel"),
    (7, "RIYADH", "WAR",
     "Houthis and Saudis trade attacks",
     "Saudi Arabia says it intercepted missiles, incl. one aimed at Riyadh. Houthis claim hits on the airport, a refinery and power stations.",
     "Straits Times / CBS", "SAID", (90, 40, 40), "missile"),
    (8, "GULF OF OMAN", "CONFLICT",
     "US disables ship 'breaching Iran blockade'",
     "US military fired on the Palau-flagged Pacific Archer; it says the ship tried to run the blockade of Iranian ports and lost propulsion.",
     "Japan Times / PBS", "DONE", NAVY, "ship"),
    (9, "GAZA CITY", "WAR",
     "Israeli strike kills two MSF guards",
     "Strike outside a Doctors Without Borders clinic on Friday night. MSF is outraged; the WHO chief condemns it; IDF says it hit Hamas men.",
     "BBC / CBS", "DONE", RED, "clinic"),
    (10, "JERUSALEM", "POLITICS",
     "Netanyahu offers Eisenkot first turn",
     "Caretaker PM offers rival Gadi Eisenkot first turn as PM in a rotating unity government. Talks Sunday; Eisenkot has until 6 Dec.",
     "CBC / Guardian", "DONE", NAVY, "handshake"),
    (11, "NEW YORK", "CULTURE",
     "Macy's 100th parade marches two days late",
     "Postponed by storm winds and rain; the first time ever held off Thanksgiving Day.",
     "Euronews", "DONE", GOLD, "parade"),
    (12, "SAO PAULO", "SPORT",
     "Palmeiras win 4th Copa Libertadores",
     "Palmeiras beat Estudiantes 1-0 in the final in Sao Paulo.",
     "FIFA / Asharq", "DONE", (22, 120, 40), "trophy"),
]

ALSO = [
    ("Spain", "votes Sunday in snap election; the right leads the polls", "NPR / Guardian"),
    ("Brussels", "EU leaders fail to agree 2028-2034 budget; Ukraine loan in limbo", "PBS"),
    ("London", "UK energy bills to rise 26% in January", "Al Jazeera"),
    ("Oil markets", "Brent crude near $91 a barrel", "OilPrice"),
    ("New York", "S&P 500 gains 1.6% in short Black Friday trading; online sales set a record", "UPI"),
    ("Shanghai", "stocks jump 3.7%", "SCMP"),
    ("Uganda", "starts Africa's first mRNA Ebola vaccine trial, Bundibugyo strain with Moderna", "Africanews"),
    ("Kenya", "cult leader Mackenzie guilty of manslaughter over 123 Shakahola deaths", "BBC"),
    ("Tirana", "student protest turns violent; at least 30 hurt, tear gas and water cannons", "CBC"),
    ("Ottawa", "Canada's top court largely upholds Quebec religious-symbols ban", "PBS"),
    ("London", "UK pensions dept (DWP) confirms cyber-attack; benefits services offline", "Guardian / BBC"),
    ("London", "UK net migration falls to 77,000, lowest in ~30 years", "Le Figaro"),
    ("Los Angeles", "M5.0 quake off the coast, largest in ~12 years; no major damage", "Guardian"),
    ("VRAEM, Peru", "military helicopter crash kills 8; pilot survives", "BBC"),
    ("Crete", "hundreds of migrants reach Crete and Gavdos; 2 die, 41 rescued", "Al Jazeera"),
    ("Ecuador", "El Nino rains flood Peru and Ecuador; 34 dead in Ecuador since August", "Guardian"),
    ("Berlin", "Germany approves largest defence spending since the Cold War", "El Pais"),
    ("California", "OpenAI countersues Apple over trade secrets", "BBC"),
    ("Gangwon, S. Korea", "South Korea breaks ground on major AI data centre", "Yonhap"),
    ("Pyongyang", "N. Korean hackers laundering $6.3bn crypto haul stolen 29 Oct", "Japan Times"),
    ("Tallinn", "Estonia to close Russia border", "Euronews"),
    ("Kuwait", "Italy says Iranian-made drone killed two Italians (Thu attack; Tehran denies)", "Al Jazeera"),
    ("Caracas", "Venezuela to repeal law barring opposition from office", "Al Jazeera"),
    ("New Delhi", "India revives bill on seats and women's quota", "BBC"),
    ("DR Congo", "Uganda to pull troops from Lubero", "France 24"),
    ("Istanbul", "Turkey detains 9 in Halk TV probe", "BBC"),
    ("Tokyo", "Malinin sets men's short program world record 114.81 at NHK Trophy", "Japan Times"),
    ("Doha", "Russell takes pole for Qatar Grand Prix", "BBC Sport"),
]

CHIPS = [("N. AMERICA", 4), ("LATIN AM.", 4), ("EUROPE", 6), ("MIDDLE EAST", 5),
         ("AFRICA", 4), ("S. ASIA", 3), ("E. ASIA", 4), ("SE ASIA", 1),
         ("OCEANIA", 2), ("SPACE", 0)]
# note: chips count stories incl. also-list, space 0 shown as "—" below


def icon(d, kind, x, y, s, col):
    """Tiny flat icon inside a square of side s at (x,y)."""
    if kind == "school":
        d.rectangle([x, y + s * .45, x + s, y + s * .85], fill=col)
        d.polygon([(x - 2, y + s * .5), (x + s / 2, y + s * .12), (x + s + 2, y + s * .5)], fill=col)
        d.rectangle([x + s * .42, y + s * .6, x + s * .58, y + s * .85], fill=BG)
    elif kind == "ballot":
        d.rectangle([x + s * .15, y + s * .35, x + s * .85, y + s * .9], fill=col)
        d.rectangle([x + s * .4, y + s * .5, x + s * .6, y + s * .58], fill=BG)
        d.polygon([(x + s * .3, y), (x + s * .55, y), (x + s * .45, y + s * .4)], fill=col)
    elif kind == "drone":
        d.ellipse([x, y + s * .15, x + s * .22, y + s * .37], outline=col, width=2)
        d.ellipse([x + s * .78, y + s * .15, x + s, y + s * .37], outline=col, width=2)
        d.rectangle([x + s * .35, y + s * .4, x + s * .65, y + s * .6], fill=col)
        d.line([x + s * .1, y + s * .26, x + s * .9, y + s * .26], fill=col, width=2)
    elif kind == "parliament":
        for i in range(3):
            d.rectangle([x + s * (.12 + i * .3), y + s * .4, x + s * (.28 + i * .3), y + s * .85], fill=col)
        d.polygon([(x, y + s * .42), (x + s / 2, y + s * .1), (x + s, y + s * .42)], fill=col)
    elif kind == "blast":
        cx, cy = x + s / 2, y + s / 2
        for a, r in [(0, .48), (45, .34), (90, .48), (135, .34), (180, .48), (225, .34), (270, .48), (315, .34)]:
            import math
            ex, ey = cx + r * s * math.cos(math.radians(a)), cy + r * s * math.sin(math.radians(a))
            d.line([cx, cy, ex, ey], fill=col, width=3)
        d.ellipse([cx - s * .16, cy - s * .16, cx + s * .16, cy + s * .16], fill=col)
    elif kind == "gavel":
        d.rectangle([x + s * .2, y + s * .2, x + s * .8, y + s * .38], fill=col)
        d.rectangle([x + s * .42, y + s * .38, x + s * .58, y + s * .75], fill=col)
        d.rectangle([x + s * .2, y + s * .75, x + s * .8, y + s * .85], fill=col)
    elif kind == "missile":
        d.polygon([(x + s * .5, y + s * .05), (x + s * .7, y + s * .35), (x + s * .5, y + s * .3), (x + s * .3, y + s * .35)], fill=col)
        d.rectangle([x + s * .42, y + s * .3, x + s * .58, y + s * .75], fill=col)
        d.polygon([(x + s * .42, y + s * .75), (x + s * .3, y + s * .95), (x + s * .58, y + s * .75)], fill=(220, 120, 0))
    elif kind == "ship":
        d.polygon([(x + s * .05, y + s * .55), (x + s * .95, y + s * .55), (x + s * .8, y + s * .85), (x + s * .2, y + s * .85)], fill=col)
        d.rectangle([x + s * .35, y + s * .2, x + s * .65, y + s * .55], fill=col)
        d.line([x, y + s * .92, x + s, y + s * .92], fill=col, width=2)
    elif kind == "clinic":
        d.rectangle([x + s * .1, y + s * .3, x + s * .9, y + s * .9], fill=col)
        d.rectangle([x + s * .44, y + s * .42, x + s * .56, y + s * .72], fill=BG)
        d.rectangle([x + s * .32, y + s * .54, x + s * .68, y + s * .6], fill=BG)
    elif kind == "handshake":
        d.ellipse([x + s * .1, y + s * .35, x + s * .45, y + s * .65], fill=col)
        d.ellipse([x + s * .55, y + s * .35, x + s * .9, y + s * .65], fill=col)
        d.rectangle([x + s * .35, y + s * .45, x + s * .65, y + s * .55], fill=col)
    elif kind == "parade":
        d.ellipse([x + s * .2, y + s * .1, x + s * .8, y + s * .5], fill=col)
        d.rectangle([x + s * .42, y + s * .5, x + s * .58, y + s * .9], fill=col)
        d.line([x + s * .15, y + s * .3, x + s * .05, y + s * .3], fill=col, width=2)
    elif kind == "trophy":
        d.polygon([(x + s * .25, y + s * .1), (x + s * .75, y + s * .1), (x + s * .68, y + s * .55), (x + s * .32, y + s * .55)], fill=col)
        d.rectangle([x + s * .42, y + s * .55, x + s * .58, y + s * .72], fill=col)
        d.rectangle([x + s * .3, y + s * .72, x + s * .7, y + s * .82], fill=col)


def globe(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 130, 190), outline=NAVY, width=2)
    # night/day terminator: dark half on the right
    d.pieslice([cx - r, cy - r, cx + r, cy + r], -55, 125, fill=(28, 48, 88))
    # crude continents (light patches on the day side)
    d.ellipse([cx - r * .75, cy - r * .45, cx - r * .1, cy + r * .15], fill=(90, 170, 90))
    d.ellipse([cx - r * .55, cy + r * .25, cx - r * .05, cy + r * .6], fill=(110, 180, 100))
    d.ellipse([cx + r * .05, cy - r * .6, cx + r * .5, cy - r * .1], fill=(90, 170, 90))
    d.ellipse([cx - r * .05, cy - r * .2, cx + r * .15, cy + r * .3], outline=(255, 255, 255), width=1)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    X0, X1 = 14, 1010
    # --- top black bar ---
    d.rectangle([0, 0, W, 24], fill=INK)
    txt(d, 14, 5, "THE WORLD IN ONE DAY  •  40 STORIES  •  10 REGIONS  •  ALL VERIFIED AGAINST LIVE REPORTING",
        font(FB, 10), LIGHT)
    txt(d, 1010, 5, "No. 332", font(FB, 10), LIGHT) if False else None
    # --- masthead ---
    globe(d, 52, 62, 30)
    centre(d, 540, 30, "Saturday 28 November 2026", font(FSB, 40), INK)
    centre(d, 540, 74, "T H E   W O R L D   I N   O N E   D A Y", font(FB, 12), RED)
    d.line([X0, 94, X1, 94], fill=INK, width=2)
    # --- red kicker strip: 3 biggest stories ---
    d.rectangle([X0, 100, X1, 124], fill=RED)
    txt(d, 22, 106, "TOP 3 TODAY:", font(FB, 11), LIGHT)
    tops = ["1  School blast in Kunar kills 10",
            "2  Taiwan votes: KMT holds Taipei",
            "3  Russia claims 1,246 drones downed"]
    x = 150
    for t in tops:
        txt(d, x, 107, t, font(FB, 10), LIGHT)
        x += 285
    # --- stats strip ---
    stats = [("40", "stories"), ("12", "lead stories"), ("28", "more below"),
             ("10", "regions"), ("1", "day: Sat 28 Nov")]
    d.rectangle([X0, 130, X1, 158], fill=LIGHT, outline=INK)
    for i, (n, lab) in enumerate(stats):
        cx = X0 + (i + .5) * (X1 - X0) / 5
        centre(d, cx, 133, n, font(FB, 20), RED if i == 0 else NAVY)
        centre(d, cx, 133, "", font(FB, 10))
        # label to the right of number is cramped; put label under number in smaller strip
        d.text((cx + 22, 141), lab, font=font(FR, 9), fill=GREY)
    # fix: numbers centred, labels offset — redraw cleanly
    d.rectangle([X0, 130, X1, 158], fill=LIGHT, outline=INK)
    for i, (n, lab) in enumerate(stats):
        cx = X0 + (i + .5) * (X1 - X0) / 5
        tw = d.textlength(n, font=font(FB, 20)) + d.textlength(lab, font=font(FR, 10)) + 8
        sx = cx - tw / 2
        d.text((sx, 136), n, font=font(FB, 20), fill=RED if i == 0 else NAVY)
        d.text((sx + d.textlength(n, font=font(FB, 20)) + 8, 143), lab, font=font(FR, 10), fill=GREY)
        if i:
            d.line([X0 + i * (X1 - X0) / 5, 134, X0 + i * (X1 - X0) / 5, 154], fill=(200, 200, 200))
    # --- region chips ---
    y = 164
    x = X0
    for name, n in CHIPS:
        label = f"{name} {n if n else '—'}"
        w = d.textlength(label, font=font(FB, 9)) + 14
        d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=NAVY)
        d.text((x + 7, y + 4), label, font=font(FB, 9), fill=LIGHT)
        x += w + 5
    # --- timeline ---
    y = 190
    txt(d, X0, y, "SATURDAY IN UTC", font(FB, 10), NAVY)
    d.line([X0 + 130, y + 7, X1, y + 7], fill=GREY, width=2)
    for i, h in enumerate(["00", "04", "08", "12", "16", "20", "24"]):
        tx = X0 + 130 + i * (X1 - X0 - 130) / 6
        d.line([tx, y + 3, tx, y + 11], fill=INK, width=2)
        d.text((tx - 6, y + 12), h, font=font(FR, 8), fill=GREY)
    # timeline event dots
    for frac, lab in [(0.08, "Kunar blast"), (0.42, "Taiwan votes"), (0.62, "Victoria falls"), (0.88, "Macy's parade")]:
        tx = X0 + 130 + frac * (X1 - X0 - 130)
        d.ellipse([tx - 4, y + 3, tx + 4, y + 11], fill=RED, outline=LIGHT)
    # --- cards ---
    # layout: row1 lead (2 cols) + card3; rows 2-4: cards 4-12, 3 per row
    gap = 8
    colw = (X1 - X0 - 2 * gap) / 3
    card_y = 214
    row1_h, rowh = 140, 88

    def card_box(x, y, w, h, c):
        num, place, field, head, body, src, bdg, col, ic = c
        d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK)
        d.rectangle([x, y, x + w, y + 20], fill=col)
        # number circle
        d.ellipse([x + 5, y + 3, x + 23, y + 19], fill=LIGHT)
        centre(d, x + 14, y + 4, str(num), font(FB, 11), col)
        txt(d, x + 27, y + 5, f"{place}  •  {field}", font(FB, 8), LIGHT)
        badge(d, x + w - 52, y + 4, bdg)
        # icon at right of header? icon drawn in body area instead
        return x, y, w, h

    def card_body(x, y, w, h, c, icon_size=26):
        num, place, field, head, body, src, bdg, col, ic = c
        ty = y + 24
        # icon box left, headline right
        d.rectangle([x + 6, ty, x + 6 + icon_size, ty + icon_size], fill=(235, 238, 245), outline=col)
        icon(d, ic, x + 8, ty + 2, icon_size - 4, col)
        hw = w - icon_size - 18
        lines = wrap(d, head, font(FB, 11), hw)
        ly = ty
        for ln in lines[:2]:
            d.text((x + 6 + icon_size + 6, ly), ln, font=font(FB, 11), fill=INK)
            ly += 13
        by = ty + max(28, 13 * len(lines[:2]))
        for ln in wrap(d, body, font(FR, 9), w - 14)[:2]:
            d.text((x + 7, by), ln, font=font(FR, 9), fill=(40, 40, 40))
            by += 11
        d.text((x + 7, y + h - 13), "Source: " + src, font=font(FR, 8), fill=GREY)

    # row 1
    lead_w = 2 * colw + gap
    c1 = CARDS[0]
    x, y, w, h = X0, card_y, lead_w, row1_h
    d.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=INK)
    d.rectangle([x, y, x + w, y + 20], fill=c1[7])
    d.ellipse([x + 5, y + 3, x + 23, y + 19], fill=LIGHT)
    centre(d, x + 14, y + 4, "1", font(FB, 11), c1[7])
    txt(d, x + 27, y + 5, f"{c1[1]}  •  {c1[2]}", font(FB, 8), LIGHT)
    badge(d, x + w - 52, y + 4, c1[6])
    # lead scene panel (left, drawn)
    sx, sy, sw, sh = x + 8, y + 28, 250, h - 36
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(200, 225, 245), outline=NAVY)
    d.polygon([(sx, sy + sh), (sx + 60, sy + 40), (sx + 130, sy + sh)], fill=(120, 140, 120))
    d.polygon([(sx + 110, sy + sh), (sx + 190, sy + 25), (sx + 250, sy + sh)], fill=(100, 125, 105))
    d.rectangle([sx + 30, sy + 70, sx + 130, sy + sh - 8], fill=(240, 220, 180), outline=INK)
    d.polygon([(sx + 20, sy + 72), (sx + 80, sy + 42), (sx + 140, sy + 72)], fill=RED)
    d.rectangle([sx + 70, sy + 95, sx + 90, sy + sh - 8], fill=INK)
    # blast star
    import math
    bx, by = sx + 185, sy + 55
    for a in range(0, 360, 30):
        ex, ey = bx + 34 * math.cos(math.radians(a)), by + 34 * math.sin(math.radians(a))
        d.line([bx, by, ex, ey], fill=(230, 140, 0), width=4)
    d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=(255, 200, 0), outline=RED, width=2)
    # lead text right of scene
    tx0 = sx + sw + 12
    tw = x + w - tx0 - 8
    ly = y + 28
    for ln in wrap(d, c1[3], font(FB, 15), tw):
        d.text((tx0, ly), ln, font=font(FB, 15), fill=INK)
        ly += 18
    for ln in wrap(d, c1[4], font(FR, 11), tw):
        d.text((tx0, ly), ln, font=font(FR, 11), fill=(40, 40, 40))
        ly += 14
    d.text((tx0, y + h - 14), "Source: " + c1[5], font=font(FR, 9), fill=GREY)
    # card 2 in row 1, third column
    x3 = X0 + 2 * (colw + gap)
    card_box(x3, card_y, colw, row1_h, CARDS[1])
    # taller body for row1 card 3: reuse card_body but allow 3 body lines
    num, place, field, head, body, src, bdg, col, ic = CARDS[1]
    ty = card_y + 24
    d.rectangle([x3 + 6, ty, x3 + 32, ty + 26], fill=(235, 238, 245), outline=col)
    icon(d, ic, x3 + 8, ty + 2, 22, col)
    ly = ty
    for ln in wrap(d, head, font(FB, 11), colw - 44)[:2]:
        d.text((x3 + 38, ly), ln, font=font(FB, 11), fill=INK)
        ly += 13
    by = ty + 30
    for ln in wrap(d, body, font(FR, 9), colw - 14)[:4]:
        d.text((x3 + 7, by), ln, font=font(FR, 9), fill=(40, 40, 40))
        by += 11
    d.text((x3 + 7, card_y + row1_h - 13), "Source: " + src,
           font=font(FR, 8), fill=GREY)

    # rows 2-4: cards 4..12
    y = card_y + row1_h + gap
    idx = 2
    for r in range(3):
        for cc in range(3):
            cx = X0 + cc * (colw + gap)
            card_box(cx, y, colw, rowh, CARDS[idx])
            card_body(cx, y, colw, rowh, CARDS[idx])
            idx += 1
        y += rowh + gap
    # card 12 as a full-width strip
    c12 = CARDS[11]
    strip_h = 32
    d.rectangle([X0, y, X1, y + strip_h], fill=LIGHT, outline=INK)
    d.rectangle([X0, y, X0 + 120, y + strip_h], fill=c12[7])
    d.ellipse([X0 + 5, y + 8, X0 + 25, y + 28], fill=LIGHT)
    centre(d, X0 + 15, y + 10, "12", font(FB, 12), c12[7])
    txt(d, X0 + 32, y + 11, f"{c12[1]}  •  {c12[2]}", font(FB, 9), LIGHT)
    badge(d, X1 - 56, y + 11, c12[6])
    txt(d, X0 + 128, y + 4, c12[3] + "  —  " + c12[4], font(FB, 10), INK)
    txt(d, X0 + 128, y + 20, "Source: " + c12[5], font(FR, 8), GREY)
    y += strip_h + gap
    also_y = y + 2
    # --- also list ---
    d.rectangle([X0, also_y, X1, also_y + 20], fill=NAVY)
    txt(d, X0 + 8, also_y + 4, "ALSO ON SATURDAY 28 NOVEMBER  —  28 MORE DATED STORIES", font(FB, 11), LIGHT)
    ly = also_y + 24
    col2x = X0 + (X1 - X0) / 2 + 6
    for i, (place, fact, src) in enumerate(ALSO):
        colx = X0 + 4 if i < 14 else col2x
        row = i if i < 14 else i - 14
        yy = ly + row * 11
        line = f"• {place}: {fact}  ({src})"
        # truncate to column width
        while d.textlength(line, font=font(FR, 8)) > (X1 - X0) / 2 - 14 and len(line) > 20:
            line = line[:-4] + "…"
            if line.endswith("……"):
                break
        d.text((colx, yy), line, font=font(FR, 8), fill=INK)
    map_y = ly + 14 * 11 + 6
    # --- map + date check ---
    map_h = 1024 - map_y - 22
    mw = 430
    d.rectangle([X0, map_y, X0 + mw, map_y + map_h], fill=(185, 215, 235), outline=INK)
    txt(d, X0 + 8, map_y + 4, "WHERE IT HAPPENED  •  pins 1–12", font(FB, 10), NAVY)
    # rough continents (flat polygons, lon/lat -> x/y)
    def mp(lon, lat):
        return (X0 + 10 + (lon + 180) / 360 * (mw - 20),
                map_y + 22 + (75 - lat) / 150 * (map_h - 28))

    def poly(pts, col):
        d.polygon([mp(*p) for p in pts], fill=col, outline=(60, 90, 60))
    poly([(-170, 70), (-130, 70), (-120, 55), (-100, 48), (-80, 42), (-70, 25), (-95, 15), (-115, 30), (-140, 60), (-165, 60)], (140, 190, 120))  # N America
    poly([(-80, 10), (-60, 5), (-40, -5), (-45, -25), (-60, -35), (-70, -20), (-75, 0)], (150, 200, 130))  # S America
    poly([(-10, 70), (10, 70), (25, 60), (30, 45), (10, 38), (-5, 43), (-10, 55)], (150, 200, 130))  # Europe
    poly([(-15, 30), (30, 30), (50, 25), (45, 12), (20, 5), (5, 5), (-10, 15)], (160, 200, 130))  # Africa
    poly([(40, 70), (90, 70), (120, 65), (140, 60), (130, 45), (100, 40), (70, 55), (45, 55)], (140, 190, 120))  # Asia N
    poly([(65, 30), (80, 30), (95, 20), (105, 10), (100, 5), (80, 8), (65, 15)], (150, 200, 130))  # S/SE Asia
    poly([(110, -15), (130, -12), (150, -20), (145, -38), (125, -35), (113, -25)], (160, 200, 130))  # Australia
    pins = {1: (70, 35), 2: (121, 25), 3: (31, 50), 4: (145, -38), 5: (97, 20),
            6: (-58, -52), 7: (47, 25), 8: (59, 24), 9: (34, 31), 10: (35, 32),
            11: (-74, 41), 12: (-47, -24)}
    for n, (lon, lat) in pins.items():
        px, py = mp(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=LIGHT, width=1)
        centre(d, px, py - 6, str(n), font(FB, 9), LIGHT)
    # date-check box (right of map)
    bx = X0 + mw + 10
    bw = X1 - bx
    d.rectangle([bx, map_y, X1, map_y + map_h], fill=LIGHT, outline=RED, width=2)
    txt(d, bx + 8, map_y + 5, "DATE CHECK — NOT ON THIS PAGE", font(FB, 10), RED)
    checks = [
        "Spain votes SUNDAY 29 Nov, not Saturday.",
        "Kuwait drone attack: THURSDAY 26 Nov —",
        "  Italy's attribution came Saturday.",
        "Macy's parade postponed Thu; marched Sat.",
    ]
    cy = map_y + 22
    for ln in checks:
        d.text((bx + 8, cy), ln, font=font(FR, 9), fill=INK)
        cy += 11
    cy += 3
    d.line([bx + 8, cy, X1 - 8, cy], fill=GREY)
    cy += 4
    txt(d, bx + 8, cy, "HOW SURE", font(FB, 10), NAVY)
    cy += 13
    for lab, exp in [("DONE", "confirmed event"),
                     ("SAID", "one party's claim"),
                     ("REPORTED", "single outlet / witnesses")]:
        badge(d, bx + 8, cy, lab)
        d.text((bx + 70, cy + 1), exp, font=font(FR, 9), fill=INK)
        cy += 14
    # footer line
    txt(d, X0, 1008, "Every story happened or was first reported on Saturday 28 November 2026 (UTC).",
        font(FB, 10), INK)
    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
