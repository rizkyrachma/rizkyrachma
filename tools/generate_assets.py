#!/usr/bin/env python3
"""Generate pixel-art SVG assets (dark + light) for the GitHub profile README.
Text is drawn from a built-in 5x7 bitmap font, so no web font is needed."""
import os, html, math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

GLYPH_SRC = """
A
.###.
#...#
#...#
#####
#...#
#...#
#...#

B
####.
#...#
#...#
####.
#...#
#...#
####.

C
.####
#....
#....
#....
#....
#....
.####

D
####.
#...#
#...#
#...#
#...#
#...#
####.

E
#####
#....
#....
####.
#....
#....
#####

F
#####
#....
#....
####.
#....
#....
#....

G
.####
#....
#....
#.###
#...#
#...#
.###.

H
#...#
#...#
#...#
#####
#...#
#...#
#...#

I
.###.
..#..
..#..
..#..
..#..
..#..
.###.

J
..###
...#.
...#.
...#.
...#.
#..#.
.##..

K
#...#
#..#.
#.#..
##...
#.#..
#..#.
#...#

L
#....
#....
#....
#....
#....
#....
#####

M
#...#
##.##
#.#.#
#.#.#
#...#
#...#
#...#

N
#...#
##..#
#.#.#
#..##
#...#
#...#
#...#

O
.###.
#...#
#...#
#...#
#...#
#...#
.###.

P
####.
#...#
#...#
####.
#....
#....
#....

Q
.###.
#...#
#...#
#...#
#.#.#
#..#.
.##.#

R
####.
#...#
#...#
####.
#.#..
#..#.
#...#

S
.####
#....
#....
.###.
....#
....#
####.

T
#####
..#..
..#..
..#..
..#..
..#..
..#..

U
#...#
#...#
#...#
#...#
#...#
#...#
.###.

V
#...#
#...#
#...#
#...#
#...#
.#.#.
..#..

W
#...#
#...#
#...#
#.#.#
#.#.#
##.##
#...#

X
#...#
#...#
.#.#.
..#..
.#.#.
#...#
#...#

Y
#...#
#...#
.#.#.
..#..
..#..
..#..
..#..

Z
#####
....#
...#.
..#..
.#...
#....
#####

0
.###.
#...#
#..##
#.#.#
##..#
#...#
.###.

1
..#..
.##..
..#..
..#..
..#..
..#..
.###.

2
.###.
#...#
....#
...#.
..#..
.#...
#####

3
#####
...#.
..#..
...#.
....#
#...#
.###.

4
...#.
..##.
.#.#.
#..#.
#####
...#.
...#.

5
#####
#....
####.
....#
....#
#...#
.###.

6
..##.
.#...
#....
####.
#...#
#...#
.###.

7
#####
....#
...#.
..#..
.#...
.#...
.#...

8
.###.
#...#
#...#
.###.
#...#
#...#
.###.

9
.###.
#...#
#...#
.####
....#
...#.
.##..

.
.....
.....
.....
.....
.....
.##..
.##..

,
.....
.....
.....
.....
.##..
..#..
.#...

:
.....
.##..
.##..
.....
.##..
.##..
.....

-
.....
.....
.....
#####
.....
.....
.....

&
.##..
#..#.
#.#..
.#...
#.#.#
#..#.
.##.#

/
....#
....#
...#.
..#..
.#...
#....
#....

|
..#..
..#..
..#..
..#..
..#..
..#..
..#..

!
..#..
..#..
..#..
..#..
..#..
.....
..#..

(
...#.
..#..
.#...
.#...
.#...
..#..
...#.

)
.#...
..#..
...#.
...#.
...#.
..#..
.#...

+
.....
..#..
..#..
#####
..#..
..#..
.....

%
##..#
##..#
...#.
..#..
.#...
#..##
#..##

>
#....
.#...
..#..
...#.
..#..
.#...
#....

?
.###.
#...#
....#
...#.
..#..
.....
..#..
"""

GLYPHS = {}
for block in GLYPH_SRC.strip().split("\n\n"):
    ls = block.split("\n")
    assert len(ls) == 8 and all(len(r) == 5 for r in ls[1:]), ls[0]
    GLYPHS[ls[0]] = ls[1:]

