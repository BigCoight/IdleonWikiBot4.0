---
task: W9
bump: minor
format: false
renderer: false
---
- **One module builds one wiki data page.** The 17 pages built in
  `core/wiki/data_pages.py` (2,222 lines) each have their own module under
  `core/wiki/subjects/`, named after the wiki title: `companion`, `talent`,
  `talent_tab`, `gemshop`, `tome`, `arcade`, `royal_armory`,
  `sushi_station`, `quest`, `npc`, `npc_dialogue`, `item`, `item_source`,
  `item_uses`, `item_recipe`, `item_extras`, and the package `spelunking/`
  (466 lines in four files and its page). `sailing.py` and `caverns/` were
  already one page each.
- **`subjects/shared.py`** holds the page type (`DataPage`, `NOTICE`,
  `JSON_MODEL`) and every helper two or more subjects call, without the
  leading underscore: `name_key`, `whole`, `scaling`, `says`, `price`,
  `geometric`, `item_field`. It builds no page.
- **`data_pages.py` is the registry**: `BUILDERS`, the 19 page builders in
  the manifest's order, which `pages()` runs; and `DATA_SUFFIX`, `NotOurs`,
  `only_data`, which decide what `wiki-data --upload` may send. 124 lines.
- **Every wiki read goes through a repository.** The four raw section reads
  (`HolesInfo`, `HolesBuildings`, `RandoListo2`, `QuestsToRECLAIM`) are
  replaced by the 17 repositories named in
  `context/state/wiki-reads-repositories.md`. `caverns/holes_info.py` becomes
  `caverns/values.py` and reads nothing.
- **Both rules are tested** (`tests/test_wiki_subjects.py`): a title is built
  by one module, a module builds one page, every builder is listed in
  `BUILDERS` and lives under `subjects/`, and no module under `core/wiki/`
  calls `.section(...)`. Against `main`'s code, the raw-read test finds the
  four reads and the one-page test finds `data_pages` building 17 pages.

**Output unchanged.** The 19 pages built by `main` (`20de3e3`) and by this
branch: 1.22, 19 of 19 equal as text; 1.21, 19 of 19 equal as text; the
manifests equal on both.

`format: false`: no repository, model or export code changed
(`git diff main -- idleonwikibot/repos idleonwikibot/models
idleonwikibot/core/export*` is one docstring line in `gem_shop_repo.py`
naming the new module). `renderer: false`: no rendered logic text moved.

**Suite.** Run in the worktree `wt-W9`, which has no `generated/`: 3,705
passed, 244 skipped, 1 failed:
`test_wiki_titles.py::test_a_new_page_is_named_in_title_case` on
`Template:CompanionTable/price`. The same run at the base `20de3e3` in the same
worktree: 3,678 passed, 244 skipped, the same 1 failed. Run again with a pytest
plugin pointing the sections root at the main checkout's `generated/`: 3,992
passed, 7 skipped (1.20a), 3 failed: the title-case test, and two failures from
the plugin itself (`test_paths`, the subprocess in
`test_derivation_is_a_pure_function`). `ruff check idleonwikibot tests`: 1
finding, `repos/item/uses_repo.py:35`, as on `main`; `mypy`: 80 errors in 7
files, the same list as `main`'s with line numbers set aside. None is in a file
this task touched.
