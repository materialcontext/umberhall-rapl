"""Generic v14 scene builder for any canonical layout: one Level per layout level, walls/pins bound to levels,
change-level regions, and Dungeon Alchemist art/walls swapped in from da_exports/<chunk>/ when present."""
import zlib
import os
import env
from ids import fid
import blueprint as BP, ingest_da as ID, render_levels as RL, texture as FX
from scenes import note_doc

import env
DA_DIR = str(env.DA_EXPORTS)
SENSE = {0: 0, 1: 20, 2: 10}

def doors_for(L, level, cells):
    return L.doors(level, cells) if hasattr(L, "doors") else L.DOORS.get(level, [])

def level_art(L, level, cells, walls, doors, report):
    """The painted background for a level: textured SVG where a rasteriser exists, otherwise the
    plain blueprint render so the build still works on a bare machine."""
    lights = [l for l in getattr(L, "LIGHTS", []) if l[0] == level]
    try:
        svg = RL.render(L, level, cells, walls, doors, lights)
        im = env.rasterise(svg, 1.0, cache_key=f"art-{L.KEY}-{level}-{L.PPG}")
        # the grade (grain, damp staining, vignette) is a raster pass: NumPy does in a second what the
        # renderer would take a minute over
        return FX.grade(im, seed=(zlib.crc32((L.KEY + level).encode()) % 97) + 1)
    except env.NoRasteriser:
        report.append(f"{L.KEY}/{level}: no SVG rasteriser, using the plain render (install resvg for the painted maps)")
        return BP.render_level(L, level, cells, L.PPG)

_FLOORS = {}
def _multifloor(L, level, cells, canon, chunk, report):
    """A single multi-floor Dungeon Alchemist export in da_exports/<layout KEY>/: floor i -> level with sort i.
    Floors with too few walls or a poor fit reuse the ground floor's transform (all floors share one frame)."""
    folder = os.path.join(DA_DIR, L.KEY)
    floors = ID.floor_exports(folder) if os.path.isdir(folder) else []
    order = sorted(L.LEVELS, key=lambda k: L.LEVELS[k][3])
    if len(floors) < 2 or level not in order or order.index(level) >= len(floors): return None
    jp = floors[order.index(level)]
    r = ID.ingest_chunk(folder, chunk, canon, json_path=jp)
    if order.index(level) == 0: _FLOORS[L.KEY] = (r["scale"], r["tx"], r["ty"])
    elif (r["rms"] >= 0.35 or r["inliers"] <= 0.6 or len(r["walls"]) < 8) and L.KEY in _FLOORS:
        r = ID.ingest_chunk(folder, chunk, canon, json_path=jp, fixed=_FLOORS[L.KEY])
        report.append(f"{L.KEY}/{level}: reused the ground floor's alignment")
    return r

def level_assets(L, level, cells, report, post=None):
    canon = L.walls(level, cells)
    chunks = BP.chunks(L, level, cells)
    multi = _multifloor(L, level, cells, canon, chunks[0], report) if len(chunks) == 1 else None
    present = [chunks[0]] if multi else [c for c in chunks if os.path.isdir(os.path.join(DA_DIR, c[0]))]
    base = level_art(L, level, cells, canon, doors_for(L, level, cells), report)
    raw_doors = L.doors(level, cells) if hasattr(L, "doors") else L.DOORS.get(level, [])
    doors = [(a, b, d, ds, None) for a, b, d, ds, _ in raw_doors]

    if not present:
        report.append(f"{L.KEY}/{level}: placeholder art, canonical walls ({len(canon)}); Dungeon Alchemist maps pending: {', '.join(c[0] for c in chunks)}")
        img = post(level, base, placeholder=True) if post else base
        return img, [(a, b, 0, 0, None) for a, b in canon] + doors, []
    results = [multi] if multi else [ID.ingest_chunk(os.path.join(DA_DIR, c[0]), c, canon) for c in present]
    for r in results:
        flag = "OK" if r["rms"] < 0.35 and r["inliers"] > 0.6 else "CHECK"
        report.append(f"{L.KEY}/{r['id']}: scale {r['scale']:.3f} offset ({r['tx']:.2f},{r['ty']:.2f}) rms {r['rms']:.2f} sq, inliers {r['inliers']:.0%} [{flag}]")
    img = ID.composite(base, results, present, L.PPG, L.MARGIN)
    if post: img = post(level, img, placeholder=False)
    walls = [(a, b, w.get("door", 0), 0, w) for a, b, w in ID.dedupe(results, present)]
    return img, walls, [l for r in results for l in r["lights"]]

