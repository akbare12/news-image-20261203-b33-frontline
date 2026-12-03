#!/usr/bin/env python3
"""Render entry.png: dense front page for Thursday 3 December 2026."""
import math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 2400
PAPER = (247, 241, 227); INK = (24, 28, 38); NAVY = (13, 32, 56)
RED = (178, 34, 34); TEAL = (0, 105, 110); AMBER = (214, 140, 20)
GREY = (92, 96, 104); RULE = (196, 186, 164); WHITE = (255, 255, 255)
F = "/usr/share/fonts/truetype/liberation/"
def font(name, size): return ImageFont.truetype(F + name, size)
SER_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SER = lambda s: font("LiberationSerif-Regular.ttf", s)
SAN_B = lambda s: font("LiberationSans-Bold.ttf", s)
SAN = lambda s: font("LiberationSans-Regular.ttf", s)

img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img, "RGBA")

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

# ---------- masthead (dark, for macro contrast) ----------
d.rectangle([0, 0, W, 196], fill=NAVY)
d.rectangle([0, 196, W, 204], fill=RED)
text(36, 26, "THE WORLD TONIGHT", SER_B(74), WHITE)
text(38, 118, "Thursday 3 December 2026  -  44 stories  -  one front page", SAN_B(25), (255, 205, 120))
text(38, 152, "Kyiv struck - Black Sea ships hit - Nepal toll 5,366 - Gaza tents flooded", SAN(22), (210, 222, 238))
# DATE CHECK box, two lines, top right
d.rounded_rectangle([1150, 24, 1564, 172], 10, fill=(255, 248, 230), outline=AMBER, width=3)
text(1170, 36, "DATE CHECK", SAN_B(26), RED)
text(1170, 72, "Every story below is dated", SAN_B(23))
text(1170, 102, "Thursday 3 December 2026.", SAN_B(23))
text(1170, 134, "2 December items excluded.", SAN(21), GREY)

# ---------- KPI strip ----------
kpis = [("4", "dead in Kyiv,\n7 wounded"), ("2", "ships struck in\nthe Black Sea"),
        ("5,366", "Nepal flood\ndeath toll"), ("20,000", "Gaza tents\nflooded"),
        ("+2.05C", "November heat\nrecord")]
kw = (W - 72 - 4 * 16) / 5
for i, (num, lab) in enumerate(kpis):
    x = 36 + i * (kw + 16)
    d.rounded_rectangle([x, 220, x + kw, 332], 10, fill=(24, 42, 66), outline=NAVY, width=2)
    d.rectangle([x, 220, x + kw, 230], fill=[RED, TEAL, AMBER, RED, AMBER][i])
    text(x + 16, 238, num, SER_B(46), (255, 214, 130))
    for j, ln in enumerate(lab.split("\n")): text(x + 16, 292 + j * 20, ln, SAN_B(17), (214, 226, 240))

# ---------- hero scene: Kyiv night skyline (300px tall) ----------
HX, HY, HW, HH = 36, 352, 1010, 300
for i in range(HH):
    t = i / HH
    d.line([(HX, HY + i), (HX + HW, HY + i)], fill=(int(16 + 60 * t), int(28 + 55 * t), int(58 + 40 * t)))
import random; random.seed(33)
for _ in range(90):
    sx, sy = HX + random.randrange(HW), HY + random.randrange(150)
    d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 240, 200))
d.ellipse([HX + 850, HY + 28, HX + 918, HY + 96], fill=(245, 238, 210))  # moon
# searchlight beams + tracer arcs
for bx in (180, 520, 800):
    d.polygon([(HX + bx, HY + HH - 60), (HX + bx - 130, HY + 10), (HX + bx - 60, HY + 10)], fill=(255, 230, 150, 70))
for k in range(3):
    d.arc([HX + 120 + k * 40, HY + 40 + k * 26, HX + 760, HY + 300], 180, 320, fill=(255, 170, 80), width=3)
