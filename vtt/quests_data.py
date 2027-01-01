"""Every quest in Umberhall, in the shape glog2d6's quest log wants.

Quest  = JournalEntry flagged glog2d6.quest, with flags {state, giver, reward, order} and a text brief.
Objective = a page of type glog2d6.objective: {kind, current, required, description, secret}.
  kinds: deed | find | slay | reach | deliver          states: active | dormant | complete | failed
Visibility is ownership, so `hidden` here means the objective is withheld until it is earned.

Entry: Q(id, title, chapter, giver, reward, state, brief, [objectives], pressure)
  objective: O(name, kind, required, description, secret="", hidden=False)
"""
def O(name, kind, required, description, secret="", hidden=False):
    return dict(name=name, kind=kind, required=required, description=description, secret=secret, hidden=hidden)

def Q(qid, title, chapter, giver, reward, state, brief, objectives, pressure=""):
    return dict(id=qid, title=title, chapter=chapter, giver=giver, reward=reward, state=state,
                brief=brief, objectives=objectives, pressure=pressure)

QUESTS = [
# ============================================================ A. The commission
Q("commission", "The Commission", "A. The Commission", "Vetch, at the Lodge Gate", "300 gp on delivery", "active",
  "Vetch of the Pale House wants a painting out of the house before the House of Hearts digs down to it. He will "
  "not say whose portrait it is, or why a debt is attached to a picture.",
  [O("Get into the maze", "reach", 1, "Past the Lodge Gate and into the hedges."),
   O("Find the way down", "find", 1, "Any of the six ways into the Undercroft."),
   O("Open the vault", "deed", 1, "The vault door answers to the sundial, not to tools.",
     "Seven steps in the household's death order, at M20."),
   O("Carry out Portrait of B. L., seated", "deliver", 1, "Life-size, and it draws every Cinderling in the Undercroft."),
   O("Hand it to Vetch at the gate", "deliver", 1, "He will not come in."),
   O("Learn whose debt it is", "find", 1, "", "B. L. walked out eight months ago. The chair in the painting is empty, "
     "and the debt is still owed by someone.", True)],
  "The Hearts break into the vault on day 10. After that this quest can only be completed by taking it from them."),

Q("whose-debt", "Whose Debt It Is", "A. The Commission", "the painting itself", "the truth, and a choice", "dormant",
  "The portrait's chair is empty. Somebody sat for it, and somebody still owes for it.",
  [O("Read the Ledger of Sittings", "find", 1, "In the vault, beside the painting."),
   O("Find the sealed commission", "find", 1, "Inside the Pudding, in the kitchen. The proof is in the pudding."),
   O("Ask three people who were there", "deed", 3, "Vermeil, a Quiet Twin, the Pseudoturtle, Mote, the Grub."),
   O("Decide what to tell Vetch", "deed", 1, "", "Naming B. L. to the Pale House sets the Collector on them.", True)],
  "Mote is on the Road and three days ahead of the Collector."),

# ============================================================ B. Vermeil and the garden
Q("shears", "The Mourning Shears", "B. The Gardener", "Vermeil", "the run of the garden, and his trust", "dormant",
  "It cuts anything that is the wrong shape, including the gardener's work and the gardener's friends. He cannot "
  "bring himself to destroy it, because he made it.",
  [O("Learn what it is blind to", "find", 1, "It cannot see anything holding a deliberate pose."),
   O("Oil its pivot", "deed", 1, "Vermeil's can, in the shed. It seizes for 1d6 rounds."),
   O("Destroy it, or bind it", "slay", 1, "Either counts. Telling him which you did is the hard part."),
   O("Tell Vermeil", "deed", 1, "", "If they destroyed it, he thanks them and does not speak for a day.", True)]),

Q("forty-seventh", "The Forty-Seventh Hedge", "B. The Gardener", "Inspector Tull, or Vermeil's silence", "50 gp, and a department's attention", "active",
  "There are forty-seven hedges and forty-six men. The last is a foreclusion: a thing that resets every dawn with "
  "a sound like batter frying.",
  [O("Measure it", "deed", 1, "Eleven feet four inches. Every time."),
   O("Learn whose shape it is", "find", 1, "Oswin's, mid-bow, and Oswin is alive."),
   O("Substitute something for it", "deed", 1, "A foreclusion can be thwarted by a substitute that fits.",
     "A Study drawn to order by the painted Umber in X6 will take the bow and stay down."),
   O("File form 11(b)", "deliver", 1, "Countersigned by the holder of the land, which means the deeds.", "", True)],
  "It resets every dawn. Nothing done to it lasts unless the substitution holds."),

Q("vermeils-grave", "The Gardener's Own Plot", "B. The Gardener", "nobody; it is simply there", "60 gp and something better", "dormant",
  "He has dug himself a grave, headboard and all, and left money under it with a note for whoever finds it first.",
  [O("Find the plot", "find", 1, "M24, among the record-hedges."),
   O("Leave it alone, or tell him", "deed", 1, "", "Finding it and saying nothing is worth more to him than "
     "anything a PC could say.", True),
   O("Learn who the seventh hedge is", "find", 1, "His wife. He has never said so aloud.")]),

Q("brood", "The Grub's Brood", "B. The Gardener", "Vermeil", "a hedge kept alive", "active",
  "Something is eating the roots. One of the forty-seven dies every week, and when a fire-hedge dies, a step dies "
  "with it.",
  [O("Find what is killing them", "find", 1, "Root-grubs, in the Root Gallery."),
   O("Kill root-grubs", "slay", 6, "They are the Great Grub's brood, and it counts them as possessions."),
   O("Deal with the Great Grub", "deed", 1, "Fight it, bargain with it, or feed it elsewhere."),
   O("Save a fire-hedge", "deed", 1, "", "Each lost fire-hedge costs one of the seven steps, recoverable only from "
     "the sketchbook or the Quiet Side.", True)],
  "A hedge a week, rolled on the clock. The brood is also why Miss Quillon's plants keep dying."),

# ============================================================ C. The Hearts' cutting
Q("cutting", "Stop the Cutting", "C. The Hearts", "the clock", "the vault stays shut", "active",
  "A gang of Spades under a Diamond warrant is cutting toward the vault. They reach it on day 10.",
  [O("Find the cutting", "reach", 1, "The Spade camp, down the shaft on the spoil heap."),
   O("Read the warrant", "find", 1, "It claims 'the vessel of the forfeit known as B. L., being a painting'."),
   O("Delay them", "deed", 3, "Sabotage the shoring (+2 days), flood the culvert (+7), or negotiate with Madder."),
   O("Settle with Madder", "deed", 1, "She wants the stray wicket more than she wants the schedule.", "", True)],
  "Day 2 they break into U5, day 4 U11, day 7 they sound the floor, day 10 they are through."),

Q("wicket", "The Stray Wicket", "C. The Hearts", "Madder, or the croquet party", "leverage over the House of Hearts", "active",
  "A red iron wicket is driven into the gravel where nobody would ever play. The Queen's game cannot end until a "
  "ball passes through it, and the game has run eleven days.",
  [O("Find the wicket", "find", 1, "M21. The hedgehogs are already there."),
   O("Decide who gets it", "deed", 1, "Madder, the croquet party, or nobody."),
   O("Hold it against the party of day 5", "deed", 1, "A 4 of Diamonds, a 2 of Hearts and 1d4 Clubs."),
   O("Name your price", "deliver", 1, "", "Whoever hands the Queen her game back can ask for nearly anything.", True)],
  "The croquet party arrives on day 5. The Chevalier wants Madder to owe him for it."),

Q("queen-of-spades", "The Last Portrait of a Decapitated Queen", "C. The Hearts", "nobody sane", "3,000 gp, or an army", "dormant",
  "One portrait of a Decapitated monarch survived the Heart Queen's purge, and it is in the vault.",
  [O("Find the portrait", "find", 1, "Queen of Spades, three-quarter view, in U14."),
   O("Find the head", "find", 1, "The stone head grown into a topiary at M22."),
   O("Match them", "deed", 1, "With the portrait, the head can be identified. Without it, they are all alike."),
   O("Choose what to do", "deed", 1, "Sell it to Pask for 3,000 gp, hand it to the Hearts, or restore her.",
     "Restored, she commands every Spade in Voivodja, starting with the ones digging toward this room.", True)]),

# ============================================================ D. The Pale House
Q("unpaid-breach", "The Unpaid Breach", "D. The Pale House", "Old Ceruse, the tollkeeper", "every toll and tax waived", "active",
  "The Spades cut into the Pale Road without paying a toll, and the tollkeeper is incandescent about it.",
  [O("Hear him out", "deed", 1, "He will talk for a long time."),
   O("Prove the breach", "find", 1, "The cut, the spoil, and the Spade camp above it."),
   O("Make them pay, or make it look as though they did", "deed", 1, ""),
   O("Collect the waiver", "deliver", 1, "In writing, which matters on the Road.", "", True)]),

Q("siphon", "Cut the Road", "D. The Pale House", "Gammer Hollin, or your own judgement", "the Road cut for 1d4 days", "dormant",
  "The sluice wheels in the Root Cisterns flood the Siphon, and a flooded Siphon cuts the Pale Road at the "
  "Crossroads.",
  [O("Find the Sluice Room", "reach", 1, "R5, two wheels, one black and one red."),
   O("Flood the Siphon", "deed", 1, "The water rises a level at a time."),
   O("Hold the sluice", "deed", 1, "The pawns will come to drain it."),
   O("Count the cost", "deed", 1, "", "It seals the Hearts east of the crossroads, angers every pawn, delights "
     "Ebbet, and pleases the Water House.", True)],
  "The Siphon drains after 1d4 days unless held."),

Q("rook-audience", "An Audience With the Rook", "D. The Pale House", "Ebbet, in the blood cistern", "a favour from a strategist", "dormant",
  "Fifteen feet of solemn child lies chin-deep in a pool of blood, inventing stratagems. He is the best-informed "
  "thing on the Road.",
  [O("Reach the blood cistern", "reach", 1, "P6. Do not fish in it."),
   O("Bring him something he does not know", "deliver", 1, "The cutting's schedule, or the Water House's map."),
   O("Ask for one thing", "deed", 1, "A knight's escort, a tax exemption, the Siphon pumped dry."),
   O("Leave", "deed", 1, "", "Disturbing his pool is the one thing that wakes him to violence.", True)]),

Q("sun-trap", "Noon on the Pale Road", "D. The Pale House", "whoever wants a vampire dead", "one dead vampire, and the Red King's notice", "dormant",
  "Six silver mirrors line a shaft above the Road and throw noon down onto it. The Red King built the trap; the "
  "Pale House sooted the mirrors and never dared break them.",
  [O("Find the Sun-Trap", "find", 1, "P15, and never stand under it at noon."),
   O("Clean the mirrors", "deed", 6, "One turn each, and the soot is eleven years thick."),
   O("Bring something there at noon", "deed", 1, "Lead it, trick it, or carry it."),
   O("Take the mirrors instead", "deed", 1, "", "Removing them pleases the pawns enormously and puts a hole in the "
     "Red King's network, which he will notice.", True)]),

Q("taxes", "A Tax on Everything", "D. The Pale House", "any bored Pale agent", "not being taxed", "active",
  "Pale agents levy a tax whenever they cannot think of anything better to do, and they are frequently bored.",
  [O("Be taxed", "deed", 1, "Roll on Umberhall: Pale House Taxes."),
   O("Pay, argue, or run", "deed", 1, ""),
   O("Get an exemption", "find", 1, "A napkin from the Hatter's tea exempts its holder from all Pale taxes.",
     "Which also makes every clever creature in Voivodja despise them.", True)]),

# ============================================================ E. The water and the children
Q("children", "Five Children in a Well", "E. The Water", "Pim, or Miss Quillon", "120 gp, and the order of the deaths", "active",
  "Five children live at the bottom of the Pickle Well, where vampires will not follow, and eat pickles they have "
  "come to despise.",
  [O("Find the well bottom", "reach", 1, "R9, down the Pickle Well."),
   O("Bring them food that is not pickles", "deliver", 1, "A week's worth buys a trade from their hoard."),
   O("Deal with the worm-tailed people", "deed", 1, "Running water does not stop the Colorless.",
     "They are the Water House's scouts, at R11."),
   O("Get them out", "deliver", 5, "Somewhere safe, which is harder than it sounds."),
   O("Hear what they heard down the well", "find", 1, "", "They know the order the household died in.", True)],
  "Miss Wren goes to the well at dusk and can hear them. Pim has barred it."),

Q("water-house", "The Water House's Map", "E. The Water", "the Colorless Pawns at R11", "a black pearl, and a bad idea", "dormant",
  "Colorless scouts are surveying the culverts for a road only their people can use, because clean running water "
  "does not stop them.",
  [O("Find the hide", "find", 1, "Behind the rippling wall, R10."),
   O("Learn what the map is for", "find", 1, ""),
   O("Help them, or sell them", "deed", 1, "Jam the sluice at level 1 and they pay a black pearl.",
     "Helping them puts a Colorless road under the Hearts and the Pale House both.", True)]),

Q("quillon", "Everything She Brings Dies", "E. The Water", "Miss Quillon", "her whole salary, 120 gp", "active",
  "The schoolmistress brings the children living things to care for. The orange trees died, the snakes died, the "
  "herb gardens died, and the children have begun asking her where the dead go.",
  [O("Learn why", "find", 1, "", "The Great Grub's brood is in the roots below the well.", True),
   O("Bring her one thing that survives a fortnight", "deliver", 1, ""),
   O("Answer the children's question", "deed", 1, "Honestly, which is the dangerous option.")]),

Q("elisabeta", "The Woman in the Water", "E. The Water", "Father Kurtz", "holy water, and a blessing that works", "active",
  "Eleven years ago a woman threw herself down the well after a letter. The priest refused her rites in public. "
  "She is still in the water, and she is becoming something.",
  [O("Escort the priest to the water", "reach", 1, "R1, and he is old."),
   O("Find the letter", "find", 1, "Livia's unsent letter, in the hem of the blue dress at U16."),
   O("Tell her what it said", "deed", 1, "She never finished reading it."),
   O("Let him say the words", "deed", 1, "", "Every vampire in the cisterns feels it and comes to see.", True)],
  "She drowns people who come to the water, which is why nobody has told her yet."),

# ============================================================ F. The glass and the Red King
Q("seven-steps", "The Seven Steps", "F. The Glass", "the sundial", "the vault opens", "active",
  "Seven actions at the sundial, in the order the household died. Wrong order and the floor opens.",
  [O("Learn that there is an order", "find", 1, "The plaque in the chapel says so without saying what."),
   O("Learn the steps", "find", 7, "The fire-hedges hold the poses; the sketchbook holds the rest."),
   O("Learn the order", "find", 1, "Nine sources know it: Vermeil, the mice, the Quiet Twins, the Grub, the Siren, "
     "Veridical, the camera obscura at midnight, the chapel plaque, Vetch's ledger."),
   O("Perform them", "deed", 7, "At M20, with the toves placated and the Rabbit watching.",
     "The Rabbit's notebook records every wrong attempt, and the Heart Queen reads it.", True)],
  "A wrong step drops you down the chute into the cisterns."),

Q("quiet-side", "The Household at Tea", "F. The Glass", "the Quiet Side", "the order of the deaths, from the dead", "dormant",
  "Through the arbour glass the household is still at tea, carefree, and has never heard of a war. You have WIS "
  "rounds there and no more.",
  [O("Cross over", "reach", 1, "M26's glass, Livia's mirror, or the camera obscura."),
   O("Ask each twin what their other self was doing at midnight", "deed", 7, "They answer without understanding why "
     "it is sad."),
   O("Get out before your rounds run out", "deed", 1, "", "At zero they are permanently mad unless asleep.", True),
   O("Notice the empty places", "find", 1, "One more each week.", "The Red King's pawns are eating them through the "
     "Hunting Glass at P19.", True)],
  "One twin a week, on the clock, until the glass is covered or smashed."),

Q("hunting-glass", "The Red King's Larder", "F. The Glass", "the empty chairs", "the hunt stops", "dormant",
  "Two Red Pawns stand at a tall mirror on the Pale Road in the dark, calling the twinless across to be eaten.",
  [O("Find the glass", "find", 1, "P19, at the Tea Siding end."),
   O("Learn what it is for", "find", 1, ""),
   O("Cover it, or smash it", "deed", 1, "Smashing it is louder and the Red King notices."),
   O("Deal with the pawns", "slay", 2, "", "Killing them properly is the only way it counts.", True)]),

# ============================================================ G. The painter's work
Q("unfinished", "The Studio That Was", "G. The Painter", "an empty frame in the Framing Shop", "a portrait that saves your life", "dormant",
  "Behind the frame is a suite of rooms the painter never finished, and in the last of them he is still working, "
  "on the night of the fire.",
  [O("Get into the Unfinished", "reach", 1, "Through the frame at U10, or the painted door at P14."),
   O("Reach the Studio That Was", "reach", 1, "X6, the only room still in colour."),
   O("Sit for him", "deed", 1, "A full sitting costs an attribute point, a reflection, or one memory of a person.",
     "The first time that PC would die, they are in the miniature instead: safe, painted and stuck.", True),
   O("Carry his two messages out", "deliver", 2, "To B.: you were never the debt. To Vermeil: you may stop now.")]),

Q("sketched", "Painted Back", "G. The Painter", "whoever is going grey", "your colour", "dormant",
  "Charcoal marks spread. Enough of them and you are a Study: polite, walking, and remembering one moment.",
  [O("Lose a mark", "deed", 1, "Water, or the painter, or the pear in the vault."),
   O("Find the painter", "reach", 1, "X6."),
   O("Pay his price", "deed", 1, "A small sitting."),
   O("Learn what the Studies are", "find", 1, "", "People he drew, who are still being polite about it.", True)]),

Q("ashgrave", "Lord Ashgrave's Reflection", "G. The Painter", "the portrait, which talks", "1,000 gp or two knights", "dormant",
  "A Pale lord sat for Umber and paid with his reflection. It is in the painted mirror behind him, alive, and it "
  "whispers to anyone standing close.",
  [O("Find the portrait", "find", 1, "U14."),
   O("Listen to the reflection", "deed", 1, "It has been alone eleven years and has a great deal to say."),
   O("Return it, sell it, or keep it", "deed", 1, "", "He pays 1,000 gp for it back, or sends knights for it.", True)]),

Q("gate-painting", "Landscape With an Open Gate", "G. The Painter", "the painting itself", "one safe night", "dormant",
  "A meadow at evening with a gate standing open. Step through and you are in it.",
  [O("Find it", "find", 1, "U14, 400 gp and six slots to carry."),
   O("Rest inside", "deed", 1, "A night with no hazard die, and time passing normally."),
   O("Do not sleep there three nights running", "deed", 1, "", "Three nights and you stay.", True)]),

# ============================================================ H. Oswin
Q("oswin-casting", "The Casting Problem", "H. Oswin", "Lord Oswin", "a part, or an evening", "active",
  "He has been planning the same event for eleven years. The design has been finished for eight. He needs one "
  "performer who does not know they are performing.",
  [O("Meet him", "deed", 1, "He is charming in the way venues are charming."),
   O("See the venue", "reach", 1, "Eight rooms south of the Crossroads."),
   O("Read the Script, or refuse to", "deed", 1, "INT save against 10 or you are in it.",
     "It contains several things that have not happened yet.", True),
   O("Break the deadlock", "deed", 1, "He needs Veridical; the Bird would deliver her invitation regardless of what "
     "it said; the Bird will not help him because his events have casualty rates.", "", True)],
  "The party is the only thing that can connect Oswin, Veridical and the Bird."),

Q("oswin-invitation", "An Invitation, Delivered", "H. Oswin", "Oswin, or the Bird", "a debt from an impresario", "dormant",
  "Eleven years of invitations in a crate, never sent, because the one messenger who could deliver them refuses.",
  [O("Learn why the Bird refuses", "find", 1, "His events have casualty rates."),
   O("Give the Bird a reason", "deed", 1, "Distracting the Bride is the price it names."),
   O("Carry one yourself", "deliver", 1, "", "Which makes you a participant, not a messenger.", True)]),

Q("always-tomorrow", "What Does It Sound Like?", "H. Oswin", "the Siren's box", "Oswin's complete attention", "dormant",
  "The Bride carries a dated box that always says tomorrow. It is Oswin's. He has never heard it.",
  [O("Hear the box", "deed", 1, "Near the forty-seventh hedge, where she drifts."),
   O("Tell Oswin about it", "deed", 1, "He goes very quiet, then asks what it sounds like."),
   O("Decide what to tell him", "deed", 1, "", "He owns it and has never heard it. Describing it accurately is "
     "worth more to him than anything else the party can offer.", True)]),
]