THEMES = {
    "dark": dict(bg="#1A1A1A", fg="#FFFFFF", sub="#B3B3B3", acc="#0066FF", onacc="#FFFFFF",
                 border="#0066FF", shadow="#4A4A4A", chip_bg="#262626", chip_bd="#4A4A4A",
                 ground="#2E2E2E", seam="#1A1A1A", mute="#4A4A4A", cloud="#2B2B2B", stars=True),
    "light": dict(bg="#FFFFFF", fg="#1A1A1A", sub="#4A4A4A", acc="#0066FF", onacc="#FFFFFF",
                  border="#1A1A1A", shadow="#4A4A4A", chip_bg="#F2F2F2", chip_bd="#4A4A4A",
                  ground="#1A1A1A", seam="#4A4A4A", mute="#BDBDBD", cloud="#E8E8E8", stars=False),
}


def adv(ch, u):
    return (4 if ch == " " else 6) * u


def tw(s, u):
    return sum(adv(c, u) for c in s.upper()) - u


def text_d(s, x, y, u):
    d, cx, y = [], int(x), int(y)
    for ch in s.upper():
        if ch == " ":
            cx += adv(ch, u)
            continue
        g = GLYPHS.get(ch, GLYPHS["?"])
        for r, row in enumerate(g):
            c = 0
            while c < 5:
                if row[c] == "#":
                    c2 = c
                    while c2 < 5 and row[c2] == "#":
                        c2 += 1
                    d.append(f"M{cx + c*u} {y + r*u}h{(c2-c)*u}v{u}h-{(c2-c)*u}z")
                    c = c2
                else:
                    c += 1
        cx += adv(ch, u)
    return "".join(d)


def rd(x, y, w, h):
    return f"M{int(x)} {int(y)}h{int(w)}v{int(h)}h-{int(w)}z"


def steps(vals_fn, n, dur):
    vs = ";".join(vals_fn(i) for i in range(n))
    kt = ";".join(f"{i/(n-1):.4f}".rstrip("0").rstrip(".") for i in range(n))
    return (f'<animateTransform attributeName="transform" type="translate" values="{vs}" '
            f'keyTimes="{kt}" dur="{dur}s" calcMode="discrete" repeatCount="indefinite"/>')


BLINK = ('<animate attributeName="opacity" values="1;0;1" keyTimes="0;0.5;1" dur="1.4s" '
         'calcMode="discrete" repeatCount="indefinite"/>')
BOB = steps(lambda i: ["0 0", "0 -8", "0 0"][i], 3, 0.8)


class Svg:
    def __init__(s, w, h, title, T):
        s.w, s.h, s.title, s.T, s.p = w, h, title, T, []

    def add(s, x):
        s.p.append(x)

    def path(s, d, fill, anim=""):
        s.p.append(f'<path d="{d}" fill="{fill}">{anim}</path>' if anim else f'<path d="{d}" fill="{fill}"/>')

    def rect(s, x, y, w, h, fill, anim=""):
        s.path(rd(x, y, w, h), fill, anim)

    def text(s, x, y, t, u, fill, anchor="l", anim=""):
        w = tw(t, u)
        if anchor == "m":
            x -= w // 2
        elif anchor == "r":
            x -= w
        s.path(text_d(t, x, y, u), fill, anim)

    def notched(s, x, y, w, h, u, fill):
        s.path(rd(x + u, y, w - 2*u, h) + rd(x, y + u, w, h - 2*u), fill)

    def box(s, x, y, w, h, fill, border, u=4, shadow=None, sd=8):
        if shadow:
            s.notched(x + sd, y + sd, w, h, u, shadow)
        s.notched(x, y, w, h, u, border)
        s.notched(x + u, y + u, w - 2*u, h - 2*u, u, fill)

    def sprite(s, rows, pal, x, y, sc, anim=""):
        by = {}
        for r, row in enumerate(rows):
            c = 0
            while c < len(row):
                k = row[c]
                if k == ".":
                    c += 1
                    continue
                c2 = c
                while c2 < len(row) and row[c2] == k:
                    c2 += 1
                by.setdefault(pal[k], []).append(f"M{x + c*sc} {y + r*sc}h{(c2-c)*sc}v{sc}h-{(c2-c)*sc}z")
                c = c2
        body = "".join(f'<path d="{"".join(v)}" fill="{k}"/>' for k, v in by.items())
        s.add(f"<g>{anim}{body}</g>" if anim else f"<g>{body}</g>")

    def chip(s, x, y, label, hl=False, u=2):
        T = s.T
        w = tw(label, u) + 20
        h = 7*u + 14
        s.box(x, y, w, h, T["acc"] if hl else T["chip_bg"], T["acc"] if hl else T["chip_bd"], u=2)
        s.text(x + 10, y + 7, label, u, T["onacc"] if hl else T["fg"])
        return w

    def out(s):
        t = html.escape(s.title)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" '
                f'viewBox="0 0 {s.w} {s.h}" shape-rendering="crispEdges" role="img" aria-label="{t}">'
                f'<title>{t}</title>' + "".join(s.p) + "</svg>")


