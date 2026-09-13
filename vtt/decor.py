"""What is actually in each room, taken from the key. Each entry draws inside its room rectangle.
Signature: f(d, x, y, w, h, seed) with coordinates in grid squares."""
import math, random
from svgkit import (Draw, table, crate, barrel, barrel_side, rack, bottles, scatter, rubble,
                    stair, carpet, coffin, pillar, shadowed)

def _r(seed): return random.Random(seed)

# ---- the Undercroft --------------------------------------------------------
def U1(d, x, y, w, h, s):                      # Collapsed Stair
    stair(d, x + w - 3.2, y + 0.4, 2.6, h - 0.8, 7)
    rubble(d, x + 0.4, y + 0.6, w - 3.6, h - 1.2, 70, s)
    for i in range(5):                          # fused picture frames
        r = _r(s + i); fx, fy = x + 0.7 + r.random() * (w - 3.8), y + 0.8 + r.random() * (h - 2)
        d.rect(fx, fy, 0.9, 0.65, "none", "#6b4a2a", 0.07, op=.85)

def U2(d, x, y, w, h, s):                      # Wine Cellar
    for i in range(3):
        rack(d, x + 0.5, y + 0.6 + i * (h - 1.2) / 3, w - 1, (h - 1.2) / 3 - 0.35, 4)
        bottles(d, x + 0.6, y + 0.6 + i * (h - 1.2) / 3, w - 1.2, (h - 1.2) / 3 - 0.35, 9, s + i)
    scatter(d, x, y, w, h, 30, "#3d5a46", 0.03, 0.08, s)      # broken glass

def U3(d, x, y, w, h, s):                      # Servants' Hall, laid for eight
    cx, cy = x + w / 2, y + h / 2
    table(d, cx - 3.4, cy - 0.9, 6.8, 1.8)
    for i in range(4):
        for sgn in (-1, 1):
            px = cx - 2.6 + i * 1.75
            d.rect(px - 0.32, cy + sgn * 1.25 - 0.32, 0.64, 0.64, "#6b543a", "#402f1e", 0.03, rx=0.08)
            d.circle(px, cy + sgn * 0.55, 0.2, "#e8e3d6", "#a89e8b", 0.02)   # plates
    d.circle(cx + 2.6, cy - 0.55, 0.2, "#d8d2c4", "#8a8172", 0.03)           # the eighth, face down
    d.rect(x + 0.6, y + 0.4, 1.6, 0.9, "#2f2a24", "#5a5346", 0.04)           # duty board

def U4(d, x, y, w, h, s):                      # Kitchen and bake oven
    d.rect(x + 0.5, y + 0.5, w - 1, 1.4, "#6f6659", "#443d33", 0.05, rx=0.1)         # range
    d.path(f"M{(x+w-3.4)*d.u} {(y+0.5)*d.u} a{1.5*d.u} {1.5*d.u} 0 0 1 {3*d.u} 0 z", "#7d5a45", "#40291c", 0.06)  # oven
    table(d, x + 1, y + h - 2.6, w - 2, 1.6)
    for i in range(6): d.circle(x + 1.6 + i * (w - 3.2) / 5, y + h - 1.8, 0.22, "#d9cdb6", "#8a8172", 0.02)
    d.circle(x + w - 1.4, y + h - 1.5, 0.55, "#c98b4a", "#7a4f26", 0.06)             # the great copper

def U5(d, x, y, w, h, s):                      # Ice Cellar
    r = _r(s)
    for i in range(5):
        for j in range(3):
            bx, by = x + 0.5 + i * (w - 1) / 5, y + 0.6 + j * (h - 1.4) / 3
            d.rect(bx, by, (w - 1) / 5 - 0.16, (h - 1.4) / 3 - 0.16, "#dce9f2", "#9dbdd2", 0.04, rx=0.05, op=.95)
            d.line(bx + 0.1, by + 0.15, bx + 0.5, by + 0.15, "#ffffff", 0.04, op=.7)
    scatter(d, x, y, w, h, 40, "#ffffff", 0.02, 0.06, s + 1, op=.5)                  # falling snow

def U6(d, x, y, w, h, s):                      # Stillroom and laundry
    for i in range(2): d.circle(x + 1 + i * 1.6, y + 1.1, 0.55, "#8d8577", "#4f483c", 0.05)   # coppers
    for i in range(3): d.line(x + 0.6, y + h - 1.6 + i * 0.45, x + w - 0.6, y + h - 1.6 + i * 0.45, "#b9ad93", 0.05, op=.8)
    rack(d, x + w - 2.2, y + 0.6, 1.6, 1.8, 3)
    d.rect(x + w / 2 - 0.5, y + h - 0.9, 1, 0.7, "#3a352c", "#6c6455", 0.05)        # floor drain

def U7(d, x, y, w, h, s):                      # Guest Descent
    carpet(d, x + 0.8, y + 0.8, w - 1.6, h - 1.6, "#6e3038", "#b9913f")
    for i in range(6):
        coffin(d, x + 0.9 + i * (w - 1.8) / 6, y + 0.8, (w - 1.8) / 6 - 0.3, 1.7)
    d.rect(x + w - 1.8, y + h - 1.5, 1.1, 0.8, "#6b543a", "#402f1e", 0.04)          # lectern

