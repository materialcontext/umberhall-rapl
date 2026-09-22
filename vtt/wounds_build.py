"""Build glog2d6 wound Items, the roll tables that draw them, and a readable journal."""
import re
from ids import fid
import wounds_data as WD

PACK = "umberhall-wounds"
MODULE = "umberhall"
ICON = "icons/skills/wounds/injury-triple-slash-bleed.webp"
ICONS = {"Vampire": "icons/magic/unholy/strike-body-life-soul-green.webp",
         "Beast": "icons/skills/wounds/injury-claw-slash-red.webp",
         "The Mourning Shears": "icons/tools/scribal/scissors-steel.webp",
         "Tove": "icons/skills/wounds/injury-pain-body-orange.webp",
         "Hedge-Wasps": "icons/creatures/invertebrates/bug-sting-wasp-gray.webp",
         "Cinderlings": "icons/magic/fire/projectile-smoke-swirl-gray.webp",
         "The Varnish": "icons/magic/acid/pool-liquid-gold.webp",
         "Sketched": "icons/skills/trades/academics-sketch-drawing.webp",
         "The Pudding": "icons/consumables/food/pudding-bowl-brown.webp",
         "The Great Grub": "icons/creatures/invertebrates/caterpillar-green.webp",
         "Red Pawn": "icons/skills/wounds/injury-stab-knife-red.webp",
         "Colorless": "icons/creatures/fish/eel-fangs-gray.webp",
         "Pale Rook": "icons/skills/wounds/bone-broken-marrow-red.webp"}

# fall back by family, so every table has a fitting icon
FAMILY_ICONS = [
    (("Heart", "Hearts", "Clubs", "Diamonds", "Spades", "Knave", "King of Hearts", "Decapitated"),
     "icons/skills/wounds/injury-stab-knife-red.webp"),
    (("Pale",), "icons/magic/unholy/strike-body-life-soul-green.webp"),
    (("Red",), "icons/skills/wounds/blood-spurt-spray-red.webp"),
    (("Colorless",), "icons/creatures/fish/eel-fangs-gray.webp"),
]

def icon_for(key):
    if key in ICONS: return ICONS[key]
    for words, icon in FAMILY_ICONS:
        if any(w in key for w in words): return icon
    return ICON

def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def _desc(w):
    """Everything the sheet shows travels in the description: an authored wound carries its name, description
    and effects into play, so a fixed body part or a maimed result is written into the text as well."""
    parts = [w["text"]]
    if w["part"]: parts.append(f"<b>Where:</b> {w['part']}.")
    if w["maimed"]: parts.append(f"<b>Lost:</b> {w['maimed']}")
    return " ".join(parts)

def wound_items(folder_ids):
    items = {}
    for key, (intro, wounds) in WD.TABLES.items():
        for i, w in enumerate(wounds):
            iid = fid("wound", key, w["name"])
            items[(key, i)] = {
                "_id": iid, "name": w["name"], "type": "wound", "img": icon_for(key),
                "system": {"typeId": f"umberhall-{slug(key)}-{slug(w['name'])}", "description": _desc(w),
                           "damage": 0, "severity": i + 1, "state": "untreated", "bodyPart": w["part"],
                           "maimedResult": w["maimed"], "dateAcquired": "", "effects": dict(w["fx"])},
                "effects": [], "folder": folder_ids[key], "sort": i * 1000, "ownership": {"default": 0},
                "flags": {MODULE: {"shipped": True, "woundTable": key}}}
    return items

def folders(root_id):
    out = [{"_id": root_id, "name": "Umberhall Wounds", "type": "Item", "folder": None, "sorting": "m", "sort": 0,
            "color": "#7a1f22", "description": "", "flags": {}}]
    ids = {}
    for i, key in enumerate(WD.TABLES):
        ids[key] = fid("folder", "wounds", key)
        out.append({"_id": ids[key], "name": key, "type": "Item", "folder": root_id, "sorting": "m",
                    "sort": i * 100, "color": None, "description": "", "flags": {}})
    return out, ids

def roll_tables(items, folder_id):
    """One table per key: 1d6 + @excess, each band pointing at its wound in the compendium."""
    out = []
    for key, (intro, wounds) in WD.TABLES.items():
        name = WD.table_name(key)
        results = []
        for i, ((lo, hi), w) in enumerate(zip(WD.BANDS, wounds)):
            it = items[(key, i)]
            uuid = f"Compendium.{MODULE}.{PACK}.Item.{it['_id']}"
            results.append({"_id": fid("wound-result", key, i), "type": "document", "name": w["name"],
                            "description": f"@UUID[{uuid}]{{{w['name']}}}", "img": it["img"],
                            "documentUuid": uuid, "range": [lo, hi], "weight": hi - lo + 1, "drawn": False,
                            "flags": {}})
        out.append({"_id": fid("table", name), "name": name, "img": icon_for(key),
                    "description": f"<p>{intro}</p><p><i>Rolled as 1d6 plus the damage taken past 0 HP; put this "
                                   f"table's name in a creature's Inflicts From field to use it.</i></p>",
                    "results": results, "formula": WD.FORMULA, "replacement": True, "displayRoll": True,
                    "folder": folder_id, "sort": len(out) * 1000, "ownership": {"default": 0},
                    "flags": {MODULE: {"shipped": True}}})
    return out

def journal(folder_id, table_ids):
    """A page per table, readable at the table, with the wielders listed."""
    wielders = {}
    for actor, key in WD.ACTOR_TABLES.items(): wielders.setdefault(key, []).append(actor)
    pages = []
    for i, (key, (intro, wounds)) in enumerate(WD.TABLES.items()):
        rows = "".join(f"<tr><td>{lo if hi < 99 else f'{lo}+'}{'' if hi >= 99 or lo == hi else f'-{hi}'}</td>"
                       f"<td><b>{w['name']}</b></td><td>{_desc(w)}</td></tr>"
                       for (lo, hi), w in zip(WD.BANDS, wounds))
        who = ", ".join(sorted(wielders.get(key, []))) or "nobody by default"
        link = f"@UUID[RollTable.{table_ids[WD.table_name(key)]}]{{Roll it}}"
        html = (f"<p>{intro}</p><p><b>Inflicted by:</b> {who}. {link}</p>"
                f"<table><thead><tr><th>1d6 + excess</th><th>Wound</th><th></th></tr></thead><tbody>{rows}</tbody></table>")
        pages.append({"_id": fid("page", "wounds", key), "name": key, "type": "text",
                      "text": {"content": html, "format": 1}, "title": {"show": True, "level": 1},
                      "sort": (i + 1) * 100000, "ownership": {"default": -1}, "flags": {}})
    intro = ("<p>In glog2d6 a creature's wound table is what it does <i>to you</i>: the <b>Inflicts From</b> field on "
             "its sheet names the table, a weapon's own table beats it, and the world default covers everyone else. "
             "Each table here rolls 1d6 plus the damage taken past 0 HP, so a scratch lands high on the list and a "
             "killing blow reaches the bottom, and every result is an authored wound with its effects built in.</p>")
    pages.insert(0, {"_id": fid("page", "wounds", "_how"), "name": "How these work", "type": "text",
                     "text": {"content": intro, "format": 1}, "title": {"show": True, "level": 1}, "sort": 0,
                     "ownership": {"default": -1}, "flags": {}})
    return {"_id": fid("journal", "wounds"), "name": "Umberhall 12: Wounds", "pages": pages, "folder": folder_id,
            "sort": 12 * 100000 + 50000, "ownership": {"default": 0}, "flags": {MODULE: {"shipped": True}},
            "categories": []}
