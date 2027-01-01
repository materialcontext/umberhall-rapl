# Umberhall: Dungeon Alchemist build guide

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


## Beneath (Undercroft, Cisterns, Pale Road)

Each level is split into two chunks. The 4-square overlap bands at a shared edge are built in **both** chunks, identically enough that a corridor crossing the seam lines up.


### The Undercroft (Worm): 56 × 50 squares

Sheet: `undercroft_A.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| U8 | The Lower Studio | 16, 2 | 14 × 10 | rect | Umber's dark studio, where the full sittings were done: no windows, because many of his sitters couldn't bear one. |
| U10 | The Framing Shop | 30, 2 | 10 × 8 | rect | Benches, mitre saws, gilt, and pots of gesso gone hard. |
| U9 | The Varnish Room | 30, 10 | 10 × 10 | rect | Three vats of varnish, two dry and one full. |
| U1 | The Collapsed Stair | 44, 2 | 6 × 6 | rect | The foot of the manor's grand stair, now a rubble slope from the Burned Hall. |
| U3 | The Servants' Hall | 42, 10 | 12 × 6 | rect | A long table laid for eight: eight chairs, eight plates, eight cups, dust over all. |
| U2 | The Wine Cellar (partly in the next chunk) | 54, 2 | 2 × 6 | rect | Racks, broken glass, and a wine-dark smell. |
| U7 | The Guest Descent | 40, 20 | 10 × 6 | rect | A velvet-walled hall, rotting now, where the Pale House's guests arrived by day. |
| U16 | Livia's Dressing Room | 22, 12 | 8 × 6 | rect | A small, pretty room, untouched by smoke because its door was shut: a dressing table, a wardrobe of dresses, and a tall looking glass. |
| U18 | The Inverted Parlour | 2, 16 | 6 × 6 | rect | The Inverted Sitting Rooms (U18 to U20) are where Umber painted sitters who preferred to hang from the ceiling, and he had the rooms built to suit them. |
| U19 | The Inverted Library | 8, 16 | 6 × 6 | rect | Shelves on every surface, with one-foot paths between them in a grid across floor, walls and ceiling. |
| U20 | The Inverted Model Room | 4, 22 | 8 × 6 | rect | A table-sized model of Umberhall in pasteboard and gingerbread, maze and manor and tower, perfect, mounted on the ceiling. |
| T6 | The Tower Cellar (Worm) | 2, 2 | 10 × 10 | round or octagonal | Below ground: barrels of lamp oil (three are still good), a coal chute, and an iron door across the head of the spiral, which goes on down behind it, 30 ft more, into the… |

Stairs and shafts here: at 44, 26 (to The Pale Road (Pike)).


### The Undercroft (Worm): 56 × 50 squares

Sheet: `undercroft_B.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| U3 | The Servants' Hall (partly in the next chunk) | 0, 10 | 2 × 6 | rect | A long table laid for eight: eight chairs, eight plates, eight cups, dust over all. |
| U2 | The Wine Cellar | 2, 2 | 10 × 6 | rect | Racks, broken glass, and a wine-dark smell. |
| U15 | The Strongroom | 4, 10 | 6 × 6 | rect | Behind the wine rack. |
| U4 | The Kitchen and Bake Oven | 14, 2 | 10 × 8 | rect | A long kitchen with a great copper and a bake oven the size of a wardrobe. |
| U6 | The Stillroom and Laundry | 14, 14 | 10 × 6 | rect | Coppers, drying racks, and a floor drain. |
| U11 | The Cold Passage | 26, 24 | 6 × 6 | rect | A long frosted passage from the laundry to the ice cellar, widening midway into a chamber. |
| U5 | The Ice Cellar | 26, 40 | 10 × 8 | rect | Blocks of ice stacked to the ceiling that have not melted in eleven years. |
| U17 | The Cheese Room and China Closet | 26, 2 | 6 × 6 | rect | Shelves of cheeses, eleven years old and much improved by it, and a closet of porcelain. |
| P9 | The Spade Camp | 44, 28 | 10 × 8 | rect | The bottom of the Hearts' shaft, which comes down from a spoil heap outside the maze's north-east wall. |

