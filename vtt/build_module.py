"""Build the Umberhall Foundry v14 module: one Adventure (scenes, journals, tables, macros) + runtime script.
Usage: python3 build_module.py  ->  ../dist/umberhall/ and ../dist/umberhall.zip"""
import json, os, shutil, sys, zipfile
from pathlib import Path
import env
from ids import fid
import keyparse as K, journals as J, tables as TB, scenes as SC, scenes_layered as SL, links as LK, cast as CAST
import wounds_build as WB
import newcomers_build as NCB
import manor_cast as MANOR
import quests_build as QB
import combats_build as CB
import annex_layouts as AL, annex_decor
import banks_layout, banks_decor
from banks_cast import BANKS_PEOPLE
import under_layout, tower_layout, vault_layout, unfinished_layout, oswin_layout, unfinished_filter

MODULE_ID, VERSION = "umberhall", "1.16.0"
ROOT = str(env.DIST / "umberhall")
ASSETS = f"modules/{MODULE_ID}/assets"
COLOR = "#3e6a33"
SYSTEM = "glog2d6"

def folder(name, kind, sort):
    return {"_id": fid("folder", kind, name), "name": name, "type": kind, "folder": None, "sorting": "m",
            "sort": sort, "color": COLOR, "description": "", "flags": {}}

def stamp(docs):
    """Mark every document as ours, so the module can file strays into its folders after an import."""
    for d in docs:
        d.setdefault("flags", {}).setdefault("umberhall", {})["shipped"] = True
    return docs

def macro(name, command, img, sort, folder_id):
    return {"_id": fid("macro", name), "name": name, "type": "script", "img": img, "command": command,
            "scope": "global", "folder": folder_id, "sort": sort, "ownership": {"default": 0}, "flags": {}}

def handouts(folder_id):
    jid = fid("journal", "handouts")
    page = {"_id": fid("page", "camera-obscura"), "name": "The camera obscura's view (T5)", "type": "image",
            "src": f"{ASSETS}/handouts/camera-obscura.webp", "image": {"caption": "The Umberhall garden, as the camera obscura shows it."},
            "title": {"show": True, "level": 1}, "sort": 100000, "ownership": {"default": -1}, "flags": {}}
    return {"_id": jid, "name": "Umberhall: Player Handouts", "pages": [page], "folder": folder_id,
            "sort": 99 * 100000, "ownership": {"default": 0}, "flags": {}, "categories": []}

def tables_journal(folder_id, table_ids):
    """The matching tables as a readable journal, one page each, with a link to roll the real table."""
    import tables_extra as TX
    pages = []
    for i, (name, formula, ref, intro, rows) in enumerate(TX.TABLES):
        body = "".join(f"<tr><td>{lo if lo == hi else f'{lo}-{hi}'}</td><td><b>{n}</b></td><td>{d}</td></tr>"
                       for lo, hi, n, d in rows)
        roll = f"@UUID[RollTable.{table_ids[name]}]{{Roll {name.replace('Umberhall: ', '')}}}" if name in table_ids else ""
        html = (f"<p>{intro}</p><p><i>Matches {ref}; entries written for Umberhall.</i> {roll}</p>"
                f"<table><thead><tr><th>{formula}</th><th>Result</th><th></th></tr></thead><tbody>{body}</tbody></table>")
        pages.append(J.page_doc(name.replace("Umberhall: ", ""), html, fid("page", "tables", name), (i + 1) * 100000))
    return {"_id": fid("journal", "random-tables"), "name": "Umberhall 11: Random Tables", "pages": pages,
            "folder": folder_id, "sort": 11 * 100000 + 50000, "ownership": {"default": 0}, "flags": {}, "categories": []}

