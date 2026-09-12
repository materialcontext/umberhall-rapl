"""Shared building blocks for canonical layouts (all coordinates in 5-ft squares, frame origin top-left)."""
from geom import merge_edges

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

def grid_walls(cells, fw, fh, open_frame_edges=True):
    """Walls on every edge between an open cell and a closed one; frame-edge edges optionally left open."""
    edges = []
    for (x, y) in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n in cells: continue
            if open_frame_edges and not (0 <= n[0] < fw and 0 <= n[1] < fh): continue
            edges.append(('v', x + 1, y) if dx == 1 else ('v', x, y) if dx == -1 else ('h', y + 1, x) if dy == 1 else ('h', y, x))
    return merge_edges(edges)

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
