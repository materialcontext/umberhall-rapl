"""Pure geometry helpers shared by every Umberhall scene exporter.
All coordinates are in grid squares (5 ft) unless stated otherwise."""
import math
from collections import defaultdict

# How far walls sit *outside* the floor they enclose, in grid squares. Foundry hides everything
# beyond a wall, so a wall exactly on the floor edge leaves the painted wall itself unlit. Pushing it
# out by a fraction of a square lets a few pixels of wall show, and overlapping corners stop light leaking.
OUTSET = 0.18

def merge_edges(edges, outset=0.0):
    """edges: unit edges as ('h', y, x) spanning x..x+1 at y, or ('v', x, y) spanning y..y+1 at x.
    An edge may carry a 4th item: the outward normal (-1 or +1) pointing away from the open floor.
    Returns merged segments [((x0,y0),(x1,y1)), ...]; with `outset` they are pushed out along that
    normal and extended at both ends so corners overlap."""
    rows = defaultdict(list)
    for e in edges:
        normal = e[3] if len(e) > 3 else 0
        rows[(e[0], e[1], normal)].append(e[2])
    segs = []
    for (kind, fixed, normal), vals in rows.items():
        vals.sort()
        start = prev = vals[0]
        for v in vals[1:] + [None]:
            if v is not None and v == prev + 1:
                prev = v; continue
            a, b = start, prev + 1
            f = fixed + normal * outset
            if outset and normal: a, b = a - outset, b + outset
            segs.append(((a, f), (b, f)) if kind == 'h' else ((f, a), (f, b)))
            if v is not None: start = prev = v
    return segs

def rect_walls(x0, y0, x1, y1, gaps=(), outset=0.0):
    """Closed rectangle as segments; gaps = [(side, a, b)] where side in 'NSEW' and a..b is the open span.
    `outset` grows the rectangle outward so the painted wall stays visible inside the room."""
    if outset:
        x0, y0, x1, y1 = x0 - outset, y0 - outset, x1 + outset, y1 + outset
    sides = {'N': ((x0, y0), (x1, y0)), 'S': ((x0, y1), (x1, y1)),
             'W': ((x0, y0), (x0, y1)), 'E': ((x1, y0), (x1, y1))}
    out = []
    for side, (p, q) in sides.items():
        spans = sorted((a, b) for s, a, b in gaps if s == side)
        horiz = side in 'NS'
        lo, hi = (p[0], q[0]) if horiz else (p[1], q[1])
        cur = lo
        for a, b in spans + [(hi, hi)]:
            if a > cur:
                out.append(((cur, p[1]), (a, p[1])) if horiz else ((p[0], cur), (p[0], a)))
            cur = max(cur, b)
    return out

def circle_walls(cx, cy, r, n=24, door_angle=None, outset=0.0):
    r = r + outset
    """Polygonal circle; if door_angle (radians) is given, the segment centred on it is returned separately."""
    off = math.pi / n  # centre a segment on angle 0
    pts = [(cx + r * math.cos(-off + 2 * math.pi * k / n), cy + r * math.sin(-off + 2 * math.pi * k / n)) for k in range(n)]
    segs = [(pts[k], pts[(k + 1) % n]) for k in range(n)]
    door = None
    if door_angle is not None:
        k = round(((door_angle % (2 * math.pi)) / (2 * math.pi)) * n) % n
        door = segs.pop(k)
    return segs, door

def dashed_line(p, q, pattern):
    """Split p->q into 'on' pieces following pattern [(on_len, off_len), ...] measured from p (grid squares)."""
    (x0, y0), (x1, y1) = p, q
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    out, t, i = [], 0.0, 0
    while t < L:
        on, off = pattern[i % len(pattern)]
        a, b = t, min(L, t + on)
        out.append(((x0 + ux * a, y0 + uy * a), (x0 + ux * b, y0 + uy * b)))
        t = b + off; i += 1
    return out

def portal(p, q, closed=True):
    (x0, y0), (x1, y1) = p, q
    return {"position": {"x": (x0 + x1) / 2, "y": (y0 + y1) / 2},
            "bounds": [{"x": x0, "y": y0}, {"x": x1, "y": y1}],
            "rotation": math.atan2(y1 - y0, x1 - x0), "closed": closed, "freestanding": False}

def translate(segs, dx, dy):
    return [((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy)) for a, b in segs]
