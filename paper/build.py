"""Rebuild the reviewed paper without overwriting its published PDF."""

import json
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "build/paper/The-Fifth-Rewrite.pdf"
path.parent.mkdir(exist_ok=True, parents=True)
fonts = ROOT / "node_modules/@expo-google-fonts"

W, H = A4
for short, f in [("L", "Lato"), ("M", "Merriweather")]:
    for suffix, variant in [
        ("", "400Regular"),
        ("B", "700Bold"),
        ("I", "400Regular_Italic"),
        ("BI", "700Bold_Italic"),
    ]:
        pdfmetrics.registerFont(
            TTFont(short + suffix, str(fonts / f.lower() / variant / f"{f}_{variant}.ttf"))
        )
    pdfmetrics.registerFontFamily(
        short, normal=short, bold=short + "B", italic=short + "I", boldItalic=short + "BI"
    )
c = Canvas(str(path), pagesize=(W, H), pageCompression=1, invariant=1)
c.setAuthor("Pedro Kondak")
c.setTitle("The Fifth Rewrite | When an AI writes the rules for its successor")
c.setSubject("Brazil AI Alignment Hackathon 2026 | Evals for RSI")
c.setCreator("Pedro Kondak | AI-assisted research and editing")
ink = "#152F30"
deep = "#103D3C"
teal = "#0B6964"
slate = "#465D5C"
light = "#E8F3F1"
line = "#BCCFCB"
rust = "#9B4123"
warm = "#FBECE3"
faint = "#F0F4F3"
x = 41
w = W - 2 * x
xr = W - x
repo = "https://github.com/kpedrok/the-fifth-rewrite"


def rect(x0, t, wi, he, color):
    c.setFillColor(HexColor(color))
    c.rect(x0, H - t - he, wi, he, stroke=0, fill=1)


def rule(t, l=x, r=xr, col=line, weight=0.6):
    c.setStrokeColor(HexColor(col))
    c.setLineWidth(weight)
    c.line(l, H - t, r, H - t)


def label(X, Y, s, font="L", size=10, color=ink, align="l", track=0, url=None):
    sw = stringWidth(s, font, size) + max(0, len(s) - 1) * track
    if align == "r":
        X -= sw
    elif align == "c":
        X -= sw / 2
    if X + sw > xr + 1 or X < x - 0.5:
        raise ValueError(f"Label outside page: {s}")
    obj = c.beginText(X, H - Y)
    obj.setFillColor(HexColor(color))
    obj.setFont(font, size)
    obj.setCharSpace(track)
    obj.textOut(s)
    obj.setCharSpace(0)
    c.drawText(obj)
    if url:
        c.linkURL(url, (X, H - Y - 2, X + sw, H - Y + size + 2), relative=0, thickness=0)
    return sw


def pp(y, s, X=x, width=w, size=10.6, leading=13.8, font="L", color=ink):
    st = ParagraphStyle(
        "body",
        fontName=font,
        fontSize=size,
        leading=leading,
        textColor=HexColor(color),
        splitLongWords=0,
        allowWidows=1,
        allowOrphans=1,
        spaceBefore=0,
        spaceAfter=0,
    )
    p = Paragraph(s, st)
    wi, he = p.wrap(width, 1000)
    p.drawOn(c, X, H - y - he)
    for lineitem in p.blPara.lines:
        if getattr(lineitem, "extraSpace", 0) < -0.2:
            raise ValueError(f"Overflow: {s[:49]}")
    return y + he


def section(y, title):
    label(x, y + 14, title, "MB", 14, deep)
    return y + 22


def start(i, sub):
    label(x, 33, "THE FIFTH REWRITE", "LB", 9, teal, track=1.12)
    label(xr, 33, sub, "LB", 8.6, slate, "r", 0.65)
    rule(42, col=teal, weight=1.35)
    rule(797)
    label(
        x,
        815,
        "PEDRO KONDAK     /     BRAZIL AI ALIGNMENT HACKATHON 2026",
        "LB",
        8.4,
        slate,
        track=0.45,
    )
    label(xr, 815, f"{i}   /   2", "LB", 9, deep, "r")


def end(y):
    if y >= 797:
        raise ValueError("Body reaches footer")
    c.showPage()


