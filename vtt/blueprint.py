"""Renders from any canonical layout: placeholder level backgrounds and Dungeon Alchemist build sheets."""
import math, re
from PIL import Image, ImageDraw
import env
import keyparse as K

CHUNK_MAX, OVERLAP = 70, 4

def area_titles():
    return {m.group(1): m.group(2).strip() for m in re.finditer(r'^### ([MTURPXZQ]\d{1,2})\. (.+)$', K.load(), re.M)}

def chunks(L, level, cells):
    """Split a level's bounding box into Dungeon Alchemist-sized maps with overlap. [(id, x0, y0, x1, y1)]."""
    xs = [x for x, _ in cells]; ys = [y for _, y in cells]
    x0, x1, y0, y1 = min(xs) - 2, max(xs) + 3, min(ys) - 2, max(ys) + 3
    nx = math.ceil((x1 - x0 - OVERLAP) / (CHUNK_MAX - OVERLAP)); ny = math.ceil((y1 - y0 - OVERLAP) / (CHUNK_MAX - OVERLAP))
    wx = math.ceil((x1 - x0 + (nx - 1) * OVERLAP) / nx); wy = math.ceil((y1 - y0 + (ny - 1) * OVERLAP) / ny)
    single = nx * ny == 1
    out = []
    for j in range(ny):
        for i in range(nx):
            cx0 = x0 + i * (wx - OVERLAP); cy0 = y0 + j * (wy - OVERLAP)
            out.append((level if single else f"{level}_{chr(65 + j * nx + i)}", cx0, cy0, min(cx0 + wx, x1), min(cy0 + wy, y1)))
    return out

def render_level(L, level, cells, ppg):
    rock, floor = L.STYLE[level]; M = L.MARGIN
    im = Image.new("RGB", ((L.FW + 2 * M) * ppg, (L.FH + 2 * M) * ppg), rock); d = ImageDraw.Draw(im)
    for x, y in cells:
        d.rectangle([(x + M) * ppg, (y + M) * ppg, (x + M + 1) * ppg - 1, (y + M + 1) * ppg - 1], fill=floor)
    for (a, b) in L.walls(level, cells):
        d.line([((a[0] + M) * ppg, (a[1] + M) * ppg), ((b[0] + M) * ppg, (b[1] + M) * ppg)], fill=(20, 18, 16), width=max(2, ppg // 8))
    return im

def build_sheet(L, level, cells, chunk, titles, px=20):
    cid, x0, y0, x1, y1 = chunk
    w, h = x1 - x0, y1 - y0; pad = 40
    im = Image.new("RGB", (w * px + 2 * pad, h * px + 2 * pad + 20), "white"); d = ImageDraw.Draw(im)
    f = env.font(13); fb = env.font(15)
    P = lambda x, y: (pad + (x - x0) * px, pad + (y - y0) * px)
    for x, y in cells:
        if x0 <= x < x1 and y0 <= y < y1:
            a = P(x, y); d.rectangle([a[0], a[1], a[0] + px - 1, a[1] + px - 1], fill=(236, 232, 222))
    for gx in range(w + 1):
        a = P(x0 + gx, y0); d.line([a, (a[0], a[1] + h * px)], fill=(150, 150, 150) if gx % 5 == 0 else (225, 225, 225))
        if gx % 5 == 0: d.text((a[0] - 6, 12), str(gx), fill=(60, 60, 60), font=f)
    for gy in range(h + 1):
        a = P(x0, y0 + gy); d.line([a, (a[0] + w * px, a[1])], fill=(150, 150, 150) if gy % 5 == 0 else (225, 225, 225))
        if gy % 5 == 0: d.text((8, a[1] - 8), str(gy), fill=(60, 60, 60), font=f)
    for (a, b) in L.walls(level, cells):
        d.line([P(*a), P(*b)], fill=(30, 30, 30), width=3)
    for (a, b, *_rest) in (L.doors(level, cells) if hasattr(L, "doors") else L.DOORS.get(level, [])):
        d.line([P(*a), P(*b)], fill=(0, 110, 255), width=6)
    for lx, ly, lvs in L.links():
        if level in lvs and x0 <= lx <= x1 and y0 <= ly <= y1:
            c = P(lx, ly); d.ellipse([c[0] - 10, c[1] - 10, c[0] + 10, c[1] + 10], outline=(200, 0, 160), width=4)
            others = [L.LEVELS[v][0] for v in lvs if v != level]
            d.text((c[0] + 12, c[1] - 8), "stairs/shaft to " + ", ".join(others)[:60], fill=(200, 0, 160), font=f)
    for (lv, x, y, aid, lab, icon) in L.pins():
        if lv == level and x0 <= x <= x1 and y0 <= y <= y1 and icon == "area":
            c = P(x, y); d.text((c[0] - 16, c[1] - 9), aid, fill=(150, 20, 30), font=fb)
            d.text((c[0] - 16, c[1] + 8), titles.get(aid, "")[:24], fill=(80, 80, 80), font=f)
    d.rectangle([pad, pad, pad + w * px, pad + h * px], outline=(200, 0, 160), width=2)
    d.text((pad, pad + h * px + 22), f"{cid}: {w} x {h} squares (5 ft). {L.LEVELS[level][0]}. Local coordinates from the top-left corner.", fill=(0, 0, 0), font=f)
    return im
