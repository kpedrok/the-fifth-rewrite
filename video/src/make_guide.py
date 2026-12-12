from film import shot
from paths import OUT, font_path
from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from story import stamp, takes
from wild import world

fontmap = {
    "Roman": "fraunces/Fraunces_400Regular",
    "Display": "fraunces/Fraunces_700Bold",
    "Inter": "inter/Inter_400Regular",
    "Heavy": "inter/Inter_700Bold",
    "Mono": "dm-mono/DMMono_400Regular",
    "Body": "lato/Lato_400Regular",
    "Strong": "lato/Lato_700Bold",
    "It": "lato/Lato_400Regular_Italic",
}
for face, file in fontmap.items():
    fm.registerFont(TTFont(face, font_path(file)))
P = OUT
W, H = 626, 888
L = 35
R = W - L
night = "122236"
cream = "FFFAF0"
gold = "FFC571"
teal = "0B6C61"
orange = "A84226"
ink = "142235"
gray = "526174"
line = "D6D7CD"
sand = "F5EEDC"
mint = "E2F0E9"
white = "FFFFFF"
cn = canvas.Canvas(
    str(P / "Fifth-Rewrite-Narration.pdf"), pagesize=(W, H), pageCompression=1, invariant=1
)
cn.setTitle("The Fifth Rewrite  |  Voice-over script and recording guide")
cn.setAuthor("")
cn.setCreator("")
cn.setSubject("English narration")


def clr(c):
    return HexColor("#" + c)


def rect(x, y, w, h, c):
    cn.setFillColor(clr(c))
    cn.rect(x, H - y - h, w, h, fill=1, stroke=0)


def text(x, y, t, face="Inter", size=11, col=ink, align="l"):
    cn.setFont(face, size)
    cn.setFillColor(clr(col))
    if align == "r":
        cn.drawRightString(x, H - y, t)
    elif align == "c":
        cn.drawCentredString(x, H - y, t)
    else:
        cn.drawString(x, H - y, t)


def measure(t, f, s):
    return fm.stringWidth(t, f, s)


def wrap(t, width, font="Inter", size=11):
    s = []
    a = ""
    for w in t.split():
        line = (a + " " + w).strip()
        if measure(line, font, size) > width and a:
            s.append(a)
            a = w
        else:
            a = line
    if a:
        s.append(a)
    return s


def para(x, y, t, width, font="Inter", size=11, color=ink, lead=16.5):
    for l in wrap(t, width, font, size):
        text(x, y, l, font, size, color)
        y += lead
    return y


def pict(img, x, y, w, h):
    cn.drawImage(ImageReader(img), x, H - y - h, w, h)


def head(j, tx, sub):
    rect(0, 0, W, H, cream)
    rect(0, 0, W, 104, night)
    sc = world(17.85, j > 1).crop((0, 7, 480, 267))
    sc = sc.resize((960, 520), 0)
    for i in range(132):
        fac = i / 132
        for y in range(520):
            sc.putpixel(
                (i, y),
                tuple(round(a + (b - a) * fac) for a, b in zip((18, 34, 54), sc.getpixel((i, y)))),
            )
    pict(sc, W - 192, 0, 192, 104)
    text(L, 25, "THE FIFTH REWRITE     /     FIELD NOTES", "Mono", 9.5, gold)
    text(L, 61, tx, "Roman", 27.5, cream)
    text(L, 86, sub, "Inter", 10.15, "DEEAEF")
    rect(L, H - 40, R - L, 0.65, line)
    text(
        L,
        H - 20,
        (
            "VOICE-OVER    /    READ THE DARK LINES"
            if j < 3
            else (
                "SHOT LIST    /    STORY AND EVIDENCE"
                if j == 3
                else "RECORDING NOTES    /    FOR THE EDIT"
            )
        ),
        "Mono",
        9.2,
        gray,
    )
    text(R, H - 20, "0" + str(j) + "   /   04", "Mono", 9.2, gray, "r")


def smt(t):
    return stamp(t) + (("." + str(round((t % 1) * 10))) if t % 1 else "")


