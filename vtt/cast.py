"""Turn the bestiary and loot tables into glog2d6 Actor and Item documents for the Adventure.

These are built as **character** actors, so they use the full sheet and the system's own maths:

  attack   2d6 + details.level + combat.attack.bonus     (the system sets attack.value from level)
  defence  2d6 + equipped armour + shield + dex bonus    (rolled, not a static target)
  damage   weapon damage + max(0, attack - defence) + STR for melee

So a creature's Def from the key becomes a piece of worn armour, minus whatever its Dex already gives,
and its attack bonus is split between level and the manual bonus.
"""
import markdown, re
from ids import fid
from bestiary import BESTIARY
from loot import LOOT
import rpl_features as RPL
import wounds_data as WD

def attr_mod(v):
    """The system's own curve (module/actor/systems/actor-attribute-system.mjs)."""
    if v == 7: return 0
    if v < 7: return -(( 8 - v) // 2)
    return (v - 6) // 2

# the key's Mv values sit on a wider scale than the system's (4 = a person)
MOVE = {0: 2, 1: 2, 2: 2, 3: 3, 4: 4, 5: 5, 6: 5, 7: 6, 8: 6, 10: 7, 12: 8}

NATURAL_ARMOUR = {
    "The Mourning Shears": ("Iron Frame", "icons/equipment/shield/buckler-wooden-boss-steel.webp"),
    "Tove": ("Gyring Carapace", "icons/creatures/invertebrates/bug-worm-larva-white.webp"),
    "The Great Grub": ("Segmented Hide", "icons/creatures/invertebrates/caterpillar-green.webp"),
    "The Pudding": ("Skin on the Pudding", "icons/consumables/food/pudding-bowl-brown.webp"),
    "Ebbet, a Pale Rook": ("Stone Bulk", "icons/commodities/treasure/bust-carved-stone.webp"),
    "Study of a Watchman": ("Drawn Plate", "icons/equipment/chest/breastplate-layered-steel.webp"),
    "Sir Ansel of the Ordo Perilous": ("Pale Plate", "icons/equipment/chest/breastplate-layered-steel.webp"),
    "Club of the Hearts": ("Winged Harness", "icons/equipment/chest/breastplate-scale-grey.webp"),
}

def _armour_line(owner, defence):
    """The creature's own protection, named.

    This used to be an equipped armour item worth (Def - Dex), so the
    character sheet's Defend total came out right. An npc prints its defence
    instead, so the item is gone -- but NATURAL_ARMOUR's names are authored
    flavour and belong in the statblock rather than in the bin."""
    if not defence: return ""
    name = NATURAL_ARMOUR.get(owner, (None,))[0]
    return f"<p style='opacity:.85'><b>Protection</b> {name}</p>" if name else ""


def _weapon(owner, name, damage, bonus, note, primary=0, img="icons/weapons/swords/sword-guard-worn.webp"):
    penalty = max(0, primary - bonus)
    desc = f"Attack +{bonus}."
    if damage and damage != "\u2014": desc += f" Damage {damage}."
    if penalty: desc += f" ({penalty} worse than this creature's best attack.)"
    if note: desc += " " + note
    return {"_id": fid("item", owner, "w", name), "name": name, "type": "weapon", "img": img,
            "system": {"description": desc, "slots": 0, "damage": damage if damage != "\u2014" else "",
                       "weaponType": "melee", "size": "medium", "attackPenalty": penalty, "encumbrancePenalty": 0,
                       "properties": note[:80], "equipped": True, "range": "", "reload": 0,
                       "breakage": {"level": 0, "maxLevel": 2}},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0}, "flags": {}}

def _feature(owner, name, description):
    return {"_id": fid("item", owner, "f", name), "name": name, "type": "feature",
            "img": "icons/sundries/books/book-open-purple.webp",
            "system": {"description": description, "classSource": "Umberhall", "template": "level-0", "level": 1,
                       "active": True, "prerequisites": "", "reputationType": ""},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0}, "flags": {}}

