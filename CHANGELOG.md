# Changelog

## 1.1.0
- **All the default maps are painted now, to the standard of the surface map.** The underground, tower,
  vault and Unfinished were flat placeholder blocks; they are drawn as SVG with flagstone, brick, board
  and packed-earth floors, walls with real painted thickness and a drop shadow, a carved stone lip where
  floor meets rock, warm pools of light at every keyed lamp, and a grit and vignette pass over the whole.
- **Fifty-one rooms are furnished from the key**: the green chair and easels in the Lower Studio, three
  amber vats and the Varnish spread thin across the floor, the table laid for eight with the eighth plate
  turned down, the ice blocks and painted snow, the pillared cistern with its half-sunk boat, the Great
  Grub's mushroom, the Road's iron rails and sleepers and blood-lamps, the coffin berths at the Lidded
  Rest, the vault's paintings hung round the wall with the slit cut in one of them.
- Machines with no SVG rasteriser fall back to the plain render, so the build still works.

## 1.0.2
- **The painter's working rooms now adjoin.** The Lower Studio, Framing Shop, Varnish Room, Livia's
  Dressing Room and the three Inverted Sitting Rooms were joined by short 10-ft corridor stubs, which read
  as dungeon rather than as the working basement of a household. They now share walls, with doorways
  between them, which is also what the key always said. Seven corridor stubs removed, eight doorways added.
  The two genuine passages stay: the tower spiral into the studio, and the short passage down to the
  Inverted Sitting Rooms.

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
