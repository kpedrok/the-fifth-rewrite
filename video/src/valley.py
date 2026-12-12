"""Pixel scenes and objects for The Fifth Rewrite."""

from functools import lru_cache
from math import cos, sin

from PIL import Image, ImageDraw
from wild import box, ell, fire, hero, line, mix, pine, poly, ridge, rnd, sky, tint

N = "111828"
Y = "ffcb79"
P = "ffedbb"
G = "7FE4C8"
R = "FF9A61"


def clamp(z):
    return max(0, min(1, z))


def smooth(t, st=0, d=1):
    q = clamp((t - st) / d)
    return q * q * (3 - 2 * q)


def dr(im):
    return ImageDraw.Draw(im, "RGBA")


def grade(im, src, dst, offset=0):
    return im.point(
        [max(0, min(255, int(v * c + o + offset))) for c, o in zip(src, dst) for v in range(256)]
    )


def gleam(d, x, y, t, c=P, n=4):
    r = int(n * (0.6 + 0.38 * cos(4 * t)))
    x, y = round(x), round(y)
    if not r:
        return
    line(d, [(x - r, y), (x + r, y)], c)
    line(d, [(x, y - r - 1), (x, y + r + 1)], c)
    box(d, x - 1, y - 1, 3, 3, c)
    box(d, x, y, 1, 1, "fffdeb")


def breeze(d, t, nite, lower=183):
    for i in range(72):
        x, y = (
            337 + int(sin(31 * i) * 15 + sin(0.73 * i) * 10 + sin(t * 0.81 + i) * 2),
            157 + ((i * 7) % 47),
        )
        if y > lower:
            continue
        w = round(2.8 + 2.4 * sin(i * 17 + t * 2))
        d.line(
            [(x - w, y), (x + w, y)],
            fill=(255, 233, 154, int((0.45 + 0.4 * sin(i + t * 2)) * (103 if nite else 155))),
        )
    for i in range(4):
        x = round(460 - ((t * 8 + 11 * i) % 419))
        y = round(78 + 4 * sin(t * 0.85 + i * 0.6) - i * 2)
        dy = round(1.3 * sin(t * 5.2 + 0.7 * i))
        line(d, [(x - 2, y - dy), (x, y), (x + 2, y - dy)], "291e31" if not nite else "141829")


def flies(d, t, low=180, count=40):
    for i in range(count):
        x = int(23 + (i * 91) % 433 + 4 * sin(t * 0.85 + i * 0.3))
        y = int(low + (i * 23) % (255 - low) + 4 * cos(t * 0.93 + i))
        z = 0.51 + 0.49 * sin(t * 2 + i)
        if z > 0.88:
            d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=(255, 167, 91, int(z * 35)))
        d.point((x, y), fill=(255, 211, 118, int(z * 214)))


def tinyflag(d, x, y, t, c=G, h=20, w=12):
    x, y = int(x), int(y)
    line(d, [(x, y + 3), (x, y - h)], "342630", 2)
    line(d, [(x + 1, y + 1), (x + 1, y - h)], "ad6742")
    box(d, x - 1, y - h - 1, 3, 2, "ffe294")
    for j in range(w):
        hh = round(sin(t * 3 - j * 0.54) * (j / w) * 2)
        n = round(0.54 * w - (max(j - 2, 0) * 0.35))
        xx = x + j + 1
        yy = y - h + 1 + hh
        line(d, [(xx, yy), (xx, yy + n)], mix(c, N, 0.12 * (1 + sin(t * 3 - j * 0.54))))
        box(d, xx, yy, 1, 1, mix(c, P, 0.4))


