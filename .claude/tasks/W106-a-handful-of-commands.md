# Task W106 — Core reorganised, a handful of commands, and wiki/ as a mirror by place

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
  - **`core/tools/` (83 modules, 21,800 lines, the largest core package, 18 files over 400 lines) audited**: about 19 modules are imported by no code and no test (`checks/against_bare_*.py`, `reports/npc_places.py`, `reports/named_columns.py`, `assets/unnamed_images.py`, `labelling/side_lists.py`, `port/declared_differences.py`, `new_fact.py`, …). Each becomes a command under its verb, a test, or is retired (git keeps it).
  - **Commands are thin**: `core/cli/` (61 modules, 10,700 lines, importing `core/wiki` 100 times) holds argument parsing and reporting only; the work it does moves to the package it belongs to.
- `docs/commands.md` and the guide follow; `docs/library.md` (W104) regenerates.

READ: `idleonwikibot/core/cli/__init__.py` (the parser); `docs/commands.md`; `.claude/standards/wiki_editing.md`'s command references.

TOUCH: `idleonwikibot/core/**`, `idleonwikibot/subjects/**` (page builders moving in), the `wiki/` readers, `wiki/**`, `docs/**`, `tests/**`, `.claude/standards/`.

NOT: behaviour inside a command (identical output); the subjects (W105).

OPEN QUESTIONS: the verb list, shown with every command placed under one; recommend it.

DONE WHEN: the maintainer approved the surface; every command sits under its verb or is retired; old names point to new ones; the docs match `--help`; `.claude/logs/W106.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
