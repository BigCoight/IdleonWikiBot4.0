---
task: 09
bump: minor
format: false
---
- **Eleven more unread tables are read**, taking coverage of the game from **150 of 310 to 161**. The export is 150 repositories, 652 files, 32 problems.
- **`QuestNameRepo` gained the join it never had.** `SceneNPCquestOrder` is 349 long -- the same as the quest-info table -- and its *n*th entry is the **internal name** of the quest the *n*th row describes. That is the same string `NpcRepo` carries, so the two tables now join directly instead of by NPC and dialogue index. Checked both ways: **346 of 346** of the dialogue's quests are named by the order table, and the only two extras are the two lines found at the very start of this task that carry a quest title without being quests -- Scripticus's `Git Gud` and Desert Davey's task-board introduction. Pinned as a test.
- `QuestsToRECLAIM` names the **40** quests that can be handed in again -- a field now, rather than a table nobody read.
- `MapSceneRepo` joins the four map tables nothing had read: each map's NPC, its side gathering target, where it leads and its interface nodes. 270 of the 327 maps have an NPC and there are 303 exits, three of which name a scene the game gives no destination index for -- carried as absent rather than as map zero, which would read as "back to the start".
- `SteamAchievementRepo` says which of the game's 420 achievements each of the 130 Steam ones comes from, and carries the name so the mapping can be read without a second lookup. `SteamAchieves` is a **separate** repository and deliberately not joined to it: 130 against 61 lines up nowhere, and pretending otherwise would file one achievement's numbers under another.
- `RoyalResourceRepo` carries eighty rows of four numbers with not one word anywhere in the table. Nothing in it can be named from the data, so all four columns are asked about -- catalogued rather than left out, because a table read and admittedly not understood is worth more than one nobody has opened.
- **182 unnamed columns in 51 tables now reach the developer**, from 169 in 47.
