
## Leaderboards

- Which division index is Bronze, Silver and Gold (`_T_LEAD/T0..T2`) and which raid
  tier is Beginner, Veteran and Nightmare (`_RD_LEAD/R0..R2`)? The client names them
  through `TournyStuff[23]`; the mapping is not read.
- Is a leaderboard document's `d` stored as an array or as a map keyed `"0"`, `"1"`?
  Both are accepted; no live document has been read.
- Is Pet Power in the raid entry's pet list, or computed by the server?

## Royal Armory, Cooking, Gaming (build 1.23)

- Which Royal Armory resource index (the `RGres<N>` pictures) is the Wool Ball? The update text says late-World-3 upgrades moved to it; the game names no resource.
- Where is the free What's Under The Log game's 75 percent maximum computed? No cap of 75 appears in the 1.23 code read.
- No Meal Left Behind is said to cap at Lv.150. The code stops the daily +1 at the meal level cap (30 plus its sources); is 150 that cap's current ceiling, or a separate limit?
- What are the Legend Talents shown as "White 1" and "White 2" called in the game's own text? Only "Adds 2 new White Legend Talents" is held.
- The unlock that raises the Tiny Cog tier cap to T11 says a T11 Tiny Cog is "about a 1 in 2000 chance". The code that rolls a cog gives T10 and T11 each 1 in 1,024 with the unlock (one more climb at one in two each); is the text rounded loosely, or does the roll differ from what was read?
