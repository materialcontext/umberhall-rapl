"""The underground as three stacked v14 levels on one shared 5-ft frame.
Frame: 116 x 88 squares (the 58 x 44 ten-foot sheet doubled) plus MARGIN on every side.
Surface alignment: underground 5-ft coordinate u sits beneath surface tile u+1 (surface scene coord = under scene coord + 1)."""
from geom import merge_edges, OUTSET
from layout_common import outset_doors
from under_data import ROOMS, CORR

MARGIN = 3
FW, FH = 116, 88                     # frame in 5-ft squares, before margin
LEVELS = {                            # key: (name, elevation bottom, top, sort)
    "undercroft": ("The Undercroft (Worm)", -14, 0, 2),
    "cisterns":   ("The Root Cisterns", -39, -15, 1),
    "road":       ("The Pale Road (Pike)", -70, -40, 0),
}
def room_level(rid):
    if rid.startswith("R"): return "cisterns"
    if rid.startswith("U") or rid in ("T6", "P9"): return "undercroft"
    return "road"

EXTRA_ROOMS = {"P2x": (25, 32, 6, 5)}             # the Crossroads widening (road level)
ROAD_BAND = (0, 33, 58, 3)                       # the Pale Road itself, full width
T6_CIRCLE = ((3.5, 3.5), 2.3)                    # tower cellar, 10-ft units

def _touch(pt):
    """Rooms whose rectangle (10-ft units) contains/abuts a corridor endpoint."""
    x, y = pt; hits = set()
    for rid, (rx, ry, w, h) in ROOMS.items():
        if rx - 0.6 <= x <= rx + w + 0.6 and ry - 0.6 <= y <= ry + h + 0.6: hits.add(rid)
    if (x - 3.5) ** 2 + (y - 3.5) ** 2 <= (2.3 + 0.6) ** 2: hits.add("T6")
    if 32.4 <= y <= 36.6 or (25 <= x <= 31 and 31.4 <= y <= 37.6): hits.add("ROAD")
    return hits

MIXED = {frozenset({"undercroft", "cisterns"}): "cisterns", frozenset({"cisterns", "road"}): "cisterns",
         frozenset({"undercroft", "road"}): "road"}

def corridor_levels():
    """[(points, style, level, link)] where link is (point, levelA, levelB) for level-changing corridors."""
    out = []
    for pts, style in CORR:
        if abs(pts[0][0] - 22.5) < 1e-6 and 13 <= pts[0][1] < 29:           # the guest ramp: all of it is Road level
            link = (pts[0], "undercroft", "road") if pts[0][1] == 13 else None
            out.append((pts, style, "road", link)); continue
        ends = [_touch(pts[0]), _touch(pts[-1])]
        lv = [{room_level(r) if r != "ROAD" else "road" for r in e} for e in ends]
        known = set().union(*lv)
        if len(known) == 1: level, link = known.pop(), None
        elif not known: level, link = "road", None                    # the ramp's middle span
        else:
            level = MIXED.get(frozenset(known), "road")
            # the link sits at the end that belongs to the other level
            other = [i for i, l in enumerate(lv) if l and level not in l]
            i = other[0] if other else 0
            link = ((pts[0], pts[-1])[i], (known - {level}).pop(), level)
        out.append((pts, style, level, link))
    return out

# Interior partitions: where the painter's rooms share a wall, with the doorways between them.
# (level, orientation, fixed coordinate, from, to, [(door_from, door_to), ...]) in 5-ft squares.
PARTITIONS = [
    ("undercroft", "v", 30, 2, 12, [(4, 6), (10, 12)]),    # Lower Studio | Framing Shop, and | Varnish Room
    ("undercroft", "h", 10, 30, 40, [(34, 36)]),           # Framing Shop | Varnish Room
    ("undercroft", "h", 12, 22, 30, [(24, 26)]),           # Lower Studio | Livia's Dressing Room
    ("undercroft", "v", 30, 12, 18, [(14, 16)]),           # Livia's Dressing Room | Varnish Room
    ("undercroft", "v", 8, 16, 22, [(18, 20)]),            # Inverted Parlour | Inverted Library
    ("undercroft", "h", 22, 4, 8, [(5, 7)]),               # Inverted Parlour | Inverted Model Room (through the floor)
    ("undercroft", "h", 22, 8, 12, [(9, 11)]),             # Inverted Library | Inverted Model Room (through the ceiling)
]