Stairs and shafts here: at 22, 20 (to The Root Cisterns); at 50, 36 (to The Pale Road (Pike)).


### The Root Cisterns: 42 × 51 squares

Sheet: `cisterns_A.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| R2 | The Great Cistern (partly in the next chunk) | 29, 25 | 13 × 14 | rect | A pillared brick hall, 90 by 70 ft, full of dark water. |
| R3 | The Root Gallery | 7, 17 | 14 × 8 | rect | A long low gallery where the hedges' roots hang through the ceiling like curtains. |
| R6 | The Grub Nursery | 7, 29 | 10 × 6 | rect | A soft-walled cave chewed out of the earth, full of root-grubs gnawing the hedge-roots. |
| R7 | The Overflow Culvert | 35, 41 | 6 × 4 | rect | A chamber where excess water spills south through a brick culvert into the Crossroads, where it crosses the Road. |
| R11 | The Water House Hide (partly in the next chunk) | 37, 17 | 5 × 6 | rect | A dry chamber behind the rippling wall, lit by pale fungus, where 1d3 Colorless Pawns keep a survey of the cisterns. |

Stairs and shafts here: at 2, 42 (to The Pale Road (Pike)); at 38, 48 (to The Pale Road (Pike)).


### The Root Cisterns: 41 × 51 squares

Sheet: `cisterns_B.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| R1 | The Well Bottom | 9, 25 | 4 × 4 | rect | The foot of the well from M18: a brick shaft opening into an alcove of the Great Cistern. |
| R2 | The Great Cistern (partly in the next chunk) | 0, 25 | 9 × 14 | rect | A pillared brick hall, 90 by 70 ft, full of dark water. |
| R5 | The Sluice Room | 13, 31 | 6 × 6 | rect | A cramped room of gears, chains and two great wheels. |
| R8 | The Laundry Culvert | 13, 13 | 6 × 6 | rect | A junction of three culverts: up to the Laundry drain, south to the Sluice Room, and east beneath the cold passage to the Rath Warren. |
| R4 | The Rath Warren | 29, 5 | 10 × 10 | rect | A warm, stinking burrow-room under the Wallow, with a sow and 2d4 shoats on a 1 to 3 in 6. |
| R7 | The Overflow Culvert (partly in the next chunk) | 0, 41 | 3 × 4 | rect | A chamber where excess water spills south through a brick culvert into the Crossroads, where it crosses the Road. |
| R9 | The Pickle Well | 17, 19 | 4 × 4 | rect | The bottom of the shaft from M25: a round brick chamber, and above a waist-deep pool of brine, ledges crowded with blankets, jars and five children. |
| R11 | The Water House Hide (partly in the next chunk) | 0, 17 | 7 × 6 | rect | A dry chamber behind the rippling wall, lit by pale fungus, where 1d3 Colorless Pawns keep a survey of the cisterns. |

Stairs and shafts here: at 16, 2 (to The Undercroft (Worm)).


### The Pale Road (Pike): 62 × 67 squares

