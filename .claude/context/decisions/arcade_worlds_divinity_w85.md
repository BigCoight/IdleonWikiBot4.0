# Arcade prizes, world locks, world icons and God Ranks (W85)

Answered by the maintainer on 2026-10-22, after the survey against 1.23.

1. **Arcade chances are the code's.** Each bucket branch's draw range (`.64 > draw` to `.65 > draw`)
   is read into the grant fact, and every bucket row, odds row and item source uses it. A reward
   the code grants and `ArcadeRewardPossibilities` lacks (`a27`, BallJoePickle, Dementia, 1%) is
   published. Where the list's number differs from the code's (Dementia's dice: list 18%, code
   17%), a note is generated with the data, and the case goes to issue #2.
   *Reason*: the page shows what the game does; keeping the list's chances and adding `a27` would
   make Dementia sum to 101%.
2. **Bucket names come from one names file**, `overrides/names/arcade_buckets.toml` (White,
   Copper, Silver, Gold, Dementia, Dreadlo, Godshard (Jackpot)), checked against the build's tier
   count. They are published on the Arcade bucket rows and on each Arcade item source. The source
   draws as `[[Arcade]] (Dementia)`, with only "Arcade" linked.
   *Reason*: the game names no bucket. One list serves both modules, and no module reads another
   subject's notes page.
3. **The Worlds lock rows are generated.** `Module:Worlds`'s `area` draws "Portal Requirement must
   be met on the previous map with N characters to enter this map" on the map a locked exit leads
   to, from `Module:PortalRequirements/data.json` (`characters`, `characters_to`). The article's
   4 hand-written rows go in a one-off edit, and all 10 locks show.
   The `Characters` column on Portal_Requirements is already live; it is checked, not rebuilt.
4. **World icons are cut from font 492 at 3x**, nearest-neighbour: a `scale` key in `glyphs.toml`,
   applied by `glyphs.pictures`. They are uploaded as new files `World 1 Text Icon.png` to
   `World 7 Text Icon.png`. `Module:Bonuses`'s `ICONS` line then points at them, saved once at
   the end of the run (a widely used module). Crimsonfox's `Quest Icon World1-7.png` stay
   untouched.
5. **God Ranks are generated as a text list** of the bonuses that scale with God Rank
   (`Divinity[25] - 10`): innate Div EXP, Elemental Sorcerer talent 507, Jade Emporium 33,
   Coral Kid upgrades 2 and 11. Each is read from the game. The Tome entry and the progress
   counter that also count God Rank are left out: they are not per-rank bonuses.
   The Jade line names every god except Nobisect, whose `BlesssBonus` branch skips the
   multiplier. A note is generated that the game's text says "All Divinity Gods", and the case
   goes to issue #2.

Outside the brief, to confirm: a calculator input for Nobisect's Blessing multiplier (0.1 to 1.8
from All Skill Efficiency, the Mining and Choppin efficiency bubbles and average STR/AGI/WIS).