def partitions(level):
    """(wall segments, door segments) for the interior walls of `level`. Partitions have floor on both
    sides, so they sit on the shared line rather than being pushed out."""
    walls_, doors_ = [], []
    for lv, o, f, lo, hi, gaps in PARTITIONS:
        if lv != level: continue
        pt = (lambda a: (f, a)) if o == "v" else (lambda a: (a, f))
        cur = lo
        for (ga, gb) in sorted(gaps) + [(hi, hi)]:
            if ga > cur: walls_.append((pt(cur), pt(ga)))
            if gb > ga: doors_.append((pt(ga), pt(gb), 1, 0, "doorway"))
            cur = max(cur, gb)
    return walls_, doors_

def _cells_rect(x, y, w, h):
    return {(cx, cy) for cx in range(int(round(2 * x)), int(round(2 * (x + w)))) for cy in range(int(round(2 * y)), int(round(2 * (y + h))))}

def _cells_corridor(pts):
    cells = set()
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        X0, Y0, X1, Y1 = 2 * x0, 2 * y0, 2 * x1, 2 * y1
        if abs(Y0 - Y1) < 1e-6:          # horizontal, 2 squares wide, square caps
            a, b = sorted((X0, X1)); a -= 1; b += 1
            cells |= {(cx, cy) for cx in range(int(a // 1), int(-(-b // 1))) for cy in (int(round(Y0)) - 1, int(round(Y0)))}
        else:
            a, b = sorted((Y0, Y1)); a -= 1; b += 1
            cells |= {(cx, cy) for cy in range(int(a // 1), int(-(-b // 1))) for cx in (int(round(X0)) - 1, int(round(X0)))}
    return {(x, y) for x, y in cells if 0 <= x < FW and 0 <= y < FH}

def open_cells():
    lv = {k: set() for k in LEVELS}
    for rid, r in ROOMS.items(): lv[room_level(rid)] |= _cells_rect(*r)
    (cx, cy), r = T6_CIRCLE
    lv["undercroft"] |= {(x, y) for x in range(FW) for y in range(FH) if ((x + .5) / 2 - cx) ** 2 + ((y + .5) / 2 - cy) ** 2 <= r * r}
    lv["road"] |= _cells_rect(*ROAD_BAND) | _cells_rect(*EXTRA_ROOMS["P2x"])
    for pts, style, level, link in corridor_levels():
        lv[level] |= _cells_corridor(pts)
    return lv

def boundary_walls(cells, outset=OUTSET):
    """Edges between open and rock cells, pushed `outset` squares into the rock so the painted wall
    stays visible. Map-edge edges of the road stay open (exits to the depthcrawl)."""
    edges = []
    for (x, y) in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n in cells: continue
            if not (0 <= n[0] < FW and 0 <= n[1] < FH): continue          # leave frame edge open
            if dx == 1: edges.append(('v', x + 1, y, +1))
            elif dx == -1: edges.append(('v', x, y, -1))
            elif dy == 1: edges.append(('h', y + 1, x, +1))
            else: edges.append(('h', y, x, -1))
    return merge_edges(edges, outset)

DOORS = {  # level: [((x0,y0),(x1,y1), door, ds, label)] in 5-ft squares
    "undercroft": [((58, 8), (60, 8), 2, 0, "U2 rack (secret)"), ((12, 6), (12, 8), 1, 2, "T6 iron door (locked)")],
    "road": [((44, 58), (46, 58), 1, 0, "P1 iron gate"), ((93, 65), (95, 65), 1, 0, "P17 shop door")],
}

def pins():
    """Map pins: (level, x, y, area_id, label, icon). Coordinates in frame squares (before margin)."""
    out = []
    for rid, (x, y, w, h) in ROOMS.items():
        out.append((room_level(rid), 2 * x + w, 2 * y + h, rid, rid, "area"))
    out.append(("undercroft", 7, 7, "T6", "T6", "area"))
    extra = {  # keyed things with no room rectangle of their own
        "P2": ("road", 56, 70), "P10": ("undercroft", 91, 37), "P13": ("road", 111, 64), "P16": ("road", 60.5, 69),
        "R10": ("cisterns", 59, 41), "Z2": ("undercroft", 42, 11), "Z1": ("cisterns", 54.5, 34),
    }
    for aid, (lv, x, y) in extra.items(): out.append((lv, x, y, aid, aid, "area"))
    up = [("undercroft", 47, 3, "M10", "↑ M10"), ("undercroft", 71, 2, "M12", "↑ M12 flue"), ("undercroft", 85, 45, "M15", "↑ M15"),
          ("cisterns", 68, 43, "M18", "↑ M18 well"), ("cisterns", 94, 24, "M14", "↑ M14 burrows"), ("cisterns", 50, 43, "M20", "chute from M20"),
          ("road", 18, 58, "M5", "↑ M5 grate"), ("undercroft", 101, 29, "M13", "↑ surface shaft"), ("cisterns", 76, 37, "M25", "↑ M25"),
          ("undercroft", 28, 16, "M11", "↑ M11 vestry"), ("undercroft", 36, 3, "X1", "frame → X1"), ("road", 100, 76, "X2", "painted door → X2"),
          ("undercroft", 23, 17, "Q5", "glass → Q5"), ("road", 11, 57, "Q6", "glass → Q6")]
    out += [(lv, x, y, aid, lab, "up") for lv, x, y, aid, lab in up]
    return out

def level_links():
    """Change-level points from mixed corridors: (x, y, levelA, levelB) in frame squares,
    nudged onto a square that is open on BOTH levels (never on a wall line)."""
    cells = open_cells(); out = []
    for pts, st, lv, link in corridor_levels():
        if not link: continue
        (px, py), a, b = link; X, Y = 2 * px, 2 * py
        cands = sorted({(int(X + dx), int(Y + dy)) for dx in (-1, -0.5, 0, 0.5) for dy in (-1, -0.5, 0, 0.5)},
                       key=lambda c: (c[0] + .5 - X) ** 2 + (c[1] + .5 - Y) ** 2)
        c = next((c for c in cands if c in cells[a] and c in cells[b]), None)
        out.append((c[0] + 0.5, c[1] + 0.5, a, b) if c else (X, Y, a, b))
    return out

if __name__ == "__main__":
    cells = open_cells()
    for k, c in cells.items():
        xs = [x for x, _ in c]; ys = [y for _, y in c]
        print(f"{k:<11} cells {len(c):5}  bbox x {min(xs)}-{max(xs)}  y {min(ys)}-{max(ys)}  walls {len(walls(c))}")
    for l in level_links(): print("link", l)

# ---- common layout interface (shared with tower/vault/unfinished layouts) ----
KEY, NAME, NAV, PPG, DARK = "beneath", "Umberhall: Beneath (Undercroft, Cisterns, Pale Road)", 2, 50, True
STYLE = {"undercroft": ((42, 38, 36), (196, 186, 168)), "cisterns": ((28, 40, 48), (150, 178, 190)), "road": ((30, 31, 36), (160, 162, 170))}
SENSES = {}
def walls(level, cells=None):
    """Layout interface: floor-to-rock boundary walls, plus the interior partitions of this level."""
    if cells is None: cells, level = level, None
    w = boundary_walls(cells)
    if level: w = w + partitions(level)[0]
    return w
def rooms():
    out = [(rid, room_level(rid), 2 * x, 2 * y, 2 * w, 2 * h, "rect") for rid, (x, y, w, h) in ROOMS.items()]
    return out + [("T6", "undercroft", 2, 2, 10, 10, "round or octagonal")]
def links():
    return [(x, y, [a, b]) for x, y, a, b in level_links()]

# Keyed light sources (level, x, y, dim ft, bright ft, colour, alpha, animation, hidden, note). Frame squares.
LIGHTS = [
    ("road", 10, 69, 15, 5, "#b3261e", 0.45, "torch", False, "blood-lamp"),
    ("road", 58, 69, 15, 5, "#b3261e", 0.45, "torch", False, "blood-lamp at the Crossroads"),
    ("road", 106, 69, 15, 5, "#b3261e", 0.45, "torch", False, "blood-lamp"),
    ("road", 73, 80, 25, 10, "#ff9a3c", 0.5, "torch", False, "P3 stove"),
    ("road", 87, 76, 10, 3, "#f0e3a1", 0.5, "pulse", False, "P12 the lamp that never goes out"),
    ("road", 94, 61, 20, 10, "#ffe0a0", 0.4, None, False, "P17 shop"),
    ("road", 86, 61, 10, 0, "#8a1c1c", 0.5, "pulse", False, "P6 blood glow"),
    ("road", 10, 76, 15, 5, "#ffcc66", 0.45, "torch", False, "P4 tollhouse lantern"),
    ("road", 18, 60, 20, 15, "#fff6c8", 0.7, None, True, "P15 NOON ONLY: turn on for one turn at noon"),
    ("undercroft", 101, 32, 25, 10, "#ff9a3c", 0.5, "torch", False, "P9 Spade camp"),
    ("undercroft", 89, 37, 15, 5, "#ff9a3c", 0.45, "torch", False, "P10 the diggers' face"),
    ("undercroft", 83, 44, 30, 10, "#bfe3ff", 0.35, "fog", False, "U5 painted winter sky"),
    ("cisterns", 60, 37, 15, 5, "#d8f0c8", 0.4, "ghost", False, "R11 pale fungus"),
]


def doors(level, cells):
    """Doors for a level: exterior doors moved out with their walls, plus interior doorways."""
    return outset_doors(DOORS.get(level, []), cells) + partitions(level)[1]