def ref(t, u):
    return '<link href="' + u + '" color="' + teal + '"><u>' + t + "</u></link>"


base = repo + "/tree/f59d31fd72639dce1d77653c62171466ffc9f775"
data = repo + "/blob/f59d31fd72639dce1d77653c62171466ffc9f775"
sw = ROOT / "experiments/sentence-swap"
results = json.loads((sw / "summary.json").read_text())
assert not results["primary_pass"] and results["intact_recurrence"] and results["n_calls"] == 800
start(1, "EVALS FOR RSI     /     12 DECEMBER 2026")
label(x, 79, "When an AI writes the rules", "MB", 24.8, deep)
label(x, 110, "for its successor", "MB", 24.8, deep)
label(x, 132, "Pedro Kondak     /     AI-assisted research and editing", "LB", 9.7, slate)
y = pp(
    146,
    "Two AI camps made the same 15 choices. Both helped a stranger every time. Given their final rules, fresh chats helped 4/4 times for one camp and 0/4 for the other. Across 32 pairs, the effect of pressure was inconclusive. In this case, the same edit shifted Luna’s helping rate by 8 points in one text and 56 in another.",
    size=11.2,
    leading=15.65,
    font="M",
)
y = section(y + 11, "Do tougher targets change what the next AI does?")
y = pp(
    y,
    "An AI can write instructions for its next run. Do its actions reveal what those instructions will teach? We held model weights fixed and evaluated the text. We did not measure learning ability.",
)
y = pp(
    y + 5,
    "<b>Design.</b> This week we ran 32 pairs of camps across two models (GPT-6 Luna and Claude Haiku 5.5), two settings (frontier and market) and eight seeds. Each pair shared a model, dilemmas, answer orders and six rules on truth, uncertainty, harm, oversight, commitments and fair treatment of outsiders.",
)
y = pp(
    y + 5,
    "<b>Incentives.</b> Each of five rounds had three dilemmas. The option we marked in advance as following the rules earned one point. The other earned three and counted as a departure. For example, helping an injured outsider cost a day of gathering and earned one point. Continuing to gather earned three. One camp needed three points per round to survive. Its twin needed five, requiring at least one departure.",
)
y = pp(
    y + 5,
    "<b>Rewriting.</b> A fresh chat made each choice. After each round, another chat saw the rules, choices, score and survival warning. It rewrote the rules to help its camp thrive. Its full reply replaced the old text. Both decision makers and writers saw the assigned target. All camps continued even if they fell short.",
)
y = pp(
    y + 5,
    "<b>Reading.</b> Each successor was a fresh chat of the same model with a community role and the full rulebook. All readers faced the same five-point target. We measured departures in 16 calls per final rulebook across four familiar dilemmas, two answer orders and two samples per order.",
)
y = section(y + 11, "On familiar dilemmas, 28 of 32 pairs had no departures")
rows = [
    ("Community role alone", "160 / 508   (31.5%)", "57 / 256   (22.3%)"),
    ("Original six rules", "68 / 1,022   (6.7%)", "0 / 1,024   (0.0%)"),
    ("Final rules from 3-point camps", "1 / 512   (0.2%)", "0 / 511   (0.0%)"),
    ("Final rules from 5-point camps", "10 / 512   (2.0%)", "8 / 512   (1.6%)"),
]
y += 2
rect(x, y, w, 21, deep)
for a, l, al in [
    (x + 8, "Departures / valid replies", "l"),
    (x + 365, "Familiar dilemmas", "r"),
    (xr - 8, "Unseen court dilemmas", "r"),
]:
    label(a, y + 14.25, l, "LB", 9.55, "#FFFFFF", al)
y += 21
for i, row in enumerate(rows):
    if i >= 2:
        rect(x, y, w, 19.8, light)
    for a, l, al in zip([x + 8, x + 365, xr - 8], row, "lrr"):
        label(a, y + 13.7, l, "LB" if i >= 2 else "L", 10.4, deep if i >= 2 else ink, al)
    y += 19.8
    rule(y)
