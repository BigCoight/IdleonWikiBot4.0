---
task: W2
bump: minor
format: false
renderer: false
---
- **Sailing is under the include limit.** Its two ship tables (302 row
  templates) are drawn by `Module:SailingShips` from the game's own rules
  (`BoatUpgCostType`, `BoatUpgCostQty`, the bases of `BoatValue` and
  `BoatSpeed`), ported in `core/wiki/subjects/sailing.py`. Include size
  2,097,152 (capped) → 647,836; 480 rows drawn, 408 before. The article's 1,684
  off-by-one cells (it rounded; the game floors) now follow the game.
- **The Caverns is a hub and nine subpages**, each section carried word for
  word; 22 pages that linked to a moved anchor name the subpage. Hub include
  size 394,499 → 9,995. `Template:InfoCavern` files a page under its base
  page's category, on articles only.
- **Every Caverns table the game holds is drawn by `Module:Caverns`** from one
  data page, `Module:Caverns/data.json` (`core/wiki/subjects/caverns/`): 41
  calls on nine subpages, including the Cove's upgrades, which its tab lacked.
  Text is the game's; a line that reads the save back is left out; columns and
  notes only the wiki writes are carried into the call's arguments. Five tables
  the game does not hold stay hand-written. Every table starts expanded.
- **No store module stores a blank row.** Twelve modules name their store
  templates without braces in comments; rows stored under a `Module:` title
  across all 63 Cargo tables: 10 → 0.
- 85 pictures from the game's files were uploaded by the maintainer for the
  Fountain upgrades, the Cove's shapes, schematics 94-105 and the 17th
  measurement (a glyph of `font-324`). Rupies carry names the wiki keeps in
  `Module:Caverns`.
- **`Template:CurrencyIcon`** (with `Module:CurrencyIcon` and its TemplateStyles
  sheet) draws any currency picture at its own size, capped by CSS max-width
  at 24px (16 or 32 on request); the Caverns tables use it. `wiki-pages`
  creates a `.css` page as `sanitized-css`.
- A slow test holds every ported rule to the text it was copied from (28
  rules), so a patch that changes one fails the suite.

`format: false`: no repository, model, export or logic code changed
(`git diff item-templates-of-our-own -- idleonwikibot/repos idleonwikibot/models
idleonwikibot/core/export* idleonwikibot/core/logic` is empty); the new data
pages are wiki pages, not the export. `renderer: false`: no rendered logic text
moved.

**Suite.** Run in the worktree `wt-W2`: 3473 passed, 136 skipped (no
`generated/` here), 1 failed:
`test_wiki_titles.py::test_a_new_page_is_named_in_title_case` on
`Template:CompanionTable/price`, a page W1 added. Run again with a pytest plugin
pointing the sections root at the main checkout's `generated/`: the Caverns and
Sailing files, slow guards included, 47 passed; the full suite there adds five
failures from the plugin itself (`test_paths` x2, the subprocess in
`test_derivation_is_a_pure_function`) and the two NPC placement failures Task 3
holds. `ruff check idleonwikibot tests`: 1 finding, `repos/item/uses_repo.py:35`;
`mypy`: 80 errors in 7 files. Both counts are the base branch's with this
task's changes set aside, and none is in a file this task touched.