QUESTS += [
# ============================================================ I. The staking
Q("the-staking", "What Must Be Done for Miss Wren", "I. The Staking", "Arthur Pell-Hallow", "500 gp, or an ally for life", "active",
  "A gentleman has sat at a bedside for four days. His fiancée is three days risen, polite, and goes to the Pickle "
  "Well at dusk because she can hear the children.",
  [O("Meet all four", "deed", 4, "Arthur, Doctor Varga, Reverend Pell, and Miss Wren herself."),
   O("Convince the doctor", "deed", 1, "She writes the throat wounds down as a dog bite."),
   O("Talk to Miss Wren by day", "deed", 1, "In the crypt she is lucid, reasonable, and keeps her word."),
   O("Get Pell to agree to the rite", "deed", 1, "He has refused twice and both are still walking."),
   O("Let Arthur do it", "deed", 1, "", "Take his money and do it for him and he never speaks to you again. "
     "Refuse the money and stand with him and he is yours for good.", True),
   O("Keep her from the children", "deed", 1, "Every night until it is done.")],
  "She goes to the well at dusk. Pim has barred it, and bars do not hold forever."),

Q("bloofer", "The Bars on the Pickle Well", "I. The Staking", "Pim", "the children live", "active",
  "Something polite in a white dress comes at dusk and calls down the well, and the children have stopped sleeping.",
  [O("Learn who is calling", "find", 1, "Miss Wren, who means them no harm and intends to keep them."),
   O("Hold the well three nights", "deed", 3, ""),
   O("End it", "deed", 1, "By the rite, or by moving the children, or by giving her what she actually wants.")]),

Q("varga", "The Doctor's Donors", "I. The Staking", "Doctor Ines Varga", "20 gp a pint, and a doctor who owes you", "active",
  "She is keeping a patient alive with transfusions and needs blood. She is also the only person for fifty miles "
  "who can treat a wound that needs a doctor.",
  [O("Give a pint", "deed", 1, "1 CON for a day; the patient gains 1d6+2."),
   O("Bring her another donor", "deliver", 1, ""),
   O("Show her something she cannot write down as an animal", "deed", 1, "", "This is what turns her from an "
     "obstacle into the party's surgeon.", True)]),

Q("pell-rite", "Four Hundred Names", "I. The Staking", "Reverend Pell", "burials that hold", "dormant",
  "He has done four hundred funerals and remembers every name. He has twice refused to lay a risen thing to rest, "
  "and knows where both of them are.",
  [O("Buy him a drink and ask", "deed", 1, ""),
   O("Learn the other two", "find", 2, "", "Both are still walking, and one of them is on the Road the party uses.", True),
   O("Get him to perform one rite he believes in", "deed", 1, ""),
   O("Learn who he buried eleven years ago", "find", 1, "A gardener's wife. The husband would not come.")]),

# ============================================================ J. The gentry
Q("faro", "The Chevalier's Table", "J. The Gentry", "the Chevalier de Marsay", "favours, or a very bad debt", "active",
  "A vampire of the eighth rank runs faro under a striped marquee at the Crossroads, and he cheats beautifully.",
  [O("Sit down", "deed", 1, "He will not attack anyone seated and playing."),
   O("Spot the deck", "find", 1, "WIS save against 12, or one turn watching his hands."),
   O("Win, or make him stop", "deed", 1, ""),
   O("Collect a favour", "deliver", 1, "A toll waived, a knight's escort, a name struck from a register.",
     "He wants Madder owing him, and the stray wicket is how he means to do it.", True)]),

Q("bullin", "The Boy Who Means to Duel", "J. The Gentry", "Lord Bullin", "200 gp and a cased pair of pistols", "active",
  "Fifteen, in good clothes going green at the seams, determined to challenge the Chevalier over a father he "
  "believes was cheated to death.",
  [O("Hear him out", "deed", 1, ""),
   O("Find out whether it is true", "find", 1, "The Chevalier does not remember the father at all.",
     "The ledger, or the father's own handwriting, is the only thing that reaches him.", True),
   O("Second him, fight for him, or stop him", "deed", 1, ""),
   O("Keep him alive", "deed", 1, "")]),

Q("quinn", "Two Retainers", "J. The Gentry", "Captain Fitzhugh Quinn", "the code, taught properly", "active",
  "A professional second at forty-one duels who has never fought in one, and who has taken money from both sides "
  "of the next.",
  [O("Learn the code", "deed", 1, "20 gp, and it makes your challenges binding on Pale ground."),
   O("Find out about the second retainer", "find", 1, "", "If it becomes public his career ends.", True),
   O("Take one of his clients off him", "deed", 1, ""),
   O("Attend a duel where nobody dies", "deed", 1, "It has never once happened.")]),

Q("seventh-sword", "The Seventh Sword", "J. The Gentry", "Graziella Fosc", "a lesson, and six good blades", "active",
  "A fencing master's widow sells his blades off a cloth. The seventh was his own, and a Pale Knight bought it "
  "from a looter.",
  [O("Find who has it", "find", 1, "Sir Ansel of the Ordo Perilous."),
   O("Get it back", "deliver", 1, "He will not sell. Under the code he would wager it.",
     "She has watched all three of his wagers and knows which he lost.", True),
   O("Take the lesson", "deed", 1, "+1 to attack with a sword in your next fight.")]),

Q("annuity", "The Quarterly", "J. The Gentry", "Mrs Esme Brady", "coin, and a very useful ally", "active",
  "Her husband's annuity is paid by the Pale House, quarterly, and she has come to ask them to stop.",
  [O("Read the schedule past the first page", "find", 1, "It names Umberhall, and a clause about a sitting.",
     "He sold a sitting. She does not know whose.", True),
   O("Find someone with authority to end it", "reach", 1, "Vetch, the Collector, or a bishop."),
   O("Settle the arrears", "deed", 1, "The Collector has a claim either way.")]),

# ============================================================ K. The record-keepers
Q("register", "Two Names in the Register", "K. The Record", "Ensign Ruttle, or Old Ceruse", "a guide who owes you everything", "active",
  "A boy of nineteen wears a dead officer's coat and papers, and the tollhouse register has him under both names.",
  [O("Notice the discrepancy", "find", 1, "In Ceruse's register, which goes back decades."),
   O("Decide what to do with it", "deed", 1, "The Pale House pays for deserters."),
   O("Tell him it was not cowardice", "deed", 1, "", "Said by someone with standing, this is the whole thing he "
     "needs and will not ask for.", True),
   O("Learn whose papers they are", "find", 1, "A dead man named Harrow. There is a living clerk of that name at "
     "the gate.", "", True)]),

Q("conveyance", "The Conveyance", "K. The Record", "Mr Harrow, solicitor's clerk", "a signature worth a great deal", "active",
  "A clerk from the party's own world has come to complete a sale of Umberhall to a Pale lord, and is acting "
  "against Vetch's client.",
  [O("Find the deeds", "find", 1, "The floor safe at U15."),
   O("Decide who owns Umberhall", "deed", 1, "Whoever holds the deeds can sign, including a PC."),
   O("Get him out alive", "deliver", 1, "He faints at the first vampire and must be carried."),
   O("Learn what his client wants with it", "find", 1, "", "A Pale lord buying a burned house with a vault in it "
     "is not buying a house.", True)]),

Q("cylinders", "Eleven Cylinders", "K. The Record", "Hollis Nye", "a recording device, and a confession", "active",
  "A man with a phonograph is collecting testimony about the night of the fire. He has eleven cylinders he has "
  "never played.",
  [O("Give him a statement", "deed", 1, "10 gp, or 50 for a Quiet Twin's."),
   O("Borrow the phonograph", "deliver", 1, "A vampire hearing its own recorded voice cannot act for a round."),
   O("Play the eleven", "deed", 1, "", "One is Vermeil, recorded eight months ago, marked: do not play.", True),
   O("Keep Rook from buying the collection", "deed", 1, "Nye has sworn not to sell and is running out of money.")]),

Q("hedge-schedule", "Sixty Years of Hedges", "K. The Record", "Inspector Ambrose Tull", "50 gp, and a dated map of the maze", "active",
  "An inspector has been measuring these hedges under a schedule not revised in sixty years, and needs a "
  "countersignature.",
  [O("Countersign form 11(b)", "deliver", 1, "It needs the holder of the land."),
   O("Read his schedule", "find", 1, "Every hedge in the maze, dated, named for whoever it is."),
   O("File the forty-seventh as a foreclusion", "deed", 1, "", "Which obliges the Pale House to send someone "
     "qualified: a bishop or a knight, in the maze, on purpose.", True)]),

Q("doss", "The Arithmetic", "K. The Record", "Mr Doss", "true things, cheap", "active",
  "A man in the inn cellar eats flies and keeps careful columns of the lives he has taken in.",
  [O("Bring him something living", "deliver", 1, "The bigger the gift, the bigger the truth."),
   O("Take the arithmetic seriously", "deed", 1, "Laugh and he does not speak for a week."),
   O("Read the ledger straight through", "find", 1, "", "The margins map every Pale noble's movements for a year.", True)]),

# ============================================================ L. The Road and beyond
Q("coachman", "The Eleventh Stop", "L. The Road", "the Coachman", "free passage, and nine buried things", "active",
  "He drives the night coach, has no face under the hat, and halts every night at a stop that has had no "
  "passengers for years.",
  [O("Ride as a passenger", "reach", 1, "Free, in order, if you behave as passengers."),
   O("Dig under a blue flame", "find", 9, "He halts where something is buried."),
   O("Reach the eleventh stop", "reach", 1, "Past the Siphon, in the stretch Mirch walks.",
     "Nothing that goes there comes back aboard.", True)]),

Q("mirch", "Past the Eleventh Mile", "L. The Road", "nobody; the Road itself", "knowing", "dormant",
  "Beyond the eleventh mile the Road stops being a road. Something there counts how many of you there are, and "
  "how many there will be.",
  [O("Get past the Siphon", "reach", 1, ""),
   O("Survive one encounter", "deed", 1, ""),
   O("Come back able to say what you saw", "deed", 1, "", "Which nobody who has gone has managed.", True)]),

Q("balloon", "The Grey Balloon", "L. The Road", "Mr Ard", "the whole maze, read at once", "active",
  "A man has tethered a balloon over the maze since Tuesday and will not say what it is for. People have found "
  "that they like it.",
  [O("Go up with him", "reach", 1, "He takes exactly one passenger, and who it is matters to him."),
   O("Read the maze from the basket", "find", 1, "Guided walks for a week, and every nook marked."),
   O("Be there on day 4", "deed", 1, "A Hearts courier comes with an order to cut the line.",
     "Whoever is up at the time comes down hard.", True)],
  "Day 4, on the clock."),

Q("merchant", "Pask's Shelf", "L. The Road", "Pask, the merchant", "gold for things from home", "active",
  "The merchant keeps a shelf of objects from the party's own world and pays double for more of them, because "
  "your sort keep turning up.",
  [O("Sell him something from home", "deliver", 1, "He pays double, and asks no questions."),
   O("Buy back something of Crane's", "find", 1, ""),
   O("Find out where he gets them", "find", 1, "", "He has a back door onto the depthcrawl and will not say more.", True)]),

# ============================================================ M. The refugees
Q("crane", "Private Crane, KOYLI", "M. The Refugees", "nobody; the traces", "a way home, or an answer", "dormant",
  "A soldier from the party's own war came through here and left thirteen traces. He is now the twenty-ninth hedge "
  "in the Allée of Strangers.",
  [O("Find his traces", "find", 6, "The tollhouse register, the post station, the compost, the hedge, the cat's "
     "button, the chalk at P13."),
   O("Find his kit", "find", 1, "Buried in the compost terraces, with a Pale House purse in it."),
   O("Learn who hired him", "find", 1, "", "Vetch has hired an outsider before, and has not mentioned it.", True),
   O("Get the postcard delivered", "deliver", 1, "To Mrs A. Crane, Wakefield. The Bird has tried eleven times."),
   O("Meet his Quiet Twin", "deed", 1, "Whistling, carefree, and he has never heard of a war.")]),

Q("wipers", "Wipers, Pointing East", "M. The Refugees", "a chalk mark in the Long Dark", "an answer nobody wants", "dormant",
  "Someone chalked WIPERS on the wall of the Long Dark, pointing east. It is not Crane's handwriting.",
  [O("Find the mark", "find", 1, "P13."),
   O("Follow it east", "reach", 3, "Three stretches of depthcrawl, each worse than the last."),
   O("Find who wrote it", "find", 1, "", "A second soldier went deeper, and is still going.", True)]),
]

# the Baron's square, where nothing can be solved by fighting
from quests_banks import BANKS_QUESTS      # noqa: E402  (appended after QUESTS is defined)
QUESTS += BANKS_QUESTS
