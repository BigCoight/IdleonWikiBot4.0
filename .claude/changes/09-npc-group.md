---
task: 09
bump: minor
format: false
---
- The NPC group is ported, taking coverage to **111 of 160 (69%)** from 108. `NpcHeadRepo`, `NpcRepo` and `QuestNameRepo`. The export is now 114 repositories, 503 files, 30 problems -- the three added none.
- **122 NPCs, 1,551 dialogue lines and 346 quests**, and the join between the script and the quest log is exact: every one of the 346 quests has a title row in `SceneNPCquestInfo`, and every row points at a real line. 3.0 reached the same data with three regular expressions over the section's *text*; the extractor evaluates the game's own `addLine_` calls, so every line arrives as a named mapping.
- **A quest is identified by which dialogue line it is, not by its title.** 3.0 keyed quests on the title and fell back to the word `Filler` where a line had none, so two unnamed quests on one NPC collided. Decision 113 settled the same question for boss attacks the same way.
- **Three quests were published at difficulty 1 and are difficulty 10.** 3.0 read the column as `diff[0]` -- the first *character* -- so `10` became `1`. `The Fresh Prince of the Tundra`, `Divine Endeavor` and `Royal Bidding`.
- **`NpcHeadRepo` can regenerate.** 3.0's was a `FileRepository` over a wiki scrape whose `generateRepo` raised outright. The world is the game's -- seven `RANDOlist` entries name which NPCs belong to which world, and two of them, `npcs_in_spirited` and `npcs_in_shimmerfin`, are named here for the first time. Everything else is `overrides/npc_heads.toml`.
- **41 values in 3.0's table had lost their first letter** and 37 are restored. Its reader called `str(value).strip("$$NEWLINE$$")`, and `str.strip` treats its argument as a *set of characters*. Proof: 41 of the 95 rows start lowercase, which no surname, star sign or map name does, and **zero** start with `$`, `N`, `E`, `W`, `L` or `I` though 23 of 3.0's own 149-name roster do. `eo` is Leo, `ibra` is Libra, `urm Highway` is Wurm Highway. The four reading `ee` are not restored -- Lee, Nee and Wee are all real -- so those NPCs get a fresh seeded roll instead of a guess.
- `noQuest` is deliberately dropped: it was the wiki's count of an NPC's quests and disagrees with the real count for **23 of 94**, always low, because the game added quests after the cache was taken. `NpcRepo` counts them exactly.
- Quest rewards are classified by the name the game writes -- coins, experience, an unlocked recipe, a talent book -- through a builder kept separate from the crafting one, so a mis-parsed ingredient can never come out as a reward.
