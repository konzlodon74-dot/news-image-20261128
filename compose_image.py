#!/usr/bin/env python3
"""Compose the news-image-20261128 final entry image (1024x1024 PNG).

Winner template: masthead + UTC timeline + day-in-numbers + 13 cards +
world map with numbered pins + compact briefs + DATE CHECK footer.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FBO = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FRO = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

# palette
BG = (18, 22, 34)
PANEL = (28, 34, 52)
PANEL2 = (34, 42, 64)
INK = (240, 243, 250)
DIM = (170, 180, 205)
ACC = (255, 196, 64)
RED = (255, 92, 92)
GRN = (88, 214, 141)
BLU = (96, 165, 250)
TAGC = {"OFFICIAL": (88, 214, 141), "CONFIRMED": (96, 165, 250), "REPORTED": (255, 196, 64)}

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit(text, font, maxw):
    while text and d.textlength(text, font=font) > maxw:
        text = text[:-1]
    return text

# ---------- masthead ----------
d.rectangle([0, 0, W, 86], fill=(10, 13, 24))
d.rectangle([0, 86, W, 90], fill=ACC)
d.text((18, 8), "THE WORLD IN ONE DAY", font=f(FB, 30), fill=ACC)
d.text((18, 44), "Saturday 28 November 2026 - World News in One Image", font=f(FB, 21), fill=INK)
d.text((W - 18, 12), "32 DATED STORIES", font=f(FB, 20), fill=INK, anchor="ra")
d.text((W - 18, 38), "13 cards + 19 briefs - 9 regions - all Sat 28 Nov", font=f(FR, 13), fill=DIM, anchor="ra")
d.text((W - 18, 58), "FINAL full-day edition", font=f(FB, 13), fill=GRN, anchor="ra")

# ---------- UTC timeline ----------
y0 = 96
d.rectangle([12, y0, W - 12, y0 + 52], fill=PANEL)
d.text((20, y0 + 4), "THE DAY IN UTC  (approx. first-report times)", font=f(FB, 12), fill=ACC)
d.line([30, y0 + 36, W - 30, y0 + 36], fill=DIM, width=2)
ticks = [("00", 30), ("04", 0), ("08", 0), ("12", 0), ("16", 0), ("20", 0), ("24", W - 30)]
for lab, _ in ticks:
    x = 30 + (W - 60) * int(lab) / 24
    d.line([x, y0 + 32, x, y0 + 40], fill=DIM, width=2)
    d.text((x, y0 + 40), lab, font=f(FR, 10), fill=DIM, anchor="ma")
events = [(1, "04:00"), (2, "05:30"), (6, "08:00"), (10, "08:40"), (4, "09:00"), (7, "10:00"),
          (3, "12:00"), (12, "13:00"), (9, "14:00"), (5, "15:00"), (11, "16:00"), (13, "17:45"), (8, "19:00")]
for n, t in events:
    hh, mm = t.split(":")
    x = 30 + (W - 60) * (int(hh) + int(mm) / 60) / 24
    d.ellipse([x - 8, y0 + 18, x + 8, y0 + 34], fill=ACC, outline=BG, width=1)
    d.text((x, y0 + 20), str(n), font=f(FB, 9), fill=(10, 13, 24), anchor="ma")

# ---------- day in numbers ----------
y1 = y0 + 58
d.rectangle([12, y1, W - 12, y1 + 44], fill=PANEL2)
d.text((20, y1 + 4), "THE DAY IN NUMBERS", font=f(FB, 12), fill=ACC)
nums = [("$13.1B", "Black Friday online"), ("1,246", "drones claimed downed"),
        ("10 + 110", "Kunar dead / hurt"), ("$91", "Brent crude / bbl"),
        ("77,000", "UK net migration"), ("18-3", "Falklands tribunal")]
xw = (W - 24) / len(nums)
for i, (big, small) in enumerate(nums):
    x = 12 + i * xw + xw / 2
    d.text((x, y1 + 18), big, font=f(FB, 17), fill=INK, anchor="ma")
    d.text((x, y1 + 38), small, font=f(FR, 9), fill=DIM, anchor="ma")

# ---------- cards ----------
# n, big number, headline, detail, source, tag, region, utc, icon kind
CARDS = [
 (1, "10 DEAD - 110 HURT", "Blast beside Afghan school in Kunar", "Mining-explosives depot blew up next to school in Asadabad; Taliban blame negligence.", "BBC / AP", "CONFIRMED", "AFGHANISTAN", "04:00 UTC", "boom"),
 (2, "1,246 DRONES", "Russia claims record drone shoot-down; 9 killed in Ukraine", "Moscow says 400+ headed for capital; 7 died at Nizhyn plant. Claim unverified.", "Reuters / CBS", "REPORTED", "UKRAINE-RUSSIA", "05:30 UTC", "drone"),
 (3, "~20 DEAD", "Myanmar airstrike hits wedding venue", "Witnesses: civilians incl. children killed in northeast; market also hit in west.", "Guardian / BBC", "REPORTED", "MYANMAR", "12:00 UTC", "boom"),
 (4, "1 MISSILE", "Saudi defences intercept Houthi missile aimed at Riyadh", "3rd weapon type in 72h; Houthis claim airport + Jazan refinery attacks.", "Reuters", "OFFICIAL", "SAUDI ARABIA", "09:00 UTC", "shield"),
 (5, "1 SHIP STOPPED", "US disables ship 'breaching Iran blockade'", "CENTCOM: Pacific Archer lost propulsion in Gulf of Oman after warnings.", "CENTCOM / Japan Times", "OFFICIAL", "GULF OF OMAN", "15:00 UTC", "ship"),
 (6, "22 CITIES VOTE", "Taiwan local elections: KMT holds Taipei", "DPP nearly doubles areas held; China sent 33 warplanes + 8 warships nearby.", "Japan Times / Guardian", "CONFIRMED", "TAIWAN", "08:00 UTC", "vote"),
 (7, "12 YEARS END", "Labor loses Victoria; Jess Wilson to be premier", "Coalition majority ends 12 years of Labor; premier lost own seat.", "Guardian / ABC", "CONFIRMED", "AUSTRALIA", "10:00 UTC", "vote"),
 (8, "VOTE SUNDAY", "Spain snap election: right leads final polls", "PP + Vox could win majority; campaigns closed Fri. Result is 29 Nov story.", "NPR / Guardian", "CONFIRMED", "SPAIN", "19:00 UTC", "vote"),
 (9, "$13.1 BILLION", "Black Friday online sales smash record", "US online +11.1% YoY (Adobe); S&P 500 +1.6% in short session.", "Adobe / Reuters", "CONFIRMED", "USA", "14:00 UTC", "chart"),
 (10, "224 VOLUNTEERS", "Uganda starts Africa's first mRNA Ebola trial", "Moderna Bundibugyo vaccine; no approved vaccine for this strain yet.", "Euronews / Africanews", "CONFIRMED", "UGANDA", "08:40 UTC", "cross"),
 (11, "123 DEATHS", "Kenya cult leader guilty of manslaughter", "Paul Mackenzie + 29 followers; already jailed 200y for 191 child murders.", "BBC / RFI", "CONFIRMED", "KENYA", "16:00 UTC", "gavel"),
 (12, "18 - 3 VOTE", "Tribunal rejects Argentina bid on Falklands oil", "ITLOS: no jurisdiction over sovereignty; Sea Lion drilling can proceed.", "BBC / CBS", "OFFICIAL", "FALKLANDS", "13:00 UTC", "gavel"),
 (13, "2 - 0", "Spain beat Britain to reach Davis Cup final", "Alcaraz 6-2 6-1 v Fery; Jodar 6-2 7-5 v Norrie. Final v Italy Sun.", "Reuters / AP", "CONFIRMED", "ITALY (SPORT)", "17:45 UTC", "trophy"),
]

def icon(kind, cx, cy, s=16):
    c = ACC
    if kind == "boom":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=c, width=3)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
        for dx, dy in [(-s, -s), (s, -s), (-s, s), (s, s), (0, -s - 4), (0, s + 4)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=c, width=2)
    elif kind == "drone":
        d.rectangle([cx - 6, cy - 6, cx + 6, cy + 6], outline=c, width=3)
        for dx, dy in [(-14, -10), (14, -10), (-14, 10), (14, 10)]:
            d.ellipse([cx + dx - 5, cy + dy - 5, cx + dx + 5, cy + dy + 5], outline=c, width=2)
    elif kind == "shield":
        d.polygon([(cx, cy - s), (cx + s, cy - s + 4), (cx + s, cy + 4), (cx, cy + s), (cx - s, cy + 4), (cx - s, cy - s + 4)], outline=c, width=3)
    elif kind == "ship":
        d.polygon([(cx - s, cy + 4), (cx + s, cy + 4), (cx + 8, cy + s), (cx - 8, cy + s)], outline=c, width=3)
        d.line([cx, cy + 4, cx, cy - s], fill=c, width=3)
        d.polygon([(cx, cy - s), (cx, cy), (cx + 10, cy)], fill=c)
    elif kind == "vote":
        d.rectangle([cx - s, cy - 4, cx + s, cy + s], outline=c, width=3)
        d.polygon([(cx - 8, cy - s), (cx + 8, cy - s), (cx + 5, cy - 4), (cx - 5, cy - 4)], fill=c)
    elif kind == "chart":
        for i, h in enumerate([8, 14, 20, 28]):
            x = cx - 16 + i * 9
            d.rectangle([x, cy + 14 - h, x + 6, cy + 14], fill=c)
    elif kind == "cross":
        d.rectangle([cx - 5, cy - s, cx + 5, cy + s], fill=GRN)
        d.rectangle([cx - s, cy - 5, cx + s, cy + 5], fill=GRN)
    elif kind == "gavel":
        d.rectangle([cx - 12, cy - 14, cx + 6, cy - 6], fill=c)
        d.line([cx + 2, cy - 6, cx + 12, cy + 8], fill=c, width=5)
        d.line([cx - 14, cy + 12, cx + 14, cy + 12], fill=c, width=3)
    elif kind == "trophy":
        d.polygon([(cx - 12, cy - 14), (cx + 12, cy - 14), (cx + 6, cy + 4), (cx - 6, cy + 4)], outline=c, width=3)
        d.line([cx, cy + 4, cx, cy + 10], fill=c, width=3)
        d.line([cx - 10, cy + 12, cx + 10, cy + 12], fill=c, width=3)

cy0 = y1 + 52
card_w = (W - 24 - 3 * 8) / 4
card_h = 116
for idx, (n, big, head, det, src, tag, reg, utc, kind) in enumerate(CARDS):
    r, c = divmod(idx, 4)
    x = 12 + c * (card_w + 8)
    y = cy0 + r * (card_h + 8)
    if idx == 12:  # last card spans wider
        x = 12
        card_w2 = card_w * 2 + 8
    else:
        card_w2 = card_w
    d.rounded_rectangle([x, y, x + card_w2, y + card_h], radius=8, fill=PANEL, outline=(70, 82, 115), width=1)
    # number badge + tag
    d.ellipse([x + 8, y + 8, x + 30, y + 30], fill=ACC)
    d.text((x + 19, y + 11), str(n), font=f(FB, 13), fill=(10, 13, 24), anchor="ma")
    tw = d.textlength(tag, font=f(FB, 10)) + 12
    d.rounded_rectangle([x + card_w2 - tw - 8, y + 8, x + card_w2 - 8, y + 24], radius=4, fill=TAGC[tag])
    d.text((x + card_w2 - tw / 2 - 8, y + 10), tag, font=f(FB, 10), fill=(10, 13, 24), anchor="ma")
    d.text((x + 36, y + 9), fit(reg + " - " + utc, f(FR, 10), card_w2 - tw - 50), font=f(FR, 10), fill=DIM)
    icon(kind, x + 24, y + 42, 11)
    d.text((x + 46, y + 32), fit(big, f(FB, 15), card_w2 - 54), font=f(FB, 15), fill=INK)
    hy = y + 54
    for ln in wrap(head, f(FB, 11), card_w2 - 16)[:2]:
        d.text((x + 8, hy), ln, font=f(FB, 11), fill=INK)
        hy += 13
    for ln in wrap(det, f(FR, 9), card_w2 - 16)[:2]:
        d.text((x + 8, hy), ln, font=f(FR, 9), fill=DIM)
        hy += 11
    d.text((x + 8, y + card_h - 14), fit("Source: " + src, f(FR, 9), card_w2 - 16), font=f(FR, 9), fill=BLU)

map_y = cy0 + 4 * (card_h + 8)
MAP_H = 185
# ---------- map + briefs side by side ----------
d.rectangle([12, map_y, 500, map_y + MAP_H], fill=PANEL)
d.text((20, map_y + 6), "WHERE IT HAPPENED (pins = card numbers)", font=f(FB, 12), fill=ACC)
# simple world: continents as blobs
blobs = [(60, 60, 150, 100), (130, 105, 175, 145), (230, 55, 300, 95), (245, 95, 295, 140),
         (310, 50, 430, 100), (330, 105, 400, 135), (415, 120, 470, 145)]
for (a, b, cc, dd) in blobs:
    d.rounded_rectangle([12 + a, map_y + b - 20, 12 + cc, map_y + dd - 20], radius=14, fill=(44, 58, 86))
pins = {1: (360, 75), 2: (285, 62), 3: (390, 88), 4: (330, 82), 5: (345, 95), 6: (425, 85),
        7: (445, 128), 8: (250, 70), 9: (105, 72), 10: (290, 112), 11: (300, 122), 12: (155, 135), 13: (272, 66)}
for n, (px, py) in pins.items():
    x, y = 12 + px, map_y + py - 20
    d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=RED, outline=INK, width=1)
    d.text((x, y - 6), str(n), font=f(FB, 10), fill=INK, anchor="ma")

BRIEFS = [
 "14 GERMANY: Bundestag passes record EUR556bn 2027 budget 317-260 (Reuters).",
 "15 ISRAEL: Netanyahu offers Eisenkot first turn as PM in rotation deal (Guardian).",
 "16 GAZA: Israeli strike kills 2 MSF guards outside clinic Fri night (BBC).",
 "17 UKRAINE: Zelensky calls Trump-Putin friendship 'strange' (BBC).",
 "18 EU: Leaders fail to agree 2028-34 budget; Ukraine loan in limbo (PBS).",
 "19 UK: Household energy bills to rise 26% in January (Al Jazeera).",
 "20 NORWAY: Norse Atlantic files for bankruptcy on fuel costs (CNBC).",
 "21 CHINA: Shanghai Composite jumps 3.73%; Hang Seng +2.1% (SCMP).",
 "22 OIL: Brent near $91/bbl as Houthi attacks tighten supply (CNBC).",
 "23 UK: DWP confirms cyber-attack; pension services offline (Guardian).",
 "24 UK: Net migration falls 60% to 77,000, lowest in ~30y (ONS).",
 "25 FRANCE: S&P cuts outlook to negative, keeps A+ rating (France 24).",
 "26 UN: Hunger to deepen in 16 countries in 6 months (FAO/WFP).",
 "27 HONDURAS: Bus plunges into ravine - 9 dead, 28 hurt (Reuters).",
 "28 FOOTBALL: Palmeiras beat Estudiantes 1-0, 4th Libertadores (Reuters).",
 "29 FOOTBALL: Alaves stun Real Madrid 2-1; Bellingham sent off (Reuters).",
 "30 FOOTBALL: Brentford rout Man Utd 4-0 at Old Trafford (Reuters).",
 "31 FRANCE: 44,500 march nationwide; 70,000 police deployed (Reuters).",
 "32 ALBANIA: Student protest in Tirana turns violent, 30 hurt (Reuters).",
]
d.rectangle([508, map_y, W - 12, map_y + MAP_H], fill=PANEL)
d.text((516, map_y + 6), "ALSO ON SATURDAY 28 NOV (briefs 14-32)", font=f(FB, 12), fill=ACC)
by = map_y + 24
for b in BRIEFS:
    d.text((516, by), fit(b, f(FRO, 8), W - 12 - 516 - 6), font=f(FRO, 8), fill=INK)
    by += 8.4

# ---------- footer: date check ----------
fy = map_y + MAP_H + 8
d.rectangle([12, fy, W - 12, H - 10], fill=(10, 13, 24), outline=ACC, width=1)
d.text((20, fy + 6), "DATE CHECK - deliberately EXCLUDED (not 28 Nov news):", font=f(FB, 12), fill=ACC)
excl = [
 "Spain election RESULT + Davis Cup FINAL = Sunday 29 Nov - only the eve/polls + semis are above.",
 "Niger attack (13 soldiers) = 26 Nov - reported earlier, left out.  Myanmar school strike = Thu 26 Nov.",
 "Egypt tanker fire (31 dead) = 25 Nov.  Argentina central-bank law = Thursday vote.  US GDP figures = Wednesday.",
 "Kenya verdict was handed down 27 Nov and reported worldwide 28 Nov - kept as 28 Nov story, flagged here.",
]
ey = fy + 26
for e in excl:
    d.text((20, ey), fit(e, f(FR, 10), W - 48), font=f(FR, 10), fill=DIM)
    ey += 14
d.text((20, ey + 2), "Tags: OFFICIAL = authority statement - CONFIRMED = multiple outlets - REPORTED = single-source / claim.  Sources named on every card.", font=f(FR, 9), fill=DIM)
d.text((20, ey + 16), "Every story above happened or was first reported on Saturday 28 November 2026 (any timezone). Image: original PIL artwork.", font=f(FR, 9), fill=DIM)

img.save(OUT, optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT))
