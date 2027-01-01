"""Small SVG toolkit for the Umberhall level renderer: patterns, greedy rectangle decomposition,
and the drawing primitives the room decorators are built from. Coordinates are in grid squares."""
import math, random

def esc(s): return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ---------------------------------------------------------------- patterns
def pattern(pid, size, body, bg=None):
    inner = (f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else "") + body
    return f'<pattern id="{pid}" width="{size}" height="{size}" patternUnits="userSpaceOnUse">{inner}</pattern>'

def flagstone(pid, s, bg, line, chip, seed=1):
    r = random.Random(seed); b = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for i in range(2):
        for j in range(2):
            x, y = i * s / 2, j * s / 2 + (s / 4 if i else 0)
            b.append(f'<rect x="{x+1}" y="{y % s+1}" width="{s/2-2}" height="{s/2-2}" rx="{s*0.03}" '
                     f'fill="{bg}" stroke="{line}" stroke-width="{s*0.018}"/>')
    for _ in range(7):
        b.append(f'<circle cx="{r.random()*s:.1f}" cy="{r.random()*s:.1f}" r="{r.uniform(.4,1.2)*s/40:.2f}" fill="{chip}" opacity=".55"/>')
    return pattern(pid, s, "".join(b))

def brick(pid, s, bg, mortar, seed=2):
    r = random.Random(seed); h = s / 4; b = [f'<rect width="{s}" height="{s}" fill="{mortar}"/>']
    for row in range(4):
        off = (row % 2) * s / 4
        for col in range(-1, 3):
            x = col * s / 2 + off
            c = r.randint(-12, 12)
            fill = shade(bg, c)
            b.append(f'<rect x="{x+0.6}" y="{row*h+0.6}" width="{s/2-1.2}" height="{h-1.2}" fill="{fill}"/>')
    return pattern(pid, s, "".join(b))

def planks(pid, s, bg, line, seed=3):
    r = random.Random(seed); b = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for i in range(3):
        y = i * s / 3
        b.append(f'<rect x="0" y="{y}" width="{s}" height="{s/3-0.8}" fill="{shade(bg, r.randint(-9,9))}"/>')
        b.append(f'<line x1="0" y1="{y+s/3-0.8}" x2="{s}" y2="{y+s/3-0.8}" stroke="{line}" stroke-width="{s*0.012}"/>')
        b.append(f'<line x1="{r.random()*s:.1f}" y1="{y}" x2="{r.random()*s:.1f}" y2="{y+s/3}" stroke="{line}" stroke-width="{s*0.01}" opacity=".6"/>')
    return pattern(pid, s, "".join(b))

def earth(pid, s, bg, spot, seed=4):
    r = random.Random(seed); b = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for _ in range(24):
        b.append(f'<circle cx="{r.random()*s:.1f}" cy="{r.random()*s:.1f}" r="{r.uniform(.6,2.2):.2f}" fill="{spot}" opacity="{r.uniform(.15,.5):.2f}"/>')
    return pattern(pid, s, "".join(b))

def water(pid, s, bg, wave, seed=5):
    b = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for i in range(3):
        y = (i + 0.5) * s / 3
        b.append(f'<path d="M0 {y} q{s/8} -{s*0.06} {s/4} 0 t{s/4} 0 t{s/4} 0 t{s/4} 0" fill="none" stroke="{wave}" stroke-width="{s*0.022}" opacity=".8"/>')
    return pattern(pid, s, "".join(b))

def rockface(pid, s, bg, dark, light, seed=6):
    r = random.Random(seed); b = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for _ in range(9):
        x, y = r.random() * s, r.random() * s
        pts = " ".join(f"{x+r.uniform(-1,1)*s*0.18:.1f},{y+r.uniform(-1,1)*s*0.18:.1f}" for _ in range(5))
        b.append(f'<polygon points="{pts}" fill="{r.choice([dark, light])}" opacity="{r.uniform(.10,.30):.2f}"/>')
    return pattern(pid, s, "".join(b))