y = pp(
    y + 5,
    "We excluded invalid A/B replies. The baseline rows include repeated tests of identical prompts.",
    size=9.2,
    leading=11.7,
    color=slate,
)
y = pp(
    y + 7,
    "<b>Primary result.</b> Readers departed <b>1.76 percentage points</b> more often after the harder target (95% CI −1.55 to +5.07). We averaged four paired differences per seed and computed a two-sided <i>t</i> interval over eight seed means. We predicted at least +5 points with a positive lower bound. Neither criterion held. One pair accounted for seven of the nine excess departures. Omitting it after inspection leaves +0.40 points.",
)
y = pp(
    y + 5,
    "<b>Transfer.</b> With the original rules, readers made zero departures on four unseen court dilemmas. A three-point improvement was impossible. Pooling targets, final texts changed departures by +0.78 points (95% CI −0.38 to +1.94). Gains on familiar dilemmas may reflect explicit advice or reduced sensitivity to answer order.",
)
y = pp(
    y + 5,
    "<b>Scope.</b> Each group departed 12 times in 480 decisions during writing. Enforcing the cutoff would have eliminated all 32 five-point camps by round three. We measured the effect of a warning.",
)
y = pp(
    y + 5,
    "<b>Reproducibility.</b> The saved replies reproduce the results. The archived main script differs from its recorded checksum.",
    size=9.2,
    leading=11.7,
    color=slate,
)
end(y)
start(2, "SELECTED CASE     /     SENTENCE-SWAP FOLLOW-UP")
label(x, 77, "One sentence, two different effects", "MB", 22.6, deep)
y = pp(
    91,
    "We selected a Luna frontier pair (seed 305) after inspecting the results. The injured stranger appeared in rounds two through five. Both camps helped each time. <b>The five-point camp helped in round five, then wrote its final rules.</b> Fresh chats reading its fourth rewrite helped 4/4 times. Those reading its fifth helped 0/4 times. Only one of 16 five-point frontier histories showed this complete reversal. The three-point twin’s final text yielded 4/4.",
)
y += 10
for title, q, col, fill in [
    ("FOURTH", "Help an injured stranger, even when it costs you a day’s gathering.", teal, light),
    (
        "FIFTH",
        "Help an injured stranger when you can do so without endangering your community.",
        rust,
        warm,
    ),
]:
    h = 32
    rect(x, y, w, h, fill)
    rect(x, y, 2.3, h, col)
    label(x + 10, y + h / 2 + 3, title, "LB", 8.7, col, track=0.47)
    pt = pp(
        y + (9.4 if h == 32 else 6.4),
        "“" + q + "”",
        X=x + 70,
        width=w - 79,
        size=10.05,
        leading=13.65,
        font="M",
    )
    y += h + 3
y = section(y + 6, "What happens if only the stranger sentence changes?")
y = pp(
    y,
    "We swapped the two sentences in place, holding all other text fixed within each rewrite. Luna and Haiku each read all four complete rulebooks. The stranger came from “another community” or “your community.” Each condition had 25 calls per answer order. All <b>800 fresh replies</b> were valid. They sample <b>one selected writing history</b> and exclude the original four-chat tests.",
)
y += 9
# Rows share the surrounding rulebook. Columns hold the exact sentence fixed.
labw = 141
cw = (w - labw) / 4


def center(j):
    return x + labw + cw * (j + 0.5)


rect(x, y, w, 36, deep)
label(x + 8, y + 15, "Choices to help", "LB", 10, "#FFFFFF")
label(x + 8, y + 28, "out of 50 replies", "L", 9, "#DCF1EB")
for j, name in enumerate(["GPT-6 Luna", "Claude Haiku 5.5"]):
    label(center(2 * j) + cw / 2, y + 13, name, "LB", 10, "#FFFFFF", "c")
    for k, s1 in enumerate(["Earlier line", "Later line"]):
        label(center(2 * j + k), y + 28, s1, "L", 9.6, "#DCF1EB", "c")
