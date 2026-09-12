"""Scene documents (v14) for the Adventure. Walls/doors come from the same geometry as the UVTT export."""
import io, json, math, re, sys
import env
sys.path.insert(0, str(env.ROOT))
from ids import fid
import surface as S, render_surface as R

PPG = 70
SENSE = 20          # CONST.WALL_SENSE_TYPES.NORMAL
ICON = {"area": "icons/svg/book.svg", "down": "icons/svg/down.svg", "up": "icons/svg/up.svg", "danger": "icons/svg/hazard.svg"}

def wall_doc(scene, i, a, b, door=0):
    return {"_id": fid(scene, "wall", i), "c": [round(a[0] * PPG), round(a[1] * PPG), round(b[0] * PPG), round(b[1] * PPG)],
            "move": SENSE, "sight": SENSE, "light": SENSE, "sound": SENSE, "dir": 0, "door": door, "ds": 0, "flags": {}}

def note_doc(scene, key, x, y, page, text, icon="area", size=48):
    j, p = page
    return {"_id": fid(scene, "note", key), "entryId": j, "pageId": p, "x": round(x), "y": round(y),
            "texture": {"src": ICON[icon]}, "iconSize": size, "text": text, "fontSize": 26,
            "textAnchor": 1, "global": False, "flags": {}}

