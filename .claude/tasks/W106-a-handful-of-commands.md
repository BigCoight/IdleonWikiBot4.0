# Task W106 — Commands reorganised and the long tests split

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: the CLI is a few verbs a person can hold in their head, with finished one-off commands retired, and the routine work the master does by hand is a command too.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md), [`standards/merge_review.md`](../standards/merge_review.md).

Measured 2026-10-27: 58 commands in 60 modules under `core/cli/`. The `wiki-*` family overlaps (`wiki`, `wiki-data`, `wiki-update`, `wiki-publish`, `wiki-upload`, `wiki-preview`, `wiki-pages`, `wiki-module`, `wiki-edit-once`, `wiki-item-migrate`, `wiki-history-calls`, `wiki-files`, `wiki-pictures`, …), and `update` now covers patch day.

- **List every command**: what it does, who calls it (the docs, the guide, `update`, the tests), when it last ran its purpose. Group them by verb (build, check, send, files, history, server, archive, app) and show the maintainer the proposed surface before changing anything.
- **Retire the finished one-offs** (migrations whose job is done) and fold the overlapping ones into their verb, keeping each old name working for a release with a pointer to the new one.
- **The master's scripts become commands**: archiving a task on the board (`archive_task`), checking and ticking the GitHub issues, deleting named sandbox pages, moving or redirecting a page, listing branches and worktrees ready to merge.
- **`wiki/` becomes a mirror of the pages the bot owns or edits, organised by place** (the maintainer, 2026-10-27):
  - keep only pages the bot's record (`_bot_pages.json`) shows it created or saved: the subject modules, their data and notes pages, the shared modules it maintains (`Module:GameTable`, `Module:Values`, the item modules), the help pages; drop copies of templates and pages it never touched (git history keeps them);
  - laid out like the code: `wiki/<area>/<system>/` from the owning subject's `place`; shared pages under `wiki/all_systems/`; the record files (`_bot_pages.json`, `_pages.json`) under `wiki/_record/`; one file-name rule kept (`:` and `/` become `_`);
  - a `wiki-pull` command refreshes every mirrored page from the live wiki, and a check lists pages whose copy differs from live (edited there since), so the mirror is never mistaken for the source; every edit is still built on the live page;
  - `wiki/README.md` rewritten to say what the folder is now; every reader of the folder (`core/wiki/handover.py`, `ledger.py`, `help_check.py`, `help_index.py`, `core/cli/new_subject.py`, `wiki_check.py`) reads the new layout through one path helper.