Sheet: `road_A.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| P18 | The Tea Siding | 48, 51 | 8 × 6 | rect | A coffin-cart siding laid for a tea party that has just ended: cups still warm, jam on the cloth, a chair pushed back. |
| P19 | The Red King's Glass | 12, 33 | 4 × 4 | rect | A narrow room off the Sun-Trap with a tall mirror in a cage of red iron: a hunting glass in the Red King's network. |
| P11 | The Forest Turn | 4, 29 | 6 × 8 | rect | The Road bends north-west here, and brick gives way to roots. |
| P15 | The Sun-Trap | 16, 33 | 8 × 8 | rect | A shaft 60 ft up to the grate in the Cat Hedge, lined with six silver mirrors set to throw the noon sun down onto the Road. |
| P1 | The Umberhall Spur Gate | 42, 35 | 10 × 6 | rect | The foot of the guest ramp from U7: an iron gate bearing the Umber crest, a carriage-turn, and a bell-pull. |
| P4 | The Tollhouse | 8, 51 | 8 × 6 | rect | Old Ceruse, a Pale Pawn of the eighth rank with lead-white skin and a patient appetite (HP 13, grapple +8, charm, bite; Mor 9), keeps the toll: 1 gp per living head, or a… |
| P7 | The Pawns' Barracks | 22, 51 | 10 × 8 | rect | Bunks, a stove, and 2d6 Pale Pawns off duty, in wide ruffs, eating pastries soaked in blood and white wine. |
| P5 | The Post Station | 38, 51 | 8 × 6 | rect | Pigeonholes to the ceiling, a sorting table, and Postmaster Wick, a Pale Pawn in spectacles. |

Stairs and shafts here: at 24, 36 (to The Root Cisterns); at 58, 42 (to The Root Cisterns); at 46, 2 (to The Undercroft (Worm)).


### The Pale Road (Pike): 62 × 67 squares

Sheet: `road_B.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| P17 | The Merchant | 36, 35 | 4 × 6 | rect | A shop door in the tunnel wall, a bell, and a sign: PASK, GENERAL MERCHANT. |
| P8 | The Night-Horse Stable | 10, 35 | 10 × 6 | rect | Four stalls, four black horses with no echo to their hooves, and tack. |
| P6 | The Blood Cistern | 26, 35 | 8 × 6 | rect | A round, chilled reservoir of blood for travellers, and lolling in it, chin-deep, is Ebbet, a Pale Rook. |
| P3 | The Lidded Rest | 10, 51 | 14 × 8 | rect | A coffin-inn: lidded berths, a bar, a stove, and Footmen in Livery serving. |
| P12 | The Shrine of the Sunless Saint | 28, 51 | 6 × 6 | rect | A niche with a lamp that never goes out, and offerings of teeth and coins (22 gp). |
| P14 | The Mile-House | 38, 51 | 8 × 6 | rect | An abandoned waystation. |

Stairs and shafts here: at 0, 42 (to The Root Cisterns); at 46, 12 (to The Undercroft (Worm)).


## The North-Light Tower

Build **one** Dungeon Alchemist map with five floors stacked on the same footprint: an octagon 10 × 10 squares with 3-square corners cut (round is fine too). Put the spiral stair in the north-east quarter on every floor, and on floor 2 add the stone gallery bridge running 8 squares east from a door on the east side. The bridge ends in a broken edge, not a wall. Floor 4 is the roof: a low parapet, a weathervane, and an open trapdoor over the ladder.


### T1 Coach Room (Toad): 14 × 14 squares

Sheet: `tower_t1.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| T1 | Coach Room (Toad) | 2, 2 | 10 × 10 | octagon | Ground floor, round, with a door onto the maze court (walks to M6 and M7). |

Stairs and shafts here: at 10, 4 (to T2 Colour Store (Pig), T3 Studio and T4 Bridge (Wolf), T5 Camera Obscura (Stag)); at 4, 10 (to T5 Camera Obscura (Stag)).


### T2 Colour Store (Pig): 14 × 14 squares

Sheet: `tower_t2.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| T2 | The Colour Store (Pig) | 2, 2 | 10 × 10 | octagon | Shelves of jars and bladders. |

Stairs and shafts here: at 10, 4 (to T1 Coach Room (Toad), T3 Studio and T4 Bridge (Wolf), T5 Camera Obscura (Stag)).


### T3 Studio and T4 Bridge (Wolf): 22 × 14 squares