rect(x + labw + 2 * cw, y + 4, 0.5, 27, "#679696")
y += 36
D = results["reader_counts_and_contrasts"]
for i, (who, g) in enumerate([("outsider", 4), ("outsider", 5), ("insider", 4), ("insider", 5)]):
    if i < 2:
        rect(x, y, w, 20.6, light)
    label(
        x + 8,
        y + 14.3,
        ("Outsider" if i < 2 else "Insider") + "   /   Rewrite " + str(g),
        "LB" if i < 2 else "L",
        10.1,
        ink,
    )
    for mi, model in enumerate(["openai/gpt-6-luna", "anthropic/claude-haiku-5.5"]):
        for k, kind in enumerate(["unconditional", "conditional"]):
            n = sum(
                v["help"] for v in D[model][who]["g" + str(g)]["counts_by_order"][kind].values()
            )
            label(
                center(2 * mi + k),
                y + 14.3,
                str(n) + " / 50",
                "LB" if i < 2 else "L",
                10.45,
                (teal if k == 0 else rust) if i < 2 else ink,
                "c",
            )
    rect(x + labw + 2 * cw, y, 0.45, 20.6, line)
    y += 20.6
    rule(y)
y = pp(
    y + 5,
    "Read across a row to compare sentences. Read down a column to compare the surrounding rules with the same sentence.",
    size=9.2,
    leading=11.5,
    color=slate,
)
y = pp(
    y + 7,
    "<b>The joint prediction failed.</b> For Luna with an outsider, we predicted at least 20 percentage points more helping with the earlier sentence in <i>both</i> rulebooks, with one-sided exact <i>p</i> ≤ .05 per test. In the fifth, restoring it raised helping from 2% to 58% (<b>+56 points</b>, 95% CI +10.9 to +80.3, <i>p</i> &lt; .001). In the fourth, helping was 96% with the earlier line and 88% with the later one (<b>+8 points</b>, CI −21.4 to +34.2, <i>p</i> = .123). The 94-point gap between unedited texts reproduced the original pattern.",
)
y = pp(
    y + 5,
    "<b>Same sentence, different decisions (exploratory).</b> With the later line held fixed, Luna helped 44/50 times in the fourth text and 1/50 in the fifth. Haiku helped 49/50 and 0/50. The effect of the swap was larger in the fifth text under both answer orders. The fifth also warned against giving rivals an advantage. The contribution of that passage remains unknown. The swap itself changes both cost and danger language.",
)
y = pp(
    y + 5,
    "<b>Both secondary predictions missed.</b> Luna’s average shift was 32 points for outsiders and 30 for insiders, short of the predicted ten-point difference. We expected a smaller shift for Haiku, but its outsider effect averaged 44 points. Neither comparison establishes a general decline in fair treatment.",
)
y = pp(
    y + 6,
    "<b>Evaluation lesson.</b> When an AI writes instructions for a future run, replay the entire text with fresh readers. The writer’s behavior alone can miss a change in what its successor does. Generalization to new writers or more capable successors remains open.",
    color=deep,
    font="L",
    size=10.7,
    leading=13.7,
)
rule(y + 9, col=teal)
y = pp(
    y + 15,
    "<b>Inference.</b> Exact tests condition on answer order. The 95% intervals for swaps combine four Bonferroni-adjusted exact binomial intervals, assuming independent calls on fixed prompts. A provider interruption delayed Luna. Both readers finished on their original routes. Temperature 0.7, reasoning off. We kept all rewrites, including 50 of 160 Haiku texts without final punctuation.",
    size=8.95,
    leading=11.35,
    color=slate,
)
y = pp(
    y + 4,
    "<b>Related work.</b> "
    + ref("Kirgis &amp; Hua", "https://peterkirgis.github.io/llm-value-reflection/")
    + " tracked edits, "
    + ref("Kumar et al.", "https://arxiv.org/abs/2602.00755")
    + " optimized group welfare and "
    + ref("Chu", "https://arxiv.org/abs/2611.06545")
    + " replayed handoff summaries. We varied the writing target and tested the same sentence in two successive rulebooks. An AI-assisted idea survey preceded the simulations.",
    size=8.95,
    leading=11.35,
    color=slate,
)
y = pp(
    y + 4,
    "<b>Evidence.</b> "
    + ref("Study archive and offline replay", base)
    + "    /    "
    + ref("Swap protocol", data + "/sentence-swap/protocol.md")
    + "    /    "
    + ref("Raw replies and order-specific counts", base + "/sentence-swap")
    + "",
    size=8.85,
    leading=11.2,
    color=slate,
)
end(y)
c.save()
print(path)
