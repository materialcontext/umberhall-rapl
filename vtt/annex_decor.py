"""Furniture and palettes for the two annex scenes."""
import decor, render_levels as RL
from svgkit import table, crate, barrel, coffin, carpet, scatter, stair

def TENT_MAIN(d, x, y, w, h, s):
    cx, cy = x + w / 2, y + h / 2
    carpet(d, x + 0.6, y + 0.6, w - 1.2, h - 1.2, "#5a3a4a", "#c8a24a")
    d.ellipse(cx, cy, 3.2, 2.0, "#2f5a3f", "#1d3a28", 0.07)
    for i in range(13):
        d.rect(cx - 2.8 + i * 0.45, cy - 1.4, 0.34, 0.5, "#e8e3d2", "#8a8172", 0.02)
    for a in (-1, 1):
        for i in range(3):
            d.rect(cx + a * 3.9 - 0.3, cy - 1.2 + i * 1.2, 0.6, 0.6, "#5c4430", "#31241a", 0.03, rx=0.08)
    scatter(d, cx - 2, cy + 0.6, 4, 1, 18, "#e8c96a", 0.06, 0.13, s)

def TENT_BACK(d, x, y, w, h, s):
    crate(d, x + 0.7, y + 0.7, 1.0); crate(d, x + 2.0, y + 0.8, 0.9)
    barrel(d, x + w - 1.4, y + 1.0, 0.55)
    table(d, x + w / 2 - 1.2, y + h - 1.6, 2.4, 1.0, "#5c4430", "#31241a")

def CRYPT_VAULT(d, x, y, w, h, s):
    for i in range(3):
        for j in range(2):
            coffin(d, x + 1.0 + i * 4.2, y + 1.2 + j * 3.4, 3.0, 2.2)
    d.rect(x + w / 2 - 1.6, y + h - 2.0, 3.2, 1.2, "#cfc6b4", "#8a8172", 0.05)
    scatter(d, x, y, w, h, 20, "#6b6558", 0.04, 0.1, s, op=.5)

def CRYPT_STAIR(d, x, y, w, h, s):
    stair(d, x + 0.4, y + 0.4, w - 0.8, h - 0.8, 10)

def install():
    decor.DECOR.update({k: v for k, v in globals().items() if k.isupper() and callable(v)})
    RL.STYLE["tent"] = dict(rock="#1b1714", rockd="#120f0d", rockl="#2a231c", floor="#b9a07e", line="#8e7858",
                            pat="planks", wall="#8a7452", walld="#4e4030", tint="#2a1f16")
    RL.STYLE["crypt"] = dict(rock="#1d1b22", rockd="#131118", rockl="#2b2833", floor="#b0aaa0", line="#8a8478",
                             pat="flagstone", wall="#847c70", walld="#4a443c", tint="#241f22")
    RL.ROOM_FLOOR.update({"TENT_MAIN": "planks", "CRYPT_VAULT": "marble"})
