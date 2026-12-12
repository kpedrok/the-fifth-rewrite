"""Read saved model calls directly from the evidence ZIP, offline.

    python3 analysis/lookup.py --prefix gpt-6-luna/305/frontier/t5/test/g5/
    python3 analysis/lookup.py gpt-6-luna/305/frontier/t5/test/g5/AB/3/s0
"""

import argparse
import gzip
import json
from pathlib import Path
from zipfile import ZipFile

ARCHIVE = Path(__file__).resolve().parents[1] / "experiments/the-fifth-rewrite-evidence.zip"
LOGS = ("calls.json.gz", "heldout-calls.json.gz", "sentence-swap/calls.json.gz")


def lookup(tag, prefix=False):
    """Keep every matching record and its source, including any repeated tags."""
    with ZipFile(ARCHIVE) as archive:
        for name in LOGS:
            source = "lab/retold-survival/" + name
            for call in json.loads(gzip.decompress(archive.read(source))):
                key = call["tag"]
                if key == tag or (prefix and key.startswith(tag)):
                    yield {"source": source, "call": call}


def main():
    parser = argparse.ArgumentParser(description="Print all calls with an exact tag as JSON.")
    parser.add_argument("tag", help="Case-sensitive call tag or prefix")
    parser.add_argument("--prefix", action="store_true", help="List tags starting with this prefix")
    args = parser.parse_args()
    matches = list(lookup(args.tag, args.prefix))
    if not matches:
        parser.exit(1, f"No matching calls for {args.tag!r}.\n")
    if args.prefix:
        for tag in sorted(match["call"]["tag"] for match in matches):
            print(tag)
    else:
        print(json.dumps(matches, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
