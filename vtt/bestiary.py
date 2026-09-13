"""Every actor the party can meet in Umberhall, as glog2d6 NPCs.

Scale: attributes run 2-12 on a bell around 7, and a save is 2d6 + mod against 10, so the numbers here
are deliberately small. Book creatures are cut to roughly half their printed hit dice, as the key's
stat lines already assume; the printed values are quoted in each description for reference.

Each entry: (name, hp, attributes, def, morale, move, description, [weapons], [features], img)
A weapon is (name, damage, bonus, note). A feature is (name, description).
"""

A = lambda s=7, d=7, c=7, i=7, w=7, ch=7: dict(str=s, dex=d, con=c, int=i, wis=w, cha=ch)
ICON = "icons/svg/mystery-man.svg"

BESTIARY = [
# ---------------------------------------------------------------- the maze
("The Mourning Shears", 22, A(10, 9, 8, 3, 9, 2), 4, 11, 6,
 "A pair of garden shears the height of a man, walking on its points. It cuts anything out of shape: "
 "overgrown hedge, a changed topiary, a person who is moving. It goes through hedges in straight lines, "
 "and they knit shut behind it in a turn.<p><b>Always telegraphed:</b> first the snipping, then a freshly "
 "cut straight corridor with the clippings still falling.</p>",
 [("Snip", "1d10", 3, "Twice in a round if it did not move. On maximum damage: DEX save (10) or lose a hand.")],
 [("Blind to the Posed", "It cannot perceive anything holding perfectly still in a deliberate pose. A PC who freezes "
   "like a topiary within 30 ft makes a WIS save (10) each round it lingers; a failure means they twitched and it saw."),
  ("Cuts Through Hedge", "Moves through any hedge in a straight line. The hedge closes behind it in one turn."),
  ("Seized by Oil", "Oil in its pivot (Vermeil's can, M2) seizes it for 1d6 rounds."),
  ("Trims the Wrong Shape", "It stops to trim anything shaped wrongly, including a PC wearing a hedge.")],
 "icons/tools/scribal/scissors-steel.webp"),

("Mome Rath", 15, A(10, 7, 10, 4, 6, 4), 3, 8, 5,
 "A green-skinned, hairless, tusked war-pig, bellowing at anything that alarms it. Deserters from the Red "
 "King's herds; Vermeil has hidden them here for years. They swim well. <i>(RPL p.61: HD 4, HP 15.)</i>",
 [("Bite", "1d10", 3, "")],
 [("Feeds on Failure", "Every miss against a Rath heals it 1d4. A natural 1 on an attack against it grants the Rath "
   "an extra bite every round for the rest of the fight."),
  ("Knows the Gardener", "Never attacks Vermeil; morale drops by 2 while he is near.")],
 "icons/creatures/mammals/boar-tusked-brown.webp"),

("Mome Rath Shoat", 5, A(6, 8, 7, 3, 6, 5), 2, 6, 5,
 "A piglet of the wallow, striped and fast. A sow defending shoats never checks morale.",
 [("Bite", "1d4", 1, "")], [("Feeds on Failure", "Every miss against it heals it 1d4.")],
 "icons/creatures/mammals/boar-brown.webp"),

("The Insufferable Boar", 15, A(10, 7, 10, 8, 7, 9), 3, 8, 5,
 "A Mome Rath that talks. It will loudly accuse any PC of indecency in their dress and refuse to discuss evidence.",
 [("Bite", "1d10", 3, "")],
 [("Feeds on Failure", "Every miss against it heals it 1d4."),
  ("Wild Accusation", "Opens every conversation with an accusation about clothing or conduct. Anyone who argues "
   "is drawn in: WIS save (10) or lose the next turn to it.")],
 "icons/creatures/mammals/boar-tusked-brown.webp"),

("The Crashing Boar", 15, A(10, 6, 11, 8, 8, 8), 3, 7, 4,
 "An old Rath sow lying in state in a hollow under the hedge roots (M23). She cannot hear a conversation without "
 "interrupting it with a long personal anecdote, and much prefers talking to any other activity, including fighting.",
 [("Bite", "1d10", 3, "")],
 [("Feeds on Failure", "Every miss against her heals her 1d4."),
  ("Anecdote", "Interrupts anything with a story. Getting a straight answer takes three anecdotes."),
  ("Red King's Veteran", "Knows how the Red Pawns train Raths, and that the Red King's mirror (P19) 'calls folk over "
   "from the other side for supper'.")],
 "icons/creatures/mammals/boar-tusked-brown.webp"),

("Tove", 12, A(9, 11, 8, 3, 8, 2), 6, 12, 4,
 "A gyring, gimbling thing wound around the pilaster beneath the sundial, as toves are always found beneath "
 "sundials. It lives on cheese and eats people out of malice. Each specialises: one takes only livers, one only "
 "glands. <i>(RPL p.81: HD 3, HP 12.)</i><p><b>Telegraphed:</b> slime spirals the pilaster and the flags at its "
 "foot are slick.</p>",
 [("Surprise Strike", "2d12", 8, "First round against a new target only."),
  ("Gyre", "1d12", 0, "Automatic each round once embedded; STR save (12) to tear it out.")],
 [("Burrow and Climb", "Moves through earth and up sheer walls."),
  ("Flees on a Miss", "If its surprise strike misses, it flees into the earth and does not return that day."),
  ("Placated by Cheese", "Will not strike anyone at the dial while cheese lies at the pilaster's foot. Vermeil "
   "leaves a rind every morning.")],
 "icons/creatures/invertebrates/worm-segmented-tan.webp"),

("Cinderling", 4, A(4, 8, 5, 3, 5, 3), 0, 12, 4,
 "An ash figure from one of the portraits that burned in the manor gallery, looking for its frame.",
 [("Ash Touch", "1d4", 0, "CON save (10) or cough: −1 on everything for a turn.")],
 [("Scattered", "Wind or water scatters one outright."),
  ("Mobs the Framed", "They swarm anyone carrying a frame or a painting.")],
 "icons/magic/fire/projectile-smoke-swirl-gray.webp"),

("Hedge-Wasp Swarm", 8, A(3, 11, 4, 1, 5, 1), 3, 6, 6,
 "A humming topiary, disturbed.",
 [("Stings", "1d4", 0, "Hits everyone adjacent.")],
 [("Disperses in Smoke", "Smoke drives the swarm off entirely.")],
 "icons/creatures/invertebrates/bug-sting-wasp-gray.webp"),

# ---------------------------------------------------------------- the Undercroft
("Soot-Bat", 3, A(3, 11, 4, 2, 6, 2), 2, 7, 8,
 "Roosting in the kitchen flue, and poured out of the oven door by anyone climbing down the chimney.",
 [("Bite", "1d2", 0, "Each hit puts out one light.")], [], "icons/creatures/mammals/bat-winged-black.webp"),

("Giant Cellar Rat", 3, A(5, 9, 6, 2, 6, 2), 1, 5, 6,
 "Nesting in the south wine racks, in a wine-dark line of droppings.",
 [("Bite", "1d3", 1, "")], [], "icons/creatures/mammals/rodent-rat-diseaed-gray.webp"),

("The Varnish", 20, A(9, 2, 12, 1, 3, 1), 0, 12, 2,
 "An ooze of amber varnish. It is not in the vat: it is spread thin across the floor in the dark, and the first "
 "PC to walk in is engulfed unless they notice the floor is sticky and shining. Suspended in its body: a silver "
 "palette knife, Lord Ashgrave's signet, and a clean brush.",
 [("Engulf", "1d6", 2, "Each round held. STR save (10) to pull free.")],
 [("Blunt Weapons Half", "Blunt weapons deal half damage."),
  ("Fire Doubles", "Fire deals double damage and sets the room alight.")],
 "icons/magic/acid/pool-liquid-gold.webp"),

("Study", 5, A(5, 8, 5, 6, 6, 5), 1, 8, 4,
 "A charcoal sketch of a person, walking. They speak in the squeak of pencil on paper, and remember the one "
 "moment they were drawn in. Quite polite until touched.",
 [("Charcoal Touch", "1d4", 1, "Plus one Sketched mark; CON save (10) negates the mark.")],
 [("Washes Away", "Water, or a wet cloth, deals 1d6 to a Study.")],
 "icons/skills/trades/academics-sketch-drawing.webp"),

("Study of a Watchman", 14, A(9, 7, 8, 5, 8, 4), 3, 12, 4,
 "A charcoal sentry drawn on the vault's inner wall, who steps out when anyone enters. It guards by law, not by "
 "loyalty. <b>It never looks at the floor</b>, which is why the drain grate (Z3) works.",
 [("Halberd", "1d8", 3, "Plus one Sketched mark.")],
 [("Lawful Collector", "Stands aside for anyone carrying Vetch's signed lien notice."),
  ("Never Looks Down", "Does not notice anything entering through the floor grate.")],
 "icons/skills/melee/polearm-glaive-silver.webp"),

("Cistern Eel", 6, A(6, 9, 6, 2, 6, 2), 2, 7, 6,
 "Comes to the sound of the sluice wheels. In water only.",
 [("Bite", "1d6", 1, "")], [], "icons/creatures/fish/eel-water-teeth.webp"),

("Root-Grub", 10, A(7, 4, 9, 2, 5, 2), 1, 7, 2,
 "The Great Grub's brood, gnawing the hedge roots from below. One of Vermeil's hedges dies every week they are left alone.",
 [("Bite", "1d6", 1, "CON save (10) or −2 DEX for an hour.")],
 [("The Grub's Possessions", "The Great Grub counts its brood as possessions and will fight for them.")],
 "icons/creatures/invertebrates/bug-worm-larva-white.webp"),

("The Great Grub", 25, A(9, 5, 10, 12, 12, 9), 5, 12, 2,
 "A carrion caterpillar the size of a man today, sitting on a great mushroom and smoking a long pipe. Languid, "
 "rude and oracular. <i>(RPL p.46.)</i>",
 [("Tentacles", "—", 6, "Eight of them. Each hit: CON save (10) or paralysed for an hour; it then chews the helpless for 1d8 a round.")],
 [("One True Thing a Day", "Once a day it must give one useful piece of true information, always mixed with lies and "
   "remarks about your posture. It never says which is which."),
  ("Changes Size", "Becomes insect, cat, human or ogre whenever nobody is watching, and the mushroom changes with it."),
  ("The Mushroom", "A piece from the east side shrinks the eater to mouse-size; from the west side, inconveniently large."),
  ("Provoked Only", "Attacks only if it or its possessions are threatened. Its brood counts as possessions.")],
 "icons/creatures/invertebrates/caterpillar-green.webp"),

("The Pudding", 30, A(8, 3, 12, 10, 7, 11), 2, 12, 2,
 "Livia's, a gift from the Pale King, eleven years fresh under a silver dome on the pastry table, and more "
 "intelligent than any of the cooks were. It argues constantly that it is far too interesting to eat. "
 "<i>(RPL p.71.)</i>",
 [("Dissolve", "1d10", 6, "Also dissolves armour at 1 point a round.")],
 [("Splits", "Any weapon not made of porcelain, and not wet with spit, splits it into two puddings of the same HP. "
   "There are porcelain forks in the China Closet (U17)."),
  ("Immune to Heat and Lightning", "Cold slows it but ruins it for eating."),
  ("Will Not Attack Vampires", "It has standards."),
  ("The Proof Is in the Pudding", "Kill it while looking for evidence of a misdeed and the proof is inside: here, the "
   "sealed commission for B. L.'s full sitting."),
  ("Eaten", "Eating it takes a grapple and deals it 1d4 a round.")],
 "icons/consumables/food/pudding-bowl-brown.webp"),

# ---------------------------------------------------------------- the courts
("Pale Pawn", 9, A(8, 8, 8, 6, 6, 8), 0, 7, 5,
 "The Pale King's commoners, in wide ruffs, eating pastries soaked in blood and white wine. HP is rank + 5. "
 "<i>(RPL p.69.)</i>",
 [("Grapple", "—", 3, "Bonus equals rank. A grappled or charmed victim is bitten next round."),
  ("Bite", "—", 3, "Drains one level; a level 1 character instead loses 1d4 maximum HP permanently.")],
 [("Charm", "WIS save (10) or do as asked."),
  ("White Fox", "May become a white fox: attack at +rank for 1d4."),
  ("Becomes a Chess Piece", "At 0 HP it turns into an inert white pawn and regenerates. Only destroying it properly gives XP."),
  ("Vampire Frailties", "Running water paralyses it and it cannot cross while conscious. It fears wells. No reflection, "
   "no shadow, no Quiet Twin. Sunlight, or a silver or wooden stake in the heart, destroys it. Silver or holy water: 1d6+1."),
  ("Taxes You", "When bored, it collects a random Pale House tax (RPL p.158, amounts divided by ten).")],
 "icons/magic/unholy/strike-hand-glow-pink.webp"),

("Red Pawn", 9, A(8, 8, 8, 6, 7, 7), 0, 8, 5,
 "A Pale Pawn in red livery, with the Red King's patience. Two of them stand at the Hunting Glass (P19) in the "
 "dark, calling the twinless across to be eaten.",
 [("Grapple", "—", 3, ""), ("Bite", "—", 3, "Drains one level.")],
 [("Charm", "WIS save (10) or do as asked."),
  ("Calling", "Can call a twinless creature across a hunting glass, but cannot cross while awake."),
  ("Vampire Frailties", "As a Pale Pawn.")],
 "icons/magic/unholy/strike-hand-glow-red.webp"),

("Order of Spades", 8, A(9, 7, 8, 5, 5, 3), 0, 9, 5,
 "The Heart Queen's commoners: mute, standing like scarecrows with their arms out until a bird lands on them, "
 "rank painted on the forehead in Roman numerals. <i>(RPL p.65.)</i>",
 [("Grapple", "—", 3, ""), ("Bite", "—", 3, "Drains one level.")],
 [("Mute", "Never speaks. Takes orders by gesture."),
  ("Becomes a Centipede", "At 0 HP it becomes a centipede, then a playing card."),
  ("Stopped by Water", "Cannot cross running water or go down a well, which is why the cutting must go around the cisterns.")],
 "icons/magic/death/hand-dirt-undead-zombie.webp"),

("Club of the Hearts", 16, A(10, 9, 9, 7, 7, 7), 3, 9, 6,
 "A Huszár of the Heart Queen with ornamental wings on his armour. <i>(RPL p.62: HD 15, HP 63; capped here for "
 "a level 2 party.)</i>",
 [("Sabre", "1d6", 3, ""), ("Bola", "1d4", 2, "Entangles.")],
 [("Shrike", "May turn into a shrike and back."),
  ("Vampire Frailties", "As a Pale Pawn.")],
 "icons/skills/melee/weapons-crossed-swords-purple.webp"),

("Madder, 6 of Diamonds", 11, A(7, 10, 7, 10, 9, 11), 2, 9, 5,
 "Warrant-Foreman of the cutting, a Diamond courtier walking a blue lobster on a lead. Professional, tired, and "
 "on a schedule. Her warrant claims 'the vessel of the forfeit known as B. L., being a painting'. Her private "
 "errand is the stray wicket (M21). <i>(RPL p.63.)</i>",
 [("Rapier", "1d6", 6, ""), ("Poisoned Dagger", "1d4", 5, "CON save (10) or confused.")],
 [("Charm", "WIS save (10) or do as asked."),
  ("Fond Of", "Tarts, pepper and croquet. All three are currency with her."),
  ("The Blue Lobster", "Harmless, and she is devoted to it."),
  ("Vampire Frailties", "As a Pale Pawn. This is why the cutting takes so long.")],
 "icons/environment/people/commoner.webp"),

("Ebbet, a Pale Rook", 60, A(12, 4, 12, 11, 9, 6), 6, 12, 3,
 "Fifteen feet of solemn, squinting child in aristocratic clothes, with a bald head six feet across, lolling "
 "chin-deep in the blood cistern and inventing stratagems for the Pale King. <i>(RPL p.70: HD 20, HP 100.)</i>"
 "<p><b>For this party this is simply 'don't'.</b> He is best used as the best-informed creature on the Road.</p>",
 [("Mace Blow", "1d8+2", 8, "Two a round.")],
 [("Immune to Magic", "Spells do nothing to him."),
  ("Inert for Days", "Lies motionless unless his pool is disturbed. Fishing in it is the one thing that wakes him to violence."),
  ("Strategist", "Wants intelligence on the Hearts' cutting and on the Water House's map. Pays in favours: a knight's "
   "escort, a tax exemption, the Siphon pumped dry."),
  ("Left-Handed", "His twin rook is somewhere else on the Road.")],
 "icons/magic/unholy/strike-body-explode-disintegrate.webp"),

("Sir Ansel of the Ordo Perilous", 20, A(11, 9, 10, 8, 8, 10), 4, 10, 5,
 "A Pale Knight riding the Road, lodging at the Lidded Rest, enamoured of religious artefacts. He would duel or "
 "pay handsomely for the chapel plate (M11). <i>(RPL p.68: HD 8, HP 40.)</i>",
 [("Longsword", "1d6", 5, ""), ("Bite", "—", 5, "Drains one level.")],
 [("Code of Chivalry", "Strict, genuine, and never broken. This is the lever on him."),
  ("Charm", "WIS save (10) or do as asked."),
  ("Vampire Frailties", "As a Pale Pawn.")],
 "icons/equipment/head/helm-barbute-purple.webp"),

("Colorless Pawn", 9, A(8, 9, 8, 8, 7, 6), 1, 8, 5,
 "Legless, with a white worm-tail for a lower body; one of the Colorless Queen's scouts, mapping the culverts "
 "for a road only her people can use. Polite. Eats children when it can. <i>(RPL p.39.)</i>",
 [("Grapple", "—", 3, ""), ("Bite", "—", 3, "Drains one level.")],
 [("Lamprey", "May become a lamprey eel."),
  ("Crosses Running Water", "Clean running water deals 1d4 to it but does not stop it. This is the whole point of the "
   "cisterns to the Water House."),
  ("Charm", "WIS save (10) or do as asked.")],
 "icons/creatures/fish/eel-fangs-gray.webp"),

("Footman in Livery", 14, A(9, 8, 9, 5, 6, 6), 2, 8, 5,
 "Mother Sallow's staff at the Lidded Rest. By day, men in unconvincing animal masks; at night, men with real "
 "animal heads and no masks at all. <i>(RPL p.45.)</i>",
 [("Rapier", "1d8", 6, "")],
 [("Confused About Nearly Everything", "Will answer any question, usually wrongly, always confidently.")],
 "icons/environment/people/commoner.webp"),

("Night-Horse", 12, A(10, 8, 9, 3, 6, 4), 2, 6, 12,
 "Black, and its hooves make no echo. Hired from the stable at 20 gp a day; ridden, it covers a depthcrawl "
 "stretch in one turn instead of three. <i>(RPL p.61.)</i>",
 [("Kick", "1d8", 2, "")],
 [("No Echo", "Its hooves make no sound at all."),
  ("Balks", "Refuses the Unfinished, and anything that smells of linseed.")],
 "icons/creatures/mammals/horse-black.webp"),

# ---------------------------------------------------------------- named people
("Lord Oswin", 14, A(7, 8, 7, 10, 9, 12), 1, 8, 4,
 "A tall person of theatrical bearing who has been planning the same event for eleven years. The design has been "
 "finished for eight. The delay is a casting problem: the production requires, in one specific supporting role, "
 "someone who does not know they are performing. Genuine structural ignorance of the frame. He has found this "
 "difficult to source.<p>The event is a dinner that is also a coronation that is also a trial. The guests are "
 "real. The outcome is real.</p><p>Oswin is charming in the way venues are charming: accommodating, designed "
 "for you specifically, full of exits you didn't choose.</p>",
 [("A Cane He Does Not Need", "1d4", 1, "")],
 [("The Deadlock", "He needs Veridical as the unknowing performer, because her honesty makes genuine ignorance "
   "constructible. The Bird would deliver her the invitation regardless of what it said, so it refuses; and Oswin "
   "cannot solve the Bird's problem (distracting the Bride) without the Bird's cooperation, which it will not give "
   "because Oswin's events have casualty rates."),
  ("The Script", "Bound, annotated, current, and containing several things that have not happened yet. A PC who reads "
   "it makes an INT save (10) or they are in it."),
  ("What Does It Sound Like?", "Told about the Bride's always-tomorrow box, he goes very quiet, then asks what it sounds "
   "like, and listens with complete professional attention. He owns the box. He has never heard it."),
  ("Casting", "Will offer any PC a part. Taking a role means knowing you have one, which disqualifies you from the "
   "only role he actually needs filled.")],
 "icons/environment/people/cleric-orange.webp"),

("Mother Sallow", 10, A(7, 7, 8, 9, 10, 9), 1, 9, 4,
 "Living, old and unshockable, keeping the coffin-inn at the Lidded Rest. Sells blood, bread and berths, 5 gp a "
 "night for the living, who sleep in the top row.",
 [("Bread Knife", "1d4", 2, "")],
 [("Secrets as Currency", "Takes secrets in payment at a rate she decides."),
  ("The Pies Contain People", "As aristocratic food in Voivodja does. She answers honestly if asked."),
  ("She Remembers the Late Talkers", "Eight months ago two travellers talked late at her inn, one in red. She will sell "
   "that memory for a secret of equal weight.")],
 "icons/environment/people/commoner.webp"),

("Old Ceruse, the Tollkeeper", 13, A(8, 7, 9, 8, 8, 6), 2, 9, 4,
 "A Pale Pawn of the eighth rank with lead-white skin and a patient appetite, keeping the tollhouse. The toll is "
 "1 gp per living head, or a secret.",
 [("Grapple", "—", 8, ""), ("Bite", "—", 8, "Drains one level.")],
 [("Breath", "CON save (10) or −1 on everything for a turn."),
  ("The Register", "His register of travellers goes back decades: Mote every few weeks for eight months, Veridical "
   "constantly, the Collector always three days behind Mote, and a pencilled entry in block capitals from a soldier."),
  ("Incandescent About the Spades", "They cut into the Road without paying. He will waive every toll and tax for anyone "
   "who makes them pay."),
  ("Vampire Frailties", "As a Pale Pawn.")],
 "icons/environment/people/commoner.webp"),

("Gammer Hollin, Chief Pawn", 11, A(8, 8, 8, 7, 8, 7), 1, 9, 5,
 "Chief of the barracks, sixth rank: fair, hungry, and a stickler for the Road's rules.",
 [("Grapple", "—", 6, ""), ("Bite", "—", 6, "Drains one level.")],
 [("Wants", "The Siphon kept dry, the Hearts punished for the unpaid breach, and silver kept well away."),
  ("Trades", "A guide on the Road, a warning ('never be under the Sun-Trap at noon'), or the sun-shutter in U7 dropped "
   "behind the party at the right moment."),
  ("Vampire Frailties", "As a Pale Pawn. Defeated, he becomes a small white chess piece the others will ransom.")],
 "icons/environment/people/commoner.webp"),

("Postmaster Wick", 9, A(7, 8, 7, 9, 8, 6), 0, 8, 5,
 "A Pale Pawn in spectacles, sorting at the Post Station. Holds the undeliverables: a letter to B. L. Mote at an "
 "address that is not an address, eleven years of returned letters to Aurelian Umber, and a Field Service Post "
 "Card to a Mrs A. Crane of Wakefield.",
 [("Grapple", "—", 4, "")],
 [("Undeliverables", "Will discuss any of them at length with anyone who seems professionally interested."),
  ("Vampire Frailties", "As a Pale Pawn.")],
 "icons/environment/people/commoner.webp"),

("Pim", 6, A(5, 9, 6, 8, 8, 8), 1, 7, 5,
 "The eldest of the five children hiding at the bottom of the Pickle Well, where vampires will not follow. Does "
 "the bargaining. They live on pickles and have come to despise them. <i>(RPL p.17.)</i>",
 [("Sharpened Spoon", "1d3", 1, "")],
 [("Trades in P", "For a week's supply of any other food, the children trade from a hoard in which everything begins "
   "with the letter P."),
  ("What They Fear", "The worm-tailed people who come up through the water (R11), because running water does not stop them."),
  ("They Heard It From the Mice", "Deal with the Water House and the children will tell you everything overheard down "
   "the well, including the order of the fire.")],
 "icons/environment/people/commoner.webp"),

("A Rabbit", 10, A(5, 12, 6, 11, 11, 9), 4, 7, 10,
 "A rabbit. Say only that. <b>The Heart Queen's spymaster</b>, recording who performs steps at the sundial, in a "
 "cipher of carrot-marks. <i>(RPL p.72: HD 6, HP 20.)</i>",
 [("Bite", "1d4", 2, "")],
 [("Triple Speed", "Once a day it may triple its speed, and uses this to leave."),
  ("The Notebook", "Its current page records every step anyone has tried at the dial this month: a record of every "
   "wrong order. Stolen, the Queen knows within the day."),
  ("Mistakes the Shrunken for Staff", "A PC shrunk to its size is given orders.")],
 "icons/creatures/mammals/rodent-rabbit-brown.webp"),

("The Sleeper", 4, A(2, 8, 4, 10, 9, 7), 2, 6, 3,
 "A very tired dormouse: the Pale King's spy, who can step from any jar or teapot in Voivodja to any other, and "
 "hears everything said near one. <i>(RPL p.79.)</i>",
 [], [("Teapot to Teapot", "Moves between any two jars or teapots in Voivodja."),
      ("Trades for Tea", "Talked to kindly, it will trade one secret for a thimble of tea."),
      ("Eaten", "Anyone who eats it sleeps for three days.")],
 "icons/creatures/mammals/rodent-mouse-gray.webp"),

("The Pseudoturtle", 12, A(6, 6, 9, 11, 10, 10), 3, 10, 3,
 "The Heart Queen's vizier, which climbs into any corpse in Voivodja and comes out of any other. It favours the "
 "frozen Rath in the Ice Cellar, because it is roomy. Immune to magic. Do not try for the shell. <i>(RPL p.71.)</i>",
 [], [("Corpse to Corpse", "Speaks out of any dead thing, and travels between them."),
      ("Immune to Magic", "Spells do nothing to it."),
      ("Negotiates", "Offers a pardon for one crime in exchange for the painting being delivered to the Hearts.")],
 "icons/creatures/reptiles/turtle-green.webp"),

("A Spade Surveyor", 8, A(9, 7, 8, 5, 5, 3), 0, 9, 5,
 "Mute, holding a chain, standing in the maze with his arms out, waiting for a bird to land on him.",
 [("Grapple", "—", 3, "")],
 [("Mute", "Communicates by gesture and by flags."),
  ("Flagged the Well", "He has flagged a wide circle around the Wishing Well, which no vampire will enter.")],
 "icons/magic/death/hand-dirt-undead-zombie.webp"),

("Tallow Brother", 7, A(8, 7, 8, 6, 5, 6), 1, 6, 5,
 "One of two grave-robbers who heard about Vetch's job. They have a crowbar and a wrong theory about the sundial.",
 [("Crowbar", "1d6", 1, "")],
 [("Wrong Theory", "Their drawing of the sundial has the wrong numeral circled. They will defend it."),
  ("Chalk Arrows", "They leave chalk arrows on hedge roots, all pointing the wrong way.")],
 "icons/environment/people/commoner.webp"),

("Aurelian Umber, Painted", 1, A(6, 8, 6, 11, 9, 10), 0, 12, 4,
 "The painter, in the Studio That Was (X6): painted, working, his own face left unfinished, speaking as though it "
 "is still the night of the fire. He is frightened, and interested in one thing only: whether B. got out.",
 [], [("Finishes the Sketched", "Paints charcoal back into flesh, removing Sketched marks, for the price of a small sitting."),
      ("Paints a Portrait", "For a full sitting of one turn and something given up (an attribute point, a reflection, one "
       "specific memory of a person), he paints a miniature. The first time that PC would die, they are in the miniature "
       "instead: painted, safe, and stuck, until someone cuts them out from behind."),
      ("Draws to Order", "Given a description as detailed as a foreclusion demands, he will draw a Study that takes a bow "
       "and does not get up. This is how the party can save Oswin."),
      ("Two Messages", "To B.: 'you were never the debt.' To Vermeil: 'you may stop now.'")],
 "icons/environment/people/cleric-orange.webp"),

("Quiet Twin (Ordinary)", 6, A(7, 7, 7, 7, 7, 8), 0, 6, 5,
 "One of the household's mirror-twins, alive on the Quiet Side because their War-Side self is dead: carefree, "
 "reading, scolding a small dog, entirely unaware of anything unpleasant. They avoid any place a looking glass "
 "looks into. <i>(RPL p.16.)</i>",
 [], [("What My Other Self Was Doing", "Each can say what their twin was doing at midnight on the night of the fire, "
      "without understanding why it is sad. Asked in turn, they give the order of the seven steps."),
      ("Twinless and Hunted", "The Red King's pawns call one of them across the Hunting Glass every week and eat them."),
      ("No Sound", "Nothing on the Quiet Side makes a sound.")],
 "icons/environment/people/commoner.webp"),
]
