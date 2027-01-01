"""The Nine Banks: the second maze, in the Baron's square.

Not planted. Dug. Three hundred years ago a corner of Lammas meadow was drained into a grid of dykes to make
hay, and the banks between the channels grew willow, alder and quickthorn until the drains became a maze by
accident. You walk the bank crowns, three paces wide; on both sides is a drop of five feet and then water,
moving. Nothing that cannot cross running water can walk this maze at all.

Where Vermeil's maze is grown, maintained and organic, this one is cut, surveyed and rectilinear: a ruled
grid of 15 x 8 plots, broken by one oblique Main Drain, two oxbows the old river refused to give up, a round
pool and a wet corner where the banks dissolve into alder.

Frame: 108 x 60 squares of 5 ft, plus MARGIN of water on every side.
Coordinates everywhere are 5-ft squares; node (i, j) runs i west-to-east, j north-to-south.
"""
import math, random
from layout_common import rect_cells, grid_walls, minus_segment, outset_doors

MARGIN = 3
FW, FH = 108, 60
PERIOD, BANK = 7, 3                      # plot pitch and bank-crown width, in squares
COLS, ROWS = 15, 8
SEED = 1871                              # the year the child came

def x0(i): return 3 + PERIOD * i
def y0(j): return 3 + PERIOD * j
def node_cells(i, j): return rect_cells(x0(i), y0(j), BANK, BANK)

def link_cells(a, b):
    """The bank between two orthogonally adjacent nodes."""
    (i, j), (k, l) = sorted((a, b))
    if j == l: return rect_cells(x0(i) + BANK, y0(j), PERIOD - BANK, BANK)
    return rect_cells(x0(i), y0(j) + BANK, BANK, PERIOD - BANK)

def nbrs(n):
    i, j = n
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= i + di < COLS and 0 <= j + dj < ROWS: yield (i + di, j + dj)

# ---------------------------------------------------------------- the keyed places
# area id -> node, and whether the node is widened (w, h in squares, anchored on the node)
AREAS = {
    "W1":  ((0, 3),  None),            # the Carriage Stile, west: the way in from the Hall
    "W2":  ((1, 3),  (5, 4)),          # the Gauge House
    "W3":  ((3, 1),  (8, 5)),          # the Hay Bank, the wide one
    "W4":  ((2, 5),  (5, 3)),          # the Withy Beds
    "W5":  ((4, 6),  None),            # the Eel Sets
    "W6":  ((7, 3),  None),            # the Lantern Pool (drawn as a ring, below)
    "W7":  ((8, 2),  None),            # the Main Drain, and the plank bridge over it
    "W8":  ((11, 1), (6, 3)),          # the Silt Lip, inside the great bend
    "W9":  ((1, 6),  (4, 4)),          # the Washing Steps
    "W10": ((14, 6), (3, 5)),          # the Dead Arm
    "W11": ((5, 2),  None),            # the Thorn Knot
    "W12": ((14, 4), None),            # the Breach, east: the cellar head
    "W13": ((6, 5),  (6, 3)),          # the Osier Hurdles
    "W14": ((10, 0), (4, 3)),          # the Heron's Stand
    "W15": ((13, 7), None),            # the Sluice: the hidden way out
    "W16": ((12, 7), (6, 3)),          # the Carr
    "W17": ((4, 4),  (4, 4)),          # the Stone Stank
    "W18": ((12, 3), (4, 4)),          # the Fish House
    "W19": ((6, 0),  (8, 4)),          # the Spoil Bank
}
NODE_AREA = {v[0]: k for k, v in AREAS.items()}

# routes that must exist whatever the carve does, so the keyed places are a navigable chain
ROUTES = [("W1", "W2"), ("W2", "W17"), ("W17", "W11"), ("W11", "W3"), ("W3", "W19"),
          ("W2", "W9"), ("W9", "W4"), ("W4", "W13"), ("W13", "W5"), ("W13", "W6"),
          ("W17", "W6"), ("W6", "W7"), ("W7", "W14"), ("W14", "W8"), ("W8", "W18"),
          ("W18", "W12"), ("W18", "W10"), ("W10", "W15"), ("W15", "W16"), ("W16", "W10")]

