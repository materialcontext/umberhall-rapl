"""Quests in the Baron's square. Same shape as quests_data.QUESTS; appended to it at import.

Nothing in this chapter can be solved by fighting, because the one place in Voivodja with no vampire in it is
also the one place with nothing worth fighting. Every one of these is a question about a record.
"""
from quests_data import Q, O

BANKS_QUESTS = [
# ============================================================ W. The Baron's square
Q("the-register", "The Register", "W. The Baron's Square", "nobody; the ledgers are simply there",
  "the name of everyone mundane who ever came through this square", "dormant",
  "Four ledgers in a brick hut hold two hundred and sixty years of water levels, with <i>irreg.</i> written in the "
  "margin whenever the reading was wrong. Five keepers thought they were recording otters. They were recording "
  "people. Nobody has ever read it as an index, and reading it as one is the whole job.",
  [O("Get Hythe to open the ledgers", "deed", 1, "He will, to anyone who asks properly and does not touch the "
     "current volume while he is writing in it. He has never been asked anything before."),
   O("Cross-reference four margins to four banks", "find", 4,
     "The margin says where and when. The bank says who. An hour's reading apiece, and Hythe helps, slowly."),
   O("Work out what the ledgers are", "deed", 1, "That they are an index, and of what."),
   O("Decide whether to tell him", "deed", 1,
     "Telling Hythe ends this. He will begin editing, and the record's whole value is that it was kept by a man "
     "who did not know what he was keeping.",
     "Inspector Tull has already worked it out and has deliberately not told him. He will ask the party for the "
     "same silence, and will explain exactly why, and he is right.", True)],
  "Either court would take the ledgers inside a week of learning what they index."),

Q("two-soldiers", "The Second Soldier", "W. The Baron's Square", "the funk hole at W19",
  "a name, and probably a grave", "dormant",
  "Private William Crane's trail runs through four areas of Umberhall and ends in a hedge. It does not say he was "
  "not alone. Cut into the revetment of a dugout on the Spoil Bank, in a second hand, are two more initials.",
  [O("Find the funk hole", "reach", 1, "W19, cut into the south face of the Spoil Bank, revetted the way the "
     "King's Own Yorkshire Light Infantry revetted a trench."),
   O("Read both sets of initials", "find", 1, "W. C., and beneath it, in a different hand, A. P."),
   O("Match it to the ledger", "find", 1, "1917: two soldiers, three days, dug in."),
   O("Follow the one who went east", "reach", 1,
     "He chalked WIPERS at P13, pointing into the deep Road, and went that way."),
   O("Find out what A. P. stands for", "find", 1, "",
     "The module does not supply an answer. Whatever is east of P13 does, and only if you decide it does.", True)],
  "Ensign Ruttle is sleeping in the funk hole and does the arithmetic faster than the party do."),

Q("the-culvert", "What the 1812 Order Was For", "W. The Baron's Square", "a board under a hundred coats of whitewash",
  "a way out of the square, and a hole in its only wall", "dormant",
  "Every keeper since 1812 has kept the sluice open through every drought and none of them could say why. Under "
  "the whitewash inside the headwall, in a hand two centuries older than Hythe's, are two words: LEAVE UP.",
  [O("Find the order", "find", 1, "Nailed inside the sluice headwall at W15, under the whitewash."),
   O("Find the culvert", "find", 1,
     "Nye's lens at W18, or Ard's balloon, or simply winding the sluice down and watching the water go."),
   O("Get through it", "reach", 1, "The gauge must be low and the sluice down, and it takes about an hour to clear."),
   O("Put the sluice back up", "deed", 1,
     "Leaving it down leaves a dry hole in the only thing keeping this square mundane."),
   O("Learn why the order was written", "find", 1, "",
     "Somebody in 1812 worked out that a culvert with no running water in it is a door, and could not bring "
     "themselves to brick it up, so they wrote two words and left it to everyone after them.", True)],
  "Hythe notices the gauge inside twelve hours and winds it back up, and is shaken in a way nothing else in "
  "this module shakes anybody."),

Q("the-dead-arm", "The Two Vigils", "W. The Baron's Square", "Reverend Pell, or Father Anselm Kurtz, separately",
  "an ally each, or one awkward alliance", "dormant",
  "Still water is not running water. The Dead Arm is a quarter-mile of still water lying right across the square's "
  "defence, and two living clergymen have each worked this out alone and have each been standing watch over it at "
  "opposite ends, at opposite halves of the night, for months.",
  [O("Find one of the stakes", "find", 1, "Cut thorn, driven into the bank at W10. There are two, set at "
     "different angles, by different hands."),
   O("Meet both men", "deed", 2, "Pell takes the first half of the night at the north end; Kurtz the second, at "
     "the south. They are forty feet apart for about four minutes every night."),
   O("Introduce them", "deed", 1, "This is a kindness, a complication, and an hour of argument about whose vigil "
     "is correct."),
   O("Close the arm, or watch it", "deed", 1, "Filling it in takes a work gang a week, or one party with the "
     "sluice and a very good idea.")],
  "Nothing has come along the Dead Arm yet. That is not the same as nothing knowing it is there."),

Q("human-recent", "Human, Recent", "W. The Baron's Square", "Doctor Ines Varga, at the Eel Sets",
  "what has been going into the water above this square", "dormant",
  "Varga has been opening eels and writing down what is in them, because the eels eat what comes downstream and "
  "the Main Drain comes down off the Heart Queen's mountain. Most labels read river shrimp, or bone, sheep. Three "
  "of them, from eels taken this month, read <b>human, recent</b>.",
  [O("Read her labels", "find", 1, "She will share everything. She wants a second pair of hands and somebody to "
     "carry the bag."),
   O("Establish it is not from here", "find", 1, "Nobody in the square is missing, the Hall is empty, and the "
     "ledger has no irregular entry this month but the Collector's chalk."),
   O("Follow the Drain up", "reach", 1, "Out of the maze, up the shelf, toward the mountain."),
   O("Find what is going into the water", "find", 1, "",
     "Whatever it is, it is above a square no vampire can enter, which means either it is mundane, or it is not "
     "coming down from the palace at all but up from under it.", True)],
  "Varga will go on her own in about a fortnight if nobody goes with her."),

Q("the-breach-watch", "Three Tallies on the Breach Stone", "W. The Baron's Square", "the chalk marks at W12",
  "why the Collector will not go down her own stair", "dormant",
  "The Breach is the only way into the Baron's square for anything that cannot cross running water, and the only "
  "way out of it eastward. Three chalk tallies on the breach stone and a small arrow pointing down say that "
  "somebody professional has stood here three times this year and not gone down.",
  [O("Find the chalk", "find", 1, "Breach stone, W12, this year's date beside it."),
   O("Find what else is in the rubble", "find", 1, "A Pale House purse, a tin, and a contract of hire in Vetch's "
     "exact wording, nineteen years old, with a mark where a name should be."),
   O("Follow the boot-scrape", "deed", 1, "It goes down the cellar steps. Nothing comes back up."),
   O("Ask the Collector", "deed", 1, "She will say going down is not in the warrant."),
   O("Get the other reason", "find", 1, "",
     "Mote is somewhere on the Road below. She has been within a day of them three times and has stood at the top "
     "of this stair three times and not gone down, and has been sitting with that long enough to notice it is not "
     "entirely professional.", True)],
  "Vetch's last hire went down this stair nineteen years ago and the paperwork is still open."),
]