Sheet: `tower_t3.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| T3 | The North-Light Studio (Wolf) | 2, 2 | 10 × 10 | octagon | A tall room under a slanted skylight, full of easels. |
| T4 | The Gallery Bridge (Wolf) | 12, 6 | 8 × 2 | bridge (breaks off at the east end) | A stone gallery that once linked the tower to the manor's upper floor, now broken off forty feet out, with a 40 ft gap to the top of the chimney stack. |

Stairs and shafts here: at 10, 4 (to T1 Coach Room (Toad), T2 Colour Store (Pig), T5 Camera Obscura (Stag)).


### T5 Camera Obscura (Stag): 14 × 14 squares

Sheet: `tower_t5.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| T5 | The Camera Obscura (Stag) | 2, 2 | 10 × 10 | octagon | The tower top: a dark round room with a white table under a lens in the roof. |

Stairs and shafts here: at 10, 4 (to T1 Coach Room (Toad), T2 Colour Store (Pig), T3 Studio and T4 Bridge (Wolf)); at 4, 6 (to T7 Crow Parapet (Crow)); at 4, 10 (to T1 Coach Room (Toad)).


### T7 Crow Parapet (Crow): 14 × 14 squares

Sheet: `tower_t7.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| T7 | The Crow Parapet (Crow) | 2, 2 | 10 × 10 | octagon, open roof | The roof leads: a low parapet, a weathervane shaped like a heron, and the best view in Umberhall. |

Stairs and shafts here: at 4, 6 (to T5 Camera Obscura (Stag)).


## The Vault

A long, narrow build: the stair comes down from the south, the portrait gallery runs north, and the round vault sits at the top. Hang seven blackened portraits along the gallery walls.


### The Vault (Mole): 18 × 66 squares

Sheet: `vault.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| U14 | The Vault | 2, 2 | 14 × 13 | octagon | A round, dry room holding the paintings Umber could not sell because they were still holding something. |
| U13 | The Vault Door | 6, 15 | 6 × 5 | rect | An iron door sealed with the Pale House seal in wax and blood, with a copy of Vetch's lien notice nailed beside it. |
| U12 | The Stair of Sittings | 8, 20 | 2 × 37 | gallery, with a stair (6,56 4x7) at its south end | The dial plate sinks and turns into a stair, which descends 40 ft and then runs as a long gallery 200 ft north, ending beneath the Servants' Hall. |


## The Unfinished

Build it plainly and furnish it like the real manor. The pipeline repaints each room afterwards: **X1** brown underpainting, **X2** greys, **X3** layered and ghosted, **X4** blank gesso, **X5** raw linen, **X7** muted battle paintings, and everything between them charcoal on paper. **X6, the Studio That Was, keeps its full Dungeon Alchemist colour**, so dress it as a real painter's studio: easels, the green chair, a clock.


### The Unfinished: 52 × 41 squares

Sheet: `unfinished.png`. Rooms are listed as local x, y (top-left corner), then width × height, in squares.

| Area | Name | x, y | w × h | Shape | Look (from the key) |
|---|---|---|---|---|---|
| X1 | The Underpainting | 2, 2 | 10 × 8 | underpainting | A room of Umberhall laid in with brown paint and no detail: a table-shaped mass, a window-shaped lighter patch, a door-shaped darker one. |
| X2 | The Grisaille Gallery | 15, 2 | 22 × 7 | grisaille | The manor's portrait gallery as it was before the fire, painted entirely in greys. |
| X7 | The Battle Canvases | 40, 2 | 10 × 6 | battle | A long narrow room hung floor to ceiling with enormous paintings of the Slow War: armies in the red night, a croquet match played with cavalry, a battle frozen mid-charge… |
| X6 | The Studio That Was | 2, 18 | 11 × 9 | colour | The North-Light Studio on the night of the fire, painted in full colour: easels, the green chair, smoke under the door, a clock that never reaches midnight. |
| X3 | The Pentimento | 17, 16 | 12 × 9 | pentimento | A room painted over many times: a nursery over a study over a chapel, the older rooms showing through where the paint is thin. |
| X4 | The Gesso | 33, 15 | 16 × 13 | gesso | Blank primed white in every direction, and the Gesso fog rolling across it. |
| X5 | The Back of the Canvas | 35, 32 | 12 × 7 | linen | Enormous wooden stretcher bars, tacks the size of tent pegs, and walls of raw linen lit from the other side. |