def U8(d, x, y, w, h, s):                      # Lower Studio: the green chair
    r = _r(s)
    for i in range(3):
        ex, ey = x + 1.4 + i * 2.6, y + 1.2
        d.path(f"M{ex*d.u} {(ey+1.6)*d.u} l{0.55*d.u} {-1.6*d.u} l{0.55*d.u} {1.6*d.u}", stroke="#6b4a2a", sw=0.09)
        d.rect(ex - 0.1, ey - 0.1, 1.3, 0.95, "#efe6cf", "#6b4a2a", 0.05)
    cx, cy = x + w - 3.2, y + h - 3.0
    shadowed(d, lambda sh: d.rect(cx, cy, 1.5, 1.7, "#000" if sh else "#5f8a55", None if sh else "#31492c", 0.07, rx=0.15))
    d.rect(cx + 0.2, cy + 0.25, 1.1, 0.9, "#6f9a64", op=.9)
    for dx in (0.05, 1.25): d.rect(cx + dx, cy + 0.5, 0.2, 0.5, "#8a7a52", op=.9)   # straps
    for _ in range(7):
        px, py = x + 0.6 + r.random() * (w - 1.5), y + 0.6 + r.random() * (h - 1.5)
        d.rect(px, py, 1.1, 0.8, "#d8cdb4", "#8a8172", 0.03, op=.55)                # drop cloths

def U9(d, x, y, w, h, s):                      # Varnish Room: three vats, floor gone amber
    d.rect(x + 0.4, y + h / 2, w - 0.8, h / 2 - 0.5, "#b9822f", op=.30, rx=0.2)     # the Varnish, spread thin
    for i in range(3):
        barrel(d, x + 1.4 + i * 1.9, y + 1.5, 0.72, "#a8762c")
        d.circle(x + 1.4 + i * 1.9, y + 1.5, 0.48, "#caa04a", op=.9)
    d.rect(x + w - 2.4, y + h - 2.2, 1.5, 1.1, "#6b543a", "#402f1e", 0.04)

def U10(d, x, y, w, h, s):                     # Framing Shop: benches, gilt, the empty frame
    table(d, x + 0.6, y + 0.7, w - 1.2, 1.3)
    for i in range(4): d.rect(x + 1.0 + i * 1.5, y + 0.85, 0.85, 0.6, "none", "#b8862b", 0.07)
    rack(d, x + 0.6, y + h - 2.3, w - 1.2, 1.6, 3)
    d.rect(x + w / 2 - 0.8, y + h / 2 - 0.55, 1.6, 1.1, "#4a3a2a", "#b8862b", 0.11) # the empty gilt frame

def U11(d, x, y, w, h, s):                     # Cold Passage: a burglar in the ice
    scatter(d, x, y, w, h, 50, "#dbe9f4", 0.03, 0.09, s, op=.6)
    bx, by = x + w / 2 - 0.5, y + h / 2 - 0.9
    d.rect(bx, by, 1.0, 1.8, "#cfe2ef", "#9dbdd2", 0.05, rx=0.1, op=.9)
    d.circle(bx + 0.5, by + 0.45, 0.24, "#6b6155", op=.8)
    d.rect(bx + 0.3, by + 0.75, 0.4, 0.8, "#5b5145", op=.8)

def U12(d, x, y, w, h, s):                     # Stair of Sittings: seven blackened portraits
    for i in range(7):
        t = 0.06 + i * 0.13
        for side, sx in ((0, x + 0.12), (1, x + w - 0.52)):
            d.rect(sx, y + h * t, 0.4, 0.85, "#2b2119", "#6b4a2a", 0.05)
            d.rect(sx + 0.07, y + h * t + 0.08, 0.26, 0.68, "#1b1410", op=.9)
    d.rect(x + w / 2 - 0.35, y + h * 0.52, 0.7, 0.45, "#54402a", "#2d2317", 0.04)   # the dropped brush-case

def U13(d, x, y, w, h, s):                     # Vault Door
    d.rect(x + w / 2 - 1.1, y + h - 0.7, 2.2, 0.5, "#5a5a62", "#2e2e34", 0.07)
    d.circle(x + w / 2, y + h - 0.45, 0.16, "#8d1f28")                              # the seal
    d.rect(x + w / 2 + 0.9, y + h - 1.5, 0.5, 0.7, "#efe6cf", "#8a8172", 0.03)      # the nailed notice

def U14(d, x, y, w, h, s):                     # The Vault
    cx, cy = x + w / 2, y + h / 2
    d.circle(cx, cy, min(w, h) / 2 - 0.55, "#4a3f57", op=.22)
    # hung around the wall: angle, size, colour
    paintings = [(200, 1.7, 1.15, "#3c5a44"), (250, 1.1, 0.85, "#5a4233"), (300, 0.9, 1.2, "#2f3d52"),
                 (20, 1.0, 0.8, "#4a3a2a"), (70, 0.95, 0.85, "#553244"), (120, 1.2, 0.75, "#3b3b2e"),
                 (160, 0.85, 1.0, "#2f2f3d")]
    R = min(w, h) / 2 - 1.15
    for ang, fw, fh, fill in paintings:
        a = math.radians(ang)
        px, py = cx + R * math.cos(a) - fw / 2, cy + R * math.sin(a) - fh / 2
        shadowed(d, lambda sh, p=(px, py, fw, fh, fill): d.rect(p[0], p[1], p[2], p[3], "#000" if sh else "#b8862b", None, 0, rx=0.03))
        d.rect(px + 0.09, py + 0.09, fw - 0.18, fh - 0.18, fill)
    # Portrait of B. L., seated: the empty green chair
    px, py = cx - 0.85, cy - 0.55
    d.rect(px, py, 1.7, 1.2, "#b8862b", rx=0.03)
    d.rect(px + 0.1, py + 0.1, 1.5, 1.0, "#2f3a30")
    d.rect(px + 0.62, py + 0.36, 0.48, 0.6, "#5f8a55", "#31492c", 0.04, rx=0.06)
    d.line(px + 1.28, py + 0.16, px + 1.34, py + 1.02, "#0d0f0c", 0.05)             # the slit, cut from inside
    d.rect(x + w / 2 + 1.2, y + h - 1.25, 0.75, 0.5, "#2b2119", "#8a6a2a", 0.04)    # the Ledger

