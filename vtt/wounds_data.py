"""Wound tables for Umberhall, in glog2d6's wound system.

In this system a creature's wound table is what it does TO you ("INFLICTS FROM" on the sheet): the weapon's table
wins, then the attacker's, then the world default. Each table here owns its roll -- its formula names @excess,
so damage past your last hit point shifts you down the table -- and every result points at an authored wound Item,
so the effects arrive exactly as written.

Every table is 1d6 + @excess across six bands, so a scratch past zero lands in the first two and a killing blow
reaches the last. Effect keys are the system's own (data/wounds.json):
  statReduction, movementReduction, noHealing, extendedHealing, sleepDisruption, deathOnFailure, combatEffect,
  attackPenalty, defensePenalty, reactionPenalty, multipleWounds, stacks, hpReroll, specialRoll, specialRemoval,
  autoRemoval.   specialRemoval: revenge | medical | prosthetic | last_wound | stitches (the default)
"""

# ten bands, so a table has ten results and the die reads finely: 1d6 + damage past 0 HP
BANDS = [(1, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 99)]
FORMULA = "1d6 + @excess"

def W(name, text, part="", maimed="", **fx):
    """One wound: name, description, body part, maimed text, effects."""
    return dict(name=name, text=text, part=part, maimed=maimed, fx=fx)