def bivouac(d, x, y, k, teal=False, night=False):
    # canvas on a frame
    c = "429B8E" if teal else "DD7746"
    hi = "88DBB6" if teal else "FFAF5A"
    ed = "ACEAD5" if teal else "FFCC7D"
    dk = "20545B" if teal else "8F4B39"
    if night:
        c = mix(c, "152239", 0.27)
        hi = mix(hi, "21304a", 0.25)

    def sz(a, b):
        return round(x + k * a), round(y + k * b)

    def pl(pts, c):
        poly(d, [sz(*p) for p in pts], c)

    def li(pts, c):
        line(d, [sz(*p) for p in pts], c)

    ell(d, x, y, int(46 * k), max(1, int(4 * k)), "231E2B")
    pl([(-42, -1), (-17, -44), (19, -48), (44, -8), (6, 2)], c)
    pl([(-41, -1), (-17, -44), (6, 2)], dk)
    pl([(-17, -40), (-30, 0), (3, 0)], "252032")
    pl([(-17, -39), (-8, -1), (4, -1)], hi)
    pl([(-13, -42), (18, -47), (32, -25), (-1, -20)], hi)
    li([(-41, -2), (-17, -44), (19, -47), (44, -8)], ed)
    li([(-17, -44), (6, 1), (44, -7)], ed)
    li([(-17, -42), (-53, -2)], "AC6A4D")
    li([(19, -47), (53, -10)], "AC6A4D")
    if k > 0.7:
        li([(-29, -2), (-17, -30), (-12, -1)], "99513D")
        li([(-24, 0), (-17, -21), (-14, -1)], "F98C46")
        pl([(-22, -2), (-17, -18), (-16, -2)], "FFD172")
        for a in [-53, -41, -29, 5, 44, 53]:
            b = 0 if a < 11 else -8
            li([(a, b), (a + 2, b - 5)], "332438")
            li([(a, b - 4), (a + 2, b - 5)], "DD9751")


def bonfire(im, x, y, t):
    a = Image.new("RGBA", (55, 72), (0, 0, 0, 0))
    d = ImageDraw.Draw(a)

    class Draw:
        def line(self, ps, **kw):
            d.line([(ax - 93, ay - 124) for ax, ay in ps], **kw)

        def polygon(self, ps, **kw):
            d.polygon([(ax - 93, ay - 124) for ax, ay in ps], **kw)

        def point(self, pt, *ar, **kw):
            d.point((pt[0] - 93, pt[1] - 124), *ar, **kw)

        def ellipse(self, ps, **kw):
            d.ellipse((ps[0] - 93, ps[1] - 124, ps[2] - 93, ps[3] - 124), **kw)

    fire(Draw(), t)
    im.paste(a, (x - 27, y - 69), a)


@lru_cache(None)
def glade(night=False, twin=False):
    im = sky(night)
    d = dr(im)
    r = rnd(7622)
    # shallow forest with a broad, grassy ledge
    for i in [0, 1]:
        col = ("2A263E", "191F33")[i] if not night else ("1F243D", "12192E")[i]
        hills = ridge(
            [(0, 157), (82, 178), (173, 184), (233, 193), (280, 184), (391, 182), (480, 156)], 6, r
        )
        poly(d, [(0, 269)] + [(x, y + 9 * i) for x, y in enumerate(hills)] + [(479, 269)], col)
        for k in range(140):
            x = r.randrange(480)
            m = (abs(x - 240) / 240) ** 4
            if m > 0.28:
                pine(d, x, hills[x] + 3, r.randrange(14, 71) * m + 3, col, r)
    for x, h in [(1, 147), (23, 97), (42, 69), (54, 38), (461, 127), (441, 72), (480, 166)]:
        pine(d, x, 195, h, "131b2b", r, "412e43" if not night else "27293c")
    for y in range(188, 270):
        u = (y - 188) / 82
        c = mix("413245", "0a1426", u)
        if not night:
            c = mix(c, "c26c4e", 0.14)
        if 206 < y < 228:
            c = mix(c, "d47f54", 0.22)
        if y >= 188:
            for x in range(0, 480, 2):
                if y >= 188 + 2 * sin(x / 18) + 1.5 * sin(x / 38) + r.uniform(-2, 2):
                    line(d, [(x, y), (x + 1, y)], c)
        for k in range(50):
            x = r.randrange(475)
            l = r.randint(1, 9)
            line(
                d,
                [(x, y), (x + l, y)],
                mix(
                    c,
                    r.choice(("0f1423", "e2995a", "876448", "161a2b")),
                    r.uniform(0.1, 0.4) * (1 - u),
                ),
            )
    for j in range(590):
        x = r.randrange(480)
        y = r.choice([r.randint(241, 272), r.randint(247, 272), r.randint(186, 190)])
        for n in range(4):
            c = r.choice(("121828", "0d1421", "191e2f", "272237"))
            line(d, [(x, y), (x + r.randint(-6, 6), y - r.randint(1, 10))], c)
        if j % 22 == 0:
            box(d, x, y - 9, 2, 2, "e5a155")
    for x, h in [(1, 102), (24, 52), (479, 121), (461, 80)]:
        pine(d, x, 270, h, "0b1423", r)
    if twin:
        for j, x in enumerate([103, 375]):
            bivouac(d, x, 202, 0.86, not j, night)
            im = tint(im, x + (39 if not j else -39), 202, 49, 39, "ff7731", 0.29)
            d = dr(im)
    return im


