"""QA for exported UVTT scenes: wall overlay preview + reachability flood fill."""
import json, base64, io, math, sys
from PIL import Image, ImageDraw

def load(path):
    d = json.load(open(path))
    im = Image.open(io.BytesIO(base64.b64decode(d['image']))).convert('RGB')
    return d, im

def overlay(d, im, out, scale=0.25):
    ppg = d['resolution']['pixels_per_grid']
    im = im.resize((int(im.width * scale), int(im.height * scale)))
    dr = ImageDraw.Draw(im); k = ppg * scale
    for w in d['line_of_sight']:
        dr.line([(p['x'] * k, p['y'] * k) for p in w], fill=(255, 0, 60), width=2)
    for p in d['portals']:
        b = p['bounds']; dr.line([(b[0]['x'] * k, b[0]['y'] * k), (b[1]['x'] * k, b[1]['y'] * k)], fill=(0, 140, 255), width=4)
    im.save(out)

def reach(d, start, targets, sub=4, doors_open=True):
    """Rasterise walls onto a sub-grid and flood from start; return unreachable targets (grid coords)."""
    W, H = d['resolution']['map_size']['x'], d['resolution']['map_size']['y']
    gw, gh = int(W * sub), int(H * sub)
    blocked = Image.new('1', (gw, gh), 0); dr = ImageDraw.Draw(blocked)
    for w in d['line_of_sight']:
        dr.line([(p['x'] * sub, p['y'] * sub) for p in w], fill=1, width=1)
    if not doors_open:
        for p in d['portals']:
            b = p['bounds']; dr.line([(b[0]['x'] * sub, b[0]['y'] * sub), (b[1]['x'] * sub, b[1]['y'] * sub)], fill=1)
    px = blocked.load()
    seen = set(); stack = [(int(start[0] * sub), int(start[1] * sub))]
    while stack:
        x, y = stack.pop()
        if (x, y) in seen or not (0 <= x < gw and 0 <= y < gh) or px[x, y]: continue
        seen.add((x, y)); stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return [n for n, (tx, ty) in targets.items() if (int(tx * sub), int(ty * sub)) not in seen], len(seen) / (gw * gh)
