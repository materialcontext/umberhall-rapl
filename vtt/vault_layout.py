"""The vault sub-level (Mole): the Stair of Sittings, the vault door, and the round vault."""
from layout_common import rect_cells, octagon_cells, grid_walls, minus_segment, outset_doors
KEY, NAME, NAV, PPG, MARGIN, DARK = "vault", "Umberhall: The Vault", 4, 70, 3, True
FW, FH = 16, 64
LEVELS = {"vault": ("The Vault (Mole)", -55, -40, 0)}
STYLE = {"vault": ((34, 28, 40), (182, 170, 196))}
SENSES = {}
def open_cells():
    c = octagon_cells(1, 1, 14, 13, 4) | rect_cells(5, 14, 6, 5) | rect_cells(7, 19, 2, 37) | rect_cells(6, 56, 4, 7)
    return {"vault": c}
def walls(level, cells):
    return grid_walls(cells, FW, FH)
DOORS = {"vault": [((7, 14), (9, 14), 1, 2, "U13 the sealed vault door")]}
ROOMS = [("U14", "vault", 1, 1, 14, 13, "octagon"), ("U13", "vault", 5, 14, 6, 5, "rect"),
         ("U12", "vault", 7, 19, 2, 37, "gallery, with a stair (6,56 4x7) at its south end")]
def pins():
    return [("vault", 8, 8, "U14", "U14", "area"), ("vault", 8, 16.5, "U13", "U13", "area"), ("vault", 8, 38, "U12", "U12", "area"),
            ("vault", 10.5, 4, "Z3", "Z3 grate", "area"), ("vault", 8, 61, "M20", "↑ M20 sundial", "up")]
LINKS = []

def rooms():
    return ROOMS
def links():
    return LINKS

LIGHTS = []


def doors(level, cells):
    """Doors for a level, moved out to match the walls."""
    return outset_doors(DOORS.get(level, []), cells)
