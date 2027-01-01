"""High-quality SVG renderer for the layered scenes: textured rock and floors, walls with real thickness,
per-room furniture from the key, and light glows. Output matches the canonical frame exactly."""
import zlib
import math, random
import svgkit as K
import texture as FX
import env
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
STYLE["venue"] = dict(rock="#2a1f26", rockd="#1a1218", rockl="#3a2d34", floor="#cbbfae", line="#a3967f",
                      pat="planks", wall="#9a8d78", walld="#5a4f3f", tint="#2b2018")
STYLE["venue"] = dict(rock="#181410", rockd="#0f0c0a", rockl="#2a2218", floor="#c9bda2", line="#a1957a",
                      pat="flagstone", wall="#9a8c70", walld="#574c39", tint="#2b2118")
for k in ("t1", "t2", "t3", "t5", "t7"):
    STYLE[k] = dict(rock="#241f1a", rockd="#171310", rockl="#332c24", floor="#cabfa6", line="#a1977e",
                    pat="planks" if k in ("t2", "t3", "t5") else "flagstone",
                    wall="#948a76", walld="#57503f", tint="#2a2018")

WALL_W = 0.36
# which texture filter each floor material gets when the rasteriser can run filters
# filter -> how many grid squares one baked tile should cover
TEXTURE_TILES = {"fx_stone": 9, "fx_plaster": 7, "fx_earth": 8, "fx_wood": 7, "fx_wood_v": 7,
                 "fx_water": 8, "fx_flow": 11, "fx_ice": 8, "fx_grain": 5, "fx_soot": 26, "fx_cloth": 5}
MATERIAL_FX = {"flagstone": "fx_stone", "brick": "fx_stone", "planks": "fx_wood", "marble": "fx_plaster",
               "ice": "fx_ice", "earth": "fx_earth", "water": "fx_water"}
# rooms whose floor is not the level default: a board floor, packed earth, ice or a rug
ROOM_FLOOR = {
    "U8": "planks", "U10": "planks", "U16": "planks", "U19": "planks", "U18": "planks", "U20": "planks",
    "U7": "planks", "U3": "planks", "T2": "planks", "T3": "planks", "T5": "planks", "X6": "planks",
    "U5": "ice", "U11": "ice", "R4": "earth", "R6": "earth", "R3": "earth", "P9": "earth", "P8": "earth",
    "U14": "marble", "U12": "marble", "U13": "marble",
    "O2": "planks", "O3": "planks", "O4": "planks", "O8": "earth", "O1": "marble",
    "O1": "flagstone", "O2": "planks", "O3": "planks", "O4": "planks", "O5": "planks",
    "O6": "planks", "O7": "planks", "O8": "earth",
}        # painted wall thickness, in squares (the wall line sits 0.18 out: see geom.OUTSET)

SPAN = 8          # grid squares covered by one baked material tile

def _struct(kind, u, st, key):
    """The structural pattern for a material: joints, seams, planks. Returns (defs, fill)."""
    tu = 512 / SPAN * 2 / u * u      # one structural repeat = 2 squares inside the baked tile
    px = 512 * 2 / SPAN
    if kind == "brick":     return K.brick(f"s_{key}", px, st["floor"], st["line"]), f"url(#s_{key})"
    if kind == "planks":    return K.planks(f"s_{key}", px, "#8a6a44", "#5a4128"), f"url(#s_{key})"
    if kind == "marble":    return K.flagstone(f"s_{key}", px, "#cfc6d8", "#a79cb4", "#e8e2ef", seed=11), f"url(#s_{key})"
    if kind == "ice":       return "", "#d8e8f2"
    if kind == "earth":     return K.earth(f"s_{key}", px, "#5d4b36", "#42341f"), f"url(#s_{key})"
    if kind == "water":     return K.water(f"s_{key}", px, "#2f6285", "#6fa7c9"), f"url(#s_{key})"
    if kind == "rock":      return K.rockface(f"s_{key}", px, st["rock"], st["rockd"], st["rockl"]), f"url(#s_{key})"
    if kind == "wall":      return K.brick(f"s_{key}", px * 0.55, st["wall"], st["walld"]), f"url(#s_{key})"
    # outdoor materials: a drained meadow is water, bank crown and living hedge, not rock and masonry
    if kind == "braid":     return K.braided(f"s_{key}", px, st["rock"], st["rockd"], st["rockl"]), f"url(#s_{key})"
    if kind == "turf":      return K.turf(f"s_{key}", px, st["floor"], st["line"]), f"url(#s_{key})"
    if kind == "hedge":     return K.hedge(f"s_{key}", px * 0.7, st["wall"], st["walld"]), f"url(#s_{key})"
    if kind == "silt":      return K.earth(f"s_{key}", px, "#7d6a4c", "#5d4c33"), f"url(#s_{key})"
    return K.flagstone(f"s_{key}", px, st["floor"], st["line"], K.shade(st["floor"], 26)), f"url(#s_{key})"