def field(t, night=False, twin=False):
    im = glade(night, twin).copy()
    d = dr(im)
    breeze(d, t, night, 185)
    if twin:
        for j, x in enumerate((103, 375)):
            tinyflag(d, x + 16, 166, t + j, R if j else G, 23, 20)
            bonfire(im, x + (40 if not j else -40), 206, t + j * 3.33)
    flies(d, t)
    return im


def hiker(im, x, y, t, walk=False, flip=False, dim=False):
    a = Image.new("RGBA", (60, 57), (0, 0, 0, 0))
    hero(ImageDraw.Draw(a), 30, 51, t, walk)
    if flip:
        a = a.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if dim:
        mask = a.getchannel(3)
        a = grade(a.convert("RGB"), (0.7, 0.7, 0.8), (0, 0, 10))
        im.paste(a, (int(x) - 30, int(y) - 51), mask)
    else:
        im.paste(a, (int(x) - 30, int(y) - 51), a)


def bundle(d, x, y):
    x = int(x)
    y = int(y)
    ell(d, x, y, 16, 2, "201c29")
    for i in range(3):
        a = x - 9 + i * 6
        b = y - 3 - i % 2 * 4
        poly(
            d, [(a, b - 2), (a + 10, b - 7), (a + 14, b - 4), (a + 14, b - 1), (a, b + 3)], "723e32"
        )
        line(d, [(a, b - 2), (a + 10, b - 7)], "d08345", 2)
        ell(d, a, b, 3, 3, "522f30")
        ell(d, a, b, 2, 2, "f6b65c")
        box(d, a, b, 1, 1, "a35736")
    line(d, [(x - 5, y - 11), (x + 2, y - 6), (x + 2, y)], "d59c66", 2)


def heart(d, x, y, s, c="F36047"):
    x, y = round(x), round(y)
    s = max(1, int(s))
    for a, row in enumerate(
        ["01100110", "11111111", "11111111", "11111111", "01111110", "00111100", "00011000"]
    ):
        for j, b in enumerate(row):
            if b == "1":
                box(
                    d,
                    x + (j - 4) * s,
                    y + (a - 3) * s,
                    s,
                    s,
                    "FFDB9A" if a == 1 and j in (1, 2) else c,
                )


def sheet(d, x, y, k=1, edge="A45C39", mark=G, lines=3):
    def b(u, v, w, h, c):
        box(d, round(x + u * k), round(y + v * k), max(1, round(w * k)), max(1, round(h * k)), c)

    b(-11, -13, 24, 28, "29202E")
    b(-10, -14, 21, 26, "D39957")
    b(-9, -12, 19, 23, "FFE4A4")
    b(-7, -9, 12, 2, edge)
    for i in range(lines):
        b(-7, -4 + 4 * i, [14, 12, 9][i % 3], 1, "99613e")
    b(-12, -15, 23, 4, "d78441")
    b(-11, -15, 20, 2, "fff1c8")
    b(-12, 9, 23, 4, "cc743f")
    b(-11, 9, 20, 2, "ffe0a7")
    b(4, 7, 5, 9, edge)
    b(3, 5, 7, 6, mark)
    b(4, 6, 2, 1, "fffacc")


