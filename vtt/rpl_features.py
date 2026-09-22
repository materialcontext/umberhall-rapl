"""Non-stat features of every creature and character in A Red and Pleasant Land, as feature items.

Paraphrased from the bestiary (RPL pp.36-86) and "Vampires in General" (p.82); page references point back to
the book, which you need for the full text. Numbers are the book's own; the glog2d6 conversion for the
actors in this module is in bestiary.py.

GROUPS: creature -> [(feature name, description)].  SHARED: rules common to a whole family.
ACTOR_FEATURES: which of this module's actors carry which groups.
"""

SHARED = {
 "Vampires": [
  ("Vampire Bite", "After a successful grapple or Charm it bites automatically the next round for 1d4 and drains a level "
   "(or hit die), taking the victim's levels and hit points as its own. It does nothing else in a round it bites. "
   "<b>Every bite carries the Turning:</b> anyone who dies of it rises in its house (see Makes Its Own), whatever "
   "wound it left. (RPL p.82)"),
  ("Charm Person or Monster", "Works as the spell. A charmed victim can be bitten the following round."),
  ("Staked Through the Heart", "A natural 20 with a wooden stake, by someone who declared they were staking it, is through "
   "the heart. If two or more of its limbs are held, a modified 22 or better counts, with +2 per limb restrained. A failed "
   "stake does nothing. Most vampires change shape the moment they are held."),
  ("Common to All Vampires", "Sunlight, or a silver or wooden stake through the heart, destroys it for good. Garlic holds it "
   "off for a round; eating garlic costs it 1d4×10 hit points. Silver or holy water on the skin deals 1d6+1, holy water "
   "drunk deals 7d6, and a virgin's severed tongue placed in its mouth deals 2d10. Worth no experience unless destroyed "
   "for good."),
  ("Shifts on Its Own Turn", "Changing shape takes no action, but only happens on its own turn, so it cannot change in "
   "response to something a character does."),
  ("Makes Its Own", "Anyone it kills with its bite rises as a vampire of its house at the lowest rank, bound to its will "
   "until it is destroyed for good. A character has 42 hours to be saved before going mad with bloodlust."),
  ("Ritual of Unbinding", "The white-haired hedge-clerics of the Orb Loc can restore someone turned less than 42 hours ago "
   "whose maker is dead, in exchange for a favour. The victim must revisit every place they went since the turning, in "
   "reverse order, personally slay another vampire, and then be married to a wild boar. (RPL p.83)"),
  ("Parasol", "A female vampire may walk in daylight under a parasol marinated in unholy water."),
  ("Misericorde", "Carries a cruciform hardwood stiletto made for staking vampires. As an ordinary weapon it deals 1d4 with "
   "no bonus."),
 ],
 "Voivodjan Vampire": [
  ("Voivodjan Vampire", "Running water paralyses it and it cannot cross while conscious, even in the air, though it may pass "
   "beneath, as through a tunnel under a river. It sees by echolocation in the dark but prefers its eyes. Immune to poison, "
   "falling damage and mind control, except by a superior vampire or magic that commands undead. It casts no shadow, has no "
   "reflection, has no Quiet Twin, and fears wells."),
 ],
 "Nephilidian Vampire": [
  ("Nephilidian Vampire", "Clean running water deals 1d4 when it is immersed, but does not stop it crossing. This is the "
   "whole difference that matters in a land of cisterns."),
 ],
 "Pale House": [
  ("Pale House Taxes", "When it cannot think of anything better to do, it levies a random tax on whoever is present. "
   "Roll on the table Umberhall: Pale House Taxes (the book's own is RPL p.158). Bishops call theirs tithes."),
  ("In the Royal Hunt", "Serves the Pale King on his travels and in his hunt for the Sphinx and the Unicorn."),
 ],
}