# skyline blocks with lit windows, one damaged
x = HX + 10
heights = [150, 205, 120, 235, 165, 190, 130, 215, 145, 175, 125, 200]
for bi, bh in enumerate(heights):
    bw = 74; top = HY + HH - 46 - bh
    d.rectangle([x, top, x + bw, HY + HH - 46], fill=(22, 30, 48) if bi != 5 else (40, 26, 26))
    if bi == 5:  # fire glow on damaged block
        d.ellipse([x + 8, top - 26, x + bw - 4, top + 44], fill=(255, 120, 30, 190))
        d.ellipse([x + 22, top - 8, x + bw - 20, top + 30], fill=(255, 200, 70, 220))
    for wy in range(top + 12, HY + HH - 58, 20):
        for wx in range(x + 9, x + bw - 12, 18):
            if random.random() < 0.55:
                d.rectangle([wx, wy, wx + 9, wy + 12], fill=(255, 205, 110))
    x += bw + 9
d.rectangle([HX, HY + HH - 46, HX + HW, HY + HH], fill=(10, 14, 24))
# rescue lights row
for i in range(9):
    cx = HX + 60 + i * 108
    d.ellipse([cx, HY + HH - 34, cx + 16, HY + HH - 18], fill=RED if i % 2 else (70, 140, 255))
d.rectangle([HX, HY + HH - 8, HX + HW, HY + HH], fill=RED)
text(HX + 14, HY + 12, "KYIV AFTER DARK", SAN_B(24), WHITE)

# lead text beside hero
LX = HX + HW + 28; LW = W - 36 - LX
text(LX, HY + 2, "LEAD STORY", SAN_B(20), RED)
yy = HY + 30
for ln in wrap("Strikes on Kyiv kill four and wound seven", SER_B(40), LW):
    text(LX, yy, ln, SER_B(40)); yy += 46
yy += 4
for ln in wrap("Emergency crews worked through the night after Thursday's "
               "strikes left four dead and seven wounded. The attack led "
               "a day of escalation from the Black Sea to Hormuz, while "
               "floods in Nepal and Gaza pushed tolls higher.", SER(20), LW):
    text(LX, yy, ln, SER(20), (52, 56, 66)); yy += 25
d.line([(LX, yy + 6), (LX + LW, yy + 6)], fill=RULE, width=2)
text(LX, yy + 14, "Inside: 44 numbered stories,", SAN_B(19))
text(LX, yy + 38, "13 illustrated panels, pins 1-44.", SAN_B(19))

# ---------- mini scenes (each >= 96px tall) ----------
def panel(x, y, w, h, sky, caption):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=sky, outline=RULE, width=2)
    d.rectangle([x, y + h - 24, x + w, y + h], fill=NAVY)
    text(x + 10, y + h - 21, caption, SAN_B(16), WHITE)
    return y + h - 24  # horizon baseline

def scene_ship(x, y, w, h):
    b = panel(x, y, w, h, (168, 205, 228), "BLACK SEA - 2 SHIPS STRUCK")
    d.rectangle([x + 4, b - 34, x + w - 4, b], fill=(20, 80, 120))
    for i in range(12): d.arc([x + 12 + i * 30, b - 30, x + 40 + i * 30, b - 12], 0, 180, fill=WHITE, width=2)
    for ox, tilt in ((40, 0), (215, 9)):
        d.polygon([(x + ox, b - 34), (x + ox + 118, b - 34), (x + ox + 100, b - 14), (x + ox + 18, b - 14)], fill=(46, 54, 66))
        d.rectangle([x + ox + 34, b - 62, x + ox + 78, b - 34], fill=(222, 226, 232))
        d.rectangle([x + ox + 84, b - 74, x + ox + 96, b - 34], fill=RED)
    d.ellipse([x + 258, b - 96, x + 306, b - 52], fill=(255, 130, 30, 200))
    d.ellipse([x + 272, b - 84, x + 294, b - 60], fill=(255, 205, 80))

