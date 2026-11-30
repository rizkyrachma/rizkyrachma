#!/usr/bin/env python3
"""Generate pixel-art SVG assets (dark + light) for GitHub profile README.
Aligned with Pixel Art Design System:
- Colors: primary #1A1A1A, secondary #4A4A4A, tertiary #0066FF, neutral #FFFFFF.
- Typography: Press Start 2P inspired built-in 5x7 bitmap font.
- Layout: 8px base grid, 8px notched/rounded corners, blocky retro aesthetic."""
import os, html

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
.#.#.
..#..
..#..
..#..
.#.#.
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
#..##
#.#.#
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
..##.
.#...
#....
#####

3
.###.
#...#
....#
..##.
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
.###.
#....
####.
#...#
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
....#
.###.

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

/
....#
...#.
...#.
..#..
.#...
.#...
#....

|
..#..
..#..
..#..
..#..
..#..
..#..
..#..

·
.....
.....
..#..
.###.
..#..
.....
.....

>
#....
.#...
..#..
...#.
..#..
.#...
#....

!
..#..
..#..
..#..
..#..
..#..
.....
..#..

?
.###.
#...#
....#
...#.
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

&
.##..
#..#.
.#.#.
..#..
#.#.#
#..#.
.##.#

[
.###.
.#...
.#...
.#...
.#...
.#...
.###.

]
.###.
...#.
...#.
...#.
...#.
...#.
.###.

_
.....
.....
.....
.....
.....
.....
#####

*
.....
.#.#.
..#..
#####
..#..
.#.#.
.....

@
.###.
#...#
#.###
#.#.#
#.###
#....
.###.

#
.....
.#.#.
#####
.#.#.
#####
.#.#.
.....

=
.....
#####
.....
#####
.....
.....
.....

;
.....
..#..
.....
..#..
..#..
.#...
.....