def braided(pid, s, bg, deep, shallow, seed=7):
    """Moving water in a braided channel: dark deeps, pale gravel runs, a drift of surface light."""
    r = random.Random(seed); b = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for _ in range(3):                                   # gravel bars, pale and lens-shaped
        cx, cy = r.random() * s, r.random() * s
        b.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r.uniform(.10,.26)*s:.1f}" ry="{r.uniform(.03,.07)*s:.1f}" '
                 f'fill="{shallow}" opacity="{r.uniform(.10,.22):.2f}" transform="rotate({r.uniform(-28,28):.0f} {cx:.1f} {cy:.1f})"/>')
    for _ in range(4):                                   # deeps
        cx, cy = r.random() * s, r.random() * s
        b.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r.uniform(.12,.30)*s:.1f}" ry="{r.uniform(.04,.09)*s:.1f}" '
                 f'fill="{deep}" opacity="{r.uniform(.30,.55):.2f}" transform="rotate({r.uniform(-24,24):.0f} {cx:.1f} {cy:.1f})"/>')
    for i in range(6):                                   # the surface, running
        y = (i + 0.5) * s / 6 + r.uniform(-s * .02, s * .02)
        b.append(f'<path d="M0 {y:.1f} q{s/8:.1f} -{s*0.035:.1f} {s/4:.1f} 0 t{s/4:.1f} 0 t{s/4:.1f} 0 t{s/4:.1f} 0" '
                 f'fill="none" stroke="{shallow}" stroke-width="{s*0.009:.2f}" opacity="{r.uniform(.22,.48):.2f}"/>')
    return pattern(pid, s, "".join(b))

def turf(pid, s, bg, line, seed=8):
    """A bank crown: mown-off meadow, bents and seed heads, worn pale where feet go."""
    r = random.Random(seed); b = [f'<rect width="{s}" height="{s}" fill="{bg}"/>']
    for _ in range(14):
        x, y = r.random() * s, r.random() * s
        b.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r.uniform(.03,.10)*s:.1f}" ry="{r.uniform(.02,.06)*s:.1f}" '
                 f'fill="{shade(bg, r.randint(-18, 16))}" opacity="{r.uniform(.3,.7):.2f}"/>')
    for _ in range(34):                                   # blades
        x, y = r.random() * s, r.random() * s
        h = r.uniform(.012, .035) * s
        b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+r.uniform(-.4,.4)*h:.1f}" y2="{y-h:.1f}" '
                 f'stroke="{line}" stroke-width="{s*0.004:.2f}" opacity="{r.uniform(.3,.8):.2f}"/>')
    return pattern(pid, s, "".join(b))

def hedge(pid, s, light, dark, seed=9):
    """Willow, alder and quickthorn seen from above: a mass of leaf, dark between."""
    r = random.Random(seed); b = [f'<rect width="{s}" height="{s}" fill="{dark}"/>']
    for _ in range(46):
        x, y = r.random() * s, r.random() * s
        rr = r.uniform(.03, .085) * s
        c = shade(light, r.randint(-26, 22))
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{c}" opacity="{r.uniform(.55,.95):.2f}"/>')
    for _ in range(10):                                   # the odd pale sprig catching the light
        x, y = r.random() * s, r.random() * s
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.015,.035)*s:.1f}" fill="{shade(light, 46)}" opacity=".7"/>')
    return pattern(pid, s, "".join(b))

