"""A wound table for every creature and character in A Red and Pleasant Land's bestiary.

Mechanics are written in a compact code so the space goes on the flavour:
  str1 dex1 con1 int1 wis1 cha1 all1  stat reductions      mv10 mv20   movement cap
  nh  no healing        slow  extended healing         sl  sleep worth half      dof  death on a failed save
  uc  roll to stay conscious  atk1 def1 rea1  penalties   x2  two wounds          stk / once  stacks or not
  rev med pro last  special removal (revenge, doctor, prosthetic, clear every other wound first)
  3mo  heals on its own after three months                bp  roll a body part    rr:cha  reroll a stat
The max-HP reroll is 1d6 for the first two bands and 1d8 below that, unless a table says otherwise.
"""

def parse(code, band):
    fx, stats = {}, {}
    for tok in code.split():
        if tok[:3] in ("str", "dex", "con", "int", "wis", "cha") and tok[3:].isdigit(): stats[tok[:3]] = int(tok[3:])
        elif tok.startswith("all"): stats.update({k: int(tok[3:]) for k in ("str", "dex", "con", "int", "wis", "cha")})
        elif tok.startswith("mv"): fx["movementReduction"] = int(tok[2:])
        elif tok[:3] in ("atk", "def", "rea"):
            fx[{"atk": "attackPenalty", "def": "defensePenalty", "rea": "reactionPenalty"}[tok[:3]]] = int(tok[3:])
        elif tok == "nh": fx["noHealing"] = True
        elif tok == "slow": fx["extendedHealing"] = True
        elif tok == "sl": fx["sleepDisruption"] = 0.5
        elif tok == "dof": fx["deathOnFailure"] = True
        elif tok == "uc": fx["combatEffect"] = "unconscious_check"
        elif tok == "x2": fx["multipleWounds"] = 2
        elif tok == "stk": fx["stacks"] = True
        elif tok == "once": fx["stacks"] = False
        elif tok in ("rev", "med", "pro", "last"):
            fx["specialRemoval"] = {"rev": "revenge", "med": "medical", "pro": "prosthetic", "last": "last_wound"}[tok]
        elif tok == "3mo": fx["autoRemoval"] = "3months"
        elif tok == "bp": fx["specialRoll"] = "bodyPart"
        elif tok.startswith("rr:"): fx["rerollStat"] = tok[3:]
        else: raise ValueError(f"unknown code {tok!r}")
    if stats: fx["statReduction"] = stats
    fx.setdefault("hpReroll", "1d6" if band < 2 else "1d8")
    return fx

def T(intro, *rows):
    """rows: (name, text, code[, body part[, maimed]])"""
    out = []
    for i, r in enumerate(rows):
        name, text, code = r[:3]
        out.append(dict(name=name, text=text, part=r[3] if len(r) > 3 else "", maimed=r[4] if len(r) > 4 else "",
                        fx=parse(code, i)))
    assert len(out) in (6, 10), intro
    return intro, out