def coins(d, x, y, n, t=0, k=1):
    for i in range(n):
        yy = round(y - 1.4 * sin(t * 3 + i * 0.77))
        xx = round(x + (i - (n - 1) / 2) * 17 * k)
        for r, c, dy in [
            (8, N, 0),
            (7, "85432e", 0),
            (6, "FCAF45", -1),
            (4, "bf6125", -1),
            (3, "ffcc5b", -1),
        ]:
            ell(d, xx, yy + dy, round(r * k), round(r * k), c)
        box(
            d,
            xx - round(k),
            yy - round(4 * k),
            max(1, round(2 * k)),
            max(1, round(6 * k)),
            "fff1a2",
        )
        if cos(t * 3 + i) > 0.78:
            gleam(d, xx - 4 * k, yy - 5 * k, t + i, P, 2)


def stepbox(d, x, y, w, h, c, m=3):
    x, y, w, h = round(x), round(y), round(w), round(h)
    box(d, x + m, y, w - 2 * m, h, c)
    box(d, x, y + m, w, h - 2 * m, c)
    if m >= 3:
        box(d, x + 1, y + 1, w - 2, h - 2, c)


def plaque(d, x, y, w, h, c=Y, wood=False):
    x = int(x - w / 2)
    y = int(y - h / 2)
    stepbox(d, x - 2, y, w + 4, h + 4, "101322", 5)
    stepbox(d, x, y, w, h, mix(c, "473333", 0.28), 4)
    stepbox(d, x + 1, y + 1, w - 2, h - 2, "19253B" if not wood else "3B2A30", 4)
    if wood:
        for j in range(8, h - 5, 5):
            line(d, [(x + 4, y + j), (x + w - 5, y + j)], "4B3234")
    for u in [x + 3, x + w - 5]:
        for v in [y + 3, y + h - 5]:
            box(d, u, v, 2, 2, c)


def scroll(d, x, y, w, h):
    # rolled vellum with lit edges
    x = int(x - w / 2)
    y = int(y - h / 2)
    stepbox(d, x + 2, y + 5, w, h + 2, "1b1825", 5)
    box(d, x, y, w, h, "ad6443")
    box(d, x + 2, y + 2, w - 4, h - 4, "F1C88A")
    box(d, x + 5, y + 2, w - 10, h - 4, "FFDFAB")
    box(d, x + 9, y + 5, w - 18, h - 10, "FFE7BE")
    for i in range(2):
        a = x + (7 if i == 0 else w - 8)
        line(d, [(a, y + 4), (a, y + h - 4)], "bd794a")
        for j in range(2):
            b = y + (10 if j == 0 else h - 12)
            box(d, a - 1, b, 3, 3, "AF6841")
    for v in [y - 4, y + h - 4]:
        stepbox(d, x - 12, v + 1, w + 24, 8, "572f2a")
        for u in [x - 11, x + w + 6]:
            box(d, u, v + 2, 5, 4, "f3a451")
            box(d, u + 1, v + 2, 3, 1, "ffeca7")
        stepbox(d, x - 5, v, w + 10, 9, "a4562c")
        stepbox(d, x - 4, v + 1, w + 8, 6, "EFAD60", 2)
        box(d, x - 2, v + 2, w + 4, 2, "ffe7a8")
        for u in [x, x + w - 3]:
            box(d, u, v, 3, 8, "b9773d")
            box(d, u, v + 1, 3, 2, "f5d181")


