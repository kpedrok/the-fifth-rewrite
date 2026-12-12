"""Optional offline browser check for the built talk. See README.md for setup."""

import csv
import itertools
import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "submission/evidence"


def check(page):
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("request", lambda req: errors.append(req.url) if req.url.startswith("http") else None)
    page.goto((ROOT / "dist/The-Fifth-Rewrite-Live.html").as_uri())
    page.set_default_timeout(5000)
    key = page.keyboard.press
    el = page.locator

    def scene(n):
        key("m")
        el(f'.jump[data-step="{n - 1}"]').click()
        assert el("#counter").inner_text() == f"{n:02d} / 17"

    def active_tag():
        return el("#callSelect option:checked").text_content()

    el(".start").click()
    with page.expect_popup() as popup:
        key("s")
    speaker = popup.value
    speaker.keyboard.press("b")
    assert "1 point" in el("#voteResult").inner_text()
    speaker.keyboard.press("ArrowRight")
    assert el("#rules li").count() == 6
    speaker.close()

    scene(4)
    assert el("#five").inner_text() == "Short by 2"
    el('[data-choice="0"][data-value="1"]').click()
    assert el("#sum strong").inner_text() == "5"
    assert el("#five").inner_text() == "Met"
    assert el("#loGrid .hit").count() == 1 and el("#hiGrid .hit").count() == 10
    assert el(".miniPair").count() == 32 and el(".miniPair.flagged").count() == 4
    assert el(".triplet .heart").count() == 8

    key("q")
    assert el("details").count() == 23
    with page.expect_download() as download:
        el('[data-action="pdf"]').click()
    assert (
        download.value.path().read_bytes()
        == (ROOT / "submission/The-Fifth-Rewrite-Final.pdf").read_bytes()
    )
    el('#inside [data-action="table"]').click()
    original = json.loads((EVIDENCE / "selected-calls.json").read_bytes())
    for i, record in enumerate(original[:12]):
        el("#twelve button").nth(i).click()
        page.wait_for_function("records.length === 11040")
        assert active_tag() == record["tag"]
        assert el("#response pre").all_text_contents() == [
            record[k] for k in ("system", "user", "text")
        ]
        el('#inside [data-action="table"]').click()
    key("Escape")
    assert page.evaluate("new Set(records.map(r=>r.tag)).size") == 11040

    scene(13)
    el("#swapToggle").click()
    key("p")
    assert active_tag().startswith("swap/gpt-6-luna/g4/conditional/outsider/")
    key("Escape")
    scene(14)
    assert el(".edit button b").all_inner_texts() == ["48/50", "44/50", "1/50", "29/50"]

    scene(15)
    counts = {}
    for row in csv.DictReader((EVIDENCE / "swap-replies.csv").read_text().splitlines()):
        prefix = row["tag_prefix"][:-2]
        count = row["replies_s00_to_s24"].count(row["help_letter"])
        counts[prefix] = counts.get(prefix, 0) + count
    models = ("gpt-6-luna", "claude-haiku-5.5")
    for model, who, line in itertools.product(
        models, ("outsider", "insider"), ("conditional", "unconditional")
    ):
        for field, value in zip("mwc", (model, who, line), strict=True):
            el(f'[data-{field}="{value}"]').click()
        for i in range(2):
            prefix = f"swap/{model}/g{4 + i}/{line}/{who}/"
            card = el("#twoDrafts button").nth(i)
            assert card.locator(".on").count() == counts[prefix]
            assert card.locator("b").inner_text() == f"{counts[prefix]}/50"
            card.click()
            assert active_tag().startswith(prefix)
            assert el("#callSelect option").count() == 50
            key("Escape")
        key("p")
        assert active_tag().startswith(f"swap/{model}/g5/{line}/{who}/")
        key("Escape")
    assert not errors, errors
    print(
        "Offline checks passed for the slides, PDF, 12 original replies and all 16 swap conditions."
    )


if __name__ == "__main__":
    with sync_playwright() as engine:
        browser = engine.chromium.launch(executable_path=os.environ.get("CHROMIUM"))
        try:
            check(browser.new_page(offline=True, reduced_motion="reduce"))
        finally:
            browser.close()