def main():
    env.rmtree(ROOT)
    for d in ("scripts", "assets/scenes", "assets/handouts", "packs", "src/umberhall", "src/bestiary", "src/loot", "src/features", "src/wounds"): os.makedirs(f"{ROOT}/{d}", exist_ok=True)
    text = K.load()
    F = {k: folder("Umberhall", k, 0) for k in ("Scene", "JournalEntry", "RollTable", "Macro", "Actor", "Item")}
    F["Quests"] = folder("Umberhall: Quests", "JournalEntry", 1)
    journal, idx = J.build(text, F["JournalEntry"]["_id"])
    journal.append(handouts(F["JournalEntry"]["_id"]))
    how = J.page_doc("How to use this module", J.to_html(J.link_refs(open(env.VTT / "module_src" / "how_to_use.md", encoding="utf-8").read(), idx)), fid("page", "how-to-use"), 1)
    journal[0]["pages"].insert(0, how)
    tables = TB.build(text, F["RollTable"]["_id"])
    w_folders, w_ids = WB.folders(fid("folder", "wounds-root"))
    w_items = WB.wound_items(w_ids)
    tables += WB.roll_tables(w_items, F["RollTable"]["_id"])
    tables += CB.noise_tables(F["RollTable"]["_id"])
    journal.append(tables_journal(F["JournalEntry"]["_id"], {t["name"]: t["_id"] for t in tables}))
    journal.append(WB.journal(F["JournalEntry"]["_id"], {t["name"]: t["_id"] for t in tables}))
    journal.append(NCB.journal(F["JournalEntry"]["_id"]))
    journal.append(CB.journal(F["JournalEntry"]["_id"], {t["name"]: t["_id"] for t in tables}))
    quests = QB.journals(F["Quests"]["_id"])
    journal += quests
    scenes = SC.build(idx, F["Scene"]["_id"], f"{ASSETS}/scenes")
    SC.render_images(f"{ROOT}/assets/scenes")
    by_key = {"surface": scenes[0], "quiet": scenes[1]}
    frames = {"surface": (SC.PPG, 0), "quiet": (SC.PPG, 0)}; lv_ids = {}
    annex_decor.install()
    banks_decor.install()
    AL.TENT.ROOMS = [("TENT_MAIN", "tent", 4, 3, 16, 9, "the marquee"), ("TENT_BACK", "tent", 7, 12, 10, 4, "behind")]
    AL.CRYPT.ROOMS = [("CRYPT_VAULT", "crypt", 3, 11, 14, 8, "the vault"), ("CRYPT_STAIR", "crypt", 8, 3, 4, 8, "the stair")]
    for L, post in ((under_layout, None), (tower_layout, None), (vault_layout, None),
                    (unfinished_layout, unfinished_filter.treat), (oswin_layout, None),
                    (AL.TENT, None), (AL.CRYPT, None), (banks_layout, None)):
        sc, report, ids = SL.build(L, idx, F["Scene"]["_id"], f"{ASSETS}/scenes", f"{ROOT}/assets/scenes", post=post)
        by_key[L.KEY] = sc; frames[L.KEY] = (L.PPG, L.MARGIN); lv_ids[L.KEY] = ids
        print("\n".join(report))
    print("banks door gates tagged:", banks_layout.tag_doors(by_key["banks"]))
    print("teleport pads:", LK.apply(by_key, frames, lv_ids))
    scenes = [by_key[k] for k in ("surface", "beneath", "tower", "vault", "unfinished", "oswin", "tent", "crypt",
                                  "banks", "quiet")]
    from PIL import Image
    Image.open(env.ROOT / "umberhall_surface_player.png").convert("RGB").save(f"{ROOT}/assets/handouts/camera-obscura.webp", "WEBP", quality=85)
    api = 'game.modules.get("umberhall").api'
    macros = [macro("Umberhall: Hazard Die", f"{api}.hazardDie();", "icons/svg/d20-highlight.svg", 1, F["Macro"]["_id"]),
              macro("Umberhall: Walk the Maze", f"{api}.mazeWalk();", "icons/svg/direction.svg", 2, F["Macro"]["_id"]),
              macro("Umberhall: Next Road Stretch", f"{api}.roadStretch();", "icons/svg/door-exit.svg", 3, F["Macro"]["_id"]),
              macro("Umberhall: Deeper Unfinished", f"{api}.unfinished();", "icons/svg/mystery-man.svg", 4, F["Macro"]["_id"]),
              macro("Umberhall: Clocks", f"{api}.clocks();", "icons/svg/clockwork.svg", 5, F["Macro"]["_id"]),
              macro("Umberhall: Quiet Side Timer", f"{api}.quietTimer();", "icons/svg/eye.svg", 6, F["Macro"]["_id"]),
              macro("Umberhall: File Into Folders", f"{api}.tidyFolders();", "icons/svg/dice-target.svg", 7, F["Macro"]["_id"]),
              macro("Umberhall: Remove Duplicates", f"{api}.pruneDuplicates();", "icons/svg/trash.svg", 8, F["Macro"]["_id"]),
              macro("Umberhall: List Duplicates", f"{api}.pruneDuplicates({{ dryRun: true }});", "icons/svg/eye.svg", 9, F["Macro"]["_id"]),
              macro("Umberhall: The Gauge (Nine Banks)", f"{api}.gauge();", "icons/svg/water.svg", 8, F["Macro"]["_id"]),
              macro("Umberhall: Walk the Banks", f"{api}.banksWalk();", "icons/svg/bridge.svg", 9, F["Macro"]["_id"]),
              macro("Umberhall: Wind the Sluice", f"{api}.sluice();", "icons/svg/down.svg", 10, F["Macro"]["_id"])]
    actors = CAST.actors(F["Actor"]["_id"])
    nc_actors, nc_items = NCB.actors(F["Actor"]["_id"])
    actors += nc_actors
    bk_actors, bk_items = NCB.actors(F["Actor"]["_id"], BANKS_PEOPLE, tag="bk", cls="Keeper")
    actors += bk_actors; nc_items += bk_items
    # The manor cast: eleven built by hand in the world, with no source here
    # until now, so every rebuild before this one shipped without them.
    actors += MANOR.actors(F["Actor"]["_id"])
    loot = CAST.items(F["Item"]["_id"])
    for it in nc_items: it["folder"] = F["Item"]["_id"]
    loot += nc_items
    for group in (journal, tables, macros, scenes, actors, loot): stamp(group)
    adv_id = fid("adventure", MODULE_ID)
    desc = ("<p>Umberhall: a hedge maze, a burned manor, a vault, cisterns, and the Pale Road. GLOG 2d6, level 2, Voivodja (A Red and Pleasant Land).</p>"
            "<p>Import to create the scenes, the GM key as journals (one page per area, linked from the map pins), the roll tables, and four macros "
            "that run the hazard die, the maze pointcrawl, and improvised Road and Unfinished scenes. Keep the module enabled; the macros use its script.</p>")
    adventure = {"_id": adv_id, "_key": f"!adventures!{adv_id}", "name": "Umberhall", "img": f"{ASSETS}/scenes/surface-thumb.webp",
                 "caption": "The Garden, the Vault, and the Pale Road", "description": desc, "sort": 0,
                 "folders": list(F.values()), "scenes": scenes, "journal": journal, "tables": tables, "macros": macros,
                 "actors": actors, "items": loot, "playlists": [], "cards": [], "combats": [], "flags": {},
                 "_stats": {"coreVersion": "14.365", "systemId": None, "systemVersion": None}}
    json.dump(adventure, open(f"{ROOT}/src/umberhall/umberhall.json", "w", encoding="utf-8"))
    for f in os.listdir(env.VTT / "module_src" / "scripts"): shutil.copy(env.VTT / "module_src" / "scripts" / f, f"{ROOT}/scripts/{f}")
    rt = json.load(open(f"{ROOT}/scripts/umberhall-data.json", encoding="utf-8"))
    rt["banks"] = banks_layout.banks_graph()
    json.dump(rt, open(f"{ROOT}/scripts/umberhall-data.json", "w", encoding="utf-8"))
    print(f"banks pointcrawl: {len(rt['banks']['walks'])} walks between {len(rt['banks']['areas'])} banks")
    manifest = {"id": MODULE_ID, "title": "Umberhall", "version": VERSION,
                "description": "The Umberhall dungeon for GLOG 2d6 in Voivodja: scenes, GM key, roll tables and improvised-area generators.",
                "authors": [{"name": "Umberhall GM"}], "compatibility": {"minimum": "14", "verified": "14"},
                "esmodules": ["scripts/umberhall.mjs"],
                "relationships": {"systems": [{"id": SYSTEM, "type": "system",
                                               "compatibility": {"minimum": "1.0.0"}}]},
                "packs": [
                    # a pack holding Actors or Items must name its system, or Foundry drops those documents
                    {"name": "umberhall", "label": "Umberhall (Adventure)", "path": "packs/umberhall",
                     "type": "Adventure", "system": SYSTEM, "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}, "flags": {}},
                    {"name": "umberhall-bestiary", "label": "Umberhall: Bestiary", "path": "packs/umberhall-bestiary",
                     "type": "Actor", "system": SYSTEM, "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}, "flags": {}},
                    {"name": "umberhall-loot", "label": "Umberhall: Loot", "path": "packs/umberhall-loot",
                     "type": "Item", "system": SYSTEM, "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}, "flags": {}},
                    {"name": "umberhall-wounds", "label": "Umberhall: Wounds", "path": "packs/umberhall-wounds",
                     "type": "Item", "system": SYSTEM, "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}, "flags": {}},
                    {"name": "rpl-features", "label": "A Red and Pleasant Land: Features", "path": "packs/rpl-features",
                     "type": "Item", "system": SYSTEM, "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}, "flags": {}},
                ]}
    json.dump(manifest, open(f"{ROOT}/module.json", "w", encoding="utf-8"), indent=2)
    # the same documents again as standalone packs, so they can be browsed and dragged without importing
    # the packs carry their own folder documents, so "Import All Content" keeps the structure
    for kind, sub in (("Actor", "bestiary"), ("Item", "loot")):
        f = dict(F[kind], _key=f"!folders!{F[kind]['_id']}")
        json.dump(f, open(f"{ROOT}/src/{sub}/_folder.json", "w", encoding="utf-8"))

    # every document in a standalone pack needs a key, embedded ones included:
    # an actor is !actors!<id>, and each of its items is !actors.items!<actorId>.<itemId>
    for doc in actors:
        d = json.loads(json.dumps(doc))
        d["_key"] = f"!actors!{d['_id']}"
        for it in d.get("items", []): it["_key"] = f"!actors.items!{d['_id']}.{it['_id']}"
        for ef in d.get("effects", []): ef["_key"] = f"!actors.effects!{d['_id']}.{ef['_id']}"
        json.dump(d, open(f"{ROOT}/src/bestiary/{d['_id']}.json", "w", encoding="utf-8"))
    for doc in loot:
        d = json.loads(json.dumps(doc))
        d["_key"] = f"!items!{d['_id']}"
        for ef in d.get("effects", []): ef["_key"] = f"!items.effects!{d['_id']}.{ef['_id']}"
        json.dump(d, open(f"{ROOT}/src/loot/{d['_id']}.json", "w", encoding="utf-8"))
    env.compile_pack(f"{ROOT}/src/umberhall", f"{ROOT}/packs/umberhall")
    env.compile_pack(f"{ROOT}/src/bestiary", f"{ROOT}/packs/umberhall-bestiary")
    env.compile_pack(f"{ROOT}/src/loot", f"{ROOT}/packs/umberhall-loot")
    # every RPL feature, one folder per creature, for building your own
    lib_folders, lib_items = CAST.feature_library(fid("folder", "rpl-root"))
    for f in lib_folders:
        json.dump(dict(f, _key=f"!folders!{f['_id']}"), open(f"{ROOT}/src/features/_f_{f['_id']}.json", "w", encoding="utf-8"))
    for it in lib_items:
        json.dump(dict(it, _key=f"!items!{it['_id']}"), open(f"{ROOT}/src/features/{it['_id']}.json", "w", encoding="utf-8"))
    env.compile_pack(f"{ROOT}/src/features", f"{ROOT}/packs/rpl-features")
    for f in w_folders:
        json.dump(dict(f, _key=f"!folders!{f['_id']}"), open(f"{ROOT}/src/wounds/_f_{f['_id']}.json", "w", encoding="utf-8"))
    for it in w_items.values():
        json.dump(dict(it, _key=f"!items!{it['_id']}"), open(f"{ROOT}/src/wounds/{it['_id']}.json", "w", encoding="utf-8"))
    env.compile_pack(f"{ROOT}/src/wounds", f"{ROOT}/packs/umberhall-wounds")
    print(f"wounds: {len(w_items)} in {len(w_folders) - 1} tables")
    print(f"feature library: {len(lib_items)} features in {len(lib_folders) - 1} folders")
    print("compiled")
    shutil.rmtree(f"{ROOT}/src")   # source stays in the build tree, not the shipped module
    zpath = str(env.DIST / "umberhall.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _, files in os.walk(ROOT):
            for f in files:
                p = os.path.join(base, f)
                # ZIP entries must use forward slashes, or a Windows-built zip won't unpack on Linux
                z.write(p, os.path.relpath(p, os.path.dirname(ROOT)).replace(os.sep, "/"))
    counts = dict(quests=len(quests), actors=len(actors), items=len(loot), scenes=len(scenes), journals=len(journal), pages=sum(len(j["pages"]) for j in journal), tables=len(tables),
                  macros=len(macros), walls=sum(len(s["walls"]) for s in scenes), notes=sum(len(s["notes"]) for s in scenes))
    print(counts, "zip", os.path.getsize(zpath) // 1024, "KB")

if __name__ == "__main__":
    main()
