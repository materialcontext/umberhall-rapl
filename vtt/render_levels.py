"""High-quality SVG renderer for the layered scenes: textured rock and floors, walls with real thickness,
per-room furniture from the key, and light glows. Output matches the canonical frame exactly."""
import math, random
import svgkit as K
from svgkit import Draw, rectangles
from decor import DECOR

# level style: rock, floor pattern maker, floor base, accents
STYLE = {
    "undercroft": dict(rock="#2a2521", rockd="#1b1713", rockl="#3a332c", floor="#c3b9a3", line="#9e937d",
                       pat="flagstone", wall="#8b8271", walld="#514a3e", tint="#2b2118"),
    "cisterns":   dict(rock="#1d2a30", rockd="#121b20", rockl="#2b3a42", floor="#7fa3b4", line="#5d8195",
                       pat="brick", wall="#6d8796", walld="#35474f", tint="#0e2129"),
    "road":       dict(rock="#1a1b20", rockd="#101116", rockl="#26272e", floor="#6e737c", line="#4a4f57",
                       pat="flagstone", wall="#585d66", walld="#2b2f35", tint="#0d0e12"),
    "vault":      dict(rock="#221c2b", rockd="#161120", rockl="#322a3e", floor="#b3a7c0", line="#8c7f9c",
                       pat="flagstone", wall="#7f7490", walld="#463d55", tint="#1a1422"),
    "unfinished": dict(rock="#d8d0bb", rockd="#c6bda6", rockl="#e6dfcc", floor="#efe8d6", line="#b9ae94",
                       pat="planks", wall="#b5a98d", walld="#8a7f66", tint="#efe6cf"),
}
for k in ("t1", "t2", "t3", "t5", "t7"):
    STYLE[k] = dict(rock="#241f1a", rockd="#171310", rockl="#332c24", floor="#cabfa6", line="#a1977e",
                    pat="planks" if k in ("t2", "t3", "t5") else "flagstone",
                    wall="#948a76", walld="#57503f", tint="#2a2018")

WALL_W = 0.36
# rooms whose floor is not the level default: a board floor, packed earth, ice or a rug
ROOM_FLOOR = {
    "U8": "planks", "U10": "planks", "U16": "planks", "U19": "planks", "U18": "planks", "U20": "planks",
    "U7": "planks", "U3": "planks", "T2": "planks", "T3": "planks", "T5": "planks", "X6": "planks",
    "U5": "ice", "U11": "ice", "R4": "earth", "R6": "earth", "R3": "earth", "P9": "earth", "P8": "earth",
    "U14": "marble", "U12": "marble", "U13": "marble",
}        # painted wall thickness, in squares (the wall line sits 0.18 out: see geom.OUTSET)