def feather(d, x, y, t, k=1):
    def pos(a, b):
        return round(x + (a - 0.15 * b * sin(t * 3.7)) * k), round(y + b * k)

    def p(ar, c):
        poly(d, [pos(a, b) for a, b in ar], c)

    p(
        [(1, -2), (4, -16), (17, -40), (32, -54), (48, -61), (44, -48), (32, -26), (18, -13)],
        "583336",
    )
    p(
        [
            (3, -5),
            (7, -22),
            (18, -40),
            (30, -53),
            (47, -61),
            (38, -41),
            (34, -38),
            (35, -34),
            (24, -21),
        ],
        "ffdfa1",
    )
    p(
        [
            (5, -10),
            (25, -33),
            (47, -61),
            (43, -45),
            (36, -35),
            (29, -33),
            (34, -32),
            (26, -23),
            (21, -22),
            (22, -20),
        ],
        "dd8d56",
    )
    line(d, [pos(0, 0), pos(14, -24), pos(41, -55)], "88442A", max(1, int(2 * k)))
    line(d, [pos(1, -5), pos(14, -25), pos(39, -54)], "FFF1BD")
    line(d, [pos(0, 0), pos(5, -9)], "2d2130", 2)


def lantern(d, x, y, t, k=1):
    def b(a, v, w, h, c):
        box(d, round(x + a * k), round(y + v * k), max(1, round(w * k)), max(1, round(h * k)), c)

    c = mix("FFB548", "FFE288", 0.55 + 0.4 * sin(5 * t))
    b(-11, -4, 22, 5, "2b1e26")
    b(-10, -5, 20, 2, "c07941")
    b(-8, -23, 16, 18, "65342B")
    b(-7, -22, 14, 16, "e57a2b")
    b(-5, -22, 10, 16, c)
    b(-2, -16, 4, 10, "fff2a5")
    b(-1, -17 + round(1.5 * sin(t * 6)), 2, 8, "fffcd3")
    b(-9, -23, 2, 19, "533130")
    b(7, -23, 2, 19, "533130")
    b(-11, -25, 22, 3, "8a442a")
    b(-8, -28, 16, 4, "482731")
    b(-6, -30, 12, 3, "513235")
    b(-4, -33, 8, 4, "372833")
    b(-9, -24, 17, 1, "f6b444")
    b(-6, -28, 7, 1, "a86438")
    for i in range(3):
        b(-6 + 5 * i, -21, 1, 15, "b35e33")