CLASS = {"The Mourning Shears": "Garden Tool", "The Varnish": "Ooze", "The Gesso": "Weather",
         "Study": "Drawing", "Study of a Watchman": "Drawing", "Cinderling": "Ash",
         "Aurelian Umber, Painted": "Painting", "Quiet Twin (Ordinary)": "Ordinary",
         "The Pseudoturtle": "Vizier", "The Sleeper": "Spy", "A Rabbit": "Spymaster",
         "Lord Oswin": "Impresario", "Mother Sallow": "Innkeeper", "Pim": "Child",
         "Tallow Brother": "Grave-Robber", "The Great Grub": "Oracle", "Night-Horse": "Mount",
         "Hedge-Wasp Swarm": "Swarm", "The Pudding": "Confection"}

# What kind of audience a creature is, for reaction rolls. `audienceBonus` in
# glog2d6 matches on these words, so Field Promoted's +2 only lands where one
# of them appears. Left blank for anything that is not a person to be talked
# round: a Mome Rath has no standing to appeal to.
AUDIENCE = {
    # soldiery and the uniformed
    "Pale Pawn": "enlisted, ranker, common", "Red Pawn": "enlisted, ranker, common",
    "Colorless Pawn": "enlisted, ranker, common",
    "Order of Spades": "enlisted, soldier", "A Spade Surveyor": "enlisted, soldier",
    "Club of the Hearts": "soldier", "Ebbet, a Pale Rook": "soldier",
    "Madder, 6 of Diamonds": "enlisted, ranker", "Aurelian Umber, Painted": "common",
    "Sir Ansel of the Ordo Perilous": "soldier", "Footman in Livery": "enlisted, common",
    "Ensign Ruttle": "enlisted, soldier, desperate",
    "Captain Fitzhugh Quinn": "soldier", "The Chevalier de Marsay": "soldier",
    # the working and the common
    "Mother Sallow": "common", "Old Ceruse, the Tollkeeper": "common",
    "Gammer Hollin, Chief Pawn": "enlisted, soldier, common", "Postmaster Wick": "common",
    "Tallow Brother": "common, desperate", "Mr Hythe, Sluice-Keeper": "common",
    "Mrs Esme Brady": "common", "Mr Doss": "common, desperate",
    "The Coachman": "common, hireling", "Hollis Nye": "common, hireling",
    "Mr Ard": "common, desperate", "Miss Quillon": "common",
    "Elisabeta of the Well": "common, desperate", "Graziella Fosc": "common",
    "Miss Wren": "common", "Arthur Pell-Hallow": "common, desperate",
    "Mr Harrow, Solicitor's Clerk": "common", "Doctor Ines Varga": "common",
    "Sister Agata": "common", "Father Anselm Kurtz": "common",
    "Reverend Pell": "common", "Inspector Ambrose Tull": "common",
    "Pim": "common, desperate", "Quiet Twin (Ordinary)": "common",
    "Lord Oswin": "common", "A Rabbit": "common", "The Sleeper": "common",
    "The Pseudoturtle": "common", "Lord Bullin": "common",
}

SIZE = {0: "tiny", 1: "small", 2: "medium", 3: "medium", 4: "medium", 5: "large", 6: "large",
        7: "large", 8: "huge", 10: "huge", 12: "gargantuan"}


