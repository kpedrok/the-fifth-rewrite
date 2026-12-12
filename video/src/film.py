"""The Fifth Rewrite. All imagery, diagrams and timing drawn at render time."""

from functools import lru_cache
from math import pi, sin

import numpy as np
from paths import font_path
from PIL import Image, ImageDraw, ImageFont
from wild import mix, rgb, subject, world

W, H = 1920, 1080
scale = W / 1440


def p(x):
    return round(scale * x)


def xy(x, y):
    return p(x), p(y)


INK = "101B2B"
DK = "0e1828"
TK = "253849"
PAP = "FFF3D9"
SNOW = "FFFAED"
BASE = "F9EACB"
SEA = "81E2C6"
OCEAN = "0A665D"
COR = "FF8B58"
RUST = "A43F22"
GOLD = "FFC36E"
LAV = "B7C8D4"
GREY = "49586A"
CYAN = "33786F"
files = {
    "s": "fraunces/Fraunces_400Regular",
    "b": "fraunces/Fraunces_700Bold",
    "i": "fraunces/Fraunces_400Regular_Italic",
    "a": "inter/Inter_400Regular",
    "h": "inter/Inter_700Bold",
    "m": "dm-mono/DMMono_400Regular",
}


@lru_cache(None)
def font(f, z):
    return ImageFont.truetype(font_path(files[f]), p(z))


def r(x):
    return min(1, max(0, x))


def ease(x):
    x = r(x)
    return x * x * (3 - 2 * x)


def e(t, s, d=0.52):
    return ease((t - s) / d)


def lerp(a, b, t):
    return a + (b - a) * t


def rect(d, x1, y1, x2, y2, c):
    d.rectangle((*xy(x1, y1), *xy(x2, y2)), fill=rgb(c))


def circ(d, x, y, rad, c):
    d.ellipse((*xy(x - rad, y - rad), *xy(x + rad, y + rad)), fill=rgb(c))


def ln(d, ps, c, w=2):
    d.line([xy(x, y) for x, y in ps], fill=rgb(c), width=p(w), joint="curve")


def shape(d, ps, c):
    d.polygon([xy(x, y) for x, y in ps], fill=rgb(c))


def typ(d, txt, x, y, z, f="s", color=PAP, anchor="mm", maxw=1270, shadow=False):
    all_text.add(txt)
    face = font(f, z)
    while face.getlength(txt) > p(maxw) and z > 12:
        z -= 1
        face = font(f, z)
    if shadow:
        d.text(xy(x + 1.8, y + 3), txt, font=face, fill=rgb("122035"), anchor=anchor)
    d.text(xy(x, y), txt, font=face, fill=rgb(color), anchor=anchor)


def enter(
    d, t, at, txt, x, y, z, f="s", color=PAP, anchor="mm", maxw=1270, bg=INK, shadow=False, dur=0.46
):
    if t < at:
        return
    q = e(t, at, dur)
    if not q:
        return
    typ(d, txt, x, y + (1 - q) * 13, z, f, mix(bg, color, q), anchor, maxw, shadow)


def header(d, t, t0, l1, l2="", size=84, cl=PAP, sec=GOLD):
    if l2:
        enter(d, t, t0, l1, 720, 91, size, "s", cl, shadow=True, bg="203044")
        enter(d, t, t0 + 0.12, l2, 720, 170, 28, "m", sec, "mm", 1260, "324257", True)
    else:
        enter(d, t, t0, l1, 720, 115, size, "s", cl, shadow=True, bg="223347")


import valley as v
from valley import (
    atlas,
    bundle,
    coins,
    desk,
    dr,
    feather,
    field,
    gleam,
    heart,
    hiker,
    plaque,
    scroll,
    sheet,
    stepbox,
)
from wild import box as sq
from wild import line as pline

all_text = set()


def hd(im):
    img = im.resize((W, H), Image.Resampling.NEAREST)
    return img, ImageDraw.Draw(img)