def U15(d, x, y, w, h, s):                     # Strongroom
    d.rect(x + w / 2 - 0.75, y + h / 2 - 0.55, 1.5, 1.1, "#6f6659", "#3a352c", 0.07)
    d.circle(x + w / 2, y + h / 2, 0.2, "#c8b26a")
    crate(d, x + 0.6, y + 0.6, 0.9); crate(d, x + w - 1.6, y + h - 1.6, 0.9)

def U16(d, x, y, w, h, s):                     # Livia's Dressing Room
    carpet(d, x + 0.9, y + 0.9, w - 1.8, h - 1.8, "#6a4560", "#c8a24a")
    table(d, x + 0.8, y + 0.8, 2.0, 0.9, "#6b4a6a", "#3a2438")
    d.rect(x + 1.35, y + 0.15, 0.9, 0.75, "#cfe3ef", "#8aa6b6", 0.05)               # the looking glass
    d.rect(x + w - 2.4, y + 0.8, 1.7, 2.2, "#5c4330", "#2f2217", 0.05, rx=0.05)     # wardrobe
    d.line(x + w - 1.55, y + 0.9, x + w - 1.55, y + 2.9, "#2f2217", 0.03)

def U17(d, x, y, w, h, s):                     # Cheese Room and China Closet
    for i in range(4):
        for j in range(3):
            d.circle(x + 0.9 + i * 1.0, y + 0.9 + j * 1.05, 0.34, "#e0c46a", "#a08434", 0.04)
    rack(d, x + w - 1.5, y + 0.6, 1.0, h - 1.2, 4, "#7a6a52")
    for j in range(4): d.circle(x + w - 1.0, y + 1.0 + j * (h - 2) / 3, 0.16, "#f4f2ec", "#b9b2a2", 0.02)

def U18(d, x, y, w, h, s):                     # Inverted Parlour: furniture on the ceiling
    d.rect(x + 0.4, y + 0.4, w - 0.8, h - 0.8, "#4a3a52", op=.16)
    table(d, x + w / 2 - 1.0, y + h / 2 - 0.7, 2.0, 1.4, "#6a4f6d", "#3a2a3c")
    for dx, dy in ((-1.35, -0.2), (1.35, -0.2), (0, -1.25), (0, 1.25)):
        d.rect(x + w / 2 + dx - 0.28, y + h / 2 + dy - 0.28, 0.56, 0.56, "#6a4f6d", "#3a2a3c", 0.03, rx=0.08)
    for i in range(3): d.circle(x + w / 2 - 0.6 + i * 0.6, y + h / 2 - 0.1, 0.15, "#efe6cf", "#a89e8b", 0.02)
    d.rect(x + 0.7, y + 0.6, 0.8, 0.6, "#2f2a3a", "#b8862b", 0.05)                  # the bat in a bonnet

def U19(d, x, y, w, h, s):                     # Inverted Library: shelves on every surface
    for i in range(4):
        rack(d, x + 0.45, y + 0.5 + i * (h - 1) / 4, w - 0.9, (h - 1) / 4 - 0.3, 2, "#54402a")
        r = _r(s + i)
        for k in range(9):
            bx = x + 0.6 + k * (w - 1.2) / 9
            d.rect(bx, y + 0.58 + i * (h - 1) / 4, 0.13, (h - 1) / 4 - 0.45,
                   r.choice(["#7a2f2f", "#2f4a6a", "#4a5f2f", "#6a5320"]), op=.95)

def U20(d, x, y, w, h, s):                     # Inverted Model Room: Umberhall in gingerbread
    d.rect(x + 0.7, y + 0.7, w - 1.4, h - 1.4, "#c79b56", "#7a5a2c", 0.07, rx=0.05)
    r = _r(s)
    for i in range(9):                          # a tiny maze on the model
        d.line(x + 1.1 + r.random() * (w - 2.6), y + 1.0 + r.random() * (h - 2.4),
               x + 1.1 + r.random() * (w - 2.6), y + 1.0 + r.random() * (h - 2.4), "#8a6a34", 0.06, op=.8)
    d.circle(x + w - 2.1, y + 1.35, 0.28, "#a5825a", "#6b4a2a", 0.04)               # the model tower
    d.path(f"M{(x+1.5)*d.u} {(y+h-1.3)*d.u} a{0.42*d.u} {0.42*d.u} 0 1 1 {0.84*d.u} 0 z", "#8a6a34", "#5c4420", 0.04)  # bitten away

# ---- Root Cisterns ---------------------------------------------------------
def R1(d, x, y, w, h, s):
    d.circle(x + w / 2, y + h / 2, min(w, h) / 2 - 0.3, "#24506e", op=.5)
    scatter(d, x, y, w, h, 12, "#c8b26a", 0.05, 0.1, s)

def R2(d, x, y, w, h, s):                      # Great Cistern: pillared, dark water
    for i in range(3):
        for j in range(2):
            pillar(d, x + w * (0.24 + i * 0.26), y + h * (0.32 + j * 0.36))
    scatter(d, x, y, w, h, 26, "#7fb6d8", 0.04, 0.12, s, op=.35)
    d.ellipse(x + w - 1.8, y + h - 1.6, 0.85, 0.45, "#4a3a2a", "#2b2117", 0.05, op=.85, rot=-18)  # the half-sunk boat