# ---------------------------------------------------------------- the Main Drain
# The one straight line the surveyors were proud of: a cut twenty feet wide running the whole depth of the
# meadow, between the eighth and ninth plots, carrying every other drain down to the sluice. It divides the
# maze into a west half and an east half, and there are exactly two ways over it.
DRAIN_COL = 8
BRIDGE = frozenset(((8, 2), (9, 2)))               # W7's plank bridge
DRAIN_FORD = frozenset(((8, 5), (9, 5)))           # the lower ford, a gravel bar, passable at low water

def drain_crossings(): return {BRIDGE, DRAIN_FORD}

def severed():
    """Every plot pair the Main Drain cuts, minus the two crossings."""
    return {frozenset(((DRAIN_COL, j), (DRAIN_COL + 1, j))) for j in range(ROWS)} - drain_crossings()

# ---------------------------------------------------------------- curved water, and the wet corner
def arc_cells(cx, cy, r, a0, a1, width=BANK):
    """A band of cells `width` wide following an arc: the oxbows the old river kept."""
    out = set()
    steps = max(24, int(abs(a1 - a0) * r * 4))
    for s in range(steps + 1):
        a = a0 + (a1 - a0) * s / steps
        for k in range(width):
            rr = r - (width - 1) / 2 + k
            out.add((int(round(cx + rr * math.cos(a))), int(round(cy + rr * math.sin(a)))))
    return {c for c in out if 0 <= c[0] < FW and 0 <= c[1] < FH}

def ring_cells(cx, cy, r_in, r_out):
    """A bank running right round a round pool."""
    out = set()
    for x in range(int(cx - r_out) - 1, int(cx + r_out) + 2):
        for y in range(int(cy - r_out) - 1, int(cy + r_out) + 2):
            d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if r_in <= d <= r_out and 0 <= x < FW and 0 <= y < FH: out.add((x, y))
    return out

POOL = (x0(7) + 1.5, y0(3) + 1.5, 4.2, 7.0)        # centre and radii of the Lantern Pool's ring
OXBOWS = [(x0(11) + 1.5, y0(2) + 1.0, 7.5, -2.25, -0.55),      # the great bend, above the Silt Lip
          (x0(13) + 1.5, y0(6) + 1.5, 6.5, 0.55, 2.45)]        # the Dead Arm's old course

# ---------------------------------------------------------------- fords and the culvert
# A ford is a gravel bar across a channel: floor, but floor with water over it. Shut on the map, because the
# gauge normally reads mean. Drop the gauge and the GM opens them, and the maze stops being a maze.
# (name, the plot it lies beside, what it is)
FORD_SPECS = [
    ("the hay ford",   (3, 1),  "the cattle crossing, scoured out below the haycocks"),
    ("the withy ford", (2, 5),  "a sunken hurdle laid flat, walkable in drought"),
    ("the stank ford", (4, 4),  "the stank's overflow, dry by August most years"),
    ("the carr ford",  (12, 7), "alder roots across the gap, knee-deep at mean water"),
]

def ford_cells(a, b):
    """A ford is a gravel bar one pace wide, not a bank: water either side of you the whole way over."""
    (i, j), (k, l) = sorted((a, b))
    if j == l: return rect_cells(x0(i) + BANK, y0(j) + 1, PERIOD - BANK, 1)
    return rect_cells(x0(i) + 1, y0(j) + BANK, 1, PERIOD - BANK)

def pick_fords(open_links, rnd):
    """Put each ford on a channel the drains actually left, not on a bank. The lower ford over the Main
    Drain is fixed: it is the only crossing besides the bridge, and the reason the east half is reachable
    at all in a dry year."""
    out = [("the lower ford", tuple(sorted(DRAIN_FORD)),
            "a gravel bar in the Main Drain: a crossing when the water is down")]
    taken = {DRAIN_FORD}
    for name, near, label in FORD_SPECS:
        cand = [frozenset((near, m)) for m in nbrs(near)]
        cand = [k for k in cand if k not in open_links and k not in taken]
        if not cand: continue
        k = sorted(cand, key=lambda z: sorted(z))[0]
        taken.add(k); out.append((name, tuple(sorted(k)), label))
    return out