'
..#..
..#..
..#..
.....
.....
.....
.....
"""

GLYPHS = {}
for block in GLYPH_SRC.strip().split("\n\n"):
    ls = block.split("\n")
    assert len(ls) == 8 and all(len(r) == 5 for r in ls[1:]), (ls[0], len(ls))
    GLYPHS[ls[0]] = ls[1:]

THEMES = {
    "dark": dict(
        bg="#1A1A1A",
        card_bg="#242424",
        fg="#FFFFFF",
        sub="#A0A0A0",
        acc="#0066FF",
        acc_dim="#0052CC",
        onacc="#FFFFFF",
        border="#3A3A3A",
        chip_bg="#2D2D2D",
        chip_bd="#4A4A4A",
        mute="#4A4A4A",
        green="#00E676",
        bar_primary_top="#3385FF",
        bar_primary_left="#0066FF",
        bar_primary_right="#0052CC",
        bar_secondary_top="#FFD166",
        bar_secondary_left="#F1B656",
        bar_secondary_right="#B8860B",
        bar_other_top="#4A4A4A",
        bar_other_left="#333333",
        bar_other_right="#242424",
    ),
    "light": dict(
        bg="#FFFFFF",
        card_bg="#F5F5F7",
        fg="#1A1A1A",
        sub="#4A4A4A",
        acc="#0066FF",
        acc_dim="#0052CC",
        onacc="#FFFFFF",
        border="#D8D8D8",
        chip_bg="#FFFFFF",
        chip_bd="#D0D0D0",
        mute="#D0D0D0",
        green="#00A854",
        bar_primary_top="#66A3FF",
        bar_primary_left="#0066FF",
        bar_primary_right="#0052CC",
        bar_secondary_top="#FBBF24",
        bar_secondary_left="#F59E0B",
        bar_secondary_right="#B45309",
        bar_other_top="#E0E0E0",
        bar_other_left="#C8C8C8",
        bar_other_right="#B0B0B0",
    ),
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
        if ch in ("·", "•", "‧", "∙"):
            ch = "·"
        g = GLYPHS.get(ch)
        if not g:
            cx += adv(" ", u)
            continue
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


BLINK = ('<animate attributeName="opacity" values="1;0;1" keyTimes="0;0.5;1" dur="1.2s" '
         'calcMode="discrete" repeatCount="indefinite"/>')
BOB = steps(lambda i: ["0 0", "0 -4", "0 0"][i], 3, 0.8)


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

    def box(s, x, y, w, h, fill, border, u=3):
        s.notched(x, y, w, h, u, border)
        s.notched(x + 2, y + 2, w - 4, h - 4, u, fill)

    def dotted_line(s, x0, x1, y, step=6, dot=2, fill=None):
        if fill is None:
            fill = s.T["mute"]
        d = [rd(x, y, dot, dot) for x in range(int(x0), int(x1), step)]
        s.path("".join(d), fill)

    def dotted_line_v(s, x, y0, y1, step=6, dot=2, fill=None):
        if fill is None:
            fill = s.T["mute"]
        d = [rd(x, y, dot, dot) for y in range(int(y0), int(y1), step)]
        s.path("".join(d), fill)

    def iso_bar(s, x, y, w, d, h, top_col, left_col, right_col):
        hw = w // 2
        top = f"M{x} {y - h - d} L{x + hw} {y - h} L{x} {y - h + d} L{x - hw} {y - h} Z"
        left = f"M{x - hw} {y - h} L{x} {y - h + d} V{y + d} L{x - hw} {y} Z"
        right = f"M{x} {y - h + d} L{x + hw} {y - h} V{y} L{x} {y + d} Z"
        s.path(top, top_col)
        s.path(left, left_col)
        s.path(right, right_col)

    def chip(s, x, y, label, hl=False, u=1):
        T = s.T
        pad = 12 if u == 1 else 14
        w = tw(label, u) + pad
        h = 7*u + 8
        s.box(x, y, w, h, T["acc"] if hl else T["chip_bg"], T["acc"] if hl else T["chip_bd"], u=2)
        fg = T["onacc"] if hl else (T["fg"] if u >= 2 else T["sub"])
        s.text(x + pad//2, y + 4, label, u, fg)
        return w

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
    return dict(H=T["fg"], S="#E0B48C", E=T["card_bg"], W=T["acc"], P=T["sub"])


def hero(tn):
    T = THEMES[tn]
    W, H = 800, 160
    s = Svg(W, H, "Rizky Rachma Putri - IT Student | Network & Web Developer", T)
    s.box(0, 0, W, H, T["card_bg"], T["border"], u=4)

    # Top status bar
    s.rect(20, 13, 6, 6, T["green"])
    s.text(32, 12, "STATUS: ONLINE // AVAILABLE FOR OPPORTUNITIES", 1, T["sub"])
    s.text(W - 20, 12, "DEPOK, ID // 2026", 1, T["sub"], anchor="r")
    s.dotted_line(20, W - 20, 26, step=6, dot=2)

    # Left content
    s.text(24, 38, "// IDENTITY // PLAYER_01", 1, T["acc"])
    s.text(24, 54, "RIZKY RACHMA PUTRI", 3, T["fg"])
    s.text(24, 86, "IT STUDENT // NETWORK & WEB DEVELOPER", 2, T["sub"])

    # Badges row
    bx = 24
    bx += s.chip(bx, 118, "UNIV. BINA SARANA INFORMATIKA", hl=False) + 8
    bx += s.chip(bx, 118, "SEMESTER 6", hl=False) + 8
    bx += s.chip(bx, 118, "MIKROTIK MTCNA", hl=True) + 8
    bx += s.chip(bx, 118, "GPA 3.97", hl=False) + 8

    # Right avatar box
    aw, ah = 90, 110
    ax, ay = W - aw - 20, 36
    s.box(ax, ay, aw, ah, T["bg"], T["border"], u=3)
    s.text(ax + aw//2, ay + 8, "AVATAR", 1, T["sub"], anchor="m")
    s.dotted_line(ax + 8, ax + aw - 8, ay + 20, step=4, dot=1)
    s.sprite(CHAR, char_pal(T), ax + (aw - 42)//2, ay + 32, 3, BOB)

    return s.out()


def section(tn, num, title, tag=""):
    T = THEMES[tn]
    W, H = 800, 32
    s = Svg(W, H, f"Section {num}: {title}", T)
    s.rect(0, 8, 4, 16, T["acc"])
    sec_text = f"// {num}. {title}"
    s.text(14, 10, sec_text, 2, T["fg"])

    x_start = 14 + tw(sec_text, 2) + 16
    if tag:
        s.text(W, 12, tag, 1, T["sub"], anchor="r")
        x_end = W - tw(tag, 1) - 16
    else:
        x_end = W
    if x_end > x_start:
        s.dotted_line(x_start, x_end, 16, step=6, dot=2)
    return s.out()


def button(tn, label, primary=False):
    T = THEMES[tn]
    W, H = 258, 38
    s = Svg(W, H, label, T)
    bg = T["acc"] if primary else T["card_bg"]
    bd = T["acc"] if primary else T["border"]
    s.box(0, 0, W, H, bg, bd, u=3)
    fg = T["onacc"] if primary else T["fg"]
    s.text(W // 2, 12, "> " + label, 2, fg, anchor="m")
    return s.out()


PROJECTS = [
    ("01", "SCRAPING ARTIKEL NEWS", "ACTIVE",
     ["AGRO-NEWS SCRAPING PIPELINE // AI RELEVANCE CLASSIFIER", "SPOKESPERSON ENTITY MAPPER & STRUCTURED EXCEL EXPORT"],
     ["PYTHON", "GEMINI API", "EXA.AI", "PANDAS"]),
    ("02", "SERKOM BNSP SPORT CENTER", "CERTIFIED",
     ["COURT RESERVATION & VENUE MANAGEMENT SYSTEM", "SUPABASE POSTGRESQL BACKEND // PDF & EXCEL REPORTING"],
     ["REACT 19", "VITE", "SUPABASE", "TAILWIND"]),
]


def project(tn, i):
    T = THEMES[tn]
    num, name, status, desc, chips = PROJECTS[i]
    W, H = 395, 130
    s = Svg(W, H, f"Project {num}: {name}", T)
    s.box(0, 0, W, H, T["card_bg"], T["border"], u=3)

    # Header row
    s.text(16, 14, f"[{num}]", 1, T["acc"])
    s.text(42, 11, name, 2, T["fg"])

    # Status tag
    sw = tw(status, 1) + 10
    sh = 14
    sx = W - 16 - sw
    is_live = status in ("LIVE", "ACTIVE", "CERTIFIED")
    s.box(sx, 10, sw, sh, T["acc"] if is_live else T["chip_bg"], T["acc"] if is_live else T["chip_bd"], u=1)
    s.text(sx + 5, 13, status, 1, T["onacc"] if is_live else T["sub"])

    # Dotted divider
    s.dotted_line(16, W - 16, 32, step=6, dot=2)

    # Description lines
    for j, line in enumerate(desc):
        s.text(16, 46 + j*16, line, 1, T["sub"])

    # Tech chips
    cx = 16
    for c in chips:
        cx += s.chip(cx, 92, c) + 6

    return s.out()


LANG_DATA = [
    ("PY", 2, 75, "bar_primary"),
    ("TS", 2, 75, "bar_secondary"),
    ("PHP", 2, 75, "bar_other"),
    ("JS", 1, 38, "bar_other"),
    ("HTML", 1, 38, "bar_other"),
    ("SQL", 1, 38, "bar_other"),
]

STACK_SECTIONS = [
    ("01", "BACKEND SYSTEMS", "PYTHON / LARAVEL / SUPABASE / POSTGRESQL / MYSQL"),
    ("02", "PRODUCT INTERFACE", "TYPESCRIPT / JAVASCRIPT / REACT 19 / NEXT.JS / TAILWIND CSS"),
    ("03", "WORKFLOW & OPS", "GIT / GITHUB ACTIONS / VITE / REST API / DOCKER"),
    ("04", "EXTENDING NEXT", "MIKROTIK MTCNA / COMPUTER VISION / OPENCV / AI AGENTS"),
]


def skills(tn):
    T = THEMES[tn]
    W, H = 800, 244
    s = Svg(W, H, "Language Distribution & Working Stack", T)
    s.box(0, 0, W, H, T["card_bg"], T["border"], u=4)

    # Left pane: Language Distribution
    s.text(24, 16, "LANGUAGE DISTRIBUTION", 2, T["fg"])
    s.text(376, 18, "6 ORIGINAL REPOS (8 PUBLIC)", 1, T["sub"], anchor="r")
    s.dotted_line(24, 376, 34, step=6, dot=2)

    baseline_y = 176
    bar_w, bar_d = 26, 6
    for i, (lab, count, height, col_key) in enumerate(LANG_DATA):
        cx = 52 + i * 55
        top_col = T[f"{col_key}_top"]
        left_col = T[f"{col_key}_left"]
        right_col = T[f"{col_key}_right"]

        s.iso_bar(cx, baseline_y, bar_w, bar_d, height, top_col, left_col, right_col)

        # Number on top of bar
        s.text(cx, baseline_y - height - bar_d - 12, str(count), 2, T["fg"], anchor="m")

        # Label below bar
        s.text(cx, baseline_y + bar_d + 10, lab, 1, T["sub"], anchor="m")

    # Source attribution at bottom
    s.text(24, 224, "SOURCE: GITHUB.COM/RIZKYRACHMA PUBLIC REPOS // 2026", 1, T["sub"])

    # Center vertical divider
    s.dotted_line_v(395, 16, 228, step=6, dot=2)

    # Right pane: Working Stack
    s.text(415, 16, "WORKING STACK", 2, T["fg"])
    s.text(776, 18, "DAILY TOOLS", 1, T["acc"], anchor="r")
    s.dotted_line(415, 776, 34, step=6, dot=2)

    for i, (num, cat, items) in enumerate(STACK_SECTIONS):
        y = 44 + i * 46
        s.text(415, y + 3, num, 1, T["acc"])
        s.text(438, y, cat, 2, T["fg"])
        s.text(438, y + 20, items, 1, T["sub"])
        if i < len(STACK_SECTIONS) - 1:
            s.dotted_line(415, 776, y + 36, step=6, dot=2)

    return s.out()


def footer(tn):
    T = THEMES[tn]
    W, H = 800, 64
    s = Svg(W, H, "Profile Footer", T)
    s.box(0, 0, W, H, T["card_bg"], T["border"], u=3)

    # Mini avatar on left
    s.sprite(CHAR, char_pal(T), 20, 14, 2)

    # Footer text
    s.text(60, 16, "RIZKY RACHMA PUTRI // GITHUB PROFILE", 2, T["fg"])
    s.text(60, 36, "OPEN FOR COLLABORATION // RIZKYRACHMA292@GMAIL.COM", 1, T["sub"])

    # Blinking prompt on right
    s.text(W - 20, 24, "SYSTEM: READY _", 2, T["acc"], anchor="r", anim=BLINK)

    return s.out()


def main():
    os.makedirs(OUT, exist_ok=True)
    for tn in THEMES:
        files = {
            "hero": hero(tn),
            "btn-repos": button(tn, "REPOSITORIES", True),
            "btn-email": button(tn, "EMAIL ME", False),
            "btn-live": button(tn, "LIVE DEMO", False),
            "sec-repo": section(tn, "01", "SELECTED REPOSITORIES", "[ 2 PROJECTS ]"),
            "sec-activity": section(tn, "02", "ACTIVITY & CONTRIBUTIONS", "[ 12H SYNC ]"),
            "sec-stack": section(tn, "03", "TECH STACK & TOOLS", "[ INVENTORY ]"),
            "skills": skills(tn),
            "footer": footer(tn),
        }
        for i in range(len(PROJECTS)):
            files[f"project-{i+1}"] = project(tn, i)

        for name, svg in files.items():
            path = os.path.join(OUT, f"{name}-{tn}.svg")
            with open(path, "w", encoding="utf-8") as f:
                f.write(svg)
    print("Generated all pixel art design system assets successfully!")


if __name__ == "__main__":
    main()
