"""Build the quests as glog2d6 quest journals: a flagged entry, a brief, and one typed objective page per line.

Everything ships hidden. A quest is hidden by ownership (default NONE), so neither it nor its pages reach a
player's client until the GM turns it on with the eye in the quest log. Objectives marked hidden are set to NONE
of their own, so revealing the quest still does not reveal them; the rest inherit, and appear with it.
"""
from ids import fid
from quests_data import QUESTS

SCOPE = "glog2d6"
# Bare, not "glog2d6.objective". Foundry prefixes a subtype with its package
# id only for MODULES; glog2d6 is a system, so its subtype keeps the name the
# manifest declares. Prefixed, every page is refused on import with
# "is not a valid type ... [No packages detected]".
OBJECTIVE = "objective"
NONE, INHERIT, OBSERVER = 0, -1, 2

def _brief(q):
    return (f"<p>{q['brief']}</p>"
            + (f"<p><b>Pressure:</b> {q['pressure']}</p>" if q["pressure"] else "")
            + f"<p style='opacity:.75'><i>From {q['giver']}. Reward: {q['reward']}.</i></p>")

def journals(folder_id):
    out = []
    for order, q in enumerate(QUESTS):
        pages = [{"_id": fid("qpage", q["id"], "brief"), "name": "The brief", "type": "text",
                  "title": {"show": True, "level": 1}, "text": {"content": _brief(q), "format": 1},
                  "sort": 0, "ownership": {"default": INHERIT}, "flags": {}}]
        for i, o in enumerate(q["objectives"]):
            pages.append({
                "_id": fid("qpage", q["id"], o["name"]), "name": o["name"], "type": OBJECTIVE,
                "title": {"show": True, "level": 2}, "sort": (i + 1) * 100,
                "system": {"description": f"<p>{o['description']}</p>" if o["description"] else "",
                           "kind": o["kind"], "current": 0, "required": o["required"],
                           "secret": f"<p>{o['secret']}</p>" if o["secret"] else ""},
                # a withheld objective stays dark even after the quest is shown
                "ownership": {"default": NONE if o["hidden"] else INHERIT}, "flags": {}})
        out.append({
            "_id": fid("quest", q["id"]), "name": q["title"], "pages": pages, "folder": folder_id,
            "sort": order * 1000,
            # hidden until the GM toggles it: ownership is the whole mechanism
            "ownership": {"default": NONE},
            "flags": {SCOPE: {"quest": True, "state": q["state"], "giver": q["giver"], "reward": q["reward"],
                              "order": order},
                      "umberhall": {"shipped": True, "chapter": q["chapter"]}},
            "categories": []})
    return out