TABLES = {
# ------------------------------------------------------------------ the two defaults
"Vampire": ("What a vampire's mouth and hands leave in a person. A generic table for any vampire that does not "
            "have one of its own; every vampire in this module does. Turning is not on this table because it is not a wound: it "
            "follows any death from a vampire's bite, whatever was rolled here (see Makes Its Own).", [
  W("Two Neat Holes", "Clean punctures at the throat, already closing. They itch whenever a vampire is near, which is "
    "worth knowing. −1 CON until you rest and recover hit points.", "Neck",
    statReduction={"con": 1}, stacks=True, hpReroll="1d6"),
  W("Drawn Pale", "Enough blood is gone that you are cold in warm rooms and hungry for red meat. −1 STR and −1 CON. "
    "Heals slowly: it cannot be cleared in your next downtime.",
    statReduction={"str": 1, "con": 1}, extendedHealing=True, stacks=False, hpReroll="1d6"),
  W("The Lingering Charm", "Its voice is still in your head. You catch yourself defending it in conversation, and "
    "reaching for your weapon a moment late whenever it is near. −1 WIS and −1 to reaction. It only ends when the "
    "vampire that did this is destroyed for good.",
    statReduction={"wis": 1}, reactionPenalty=1, specialRemoval="revenge", stacks=False, hpReroll="1d8"),
  W("Torn at the Wrist", "It could not reach your throat, so it took the wrist instead and tore rather than bit. You "
    "cannot regain hit points until the wound is stitched shut, and for the rest of this fight you roll to stay "
    "conscious whenever you are struck. −1 CON.",
    "Arm", statReduction={"con": 1}, noHealing=True, combatEffect="unconscious_check", hpReroll="1d8"),
  W("Emptied", "It drank until your heart stuttered. Take two wounds. Your sleep is thin and cold and worth half a "
    "night's rest until this heals. −1 STR, −1 DEX and −1 CON.",
    statReduction={"str": 1, "dex": 1, "con": 1}, multipleWounds=2, sleepDisruption=0.5, extendedHealing=True,
    hpReroll="1d8"),
  W("Opened to the Spine", "It tore your throat open to the bone and drank with its face inside the wound. You can "
    "hear your own breath whistling through it. Take two wounds. A failed Trauma save now kills you. You cannot "
    "regain hit points or speak above a whisper until a medical specialist has closed it, and the scar will pull "
    "your head to one side for the rest of your life. −2 CON and −1 CHA.", "Neck",
    statReduction={"con": 2, "cha": 1}, multipleWounds=2, deathOnFailure=True, noHealing=True,
    specialRemoval="medical", hpReroll="1d8"),
]),

"Beast": ("Teeth, tusks, hooves and claws: a generic table for any ordinary animal, used here by the bats, rats, "
          "eels and root-grubs, which the book does not describe.", [
  W("Bitten", "A ring of tooth-marks, ragged and dirty. Roll to see where it bit. −1 STR until you rest.",
    statReduction={"str": 1}, stacks=True, specialRoll="bodyPart", hpReroll="1d6"),
  W("Mauled", "Shaken like a rat in a terrier's mouth. Everything aches. −1 DEX and −1 CON until you rest.",
    statReduction={"dex": 1, "con": 1}, stacks=False, hpReroll="1d6"),
  W("Gored", "A tusk or a horn went in and came out again. You cannot regain hit points until it is stitched shut.",
    "Abdomen", noHealing=True, hpReroll="1d8"),
  W("Trampled", "Knocked flat and run over. Your movement is capped at 10 feet until this heals.",
    "Leg", movementReduction=10, stacks=False, hpReroll="1d8"),
  W("Savaged", "It would not let go. Take two wounds, and for the rest of this fight roll to stay conscious whenever "
    "you are struck.", multipleWounds=2, combatEffect="unconscious_check", hpReroll="1d8"),
  W("Half-Eaten", "It started eating before you were dead. Part of you is gone for good: fit a prosthetic or find "
    "magic to replace it. After three months you have learned to live without it.", "",
    "Roll 1d6: 1 a hand, 2 a foot, 3 an ear and part of the scalp, 4 two fingers, 5 a strip of calf, 6 the nose.",
    specialRemoval="prosthetic", autoRemoval="3months", hpReroll="1d8"),
]),

# ------------------------------------------------------------------ the maze
"The Mourning Shears": ("It cuts things back into shape. Its wounds are straight, clean and tidy.", [
  W("Pruned", "A neat snip: a lock of hair, a sleeve, the tip of an ear. It was tidying you. −1 CHA until it grows back.",
    statReduction={"cha": 1}, stacks=True, hpReroll="1d6"),
  W("Cut Back to the Line", "A long straight cut, as if along a gardener's string. Roll to see where. You cannot "
    "regain hit points until it is stitched.", noHealing=True, stacks=True, specialRoll="bodyPart", hpReroll="1d8"),
  W("Trimmed of a Finger", "One finger, taken cleanly at the knuckle and dropped among the clippings. −1 DEX, and −1 "
    "to attack until you have learned the new grip.", "Hand", "One finger, gone at the knuckle.",
    statReduction={"dex": 1}, attackPenalty=1, hpReroll="1d6"),
  W("Hamstrung", "It cut you where you stood, so that you would stand still. Movement capped at 10 feet until this "
    "heals, which is exactly what it wanted.", "Leg", movementReduction=10, stacks=False, hpReroll="1d8"),
  W("Topiary Cut", "It cut you into a shape. Take two wounds, both perfectly straight. Until they heal you cannot hold "
    "a pose without trembling, so its blindness to the still is no use to you. −1 DEX.",
    statReduction={"dex": 1}, multipleWounds=2, hpReroll="1d8"),
  W("Shorn", "A hand, at the wrist, in one closing of the blades. Fit a prosthetic or find magic. The clippings "
    "under the Shears always hold one more hand than anybody remembers.", "Hand", "A hand, taken at the wrist.",
    statReduction={"str": 1}, specialRemoval="prosthetic", autoRemoval="3months", hpReroll="1d8"),
]),

"Tove": ("It gyres in, and it came for one particular organ. Each tove wants a different one.", [
  W("Gimbled", "A shallow spiral wound, slimed. It was only checking. −1 CON until you rest.", "Abdomen",
    statReduction={"con": 1}, stacks=True, hpReroll="1d6"),
  W("Liver-Sought", "It went for the liver and came close. Wine, and anything strong, now makes you sick for a day. "
    "−1 CON; heals slowly.", "Abdomen", statReduction={"con": 1}, extendedHealing=True, hpReroll="1d8"),
  W("Glands", "It took a gland. You sweat cold, and your voice has gone thin and high. −1 CHA and −1 to reaction.",
    "Neck", statReduction={"cha": 1}, reactionPenalty=1, hpReroll="1d6"),
  W("Gyred Deep", "A borehole through you, turned as it went. You cannot regain hit points until it is packed and "
    "stitched, and only cheese settles the pain.", noHealing=True, hpReroll="1d8"),
  W("Spleen Taken", "It took what it came for. Take two wounds. −1 STR and −1 CON until a medical specialist has seen you.",
    "Abdomen", statReduction={"str": 1, "con": 1}, multipleWounds=2, specialRemoval="medical", hpReroll="1d8"),
  W("Collected", "It gyred in and out the other side with an organ you needed. Take two wounds. A failed Trauma save "
    "now kills you until this heals. The tove will never trouble you again: you have nothing left that it wants.",
    multipleWounds=2, deathOnFailure=True, specialRemoval="medical", hpReroll="1d8"),
]),

"Hedge-Wasps": ("A humming topiary, disturbed.", [
  W("Stung", "Hot, itching welts. −1 DEX until you rest.", statReduction={"dex": 1}, stacks=True, hpReroll="1d6"),
  W("Swollen Shut", "One eye swollen closed. −1 to attack until the swelling goes down.", "Head",
    attackPenalty=1, stacks=False, hpReroll="1d6"),
  W("A Hundred Stings", "You are feverish and slow. −1 CON; heals slowly.", statReduction={"con": 1},
    extendedHealing=True, hpReroll="1d6"),
  W("Stung in the Throat", "Your throat is closing. Speaking hurts. −1 CON and −1 CHA.", "Neck",
    statReduction={"con": 1, "cha": 1}, hpReroll="1d8"),
  W("Poisoned Through", "The venom has reached your heart. Take two wounds, and roll to stay conscious whenever you "
    "are struck for the rest of this fight.", multipleWounds=2, combatEffect="unconscious_check", hpReroll="1d8"),
  W("The Body Turns on Itself", "Your own body has decided to kill you. Take two wounds. A failed Trauma save now "
    "kills you until a medical specialist treats you.", multipleWounds=2, deathOnFailure=True,
    specialRemoval="medical", hpReroll="1d8"),
]),

"Cinderlings": ("Ash from the portraits that burned in the gallery, still looking for their frames.", [
  W("Soot in the Lungs", "You cough grey for days. −1 CON until you rest.", statReduction={"con": 1},
    stacks=True, hpReroll="1d6"),
  W("Ash-Blind", "Ash in the eyes, gritty and burning. −1 to attack until they are washed with clean water.", "Head",
    attackPenalty=1, stacks=False, hpReroll="1d6"),
  W("Scorched", "Burned where the ash touched you, though it was cold at the time. Roll to see where. You cannot regain "
    "hit points until it is dressed.", noHealing=True, specialRoll="bodyPart", hpReroll="1d8"),
  W("Framed in Ash", "They pressed you like a canvas into a frame. Your outline stays grey. −1 DEX and −1 CHA.",
    statReduction={"dex": 1, "cha": 1}, hpReroll="1d8"),
  W("The Gallery Fire", "You smell smoke that is not there and hear canvases going up. Take two wounds. Your sleep is "
    "worth half a night's rest until this heals.", multipleWounds=2, sleepDisruption=0.5, hpReroll="1d8"),
  W("One of the Burned", "They have marked you as one of their own. Every Cinderling in the Undercroft knows you now "
    "and comes for you first. Take two wounds. −1 CON; heals slowly.", multipleWounds=2,
    statReduction={"con": 1}, extendedHealing=True, hpReroll="1d8"),
]),

# ------------------------------------------------------------------ the Undercroft
"The Varnish": ("Amber varnish, spread thin across a floor in the dark. It seals what it catches.", [
  W("Glazed", "A shine over your skin that will not wash off. It cracks when you smile. −1 CHA until it peels.",
    statReduction={"cha": 1}, stacks=True, hpReroll="1d6"),
  W("Sealed Joints", "Varnish set hard in the elbow and knuckles. −1 DEX until it is scraped out, which hurts.", "Arm",
    statReduction={"dex": 1}, hpReroll="1d6"),
  W("Torn Free", "It set around you and you tore loose, leaving skin behind. You cannot regain hit points until the "
    "raw patches are dressed.", noHealing=True, hpReroll="1d8"),
  W("Varnish Lung", "You breathed it in. Every breath tastes of turpentine. −1 CON; heals slowly.",
    statReduction={"con": 1}, extendedHealing=True, hpReroll="1d8"),
  W("Fixed", "It varnished you where you stood, like a finished canvas. Take two wounds. Movement is capped at 10 feet "
    "until a medical specialist cuts you out of the hardened layer.", multipleWounds=2, movementReduction=10,
    specialRemoval="medical", hpReroll="1d8"),
  W("Preserved", "It sealed your mouth and nose and waited. Take two wounds. A failed Trauma save now kills you until "
    "this heals; if it does, your body will never rot. Vermeil would bury you with great care.",
    multipleWounds=2, deathOnFailure=True, hpReroll="1d8"),
]),

"Sketched": ("Charcoal. The Studies, and the Watchman drawn on the vault wall, do not cut you: they draw on you. "
             "Every wound here also gives one Sketched mark (see the key).", [
  W("Smudged", "Part of you has gone faintly grey, like a drawing rubbed with a thumb. Roll to see where. One Sketched "
    "mark; water does not wash it off. −1 CHA.", statReduction={"cha": 1}, stacks=True, specialRoll="bodyPart",
    hpReroll="1d6"),
  W("Outlined", "Your edges have been drawn in, hard and black, and people see the lines before they see you. One "
    "Sketched mark. −1 CHA and −1 to reaction.", statReduction={"cha": 1}, reactionPenalty=1, hpReroll="1d6"),
  W("Crosshatched", "A limb has gone to hatching; you can see the paper through it. Roll to see which. One Sketched "
    "mark. −1 STR.", statReduction={"str": 1}, specialRoll="bodyPart", hpReroll="1d6"),
  W("Left Unfinished", "You have been drawn in and not coloured in. One Sketched mark. You cannot regain hit points "
    "until you are painted back: in Umberhall, the medical specialist is a painter.",
    noHealing=True, specialRemoval="medical", hpReroll="1d8"),
  W("Rubbed Out", "Part of your face has been erased. Take two wounds and two Sketched marks. −1 INT, −1 WIS and −1 CHA.",
    "Head", statReduction={"int": 1, "wis": 1, "cha": 1}, multipleWounds=2, hpReroll="1d8"),
  W("Very Nearly a Study", "You are three-quarters charcoal. Take two wounds. A failed Trauma save now does not kill "
    "you; it leaves you a Study: polite, walking, remembering one moment. Only paint can undo this.",
    multipleWounds=2, deathOnFailure=True, specialRemoval="medical", hpReroll="1d8"),
]),

"The Pudding": ("It dissolves everything except porcelain and spit.", [
  W("Custard Burn", "A sweet-smelling blister where it touched you. −1 DEX until you rest.",
    statReduction={"dex": 1}, stacks=True, hpReroll="1d6"),
  W("Armour Eaten", "It ate through your armour and into the padding. −1 to defence until what you wear is repaired "
    "or replaced.", defensePenalty=1, stacks=False, hpReroll="1d6"),
  W("Skin Dissolved", "A patch of skin simply gone, smooth and raw. Roll to see where. You cannot regain hit points "
    "until it is dressed.", noHealing=True, specialRoll="bodyPart", hpReroll="1d8"),
  W("Rendered Down", "Two fingers softened and fused together. −1 DEX and −1 to attack.", "Hand",
    statReduction={"dex": 1}, attackPenalty=1, hpReroll="1d8"),
  W("Half-Digested", "You were inside it for a round. Take two wounds. −1 STR and −1 CON, and everything you touch "
    "smells of cream for a month.", statReduction={"str": 1, "con": 1}, multipleWounds=2, extendedHealing=True,
    hpReroll="1d8"),
  W("Made Into Pudding", "A part of you is no longer entirely yours. Fit a prosthetic or find magic. The pudding, if it "
    "survives, has grown by exactly that much.", "", "Roll 1d6: 1-2 a hand, 3-4 a foot, 5 an ear, 6 the lower lip.",
    specialRemoval="prosthetic", autoRemoval="3months", hpReroll="1d8"),
]),

"The Great Grub": ("Eight paralysing tentacles, a mouth that chews the helpless, and a great deal of commentary.", [
  W("Brushed by a Tentacle", "Numb where it touched. −1 DEX until you rest.", statReduction={"dex": 1},
    stacks=True, hpReroll="1d6"),
  W("Stung Stiff", "Your limbs are slow to answer for a day. Movement capped at 20 feet.", movementReduction=20,
    stacks=False, hpReroll="1d6"),
  W("Chewed", "It chewed on you while you could not move, and made remarks about your posture. You cannot regain hit "
    "points until the bite is stitched.", noHealing=True, hpReroll="1d8"),
  W("Told a Truth", "While you lay paralysed it said one true thing about you, and you cannot stop hearing it. −1 WIS "
    "and −1 to reaction, until you have answered it properly.", statReduction={"wis": 1}, reactionPenalty=1,
    specialRemoval="revenge", hpReroll="1d8"),
  W("Paralysed Long", "The venom lingers in the blood. Take two wounds, and roll to stay conscious whenever you are "
    "struck for the rest of this fight.", multipleWounds=2, combatEffect="unconscious_check", hpReroll="1d8"),
  W("Half a Meal", "It had eaten a good part of you before it lost interest. Fit a prosthetic or find magic.", "",
    "Roll 1d6: 1-2 a hand, 3 a foot, 4 an ear, 5 two fingers, 6 a calf.",
    specialRemoval="prosthetic", autoRemoval="3months", hpReroll="1d8"),
]),

# ------------------------------------------------------------------ vampires with something worse of their own
"Red Pawn": ("Needle legs. It strides fifteen feet tall and impales small things on the way.", [
  W("Pricked", "A needle-leg's point, through the meat. Roll to see where. −1 STR until you rest.",
    statReduction={"str": 1}, stacks=True, specialRoll="bodyPart", hpReroll="1d6"),
  W("Pinned", "It stood on you. There is a hole straight through your foot. Movement capped at 10 feet.", "Leg",
    movementReduction=10, stacks=False, hpReroll="1d6"),
  W("Skewered", "Run through and lifted off the ground. You cannot regain hit points until the wound is stitched, "
    "front and back.", noHealing=True, hpReroll="1d8"),
  W("Carried Off", "It walked away fifteen feet tall with you on its leg, and dropped you. −1 DEX and −1 CON.",
    statReduction={"dex": 1, "con": 1}, hpReroll="1d8"),
  W("Impaled and Bitten", "It held you on the needle and bit. Take two wounds. −1 CON.", statReduction={"con": 1},
    multipleWounds=2, hpReroll="1d8"),
  W("Spitted", "It left you on the needle, like a shrike's larder. Take two wounds. A failed Trauma save now kills you "
    "until a medical specialist has closed both holes.", multipleWounds=2, deathOnFailure=True,
    specialRemoval="medical", hpReroll="1d8"),
]),

"Colorless Pawn": ("The Water House's pawns: worm-tailed, lamprey-mouthed, at home in the culverts.", [
  W("Ring of Teeth", "A round wound: a lamprey's mouth. Roll to see where. −1 CON until you rest.",
    statReduction={"con": 1}, stacks=True, specialRoll="bodyPart", hpReroll="1d6"),
  W("A Cold Wet Wound", "It will not stop weeping, and it smells of the cisterns. You cannot regain hit points until "
    "it is dried and stitched.", noHealing=True, hpReroll="1d8"),
  W("Latched", "It fixed its mouth on you and fed. −1 STR and −1 CON; heals slowly.",
    statReduction={"str": 1, "con": 1}, extendedHealing=True, hpReroll="1d8"),
  W("Drawn Toward Water", "You keep turning toward the sound of running water. −1 WIS, until the pawn that did this "
    "is destroyed.", statReduction={"wis": 1}, specialRemoval="revenge", hpReroll="1d8"),
  W("Drowned a Little", "Held under the culvert water. Take two wounds, and roll to stay conscious whenever you are "
    "struck for the rest of this fight.", multipleWounds=2, combatEffect="unconscious_check", hpReroll="1d8"),
  W("Mapped", "It fed long enough to learn you. The Water House now knows your face, your name and your way home. "
    "Take two wounds; a failed Trauma save kills you until this heals.", multipleWounds=2, deathOnFailure=True,
    hpReroll="1d8"),
]),

"Pale Rook": ("A telescoping morningstar that reaches anything it can see, swung by fifteen feet of solemn child.", [
  W("Grazed at a Distance", "The morningstar found you from across the cistern. −1 STR until you rest.",
    statReduction={"str": 1}, stacks=True, hpReroll="1d6"),
  W("Knocked Down", "A blow like a falling wall. −1 DEX, and −1 to attack for the rest of the fight.",
    statReduction={"dex": 1}, attackPenalty=1, stacks=False, hpReroll="1d6"),
  W("Ribs Stove In", "Breathing hurts. −1 CON, and for the rest of this fight you roll to stay conscious whenever you "
    "are struck.", "Chest", statReduction={"con": 1}, combatEffect="unconscious_check", hpReroll="1d8"),
  W("Shoulder Crushed", "The joint has gone to gravel. −1 STR and −1 DEX until a medical specialist sets it.",
    "Shoulder", statReduction={"str": 1, "dex": 1}, specialRemoval="medical", hpReroll="1d8"),
  W("Beaten Flat", "Take two wounds. Every bone aches in a new place. −1 to every stat; heals slowly.",
    statReduction={"str": 1, "dex": 1, "con": 1, "int": 1, "wis": 1, "cha": 1}, multipleWounds=2,
    extendedHealing=True, hpReroll="1d8"),
  W("Pulped", "He struck with a strategist's patience. Take two wounds. A failed Trauma save now kills you until this "
    "heals.", multipleWounds=2, deathOnFailure=True, hpReroll="1d8"),
]),
}