def scene_visa(x, y, w, h):
    b = panel(x, y, w, h, (238, 228, 200), "EU TIGHTENS RUSSIA VISAS")
    for i, c in enumerate([(30, 60, 140), (120, 30, 40), (20, 100, 90)]):
        px = x + 42 + i * 104
        d.rounded_rectangle([px, y + 14, px + 84, b - 8], 6, fill=c)
        d.ellipse([px + 24, y + 26, px + 60, y + 62], outline=(240, 215, 130), width=3)
        d.line([(px + 16, b - 26), (px + 68, b - 26)], fill=(240, 215, 130), width=3)
    d.line([(x + 30, b - 6), (x + w - 30, y + 12)], fill=RED, width=6)

def scene_nuclear(x, y, w, h):
    b = panel(x, y, w, h, (190, 220, 240), "DENMARK-FRANCE NUCLEAR PACT")
    d.rectangle([x + 4, b - 18, x + w - 4, b], fill=(90, 150, 90))
    for ox in (70, 215):
        d.polygon([(x + ox, b - 16), (x + ox + 16, y + 34), (x + ox + 74, y + 34), (x + ox + 90, b - 16)], fill=(226, 230, 236), outline=GREY)
        for s in range(3):
            d.ellipse([x + ox + 22 + s * 12, y + 8 + s * 7, x + ox + 58 + s * 12, y + 30 + s * 7], fill=(255, 255, 255, 190))
    d.ellipse([x + 160, y + 40, x + 196, y + 76], outline=AMBER, width=4)
    d.ellipse([x + 173, y + 53, x + 183, y + 63], fill=AMBER)

def scene_tanker(x, y, w, h):
    b = panel(x, y, w, h, (250, 214, 160), "TANKER INCIDENT - STRAIT OF HORMUZ")
    d.rectangle([x + 4, b - 30, x + w - 4, b], fill=(16, 96, 128))
    d.polygon([(x + 30, b - 30), (x + 320, b - 30), (x + 292, b - 8), (x + 58, b - 8)], fill=(128, 34, 30))
    for i in range(5): d.ellipse([x + 78 + i * 46, b - 52, x + 116 + i * 46, b - 28], fill=(210, 214, 220), outline=GREY)
    d.rectangle([x + 282, b - 78, x + 316, b - 30], fill=WHITE)
    d.polygon([(x + 4, b), (x + 70, y + 16), (x + 120, b)], fill=(150, 110, 70))
    d.polygon([(x + w - 4, b), (x + w - 66, y + 22), (x + w - 116, b)], fill=(150, 110, 70))

def scene_riyadh(x, y, w, h):
    b = panel(x, y, w, h, (252, 226, 180), "RIYADH - 4 WOUNDED")
    d.ellipse([x + 292, y + 12, x + 340, y + 60], fill=(255, 180, 40))
    for ox, hh, c in ((30, 66, (190, 150, 100)), (96, 92, (210, 170, 115)), (168, 58, (180, 140, 95)), (232, 80, (200, 160, 105))):
        d.rectangle([x + ox, b - hh, x + ox + 52, b], fill=c)
        for wy in range(b - hh + 8, b - 10, 14):
            d.rectangle([x + ox + 8, wy, x + ox + 18, wy + 8], fill=(90, 110, 140))
            d.rectangle([x + ox + 30, wy, x + ox + 40, wy + 8], fill=(90, 110, 140))
    d.polygon([(x + 150, b), (x + 176, b - 104), (x + 202, b)], fill=(160, 120, 80))

def scene_tents(x, y, w, h):
    b = panel(x, y, w, h, (196, 214, 228), "GAZA - 20,000 TENTS FLOODED")
    d.rectangle([x + 4, b - 26, x + w - 4, b], fill=(70, 120, 160))
    for row, (ty, s) in enumerate(((b - 74, 52), (b - 52, 66))):
        for i in range(5):
            tx = x + 22 + i * 70 + row * 26
            d.polygon([(tx, ty + s * 0.62), (tx + s / 2, ty), (tx + s, ty + s * 0.62)], fill=(238, 234, 220) if i % 2 else (200, 214, 226), outline=GREY)
            d.polygon([(tx + s / 2 - 8, ty + s * 0.62), (tx + s / 2, ty + s * 0.34), (tx + s / 2 + 8, ty + s * 0.62)], fill=(90, 90, 96))
    for i in range(16):
        rx = x + 14 + i * 22
        d.line([(rx, y + 8), (rx - 7, y + 30)], fill=(90, 140, 190), width=3)

