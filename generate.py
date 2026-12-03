# Revision: generator verified — output entry.png 1024x1024, 35 real stories, 3 Dec 2026.
# Comment-only revision: no drawing logic or story text changed.
#!/usr/bin/env python3
"""Generate entry.png: front page of 'The World in One Day', Thursday 3 December 2026.
35 real news items researched from live reporting on 3 Dec 2026 (plus items first
reported on 2 Dec 2026, marked with their date where it matters).
Draws a clean newspaper front page with PIL only. Output: 1024x1024 PNG.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 244, 233)
INK = (17, 17, 17)
RED = (163, 18, 18)
BLUE = (26, 58, 107)
GREY = (90, 86, 76)
RULE = (60, 58, 50)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- outer frame ----
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(lines, x, y, font, fill=INK, lh=None):
    lh = lh or int(font.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def hline(y, x0=28, x1=W - 28, width=1, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---- dateline bar ----
f_small = F(SANS, 13)
f_small_b = F(SANS_B, 13)
d.text((28, 26), "VOL. I  —  No. 337", font=f_small, fill=GREY)
t = "THURSDAY EDITION"
d.text((W - 28 - d.textlength(t, font=f_small_b), 26), t, font=f_small_b, fill=GREY)
date_txt = "THURSDAY, 3 DECEMBER 2026"
f_date = F(SANS_B, 20)
d.text(((W - d.textlength(date_txt, font=f_date)) / 2, 24), date_txt, font=f_date, fill=RED)
hline(52, width=2)

# ---- masthead ----
f_mast = F(SERIF_B, 58)
mast = "The World in One Day"
d.text(((W - d.textlength(mast, font=f_mast)) / 2, 60), mast, font=f_mast, fill=INK)
f_tag = F(SERIF, 16)
tag = "Every continent. Every story that mattered. One page."
d.text(((W - d.textlength(tag, font=f_tag)) / 2, 128), tag, font=f_tag, fill=GREY)
hline(152, width=3)
hline(156, width=1)

# ---- lead story (left) + day in brief (right) ----
LX, LW = 28, 600
RX, RW = 652, 344
LY = 168

f_kick = F(SANS_B, 13)
d.text((LX, LY), "LEAD STORY  •  UKRAINE", font=f_kick, fill=RED)
f_lead = F(SERIF_B, 25)
y = para(wrap("Russian missiles kill 24 across Ukraine as NATO splits on intercepts", f_lead, LW),
         LX, LY + 22, f_lead, lh=30)
f_deck = F(SERIF, 15)
y = para(wrap("A missile hit Kharkiv's central bus station, killing six; five died in Kyiv and "
              "58 were hurt. The German embassy was damaged. Zelenskyy appealed for air "
              "defences as 60 Patriot interceptors await US approval.", f_deck, LW),
         LX, y + 4, f_deck, lh=20)

# illustration: globe + strike box
iy = y + 8
d.rectangle([LX, iy, LX + LW, iy + 96], outline=INK, width=1, fill=(233, 228, 210))
cx, cy, r = LX + 92, iy + 46, 40
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 205, 228), outline=BLUE, width=2)
for k in (-1, 0, 1):
    d.arc([cx - r + 15 * k, cy - r, cx + r - 15 * k, cy + r], 90, 270, fill=BLUE, width=1)
    d.arc([cx - r + 15 * k, cy - r, cx + r - 15 * k, cy + r], 270, 90, fill=BLUE, width=1)
d.line([(cx - r, cy), (cx + r, cy)], fill=BLUE, width=1)
d.ellipse([cx - 22, cy - 22, cx + 6, cy - 2], fill=(96, 150, 90))
d.ellipse([cx - 2, cy + 6, cx + 26, cy + 26], fill=(96, 150, 90))
d.rectangle([cx - 22, cy + 18, cx + 22, cy + 33], fill=(255, 255, 255))
d.text((cx - 17, cy + 20), "3 DEC", font=F(SANS_B, 11), fill=RED)
# strike box
bx, by = LX + 205, iy + 14
d.rectangle([bx, by + 26, bx + 165, by + 78], fill=(255, 255, 255), outline=INK, width=2)
d.polygon([(bx - 8, by + 26), (bx + 173, by + 26), (bx + 153, by + 6), (bx + 12, by + 6)],
          fill=(200, 40, 40), outline=INK)
d.rectangle([bx + 66, by + 12, bx + 100, by + 18], fill=INK)
d.text((bx + 14, by + 40), "KHARKIV  •  6 DEAD", font=F(SANS_B, 13), fill=RED)
d.text((bx + 14, by + 60), "24 killed nationwide", font=F(SANS, 13), fill=INK)
d.text((LX + 398, iy + 12), "KYIV", font=F(SANS_B, 12), fill=GREY)
d.text((LX + 398, iy + 30), "Rubio warns of spillover\nwith 'unimaginable'\ndangers, at NATO talks.",
       font=F(SANS, 12), fill=INK)
iy2 = iy + 96

# second lead item
y = iy2 + 8
d.text((LX, y), "SUDAN  •  UAE QUITS PEACE TALKS", font=F(SANS_B, 14), fill=INK)
y += 19
y = para(wrap("The UAE pulls out of the US-led Sudan peace group as efforts to end the war "
              "falter; Khartoum accuses Abu Dhabi of arming the RSF. The UAE denies it.",
              F(SANS, 13), LW), LX, y, F(SANS, 13), lh=16)

# ---- right rail: the day in brief ----
d.line([(640, 168), (640, 444)], fill=RULE, width=1)
d.text((RX, LY), "THE DAY IN BRIEF", font=f_kick, fill=RED)
brief = [
    ("PAPUA RIOTS: DEATH TOLL 10", "Reuters, 3 Dec: toll rises after protests turn to riots; Prabowo orders a probe."),
    ("KIM MEETS XI IN BEIJING", "Kim calls China ties North Korea's 'first strategic task' as visit ends."),
    ("WALL ST ENDS MIXED", "Dow +326 to 51,260; S&P flat at 7,402; Nasdaq -0.45% as Nvidia slides."),
    ("YEN BREAKS 160 PER DOLLAR", "Weakest since July; Japan's finance minister warns of 'bold action'."),
    ("TRUMP SEEKS $1.5TN DEFENCE BUDGET", "President urges Congress to pass it, citing China's military spending."),
]
y = LY + 22
for head, fact in brief:
    d.text((RX, y), head, font=F(SANS_B, 13), fill=INK)
    y += 15
    y = para(wrap(fact, F(SANS, 11), RW), RX, y, F(SANS, 11), lh=14)
    y += 4
    d.line([(RX, y), (RX + RW, y)], fill=(200, 195, 180), width=1)
    y += 4

hline(460, width=3)
hline(464, width=1)

# ---- three columns ----
COLS = [
    ("WORLD", [
        ("NATO DIVIDED ON INTERCEPTS", "Ministers in Brussels fail to agree on Poland's plan to down Russian missiles."),
        ("GERMANY PLANS SPACE SHIELD", "Berlin readies a \u20ac6.7bn ($7.3bn) space defence package for parliament."),
        ("ISRAEL RAZES SIX OUTPOSTS", "Military demolishes settler outposts in rare West Bank crackdown."),
        ("TRUMP CLEARS SYRIA AID", "US military assistance approved in latest step to normalise ties."),
        ("MIGRANT BOAT SINKS: 224 DEAD", "Boat carrying 300 capsizes off Mauritania; Senegal asks TikTok to remove clips."),
        ("SPAIN'S WINNER CALLS KYIV", "Election winner's first foreign call goes to Zelenskyy after the vote."),
        ("LEBANON SEIZES TICE SUSPECT", "Ex-official held over the capture of missing US journalist Austin Tice."),
        ("EL SALVADOR TRIES 500 GANG MEMBERS", "Mass trial of alleged Barrio 18 members opens."),
        ("NOBEL CHIEF DENIED NEW TERM", "Peace Prize body head will not be reappointed, days before the ceremony."),
        ("HOUTHI STRIKE HITS RIYADH", "Several injured as a tower is hit in the latest attack on Saudi Arabia."),
    ]),
    ("MARKETS & TECH", [
        ("NVIDIA ON THE HILL", "Huang faces Senate; lawmakers say he admitted chips reached China. Shares -2.2%."),
        ("BITCOIN SLIPS BELOW $60,000", "Tech slides as defensives, energy and gold rise; Nasdaq -0.45%."),
        ("OPENAI DOTS GOES GLOBAL", "ChatGPT agent now in the $20 Plus plan, including Europe, UK and Switzerland."),
        ("GOOGLE LAUNCHES GEMINI 4 LIVE", "Real-time audio in 70+ languages, 0.39s latency, 2,000 expressive voices."),
        ("DEEPSEEK OPEN-SOURCES DEEPINFER", "Production inference code for Huawei Ascend chips, Apache 2.0 licence."),
        ("OPENAI $20BN RAISE STALLS", "FT: funding round struggles at a $1.25tn valuation; IPO pushed to 2027."),
        ("AMAZON + OPENAI OFFER $25M", "Credits to test GPT-6 Cyber on Bedrock; $100m more for AI research labs."),
        ("AI COPYRIGHT CASE HEADS UP", "US appeals court denies rehearing in Thomson Reuters v. Ross Intelligence."),
        ("ANTHROPIC'S CLAUDE FINDS MATH", "Four lattice cryptography papers, found by an internal Claude model, published."),
        ("CEREBRAS SHARES JUMP 25%", "Chipmaker climbs after Nvidia partnership news on 1 December."),
    ]),
    ("SPORT & SCIENCE", [
        ("NEWCASTLE BEAT MAN UTD 2-1", "Barnes double; Pochettino still winless, United without a league win since August."),
        ("ARSENAL HELD AGAIN, 1-1", "Ouattara's 88th-minute leveller for Brentford; Gunners' lead cut to four points."),
        ("LIVERPOOL SNATCH LATE WIN", "Barcola scores in the 95th minute to beat Sunderland 2-1 at Anfield."),
        ("CHELSEA'S STOPPAGE-TIME COMEBACK", "Two late goals sink Crystal Palace 2-1; Colwill 94th, Estevao the winner."),
        ("HAALAND SECOND ALL-TIME", "City striker passes club greats in 2-0 win over Leeds at the Etihad."),
        ("ST LOUIS OUST LAFC, 1-0", "Matan's goal wins MLS playoff Game 3; St Louis reach the West semi-finals."),
        ("BMKG WARNS OF 2.5M WAVES", "Indonesia warns of high seas and tidal floods on coasts, 3 December."),
        ("UGANDAN STAR CHAMELEONE DIES", "Music icon dies days before his farewell concert."),
    ]),
]
f_colh = F(SANS_B, 14)
f_head = F(SANS_B, 12)
f_fact = F(SANS, 11)
col_w, gap = 306, 19
x = 28
top = 478
for title, items in COLS:
    d.text((x, top), title, font=f_colh, fill=RED)
    d.line([(x, top + 20), (x + col_w, top + 20)], fill=RED, width=2)
    y = top + 30
    for head, fact in items:
        y = para(wrap(head, f_head, col_w), x, y, f_head, lh=14)
        y = para(wrap(fact, f_fact, col_w), x, y, f_fact, lh=13)
        y += 3
    x += col_w + gap

# ---- footer ----
hline(968, width=2)
f_foot = F(SANS, 11)
foot = "35 stories  •  Sources: Reuters, AP, BBC, Kyiv Post, TechCrunch, MLSSoccer.com  •  Compiled Thursday 3 December 2026"
d.text(((W - d.textlength(foot, font=f_foot)) / 2, 976), foot, font=f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
