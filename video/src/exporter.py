import json
import subprocess
from multiprocessing import Pool

from film import all_text, shot
from paths import WORK

root = WORK


def part(a):
    i, st, end = a
    dest = root / f"chunk-{i}.mp4"
    args = [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-video_size",
        "1920x1080",
        "-framerate",
        "24",
        "-i",
        "pipe:0",
        "-map_metadata",
        "-1",
        "-an",
        "-filter_threads",
        "1",
        "-c:v",
        "libx264",
        "-threads",
        "2",
        "-preset",
        "veryfast",
        "-crf",
        "16",
        "-pix_fmt",
        "yuv420p",
        str(dest),
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as vproc:
        for k in range(st * 24, end * 24):
            im = shot(k / 24)
            vproc.stdin.write(im.tobytes())
        vproc.stdin.close()
        assert vproc.wait() == 0
    print("Completed", st, end, flush=True)
    return all_text


if __name__ == "__main__":
    times = [0, 46, 86, 131, 175]
    with Pool(4) as workers:
        results = workers.map(
            part, [(i, st, en) for i, (st, en) in enumerate(zip(times, times[1:]))]
        )
    (root / "screen.json").write_text(json.dumps(sorted(set.union(*results)), ensure_ascii=False))
    playlist = root / "order.txt"
    playlist.write_text("".join("file 'chunk-%d.mp4'\n" % k for k in range(4)))
    dest = root / "video-only.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(playlist),
            "-c",
            "copy",
            "-map_metadata",
            "-1",
            "-an",
            "-movflags",
            "+faststart",
            "-metadata",
            "title=The Fifth Rewrite",
            dest,
        ],
        check=True,
    )
