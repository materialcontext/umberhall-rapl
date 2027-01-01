"""Shared building blocks for canonical layouts (all coordinates in 5-ft squares, frame origin top-left)."""
from geom import merge_edges, OUTSET

def rect_cells(x, y, w, h):
    return {(cx, cy) for cx in range(x, x + w) for cy in range(y, y + h)}

def octagon_cells(x, y, w, h, cut):
    """Octagon inscribed in a w x h box with 45-degree corners cut `cut` squares deep."""
    out = set()
    for cx in range(x, x + w):
        for cy in range(y, y + h):
            dx = min(cx - x, x + w - 1 - cx); dy = min(cy - y, y + h - 1 - cy)
            if dx + dy >= cut - 1: out.add((cx, cy))
    return out

def grid_walls(cells, fw, fh, open_frame_edges=True, outset=OUTSET):
    """Walls on every edge between an open cell and a closed one, pushed `outset` squares away from
    the floor. Frame-edge edges are optionally left open."""
    edges = []
    for (x, y) in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n in cells: continue
            if open_frame_edges and not (0 <= n[0] < fw and 0 <= n[1] < fh): continue
            # the normal points away from this open cell
            edges.append(('v', x + 1, y, +1) if dx == 1 else ('v', x, y, -1) if dx == -1 else
                         ('h', y + 1, x, +1) if dy == 1 else ('h', y, x, -1))
    return merge_edges(edges, outset)

def outset_doors(doors, cells, outset=OUTSET):
    """Move door segments out with the walls they sit in, so jambs meet and light cannot leak past them.
    A door with floor on both sides (an internal door) stays where it is."""
    out = []
    for d in doors:
        (ax, ay), (bx, by) = d[0], d[1]
        rest = tuple(d[2:])
        if ay == by:                                   # horizontal door on the line y = ay
            x = int((ax + bx) // 2); y = int(ay)        # sample the middle of the opening
            above, below = (x, y - 1) in cells, (x, y) in cells
            n = -1 if below and not above else (+1 if above and not below else 0)
            out.append((((ax - outset * abs(n), ay + n * outset)), ((bx + outset * abs(n), by + n * outset))) + rest)
        else:                                          # vertical door on the line x = ax
            x = int(ax); y = int((ay + by) // 2)
            left, right = (x - 1, y) in cells, (x, y) in cells
            n = -1 if right and not left else (+1 if left and not right else 0)
            out.append((((ax + n * outset, ay - outset * abs(n))), ((bx + n * outset, by + outset * abs(n)))) + rest)
    return out

def minus_segment(walls, a, b):
    """Remove the part of axis-aligned walls covered by segment a-b (used to punch doorways)."""
    out = []
    for (p, q) in walls:
        if p[0] == q[0] == a[0] == b[0]:           # vertical, same x
            lo, hi = sorted((p[1], q[1])); ga, gb = sorted((a[1], b[1]))
            if gb <= lo or ga >= hi: out.append((p, q)); continue
            if ga > lo: out.append(((p[0], lo), (p[0], ga)))
            if gb < hi: out.append(((p[0], gb), (p[0], hi)))
        elif p[1] == q[1] == a[1] == b[1]:         # horizontal, same y
            lo, hi = sorted((p[0], q[0])); ga, gb = sorted((a[0], b[0]))
            if gb <= lo or ga >= hi: out.append((p, q)); continue
            if ga > lo: out.append(((lo, p[1]), (ga, p[1])))
            if gb < hi: out.append(((gb, p[1]), (hi, p[1])))
        else: out.append((p, q))
    return out


def partition_segments(partitions, level):
    """Interior walls between rooms that share a wall, with their doorways.
    Entries are (level, 'h'|'v', fixed, from, to, [(door_from, door_to), ...]) in grid squares."""
    walls_, doors_ = [], []
    for lv, o, f, lo, hi, gaps in partitions:
        if lv != level: continue
        pt = (lambda a: (f, a)) if o == "v" else (lambda a: (a, f))
        cur = lo
        for (ga, gb) in sorted(gaps) + [(hi, hi)]:
            if ga > cur: walls_.append((pt(cur), pt(ga)))
            if gb > ga: doors_.append((pt(ga), pt(gb), 1, 0, "doorway"))
            cur = max(cur, gb)
    return walls_, doors_
