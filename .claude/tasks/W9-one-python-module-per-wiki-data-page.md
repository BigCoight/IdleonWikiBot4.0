# Task W9 — One Python module per wiki data page, each reading from repositories

**Model:** Opus · **Size:** M · **Touches:** `core/wiki/data_pages.py`, `core/wiki/subjects/`, `core/cli/wiki_data.py`, `core/diff/changelog.py`, `repos/misc/gem_shop_repo.py`, nine test files

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** No
wiki page changes in this task: the pages it generates come out byte for byte
the same.

**Task 6 has landed** (`258791b`); the repositories the modules switch to are on `main`.

## What and why

The maintainer's rule: **one Python file generates one wiki `.json` page**, so
the page for a subject is maintained in one place, and a change to one subject
cannot disturb another's.

Measured on `main` (`32063b3`, with Task 6 merged), 2026-09-28:

- `data_pages.pages()` returns **19** `Module:X/data.json` pages.
- **17** are built in one file, `core/wiki/data_pages.py`, **2,222 lines**:
  companions, talents, talent tabs, gem shop, Tome, Spelunking, Arcade, Royal
  Armory, Sushi Station, quests, NPCs, NPC dialogue, items, item sources, item
  uses, item recipes, item extras.
- **2** already have their own module: `subjects/sailing.py` (Sailing ships)
  and the `subjects/caverns/` package (The Caverns). They are the pattern.

## Two rules, one task

1. **One Python file generates one wiki `.json` page** (the maintainer,
   2026-09-28).
2. **Wiki code reads game data from the bot's repositories, never from raw
   sections**: repositories first, then the wiki reads them. The maintainer's
   ruling is recorded on `main` in `context/decisions/foundations.md`,
   "Repositories first" (`aebd956`).

The wiki code reads raw game data in three places today:

| File | Reads | Used by |
| --- | --- | --- |
| `subjects/caverns/holes_info.py` | `HolesInfo` | seven Caverns modules |
| `subjects/caverns/workshop.py` | `HolesBuildings`, `RandoListo2` | the Workshop tables |
| `data_pages.py` | `QuestsToRECLAIM`, through `NpcRepo.section(...)` | the quest rows' `reclaimable` |

Task 6 builds the repositories and fields that carry them: the 14 `HolesInfo`
repositories, what `HoleBuildingRepo` and `RandoListo2Repo` lack, and a
`QuestsToRECLAIM` field. The table mapping each raw read to its repository and
field is on `main` at `.claude/context/state/wiki-reads-repositories.md`: 14 page
functions, 446 rows, all equal on 1.22. `HoleBuildingRepo`'s `display_order` is
now `position`, and its columns 1–4 are `frame`, `costResource`, `flatCost` and
`flatCostApplies`. **Switching the modules over is this task's.**

## What to build

1. **A module per page** under `core/wiki/subjects/`, named after the subject:
   the page's builder, its row builders, and the helpers only it uses. A
   subject too large for one file under the 400-line cap becomes a package, as
   `caverns/` is, with one page built in it.
2. **What every page shares** (`DataPage`, `NOTICE`, the JSON content model,
   `_name_key`, `_item_field`, the number helpers) moves to one module that
   every subject imports. It builds no page.
3. **`pages()` becomes the registry**: the list of subject modules, each asked
   for its page. `wiki-data --only <subject>` works as it does today.
4. **Importers follow**: `core/cli/wiki_data.py`, `core/diff/changelog.py`,
   `repos/misc/gem_shop_repo.py`, and the nine test files that import
   `data_pages`. `tests/test_wiki_npc_store.py` reads the NPC builders by path
   (`BUILDERS`), so its path moves too.
5. **Every read through a repository.** Replace each raw read with the
   repository and field Task 6's table names. A page that needs data no
   repository holds goes to the Master Architect; the repository comes first.
6. **Both rules tested**: a test that fails if two modules build the same page
   title, or one module builds two; and one that fails if any module under
   `core/wiki/` calls `version.section(...)` or a repository's `.section(...)`.

## Open questions

1. **Where and what name**: `core/wiki/subjects/<subject>.py`, beside W2's two?
   The item family as `subjects/items/` with five modules, one per page?
2. **The registry**: an explicit list in `pages()`, or discovery of every module
   in `subjects/`? A list is visible in review; discovery cannot forget one.

## Acceptance

- **Byte-identical output.** Every one of the 19 pages generated before and
  after on 1.22, and on 1.21, compared as text; the report prints both counts
  and 19 of 19 equal. Task 6's acceptance (`e5ec2dd`) requires every value read
  raw today to come through its repository unchanged, checked on 1.22 before
  the mapping table is handed over. A difference W9 still finds is a Task 6
  defect: reported to the Master Architect and fixed there, never absorbed in
  the wiki module.
- No module under `core/wiki/` reads a raw section, checked by the test.
- Each page title is built by exactly one module, checked by a test.
- `data_pages.py` builds no page; what is left in it is shared, or it is gone.
- No file over the 400-line cap among the files the task creates.
- `pytest`, `ruff` and `mypy` no worse than the base branch, with the counts.

## Order

**After Task 6, before W3, W6 part 2 and W8.** Each of those adds or changes a
data page, and would otherwise do it in the file this task takes apart.