# Which table each actor inflicts from. Absent = the world's default table (people with ordinary weapons).
ACTOR_TABLES = {
    # the book's people and creatures, each on its own table
    **{n: "Pale Pawn" for n in ("Pale Pawn", "Old Ceruse, the Tollkeeper", "Gammer Hollin, Chief Pawn", "Postmaster Wick")},
    **{n: "Order of Spades" for n in ("Order of Spades", "A Spade Surveyor")},
    **{n: "Mome Rath" for n in ("Mome Rath", "Mome Rath Shoat", "The Insufferable Boar", "The Crashing Boar")},
    "Club of the Hearts": "Order of Clubs", "Madder, 6 of Diamonds": "Order of Diamonds",
    "Sir Ansel of the Ordo Perilous": "Pale Knight", "Red Pawn": "Red Pawn", "Colorless Pawn": "Colorless Pawn",
    "Ebbet, a Pale Rook": "Pale Rook", "Night-Horse": "Horses", "A Rabbit": "The Rabbit",
    "Footman in Livery": "Footmen in Livery", "The Pseudoturtle": "The Pseudoturtle", "The Sleeper": "The Sleeper",
    "Tove": "Tove", "The Pudding": "The Pudding", "The Great Grub": "The Great Grub",
    "Lord Oswin": "Lord Oswin",   # the other shapers' tables are here for their own sheets
    # Umberhall's own
    "The Mourning Shears": "The Mourning Shears", "Hedge-Wasp Swarm": "Hedge-Wasps", "Cinderling": "Cinderlings",
    "The Varnish": "The Varnish", "Study": "Sketched", "Study of a Watchman": "Sketched",
    # this module's ordinary animals, which the book does not describe
    **{n: "Beast" for n in ("Soot-Bat", "Giant Cellar Rat", "Cistern Eel", "Root-Grub")},
}