@lru_cache(None)
def desk_bg(night):
    im = sky(night).copy()
    d = dr(im)
    r = rnd(3009)
    # elevated timber shelter overlooking the same lake
    for xx in [0, 409]:
        box(d, xx, 0, 71, 210, "211D2D")
        for i in range(4):
            x = xx + i * 18
            box(d, x, 0, 17, 188, r.choice(["3c2832", "2F2331", "432A30"]))
            box(d, x + 1, 0, 1, 191, "613635")
            for _ in range(22):
                box(
                    d,
                    x + r.randint(1, 14),
                    r.randint(1, 190),
                    r.choice([1, 2]),
                    r.randint(1, 18),
                    r.choice(["221e2f", "533132", "6e3d33"]),
                )
    for x in [63, 399]:
        box(d, x, 0, 18, 192, "161827")
        box(d, x + 2, 0, 13, 191, "392733")
        box(d, x + 4, 0, 2, 188, "6e3930")
        for j in range(15):
            box(d, x + r.randint(5, 12), r.randint(7, 166), 1, r.randint(11, 25), "4e2e31")
    for x, v in [(77, 1), (402, -1)]:
        poly(d, [(x, 0), (x + 61 * v, 0), (x, 68)], "151827")
        line(d, [(x + 54 * v, 0), (x, 60)], "452D32", 6)
    for x, h in [(81, 85), (98, 48), (117, 39), (365, 44), (393, 77), (404, 108)]:
        pine(d, x, 191, h, "1b1e30", r, "443047")
    box(d, 0, 176, 480, 14, "201b27")
    box(d, 0, 176, 480, 4, "794235")
    box(d, 0, 177, 480, 1, "bc6240")
    # desk
    for j in range(6):
        y = 185 + j * 16
        box(d, 0, y, 480, 16, "291c24")
        box(d, 0, y, 480, 14, mix("753b32", "301e29", j * 0.15))
        box(d, 0, y, 480, 1, "9b4d35")
        for _ in range(116):
            x = r.randint(0, 479)
            w = r.randint(4, 41)
            yy = r.randint(y + 1, y + 13)
            line(d, [(x, yy), (x + w, yy)], mix("a95b36", "1d1924", r.uniform(0.28, 0.93)))
    # book stack
    for j in range(5):
        x = 4 + r.randint(0, 9)
        y = 191 - j * 12
        w = 51 + r.randrange(10)
        box(d, x, y, w, 12, "181825")
        box(d, x + 1, y, w - 3, 9, ["71302e", "224441", "402c2b", "543039", "865532"][j])
        box(d, x + 2, y + 1, w - 5, 1, "bd7044")
        box(d, x + 5, y + 3, w - 9, 4, "aa7655")
        box(d, x + 18, y, 2, 10, "6a3833")
    # crock with quills
    for i in range(3):
        feather(d, 414 + 3 * i, 211, 2 + i, 0.6 + i * 0.14)
    stepbox(d, 402, 200, 30, 22, "161924")
    box(d, 404, 201, 7, 17, "433137")
    box(d, 405, 202, 4, 4, "955037")
    box(d, 408, 194, 19, 6, "201b2b")
    box(d, 405, 193, 24, 3, "553034")
    im = tint(im, 75, 176, 103, 107, "FF7630", 0.31)
    im = tint(im, 213, 196, 192, 109, "FA8C3A", 0.19)
    return im


def desk(t, night=False):
    im = desk_bg(night).copy()
    d = dr(im)
    breeze(d, t, night, 175)
    lantern(d, 75, 205, t, 1.82)
    for i in range(32):
        x = int(83 + (i * 67) % 301 + 6 * sin(t * 0.9 + i))
        y = int(175 - ((i * 13 + t * 5) % 113))
        d.point((x, y), fill=(255, 207, 125, int(162 * (0.5 + 0.5 * sin(t * 2.5 + i)))))
    return im


