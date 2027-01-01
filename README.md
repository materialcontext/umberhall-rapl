# Umberhall

A hundred-area dungeon for **GLOG 2d6** in Voivodja (*A Red and Pleasant Land*), and the pipeline that turns it into a **Foundry VTT v14** module: six scenes, the GM key as linked journals, roll tables, and macros that run the hazard die, the maze pointcrawl and improvised areas.

## Install into Foundry

In Foundry: **Add-on Modules → Install Module**, and paste this manifest URL:

```
https://github.com/CHANGE-ME/umberhall/releases/latest/download/module.json
```

Then enable **Umberhall** in your world and import the **Umberhall (Adventure)** compendium. Foundry will offer updates whenever a new release is tagged.

Ids are derived from names and never change, so re-importing after an update **updates** the existing documents instead of duplicating them. That also means edits you make inside Foundry are overwritten on re-import: change things in this repository, not in the world.

## What you get

| | |
|---|---|
| **Scenes** | The Garden (the hedge maze), Beneath Umberhall (Undercroft, Root Cisterns and Pale Road as three stacked v14 levels), the North-Light Tower (five levels), the Vault, the Unfinished, Oswin's Venue, the Gaming Tent, the Crypt, the Quiet Side, and the Nine Banks (a second maze, dug rather than planted, in the Baron's square) |
| **Journals** | The full key, one page per area, with every area and section reference as a clickable link. Map pins open the right page |
| **Roll tables** | The hazard die, five encounter tables, the depthcrawl, rumours and more, all generated from the key |
| **Macros** | Hazard die, walk the maze, next Road stretch, deeper Unfinished, clocks, Quiet Side timer |
| **Links** | 21 teleport connections between scenes, plus change-level regions within them |

## Working on it

The module is built from source: the key in `umberhall_key_v2.md`, the maze generator, and the canonical layouts in `vtt/`. Edit those, rebuild, and everything downstream follows.

```bash
pip install pillow numpy scipy markdown      # add cairosvg on Linux/macOS
cd module_build && npm install               # the official Foundry CLI
cd ../vtt && python check_env.py             # says what's missing, if anything
python build_module.py                       # -> dist/umberhall/
python validate.py                           # ids, pins, links, teleports, assets
```

On **Windows with Foundry on a Linux server**, read [`vtt/WINDOWS_AND_EC2.md`](vtt/WINDOWS_AND_EC2.md). It covers setup, the cross-OS traps, and `deploy.py`, which uploads a build straight to a hosted Foundry over SSH.

To add your own **Dungeon Alchemist** art, follow [`docs/umberhall_da_build_guide.md`](docs/umberhall_da_build_guide.md), drop each export into `da_exports/<name>/`, and rebuild. The pipeline aligns each map to the plan by matching its walls, then stitches and bakes it in. Maps you haven't made yet keep their placeholder art.

## Cutting a release

1. Set `repo` in `project.json` to your `owner/name`.
2. Update `CHANGELOG.md`.
3. Tag and push:

```bash
git tag v1.0.0 && git push origin v1.0.0
```

GitHub Actions builds the module, validates it, checks the release zip, and publishes `module.json` and `module.zip` to the release. Foundry picks it up from the manifest URL above.

To test the machinery without publishing, run the workflow by hand from the **Actions** tab; it builds and uploads an artifact but creates no release.

**The repository must be public** for Foundry to fetch the manifest. For a private game, either deploy with `vtt/deploy.py` over SSH, or install the zip from a release by hand.

## Licence and credits

See [`LICENSE.md`](LICENSE.md). This is an unofficial work for use with Foundry VTT. The key cites *A Red and Pleasant Land* by page number and reproduces none of its text; you'll need your own copy.
