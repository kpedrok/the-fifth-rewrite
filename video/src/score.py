"""Original, seeded stereo soundtrack. No sampled audio files are used."""

from math import pi

import numpy as np
from paths import WORK
from scipy.io.wavfile import write
from scipy.signal import butter, sosfilt

S = 48000
R = np.random.default_rng(20261212)
n = S * 175
out = np.zeros((n, 2), np.float32)


def tr(t):
    return np.arange(round(t * S)) / S


def pan_at(start, a, level=1, pan=0):
    k = int(start * S)
    a = a[: n - k] * level
    out[k : k + len(a), 0] += a * np.sqrt(1 - pan)
    out[k : k + len(a), 1] += a * np.sqrt(1 + pan)


def noise(t, low, high):
    a = R.standard_normal(round(S * t)).astype(np.float32)
    f = butter(2, [low, high], fs=S, btype="bandpass", output="sos")
    a = sosfilt(f, a)
    return a / np.std(a)


def curve(k, pts):
    return np.interp(np.arange(k) / S, *zip(*pts)).astype("float32")


for channel in range(2):
    a = noise(175, 105, 460) * 0.016 + noise(175, 620, 2600) * 0.0035
    a *= np.interp(np.arange(n) / S, np.arange(177), R.uniform(0.35, 1.2, 177))
    a *= curve(
        n,
        [
            (0, 0.12),
            (1, 0.85),
            (16, 0.76),
            (20, 0.55),
            (26, 0.25),
            (28, 0),
            (32, 0.05),
            (36, 0.6),
            (75, 0.2),
            (84, 0.6),
            (100, 0.48),
            (121, 0.26),
            (132, 0.22),
            (151, 0.2),
            (157, 0.55),
            (165, 0.7),
            (173, 1),
            (175, 0),
        ],
    )
    out[:, channel] += a
# a distant campfire
for lo, hi in [(0, 20), (32, 46), (54, 71), (86, 100), (156, 174)]:
    for q in range(round((hi - lo) * 7)):
        t = tr(R.uniform(0.025, 0.09))
        click = noise(len(t) / S, 740, 3800) * np.exp(-t * R.uniform(65, 300))
        pan_at(R.uniform(lo, hi), click, R.uniform(0.002, 0.019), R.uniform(-0.8, 0.6))
# a short flight call, kept far above the speech fundamentals
for start, side in [
    (1.4, -0.75),
    (6.63, 0.56),
    (44.1, -0.4),
    (52, 0.7),
    (87.25, -0.65),
    (161.25, 0.34),
    (173.25, 0.71),
]:
    for j in range(2 if start < 170 else 1):
        t = tr(0.17 + 0.055 * j)
        freq = (
            2140 + 185 * j + 540 * np.sin(pi * t / (t[-1] * 0.96)) + 105 * np.sin(2 * pi * 11 * t)
        )
        w = 2 * pi * np.cumsum(freq) / S
        pan_at(start + j * 0.245, np.sin(w) * np.sin(pi * t / t[-1]) ** 2 * 0.005, 1, side)


def note(t0, m, amp, kind="pluck", length=None, pos=0):
    f = 440 * 2 ** ((m - 69) / 12)
    dur = length or {"pluck": 3.4, "bed": 7.7, "bell": 1.7, "wood": 0.25}[kind]
    t = tr(dur)
    x = np.zeros_like(t)
    if kind == "bed":
        en = np.sin(pi * t / dur) ** 1.8
        for delta in [-0.003, 0.002, 0.0043]:
            phase = R.uniform(0, pi) + 2 * pi * f * t * (1 + delta) + 0.12 * np.sin(t * 9)
            x += np.sin(phase) / 3 + 0.05 * np.sin(2 * phase) + 0.016 * np.sin(3 * phase)
    elif kind == "pluck":
        en = (1 - np.exp(-t / 0.009)) * np.exp(-t * 0.9)
        for j, v in enumerate([1, 0.26, 0.18, 0.046, 0.028, 0.028, 0.012]):
            ph = 2 * pi * f * (1 + j) * (1 + 0.00032 * j * j) * t + 0.05 * np.exp(-40 * t)
            x += v * np.exp(-j * t * 1.35) * (0.60 * np.sin(ph) + 0.40 * np.sin(ph * 1.0021))
        x += 0.018 * noise(dur, 440, 3200) * np.exp(-t * 42)
    elif kind == "bell":
        en = (1 - np.exp(-t / 0.006)) * np.exp(-3 * t)
        for j, v in enumerate([1, 2.01, 2.73, 4.12]):
            x += np.sin(2 * pi * f * t * v) * [1, 0.21, 0.14, 0.06][j] * np.exp(-1.35 * t * j)
    else:
        en = (1 - np.exp(-t / 0.001)) * np.exp(-t * 29)
        x = (
            np.sin(2 * pi * f * t)
            + 0.5 * np.sin(2 * pi * f * 2.31 * t)
            + noise(dur, 1400, 6000) * 0.1
        )
    a = x * en * np.minimum(1, (dur - t) / 0.16)
    for off, vol, side in [
        (0, 1, pos),
        (0.083, 0.080, -0.6),
        (0.167, 0.077, 0.68),
        (0.331, 0.046, -0.48),
        (0.467, 0.035, 0.35),
    ]:
        pan_at(t0 + off, a, amp * vol, side)