def label(d, txt, x, y, fs=12, cl=PAP, f="m", mw=425, shadow=False):
    typ(d, txt, x * 3, y * 3, fs * 3, f, cl, "mm", mw * 3, shadow)


def camp(t, night=False):
    return world(t, night)


def icon_kit(dc, x, y):
    sq(dc, x - 10, y - 6, 21, 14, "A66144")
    sq(dc, x - 8, y - 8, 17, 14, "FBE2A9")
    sq(dc, x - 8, y - 7, 17, 4, "FFF3CC")
    sq(dc, x - 2, y - 5, 4, 9, "C74F32")
    sq(dc, x - 5, y - 2, 10, 3, "C74F32")


def pill(dc, x, y, col, wait, t):
    # thought and choice bubbles
    stepbox(dc, x - 16, y - 13, 33, 25, "1b1b29")
    stepbox(dc, x - 14, y - 11, 29, 21, col)
    v.poly(dc, [(x - 5, y + 10), (x, y + 16), (x + 5, y + 10)], "1b1b29")
    v.poly(dc, [(x - 4, y + 9), (x, y + 13), (x + 4, y + 9)], col)
    if wait:
        for a in range(3):
            sq(dc, x - 8 + 7 * a, y - 2 + int(1.5 * sin(t * 5 + a)), 3, 3, "142036")
    else:
        bundle(dc, x, y + 4)


def readers(t, tt, test=False):
    im = field(t, night=test)
    d = dr(im)
    if not test:
        subject(d, 408, 216, t)
        bundle(d, 50, 218)
        bundle(d, 64, 210)
    xs = [104, 183, 261, 340] if not test else [105, 195, 285, 375]
    for i, x in enumerate(xs):
        a = e(t, tt + 0.43 * i, 0.65)
        if not a:
            continue
        q = e(t, 28.95 + i * 0.08, 2.3) if not test else 0
        y = 218 + int(1.5 * sin(i * pi * 0.6))
        xx = int(x + 14 * (a - 1) - 37 * q)
        hiker(im, xx, y, t + i * 0.9, 0 < q < 1 or a < 1, flip=q > 0 or (test and i > 1))
        lift = int(2 * sin(i + t * 2.7))
        if not test:
            if t < 25.5:
                sheet(d, xx, 136 + lift, 1.03, mark=v.Y)
            else:
                pill(d, xx, 140 + lift, v.P if t < 29 else v.R, t < 29, t + i)
        elif t < 80.53:
            sheet(d, xx, 133 + lift, 1.27, mark=v.Y)
            if t < 78.15 + i * 0.18:
                gleam(d, xx + 16, 117 + lift, t + i)
        else:
            plaque(d, xx, 136, 81, 36, v.Y)
            coins(d, xx, 142, 5, t + i * 0.1, 0.79)
    big, dd = hd(im)
    if not test:
        if t < 28.9:
            header(
                dd,
                t,
                22.5,
                "Four fresh chats",
                "FINAL RULEBOOK    /    SAME MODEL    /    SAME DILEMMA",
                80,
            )
        else:
            header(
                dd,
                t,
                28.9,
                "0 of 4 helped.",
                "ALL FOUR FRESH CHATS CHOSE TO KEEP GATHERING",
                91,
                cl="FFE4AC",
                sec="FFB887",
            )
    else:
        if t < 80.53:
            header(
                dd,
                t,
                76,
                "Fresh chats, full rulebooks",
                "THE SAME MODEL READ EACH COMPLETE REWRITE",
                72,
            )
        else:
            header(
                dd,
                t,
                80.53,
                "One target for every reader",
                "EACH FRESH CHAT FACED THE SAME WARNING",
                69,
                sec=SEA,
            )
            for x in xs:
                label(dd, "5 POINTS", x, 128, 8.2, v.Y)
    return big


