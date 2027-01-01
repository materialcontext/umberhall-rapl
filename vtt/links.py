"""Cross-scene teleports (v14 teleportToken regions). Every link is a pair of 1-square pads; ids are deterministic,
so each pad's destination UUID is known at build time and survives Adventure import."""
import env
from ids import fid
import scenes as SC, json

# Positions: surface/quiet in scene squares (margin included, as the surface pins are); others as frame cell coords.
def _surface_points():
    p = SC.surface_pins(); nk = json.load(open(env.ROOT / 'nooks.json'))
    nook = lambda k: (2 * nk[k]["cell"][0] + 1.5 + 3, 2 * nk[k]["cell"][1] + 1.5 + 3)
    pt = {k: v[0] for k, v in p.items()}
    pt.update({"tower_door": (15.5, 10.0), "vestry": (36.5, 6.5), "M26": nook("M26"), "M25": nook("M25"), "M12top": p["M12"][0], "flue_base": (63.5 + 3, 8.0 + 3)})
    return pt

# (name, A, B, choice, disabled_A, disabled_B, one_way)   A/B = (scene, level, x, y, frame_coords?)
def link_table():
    S = _surface_points(); W = SC.surface_geometry()[2]
    q = lambda k: (W - S[k][0], S[k][1])
    return [
        ("Collapsed stair: Burned Hall / U1", ("surface", None, *S["dU1"], False), ("beneath", "undercroft", 47, 5, True), False, False, False, False),
        ("Flue: Chimney Stack / U4 oven", ("surface", None, *S["flue_base"], False), ("beneath", "undercroft", 71, 3, True), True, False, False, False),
        ("Ice House stair / U5", ("surface", None, *S["dU5"], False), ("beneath", "undercroft", 85, 45, True), False, False, False, False),
        ("Wishing Well rope / R1", ("surface", None, *S["dR1"], False), ("beneath", "cisterns", 68, 44, True), True, False, False, False),
        ("Rath burrows / R4", ("surface", None, *S["dR4"], False), ("beneath", "cisterns", 94, 24, True), True, False, False, False),
        ("Cat Hedge grate / P15 Sun-Trap", ("surface", None, *S["dP15"], False), ("beneath", "road", 18, 58, True), True, False, False, False),
        ("Diggers' shaft / P9", ("surface", None, *S["dP9"], False), ("beneath", "undercroft", 101, 30, True), True, False, False, False),
        ("Pickle Well / R9", ("surface", None, *S["M25"], False), ("beneath", "cisterns", 76, 38, True), True, False, False, False),
        ("Vestry stair (secret): Chapel / U16", ("surface", None, *S["vestry"], False), ("beneath", "undercroft", 28, 16, True), False, True, True, False),
        ("Sundial chute (wrong step) / R2", ("surface", None, *S["dU12"], False), ("beneath", "cisterns", 50, 43, True), False, True, False, True),
        ("Stair of Sittings: Sundial / Vault", ("surface", None, S["dU12"][0] - 1, S["dU12"][1], False), ("vault", "vault", 8, 62, True), False, True, False, False),
        ("Tower door", ("surface", None, *S["tower_door"], False), ("tower", "t1", 11, 8, True), False, False, False, False),
        ("Tower spiral: T1 / T6", ("tower", "t1", 9, 11, True), ("beneath", "undercroft", 7, 7, True), False, False, False, False),
        ("Gallery bridge gap: T4 / Chimney Stack", ("tower", "t3", 19, 8, True), ("surface", None, *S["M12top"], False), True, False, False, False),
        ("Camera obscura mirror: T5 / Q3", ("tower", "t5", 6, 5, True), ("quiet", None, *q("T1"), False), True, False, False, False),
        ("Looking-Glass Arbour: M26 / Q1", ("surface", None, *S["M26"], False), ("quiet", None, *q("M26"), False), True, False, False, False),
        ("Livia's glass: U16 / Q5", ("beneath", "undercroft", 23, 17, True), ("quiet", None, *q("dU1"), False), True, False, False, False),
        ("Red King's glass: P19 / Q6", ("beneath", "road", 11, 57, True), ("quiet", None, *q("dP15"), False), True, False, False, False),
        ("Empty frame: U10 / X1", ("beneath", "undercroft", 36, 3, True), ("unfinished", "unfinished", 5, 5, True), True, False, False, False),
        ("Painted door: P14 / X2", ("beneath", "road", 100, 76, True), ("unfinished", "unfinished", 27, 9, True), True, False, False, False),
        ("South spur: the Crossroads / Oswin's portico", ("beneath", "road", 57, 72, True), ("oswin", "venue", 23, 32, True), True, False, False, False),
        ("The Gaming Tent: Crossroads / tent flap", ("beneath", "road", 56, 70, True), ("tent", "tent", 12, 17, True),
         False, False, False, False),
        ("The Crypt stair: Chapel ruin / crypt", ("surface", None, 39.5, 9.5, False), ("crypt", "crypt", 10, 4, True),
         False, False, False, False),
        ("Back of the canvas: U14 / X5", ("vault", "vault", 8, 2, True), ("unfinished", "unfinished", 42, 36, True), True, False, False, False),
        # The Breach and the cellar head: the only way into the Baron's square for anything that cannot cross
        # running water, and several days of Road away. Both pads ship disabled; enable them when the party
        # has actually made the journey, or leave them off and play the depthcrawl.
        ("The cellar head: W12 Breach / the deep Road", ("banks", "banks", 106, 33, True),
         ("beneath", "road", 112, 69, True), False, True, True, False),
    ]

def _pad(scene_key, level_key, x, y, frame, name, dest_uuid, rid, bid, choice, disabled, frames, lv_ids):
    ppg, margin = frames[scene_key]
    cx, cy = (x + 0.5 + margin, y + 0.5 + margin) if frame else (x, y)
    r = {"_id": rid, "name": name, "color": "#c9a227", "visibility": 1, "highlightMode": "shapes", "displayMeasurements": False,
         "hidden": False, "locked": False, "flags": {},
         "shapes": [{"type": "rectangle", "x": round((cx - 0.5) * ppg), "y": round((cy - 0.5) * ppg), "width": ppg, "height": ppg, "hole": False, "rotation": 0}],
         "behaviors": []}
    if dest_uuid:
        r["behaviors"].append({"_id": bid, "name": "Teleport", "type": "teleportToken", "disabled": disabled, "flags": {},
                               "system": {"destinations": [dest_uuid], "choice": choice, "revealed": True}})
    if level_key and scene_key in lv_ids:
        r["levels"] = [lv_ids[scene_key][level_key]]
    return r

def apply(scenes, frames, lv_ids):
    """scenes: {key: scene doc}; frames: {key: (ppg, margin)}; lv_ids: {key: {level: id}}. Adds pads; returns count."""
    n = 0
    for name, A, B, choice, disA, disB, one_way in link_table():
        ida, idb = fid("tp", name, "A"), fid("tp", name, "B")
        ua = f"Scene.{scenes[A[0]]['_id']}.Region.{ida}"; ub = f"Scene.{scenes[B[0]]['_id']}.Region.{idb}"
        scenes[A[0]]["regions"].append(_pad(A[0], A[1], A[2], A[3], A[4], f"→ {name}", ub, ida, fid("tpb", name, "A"), choice, disA, frames, lv_ids))
        scenes[B[0]]["regions"].append(_pad(B[0], B[1], B[2], B[3], B[4], f"← {name}", None if one_way else ua, idb, fid("tpb", name, "B"), choice, disB, frames, lv_ids))
        n += 2
    return n