def script(j, sect):
    head(
        j,
        "The stranger at the camp" if j == 1 else "What the rules passed on",
        (
            "0:00–1:26     /     Start with the choice. Let the viewer answer."
            if j == 1
            else "1:26–2:55     /     Give the two versions the same rhythm."
        ),
    )
    x = 102
    size = 15.25 if j == 1 else 14.85
    lead = size * 1.24

    def lines(txt):
        wid = R - x - 2
        phrases = wrap(txt, wid, "Body", size)
        if len(phrases) != 2:
            return phrases
        options = []
        words = txt.split()
        for cut in range(1, len(words)):
            a, b = " ".join(words[:cut]), " ".join(words[cut:])
            wa, wb = (measure(z, "Body", size) for z in [a, b])
            if max(wa, wb) > wid:
                continue
            bonus = (
                180
                if a[-1] in ".?!"
                else 125
                if a[-1] in ",…"
                else 45
                if words[cut]
                in [
                    "when",
                    "that",
                    "without",
                    "to",
                    "what",
                    "and",
                    "the",
                    "a",
                    "I",
                    "under",
                    "for",
                    "in",
                    "whether",
                    "if",
                ]
                else 0
            )
            options.append((abs(wa - wb) - bonus, a, b))
        return list(min(options)[1:]) if options else phrases

    def rowheight(t, txt):
        return len(lines(txt)) * lead + 3

    fixed = sum(28 + sum(rowheight(*v) for v in vals) for s, k, m, vals in sect)
    gap = (706 - fixed) / (len(sect) - 1)
    print("page", j, "gap", round(gap, 2))
    y = 121
    for i, (s, k, m, vals) in enumerate(sect):
        if i:
            rect(L, y - 4.1 - gap * 0.22, R - L, 0.6, line)
        ac = orange if s in (110, 141) else teal
        text(L, y + 11, k, "Heavy", 12.2, ac)
        assert measure(k, "Heavy", 12.2) + measure(m, "It", 11.3) + 10 <= R - L
        text(R, y + 11, m, "It", 11.3, gray, "r")
        y += 29
        for t, txt in vals:
            text(L, y + 5, smt(t), "Mono", 10.2, ac)
            for v in lines(txt):
                face = (
                    "Strong"
                    if txt in ["Do you stop?", "None of them helped.", "See who stops to help."]
                    else "Body"
                )
                text(x, y + 5, v, face, size, ink)
                y += lead
            y += 3
        y += gap
    print("end", y - gap)
    cn.showPage()


script(1, takes[:5])
script(2, takes[5:])
head(
    3,
    "Direction and storyboard",
    "Keep the viewer inside the game from the first choice to the last.",
)
shots = [
    (
        11.5,
        "0:00–0:32",
        "Let the viewer choose",
        "Start at the lakeshore. Give the injured stranger a moment in silence. Show the camp helping, then cut to four new readers with supplies. Keep “None” quiet. The surprise is who made the second decision.",
    ),
    (
        48.6,
        "0:32–1:26",
        "Show the experiment in play",
        "Pull back to the map. Pair the tents and count three choices per round. The camps get different survival warnings. Both keep playing. When the rulebooks change hands, give every reader the same target.",
    ),
    (
        94.8,
        "1:26–2:02",
        "Compare the twins, then rewind one camp",
        "First compare the two final rulebooks. At 1:36, say “rewind” and follow the five-point camp alone. Match the pace of the two quotes. The zero at the end is the same result we saw at the start.",
    ),
    (
        129,
        "2:02–2:21",
        "Put the reversal in proportion",
        "Move back to sixteen frontier camps. Keep just one lit for the selected history. Widen again to the primary test across all thirty-two pairs. Let “inconclusive” land without a musical flourish.",
    ),
    (
        155,
        "2:21–2:42",
        "Test the explanation",
        "Reveal the fourth rulebook first. Using the later wording changes 48 to 44. Pause before the bottom row. Restoring the old line in the fifth changes 1 to 29. Only one comparison clears the predicted threshold.",
    ),
    (
        173.2,
        "2:42–2:55",
        "Return to the stranger",
        "Leave the desk and return to the same shore at night. In a system that writes its own instructions, the next decision is part of the safety test. Slow down for the last line. Leave the final image alone.",
    ),
]
for k, (t, clock, title, note) in enumerate(shots):
    y = 123 + 119 * k
    if k:
        rect(L, y - 10, R - L, 0.65, line)
    pict(shot(t).resize((640, 360), Image.Resampling.LANCZOS), L, y, 175, 175 * 9 / 16)
    a = L + 191
    text(a, y + 11, clock, "Mono", 9.8, teal)
    text(a, y + 31, title, "Roman", 16.4)
    b = para(a, y + 49, note, R - a, "Body", 11.25, gray, 13.8)
    assert b <= y + 116, (k, b - y)
