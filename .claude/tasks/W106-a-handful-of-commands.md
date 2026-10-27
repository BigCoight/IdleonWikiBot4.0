# Task W106 — A handful of commands, the master's scripts as commands, and wiki/ as a mirror by place

**Model:** Opus · **Effort:** high · **Size:** M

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
- `docs/commands.md` and the guide follow; `docs/library.md` (W104) regenerates.

READ: `idleonwikibot/core/cli/__init__.py` (the parser); `docs/commands.md`; `.claude/standards/wiki_editing.md`'s command references.

TOUCH: `idleonwikibot/core/cli/**`, the `wiki/` readers, `wiki/**`, `docs/**`, `tests/**`, `.claude/standards/`.

NOT: behaviour inside a command (identical output); the subjects (W105).

OPEN QUESTIONS: the verb list, shown with every command placed under one; recommend it.

DONE WHEN: the maintainer approved the surface; every command sits under its verb or is retired; old names point to new ones; the docs match `--help`; `.claude/logs/W106.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