def npc_actor(*, aid, name, img, hp, at, defence, morale, move, notes, wound_table="",
              embedded=(), folder_id=None, sort=0, disposition=-1, flags=None,
              audience="", magic_dice=0, hd=None, attack=None):
    """Build one creature as a glog2d6 `npc`.

    Defined once and shared by every generator, because the two that existed
    before drifted: `cast.py` kept the authored Def and Morale in flags and
    `newcomers_build.py` dropped them on the floor, so a third of the roster
    shipped with no nerve at all.

    An npc PRINTS its combat numbers into `system.opposition` rather than
    deriving them. A character takes attack from its class level and defence
    from the armour in its inventory; a creature has neither, and the contest
    reads `opposition` before it derives anything.
    """
    primary = attack if attack is not None else 0
    return {
        "_id": aid, "name": name, "type": "npc", "img": img,
        "system": {
            "hp": {"value": hp, "max": hp},
            "attributes": {k: {"value": v, "mod": attr_mod(v)} for k, v in at.items()},
            "saves": {k: {"bonus": 0, "breakdown": []} for k in at},
            "initiative": 0,
            # The two the sheet is built around, at last in a field rather
            # than in a sentence of HTML.
            "morale": {"value": morale},
            "opposition": {"attack": primary, "defense": defence},
            "woundTable": wound_table,
            "details": {"hd": hd if hd is not None else max(1, round(hp / 4)),
                        "size": SIZE.get(move, "medium"),
                        "school": "",
                        # Reaction rolls match on these words; without them
                        # Field Promoted silently never fires against anyone.
                        "audience": audience,
                        "notes": notes},
            "magicDiceMax": magic_dice, "magicDiceCurrent": magic_dice},
        "items": list(embedded), "effects": [], "folder": folder_id, "sort": sort,
        "prototypeToken": {"name": name, "displayName": 20, "actorLink": False, "width": 1, "height": 1,
                           "texture": {"src": img, "scaleX": 1, "scaleY": 1}, "sight": {"enabled": False},
                           "disposition": disposition, "bar1": {"attribute": "hp"}, "flags": {}},
        "ownership": {"default": 0},
        "flags": {"umberhall": dict(flags or {}, **{"def": defence, "morale": morale, "move": move})}}


def _class_of(name, feats):
    if name in CLASS: return CLASS[name]
    labels = [("Vampire", ("Vampire Frailties",)), ("Beast", ("Feeds on Failure", "Burrow and Climb"))]
    fnames = {f[0] for f in feats}
    for label, keys in labels:
        if fnames & set(keys): return label
    return "Creature"

def _social_line(name):
    """The social bonuses SOCIAL authored, spoken aloud.

    They used to sit in the character sheet's skills block, which an npc does
    not have. Dropping them would have lost real authored data, so they are
    printed in the statblock where the GM will see them."""
    bonuses = SOCIAL.get(name)
    if not bonuses: return ""
    shown = " &nbsp; ".join(f"<b>{k.title()}</b> +{v}" for k, v in sorted(bonuses.items()))
    return f"<p style='opacity:.85'>{shown}</p>"


def _stat_line(hp, defence, morale, move, level, bonus, weapons):
    atk = "; ".join(f"{n} +{b} {d}".replace(" \u2014", "") for n, d, b, _ in weapons) or "no attack"
    return (f'<p><b>HP</b> {hp} &nbsp; <b>Defence</b> 2d6+{defence} &nbsp; <b>Attack</b> 2d6+{level + bonus} '
            f'&nbsp; <b>Morale</b> {morale} &nbsp; <b>Move</b> {MOVE.get(move, 4)}<br>'
            f'<b>Attacks:</b> {atk}</p>'
            f'<p style="opacity:.75"><i>Attack and defence are opposed 2d6 rolls; damage is the weapon die plus the '
            f'margin. Morale is a 2d6 target. Saves are 2d6 + modifier against 10.</i></p>')

SOCIAL = {"Lord Oswin": dict(diplomacy=3, intimidate=1, reaction=2),
          "Mother Sallow": dict(diplomacy=2, reaction=2),
          "Old Ceruse, the Tollkeeper": dict(intimidate=2, reaction=1),
          "Madder, 6 of Diamonds": dict(diplomacy=2, intimidate=2),
          "Ebbet, a Pale Rook": dict(intimidate=3),
          "Sir Ansel of the Ordo Perilous": dict(diplomacy=2, reaction=2),
          "A Rabbit": dict(sneak=3, hide=3, disguise=2),
          "The Sleeper": dict(sneak=4, hide=4),
          "The Great Grub": dict(intimidate=2),
          "Pim": dict(sneak=2, hide=2),
          "Tallow Brother": dict(sneak=1)}