# a table for every character in A Red and Pleasant Land's bestiary
import wounds_rpl as _RPL
TABLES.update(_RPL.RPL)

# Four more wounds per table, interleaved by severity: two among the light results, two among the heavy.
import wounds_extra as _EX
import wounds_shapers as _SH

def _merge(six, extra):
    a, b, c, d = extra
    return [six[0], a, six[1], b, six[2], six[3], c, six[4], d, six[5]]

for _k, _x in _EX.EXTRA.items():
    _intro, _six = TABLES[_k]
    TABLES[_k] = (_intro, _merge(_six, [dict(name=n, text=t, part=p_, maimed=m, fx=_RPL.parse(code, i))
                                        for i, (n, t, code, p_, m) in enumerate(_x)]))
TABLES.update(_SH.SHAPERS)
import wounds_banks as _BK          # the Nine Banks: the place itself, and the man who works the sluice
TABLES.update(_BK.BANKS_WOUNDS)
ACTOR_TABLES["Mr Hythe, Sluice-Keeper"] = "Nine Banks"
for _k, (_i, _w) in TABLES.items():
    assert len(_w) == 10, f"{_k} has {len(_w)}"
    for _j, _wd in enumerate(_w):        # rebalance the max-HP reroll across ten bands
        _wd["fx"]["hpReroll"] = "1d6" if _j < 4 else "1d8"

def table_name(key):
    return f"Umberhall Wounds: {key}"