# Original intervals and pacing for the valley, rulebooks and reprise.
for start, root, octv, fifth, third, dur in [
    (0, 38, 50, 57, 54, 9),
    (7.5, 35, 47, 54, 50, 7),
    (12, 43, 50, 55, 59, 8),
    (17.7, 40, 52, 59, 55, 7),
    (22, 45, 52, 57, 62, 5.6),
    (29, 35, 47, 54, 61, 6.5),
    (32, 38, 50, 57, 54, 9),
    (38.2, 43, 50, 55, 59, 8),
    (45.2, 38, 50, 57, 54, 9),
    (52, 40, 52, 59, 55, 8),
    (59, 35, 47, 54, 50, 9),
    (66.6, 43, 50, 55, 59, 9),
    (73, 45, 52, 57, 61, 8),
    (80, 38, 50, 57, 54, 8),
    (85.5, 43, 50, 55, 59, 9),
    (92, 45, 52, 57, 62, 9),
    (98.5, 38, 50, 57, 54, 11),
    (109, 35, 47, 54, 50, 12.2),
    (121, 40, 52, 59, 55, 11.5),
    (131, 43, 50, 55, 59, 10.5),
    (140, 45, 52, 57, 62, 7.3),
    (145, 43, 50, 55, 59, 9),
    (152.5, 35, 47, 54, 50, 7),
    (157, 43, 50, 55, 59, 8),
    (162, 45, 52, 57, 61, 7),
    (167.5, 38, 50, 57, 54, 7.4),
]:
    for j, m in enumerate((root, octv, fifth, third)):
        note(start, m, [0.063, 0.040, 0.030, 0.026][j], "bed", dur, [0.0, -0.26, 0.40, -0.41][j])
for start, melody in [
    (0.3, [50, 57, 62, 64, 66]),
    (5.65, [62, 57]),
    (9.7, [54, 61]),
    (13.3, [55, 62, 66, 69]),
    (17.9, [64, 62]),
    (22.45, [57, 61, 64]),
    (25.55, [62]),
    (29, [47, 54]),
    (32.16, [50, 57, 62, 64, 66]),
    (37.9, [55, 62, 66]),
    (42, [69, 64]),
    (46.24, [50, 57, 66]),
    (49.5, [62, 64]),
    (53, [52, 59, 62]),
    (60.55, [47, 54, 62]),
    (64.1, [59, 54]),
    (67.5, [55, 62, 67]),
    (72.33, [57, 64]),
    (76.34, [61, 64, 69]),
    (81.1, [62, 57]),
    (86.02, [55, 62, 66, 69]),
    (92.88, [52, 57, 61]),
    (98.92, [50, 57, 62]),
    (104, [64, 66]),
    (107.3, [69, 74]),
    (110.3, [47, 54, 59]),
    (115.15, [61, 62]),
    (119.0, [47, 54]),
    (122.59, [52, 59, 62]),
    (126.44, [67, 64]),
    (131.58, [55, 62, 66]),
    (137.02, [64, 62]),
    (141.23, [57, 62, 64]),
    (145, [55, 62]),
    (149.64, [59, 62]),
    (152.55, [47, 54, 59]),
    (156.94, [55, 62, 66]),
    (162.59, [57, 64, 69]),
    (167.55, [50, 57, 62, 64, 66]),
    (172.36, [62, 69, 74]),
]:
    for j, m in enumerate(melody):
        delta = [0, 0.55, 1.48, 2.55, 3.22][j] if start < 172 else [0, 0.27, 0.65][j]
        note(
            start + delta,
            m,
            (0.082 if j == 0 else 0.042) * (1 if start < 46 or start >= 162 else 0.69),
            pos=[-0.12, 0.31, -0.26, 0.15, 0.27][j],
        )
for sec in (18.5, 72, 99, 110, 141, 145):
    t = tr(0.47)
    a = noise(0.47, 900, 3700) * (0.6 + 0.4 * np.sin(t * 50)) * np.sin(t / 0.47 * pi) ** 2
    pan_at(sec, a, 0.009, -0.28)
for sec, note0 in [
    (17.64, 78),
    (55.18, 81),
    (58.34, 76),
    (60.72, 79),
    (64.3, 74),
    (80.8, 81),
    (107.55, 78),
    (154.2, 78),
    (172.51, 81),
]:
    note(sec, note0, 0.0115, "bell", pos=0.33)
for sec in [
    23,
    23.43,
    23.86,
    24.29,
    72,
    72.62,
    73.24,
    73.86,
    74.48,
    86.73,
    87.58,
    88.42,
    89.26,
    90.12,
    149.62,
    153.5,
]:
    note(sec, 63, 0.014, "wood", pos=0.14)
out *= curve(
    n,
    [
        (0, 0),
        (0.37, 1),
        (26.2, 0.9),
        (28.35, 0.002),
        (29.12, 0.008),
        (29.6, 0.9),
        (32, 1),
        (44, 1),
        (49, 0.94),
        (69, 0.89),
        (99, 0.91),
        (113, 0.84),
        (118, 0.71),
        (121, 0.83),
        (131, 0.88),
        (139, 0.75),
        (144, 0.9),
        (170, 1),
        (173.42, 0.96),
        (174.97, 0),
    ],
)[:, None]
out = sosfilt(butter(2, 47, "high", fs=S, output="sos"), out, axis=0)
print("peak", out.max(), "rms", np.mean(out**2) ** 0.5)
write(WORK / "mix.wav", S, (out * 32000).clip(-32767, 32767).astype(np.int16))
