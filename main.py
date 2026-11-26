#!/usr/bin/env python3
"""Draw the 25 Nov 2026 world-news front page (1024x1024 PNG) with PIL.

Stories verified 25 Nov 2026: AP (tariffs, Tiangong, Abrego Garcia, king tides),
Ofgem/BBC (UK price cap +26% to 2,166 pounds), Al Jazeera/Korea Times (Kospi -6.2%),
BBC/AFP/AP (Cairo tanker fire, 31 killed), AP (West Java mine flood, 9 dead, 17
trapped), Democracy Now (Houthi refinery strike, Gaza meningitis, Iowa blast),
UN News (Turk warning, DR Congo Ebola evacuation), Guardian (Cartagena hostages,
Merz warning), Euronews (Ukraine strikes). No photos, no copied artwork: every
icon is a simple shape drawn in this file. Deterministic: no network, no random
input, no timestamps in the image; two runs write identical bytes.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
NAVY = "#10243E"
GOLD = "#E8B84B"
RED = "#C0392B"
INK = "#222222"
PAPER = "#F7F1E3"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, font, color, max_w, leading, limit_y=None):
    """Draw wrapped text; return the y below the last line."""
    for ln in wrap(d, text, font, max_w):
        d.text((x, y), ln, font=font, fill=color)
        y += leading
        if limit_y is not None and y > limit_y:
            raise ValueError("text overflows box: %r" % text)
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 108], fill=NAVY)
d.text((28, 14), "WEDNESDAY  •  25 NOVEMBER 2026  •  WORLD NEWS",
       font=fnt(BOLD, 25), fill=GOLD)
d.text((28, 46), "THE WORLD IN ONE IMAGE", font=fnt(BOLD, 44), fill="white")
d.rectangle([0, 108, W, 116], fill=RED)

# ---- hero: US tariffs ----
d.rectangle([28, 128, 996, 262], fill="white", outline=NAVY, width=3)
d.rectangle([28, 128, 996, 136], fill=RED)
# bar-chart icon, right side
bx, by = 862, 195
for i, h in enumerate((34, 56, 82)):
    d.rectangle([bx + i * 34, by + 40 - h, bx + i * 34 + 24, by + 40], fill=NAVY)
d.line([bx - 8, by - 52, bx + 108, by - 52], fill=RED, width=5)
d.polygon([(bx + 108, by - 62), (bx + 108, by - 42), (bx + 126, by - 52)], fill=RED)
block(d, 48, 146, "TRUMP READIES TARIFFS OF UP TO 20%", fnt(BOLD, 33), NAVY, 790, 40)
block(d, 48, 186, "ON 14 ECONOMIES", fnt(BOLD, 33), NAVY, 790, 40)
d.text((48, 230), "New levies target subsidies and overcapacity — Seoul and Taipei reel",
       font=fnt(REG, 20), fill=INK)

# ---- lead row: UK cap + Kospi ----
def lead(x, accent, headline, caption, draw_icon):
    d.rectangle([x, 274, x + 470, 404], fill="white", outline=NAVY, width=2)
    d.rectangle([x, 274, x + 470, 282], fill=accent)
    draw_icon(x + 430, 316)
    block(d, x + 18, 292, headline, fnt(BOLD, 23), NAVY, 392, 29)
    block(d, x + 18, 350, caption, fnt(REG, 17), INK, 434, 22)

def icon_bolt(cx, cy):
    d.polygon([(cx + 6, cy - 26), (cx - 12, cy + 2), (cx - 1, cy + 2),
               (cx - 6, cy + 26), (cx + 12, cy - 2), (cx + 1, cy - 2)],
              fill="#B9770E")

def icon_chart(cx, cy):
    d.line([cx - 26, cy - 18, cx - 8, cy - 2, cx + 4, cy - 12, cx + 26, cy + 16],
           fill="#922B21", width=5)
    d.polygon([(cx + 26, cy + 6), (cx + 26, cy + 22), (cx + 10, cy + 16)], fill="#922B21")

lead(28, "#B9770E", "UK ENERGY BILLS TO JUMP 26% IN JANUARY",
     "Ofgem lifts the cap to £2,166 a year as the Iran war trebles gas prices.",
     icon_bolt)
lead(526, "#922B21", "KOSPI PLUNGES 6.2% AS AI DOUBTS SPREAD",
     "Seoul closes at 4,697; Samsung −9.9%, SK Hynix −11.1%. Taiex −4.8%, Nikkei −2.8%.",
     icon_chart)

# ---- four drawn panels ----
def panel(x, y, accent, headline, caption, draw_icon):
    d.rectangle([x, y, x + 470, y + 154], fill="white", outline=NAVY, width=2)
    d.rectangle([x, y, x + 470, y + 8], fill=accent)
    ix, iy = x + 16, y + 24
    d.ellipse([ix, iy, ix + 58, iy + 58], fill=accent)
    draw_icon(ix + 29, iy + 29)
    block(d, x + 88, y + 18, headline, fnt(BOLD, 22), NAVY, 366, 26)
    block(d, x + 16, y + 96, caption, fnt(REG, 18), INK, 438, 24)

def icon_rocket(cx, cy):
    d.polygon([(cx, cy - 24), (cx + 10, cy + 6), (cx - 10, cy + 6)], fill="white")
    d.rectangle([cx - 10, cy + 6, cx + 10, cy + 14], fill="white")
    d.polygon([(cx - 4, cy + 14), (cx + 4, cy + 14), (cx, cy + 24)], fill="#F39C12")

def icon_flame(cx, cy):
    d.polygon([(cx, cy - 24), (cx + 16, cy + 2), (cx + 10, cy + 20),
               (cx - 10, cy + 20), (cx - 16, cy + 2)], fill="white")
    d.ellipse([cx - 6, cy + 2, cx + 6, cy + 14], fill="#922B21")

def icon_lamp(cx, cy):
    d.ellipse([cx - 16, cy - 12, cx + 16, cy + 12], outline="white", width=4)
    d.rectangle([cx - 3, cy - 20, cx + 3, cy - 12], fill="white")
    d.line([cx - 12, cy + 20, cx + 12, cy + 20], fill="white", width=3)

def icon_tower(cx, cy):
    d.rectangle([cx - 20, cy - 20, cx - 6, cy + 18], fill="white")
    d.rectangle([cx + 4, cy - 12, cx + 20, cy + 18], fill="white")
    d.polygon([(cx - 2, cy - 24), (cx + 4, cy - 14), (cx - 8, cy - 14)], fill="#F39C12")

panel(28, 416, "#1B4F72", "PAKISTAN'S FIRST ASTRONAUT DOCKS AT TIANGONG",
      "Muhammad Zeeshan Ali rides Shenzhou-24 to China's station — the first foreigner aboard.",
      icon_rocket)
panel(526, 416, "#922B21", "CAIRO TANKER FIRE KILLS 31",
      "A fuel truck overturns on the Ring Road at rush hour; 21 hurt, dozens of cars ablaze.",
      icon_flame)
panel(28, 582, "#6C3483", "9 DEAD, 17 TRAPPED IN WEST JAVA MINE FLOOD",
      "Rain swells the Ciseureuh River into an illegal gold shaft 100m deep near Bogor.",
      icon_lamp)
panel(526, 582, "#7B241C", "HOUTHIS STRIKE SAUDI REFINERY, RIYADH TOWER",
      "Ras Tanura, the kingdom's biggest refinery, burns; a skyscraper strike injures 11.",
      icon_tower)

# ---- region strip ----
d.rectangle([28, 748, 996, 830], fill="white", outline=NAVY, width=2)
d.text((44, 756), "AROUND THE WORLD", font=fnt(BOLD, 19), fill=NAVY)
d.text((44, 778), "AMERICAS — King tides flood California's coast; Abrego Garcia flies to Spain.",
       font=fnt(REG, 16), fill=INK)
d.text((44, 800), "EUROPE — Merz warns “Russia wants more than Ukraine”.  •  MIDDLE EAST — Gaza meningitis alert as strikes go on.",
       font=fnt(REG, 16), fill=INK)

# ---- in brief ----
d.rectangle([28, 842, 996, 962], fill=NAVY)
d.text((48, 850), "IN BRIEF", font=fnt(BOLD, 20), fill=GOLD)
briefs = [
    "All hostages freed in a Cartagena supermarket siege.",
    "Iowa emergency as the Army prepares a five-ton blast.",
    "Ebola teams evacuated amid fighting in DR Congo.",
    "Russian strikes kill seven; Kyiv hits three refineries.",
    "UN warns of “further atrocity crimes” in Gaza.",
    "Putin vows retaliation for Ukraine's energy strikes.",
]
for i, b in enumerate(briefs):
    col = 0 if i < 3 else 1
    row = i % 3
    x = 48 if col == 0 else 516
    y = 878 + row * 26
    d.text((x, y), "•  " + b, font=fnt(REG, 14), fill="#D9E2EE")

# ---- footer: sources ----
d.text((28, 972), "Sources: AP  •  BBC  •  Ofgem  •  Al Jazeera  •  Reuters  •  UN News  •  Euronews",
       font=fnt(REG, 16), fill=INK)
d.text((28, 992), "Wednesday 25 November 2026 — every story dated and checked against its source.",
       font=fnt(REG, 15), fill="#555555")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
im = Image.open(OUT)
print(im.size, im.format)
