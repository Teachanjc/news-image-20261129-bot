import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
M = 36
PAPER = (248, 243, 232)
INK = (20, 20, 20)
RED = (178, 34, 34)
NAVY = (18, 46, 92)
GOLD = (214, 164, 32)
SLATE = (52, 60, 72)
GREY = (96, 100, 108)
SKY = (174, 205, 226)
SEA = (38, 84, 128)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    words = text.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, font, fill, width, leading):
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, size=15):
    font = fnt(SANS_B, size)
    draw.text((x, y), text, font=font, fill=RED)
    return y + size + 7


def headline(draw, x, y, text, width, size=30):
    font = fnt(SERIF_B, size)
    return para(draw, x, y, text, font, INK, width, size + 6)


def body(draw, x, y, text, width, size=17):
    font = fnt(SERIF, size)
    return para(draw, x, y, text, font, SLATE, width, size + 7)


def rule(draw, x, y, width, color=INK, height=2):
    draw.rectangle([x, y, x + width, y + height], fill=color)


def ballot_box(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + 14], fill=RED)
    draw.rectangle([x, y + 14, x + w, y + 19], fill=GOLD)
    draw.rectangle([x, y + 19, x + w, y + 24], fill=RED)
    bx, by, bw, bh = x + 96, y + 58, 176, 50
    draw.rectangle([bx, by, bx + bw, by + bh], fill=NAVY)
    draw.rectangle([bx, by, bx + bw, by + 8], fill=(12, 32, 66))
    draw.rectangle([bx + 62, by + 2, bx + 114, by + 6], fill=(8, 20, 44))
    px, py = bx + 70, by - 34
    paper = [(px, py), (px + 38, py - 5), (px + 47, py + 34), (px + 9, py + 39)]
    draw.polygon(paper, fill=(255, 255, 255), outline=INK)
    draw.line([(px + 11, py + 12), (px + 19, py + 21), (px + 36, py + 2)], fill=RED, width=4)
    draw.rectangle([bx + 10, by + 18, bx + 60, by + 46], fill=(255, 255, 255))
    draw.text((bx + 16, by + 24), "VOTE", font=fnt(SANS_B, 15), fill=NAVY)
    draw.rectangle([bx + 124, by + 18, bx + 166, by + 46], fill=GOLD)
    draw.text((bx + 134, by + 24), "29", font=fnt(SANS_B, 15), fill=INK)
    draw.text((x + 14, y + h - 22), "SPAIN DECIDES  ·  350 SEATS IN PLAY", font=fnt(SANS_B, 12), fill=INK)


def tanker(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x + 30, y + 40, x + 210, y + 62], fill=(30, 30, 34))
    draw.rectangle([x + 42, y + 22, x + 78, y + 40], fill=(200, 60, 40))
    draw.rectangle([x + 90, y + 28, x + 128, y + 40], fill=(230, 230, 225))
    draw.rectangle([x + 140, y + 28, x + 178, y + 40], fill=(230, 230, 225))
    draw.rectangle([x + 190, y + 16, x + 198, y + 40], fill=(60, 60, 64))
    for i in range(2):
        wy = y + 70 + i * 7
        draw.arc([x + 8, wy - 7, x + 90, wy + 7], 0, 180, fill=SEA, width=3)
        draw.arc([x + 120, wy - 7, x + w - 8, wy + 7], 0, 180, fill=SEA, width=3)
    draw.text((x + 8, y + 4), "STRAIT OF HORMUZ", font=fnt(SANS_B, 12), fill=NAVY)