GROUPS = {
 "Cheshire Cat": [
  ("Hovers", "Floats at any height up to twenty feet."),
  ("Partial Vanishing", "As an ordinary action it can make any part of its body invisible. The part still works, but cannot "
   "touch anything."),
  ("Magic Finds the Visible Part", "Any spell can affect it so long as the spell can target at least one visible part of it."),
  ("Tracing", "Uses its Tracing on the chattiest, most curious or most gullible character it meets, then works them as an "
   "unknowing spy."),
  ("Watches the Kittens", "Suspects the black and white kittens (the Colorless Queen and the Red Brides in disguise) of "
   "plotting against the House of Hearts, and steers characters toward them, trading common knowledge for their news."),
 ],
 "Harmless Animals": [
  ("Keen Senses", "Hears, sees and smells far better than a person."),
  ("Trinkets and Ballots", "Adore small gifts such as thimbles and trail mix, and spend their spare time on straw polls, "
   "caucuses and elections."),
  ("Speak With the Shrunken", "A character shrunk to roughly the animal's size can talk with it normally."),
 ],
 "Colorless Bishop": [
  ("Ooze Retreat", "At 0 hit points it becomes white ooze and seeps away at double speed, reforming as a small white chess "
   "bishop that regains 1 hit point an hour, invulnerable and helpless until it is whole. A drop of blood from a vampire of "
   "equal or higher rank revives it at once."),
  ("Gout of Corruption", "Twice a day it vomits a steaming river of ooze in a 10-by-50-foot line; foes dodge or take damage as "
   "Cause Serious Wounds and lose a point of Wisdom a day until holy water or a curing spell. Non-magical objects in the gout "
   "corrode away, and holy things it touches become unholy."),
  ("Jellyfish Foetus", "Can become a swimming foetus with a jellyfish face, keeping its hit points, able to Charm or bite the "
   "helpless."),
  ("Touch of Antithesis", "Once a day, an enemy cleric it touches can neither use nor be affected by divine magic for two "
   "days. No save."),
  ("Gospel of Slime", "Teaches the Gospel of Slime, advises the Colorless Queen, and commands her pawns."),
 ],
 "Colorless Knight": [
  ("White-Mist Retreat", "At 0 hit points it becomes white mist and reforms as a small white chess knight, regaining 1 hit "
   "point a round, and returns to its true shape at only 2."),
  ("Ray and Lionfish", "Can become a small creature somewhere between a manta ray and a lionfish, keeping its hit points."),
 ],
 "Colorless Pawn": [
  ("Sixteen Black Stones", "At 0 hit points it becomes sixteen black stones, regaining 1 hit point an hour until whole."),
  ("Lamprey", "Can become a lamprey eel, keeping its hit points, able to Charm or bite the helpless."),
  ("Worm-Tailed", "Has no legs: its lower body is the tail of a white worm. Travels with the Queen as her servant."),
  ("Rank Is Everything", "One of eight ranks; its rank sets its hit points, attack bonus and cleverness."),
 ],
 "Colorless Queen": [
  ("Kitten and Fish", "Can become a white kitten, or a fish that swims at double speed."),
  ("Eelcurse", "A permanent curse. Anything of 5 hit dice or less that the target touches, or kills in melee, bursts into "
   "pale lamprey eels that attack the target four times a round. Only Remove Curse ends it."),
  ("Charm the Susceptible", "Her Charm is saved against at −4 by anyone naturally attracted to women."),
  ("The Queen's Schemes", "Means to spread her power in Voivodja, to seduce the Hatter and learn his magic, and to make one "
   "of her thralls Red Queen by setting the Red Brides against each other and against the Red King."),
 ],
 "Colorless Rook": [
  ("Oracle in the Head-Bath", "A vampire floating in the sea water inside its sawn-open head can read one creature's fate a "
   "round. The querent rolls 5d20 and notes the order: those are its next five d20 results. One reading per querent per day."),
  ("Spell Echo", "Any spell spoken from inside the head-bath is cast twice that round."),
  ("Spill It", "Spilling the water from its head leaves it inert until refilled."),
  ("Trampling Team", "The horses hauling it can trample, at the risk of spilling the water."),
 ],
 "Decapitated Lords": [
  ("Two Attacks", "Attacks twice a round."),
  ("Deaf to Arcane Magic", "Immune to cast arcane magic, though not to magic items made in Voivodja."),
  ("Shriek Retreat", "At 0 hit points it becomes a shrieking sound, touchable only by things that absorb sound, and reforms "
   "as a playing card that regains 1 hit point an hour until it has 20. A king's or queen's blood revives it."),
  ("Wolf", "Can become a wolf, keeping its hit points."),
  ("Command the Suit", "Restored to its body, it immediately commands every vampire of its suit."),
  ("Antimonarch", "A head placed on the wrong body makes an antimonarch: the same powers without command of a suit, and a "
   "character shaped by the mismatch."),
 ],
 "The Duchess": [
  ("Merciful Transformations", "Three times a day she turns someone into a farm or prey animal, usually out of pity, so the "
   "vampires will not eat them."),
  ("Crushing Bore", "Anyone who talks with her for more than thirty seconds must save or lose a point of Wisdom."),
  ("Impervious", "Immune to magic."),
 ],
 "Footmen in Livery": [
  ("Masks by Day, Heads by Night", "By day they are men in unconvincing animal masks; by night they have the animals' real "
   "heads. On the Quiet Side they are plain animals by day and animal-headed men in unconvincing human masks by night."),
  ("Moved by the Right Magic", "Vulnerable to spells that affect animals, people or monsters."),
  ("Confused", "Supremely confused. The Heart Queen's are loud in their idiocy; the Colorless Queen's are vacant and silent."),
 ],
 "The Great Grub": [
  ("Oracle", "Bound to give one useful truth a day, always mixed with lies and remarks of no use at all."),
  ("Size Unseen", "Insect, cat, person or ogre in size, and it only changes when nobody is watching. The mushroom changes "
   "with it."),
  ("The Mushroom", "A piece from the eastern half shrinks whoever eats it; the western half makes them grow."),
  ("Provoked Only", "Languid and apathetic, it attacks only if it or its possessions are threatened."),
  ("Paralysing Tentacles", "Eight tentacles a round; each hit is a save or paralysis for an hour."),
  ("Chews the Helpless", "Eats a paralysed or helpless victim for 1d8 a round."),
 ],
 "Guests": [
  ("Formal Reception", "A devouring lord from the Incorrect Realities, summoned by bishops. The rite needs an hour's "
   "preparation in a proper reception room, a banquet with a sacrifice, a living host for it to emerge from, contracts and "
   "fine print, and a formal greeting of at least fifteen lines in blank verse or rhyming hexameter."),
  ("Unpredictable Gifts", "Its powers are rolled when it arrives."),
 ],
 "The Hatter": [
  ("Born Backwards", "Remembers the future but not the past, and grows less competent every day."),
  ("Ricocheting Days", "Time in Voivodja ricochets: some days he is young, some old, some bitter, some clever. On young days "
   "he can only carry messages away from the Pale King."),
  ("Drunken Timecraft", "Each round roll 1d8. 1: tuneless singing confuses everyone within 50 feet. 2: he and a touched "
   "target vanish and return two rounds later. 3: he and his allies gain a round. 4: he steals a round from a visible foe. "
   "5: drains a level from the nearest foe and absorbs every memory since they last levelled. 6: targets fall asleep and "
   "bleed 1d4 a round. 7-8: his watch breaks."),
  ("The Broken Watch", "His ordinary watch soothes him. While it is broken he casts nothing as normal, and he is always "
   "drunk. Fixing it is his only real concern."),
  ("The Hare in His Hat", "The March Hare lives in his hat, carrying things to the Pale King that he can only carry away."),
 ],
 "The Heart Queen": [
  ("Turn the Spell", "Her chance of reflecting a harmful spell onto its caster equals her current hit points. Otherwise immune "
   "to cast magic, though not to magic items made in Voivodja."),
  ("Two Actions", "Acts twice a round."),
  ("Power Word: Crawl", "Once a day. Everyone in earshot saves or crawls at half speed, attacking at −4, until they are out "
   "of her sight and at least a hundred yards away (out of her castle, if in it), or until they eat something. Nobody is "
   "told the second way out."),
  ("Heart-Card Retreat", "At 0 hit points she becomes a shrieking sound and reforms as a queen of hearts, regaining 1 hit point "
   "a round until she has 10."),
  ("White Wolf", "Can become a white wolf with scattered bright red marks."),
  ("Charm the Susceptible", "Her Charm is saved against at −4 by anyone naturally attracted to women."),
 ],
 "Horses": [
  ("Rocking Horse", "Gyorslan quarterhorse. To virgins and clerics it looks like a rocking horse in motion."),
  ("Pale Horse", "Osc Lithicum stalking horse. When it dies a horse-headed ghoul bursts from its entrails and strangles every "
   "non-vampire within seven feet at once, then dies itself."),
  ("Avenges Its Rider", "Voivodjan warlander. A carnivorous black destrier that hunts down and tries to eat anyone who kills "
   "its rider in its sight."),
  ("Swimmer and Hunter", "The white coursers of the Colorless House swim well and are used for hunting."),
 ],
 "The Jabberwock": [
  ("Claws That Catch", "Grapples up to two foes at once. A called shot against the claw at −3 frees a victim."),
  ("Jaws That Bite", "A foe it holds is bitten automatically the next round."),
  ("Burble", "Spends an attack burbling. Within 200 feet, every time a player announces an action there is an even chance "
   "their character does the opposite, for as long as the burbling lasts."),
  ("Eyes of Flame", "Its eyes throw constant light and heat; anything within ten feet may burst into flame."),
  ("Climb the Monster", "Each round spent climbing it rather than attacking grants +2 to hit and damage from the new "
   "position. Holding on happens on its turn and costs no action."),
  ("As Old as the War", "Its age, and so its attacks and hit points, is different each time it is met."),
 ],
 "King of Hearts": [
  ("Reverses Her Verdicts", "Timid in company, but out of the Queen's hearing he quietly overturns her cruellest sentences."),
  ("Able General", "As good a general as Voivodja has."),
  ("Poor at Croquet", "His game is severely wanting."),
  ("King-Card Retreat", "At 0 hit points he becomes mist and reforms as a king of hearts, regaining 1 hit point an hour "
   "until he has 20."),
 ],
 "Jub": [
  ("Two Bodies, One Life", "A bird of paradise the size of a vulture and a dead-eyed reptile the size of a fat cat, always "
   "within 100 feet of each other. Both act each round and they share one pool of hit points: when one dies, so does the other."),
  ("Shriek", "The bird's shriek works as Cause Fear."),
  ("Jub Eye", "The reptile's stare makes one target save or spend the round vomiting."),
 ],
 "Knave of Hearts": [
  ("Strikes From Hiding", "Attacks from stealth whenever he can and backstabs for heavy damage. Avoids any fair fight."),
  ("The Magpie Candle", "Carries a hogfat candle held in a stuffed magpie's throat. He can step into any shadow its light "
   "casts and step out of any shadow cast by a horse, a hound or a hare."),
  ("Steals Confections", "Steals baked goods, and at present the Pale King's, which the Heart Queen wants copied."),
  ("Rat-Swarm Retreat", "At 0 hit points he becomes a small swarm of rats and reforms as a jack of hearts."),
  ("Charm the Susceptible", "His Charm is saved against at −4 by anyone naturally attracted to men."),
 ],
 "Little Crocodiles": [
  ("Canal-Dwellers", "Infest the straight canals around the Gardens' grassy squares; black, white and grey."),
  ("Prized Skins", "Their skins fetch a good price."),
 ],
 "The March Hare": [
  ("The Returner", "Brings objects and messages to the Pale King and is utterly unable to carry anything from him."),
  ("Power Word: Bleed", "Five times a day. Everyone who hears it bleeds from the eyes, with damage rising round by round "
   "from 1d4 to 1d20 and back down again, until they can no longer see the Hare, even if it is dead."),
  ("Speaks All Tongues", "Speaks the languages of people and animals."),
  ("Not a Duck", "On the Quiet Side it looks like a duck, but is not one."),
  ("Knows Where the Unicorn Is", "It is rumoured to know where the Unicorn is. It is in careful talks with the Rabbit about "
   "the Pale King aiding the Heart Queen."),
 ],
 "Mome Rath": [
  ("Bellows at Danger", "Bellows at the approach of anything that alarms it."),
  ("Gnaws the Burned Dead", "Gnaws the bones of the dead in fields where bodies burned."),
  ("Warpig", "The Red King's forces ride them to war."),
  ("Swims Like a Spaniel", "Swims as well as a water dog."),
  ("Feeds on Failure", "Every miss against it heals it 1d4. A natural 1 against it gives it an extra attack each round."),
 ],
 "Nageire": [
  ("Rooted Crawler", "A thirty-foot serpentine flower with an elven child's head among its petals, anchored in the earth "
   "but dragging itself about on thin clawed arms. Witches and druids can summon them."),
  ("Rose: Thorned Grip", "A thorned grapple that keeps tearing each round it holds."),
  ("Tiger Lily: Dread", "May Cause Fear three times a day instead of grappling."),
  ("Violet: The Craving", "Its poison brings hallucinations, and a fierce craving for a food the victim has seen but never "
   "eaten. It lasts until they eat it, and afterwards they never want it again."),
 ],
 "Order of Clubs": [
  ("Salamander Retreat", "At 0 hit points it becomes a salamander and reforms as a playing card, regaining 1 hit point a "
   "round, and returns to its true shape at 2."),
  ("Shrike", "Can become a shrike and fly at double speed."),
  ("Winged Cavalry", "Huszárs: fast light cavalry, recognised by the small ornamental wings worked onto their armour."),
  ("Entangling Bola", "Their black bola entangles and brings a rider down."),
 ],
 "Order of Diamonds": [
  ("Card Retreat", "At 0 hit points it becomes an inert playing card, regaining 1 hit point an hour until whole."),
  ("Bird of Paradise", "Can become a small, strange, flightless bird of paradise."),
  ("Confusing Poison", "Its poisoned dagger confuses whoever it cuts."),
  ("Tarts, Pepper and Croquet", "Courtiers, fond of tarts, pepper and games, above all croquet. All three are currency."),
  ("Walks a Lobster", "Advertises its idle wealth by walking a blue or black lobster on a lead."),
 ],
 "Order of Hearts": [
  ("Maggot Retreat", "At 0 hit points it becomes a maggot that crawls away and reforms as a playing card."),
  ("Swarm of Maggots", "At will it can become a breadbox-sized swarm of maggots."),
  ("Unsettling", "Nobody within 100 feet who knows it is there can cast spells, pick locks or do any delicate work."),
  ("In Unison", "Vampire children with a red heart tattooed over the left eye, who speak in unison."),
  ("Outranks Every Suit", "Even a low heart outranks a high card of Diamonds, Clubs or Spades."),
 ],
 "Order of Spades": [
  ("Mute", "Cannot speak."),
  ("Scarecrow", "Stands lolling like a scarecrow with its arms out, waiting for birds to land on it so it can feed."),
  ("Painted Rank", "Its rank is painted on its forehead in Roman numerals. The lowest of the four orders."),
  ("Shrike", "Can become a shrike and fly at double speed."),
  ("Centipede Retreat", "At 0 hit points it becomes a centipede that creeps away and reforms as a playing card."),
 ],
 "Ozwick": [
  ("The Pseudoturtle's Friend", "A gryphon and a friend of the Pseudoturtle, who strongly disapproves of the murders its "
   "schemes keep requiring."),
 ],
 "Pale Bishop": [
  ("Chess-Bishop Retreat", "At 0 hit points it becomes mist and reforms as a small white chess bishop, regaining 1 hit point "
   "an hour until whole."),
  ("Blasphemous Frolic", "Twice a day. Every foe within 50 feet is seized with the urge to desecrate the remains of any dead "
   "thing in sight; the save is at −1 per corpse visible, and the urge lasts ten seconds per corpse. Holy objects the "
   "afflicted touch become unholy until they are baptised."),
  ("Gospel of the Uncreator", "Old men, or men with the heads of goats, who teach the Gospel of the Uncreator."),
  ("Touch of Antithesis", "Once a day, an enemy cleric it touches can neither use nor be affected by divine magic for two "
   "days."),
 ],
 "The Pale King": [
  ("Speaks to Beasts and Monsters", "Speaks the language of every animal and monster."),
  ("Confections of Loyalty", "Has no Charm or bite, but always carries jellies and cakes. Anyone who shares them becomes "
   "loyal to whoever provided them until that person is slain."),
  ("Two Attacks", "Attacks twice a round."),
  ("Heeds the Hatter", "Undecided in the Slow War, cautious, forever looking for new lands to tax, and always guided in the "
   "end by his Hatter."),
  ("White-King Retreat", "At 0 hit points he becomes mist and reforms as a white chess king, regaining 1 hit point an hour "
   "until he has 20."),
 ],
 "Pale Knight": [
  ("Chess-Knight Retreat", "At 0 hit points it becomes mist and reforms as a white chess knight, regaining 1 hit point a "
   "round until whole."),
  ("Code of Chivalry", "Follows a strict and genuine code of chivalry."),
  ("Hunting and Romance", "Fond of hunting and romance, and enamoured of religious artefacts."),
  ("Lance", "Mounted, charges with a lance for 1d10."),
 ],
 "Pale Pawn": [
  ("White-Pawn Retreat", "At 0 hit points it becomes an inert white chess pawn, regaining 1 hit point an hour until whole."),
  ("White Fox", "Can become a white fox, keeping its hit points, able to Charm, strike or bite the helpless."),
  ("Ruffs and Pastries", "Wears a wide ruff and eats pastries soaked in blood and white wine."),
  ("Rank Is Everything", "One of eight ranks; its rank sets its hit points, attack bonus and cleverness."),
 ],
 "Pale Rook": [
  ("Fights in Pairs", "Rooks fight in pairs, and are left- or right-handed."),
  ("Left-Handed", "A telescoping morningstar that hits anything it can see within 40 feet, whatever the distance. Useless "
   "if the rook is blinded."),
  ("Right-Handed", "A mace that hits anything it can reach, whether it can see it or not."),
  ("Inert for Days", "Lolls unmoving in a blood-filled pool in a lonely tower for days at a time, inventing stratagems."),
  ("Immune to Magic", "Spells do not affect it."),
 ],
 "The Pseudoturtle": [
  ("A Lizard in a Stolen Shell", "Not a turtle: a lizard that killed a turtle, climbed into its shell and grew too fat to "
   "leave. The Heart Queen made it her vizier when she found out."),
  ("Corpse to Corpse", "Climbs into any corpse or carcass in Voivodja and comes out of any other."),
  ("Sleep Bite", "Its bite forces a save or unconsciousness for a few rounds."),
  ("Charm and Suggestion", "Can Charm or make a Suggestion as a powerful magic-user."),
  ("A Shell of Gems", "Extravagantly jewelled. Immune to magic, but not to magic items."),
 ],
 "Pudding": [
  ("Talks Its Way Out", "Neither threatens nor pleads while it fights, but tries to convince its eater that it is far too "
   "interesting to eat."),
  ("Splits", "Any weapon that is not porcelain, and not wet with spit, divides it into two puddings."),
  ("Dissolves Armour and Flesh", "Dissolves armour a point at a time, and flesh or anything except porcelain or saliva."),
  ("Cold and Heat", "Cold slows it to half speed but makes it impossible to eat. Heat and lightning do nothing and toughen it."),
  ("Will Not Bite a Vampire", "Its voice is pathetic and hoarse, and it will not attack vampires."),
  ("Eaten With Forks", "The proper method is two or three porcelain forks, eating it before it eats you. Eating it takes a "
   "grapple and deals it damage each round."),
  ("The Proof Is in the Pudding", "If characters are looking for evidence of any misdeed and kill a pudding, the proof will "
   "be in the pudding."),
  ("A Valuable Recipe", "An unusual pudding recipe, or a sample, is worth a good deal to a baker who lacks it."),
 ],
 "The Rabbit": [
  ("Easily Overlooked", "Unless it is carrying something or talking, noticing it is anything unusual takes a Wisdom check at "
   "−5. Always mention a rabbit among the creatures in a scene."),
  ("Speaks All Tongues", "Speaks every language. Spymaster and messenger to the Heart Queen."),
  ("Imperious", "Rabbits command respect among prey animals, and this one treats other animals accordingly."),
  ("Takes the Shrunken for Staff", "Anyone shrunk to its size is mistaken for an employee and ordered to help."),
  ("Suggestion", "Twice a day, as a powerful magic-user."),
  ("Burst of Speed", "Once a day it triples its speed for three rounds."),
 ],
 "Red Bishop": [
  ("Blood-Pool Retreat", "At 0 hit points it becomes a pool of blood and reforms as a red chess bishop."),
  ("Tears of Blood", "Twice a day, no save. Every foe within 50 feet weeps blood for 1d4 a round until they defeat foes whose "
   "levels or hit dice equal their own. Nothing else lifts it, and holy things the tears touch become unholy."),
  ("Crows", "Can become a monstrous vulture-sized crow."),
  ("Gold Mask", "Wears a gold mask and teaches the Gospel of Bleeding."),
 ],
 "Red Brides": [
  ("Black Kittens", "The three Red Brides roam as black kittens while the Red King is distracted."),
  ("The Brides' Schemes", "Tizala means to kill the other brides, frame someone and marry the King; Ildanna means to kill the "
   "King; Ilona is loyal and rigid, and has liars and flatterers put to death."),
  ("Curious and Kind", "Curious about characters and kind to them unless they interfere, and love explaining things and "
   "asking questions."),
  ("Red-Queen Retreat", "At 0 hit points she becomes a pool of blood and reforms as a red chess queen."),
  ("A New Bride", "If a bride dies, the others recruit a replacement, each with her own purpose in mind."),
 ],
 "The Red King": [
  ("Sleeps Behind the Glass", "By day he sleeps in a coffin on the Quiet Side of his castle's mirrors; by night he feasts "
   "and schemes."),
  ("Deaf to Arcane Magic", "Immune to cast arcane magic, though not to magic items made in Voivodja."),
  ("Red-King Retreat", "At 0 hit points he becomes a pool of blood and reforms as a red chess king, regaining 1 hit point a "
   "round, and returns at only 5."),
  ("Great Bat", "Can become a large black bat."),
  ("Temperament", "Vain, arrogant, courteous, quick to anger, obliging, and generous when it suits him."),
 ],
 "Red Knight": [
  ("Lizard Retreat", "At 0 hit points it becomes a tiny lizard and reforms as a red chess knight, regaining 1 hit point a "
   "round until it has 20."),
  ("Bat", "Can become a bat."),
  ("Dragoon", "Long straight black hair and bright lacquered plate."),
 ],
 "Red Pawn": [
  ("Needle Legs", "Its lower legs are long lean needles. It strides fifteen feet tall across the land, impaling small "
   "creatures and eating them."),
  ("Gnat Retreat", "At 0 hit points it becomes a swarm of gnats and reforms as a red chess pawn."),
  ("Vermilion Scorpion", "Can become a vermilion scorpion, keeping its hit points."),
 ],
 "Red Rook": [
  ("Riddle Hold", "Asks one foe a riddle a round. The foe cannot move until it is answered by anyone within earshot; a wrong "
   "answer deals 2d6 and giving up deals 3d6. It lasts until the rook dies or the riddle is answered."),
  ("Nonsense Riddles", "It sometimes asks riddles with no answer. Saying so, in suitably blunt terms, breaks the hold."),
  ("Carried by Pawns", "By night it is carried about on a palanquin by teams of red pawns."),
  ("Throws the Floor", "Tears up clods of earth or floor and throws them."),
  ("Bites the Weapon", "Attacked from arm's length, it may bite the weapon instead."),
 ],
 "The Sleeper": [
  ("Two Shapes", "Either a very tired dormouse, which speaks every language rather incoherently, or the corpse of a very "
   "beautiful woman, which can only lie there."),
  ("Teapot to Teapot", "As a mouse it can climb into any teapot or jar and curl up at the bottom of any other in Voivodja at "
   "once."),
  ("Listens", "Lies somewhere inconspicuous and listens for anything useful."),
  ("Sleep-Bringing", "Anyone who eats it sleeps for three days."),
  ("Immune to Magic", "Spells do not affect it."),
 ],
 "The Sphinx": [
  ("Near-Omniscient", "Speaks every language and knows practically everything worth knowing; when in doubt, she knows."),
  ("Excellent Jokes", "Her jokes work as Hideous Laughter on everyone in earshot, for rounds equal to their Wisdom. She is "
   "disappointed that most of Voivodja is too mad or stupid to get them."),
  ("Stupefying Riddles", "Her riddles leave their targets present but stupefied, or can be run as a Red Rook's riddles."),
  ("Low Spirits", "At 20 hit points or less she grows depressed and talks about battle, the Unicorn and her hair; everyone "
   "present saves or is overcome with sympathy as if Charmed. A skilled barber may undo it by cutting her hair well."),
  ("Hunts the Unicorn", "Hunts the Unicorn and never catches it, and consults books for news of it."),
  ("Wingless Flight", "Has wings but does not fly; she climbs walls instead."),
 ],
 "Tiger": [
  ("Mauling", "If both of its claws hit the same target, it claws that target twice more."),
  ("No Taste for Vampire", "The Heart Queen's tiger. It will not eat vampire flesh."),
 ],
 "Tove": [
  ("Burrows and Climbs", "Burrows and climbs as well as it walks; some drop from trees. Always found wound round the "
   "pilasters beneath sundials."),
  ("Surprise Strike", "First round against a new target only, with great force."),
  ("Gyres Into Flesh", "Once its first strike lands, it gyres into the victim automatically every round."),
  ("Flees on a Miss", "If the surprise strike misses, it does not attack at all, but flees into the earth."),
  ("One Organ Each", "Each tove attacks one kind of organ only: this one livers, that one glands."),
  ("Malice and Cheese", "It attacks purely out of malice. It lives on cheese."),
 ],
 "The Unicorn": [
  ("Behind the Tree", "It may walk behind any tree and out from behind any other tree in any dense Voivodjan wood, unless "
   "it is also watched from the far side. Hunters try to surround it."),
  ("Gore", "Its horn counts as a stake for slaying vampires."),
  ("Immune to Magic and Poison", "Though not to magic items."),
  ("Fear and Cake", "Lives in fear of the Sphinx and sees most of Voivodja as an unclean carnival. It only fights or flees, "
   "but will eat cake if offered, and is fond of virgins."),
  ("Mane and Horn", "Its mane is worth a fortune to an alchemist or clothier; its whole horn grants immunity to poison."),
 ],
}

