"""What is on each bank, and the palette of a drained meadow.

The Nine Banks is painted the opposite way round from every other scene in this module: the background is
water, the floor is turf, and the walls are living hedge. Everything a mundane traveller ever dropped in this
square is somewhere in here, because water sorts things and nobody has ever sorted the water.
"""
import math, random
import decor, render_levels as RL
import banks_layout as BL
from svgkit import (crate, barrel, barrel_side, rack, bottles, scatter, rubble, stair, table,
                    shadowed, shade)

def _r(s): return random.Random(s)

# ---------------------------------------------------------------- small things that recur
def willow_stool(d, cx, cy, r=0.55, seed=1):
    """A cut osier stool: a knuckle of old willow with this year's rods coming out of it."""
    rnd = _r(seed)
    shadowed(d, lambda sh: d.circle(cx, cy, r, "#000" if sh else "#5b4a2e", None if sh else "#33280f", 0.05))
    for i in range(9):
        a = rnd.uniform(0, 6.283)
        d.line(cx, cy, cx + math.cos(a) * r * 2.1, cy + math.sin(a) * r * 2.1, "#9a7f3e", 0.045,
               op=rnd.uniform(.5, .9))

def alder(d, cx, cy, r=0.8, seed=1):
    rnd = _r(seed)
    shadowed(d, lambda sh: d.circle(cx, cy, r, "#000" if sh else "#33502f", None if sh else "#1d3220", 0.05), off=0.14)
    for _ in range(7):
        d.circle(cx + rnd.uniform(-r, r) * .7, cy + rnd.uniform(-r, r) * .7, r * rnd.uniform(.22, .4),
                 shade("#3d6236", rnd.randint(-14, 18)), op=.85)

def post(d, cx, cy, h=0.5, fill="#6b5433"):
    d.rect(cx - 0.11, cy - h / 2, 0.22, h, fill, "#2f2415", 0.03, rx=0.05)

def plank_bridge(d, x, y, w, h, n=7, fill="#8a7046"):
    d.rect(x, y, w, h, fill, "#4a3a22", 0.05)
    for i in range(1, n): d.line(x + w * i / n, y, x + w * i / n, y + h, "#4a3a22", 0.035, op=.8)
    for sy in (y, y + h): d.line(x, sy, x + w, sy, "#3a2d1a", 0.05, op=.9)

def board(d, cx, cy, w=1.6, h=1.0, fill="#cfc2a2", text=None):
    """A painted board on two posts: tolls, orders, water marks."""
    post(d, cx - w / 2 + 0.15, cy + h / 2 + 0.3, 0.7)
    post(d, cx + w / 2 - 0.15, cy + h / 2 + 0.3, 0.7)
    shadowed(d, lambda sh: d.rect(cx - w / 2, cy - h / 2, w, h, "#000" if sh else fill,
                                  None if sh else "#6b5a3a", 0.05, rx=0.04))
    for i in range(3):
        d.line(cx - w / 2 + 0.15, cy - h / 2 + 0.22 + i * (h - 0.44) / 2, cx + w / 2 - 0.15,
               cy - h / 2 + 0.22 + i * (h - 0.44) / 2, "#5e5038", 0.04, op=.7)

def kit(d, cx, cy, fill="#5d6b4a"):
    """A soldier's pack, roll on top."""
    shadowed(d, lambda sh: d.rect(cx - 0.45, cy - 0.35, 0.9, 0.7, "#000" if sh else fill,
                                  None if sh else "#343d26", 0.04, rx=0.1))
    d.rect(cx - 0.5, cy - 0.5, 1.0, 0.26, "#6d7a56", "#343d26", 0.03, rx=0.12)

def bottle_basket(d, cx, cy):
    d.ellipse(cx, cy, 0.85, 0.6, "#8a7044", "#4e3d22", 0.05)
    for i in range(6):
        a = i * 1.047
        d.circle(cx + math.cos(a) * 0.42, cy + math.sin(a) * 0.28, 0.14, "#2d4a36", "#16281d", 0.025)