# ---------------------------------------------------------------- the carve
def carve(seed=SEED):
    """A spanning maze over the plot grid: the drains that were never filled in."""
    rnd = random.Random(seed)
    forced = set()
    for a, b in ROUTES:
        na, nb = AREAS[a][0], AREAS[b][0]
        forced |= set(_path_links(na, nb, rnd))
    cut = severed()
    open_links, seen = set(forced), {AREAS["W1"][0]}
    # grow the rest of the maze outward from the stile, newest-biased so it runs in long reaches
    for lk in forced:
        seen |= set(lk)
    frontier = [n for n in seen]
    while frontier:
        i = len(frontier) - 1 if rnd.random() < 0.72 else rnd.randrange(len(frontier))
        n = frontier[i]
        cand = [m for m in nbrs(n) if m not in seen and frozenset((n, m)) not in cut]
        if not cand: frontier.pop(i); continue
        m = rnd.choice(cand)
        open_links.add(frozenset((n, m))); seen.add(m); frontier.append(m)
    # any plot the growth missed (the Drain fences a few off) joins through its only legal neighbour
    for j in range(ROWS):
        for i in range(COLS):
            if (i, j) in seen: continue
            cand = [m for m in nbrs((i, j)) if frozenset(((i, j), m)) not in cut]
            if cand:
                m = rnd.choice(cand); open_links.add(frozenset(((i, j), m))); seen.add((i, j))
    # a few loops, so the maze is not a tree and the pointcrawl has real choices
    for j in range(ROWS):
        for i in range(COLS):
            for m in nbrs((i, j)):
                k = frozenset(((i, j), m))
                if k in open_links or k in cut: continue
                if rnd.random() < 0.11: open_links.add(k)
    open_links.discard(DRAIN_FORD)        # the ford is a ford, not a bank: leave the channel in it
    return open_links

def _path_links(a, b, rnd):
    """An L-shaped run of links between two nodes, turning on a coin, never crossing the Drain."""
    cut = severed()
    (i, j), (k, l) = a, b
    for order in ([0, 1] if rnd.random() < 0.5 else [1, 0]):
        links, cur, ok = [], (i, j), True
        legs = [(k, j), (k, l)] if order == 0 else [(i, l), (k, l)]
        for tx, ty in legs:
            while cur != (tx, ty):
                di = (1 if tx > cur[0] else -1) if cur[0] != tx else 0
                dj = (1 if ty > cur[1] else -1) if cur[1] != ty else 0
                nxt = (cur[0] + di, cur[1] + dj)
                if frozenset((cur, nxt)) in cut: ok = False; break
                links.append(frozenset((cur, nxt))); cur = nxt
            if not ok: break
        if ok: return links
    return []

