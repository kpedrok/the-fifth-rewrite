import shutil
import subprocess as sb

import numpy as np
from captions import parts
from paths import OUT, WORK, font_path
from scipy.io import wavfile as sf
from story import END, stamp, takes

sr = 48000
D = WORK
out = OUT / "Rehearsal-Only.mp4"
VOICE = "slt"


def run(cmd, src=None):
    return sb.run(
        ["ffmpeg", "-y", "-hide_banner", "-v", "error"] + cmd,
        check=True,
        cwd=WORK,
        input=src,
        stdout=sb.PIPE,
    ).stdout


def tts(txt):
    txt = (
        txt.replace("’", "'")
        .replace("“", "")
        .replace("”", "")
        .replace("…", ",")
        .replace("AI", "A. I.")
        .replace("rulebooks", "rule books")
        .replace("rulebook", "rule book")
    )
    (D / "speech.txt").write_text(txt)
    y = run(
        [
            "-f",
            "lavfi",
            "-i",
            "flite=textfile=speech.txt:voice=" + VOICE,
            "-ar",
            str(sr),
            "-f",
            "f32le",
            "-",
        ]
    )
    a = np.frombuffer(y, dtype=np.float32).copy()
    idx = np.where(abs(a) > 0.002)[0]
    return a[max(0, idx[0] - 2000) : idx[-1] + 3800]


def speed(a, r):
    y = run(
        [
            "-f",
            "f32le",
            "-ac",
            "1",
            "-ar",
            str(sr),
            "-i",
            "-",
            "-af",
            "rubberband=tempo="
            + str(r)
            + ":pitch=1.00:transients=mixed:detector=soft:phase=laminar:window=short:smoothing=on:pitchq=quality:channels=together",
            "-f",
            "f32le",
            "-",
        ],
        a.astype("f4").tobytes(),
    )
    return np.frombuffer(y, dtype=np.float32).copy()


cues = [(t, line) for _, _, _, lines in takes for t, line in lines]
v = np.zeros(sr * END, dtype="f4")
stats = []
for j, (t, line) in enumerate(cues):
    last = cues[j + 1][0] if j + 1 < len(cues) else END
    cutoff = max(s[1] for s in parts if s[0] < last)
    a = tts(line)
    raw = len(a) / sr
    dur = cutoff - t
    adj = max(0.87, raw / (dur - 0.06))
    a = speed(a, adj)
    if len(a) > sr * (last - t - 0.12):
        a = speed(a, len(a) / sr / (last - t - 0.18))
    assert len(a) < sr * (last - t - 0.025)
    rms = np.sqrt(np.mean(a * a))
    a *= 0.102 / max(0.0001, rms)
    a[:300] *= np.linspace(0, 1, 300)
    a[-860:] *= np.linspace(1, 0, 860)
    i = round(t * sr)
    v[i : i + len(a)] = a
    stats.append((len(a) / sr, raw, dur))
    print(stamp(t, True)[:-1], "%4.2f -> %4.2f of %4.2f" % (raw, len(a) / sr, dur), line[:32])
v = 0.89 * np.tanh(v / 0.89)
sf.write(str(D / "practice.wav"), sr, v)
print("speech", sum(a for a, b, c in stats), "max", abs(v).max())
run(
    [
        "-i",
        str(D / "practice.wav"),
        "-ac",
        "1",
        "-ar",
        "24000",
        "-c:a",
        "libmp3lame",
        "-b:a",
        "72k",
        str(D / "rehearsal.mp3"),
    ]
)

shutil.copyfile(font_path("dm-mono/DMMono_400Regular"), D / "mono.ttf")
fnt = "mono.ttf"
overlay = (
    "scale=1280:720:flags=lanczos,drawbox=x=0:y=680:w=1280:h=40:color=0x0B1829@0.94:t=fill,drawtext=fontfile="
    + fnt
    + ":text='REHEARSAL ONLY    /    SYNTHETIC GUIDE VOICE':x=(w-text_w)/2:y=692:fontsize=17:fontcolor=0xffcd87"
)
# Finish the audio before multiplexing. FFmpeg 6 can terminate the combined
# filter graph early at the video cutoff. Both PCM inputs span the full film.
soundtrack = D / "rehearsal.m4a"
run(
    [
        "-i",
        D / "mix.wav",
        "-i",
        D / "practice.wav",
        "-filter_complex",
        "[0:a]volume=-1dB[score];"
        "[1:a]highpass=f=80,volume=2dB,pan=stereo|c0=c0|c1=c0[voice];"
        "[score][voice]amix=inputs=2:duration=longest:normalize=0,"
        "alimiter=limit=0.90:level=0:latency=1,"
        f"apad=whole_len={sr * END},atrim=end_sample={sr * END},asetpts=N/SR/TB[a]",
        "-map",
        "[a]",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-ar",
        str(sr),
        "-map_metadata",
        "-1",
        soundtrack,
    ]
)

run(
    [
        "-i",
        OUT / "The-Fifth-Rewrite.mp4",
        "-i",
        soundtrack,
        "-i",
        OUT / "The-Fifth-Rewrite.srt",
        "-vf",
        overlay,
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-map",
        "2:s:0",
        "-metadata:s:s:0",
        "language=eng",
        "-disposition:s:0",
        "0",
        "-c:s",
        "mov_text",
        "-pix_fmt",
        "yuv420p",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-threads",
        "5",
        "-crf",
        "17",
        "-c:a",
        "copy",
        "-map_metadata",
        "-1",
        "-metadata",
        "title=The Fifth Rewrite | Rehearsal only | Synthetic voice",
        "-movflags",
        "+faststart",
        str(out),
    ]
)
print(out, out.stat().st_size)
