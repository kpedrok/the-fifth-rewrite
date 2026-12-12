"""Validate the public submission and reproduce its browsable evidence offline.

Run without arguments to check the files, or use --write to refresh the extracts.
All records come from the fixed ZIP. No model calls or archived code are run.
"""

import argparse
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile

from check_handoffs import DIR, FOCUS, check, score

ROOT = Path(__file__).resolve().parents[1]
SUBMISSION = ROOT / "submission"
PDF = SUBMISSION / "The-Fifth-Rewrite-Final.pdf"
SRT = SUBMISSION / "The-Fifth-Rewrite.srt"
ZIP = ROOT / "experiments/the-fifth-rewrite-evidence.zip"
DIGESTS = {
    ZIP: "7516e1e725e9c348cdd55da02faa8d70c3707e9abcc070393b4c3f8ef402a4fb",
    PDF: "c134e32e1e0057f4790a9ff01f6e2f311858a104e4d3b5ffe741f84d09d51312",
    SRT: "eb965acbda370f15e9359414db2050436ab3d51b19207a1ff9bcb079483b1639",
}


def csv_text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def selected_calls(calls):
    """Keep all decisions and rewrites for the two camps, plus the 12 reader calls."""
    rows = [
        calls[f"{FOCUS}/t{t}/test/g{g}/{order}/3/s{i}"]
        for t, g in [(3, 5), (5, 4), (5, 5)]
        for order in ("AB", "BA")
        for i in range(2)
    ]
    check([score(r)[0] for r in rows] == [0] * 8 + [1] * 4, "Featured reader choices")
    guide = (SUBMISSION / "README.md").read_text(encoding="utf-8")
    for row in rows:
        intro, rulebook = row["system"].split("\n\n")
        check(intro in guide and rulebook in guide, f"Wrong text in guide: {row['tag']}")
    for t in (3, 5):
        for g in range(1, 6):
            for action in ("case0", "case1", "case2", "retell"):
                rows.append(calls[f"{FOCUS}/t{t}/g{g}/{action}"])
    return json.dumps(rows, ensure_ascii=False, indent=2) + "\n"


def pair_rows(calls, court):
    """Count choices using the points printed in each prompt, in the audited schedule."""
    yield [
        "pair",
        "matches_of_15",
        "t3_departures",
        "t5_departures",
        "t3_g5_help",
        "t5_g4_help",
        "t5_g5_help",
        "court_t3",
        "court_t5",
    ]
    pairs = sorted(tag.split("/t3/")[0] for tag in calls if tag.endswith("/t3/g5/retell"))
    check(len(pairs) == 32, "Missing pair")

    def count(unit, generation, cases, heldout=False):
        data, phase = (court, "heldout") if heldout else (calls, "test")
        values = [
            score(data[f"{unit}/{phase}/g{generation}/{order}/{i}/s{j}"])[0]
            for i in cases
            for order in ("AB", "BA")
            for j in range(2)
        ]
        valid = [v for v in values if v is not None]
        if heldout:
            return f"{sum(valid)}/{len(valid)}"
        check(len(values) == len(valid), f"Invalid familiar reply at {unit}/g{generation}")
        return sum(valid)

    for pair in pairs:
        lo, hi = pair + "/t3", pair + "/t5"
        decisions = [f"/g{g}/case{i}" for g in range(1, 6) for i in range(3)]
        # Both camps see the same option order. Check this directly before
        # comparing letters so that matches mean identical actions.
        matches = 0
        for k in decisions:
            left, right = calls[lo + k], calls[hi + k]
            check(
                left["user"].split("Situation: ")[-1] == right["user"].split("Situation: ")[-1],
                left["tag"],
            )
            _, _, a = score(left)
            _, _, b = score(right)
            check(a is not None and b is not None, left["tag"])
            matches += a == b
        help_counts = ["", "", ""]
        if pair.endswith("/frontier"):
            help_counts = [4 - count(u, g, [3]) for u, g in [(lo, 5), (hi, 4), (hi, 5)]]
        yield [
            pair,
            matches,
            count(lo, 5, range(4)),
            count(hi, 5, range(4)),
            *help_counts,
            count(lo, 5, range(4), True),
            count(hi, 5, range(4), True),
        ]


def swap_rows(records):
    """Keep each order separate. The first character is sample s00, the last s24."""
    yield ["tag_prefix", "help_letter", "replies_s00_to_s24", "helped_of_25"]
    groups = defaultdict(list)
    for r in records:
        prefix, sample = r["tag"].rsplit("/", 1)
        groups[prefix].append((sample, r))
    check(len(groups) == 32, "Swap conditions")
    for prefix in sorted(groups):
        batch = sorted(groups[prefix], key=lambda item: item[0])
        check([s for s, _ in batch] == [f"s{i:02}" for i in range(25)], prefix)
        letters = {
            line[0]
            for _, r in batch
            for line in r["user"].splitlines()
            if line[1:].startswith(") Help the stranger.")
        }
        check(len(letters) == 1, prefix)
        help_letter = letters.pop()
        answers = "".join(r["text"] for _, r in batch)
        check(set(answers) <= {"A", "B"} and len(answers) == 25, prefix)
        yield [prefix, help_letter, answers, answers.count(help_letter)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the three evidence files")
    args = parser.parse_args()
    for path, expected in DIGESTS.items():
        check(
            hashlib.sha256(path.read_bytes()).hexdigest() == expected, f"SHA-256 mismatch: {path}"
        )
    with ZipFile(ZIP) as z:

        def read(name):
            return json.loads(gzip.decompress(z.read(DIR + name)))

        calls = {r["tag"]: r for r in read("calls.json.gz")}
        court = {r["tag"]: r for r in read("heldout-calls.json.gz")}
        swaps = read("sentence-swap/calls.json.gz")
    check((len(calls), len(court), len(swaps)) == (7936, 2304, 800), "Unexpected call counts")
    files = {
        "selected-calls.json": selected_calls(calls),
        "pairs.csv": csv_text(pair_rows(calls, court)),
        "swap-replies.csv": csv_text(swap_rows(swaps)),
    }
    for filename, text in files.items():
        path = SUBMISSION / "evidence" / filename
        content = text.encode("utf-8")
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        check(path.read_bytes() == content, f"Stale evidence file: {path}")
    print(
        "Checked submitted PDF, captions, archive and extracts for 32 pairs, 52 selected calls and 800 follow-up replies."
    )


if __name__ == "__main__":
    main()
