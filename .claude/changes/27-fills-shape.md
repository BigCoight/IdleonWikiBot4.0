---
task: 27
bump: minor
format: false
renderer: false
---
- The twelve facts that read what an upgrade screen writes into a text's marks
  are read from the canonical tree, with no regular expression left. A new
  `Fills` shape reads a screen's `$` (or `{`, `}`) arms after its start
  pattern; eight facts are declared with it, and Orion's, Bubba's, the
  Armory's and the research grid's constants are `Pieces`. Across the 53
  archived builds they refuse no build after their first read (41 before), and
  read 120 builds the old readers refused, each with the value later builds
  read. Across all 184 facts, 31 builds now refuse after a first read (84
  before the shapes).
- A fill whose value holds the screen's place writes it as the row's number:
  Mr Minehead's row 28 now runs like the other rows. The Fountain's water 2
  gains upgrades 2 and 3, which the screen fills with upgrade 4's text.
- `docs/maintaining.md`: a task-ordered guide to update day, the "Not yet read"
  lists, labelling a table, capturing a fact, finding things, keeping facts
  healthy and releasing, with worked examples on 1.22 and screenshots. The
  README and each page of `docs/app.md` link to it.

`format` measured: `export --version 1.22 --no-typescript` with the old code and
the new; 848 files each, no key changed (`FountainUpgradeFillRepo` gains two
rows, `WeeklyShopPickFacts` reorders). `renderer`: no rule-rendering code
changed. Suite: the touched test files (207 tests) run in the task's worktree
against a copy of main's 1.22 sections re-extracted with `--facts-only`, none
skipped. `tests/test_docs.py` fails on `main` before this change (`wiki-module`
has no heading in `docs/guide.md`) and fails the same way here.
