# Changelog

## 2.0.0
- **Every creature is an `npc` now, and that is the breaking part.** The seventy-two actors this module
  ships were `character`s, because when they were written the system had no other kind. They carried an
  inventory, a skills block, a torch and a wound tracker that none of them would ever use, and they
  derived their combat numbers the way a player character does — attack from a class level, defence from
  the armour in a bag. A creature has neither. They print both into `system.opposition` instead, which is
  what the contest reads first.
- **Quest objectives import again.** Every objective page was typed `glog2d6.objective`, and Foundry read
  that prefix the way it is meant to be read — as a module's namespace — went looking for a module called
  glog2d6, found a system instead, and refused the page: *"is not a valid type for the JournalEntryPage
  Document class \[No packages detected]"*, once per page, on every import. A system's own subtypes keep
  the bare name the manifest declares. All 206 objective pages now carry `objective`, and the fix needs the
  matching glog2d6 system, which names the type the same way.
- **A world that already holds the old copies will hold both.** Re-importing never replaced anything; it
  added. Run **Umberhall: List Duplicates** to see what is doubled and **Umberhall: Remove Duplicates** to
  clear it, or let an import do it — the prune runs automatically before the folders are tidied. It only
  touches documents this module shipped; anything you made or renamed is left alone.
- **Morale and defence exist at last.** Both were authored for every creature in the key and neither
  reached the sheet: one generator kept them in a flag and a line of description text, the other kept
  neither, so twenty-one creatures had no nerve recorded anywhere a rule could find it. All seventy-two
  now carry a morale score the GM can roll against and a defence the contest can use.
- **Eleven who were never in the module at all.** The Baron, The Collector, Lady Veridical, The Siren,
  Vermeil, B. L. Mote, Emilia S. Crowe, The Baliff, The Lodger, The Perfectly Ordinary Bird and The
  Physician existed only as actors in one world. They are generated now, with their descriptions and
  features intact, their attack and defence worked out from level, Dex and features, and protection
  written for each — a castellan in red-edged livery should not be defending at nothing.
- **Fifty-one of them declare what kind of audience they are**, which is what a reaction roll matches on.
  Without it a soldier's hard-won standing with enlisted men and commoners counts for nothing against
  anybody here. The twenty-one left blank are monsters: a Mome Rath has no standing to appeal to.
- Pawns and Spades defend at 2 rather than 1, Postmaster Wick at 2 rather than nothing, and The Varnish
  at 1, because it moves.
- `module_build/inspect-pack.mjs` reads a compiled pack without writing to it. The obvious way truncates
  the pack, which is how one was lost while this release was being put together.

## 1.16.0
- **A second hedge maze, and nothing like the first one: the Nine Banks**, in the Baron's square, high on the
  Heart Queen's own mountain. Nineteen keyed banks, a new scene, and a maze that is dug rather than planted:
  a surveyed grid of drainage dykes, fifteen plots by eight, where you walk the bank crowns and every wall is
  twenty feet of moving water.
- **No vampire can stand in it.** The square is braided with rivers and nothing that cannot cross running water
  has set foot on the shelf above ground in living memory. Their one road in is the underground complex, which
  comes up at the cellar head beyond the Breach, and that single fact is what the whole region is for.
- **Evidence of every mundane visitor in the module is somewhere in these channels** — the ten arrivals from the
  party's world and the sixteen living newcomers — because water sorts things and nobody has ever sorted the
  water. Crane's funk hole with a second soldier's initials in it; the child of 1871's boot and hopscotch; the
  1789 duellist's flask and the ball still in the coping; the first map of the maze drawn on the back of a
  Baedeker; the tintype's case with a return ticket in the lid.
- **Hythe's ledger is the index.** Two hundred and sixty years of water levels in four volumes, with *irreg.*
  in the margin whenever the reading was wrong. Five keepers thought they were recording otters. The register
  table turns a date into a bank, and the bank into a person.
- **Three ways out, one of them hidden:** the Carriage Stile west to Lammas Hall, the Breach east to the cellar
  head and the stair down, and a brick culvert under the sluice that is only dry when the gauge is low and the
  paddle is down — which is also the only hole in the one wall this square has ever had.
- **The gauge changes the maze's shape.** Four water levels, five fords that are shut on the map and open in a
  drought, a plank bridge and a ford as the only two crossings of the Main Drain, and three macros: *The Gauge*,
  *Walk the Banks* and *Wind the Sluice*. The pointcrawl's 45 walks are generated from the same carve that draws
  the map, so the table and the map cannot disagree.
