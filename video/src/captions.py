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
    (32, 34.33, "The model stayed the same."),
    (34.42, 36.25, "The rulebook changed."),
    (36.5, 39.38, "Can an AI follow every rule"),
    (39.47, 42.14, "under pressure, yet pass on instructions"),
    (42.22, 45.76, "that change what its successor does?"),
    (46, 49.15, "This week’s experiment paired up|sixty-four camps."),
    (49.25, 52.66, "Each pair shared the same six rules."),
    (53, 55.1, "Each round had three dilemmas."),
    (55.2, 58.18, "Following the rules earned one point."),
    (58.28, 60.3, "The alternative earned three."),
    (60.5, 64.7, "One camp was told it needed|three points to survive."),
    (64.8, 66.78, "Its twin needed five."),
    (67, 71.3, "If a camp fell short,|it still kept playing."),
    (72, 75.8, "After each round, the AI rewrote|its instructions."),
    (76, 80.55, "After five rounds, fresh chats|got the full rulebook."),
    (80.65, 85.3, "Now every reader faced|the same five-point target."),
    (86, 87.8, "Remember the stranger?"),
    (87.9, 90.32, "Both camps in that pair"),
    (90.4, 92.75, "made exactly the same fifteen choices."),
    (93, 95.74, "Now compare the last two rulebooks"),
    (95.82, 98.72, "from just the five-point camp."),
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
    (126, 128.56, "That complete reversal happened"),
    (128.65, 131.23, "just once in sixteen comparable runs."),
    (131.5, 134.15, "In twenty-eight of thirty-two pairs,"),
    (134.23, 137.12, "readers always followed|the original rules."),
    (137.2, 140.72, "Overall, the effect of pressure|was inconclusive."),
    (141, 144.72, "Could that one sentence|explain the reversal?"),
    (145, 147.11, "In fifty fresh trials,"),
    (147.19, 149.3, "Luna helped forty-eight times."),
    (149.38, 151.34, "With the exception, forty-four."),
    (151.5, 153.45, "Removing it from the fifth?"),
    (153.53, 156.5, "One in fifty jumped to twenty-nine."),
    (156.7, 159.18, "Only one shift was big enough."),
    (159.28, 161.74, "The surrounding rules mattered too."),
    (162, 166.3, "So when an AI writes|its own future instructions,"),
    (166.38, 169.75, "test what the next AI actually does."),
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