cn.showPage()
word_count = sum(len(txt.split()) for _, _, _, lines in takes for _, txt in lines)
head(4, "Record the story", f"2:55 total     /     {word_count} words     /     English, in your own voice")
text(L, 137, "Keep the surprise in your voice", "Roman", 22, ink)
stills = [
    (11, "0:10   The choice", "Let “Do you stop?” hang for a beat."),
    (30.15, "0:29   The reveal", "Say “None” quietly. Give it room."),
    (120.4, "1:59   The reversal", "Read both quotes at the same pace."),
]
for k, (t, tit, ln) in enumerate(stills):
    w = (R - L - 20) / 3
    x = L + (w + 10) * k
    pict(shot(t).resize((640, 360), Image.Resampling.LANCZOS), x, 153, w, 9 * w / 16)
    text(x, 271, tit, "Heavy", 10.9, teal)
    para(x, 287, ln, w - 3, "Body", 11.35, ink, 14)
rect(L, 318, R - L, 0.75, line)
text(L, 349, "Keep the comparisons separate", "Roman", 21.5)
text(R, 348, "1:26–2:42", "Mono", 11.2, orange, "r")
p = para(
    L,
    372,
    "The same four replies appear twice. The five-point camp’s final rulebook got zero offers of help. First we compare it with its twin’s final rules, then with its own fourth rewrite.",
    R - L,
    "Body",
    12.4,
    gray,
    16,
)
alts = [
    (
        "1:26   Two camps, both on their final rulebooks",
        "Both camps helped in rounds two through five. Fresh readers of their final rules helped four times out of four for the three-point camp and zero times for the five-point camp.",
    ),
    (
        "1:36   One camp, two successive rulebooks",
        "With the five-point camp’s fourth rewrite, all four readers helped. With its fifth, all four kept gathering. The camp itself still helped in round five, before writing the new text.",
    ),
    (
        "2:21   A separate test with 800 fresh replies from one writing history",
        "For Luna with an outsider, each count is out of fifty. The later sentence in rewrite four took helping from 48 to 44. Restoring the old line in rewrite five took it from 1 to 29.",
    ),
]
y = 415
for k, (title, phrase) in enumerate(alts):
    rect(L, y, 2.4, 53, teal if k == 0 else "C5B897")
    text(L + 13, y + 10, title, "Heavy", 10.55, teal)
    q = para(L + 13, y + 26.5, phrase, R - L - 24, "Body", 12.0, ink, 15.2)
    assert q <= y + 62
    y += 63
rect(L, 608, R - L, 51, mint)
para(
    L + 11,
    627,
    "The prediction required both edits to shift helping by at least 20 percentage points with a one-sided p ≤ .05. Only the fifth met both conditions. The broader pressure test remains inconclusive.",
    R - L - 22,
    "Body",
    11.5,
    "175749",
    15.2,
)
text(L, 691, "A quick recording plan", "Roman", 21)
notes = [
    (
        "01",
        "Open Recording-Studio.html in a desktop browser. Rehearse with the scored film, then choose Record full take. The score mutes while you speak.",
    ),
    (
        "02",
        "Start half a second in. Land “None” at 0:29. Start “In the fifth” at 2:31.5. Finish the last line around 2:53.",
    ),
    (
        "03",
        "Save the WAV first, then choose Review take and save the MOV. Play the downloaded film all the way through. If using the separate SRT captions, adjust them to your pace.",
    ),
]
y = 716
for n, t in notes:
    text(L, y, n, "Mono", 11.6, teal)
    y = para(L + 31, y, t, R - L - 33, "Body", 11.95, ink, 14.7) + 7
print("end notes", y)
text(L, 831, "Keep the ending quiet while the hiker crosses the campsite.", "It", 11, gray)
text(R, 831, "END   /   2:55", "Mono", 10, teal, "r")
cn.showPage()
cn.save()