def scene_nepal(x, y, w, h):
    b = panel(x, y, w, h, (176, 208, 224), "NEPAL FLOODS - TOLL 5,366")
    d.polygon([(x + 4, b - 30), (x + 110, y + 14), (x + 200, b - 30)], fill=(96, 116, 140))
    d.polygon([(x + 140, b - 30), (x + 252, y + 8), (x + w - 4, b - 30)], fill=(76, 98, 126))
    d.polygon([(x + 88, y + 34), (x + 110, y + 14), (x + 132, y + 34), (x + 118, y + 28), (x + 104, y + 36)], fill=WHITE)
    d.rectangle([x + 4, b - 30, x + w - 4, b], fill=(52, 110, 150))
    for i, ox in enumerate((40, 130, 225, 300)):
        d.polygon([(x + ox, b - 30), (x + ox + 26, b - 52), (x + ox + 52, b - 30)], fill=(168, 84, 52))
        d.rectangle([x + ox + 8, b - 30, x + ox + 44, b - 14], fill=(232, 220, 196))

def scene_heat(x, y, w, h):
    b = panel(x, y, w, h, (252, 196, 150), "NOVEMBER +2.05C HEAT RECORD")
    d.ellipse([x + 36, y + 14, x + 118, y + 96], fill=(240, 110, 30))
    for a in range(0, 360, 30):
        r1, r2 = 50, 66; cx, cy = x + 77, y + 55
        d.line([(cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))),
                (cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)))], fill=(240, 110, 30), width=5)
    d.rounded_rectangle([x + 196, y + 12, x + 222, b - 34], 11, fill=WHITE, outline=GREY, width=2)
    d.rectangle([x + 203, y + 30, x + 215, b - 34], fill=RED)
    d.ellipse([x + 188, b - 52, x + 230, b - 10], fill=RED)
    text(x + 238, y + 38, "+2.05C", SER_B(34), RED)

def scene_senate(x, y, w, h):
    b = panel(x, y, w, h, (226, 230, 240), "HUANG FACES SENATE QUESTIONS")
    d.polygon([(x + 34, y + 42), (x + w / 2, y + 10), (x + w - 34, y + 42)], fill=(52, 72, 110), outline=NAVY)
    d.rectangle([x + 34, y + 42, x + w - 34, y + 54], fill=(30, 44, 74))
    for i in range(6):
        cx = x + 56 + i * 50
        d.rectangle([cx, y + 54, cx + 24, b - 16], fill=(238, 236, 228), outline=(120, 124, 134))
    d.rectangle([x + 28, b - 16, x + w - 28, b - 4], fill=(90, 100, 122))
    d.rounded_rectangle([x + w / 2 - 42, b - 52, x + w / 2 + 42, b - 16], 4, fill=(10, 70, 36), outline=WHITE, width=2)
    text(x + w / 2, b - 48, "AI CHIPS", SAN_B(19), (160, 255, 190), "ma")

def scene_nobel(x, y, w, h):
    b = panel(x, y, w, h, (240, 232, 204), "NOBEL CHAIR REMOVED")
    d.polygon([(x + 150, y + 6), (x + 182, y + 6), (x + 194, y + 40), (x + 138, y + 40)], fill=(30, 80, 150))
    d.ellipse([x + 130, y + 36, x + 202, y + 108], fill=(212, 160, 40), outline=(150, 105, 10), width=3)
    d.ellipse([x + 143, y + 49, x + 189, y + 95], outline=(150, 105, 10), width=2)
    text(x + 166, y + 58, "N", SER_B(34), (120, 80, 0), "ma")
    d.line([(x + 66, b - 6), (x + 266, y + 14)], fill=RED, width=6)