def R3(d, x, y, w, h, s):                      # Root Gallery: roots through the ceiling
    r = _r(s)
    for i in range(11):
        rx = x + 0.5 + i * (w - 1) / 11
        d.path(f"M{rx*d.u} {y*d.u} q{0.5*d.u} {h*0.35*d.u} {-0.2*d.u} {h*0.6*d.u} q{-0.4*d.u} {h*0.3*d.u} {0.3*d.u} {h*0.4*d.u}",
               stroke="#6d4f2e", sw=r.uniform(0.07, 0.16), op=.9)
    scatter(d, x, y, w, h, 20, "#4d6b3a", 0.04, 0.1, s, op=.6)

def R4(d, x, y, w, h, s):                      # Rath Warren
    r = _r(s)
    for _ in range(9):
        d.ellipse(x + 0.6 + r.random() * (w - 1.2), y + 0.6 + r.random() * (h - 1.2), 0.45, 0.3, "#3a2a1c", "#241a10", 0.04)
    scatter(d, x, y, w, h, 40, "#5c4630", 0.05, 0.16, s + 2, op=.7)

def R5(d, x, y, w, h, s):                      # Sluice Room: two great wheels
    for cx, col in ((x + w * 0.34, "#2e2e34"), (x + w * 0.68, "#7a2b26")):
        d.circle(cx, y + h / 2, 0.62, "none", col, 0.13)
        for k in range(8):
            a = k * math.pi / 4
            d.line(cx, y + h / 2, cx + 0.62 * math.cos(a), y + h / 2 + 0.62 * math.sin(a), col, 0.07)
    d.line(x + 0.4, y + h - 0.6, x + w - 0.4, y + h - 0.6, "#5a5346", 0.09, op=.9)   # chains

def R6(d, x, y, w, h, s):                      # Grub Nursery: the Great Grub's mushroom
    cx, cy = x + w / 2, y + h / 2
    d.ellipse(cx, cy, 1.15, 0.85, "#b58fb0", "#6f4f6a", 0.06)
    d.ellipse(cx, cy - 0.15, 0.95, 0.55, "#c9a3c4", op=.9)
    r = _r(s)
    for _ in range(7):
        gx, gy = x + 0.6 + r.random() * (w - 1.2), y + 0.6 + r.random() * (h - 1.2)
        d.ellipse(gx, gy, 0.36, 0.16, "#e6dcc0", "#9a8d6a", 0.03, rot=r.randint(0, 170))

def R7(d, x, y, w, h, s): scatter(d, x, y, w, h, 18, "#7fb6d8", 0.04, 0.1, s, op=.4)
def R8(d, x, y, w, h, s): scatter(d, x, y, w, h, 18, "#7fb6d8", 0.04, 0.1, s, op=.4)

def R9(d, x, y, w, h, s):                      # Pickle Well: children's ledges
    d.circle(x + w / 2, y + h / 2, min(w, h) / 2 - 0.25, "#5d7a3a", op=.45)
    for i in range(5): d.circle(x + 0.5 + i * (w - 1) / 5, y + h - 0.6, 0.2, "#8aa04a", "#5a6a2a", 0.03)
    d.rect(x + 0.35, y + 0.35, 0.9, 0.6, "#7a5a3a", "#4a3320", 0.04)                # blankets

def R10(d, x, y, w, h, s):
    for i in range(4):
        d.path(f"M{x*d.u} {(y+0.4+i*0.5)*d.u} q{w*0.25*d.u} {-0.25*d.u} {w*0.5*d.u} 0 t{w*0.5*d.u} 0", stroke="#9fd0e8", sw=0.05, op=.7)

def R11(d, x, y, w, h, s):                     # Water House Hide: pale fungus, a survey
    scatter(d, x, y, w, h, 22, "#cfe8c4", 0.06, 0.15, s, op=.8)
    table(d, x + w / 2 - 1.0, y + h / 2 - 0.5, 2.0, 1.0, "#4a5a52", "#2a3a34")
    d.rect(x + w / 2 - 0.7, y + h / 2 - 0.35, 1.4, 0.7, "#e8e3d2", op=.9)

# ---- the Pale Road ---------------------------------------------------------
def P1(d, x, y, w, h, s):
    d.rect(x + w / 2 - 1.2, y + 0.2, 2.4, 0.35, "#3a3a42", "#20202a", 0.05)        # the iron gate
    for i in range(7): d.line(x + w / 2 - 1.1 + i * 0.36, y + 0.2, x + w / 2 - 1.1 + i * 0.36, y + 0.55, "#6a6a76", 0.04)

def P3(d, x, y, w, h, s):                      # The Lidded Rest: berths, bar, stove
    for j in range(2):
        for i in range(6):
            coffin(d, x + 0.6 + i * (w - 1.2) / 6, y + 0.5 + j * (h - 1.2) / 2, (w - 1.2) / 6 - 0.25, (h - 1.2) / 2 - 0.4)
    table(d, x + w - 2.6, y + h - 1.5, 2.0, 0.9, "#5c4430", "#31241a")
    d.circle(x + 1.1, y + h - 1.0, 0.42, "#8a3a26", "#4a1d12", 0.06)               # the stove

def P4(d, x, y, w, h, s):
    table(d, x + w / 2 - 1.1, y + h / 2 - 0.5, 2.2, 1.0, "#5c4430", "#31241a")
    d.rect(x + w / 2 - 0.6, y + h / 2 - 0.3, 1.2, 0.6, "#e8e3d2", op=.9)           # the register

