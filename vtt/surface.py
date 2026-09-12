"""Surface scene: the hedge maze, burned manor and tower base, exported as Universal VTT.
Grid: one square = one 5-ft maze tile (the renderer's T px)."""
import io, re, sys, math
import env
sys.path.insert(0, str(env.ROOT))
import render_surface as R
from geom import merge_edges, rect_walls, circle_walls, dashed_line, portal, translate, OUTSET
import uvtt

MARGIN = 3                      # squares of field around the outer hedge
TW, TH, T = R.TW, R.TH, R.T

def tile_class(tx, ty):
    if not (0 <= tx < TW and 0 <= ty < TH): return 'OUT'
    if R.inside_special(tx, ty):
        cx, cy = (tx - 1) / 2, (ty - 1) / 2
        ruin = R.RUIN[0] - .5 <= cx <= R.RUIN[2] + .5 and R.RUIN[1] - .5 <= cy <= R.RUIN[3] + .5
        return 'RUIN' if ruin else 'OPEN'        # tower corner is open apron
    return 'OPEN' if (tx, ty) in R.open_t else 'HEDGE'

GATE = (45, 52)                 # x-span of the Lodge Gate in the outer hedge (tiles)

def hedge_walls(outset=OUTSET):
    """Walls along every gravel-to-hedge edge, pushed `outset` into the hedge so its clipped face
    stays lit. A 1-tile hedge gets two walls 0.64 tiles apart, which never cross."""
    edges = []
    for ty in range(-1, TH + 1):
        for tx in range(-1, TW + 1):
            a = tile_class(tx, ty)
            for dx, dy in ((1, 0), (0, 1)):
                b = tile_class(tx + dx, ty + dy)
                pair = {a, b}
                if pair in ({'OPEN', 'HEDGE'}, {'OPEN', 'OUT'}):
                    # normal points from the open tile into the hedge
                    n = +1 if a == 'OPEN' else -1
                    if dx: edges.append(('v', tx + 1, ty, n))
                    else:
                        if ty + 1 == TH and GATE[0] <= tx < GATE[1]: continue   # the gate itself
                        edges.append(('h', ty + 1, tx, n))
    return merge_edges(edges, outset)

def tile_of_px(px, py):
    return (px - R.OX) / T, (py - R.OY) / T

def structure_walls(outset=OUTSET):
    walls, doors = [], []
    O = outset
    # manor ruin outline: tiles 30..71 x 0..17, with the three burned doorways
    walls += rect_walls(30, 0, 71, 17, gaps=[('S', 48, 51), ('W', 7, 10), ('E', 5, 8)], outset=O)
    # internal walls, broken the way the render draws them (dash 44/14/70/12/200 px over 170 px)
    pat = [(4.4, 1.4), (7.0, 1.2), (20.0, 0)]
    for x in (40, 60):
        walls += dashed_line((x, 0), (x, 17), pat)
    # chimney stack (solid)
    walls += rect_walls(64, 6, 67.4, 9.4, outset=O)
    # tower: round, door facing east onto the apron
    segs, d = circle_walls(7.0, 7.0, 4.4, n=24, door_angle=0.0, outset=O)
    walls += segs; doors.append(portal(*d))
    # Lodge Gate (double gate, closed)
    doors.append(portal((GATE[0], TH), ((GATE[0] + GATE[1]) / 2, TH)))
    doors.append(portal(((GATE[0] + GATE[1]) / 2, TH), (GATE[1], TH)))
    # gatekeeper's lodge (roofless; open doorway east)
    walls += rect_walls(41.6, 67.8, 44.6, 70.4, gaps=[('E', 68.6, 69.6)], outset=O)
    # Vermeil's shed, door south
    walls += rect_walls(64.4, 64.0, 68.8, 67.0, gaps=[('S', 66.1, 67.1)], outset=O)
    doors.append(portal((66.1, 67.0 + O), (67.1, 67.0 + O)))
    # ice house mound, door south
    cx, cy = tile_of_px(*R.ctr('M15'))
    segs, d = circle_walls(cx, cy, 2.6, n=16, door_angle=math.pi / 2, outset=O)
    walls += segs; doors.append(portal(*d))
    return walls, doors

def battlemap_svg():
    """Player-safe render cropped to the field, labels stripped."""
    svg = '\n'.join(R.render(False) + ['</svg>'])
    a, b = svg.index('<!--MAZE-->'), svg.index('<!--/MAZE-->')
    head = svg[:a]
    head = re.sub(r'width="\d+" height="\d+" viewBox="[^"]+"',
                  f'width="{(TW + 2 * MARGIN) * T}" height="{(TH + 2 * MARGIN) * T}" '
                  f'viewBox="{R.OX - MARGIN * T} {R.OY - MARGIN * T} {(TW + 2 * MARGIN) * T} {(TH + 2 * MARGIN) * T}"', head, 1)
    body = re.sub(r'<text[^>]*>.*?</text>', '', svg[a:b])
    return head + body + '</svg>'

def export(path, ppg=70, preview=None):
    import env
    im = env.rasterise(battlemap_svg(), ppg / T, cache_key=f'surface-{ppg}')
    buf = io.BytesIO(); im.save(buf, 'WEBP', quality=82); img = buf.getvalue()
    hw = hedge_walls(); sw, doors = structure_walls()
    walls = translate(hw + sw, MARGIN, MARGIN)
    for d in doors:
        for p in d['bounds']: p['x'] += MARGIN; p['y'] += MARGIN
        d['position']['x'] += MARGIN; d['position']['y'] += MARGIN
    W, H = TW + 2 * MARGIN, TH + 2 * MARGIN
    doc = uvtt.build(W, H, ppg, walls, doors, img, ambient="ffffffff", baked=True)
    uvtt.write(path, doc)
    return doc, im, len(hw), len(sw)

if __name__ == '__main__':
    doc, im, nh, ns = export('../out/umberhall_surface.dd2vtt')
    print('image', im.size, 'walls', len(doc['line_of_sight']), f'(hedge {nh}, structures {ns})', 'doors', len(doc['portals']))
