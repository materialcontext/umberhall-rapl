"""The Nine Banks has no vampire in it, so the thing that hurts people there is the place: five feet of fall,
moving water, cold, silt, thorn and eels. One table, used by the maze itself and by the one man who works it."""
from wounds_rpl import T

BANKS_WOUNDS = {
"Nine Banks": T("What a drained meadow does to a person. Use it for any fall from a bank crown, any fight that "
                "ends in the water, the Thorn Knot, the Carr, and for Mr Hythe, who has never struck anybody but "
                "who knows exactly where to stand so that the bank does it for him.",
  ("Soused", "In you went, and out you came, and now you are carrying nine pounds of cold river. −1 DEX until you "
   "are dry and have rested.", "dex1 stk"),
  ("Bank-Burn", "You went down the face of the bank rather than off it, and took the turf and the gravel with you "
   "all the way. −1 CHA until it scabs over.", "cha1 stk", "Arm"),
  ("Thorn-Stitched", "A hundred quickthorn points, and about nine of them are still in you. −1 CON until somebody "
   "with good light and better eyes has been over you.", "con1 stk"),
  ("Silted", "You went under at the Lip and came up with the maze's silt in your mouth and your lungs. You cough "
   "for a week and you cannot be quiet. −1 CON and −1 to reaction.", "con1 rea1 stk"),
  ("Cold to the Bone", "The pool water is cold enough to stop a heart and nearly did. −1 STR and −1 CON, and no "
   "healing until you have been warm and dry for a full night.", "str1 con1 nh"),
  ("Eel-Bit", "Something in the channel took hold and did not let go until it had a piece. Roll a body part. −1 CON, "
   "and the wound will not close properly without a doctor.", "con1 med bp"),
  ("The Bank Gave", "Ten feet of crown went out from under you and came down on top of you in the channel. Take two "
   "wounds. Movement capped at 20 feet until the leg sets.", "x2 mv20", "Leg"),
  ("Weed-Fouled", "You were under, and tangled, and somebody got you out. You dream about it. Sleep is worth half a "
   "night's rest, and −1 WIS, until the dreams stop.", "wis1 sl slow"),
  ("Drowned and Returned", "Your lungs were full and your heart was not going, and then both of those stopped being "
   "true. Take two wounds; −1 STR, −1 CON; heals slowly, and the cough is permanent at the edges.", "x2 str1 con1 slow"),
  ("Taken by the Drain", "The Main Drain had you, took you under the bridge, and put you against the sluice grating "
   "with twenty feet of water behind. Take two wounds. A failed Trauma save now kills you, and no healing until a "
   "doctor has gone through you properly.", "x2 dof nh med"),
),
}
