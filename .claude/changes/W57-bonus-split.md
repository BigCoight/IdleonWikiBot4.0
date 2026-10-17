---
task: W57
bump: minor
format: true
renderer: false
---
- **A talent's max level has a list.** The 21 bonuses that raise a talent's max level (Str Summore, Agi
  Again, Wis Wumbo, the bottle, vessel and flask talents, Buncha Banana, Quest KAPOW!) are the stat
  Talent Max Level, each row naming the talent it raises. A term is a store by the entry it is written
  into, also through `Math.max` and `Math.min`, through a test that only guards the store, and by
  computed key: 9 more max-level bonuses leave Talent Points, and the three bubbles that give the
  tabs their points (Fast Boi, Buff Boi, Smart Boi) return to it.
- **Stats split by the branch the game computes them in.** The stat formulas read the branches a block
  chooses by number (`ExpMulti`, `ForgeStats`). Class EXP no longer carries the 11 Alchemy-only
  bonuses or the skill-EXP includes of other branches; Alchemy EXP is its own stat. Forge Capacity,
  Forge Speed and Extra Bar Chance are three stats; `ForgeSpeeed` and `ForgeEtcDetails` are stat blocks,
  and the oil barrels are read from the items whose effect key is the forge's.
- **All Skill AFK Gains** is the away gain every skill shares (97 grants, 80 bonuses). The Skill AFK list on the skill articles keeps its own rows: drawn from the stat it fills the Spelunking article's template include size.
- **What the game sums over what is worn is listed item by item**: STR, AGI, WIS, LUK, Defence and
  Weapon Power list every item that carries the stat, with its stat line (783 new bonuses). A name a list
  already used does not move; the item's stat line is `Name (Stats)` where the name is taken. The
  obols, Accuracy, Dung Power and the skill Power stats are not read.
- **Bonus data page**: 4,591 bonuses to 5,373, 173 stats to 178, 1,458,318 bytes to 1,740,333 of the
  2,097,152 a page may hold. A stat's list may say what its rows raise (`aim`, `targets`) and has no
  Stacks column where it lists what a rule stores.
- **Notes pages named Notes**: `Data:Companion Notes`, `Data:Gem Shop Notes`, `Data:Talent Notes` and
  `Data:Tome Notes`; the pages that name them, their local copies and the title tests follow.
- **Gaming**: the Mutation upgrade's Chance To Evolve shows the level 0 chance until a level is typed.
- Tests run in a worktree with its own copy of build 1.22's sections (the `stat_formulas` fact
  re-extracted): the files importing the changed modules; `test_friend_bonuses` and
  `test_wiki_titles::test_a_new_page_is_named_in_title_case` fail the same on `main`.
