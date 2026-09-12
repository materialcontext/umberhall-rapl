"""Ingest Dungeon Alchemist Foundry exports into the canonical frame.

Each chunk export (folder da_exports/<chunk_id>/ holding <name>.json + <name>.webp|png|jpg) is registered by
matching its walls to the canonical walls of that chunk region (chamfer search + trimmed least squares for
scale + translation), then its image is warped onto the level canvas and its walls/doors/lights are mapped
into frame squares. Walls in chunk overlaps are kept only from the chunk whose core owns their midpoint."""
import glob, json, math, os
import numpy as np
from scipy.spatial import cKDTree
from PIL import Image

def sample_segments(segs, step=0.25):
    pts = []
    for (x0, y0), (x1, y1) in segs:
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        t = np.linspace(0, 1, n + 1)
        pts.append(np.c_[x0 + (x1 - x0) * t, y0 + (y1 - y0) * t])
    return np.vstack(pts) if pts else np.zeros((0, 2))

def floor_exports(folder):
    """All floor json files in a Dungeon Alchemist export folder, in floor order (Name-_00.json, Name-_01.json, ...)."""
    import re
    js = glob.glob(os.path.join(folder, "*.json"))
    key = lambda p: int(m.group(1)) if (m := re.search(r"-_(\d+)\.json$", p)) else -1
    return sorted(js, key=key)

def load_export(folder, json_path=None):
    js = [json_path] if json_path else sorted(glob.glob(os.path.join(folder, "*.json")))
    if not js: raise FileNotFoundError(f"no DA .json in {folder}")
    data = json.load(open(js[0])); stem = js[0][:-5]
    img = next((stem + e for e in (".webp", ".png", ".jpg", ".jpeg") if os.path.exists(stem + e)), None)
    return data, img

def register(da_walls_sq, canon_walls, guess=(0.0, 0.0), search=12.0, scales=np.linspace(0.95, 1.05, 11)):
    """Find s, tx, ty with  canon ≈ s * da + t  (squares). Returns (s, tx, ty, rms, inlier_fraction)."""
    A = sample_segments(da_walls_sq); B = sample_segments(canon_walls)
    tree = cKDTree(B)
    sub = A[:: max(1, len(A) // 1500)]
    best = None
    for s in scales:
        c = sub * s
        for tx in np.arange(guess[0] - search, guess[0] + search + 1e-9, 0.5):
            for ty in np.arange(guess[1] - search, guess[1] + search + 1e-9, 0.5):
                d, _ = tree.query(c + (tx, ty), distance_upper_bound=2.0)
                score = np.mean(np.minimum(d, 2.0))
                if best is None or score < best[0]: best = (score, s, tx, ty)
    _, s, tx, ty = best
    for _ in range(30):                     # trimmed ICP refinement
        P = A * s + (tx, ty); d, idx = tree.query(P)
        keep = d < max(0.35, np.percentile(d, 70))
        X, Y = A[keep], B[idx[keep]]
        M = np.zeros((2 * len(X), 3)); b = np.zeros(2 * len(X))
        M[0::2, 0] = X[:, 0]; M[0::2, 1] = 1; M[1::2, 0] = X[:, 1]; M[1::2, 2] = 1
        b[0::2] = Y[:, 0]; b[1::2] = Y[:, 1]
        (s, tx, ty), *_ = np.linalg.lstsq(M, b, rcond=None)
    d, _ = tree.query(A * s + (tx, ty))
    return float(s), float(tx), float(ty), float(np.sqrt(np.mean(np.minimum(d, 1.0) ** 2))), float(np.mean(d < 0.35))

def ingest_chunk(folder, chunk, canon_walls, json_path=None, fixed=None):
    """Returns a dict with transform, walls/doors/lights in frame squares, and the chunk image warped to frame squares.
    fixed=(s, tx, ty) reuses a transform (e.g. from the ground floor of a multi-floor export)."""
    cid, x0, y0, x1, y1 = chunk
    data, img = load_export(folder, json_path)
    g = float(data["grid"])
    da = [(((w["c"][0] / g), (w["c"][1] / g)), ((w["c"][2] / g), (w["c"][3] / g)), w) for w in data.get("walls", [])]
    local = [((a[0] - x0, a[1] - y0), (b[0] - x0, b[1] - y0)) for a, b in canon_walls
             if x0 - 1 <= (a[0] + b[0]) / 2 <= x1 + 1 and y0 - 1 <= (a[1] + b[1]) / 2 <= y1 + 1]
    s, tx, ty, rms, inl = fixed + (0.0, 1.0) if fixed else register([(a, b) for a, b, _ in da], local)
    tf = lambda p: (p[0] * s + tx + x0, p[1] * s + ty + y0)           # DA squares -> frame squares
    walls = [(tf(a), tf(b), w) for a, b, w in da]
    lights = [dict(l, fx=tf((l["x"] / g, l["y"] / g))[0], fy=tf((l["x"] / g, l["y"] / g))[1], frange=s / g) for l in data.get("lights", [])]
    return {"id": cid, "scale": s, "tx": tx, "ty": ty, "rms": rms, "inliers": inl, "walls": walls, "lights": lights,
            "image": img, "da_grid": g, "tf": (s, tx + x0, ty + y0)}

def composite(level_canvas, results, chunks, ppg, margin):
    """Warp every chunk image onto the level canvas (frame squares * ppg, plus margin), feathering overlaps."""
    W, H = level_canvas.size
    acc = np.zeros((H, W, 3)); wsum = np.zeros((H, W, 1))
    for r, ch in zip(results, chunks):
        if not r["image"]: continue
        src = Image.open(r["image"]).convert("RGB"); g = r["da_grid"]; s, ox, oy = r["tf"]
        # canvas px -> DA px:  frame = s*da_sq + o ; canvas = (frame+margin)*ppg ; da_px = da_sq*g
        a = g / (s * ppg); b = -g * (ox + margin) / s; c = -g * (oy + margin) / s
        warped = src.transform((W, H), Image.AFFINE, (a, 0, b, 0, a, c), resample=Image.BICUBIC)
        _, x0, y0, x1, y1 = ch
        mask = np.zeros((H, W, 1))
        X0, Y0, X1, Y1 = [int(round((v + margin) * ppg)) for v in (x0, y0, x1, y1)]
        mask[max(0, Y0):min(H, Y1), max(0, X0):min(W, X1)] = 1.0
        feather = 4 * ppg                     # soften over the 4-square overlap
        ys, xs = np.mgrid[0:H, 0:W]
        edge = np.minimum.reduce([xs - X0, X1 - xs, ys - Y0, Y1 - ys]).astype(float)
        mask[..., 0] *= np.clip(edge / feather, 0.05, 1.0)
        acc += np.asarray(warped, float) * mask; wsum += mask
    base = np.asarray(level_canvas, float)
    out = np.where(wsum > 0, acc / np.maximum(wsum, 1e-9), base)
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))

def dedupe(results, chunks):
    """Keep each wall from the chunk whose core (chunk minus half the overlap) contains its midpoint."""
    keep = []
    for r, (cid, x0, y0, x1, y1) in zip(results, chunks):
        for a, b, w in r["walls"]:
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            owners = [c for c in chunks if c[1] + 2 <= mx <= c[3] - 2 and c[2] + 2 <= my <= c[4] - 2] or \
                     [min(chunks, key=lambda c: abs((c[1] + c[3]) / 2 - mx) + abs((c[2] + c[4]) / 2 - my))]
            if owners[0][0] == cid: keep.append((a, b, w))
    return keep
