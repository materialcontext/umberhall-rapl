"""Build the twenty newcomers as glog2d6 characters, their personal items, and a journal of hooks."""
from ids import fid
import cast as CAST
import wounds_data as WD
from newcomers import NEWCOMERS

MODULE = "umberhall"

def _gear(owner, name, text, img):
    return {"_id": fid("item", "nc", owner, name), "name": name, "type": "gear", "img": img,
            "system": {"description": text, "slots": 1, "size": "small", "value": 0, "quantity": 1},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0},
            "flags": {MODULE: {"shipped": True, "owner": owner}}}

def _block(c):
    (name, where, hp, at, d, mor, mv, wt, concept, want, need, conflict, hooks, conn, weapons, feats, gear) = c
    atk = "; ".join(f"{w[0]} +{w[2]} {w[1]}".replace(" —", "") for w in weapons) or "no attack"
    return (f'<p><b>Where:</b> {where}</p>'
            f'<p><b>HP</b> {hp} &nbsp; <b>Defence</b> 2d6+{d} &nbsp; <b>Morale</b> {mor} &nbsp; <b>Move</b> {mv}<br>'
            f'<b>Attacks:</b> {atk}</p><p>{concept}</p>'
            f'<p><b>Wants:</b> {want}<br><b>Needs:</b> {need}<br><b>In the way:</b> {conflict}</p>'
            f'<p><b>Hooks</b></p><ul>{"".join(f"<li>{h}</li>" for h in hooks)}</ul>'
            f'<p><b>Threads:</b> {conn}</p>')

def actors(folder_id):
    out, items = [], []
    for c in NEWCOMERS:
        (name, where, hp, at, d, mor, mv, wt, concept, want, need, conflict, hooks, conn, weapons, feats, gear) = c
        primary = max([w[2] for w in weapons], default=0)
        level = max(1, min(primary, 4)) if primary else 1
        bonus = max(0, primary - level)
        dex_bonus = max(0, CAST.attr_mod(at["dex"]))
        armour = CAST._armour(name, d, dex_bonus)
        own = [_gear(name, *g) for g in gear]
        # the compendium copy is a separate document from the one in their pack, so the ids must differ
        for g in own:
            items.append(dict(g, _id=fid("item", "nc-copy", name, g["name"]),
                              system=dict(g["system"], description=g["system"]["description"] +
                                          f"<p style='opacity:.75'><i>Carried by {name}.</i></p>")))
        embedded = ([CAST._weapon(name, *w, primary=primary) for w in weapons] + ([armour] if armour else []) +
                    [CAST._feature(name, *f) for f in feats] + own)
        armour_bonus = armour["system"]["armorBonus"] if armour else 0
        out.append({
            "_id": fid("actor", "nc", name), "name": name, "type": "character",
            "img": "icons/environment/people/commoner.webp",
            "system": {
                "hp": {"value": hp, "max": hp, "bonus": 0, "breakdown": []},
                "attributes": {k: {"value": v, "mod": CAST.attr_mod(v)} for k, v in at.items()},
                "saves": {k: {"bonus": 0, "breakdown": []} for k in at},
                "details": {"class": "Newcomer", "level": level, "movement": WD.MOVE.get(mv, 4) if hasattr(WD, "MOVE") else mv,
                            "description": _block(c)},
                "combat": {"attack": {"value": level, "bonus": bonus, "breakdown": []},
                           "archery": {"bonus": 0, "breakdown": []}, "firearm": {"bonus": 0, "breakdown": []},
                           "explosive": {"bonus": 0, "breakdown": []}},
                "defense": {"armor": armour_bonus, "shield": 0, "dexBonus": dex_bonus, "meleeBonus": 0,
                            "rangedBonus": 0, "meleeTotal": armour_bonus + dex_bonus,
                            "rangedTotal": armour_bonus + dex_bonus, "total": armour_bonus + dex_bonus},
                "skills": {k: {"bonus": 0, "breakdown": []} for k in
                           ("sneak", "hide", "disguise", "reaction", "diplomacy", "intimidate")},
                "magicDiceMax": 0, "magicDiceCurrent": 0, "spellSlots": 0,
                "inventory": {"slots": {"max": 6, "used": len(own)}, "encumbrance": 0},
                "wounds": {"count": 0, "list": [], "effects": {"statReductions": {}, "movementReduction": 0,
                           "noHealing": False, "attackPenalty": 0, "defensePenalty": 0, "reactionPenalty": 0}},
                "torch": {"lit": False, "activeTorchId": None},
                "woundTable": WD.table_name(wt)},
            "items": embedded, "effects": [], "folder": folder_id, "sort": len(out) * 1000,
            "prototypeToken": {"name": name, "displayName": 20, "actorLink": False, "width": 1, "height": 1,
                               "texture": {"src": "icons/environment/people/commoner.webp", "scaleX": 1, "scaleY": 1},
                               "sight": {"enabled": False}, "disposition": 0, "bar1": {"attribute": "hp"}, "flags": {}},
            "ownership": {"default": 0}, "flags": {MODULE: {"shipped": True, "newcomer": True, "where": where}}})
    return out, items

def journal(folder_id):
    pages = [{"_id": fid("page", "nc", "_intro"), "name": "Using these", "type": "text",
              "text": {"content":
                  "<p>Twenty people who are not from the house, and not absurd. Each has a <b>want</b> they will say "
                  "out loud, a <b>need</b> that would actually help them, a <b>conflict</b> that stops them, and a "
                  "thread to someone already here. None of them knows any of the others, so the party is the only "
                  "thing that can connect them.</p><p>Three of them are a single job seen from three sides: Arthur, "
                  "who must stake his fiancée; Doctor Varga, who is keeping her alive; and Miss Wren, who is three "
                  "days risen, polite, and going to the Pickle Well at dusk. Reverend Pell knows the rite and has "
                  "refused it twice.</p>", "format": 1},
              "title": {"show": True, "level": 1}, "sort": 0, "ownership": {"default": -1}, "flags": {}}]
    for i, c in enumerate(NEWCOMERS):
        pages.append({"_id": fid("page", "nc", c[0]), "name": c[0], "type": "text",
                      "text": {"content": _block(c), "format": 1}, "title": {"show": True, "level": 1},
                      "sort": (i + 1) * 10000, "ownership": {"default": -1}, "flags": {}})
    return {"_id": fid("journal", "newcomers"), "name": "Umberhall 13: Twenty Newcomers", "pages": pages,
            "folder": folder_id, "sort": 13 * 100000, "ownership": {"default": 0},
            "flags": {MODULE: {"shipped": True}}, "categories": []}