def hurdle_stack(d, x, y, w, h, n=6):
    for i in range(n):
        d.rect(x, y + i * h / n * 0.8, w, h / n * 0.6, shade("#9a7f3e", -i * 4), "#4e3d22", 0.03, rx=0.03)

# ---------------------------------------------------------------- the nineteen banks
def W1(d, x, y, w, h, s):                       # The Carriage Stile
    plank_bridge(d, x + w - 1.2, y + 0.4, 1.0, h - 0.8, 5)         # the stile itself
    for i in range(4): post(d, x + 0.6 + i * 0.7, y + 0.5, 0.8)
    board(d, x + w / 2, y + h - 0.9, 1.5, 0.85, "#cfc2a2")          # Mrs Brady's toll board
    d.line(x + 0.2, y + h - 0.2, x + w - 0.2, y + h - 0.1, "#6a5c40", 0.08, op=.5, dash="10 7")
    for i in range(2):                                              # carriage ruts, the right gauge
        d.line(x, y + 0.9 + i * 1.2, x + w, y + 0.95 + i * 1.2, "#6b5a3e", 0.1, op=.55)
    d.rect(x + w - 2.0, y + 0.2, 0.32, 0.22, "#d8c47a", "#8a7430", 0.03)   # a faro marker, nailed up

def W2(d, x, y, w, h, s):                       # The Gauge House
    d.rect(x + 0.4, y + 0.4, w - 2.2, h - 0.8, "#9a8a6c", "#4e4330", 0.06, rx=0.08)      # the hut
    d.line(x + 0.4, y + h / 2, x + w - 1.8, y + h / 2, "#4e4330", 0.05, op=.7)
    table(d, x + 0.9, y + 0.9, 1.4, 0.8)
    for i in range(3):                                              # the ledgers, fifty-one years of them
        d.rect(x + 1.0 + i * 0.4, y + h - 1.5, 0.3, 0.8, "#6b4a2a", "#36240f", 0.03, rx=0.03)
    # the gauge board, in the water, painted in feet
    gx = x + w - 1.0
    post(d, gx, y + h / 2, h - 1.0)
    for i in range(9):
        d.line(gx - 0.3, y + 0.8 + i * (h - 1.6) / 8, gx + 0.3, y + 0.8 + i * (h - 1.6) / 8,
               "#e8e0cc" if i % 2 else "#2a2218", 0.06)
    d.rect(x + 0.5, y + h - 0.75, 0.6, 0.4, "#e4dcc4", "#8a8068", 0.03)   # the Bradshaw's page, pinned up

def W3(d, x, y, w, h, s):                       # The Hay Bank
    rnd = _r(s)
    for i in range(3):                                              # haycocks, three years of them, sunk
        d.ellipse(x + 1.6 + i * (w - 3.2) / 2, y + h / 2 + rnd.uniform(-1, 1), 1.1, 0.8, "#a08b4e", "#6a5a2a", 0.05)
    for i in range(7): post(d, x + 1.0 + i * (w - 2) / 6, y + 0.5, 0.6)   # the hurdle line
    d.line(x + 0.6, y + h - 0.6, x + w - 0.6, y + h - 0.6, "#6b5a3e", 0.1, op=.45, dash="14 9")
    # Lord Bullin's survey: a chain, and pegs with tape
    d.line(x + 2.0, y + 1.0, x + w - 2.0, y + 1.3, "#8a8a92", 0.05, op=.85, dash="4 3")
    for i in range(4):
        px = x + 2.0 + i * (w - 4) / 3
        post(d, px, y + 1.15, 0.35, "#b24a3a")
    scatter(d, x, y, w, h, 22, "#b9a86a", 0.05, 0.12, s, op=.6)

