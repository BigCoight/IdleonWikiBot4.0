---
task: W51
bump: minor
format: true
renderer: false
---
- **A card's drop chance is its own monster's**: `CardDropChanceRepo` reads
  the card's monster's row in `MonsterDropRepo` first; where that monster
  drops none, the highest other source (another drop list, a fishing pool, a
  dungeon), never a card pack, with the source recorded (`source`,
  `source_kind`). Eleven cards change on 1.22, among them Neyeptune Card
  (1 in 100 to 1 in 10,000) and Amarok Card (1 in 22.2 to 1 in 25).
- **The item extras page names that source** (`dropSource` on a card row),
  and `CardData` stores it in a new `DropSource` column, which the item
  infobox draws beside the chance.
- **A card's source rows**: its own monster's row comes first; a dungeon row
  carries the dungeon's card chance; the Amarok boss's table and the Efaunt
  fight's arm are named (`source_names.toml`).
- **Cooking Mastery is read from the game**: three code facts
  (`cooking_mastery_rules`, `cooking_mastery_flavours`,
  `cooking_mastery_texts`) and `CookingMasteryRepo`; the Cooking page gains a
  table of a meal's multiplier by yellow points, the six flavours with their
  ranks and per-level effects, and a calculator combining the EXP flavours
  (its page boxes are new page inputs of the formula language).
- **Spelunking Speed** (`Spelunk.SpelunkingSpeed`) is a named stat, and
  Spelunking's bonus lists are drawn on its page.
- Tests ran in the worktree against the main checkout's 1.22 extract, with the
  three new facts read from the 1.22 bundle (run `extract --version 1.22
  --facts-only` on the main checkout after merging). The touched test files
  pass; the whole suite was not run. `test_export.py`'s registry test and four
  `test_overrides_store.py` tests fail on main as well.
