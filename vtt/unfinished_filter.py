"""Per-room 'unfinished painting' treatment for the Unfinished scene (applied to Dungeon Alchemist renders or placeholders).
Memory-lean: whole-image work is float32; each room's style is computed only inside its own bounding box."""
import numpy as np
from PIL import Image, ImageFilter
import unfinished_layout as X

F = np.float32
PAPER = np.array([232, 224, 204], F); INK = np.array([38, 32, 27], F)

def _edges(g):
    gx = np.zeros_like(g); gy = np.zeros_like(g)
    gx[:, 1:-1] = g[:, 2:] - g[:, :-2]; gy[1:-1, :] = g[2:, :] - g[:-2, :]
    e = np.hypot(gx, gy); return np.clip(e / (np.percentile(e[::4, ::4], 99) + 1e-6), 0, 1).astype(F)

def _ramp(t, dark, light):
    return np.asarray(dark, F) + (np.asarray(light, F) - np.asarray(dark, F)) * t[..., None]

def _style(style, a, g, P):
    if style == "underpainting": return _ramp(g, (70, 44, 26), (214, 184, 140))
    if style == "grisaille":     return _ramp(g, (52, 52, 56), (232, 232, 230))
    if style == "gesso":         return _ramp(g, (212, 208, 198), (250, 248, 242))
    if style == "linen":
        h, w = g.shape
        weave = (np.sin(np.arange(w, dtype=F) * 1.9)[None, :] * np.sin(np.arange(h, dtype=F) * 1.9)[:, None] * 7)[..., None]
        return _ramp(g, (150, 130, 96), (214, 198, 164)) + weave
    if style == "pentimento":
        pent = 0.5 * _ramp(g, (52, 52, 56), (232, 232, 230)) + 0.5 * _ramp(g, (70, 44, 26), (214, 184, 140))
        return 0.72 * pent + 0.28 * np.roll(pent, int(1.5 * P), axis=1)
    if style == "battle": return a * 0.85 + _ramp(g, (60, 40, 30), (220, 200, 170)) * 0.15
    return a                                                  # "colour": the Studio That Was stays painted

def treat(level, img, placeholder=False):
    a = np.asarray(img.convert("RGB"), dtype=F); H, W, _ = a.shape
    g = a.mean(2) / 255.0; e = _edges(g)
    out = PAPER + (g[..., None] - 0.5) * 60                  # charcoal on paper everywhere by default
    out = out * (1 - 0.75 * e[..., None]) + INK * (0.75 * e[..., None])
    M, P = X.MARGIN, X.PPG; pad = int(P * 1.2)
    for aid, _, x, y, w, h, style in X.ROOMS:
        x0, y0 = max(0, int((x + M) * P) - pad), max(0, int((y + M) * P) - pad)
        x1, y1 = min(W, int((x + w + M) * P) + pad), min(H, int((y + h + M) * P) + pad)
        m = Image.new("L", (x1 - x0, y1 - y0), 0)
        m.paste(255, (int((x + M) * P) - x0, int((y + M) * P) - y0, int((x + w + M) * P) - x0, int((y + h + M) * P) - y0))
        m = (np.asarray(m.filter(ImageFilter.GaussianBlur(P * 0.35)), dtype=F) / 255.0)[..., None]
        s = _style(style, a[y0:y1, x0:x1], g[y0:y1, x0:x1], P)
        if style != "colour":
            ee = e[y0:y1, x0:x1, None]; s = s * (1 - 0.55 * ee) + INK * (0.55 * ee)
        out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + s * m
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