def P5(d, x, y, w, h, s):                      # Post Station: pigeonholes
    for j in range(4):
        for i in range(9):
            d.rect(x + 0.45 + i * (w - 0.9) / 9, y + 0.4 + j * 0.5, (w - 0.9) / 9 - 0.08, 0.42,
                   "#5c4430" if (i + j) % 3 else "#7a5c3c", "#31241a", 0.02)
    table(d, x + w / 2 - 1.2, y + h - 1.4, 2.4, 1.0)

def P6(d, x, y, w, h, s):                      # Blood Cistern
    d.circle(x + w / 2, y + h / 2, min(w, h) / 2 - 0.4, "#7a1f22", "#3a0f12", 0.09)
    d.circle(x + w / 2, y + h / 2, min(w, h) / 2 - 0.85, "#96282b", op=.9)

def P7(d, x, y, w, h, s):                      # Pawns' Barracks
    for i in range(6):
        d.rect(x + 0.5 + i * (w - 1) / 6, y + 0.5, (w - 1) / 6 - 0.2, 1.5, "#4a4a56", "#25252e", 0.04, rx=0.08)
    d.circle(x + w - 1.2, y + h - 1.0, 0.4, "#8a3a26", "#4a1d12", 0.06)

def P8(d, x, y, w, h, s):                      # Night-Horse Stable
    for i in range(4):
        d.rect(x + 0.5 + i * (w - 1) / 4, y + 0.6, (w - 1) / 4 - 0.25, h - 1.5, "none", "#4a3a2a", 0.07)
    scatter(d, x, y, w, h, 26, "#7a6a44", 0.05, 0.12, s, op=.6)

def P9(d, x, y, w, h, s):                      # Spade Camp
    r = _r(s)
    for i in range(3):
        tx = x + 0.7 + i * (w - 1.4) / 3
        d.poly([(tx, y + 2.2), (tx + 0.75, y + 0.8), (tx + 1.5, y + 2.2)], "#7a2b26", "#40120f", 0.05)
    for _ in range(6):
        fx, fy = x + 0.5 + r.random() * (w - 1), y + h - 1.4 + r.random() * 0.9
        d.path(f"M{fx*d.u} {fy*d.u} l0 {-0.5*d.u} l{0.35*d.u} {0.14*d.u} l{-0.35*d.u} {0.16*d.u}", "#c0392b", "#6b1d14", 0.03)

def P12(d, x, y, w, h, s):                     # Shrine of the Sunless Saint
    d.rect(x + w / 2 - 0.55, y + 0.4, 1.1, 1.3, "#3a3a44", "#1e1e26", 0.06, rx=0.4)
    d.circle(x + w / 2, y + 0.95, 0.26, "#f4e3a1", op=.95)
    scatter(d, x + w / 2 - 0.8, y + 1.8, 1.6, 0.6, 10, "#d8cfa8", 0.04, 0.09, s)

