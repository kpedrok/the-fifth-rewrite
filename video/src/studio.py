"""Index matching H.264 packets and the empty PCM track for local MOV export.

Each span stores a byte offset and length. Positive offsets refer to the
clean MP4. Negative ones point into the recorded mono PCM track, using
-(offset + 1) so that the first sample has a distinct address.
"""

import base64
import json
import subprocess

from paths import OUT, VIDEO, WORK
from story import END, takes

mp4 = OUT / "The-Fifth-Rewrite.mp4"
mov = WORK / "template.mov"


def packets(p):
    o = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "packet=stream_index,size,pos",
                "-of",
                "json",
                str(p),
            ]
        )
    )["packets"]
    return [(int(r["pos"]), int(r["size"]), r["stream_index"]) for r in o]


src = mp4.read_bytes()
target = mov.read_bytes()
v = iter([(offset, n) for offset, n, i in packets(mp4) if not i])
data = sorted(packets(mov))
code = []
i = 0
cursor = data[0][0]
for at, n, ch in data:
    assert at == cursor, (cursor, at)
    if ch == 0:
        p, size = next(v)
        assert size == n and src[p : p + n] == target[at : at + n]
    else:
        p = -1 - i
        i += n
    if code and p < 0 and code[-1][0] < 0:
        code[-1][1] += n
    else:
        code.append([p, n])
    cursor += n
print(cursor, len(target), i, len(code), data[0])
assert cursor == len(target) and next(v, None) is None and i == END * 48000 * 2


def enc(b):
    return base64.b64encode(b).decode("ascii")


settings = {"head": enc(target[: data[0][0]]), "size": len(target), "spans": code}
cues = [[t, line, title, guide] for start, title, guide, lines in takes for t, line in lines]


def js(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


script = "const cfg=" + js(settings) + ", cues=" + js(cues) + ";\n"
html = (VIDEO / "studio/template.html").read_text()
for name, content in [
    ("/*%DATA%*/", script),
    ("%DEMO%", enc((WORK / "rehearsal.mp3").read_bytes())),
    ("%FILM%", enc(src)),
    ("%BED%", enc((WORK / "music.mp3").read_bytes())),
]:
    if html.count(name) != 1:
        raise ValueError(f"Expected one placeholder {name}")
    html = html.replace(name, content)
out = OUT / "Recording-Studio.html"
out.write_text(html)
print(out, out.stat().st_size)