def defs(u, st, key):
    p = []
    pat = {"flagstone": K.flagstone, "brick": K.brick, "planks": K.planks}[st["pat"]]
    if st["pat"] == "brick": p.append(pat(f"floor_{key}", u * 2, st["floor"], st["line"]))
    else: p.append(pat(f"floor_{key}", u * 2, st["floor"], st["line"], K.shade(st["floor"], 26)) if st["pat"] == "flagstone"
                   else pat(f"floor_{key}", u * 2, st["floor"], st["line"]))
    p.append(K.rockface(f"rock_{key}", u * 3, st["rock"], st["rockd"], st["rockl"]))
    p.append(K.water(f"water_{key}", u * 1.5, "#2f6285", "#6fa7c9"))
    p.append(K.brick(f"wall_{key}", u * 1.2, st["wall"], st["walld"]))
    p.append(K.planks(f"planks_{key}", u * 1.6, "#8a6a44", "#5a4128"))
    p.append(K.earth(f"earth_{key}", u * 1.6, "#5d4b36", "#42341f"))
    p.append(K.flagstone(f"marble_{key}", u * 2, "#cfc6d8", "#a79cb4", "#e8e2ef", seed=11))
    p.append(K.pattern(f"ice_{key}", u * 1.6, "".join(
        [f'<rect width="{u*1.6}" height="{u*1.6}" fill="#d8e8f2"/>'] +
        [f'<path d="M{u*1.6*a:.1f} 0 l{u*0.5:.1f} {u*1.6:.1f}" stroke="#b6cfe0" stroke-width="{u*0.03:.1f}" fill="none"/>' for a in (0.2, 0.55, 0.85)])))
    p.append(K.pattern("grit", u * 1.1, "".join(
        [f'<circle cx="{(i*7%11)/11*u*1.1:.1f}" cy="{(i*5%13)/13*u*1.1:.1f}" r="{u*0.012:.2f}" fill="#000" opacity="0.5"/>' for i in range(26)])))
    p.append(f'<filter id="blur1"><feGaussianBlur stdDeviation="{u*0.06:.2f}"/></filter>')
    p.append(f'<filter id="soft"><feGaussianBlur stdDeviation="{u*0.5:.2f}"/></filter>')
    p.append(f'<radialGradient id="glow_{key}"><stop offset="0%" stop-color="#ffd9a0" stop-opacity=".55"/>'
             f'<stop offset="60%" stop-color="#ffb765" stop-opacity=".18"/><stop offset="100%" stop-color="#ff9a3c" stop-opacity="0"/></radialGradient>')
    p.append(f'<radialGradient id="vig_{key}" cx="50%" cy="50%" r="72%"><stop offset="55%" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="100%" stop-color="#000" stop-opacity=".45"/></radialGradient>')
    return "<defs>" + "".join(p) + "</defs>"

WATER_ROOMS = {"R1", "R2", "R7", "R8", "R9", "R10", "P6"}

def overlay(d, L, level, M):
    """Level-wide features that are not rooms: the Road's rails, the water crossing the Crossroads."""
    if L.KEY == "beneath" and level == "road":
        x0, y0, x1 = 0 + M, 66 + M, 116 + M
        for i in range(int((x1 - x0) * 2)):                   # sleepers, laid first
            sx = x0 + i * 0.5
            d.line(sx, y0 + 1.85, sx, y0 + 4.15, "#584b3a", 0.11, op=.55)
        for ry in (y0 + 2.1, y0 + 3.9):                       # iron rails, bright enough to read
            d.line(x0, ry, x1, ry, "#23272d", 0.20, op=.95)
            d.line(x0, ry - 0.045, x1, ry - 0.045, "#cdd6de", 0.075, op=.95)
            d.line(x0, ry + 0.075, x1, ry + 0.075, "#11141a", 0.05, op=.7)
        for i in range(6):                                    # blood-lamp brackets
            d.rect(x0 + 6 + i * 20, y0 + 0.35, 0.5, 0.5, "#5a2a24", "#2a1210", 0.04, rx=0.1)
        d.rect(60.2 + M, 66 + M, 1.6, 6, "url(#water_beneath_road)", op=.85)   # the Siphon's channel
    if L.KEY == "beneath" and level == "cisterns":
        d.rect(48 + M, 42 + M, 18 + 0.0, 14, "url(#water_beneath_cisterns)", op=.55)