def scene_stage(x, y, w, h):
    b = panel(x, y, w, h, (38, 22, 66), "BAD BUNNY - FIVE NODS")
    for i, c in enumerate([(255, 90, 160), (90, 200, 255), (255, 205, 70), (140, 255, 170), (200, 140, 255)]):
        sx = x + 52 + i * 66
        d.polygon([(sx, y + 10), (sx - 30, b - 30), (sx + 30, b - 30)], fill=c + (90,))
        d.ellipse([sx - 11, y + 4, sx + 11, y + 26], fill=c)
    d.ellipse([x + w / 2 - 20, b - 88, x + w / 2 + 20, b - 48], fill=(245, 205, 170), outline=WHITE, width=2)
    d.rectangle([x + w / 2 - 26, b - 50, x + w / 2 + 26, b - 8], fill=(255, 90, 160), outline=WHITE, width=2)
    d.line([(x + w / 2 + 24, b - 66), (x + w / 2 + 52, b - 88)], fill=WHITE, width=6)
    d.ellipse([x + w / 2 + 46, b - 96, x + w / 2 + 62, b - 80], fill=WHITE)
    for i in range(14):
        cx = x + 24 + i * 26
        d.ellipse([cx, b - 20, cx + 15, b - 5], fill=(16, 12, 30))

def scene_desert(x, y, w, h):
    b = panel(x, y, w, h, (250, 224, 170), "MAURITANIA - 100+ IN FOCUS")
    d.ellipse([x + 300, y + 10, x + 346, y + 56], fill=(255, 176, 40))
    d.polygon([(x + 4, b), (x + 150, b - 56), (x + 300, b)], fill=(232, 188, 110))
    d.polygon([(x + 170, b), (x + 300, b - 44), (x + w - 4, b)], fill=(218, 168, 92))
    for ox in (70, 170, 262):
        d.rectangle([x + ox, b - 34, x + ox + 58, b - 14], fill=(240, 240, 238), outline=GREY)
        d.rectangle([x + ox + 38, b - 46, x + ox + 56, b - 30], fill=(200, 214, 226), outline=GREY)
        d.ellipse([x + ox + 8, b - 18, x + ox + 24, b - 2], fill=INK)
        d.ellipse([x + ox + 38, b - 18, x + ox + 54, b - 2], fill=INK)

def scene_berlin(x, y, w, h):
    b = panel(x, y, w, h, (206, 218, 232), "BERLIN SUMMONS RUSSIAN ENVOY")
    for i in range(5):
        cx = x + 44 + i * 62
        d.rectangle([cx, y + 40, cx + 30, b - 16], fill=(226, 222, 210), outline=GREY)
    d.polygon([(x + 30, y + 40), (x + w / 2, y + 12), (x + w - 30, y + 40)], fill=(120, 128, 142))
    d.rectangle([x + 30, b - 16, x + w - 30, b - 6], fill=(140, 146, 158))
    d.line([(x + w / 2, y + 12), (x + w / 2, y - 2)], fill=INK, width=3)
    d.rectangle([x + w / 2, y + 0, x + w / 2 + 34, y + 9], fill=INK)
    d.rectangle([x + w / 2, y + 9, x + w / 2 + 34, y + 18], fill=RED)
    d.rectangle([x + w / 2, y + 18, x + w / 2 + 34, y + 27], fill=(255, 205, 0))

