"""The one person who lives in the Nine Banks.

Everyone else in this maze is visiting. Hythe works here, and has since he was thirteen, and the single most
valuable document in the Baron's square is in his hut because he has been keeping it by accident for fifty-one
years. He must not be played as a mystery. He is a man with a job, a method and a kettle.

Same entry shape as newcomers.py, so newcomers_build makes him the same way it makes the rest.
"""
A = lambda s=7, d=7, c=7, i=7, w=7, ch=7: dict(str=s, dex=d, con=c, int=i, wis=w, cha=ch)

BANKS_PEOPLE = [
("Mr Hythe, Sluice-Keeper", "W2 The Gauge House", 12, A(9, 7, 10, 7, 9, 6), 0, 8, 4, "Nine Banks",
 "A living man of sixty-four in a tarred coat, who reads the gauge board at dawn and at dusk, writes the number "
 "in a ledger, winds the sluice when the number says to, and cuts back the crowns where the banks are going. He "
 "has done this since he was thirteen and his four predecessors did it back to 1759. He is not mournful, not "
 "mysterious, and not hiding anything. He is simply the only person in Voivodja with a complete written record "
 "of everyone mundane who has ever come through this square, and he does not know that is what it is. He thinks "
 "it is a record of otters.",
 "To be left alone with his water, and for whoever owns the Hall to say whether the east bank is to be repaired.",
 "To never find out what his ledgers are, because the moment he understands he will start editing them, and the "
 "whole value of the record is that it was kept by a man who did not know what he was keeping.",
 "Inspector Tull is in the hut most days with the 1759 volume open and has worked it out. Tull will not tell him. "
 "Any party that tells him destroys the only index to this square in about a week.",
 ["Ask him about any year, any bank or any kind of disturbance and he will find the margin notes in an hour, and "
  "be pleased to. He has never been asked anything before.",
  "He knows where every bank is soft this week, which is worth a free pass on the hazard die's bank-collapse "
  "face for a day if the party ask him before setting out.",
  "He will not lend a ledger, will not let anyone take the current volume off the table, and will physically "
  "stand in the door about it, which is both brave and completely ineffective.",
  "Wind his sluice down and he knows inside twelve hours. He will wind it back up and he will be shaken in a way "
  "nothing else in this module shakes anybody, because in fifty-one years nothing has ever touched it.",
  "Tell him what the ledgers are and he stops being useful. That is a real and permanent cost, and the party "
  "should be allowed to pay it if they want to."],
 "Inspector Tull, who reads in his hut daily; Mirch, who has paid his wage every quarter for nine years and has "
 "never come; Sister Agata, who hangs a line at W9 and brings him bread.",
 [("Sluice Key", "1d4", 1, "Three pounds of iron on a lanyard. He has never hit anyone with it and would not "
                          "know how, but he knows where to stand so that the bank does the work.")],
 [("Fifty-One Years", "Hythe cannot get lost in the Nine Banks and cannot be misled about them. Ask him the way "
   "to any keyed bank and he gives it correctly, in channels rather than turns, which takes some translating."),
  ("The Ledger", "Once per session, name a person, a year or a bank. Hythe finds every <i>irreg.</i> entry that "
   "matches in one hour of reading. The entry says where. The bank says who. He will not lend the volume."),
  ("Where the Banks Are Soft", "Hythe knows this week's bad crowns. A party who asks before setting out ignores "
   "the hazard die's bank-collapse result for one day."),
  ("Reads the Water", "He can state the gauge to the inch without looking, and can say what it will read at dusk. "
   "He is right. He has been right about this for half a century and finds it unremarkable.")],
 [("The Current Volume", "Foolscap, half-bound, 1976 readings so far this year, with <i>irreg.</i> in the margin "
   "eleven times. It does not leave the table while he is at it.", "icons/sundries/books/book-worn-brown.webp"),
  ("The 1812 Order", "A square of board, whitewashed a hundred times, nailed inside the sluice headwall. Under "
   "the whitewash, in a hand two centuries older than his: LEAVE UP. He has never scraped it and never asked.",
   "icons/sundries/scrolls/scroll-plain-tan.webp"),
  ("Bread from Agata", "Half a loaf, wrapped, on the shelf beside the ledgers. He always has some and will always "
   "offer it, and this is the warmest thing that happens anywhere in the Baron's square.",
   "icons/consumables/food/bread-loaf-boule-rustic-brown.webp")]),
]
