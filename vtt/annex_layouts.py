"""Two small scenes the newcomers need: the Chevalier's gaming tent pitched at the Crossroads, and the crypt
under the chapel ruin where Miss Wren lies by day."""
from layout_common import rect_cells, octagon_cells, grid_walls, minus_segment, outset_doors

# ---------------------------------------------------------------- the gaming tent
class Tent:
    KEY, NAME, NAV, PPG, MARGIN, DARK = "tent", "Umberhall: The Gaming Tent", 8, 70, 3, False
    FW, FH = 24, 18
    LEVELS = {"tent": ("The Gaming Tent", -70, -40, 0)}
    STYLE = {"tent": ((26, 22, 20), (186, 160, 132))}
    SENSES = {}
    ROOMS = [("X1", "tent", 4, 3, 16, 9, "the marquee"), ("X2", "tent", 7, 12, 10, 4, "the back of the tent")]
    LIGHTS = [("tent", 12, 7, 25, 12, "#ffd9a0", 0.55, None, False, "the faro table's candles"),
              ("tent", 12, 14, 12, 4, "#ff9a3c", 0.4, "torch", False, "a brazier")]
    def open_cells(self):
        return {"tent": rect_cells(4, 3, 16, 9) | rect_cells(7, 12, 10, 4) | rect_cells(11, 11, 2, 2)
                        | rect_cells(11, 16, 2, 2)}
    def walls(self, level, cells=None):
        if cells is None: cells, level = level, None
        w = grid_walls(cells, self.FW, self.FH)
        return minus_segment(w, (11, 18), (13, 18))        # the tent flap, onto the Road
    DOORS = {"tent": []}
    def doors(self, level, cells): return outset_doors(self.DOORS.get(level, []), cells)
    def rooms(self): return self.ROOMS
    def links(self): return []
    def pins(self):
        return [("tent", 12, 7, "P2", "The faro table", "area"), ("tent", 12, 14, "P2", "The back of the tent", "area"),
                ("tent", 12, 17.5, "P2", "↑ out to the Crossroads", "up")]

# ---------------------------------------------------------------- the crypt
class Crypt:
    KEY, NAME, NAV, PPG, MARGIN, DARK = "crypt", "Umberhall: The Crypt", 9, 70, 3, True
    FW, FH = 20, 22
    LEVELS = {"crypt": ("The Crypt, below the chapel", -25, -10, 0)}
    STYLE = {"crypt": ((30, 28, 34), (176, 170, 160))}
    SENSES = {}
    ROOMS = [("M11", "crypt", 3, 11, 14, 8, "the vault of the Umbers"), ("M11", "crypt", 8, 3, 4, 8, "the stair down")]
    LIGHTS = []
    def open_cells(self):
        return {"crypt": rect_cells(3, 11, 14, 8) | rect_cells(8, 3, 4, 8)}
    def walls(self, level, cells=None):
        if cells is None: cells, level = level, None
        return grid_walls(cells, self.FW, self.FH)
    DOORS = {"crypt": [((8, 11), (12, 11), 1, 0, "the iron grille at the foot of the stair")]}
    def doors(self, level, cells): return outset_doors(self.DOORS.get(level, []), cells)
    def rooms(self): return self.ROOMS
    def links(self): return []
    def pins(self):
        return [("crypt", 10, 15, "M11", "Miss Wren's shelf", "area"),
                ("crypt", 10, 4, "M11", "↑ up to the chapel ruin", "up")]

TENT, CRYPT = Tent(), Crypt()