def W4(d, x, y, w, h, s):                       # The Withy Beds
    for i in range(4):
        for j in range(2):
            willow_stool(d, x + 1.0 + i * (w - 2) / 3, y + 0.9 + j * (h - 1.8), 0.4, s + i * 3 + j)
    hurdle_stack(d, x + w / 2 - 0.8, y + h / 2 - 0.5, 1.6, 1.1, 5)
    # Vermeil's bundles, tied in his knot, and the tally stick
    for i in range(3):
        d.rect(x + 0.6, y + h / 2 - 0.6 + i * 0.4, 1.8, 0.26, "#9a7f3e", "#4e3d22", 0.03, rx=0.1)
        d.circle(x + 1.5, y + h / 2 - 0.47 + i * 0.4, 0.09, "#6b2f24")
    d.rect(x + w - 1.3, y + h - 0.9, 0.7, 0.18, "#cfbb8a", "#6b5a3a", 0.025)
    for i in range(12):
        d.line(x + w - 1.25 + i * 0.05, y + h - 0.9, x + w - 1.25 + i * 0.05, y + h - 0.78, "#3a2d1a", 0.02)

def W5(d, x, y, w, h, s):                       # The Eel Sets
    rnd = _r(s)
    for i in range(3):                                              # eel grigs, set in the channel mouth
        bx, by = x + 0.4 + i * (w - 1.2) / 2, y + 0.6 + rnd.uniform(0, h - 1.6)
        d.ellipse(bx + 0.5, by + 0.3, 0.55, 0.22, "#8a7442", "#4a3a20", 0.04, rot=rnd.uniform(-25, 25))
        d.line(bx, by + 0.3, bx - 0.6, by + 0.25, "#6b5a3a", 0.03, op=.8)
    # Varga's dissection: an eel pinned out and labelled
    d.rect(x + w / 2 - 0.9, y + h - 1.5, 1.8, 1.0, "#d8cfb6", "#8a8068", 0.04, rx=0.04)
    d.path(f"M{(x+w/2-0.7)*d.u:.1f} {(y+h-1.0)*d.u:.1f} q{0.35*d.u:.0f} {-0.3*d.u:.0f} {0.7*d.u:.0f} 0 "
           f"t{0.7*d.u:.0f} 0", stroke="#4a5a4a", sw=0.07, op=.9)
    for i in range(4):
        d.circle(x + w / 2 - 0.6 + i * 0.4, y + h - 1.0, 0.05, "#c0c0c8")
    scatter(d, x, y, w, h, 12, "#5a6b4a", 0.04, 0.1, s, op=.6)

def W6(d, x, y, w, h, s):                       # The Lantern Pool (the ring bank round it)
    cx, cy = BL.POOL[0] + 3, BL.POOL[1] + 3                       # the room rect is the node; the ring is wider
    bottle_basket(d, cx - 5.6, cy + 1.2)                           # the 1904 basket, raised and left
    d.rect(cx - 6.4, cy + 2.0, 0.5, 0.14, "#b9a04a", "#5a4a1a", 0.02)        # the folding corkscrew
    d.circle(cx + 5.4, cy - 1.0, 0.65, "#8fa8b4", "#4a5e68", 0.05, op=.85)   # Ard's mirror, face down
    d.circle(cx + 5.4, cy - 1.0, 0.3, "#cfe0e8", op=.5)
    d.rect(cx - 0.3, cy - 6.6, 0.6, 0.9, "#cfd8c0", "#6b7a5a", 0.04, rx=0.1)  # Quillon's jar
    for i in range(8):                                             # the lantern brackets the pool is named for
        a = i * 0.785
        d.rect(cx + math.cos(a) * 5.9 - 0.14, cy + math.sin(a) * 5.9 - 0.14, 0.28, 0.28, "#4a4a52", "#23232a", 0.03)