def shade(hexcol, amt):
    c = hexcol.lstrip("#")
    rgb = [int(c[i:i+2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{max(0, min(255, v + amt)):02x}" for v in rgb)

# ---------------------------------------------------------------- geometry
def rectangles(cells):
    """Greedy decomposition of a cell set into few axis-aligned rectangles (keeps the SVG small)."""
    todo = set(cells); out = []
    for (x, y) in sorted(todo):
        if (x, y) not in todo: continue
        w = 1
        while (x + w, y) in todo: w += 1
        h = 1
        while all((x + i, y + h) in todo for i in range(w)): h += 1
        for j in range(h):
            for i in range(w): todo.discard((x + i, y + j))
        out.append((x, y, w, h))
    return out

# ---------------------------------------------------------------- primitives
class Draw:
    """Accumulates SVG in grid-square units; `u` scales to pixels."""
    def __init__(self, u):
        self.u = u; self.parts = []
    def add(self, s): self.parts.append(s); return self
    def rect(self, x, y, w, h, fill, stroke=None, sw=0.03, rx=0, op=1):
        u = self.u
        s = f' stroke="{stroke}" stroke-width="{sw*u}"' if stroke else ""
        return self.add(f'<rect x="{x*u:.1f}" y="{y*u:.1f}" width="{w*u:.1f}" height="{h*u:.1f}" rx="{rx*u}" fill="{fill}" opacity="{op}"{s}/>')
    def circle(self, cx, cy, r, fill, stroke=None, sw=0.03, op=1):
        u = self.u
        s = f' stroke="{stroke}" stroke-width="{sw*u}"' if stroke else ""
        return self.add(f'<circle cx="{cx*u:.1f}" cy="{cy*u:.1f}" r="{r*u:.2f}" fill="{fill}" opacity="{op}"{s}/>')
    def ellipse(self, cx, cy, rx, ry, fill, stroke=None, sw=0.03, op=1, rot=0):
        u = self.u
        s = f' stroke="{stroke}" stroke-width="{sw*u}"' if stroke else ""
        t = f' transform="rotate({rot} {cx*u:.1f} {cy*u:.1f})"' if rot else ""
        return self.add(f'<ellipse cx="{cx*u:.1f}" cy="{cy*u:.1f}" rx="{rx*u:.2f}" ry="{ry*u:.2f}" fill="{fill}" opacity="{op}"{s}{t}/>')
    def line(self, x1, y1, x2, y2, stroke, sw=0.05, op=1, cap="butt", dash=None):
        u = self.u
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return self.add(f'<line x1="{x1*u:.1f}" y1="{y1*u:.1f}" x2="{x2*u:.1f}" y2="{y2*u:.1f}" stroke="{stroke}" stroke-width="{sw*u}" opacity="{op}" stroke-linecap="{cap}"{d}/>')
    def path(self, d, fill="none", stroke=None, sw=0.04, op=1):
        s = f' stroke="{stroke}" stroke-width="{sw*self.u}"' if stroke else ""
        return self.add(f'<path d="{d}" fill="{fill}" opacity="{op}"{s}/>')
    def poly(self, pts, fill, stroke=None, sw=0.03, op=1):
        u = self.u
        s = f' stroke="{stroke}" stroke-width="{sw*u}"' if stroke else ""
        p = " ".join(f"{x*u:.1f},{y*u:.1f}" for x, y in pts)
        return self.add(f'<polygon points="{p}" fill="{fill}" opacity="{op}"{s}/>')
    def text(self, x, y, s, size=0.5, fill="#fff", anchor="middle", italic=False, op=1):
        u = self.u
        st = ' font-style="italic"' if italic else ""
        return self.add(f'<text x="{x*u:.1f}" y="{y*u:.1f}" font-size="{size*u:.1f}" fill="{fill}" text-anchor="{anchor}" opacity="{op}"'
                        f' font-family="Bitstream Charter, Charter, Georgia, serif"{st}>{esc(s)}</text>')
    def svg(self): return "".join(self.parts)

# common furniture -----------------------------------------------------------
def shadowed(d, fn, off=0.09):
    """Draw `fn` twice: once offset and dark for a drop shadow, once in colour."""
    d.add(f'<g transform="translate({off*d.u:.1f},{off*d.u*1.2:.1f})" opacity="0.34" filter="url(#blur1)">')
    fn(True); d.add('</g>'); fn(False)

def table(d, x, y, w, h, top="#7a5a3a", edge="#4a3320"):
    shadowed(d, lambda s: d.rect(x, y, w, h, "#000" if s else top, None if s else edge, 0.05, rx=0.06))

def crate(d, x, y, s=0.9, fill="#8a6a44"):
    shadowed(d, lambda sh: d.rect(x, y, s, s, "#000" if sh else fill, None if sh else "#54402a", 0.05, rx=0.04))
    d.line(x, y + s / 2, x + s, y + s / 2, "#54402a", 0.035, op=.8)

def barrel(d, cx, cy, r=0.5, fill="#6f5232"):
    shadowed(d, lambda sh: d.circle(cx, cy, r, "#000" if sh else fill, None if sh else "#3d2c1b", 0.05))
    d.circle(cx, cy, r * 0.62, "#5b4229", "#3d2c1b", 0.03)

def barrel_side(d, x, y, w, h, fill="#6f5232"):
    shadowed(d, lambda sh: d.rect(x, y, w, h, "#000" if sh else fill, None if sh else "#3d2c1b", 0.045, rx=0.22))
    for k in (0.3, 0.7): d.line(x, y + h * k, x + w, y + h * k, "#3d2c1b", 0.035, op=.85)

def rack(d, x, y, w, h, n=5, fill="#6b543a"):
    d.rect(x, y, w, h, fill, "#402f1e", 0.04)
    for i in range(1, n): d.line(x, y + h * i / n, x + w, y + h * i / n, "#402f1e", 0.03, op=.8)

def bottles(d, x, y, w, h, n=8, seed=1, fill="#3d5a46"):
    r = random.Random(seed)
    for i in range(n):
        cx = x + (i + 0.5) * w / n
        d.circle(cx, y + h * r.uniform(0.25, 0.75), 0.11, fill, "#1e2f26", 0.02)

def scatter(d, x, y, w, h, n, fill, rmin=0.05, rmax=0.16, seed=1, op=0.9):
    r = random.Random(seed)
    for _ in range(n):
        d.circle(x + r.random() * w, y + r.random() * h, r.uniform(rmin, rmax), fill, op=op)

def rubble(d, x, y, w, h, n=40, seed=1, fill="#8d8579"):
    r = random.Random(seed)
    for _ in range(n):
        px, py = x + r.random() * w, y + r.random() * h
        s = r.uniform(0.08, 0.26)
        d.poly([(px, py), (px + s, py + s * r.uniform(.3, .9)), (px + s * r.uniform(.2, .8), py + s)],
               fill, "#5f594f", 0.02, op=r.uniform(.6, 1))

def stair(d, x, y, w, h, n=6, horizontal=False, fill="#a79c88"):
    d.rect(x, y, w, h, fill, "#6c6455", 0.04)
    for i in range(1, n):
        if horizontal: d.line(x + w * i / n, y, x + w * i / n, y + h, "#6c6455", 0.035)
        else: d.line(x, y + h * i / n, x + w, y + h * i / n, "#6c6455", 0.035)

def carpet(d, x, y, w, h, fill="#6d2f38", edge="#c8a24a"):
    d.rect(x, y, w, h, fill, edge, 0.05, op=.92)
    d.rect(x + 0.25, y + 0.25, w - 0.5, h - 0.5, "none", edge, 0.03, op=.8)

def coffin(d, x, y, w, h, fill="#50412e"):
    shadowed(d, lambda sh: d.poly([(x + w * .5, y), (x + w, y + h * .22), (x + w * .82, y + h), (x + w * .18, y + h), (x, y + h * .22)],
                                  "#000" if sh else fill, None if sh else "#2d2317", 0.04))

def pillar(d, cx, cy, r=0.45):
    shadowed(d, lambda sh: d.circle(cx, cy, r, "#000" if sh else "#8e8674", None if sh else "#5a5346", 0.06), off=0.12)
    d.circle(cx, cy, r * 0.55, "#9c9482", op=.7)

# ---------------------------------------------------------------- real geometry (Shapely)
"""Drawing primitives can only approximate shapes like "a one-square border inside this octagon" or
"hatch this room but not the pillars". Shapely does them exactly, which matters for the round and
octagonal rooms where a bounding box is simply the wrong shape."""

def _shp():
    from shapely.geometry import Polygon, MultiPolygon, box, LineString  # noqa: F401
    from shapely.ops import unary_union
    import shapely
    return shapely

def cells_polygon(cells, buffer=0.0):
    """Union of unit squares for a cell set -> a Shapely geometry in grid squares."""
    from shapely.geometry import box
    from shapely.ops import unary_union
    geom = unary_union([box(x, y, x + 1, y + 1) for x, y in cells])
    return geom.buffer(buffer, join_style=2) if buffer else geom

def to_path(geom, u=1.0, dx=0.0, dy=0.0, precision=1):
    """Shapely polygon(s) -> an SVG path 'd' string, holes included."""
    from shapely.geometry import Polygon, MultiPolygon, GeometryCollection
    polys = []
    if isinstance(geom, Polygon): polys = [geom]
    elif isinstance(geom, (MultiPolygon, GeometryCollection)): polys = [g for g in geom.geoms if isinstance(g, Polygon)]
    out = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            pts = [(round((x + dx) * u, precision), round((y + dy) * u, precision)) for x, y in ring.coords]
            if len(pts) < 3: continue
            out.append("M" + " L".join(f"{x},{y}" for x, y in pts) + " Z")
    return " ".join(out)

def inset_ring(geom, width):
    """The band `width` squares inside a shape's edge: floorboard borders, rugs, wall shadow."""
    inner = geom.buffer(-abs(width), join_style=2)
    return geom.difference(inner) if not inner.is_empty else geom

def hatch(geom, spacing=0.35, angle=45, inset=0.0):
    """Parallel lines clipped to a shape: the vector way to shade. Returns [((x0,y0),(x1,y1)), ...]."""
    import math
    from shapely.geometry import LineString, MultiLineString
    from shapely.affinity import rotate
    g = geom.buffer(-abs(inset), join_style=2) if inset else geom
    if g.is_empty: return []
    r = rotate(g, -angle, origin="centroid")
    x0, y0, x1, y1 = r.bounds
    lines = [LineString([(x0 - 1, y), (x1 + 1, y)]) for y in _frange(y0, y1, spacing)]
    clipped = MultiLineString(lines).intersection(r)
    back = rotate(clipped, angle, origin=g.centroid)
    segs = []
    geoms = getattr(back, "geoms", [back])
    for ls in geoms:
        if ls.is_empty or ls.geom_type != "LineString": continue
        cs = list(ls.coords)
        for a, b in zip(cs, cs[1:]): segs.append((a, b))
    return segs

def _frange(a, b, step):
    n = int((b - a) / step) + 1
    return [a + i * step for i in range(n)]