def drone(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
    cx, cy = x + w // 2, y + 44
    for ox, oy in [(-58, -20), (58, -20), (-58, 20), (58, 20)]:
        draw.line([(cx, cy), (cx + ox, cy + oy)], fill=SLATE, width=4)
        draw.line([(cx + ox - 26, cy + oy), (cx + ox + 26, cy + oy)], fill=INK, width=5)
    draw.ellipse([cx - 30, cy - 14, cx + 30, cy + 14], fill=INK)
    draw.ellipse([cx - 12, cy - 5, cx + 12, cy + 5], fill=RED)
    for i in range(5):
        dx = x + 14 + i * 18
        draw.ellipse([dx, y + h - 12, dx + 7, y + h - 6], fill=GREY)
    draw.text((x + 8, y + 4), "1,246 DRONES CLAIMED DOWNED", font=fnt(SANS_B, 12), fill=NAVY)


def story(draw, x, y, width, kick, head, text, head_size=27, body_size=16):
    y = kicker(draw, x, y, kick)
    y = headline(draw, x, y, head, width, head_size)
    y = body(draw, x, y + 6, text, width, body_size)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 34], fill=NAVY)
    d.text((M, 8), "MAKE.FUN  ·  THE WORLD IN ONE PAGE", font=fnt(SANS_B, 15), fill=(255, 255, 255))
    d.text((W - M - 268, 8), "SUNDAY 29 NOVEMBER 2026", font=fnt(SANS_B, 15), fill=GOLD)
    d.text((M, 52), "THE WORLD TODAY", font=fnt(SERIF_B, 66), fill=INK)
    d.text((M, 128), "Sunday, 29 November 2026  —  the day's world news, in one image", font=fnt(SERIF, 22), fill=SLATE)
    rule(d, M, 164, W - 2 * M, INK, 3)
    rule(d, M, 170, W - 2 * M, RED, 1)

    y = 184
    y = kicker(d, M, y, "EUROPE  ·  ELECTIONS  ·  MADRID")
    y = headline(d, M, y, "Spain votes in snap election as far right eyes power", W - 2 * M, 38)
    ly = y + 10
    body(d, M, ly, "Spaniards voted on Sunday in a snap general election, with polls putting the conservative People's Party first but short of a majority. The PP would need the far-right Vox party to govern, a first for the far right in national government since Spain's return to democracy.", 560, 18)
    ballot_box(d, M + 584, ly, 368, 140)
    rule(d, M, 448, W - 2 * M, INK, 2)

    y = 462
    colw = 452
    tanker(d, M, y, colw, 88)
    story(d, M, y + 100, colw,
          "MIDDLE EAST  ·  RIYADH",
          "Pakistan troops head to Saudi Arabia",
          "Pakistan said it had deployed troops to Saudi Arabia as Houthi attacks mount. Saudi defences intercepted missiles aimed at Riyadh. Iran said two tankers struck mines in the Strait of Hormuz.")
    rx = M + 500
    drone(d, rx, y, colw, 88)
    story(d, rx, y + 100, colw,
          "WAR IN UKRAINE  ·  KYIV",
          "Russia claims 1,246 drones downed in a night of strikes",
          "Russia said it shot down 1,246 Ukrainian drones overnight, among the highest counts of the war, as its own strikes killed at least 10 people across Ukraine.")
    rule(d, M, 752, W - 2 * M, INK, 2)

    y = 766
    cw = 292
    gap = 34
    story(d, M, y, cw,
          "ISRAEL  ·  JERUSALEM",
          "Netanyahu offers Eisenkot a shared premiership",
          "Netanyahu met rival Gadi Eisenkot to discuss a rotating premiership.", 20, 14)
    story(d, M + cw + gap, y, cw,
          "CLIMATE  ·  SOUTH AMERICA",
          "El Nino rains flood Peru and Ecuador; 34 dead",
          "Torrential El Nino rain flooded coastal cities from Ecuador into Peru; at least 34 people died in Ecuador.", 20, 14)
    story(d, M + 2 * (cw + gap), y, cw,
          "HEALTH  ·  AFRICA",
          "Uganda begins Africa's first mRNA Ebola trial",
          "Uganda started the continent's first trial of an mRNA vaccine against the Bundibugyo Ebola strain.", 20, 14)
    rule(d, M, 926, W - 2 * M, RED, 2)

    y = 938
    d.text((M, y), "ALSO TODAY", font=fnt(SANS_B, 14), fill=RED)
    items = [
        "Myanmar strikes kill 60+, including at a wedding",
        "US Air Force cloud platform breached",
        "Spain turnout 45.5% by 2pm, up on 2023",
        "Mike Love of the Beach Boys dies at 85",
        "Taiwan local polls: ruling party doubles mayors",
        "6.7 quake hits Kamchatka",
        "Spain reach Davis Cup final, 2-0 over Britain",
    ]
    per = "   ·   ".join(items)
    lines = wrap(d, per, fnt(SANS, 13), W - 2 * M - 118)
    tx = M + 118
    for line in lines[:3]:
        d.text((tx, y), line, font=fnt(SANS, 13), fill=SLATE)
        y += 17
    d.text((M, 1002), "Sources: Reuters, Al Jazeera, AP, AFP, BBC, Dawn, The National  ·  All events of Sunday 29 November 2026",
           font=fnt(SANS, 12), fill=GREY)

    if len(sys.argv) > 1:
        path = sys.argv[1]
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    else:
        out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "entry.png")
    img.save(path, format="PNG")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