@lru_cache(None)
def cartography(night):
    # High view of encampments in the valley
    im = sky(night).resize((480, 160), Image.Resampling.NEAREST)
    im2 = Image.new("RGB", (480, 270), "#172432")
    im2.paste(im, (0, 0))
    im = im2
    d = dr(im)
    r = rnd(852)
    land = "294856" if night else "416556"
    for a in range(3):
        ys = ridge(
            [(0, 61), (36, 79), (140, 89), (190, 84), (285, 95), (352, 83), (399, 90), (480, 72)],
            6,
            r,
        )
        col = mix(land, "1F2135", 0.72 - a * 0.29)
        poly(d, [(0, 269)] + [(x, u + 6 * a) for x, u in enumerate(ys)] + [(479, 269)], col)
        for i in range(0, 480, 3):
            pine(d, i, ys[i] + a * 6 + 4, r.uniform(3, 13), col, r)
    for i in range(6600):
        x = r.randrange(480)
        y = r.randrange(98, 270)
        c = mix(
            land,
            r.choice(("D3B170", "8c9865", "251f32", "141b33")),
            (0.55 if not night else 0.32) * r.random(),
        )
        line(d, [(x, y), (x + r.randint(1, 11), y)], c)
    # river
    for y in range(97, 270):
        x = round(240 + 6 * sin(y / 15) + 3 * sin(y / 5))
        w = round(2.8 + (y - 99) / 21)
        for rad, c in [
            (w + 3, "26373c"),
            (w + 2, "8a895e" if not night else "435361"),
            (w, "2c5563" if night else "36777d"),
        ]:
            line(d, [(x - rad, y), (x + rad, y)], c)
        if r.random() > 0.74:
            xx = x + r.randint(-w, w)
            line(d, [(xx, y), (xx + r.randint(2, 6), y)], "79aba5")
    for j in range(4):
        y = 124 + j * 34
        for x in range(43, 439):
            yy = round(y + 2 * sin(x / 18) + 2 * sin(x / 8))
            w = 2
            line(d, [(x, yy - w), (x, yy + w)], "5d5844" if not night else "3c4144")
            line(d, [(x, yy - 1), (x, yy + 1)], "ab895a" if not night else "705846")
        for x in range(224, 259):
            box(d, x, y - 3, 1, 8, "59352d" if x % 3 == 0 else "a96039")
        for z in [-4, 4]:
            box(d, 223, y + z, 37, 1, "d6995d")
    for j in range(1050):
        x = r.randrange(480)
        y = r.randint(94, 278)
        if x < 39 or x > 442 or y > 243 or y < 105 or (y % 34 < 5 and abs(x - 240) > 14):
            h = r.randint(6, 18)
            if x < 32 or x > 453:
                h += r.randrange(14)
            pine(
                d,
                x,
                y,
                h,
                r.choice(["243d41", "142f35", "1e4142"]) if not night else "192739",
                r,
                "4A6351" if not night else "374354",
            )
    for i in range(260):
        x = r.randint(0, 479)
        y = r.randint(254, 287)
        pine(d, x, y, r.randint(11, 37), "101c29" if night else "152732", r)
    for x, h in [(1, 187), (11, 99), (468, 86), (477, 173)]:
        pine(d, x, 269, h, "101b29", r)
    # graduated shade behind sky lettering
    for y in range(87):
        d.line(
            [(0, y), (479, y)],
            fill=(8, 18, 36, round((153 if night else 178) * (1 - smooth(y, 52, 35)))),
        )
    return im


def atlas(t, start, large=False):
    im = cartography(large).copy()
    d = dr(im)
    for i in range(14):
        y = int(103 + (9 * i + t * 4) % 142)
        x = round(240 + 6 * sin(y / 15) + 3 * sin(y / 5) + 3 * sin(i))
        if min([abs(y - 124 - 34 * a) for a in range(4)]) > 5:
            line(d, [(x - 1, y), (x + 2, y)], "9AC0B9")
    for i in range(16 if large else 32):
        col = i % 8
        row = i // 8
        x = 58 + 44 * col + 56 * (col // 4)
        y = 137 + 61 * row if large else 123 + 34 * row
        q = smooth(t, start + i * (0.114 if large else 0.068), 0.4)
        if q < 0.06:
            continue
        if large:
            hi = i == 5 and t >= 126.03
            if hi:
                for s in [19, 24]:
                    v = (t * 0.52 + s * 0.5) % 1
                    d.ellipse(
                        (x - 16 - v * 8, y - 13 - v * 5, x + 16 + v * 8, y + 6 + v * 4),
                        outline=(255, 194, 94, int((1 - v) * 239)),
                        width=1,
                    )
            bivouac(d, x, y, 0.36 * q, False, False)
            if hi:
                tinyflag(d, x + 6, y - 13, t, R, 24, 19)
                gleam(d, x + 15, y - 34, t + 1, P, 4)
            else:
                for u in range(3):
                    d.ellipse(
                        (x - 16 - u * 2, y - 18 - u * 2, x + 15 + u * 2, y + 2 + u),
                        fill=(11, 25, 48, int((23 + smooth(t, 126, 0.55) * 34) * (1 - u * 0.25))),
                    )
        else:
            bivouac(d, x - 9, y, 0.2 * q, True, False)
            bivouac(d, x + 9, y, 0.2 * q, False, False)
            if q > 0.85 and i % 3 == 0:
                tinyflag(d, x - 6, y - 9, t + i, G, 6, 6)
    flies(d, t, 113, 52)
    return im
