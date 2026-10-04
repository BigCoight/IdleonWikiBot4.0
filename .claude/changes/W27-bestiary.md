---
task: W27
bump: minor
format: false
renderer: false
---
- The Bestiary is drawn from the enemy data: `Module:Bestiary` fills the 11 boxes
  in the game's order (the previous/next chain), so the page now shows 169 tiles
  where 153 were typed. It adds Ancient Golem, Crystal Glunko, Glunko The Massive,
  Verminous and 12 World 7 monsters (drawn with the existing placeholder picture).
  Boop moves from World 1 to Bosses, where the game files it.
- Each tile has a hover infobox with the monster's stats, weakness and area. The
  hover was empty on all 153 tiles before.
- Bestiary/Table is drawn from the same data as 9 tables of cards (Worlds 1-7,
  Bosses, Events): attack, health, speed, both accuracies, defence for 0,
  experience, respawn, weakness and area. It rendered nine empty tables before.
- The Dungeon box keeps its typed order and rows: the game data holds neither,
  and Dungeon Frog and Blue Gigafrog are the wiki's names for the dungeon's Frog
  and Gigafrog.

`format` and `renderer` are false: no Python under `idleonwikibot/` or `tests/`
changed (`git diff main --stat` lists only `wiki/`, `.claude/` and this file), so no
export and no rendered logic text can differ. The suite was not run whole in this
worktree, which has no `generated/`: the tests that read `wiki/` and `_pages.json`
(`test_wiki_upload`, `test_wiki_enemy_store`, `test_wiki_data_pages`) ran and
passed, 99 tests. The wiki side was checked by rendering the live pages.