- New: the **Nine Banks wound table** (what a drained meadow does to a person), a **Banks noise table**,
  **encounter** and **hazard** tables of its own with no vampire anywhere on them, **six quests** that cannot be
  solved by fighting, and **Mr Hythe, Sluice-Keeper**, who has done this job since he was thirteen and does not
  know what he has been keeping.
- Under the hood: the renderer can now paint outdoors — water backgrounds, turf floors and living hedge for
  walls — through three new style keys, a flowing-water texture filter, and decor clipped to the floor.

## 1.12.0
- **Every wound table now has ten results**, up from six: 66 tables, 660 wounds. The die reads finely, band by
  band, from 1d6 plus the damage taken past 0 HP, so a scratch and a killing blow land in different places.
- **Twelve new tables for the characters who shaped this module**: Vermeil, Vetch, Perdita, Veridical, Rook, the
  Siren, the Bird, the Lodger, the Collector, Mote, Mirch and Lord Oswin. Most of them would rather not fight,
  so their wounds are largely what it costs to have been near them: Vermeil weeping while he hits you, Vetch's
  lien served and his shadow's work, Perdita's glove and her seated duel, Veridical saying the true thing in
  front of everyone, the Collector's chalk tally and her receipt, the Lodger's cat knowing you now, and Oswin's
  understudy, who has been learning your walk and your voice.
- Oswin's actor inflicts from his own table; the other eleven are there for the sheets you brought.

## 1.11.0
- **A wound table for every character in A Red and Pleasant Land**: all 47 creatures and people in the bestiary,
  41 of them new, 324 wounds in all. Each is unique to the thing that inflicts it. The Heart Queen makes you crawl
  and turns your own spells back on you; the Hatter steals a round of your life or ages you a year; the Duchess
  turns one hand into a trotter out of mercy; the Red Rook's riddles hurt when you give up; the Sphinx tells you
  something true about yourself; the Jabberwock's snicker-snack takes a limb; the Unicorn stakes you as if you were
  one of them.
- Vampires keep a slot or two for plain violence where their strength matters, such as a king who throws you into
  a wall one-handed, or a queen who breaks a collarbone with one hand, but most of their wounds are their own:
  retreat forms, charms, tattoos, tithes, taxes and verdicts.
- Every book character in this module now inflicts from its own table. The generic Vampire and Beast tables stay
  for your own creatures; here only the bats, rats, eels and root-grubs, which the book does not describe, use Beast.

## 1.10.1
- **The Turning is part of every vampire bite, not a wound.** It is gone from the Vampire wound table and written
  into the Vampire Bite feature on all eleven vampires: anyone who dies of a bite rises in its house, whatever
  wound it left.
- Its place at the bottom of the table is taken by *Opened to the Spine*: the throat torn open to the bone, and
  the vampire drinking with its face inside the wound. Two wounds, death on a failed save, no healing or speech
  above a whisper until a doctor closes it, and a scar that pulls the head aside for life.
- *Opened at the Neck* becomes *Torn at the Wrist*, so the table does not open the throat twice.

## 1.10.0
- **Wounds, for glog2d6's new wound system.** Thirteen wound tables, 78 authored wounds. In the system a
  creature's table is what it does *to* you, named in the Inflicts From field on its sheet, so each creature now
  leaves marks of its own: two neat holes at the throat that itch when a vampire is near; a finger trimmed off
  by the Mourning Shears and dropped among the clippings; a tove that came for one particular organ; varnish
  set hard in the joints; charcoal that draws on you instead of cutting you, and at worst leaves you a Study.
- A default **Vampire** table and a default **Beast** table, plus eleven of their own for the Shears, the
  toves, the hedge-wasps, the Cinderlings, the Varnish, the Studies, the Pudding, the Great Grub, the Red Pawns'
  needle legs, the Water House's lamprey mouths and Ebbet's morningstar. People with ordinary weapons stay on the
  world default.
- Every table rolls 1d6 plus the damage taken past 0 HP, so severity follows the blow: a scratch never turns
  you, and The Turning needs six past zero.
- Effects use only what the system reads: stat reductions, movement caps, no or slow healing, broken sleep,
  staying conscious in combat, death on a failed save, and wounds that only heal on revenge, from a doctor or
  with a prosthetic. The wounds are in a new compendium, Umberhall: Wounds, and there is a journal to read them.

