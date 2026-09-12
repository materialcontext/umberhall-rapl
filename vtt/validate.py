"""Validate a built Umberhall pack (extracted Adventure JSON): ids, links, pins, teleports, images and reachability."""
import json, glob, sys
from PIL import Image
import qa, env

def extract(pack=None, out=None):
    pack = pack or env.DIST / "umberhall" / "packs" / "umberhall"
    out = out or env.OUT / "extract"
    env.rmtree(out); env.ensure(out.parent)
    env.extract_pack(pack, out)
    return json.load(open(glob.glob(str(out / "*.json"))[0], encoding="utf-8"))

def asset_case(A):
    """Linux is case-sensitive; Windows is not. Compare every referenced asset to the real filename."""
    bad = []
    for s in A["scenes"]:
        refs = [l["background"].get("src") for l in s.get("levels", [])] + [s.get("thumb")] + \
               ([s["background"].get("src")] if isinstance(s.get("background"), dict) else [])
        for src in [r for r in refs if r]:
            rel = src.split("modules/umberhall/")[-1]
            p = env.DIST / "umberhall" / rel
            if not p.exists(): bad.append(f"missing asset: {rel}"); continue
            real = next((x.name for x in p.parent.iterdir() if x.name.lower() == p.name.lower()), None)
            if real != p.name: bad.append(f"case mismatch: referenced {p.name}, on disk {real}")
    return bad

def check(A):
    problems = []
    pages = {(j["_id"], p["_id"]) for j in A["journal"] for p in j["pages"]}
    regions = {f"Scene.{s['_id']}.Region.{r['_id']}": (s, r) for s in A["scenes"] for r in s["regions"]}
    ids = [d["_id"] for k in ("scenes", "journal", "tables", "macros", "folders") for d in A[k]]
    for s in A["scenes"]:
        ids += [x["_id"] for k in ("walls", "notes", "regions", "lights", "levels") for x in s.get(k, [])]
    if len(ids) != len(set(ids)): problems.append(f"duplicate ids: {len(ids) - len(set(ids))}")
    tp = 0
    for s in A["scenes"]:
        L = {l["_id"] for l in s.get("levels", [])}
        for k in ("walls", "notes", "regions", "lights"):
            bad = [x for x in s.get(k, []) if any(v not in L for v in x.get("levels", []))]
            if bad: problems.append(f"{s['name']}: {len(bad)} {k} on unknown levels")
        for n in s["notes"]:
            if (n["entryId"], n["pageId"]) not in pages: problems.append(f"{s['name']}: pin {n['text']} has no journal page")
        for l in s.get("levels", []):
            src = l["background"].get("src")
            if src:
                im = Image.open(env.DIST / "umberhall" / src.split("modules/umberhall/")[1])
                if im.size != (s["width"], s["height"]): problems.append(f"{s['name']}/{l['name']}: image {im.size} != scene {(s['width'], s['height'])}")
        for r in s["regions"]:
            for b in r["behaviors"]:
                if b["type"] == "teleportToken":
                    tp += 1
                    for u in b["system"]["destinations"]:
                        if u not in regions: problems.append(f"{s['name']}: teleport '{r['name']}' -> missing {u}")
    problems += asset_case(A)
    return problems, tp

# Areas sealed off by design (the Spades' camp until their cutting breaks into U5 on day 2).
EXPECTED_ISOLATED = ("Diggers' shaft", "Change level at P9")

def reach_pads(A):
    """Every region centre must be reachable (doors open) from somewhere sensible on its own level."""
    out = []
    for s in A["scenes"]:
        ppg = s["grid"]["size"]; lv = s.get("levels", []) or [{"_id": None, "name": s["name"]}]
        for l in lv:
            lid = l["_id"]; multi = len(s.get("levels", [])) > 1
            ws = [w for w in s["walls"] if (not multi) or lid in w.get("levels", [])]
            d = {"resolution": {"map_size": {"x": s["width"] / ppg, "y": s["height"] / ppg}},
                 "line_of_sight": [[{"x": w["c"][0] / ppg, "y": w["c"][1] / ppg}, {"x": w["c"][2] / ppg, "y": w["c"][3] / ppg}] for w in ws if not w["door"]], "portals": []}
            regs = [r for r in s["regions"] if (not multi) or lid in r.get("levels", [])]
            pts = {r["name"]: ((r["shapes"][0]["x"] + r["shapes"][0]["width"] / 2) / ppg, (r["shapes"][0]["y"] + r["shapes"][0]["height"] / 2) / ppg) for r in regs}
            if not pts: continue
            # start from the pad that sees the most others, so isolated-by-design areas show up clearly
            best = max(pts.values(), key=lambda p: len(pts) - len(qa.reach(d, p, pts)[0]))
            bad, _ = qa.reach(d, best, pts)
            bad = [b for b in bad if not any(k in b for k in EXPECTED_ISOLATED)]
            if bad: out.append((s["name"], l["name"], bad))
    return out

if __name__ == "__main__":
    A = extract(); probs, tp = check(A)
    print(f"scenes {len(A['scenes'])}, teleport behaviours {tp}, problems: {probs or 'none'}")
    for sname, lname, bad in reach_pads(A): print(f"UNREACHABLE on {sname} / {lname}: {bad}")
