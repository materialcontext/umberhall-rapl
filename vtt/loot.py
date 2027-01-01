"""Every item the party can take out of Umberhall, as glog2d6 Items.

gear: (name, where, value_gp, slots, description, img, qty)
weapon/armor/other types are given explicitly. Values are in gold, per the Voivodjan standard (RPL p.23).
"""
G = "gear"

LOOT = [
# ---------------------------------------------------------------- the maze and the ruin
("Vermeil's Oil Can", G, "M2", 2, 1, "A long-spouted can of clean oil. Oil in the Mourning Shears' pivot seizes it for 1d6 rounds.",
 "icons/consumables/potions/bottle-conical-corked-labeled-orange.webp", 1),
("Vermeil's Clippers", "weapon", "M2", 3, 1, "Ordinary garden clippers, and very sharp. Damage 1d4.",
 "icons/tools/scribal/scissors-steel.webp", 1),
("Wheel of Hard Cheese", G, "M2 / U17", 5, 1, "A wedge is cut from it every day. The rind goes to the toves at the sundial; "
 "while cheese lies at the pilaster's foot, nobody at the dial is struck.", "icons/consumables/cheese/cheese-wheel-grey.webp", 1),
("Pressed Leaf", G, "M2", 0, 0, "One of forty-seven, pinned in a row on the shed wall, one per hedge, unlabelled. Stealing "
 "them teaches nothing and costs Vermeil's trust forever.", "icons/magic/nature/leaf-glow-green.webp", 1),
("Crowbar", G, "M4", 2, 1, "From the Tallow brothers' cache in the hollow urn.", "icons/tools/hand/hammer-crowbar-steel.webp", 1),
("Rope, 40 ft", G, "M4", 1, 1, "Waxed and sound.", "icons/sundries/survival/rope-coiled-tan.webp", 1),
("A Drawing of the Sundial", G, "M4", 0, 0, "The Tallow brothers' work, with the wrong numeral circled. They will defend it.",
 "icons/sundries/documents/blueprint-axe.webp", 1),
("Vial of Vampire-Grade Blood", G, "M6", 30, 0, "From the smuggler's cache in the hollow topiary. Worth thirty gold at the Lidded Rest.",
 "icons/consumables/potions/bottle-round-corked-red.webp", 1),
("Wished Coin", G, "M18 / R1 / R2", 1, 0, "Thrown into the well by someone who wanted something. Eleven years of them lie on the "
 "cistern floor when it is drained.", "icons/commodities/currency/coin-embossed-cobra-gold.webp", 1),
("The Chapel Chalice", G, "M11", 120, 1, "Silver, hidden in the false back of the family pew by the steward as the fire started. "
 "In a gold-standard land silver is rare. Sir Ansel of the Ordo Perilous would duel for it, and carrying it openly on the Pale "
 "Road is an insult every pawn will notice.", "icons/commodities/treasure/goblet-jeweled-gold-white.webp", 1),
("The Chapel Paten", G, "M11", 120, 1, "Silver, the chalice's pair. Touching a vampire with it deals 1d6+1.",
 "icons/commodities/treasure/plate-engraved-gold.webp", 1),
("Salvaged Gilt", G, "M10", 3, 0, "Scraped from the frames burned in the Hall's ash. Digging for it attracts the Cinderlings.",
 "icons/commodities/metal/gold-scraps.webp", 1),
("A Scorched Tintype", G, "M10", 0, 0, "A woman in a high-collared blouse, unsmiling, stamped on the back by a photographer's "
 "studio in Cincinnati, Ohio. Umber collected likenesses made without paint; this is the only one that survived.",
 "icons/sundries/documents/document-sealed-brown-red.webp", 1),
("A Looter's Short Sword", "weapon", "M16", 8, 1, "Buried in the oldest compost heap with the rest of a kit. Damage 1d6.",
 "icons/weapons/swords/shortsword-guard-brass.webp", 1),
("A Shuttered Lantern", G, "M16", 6, 1, "Still sound after five years in the compost.", "icons/sundries/lights/lantern-iron-yellow.webp", 1),
("A Map of the Maze, One-Third Right", G, "M16", 0, 0, "Drawn by a looter who did not survive it. Exactly one third of it is "
 "accurate, and nothing marks which third.", "icons/sundries/documents/map-marked-brown.webp", 1),
("Pte. Crane's Paybook", G, "M16", 0, 0, "Army Book 64, in the name of Pte. W. Crane, King's Own Yorkshire Light Infantry, next "
 "of kin a mother in Wakefield. Folded inside is a trench map of the Ypres sector with a pencil sketch of the maze on the back, "
 "exactly one-third right.", "icons/sundries/documents/document-worn-tan.webp", 1),
("Five Rounds of .303", G, "M16", 0, 0, "In a charger clip, with a bayonet, an entrenching tool, a field dressing and a tin of "
 "bully beef. The rifle is gone.", "icons/weapons/ammunition/bullets-cartridge-shell-gray.webp", 5),
("A Purse Stitched With the Pale Crest", G, "M16", 25, 0, "Twenty-five gold, in a purse nobody in this world made. Someone hired "
 "him for this job. Vetch has not mentioned it.", "icons/commodities/currency/coins-assorted-mix-copper.webp", 1),
("The Stray Wicket", G, "M21", 0, 2, "Red-lacquered iron, stamped with the Heart Queen's crest, driven into the gravel where "
 "nobody would ever play. A ball must pass through it before the Queen's game can end, and the game has been going eleven days. "
 "Whoever holds it holds the game. Moving it is an offence; taking it is a worse one.",
 "icons/sundries/gaming/wicket-croquet.webp", 1),
("The Stone Head", G, "M22", 0, 3, "A woman's head in grey stone, the neck cleanly severed, found in the compost and grown into "
 "a topiary because the face deserved a body. It is the head of one of the six Decapitated monarchs; aside from sex they cannot "
 "be told apart, because the Heart Queen destroyed every portrait. Every portrait but one (U14).",
 "icons/commodities/treasure/bust-carved-stone.webp", 1),
("Vermeil's Tin", G, "M24", 60, 1, "Sixty gold of savings under the headboard of his own empty grave, with a note addressed to "
 "whoever finds this before I need it, asking them to trim his hedge as someone who stood still. Finding it and saying nothing "
 "is worth more to him than anything you could say.", "icons/containers/boxes/box-gilded-brown.webp", 1),

# ---------------------------------------------------------------- the tower
("Ultramarine, Real Lapis", G, "T2", 150, 1, "A cake of the true colour, ground from stone.", "icons/commodities/materials/bowl-powder-blue.webp", 1),
("Vermilion Cakes", G, "T2", 60, 1, "Vermeil's namesake. He will ask for one.", "icons/commodities/materials/bowl-powder-red.webp", 1),
("A Book of Gold Leaf", G, "T2", 80, 1, "For framing and for haloes.", "icons/commodities/metal/gold-leaf.webp", 1),
("Orpiment", G, "T2", 20, 1, "The yellow jar with a skull scratched on it. Breathing the dust in a fight or on a fumble: CON "
 "save (10) or 1d6 and −1 CON until you rest. Lead white is the same, only slower.",
 "icons/commodities/materials/bowl-powder-yellow.webp", 1),
("Umber's Brush", G, "T3", 0, 1, "Once a day, paint a door on any flat surface and it opens for one turn. One time in six it "
 "opens into the Unfinished instead.", "icons/tools/scribal/brush-brown.webp", 1),
("Umber's Sketchbook", G, "T3", 15, 1, "Studies for Portrait of B. L., seated: a young sitter drawn over and over, the face never "
 "finished, and the green chair. The last page lists seven household names in a column with a step beside each, in no particular "
 "order.", "icons/sundries/books/book-worn-brown.webp", 1),
("The Rabbit's Notebook", G, "T7", 0, 0, "Written in a cipher of carrot-marks. The current page records every step anyone has "
 "tried at the sundial this month: a record of every wrong order. Steal it and the Heart Queen knows within the day.",
 "icons/sundries/documents/document-official-capital.webp", 1),

# ---------------------------------------------------------------- the Undercroft
("Blood Vintage", G, "U2", 40, 1, "Sealed with the Pale crest. To the living: CON save (10) or drunk for an hour.",
 "icons/consumables/drinks/wine-bottle-corked-red.webp", 3),
("Veuve Clicquot, 1904", G, "U2", 20, 1, "A label nobody in Voivodja can read. Umber kept it for an occasion that never came.",
 "icons/consumables/drinks/wine-bottle-glass-green.webp", 1),
("The Great Copper", G, "U4", 50, 6, "Kitchen scrap, and heavy.", "icons/commodities/metal/pot-copper.webp", 1),
("Candied Violets", G, "U4", 5, 0, "In a sealed tin, with a note in Livia's hand: for B.", "icons/consumables/food/candy-sugar-white.webp", 1),
("The Sealed Commission", G, "U4", 0, 0, "Found inside the Pudding, because the proof is in the pudding: the commission for "
 "B. L.'s full sitting, naming the client who paid for it.", "icons/sundries/documents/document-sealed-red-yellow.webp", 1),
("Healing Cordial", G, "U6", 25, 0, "Heals 1d6+1.", "icons/consumables/potions/potion-tube-corked-red.webp", 3),
("Sleeping Draught", G, "U6", 15, 0, "Labelled for the sitters. CON save (10) or sleep for an hour.",
 "icons/consumables/potions/potion-tube-corked-blue.webp", 1),
("Reducing Cordial", G, "U6", 40, 0, "A stoppered blue bottle: REDUCING CORDIAL, ONE SIP. A sip makes the drinker mouse-size "
 "until dawn. Three sips remain. Umber shrank his rarer sitters to paint their miniatures.",
 "icons/consumables/potions/bottle-bulb-corked-blue.webp", 3),
("A Pale King's Jelly", G, "U7", 0, 0, "Quivering and perfect under glass. Anyone who eats a Pale King confection becomes loyal "
 "to whoever gave it to them, until the giver is slain. A weapon, if you carry it to the right person.",
 "icons/consumables/food/pudding-cup-white.webp", 1),
("The Silver Palette Knife", "weapon", "U9", 90, 1, "Suspended in the Varnish. A +1 blade that deals full damage to painted and "
 "sketched things, and 1d6+1 to a vampire on touch. Damage 1d4+1.", "icons/weapons/daggers/dagger-blade-engraved-silver.webp", 1),
("Lord Ashgrave's Signet", G, "U9", 40, 0, "Also in the Varnish. He signed the visitor's book three times, the last with a note: "
 "collected my likeness, left my reflection.", "icons/equipment/finger/ring-signet-silver.webp", 1),
("Livia's Unsent Letter", G, "U16", 0, 0, "In the hem of the blue dress: a letter to B. L.'s parents, never sent, saying the "
 "sitting was not the painter's idea.", "icons/sundries/documents/document-torn-diagram-tan.webp", 1),
("Porcelain Fork", G, "U17", 1, 0, "The Pudding cannot dissolve porcelain, and this is the proper way to eat it.",
 "icons/sundries/survival/fork-steel.webp", 12),
("On the Painting of the Reflectionless", G, "U19", 200, 1, "Umber's treatise. A spellcaster who studies it for a week learns to "
 "paint a small portrait of any vampire, which makes that vampire's reflection visible in any mirror for a day.",
 "icons/sundries/books/book-embossed-jewel-purple.webp", 1),
("Bradshaw's Railway Guide, 1888", G, "U19", 5, 1, "Shelved upside down among Umber's books. Every train to Dover is underlined "
 "in pencil, and in the margin, in a neat hand: if only one of them ran here.", "icons/sundries/books/book-worn-blue.webp", 1),
("Livia's Pearl Necklace", G, "U15", 150, 0, "From the floor safe under the flagstone that rings hollow.",
 "icons/equipment/neck/necklace-pearl-white.webp", 1),
("The Deeds to Umberhall", G, "U15", 0, 0, "The land passes to the holder under both courts' law, since the family is extinct. "
 "Whoever holds these owns the maze, the shed, and a legal problem with everyone. Vermeil would never ask for them, and would "
 "never forget being given them.", "icons/sundries/scrolls/scroll-bound-sealed-red.webp", 1),

# ---------------------------------------------------------------- the vault
("Portrait of B. L., Seated", G, "U14", 0, 4, "Life-size. The green chair is painted so precisely you could sit in it, and it is "
 "empty. The plaque reads B. L. There is a neat slit in the canvas behind the chair, cut from the inside. Carrying it draws every "
 "Cinderling in the Undercroft.", "icons/tools/scribal/painting-tan.webp", 1),
("The Pear That Will Not Spoil", G, "U14", 0, 0, "Taken out of the still life. Eaten, it restores all HP and removes one "
 "condition, including a Sketched mark. Afterwards the painting shows a core.", "icons/consumables/fruit/pear-glowing-green.webp", 1),
("Portrait of Lord Ashgrave", G, "U14", 1000, 3, "A Pale lord, and in the painted mirror behind him his reflection, alive and "
 "whispering to anyone who stands close. He will pay a thousand gold to have it back, or send knights for it.",
 "icons/tools/scribal/painting-purple.webp", 1),
("Landscape With an Open Gate", G, "U14", 400, 6, "A meadow at evening. Step through the gate and you are in it: a safe place to "
 "rest for one night, no hazard die, time passing normally. Anyone who sleeps there three nights running stays.",
 "icons/tools/scribal/painting-green.webp", 1),
("Portrait of a Queen, Three-Quarter View", G, "U14", 3000, 3, "A woman in a crown of spades, holding a hand of cards face-down. "
 "The Queen of Spades before her decapitation, and the last portrait of any of the six Decapitated monarchs. With it, the stone "
 "head at M22 can be identified. Restored to her body she would command every Spade in Voivodja, starting with the ones digging "
 "toward this room.", "icons/tools/scribal/painting-red.webp", 1),
("Household Miniature", G, "U14", 20, 0, "One of seven in a velvet case. To Vermeil they are worth anything he owns.",
 "icons/tools/scribal/painting-tan.webp", 7),
("The Ledger of Sittings", G, "U14", 0, 1, "What each sitting took. Ashgrave: his reflection. Pale ladies: a shadow; a season; "
 "the scent of her own blood. The Queen of Spades: her face, which she asked me to keep safe. The last entry: B. L., full "
 "sitting, commissioned and paid in advance, finished under the fire, not for delivery.",
 "icons/sundries/books/book-worn-black.webp", 1),

# ---------------------------------------------------------------- cisterns, Road, elsewhere
("The Painter's Wedding Ring", G, "R3", 40, 0, "Tangled in the root of hedge VII, where Vermeil buried it. Taking it costs his "
 "trust forever if he learns of it.", "icons/equipment/finger/ring-band-engraved-gold.webp", 1),
("The Water House's Black Pearl", G, "R11", 150, 0, "Paid by the Colorless Pawns for the sluice wheels jammed at level 1: the "
 "culverts wet but passable.", "icons/commodities/gems/pearl-black.webp", 1),
("A Ten-Foot Pole", G, "R9", 1, 2, "From the children's hoard, where everything begins with P.", "icons/weapons/staves/staff-simple.webp", 1),
("A Flintlock Pistol", "weapon", "R9", 30, 1, "One shot. Engraved on the lock: Jno. Twigg, London. An English gentleman's pistol "
 "a century and a half out of its time; Pim says it came down the well with a man in a long coat, before Pim's day, who never "
 "went back up. Damage 1d8.", "icons/weapons/guns/gun-pistol-flintlock-metal.webp", 1),
("A Pardon", G, "R9", 0, 0, "Signed by a Pale Bishop, the name left blank.", "icons/sundries/documents/document-sealed-brown-red.webp", 1),
("A Jar of Pepper", G, "R9", 10, 0, "Madder would kill for it, which makes it worth more than ten gold to the right person.",
 "icons/consumables/grains/pile-powder-tan.webp", 1),
("A Parasol", G, "R9", 25, 1, "Marinated in something unpleasant. A female vampire may walk in daylight under it (RPL p.82).",
 "icons/equipment/head/hat-umbrella-purple.webp", 1),
("A Plan of the Spade Camp", G, "R9", 0, 0, "Drawn by a child who has been watching them from the well.",
 "icons/sundries/documents/blueprint-lines.webp", 1),
("Pitons and a Pulley", G, "R9", 5, 1, "From the hoard.", "icons/tools/hand/hammer-nails-steel.webp", 1),
("Shrine Offerings", G, "P12", 22, 0, "Teeth and coins at the Sunless Saint's lamp. Take them and your shadow falls toward the "
 "sun for a month, which every Pale traveller notices.", "icons/commodities/currency/coins-assorted-mix-silver.webp", 1),
("A Silver Mirror", G, "P15", 50, 1, "One of six lining the Sun-Trap shaft, set to throw noon down onto the Road. The Red King "
 "built the trap; the Pale House sooted the mirrors over but never dared break them. Removing them disables the trap and pleases "
 "the pawns, and the Red King notices a hole in his network.", "icons/tools/scribal/mirror-silver.webp", 6),
("A Napkin From the Hatter's Tea", G, "P18", 0, 0, "Evidence of having attended exempts its holder from all Pale taxes, and "
 "makes every clever creature despise them: the Rook, the Grub, Madder, Mother Sallow, the Sleeper.",
 "icons/sundries/survival/cloth-rag-tan.webp", 1),
("A Field Service Post Card", G, "P5", 0, 0, "Brown with handling, addressed to Mrs A. Crane, Wakefield, Yorkshire. Every printed "
 "line struck out except I am quite well. The year is 1917. The Bird has tried to deliver it eleven times.",
 "icons/sundries/documents/document-worn-tan.webp", 1),
("A Baedeker's Belgium and Holland, 1910", G, "P17", 8, 1, "On Pask's shelf of things from the party's world, with a hotel in "
 "Ypres circled in pencil. He stocks them because your sort keep turning up, and pays double for your own belongings.",
 "icons/sundries/books/book-red-exclamation.webp", 1),
("A Huntley & Palmers Biscuit Tin", G, "P17", 3, 1, "The biscuits are still crisp.", "icons/containers/kitchenware/tin-sealed-gray.webp", 1),
("A Brass Tunic Button", G, "anywhere the cat goes", 0, 0, "British Army issue. The Lodger's cat is carrying it.",
 "icons/commodities/metal/button-brass.webp", 1),
("The Script", G, "O6", 0, 1, "Bound, annotated and current, containing the whole evening, including several things that have "
 "not happened yet. A PC who reads it makes an INT save (10) or they are in it.",
 "icons/sundries/books/book-embossed-gold.webp", 1),
("An Invitation", G, "O5", 0, 0, "Eleven years of them in a crate behind the costume rail, in Oswin's hand, none ever sent. The "
 "Bird has refused the commission for three years, because his events have casualty rates.",
 "icons/sundries/documents/envelope-sealed-red.webp", 1),
("A Large Feather", G, "M8, when the Bird visits", 0, 0, "Of no identifiable species. The Bird leaves one wherever it "
 "has refused a commission properly. Shown to any pawn or porter on the Road, it buys a hearing: the Bird's professional "
 "ethics are well known, and nobody wants to be the one who obstructed a delivery.",
 "icons/commodities/materials/feather-white.webp", 1),
("Perdita's Glove", G, "M3, when she visits", 0, 0, "Grey kid, worn soft at the knuckle. Under the Dueling Code a "
 "challenge is issued by striking with a glove (RPL p.19), and this one has issued sixteen. Given rather than taken, it "
 "lets the holder issue a challenge that binds on Pale ground; taken without asking, it is itself a challenge.",
 "icons/equipment/hand/glove-leather-blue.webp", 1),
("The Collector's Chalk", G, "M5 or M27, when she visits", 0, 0, "A stub of red chalk. Her tallies are a working index "
 "of every hole in Voivodja that leads onto the Road. A PC who studies the marks for a turn can read them: they say which "
 "way the forfeit went, and how long ago.", "icons/commodities/materials/chalk-red.webp", 1),
("A Flag of Truce", G, "M21, when Madder visits", 0, 0, "A square of white silk on a surveyor's rod, stamped by the "
 "Heart Queen's clerk. While it is carried openly, the Spades of the cutting will not attack, which is worth more than "
 "it looks the day they break through into the Undercroft.", "icons/sundries/flags/banner-flag-white.webp", 1),
("A Ticket, Dated Tomorrow", G, "the cat", 0, 0, "For Oswin's production. It has been dated tomorrow for eleven years.",
 "icons/sundries/documents/document-sealed-brown-red.webp", 1),
]