## 1.9.0
- **Ten random tables matching the book's**, each with the same die and job as its original in the Tables &
  Resources chapter but written for Umberhall, so every result points at a place or person that exists here:
  Hooks, Duel Injuries, Events in the Slow War, Pale House Taxes, I Search the Body (with the book's
  cross-it-out convention), What Are They Doing?, Where Have You Been? (for missed sessions), Maze
  Complications, Undercroft Perplexities, and Things in the Hedges. 186 entries.
- They are roll tables, and also a journal, Umberhall 11: Random Tables, with a page per table and a link on
  each that rolls the real thing.
- The Pale House Taxes feature now points at the new taxes table, so a bored pawn has something to levy.

## 1.8.0
- **Every non-stat feature in the book's bestiary is now a feature item**: 219 of them across 51 creatures
  and families, from the Cheshire Cat's partial vanishing and the Hatter's drunken timecraft to the Red Rook's
  riddle hold, the Jabberwock's burble and the Unicorn walking out from behind a different tree. They are in
  a new compendium, A Red and Pleasant Land: Features, filed one folder per creature, for building your own.
- The shared rules from Vampires in General are features too: the bite, staking through the heart and the
  +2 per restrained limb, sunlight and garlic and holy water, how a victim rises and the 42 hours to save
  them, the Ritual of Unbinding, and what separates a Voivodjan vampire from a Nephilidian one.
- The module's own actors carry the features that apply to them. Where an actor already had its own
  version, the book's replaces it only if it says the same thing; Ebbet stays left-handed, and Madder keeps
  her own lobster.
- All text is paraphrased, with the book's page and creature cited, so you will want your copy to hand.

## 1.7.0
- **Someone is in the maze every day who does not belong there.** A new clock deals one visitor a day from
  a list of eight, without repeats until all eight have been used: Vetch's shadow pacing the walks with no
  Vetch attached to it, Perdita choosing her ground in the Long Allée, Veridical paying respects among the
  roses, the Bird refusing Oswin's commission out loud to nobody, the Collector chalking which holes lead
  onto the Road, Mote hiding in the Ice House, Madder come up to look at the wicket herself, and Oswin
  walking the maze with a measuring eye because it is a venue.
- The Clocks macro deals and reports the visitor each morning and shows who is here on its status panel;
  the same list is a roll table, Umberhall: Today's Visitor, if you would rather roll it.
- Four things they leave behind are items: the Bird's feather, Perdita's glove, the Collector's chalk and
  Madder's flag of truce, each of which does something on the Road or at the cutting.

## 1.6.1
- **Fixed: imported actors and items landed beside their folders instead of inside them.** Three things now
  guarantee the structure. Every shipped document carries a module flag; the two compendia carry their own
  folder documents, so Import All Content keeps the structure; and after an Adventure import the module
  files any stray of its own into the right folder, creating it if core did not.
- Added a macro, **Umberhall: File Into Folders**, which does the same thing on demand. Run it once if
  anything is already loose in your world from an earlier import.

## 1.6.0
- **Fixed: the actors and items never arrived in the world.** The manifest never said which system the
  module was for. Foundry drops system-specific documents from a pack that does not declare one, which is
  why the scenes, journals, tables and macros all imported and the cast silently did not. The module now
  declares a relationship to glog2d6 and names the system on every pack.
- **The cast also ships as two browsable compendia**, Umberhall: Bestiary and Umberhall: Loot, so the
  creatures and treasure can be dragged straight onto a scene or a sheet without importing the Adventure
  at all, and as a second route in case the Adventure import misbehaves.

## 1.5.0
- **The cast uses the ordinary character sheet.** They were npc-type actors, which in this system carries
  only hit points, attributes and a description, so every number sat in prose. They are characters now and
  the sheet does the work: attack is 2d6 + level + bonus, defence is a rolled 2d6 + armour + Dex, and damage
  is the weapon die plus the margin, exactly as the system computes it for a player.
- Each creature's Def from the key became a piece of worn armour worth Def minus whatever its Dex already
  gives, so the Defend button shows the number the key promises. Attack bonuses are split between level and
  the manual bonus, and a creature's weaker attacks carry an attack penalty against its best one.
- Movement is converted to the system's scale, social NPCs have reaction, diplomacy and intimidate bonuses,
  and each has a class line: Vampire, Ordinary, Ooze, Garden Tool, Impresario.