- **`core/` reorganised** (measured 2026-10-27; behaviour-preserving, each move proven with `output-compare`):
  - **`core/wiki/` (102 modules in one folder) split by job**: `wiki/client/` (client, read, write, render, sandbox and files clients, pacing, errors, ledger), `wiki/subject/` (the subject framework: subject, declare, columns, table, part, values, checks, draft), `wiki/changelog/` (changelog page, store, history, changes), `wiki/update/` (update plan, checks, day, readers, settle), `wiki/checks/` (card, style, help, notes, prose drift), `wiki/text/` (numbers, words, pacific, curves, notes). Page builders living in core (`item.py`, `enemy.py`, `npc.py`, `drop_tables.py`, `recipes.py`, `shops.py`, `world_maps.py`, `star_charts.py`, `sailing_map.py`, `lab_board.py`, `weekly_boss.py`, `traps.py`, `trees.py`) move to `subjects/` in their places, or into the subject framework if shared.
  - **A layer order inside `core/`**, enforced by W104's layer test: text and formats → extract → logic → store → export → wiki → diff → app and cli; `tools/` may read anything, and nothing imports `tools/`. Today 12 pairs of core packages import each other (`cli` ↔ `store` 122/2, `extract` ↔ `store` 2/39, `diff` ↔ `wiki` 5/21, `extract` ↔ `logic` 3/22, `store` ↔ `tools` 1/20, …): each cycle is broken by moving the shared piece down.
  - **`core/wiki/`'s 102 modules, file by file** (the master's map of 2026-10-27, by job): client 11, subject framework 15, writing values 11, pictures and files 6, page builders that are subjects 14, changelog and History 10, the update pipeline 6, checks 11, and an older article-writing generation 13. Beyond the split:
    - **Retire or prove needed, with every caller listed first**: the older article pipeline (`export.py` 6 importers, `upload.py` 17, `trees.py` 12, `omit.py` 1, `compare.py` 4, `settle.py` 2, `parse.py` 3, `prose.py` 8, `prose_drift.py` 2, `prose_file.py` 2, `scrape.py` 3, `written_source.py` 2) and its commands (`wiki`, `wiki-diff`, `wiki-prose`, `wiki-upload` beyond the changelog tree). Articles now call subject modules and the bot does not adopt articles, so what only served full-article writing goes. `upload.py` is mostly imported for `credentials` / `credentials_home` (15 uses), which move to the client's login; `write_manifest` and `is_ours` go with the page ledger.
    - **`changes.py` (585 lines, "the two-column changelog")** beside the newer `changelog_page/`, `changelog_store.py` and `changelog_history.py`, all of which import it: keep what the new pages use (the comparison's shape), retire the old two-column page.
    - **One module per idea**: three sandbox modules (`sandbox.py`, `sandbox_client.py`, `sandbox_write.py`) become one; the page-ownership record is spread over `ledger.py`, `data_pages.py`, `handover.py`, `omit.py` and `trees.py` and becomes one; the picture and file modules (`picture_index.py`, `asset_files.py`, `files.py`, `files_client.py`, `animation_files.py`, `glyphs.py`) become `wiki/pictures/`; the value writers (`numbers.py`, `curves.py`, `values.py`, `words.py`, `pacific.py`, `template.py`, `row_patterns.py`) become `wiki/text/` with one writer per field kind (the subject design's field types); the two rule-checks-against-a-build modules (`override_claims.py`, `ported_rules.py`) become one; the four `new-subject` draft modules become `wiki/subject/draft/`.
    - **Tiny modules join their group**: `errors.py` (15) and `wiki_calls.py` (17) into the client, `words.py` (17) and `pacific.py` (39) into text, `world_titles.py` (23) into places or name rules, `style_check.py` (35) into checks, `drop_tables.py` (20), `weekly_boss.py` (38), `traps.py` (47), `shops.py` (51), `recipes.py` (55) into their subjects.
  - **`core/tools/` (83 modules, 21,800 lines, the largest core package, 18 files over 400 lines) audited**: about 19 modules are imported by no code and no test (`checks/against_bare_*.py`, `reports/npc_places.py`, `reports/named_columns.py`, `assets/unnamed_images.py`, `labelling/side_lists.py`, `port/declared_differences.py`, `new_fact.py`, …). Each becomes a command under its verb, a test, or is retired (git keeps it).
  - **Commands are thin**: `core/cli/` (61 modules, 10,700 lines, importing `core/wiki` 100 times) holds argument parsing and reporting only; the work it does moves to the package it belongs to.
- `docs/commands.md` and the guide follow; `docs/library.md` (W104) regenerates.

- **Long functions in `core/`** (W101's L4 list, and the 54 `core/` rows of the size list) are split with the reorganisation.
- **The app's slow routes** (`tests/test_app_crawl_archive.py::test_every_route_answers_in_under_two_seconds_once_warm`): `/facts` 17.0 s, `/facts?fact=card_packs` 24.3 s, `/facts/code?fact=bubba_cost_rule` 18.5 s, `/find?q=AccountWideQuestRepo` 17.5 s: find what the facts view and find rebuild per request, and build it once.

READ: `idleonwikibot/core/cli/__init__.py` (the parser); `docs/commands.md`; `.claude/standards/wiki_editing.md`'s command references.

TOUCH: `idleonwikibot/core/**`, `idleonwikibot/subjects/**` (page builders moving in), the `wiki/` readers, `wiki/**`, `docs/**`, `tests/**`, `.claude/standards/`.

NOT: behaviour inside a command (identical output); the subjects (W105).

OPEN QUESTIONS: the verb list, shown with every command placed under one; recommend it.

DONE WHEN: the maintainer approved the surface; every command sits under its verb or is retired; old names point to new ones; the docs match `--help`; `.claude/logs/W106.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.

- **The changelog sentence registry** (`core/diff/subjects.py`, `SAID` and `said_of`): typed, never `Any`. Each model paired with its sentence function through a TypeVar, `type[Model]` not `type[Any]`, the model's `meta` read as a typed field, not through `getattr` (the maintainer, 2026-10-28). Its rows leave `tests/banned_pattern_cases.toml`.

- **`check` on a large change** fails on Windows with `[WinError 206] The filename or extension is too long` (measured on the 947-file merge of W111 stage 2): it passes every changed file to ruff and mypy on one command line. Pass them in chunks, or through a file list.

## core/wiki reads and writes the wiki; the page machinery moves to subjects/_core (the maintainer, 2026-10-31)

Measured on main: 27 of `core/wiki`'s 106 modules (about 4,100 lines) read game repositories or wiki overrides and make no wiki call. A guard ("game repository in core/wiki", `tests/test_banned_patterns.py`) holds today's 46 imports in 18 files and only falls. Each move is proven by identical output; the rule is `context/decisions/subject-pipeline.md`, "The wiki-side layer".

| Kind | Modules | Goes to |
| --- | --- | --- |
| Shared wiki-side data (names, titles, pictures, lookups several pages use) | `item.py`, `npc.py`, `enemy.py`, `world_maps.py`, `world_titles.py`, `shared_names.py`, `name_rules.py`, `glyphs.py`, `shops.py`, `traps.py`, `recipes.py`, `weekly_boss.py`, `drop_tables.py`, `max_levels.py`, `omit.py` | `views/` (a view with one page reading it goes to that subject: `tests/test_views.py` says which) |
| Page machinery (declarations, rows, the data-page writer, numbers, notation, the changelog) | `subject.py`, `declare`, `row.py`, `columns.py`, `subject_values.py`, `numbers.py`, `curves.py`, `prose.py`, `rule_formula.py`, `effect_notes.py`, `row_patterns.py`, `ported_rules.py`, `cost_checks.py`, `changelog_store.py`, `changelog_page/` | `subjects/_core/`; `whole_or_float` to the model layer first (a repository and `core/store` read it) |
| Wiki traffic (client, sandbox writes, handover, files, uploads, purges, wiki checks) | `client.py`, `read_client.py`, `write_client.py`, `sandbox_write.py`, `handover.py`, `files.py`, `upload.py`, `maintenance.py` and their helpers | stays in `core/wiki` |
| Mixed | `source.py`, `override_claims.py` | split by the same line; the data either holds moves to `views/`; override claims are checks and may sit with `repos/_core` |

W115 moves the bonus and item pieces it touches (`bonus_names`, `bonus_display`, `item_titles`) first and splits `bonus_grants` (data to a view, words to `Shown` rows); W106 takes the rest after W115 merges. Each module's exact side is checked against its imports before it moves (the layer order: a view never imports `subjects/`).

## Merged in

This task also does these briefs' work; each is done when its own acceptance holds.

- **W109**, [Split the long tests, and the split tools as commands](parts/W109-split-the-long-tests-and-the-split-tools-as-commands.md): its brief is part of this task, acceptance included.
