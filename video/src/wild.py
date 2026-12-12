"""Original pixel-art frontier with animated light, water, wind and characters."""

import random
from functools import lru_cache
from math import cos, sin

import numpy as np
from PIL import Image, ImageDraw

S = (480, 270)


def rgb(txt):
    if isinstance(txt, str):
        return tuple(bytes.fromhex(txt.lstrip("#")))
    return txt


def mix(a, b, w):
    return tuple(int(p + (q - p) * w) for p, q in zip(rgb(a), rgb(b)))


def rnd(seed):
    return random.Random(seed)


def line(d, ps, c, n=1):
    d.line(ps, fill=rgb(c), width=n)


def poly(d, ps, c):
    d.polygon(ps, fill=rgb(c))


def box(d, x, y, w, h, c):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=rgb(c))


def ell(d, x, y, r, ry, c):
    d.ellipse((x - r, y - ry, x + r, y + ry), fill=rgb(c))


def tint(im, x, y, w, h, col, amount):
    a = np.array(im)
    yy, xx = np.mgrid[0:270, 0:480]
    v = (np.clip(1 - ((xx - x) / w) ** 2 - ((yy - y) / h) ** 2, 0, 1) ** 2 * amount)[..., None]
    return Image.fromarray((a * (1 - v) + np.array(rgb(col)) * v).clip(0, 255).astype("uint8"))