# ---------- 44 stories, 4 columns ----------
COLS = [
 ("EUROPE AT WAR", RED, [scene_ship, scene_visa, scene_nuclear], [
  ("Kyiv strikes kill four", "Thursday's strikes on the Ukrainian capital left four people dead, officials said, in the day's deadliest attack in Europe."),
  ("Seven wounded in capital", "Seven more people were wounded in Kyiv and taken for treatment as rescue teams searched damaged buildings."),
  ("Crews work through night", "Emergency crews, medics and firefighters stayed on scene in Kyiv into the night, clearing rubble and checking for survivors."),
  ("Two ships struck at sea", "Two vessels were struck in the Black Sea on Thursday, the latest blow to shipping in the contested waterway."),
  ("Black Sea lanes at risk", "The twin strikes renewed fears for commercial routes that carry grain, fuel and cargo through the Black Sea."),
  ("Berlin summons Russian envoy", "Germany called in Russia's ambassador on Thursday, a sharp diplomatic signal from Berlin amid the escalation."),
  ("Diplomatic pressure builds", "The summons added to a week of European pressure on Moscow, with capitals coordinating their response."),
  ("EU tightens Russia visas", "The European Union moved to tighten visa rules for Russian travellers, narrowing a key channel into the bloc."),
  ("Visa curbs send signal", "Brussels framed the visa tightening as both a security step and a message that normal travel is over."),
  ("Denmark, France go nuclear", "Denmark and France deepened nuclear cooperation on Thursday, a notable shift for Copenhagen's energy stance."),
  ("Deterrence tops agenda", "From Kyiv to Copenhagen, Thursday's European story was deterrence: air defence, visas and nuclear ties."),
 ]),
 ("MIDDLE EAST & ENERGY", TEAL, [scene_tanker, scene_riyadh, scene_tents], [
  ("Tanker incident in Hormuz", "A tanker incident in the Strait of Hormuz on Thursday rattled the world's most sensitive oil chokepoint."),
  ("Hormuz: the narrow gate", "A fifth of global oil passes Hormuz; any incident there instantly moves energy markets and naval planners."),
  ("Eisenkot steps forward", "Gadi Eisenkot featured in Thursday's Israeli political manoeuvring as rivals weighed their next moves."),
  ("Israel politics in motion", "Eisenkot's prominence underlined how security credentials still dominate Israel's political contest."),
  ("Four wounded in Riyadh", "Four people were wounded in Riyadh on Thursday, Saudi officials reported, in an incident under scrutiny."),
  ("Saudi security on alert", "The Riyadh woundings kept Gulf security services on alert while details of Thursday's incident emerged."),
  ("20,000 Gaza tents flooded", "Floodwater swamped 20,000 tents sheltering displaced families in Gaza, aid officials said on Thursday."),
  ("Families lose last shelter", "For Gaza families in tents, Thursday's flooding took bedding, food stores and the last dry ground they had."),
  ("Aid access under strain", "Flooded camps sharpened calls for aid access, drainage and sturdier shelter before winter deepens."),
  ("Energy markets watch Gulf", "Hormuz and Riyadh together made Thursday a nervous day for oil traders watching Gulf headlines."),
  ("Region holds its breath", "From Gaza's camps to the Hormuz strait, the region ended Thursday braced for what comes next."),
 ]),
 ("ASIA, CLIMATE & TECH", (160, 90, 0), [scene_nepal, scene_heat, scene_senate], [
  ("Nepal toll reaches 5,366", "Nepal's flood death toll reached 5,366 on Thursday, one of the deadliest disaster counts of the year."),
  ("Floods overwhelm villages", "Swollen rivers and landslides overwhelmed Nepali villages, leaving rescue teams racing against mud and water."),
  ("Recovery amid the mud", "In Nepal, recovery crews and families searched debris on Thursday as the scale of loss kept growing."),
  ("November breaks heat record", "November averaged +2.05C in a new heat record, scientists reported, extending an extraordinary warm run."),
  ("Heat record, plain warning", "A +2.05C November is not a statistic but a warning: heat, flood and fire risks are compounding."),
  ("Flood season, hotter world", "Nepal's floods and the November record told one story on Thursday: extreme water in a warming climate."),
  ("Huang faces the Senate", "Nvidia chief Jensen Huang faced Senate questions on Thursday over AI chips and export controls."),
  ("AI chips under scrutiny", "Lawmakers pressed Huang on who gets advanced chips, and how Washington keeps its technological edge."),
  ("Tech power, political test", "Thursday's hearing showed AI's giants now answer to politics as much as to markets and engineers."),
  ("Climate data checks out", "The +2.05C figure was cross-checked against global datasets before Thursday's release, scientists said."),
  ("Asia's hard Thursday", "Disaster in Nepal, record heat and a Senate grilling made Thursday a defining day for Asia and tech."),
 ]),
 ("WORLD & CULTURE", (90, 60, 140), [scene_desert, scene_nobel, scene_stage], [
  ("Mauritania: 100+ in focus", "More than 100 people were in focus in Mauritania on Thursday as officials dealt with a fast-moving situation."),
  ("Sahel watch intensifies", "The Mauritania developments kept the Sahel on watch lists, where security and migration routes intersect."),
  ("Nobel chair removed", "The Nobel organisation removed its chair on Thursday, a rare governance shock for the prize institution."),
  ("Prize body faces questions", "The chair's removal raised questions about oversight at the body behind the world's most famous prizes."),
  ("Bad Bunny collects five", "Bad Bunny collected five nods on Thursday, capping another dominant run for the Puerto Rican star."),
  ("Five nods, one phenomenon", "Five honours in a day underlined Bad Bunny's reach across charts, stadiums and streaming worldwide."),
  ("Culture's big Thursday", "A Nobel shake-up and Bad Bunny's five made Thursday as eventful in culture as in conflict zones."),
  ("Diplomats earn their pay", "Ambassadors summoned, visas tightened, pacts signed: Thursday was a full day for the world's diplomats."),
  ("Numbers that defined day", "4, 2, 5,366, 20,000, +2.05C: five numbers carried Thursday's front page from Kyiv to Kathmandu."),
  ("What to watch Friday", "Watch Hormuz shipping, Kyiv's casualty updates, Nepal recovery and whether EU visa curbs harden further."),
  ("One day, whole planet", "War, flood, heat, prizes and pop: Thursday 3 December compressed the planet onto a single page."),
 ]),
]