MATERIAL_FX = {"flagstone": "fx_stone", "brick": "fx_stone", "planks": "fx_wood", "marble": "fx_plaster",
               "ice": "fx_ice", "earth": "fx_earth", "water": "fx_water", "rock": "fx_stone", "wall": "fx_stone",
               "braid": "fx_flow", "turf": "fx_earth", "hedge": "fx_cloth", "silt": "fx_earth"}

def bg_of(st): return st.get("bg", "rock")
def wallpat_of(st): return st.get("wallpat", "wall")

def materials_for(L, level, st):
    """Every surface this level needs a baked tile for."""
    kinds = {bg_of(st), wallpat_of(st), st["pat"]}
    for rid, lv, *_ in L.rooms():
        if lv != level: continue
        if rid in ROOM_FLOOR: kinds.add(ROOM_FLOOR[rid])
        if rid in WATER_ROOMS: kinds.add("water")
    return sorted(kinds)

def defs(u, st, key, L=None, level=None):
    p = []
    fx = env.filters_supported()
    span_px = SPAN * u
    for kind in (materials_for(L, level, st) if L else ["flagstone"]):
        sd, fill = _struct(kind, u, st, f"{key}_{kind}")
        seed = (zlib.crc32((key + kind).encode()) % 97) + 1
        if fx:
            p.append(FX.material_pattern(f"mat_{kind}_{key}", sd, fill, MATERIAL_FX.get(kind, "fx_stone"),
                                         span_px, 512, seed, 0.9 if kind in ("planks", "earth") else 0.82))
        else:                       # plain structural pattern, no texture pass
            p.append(sd if sd else "")
            p.append(f'<pattern id="mat_{kind}_{key}" width="{span_px}" height="{span_px}" patternUnits="userSpaceOnUse">'
                     f'<rect width="{span_px}" height="{span_px}" fill="{fill}"/></pattern>')
    p.append(f'<filter id="blur1"><feGaussianBlur stdDeviation="{u*0.06:.2f}"/></filter>')
    p.append(f'<radialGradient id="glow_{key}"><stop offset="0%" stop-color="#ffd9a0" stop-opacity=".55"/>'
             f'<stop offset="60%" stop-color="#ffb765" stop-opacity=".18"/><stop offset="100%" stop-color="#ff9a3c" stop-opacity="0"/></radialGradient>')
    return "<defs>" + "".join(p) + "</defs>"

WATER_ROOMS = {"R1", "R2", "R7", "R8", "R9", "R10", "P6"}

def overlay(d, L, level, M):
    """Level-wide features that are not rooms: the Road's rails, the water crossing the Crossroads."""
    own = getattr(L, "overlay", None)       # a layout may paint its own level-wide features
    if callable(own): own(d, level, M); return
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

def _clip(cid, rects, u, M=0):
    body = "".join(f'<rect x="{(x+M)*u:.1f}" y="{(y+M)*u:.1f}" width="{w*u:.1f}" height="{h*u:.1f}"/>' for x, y, w, h in rects)
    return f'<clipPath id="{cid}">{body}</clipPath>'

def _clip_cells(cid, cells, u, M=0):
    """Clip to the exact union of floor cells, so materials stop at an octagon's diagonal
    instead of at its bounding box."""
    g = K.cells_polygon(cells)
    return f'<clipPath id="{cid}"><path d="{K.to_path(g, u, M, M)}"/></clipPath>'

def _material_layer(cid, fid, W, H, key, opacity=0.85, mode="multiply"):
    """A baked material tile multiplied over whatever is already drawn, clipped to a region."""
    return (f'<g clip-path="url(#{cid})" style="mix-blend-mode:{mode}">'
            f'<rect width="{W}" height="{H}" fill="url(#tex_{fid}_{key})" opacity="{opacity}"/></g>')

def _wall_mask(mid, walls, u, M, width):
    body = "".join(f'<line x1="{(a[0]+M)*u:.1f}" y1="{(a[1]+M)*u:.1f}" x2="{(b[0]+M)*u:.1f}" y2="{(b[1]+M)*u:.1f}"/>' for a, b in walls)
    return (f'<mask id="{mid}" maskUnits="userSpaceOnUse">'
            f'<g stroke="#ffffff" stroke-width="{width*u:.1f}" stroke-linecap="square">{body}</g></mask>')

def _rects_svg(rects, u, M=0):
    return "".join(f'<rect x="{(x+M)*u:.1f}" y="{(y+M)*u:.1f}" width="{w*u:.1f}" height="{h*u:.1f}"/>' for x, y, w, h in rects)