CHAR = [
    "....HHHHHH....", "...HHHHHHHH...", "..HHHHHHHHHH..", "..HHHHHHHHHH..",
    "..HHSSHHSSHH..", "..HSSSSSSSSH..", "..HSESSSSESH..", "..HSSSSSSSSH..",
    "..HHSSSSSSHH..", "...HHSSSSHH...", "....WSSSSW....", "...WWWWWWWW...",
    "..SWWWWWWWWS..", "..SWWWWWWWWS..", "..SWWWWWWWWS..", "...PPPPPPPP...",
    "...PPPPPPPP...", "...PPP..PPP...", "...WWW..WWW...",
]


def char_pal(T):
    return dict(H="#1A1A1A", S="#E0B48C", E="#1A1A1A", W="#FFFFFF", P="#4A4A4A")


HEART = [".##.##.", "#######", "#######", ".#####.", "..###..", "...#..."]
STAR = ["....#....", "....#....", "...###...", "#########", ".#######.", "..#####..",
        ".###.###.", ".##...##.", "#.......#"]
DOC = ["########", "#......#", "#.####.#", "#......#", "#.####.#", "#......#",
       "#.##...#", "#......#", "########"]
CLOUD = ["...####.....", "..######.##.", ".###########", "############"]


def sun(s, cx, cy, r, u, fill):
    d = []
    for y in range(cy - r, cy + r, u):
        dy = (y + u/2) - cy
        hw = math.sqrt(max(r*r - dy*dy, 0))
        hw = int(hw // u) * u
        if hw > 0:
            d.append(rd(cx - hw, y, 2*hw, u))
    s.path("".join(d), fill)


def ground(s, x0, x1, top, bottom):
    T = s.T
    s.rect(x0, top, x1 - x0, 8, T["acc"])
    s.rect(x0, top + 8, x1 - x0, bottom - top - 8, T["ground"])
    d = []
    for row in range(3):
        y = top + 8 + row*16
        d.append(rd(x0, y + 14, x1 - x0, 2))
        for x in range(x0 + (16 if row % 2 else 0), x1, 32):
            d.append(rd(x, y, 2, 16))
    s.path("".join(d), T["seam"])


def hero(tn):
    T = THEMES[tn]
    W, H, sd = 830, 340, 8
    s = Svg(W, H, "Rizky Rachma Putri, IT student focused on network administration and web development, pixel art hero banner", T)
    pw, ph = W - sd, H - sd
    s.box(0, 0, pw, ph, T["bg"], T["border"], u=4, shadow=T["shadow"], sd=sd)
    if T["stars"]:
        for i, (x, y) in enumerate([(500, 150), (552, 214), (492, 40), (540, 92), (786, 36)]):
            s.path(rd(x, y - 4, 4, 12) + rd(x - 4, y, 12, 4), T["fg"], BLINK if i % 2 == 0 else "")
    drift = steps(lambda i: f"{[0, 8, 16, 24, 16, 8, 0][i]} 0", 7, 14)
    s.add(f"<g>{drift}")
    for (x, y) in [(486, 62), (738, 34)]:
        s.sprite(CLOUD, {"#": T["cloud"]}, x, y, 6)
    s.add("</g>")
    sun(s, 676, 186, 96, 8, T["acc"])
    G = 268
    ground(s, 4, pw - 4, G, ph - 4)
    s.sprite(CHAR, char_pal(T), 620, G - 19*8, 8, BOB)
    s.text(40, 32, "PLAYER 1", 3, T["sub"])
    for i in range(3):
        s.sprite(HEART, {"#": T["acc"]}, 197 + i*36, 30, 4)
    s.text(40, 68, "RIZKY RACHMA", 6, T["fg"])
    s.text(40, 118, "PUTRI", 6, T["acc"])
    s.text(40, 182, "IT STUDENT | NETWORK & WEB DEV", 3, T["fg"])
    s.text(40, 210, "DEPOK, INDONESIA", 2, T["sub"])
    s.text(40, 236, "> PRESS START", 3, T["acc"], anim=BLINK)
    return s.out()


def section(tn, num, title):
    T = THEMES[tn]
    W, H = 830, 64
    s = Svg(W, H, f"Section {num}: {title}", T)
    s.notched(0, 8, 80, 48, 4, T["acc"])
    s.text(40, 20, num, 4, T["onacc"], anchor="m")
    s.text(104, 18, title, 4, T["fg"])
    x0 = 104 + tw(title, 4) + 24
    s.path("".join(rd(x, 28, 8, 8) for x in range(x0, W - 8, 16)), T["mute"])
    return s.out()


def button(tn, label, primary):
    T = THEMES[tn]
    W, H, sd = 258, 64, 8
    s = Svg(W, H, label, T)
    pw, ph = W - sd, H - sd
    border = T["fg"] if (tn == "light" or primary) else T["border"]
    s.box(0, 0, pw, ph, T["acc"] if primary else T["bg"], border, u=4, shadow=T["shadow"], sd=sd)
    s.text(pw // 2, (ph - 21) // 2, "> " + label, 3, T["onacc"] if primary else T["fg"], anchor="m")
    return s.out()


def player_card(tn):
    T = THEMES[tn]
    W, sd = 830, 8
    rows = [("NAME", "RIZKY RACHMA PUTRI"), ("CLASS", "IT STUDENT"), ("LEVEL", "SEMESTER 6"),
            ("GUILD", "BINA SARANA INFORMATIKA"), ("BASE", "DEPOK, INDONESIA"),
            ("FOCUS", "NETWORK, WEB, VISION"), ("HI-SCORE", "GPA 3.97 / 4.00")]
    H = 72 + 30*(len(rows) - 1) + 21 + 36 + sd
    s = Svg(W, H, "Player card: Rizky Rachma Putri, IT student at Bina Sarana Informatika, Depok", T)
    pw, ph = W - sd, H - sd
    s.box(0, 0, pw, ph, T["bg"], T["border"], u=4, shadow=T["shadow"], sd=sd)
    s.text(36, 30, "PLAYER CARD", 3, T["acc"])
    s.path("".join(rd(x, 54, 8, 4) for x in range(36, 560, 16)), T["mute"])
    for i, (k, v) in enumerate(rows):
        y = 72 + i*30
        s.text(36, y, k, 3, T["sub"])
        s.text(200, y, v, 3, T["acc"] if k == "HI-SCORE" else T["fg"])
    bx, by, bw, bh = pw - 36 - 160, 36, 160, ph - 72
    s.box(bx, by, bw, bh, T["acc"], T["fg"] if tn == "light" else T["border"], u=4)
    s.sprite(CHAR, char_pal(T), bx + (bw - 98)//2, by + bh - 133 - 16, 7, BOB)
    return s.out()


PROJECTS = [
    ("01", "SM SPORT CENTER", ["COURT BOOKING WITH QRIS PAYMENT", "AND DOUBLE BOOKING PREVENTION"], ["NEXT.JS", "DRIZZLE", "POSTGRES"], "LIVE"),
    ("02", "KAS AGUSTUSAN RT3", ["FUNDS MANAGER FOR NEIGHBORHOOD", "COMMITTEES WITH ORG CHART VIEW"], ["NEXT.JS", "MONGODB", "NEXTAUTH"], None),
    ("03", "DISCORD BOT", ["ALL IN ONE SERVER AUTOMATION", "WITH A NEXT.JS ADMIN DASHBOARD"], ["DISCORD.JS", "PRISMA", "RAILWAY"], "IN PROGRESS"),
    ("04", "ISLAND CRITTERS", ["COZY ROBLOX GAME ABOUT", "CATCHING AND TRADING CRITTERS"], ["ROBLOX", "LUAU"], "IN DEV"),
]


def project(tn, i):
    T = THEMES[tn]
    num, name, desc, chips, status = PROJECTS[i]
    W, H, sd = 416, 200, 8
    s = Svg(W, H, f"Project {num}: {name}. {' '.join(desc)}. Tech: {', '.join(chips)}", T)
    pw, ph = W - sd, H - sd
    s.box(0, 0, pw, ph, T["bg"], T["border"], u=4, shadow=T["shadow"], sd=sd)
    s.text(24, 24, f"PROJECT {num}", 2, T["sub"])
    if status:
        w = tw(status, 2) + 20
        s.box(pw - 24 - w, 16, w, 28, T["acc"], T["acc"], u=2)
        s.text(pw - 24 - w + 10, 23, status, 2, T["onacc"])
    s.text(24, 56, name, 3, T["fg"])
    for j, line in enumerate(desc):
        s.text(24, 96 + j*22, line, 2, T["sub"])
    x = 24
    for c in chips:
        x += s.chip(x, 148, c) + 8
    return s.out()


SKILLS = [
    ("WEB", ["HTML", "CSS", "JAVASCRIPT", "PHP", "LARAVEL", "NEXT.JS", "NODE.JS"]),
    ("CODE", ["JAVA", "PYTHON", "LUAU"]),
    ("DATA", ["MYSQL", "POSTGRESQL", "MONGODB"]),
    ("NETWORK", ["MIKROTIK MTCNA*", "ROUTING & SWITCHING", "IT SUPPORT", "TROUBLESHOOTING"]),
    ("VISION", ["OPENCV*", "COMPUTER VISION"]),
    ("DESIGN", ["FIGMA", "PHOTOSHOP", "PREMIERE PRO", "CANVA", "DRAW.IO"]),
    ("TOOLS", ["GIT", "GITHUB", "VS CODE", "NETBEANS"]),
]


def skills(tn):
    T = THEMES[tn]
    W, sd = 830, 8
    X0, XMAX, CH, GAP = 200, 830 - sd - 36, 28, 8
    layout, y = [], 72
    for cat, items in SKILLS:
        lines, cur, x = [], [], X0
        for it in items:
            lab = it.rstrip("*")
            w = tw(lab, 2) + 20
            if x + w > XMAX and cur:
                lines.append(cur)
                cur, x = [], X0
            cur.append((lab, it.endswith("*"), x))
            x += w + GAP
        lines.append(cur)
        layout.append((cat, lines, y))
        y += len(lines)*(CH + GAP) - GAP + 28
    H = y - 28 + 36 + sd
    s = Svg(W, H, "Skill tree: web, code, data, network, vision, design and tools", T)
    pw, ph = W - sd, H - sd
    s.box(0, 0, pw, ph, T["bg"], T["border"], u=4, shadow=T["shadow"], sd=sd)
    s.text(36, 30, "INVENTORY", 3, T["acc"])
    s.text(pw - 36, 34, "BLUE: CERTIFIED", 2, T["sub"], anchor="r")
    for k, (cat, lines, y0) in enumerate(layout):
        s.text(36, y0 + 4, cat, 3, T["fg"])
        for li, line in enumerate(lines):
            for lab, hl, x in line:
                s.chip(x, y0 + li*(CH + GAP), lab, hl)
        if k < len(layout) - 1:
            yy = y0 + len(lines)*(CH + GAP) - GAP + 12
            s.path("".join(rd(x, yy, 8, 4) for x in range(36, pw - 36, 16)), T["mute"])
    return s.out()


def record(tn):
    T = THEMES[tn]
    W, sd, gap = 830, 8, 16
    cw, chh = (W - sd - 2*gap)//3, 204
    certs = [("MTCNA", ["MIKROTIK CERTIFIED", "NETWORK ASSOCIATE"]),
             ("OPENCV", ["OPENCV UNIVERSITY", "BOOTCAMP", "CERT. OF EXCELLENCE", "GRADE: 100%"]),
             ("UJIKOM", ["WORKSHOP UJIKOM", "BASIS DATA", "G2ACADEMY", "CERT. OF COMPLETION"])]
    y2 = chh + sd + 16
    H = y2 + 160 + sd
    s = Svg(W, H, "Track record: MTCNA, OpenCV Bootcamp, Workshop UJIKOM Basis Data, and a 2025 Jurnal Informatika paper", T)
    for i, (big, lines) in enumerate(certs):
        x = i*(cw + gap)
        s.box(x, 0, cw, chh, T["bg"], T["border"], u=4, shadow=T["shadow"], sd=sd)
        s.sprite(STAR, {"#": T["acc"]}, x + 20, 20, 4)
        s.text(x + 76, 24, "CERTIFICATION", 2, T["sub"])
        s.text(x + 20, 74, big, 3, T["acc"])
        for j, l in enumerate(lines):
            s.text(x + 20, 110 + j*22, l, 2, T["fg"])
    pw = W - sd
    s.box(0, y2, pw, 160, T["bg"], T["border"], u=4, shadow=T["shadow"], sd=sd)
    s.sprite(DOC, {"#": T["acc"]}, 24, y2 + 24, 5)
    s.text(84, y2 + 24, "PUBLISHED PAPER", 3, T["acc"])
    s.text(84, y2 + 62, "COMPARATIVE OPTIMIZATION OF EFFICIENTNETB3, MOBILENETV2,", 2, T["fg"])
    s.text(84, y2 + 84, "AND RESNET50 FOR WASTE CLASSIFICATION", 2, T["fg"])
    s.text(84, y2 + 116, "JURNAL INFORMATIKA, 12(2), 131-137, 2025", 2, T["sub"])
    return s.out()


def footer(tn):
    T = THEMES[tn]
    W, H = 830, 250
    s = Svg(W, H, "Game on. Thanks for visiting. A pixel character walks toward a goal flag.", T)
    s.text(W//2, 24, "GAME ON", 8, T["fg"], anchor="m")
    s.text(W//2, 96, "THANKS FOR VISITING", 3, T["acc"], anchor="m", anim=BLINK)
    G = 200
    ground(s, 0, W, G, H)
    s.rect(776, G - 96, 6, 96, T["fg"])
    for k in range(5):
        s.rect(782, G - 96 + k*6, 36 - k*6, 6, T["acc"])
    walk = steps(lambda i: f"{i*8} 0", 88, 12)
    bob = steps(lambda i: ["0 0", "0 -4", "0 0"][i], 3, 0.5)
    s.add(f"<g>{walk}")
    s.sprite(CHAR, char_pal(T), 24, G - 19*4, 4, bob)
    s.add("</g>")
    return s.out()


def main():
    os.makedirs(OUT, exist_ok=True)
    for tn in THEMES:
        files = {"hero": hero(tn), "btn-repos": button(tn, "REPOSITORIES", True),
                 "btn-email": button(tn, "EMAIL ME", False), "btn-live": button(tn, "LIVE DEMO", True),
                 "sec-profile": section(tn, "01", "PLAYER PROFILE"), "sec-work": section(tn, "02", "SELECTED WORK"),
                 "sec-skills": section(tn, "03", "SKILL TREE"), "sec-activity": section(tn, "04", "ACTIVITY"),
                 "sec-record": section(tn, "05", "TRACK RECORD"), "player-card": player_card(tn),
                 "skills": skills(tn), "record": record(tn), "footer": footer(tn)}
        for i in range(len(PROJECTS)):
            files[f"project-{i+1}"] = project(tn, i)
        for name, svg in files.items():
            with open(os.path.join(OUT, f"{name}-{tn}.svg"), "w") as f:
                f.write(svg)
    print("done", len(os.listdir(OUT)), "files")


if __name__ == "__main__":
    main()