def render(L, level, cells, walls, doors, lights=(), u=None):
    """Returns an SVG string for one level of a layout, in the canonical frame (margin included)."""
    u = u or L.PPG; M = L.MARGIN
    st = STYLE.get(level, STYLE["undercroft"]); key = f"{L.KEY}_{level}"
    W, H = (L.FW + 2 * M) * u, (L.FH + 2 * M) * u
    d = Draw(u)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', defs(u, st, key)]
    o.append(f'<rect width="{W}" height="{H}" fill="{st["rock"]}"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#rock_{key})" opacity="0.85"/>')

    shift = lambda c: {(x + M, y + M) for x, y in c}
    cs = shift(cells)
    rects = rectangles(cs)
    # a carved lip of pale stone around the floor, so the rooms look cut rather than pasted on
    for (x, y, w, h) in rects:
        d.rect(x - 0.2, y - 0.2, w + 0.4, h + 0.4, K.shade(st["rockl"], 34), op=.95)
        d.rect(x - 0.09, y - 0.09, w + 0.18, h + 0.18, K.shade(st["rockl"], 60), op=.8)
    for (x, y, w, h) in rects: d.rect(x, y, w, h, st["tint"])
    for (x, y, w, h) in rects: d.rect(x, y, w, h, f'url(#floor_{key})')
    # per-room floor materials
    for rid, lv, rx, ry, rw, rh, shape in L.rooms():
        if lv != level: continue
        mat = ROOM_FLOOR.get(rid)
        if mat: d.rect(rx + M, ry + M, rw, rh, f'url(#{mat}_{key})' if mat != "grit" else "url(#grit)")
    o.append(d.svg()); d.parts.clear()

    rooms = {r[0]: r for r in L.rooms()}
    # water rooms get their own surface
    for rid, lv, x, y, w, h, shape in L.rooms():
        if lv == level and rid in WATER_ROOMS:
            d.rect(x + M, y + M, w, h, f'url(#water_{key})', op=.92)
    overlay(d, L, level, M)
    # per-room furniture
    for rid, lv, x, y, w, h, shape in L.rooms():
        if lv != level: continue
        fn = DECOR.get(rid)
        if fn:
            d.add(f'<g>')
            fn(d, x + M, y + M, w, h, abs(hash(rid)) % 9999)
            d.add('</g>')
    o.append(d.svg()); d.parts.clear()

    # walls: a thick painted body under the thin Foundry line, with a drop shadow inward
    body, edge = [], []
    for (a, b) in walls:
        ax, ay, bx, by = a[0] + M, a[1] + M, b[0] + M, b[1] + M
        body.append(f'<line x1="{ax*u:.1f}" y1="{ay*u:.1f}" x2="{bx*u:.1f}" y2="{by*u:.1f}"/>')
    if body:
        g = "".join(body)
        o.append(f'<g stroke="#000" stroke-opacity=".45" stroke-width="{(WALL_W+0.10)*u:.1f}" stroke-linecap="square" '
                 f'transform="translate({0.05*u:.1f},{0.07*u:.1f})" filter="url(#blur1)">{g}</g>')
        o.append(f'<g stroke="url(#wall_{key})" stroke-width="{WALL_W*u:.1f}" stroke-linecap="square">{g}</g>')
        o.append(f'<g stroke="{st["walld"]}" stroke-width="{WALL_W*u:.1f}" stroke-linecap="square" fill="none" opacity=".35">{g}</g>')
        o.append(f'<g stroke="{K.shade(st["wall"], 22)}" stroke-width="{0.05*u:.1f}" stroke-linecap="square" opacity=".8">{g}</g>')
    # doors drawn as leaves in their openings
    for dr in doors:
        (ax, ay), (bx, by) = dr[0], dr[1]
        ax, ay, bx, by = ax + M, ay + M, bx + M, by + M
        d.line(ax, ay, bx, by, "#6d4a2a", WALL_W * 0.8, cap="butt")
        d.line(ax, ay, bx, by, "#8a6238", WALL_W * 0.45, cap="butt")
        mx, my = (ax + bx) / 2, (ay + by) / 2
        d.circle(mx + (0.12 if abs(ay - by) > abs(ax - bx) else 0), my + (0.12 if abs(ax - bx) >= abs(ay - by) else 0), 0.06, "#d8c48a")
    o.append(d.svg()); d.parts.clear()

    # light pools
    for lt in lights:
        lx, ly, rad = lt[1] + M, lt[2] + M, max(3.0, lt[3] / 5.0)
        o.append(f'<circle cx="{lx*u:.1f}" cy="{ly*u:.1f}" r="{rad*u:.1f}" fill="url(#glow_{key})"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#grit)" opacity="0.5"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#vig_{key})"/>')
    o.append('</svg>')
    return "".join(o)