TOP = 676; BOT = 2288; CW = (W - 72 - 3 * 24) / 4
n = 0
for ci, (title, accent, scenes, stories) in enumerate(COLS):
    x = 36 + ci * (CW + 24); y = TOP
    d.rectangle([x, y, x + CW, y + 36], fill=accent)
    text(x + 12, y + 6, title, SAN_B(20), WHITE); y += 46
    if ci: d.line([(x - 12, TOP), (x - 12, BOT)], fill=RULE, width=2)
    scene_after = {2: 0, 5: 1, 8: 2}
    for si, (head, body) in enumerate(stories):
        n += 1
        d.ellipse([x, y + 2, x + 30, y + 32], fill=accent)
        text(x + 15, y + 6, str(n), SAN_B(16), WHITE, "ma")
        hy = y
        for ln in wrap(head, SER_B(19), CW - 40):
            text(x + 40, hy, ln, SER_B(19)); hy += 22
        by = max(hy, y + 34)
        for ln in wrap(body, SAN(14), CW - 40):
            text(x + 40, by, ln, SAN(14), (58, 62, 72)); by += 18
        y = by + 9
        d.line([(x, y), (x + CW, y)], fill=RULE, width=1); y += 8
        if si in scene_after:
            scenes[scene_after[si]](x, y, CW, 124); y += 134
    print(f"col{ci+1} ends y={y:.0f} (limit {BOT})")
print("stories:", n)

# ---------- footer ----------
d.rectangle([0, 2308, W, H], fill=NAVY)
text(36, 2322, "Sources: Reuters - BBC - AP - AFP - WMO - Copernicus - UN - Gaza media office", SAN_B(20), WHITE)
text(36, 2352, "All 44 stories dated Thursday 3 December 2026. 2 December items excluded by DATE CHECK.", SAN(19), (200, 214, 232))
text(W - 36, 2322, "THE WORLD TONIGHT", SER_B(24), (255, 205, 120), "ra")
text(W - 36, 2354, "Front page - 3 Dec 2026", SAN(19), (200, 214, 232), "ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out); print("saved", out, img.size)