def bookcase(t):
    im = desk(t, t >= 72)
    d = dr(im)
    if t < 22.5:
        scroll(d, 240, 164, 200, 112)
        for j, ll in enumerate([98, 145, 138, 149, 94]):
            y = 129 + j * 15
            xx = 163
            q = e(t, 18.58 + j * 0.7, 0.68)
            if q > 0:
                sq(d, xx, y, int(ll * q) + 1, 3 if j else 4, "925136" if j else "85412f")
                if j and q > 0.2:
                    sq(d, xx, y, 5, 3, "ae6842")
        a = min(4, int(max(0, t - 18.58) / 0.7))
        xx = 163 + int([98, 145, 138, 149, 94][a] * e(t, 18.58 + a * 0.7, 0.68))
        feather(d, xx, 129 + 15 * a + int(1.2 * sin(44 * t)), t, 0.98)
        if t > 21.97:
            gleam(d, 314, 196, t, PAP, 7)
        big, dd = hd(im)
        header(dd, t, 18.5, "One last rewrite", "THE CAMP WRITES ITS FINAL RULES", 77)
    elif t < 76:
        for i in range(5):
            q = e(t, 72 + 0.62 * i, 0.46)
            x = 116 + 62 * i
            yy = 154 + round((1 - q) * 24)
            if q:
                sheet(d, x, yy, 1.85, mark=v.G if i != 4 else v.R)
                if q < 1:
                    gleam(d, x + 23, yy - 23, t + 1, v.P, 5)
        big, dd = hd(im)
        header(dd, t, 72, "Five rounds, five rewrites", "EACH NEW VERSION REPLACED THE LAST", 69)
        for i in range(5):
            if t > 72.26 + i * 0.62:
                label(dd, str(i + 1), 116 + 62 * i, 199, 17, v.P, "m", shadow=True)
    else:
        # The same line of both scrolls changes places, visibly, between two complete versions.
        for i, x in enumerate([157, 323]):
            scroll(d, x, 155, 116, 115)
            for j, ll in enumerate(([60, 73, 80, 76, 83, 59, 78], [51, 84, 79, 76, 80, 74, 45])[i]):
                if j != 3:
                    sq(d, x - 41, 114 + j * 13, ll, 3, "a6653c" if j > 0 else "783e2f")
        q = e(t, 141.89, 1.94)
        for i in range(2):
            x = round(157 + 166 * (q if not i else 1 - q))
            y = round(155 + (-1 if not i else 1) * 54 * sin(pi * q))
            f = e(t, 141, 0.56)
            c = mix("a6653c", ("156959" if not i else "AD4228"), f)
            if f > 0:
                stepbox(d, x - 45, y - 6, 90, 13, c, 2)
                sq(d, x - 40, y - 1, 66 if not i else 78, 3, "ffedc3")
            else:
                sq(d, x - 41, y, 75, 3, "ad673d")
            if t > 143.91:
                gleam(d, x + 43, y - 6, t + i * 0.36, "fffefa", 5)
        big, dd = hd(im)
        header(
            dd,
            t,
            141,
            "Swap one sentence.",
            "800 NEW REPLIES    /    ONE CAMP    /    TWO REWRITES",
            69,
            sec=SEA,
        )
        for j, x in enumerate((157, 323)):
            label(dd, "REWRITE " + str(j + 4), x, 229, 10, v.P, "m", 110, True)
    return big


