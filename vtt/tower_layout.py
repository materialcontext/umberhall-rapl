"""The north-light tower: five stacked levels (Toad, Pig, Wolf with the gallery bridge, Stag, Crow). T6 lives underground."""
from layout_common import rect_cells, octagon_cells, grid_walls, minus_segment, outset_doors
KEY, NAME, NAV, PPG, MARGIN, DARK = "tower", "Umberhall: The North-Light Tower", 3, 70, 3, False
FW, FH = 22, 16
BOX = (2, 3, 10, 10, 3)                   # octagon x, y, w, h, corner cut
LEVELS = {  # key: (name, bottom, top, sort)
    "t1": ("T1 Coach Room (Toad)", 0, 12, 0), "t2": ("T2 Colour Store (Pig)", 13, 24, 1),
    "t3": ("T3 Studio and T4 Bridge (Wolf)", 25, 36, 2), "t5": ("T5 Camera Obscura (Stag)", 37, 48, 3),
    "t7": ("T7 Crow Parapet (Crow)", 49, 60, 4)}
STYLE = {k: ((58, 52, 44), (201, 191, 169)) for k in LEVELS} | {"t7": ((92, 110, 124), (150, 140, 122))}
SENSES = {"t7": (20, 0, 0, 0)}           # parapet: blocks movement, not sight/light/sound
BRIDGE = (12, 7, 8, 2)
def open_cells():
    tower = octagon_cells(*BOX)
    return {k: tower | (rect_cells(*BRIDGE) if k == "t3" else set()) for k in LEVELS}
def walls(level, cells):
    w = grid_walls(cells, FW, FH)
    if level in ("t1", "t3"): w = minus_segment(w, (12, 7), (12, 9))       # door openings (doors added below)
    if level == "t3": w = minus_segment(w, (20, 7), (20, 9))                 # the bridge breaks off: open edge, 40-ft drop
    return w
DOORS = {"t1": [((12, 7), (12, 9), 1, 0, "T1 door to the maze")], "t3": [((12, 7), (12, 9), 1, 0, "T3 door to the gallery bridge")]}
ROOMS = [("T1", "t1", 2, 3, 10, 10, "octagon"), ("T2", "t2", 2, 3, 10, 10, "octagon"), ("T3", "t3", 2, 3, 10, 10, "octagon"),
         ("T4", "t3", 12, 7, 8, 2, "bridge (breaks off at the east end)"), ("T5", "t5", 2, 3, 10, 10, "octagon"), ("T7", "t7", 2, 3, 10, 10, "octagon, open roof")]
def pins():
    return [(lv, 6, 8, aid, aid, "area") for aid, lv, *_ in ROOMS if aid != "T4"] + [("t3", 16, 8, "T4", "T4", "area"),
            ("t1", 9, 11, "T6", "↓ T6", "down")]
LINKS = [  # (x, y, [levels]) multi-level changeLevel regions
    (9.5, 5.5, ["t1", "t2", "t3", "t5"]),   # the spiral stair
    (4.5, 7.5, ["t5", "t7"]),               # ladder to the roof
    (4.5, 10.5, ["t1", "t5"]),              # the dumbwaiter
]

def rooms():
    return ROOMS
def links():
    return LINKS

LIGHTS = []


def doors(level, cells):
    """Doors for a level, moved out to match the walls."""
    return outset_doors(DOORS.get(level, []), cells)
