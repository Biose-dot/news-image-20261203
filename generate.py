#!/usr/bin/env python3
"""Generate entry.png for make.fun news-image-20261203.

One-page newspaper, 1024x1024, 35 stories from Thursday 3 December 2026.
Python + PIL only, DejaVu fonts.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 244, 233)
INK = (17, 17, 17)
RED = (163, 18, 18)
BLUE = (26, 58, 107)
GREY = (90, 86, 76)
PAPER = (255, 252, 246)
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def f(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: f("DejaVuSerif.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)


def wrap(text, font, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if font.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, lines, x, y, font, fill=INK, lh=None):
    """Draw a list of lines, return the y after the last line."""
    if lh is None:
        lh = font.size + 4
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


def centered(draw, text, y, font, fill=INK, cx=W // 2):
    w = font.getlength(text)
    draw.text((cx - w / 2, y), text, font=font, fill=fill)


def rule(draw, y, x0=10, x1=1013, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def double_rule(draw, y):
    rule(draw, y)
    rule(draw, y + 4)


# ---------------------------------------------------------------- data
LEAD_TITLE = "Russian missiles kill 24 across Ukraine as NATO splits on intercepts"
LEAD_DECK = (
    "A missile hit Kharkiv's central bus station, killing six; five died in Kyiv "
    "and 58 were hurt. The German embassy was damaged. Zelenskyy appealed for air "
    "defences as 60 Patriot interceptors await US approval."
)
SECOND_TITLE = "SUDAN \u2022 UAE QUITS PEACE TALKS"
SECOND_TEXT = (
    "The UAE quits the US-led Sudan peace group as efforts to end the war falter."
)

BRIEF = [
    ("PAPUA RIOTS: DEATH TOLL 10",
     "Reuters, 3 Dec: toll rises after protests turn to riots; Prabowo orders a probe."),
    ("KIM MEETS XI IN BEIJING",
     "Kim calls China ties North Korea's 'first strategic task' as visit ends."),
    ("WALL ST ENDS MIXED",
     "Dow +326 to 51,260; S&P flat at 7,402; Nasdaq -0.45% as Nvidia slides."),
    ("YEN BREAKS 160 PER DOLLAR",
     "Weakest since July; Japan's finance minister warns of 'bold action'."),
    ("TRUMP SEEKS $1.5TN DEFENCE BUDGET",
     "President urges Congress to pass it, citing China's military spending."),
]

WORLD = [
    ("NATO DIVIDED ON INTERCEPTS",
     "Ministers in Brussels fail to agree on Poland's plan to down Russian missiles."),
    ("GERMANY PLANS SPACE SHIELD",
     "Berlin readies a 6.7bn euro ($7.3bn) space defence package for parliament."),
    ("ISRAEL RAZES SIX OUTPOSTS",
     "Military demolishes settler outposts in rare West Bank crackdown."),
    ("TRUMP CLEARS SYRIA AID",
     "US military assistance approved in latest step to normalise ties."),
    ("MIGRANT BOAT SINKS: 224 DEAD",
     "Boat carrying 300 capsizes off Mauritania; Senegal asks TikTok to remove clips."),
    ("SPAIN'S WINNER CALLS KYIV",
     "Election winner's first foreign call goes to Zelenskyy after the vote."),
    ("LEBANON SEIZES TICE SUSPECT",
     "Ex-official held over the capture of missing US journalist Austin Tice."),
    ("EL SALVADOR TRIES 500 GANG MEMBERS",
     "Mass trial of alleged Barrio 18 members opens."),
    ("NOBEL CHIEF DENIED NEW TERM",
     "Peace Prize body head will not be reappointed, days before the ceremony."),
    ("HOUTHI STRIKE HITS RIYADH",
     "Several injured as a tower is hit in the latest attack on Saudi Arabia."),
]

MARKETS = [
    ("NVIDIA ON THE HILL",
     "Huang faces Senate; lawmakers say he admitted chips reached China. Shares -2.2%."),
    ("BITCOIN SLIPS BELOW $60,000",
     "Tech slides as defensives, energy and gold rise; Nasdaq -0.45%."),
    ("OPENAI DOTS GOES GLOBAL",
     "ChatGPT agent now in the $20 Plus plan, including Europe, UK and Switzerland."),
    ("GOOGLE LAUNCHES GEMINI 4 LIVE",
     "Real-time audio in 70+ languages, 0.39s latency, 2,000 expressive voices."),
    ("DEEPSEEK OPEN-SOURCES DEEPINFER",
     "Production inference code for Huawei Ascend chips, Apache 2.0 licence."),
    ("OPENAI $20BN RAISE STALLS",
     "FT: funding round struggles at a $1.25tn valuation; IPO pushed to 2027."),
    ("AMAZON + OPENAI OFFER $25M",
     "Credits to test GPT-6 Cyber on Bedrock; $100m more for AI research labs."),
    ("AI COPYRIGHT CASE HEADS UP",
     "US appeals court denies rehearing in Thomson Reuters v. Ross Intelligence."),
    ("ANTHROPIC'S CLAUDE FINDS MATH",
     "Four lattice cryptography papers, found by an internal Claude model, published."),
    ("CEREBRAS SHARES JUMP 25%",
     "Chipmaker climbs after Nvidia partnership news on 1 December."),
]

SPORT = [
    ("NEWCASTLE BEAT MAN UTD 2-1",
     "Barnes double; Pochettino still winless, United without a league win since August."),
    ("ARSENAL HELD AGAIN, 1-1",
     "Ouattara's 88th-minute leveller for Brentford; Gunners' lead cut to four points."),
    ("LIVERPOOL SNATCH LATE WIN",
     "Barcola scores in the 95th minute to beat Sunderland 2-1 at Anfield."),
    ("CHELSEA'S STOPPAGE-TIME COMEBACK",
     "Two late goals sink Crystal Palace 2-1; Colwill 94th, Estevao the winner."),
    ("HAALAND SECOND ALL-TIME",
     "City striker passes club greats in 2-0 win over Leeds at the Etihad."),
    ("ST LOUIS OUST LAFC, 1-0",
     "Matan's goal wins MLS playoff Game 3; St Louis reach the West semi-finals."),
    ("BMKG WARNS OF 2.5M WAVES",
     "Indonesia warns of high seas and tidal floods on coasts, 3 December."),
    ("UGANDAN STAR CHAMELEONE DIES",
     "Music icon dies days before his farewell concert."),
]

FOOTER = ("35 stories \u2022 Sources: Reuters, AP, BBC, Kyiv Post, TechCrunch, "
          "MLSSoccer.com \u2022 Compiled Thursday 3 December 2026")

# ---------------------------------------------------------------- draw
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Outer frame
d.rectangle([(10, 10), (1013, 1013)], outline=INK, width=2)

# Dateline + masthead + tagline
centered(d, "THURSDAY, 3 DECEMBER 2026", 26, SANS_B(12), fill=GREY)
centered(d, "The World in One Day", 60, SERIF_B(58))
centered(d, "Every continent. Every story that mattered. One page.",
         128, SERIF(14), fill=GREY)
double_rule(d, 152)

# ---- Lead story (left, x=28, width 600) ----
y = 168
d.text((28, y), "LEAD STORY \u2022 UKRAINE", font=SANS_B(13), fill=RED)
y += 22
y = para(d, wrap(LEAD_TITLE, SERIF_B(25), 600), 28, y, SERIF_B(25), lh=30)
y += 8
y = para(d, wrap(LEAD_DECK, SERIF(15), 600), 28, y, SERIF(15), lh=19)
y += 10

# Simple illustration box: globe + casualty figures
box_y = y
d.rectangle([(28, box_y), (628, box_y + 72)], fill=PAPER, outline=BLUE, width=2)
cx, cy, r = 66, box_y + 36, 22
d.ellipse([(cx - r, cy - r), (cx + r, cy + r)], outline=BLUE, width=2)
d.ellipse([(cx - r // 2, cy - r), (cx + r // 2, cy + r)], outline=BLUE, width=1)
d.line([(cx - r, cy), (cx + r, cy)], fill=BLUE, width=1)
d.line([(cx - r + 6, cy - 14), (cx + r - 6, cy - 14)], fill=BLUE, width=1)
d.line([(cx - r + 6, cy + 14), (cx + r - 6, cy + 14)], fill=BLUE, width=1)
d.text((100, box_y + 8), "KHARKIV \u2022 6 DEAD", font=SANS_B(13), fill=RED)
d.text((100, box_y + 27), "24 killed nationwide", font=SANS(12))
d.text((100, box_y + 46),
       "KYIV \u2014 Rubio warns of spillover with 'unimaginable' dangers, at NATO talks.",
       font=SANS(10), fill=GREY)
y = box_y + 72 + 12

# Second lead
d.text((28, y), SECOND_TITLE, font=SERIF_B(18), fill=RED)
y += 26
y = para(d, wrap(SECOND_TEXT, SERIF(13), 600), 28, y, SERIF(13), lh=16)

# Vertical divider between lead and brief column
d.line([(640, 168), (640, 452)], fill=GREY, width=1)

# ---- The Day in Brief (right, x=652, width 344) ----
y = 168
d.text((652, y), "THE DAY IN BRIEF", font=SANS_B(14), fill=RED)
y += 22
rule(d, y, x0=652, x1=996, fill=RED, width=2)
y += 10
for title, fact in BRIEF:
    y = para(d, wrap(title, SANS_B(13), 344), 652, y, SANS_B(13), lh=16)
    y = para(d, wrap(fact, SANS(11), 344), 652, y, SANS(11), lh=14)
    y += 8

double_rule(d, 468)

# ---- Three columns, y=478, width 306, gap 19 ----
def column(x, heading, items):
    y = 478
    d.text((x, y), heading, font=SANS_B(13), fill=RED)
    y += 20
    rule(d, y, x0=x, x1=x + 306, fill=RED, width=2)
    y += 10
    for title, fact in items:
        y = para(d, wrap(title, SANS_B(12), 306), x, y, SANS_B(12), lh=14)
        y = para(d, wrap(fact, SANS(11), 306), x, y, SANS(11), lh=13)
        y += 5
    return y


end_world = column(28, "WORLD", WORLD)
end_markets = column(353, "MARKETS & TECH", MARKETS)
end_sport = column(678, "SPORT & SCIENCE", SPORT)

# Column dividers
for vx in (343, 668):
    d.line([(vx, 478), (vx, 960)], fill=GREY, width=1)

# ---- Footer ----
rule(d, 968)
centered(d, FOOTER, 976, SANS(10), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
