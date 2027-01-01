"""Build the manor cast as npcs.

These eleven were made by hand in the live world before the generator knew
about them, so until now a module rebuild shipped without them. Their data
lives in `manor_data.py`; this turns it into actors through the same
`cast.npc_actor` every other generator uses, so their shape cannot drift from
the bestiary's again.

Attack and defence are DERIVED, not assigned. Every one of them was exported
with `combat.attack = 0` and `defense.total = 0`, which is not a statement
about the character -- it is what an unfinished sheet reads. They do have
levels, ability scores and features, so the numbers the character sheet would
have computed are the honest ones to print:

    attack  = level, plus any feature bonus to combat.attack.bonus
    defence = Dex modifier when positive, plus any feature bonus to
              defense.meleeBonus

Those are `ActorCombatSystem.calculateAttackValue` and `DefenseCalculator`
in glog2d6, reproduced here because an npc prints what a character derives.
Morale is still assigned by hand: the system derives it from nothing, and
there is nothing on these sheets to read it off.
"""

import cast as CAST
from ids import fid
from manor_data import MANOR

# Features that move a combat number, from glog2d6's bonus-calculator. Kept
# small and explicit: if a feature is not here it changes no number, which is
# true of almost all of theirs.
FEATURE_ATTACK = {"Combat Training": 2}
FEATURE_DEFENCE = {}


def derived_attack(entry):
    """Level, plus whatever the features add."""
    base = entry.get("hd") or 1
    return base + sum(FEATURE_ATTACK.get(n, 0) for n, _ in entry["features"])


def derived_defence(entry):
    """Armour, plus Dex when it helps, plus whatever the features add.

    `armour` stands in for the equipped item a character would have worn. None
    of the eleven had one -- they were written as people to talk to, so nobody
    gave them protection -- which left a castellan defending at 0 while
    attacking at 6. It is authored per creature in `manor_data`.
    """
    dex = CAST.attr_mod(entry["at"]["dex"])
    return entry.get("armour", 0) + max(0, dex) + sum(
        FEATURE_DEFENCE.get(n, 0) for n, _ in entry["features"])


def _note_item(owner, name, description):
    """A note the GM keeps on a creature. Carried over from the hand-built
    actors, which each had one; the npc sheet does not render note items yet,
    so the text is also folded into the creature's notes field below."""
    return {"_id": fid("item", owner, "n", name), "name": name, "type": "note",
            "img": "icons/sundries/scrolls/scroll-bound-brown.webp",
            "system": {"description": description},
            "effects": [], "folder": None, "sort": 0, "ownership": {"default": 0}, "flags": {}}


def actors(folder_id):
    out = []
    for e in MANOR:
        name = e["name"]
        embedded = [CAST._feature(name, fn, fd) for fn, fd in e["features"]]
        embedded += [_note_item(name, nn, nd) for nn, nd in e.get("notes", [])]

        # The note's text goes into the sheet's own notes field as well, so a
        # GM reading the statblock sees it without opening an item.
        notes = e["description"]
        for nn, nd in e.get("notes", []):
            notes += f"<hr><p><b>{nn}</b></p>{nd}"

        out.append(CAST.npc_actor(
            aid=fid("actor", "manor", name), name=name, img=e["img"],
            hp=e["hp"], at=e["at"],
            defence=derived_defence(e), morale=e["morale"], move=e["move"],
            attack=derived_attack(e), hd=e["hd"],
            notes=notes, wound_table="",
            audience=e["audience"], magic_dice=e["magic_dice"],
            embedded=embedded, folder_id=folder_id, sort=len(out) * 1000,
            disposition=0,
            flags={"shipped": True, "manor": True}))
    return out