def W7(d, x, y, w, h, s):                       # The Main Drain, and the plank bridge
    plank_bridge(d, x + w, y + 0.5, BL.PERIOD - BL.BANK, h - 1.0, 9)
    for sx in (x + w - 0.1, x + w + BL.PERIOD - BL.BANK - 0.1):    # handrails, one of them gone
        d.line(sx, y + 0.3, sx, y + h - 0.3, "#6b5433", 0.07, op=.9)
    d.circle(x + 1.0, y + h - 0.8, 0.22, "#8a8a92", "#4a4a52", 0.03)         # a dropped lamp hook
    scatter(d, x, y, w, h, 10, "#8a9470", 0.04, 0.09, s, op=.5)

def W8(d, x, y, w, h, s):                       # The Silt Lip: everything strands here
    rnd = _r(s)
    rubble(d, x + 0.4, y + 0.4, w - 0.8, h - 0.8, 26, s, "#9a8a66")
    for _ in range(9):                                             # bones, boards, wheel-spokes, a hoop
        px, py = x + rnd.uniform(0.5, w - 1.2), y + rnd.uniform(0.4, h - 0.8)
        d.line(px, py, px + rnd.uniform(-0.7, 0.7), py + rnd.uniform(-0.4, 0.4),
               shade("#cfc2a2", rnd.randint(-30, 10)), 0.055, op=.8)
    d.circle(x + w - 1.6, y + h - 0.9, 0.5, "none", "#8a7a5a", 0.07, op=.8)  # a barrel hoop
    # the tintype case: Cincinnati, a lock of hair, a return ticket in the lid
    d.rect(x + 1.2, y + 0.7, 0.62, 0.78, "#4a2f22", "#241610", 0.04, rx=0.06)
    d.rect(x + 1.28, y + 0.78, 0.46, 0.3, "#d8cfb6", "#8a8068", 0.025)
    d.rect(x + 2.1, y + 0.9, 0.38, 0.2, "#c8a86a", "#6b5a2a", 0.02)

