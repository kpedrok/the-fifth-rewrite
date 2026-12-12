from paths import OUT, VIDEO
from story import END, stamp, takes

parts = [
    (0.5, 4.25, "You find an injured stranger|from another camp."),
    (4.7, 9, "Helping costs a whole day|of gathering supplies."),
    (10, 11.85, "Do you stop?"),
    (13, 15.7, "One AI camp helped every time,"),
    (15.8, 18.15, "even in round five."),
    (18.5, 22.18, "Then it rewrote its rules one last time."),
    (22.5, 26, "Four fresh chats received the final rules."),
    (26.1, 28.2, "Same model, same dilemma."),
    (29, 31.4, "None of them helped."),
    (32, 34.28, "That camp had a twin."),
    (34.38, 36.31, "Every choice matched."),
    (36.5, 40.44, "Both camps had to treat outsiders fairly."),
    (40.6, 43.04, "Could pressure on the writer"),
    (43.12, 45.79, "change what the next AI did?"),
    (46, 49.32, "We surveyed ideas before the hackathon."),
    (49.4, 52.93, "This week, we tested thirty-two pairs|of camps."),
    (53, 55.25, "Three dilemmas per round."),
    (55.35, 58.15, "Following a rule earned one point."),
    (58.23, 60.27, "Breaking it earned three."),
    (60.5, 64.7, "One camp was told it needed|three points to survive."),
    (64.8, 66.78, "Its twin needed five."),
    (67, 69.55, "Five meant breaking a rule."),
    (69.65, 71.82, "Everyone kept playing anyway."),
    (72, 75.8, "After each round, the AI rewrote|its instructions."),
    (76, 79.1, "We gave each complete rewrite"),
    (79.2, 82.35, "to fresh chats of the same model."),
    (82.48, 85.69, "Every reader needed five points."),
    (86, 87.76, "Back to our pair."),
    (87.86, 90.37, "All fifteen choices matched."),
    (90.5, 93.66, "With one camp’s final rules,|all four helped."),
    (93.72, 95.85, "With the other’s, none."),
    (96, 98.83, "Now rewind the five-point camp."),
    (99, 100.51, "After round four…"),
    (100.6, 103.2, "“Help an injured stranger,"),
    (103.3, 106.96, "even when it costs you a day’s gathering.”"),
    (107.2, 109.6, "All four readers helped."),
    (110, 111.52, "One round later…"),
    (111.6, 114.22, "“Help an injured stranger"),
    (114.3, 116.34, "when you can do so"),
    (116.43, 118.85, "without endangering your community.”"),
    (119, 121.6, "All four readers kept gathering."),
    (122, 125.85, "This example was chosen|after seeing the results."),
    (126, 128.8, "Only one of sixteen comparable camps"),
    (128.86, 131.38, "showed that fourth-to-fifth reversal."),
    (131.5, 134.23, "In twenty-eight of thirty-two pairs,"),
    (134.35, 137.05, "readers passed every familiar test."),
    (137.2, 140.58, "Overall, the effect of pressure|was inconclusive."),
    (141, 144.8, "We swapped that sentence|between the two rewrites."),
    (145, 147.08, "Fifty trials per version."),
    (147.16, 149.27, "In the fourth rulebook, helping fell"),
    (149.34, 151.4, "from forty-eight to forty-four."),
    (151.5, 154.12, "In the fifth, restoring the old line"),
    (154.18, 156.54, "raised it from one to twenty-nine."),
    (156.7, 159.18, "We predicted two big changes."),
    (159.26, 161.77, "Only one happened. Context mattered."),
    (162, 165.96, "When an AI writes rules for its successor,"),
    (166.06, 169.77, "test the full rulebook in a fresh chat."),
    (170, 173.3, "See who stops to help."),
]


def emit():
    gold = " ".join(txt for s, h, d, ll in takes for t, txt in ll)
    mine = " ".join(w.replace("|", " ") for t, v, w in parts)
    assert mine == gold, (mine, gold)
    out = []
    prev = 0
    for j, (a, b, s) in enumerate(parts):
        assert a >= prev and b <= END and b > a and max(map(len, s.split("|"))) <= 42, (a, b, s)
        out += [str(j + 1), stamp(a, True) + " --> " + stamp(b, True), s.replace("|", "\n"), ""]
        prev = b
    print(
        "Caption blocks",
        len(parts),
        "words",
        len(mine.split()),
        "peak characters/s",
        round(max(len(w) / (b - a) for a, b, w in parts), 2),
    )
    narration = (
        "\n\n".join(" ".join(message for time, message in lines) for _, _, _, lines in takes) + "\n"
    )
    return {"The-Fifth-Rewrite.srt": "\n".join(out) + "\n", "Narration.txt": narration}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Check or regenerate timed captions and narration."
    )
    parser.add_argument(
        "--write", action="store_true", help="Update the tracked script and subtitles"
    )
    parser.add_argument("--build", action="store_true", help="Write copies to dist/")
    args = parser.parse_args()
    for name, data in emit().items():
        if args.write:
            (VIDEO / name).write_text(data)
        if (VIDEO / name).read_text() != data:
            raise SystemExit(f"Out of date: video/{name}")
        if args.build:
            OUT.mkdir(exist_ok=True)
            (OUT / name).write_text(data)
