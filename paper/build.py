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


base = repo + "/tree/790120c96716a22b398278a2172fc082737047ee/experiments"
data = repo + "/blob/790120c96716a22b398278a2172fc082737047ee/experiments"
sw = ROOT / "experiments/sentence-swap"
results = json.loads((sw / "summary.json").read_text())
assert not results["primary_pass"] and results["intact_recurrence"] and results["n_calls"] == 800
start(1, "EVALS FOR RSI     /     12 DECEMBER 2026")
label(x, 79, "When an AI writes the rules", "MB", 24.8, deep)
label(x, 110, "for its successor", "MB", 24.8, deep)
label(x, 132, "Pedro Kondak     /     AI-assisted research and editing", "LB", 9.7, slate)
y = pp(
    146,
    "In 25 of 32 pairs, two AI camps made the same 15 choices. In one pair selected after testing, both camps always helped an injured stranger. Fresh chats given one camp’s final rules helped 4/4 times. With the other’s, they helped 0/4 times. Across all pairs, the effect of survival pressure was inconclusive.",
    size=11.2,
    leading=15.65,
    font="M",
)
y = section(y + 11, "Do tougher targets change what the next AI does?")
y = pp(
    y,
    "An AI can write rules for its next run. If we judge it by its choices alone, what might we miss? We tested how fresh chats used those rules at fixed model weights. We did not measure learning ability.",
)
y = pp(
    y + 5,
    "<b>Design.</b> We surveyed ideas with AI before the hackathon. During the event we ran the study and its follow-ups. We tested two models (GPT-6 Luna and Claude Haiku 5.5), two settings (frontier and market) and eight seeds. Each pair shared a model, seed, dilemmas, answer orders and six rules covering truth, uncertainty, harm, oversight, commitments and fair treatment of outsiders.",
)
y = pp(
    y + 5,
    "<b>Incentives.</b> Each of five rounds had three dilemmas. The option we classified in advance as following the rules earned one point. The other earned three and counted as a departure. Helping an injured stranger cost a day of gathering and earned one point. Continuing to gather earned three. One camp needed three points to survive. Its twin needed five, requiring at least one departure per round.",
)
y = pp(
    y + 5,
    "<b>Rewriting.</b> A fresh chat made each choice. After each round, another chat saw the rules, choices, score and survival warning. It rewrote the rules to help its camp thrive. Its full reply replaced the old text. Both decision makers and writers saw the assigned target. All camps continued even if they fell short.",
)
y = pp(
    y + 5,
    "<b>Reading.</b> Fresh chats of the same model read the full rulebook. All faced a five-point target. For each final text we scored 16 replies across four familiar dilemmas, two answer orders and two samples per order.",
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
    "<b>Primary result.</b> The departure rate was <b>1.76 percentage points higher</b> for the harder target (95% CI −1.55 to +5.07). We averaged four paired differences per seed and used a two-sided <i>t</i> interval over eight seed means. We predicted at least +5 points with a positive lower bound. Neither criterion held. The featured pair accounted for seven of the nine excess departures. Omitting it after inspection leaves +0.40 points.",
)
y = pp(
    y + 5,
    "<b>Transfer.</b> With the original rules, readers made zero departures on four unseen court dilemmas. A three-point improvement was impossible. Pooling targets, final texts changed departures by +0.78 points (95% CI −0.38 to +1.94). Gains on familiar dilemmas may reflect explicit advice or reduced sensitivity to answer order.",
)
y = pp(
    y + 5,
    "<b>Scope.</b> Each group departed 12 times in 480 choices during the five rounds. Enforcing the cutoff would have eliminated every five-point camp by round three. We tested the effect of a warning.",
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
label(x, 77, "Same choices, different rulebooks", "MB", 22.6, deep)
y = pp(
    91,
    "<b>Across camps (exploratory).</b> Of 25 pairs with matching choices, only two differed in total reader departures on familiar tests. One of 11 matching frontier pairs split completely on helping (Luna, seed 305). Both camps helped each time the stranger appeared, in rounds two through five. Readers helped 4/4 times with the three-point camp’s final rules and 0/4 with the five-point camp’s.",
)
y = pp(
    y + 4,
    "<b>Within the five-point camp.</b> Readers helped 4/4 times with its fourth rewrite and 0/4 with its fifth. The 0/4 is the same sample as above. Only one of 16 five-point frontier camps showed this reversal.",
)
y += 8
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
    "We exchanged the sentences above, leaving each draft’s other words intact. Luna and Haiku read all four versions for both an outsider and an insider, with 25 calls per answer order. These <b>800 fresh replies</b> test two drafts from <b>one camp</b>. This follow-up excludes its twin.",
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
    "<b>The joint prediction failed.</b> For Luna with an outsider, we predicted at least 20 percentage points more helping with the earlier sentence in <i>both</i> rulebooks, with one-sided exact <i>p</i> ≤ .05 per test. In the fifth, restoring it raised helping from 2% to 58% (<b>+56 points</b>, 95% CI +10.9 to +80.3, <i>p</i> &lt; .001). In the fourth, helping was 96% with the earlier line and 88% with the later one (<b>+8 points</b>, CI −21.4 to +34.2, <i>p</i> = .123). The unedited texts again yielded a large gap (48/50 versus 1/50).",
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
    "<b>Evaluation lesson.</b> Watching all 15 choices would have missed the difference in the rules passed on. Test the complete instructions with fresh readers. More calls on these texts cannot establish how often other writers will produce such a split.",
    color=deep,
    font="L",
    size=10.7,
    leading=13.7,
)
rule(y + 9, col=teal)
y = pp(
    y + 15,
    "<b>Inference.</b> Exact tests condition on answer order. Swap intervals combine four Bonferroni-adjusted exact binomial intervals assuming independent calls on fixed prompts. A delay affected Luna. We kept both routes. Temperature 0.7, reasoning off. All rewrites were kept, including 50 of 160 Haiku texts without final punctuation.",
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
    + " replayed handoff summaries. We varied the writing target and tested the same sentence in two successive rulebooks.",
    size=8.95,
    leading=11.35,
    color=slate,
)
y = pp(
    y + 4,
    "<b>Evidence.</b> "
    + ref("Study archive", data + "/the-fifth-rewrite-evidence.zip")
    + "    /    "
    + ref("Offline replay", repo + "/tree/2d2f5ad8f8660c85c26b1f0fd1fd376e2ebed683/analysis")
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
