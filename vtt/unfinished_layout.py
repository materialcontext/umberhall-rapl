"""The Unfinished: rooms Umber never finished. Built in Dungeon Alchemist, then per-room charcoal treatment."""
from layout_common import rect_cells, grid_walls, outset_doors
KEY, NAME, NAV, PPG, MARGIN, DARK = "unfinished", "Umberhall: The Unfinished", 5, 70, 3, False
FW, FH = 58, 42
LEVELS = {"unfinished": ("The Unfinished", 0, 20, 0)}
STYLE = {"unfinished": ((226, 219, 200), (243, 237, 222))}
SENSES = {}
ROOMS = [("X1", "unfinished", 3, 3, 10, 8, "underpainting"), ("X2", "unfinished", 16, 3, 22, 7, "grisaille"),
         ("X7", "unfinished", 41, 3, 10, 6, "battle"), ("X6", "unfinished", 3, 19, 11, 9, "colour"),
         ("X3", "unfinished", 18, 17, 12, 9, "pentimento"), ("X4", "unfinished", 34, 16, 16, 13, "gesso"),
         ("X5", "unfinished", 36, 33, 12, 7, "linen")]
CORR = [(13, 6, 3, 2), (38, 5, 3, 2), (23, 10, 2, 7), (14, 21, 4, 2), (30, 21, 4, 2), (41, 29, 2, 4)]
def open_cells():
    c = set()
    for _, _, x, y, w, h, _ in ROOMS: c |= rect_cells(x, y, w, h)
    for r in CORR: c |= rect_cells(*r)
    return {"unfinished": c}
def walls(level, cells):
    return grid_walls(cells, FW, FH)
DOORS = {}
def pins():
    out = [("unfinished", x + w / 2, y + h / 2, aid, aid, "area") for aid, _, x, y, w, h, _ in ROOMS]
    return out + [("unfinished", 48.5, 22.5, "X4", "east: the deeper Unfinished (macro)", "danger")]
LINKS = []

def rooms():
    return ROOMS
def links():
    return LINKS

LIGHTS = []


def doors(level, cells):
    """Doors for a level, moved out to match the walls."""
    return outset_doors(DOORS.get(level, []), cells)