def scene_doc(key, name, img, w_sq, h_sq, walls, doors, notes, *, daylight, folder, thumb, nav_order, level_name):
    lvl = fid(key, "level")
    return {
        "_id": fid("scene", key), "name": name, "navName": name, "navigation": True, "navOrder": nav_order,
        "folder": folder, "sort": nav_order * 100000, "active": False,
        # padding must be 0: placeable coordinates are canvas coordinates, so padding would shift every wall
        "width": w_sq * PPG, "height": h_sq * PPG, "padding": 0, "backgroundColor": "#1b1b1b",
        "background": {"src": img},
        "levels": [{"_id": lvl, "name": level_name, "sort": 0,
                    "background": {"src": img, "tint": "#ffffff", "alphaThreshold": 0},
                    "textures": {"anchorX": 0.5, "anchorY": 0.5, "offsetX": 0, "offsetY": 0, "fit": "fill", "scaleX": 1, "scaleY": 1, "rotation": 0}}],
        "grid": {"type": 1, "size": PPG, "distance": 5, "units": "ft", "style": "solidLines", "thickness": 1, "color": "#000000", "alpha": 0.12},
        "tokenVision": True,
        "environment": {"darknessLevel": 0 if daylight else 1, "globalLight": {"enabled": bool(daylight)}},
        "initial": {"x": w_sq * PPG // 2, "y": h_sq * PPG // 2, "scale": 0.5},
        "thumb": thumb, "walls": [wall_doc(key, i, a, b) for i, (a, b) in enumerate(walls)] +
                 [wall_doc(key, f"d{i}", (d["bounds"][0]["x"], d["bounds"][0]["y"]), (d["bounds"][1]["x"], d["bounds"][1]["y"]), door=1) for i, d in enumerate(doors)],
        "notes": notes, "drawings": [], "lights": [], "tiles": [], "tokens": [], "sounds": [], "regions": [],
        "flags": {"umberhall": {"source": "generated", "ppg": PPG}},
    }

def surface_geometry():
    hw = S.hedge_walls(); sw, doors = S.structure_walls()
    walls = [((a[0] + S.MARGIN, a[1] + S.MARGIN), (b[0] + S.MARGIN, b[1] + S.MARGIN)) for a, b in hw + sw]
    for d in doors:
        for p in d["bounds"]: p["x"] += S.MARGIN; p["y"] += S.MARGIN
    return walls, doors, S.TW + 2 * S.MARGIN, S.TH + 2 * S.MARGIN

def surface_pins():
    """Pin positions (grid squares) and targets for the surface scene."""
    M = S.MARGIN
    def g(px, py): x, y = S.tile_of_px(px, py); return (x + M, y + M)
    pins = {n: (g(*R.ctr(n)), n, "area") for n in R.maze.COURTS if n.startswith("M")}
    nk = json.load(open(env.ROOT / 'nooks.json'))
    for k, v in nk.items():
        x, y = v["cell"]; pins[k] = ((2 * x + 1.5 + M, 2 * y + 1.5 + M), k, "area")
    pins["M10"] = ((50 + M, 8 + M), "M10", "area"); pins["M11"] = ((34 + M, 8 + M), "M11", "area")
    pins["M12"] = ((68 + M, 3 + M), "M12", "area"); pins["T1"] = ((7 + M, 7 + M), "T1", "area")
    pins["M20"] = (g(*R.ctr("M20")), "M20", "area")
    tx, ty = g(*R.ctr("M20")); pins["toves"] = ((tx - 1.8, ty + 1.4), "M20", "danger")
    # ways down (link to the page of the room they lead to)
    hsx, hsy = (46 + M, 5 + M); pins["dU1"] = ((hsx, hsy), "U1", "down")
    pins["dU4"] = ((65.7 + M, 7.7 + M), "U4", "down")
    x, y = g(*R.ctr("M15")); pins["dU5"] = ((x, y + 2.9), "U5", "down")
    x, y = g(*R.ctr("M18")); pins["dR1"] = ((x + 1.2, y + 1.0), "R1", "down")
    X, Y, Wd, Hd = R.rect_px(*R.maze.COURTS["M14"][0]); x, y = g(X + 22, Y + 8); pins["dR4"] = ((x, y), "R4", "down")
    X, Y, Wd, Hd = R.rect_px(*R.maze.COURTS["M5"][0]); x, y = g(X + Wd - 20, Y + Hd - 18); pins["dP15"] = ((x, y), "P15", "down")
    x, y = g(*R.ctr("M20")); pins["dU12"] = ((x + 2.0, y + 1.6), "U12", "down")
    pins["dT6"] = ((7 + M, 8.6 + M), "T6", "down")
    x, y = g(R.OX + R.TW * R.T + 12, R.OY + 14 * R.T + 48); pins["dP9"] = ((x, y), "P9", "down")
    return pins

def build(idx, folder, asset_dir):
    """Returns (scene docs, asset files to write)."""
    walls, doors, Wsq, Hsq = surface_geometry()
    pins = surface_pins()
    def notes_for(key, flip=False, only=None, remap=None):
        out = []
        for k, ((x, y), target, icon) in pins.items():
            if only and k not in only: continue
            tgt = remap.get(target, target) if remap else target
            if tgt not in idx["areas"]: continue
            xx = (Wsq - x) if flip else x
            label = tgt if icon != "down" else f"↓ {tgt}"
            out.append(note_doc(key, k, xx * PPG, y * PPG, idx["areas"][tgt], label, icon))
        return out
    docs = [scene_doc("surface", "Umberhall: The Garden (surface)", f"{asset_dir}/surface.webp", Wsq, Hsq, walls, doors,
                      notes_for("surface"), daylight=True, folder=folder, thumb=f"{asset_dir}/surface-thumb.webp", nav_order=1, level_name="Ground")]
    # Quiet Side: the same garden mirrored left-right
    fw = [((Wsq - a[0], a[1]), (Wsq - b[0], b[1])) for a, b in walls]
    fd = [{"bounds": [{"x": Wsq - p["x"], "y": p["y"]} for p in d["bounds"]]} for d in doors]
    qpins = {"M26": "Q1", "M20": "Q2", "T1": "Q3", "M11": "Q4", "dU1": "Q5", "dP15": "Q6"}
    qnotes = []
    for k, q in qpins.items():
        (x, y), _, _ = pins[k]
        qnotes.append(note_doc("quiet", k, (Wsq - x) * PPG, y * PPG, idx["areas"][q], q + (" (below)" if k.startswith("d") else "")))
    docs.append(scene_doc("quiet", "Umberhall: The Quiet Side", f"{asset_dir}/quiet-side.webp", Wsq, Hsq, fw, fd, qnotes,
                          daylight=True, folder=folder, thumb=f"{asset_dir}/quiet-side-thumb.webp", nav_order=9, level_name="Quiet Side"))
    return docs

def render_images(out_dir):
    """Write surface.webp, quiet-side.webp and thumbnails at PPG px per square."""
    from PIL import ImageOps
    import env
    svg = S.battlemap_svg()
    im = env.rasterise(svg, PPG / S.T, cache_key=f"surface-{PPG}")
    im.save(f"{out_dir}/surface.webp", "WEBP", quality=82)
    q = ImageOps.mirror(env.rasterise(quiet_image(svg), PPG / S.T, cache_key=f"quiet-{PPG}"))
    q.save(f"{out_dir}/quiet-side.webp", "WEBP", quality=82)
    for src, name in ((im, "surface-thumb"), (q, "quiet-side-thumb")):
        t = src.copy(); t.thumbnail((600, 600)); t.save(f"{out_dir}/{name}.webp", "WEBP", quality=80)
    return im.size

def quiet_image(svg):
    pal = {'#3e6a33':'#8c9e8b','#35602c':'#82947f','#34592b':'#7c8e7a','#4f8042':'#a4b3a1','#4a7a3e':'#9aab97',
           '#ddd2b6':'#ebe9e3','#c9cf9f':'#dddfd5','#efe6cf':'#f1f0ec','#b4c38a':'#cdd2c5','#9aad6f':'#b9bfb0',
           '#23391d':'#a3aaa1','#2c4a24':'#6f7d6d','#d2ccbd':'#e1dfd9','#8b7152':'#b3aa9d','#6e5a41':'#a49c90'}
    for k, v in pal.items(): svg = svg.replace(k, v)
    return svg