def W9(d, x, y, w, h, s):                       # The Washing Steps
    stair(d, x + w - 1.6, y + 0.6, 1.2, h - 1.2, 6, fill="#b4ac98")
    for i in range(2):                                             # Sister Agata's line, strung and in use
        d.line(x + 0.6, y + 0.8 + i * 0.5, x + w - 2.0, y + 1.0 + i * 0.5, "#cfc2a2", 0.035, op=.9)
        for k in range(4):
            d.rect(x + 1.0 + k * 0.8, y + 0.85 + i * 0.5, 0.5, 0.42, "#e4ddc8", "#a79c86", 0.02, rx=0.05)
    d.rect(x + 0.7, y + h - 1.2, 0.26, 0.34, "#3a2a1e", "#1c130c", 0.03, rx=0.07)   # the child's boot, one
    for i in range(6):                                             # the hopscotch, nail-scratched
        d.rect(x + w - 1.5 + (i % 2) * 0.45, y + 0.8 + (i // 2) * 0.45, 0.4, 0.4, "none", "#8a8272", 0.035, op=.8)

def W10(d, x, y, w, h, s):                      # The Dead Arm: still water, and two men guarding it
    d.ellipse(x + w / 2, y + h / 2, w * 0.42, h * 0.3, "#3f5a5e", "#26383c", 0.05, op=.75)
    for i in range(4):
        d.path(f"M{(x+1.0)*d.u:.0f} {(y+1.2+i*0.6)*d.u:.0f} q{0.6*d.u:.0f} {-0.15*d.u:.0f} {1.2*d.u:.0f} 0",
               stroke="#6f8f90", sw=0.03, op=.5)
    # Pell's stake and prayer book; Kurtz's stake, set at a different angle, and a chalk cross
    d.line(x + 0.8, y + h - 1.4, x + 0.8, y + h - 0.5, "#8a7044", 0.09, op=.95)
    d.rect(x + 1.2, y + h - 0.9, 0.42, 0.52, "#2d1a14", "#120a07", 0.03, rx=0.03)
    d.line(x + w - 1.1, y + 0.6, x + w - 0.6, y + 1.4, "#8a7044", 0.09, op=.95)
    d.line(x + w - 1.5, y + 1.9, x + w - 0.9, y + 1.9, "#e8e4d8", 0.05, op=.85)
    d.line(x + w - 1.2, y + 1.6, x + w - 1.2, y + 2.2, "#e8e4d8", 0.05, op=.85)

def W11(d, x, y, w, h, s):                      # The Thorn Knot
    rnd = _r(s)
    for _ in range(40):
        px, py = x + rnd.random() * w, y + rnd.random() * h
        a = rnd.uniform(0, 3.14)
        d.line(px, py, px + math.cos(a) * 0.5, py + math.sin(a) * 0.5, "#2f4a2a", 0.05, op=rnd.uniform(.5, .95))
    for _ in range(18):
        d.circle(x + rnd.random() * w, y + rnd.random() * h, rnd.uniform(.05, .1), "#8a2f2a", op=.8)  # haws
    # Quinn's sabre, broken a foot from the hilt, driven in
    d.line(x + w / 2 - 0.1, y + h - 1.3, x + w / 2 + 0.3, y + h - 0.3, "#c0c4cc", 0.07, op=.95)
    d.circle(x + w / 2 + 0.3, y + h - 0.28, 0.14, "#5a4a2a", "#2f2415", 0.03)

def W12(d, x, y, w, h, s):                      # The Breach
    rubble(d, x + 0.3, y + 0.3, w - 0.6, h - 0.6, 34, s, "#8a7f66")
    d.line(x + w - 0.3, y + 0.4, x + w + 2.6, y + 0.9, "#6b5a3e", 0.1, op=.5)      # the scrape, going down
    d.line(x + w - 0.3, y + h - 0.5, x + w + 2.6, y + h - 1.0, "#6b5a3e", 0.1, op=.5)
    d.rect(x + 0.5, y + h - 1.1, 0.5, 0.6, "#4a3a5a", "#241a2e", 0.04, rx=0.14)    # the Pale House purse
    d.rect(x + 1.3, y + h - 1.0, 0.52, 0.34, "#8a8a92", "#45454e", 0.03, rx=0.04)  # the tin, with the contract
    for i in range(3):                                                             # the Collector's tally
        d.line(x + w - 1.2 + i * 0.2, y + 0.6, x + w - 1.25 + i * 0.2, y + 1.1, "#e8e4d8", 0.05, op=.9)

def W13(d, x, y, w, h, s):                      # The Osier Hurdles
    for i in range(3):
        hurdle_stack(d, x + 0.5 + i * (w - 1.6) / 2.6, y + 0.5, 1.5, h - 1.0, 6)
    for i in range(3):                                                             # Fosc's chalk, every tenth
        d.line(x + 0.6 + i * (w - 1.6) / 2.6, y + 0.9, x + 1.4 + i * (w - 1.6) / 2.6, y + 0.9, "#e8e4d8", 0.045, op=.8)
    # the straw boater, flattened into a kneeling pad; a parasol leaning on the stack
    d.ellipse(x + w - 1.0, y + h - 0.8, 0.46, 0.3, "#d8c88a", "#8a7a46", 0.04)
    d.circle(x + w - 1.0, y + h - 0.8, 0.17, "#c0ae72", op=.9)
    d.line(x + w - 1.7, y + h - 2.0, x + w - 1.3, y + h - 0.6, "#3a2a1e", 0.05, op=.95)

def W14(d, x, y, w, h, s):                      # The Heron's Stand
    d.rect(x + 0.5, y + 0.5, w - 1.0, h - 1.0, "#9a8a6c", "#4e4330", 0.05, rx=0.06, op=.8)   # the staging
    for i in range(5): post(d, x + 1.0 + i * (w - 2) / 4, y + h - 0.6, 0.5)
    d.line(x + 0.6, y + 0.75, x + w - 0.6, y + 0.75, "#6b5433", 0.07, op=.95)      # the rail
    board(d, x + w - 1.3, y + h / 2, 1.2, 0.8, "#cfc2a2")                          # Mirch's standing order
    # Pell-Hallow's watercolour block, three attempts at the same castle
    for i in range(3):
        d.rect(x + 0.8 + i * 0.75, y + h / 2 - 0.3, 0.62, 0.5, "#e8e2cf", "#8a8068", 0.025)
        d.rect(x + 0.95 + i * 0.75 + (i * 0.1), y + h / 2 - 0.16, 0.2, 0.26, "#8a94a0", op=.8)

def W15(d, x, y, w, h, s):                      # The Sluice
    d.rect(x + 0.3, y + h - 0.2, w - 0.6, 0.9, "#8a8272", "#45403a", 0.06)         # the headwall
    for i in range(2):                                                             # the paddle and its rack
        d.line(x + 0.9 + i * (w - 1.8), y + h - 1.6, x + 0.9 + i * (w - 1.8), y + h + 0.4, "#4a4a52", 0.08)
    d.rect(x + w / 2 - 0.55, y + h - 1.8, 1.1, 1.3, "#6b5433", "#2f2415", 0.05, rx=0.04)
    for i in range(7): d.line(x + w / 2 - 0.5, y + h - 1.7 + i * 0.17, x + w / 2 + 0.5, y + h - 1.7 + i * 0.17,
                              "#2f2415", 0.03, op=.7)
    d.circle(x + w / 2, y + h - 2.0, 0.26, "#8a8a92", "#45454e", 0.04)             # the winding handle
    d.rect(x + 0.4, y + 0.4, 0.55, 0.34, "#cfc2a2", "#6b5a3a", 0.03)               # the 1812 order, still nailed up

def W16(d, x, y, w, h, s):                      # The Carr
    rnd = _r(s)
    for i in range(7):
        alder(d, x + 0.8 + rnd.random() * (w - 1.6), y + 0.6 + rnd.random() * (h - 1.2), rnd.uniform(.5, .9), s + i)
    d.line(x + 1.0, y + h - 0.7, x + w - 1.5, y + h - 1.1, "#5a4a32", 0.14, op=.6)  # Doss's drag-mark
    d.ellipse(x + w - 1.3, y + h - 1.1, 0.5, 0.36, "#5a5244", "#2f2a22", 0.04)      # and the sack
    scatter(d, x, y, w, h, 24, "#4a5a3a", 0.05, 0.13, s, op=.55)

def W17(d, x, y, w, h, s):                      # The Stone Stank
    d.rect(x + 0.5, y + 0.5, w - 1.0, h - 1.0, "#5a7a84", "#2f4a52", 0.09, rx=0.03, op=.9)   # the tank
    d.rect(x + 0.85, y + 0.85, w - 1.7, h - 1.7, "#43636d", op=.85)
    for i in range(3):
        d.line(x + 0.85, y + 1.2 + i * (h - 2.4) / 2, x + w - 0.85, y + 1.25 + i * (h - 2.4) / 2,
               "#86aab4", 0.035, op=.5)
    # the gentleman's flask and ramrod; the flattened ball on the coping; Harrow's writs
    d.ellipse(x + w - 1.0, y + 0.95, 0.24, 0.3, "#b9a04a", "#5a4a1a", 0.03)
    d.line(x + 1.0, y + h - 1.0, x + 2.4, y + h - 1.3, "#8a8a92", 0.045, op=.9)
    d.circle(x + 0.72, y + h / 2, 0.11, "#9a9aa2", "#4a4a52", 0.02)
    d.rect(x + w / 2 - 0.45, y + h - 0.85, 0.9, 0.5, "#e4dcc4", "#8a8068", 0.03, rx=0.03)

def W18(d, x, y, w, h, s):                      # The Fish House
    d.rect(x + 0.4, y + 0.4, w - 0.8, h - 0.8, "#8e6f58", "#45342a", 0.07, rx=0.05)   # brick, over the water
    d.rect(x + 0.8, y + 0.8, w - 1.6, h - 1.6, "#3f6070", op=.8)                      # the tank inside
    d.rect(x + w / 2 - 0.45, y + h - 0.55, 0.9, 0.4, "#5a4430", "#2a1f14", 0.04)      # the door
    # the Baedeker page nailed inside the door, and Nye's lens throwing the maze on the floor
    d.rect(x + 0.95, y + h - 1.5, 0.75, 0.95, "#e8e2cf", "#8a8068", 0.03)
    for i in range(4): d.line(x + 1.0, y + h - 1.35 + i * 0.2, x + 1.65, y + h - 1.35 + i * 0.2, "#8a8272", 0.02, op=.7)
    d.circle(x + w - 1.1, y + 1.1, 0.26, "#cfe0e8", "#6b7a84", 0.04, op=.9)
    for i in range(5):
        d.line(x + w - 1.9 + i * 0.3, y + 1.9, x + w - 1.9 + i * 0.3, y + h - 1.6, "#cfe0e8", 0.025, op=.35)
    for i in range(4):
        d.line(x + w - 2.0, y + 2.1 + i * 0.5, x + w - 0.7, y + 2.1 + i * 0.5, "#cfe0e8", 0.025, op=.35)

def W19(d, x, y, w, h, s):                      # The Spoil Bank
    rnd = _r(s)
    for i in range(4):                                                              # the heaped diggings
        d.ellipse(x + 1.4 + i * (w - 2.8) / 3, y + 0.9, 1.0, 0.55, "#7d6a4c", "#4e4030", 0.05, op=.9)
    for _ in range(16):                                                             # rabbit holes
        d.circle(x + rnd.uniform(0.6, w - 0.6), y + rnd.uniform(0.5, h - 0.5), rnd.uniform(.1, .18), "#2a2118", op=.9)
    # the funk hole: revetted with willow hurdles, exactly the way the Light Infantry revetted a trench
    fx, fy = x + w / 2 - 1.8, y + h - 2.1
    d.rect(fx, fy, 3.6, 1.7, "#4a3f2c", "#241c12", 0.06, rx=0.05)
    hurdle_stack(d, fx + 0.15, fy + 0.15, 1.5, 1.4, 5)
    d.rect(fx + 2.0, fy + 0.3, 0.55, 0.4, "#6d7a56", "#343d26", 0.03, rx=0.1)        # a sandbag
    d.circle(fx + 2.9, fy + 0.5, 0.17, "#c9a85a", "#6b5a2a", 0.03)                   # candle in a beef tin
    kit(d, fx + 3.1, fy + 1.25)                                                      # Ruttle's kit, newer
    for i in range(2):                                                               # two sets of initials
        d.line(fx + 0.35 + i * 0.9, fy + 1.5, fx + 0.75 + i * 0.9, fy + 1.5, "#e8e4d8", 0.035, op=.85)

# ---------------------------------------------------------------- install
def install():
    decor.DECOR.update({k: v for k, v in globals().items()
                        if len(k) in (2, 3) and k[0] == "W" and k[1:].isdigit() and callable(v)})
    RL.STYLE["banks"] = dict(
        rock="#3b5f68", rockd="#1f3a40", rockl="#719aa4",        # the water: channel, deep, gravel run
        floor="#8c9662", line="#6c7747",                         # the bank crown
        pat="turf", bg="braid", wallpat="hedge", wallw=0.62, clipdecor=True,
        wall="#4f7a44", walld="#20381f", tint="#24352c")
    RL.ROOM_FLOOR.update({
        "W5": "silt", "W8": "silt", "W16": "silt",
        "W13": "earth", "W19": "earth",
        "W9": "flagstone", "W15": "flagstone", "W17": "flagstone", "W18": "flagstone",
        "WBRIDGE": "water",
    })
    RL.ROOM_FLOOR.update({f"WFORD{n}": "silt" for n in range(len(BL.BANKS.fords))})