# ---------------------------------------------------------------- the layout
class Banks:
    KEY, NAME, NAV, PPG, MARGIN, DARK = "banks", "Umberhall: The Nine Banks", 10, 50, MARGIN, False
    FW, FH = FW, FH
    LEVELS = {"banks": ("The Nine Banks, in the Baron's square", 0, 20, 0)}
    SENSES = {}
    LIGHTS = [("banks", x0(1) + 2.5, y0(3) + 2.0, 24, 10, "#ffd9a0", 0.5, None, False,
               "the Gauge House lamp, lit from dusk, which Hythe trims whether or not anyone is coming"),
              ("banks", x0(12) + 2.0, y0(3) + 2.0, 18, 6, "#cfe3ef", 0.4, None, True,
               "Nye's lens in the Fish House, which only throws light when he is working"),
              ("banks", x0(13) + 1.5, y0(7) + 1.5, 14, 4, "#9fd0c8", 0.35, "pulse", True,
               "the culvert mouth: daylight from the far side, visible only once the sluice is down")]

    def __init__(self, seed=SEED):
        self.links_open = carve(seed)
        self.fords = pick_fords(self.links_open, random.Random(seed + 3))
        self._cells = None

    # -------------------------------------------------- floor
    def open_cells(self):
        if self._cells is not None: return {"banks": self._cells}
        cells = set()
        for j in range(ROWS):
            for i in range(COLS): cells |= node_cells(i, j)
        for lk in self.links_open:
            a, b = sorted(lk); cells |= link_cells(a, b)
        for name, (a, b), label in self.fords: cells |= ford_cells(a, b)
        cells |= link_cells(*sorted(BRIDGE))                        # the plank bridge needs boards to walk on
        # the widened places
        for aid, (n, size) in AREAS.items():
            if size: cells |= rect_cells(x0(n[0]), y0(n[1]), size[0], size[1])
        # the Lantern Pool's ring, and the two oxbows
        cx, cy, ri, ro = POOL
        cells |= ring_cells(cx, cy, ri, ro)
        cells -= {c for c in cells if math.hypot(c[0] + .5 - cx, c[1] + .5 - cy) < ri}
        for (ox, oy, r, a0, a1) in OXBOWS: cells |= arc_cells(ox, oy, r, a0, a1)
        # the three ways out
        cells |= rect_cells(0, y0(3), 3, BANK)                      # W1, west, to the Hall
        cells |= rect_cells(x0(14) + BANK, y0(4), FW - x0(14) - BANK, BANK)   # W12, east, the cellar head
        cells |= rect_cells(x0(13), y0(7) + BANK, BANK, FH - y0(7) - BANK)    # W15, south, the culvert
        # the Carr: the banks stop being banks
        cells = self._ravel_carr(cells)
        cells = {c for c in cells if 0 <= c[0] < FW and 0 <= c[1] < FH}
        self._cells = cells
        return {"banks": cells}

    def _ravel_carr(self, cells):
        """In the wet corner the alder has taken the banks: edges go ragged and a few crowns are gone."""
        rnd = random.Random(SEED + 7)
        x_lo, y_lo = x0(11), y0(6)
        out = set(cells)
        for c in list(cells):
            if c[0] < x_lo or c[1] < y_lo: continue
            edge = any((c[0] + dx, c[1] + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if edge and rnd.random() < 0.3: out.discard(c)
        for c in list(out):                     # and a little extra standing water inside the corner
            if c[0] >= x_lo + 4 and c[1] >= y_lo + 4 and rnd.random() < 0.06: out.discard(c)
        out |= node_cells(12, 7) | node_cells(13, 7) | node_cells(14, 6)    # keep the keyed places whole
        out |= rect_cells(x0(13), y0(7) + BANK, BANK, FH - y0(7) - BANK)
        return out

    # -------------------------------------------------- walls, gates, fords
    def walls(self, level, cells=None):
        if cells is None: cells, level = level, None
        w = grid_walls(cells, FW, FH)
        # the Breach is a hole in the hedge, not a gate: take the wall out of it
        w = minus_segment(w, (x0(14) + BANK, y0(4)), (x0(14) + BANK, y0(4) + BANK))
        # the Thorn Knot: quickthorn grown right across two reaches, a wall even by this maze's standards
        w += [((x0(5) - 1, y0(2) - 1), (x0(5) - 1, y0(2) + BANK + 1)),
              ((x0(5) + BANK + 1, y0(2) - 1), (x0(5) + BANK + 1, y0(2) + BANK + 1))]
        return w

    def doors(self, level, cells):
        d = []
        # W1: the carriage stile, a gate in the outer hedge
        d.append(((3, y0(3)), (3, y0(3) + BANK), 1, 0, "the carriage stile, chained but not locked"))
        # the fords: shut by default. Open them when the gauge reads low.
        for name, (a, b), label in self.fords:
            (i, j), (k, l) = sorted((a, b))
            mid = BANK + (PERIOD - BANK) // 2
            if j == l: seg = ((x0(i) + mid, y0(j) + 1), (x0(i) + mid, y0(j) + 2))
            else:      seg = ((x0(i) + 1, y0(j) + mid), (x0(i) + 2, y0(j) + mid))
            d.append((seg[0], seg[1], 1, 0, f"{name} — {label}"))
        # W15: the culvert under the bank, found only if someone works out why the sluice is kept up
        d.append(((x0(13), y0(7) + BANK), (x0(13) + BANK, y0(7) + BANK), 2, 0,
                  "the shut sluice: a culvert with no water running in it"))
        return outset_doors(d, cells)

    # -------------------------------------------------- rooms, pins, lights
    def rooms(self):
        """The keyed banks, plus the crossings, which are floor of a different kind: boards over the Drain,
        gravel and silt in the fords."""
        out = []
        for aid, (n, size) in AREAS.items():
            w, h = size if size else (BANK, BANK)
            out.append((aid, "banks", x0(n[0]), y0(n[1]), w, h, "the bank"))
        (bi, bj), _ = sorted(BRIDGE)
        out.append(("WBRIDGE", "banks", x0(bi) + BANK, y0(bj), PERIOD - BANK, BANK, "the plank bridge"))
        for n, (name, (a, b), label) in enumerate(self.fords):
            (i, j), (k, l) = sorted((a, b))
            if j == l: out.append((f"WFORD{n}", "banks", x0(i) + BANK, y0(j) + 1, PERIOD - BANK, 1, name))
            else:      out.append((f"WFORD{n}", "banks", x0(i) + 1, y0(j) + BANK, 1, PERIOD - BANK, name))
        return out

    def links(self): return []

    def pins(self):
        p = []
        for aid, (n, size) in AREAS.items():
            w, h = size if size else (BANK, BANK)
            p.append(("banks", x0(n[0]) + w / 2, y0(n[1]) + h / 2, aid, AREA_NAMES[aid], "area"))
        p += [("banks", 1.2, y0(3) + 1.5, "W1", "← out to Lammas Hall", "up"),
              ("banks", FW - 1.5, y0(4) + 1.5, "W12", "→ the cellar head, and the stair down", "down"),
              ("banks", x0(13) + 1.5, FH - 1.5, "W15", "↓ the culvert, out of the square", "down")]
        return p

def banks_graph():
    """The maze as a pointcrawl: for each keyed bank, the walks that leave it, where they come out, how far,
    how many junctions on the way, and whether a ford is in the middle of them. Derived from the carve, so the
    table and the map can never disagree."""
    B = BANKS
    adj = {}
    def edge(a, b, ford=None):
        adj.setdefault(a, []).append((b, ford)); adj.setdefault(b, []).append((a, ford))
    for lk in B.links_open:
        a, b = sorted(lk); edge(a, b)
    edge(*sorted(BRIDGE))
    dry = {k: list(v) for k, v in adj.items()}        # the map as drawn: every ford shut
    for name, (a, b), label in B.fords: edge(a, b, name)
    keyed = {n: aid for aid, (n, _) in AREAS.items()}
    deg = {n: len(v) for n, v in adj.items()}
    from collections import deque

    def scan(graph):
        """Shortest route from every keyed bank to every other, never passing through a third."""
        found = []
        for start, aid in keyed.items():
            prev, seen, q = {start: None}, {start}, deque([start])
            while q:
                cur = q.popleft()
                if cur != start and cur in keyed: continue       # arrive, but do not walk on through
                for m, f in graph.get(cur, []):
                    if m in seen: continue
                    seen.add(m); prev[m] = cur; q.append(m)
            for dest, daid in keyed.items():
                if dest == start or dest not in prev: continue
                path, cur = [], dest
                while cur != start: path.append(cur); cur = prev[cur]
                path.reverse()
                fords = sorted({f for a_, b_ in zip([start] + path, path)
                                for m, f in graph.get(a_, []) if m == b_ and f})
                found.append({"a": aid, "b": daid, "ft": len(path) * PERIOD * 5,
                              "j": sum(1 for n in path[:-1] if deg.get(n, 0) >= 3), "fords": fords})
        return found

    # the walks that exist at mean water first, then the extra ones a drought opens through the fords
    walks = scan(dry) + scan(adj)
    seen2, out = set(), []
    for w in sorted(walks, key=lambda z: (len(z["fords"]), z["ft"], z["a"], z["b"])):
        k = tuple(sorted((w["a"], w["b"])))
        if k in seen2: continue
        seen2.add(k); out.append(w)
    return {"areas": AREA_NAMES, "walks": sorted(out, key=lambda z: (z["a"], z["ft"])),
            "bridge": sorted(keyed.get(n, "") for n in BRIDGE),
            "fords": [{"name": n, "label": l} for n, _, l in BANKS.fords]}

def tag_doors(scene, ppg=None, margin=None):
    """Mark the ford gates and the culvert on the built scene, so the Gauge macro can find them."""
    ppg = ppg or BANKS.PPG; margin = MARGIN if margin is None else margin
    want = {}
    cells = BANKS.open_cells()["banks"]
    for (a, b, kind, ds, label) in BANKS.doors("banks", cells):
        c = (round((a[0] + margin) * ppg), round((a[1] + margin) * ppg),
             round((b[0] + margin) * ppg), round((b[1] + margin) * ppg))
        want[c] = label
    hit = 0
    for w in scene.get("walls", []):
        label = want.get(tuple(w["c"]))
        if not label: continue
        hit += 1
        kind = ("culvert" if "culvert" in label else "stile" if "stile" in label else "ford")
        w.setdefault("flags", {}).setdefault("umberhall", {}).update({"banks": kind, "note": label})
    return hit

def overlay(d, level, M):
    """Level-wide water features: the Main Drain's revetment, the old course the river still shows, and the
    braided rivers that fence the whole square and keep the vampires out of it."""
    dx0 = x0(DRAIN_COL) + BANK + M
    dw = PERIOD - BANK
    # the Drain: stone revetment both sides, a dark thread of deep water down the middle
    for sx in (dx0 - 0.08, dx0 + dw + 0.08):
        d.line(sx, M, sx, FH + M, "#7e8a84", 0.16, op=.75)
        d.line(sx, M, sx, FH + M, "#4a5650", 0.07, op=.6)
    d.line(dx0 + dw / 2, M, dx0 + dw / 2, FH + M, "#23414a", 0.5, op=.5)
    d.line(dx0 + dw / 2, M, dx0 + dw / 2, FH + M, "#9fc4d2", 0.07, op=.45)
    # the old course: a pale scar across the whole meadow that the drains ignored and the ground did not
    d.path(f"M{(2+M)*d.u:.0f} {(10+M)*d.u:.0f} C{(36+M)*d.u:.0f} {(2+M)*d.u:.0f} "
           f"{(64+M)*d.u:.0f} {(44+M)*d.u:.0f} {(106+M)*d.u:.0f} {(30+M)*d.u:.0f}",
           stroke="#9fc0ce", sw=1.6, op=.14)
    # the square's own rivers, running along every outside edge
    for a, b in (((M - 2.2, M - 2.2), (FW + M + 2.2, M - 2.2)), ((M - 2.2, FH + M + 2.2), (FW + M + 2.2, FH + M + 2.2))):
        d.line(a[0], a[1], b[0], b[1], "#8fb8c8", 0.5, op=.3)

AREA_NAMES = {
    "W1": "The Carriage Stile", "W2": "The Gauge House", "W3": "The Hay Bank", "W4": "The Withy Beds",
    "W5": "The Eel Sets", "W6": "The Lantern Pool", "W7": "The Main Drain", "W8": "The Silt Lip",
    "W9": "The Washing Steps", "W10": "The Dead Arm", "W11": "The Thorn Knot", "W12": "The Breach",
    "W13": "The Osier Hurdles", "W14": "The Heron's Stand", "W15": "The Sluice", "W16": "The Carr",
    "W17": "The Stone Stank", "W18": "The Fish House", "W19": "The Spoil Bank",
}

BANKS = Banks()

# the module imports this the way it imports the other layouts
KEY, NAME, NAV, PPG, DARK = BANKS.KEY, BANKS.NAME, BANKS.NAV, BANKS.PPG, BANKS.DARK
LEVELS, SENSES, LIGHTS = BANKS.LEVELS, BANKS.SENSES, BANKS.LIGHTS
open_cells, walls, doors, rooms, links, pins = (BANKS.open_cells, BANKS.walls, BANKS.doors,
                                                BANKS.rooms, BANKS.links, BANKS.pins)

if __name__ == "__main__":
    cells = BANKS.open_cells()["banks"]
    # reachability: everything must be walkable from the stile, with the fords and the culvert shut
    from collections import deque
    blocked = set()
    for (a, b, kind, ds, label) in BANKS.doors("banks", cells):
        if kind: blocked.add((round((a[0] + b[0]) / 2, 1), round((a[1] + b[1]) / 2, 1)))
    start = next(iter(rect_cells(0, y0(3), 3, BANK) & cells))
    seen, q = {start}, deque([start])
    while q:
        c = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + dx, c[1] + dy)
            if n in cells and n not in seen: seen.add(n); q.append(n)
    print(f"cells {len(cells)}  reachable {len(seen)}  stranded {len(cells - seen)}")
    print(f"walls {len(BANKS.walls('banks', cells))}  doors {len(BANKS.doors('banks', cells))}")
    print(f"areas {len(AREAS)}  links open {len(BANKS.links_open)} of {COLS*(ROWS)*2}")