RPL = {
# =========================================================== the Heart Queen's house
"The Heart Queen": T("A vampire queen who can reflect your spells onto you and make you crawl. What she leaves is "
                     "humiliation first and injury second.",
  ("Made to Crawl", "Your knees are raw from crawling after her word, and you still flinch at the sound of her "
   "voice. −1 DEX until you rest.", "dex1 stk"),
  ("Your Own Spell", "She turned it back on you, and you felt it land the wrong way round. −1 INT until you rest.", "int1 stk"),
  ("Wolf-Bitten", "The white wolf with red marks had you by the arm. You cannot regain hit points until it is stitched.",
   "nh", "Arm"),
  ("A Queen's Grip", "She is stronger than anything her size should be: she broke your collarbone with one hand. −1 STR "
   "and −1 DEX until a doctor sets it.", "str1 dex1 med", "Shoulder"),
  ("Sentenced", "She sentenced you mid-fight and meant it. Take two wounds. You carry her verdict: −1 CHA and −1 to "
   "reaction with anyone of the House of Hearts, until you have had it overturned.", "x2 cha1 rea1 rev"),
  ("Off With Your Head", "She very nearly had it off. Your neck is laid open to the spine at the back. Take two wounds; "
   "a failed Trauma save now kills you, and you cannot turn your head until a doctor closes it.", "x2 dof med", "Neck"),
),
"King of Hearts": T("A timid king who reverses her sentences out of her hearing. When he does fight, he is apologetic.",
  ("A Reluctant Cut", "He hit you and looked sorry about it. −1 STR until you rest.", "str1 stk"),
  ("Knocked Down Politely", "He helped you down rather than let you fall. −1 DEX until you rest.", "dex1 stk"),
  ("A General's Blow", "He is, after all, the best general in Voivodja. A precise cut across the forearm. No healing "
   "until stitched.", "nh", "Arm"),
  ("Crushed Hand", "He took your sword hand in his and closed it, gently, until the bones went. −1 DEX and −1 to "
   "attack until a doctor sets them.", "dex1 atk1 med", "Hand"),
  ("Pardoned Too Late", "He pardoned you after the blow landed. Take two wounds. You owe him, and it weighs on you: "
   "−1 WIS until you repay him.", "x2 wis1 rev"),
  ("The Mist", "He became mist around you and drank from the inside of your mouth. Take two wounds; a failed Trauma save "
   "now kills you.", "x2 dof con1"),
),
"Knave of Hearts": T("He strikes from hiding, backstabs, and steps out of the shadow of a horse, a hound or a hare.",
  ("A Knife in the Dark", "You never saw him. −1 CON until you rest.", "con1 stk"),
  ("Pocket Cut", "He was after the pastry you were carrying, and the knife went through it into you. −1 DEX until you "
   "rest.", "dex1 stk"),
  ("Backstabbed", "Between the shoulder blades, deep. You cannot regain hit points until it is packed and stitched.",
   "nh", "Chest"),
  ("Gnawed", "He came apart into rats around you. Dozens of small bites. −1 CON; heals slowly.", "con1 slow"),
  ("From the Magpie's Shadow", "He stepped out of your own shadow behind you. Take two wounds; roll to stay conscious "
   "whenever struck. Your shadow twitches for a month.", "x2 uc"),
  ("Knifed Twelve Times", "He did not stop until you stopped moving. Take two wounds; a failed Trauma save now kills you, "
   "until a doctor has closed every one.", "x2 dof med"),
),
"Order of Hearts": T("Vampire children with a heart tattooed over the left eye, who speak in unison. Nobody near them "
                     "can do anything delicate.",
  ("Unsettled", "Their voices are still going in your head, all together. −1 WIS until you rest.", "wis1 stk"),
  ("Maggot-Bitten", "They broke into maggots around you. Small burrowing bites. −1 CON until you rest.", "con1 stk"),
  ("Tattooed", "One of them pressed its thumb over your left eye, and a small red heart came up under the skin. −1 CHA "
   "until it fades, which it does not.", "cha1 rev", "Head"),
  ("Swarmed", "The maggots got under your clothes and into the cuts. You cannot regain hit points until every one is "
   "picked out.", "nh"),
  ("Children's Strength", "It grabbed your leg with both hands and twisted until the knee went. Take two wounds. "
   "Movement capped at 10 feet until a doctor sets it.", "x2 mv10 med", "Leg"),
  ("Eaten in Unison", "They all bit at once, and all drank. Take two wounds; a failed Trauma save now kills you.",
   "x2 dof con1"),
),
"Order of Clubs": T("Huszárs of the House of Hearts, with sabres and bolas and ornamental wings on their armour.",
  ("Sabre Cut", "A light-cavalry slash, fast and shallow. Roll to see where. −1 STR until you rest.", "str1 stk bp"),
  ("Bola-Bound", "The black bola wrapped your legs and dropped you. Movement capped at 20 feet until the bruising goes.",
   "mv20 once", "Leg"),
  ("Ridden Down", "Knocked flat by a horse and a man with wings. Two ribs are gone. −1 CON and roll to stay conscious "
   "whenever struck.", "con1 uc", "Chest"),
  ("Shrike's Larder", "It became a shrike and hung you on a thorn by the ear. −1 CHA and no healing until the tear is "
   "stitched.", "cha1 nh", "Head"),
  ("The Charge", "A full cavalry charge went through you. Take two wounds. Movement capped at 10 feet.", "x2 mv10"),
  ("Salamander's Bite", "Burned where it bit, as the salamander does. Take two wounds; a failed Trauma save now kills you.",
   "x2 dof"),
),
"Order of Diamonds": T("Courtiers with poisoned daggers, lobsters on leads, and a passion for croquet.",
  ("A Courtier's Scratch", "A tiny cut. The poison was the point. −1 INT until you rest.", "int1 stk"),
  ("Confused", "The poison makes rooms rearrange themselves when you are not looking. −1 WIS and −1 to reaction.",
   "wis1 rea1 once"),
  ("Croqueted", "Struck on the head with a mallet, with excellent follow-through. −1 INT and −1 WIS until you rest.",
   "int1 wis1", "Head"),
  ("Lobster-Pinched", "The lobster on its lead took a finger at the second knuckle. −1 DEX and −1 to attack.",
   "dex1 atk1", "Hand", "The end of a finger."),
  ("Poisoned Through", "The dagger went in to the hilt, poison and all. Take two wounds. Your sleep is full of garden "
   "parties and is worth half a night's rest.", "x2 sl"),
  ("Pecked by a Bird of Paradise", "It became a strange flightless bird and pecked out your eye. Take two wounds; you "
   "need a glass eye or magic to replace it.", "x2 pro 3mo", "Head", "One eye."),
),
"Order of Spades": T("Mute scarecrows with their rank painted on the forehead, waiting for birds to land on them.",
  ("Held Like a Bird", "It caught you the way it catches birds, and held too tight. −1 STR until you rest.", "str1 stk"),
  ("Centipede Bites", "It came apart into a centipede that ran up your sleeve. −1 CON until you rest.", "con1 stk"),
  ("Scarecrow Grip", "Its arms do not bend back. Your arm did. −1 STR and −1 DEX until a doctor sets it.",
   "str1 dex1 med", "Arm"),
  ("Dug In", "It struck you with a spade, as they do. You cannot regain hit points until it is stitched.", "nh"),
  ("Buried a Little", "It started burying you before you were finished. Take two wounds. You wake every night sure there "
   "is earth in your mouth: sleep is worth half.", "x2 sl"),
  ("Shrike and Spade", "It hung you on a thorn and dug at you with the spade. Take two wounds; a failed Trauma save now "
   "kills you.", "x2 dof"),
),
"The Rabbit": T("The Heart Queen's spymaster. It bites, and it suggests.",
  ("Nipped", "A sharp little bite on the ankle. −1 DEX until you rest.", "dex1 stk", "Leg"),
  ("Overlooked", "You forgot it was there, which was how it bit you. −1 WIS until you rest.", "wis1 stk"),
  ("A Suggestion", "It suggested something and you did it. You still half think it was your idea. −1 WIS and −1 to "
   "reaction until you have undone it.", "wis1 rea1 rev"),
  ("Hamstrung", "Bitten through the tendon at the back of the heel. Movement capped at 10 feet.", "mv10", "Leg"),
  ("Noted Down", "It bit you and then wrote something about you in its notebook. Take two wounds. The Heart Queen now "
   "knows your name and your weakness.", "x2 rea1"),
  ("Burst of Speed", "It hit you at triple speed. Take two wounds; roll to stay conscious whenever struck.", "x2 uc"),
),
"The Pseudoturtle": T("A lizard in a stolen jewelled shell, who travels from corpse to corpse and bites to put you to "
                      "sleep.",
  ("Drowsy", "Its bite brought on sleep for a moment, and you have been tired since. −1 WIS until you rest.", "wis1 stk"),
  ("Charmed a Little", "You find yourself agreeing with it. −1 WIS and −1 to reaction.", "wis1 rea1 once"),
  ("Slept Through It", "It bit, you slept, and it bit again while you slept. No healing until stitched.", "nh"),
  ("Crawled Out of a Corpse", "It came out of the body beside you and bit deep. The wound smells of the dead. −1 CON; "
   "heals slowly.", "con1 slow"),
  ("Long Sleep", "Two wounds. For a month you fall asleep whenever you sit still for long: sleep is worth half.", "x2 sl"),
  ("Suggested to Death", "It suggested you stop breathing. Take two wounds; a failed Trauma save now kills you.",
   "x2 dof"),
),
"Tiger": T("The Heart Queen's tiger. If both claws land, it rakes twice more.",
  ("Clawed", "Four long lines. Roll to see where. −1 STR until you rest.", "str1 stk bp"),
  ("Pounced", "It landed on you from above. −1 DEX and −1 CON until you rest.", "dex1 con1 once"),
  ("Raked", "Both claws, then twice more. You cannot regain hit points until every line is stitched.", "nh"),
  ("Jaw on the Neck", "It had you by the back of the neck and shook. −1 STR and −1 CON; roll to stay conscious whenever "
   "struck.", "str1 con1 uc", "Neck"),
  ("Mauled", "Take two wounds. The scars will look like stripes.", "x2 cha1"),
  ("Eaten From the Belly", "It opened your stomach. Take two wounds; a failed Trauma save now kills you, until a doctor "
   "has put you back.", "x2 dof med", "Abdomen"),
),
"The Duchess": T("She turns people into farm and prey animals, out of mercy, and she is crushingly boring.",
  ("Bored Numb", "She talked at you for thirty seconds. −1 WIS until you rest.", "wis1 stk"),
  ("A Trotter", "One hand has become a pig's trotter. −1 DEX and −1 to attack until it turns back.", "dex1 atk1 once",
   "Hand"),
  ("Mercy", "She turned your legs into a goat's for your own good. Movement capped at 20 feet on stairs, doors and "
   "anything made for people, until they turn back.", "mv20 rev", "Leg"),
  ("Chicken-Headed", "For an hour you had a hen's head, and something of the hen stayed. −1 INT and −1 CHA.",
   "int1 cha1", "Head"),
  ("Very Nearly a Sheep", "Two wounds. Your hair has gone to wool and will not cut. −1 CHA; −1 INT.", "x2 cha1 int1"),
  ("Merciful Entirely", "She turned you into a rabbit to save you from the vampires, and turning back hurt. Take two "
   "wounds. Reroll your Charisma.", "x2 rr:cha all1"),
),
"Footmen in Livery": T("By day men in animal masks; by night the heads are real.",
  ("Rapier Point", "A neat thrust. −1 CON until you rest.", "con1 stk"),
  ("Confidently Wrong", "It told you which way was out, and you believed it. −1 WIS until you rest.", "wis1 stk"),
  ("Bitten by a Real Head", "Night had fallen, and the mask was not a mask. No healing until stitched.", "nh", "Arm"),
  ("Run Through", "The rapier went in and out the back. −1 STR and −1 CON; roll to stay conscious whenever struck.",
   "str1 con1 uc", "Chest"),
  ("Gored by a Stag's Head", "Take two wounds. Movement capped at 20 feet.", "x2 mv20"),
  ("Eaten by the Wolf's Head", "Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
# =========================================================== the Pale House
"The Pale King": T("He has no bite and no charm, only his hands, his crown, and his confections.",
  ("Struck With a Ringed Hand", "The rings cut. −1 CHA until you rest.", "cha1 stk", "Head"),
  ("A Confection", "You ate something he offered, and now you are loyal to him. −1 WIS; this does not heal until he is "
   "dead.", "wis1 rev"),
  ("Two Blows", "He hits twice, and both land in the same place. −1 STR and −1 CON until you rest.", "str1 con1 once"),
  ("Crushed Ribs", "He embraced you. Take −1 CON and roll to stay conscious whenever struck.", "con1 uc", "Chest"),
  ("Taxed in Flesh", "He levied a tax and took it from you directly. Take two wounds; roll to see where. You need a "
   "prosthetic or magic to replace what was collected.", "x2 pro 3mo bp", "", "Whatever the tax named."),
  ("Mist in the Lungs", "He became mist and you breathed him. Take two wounds; a failed Trauma save now kills you.",
   "x2 dof"),
),
"Pale Knight": T("Chivalric, fond of hunting and romance and religious relics, and couched behind a lance.",
  ("A Chivalrous Cut", "He aimed for the arm, as the code allows. −1 STR until you rest.", "str1 stk", "Arm"),
  ("Challenged", "He struck you with his gauntlet first, and it still stings. −1 CHA until you answer him.", "cha1 rev"),
  ("Unhorsed", "Knocked from the saddle and landed wrong. The collarbone is broken. −1 STR and −1 DEX until a doctor "
   "sets it.", "str1 dex1 med", "Shoulder"),
  ("Lanced", "The lance went in under the ribs. You cannot regain hit points until it is stitched; roll to stay "
   "conscious whenever struck.", "nh uc", "Chest"),
  ("Ridden Over", "Take two wounds. His horse's hooves broke the long bones of your leg. Movement capped at 10 feet.",
   "x2 mv10", "Leg"),
  ("Knighted in Blood", "He fed from you with courtesy, holding you like a partner in a dance. Take two wounds; a failed "
   "Trauma save now kills you.", "x2 dof con1"),
),
"Pale Pawn": T("Commoners of the Pale House in wide ruffs, who drink blood soaked into pastry and turn into white foxes.",
  ("Ruff-Bitten", "A quick bite above the collar. −1 CON until you rest.", "con1 stk", "Neck"),
  ("Fox-Nipped", "A white fox, at the ankle. −1 DEX until you rest.", "dex1 stk", "Leg"),
  ("Taxed", "It levied a tax and collected in blood. −1 CON and −1 STR until you rest.", "con1 str1 once"),
  ("Grappled and Drunk From", "It held you and fed, patiently. No healing until you have eaten red meat and slept a "
   "night.", "nh"),
  ("Pastry-Soaked", "It drank you into a pastry to eat later. Take two wounds. Blood and white wine smell sweet to you "
   "now.", "x2 slow"),
  ("Emptied Into a Pie", "Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Pale Bishop": T("Old men, or goat-headed men, preaching the Uncreator. Their frolic makes you desecrate the dead.",
  ("Blasphemed", "You did something to a corpse at his urging and cannot stop thinking about it. −1 WIS until you "
   "rest.", "wis1 stk"),
  ("Goat-Butted", "The goat-headed one. −1 DEX until you rest.", "dex1 stk"),
  ("Antithesis", "He touched you and your god went quiet. −1 WIS, and divine magic cannot help you until you are "
   "baptised again.", "wis1 rev"),
  ("Tithed", "He collected a tithe in blood. −1 CON; heals slowly.", "con1 slow"),
  ("Uncreated a Little", "Part of you stopped having been made. Take two wounds. −1 to every stat.", "x2 all1"),
  ("Frolicked to Death", "Take two wounds; a failed Trauma save now kills you, and if it does, the others will "
   "desecrate you.", "x2 dof"),
),
# =========================================================== the Red House
"The Red King": T("Vain, arrogant and courteous, asleep behind his mirrors by day. His strength is a vampire king's.",
  ("A Backhand", "For some discourtesy. −1 CHA until you rest.", "cha1 stk", "Head"),
  ("Lifted by the Throat", "He held you at arm's length and looked at you. −1 CON until you rest.", "con1 stk", "Neck"),
  ("Bat-Bitten", "He became a great black bat and went for your face. No healing until stitched.", "nh", "Head"),
  ("Thrown Into the Wall", "He threw you, with one arm, into the wall. The spine is bruised and the hip is cracked. "
   "Movement capped at 10 feet until a doctor sees you.", "mv10 med", "Leg"),
  ("Invited to Dine", "He drank from you as a courtesy to his guests. Take two wounds; roll to stay conscious whenever "
   "struck.", "x2 uc"),
  ("Drained Before the Glass", "He drank you in front of a mirror so you could watch. Take two wounds; a failed Trauma "
   "save now kills you.", "x2 dof"),
),
"Red Brides": T("Curious, kind and dangerous brides of the Red King, who roam as black kittens.",
  ("Kitten Scratches", "A black kitten, climbing you. −1 DEX until you rest.", "dex1 stk"),
  ("Charmed by a Bride", "You would do anything she asked, and you told her everything. −1 WIS until you rest.",
   "wis1 stk"),
  ("Questioned", "She wanted to know how you worked, and found out with her hands. −1 STR and −1 CON.",
   "str1 con1 once"),
  ("A Bride's Kiss", "At the throat. No healing until you have slept alone a night.", "nh", "Neck"),
  ("Recruited", "She wanted you as a new bride, and started the ceremony. Take two wounds. −1 WIS until the bride who "
   "began it is dead.", "x2 wis1 rev"),
  ("Killed for Lying", "Ilona does not tolerate liars. Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Red Knight": T("Dragoons in bright lacquered plate with long black hair, who become bats.",
  ("Sabre and Pistol", "One or the other. −1 STR until you rest.", "str1 stk"),
  ("Pistol-Whipped", "Across the temple. −1 INT until you rest.", "int1 stk", "Head"),
  ("Shot", "The ball is still in you. You cannot regain hit points until a doctor digs it out.", "nh med", "Chest"),
  ("Broken Knee", "A lacquered boot went through your knee sideways. Movement capped at 10 feet.", "mv10", "Leg"),
  ("Bat Swarm", "It became a bat and fed on the wing. Take two wounds; roll to stay conscious whenever struck.", "x2 uc"),
  ("Dragooned", "Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Red Bishop": T("Gold-masked preachers of the Gospel of Bleeding, whose tears make you weep blood.",
  ("Weeping Blood", "Blood from the eyes, for a while. −1 CON until you rest.", "con1 stk", "Head"),
  ("Crow-Pecked", "A crow the size of a vulture. −1 DEX until you rest.", "dex1 stk"),
  ("Tears That Will Not Stop", "You bleed from the eyes until you have defeated foes equal to your level. −1 CON; no "
   "healing until then.", "con1 nh rev", "Head"),
  ("Antithesis", "He touched you and you cannot be healed by divine magic until you are baptised again. −1 WIS.",
   "wis1 med"),
  ("Blood Everywhere", "Take two wounds. Everything you touch you leave red.", "x2 con1"),
  ("Gospel of Bleeding", "You were bled for his sermon. Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Red Rook": T("A palanquin-borne rook that holds you with riddles and bites the weapons that reach for it.",
  ("A Wrong Answer", "The riddle hurt when you got it wrong. −1 INT until you rest.", "int1 stk"),
  ("Hit With a Clod", "It tore up the floor and threw it. −1 DEX until you rest.", "dex1 stk"),
  ("Gave Up", "You gave up on the riddle, and that hurt more. −1 WIS and −1 INT until you rest.", "wis1 int1 once"),
  ("Weapon Bitten", "It bit your weapon and your hand with it. −1 DEX and −1 to attack.", "dex1 atk1", "Hand"),
  ("A Riddle With No Answer", "You are still trying to answer it. Take two wounds. Sleep is worth half until someone "
   "tells you there was no answer.", "x2 sl"),
  ("Carried Off by Pawns", "The palanquin-bearers took you. Take two wounds; a failed Trauma save now kills you.",
   "x2 dof"),
),
# =========================================================== the Colorless House
"Colorless Queen": T("The Colorless Queen: a charmer, a kitten, a fish, and the owner of the Eelcurse.",
  ("White Kitten", "Scratches that will not stop bleeding pale. −1 DEX until you rest.", "dex1 stk"),
  ("Charmed Beyond Reason", "You would give her anything. −1 WIS until you rest.", "wis1 stk"),
  ("Fish-Bitten", "She became a fish, in the water, beside you. No healing until the wound is dried and stitched.", "nh"),
  ("Eelcursed", "Anything small you kill bursts into eels that attack you. −1 CON; this lasts until Remove Curse or "
   "her destruction.", "con1 rev"),
  ("The Queen's Attention", "Take two wounds. You dream of the Water House and wake wet: sleep is worth half.", "x2 sl"),
  ("Made a Thrall", "She fed and you let her. Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Colorless Bishop": T("A bishop of the Gospel of Slime, who vomits corruption and swims as a jellyfish foetus.",
  ("Slimed", "Stinging white ooze. −1 DEX until you rest.", "dex1 stk"),
  ("Corroded", "Your armour and weapon are pitted and weakened. −1 to defence until repaired.", "def1 once"),
  ("Gout of Corruption", "You were in the line of it. −1 WIS a day until holy water or a curing spell, and no healing "
   "until then.", "wis1 nh med"),
  ("Jellyfish Sting", "The foetus with the jellyfish face stung you. −1 CON and roll to stay conscious whenever struck.",
   "con1 uc"),
  ("Antithesis", "Divine magic cannot touch you until you are baptised again. Take two wounds.", "x2 wis1 rev"),
  ("Dissolved in Slime", "Take two wounds; a failed Trauma save now kills you, and leaves nothing to bury.", "x2 dof"),
),
"Colorless Knight": T("A two-handed sword, a manta-and-lionfish shape, and the Colorless House's cold.",
  ("Greatsword Graze", "A long shallow cut. −1 STR until you rest.", "str1 stk"),
  ("Lionfish Spine", "A venomous spine, left in you. −1 CON until you rest.", "con1 stk"),
  ("Broken by the Flat", "The flat of a greatsword across the forearm. −1 STR and −1 DEX until a doctor sets it.",
   "str1 dex1 med", "Arm"),
  ("Venom in the Blood", "The lionfish venom is still working. No healing until you have been sweated through a fever.",
   "nh"),
  ("Cleaved", "Take two wounds. Roll to see where.", "x2 bp"),
  ("Drowned in Mist", "Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Colorless Rook": T("A carriage-borne rook with a sawn-open head full of sea water, in which a vampire floats and "
                    "reads fates.",
  ("Trampled by the Team", "The horses drawing it went over you. −1 DEX until you rest.", "dex1 stk"),
  ("Salt Water in the Eyes", "Spilled from its head. −1 to attack until washed with fresh water.", "atk1 once", "Head"),
  ("Your Fate Read", "It read your next five rolls and told you. You cannot unhear them. −1 WIS until they have come "
   "and gone.", "wis1 rev"),
  ("Crushed Under the Carriage", "Movement capped at 10 feet until a doctor sets the leg.", "mv10 med", "Leg"),
  ("A Spell Cast Twice", "Everything thrown at you from the head-bath landed twice. Take two wounds.", "x2 con1"),
  ("Drowned in Its Head", "It held your face in the bath. Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
# =========================================================== the Decapitated and the courts
"Decapitated Lords": T("Headless monarchs and their heads, restless, wolf-shaped and shrieking.",
  ("Shrieked At", "Your ears are still ringing. −1 WIS until you rest.", "wis1 stk", "Head"),
  ("Wolf-Bitten", "A wolf that was once a king. −1 STR until you rest.", "str1 stk"),
  ("Two Blows", "It attacks twice and both landed. −1 STR and −1 CON until you rest.", "str1 con1 once"),
  ("Neck Wrung", "It seized you by the head, as if it wanted one. The neck is badly wrenched. −1 DEX and roll to stay "
   "conscious whenever struck.", "dex1 uc", "Neck"),
  ("Command of the Suit", "It spoke and something in you obeyed. Take two wounds. −1 WIS until it is laid to rest.",
   "x2 wis1 rev"),
  ("Decapitated", "It very nearly had your head. Take two wounds; a failed Trauma save now kills you.", "x2 dof", "Neck"),
),
"The Hatter": T("A drunk who remembers the future, and whose broken watch makes time go wrong around him.",
  ("A Round Stolen", "You lost a moment and something happened in it. −1 DEX until you rest.", "dex1 stk"),
  ("Tuneless", "His singing is still in your head. −1 WIS until you rest.", "wis1 stk"),
  ("Aged", "He took a year from you, and you look it. −1 STR and −1 CHA.", "str1 cha1 once"),
  ("Memories Drained", "Everything since your last level is gone. −1 INT until you relearn it.", "int1 slow"),
  ("Asleep and Bleeding", "You slept and bled. Take two wounds. Sleep is worth half, because you are afraid to.", "x2 sl"),
  ("Out of Time", "Take two wounds; a failed Trauma save now kills you, and nobody will remember you were here.",
   "x2 dof"),
),
"The March Hare": T("It carries things to the Pale King, and its word makes everyone who hears it bleed from the eyes.",
  ("Bleeding From the Eyes", "Until you could no longer see it. −1 CON until you rest.", "con1 stk", "Head"),
  ("Hare-Kicked", "A kick like a mule. −1 DEX until you rest.", "dex1 stk"),
  ("Power Word: Bleed", "It said it five times. You cannot regain hit points until you have been out of its sight for a "
   "full day.", "nh"),
  ("Silver Claws", "It raked you with something bright. −1 STR and −1 CON.", "str1 con1"),
  ("Not a Duck", "It looked like a duck on the Quiet Side, and was not. Take two wounds.", "x2 wis1"),
  ("Bled White", "Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Cheshire Cat": T("A floating cat that makes parts of itself vanish, and traces the people it means to use.",
  ("Invisible Claws", "Scratches from a paw you could not see. −1 DEX until you rest.", "dex1 stk"),
  ("Grinned At", "The grin stayed after the cat had gone. −1 WIS until you rest.", "wis1 stk"),
  ("Traced", "It marked you, and now it can always find you. −1 to reaction until it loses interest.", "rea1 rev"),
  ("Bitten by Nothing", "A bite from a mouth that was not there. No healing until stitched.", "nh"),
  ("Half-Vanished", "It made your hand vanish for a moment, and it came back wrong. Take two wounds. −1 DEX and −1 to "
   "attack.", "x2 dex1 atk1", "Hand"),
  ("Floated Off", "It lifted you twenty feet and let go. Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Guests": T("Devouring lords from the Incorrect Realities, summoned with blank verse and a sacrifice.",
  ("Incorrectly Touched", "Something about where it touched you is wrong now. −1 WIS until you rest.", "wis1 stk"),
  ("Read the Fine Print", "You signed something. −1 CHA until the contract is broken.", "cha1 rev"),
  ("Partially Devoured", "It ate a mouthful and found you disappointing. No healing until the wound is stitched.", "nh"),
  ("Wrong Reality", "Part of you is in the wrong reality now. Take −1 INT and −1 WIS.", "int1 wis1 slow"),
  ("Hosted", "It came out of you, and left the door open. Take two wounds. Reroll your Charisma.", "x2 rr:cha"),
  ("Devoured", "Take two wounds; a failed Trauma save now kills you, and what is left is not correct.", "x2 dof"),
),
"The Jabberwock": T("The jaws that bite and the claws that catch, eyes of flame, and a burble that turns your deeds "
                    "backwards.",
  ("Singed", "Something within ten feet of its eyes caught, and it was you. −1 DEX until you rest.", "dex1 stk"),
  ("Burbled", "You did the opposite of what you meant, and it hurt. −1 WIS until you rest.", "wis1 stk"),
  ("Caught", "The claw closed on you. Two ribs and the breath. −1 CON; roll to stay conscious whenever struck.",
   "con1 uc", "Chest"),
  ("Bitten Through", "The jaws that bite. No healing until a doctor has closed it.", "nh med"),
  ("Burned by the Eyes", "Take two wounds. Your hair will not grow back where the flame took it. −1 CHA.", "x2 cha1",
   "Head"),
  ("Snicker-Snack", "Take two wounds; a failed Trauma save now kills you, and you will need a prosthetic if you live.",
   "x2 dof pro", "", "Roll 1d6: 1-2 an arm, 3-4 a leg, 5 a hand, 6 half the face."),
),
"Jub": T("A bird of paradise and a dead-eyed reptile, two bodies sharing one life.",
  ("Pecked", "The bird. −1 DEX until you rest.", "dex1 stk"),
  ("Vomiting", "The reptile's eye. −1 CON until you rest.", "con1 stk"),
  ("Shrieked Into Fear", "Your hands will not stop shaking. −1 to attack until you rest.", "atk1 once"),
  ("Both at Once", "They came at you together, from two sides. −1 STR and −1 DEX.", "str1 dex1"),
  ("The Jub Eye", "You looked into it too long. Take two wounds. −1 WIS; you cannot keep food down for a week.",
   "x2 wis1 slow"),
  ("Torn Between Them", "Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Nageire": T("Thirty feet of flowering serpent with an elf-child's head among the petals.",
  ("Thorned", "A rose's grip, torn loose. Roll to see where. −1 STR until you rest.", "str1 stk bp"),
  ("Pollen", "It gets into the lungs. −1 CON until you rest.", "con1 stk"),
  ("Tiger Lily Dread", "Fear, three times. −1 WIS and −1 to attack until you rest.", "wis1 atk1 once"),
  ("The Craving", "A violet's poison. You crave a food you have seen and never eaten, and nothing else will do until "
   "you eat it. −1 CON and no healing until then.", "con1 nh rev"),
  ("Dragged Under the Roots", "Take two wounds. Movement capped at 20 feet.", "x2 mv20"),
  ("Planted", "It began to plant you. Take two wounds; a failed Trauma save now kills you, and flowers grow there.",
   "x2 dof"),
),
"Little Crocodiles": T("Black, white and grey crocodiles in the straight canals of the Gardens.",
  ("Snapped", "A quick bite from the canal edge. −1 DEX until you rest.", "dex1 stk", "Leg"),
  ("Tail-Struck", "Knocked down on the wet stone. −1 DEX and −1 CON until you rest.", "dex1 con1 once"),
  ("Rolled", "It rolled with your arm in its mouth. −1 STR and −1 DEX until a doctor sets it.", "str1 dex1 med", "Arm"),
  ("Canal Fever", "The bite went bad in the water. No healing until the fever breaks.", "nh"),
  ("Dragged Under", "Held under the canal. Take two wounds; roll to stay conscious whenever struck.", "x2 uc"),
  ("Taken at the Ankle", "Take two wounds. You need a prosthetic or magic.", "x2 pro 3mo", "Leg", "A foot, at the ankle."),
),
"Horses": T("Rocking-horse quarterhorses, stalking horses with a ghoul inside, and warlanders that eat their riders' "
            "killers.",
  ("Kicked", "A hoof to the thigh. −1 DEX until you rest.", "dex1 stk", "Leg"),
  ("Thrown", "Off its back and onto the ground. −1 STR and −1 DEX until you rest.", "str1 dex1 once"),
  ("Bitten by a Warlander", "A carnivore's bite. No healing until stitched.", "nh", "Arm"),
  ("Trampled", "Movement capped at 10 feet until a doctor has set the leg.", "mv10 med", "Leg"),
  ("Strangled by the Pale Horse", "The ghoul came out of its dying belly and had you by the throat. Take two wounds; "
   "roll to stay conscious whenever struck.", "x2 uc", "Neck"),
  ("Eaten by the Warlander", "You killed its rider. Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Mome Rath": T("Green, hairless, tusked war-pigs that feed on your failures.",
  ("Tusked", "A tusk across the shin. −1 DEX until you rest.", "dex1 stk", "Leg"),
  ("Bellowed At", "At the range it bellows, your ears ring. −1 WIS until you rest.", "wis1 stk", "Head"),
  ("Gored", "The tusk went in. No healing until stitched.", "nh", "Abdomen"),
  ("Knocked Flat", "It ran straight through you. −1 STR and −1 CON; roll to stay conscious whenever struck.",
   "str1 con1 uc"),
  ("Fed On", "Every miss you made healed it, and it knew. Take two wounds. −1 to attack until you have beaten a Rath.",
   "x2 atk1 rev"),
  ("Gnawed Like a Burned Bone", "Take two wounds; a failed Trauma save now kills you.", "x2 dof"),
),
"Harmless Animals": T("Ordinary animals of Voivodja, which love trinkets and elections and very rarely hurt anyone.",
  ("A Peck", "Hardly anything. −1 DEX until you rest.", "dex1 stk"),
  ("A Nip", "Also hardly anything. −1 CHA until you rest, from embarrassment.", "cha1 stk"),
  ("Outvoted", "They held an election about you. You lost. −1 WIS until you rest.", "wis1 once"),
  ("Scratched Badly", "More than you thought an animal that size could. No healing until cleaned.", "nh"),
  ("Mobbed", "The whole caucus at once. Take two wounds.", "x2"),
  ("Something Went Wrong", "Take two wounds; a failed Trauma save now kills you, which nobody will believe.", "x2 dof"),
),
"Ozwick": T("A gryphon who disapproves of murder, and only fights when he is sure it is right.",
  ("Buffeted", "A wing across the face. −1 DEX until you rest.", "dex1 stk", "Head"),
  ("Talon-Scored", "Roll to see where. −1 STR until you rest.", "str1 stk bp"),
  ("Carried and Dropped", "He carried you somewhere safe and was not gentle. −1 STR and −1 DEX.", "str1 dex1 once"),
  ("Beak", "A hooked beak, deep. No healing until stitched.", "nh"),
  ("A Gryphon's Disapproval", "He made his point firmly. Take two wounds. −1 CHA until you have apologised to him.",
   "x2 cha1 rev"),
  ("Righteously Killed", "Take two wounds; a failed Trauma save now kills you, and he will be sorry.", "x2 dof"),
),
"The Sleeper": T("A very tired dormouse, or a beautiful corpse, stepping from teapot to teapot. It hardly fights.",
  ("Yawned At", "It is catching. −1 WIS until you rest.", "wis1 stk"),
  ("Nibbled", "A tiny bite on the finger. −1 DEX until you rest.", "dex1 stk", "Hand"),
  ("Sleepy", "You fall asleep sitting down for a week. Sleep is worth half, oddly.", "sl once"),
  ("Scalded", "It came out of a teapot that was still hot. No healing until dressed.", "nh", "Hand"),
  ("Dreaming", "Take two wounds. You dream of every conversation it ever overheard. −1 INT.", "x2 int1 sl"),
  ("Slept Through", "You slept for three days as though you had eaten it. Take two wounds; a failed Trauma save now "
   "kills you, in your sleep.", "x2 dof"),
),
"The Sphinx": T("She knows practically everything, her jokes are unbearable, and her riddles stupefy.",
  ("Hideous Laughter", "You laughed until you hurt yourself. −1 CON until you rest.", "con1 stk"),
  ("Stupefied", "By a riddle. −1 INT until you rest.", "int1 stk"),
  ("Clawed", "A lion's claw, idly. No healing until stitched.", "nh"),
  ("Told Everything", "She told you something true about yourself that you did not want to know. −1 WIS; this heals only "
   "when you have acted on it.", "wis1 rev"),
  ("Sympathy", "At twenty hit points she grew sad, and you were overcome with pity, and she ate you a little. Take two "
   "wounds.", "x2 cha1"),
  ("The Last Joke", "Take two wounds; a failed Trauma save now kills you, laughing.", "x2 dof"),
),
"The Unicorn": T("It walks from tree to tree, its horn is a stake, and it fears the Sphinx and loves cake.",
  ("Hooved", "−1 DEX until you rest.", "dex1 stk"),
  ("Horn-Grazed", "The horn is a stake, but you are not a vampire. −1 CON until you rest.", "con1 stk"),
  ("Impaled", "Straight through. No healing until stitched; roll to stay conscious whenever struck.", "nh uc", "Chest"),
  ("Behind the Tree", "It came out from behind a tree behind you. −1 STR and −1 DEX.", "str1 dex1"),
  ("Unclean", "It judged you unclean and struck to purify. Take two wounds. −1 CHA.", "x2 cha1"),
  ("Staked", "It staked you as though you were one of them. Take two wounds; a failed Trauma save now kills you.",
   "x2 dof", "Chest"),
),
}