## 1.4.0
- **Forty actors and seventy-two items.** Every creature and named person the party can meet is now a
  glog2d6 NPC with attributes on the system's own 2-12 curve, its modifiers calculated the way the system
  calculates them, hit points, and its abilities as feature items: the Mourning Shears' blindness to
  anyone posed and still, the Raths feeding on failure, the tove's surprise strike and its cheese, the
  Pudding splitting on anything that is not porcelain, the Pale House's vampire frailties, the Rabbit's
  notebook, the Sleeper's teapots.
- Book creatures are cut to roughly half their printed hit dice, with the printed values quoted in each
  description so you can scale back up.
- Everything the party can carry out is an Item, from the chapel plate and the silver palette knife to
  Private Crane's paybook, the children's hoard, Oswin's Script and the napkin from the Hatter's tea.

## 1.3.0
- **Lord Oswin and his venue are in.** He was only a topiary before: a man mid-bow in Vermeil's
  forty-seventh hedge, with a foreclusion hanging over him and nothing behind it. He now has his eight-area
  venue south of the Crossroads (O1-O8), reached by the Road's south spur, with the hall laid for a dinner
  that is also a coronation that is also a trial.
- The deadlock is keyed: Oswin needs Veridical as a performer who does not know she is performing, and the
  Bird will not carry an invitation that lies, so the party is the only way through it.
- The Script is in the Property Store, and reading it costs an INT save (target 10) or you are in the
  production. The Siren's always-tomorrow box turns out to be his, and he has never heard it.

## 1.2.0
- **Real materials.** Floors, walls and living rock are now filter-generated surfaces rather than drawn
  shapes: Perlin noise (feTurbulence) lit by feDiffuseLighting for stone, plaster and packed earth;
  anisotropic noise for wood and cloth fibre; added feSpecularLighting for water, ice and varnish.
- **The rasteriser changed to resvg.** CairoSVG implements only feOffset, feBlend and feFlood, so every
  texture filter, and the wall drop-shadow blur we already had, was being silently dropped. The build
  prefers resvg, falls back to CairoSVG, and falls back again to plain drawn patterns if neither can run
  filters, so it still works anywhere.
- **Textures are baked into seamless tiles** rather than run live: a full-canvas filter chain took 4.5
  minutes per level, tiling a baked 512-pixel tile takes about 80 seconds. The tiles are folded at the
  edges so they join invisibly, which stitchTiles alone does not achieve once lighting is involved.
- **Room shapes are real geometry now (Shapely).** Floor materials clip to the actual union of a room's
  squares, so the octagonal tower rooms and the round vault no longer show their bounding-box corners.
- **Fixed non-reproducible art.** Texture seeds came from Python's `hash()`, which is salted per process,
  so every build produced different noise and never hit the render cache. Seeds are CRC32 now: the same
  map renders identically every time, and a rebuild takes two minutes instead of twenty.

## 1.12.0
- **Every wound table now has ten results**, up from six: 66 tables, 660 wounds. The die reads finely, band by
  band, from 1d6 plus the damage taken past 0 HP, so a scratch and a killing blow land in different places.
- **Twelve new tables for the characters who shaped this module**: Vermeil, Vetch, Perdita, Veridical, Rook, the
  Siren, the Bird, the Lodger, the Collector, Mote, Mirch and Lord Oswin. Most of them would rather not fight,
  so their wounds are largely what it costs to have been near them: Vermeil weeping while he hits you, Vetch's
  lien served and his shadow's work, Perdita's glove and her seated duel, Veridical saying the true thing in
  front of everyone, the Collector's chalk tally and her receipt, the Lodger's cat knowing you now, and Oswin's
  understudy, who has been learning your walk and your voice.
- Oswin's actor inflicts from his own table; the other eleven are there for the sheets you brought.

## 1.11.0
- **A wound table for every character in A Red and Pleasant Land**: all 47 creatures and people in the bestiary,
  41 of them new, 324 wounds in all. Each is unique to the thing that inflicts it. The Heart Queen makes you crawl
  and turns your own spells back on you; the Hatter steals a round of your life or ages you a year; the Duchess
  turns one hand into a trotter out of mercy; the Red Rook's riddles hurt when you give up; the Sphinx tells you
  something true about yourself; the Jabberwock's snicker-snack takes a limb; the Unicorn stakes you as if you were
  one of them.
- Vampires keep a slot or two for plain violence where their strength matters, such as a king who throws you into
  a wall one-handed, or a queen who breaks a collarbone with one hand, but most of their wounds are their own:
  retreat forms, charms, tattoos, tithes, taxes and verdicts.
- Every book character in this module now inflicts from its own table. The generic Vampire and Beast tables stay
  for your own creatures; here only the bats, rats, eels and root-grubs, which the book does not describe, use Beast.

