"""Dungeon Alchemist build guide + sheets for every layout (one source: the canonical layouts)."""
import os, re, shutil, zipfile
import keyparse as K, blueprint as BP
import under_layout, tower_layout, vault_layout, unfinished_layout

import env
OUT = str(env.OUT / "da")
INTRO = """# Umberhall: Dungeon Alchemist build guide

Every map below is drawn on the same 5-ft grid the module uses. Build roughly to the sheet, export for Foundry, drop the export into `da_exports/`, and rebuild. The pipeline aligns your walls to the plan, stitches the pieces together, and bakes the art into the module. Maps you haven't built yet keep their temporary art, so the module always works.

## The rules for every map

1. **Build to the sheet.** Count squares from the sheet's top-left corner; grid numbers run along the edges every 5 squares. Stay within about half a square of the room edges and corridor positions. Everything else is yours: furniture, room types, lighting, decoration.
2. **Don't rotate** a map, and keep the grid at 5 ft.
3. **Level links** (magenta circles) are where stairs, ladders, shafts or drains change level. Put a matching stair or grate there; the pipeline adds the Foundry region.
4. **Blue marks** are doors the key needs. Add any others you like.
5. **Export:** Foundry VTT format, walls and lights on, any pixels-per-grid setting. The build report grades each map's fit as **OK** or **CHECK**.

## Where each export goes

| Map | Dungeon Alchemist map | Export folder | Floors |
|---|---|---|---|
| Underground | six maps, one per chunk (below) | `da_exports/<chunk>/`, e.g. `da_exports/undercroft_A/` | ground floor only |
| Tower | **one** map with five floors | `da_exports/tower/` | all floors: 0 = T1, 1 = T2, 2 = T3 with the T4 bridge, 3 = T5, 4 = T7 roof |
| Vault | one map | `da_exports/vault/` | ground floor only |
| Unfinished | one map | `da_exports/unfinished/` | ground floor only |
"""
NOTES = {
    "beneath": "Each level is split into two chunks. The 4-square overlap bands at a shared edge are built in **both** chunks, identically enough that a corridor crossing the seam lines up.",
    "tower": "Build **one** Dungeon Alchemist map with five floors stacked on the same footprint: an octagon 10 × 10 squares with 3-square corners cut (round is fine too). Put the spiral stair in the north-east quarter on every floor, and on floor 2 add the stone gallery bridge running 8 squares east from a door on the east side. The bridge ends in a broken edge, not a wall. Floor 4 is the roof: a low parapet, a weathervane, and an open trapdoor over the ladder.",
    "vault": "A long, narrow build: the stair comes down from the south, the portrait gallery runs north, and the round vault sits at the top. Hang seven blackened portraits along the gallery walls.",
    "unfinished": "Build it plainly and furnish it like the real manor. The pipeline repaints each room afterwards: **X1** brown underpainting, **X2** greys, **X3** layered and ghosted, **X4** blank gesso, **X5** raw linen, **X7** muted battle paintings, and everything between them charcoal on paper. **X6, the Studio That Was, keeps its full Dungeon Alchemist colour**, so dress it as a real painter's studio: easels, the green chair, a clock.",
}

def first_sentences():
    out = {}
    for m in re.finditer(r'^### ([MTURPXZQ]\d{1,2})\. .+?\n(.+?)(?=\n\n|\n###|\Z)', K.load(), re.M | re.S):
        s = re.sub(r'\*\*|\*|_', '', m.group(2)).strip()
        s = re.sub(r'\s*\(([MTURPXZQ]\d{1,2}|RPL[^)]*|§\d+)\)', '', s)
        sent = re.split(r'(?<=[.!?])\s', s)[0]; out[m.group(1)] = sent[:170] + ('…' if len(sent) > 170 else '')
    return out

def build():
    env.rmtree(OUT); env.ensure(OUT)
    titles, first = BP.area_titles(), first_sentences()
    md = [INTRO]
    for L in (under_layout, tower_layout, vault_layout, unfinished_layout):
        cells = L.open_cells()
        md.append(f"\n## {L.NAME.replace('Umberhall: ', '')}\n\n{NOTES[L.KEY]}\n")
        for lv, c in cells.items():
            for ch in BP.chunks(L, lv, c):
                cid, x0, y0, x1, y1 = ch
                sheet = f"{L.KEY}_{cid}.png" if L.KEY in ("tower",) else f"{cid}.png"
                BP.build_sheet(L, lv, c, ch, titles).save(os.path.join(OUT, sheet))
                md.append(f"\n### {L.LEVELS[lv][0]}: {x1 - x0} × {y1 - y0} squares\n\nSheet: `{sheet}`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.\n")
                rows = []
                for aid, rlv, x, y, w, h, shape in L.rooms():
                    if rlv != lv or x + w <= x0 or x >= x1 or y + h <= y0 or y >= y1: continue
                    cx0, cy0, cx1, cy1 = max(x, x0), max(y, y0), min(x + w, x1), min(y + h, y1)
                    part = "" if (cx0, cy0, cx1, cy1) == (x, y, x + w, y + h) else " (partly in the next chunk)"
                    rows.append(f"| {aid} | {titles.get(aid, '')}{part} | {cx0 - x0}, {cy0 - y0} | {cx1 - cx0} × {cy1 - cy0} | {shape} | {first.get(aid, '')} |")
                md.append("| Area | Name | x, y | w × h | Shape | Look (from the key) |\n|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
                lk = [l for l in L.links() if lv in l[2] and x0 <= l[0] <= x1 and y0 <= l[1] <= y1]
                if lk: md.append("Stairs and shafts here: " + "; ".join(f"at {l[0] - x0:.0f}, {l[1] - y0:.0f} (to {', '.join(L.LEVELS[v][0] for v in l[2] if v != lv)})" for l in lk) + ".\n")
    open(os.path.join(OUT, "umberhall_da_build_guide.md"), "w").write("\n".join(md))
    z = str(env.OUT / "umberhall_da_build_sheets.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(os.listdir(OUT)): zf.write(os.path.join(OUT, f), f)
    return sorted(os.listdir(OUT)), len("\n".join(md).split())

if __name__ == "__main__":
    files, words = build(); print(len(files), "files,", words, "words:", files)
