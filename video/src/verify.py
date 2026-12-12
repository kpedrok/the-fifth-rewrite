"""Sanity-check the publications before packaging or uploading them."""

import json
import re
import subprocess

import pymupdf
from paths import OUT, REPO, VIDEO, WORK
from story import END, takes

for file in ("Narration.txt", "The-Fifth-Rewrite.srt"):
    assert (OUT / file).read_bytes() == (VIDEO / file).read_bytes(), file

with pymupdf.open(REPO / "paper/The-Fifth-Rewrite.pdf") as paper:
    assert len(paper) == 2
    with pymupdf.open(REPO / "build/paper/The-Fifth-Rewrite.pdf") as built:
        assert [p.get_text() for p in paper] == [p.get_text() for p in built]

voice = " ".join(line for _, _, _, lines in takes for _, line in lines)
assert voice == " ".join((OUT / "Narration.txt").read_text().split())
with pymupdf.open(OUT / "Fifth-Rewrite-Narration.pdf") as guide:
    assert len(guide) == 4 and not guide.metadata["author"]
    text = " ".join(" ".join(page.get_text().split()) for page in guide)
    for _, _, _, lines in takes:
        for timestamp, line in lines:
            assert line in text, (timestamp, line)

screens = json.loads((WORK / "screen.json").read_text())
for name, width, codecs in [
    ("The-Fifth-Rewrite.mp4", 1920, ["h264", "aac"]),
    ("Rehearsal-Only.mp4", 1280, ["h264", "aac", "mov_text"]),
]:
    path = OUT / name
    info = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path]
        )
    )
    streams = info["streams"]
    assert [s["codec_name"] for s in streams] == codecs
    assert (streams[0]["width"], streams[0]["height"]) == (width, width * 9 // 16)
    assert int(streams[0]["nb_frames"]) == END * 24
    assert float(info["format"]["duration"]) == END
    audio_seconds = float(streams[1]["duration"])
    assert abs(audio_seconds - END) < 0.05, f"{name}: {audio_seconds}s audio, expected {END}s"
    assert not re.search(
        r"\bgithub\b|https?://|@\w+|\bpedro\b|\bkondak\b",
        voice + str(screens) + str(info),
        re.IGNORECASE,
    )
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", path, "-f", "null", "-"], check=True)
    print(name, width, "px,", END, "seconds, decoded")
print(f"{len(screens)} distinct screen strings, {len(voice.split())} spoken words checked")