## 1.10.1
- **The Turning is part of every vampire bite, not a wound.** It is gone from the Vampire wound table and written
  into the Vampire Bite feature on all eleven vampires: anyone who dies of a bite rises in its house, whatever
  wound it left.
- Its place at the bottom of the table is taken by *Opened to the Spine*: the throat torn open to the bone, and
  the vampire drinking with its face inside the wound. Two wounds, death on a failed save, no healing or speech
  above a whisper until a doctor closes it, and a scar that pulls the head aside for life.
- *Opened at the Neck* becomes *Torn at the Wrist*, so the table does not open the throat twice.

## 1.10.0
- **Wounds, for glog2d6's new wound system.** Thirteen wound tables, 78 authored wounds. In the system a
  creature's table is what it does *to* you, named in the Inflicts From field on its sheet, so each creature now
  leaves marks of its own: two neat holes at the throat that itch when a vampire is near; a finger trimmed off
  by the Mourning Shears and dropped among the clippings; a tove that came for one particular organ; varnish
  set hard in the joints; charcoal that draws on you instead of cutting you, and at worst leaves you a Study.
- A default **Vampire** table and a default **Beast** table, plus eleven of their own for the Shears, the
  toves, the hedge-wasps, the Cinderlings, the Varnish, the Studies, the Pudding, the Great Grub, the Red Pawns'
  needle legs, the Water House's lamprey mouths and Ebbet's morningstar. People with ordinary weapons stay on the
  world default.
- Every table rolls 1d6 plus the damage taken past 0 HP, so severity follows the blow: a scratch never turns
  you, and The Turning needs six past zero.
- Effects use only what the system reads: stat reductions, movement caps, no or slow healing, broken sleep,
  staying conscious in combat, death on a failed save, and wounds that only heal on revenge, from a doctor or
  with a prosthetic. The wounds are in a new compendium, Umberhall: Wounds, and there is a journal to read them.

## 1.9.0
- **Ten random tables matching the book's**, each with the same die and job as its original in the Tables &
  Resources chapter but written for Umberhall, so every result points at a place or person that exists here:
  Hooks, Duel Injuries, Events in the Slow War, Pale House Taxes, I Search the Body (with the book's
  cross-it-out convention), What Are They Doing?, Where Have You Been? (for missed sessions), Maze
  Complications, Undercroft Perplexities, and Things in the Hedges. 186 entries.
- They are roll tables, and also a journal, Umberhall 11: Random Tables, with a page per table and a link on
  each that rolls the real thing.
- The Pale House Taxes feature now points at the new taxes table, so a bored pawn has something to levy.

## 1.8.0
- **Every non-stat feature in the book's bestiary is now a feature item**: 219 of them across 51 creatures
  and families, from the Cheshire Cat's partial vanishing and the Hatter's drunken timecraft to the Red Rook's
  riddle hold, the Jabberwock's burble and the Unicorn walking out from behind a different tree. They are in
  a new compendium, A Red and Pleasant Land: Features, filed one folder per creature, for building your own.
- The shared rules from Vampires in General are features too: the bite, staking through the heart and the
  +2 per restrained limb, sunlight and garlic and holy water, how a victim rises and the 42 hours to save
  them, the Ritual of Unbinding, and what separates a Voivodjan vampire from a Nephilidian one.
- The module's own actors carry the features that apply to them. Where an actor already had its own
  version, the book's replaces it only if it says the same thing; Ebbet stays left-handed, and Madder keeps
  her own lobster.
- All text is paraphrased, with the book's page and creature cited, so you will want your copy to hand.

## 1.7.0
- **Someone is in the maze every day who does not belong there.** A new clock deals one visitor a day from
  a list of eight, without repeats until all eight have been used: Vetch's shadow pacing the walks with no
  Vetch attached to it, Perdita choosing her ground in the Long Allée, Veridical paying respects among the
  roses, the Bird refusing Oswin's commission out loud to nobody, the Collector chalking which holes lead
  onto the Road, Mote hiding in the Ice House, Madder come up to look at the wicket herself, and Oswin
  walking the maze with a measuring eye because it is a venue.
- The Clocks macro deals and reports the visitor each morning and shows who is here on its status panel;
  the same list is a roll table, Umberhall: Today's Visitor, if you would rather roll it.
- Four things they leave behind are items: the Bird's feather, Perdita's glove, the Collector's chalk and
  Madder's flag of truce, each of which does something on the Road or at the cutting.