def P14(d, x, y, w, h, s):                     # Mile-House: the painted door, the tally marks
    d.rect(x + w - 1.1, y + h / 2 - 0.85, 0.6, 1.7, "#8a6a3a", "#4a3520", 0.06)
    d.circle(x + w - 0.65, y + h / 2, 0.07, "#d8b45a")
    r = _r(s)
    for i in range(26):
        lx = x + 0.5 + (i % 13) * 0.16; ly = y + 0.5 + (i // 13) * 0.45
        d.line(lx, ly, lx + 0.05, ly + 0.32, "#cfc6b4", 0.03, op=.8)
    d.rect(x + 0.5, y + h - 1.3, 1.7, 0.9, "#6a5a48", "#3a3226", 0.04, rx=0.15)     # the nest of blankets

def P15(d, x, y, w, h, s):                     # Sun-Trap: six silver mirrors
    for i in range(6):
        a = i * math.pi / 3
        d.rect(x + w / 2 + 0.85 * math.cos(a) - 0.18, y + h / 2 + 0.85 * math.sin(a) - 0.18, 0.36, 0.36,
               "#cfd8dd", "#7a8590", 0.04)
    d.circle(x + w / 2, y + h / 2, 0.55, "#fff6c8", op=.5)

def P17(d, x, y, w, h, s):                     # The Merchant
    rack(d, x + 0.3, y + 0.4, w - 0.6, h - 0.8, 4, "#6a5330")
    scatter(d, x + 0.4, y + 0.5, w - 0.8, h - 1.0, 22, "#c8b26a", 0.05, 0.11, s)

def P18(d, x, y, w, h, s):                     # Tea Siding: a party just ended
    table(d, x + 0.5, y + 0.45, w - 1, h - 0.9, "#d8cfbc", "#a89e8b")
    r = _r(s)
    for i in range(6):
        d.circle(x + 1.0 + i * (w - 2) / 6, y + h / 2 - 0.15, 0.19, "#f4f2ec", "#b9b2a2", 0.02)
        d.circle(x + 1.0 + i * (w - 2) / 6, y + h / 2 - 0.15, 0.09, "#a8763a", op=.8)
    d.rect(x + w - 1.3, y + h - 0.9, 0.6, 0.6, "#8a6a4a", "#4a3520", 0.03)          # the pushed-back chair

def P19(d, x, y, w, h, s):                     # Red King's Glass
    d.rect(x + w / 2 - 0.42, y + 0.4, 0.84, h - 0.8, "#cfe3ef", "#8a1c1c", 0.11)
    d.line(x + w / 2 - 0.25, y + 0.8, x + w / 2 + 0.2, y + h - 1.0, "#ffffff", 0.05, op=.7)

# ---- the tower, vault gallery, Unfinished ----------------------------------
def T1(d, x, y, w, h, s):                      # Coach Room
    d.rect(x + w / 2 - 1.6, y + h / 2 - 0.9, 3.2, 1.8, "#4a3728", "#261c12", 0.06, rx=0.15)
    for cx in (x + w / 2 - 1.1, x + w / 2 + 1.1):
        d.circle(cx, y + h / 2 + 1.15, 0.42, "none", "#31241a", 0.09)
    d.rect(x + w - 2.2, y + 1.0, 0.75, 1.1, "#5a5346", "#2f2a22", 0.05)             # the dumbwaiter
def T2(d, x, y, w, h, s):                      # Colour Store
    for i in range(3):
        rack(d, x + 1.0, y + 1.0 + i * (h - 2) / 3, w - 2, (h - 2) / 3 - 0.4, 2, "#6b543a")
        r = _r(s + i)
        for k in range(7):
            d.circle(x + 1.4 + k * (w - 2.8) / 7, y + 1.35 + i * (h - 2) / 3, 0.2,
                     r.choice(["#2f4a8a", "#a83a2a", "#c8a227", "#e8e3d2", "#4a6a2a"]), "#3a2f22", 0.02)
def T3(d, x, y, w, h, s):                      # North-Light Studio
    for i in range(4):
        ex = x + 1.2 + i * (w - 2.4) / 4
        d.path(f"M{ex*d.u} {(y+h-1.6)*d.u} l{0.5*d.u} {-1.7*d.u} l{0.5*d.u} {1.7*d.u}", stroke="#6b4a2a", sw=0.09)
        d.rect(ex - 0.15, y + h - 3.4, 1.3, 1.0, "#efe6cf", "#6b4a2a", 0.05)
    d.rect(x + w / 2 - 1.0, y + 0.5, 2.0, 0.8, "#d8cfbc", "#8a8172", 0.04)          # the sill and sketchbook
def T5(d, x, y, w, h, s):                      # Camera Obscura
    d.circle(x + w / 2, y + h / 2, min(w, h) / 2 - 1.1, "#efe8d8", "#b9b2a2", 0.07)
    d.circle(x + w / 2, y + h / 2, 0.3, "#9fd0e8", "#5a7f95", 0.05)
def T7(d, x, y, w, h, s):                      # Crow Parapet
    d.circle(x + w / 2, y + h / 2, min(w, h) / 2 - 0.9, "#6f7a86", op=.35)
    d.circle(x + w / 2, y + h / 2, 0.22, "#2f3640")
def X6(d, x, y, w, h, s):                      # The Studio That Was: still in colour
    T3(d, x, y, w, h, s)
    d.rect(x + w - 2.4, y + h - 2.2, 1.5, 1.7, "#5f8a55", "#31492c", 0.07, rx=0.15)
    d.circle(x + 1.1, y + 0.9, 0.35, "#e8e3d2", "#8a8172", 0.04)                    # the clock

# ---- Oswin's Venue ---------------------------------------------------------
def O1(d, x, y, w, h, s):                      # The Portico: canvas flats, the TOMORROW board
    for i in range(4):
        d.rect(x + 1.0 + i * (w - 2) / 4, y + 0.5, 0.55, h - 1.0, "#d8cdb4", "#8a7f66", 0.05)   # columns
    d.rect(x + w / 2 - 0.9, y + h - 2.2, 1.8, 1.2, "#e8e2d2", "#6b5a3a", 0.06)                  # the easel board
    d.line(x + w / 2 - 0.6, y + h - 1.0, x + w / 2 + 0.6, y + h - 0.2, "#6b5a3a", 0.05)
    for cx in (x + 1.6, x + w - 1.6): d.circle(cx, y + h - 1.2, 0.3, "#4a3f36", "#241c16", 0.04)  # footmen

def O2(d, x, y, w, h, s):                      # The Hall: a table for forty
    cx = x + w / 2
    table(d, cx - 1.6, y + 1.2, 3.2, h - 2.6, "#5c4028", "#2f2015")
    r = _r(s)
    for i in range(14):
        py = y + 1.7 + i * (h - 3.6) / 13
        for sgn in (-1, 1):
            d.rect(cx + sgn * 2.2 - 0.3, py - 0.3, 0.6, 0.6, "#6b4a2a", "#38240f", 0.03, rx=0.08)
            d.circle(cx + sgn * 1.0, py, 0.2, "#efe8d8", "#b9b2a2", 0.02)
    d.rect(cx - 6.5, y + h - 3.2, 2.6, 2.4, "#4a3a2a", "#241a10", 0.06)                          # the witness box
    for i in range(3): d.line(cx - 6.2 + i * 0.8, y + h - 3.2, cx - 6.2 + i * 0.8, y + h - 0.8, "#241a10", 0.04)

def O3(d, x, y, w, h, s):                      # The High Table: the throne and the empty chair
    carpet(d, x + 1, y + 1, w - 2, h - 2, "#5e2630", "#c8a24a")
    cx = x + w / 2
    table(d, cx - 4.0, y + 2.2, 8.0, 1.5, "#6b4a2a", "#38240f")
    d.rect(cx - 0.75, y + 0.6, 1.5, 1.7, "#7a2b3a", "#c8a24a", 0.07, rx=0.2)                     # throne
    d.rect(cx + 2.6, y + 0.9, 1.1, 1.2, "#b9ae94", "#6b5a3a", 0.06, rx=0.1)                      # the chair never sat in
    d.rect(cx + 2.85, y + 2.45, 0.6, 0.35, "#f4f0e2", "#a89e8b", 0.02)                           # the blank place card

def O4(d, x, y, w, h, s):                      # Green Room: mirrors, costumes, the masks
    for i in range(3):
        d.rect(x + 0.6 + i * 1.5, y + 0.5, 1.1, 1.5, "#cfe3ef", "#8aa6b6", 0.06)                 # looking glasses
    rack(d, x + w - 2.4, y + 1.0, 1.6, h - 2.2, 4, "#5c4430")
    r = _r(s)
    for i in range(4):
        d.circle(x + 1.2 + i * 1.3, y + h - 1.3, 0.32,
                 "#efe8d8" if i == 3 else "#b9ae94", "#6b5a3a", 0.04)                            # masks; the clean one last

def O5(d, x, y, w, h, s):                      # Casting Office: the desk, the ledger, the Script
    table(d, x + 1.0, y + 1.2, w - 3.4, 1.8, "#4a3626", "#241a10")
    d.rect(x + 1.6, y + 1.6, 1.2, 1.0, "#efe8d8", "#a89e8b", 0.03)                               # the ledger
    d.poly([(x + w - 2.6, y + h - 2.6), (x + w - 1.0, y + h - 2.6), (x + w - 1.3, y + h - 1.2), (x + w - 2.3, y + h - 1.2)],
           "#6b4a2a", "#2f2015", 0.05)                                                            # the lectern
    d.rect(x + w - 2.4, y + h - 2.9, 1.4, 0.9, "#f4f0e2", "#8a6a2a", 0.05)                        # the Script

def O6(d, x, y, w, h, s):                      # Property Store: flats, stacked doors, the Lodger's furniture
    for i in range(5): d.line(x + 0.7 + i * 0.35, y + 0.6, x + 0.7 + i * 0.35, y + h - 0.6, "#7a6244", 0.12)
    for i in range(4): d.rect(x + 3.0 + i * 0.42, y + 1.0, 0.34, 2.6, "#5c4430", "#2f2015", 0.03)
    d.rect(x + w - 3.4, y + h - 3.0, 1.5, 1.4, "#6a4f3a", "#31241a", 0.05, rx=0.15)               # the good chair
    d.circle(x + w - 1.5, y + h - 2.2, 0.35, "#c9c2b2", "#7a7466", 0.04)                          # the kettle
    d.circle(x + w - 1.6, y + h - 1.0, 0.22, "#8aa0b0", "#4a5a66", 0.03)                          # the cat's dish

def O7(d, x, y, w, h, s):                      # Eleven warm doors
    for i in range(11):
        dx = x + 0.6 + i * (w - 1.2) / 11
        d.rect(dx, y + h / 2 - 1.1, (w - 1.2) / 11 - 0.12, 2.2, "#6d4a2a", "#2f2015", 0.05, rx=0.05)
        d.circle(dx + 0.16, y + h / 2, 0.07, "#d8b45a")

def O8(d, x, y, w, h, s):                      # Trap Room: winches, sandbags, the lift
    for i in range(3):
        d.circle(x + 0.9, y + 1.2 + i * 1.6, 0.42, "#4a4a52", "#22222a", 0.05)                    # winches
        d.ellipse(x + w - 1.2, y + 1.4 + i * 1.7, 0.42, 0.6, "#7a6a4a", "#3a3220", 0.04)          # sandbags
    d.rect(x + w / 2 - 1.0, y + h - 2.4, 2.0, 1.8, "#5a5346", "#2a251c", 0.06)                    # the lift
    d.rect(x + 0.5, y + h - 1.2, 1.6, 0.8, "#3a352c", "#6c6455", 0.04)                            # the foreman's board

DECOR = {k: v for k, v in list(globals().items()) if len(k) in (2, 3) and k[0] in "URPTXO" and callable(v)}

# ---- Oswin's Venue ---------------------------------------------------------
def O1(d, x, y, w, h, s):                      # The Portico: painted canvas flats, a board on an easel
    for i in range(5):
        cx = x + 1.1 + i * (w - 2.2) / 4
        d.rect(cx - 0.35, y + 0.4, 0.7, h - 0.8, "#d9cdb0", "#8a7d5e", 0.05)      # columns, painted
        d.line(cx, y + 0.5, cx, y + h - 0.5, "#b6a983", 0.05, op=.8)
    d.rect(x + w / 2 - 0.7, y + h - 1.5, 1.4, 1.0, "#2f2a22", "#b8862b", 0.06)    # the board on its easel
    d.path(f"M{(x+w/2-0.5)*d.u} {(y+h-0.5)*d.u} l{0.5*d.u} {-0.5*d.u} l{0.5*d.u} {0.5*d.u}", stroke="#6b4a2a", sw=0.06)

def O2(d, x, y, w, h, s):                      # The Hall: a table for forty, a throne, a witness box
    cx = x + w / 2
    table(d, cx - 1.4, y + 1.2, 2.8, h - 3.6, "#6a4a2c", "#3a2818")
    r = _r(s)
    for i in range(14):                         # covers laid down both sides
        ty = y + 1.8 + i * (h - 4.8) / 13
        for sgn in (-1, 1):
            d.rect(cx + sgn * 1.9 - 0.3, ty - 0.3, 0.6, 0.6, "#5c4430", "#31241a", 0.03, rx=0.08)
            d.circle(cx + sgn * 1.05, ty, 0.19, "#f2efe6", "#b9b2a2", 0.02)
            d.circle(cx + sgn * 1.05, ty, 0.07, "#8a2f2f", op=.75)
    for i in range(6):                          # candelabra down the centre
        d.circle(cx, y + 2.4 + i * (h - 5.6) / 5, 0.22, "#e8c96a", "#8a6a2a", 0.04)
    d.rect(x + 0.6, y + h - 2.4, 1.6, 1.8, "#4a3a2a", "#241a10", 0.05)            # the witness box
    for i in range(4): d.line(x + 0.8 + i * 0.4, y + h - 2.3, x + 0.8 + i * 0.4, y + h - 0.8, "#6b543a", 0.04)

def O3(d, x, y, w, h, s):                      # The High Table: the dais and the throne
    d.rect(x + 0.5, y + 0.5, w - 1, h - 1, "#5a2b33", "#c8a24a", 0.07, op=.9)     # the dais carpet
    cx = x + w / 2
    table(d, cx - 3.2, y + h - 2.4, 6.4, 1.3, "#6a4a2c", "#3a2818")
    shadowed(d, lambda sh: d.rect(cx - 0.75, y + 1.0, 1.5, 1.9, "#000" if sh else "#7a2f3a",
                                  None if sh else "#c8a24a", 0.07, rx=0.12))       # the throne
    d.rect(cx - 0.5, y + 1.25, 1.0, 1.1, "#8f3b46", op=.9)
    for i in range(7): d.circle(cx - 2.8 + i * 0.95, y + h - 1.75, 0.2, "#f2efe6", "#b9b2a2", 0.02)

def O4(d, x, y, w, h, s):                      # The Green Room: mirrors, a costume rail
    carpet(d, x + 0.7, y + 0.7, w - 1.4, h - 1.4, "#2f4a3a", "#c8a24a")
    for i in range(3):                          # dressing mirrors with their lamps
        mx = x + 1.4 + i * (w - 2.8) / 2
        d.rect(mx - 0.55, y + 0.5, 1.1, 0.35, "#cfe3ef", "#8aa6b6", 0.05)
        for k in range(3): d.circle(mx - 0.4 + k * 0.4, y + 0.35, 0.09, "#f4e3a1")
    d.line(x + 0.9, y + h - 1.6, x + w - 0.9, y + h - 1.6, "#6b6558", 0.07)        # the costume rail
    r = _r(s)
    for i in range(9):
        hx = x + 1.1 + i * (w - 2.2) / 8
        d.rect(hx - 0.16, y + h - 1.55, 0.32, 0.9, r.choice(["#6a2f3a", "#2f4a6a", "#4a5f2f", "#6a5320", "#5a3550"]), op=.95)

def O5(d, x, y, w, h, s):                      # The Casting Office: files of people who don't know
    table(d, x + w / 2 - 1.3, y + h / 2 - 0.8, 2.6, 1.6, "#5c4430", "#31241a")
    d.rect(x + w / 2 - 0.9, y + h / 2 - 0.5, 1.8, 1.0, "#efe8d6", "#a89e8b", 0.03)
    for i in range(3):
        rack(d, x + 0.7, y + 0.6 + i * 0.9, w - 1.4, 0.7, 1, "#6b543a")
        for k in range(11):
            d.rect(x + 0.9 + k * (w - 1.8) / 11, y + 0.68 + i * 0.9, 0.16, 0.55, "#e2dcc8", "#a89e8b", 0.02)

def O6(d, x, y, w, h, s):                      # The Property Store: flats, and doors not yet hung
    r = _r(s)
    for i in range(6):                          # scenery flats stacked against the wall
        d.rect(x + 0.6 + i * 0.42, y + 0.6, 0.3, h - 1.2, "#b9a884", "#6f6247", 0.03, op=.95)
    for i in range(5):                          # the stack of doors that lead nowhere
        dx_, dy_ = x + w - 3.6 + r.uniform(-0.1, 0.1), y + 1.4 + i * 1.3
        d.rect(dx_, dy_, 2.6, 1.0, "#6b4a2a", "#3a2818", 0.05, rx=0.04)
        d.circle(dx_ + 2.3, dy_ + 0.5, 0.08, "#d8b45a")
    crate(d, x + 0.8, y + h - 1.6, 1.0); crate(d, x + 2.1, y + h - 1.5, 0.9)

def O7(d, x, y, w, h, s):                      # The Exits You Didn't Choose
    for i in range(7):                          # doors down both walls, none of them where you left them
        dy_ = y + 0.6 + i * (h - 1.2) / 7
        for sx, sgn in ((x + 0.12, 1), (x + w - 0.52, 1)):
            d.rect(sx, dy_, 0.4, (h - 1.2) / 7 - 0.25, "#6b4a2a", "#3a2818", 0.05)
    d.line(x + w / 2, y + 0.4, x + w / 2, y + h - 0.4, "#8a7d5e", 0.05, op=.5, dash="6 5")

def O8(d, x, y, w, h, s):                      # The Trap Room, under the stage
    for i in range(3):                          # counterweights and their ropes
        cx = x + 0.9 + i * (w - 1.8) / 2
        d.rect(cx - 0.22, y + 0.6, 0.44, 1.5, "#4a4a52", "#23232a", 0.04)
        d.line(cx, y + 2.1, cx, y + h - 0.6, "#8a7d5e", 0.04, op=.8)
    d.rect(x + 0.5, y + h - 1.6, w - 1, 0.9, "#3a3026", "#1f1912", 0.05)           # the trap itself
    scatter(d, x, y, w, h, 14, "#6b6558", 0.04, 0.1, s, op=.6)

DECOR.update({k: v for k, v in list(globals().items()) if len(k) == 2 and k[0] == "O" and callable(v)})
