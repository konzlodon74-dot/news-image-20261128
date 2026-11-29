#!/usr/bin/env python3
"""Draw Saturday 28 Nov 2026 world news poster (1024x1024) with PIL."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
PAPER = (251, 248, 241)
INK = (18, 18, 18)
GRAY = (92, 92, 92)
FD = "/usr/share/fonts/truetype/dejavu/"
BOLD = "DejaVuSans-Bold.ttf"
REG = "DejaVuSans.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


canvas = Image.new("RGB", (SIDE, SIDE), PAPER)
pen = ImageDraw.Draw(canvas)

PALETTE = {
    "ASIA": (196, 108, 18),
    "EUROPE": (28, 78, 158),
    "MIDDLE EAST": (176, 32, 32),
    "AMERICAS": (18, 128, 78),
    "OCEANIA": (118, 58, 158),
    "AFRICA": (150, 90, 20),
    "GLOBAL": (58, 58, 58),
}
CHIP = {"OFFICIAL": (18, 128, 78), "CONFIRMED": (28, 78, 158), "REPORTED": (188, 128, 18)}


def wrap_lines(text, fnt, max_w):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if pen.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def put(x, y, s, fnt, fill=INK, anchor=None):
    pen.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


# masthead
pen.rectangle([0, 0, SIDE, 96], fill=INK)
put(SIDE // 2, 10, "SATURDAY, 28 NOVEMBER 2026", font(SERIFB, 44), (255, 255, 255), "ma")
put(SIDE // 2, 62, "32 VERIFIED STORIES FROM ONE SATURDAY  \u2022  EVERY TIME ZONE, ONE PAGE", font(BOLD, 15), (255, 205, 80), "ma")

# UTC timeline
ty = 100
pen.rectangle([0, ty, SIDE, ty + 44], fill=(236, 231, 219))
pen.line([0, ty + 44, SIDE, ty + 44], fill=INK, width=2)
put(12, ty + 4, "SATURDAY IN UTC \u2192", font(BOLD, 12), GRAY)
stops = [
    ("05:30", "Kunar blast\n10am local"),
    ("06:30", "Pirates board\nMarsa Virgo"),
    ("12:11", "ITLOS 18-3\nHamburg"),
    ("13:15", "Kamchatka\nM6.7 quake"),
    ("evening", "Taipei count\nVictoria called"),
    ("late", "Netanyahu\nrotation offer"),
]
tx = 120
for when, label in stops:
    pen.ellipse([tx, ty + 8, tx + 10, ty + 18], fill=(176, 32, 32))
    put(tx + 14, ty + 3, when, font(BOLD, 11))
    for i, ln in enumerate(label.split("\n")):
        put(tx + 14, ty + 17 + i * 11, ln, font(REG, 9), GRAY)
    tx += 150

# day in numbers
ny = 148
pen.rectangle([0, ny, SIDE, ny + 58], fill=(255, 255, 255))
pen.line([0, ny + 58, SIDE, ny + 58], fill=INK, width=2)
figures = [
    ("10 / 110", "Kunar dead /\ninjured"),
    ("1,246", "drones Russia\nclaims downed"),
    ("18-3", "ITLOS vote\nFalklands oil"),
    ("M6.7", "Kamchatka\n188 km deep"),
    ("7,297.49", "S&P 500\n+1.60% Fri"),
    ("4-0", "Brentford at\nOld Trafford"),
]
nx = 14
for big, lab in figures:
    put(nx, ny + 4, big, font(BOLD, 22), (176, 32, 32))
    for i, ln in enumerate(lab.split("\n")):
        put(nx, ny + 30 + i * 11, ln, font(REG, 9), GRAY)
    nx += 168
    if nx < SIDE - 10:
        pen.line([nx - 8, ny + 6, nx - 8, ny + 52], fill=(220, 215, 200), width=1)

CARDS = [
    (1, "ASIA", "OFFICIAL", "10 killed", "Mining explosives depot blasts beside Kunar school",
     "10 dead, 110 hurt, mostly children, at Asadabad 10am. Taliban interior ministry blames negligence at mining depot.", "AP / Reuters"),
    (2, "ASIA", "CONFIRMED", "~21 killed", "Myanmar jets bomb wedding preparations in Moe Bye",
     "21 dead incl. 5 children, 40+ wounded at displaced couple's wedding venue. Second mass-casualty strike in 3 days.", "AFP"),
    (3, "EUROPE", "REPORTED", "1,246", "Russia claims near-record drone kills; 9-10 dead in Ukraine",
     "Moscow says 1,246 Ukrainian drones downed overnight. Kyiv: 141 of 162 Russian drones stopped; 7 died in Nizhyn.", "AP / Reuters"),
    (4, "ASIA", "OFFICIAL", "53.8%", "Taiwan local vote: KMT holds Taipei, DPP gains ground",
     "Chiang Wan-an beats Puma Shen 53.8% to 45.6%. DPP wins 9+ localities, retakes Taichung; 33 Chinese warplanes circled Friday.", "Reuters / AP"),
    (5, "OCEANIA", "OFFICIAL", "49 / 88", "Victoria ejects Labor after 12 years in landslide",
     "Coalition wins 49+ of 88 seats; Labor crashes from 54 toward worst result. Jess Wilson to be first elected female premier.", "Reuters / ABC"),
    (6, "GLOBAL", "OFFICIAL", "18-3", "Sea tribunal rejects Argentina bid to halt Falklands oil",
     "ITLOS in Hamburg refuses interim halt to Sea Lion field (1.7bn barrels). Drilling not before Mar 2027, UK assures.", "UN / Reuters"),
    (7, "MIDDLE EAST", "CONFIRMED", "2nd", "Netanyahu offers to serve second behind Eisenkot",
     "PM proposes unity rotation with rival first. Eisenkot, tasked to form govt by 6 Dec, invites talks Sunday.", "Reuters / CNN"),
    (8, "AFRICA", "CONFIRMED", "123", "Kenya cult leader guilty over 123 more starvation deaths",
     "Mombasa court convicts Paul Mackenzie + 29 incl. wife of manslaughter. Already serving 200 years for 191 murders.", "AP / BBC"),
    (9, "AMERICAS", "CONFIRMED", "34 dead", "El Nino floods swamp Peru and Ecuador cities",
     "Waist-high water in Piura after 12h rain; 2,000 families hit. Ecuador: 34 dead, 47,000 affected since August.", "Al Jazeera / AP"),
    (10, "MIDDLE EAST", "OFFICIAL", "158", "US disables Pacific Archer in Iran blockade run",
     "CENTCOM: precision strike on stern in Gulf of Oman, crew unharmed. 6 ships disabled, 158 redirected since July.", "CENTCOM / AP"),
    (11, "GLOBAL", "CONFIRMED", "+2.31%", "Markets rebound: Nasdaq leads best week since Apr 2025",
     "S&P 7,297.49 +1.60%, Nasdaq 24,129.5 +2.31%, Nikkei 58,711 +2.11%. Brent $90.84 -3.98%, gold $3,668.5 +3.75%.", "Market data"),
    (12, "EUROPE", "CONFIRMED", "4-0", "Brentford rout Man Utd 4-0 in Pochettino home debut",
     "Wilson brace, Ajer, Schade. First Brentford win at Old Trafford since 1937; United 19th, 1 win in 12.", "Reuters"),
    (13, "ASIA", "OFFICIAL", "M6.7", "Deep M6.7 quake strikes Kamchatka, no tsunami threat",
     "13:15 UTC, 62 km NNW of Yelizovo, 188 km deep. USGS green alert; PHIVOLCS: no tsunami threat.", "USGS / EMSC"),
]


def glyph(cx, cy, n, col):
    if n in (1, 13):
        pen.polygon([(cx, cy - 9), (cx + 10, cy + 7), (cx - 10, cy + 7)], outline=col, width=2)
        pen.line([cx, cy + 7, cx, cy + 12], fill=col, width=2)
    elif n in (4, 5):
        pen.rectangle([cx - 9, cy - 8, cx + 9, cy + 10], outline=col, width=2)
        pen.line([cx - 9, cy - 2, cx + 9, cy - 2], fill=col, width=2)
    elif n in (3, 10):
        pen.polygon([(cx + 2, cy - 12), (cx - 6, cy + 2), (cx, cy + 2), (cx - 2, cy + 12), (cx + 7, cy - 2), (cx + 1, cy - 2)], fill=col)
    elif n in (6, 8):
        pen.line([cx, cy - 11, cx, cy + 8], fill=col, width=2)
        pen.line([cx - 9, cy - 7, cx + 9, cy - 7], fill=col, width=2)
        pen.polygon([(cx - 9, cy - 7), (cx - 13, cy + 1), (cx - 5, cy + 1)], outline=col)
        pen.polygon([(cx + 9, cy - 7), (cx + 5, cy + 1), (cx + 13, cy + 1)], outline=col)
    elif n == 9:
        pen.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=col, width=2)
        for a in range(12):
            px, py = cx + 7 * math.cos(a * 0.52), cy + 7 * math.sin(a * 0.52)
            pen.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5], fill=col)
    elif n == 11:
        pen.rectangle([cx - 9, cy - 6, cx + 9, cy + 10], outline=col, width=2)
        pen.line([cx - 4, cy + 2, cx - 1, cy + 6], fill=col, width=2)
        pen.line([cx - 1, cy + 6, cx + 5, cy - 3], fill=col, width=2)
    elif n == 12:
        pen.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=col, width=2)
        pen.polygon([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)], fill=col)
    else:
        pen.polygon([(cx, cy - 11), (cx + 9, cy - 5), (cx + 9, cy + 4), (cx, cy + 11), (cx - 9, cy + 4), (cx - 9, cy - 5)], outline=col, width=2)


def draw_card(x, y, w, h, c):
    n, reg, tag, big, head, summ, src = c
    col = PALETTE[reg]
    pen.rounded_rectangle([x, y, x + w, y + h], 8, fill=(255, 255, 255), outline=(200, 195, 180), width=1)
    pen.rectangle([x, y, x + w, y + 6], fill=col)
    pen.ellipse([x + 6, y + 10, x + 24, y + 28], fill=col)
    put(x + 15, y + 19, str(n), font(BOLD, 11), (255, 255, 255), "mm")
    glyph(x + 42, y + 20, n, col)
    put(x + 58, y + 10, big, font(BOLD, 19), col)
    tw = pen.textlength(tag, font=font(BOLD, 8)) + 10
    pen.rounded_rectangle([x + w - tw - 6, y + 10, x + w - 6, y + 24], 6, fill=CHIP[tag])
    put(x + w - tw / 2 - 6, y + 17, tag, font(BOLD, 8), (255, 255, 255), "mm")
    yy = y + 34
    for ln in wrap_lines(head, font(BOLD, 12), w - 14)[:2]:
        put(x + 7, yy, ln, font(BOLD, 12))
        yy += 14
    for ln in wrap_lines(summ, font(REG, 9.5), w - 14)[:3]:
        put(x + 7, yy, ln, font(REG, 9.5), (55, 55, 55))
        yy += 12
    put(x + 7, y + h - 14, f"{reg}  \u2022  {src}", font(BOLD, 8), GRAY)


gy = 212
draw_card(8, gy, 1008, 76, CARDS[0])
cw, ch, gap = 330, 96, 6
for i, c in enumerate(CARDS[1:]):
    r, cc = divmod(i, 3)
    draw_card(8 + cc * (cw + gap), gy + 84 + r * (ch + gap), cw, ch, c)

# map
my = gy + 84 + 4 * (ch + gap) + 2
mh = 92
pen.rectangle([8, my, 1016, my + mh], fill=(235, 240, 245), outline=(200, 195, 180))
put(16, my + 6, "WHERE SATURDAY HAPPENED \u2014 pins match card numbers", font(BOLD, 12))
mx0, my0 = 16, my + 24
blobs = [(30, 8, 150, 34), (70, 40, 120, 64), (200, 6, 330, 30), (230, 34, 300, 62),
         (330, 6, 560, 34), (430, 38, 540, 60), (545, 46, 630, 66)]
for (a, b, c2, e) in blobs:
    pen.rounded_rectangle([mx0 + a, my0 + b, mx0 + c2, my0 + e], 10, fill=(195, 215, 190), outline=(150, 175, 150))
pins = {1: (450, 22), 2: (520, 30), 3: (330, 14), 4: (560, 24), 5: (600, 54), 6: (120, 56),
        7: (352, 26), 8: (272, 46), 9: (95, 44), 10: (385, 30), 11: (80, 18), 12: (255, 14), 13: (585, 10)}
for n, (px, py) in pins.items():
    col = PALETTE[CARDS[n - 1][1]]
    pen.ellipse([mx0 + px - 8, my0 + py - 8, mx0 + px + 8, my0 + py + 8], fill=col, outline=(255, 255, 255), width=1)
    put(mx0 + px, my0 + py, str(n), font(BOLD, 8), (255, 255, 255), "mm")
counts = {}
for c in CARDS:
    counts[c[1]] = counts.get(c[1], 0) + 1
cx = 672
put(cx, my + 24, "CARDS BY REGION", font(BOLD, 11), GRAY)
regs = [(r, c) for r, c in PALETTE.items() if counts.get(r)]
for i, (reg, col) in enumerate(regs):
    cc, rr = divmod(i, 3)
    x = cx + cc * 172
    yy = my + 40 + rr * 20
    pen.rounded_rectangle([x, yy, x + 164, yy + 17], 8, fill=col)
    put(x + 8, yy + 3, f"{reg} \u00d7 {counts[reg]}", font(BOLD, 8.5), (255, 255, 255))
put(cx, my + 40 + 3 * 20 + 2, "+ 19 briefs below, all regions", font(REG, 8.5), GRAY)

# briefs
ay = my + mh + 8
put(10, ay, "ALSO ON SATURDAY \u2014 19 MORE VERIFIED BRIEFS", font(BOLD, 13))
pen.line([10, ay + 18, 1014, ay + 18], fill=INK, width=2)
briefs = [
    "Peru Mi-17 crash in VRAEM kills 8; pilot sole survivor (BBC/Reuters)",
    "Somali pirates seize UAE-owned Marsa Virgo, 19 crew in citadel (AP/AFP)",
    "S&P keeps France A+ but cuts outlook to negative (S&P)",
    "France Q3 recession deeper than first estimate (INSEE)",
    "Pentagon denies Cloud One Air Force cloud hack reports (Reuters)",
    "Israeli strike on MSF clinic in Gaza kills 2 guards (MSF/WHO)",
    "Saudi intercepts Houthi missile to Riyadh; strike kills 11 in Yemen",
    "Taiwan votes on nuclear-free homeland referendum same day (Reuters)",
    "Canary migrant boat: 8 dead, 6 evacuated by helicopter (rescue svc)",
    "Guinea-Bissau junta extends transition; vote set 26 Nov 2028",
    "Mali: JNIM jihadists blockade Tonka since Friday (France 24)",
    "Drone enters Latvian airspace; NATO jets scramble (Hindu)",
    "Putin presents new nuclear submarine (Hindu)",
    "Brands shift ~$254m orders from Bangladesh to India (Reuters)",
    "OpenAI countersues Apple over trade secrets (press)",
    "Nvidia Blackwell chips found on China-linked site; stock -2.6%",
    "Uganda starts Africa first mRNA Ebola trial in children (press)",
    "Qatar GP: Russell beats Antonelli to pole for Mercedes (BBC)",
    "UK DWP confirms cyber attack took pension systems offline (Reuters)",
]
colw = 500
for i, s in enumerate(briefs):
    cc, rr = divmod(i, 10)
    x = 10 + cc * (colw + 8)
    yy = ay + 22 + rr * 12
    put(x, yy, f"{14 + i}.", font(BOLD, 8.5), (176, 32, 32))
    put(x + 26, yy, s, font(REG, 8.5))

# footer
fy = ay + 22 + 10 * 12 + 6
pen.rectangle([0, fy, SIDE, SIDE], fill=INK)
put(12, fy + 5, "DATE CHECK \u2014 deliberately EXCLUDED (not 28 Nov):  Myanmar school strike, 29 dead (Thu 26 Nov) \u2022 Nizhyn strike itself (27 Nov) \u2022", font(BOLD, 10), (255, 205, 80))
put(12, fy + 19, "Mackenzie 200-year sentence (6 Nov) \u2022 ICJ Myanmar genocide ruling (week earlier) \u2022 Thanksgiving (26 Nov) \u2022 NZ election day (7 Nov)", font(REG, 10), (255, 255, 255))
put(12, fy + 34, "TAGS: OFFICIAL = authority's own statement/ruling  \u2022  CONFIRMED = multiple outlets / primary source  \u2022  REPORTED = single-source, attributed", font(REG, 9), (200, 200, 200))
put(12, fy + 47, "SOURCES: Reuters, AP, BBC, AFP, USGS, CENTCOM, ITLOS/UN, S&P, INSEE  \u2022  All 32 stories first reported 28 Nov 2026 (local date)", font(REG, 9), (200, 200, 200))

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
canvas.save(out_path, optimize=True)
print(out_path, canvas.size, os.path.getsize(out_path), "bytes")