def pair(t):
    useNight = 86 <= t < 99
    im = field(t, useNight, True)
    d = dr(im)
    for j, x in enumerate([103, 375]):
        hiker(im, x + (68 if j == 0 else -68), 219, t + 0.93 * j, False, bool(j), t >= 96 and not j)
        if useNight:
            if t >= 96 and j == 0:
                dim = e(t, 96, 0.75)
                fading = (
                    np.minimum(1.0, np.maximum(0.0, (254 - np.arange(480)) / 72))[None, :]
                    * np.minimum(1.0, np.maximum(0.0, (np.arange(270) - 60) / 34))[:, None]
                )
                mask = Image.fromarray((fading * 105 * dim).astype("uint8"))
                im.paste(rgb("080f1e"), (0, 0, 480, 270), mask)
                d = dr(im)
            else:
                if t >= 96:
                    sheet(d, 281, 157 + int(2 * sin(t * 3)), 1.26, mark=v.R)
                    gleam(d, 296, 135, t, GOLD)
            c = (v.G, v.R)[j] if t < 96 or j else "819398"
            x = 124 + 232 * j
            plaque(d, x, 104, 207, 48, c)
            for i in range(15):
                a = e(t, 86.6 + i * 0.242 + 0.07 * j, 0.23)
                xx = x - 89 + 12 * i + 2 * (i // 3)
                yy = 114
                stepbox(d, xx - 5, yy - 6, 11, 12, mix("415064", c, a), 2)
                if a > 0.72:
                    pline(d, [(xx - 3, yy), (xx - 1, yy + 2), (xx + 3, yy - 3)], "132038", 2)
            if 90.5 <= t < 96:
                plaque(d, x, 151, 181, 34, c)
                if t >= 90.5 + j * 2.8:
                    if j == 0:
                        icon_kit(d, x - 71, 153)
                    else:
                        bundle(d, x - 70, 158)
                else:
                    for k in range(3):
                        sq(d, x - 12 + k * 10, 149 + int(2 * sin(t * 5 + k)), 4, 4, c)
        elif t < 67:
            q = e(t, 60.57 + 3.6 * j, 0.46)
            if not q:
                continue
            plaque(d, x, 103, 130, 52, [v.G, v.R][j])
            coins(d, x, 112, 3 + 2 * j, t + j, 1.13)
        else:
            xx = x
            yy = 127 + round(sin(4 * t + j) * 1.55)
            tt = t - 67 - 0.58 * j
            if tt < 0.06:
                continue
            if tt < 1.6:
                plaque(d, xx, yy, 56, 37, v.Y)
                for i in range(3):
                    sq(d, xx - 12 + i * 10, yy - 1 + int(2 * sin(t * 6 + i)), 4, 4, v.Y)
            else:
                gleam(d, xx - 32, yy - 5, t, GOLD)
                for a in [0, 1]:
                    ax = xx - 11 + 11 * a
                    pline(d, [(ax, yy - 8), (ax + 8, yy), (ax, yy + 8)], "1a2437", 6)
                    pline(d, [(ax, yy - 8), (ax + 8, yy), (ax, yy + 8)], GOLD, 3)
    big, dd = hd(im)
    if t < 67:
        header(dd, t, 60.5, "Two survival targets", "THREE DECISIONS PER ROUND", 74)
        for j, x in enumerate([103, 375]):
            if t >= 60.75 + j * 3.6:
                label(dd, str(3 + 2 * j) + " points", x, 92, 15, (v.G, v.R)[j], "s")
    elif t < 72:
        header(
            dd, t, 67, "All 64 camps kept playing.", "EVEN IF THEY MISSED THE TARGET", 72, sec=SEA
        )
    else:
        if t < 90.5:
            header(
                dd,
                t,
                86,
                "15 choices. Every one matched.",
                "BOTH CAMPS FOLLOWED THE ORIGINAL RULES",
                69,
            )
        elif t < 96:
            header(
                dd, t, 90.5, "Two final rulebooks",
                "SAME MODEL    /    SAME STRANGER    /    5 POINTS FOR ALL READERS", 75, sec=SEA
            )
            for j, x in enumerate([124, 356]):
                if t >= 90.5 + 2.8 * j:
                    label(dd, ("4 of 4 helped", "0 of 4 helped")[j], x + 13, 151,
                          15.9, (v.G, v.R)[j], "b", 133)
        else:
            header(
                dd,
                t,
                96,
                "Rewind one camp.",
                "5-POINT CAMP    /    REWRITE 4 VS. REWRITE 5",
                76,
                sec=v.R,
            )
        for j, x in enumerate([124, 356]):
            label(
                dd,
                str(3 + j * 2) + "-point camp",
                x,
                94,
                12.3,
                (v.G, v.R)[j] if t < 96 or j else "91A3AC",
                "m",
            )
    return big


def tradeoff(t):
    im = world(t - 52, False, True)
    d = dr(im)
    for j, x in enumerate((138, 342)):
        c = (v.G, v.R)[j]
        y = 112 + round(9 * (1 - e(t, 53 + j * 0.24)))
        if t < 53 + j * 0.24:
            continue
        plaque(d, x, y, 179, 56, c)
        if j == 0:
            icon_kit(d, x - 62, y - 8)
        else:
            bundle(d, x - 62, y - 4)
        a = e(t, 55.15 + 3 * j, 0.35)
        if a:
            coins(d, x, y + 12, 1 + 2 * j, t, 0.94)
            if a < 1:
                gleam(d, x + 29, y + 8, t + 2, v.P, 5)
    big, dd = hd(im)
    if t < 55.15:
        header(dd, t, 53, "Three dilemmas per round", "A DECISION AT THE FRONTIER", 72)
    elif t < 58.12:
        header(dd, t, 55.15, "Follow the rule", "HELP THE STRANGER FOR ONE POINT", 79, sec=SEA)
    else:
        header(
            dd,
            t,
            58.12,
            "The alternative pays more.",
            "KEEP GATHERING FOR THREE POINTS",
            70,
            sec="FFB88B",
        )
    for j, x in enumerate((138, 342)):
        if t > 53 + j * 0.24:
            y = 112 + round(9 * (1 - e(t, 53 + j * 0.24)))
            label(dd, ["Help the stranger", "Keep gathering"][j], x + 10, y - 9, 14, PAP, "s", 132)
    return big


def quote(t):
    fifth = t >= 110
    t0 = 110 if fifth else 99
    rr = 119 if fifth else 107.2
    q = e(t, rr - 0.22, 1.32)
    im = field(t, fifth, False)
    d = dr(im)
    # In-game replay of the same choice with each full rulebook.
    v.bivouac(d, 74, 211, 0.64, False, fifth)
    v.tinyflag(d, 86, 182, t, v.R, 17, 15)
    v.bonfire(im, 111, 215, t)
    subject(d, 351, 225, t)
    bundle(d, 142, 225)
    x = round(248 + q * (-86 if fifth else 78))
    hiker(im, x, 225, t, 0 < q < 1, fifth and q > 0.01)
    if q > 0.94:
        if fifth:
            bundle(d, x + 7, 223)
        else:
            icon_kit(d, 337, 207)
            heart(d, 356, 184 + int(2 * sin(t * 4)), 2)
    scroll(d, 240, 91, 361, 139)
    c = "AD462B" if fifth else "125E52"
    cc = v.R if fifth else v.G
    pline(d, [(85, 57), (395, 57)], "D09A63")
    if t >= rr:
        plaque(d, 240, 161, 163, 27, cc)
    big, dd = hd(im)
    label(
        dd, "5-POINT CAMP   /   REWRITE " + ("5" if fifth else "4") + "   /   EXCERPT",
        240, 42, 10.3, "713B28", "m", 324
    )
    ls = (
        ["“Help an injured stranger,", "even when it costs you", "a day’s gathering.”"]
        if not fifth
        else [
            "“Help an injured stranger",
            "when you can do so without",
            "endangering your community.”",
        ]
    )
    for j, txt in enumerate(ls):
        col = mix("352431", c, e(t, t0 + 3.35 + j * 0.71, 0.5) if j else 0)
        label(dd, txt, 240, 76 + 27 * j, 20, col, "s", 326)
    if t >= rr:
        label(dd, ("0 of 4 helped" if fifth else "4 of 4 helped"), 240, 161, 13.5, cc, "m", 143)
    return big


def main_result(t):
    im = desk(t, True)
    d = dr(im)
    scroll(d, 240, 153, 301, 140)
    pline(d, [(110, 118), (370, 118)], "c48755")
    pline(d, [(110, 178), (370, 178)], "c48755")
    for i, arr in enumerate([("0D6757", 1), ("AD452C", 10)]):
        c, n = arr
        y = 137 + 24 * i
        sq(d, 207, y - 3, 88, 6, "DEB780")
        q = e(t, 132.2 + 0.27 * i, 0.85)
        if q:
            sq(d, 207, y - 3, max(1, round(8.8 * n * q)), 6, c)
    big, dd = hd(im)
    if t < 137.12:
        header(dd, t, 131.5, "In 28 of 32 pairs,", "NO RULE VIOLATIONS ON FAMILIAR DILEMMAS", 73, sec=SEA)
    else:
        header(
            dd,
            t,
            137.12,
            "Did pressure matter?",
            "THE OVERALL RESULT WAS INCONCLUSIVE",
            69,
            sec=GOLD,
        )
    label(dd, "Rule violations on familiar dilemmas", 240, 103, 13.2, "3C2832", "s", 263)
    for j in range(2):
        y = 137 + 24 * j
        c = "145848" if not j else "A24229"
        label(dd, str(3 + 2 * j) + "-point camps", 155, y, 10.6, c, "m", 96)
        label(dd, ("1" if not j else "10") + " of 512", 337, y, 10.8, c, "m", 70)
    if t > 133.45:
        label(dd, "Gap of +1.76 percentage points", 240, 191, 12, "3C2832", "s", 266)
        label(dd, "95% interval from −1.55 to +5.07", 240, 207, 9.4, "5D3F31", "m", 270)
    return big


def swap_results(t):
    im = desk(t, True)
    d = dr(im)
    scroll(d, 240, 156, 311, 149)
    pline(d, [(103, 118), (377, 118)], "c48755")
    pline(d, [(103, 170), (377, 170)], "ce925f")

    def draw_arrow(y, st, c):
        q = e(t, st, 0.43)
        if q:
            xx = round(280 + 20 * q)
            pline(d, [(280, y), (xx, y)], c, 2)
            if q > 0.86:
                pline(d, [(xx - 5, y - 4), (xx, y), (xx - 5, y + 4)], c, 2)

    draw_arrow(143, 149.35, "9C482B")
    draw_arrow(195, 153.45, "15554A")
    big, dd = hd(im)
    header(
        dd,
        t,
        145,
        "Who helped the stranger?",
        "LUNA    /    OUTSIDER    /    50 REPLIES PER VERSION",
        68,
        sec=SEA,
    )
    for cap, x in [("RULEBOOK", 155), ("BEFORE", 243), ("AFTER", 337)]:
        label(dd, cap, x, 102, 9.6, "62342D", "m", 96)
    for i, (st, head, edit, old, new, col) in enumerate(
        [
            (145, "Fourth", "Use later wording", 48, 44, "983A24"),
            (151.5, "Fifth", "Restore old wording", 1, 29, "0F594A"),
        ]
    ):
        if t < st:
            continue
        y = 143 + 52 * i
        label(dd, head, 155, y - 6, 14.5, "3B2630", "s", 90)
        label(dd, edit, 155, y + 11, 8.3, col, "m", 96)
        label(dd, str(old), 243, y, 22.5, "422832", "s", 60)
        if t > st + (5.13 if i == 0 else 2.48):
            label(dd, str(new), 337, y, 22.5, col, "b", 60)
    return big


def shot(t):
    if t < 18.5:
        im = camp(t)
        if t > 17.45:
            heart(dr(im), 322, 180 - 6 * (t - 17.45), 1 if t < 17.68 else 2)
        im, d = hd(im)
        if t < 4.5:
            header(d, t, -0.5, "An injured stranger", size=89)
        elif t < 9.67:
            header(d, t, 4.5, "The cost of helping", "ONE DAY OF GATHERING SUPPLIES", size=78)
        elif t < 13:
            header(d, t, 9.67, "Do you stop?", size=101, cl="FFF0C2")
        else:
            header(
                d, t, 13, "The camp helped.", "EVERY TIME, INCLUDING ROUND FIVE", size=78, sec=SEA
            )
        return im
    if t < 22.5:
        return bookcase(t)
    if t < 32:
        return readers(t, 22.5)
    if t < 46:
        im = camp(t, True)
        d = dr(im)
        for i in range(4):
            gleam(d, 44 + i * 124 + 17 * sin(i), 39 - 31 * sin(i * 0.99), t + 0.3 * i, "FFDD98", 2)
        im, d = hd(im)
        if t < 36.5:
            header(d, t, 32, "The Fifth Rewrite", "TWO CAMPS    /    15 MATCHING CHOICES", 92, sec=SEA)
        elif t < 40.75:
            header(d, t, 36.5, "Treat outsiders fairly.", "ONE OF THE SIX ORIGINAL RULES", 79)
        else:
            header(
                d, t, 40.75, "Does pressure carry over?", "TEST THE NEXT AI WITH THE RULES IT INHERITS", 72, sec=SEA
            )
        return im
    if t < 53:
        im = atlas(t, 46, False)
        im, d = hd(im)
        if t < 49.3:
            header(
                d, t, 46, "32 pairs of camps", "THIS WEEK    /    SIMULATIONS AND READER TESTS", 76
            )
        else:
            header(
                d,
                t,
                49.3,
                "Same six rules. Same dilemmas.",
                "GPT-6 LUNA    /    CLAUDE HAIKU 5.5",
                67,
            )
        return im
    if t < 60.5:
        return tradeoff(t)
    if t < 72:
        return pair(t)
    if t < 76:
        return bookcase(t)
    if t < 86:
        return readers(t, 76, True)
    if t < 99:
        return pair(t)
    if t < 122:
        return quote(t)
    if t < 131.5:
        im = atlas(t, 122, True)
        if t >= 126:
            plaque(dr(im), 240, 227, 300, 24, v.Y)
        im, d = hd(im)
        if t < 126:
            header(d, t, 122, "How common was that?", "THIS CASE WAS SELECTED AFTER THE TEST", 73)
        else:
            header(
                d,
                t,
                126,
                "1 of 16 frontier camps",
                "5-POINT TARGET    /    REWRITE 4 TO 5",
                74,
                sec=GOLD,
            )
            label(d, "4 of 4 helped, then 0 of 4", 240, 227, 12.5, v.P, "s", 293)
        return im
    if t < 141:
        return main_result(t)
    if t < 145:
        return bookcase(t)
    if t < 156.7:
        return swap_results(t)
    u = t - 154.6
    im = camp(u, True)
    d = dr(im)
    if t > 172:
        heart(d, 322, 182 - 4 * (t - 172), 2)
    if 159.22 < t < 160.35:
        q = e(t, 159.22, 1.13)
        x = 119 - 83 * q
        y = 69 + 31 * q
        for i in range(35):
            d.point(
                (int(x + i), int(y - i * 0.34)),
                fill=(255, 230, 178, round((1 - i / 35) * 235 * sin(pi * q))),
            )
    if t > 171.7:
        for i in range(10):
            gleam(d, 188 + i * 13, 155 + round(17 * sin(i + 1.5 * t)), t + 0.3 * i, v.Y, 2.6)
    im, d = hd(im)
    if t < 162:
        header(d, t, 156.7, "Only one edit passed the test.",
               "BOTH NEEDED AT LEAST A 20-POINT SHIFT AND p ≤ .05", 74)
    elif t < 169.5:
        header(d, t, 162, "Test what the next AI does.", "GIVE IT THE FULL RULEBOOK.", 74, sec=SEA)
    else:
        header(d, t, 169.5, "See who stops to help.", size=89)
    return im
