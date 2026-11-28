#!/usr/bin/env python3
"""Kernel-workshop pixel banner for Awesome Craft CUDA. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "V": ["101", "101", "101", "101", "010"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#dce8e4"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Cool slate wall
wall = ["#101418", "#14181e", "#181e26", "#1c222c", "#222834", "#283040", "#2e3848"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0a0c10")
r(0, 28, W, 1, "#3a4858")

title = "CRAFT CUDA"
tx, ty = 30, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#dce8e4")

# Ceiling LEDs
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#3dbea0", "#7ea8b8", "#e0b070", "#c4844a"][i % 4]
    r(x, 8, 1, 1, col, cls)

# Bench
r(2, 26, 96, 2, "#3a4858")
r(2, 28, 96, 5, "#12161c")
r(2, 28, 96, 1, "#5a6a78")

# Left: a grid of thread-block tiles
r(6, 13, 22, 13, "#141820")
r(6, 13, 22, 1, "#3dbea0")
tiles = [
    (8, 16), (10, 16), (12, 16), (14, 16), (16, 16), (18, 16), (20, 16), (22, 16),
    (8, 18), (10, 18), (12, 18), (14, 18), (16, 18), (18, 18), (20, 18), (22, 18),
    (8, 20), (10, 20), (12, 20), (14, 20), (16, 20), (18, 20), (20, 20), (22, 20),
    (8, 22), (10, 22), (12, 22), (14, 22), (16, 22), (18, 22), (20, 22), (22, 22),
]
for i, (x, y) in enumerate(tiles):
    cls = ["glow", "glow2", "glow3", "led"][i % 4]
    col = ["#3dbea0", "#2a8f7a", "#7ea8b8", "#c4844a"][i % 4]
    r(x, y, 1, 1, col, cls)

# Centre: a kernel workbench with tiled lanes
r(32, 13, 36, 13, "#141820")
r(32, 13, 36, 1, "#c4844a")
# three compute lanes
r(34, 16, 10, 5, "#1c2430")
r(36, 17, 6, 1, "#3dbea0", "led")
r(36, 19, 6, 1, "#7ea8b8", "led2")
r(46, 16, 10, 5, "#1c2430")
r(48, 17, 6, 1, "#e0b070", "glow")
r(48, 19, 6, 1, "#c4844a", "led3")
r(58, 16, 8, 5, "#1c2430")
r(60, 17, 4, 3, "#3dbea0", "glow2")
# occupancy / progress bar
r(34, 22, 32, 2, "#1a2028")
r(35, 22, 10, 1, "#3dbea0", "sweep")
r(46, 22, 8, 1, "#7ea8b8", "led")
r(55, 22, 4, 1, "#e0b070", "glow3")

# Right: a profiler scope
r(72, 13, 22, 13, "#141820")
r(72, 13, 22, 1, "#7ea8b8")
r(74, 16, 18, 8, "#0e1218")
# scope ticks
for x in range(76, 91, 3):
    r(x, 19, 1, 1, "#2a3440")
r(76, 20, 2, 1, "#3dbea0", "led")
r(79, 18, 2, 1, "#7ea8b8", "led2")
r(82, 17, 2, 1, "#e0b070", "glow")
r(85, 18, 2, 1, "#c4844a", "glow2")
r(88, 21, 2, 1, "#3dbea0", "sweep")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#b8c8c4">'
    f"&gt; open libraries, toolkit is not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-cuda.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
