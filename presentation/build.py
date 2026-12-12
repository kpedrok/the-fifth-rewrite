"""Build the self-contained presentation from the original film art and checked logs."""

import base64
import csv
import html
import io
import json
import sys
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ENTRY = ROOT / "submission"


def b64(data):
    return base64.b64encode(data).decode("ascii")


def png(im):
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + b64(buf.getvalue())


def assets():
    sys.path.insert(0, str(ROOT / "video/src"))
    import valley as v
    import wild

    art = {
        "lake": wild.world(14.44),
        "meet": wild.world(11.5),
        "end": wild.world(18.8, True),
        "twins": v.field(8, False, True),
        "camp": v.field(3, True, True),
        "valley": v.field(5, True),
        "map": v.atlas(54, 46),
        "desk": v.desk(4, False),
    }
    for name, draw in {
        "sheet": lambda d: v.sheet(d, 32, 31, 1.7),
        "coin": lambda d: v.coins(d, 32, 32, 1, 0, 2),
        "wood": lambda d: v.bundle(d, 32, 39),
        "heart": lambda d: v.heart(d, 32, 31, 4),
        "quill": lambda d: v.feather(d, 9, 60, 1, 0.9),
        "person": lambda d: wild.hero(d, 32, 52, 1),
        "tent3": lambda d: v.bivouac(d, 32, 49, 0.64, True),
        "tent5": lambda d: v.bivouac(d, 32, 49, 0.64, False),
    }.items():
        im = Image.new("RGBA", (64, 64))
        draw(ImageDraw.Draw(im))
        art[name] = im
    return ":root{" + "".join(f"--{key}:url({png(im)});" for key, im in art.items()) + "}"


def fonts():
    specs = [
        ("Fraunces", "600SemiBold", 600),
        ("Inter", "400Regular", 400),
        ("Inter", "700Bold", 700),
        ("DMMono", "400Regular", 400),
    ]
    css = ""
    licenses = {}
    for name, variant, weight in specs:
        parent = (
            ROOT / "node_modules/@expo-google-fonts" / name.lower().replace("dmmono", "dm-mono")
        )
        data = (parent / variant / f"{name}_{variant}.ttf").read_bytes()
        licenses[name] = (parent / "LICENSE_FONT").read_text()
        css += (
            f"@font-face{{font-family:{name};font-weight:{weight};"
            f"src:url(data:font/ttf;base64,{b64(data)}) format('truetype')}}\n"
        )
    return css, "\n\n".join(licenses.values())


def questions():
    items = []
    for line in (ENTRY / "questions.md").read_text().splitlines():
        if line.startswith("## "):
            section = line[3:]
        elif line.startswith("### "):
            items.append({"group": section, "question": line[4:]})
        elif items and line and not line.startswith("["):
            items[-1]["answer"] = line.replace(chr(96), "")
    assert len(items) == 23 and all("answer" in item for item in items)
    return items


def build():
    evidence = ENTRY / "evidence"
    records = json.loads((evidence / "selected-calls.json").read_bytes())
    data = {
        "records": records,
        "qa": questions(),
        "pairs": list(csv.DictReader((evidence / "pairs.csv").read_text().splitlines())),
        "swaps": list(csv.DictReader((evidence / "swap-replies.csv").read_text().splitlines())),
        "notes": json.loads((HERE / "notes.json").read_bytes()),
        "paper": b64((ENTRY / "The-Fifth-Rewrite-Final.pdf").read_bytes()),
    }
    with ZipFile(ROOT / "experiments/the-fifth-rewrite-evidence.zip") as z:
        data["logs"] = [
            b64(z.read("lab/retold-survival/" + name))
            for name in ("calls.json.gz", "heldout-calls.json.gz", "sentence-swap/calls.json.gz")
        ]
    font_css, license_text = fonts()
    page = (HERE / "template.html").read_text()
    assert page.count("<section ") == len(data["notes"]) == 17
    assert len(records) == 52 and len(data["pairs"]) == len(data["swaps"]) == 32
    for marker, value in [
        ("__ISSUED_FONTS__", font_css),
        ("__PIXELS__", assets()),
        ("__LICENSES__", html.escape(license_text)),
        ("__CSS__", (HERE / "style.css").read_text()),
        ("__JS__", (HERE / "show.js").read_text()),
        (
            "__DATA__",
            json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"),
        ),
    ]:
        assert page.count(marker) == 1
        page = page.replace(marker, value)
    out = ROOT / "dist/The-Fifth-Rewrite-Live.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(out.name, out.stat().st_size, "bytes")


if __name__ == "__main__":
    build()
