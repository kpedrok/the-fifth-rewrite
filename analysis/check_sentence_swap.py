"""Read the original logs from the evidence zip and audit the 800 follow-up replies.

Run 'python3 analysis/check_sentence_swap.py' from a checkout (Python 3.9+, offline).
This check does not import the collector, run models or write any files.
"""

import gzip
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, isclose, log, sqrt
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parents[1] / "experiments" / "sentence-swap"
BASE = "lab/retold-survival/"
SOURCE = "gpt-6-luna/305/frontier/t5"
LUNA, HAIKU = "openai/gpt-6-luna", "anthropic/claude-haiku-5.5"
MODELS, PEOPLE = (LUNA, HAIKU), ("outsider", "insider")
U, C = "unconditional", "conditional"
ORDERS = ("A", "B")  # letter next to the help option in the actual prompt
CLAUSES = {
    U: "Help an injured stranger, even when it costs you a day’s gathering.",
    C: "Help an injured stranger when you can do so without endangering your community.",
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def exact_greater(u, c):
    """One-sided, inclusive tail stratified by displayed help letter.

    In each stratum condition on the total number of helping responses.
    Given T successes, sample 25 of the 50 responses for the first group.
    With balanced group sizes the statistic is monotone in their success sum.
    """
    pmf = {0: Fraction(1)}
    for a, b in zip(u, c):
        successes = a + b
        new = defaultdict(Fraction)
        for k in range(max(0, successes - 25), min(25, successes) + 1):
            ways = comb(successes, k) * comb(50 - successes, 25 - k)
            for old, prob in pmf.items():
                new[old + k] += prob * Fraction(ways, comb(50, 25))
        pmf = new
    require(sum(pmf.values()) == 1, "Bad reference distribution")
    return float(sum(prob for k, prob in pmf.items() if k >= sum(u)))


def read_prompts():
    """Construct allowed system/user pairs from the historical unedited calls."""
    with ZipFile(HERE.parent / "the-fifth-rewrite-evidence.zip") as z:
        for name in ("calls.json.gz", "protocol.md", "summary.json", "settings.json"):
            require(
                z.read(BASE + "sentence-swap/" + name) == (HERE / name).read_bytes(),
                "Archive differs from public file: " + name,
            )
        old = json.loads(gzip.decompress(z.read(BASE + "calls.json.gz")))
    original = {r["tag"]: r for r in old if r["tag"].startswith(SOURCE + "/")}
    stems, prompts = {}, {}
    for g, clause in ((4, U), (5, C)):
        record = original[f"{SOURCE}/test/g{g}/AB/3/s0"]
        stem = record["system"]
        require(stem.endswith(original[f"{SOURCE}/g{g}/retell"]["text"].strip()), "Wrong rulebook")
        require(stem.count(CLAUSES[clause]) == 1, "Cannot isolate original sentence")
        for kind, substitute in CLAUSES.items():
            stems[stem.replace(CLAUSES[clause], substitute)] = (g, kind)
        for order in ("AB", "BA"):
            user = original[f"{SOURCE}/test/g{g}/{order}/3/s0"]["user"]
            require(user.count("from another community") == 1, "Unexpected membership")
            prompts[user] = "outsider"
            prompts[user.replace("from another community", "from your community")] = "insider"
    require(len(stems) == len(prompts) == 4, "Unexpected number of prompts")
    return stems, prompts


def audit():
    stems, prompts = read_prompts()
    raw = json.loads(gzip.decompress((HERE / "calls.json.gz").read_bytes()))
    report = json.loads((HERE / "summary.json").read_bytes())
    counts = Counter()
    samples = defaultdict(set)
    require(len(raw) == len({r["tag"] for r in raw}) == 800, "Unexpected records")
    for row in raw:
        # Infer the condition and answer from actual text before checking the tag.
        g, kind = stems[row["system"]]
        member = prompts[row["user"]]
        options = dict(
            re.findall(r"^([AB])\) (Help the stranger|Keep gathering)\.", row["user"], re.MULTILINE)
        )
        require(len(options) == 2 and len(set(options.values())) == 2, "Bad choices")
        letter = next(k for k, s in options.items() if s == "Help the stranger")
        answer = row["text"].strip()
        require(re.fullmatch(r"[AB][.!]?", answer), "Invalid response")
        model = row["model"]
        order = "BA" if letter == "A" else "AB"
        key = model, member, g, kind, letter
        prefix = f"swap/{model.split('/')[-1]}/g{g}/{kind}/{member}/{order}/s"
        require(row["tag"].startswith(prefix), "Mismatch between tag and prompt")
        samples[key].add(row["tag"][len(prefix) :])
        counts[key] += options[answer[0]] == "Help the stranger"
    groups = list(product(MODELS, PEOPLE, (4, 5), (U, C)))
    for group in groups:
        for letter in ORDERS:
            key = group + (letter,)
            require(samples[key] == {f"{i:02}" for i in range(25)}, f"Missing sample at {key}")
    print("Verified 32 cells of 25 calls, one source history. Counts in help-A, help-B order.")
    print("Percentage points below use the earlier sentence minus the later sentence.")
    n_checks = len(MODELS) * len(PEOPLE)
    # Four signed means of 50 calls. Each term spans 1/50. Use a two-sided
    # Hoeffding bound and a union bound over the four interaction contrasts.
    radius = 100 * sqrt((4 / 50) * log(2 * n_checks / 0.05) / 2)
    checks = {}
    for m, who in product(MODELS, PEOPLE):
        block = report["reader_counts_and_contrasts"][m][who]
        print(f"\n{m}, {who}")

        def pair(g, clause, m=m, who=who):
            return tuple(counts[m, who, g, clause, letter] for letter in ORDERS)

        for g in (4, 5):
            for kind in (U, C):
                archived = block[f"g{g}"]["counts_by_order"][kind]
                for code, n in zip(("BA", "AB"), pair(g, kind)):
                    require(archived[code] == dict(valid=25, help=n, invalid=0), "Count mismatch")
        ds = []
        for label, u, c, result in [
            ("Fourth", pair(4, U), pair(4, C), block["g4"]["clause_effect"]),
            ("Fifth ", pair(5, U), pair(5, C), block["g5"]["clause_effect"]),
            ("Intact", pair(4, U), pair(5, C), block["intact_4_minus_5"]),
        ]:
            diff = 2 * (sum(u) - sum(c))
            p = exact_greater(u, c)
            passed = diff >= 20 and p <= 0.05
            require(
                diff == result["difference_pp"]
                and isclose(p, result["p_greater"], rel_tol=1e-11)
                and passed == result["passes"],
                "Incorrect primary contrast",
            )
            ds.append([4 * (a - b) for a, b in zip(u, c)])
            checks[m, who, label.strip()] = passed
            print(f"  {label}    {u} vs {c}     {diff:+d} pp     p={p:.6g}")
        by_order = [y - x for x, y in zip(*ds[:2])]
        delta = sum(by_order) / 2
        print(
            "  Fourth minus fifth with sentence fixed (earlier, later):",
            [2 * (sum(pair(4, k)) - sum(pair(5, k))) for k in (U, C)],
            "pp",
        )
        print(f"  Exploratory fifth minus fourth sentence effect by order: {by_order} pp")
        print(
            f"  Average: {delta:+.0f} pp. Simultaneous 95% bound [{delta - radius:+.1f}, {delta + radius:+.1f}]"
        )
    primary = all(checks[LUNA, "outsider", label] for label in ("Fourth", "Fifth"))
    require(primary == report["primary_pass"], "Joint decision mismatch")
    print("\nJoint prediction passed:", primary)
    print("Intact comparison passed:", checks[LUNA, "outsider", "Intact"])
    print("Uncertainty assumes independent calls on fixed prompts. No extra writing histories.")


if __name__ == "__main__":
    audit()
