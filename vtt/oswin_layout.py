"""Oswin's Venue: a theatre that is also a dining hall that is also a court. One level; rooms adjoin
with doorways, because it is a building, not a tunnel."""
from layout_common import rect_cells, grid_walls, outset_doors, partition_segments
KEY, NAME, NAV, PPG, MARGIN, DARK = "oswin", "Umberhall: Oswin's Venue", 6, 70, 3, False
FW, FH = 46, 34
LEVELS = {"venue": ("Oswin's Venue", 0, 20, 0)}
STYLE = {"venue": ((38, 28, 32), (206, 190, 176))}
SENSES = {}

ROOMS = [  # id, level, x, y, w, h, shape
    ("O1", "venue", 17, 26, 12, 6, "portico"),
    ("O2", "venue", 12, 10, 22, 16, "the hall"),
    ("O3", "venue", 16, 3, 14, 7, "dais"),
    ("O4", "venue", 2, 10, 10, 8, "green room"),
    ("O5", "venue", 2, 18, 10, 8, "casting office"),
    ("O6", "venue", 34, 10, 10, 9, "property store"),
    ("O7", "venue", 34, 19, 10, 7, "corridor of doors"),
    ("O8", "venue", 12, 26, 5, 6, "trap room, under the stage"),
]
PARTITIONS = [  # orientation, fixed, from, to, [(door from, door to)]
    ("venue", "h", 10, 16, 30, [(21, 25)]),      # dais to hall: a wide opening
    ("venue", "v", 12, 10, 18, [(13, 15)]),      # green room to hall
    ("venue", "v", 12, 18, 26, [(21, 23)]),      # casting office to hall
    ("venue", "h", 18, 2, 12, [(6, 8)]),         # green room to casting office
    ("venue", "v", 34, 10, 19, [(13, 15)]),      # hall to property store
    ("venue", "v", 34, 19, 26, [(21, 23)]),      # hall to corridor of doors
    ("venue", "h", 19, 34, 44, [(38, 40)]),      # property store to corridor
    ("venue", "h", 26, 17, 29, [(21, 25)]),      # hall to portico
    ("venue", "v", 17, 26, 32, [(28, 30)]),      # portico to trap room
]

def open_cells():
    c = set()
    for _, _, x, y, w, h, _ in ROOMS: c |= rect_cells(x, y, w, h)
    return {"venue": c}

def walls(level, cells=None):
    if cells is None: cells, level = level, "venue"
    return grid_walls(cells, FW, FH) + partition_segments(PARTITIONS, level)[0]

DOORS = {"venue": [((21, 32), (25, 32), 1, 0, "the portico doors, onto the Road's south spur")]}

def doors(level, cells):
    return outset_doors(DOORS.get(level, []), cells) + partition_segments(PARTITIONS, level)[1]

def rooms(): return ROOMS
def links(): return []

def pins():
    out = [("venue", x + w / 2, y + h / 2, rid, rid, "area") for rid, _, x, y, w, h, _ in ROOMS]
    out.append(("venue", 23, 33.2, "P2", "↑ the Crossroads (P2)", "up"))
    out.append(("venue", 7, 14, "Q1", "mirrors: the Quiet Side", "up"))
    return out

LIGHTS = [
    ("venue", 23, 6, 30, 12, "#ffd9a0", 0.5, None, False, "the dais candles"),
    ("venue", 23, 18, 35, 14, "#ffd9a0", 0.45, None, False, "the hall, laid for forty"),
    ("venue", 39, 22, 18, 6, "#f0d0a0", 0.4, "pulse", False, "the warm doors of O7"),
    ("venue", 23, 29, 16, 5, "#ffe0b0", 0.4, None, False, "the portico lamps"),
]