def build(L, idx, folder, asset_dir, out_dir, post=None, extra_regions=None):
    key, M, PPG = L.KEY, L.MARGIN, L.PPG; report = []
    cells = L.open_cells()
    lv_ids = {k: fid(key, "level", k) for k in L.LEVELS}
    levels, walls, lights, notes = [], [], [], []
    for k, (name, bottom, top, sort) in L.LEVELS.items():
        img, lw, ll = level_assets(L, k, cells[k], report, post)
        fn = f"{key}-{k}.webp"; img.save(os.path.join(out_dir, fn), "WEBP", quality=82)
        levels.append({"_id": lv_ids[k], "name": name, "elevation": {"bottom": bottom, "top": top}, "sort": sort,
                       "background": {"src": f"{asset_dir}/{fn}", "color": "#000000", "tint": "#ffffff", "alphaThreshold": 0.75},
                       "foreground": {"src": None, "tint": "#ffffff", "alphaThreshold": 0.75}, "fog": {"src": None, "tint": "#ffffff"},
                       "textures": {"anchorX": 0.5, "anchorY": 0.5, "fit": "fill", "scaleX": 1, "scaleY": 1},
                       "visibility": {"levels": []}, "flags": {}})
        mv, sg, lt, sd = L.SENSES.get(k, (20, 20, 20, 20))
        for i, (a, b, door, ds, raw) in enumerate(lw):
            m_, s_, l_, d_ = mv, sg, lt, sd
            if raw: m_, s_, d_ = (20 if raw.get("move", 1) else 0), SENSE.get(raw.get("sense", 1), 20), SENSE.get(raw.get("sound", 1), 20); l_ = s_
            if door: m_, s_, l_, d_ = 20, 20, 20, 20
            walls.append({"_id": fid(key, k, "wall", i), "c": [round((a[0] + M) * PPG), round((a[1] + M) * PPG), round((b[0] + M) * PPG), round((b[1] + M) * PPG)],
                          "move": m_, "sight": s_, "light": l_, "sound": d_, "dir": 0, "door": door, "ds": ds, "levels": [lv_ids[k]], "flags": {}})
        for i, l in enumerate(ll):
            lights.append({"_id": fid(key, k, "light", i), "x": round((l["fx"] + M) * PPG), "y": round((l["fy"] + M) * PPG), "rotation": 0,
                           "walls": True, "vision": False, "elevation": bottom, "levels": [lv_ids[k]],
                           "config": {"dim": l.get("dim", 20), "bright": l.get("bright", 10), "color": l.get("tintColor"),
                                      "alpha": l.get("tintAlpha", 0.3), "angle": 360, "coloration": 1, "luminosity": 0.5}})
    for i, (lv, x, y, dim, bright, color, alpha, anim, hidden, note) in enumerate(getattr(L, "LIGHTS", [])):
        lights.append({"_id": fid(key, "keyed-light", i), "x": round((x + M) * PPG), "y": round((y + M) * PPG), "rotation": 0,
                       "walls": True, "vision": False, "hidden": hidden, "elevation": L.LEVELS[lv][1], "levels": [lv_ids[lv]],
                       "flags": {"umberhall": {"note": note}},
                       "config": {"dim": dim, "bright": bright, "color": color, "alpha": alpha, "angle": 360, "coloration": 1, "luminosity": 0.5,
                                  "animation": {"type": anim, "speed": 3, "intensity": 3, "reverse": False}}})
    for i, (lv, x, y, aid, label, icon) in enumerate(L.pins()):
        if aid not in idx["areas"]: continue
        n = note_doc(key, f"{lv}-{aid}-{i}", (x + M) * PPG, (y + M) * PPG, idx["areas"][aid], label, icon, size=40)
        n["levels"] = [lv_ids[lv]]; n["elevation"] = L.LEVELS[lv][1]; notes.append(n)
    regions = []
    for i, (x, y, lvs) in enumerate(L.links()):
        els = [L.LEVELS[v] for v in lvs]
        near = min((p for p in L.pins() if p[5] == "area" and p[0] in lvs), key=lambda p: (p[1] - x) ** 2 + (p[2] - y) ** 2)[3]
        regions.append({"_id": fid(key, "region", i), "name": f"Change level at {near}: " + " / ".join(e[0] for e in els), "color": "#28c9cc",
                        "elevation": {"bottom": min(e[1] for e in els), "top": max(e[2] for e in els)}, "levels": [lv_ids[v] for v in lvs],
                        "visibility": 2, "highlightMode": "shapes", "displayMeasurements": False, "hidden": False, "locked": False,
                        "shapes": [{"type": "rectangle", "x": round((x - 1 + M) * PPG), "y": round((y - 1 + M) * PPG), "width": 2 * PPG, "height": 2 * PPG, "hole": False, "rotation": 0}],
                        "behaviors": [{"_id": fid(key, "behavior", i), "name": "Change Level", "type": "changeLevel", "system": {"movementActions": []}, "disabled": False, "flags": {}}],
                        "flags": {}})
    W, H = (L.FW + 2 * M) * PPG, (L.FH + 2 * M) * PPG
    first = min(L.LEVELS, key=lambda k: -L.LEVELS[k][3]) if key == "beneath" else min(L.LEVELS, key=lambda k: L.LEVELS[k][3])
    scene = {"_id": fid("scene", key), "name": L.NAME, "navName": L.NAME.replace("Umberhall: ", ""), "navigation": True, "navOrder": L.NAV,
             "folder": folder, "sort": L.NAV * 100000, "active": False, "width": W, "height": H, "padding": 0,
             "backgroundColor": "#000000", "background": {"color": "#000000"}, "levels": levels, "initialLevel": lv_ids[first],
             "grid": {"type": 1, "size": PPG, "distance": 5, "units": "ft", "style": "solidLines", "thickness": 1, "color": "#000000", "alpha": 0.15},
             "tokenVision": True, "fog": {"mode": 1, "colors": {"explored": None, "unexplored": None}},
             "environment": {"darknessLevel": 1 if L.DARK else 0, "globalLight": {"enabled": not L.DARK}},
             "initial": {"x": W // 2, "y": H // 2, "scale": 0.5}, "thumb": f"{asset_dir}/{key}-thumb.webp",
             "walls": walls, "lights": lights, "notes": notes, "regions": regions,
             "drawings": [], "tiles": [], "tokens": [], "sounds": [], "flags": {"umberhall": {"frame": [L.FW, L.FH, M, PPG]}}}
    from PIL import Image
    t = Image.open(os.path.join(out_dir, f"{key}-{first}.webp")); t.thumbnail((600, 600)); t.save(os.path.join(out_dir, f"{key}-thumb.webp"), "WEBP")
    return scene, report, lv_ids