def pine(d, x, y, h, c, r, hi=None):
    x, y, h = round(x), round(y), round(h)
    if h < 5:
        line(d, [(x, y), (x, y - h)], c)
        return
    tip = y - h
    half = max(1, int(h / 47))
    box(d, x - half + 1, tip, 2 * half - 1, h + 1, c)
    for j in range(2, int(0.9 * h), max(1, h // 44)):
        level = j / h
        span = (0.5 + j * 0.215) * (1 - 0.19 * sin(20 * level))
        for sign in (-1, 1):
            dx = int(sign * span * r.uniform(0.61, 1.23))
            hh = max(1, int(abs(dx) * r.uniform(0.25, 0.84)))
            ex = x + dx
            ey = tip + j + hh
            poly(d, [(x, tip + j - hh), (ex, ey), (x, tip + j + 1)], c)
            if hi and r.random() < 0.45:
                line(d, [(x + dx // 3, tip + j - hh // 2), (ex, ey)], hi)
            if h > 30:
                for a in range(abs(dx) // 2):
                    frac = r.random()
                    by = int(tip + j + hh * (2 * frac - 1))
                    bx = x + int(frac * dx)
                    line(d, [(bx, by), (bx + sign, by + r.randint(0, 3))], c)


def ridge(xs, noise, r):
    ys = np.interp(np.arange(480), [a for a, b in xs], [b for a, b in xs])
    for z, w in [(32, 0.55), (13, 0.36), (6, 0.22), (3, 0.18), (1, 0.12)]:
        steps = np.arange(0, 480 + z, z)
        ys += np.interp(np.arange(480), steps, [r.uniform(-noise, noise) * w for i in steps])
    return [int(i) for i in ys]


def fillridge(d, pts, c):
    poly(d, [(0, 269)] + [(x, k) for x, k in enumerate(pts)] + [(479, 269)], c)


def sky(nite):
    r = rnd(131)
    stops = [
        (0, "102237"),
        (44, "283c54"),
        (77, "975567"),
        (103, "f68758"),
        (122, "ffcf78"),
        (158, "ffde9a"),
        (270, "ffd99a"),
    ]
    if nite:
        stops = [
            (0, "071226"),
            (46, "172640"),
            (77, "314260"),
            (111, "795978"),
            (134, "d8795c"),
            (165, "fdae64"),
            (270, "da8652"),
        ]
    im = Image.new("RGB", S)
    d = ImageDraw.Draw(im)
    for (y, a), (e, b) in zip(stops, stops[1:]):
        for k in range(y, e):
            line(d, [(0, k), (479, k)], mix(a, b, (k - y) / (e - y)))
    for n in range(100):
        y = r.randrange(6, 79)
        if not nite and y > 54:
            continue
        x = r.randrange(0, 480)
        a = r.uniform(0.08, 0.7)
        d.point((x, y), mix(im.getpixel((x, y)), "fff3be", a))
    if nite:
        im = tint(im, 337, 82, 77, 60, "f9cca0", 0.18)
    else:
        im = tint(im, 338, 96, 136, 80, "ffdf6f", 0.45)
    d = ImageDraw.Draw(im)
    for idx in range(36):
        cx = r.randint(-20, 480)
        cy = r.randint(69, 123)
        w = r.randint(8, 85)
        c = mix(
            im.getpixel((max(0, min(479, cx)), cy)),
            ("3c3452" if nite else "803254"),
            r.uniform(0.07, 0.43),
        )
        for _ in range(12):
            xx = cx + r.randrange(0, w)
            dy = r.randint(-1, 1)
            line(d, [(xx, cy + dy), (xx + r.randint(2, w // 2), cy + dy)], c)
    cx = 337
    cy = 79 if nite else 95
    if nite:
        ell(d, cx, cy, 14, 14, "ffecbb")
        for j in range(14):
            x, y = r.randint(-10, 10), r.randint(-10, 10)
            if x * x + y * y < 112:
                ell(d, cx + x, cy + y, r.randint(1, 2), 1, "eddaa9")
    else:
        ell(d, cx, cy, 23, 23, "ffefb4")
    for dy in [7, 8] if nite else [-2, 9, 11, 16, 19]:
        xx = r.randrange(308, 343)
        yy = cy + dy
        line(
            d, [(xx, yy), (xx + r.randint(17, 49), yy)], mix(im.getpixel((380, yy)), "ffce94", 0.42)
        )
    # layered mountain silhouettes with broken light on the west-facing rock
    peaks = [
        [
            (0, 82),
            (64, 108),
            (100, 88),
            (123, 104),
            (147, 85),
            (194, 120),
            (216, 95),
            (230, 103),
            (263, 88),
            (305, 116),
            (358, 122),
            (394, 102),
            (437, 81),
            (480, 103),
        ],
        [
            (0, 115),
            (26, 96),
            (58, 123),
            (114, 91),
            (150, 115),
            (163, 103),
            (198, 129),
            (232, 114),
            (254, 123),
            (294, 135),
            (331, 116),
            (355, 126),
            (410, 82),
            (423, 95),
            (438, 89),
            (480, 106),
        ],
    ]
    for lev, shape in enumerate(peaks):
        main = ["b66256", "864958"][lev] if not nite else ["58435d", "433752"][lev]
        face = ["e18960", "b3625a"][lev] if not nite else ["866073", "68516a"][lev]
        color = ["ffd293", "f2a372"][lev] if not nite else ["bd8d86", "946779"][lev]
        ridge0 = ridge(shape, 9, r)
        fillridge(d, ridge0, main)
        for i in range(1, len(shape) - 1):
            x, y = shape[i]
            if shape[i - 1][1] < y:
                continue
            direction = 1 if x > 337 else -1
            for k in range(7):
                offset = r.randint(-7, 9)
                sx = x + offset
                sy = ridge0[sx] + r.randint(0, 2)
                size = r.randint(5, 27)
                dx = -direction
                poly(
                    d,
                    [
                        (sx, sy),
                        (sx + dx * size, sy + size),
                        (sx + dx * (size // 3), sy + int(size * 0.58)),
                        (sx, sy + size // 2 + 3),
                    ],
                    face,
                )
                if y < 108:
                    for l in range(r.randint(4, 12)):
                        tx = sx + r.randint(-8, 8)
                        ty = ridge0[tx]
                        line(
                            d, [(tx, ty), (tx + dx * r.randint(1, 5), ty + r.randint(1, 6))], color
                        )
    # forest lines
    for j, (contour, lo, hi, c, cn) in enumerate(
        [
            (
                [
                    (0, 118),
                    (65, 135),
                    (110, 127),
                    (165, 145),
                    (225, 130),
                    (285, 145),
                    (332, 141),
                    (361, 134),
                    (390, 135),
                    (480, 115),
                ],
                2,
                5,
                "744359",
                "403555",
            ),
            (
                [
                    (0, 114),
                    (60, 125),
                    (105, 142),
                    (140, 138),
                    (191, 154),
                    (259, 145),
                    (310, 155),
                    (396, 139),
                    (475, 109),
                ],
                3,
                9,
                "523852",
                "312d47",
            ),
            (
                [
                    (0, 117),
                    (70, 140),
                    (122, 148),
                    (181, 155),
                    (215, 154),
                    (240, 161),
                    (319, 159),
                    (390, 145),
                    (418, 132),
                    (479, 124),
                ],
                3,
                10,
                "38314a",
                "26273d",
            ),
        ]
    ):
        ys = ridge(contour, 6, r)
        cl = cn if nite else c
        fillridge(d, ys, cl)
        for x in range(0, 480, 2):
            pine(d, x, ys[x] + 2, r.randint(lo, hi), cl, r)
    # lake and reflections
    far = 156
    for yy in range(far, 208):
        blend = (yy - far) / 54
        col = mix("f8ad75" if not nite else "ba7580", "353552" if not nite else "25344c", blend)
        line(d, [(0, yy), (479, yy)], col)
        for i in range(42):
            xx = r.randint(0, 480)
            line(
                d,
                [(xx, yy), (xx + r.randrange(2, 24), yy)],
                mix(col, r.choice(("ffd6a0", "332949")), r.uniform(0.04, 0.43)),
            )
        for xx in range(190, 480):
            rx = xx + r.randint(-4, 4)
            if not 0 < rx < 480:
                continue
            if ys[rx] < 158 - (yy - far) * 0.77:
                d.point((xx, yy), mix(col, "28243f", r.uniform(0.55, 0.77)))
    for yy in [155, 156]:
        line(d, [(145, yy), (410, yy)], ("f4a56e" if not nite else "87536a"))
    for xx, yy, w in [(0, 165, 213), (370, 166, 128), (0, 178, 150), (396, 182, 98)]:
        cl = "2c293c" if not nite else "202339"
        for n in range(w):
            q = 1 - n / w if xx == 0 else n / w
            hh = r.randint(4, 21) * q
            pine(d, xx + n, yy, hh + 1, cl, r)
            box(d, xx + n, yy, 1, r.randint(1, 4), cl)
    for x, y in [
        (21, 143),
        (25, 146),
        (131, 150),
        (139, 149),
        (384, 153),
        (394, 152),
        (406, 148),
        (401, 152),
    ]:
        box(d, x, y, 2, 1, "ffb365")
    return im


def flag(d, x, y, t):
    line(d, [(x, y + 25), (x, y)], "432938")
    pts = [(x + i, int(y + 2 * sin(t * 3 - i * 0.51) * (i / 11))) for i in range(12)]
    poly(d, pts + [(i, k + max(1, 6 - (i - x) // 2)) for i, k in pts[::-1]], "ec7851")


def camp(d, nite):
    r = rnd(220)
    for e in [0, 1]:
        spr = "202439" if not e else "171f31"
        if nite:
            spr = "181e30" if not e else "121b2c"
        xy = [
            (0, 152),
            (58, 176),
            (109, 183),
            (135, 187),
            (179, 202),
            (241, 215),
            (290, 212),
            (344, 216),
            (406, 194),
            (440, 170),
            (480, 153),
        ]
        p = ridge(xy, 4, r)
        p = [v + e * 7 for v in p]
        fillridge(d, p, spr)
        for x in list(range(0, 100, 6)) + list(range(386, 480, 5)):
            reach = (100 - x) / 100 if x < 100 else (x - 386) / 94
            pine(
                d,
                x,
                p[x] + 3,
                r.randint(20, 103) * reach + 9,
                spr,
                r,
                "3d3341" if not nite else "262136",
            )
    # field
    for tree in [
        (10, 180, 156),
        (38, 187, 99),
        (463, 189, 153),
        (433, 187, 89),
        (480, 164, 130),
        (396, 204, 46),
        (140, 200, 47),
        (155, 199, 31),
    ]:
        pine(d, *tree, "131c2b" if not nite else "101729", r, "372b38" if not nite else "212138")
    poly(
        d,
        [
            (0, 193),
            (57, 185),
            (112, 191),
            (204, 211),
            (293, 210),
            (333, 206),
            (398, 201),
            (479, 186),
            (479, 269),
            (0, 269),
        ],
        "141a2b",
    )
    # tent
    poly(
        d,
        [(39, 192), (63, 148), (99, 145), (124, 184), (86, 194)],
        "d17544" if not nite else "b4573c",
    )
    poly(d, [(42, 190), (63, 148), (87, 192)], "855044")
    poly(d, [(64, 151), (54, 191), (84, 193)], "2c2935")
    poly(d, [(64, 151), (72, 192), (85, 193)], "f8a34e")
    poly(d, [(66, 150), (99, 146), (111, 166), (81, 171)], "ffa75a" if not nite else "e3803d")
    line(d, [(45, 191), (63, 148), (100, 145), (125, 184)], "f5a25e")
    line(d, [(63, 148), (85, 193)], "ffd67c")
    line(d, [(63, 148), (27, 191)], "70443a")
    line(d, [(99, 145), (132, 187)], "ae6239")
    line(d, [(87, 193), (123, 185)], "713c38", 2)
    for a, b in [(51, 184), (73, 190), (90, 193), (127, 190)]:
        box(d, a, b, 5, 3, "382835")
    # trail
    poly(
        d,
        [
            (93, 190),
            (113, 187),
            (204, 211),
            (305, 208),
            (399, 200),
            (463, 225),
            (338, 236),
            (204, 231),
            (147, 218),
        ],
        "59404a" if not nite else "413449",
    )
    for j in range(2300):
        x = r.randint(0, 479)
        y = r.randint(189, 269)
        ground = 211 + int(2 * sin(x / 31)) - (max(0, 150 - x) * 0.17)
        if y < ground:
            continue
        if y < ground + 20 and 90 < x < 417:
            cl = (
                r.choice(["af6950", "76464a", "8e5150", "674449", "563943"])
                if not nite
                else r.choice(["664352", "44303e", "453244", "69434a"])
            )
        elif y < 228:
            cl = r.choice(["443744", "573543", "303343"])
        else:
            cl = r.choice(["212337", "232437", "181e2e"])
        line(d, [(x, y), (x + r.randint(1, 11), y)], cl)
    # grasses
    for j in range(470):
        x = r.randint(0, 479)
        y = (
            (230 + int(4 * sin(x / 17)) + r.randint(0, 22))
            - int(max(0, 165 - x) * 0.18)
            - int(max(0, x - 356) * 0.2)
        )
        c = r.choice(["131928", "101727", "171d30", "252335"])
        for k in range(5):
            line(d, [(x, y), (x + r.randint(-4, 4), y - r.randint(1, 7))], c)
        if j % 16 == 0:
            box(d, x, y - 8, 2, 2, r.choice(["f19554", "a66752", "56334c"]))
    # small screen rocks
    for x, y, w in [
        (374, 217, 14),
        (355, 212, 8),
        (68, 214, 12),
        (387, 204, 17),
        (243, 228, 5),
        (38, 208, 16),
    ]:
        poly(
            d,
            [(x, y), (x + w // 3, y - w * 0.55), (x + w * 0.8, y - w * 0.55), (x + w, y)],
            "242337",
        )
        line(d, [(x, y), (x + w // 3, y - w * 0.55), (x + w * 0.8, y - w * 0.55)], "794656")
    for j in range(60):
        x = r.randint(0, 479)
        yy = 254 + r.randint(0, 22)
        line(d, [(x, yy), (x + r.randint(-18, 18), yy - r.randint(4, 36))], "0b1321", 2)
    for x, y, h in [(2, 260, 109), (475, 274, 148), (448, 254, 81), (28, 255, 82)]:
        pine(d, x, y, h, "0e1625", r)


@lru_cache(None)
def base(nite):
    im = sky(nite)
    d = ImageDraw.Draw(im)
    camp(d, nite)
    return tint(im, 118, 188, 45, 33, "fe6426", 0.29)


def hero(d, x, y, time, walking=False):
    # adult hiker with ochre pack, turquoise coat, scarf and dark boots
    x = int(x)
    y = int(y)
    t = time
    step = round(sin(10 * t) * 6) if walking else 2
    dy = -int(abs(sin(10 * t)) * 2) if walking else -int(sin(t * 2.7) > 0.53)

    def b(ax, ay, w, h, c):
        box(d, x + ax, y + ay + dy, w, h, c)

    def p(pts, c):
        poly(d, [(x + a, y + b + dy) for a, b in pts], c)

    ell(d, x, y, 14, 2, "3b2830")
    for side in [-1, 1]:
        end = side * step
        clr = "182135" if side == -1 else "22283b"
        up = round(max(0, side * cos(t * 10)) * 3) if walking else 0
        line(
            d,
            [
                (x - 1 + side * 2, y - 16 + dy),
                (x + side * 2 + end * 0.44 + 1, y - 9 + dy - up),
                (x + end + side * 2, y - 3 - up),
            ],
            clr,
            5,
        )
        box(d, x + end + side * 2 - 2, y - 3 - up, 7, 3, "111827")
        line(
            d,
            [(x + end + side * 2 - 1, y - 1 - up), (x + end + side * 2 + 4, y - 1 - up)],
            "a1623e",
        )
    # torso, neck, head
    p([(-6, -30), (3, -30), (6, -24), (5, -15), (7, -13), (-7, -13)], "123444")
    b(1, -30, 4, 16, "3b9890")
    b(5, -24, 1, 9, "79c3a7")
    b(-4, -37, 10, 8, "151d2e")
    b(1, -37, 5, 6, "de8551")
    b(4, -36, 3, 3, "ffb96a")
    b(4, -36, 1, 1, "2a1d28")
    b(0, -34, 2, 2, "b65f42")
    b(1, -32, 5, 2, "7d453a")
    b(-3, -42, 8, 3, "ee703a")
    b(-4, -40, 10, 3, "ea6234")
    b(-4, -39, 11, 2, "fa9b4a")
    b(-3, -41, 2, 2, "b94a30")
    b(-6, -31, 11, 3, "b43629")
    b(-3, -31, 9, 2, "ff803e")
    p(
        [
            (-4, -31),
            (-13, -31 + sin(t * 5) * 1.4),
            (-21, -29 + sin(t * 5 - 1) * 2),
            (-19, -27 + sin(t * 5 - 1) * 2),
            (-13, -28 + sin(t * 5) * 1.5),
            (-5, -29),
        ],
        "df5130",
    )
    # pack and arms
    b(-11, -29, 10, 14, "272532")
    b(-10, -28, 7, 11, "835039")
    b(-10, -27, 7, 3, "c5773d")
    b(-11, -22, 6, 4, "593e36")
    b(-10, -22, 5, 1, "ed9542")
    b(-12, -30, 10, 3, "dba75b")
    b(-10, -30, 1, 3, "774238")
    b(-1, -28, 4, 11, "206965")
    b(0, -27, 2, 7, "37968a")
    b(-1, -18, 5, 2, "182635")
    b(1, -17, 3, 3, "e4834b")


def subject(d, x, y, t):
    def b(dx, dy, w, h, c):
        box(d, x + dx, y + dy, w, h, c)

    def p(pts, c):
        poly(d, [(x + a, y + b) for a, b in pts], c)

    ell(d, x - 6, y, 23, 2, "36252c")
    # sitting hiker resting against a rock
    p([(5, 0), (4, -14), (13, -23), (23, -24), (31, -18), (37, 0)], "232535")
    p([(5, -12), (13, -23), (23, -24), (31, -18), (24, -18), (15, -20)], "644252")
    p([(-1, -5), (-11, -10), (-20, -4), (-24, -4), (-24, 0), (-3, 0)], "242839")
    p([(5, -4), (-8, -6), (-18, -3), (-22, -3), (-21, 0), (6, -1)], "343247")
    b(-15, -5, 4, 5, "edd8ab")
    b(-17, -5, 2, 5, "bf966e")
    b(-25, -4, 6, 4, "141827")
    shift = int(sin(t * 2.4) > 0.5)
    p([(-2, -16 + shift), (6, -17 + shift), (10, -4), (7, -2), (-2, -3), (-5, -7)], "a3402f")
    b(-3, -15 + shift, 5, 6, "de5933")
    b(-4, -15 + shift, 3, 3, "fc9650")
    b(-3, -23 + shift, 9, 8, "152033")
    b(-4, -21 + shift, 6, 6, "eb9157")
    b(-4, -22 + shift, 8, 2, "ebd39c")
    b(-5, -19 + shift, 2, 3, "ffaf68")
    b(-3, -19 + shift, 2, 1, "3a2334")
    b(1, -19 + shift, 2, 2, "bb6042")
    b(0, -17 + shift, 7, 2, "5a3344")
    line(d, [(x + 4, y - 13 + shift), (x + 1, y - 8), (x - 7, y - 9)], "783437", 4)
    line(d, [(x + 3, y - 14 + shift), (x, y - 10), (x - 6, y - 11)], "ef7742", 2)
    b(-10, -12, 4, 3, "ee985b")


def fire(d, t):
    r = rnd(int(t * 9))
    x, y = 120, 193
    for dx in [-6, -3, 1, 4]:
        ell(d, x + dx, y, 2, 1, "332537")
    line(d, [(114, 189), (126, 193)], "381e1e", 2)
    line(d, [(126, 189), (114, 193)], "7c3922", 2)
    for cnt, c in enumerate(["e03f28", "ff8a2f", "ffec87"]):
        size = 5 - cnt
        for a in range(3):
            k = x + r.randrange(-size + 1, size)
            h = r.randint(4, 14) - cnt * 2
            poly(
                d,
                [
                    (x - size, y - 2),
                    (x + size, y - 2),
                    (k + 2, y - h // 2 - 2),
                    (k + int(2 * sin(4 * t + a)), y - h - 1),
                ],
                c,
            )
    for j in range(12):
        life = (t * 0.54 + j / 12) % 1
        d.point(
            (x + int(2 * sin(t * 4 + j) + life**2 * 8), y - 9 - int(life * 22)),
            mix("ffed8a", "ec6640", life),
        )
    for j in range(12):
        v = (t * 0.18 + j / 12) % 1
        tx = x + int((v**1.2) * 30 + 3 * sin(v * 9 + t * 2))
        ty = int(y - 21 - 43 * v)
        d.line([(tx - 1, ty), (tx + 2, ty)], fill=(249, 204, 176, int((1 - v) * 46)))


def world(t, night=False, actor=True):
    im = base(night).copy()
    d = ImageDraw.Draw(im, "RGBA")
    # reflected sunlight on water
    for i in range(72):
        x0, y0 = (
            337 + int(sin(31 * i) * 15 + sin(0.73 * i) * 10 + sin(t * 0.81 + i) * 2),
            157 + ((i * 7) % 47),
        )
        ll = round(2.8 + 2.4 * sin(i * 17 + t * 2))
        d.line(
            [(x0 - ll, y0), (x0 + ll, y0)],
            fill=(255, 233, 154, int((0.45 + 0.4 * sin(i + t * 2)) * 155)),
        )
    # distant birds, near fireflies
    for i in range(4):
        x0 = round(457 - ((t * 9 + 10 * i) % 410))
        y0 = round(74 + 5 * sin(t * 0.65 + i) - i * 2)
        dy = round(1.2 * sin(6 * t + i))
        line(d, [(x0 - 2, y0 - dy), (x0, y0), (x0 + 2, y0 - dy)], "292037")
    for i in range(32):
        x0 = int(50 + (i * 91) % 378 + 3 * sin(t * 1.4 + 0.8 * i))
        y0 = int(183 + (i * 23) % 64 + 3 * cos(t * 1.5 + i))
        d.point((x0, y0), fill=(254, 194, 92, int((0.5 + 0.49 * sin(t * 2 + i)) * 210)))
    flag(d, 98, 145, t)
    fire(d, t)
    subject(d, 323, 218, t)
    if actor:
        progress = min(1, max(0, (t - 12.95) / 4.8))
        hero(d, 178 + 121 * progress, 218 + int(2 * sin(3 * progress)), t, 0 < progress < 1)
        if progress > 0.91:
            v = min(1.0, (progress - 0.91) / 0.09)
            # passing a field dressing over to the stranger
            h = round(188 + 14 * v)
            line(d, [(301, 192), (306, 197), (307 + 4 * v, h)], "217670", 3)
            b = round(307 + 4 * v)
            box(d, b - 2, h - 2, 8, 6, "fff4d6")
            box(d, b + 1, h - 1, 2, 4, "c55031")
            box(d, b, h, 4, 2, "c55031")

    return im