# An actor's own feature that the book's version replaces (own name -> book name).
SUPERSEDED = {
    "Vampire Frailties": "Voivodjan Vampire", "Charm": "Charm Person or Monster",
    "Becomes a Chess Piece": "White-Pawn Retreat", "Taxes You": "Pale House Taxes",
    "Crosses Running Water": "Nephilidian Vampire", "Burrow and Climb": "Burrows and Climbs",
    "Becomes a Centipede": "Centipede Retreat", "Stopped by Water": "Voivodjan Vampire",
    "Triple Speed": "Burst of Speed", "Mistakes the Shrunken for Staff": "Takes the Shrunken for Staff",
    "One True Thing a Day": "Oracle", "Changes Size": "Size Unseen",
    "Immune to Heat and Lightning": "Cold and Heat", "Will Not Attack Vampires": "Will Not Bite a Vampire",
}
# Book features an actor should NOT take, because the key says otherwise or its own version is more specific.
SKIP = {
    "Ebbet, a Pale Rook": {"Right-Handed"},                       # the key makes him left-handed
    "Madder, 6 of Diamonds": {"Walks a Lobster", "Tarts, Pepper and Croquet"},
    "The Pudding": {"Eaten With Forks"}, "The Sleeper": set(),
}
# For a group that only partly applies, the features to take from it.
ONLY = {"Night-Horse": {"Avenges Its Rider"}}
EATEN = {"The Pudding": "Eaten With Forks", "The Sleeper": "Sleep-Bringing"}   # own "Eaten" -> book

def _norm(n):
    return "".join(ch for ch in n.lower() if ch.isalnum())

def book_features(name, own):
    """The RPL features for an actor, minus any it already has under the same (or a near) name."""
    have = {_norm(f[0]) for f in own}
    groups = {**RPL.SHARED, **RPL.GROUPS}
    extra = []
    for g in RPL.ACTOR_FEATURES.get(name, []):
        for fname, desc in groups[g]:
            if fname in SKIP.get(name, ()): continue
            if name in ONLY and fname not in ONLY[name]: continue
            if _norm(fname) in have or _norm(fname).rstrip("s") in have: continue
            have.add(_norm(fname)); extra.append((fname, desc + f" <i>(RPL: {g})</i>"))
    added = {e[0] for e in extra}
    replaces = dict(SUPERSEDED)
    if name in EATEN: replaces["Eaten"] = EATEN[name]
    kept = [f for f in own if not (f[0] in replaces and replaces[f[0]] in added)]
    return kept, extra

def feature_library(root_id):
    """Every RPL feature as an Item, filed one folder per creature under a root folder."""
    folders = [{"_id": root_id, "name": "A Red and Pleasant Land", "type": "Item", "folder": None, "sorting": "a",
                "sort": 0, "color": "#7a1f22", "description": "", "flags": {}}]
    items = []
    for gi, (group, feats) in enumerate(list(RPL.SHARED.items()) + list(RPL.GROUPS.items())):
        fid_ = fid("folder", "rpl", group)
        folders.append({"_id": fid_, "name": group, "type": "Item", "folder": root_id, "sorting": "a",
                        "sort": gi * 100, "color": None, "description": "", "flags": {}})
        for n, d in feats:
            it = _feature("rpl-" + group, n, d)
            it["folder"] = fid_
            it["system"]["classSource"] = f"A Red and Pleasant Land: {group}"
            it["flags"] = {"umberhall": {"shipped": True, "rpl_group": group}}
            items.append(it)
    return folders, items

def actors(folder_id):
    out = []
    for (name, hp, at, defence, morale, move, desc, weapons, feats, img) in BESTIARY:
        aid = fid("actor", name)
        primary = max([w[2] for w in weapons], default=0)
        level = max(1, min(primary, 4)) if primary else 1
        bonus = max(0, primary - level)
        feats, extra = book_features(name, feats)
        # No armour item: an npc prints its defence, so carrying a natural-armour
        # item as well would state the same number twice in two places.
        items = [_weapon(name, *w, primary=primary) for w in weapons] + \
                [_feature(name, *f) for f in feats + extra]
        out.append(npc_actor(
            aid=aid, name=name, img=img, hp=hp, at=at,
            defence=defence, morale=morale, move=move,
            notes=_stat_line(hp, defence, morale, move, level, bonus, weapons)
                  + _armour_line(name, defence) + _social_line(name) + desc,
            wound_table=WD.table_name(WD.ACTOR_TABLES[name]) if name in WD.ACTOR_TABLES else "",
            embedded=items, folder_id=folder_id, sort=len(out) * 1000,
            disposition=0 if "Quiet Twin" in name else -1,
            attack=primary,
            audience=AUDIENCE.get(name, "")))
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
