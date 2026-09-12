"""Registration for background art: templates for artists, and a fitter that snaps art onto the scene grid.

Canonical frame: a scene is W x H grid squares at PPG px/square; walls and pins live in grid squares.
Registration marks: magenta crosshairs at fixed grid coordinates (inset 1.5 squares from each corner, plus centre)."""
import json, math
import numpy as np
from PIL import Image, ImageDraw

MARK = (255, 0, 255)

def mark_points(w_sq, h_sq):
    i = 1.5
    return [(i, i), (w_sq - i, i), (i, h_sq - i), (w_sq - i, h_sq - i), (w_sq / 2, h_sq / 2)]

def template(w_sq, h_sq, ppg, walls, pins, path, base=None):
    """Artist template at exact canvas size: grid, walls (red), doors (blue), pins, registration marks.
    walls: [((x0,y0),(x1,y1),is_door)] in squares; pins: [(x,y,label)]."""
    W, H = int(w_sq * ppg), int(h_sq * ppg)
    im = base.convert("RGB").resize((W, H)) if base else Image.new("RGB", (W, H), "white")
    if base: im = Image.blend(im, Image.new("RGB", (W, H), "white"), 0.55)
    d = ImageDraw.Draw(im)
    for x in range(int(w_sq) + 1): d.line([(x * ppg, 0), (x * ppg, H)], fill=(205, 205, 205), width=1)
    for y in range(int(h_sq) + 1): d.line([(0, y * ppg), (W, y * ppg)], fill=(205, 205, 205), width=1)
    for (a, b, door) in walls:
        d.line([(a[0] * ppg, a[1] * ppg), (b[0] * ppg, b[1] * ppg)], fill=(0, 110, 255) if door else (220, 20, 50), width=max(2, ppg // 18))
    for x, y, lab in pins:
        r = ppg * 0.25; d.ellipse([x * ppg - r, y * ppg - r, x * ppg + r, y * ppg + r], outline=(0, 0, 0), width=3); d.text((x * ppg + r, y * ppg - r), lab, fill=(0, 0, 0))
    for x, y in mark_points(w_sq, h_sq):
        cx, cy, r = x * ppg, y * ppg, ppg * 0.6
        d.line([(cx - r, cy), (cx + r, cy)], fill=MARK, width=max(3, ppg // 14)); d.line([(cx, cy - r), (cx, cy + r)], fill=MARK, width=max(3, ppg // 14))
        d.ellipse([cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5], outline=MARK, width=max(3, ppg // 14))
    im.save(path)
    json.dump({"w_sq": w_sq, "h_sq": h_sq, "ppg": ppg, "marks": mark_points(w_sq, h_sq)}, open(path.rsplit(".", 1)[0] + ".json", "w"))
    return im

def detect_marks(img, expect=5, tol=60):
    """Find magenta crosshair centroids in an image (the artist's draft export with the template marks left visible)."""
    a = np.asarray(img.convert("RGB")).astype(int)
    mask = (abs(a[..., 0] - 255) < tol) & (a[..., 1] < tol + 40) & (abs(a[..., 2] - 255) < tol)
    ys, xs = np.nonzero(mask)
    if len(xs) < expect: raise ValueError("registration marks not found")
    # k-means-free clustering: split by proximity with a coarse grid
    pts = np.stack([xs, ys], 1).astype(float); clusters = []
    cell = max(img.size) / 12
    for p in pts[:: max(1, len(pts) // 20000)]:
        for c in clusters:
            if np.hypot(*(c["sum"] / c["n"] - p)) < cell: c["sum"] += p; c["n"] += 1; break
        else: clusters.append({"sum": p.copy(), "n": 1})
    clusters.sort(key=lambda c: -c["n"])
    return [tuple(c["sum"] / c["n"]) for c in clusters[:expect]]

def fit_similarity(src, dst):
    """Least-squares similarity (scale, rotation, translation) mapping src px -> dst px. Returns 2x3 matrix and RMS error."""
    src, dst = np.asarray(src, float), np.asarray(dst, float)
    A = []; b = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, -y, 1, 0], [y, x, 0, 1]]; b += [u, v]
    (a, c, tx, ty), *_ = np.linalg.lstsq(np.array(A), np.array(b), rcond=None)
    M = np.array([[a, -c, tx], [c, a, ty]])
    pred = (np.c_[src, np.ones(len(src))] @ M.T)
    return M, float(np.sqrt(((pred - dst) ** 2).sum(1).mean()))

def match_marks(found, expected_px):
    """Pair detected centroids with expected mark positions by normalised position (robust to any offset/scale)."""
    f = np.asarray(found, float); e = np.asarray(expected_px, float)
    fn = (f - f.mean(0)) / (f.std(0) + 1e-9); en = (e - e.mean(0)) / (e.std(0) + 1e-9)
    order = [int(np.argmin(((fn - q) ** 2).sum(1))) for q in en]
    return f[order]

def align(art, draft, tmpl_json, out_path):
    """Warp `art` onto the canonical canvas using marks detected in `draft` (same pixel frame as art)."""
    T = json.load(open(tmpl_json)); ppg = T["ppg"]
    expected = [(x * ppg, y * ppg) for x, y in T["marks"]]
    found = match_marks(detect_marks(draft, len(expected)), expected)
    M, rms = fit_similarity(expected, found)            # canonical px -> art px (what PIL's inverse mapping wants)
    W, H = int(T["w_sq"] * ppg), int(T["h_sq"] * ppg)
    out = art.convert("RGB").transform((W, H), Image.AFFINE, tuple(M.flatten()), resample=Image.BICUBIC)
    out.save(out_path)
    scale = math.hypot(M[0, 0], M[1, 0])
    return {"rms_px": rms, "rms_squares": rms / ppg, "scale": 1 / scale, "rotation_deg": math.degrees(math.atan2(M[1, 0], M[0, 0]))}
