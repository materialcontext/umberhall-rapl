"""Turn the bestiary and loot tables into glog2d6 Actor and Item documents for the Adventure."""
import markdown, re
from ids import fid
from bestiary import BESTIARY
from loot import LOOT

def attr_mod(v):
    """The system's own curve (module/actor/systems/actor-attribute-system.mjs)."""
    if v == 7: return 0
    if v < 7: return -(( 8 - v) // 2)
    return (v - 6) // 2

def _weapon(owner, name, damage, bonus, note, img="icons/weapons/swords/sword-guard-worn.webp"):
    desc = f"Attack +{bonus}." if bonus else ""
    if damage and damage != "—": desc = (desc + f" Damage {damage}.").strip()
    if note: desc = (desc + " " + note).strip()
    return {"_id": fid("item", owner, "w", name), "name": name, "type": "weapon", "img": img,
            "system": {"description": desc, "slots": 1, "damage": damage if damage != "—" else "",
                       "weaponType": "melee", "size": "medium", "attackPenalty": 0, "encumbrancePenalty": 0,
                       "properties": f"+{bonus} to hit" if bonus else "", "equipped": True, "range": "", "reload": 0,
                       "breakage": {"level": 0, "maxLevel": 2}},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0}, "flags": {}}

def _feature(owner, name, description):
    return {"_id": fid("item", owner, "f", name), "name": name, "type": "feature",
            "img": "icons/sundries/books/book-open-purple.webp",
            "system": {"description": description, "classSource": "Umberhall", "template": "level-0", "level": 1,
                       "active": True, "prerequisites": "", "reputationType": ""},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0}, "flags": {}}

def _stat_line(hp, defence, morale, move, weapons):
    atk = "; ".join(f"{n} +{b} {d}".replace(" —", "") for n, d, b, _ in weapons) or "no attack"
    return (f'<p><b>HP</b> {hp} &nbsp; <b>Def</b> {defence} &nbsp; <b>Morale</b> {morale} &nbsp; '
            f'<b>Move</b> {move}<br><b>Attacks:</b> {atk}</p>'
            f'<p style="opacity:.75"><i>Def is added to the attacker\'s target number. Morale is a 2d6 target. '
            f'Saves are 2d6 + modifier against 10.</i></p>')

def actors(folder_id):
    out = []
    for (name, hp, at, defence, morale, move, desc, weapons, feats, img) in BESTIARY:
        aid = fid("actor", name)
        items = [_weapon(name, *w) for w in weapons] + [_feature(name, *f) for f in feats]
        out.append({
            "_id": aid, "name": name, "type": "npc", "img": img,
            "system": {"hp": {"value": hp, "max": hp},
                       "attributes": {k: {"value": v, "mod": attr_mod(v)} for k, v in at.items()},
                       "saves": {k: {"bonus": 0, "breakdown": []} for k in at},
                       "details": {"description": _stat_line(hp, defence, morale, move, weapons) + desc}},
            "items": items, "effects": [], "folder": folder_id, "sort": len(out) * 1000,
            "prototypeToken": {"name": name, "displayName": 20, "actorLink": False, "width": 1, "height": 1,
                               "texture": {"src": img, "scaleX": 1, "scaleY": 1}, "sight": {"enabled": False},
                               "disposition": 0 if "Quiet Twin" in name else -1,
                               "bar1": {"attribute": "hp"}, "flags": {}},
            "ownership": {"default": 0}, "flags": {"umberhall": {"def": defence, "morale": morale, "move": move}}})
    return out

def items(folder_id):
    out = []
    for (name, kind, where, value, slots, desc, img, qty) in LOOT:
        body = f"{desc}<p style='opacity:.75'><i>Found at {where}." + (f" Worth {value} gp." if value else "") + "</i></p>"
        doc = {"_id": fid("item", "loot", name), "name": name, "type": kind, "img": img,
               "effects": [], "folder": folder_id, "sort": len(out) * 1000, "ownership": {"default": 0},
               "flags": {"umberhall": {"where": where}}}
        if kind == "weapon":
            dmg = (re.search(r"Damage (\d+d\d+(?:\+\d+)?)", desc) or [None, "1d6"])[1]
            doc["system"] = {"description": body, "slots": slots, "damage": dmg, "weaponType": "melee",
                             "size": "medium", "attackPenalty": 0, "encumbrancePenalty": 0, "properties": "",
                             "equipped": False, "range": "", "reload": 0, "breakage": {"level": 0, "maxLevel": 2}}
        else:
            doc["system"] = {"description": body, "slots": slots, "size": "small" if slots <= 1 else "medium",
                             "value": value, "quantity": qty}
        out.append(doc)
    return out
