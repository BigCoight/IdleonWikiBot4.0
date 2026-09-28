# One Python module per wiki data page

Read for task W9, and for any task that adds or changes a `data.json` page.
Numbers are global across this directory. Measured on build 1.22 and `main`
`20de3e3`, 2026-09-28.

---

**285. Each data page is built by one module under `core/wiki/subjects/`,
named after its wiki title in snake case.**
- `Module:Companion/data.json` → `subjects/companion.py`;
  `Module:NPCDialogue/data.json` → `subjects/npc_dialogue.py`;
  `Module:ItemSource/data.json` → `subjects/item_source.py`.
- **The five item pages are five flat modules**, not an `items/` package.
  A package keeps one meaning: one page, too large for one file
  (`caverns/`, and now `spelunking/`, which measures about 400 lines).
- Each module has one page builder, `<subject>_data(source, version) ->
  DataPage`, the name it had in `data_pages.py`, and builds exactly one
  `DataPage`.

**286. What more than one page uses lives in `subjects/shared.py`, which
builds no page.**
- The page type (`DataPage`, `NOTICE`, `JSON_MODEL`) and every helper two
  or more subjects call: `name_key`, `whole`, `scaling`, the readout helpers
  (`says`), `price`, `geometric`, `item_field`.
- What decides whether a page may be sent (`DATA_SUFFIX`, `NotOurs`,
  `only_data`) stays in `data_pages.py` beside the registry, where the
  `wiki-data` command reads it.
- A helper one subject calls stays in that subject's module. A subject does
  not import from another subject.

**287. Shared helpers lose their leading underscore.** A name imported across
modules is not private to a file. A helper that stays inside one subject
keeps its underscore (`_cost`, `_shop_cost`, `_multiplier`).

**288. `data_pages.pages()` runs an explicit list of the subjects' page
builders, in the page order the manifest has always had.**
- The list is visible in review. A test walks `subjects/` and fails if a
  module that builds a `DataPage` is missing from it, so a forgotten module
  fails the suite rather than silently never publishing.
- Discovery was declined: it cannot forget a module, but it orders pages by
  module name rather than by choice.
- `--only` still builds every page and filters by title: all 19 build in
  1.1 s on 1.22, so building only the chosen one saves nothing worth a
  second code path.

**289. No module under `core/wiki/` reads a raw section.** Every game read
goes through a repository (`foundations.md`, "Repositories first"); the four
raw reads (`HolesInfo`, `HolesBuildings`, `RandoListo2`, `QuestsToRECLAIM`)
are replaced by the repositories and fields in
`context/state/wiki-reads-repositories.md`. A test fails on any
`.section(...)` call under `core/wiki/`.
