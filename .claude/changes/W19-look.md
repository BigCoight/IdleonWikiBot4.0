---
task: W19
bump: minor
format: false
renderer: false
---
- **Every bot table draws through `Module:GameTable`.** `p.draw` for a
  table, `p.cards` for a board. Migrated, rows and columns unchanged:
  Dungeons, Cooking, Summoning, Killroy, Alchemy, SushiStation,
  RoyalArmory, SetTable, Forging, Spelunking, Arcade, SailingShips, Tasks,
  Caverns, Bosses, SkillMastery, ItemTable, Enemy, ItemUsedIn, CardTable,
  CoralReef, WeeklyBattles, and W20's LimitedSpecials (on its live text,
  handed over by W20). W16 migrated Anvil, Colosseum, Obols and PostOffice
  in its own branch. Exceptions: Summoning's `raw=1` listing of template
  calls (a check, not a reader's table), and the editors' own modules
  (BubbleQuickLook, Emperor Bonuses Table, HoleVillagers, Summoning
  Endless Table). ItemSections draws no table on the live wiki.
- **One markup per table, restyled by width (850 px).**
  - `table`: a scrolling table with a sticky name column.
  - `upgrade`: a list on a desktop, cards on a phone.
  - `numbers`: a table on a desktop, a card per row on a phone.
  - The form is chosen by `style=` on the article over the spec's `form`
    over the content rule: running text gives cards, names and numbers
    give number cards.
  - A card with no text (`gt-bare`) lays its fields in aligned columns
    beside the name on a desktop.
- **`Module:GameTable` spec options added.**
  - Table: `attrs`, `title` (`false` for none), `form`, `perRow`.
  - Column: `role` (`long`, `plain`, `number`, `image`).
  - Row: `attrs` per cell and `line`.
  - Group heading rows: `|- class="gt-group"`.
  - `T.templateCells` reads an editors' row template, wikitext or HTML.
- **Fixes in `Module:GameTable`.**
  - Roles are read with notes applied.
  - A picture-only column counts as filled.
  - A card's text and its further lines share one block.
  - Pictures sit in one fixed box per table.
  - Folding tables fold as cards.
  - No chip is drawn for an empty or dash field.
- **Boards.** The Research Grid is a compact board: coordinate tiles and a
  two-column key at every width.
- **Item lists are chip cards** (`Module:ItemTable`). Misc and Misc 2 are
  fields; only a description is the card's text.
- **`Template:TableNote`** says a template in a note keeps its own pipes.
- **The phone rule for `MediaWiki:Mobile.css`** is handed to the maintainer
  (`context/state/look-mobile-css.md`): scroll wide tables, sticky caption,
  850 px. The bot does not edit that page.
- **Records.**
  - Decisions 1-28: `context/decisions/look_w19.md`.
  - Survey of 312 articles and 1,820 tables: `context/state/look-survey.md`.
  - Forms plan: `context/state/look-forms-plan.md`.
  - Calculator gadget proposal: `context/state/calculator-task-proposal.md`.
  - Checking scripts: `scratch/W19/`.

**Published**, each page guarded by its revision and base text, merged
onto the live text where another task had moved it, then purged and
scanned (0 errors, leaked braces, `<BAD NUMBER>` or `1 in INF`).

| Batch | Revisions |
|---|---|
| Sandbox pages | 99569-99650 |
| Forms | 99684-99690 |
| Compact board | 99692-99694 |
| Notes-column fix | 99696/99697 |
| Batch 1 | 99818-99827 |
| Title fix | 99828/99829 |
| Fold fix | 99834/99835 |
| Batch 2 | 99854-99858 |
| Batch 3 | 99859-99861 |
| Batch 4 | 100098-100103 |
| TableNote documentation | 100124 |
| Batch 5 | 100144-100149, 100153 |
| Role pin | 100150 |
| Chip cards | 100206-100208 |

Each migrated module was compared before and after on every page that
uses it, cell for cell, through `scribunto-console`
(`scratch/W19/compare_module.py`), and every `Module:GameTable` change
across all 219 calls (`scratch/W19/check_gametable.py`).

`format: false`: no repository, model or export code changed; the branch
changes no Python outside `.claude/scratch/`. `renderer: false`: no
rendered logic text moved.

**Checks.** In `wt-W19`, the tests that read `wiki/`:
`test_logic_presentation`, `test_number_templates`,
`test_wiki_armory_and_sushi`, `test_wiki_data_pages`,
`test_wiki_enemy_store`, `test_wiki_prose`, `test_wiki_subjects`,
`test_wiki_upload` and `test_wiki_titles`. Result: 198 passed, 6 skipped
(1.22 not in the worktree), 1 failed. The failure is
`test_wiki_titles.py::test_a_new_page_is_named_in_title_case` on
`Template:CompanionTable/price`, which fails on `main` as well.
`ruff check idleonwikibot tests`: all checks passed. `mypy`: 80 errors in 7
files, none of them changed by this branch.

**The brief is superseded on one point.** It says the new look is opt-in;
the maintainer decided it replaces the old look, with `style=` to keep a
table (decisions 16-19).