# which groups each of this module's actors carries (shared families first)
VAMP_V = ["Vampires", "Voivodjan Vampire"]
ACTOR_FEATURES = {
    "Mome Rath": ["Mome Rath"], "Mome Rath Shoat": ["Mome Rath"],
    "The Insufferable Boar": ["Mome Rath"], "The Crashing Boar": ["Mome Rath"],
    "Tove": ["Tove"], "The Great Grub": ["The Great Grub"], "The Pudding": ["Pudding"],
    "Pale Pawn": VAMP_V + ["Pale House", "Pale Pawn"],
    "Old Ceruse, the Tollkeeper": VAMP_V + ["Pale House", "Pale Pawn"],
    "Gammer Hollin, Chief Pawn": VAMP_V + ["Pale House", "Pale Pawn"],
    "Postmaster Wick": VAMP_V + ["Pale House", "Pale Pawn"],
    "Red Pawn": VAMP_V + ["Red Pawn"],
    "Order of Spades": VAMP_V + ["Order of Spades"], "A Spade Surveyor": VAMP_V + ["Order of Spades"],
    "Club of the Hearts": VAMP_V + ["Order of Clubs"],
    "Madder, 6 of Diamonds": VAMP_V + ["Order of Diamonds"],
    "Ebbet, a Pale Rook": ["Pale House", "Pale Rook"],
    "Sir Ansel of the Ordo Perilous": VAMP_V + ["Pale House", "Pale Knight"],
    "Colorless Pawn": ["Vampires", "Nephilidian Vampire", "Colorless Pawn"],
    "Footman in Livery": ["Footmen in Livery"],
    "Night-Horse": ["Horses"],
    "A Rabbit": ["The Rabbit"], "The Sleeper": ["The Sleeper"], "The Pseudoturtle": ["The Pseudoturtle"],
}

def all_features():
    """Every feature, as (group, name, description)."""
    out = []
    for g, fs in list(SHARED.items()) + list(GROUPS.items()):
        out += [(g, n, d) for n, d in fs]
    return out
