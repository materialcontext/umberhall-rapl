# Changelog

## 1.0.1
- **Walls were offset from the maps.** Scene `padding` was 0.1, and Foundry measures placeables in canvas
  space, which includes that padding. Every wall, pin, light and region was shifted by the padding amount
  (770 x 560 on the Garden, 650 x 500 on Beneath). Padding is now 0; the maps already carry a 3-square margin.
- **Walls sat exactly on the floor edge**, so the painted wall itself fell outside the lit area and never
  showed. Walls are now set 0.18 squares out into the wall they represent, with corners overlapped so light
  cannot leak through the join. Doors move with them, except doors with floor on both sides.

## Unreleased
- Packaged as a GitHub repository: Foundry can install and update from a manifest URL.
- Fixed the release workflow: the pip and npm cache settings needed dependency files that weren't in the repo, so the job failed before building.

## 0.4.0
- Keyed lighting for the underground, the clock tracker and the Quiet Side timer.
- Cross-platform build: Windows, macOS and Linux; deploy over SSH to a hosted Foundry.

## 0.3.0
- The tower, the vault and the Unfinished as scenes; 21 cross-scene teleport links.

## 0.2.0
- Beneath Umberhall as three stacked v14 levels; Dungeon Alchemist build sheets.

## 0.1.0
- The Garden and Quiet Side scenes, the key as linked journals, roll tables, and the first macros.