## 1.6.1
- **Fixed: imported actors and items landed beside their folders instead of inside them.** Three things now
  guarantee the structure. Every shipped document carries a module flag; the two compendia carry their own
  folder documents, so Import All Content keeps the structure; and after an Adventure import the module
  files any stray of its own into the right folder, creating it if core did not.
- Added a macro, **Umberhall: File Into Folders**, which does the same thing on demand. Run it once if
  anything is already loose in your world from an earlier import.

## 1.6.0
- **Fixed: the actors and items never arrived in the world.** The manifest never said which system the
  module was for. Foundry drops system-specific documents from a pack that does not declare one, which is
  why the scenes, journals, tables and macros all imported and the cast silently did not. The module now
  declares a relationship to glog2d6 and names the system on every pack.
- **The cast also ships as two browsable compendia**, Umberhall: Bestiary and Umberhall: Loot, so the
  creatures and treasure can be dragged straight onto a scene or a sheet without importing the Adventure
  at all, and as a second route in case the Adventure import misbehaves.

## 1.5.0
- **The cast uses the ordinary character sheet.** They were npc-type actors, which in this system carries
  only hit points, attributes and a description, so every number sat in prose. They are characters now and
  the sheet does the work: attack is 2d6 + level + bonus, defence is a rolled 2d6 + armour + Dex, and damage
  is the weapon die plus the margin, exactly as the system computes it for a player.
- Each creature's Def from the key became a piece of worn armour worth Def minus whatever its Dex already
  gives, so the Defend button shows the number the key promises. Attack bonuses are split between level and
  the manual bonus, and a creature's weaker attacks carry an attack penalty against its best one.
- Movement is converted to the system's scale, social NPCs have reaction, diplomacy and intimidate bonuses,
  and each has a class line: Vampire, Ordinary, Ooze, Garden Tool, Impresario.

## 1.4.0
- **Forty actors and seventy-two items.** Every creature and named person the party can meet is now a
  glog2d6 NPC with attributes on the system's own 2-12 curve, its modifiers calculated the way the system
  calculates them, hit points, and its abilities as feature items: the Mourning Shears' blindness to
  anyone posed and still, the Raths feeding on failure, the tove's surprise strike and its cheese, the
  Pudding splitting on anything that is not porcelain, the Pale House's vampire frailties, the Rabbit's
  notebook, the Sleeper's teapots.
- Book creatures are cut to roughly half their printed hit dice, with the printed values quoted in each
  description so you can scale back up.
- Everything the party can carry out is an Item, from the chapel plate and the silver palette knife to
  Private Crane's paybook, the children's hoard, Oswin's Script and the napkin from the Hatter's tea.

## 1.3.0
- **Lord Oswin and his venue are in.** He was only a topiary before: a man mid-bow in Vermeil's
  forty-seventh hedge, with a foreclusion hanging over him and nothing behind it. He now has his eight-area
  venue south of the Crossroads (O1-O8), reached by the Road's south spur, with the hall laid for a dinner
  that is also a coronation that is also a trial.
- The deadlock is keyed: Oswin needs Veridical as a performer who does not know she is performing, and the
  Bird will not carry an invitation that lies, so the party is the only way through it.
- The Script is in the Property Store, and reading it costs an INT save (target 10) or you are in the
  production. The Siren's always-tomorrow box turns out to be his, and he has never heard it.

## 1.2.0
- **Filter-based texture.** Materials are now generated with feTurbulence driving feDiffuseLighting and
  feSpecularLighting, rather than drawn as tiled shapes: gritty stone, plaster, clodded earth, rippled
  water, ice with a sheen, and anisotropic wood grain that runs along the plank. A paper-grain and
  damp-staining grade goes over the whole map.
- **resvg replaces CairoSVG as the preferred rasteriser.** CairoSVG supports only feOffset, feBlend and
  feFlood, so every filter above was silently dropped by it, including the blur on the wall shadows.
  Builds without a filter-capable rasteriser fall back to the old flat patterns and say so.
- **Textures are baked once into seamless tiles, then repeated.** A live full-canvas filter chain took
  272 seconds for one level; baking takes about a second per material and the level renders in 83.
  Tiles are folded with a cross-fade so they join invisibly, which stitchTiles alone does not achieve
  once the lighting primitives are in the chain.
- **Room shapes are real geometry now (Shapely).** Floor materials clip to the union of a room's floor
  cells, so the octagonal tower rooms and the round vault no longer show their bounding boxes.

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
