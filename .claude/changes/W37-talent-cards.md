---
task: talent-cards
bump: minor
format: true
renderer: false
---
- `TalentBookRepo` (new, Talents): every talent book the game hands out, filed
  on the talent it gives, with the level each book raises the talent's maximum
  to or its range, and where it comes from -- a monster's drops and the shared
  drop tables (with the chance), quest rewards (with the NPC), the Flurbo Shop
  (with the price), and the game's own code, named by its handler. A book's
  number is a tab slot read through `TalentOrder`, as the game reads it, so
  slot 615 is Cash Money. On 1.22: 29 talents, 174 books.
- The `_grants` section records a talent book's packed code: the literal code,
  or its head with the level's range, a value assigned earlier in the same
  expression, and, for a talent chosen when the game runs, the list it is
  chosen from. Every other grant is unchanged.
- `Module:Talent/data.json` names each talent's picture (the wiki's own file;
  six renamed ones in `overrides/wiki/talent_pictures.toml`) and carries each
  book talent's books and highest level.
- Class pages draw their talents as cards, five to a row on a wide screen and
  as many as fit on a phone, each with its values per level, a level box, and
  its source and max level from the game, and an icon grid of each talent's
  picture. A talent whose value rises by more each level (`addRising`) or falls
  each level is drawn per level too; a tab holding a form the per-level
  notation cannot write keeps its current blocks.
- Format: the export gains `TalentBookRepo`; every other exported file is
  unchanged (1.22 exported with the old code and the new: 836 and 838 files,
  identical keys and values in the 836 both write). Measured in a worktree
  against `main`'s 1.22 sections with `_grants` re-written by this code; the
  run skipped the tests needing builds the worktree does not hold (1.20a,
  1.20d, 1.21, 1.22).
