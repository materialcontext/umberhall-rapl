"""Build the twenty newcomers as glog2d6 characters, their personal items, and a journal of hooks."""
from ids import fid
import cast as CAST
import wounds_data as WD
from newcomers import NEWCOMERS

MODULE = "umberhall"

def _gear(owner, name, text, img, tag="nc"):
    return {"_id": fid("item", tag, owner, name), "name": name, "type": "gear", "img": img,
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

def actors(folder_id, people=None, tag="nc", cls="Newcomer"):
    """Build a list of people in the newcomer shape. `tag` keeps ids distinct between lists."""
    out, items = [], []
    for c in (NEWCOMERS if people is None else people):
        (name, where, hp, at, d, mor, mv, wt, concept, want, need, conflict, hooks, conn, weapons, feats, gear) = c
        primary = max([w[2] for w in weapons], default=0)
        own = [_gear(name, *g, tag=tag) for g in gear]
        # the compendium copy is a separate document from the one in their pack, so the ids must differ
        for g in own:
            items.append(dict(g, _id=fid("item", tag + "-copy", name, g["name"]),
                              system=dict(g["system"], description=g["system"]["description"] +
                                          f"<p style='opacity:.75'><i>Carried by {name}.</i></p>")))
        # No armour item: an npc prints its defence rather than deriving it.
        embedded = ([CAST._weapon(name, *w, primary=primary) for w in weapons] +
                    [CAST._feature(name, *f) for f in feats] + own)
        out.append(CAST.npc_actor(
            aid=fid("actor", tag, name), name=name,
            img="icons/environment/people/commoner.webp",
            hp=hp, at=at,
            # d and mor were authored all along and went nowhere: this builder
            # wrote neither to flags nor to the sheet, so a third of the
            # roster shipped with no defence and no nerve.
            defence=d, morale=mor, move=mv,
            notes=_block(c), wound_table=WD.table_name(wt),
            embedded=embedded, folder_id=folder_id, sort=len(out) * 1000,
            disposition=0, attack=primary,
            audience=CAST.AUDIENCE.get(name, ""),
            flags={"shipped": True, "newcomer": tag == "nc", "where": where}))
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
