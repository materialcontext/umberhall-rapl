"""Build the stock fights as a journal, and the noise tables as roll tables."""
from ids import fid
from combats import COMBATS, NOISE_TABLES

MODULE = "umberhall"

def noise_tables(folder_id):
    out = []
    for key, (intro, rows) in NOISE_TABLES.items():
        name = f"Umberhall Noise: {key}"
        results = [{"_id": fid("noise-result", key, i), "type": "text", "name": r[:120], "description": r,
                    "img": "icons/magic/sonic/scream-wail-shout-teal.webp", "range": [i + 1, i + 1],
                    "weight": 1, "drawn": False, "flags": {}} for i, r in enumerate(rows)]
        out.append({"_id": fid("table", name), "name": name, "img": "icons/magic/sonic/scream-wail-shout-teal.webp",
                    "description": f"<p>{intro}</p><p><i>Roll when the noise track hits this location's threshold, "
                                   f"then reset the track to zero.</i></p>",
                    "results": results, "formula": "1d6", "replacement": True, "displayRoll": True,
                    "folder": folder_id, "sort": len(out) * 1000, "ownership": {"default": 0},
                    "flags": {MODULE: {"shipped": True}}})
    return out

def _page(c, table_ids):
    t = "".join(f"<li>{x}</li>" for x in c["terrain"])
    link = table_ids.get(f"Umberhall Noise: {c['noise_table']}")
    noise = (f"@UUID[RollTable.{link}]{{Umberhall Noise: {c['noise_table']}}}" if link
             else f"Umberhall Noise: {c['noise_table']}")
    return (f"<p><b>Where:</b> {c['where']} &nbsp; <b>Noise threshold:</b> {c['threshold']} &nbsp; "
            f"<b>Table:</b> {noise}</p>"
            f"<p><b>Trigger.</b> {c['trigger']}</p>"
            f"<p><b>Forces.</b> {c['forces']}</p>"
            f"<p><b>The prize.</b> {c['prize']}</p>"
            f"<p><b>What they want.</b> {c['wants']}</p>"
            f"<p><b>Terrain</b></p><ul>{t}</ul>"
            f"<p><b>The clock</b></p><ul><li><b>Round 1:</b> {c['clock'][1]}</li>"
            f"<li><b>Round 3:</b> {c['clock'][3]}</li><li><b>Round 5:</b> {c['clock'][5]}</li></ul>"
            f"<p><b>Morale.</b> {c['morale']}</p>"
            f"<p><b>The way out.</b> {c['out']}</p>"
            f"<p><b>Afterwards.</b> {c['aftermath']}</p>")

def journal(folder_id, table_ids):
    how = ("<p>Twenty fights worth having. Each one holds something the party can only get by winning, and the "
           "enemies open hostile and have somewhere else to be, so the fight starts without anyone having to "
           "pick it. None of them is in the maze.</p>"
           "<p><b>Noise.</b> Fighting is loud. Add 1 to the noise track each round, and 1 more for a firearm, a "
           "scream, breaking glass or a collapse. When the track reaches the location's threshold, roll that "
           "location's noise table and reset to zero. The thresholds do the work: the Undercroft swallows sound "
           "at 5, the cisterns carry it at 3, and the Pale Road is a speaking tube with a barracks at one end.</p>"
           "<p><b>The clock</b> escalates on rounds 1, 3 and 5, so a fight that is going nowhere by round 5 has "
           "turned into a different problem. <b>Morale</b> is written out for each side; check it rather than "
           "fighting to the last. <b>The way out</b> is the price of not fighting, and it is always a real "
           "price.</p>")
    pages = [{"_id": fid("page", "fights", "_how"), "name": "How to use these", "type": "text",
              "text": {"content": how, "format": 1}, "title": {"show": True, "level": 1}, "sort": 0,
              "ownership": {"default": -1}, "flags": {}}]
    for i, c in enumerate(COMBATS):
        pages.append({"_id": fid("page", "fights", c["name"]), "name": c["name"], "type": "text",
                      "text": {"content": _page(c, table_ids), "format": 1},
                      "title": {"show": True, "level": 1}, "sort": (i + 1) * 1000,
                      "ownership": {"default": -1}, "flags": {}})
    return {"_id": fid("journal", "fights"), "name": "Umberhall 14: Twenty Stock Fights", "pages": pages,
            "folder": folder_id, "sort": 14 * 100000, "ownership": {"default": 0},
            "flags": {MODULE: {"shipped": True}}, "categories": []}