def render(L, level, cells, walls, doors, lights=(), u=None):
    """One level as SVG, in the canonical frame. Every surface is a baked material tile, so the
    renderer only has to fill rectangles: no blend passes, no clip paths, no live filters."""
    u = u or L.PPG; M = L.MARGIN
    st = STYLE.get(level, STYLE["undercroft"]); key = f"{L.KEY}_{level}"
    W, H = (L.FW + 2 * M) * u, (L.FH + 2 * M) * u
    d = Draw(u)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         defs(u, st, key, L, level)]
    o.append(f'<rect width="{W}" height="{H}" fill="url(#mat_{bg_of(st)}_{key})"/>')

    cs = {(x + M, y + M) for x, y in cells}
    rects = rectangles(cs)
    # a carved lip of pale stone, then the floor
    for (x, y, w, h) in rects:
        d.rect(x - 0.2, y - 0.2, w + 0.4, h + 0.4, K.shade(st["rockl"], 34), op=.95)
        d.rect(x - 0.09, y - 0.09, w + 0.18, h + 0.18, K.shade(st["rockl"], 60), op=.8)
    o.append(d.svg()); d.parts.clear()
    o.append(f'<g fill="url(#mat_{st["pat"]}_{key})">{_rects_svg(rects, u, 0)}</g>')

    # room floors of their own material
    room_mats = {}
    for rid, lv, rx, ry, rw, rh, shape in L.rooms():
        if lv != level: continue
        mat = ROOM_FLOOR.get(rid)
        cellset = {c for c in cs if rx + M <= c[0] < rx + rw + M and ry + M <= c[1] < ry + rh + M}
        if mat: room_mats.setdefault(mat, set()).update(cellset)
        if rid in WATER_ROOMS: room_mats.setdefault("water", set()).update(cellset)
    for mat, mc in room_mats.items():
        if mc: o.append(f'<g fill="url(#mat_{mat}_{key})">{_rects_svg(rectangles(mc), u, 0)}</g>')

    overlay(d, L, level, M)
    o.append(d.svg()); d.parts.clear()
    for rid, lv, x, y, w, h, shape in L.rooms():
        if lv != level: continue
        fn = DECOR.get(rid)
        if fn: fn(d, x + M, y + M, w, h, zlib.crc32(rid.encode()) % 9999)
    if st.get("clipdecor"):      # outdoors a room rectangle overhangs the water: clip what is on it
        o.append(_clip_cells(f"fl_{key}", cs, u, 0))
        o.append(f'<g clip-path="url(#fl_{key})">{d.svg()}</g>')
    else:
        o.append(d.svg())
    d.parts.clear()

    # walls: the same baked stone, stroked along the wall lines, with a soft drop shadow beneath
    ww = st.get("wallw", WALL_W)
    g = "".join(f'<line x1="{(a[0]+M)*u:.1f}" y1="{(a[1]+M)*u:.1f}" x2="{(b[0]+M)*u:.1f}" y2="{(b[1]+M)*u:.1f}"/>' for a, b in walls)
    if g:
        o.append(f'<g stroke="#000" stroke-opacity=".42" stroke-width="{(ww+0.10)*u:.1f}" stroke-linecap="square" '
                 f'transform="translate({0.05*u:.1f},{0.07*u:.1f})" filter="url(#blur1)">{g}</g>')
        o.append(f'<g stroke="url(#mat_{wallpat_of(st)}_{key})" stroke-width="{ww*u:.1f}" stroke-linecap="square">{g}</g>')
        o.append(f'<g stroke="{st["walld"]}" stroke-width="{ww*u:.1f}" stroke-linecap="square" opacity=".22">{g}</g>')
        o.append(f'<g stroke="{K.shade(st["wall"], 26)}" stroke-width="{0.045*u:.1f}" stroke-linecap="square" opacity=".75">{g}</g>')

    for dr in doors:
        (ax, ay), (bx, by) = dr[0], dr[1]
        ax, ay, bx, by = ax + M, ay + M, bx + M, by + M
        d.line(ax, ay, bx, by, "#6d4a2a", WALL_W * 0.8, cap="butt")
        d.line(ax, ay, bx, by, "#8a6238", WALL_W * 0.45, cap="butt")
    o.append(d.svg()); d.parts.clear()

    for lt in lights:
        lx, ly, rad = lt[1] + M, lt[2] + M, max(3.0, lt[3] / 5.0)
        o.append(f'<circle cx="{lx*u:.1f}" cy="{ly*u:.1f}" r="{rad*u:.1f}" fill="url(#glow_{key})"/>')
    o.append('</svg>')
    return "".join(o)
