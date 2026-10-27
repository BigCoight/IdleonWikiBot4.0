# Task W106 — A handful of commands, and the master's scripts as commands

**Model:** Opus · **Effort:** high · **Size:** M

GOAL: the CLI is a few verbs a person can hold in their head, with finished one-off commands retired, and the routine work the master does by hand is a command too.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md), [`standards/merge_review.md`](../standards/merge_review.md).

Measured 2026-10-27: 58 commands in 60 modules under `core/cli/`. The `wiki-*` family overlaps (`wiki`, `wiki-data`, `wiki-update`, `wiki-publish`, `wiki-upload`, `wiki-preview`, `wiki-pages`, `wiki-module`, `wiki-edit-once`, `wiki-item-migrate`, `wiki-history-calls`, `wiki-files`, `wiki-pictures`, …), and `update` now covers patch day.

- **List every command**: what it does, who calls it (the docs, the guide, `update`, the tests), when it last ran its purpose. Group them by verb (build, check, send, files, history, server, archive, app) and show the maintainer the proposed surface before changing anything.
- **Retire the finished one-offs** (migrations whose job is done) and fold the overlapping ones into their verb, keeping each old name working for a release with a pointer to the new one.
- **The master's scripts become commands**: archiving a task on the board (`archive_task`), checking and ticking the GitHub issues, deleting named sandbox pages, moving or redirecting a page, listing branches and worktrees ready to merge.
- `docs/commands.md` and the guide follow; `docs/library.md` (W104) regenerates.

READ: `idleonwikibot/core/cli/__init__.py` (the parser); `docs/commands.md`; `.claude/standards/wiki_editing.md`'s command references.

TOUCH: `idleonwikibot/core/cli/**`, `docs/**`, `tests/**`, `.claude/standards/`.

NOT: behaviour inside a command (identical output); the subjects (W105).

OPEN QUESTIONS: the verb list, shown with every command placed under one; recommend it.

DONE WHEN: the maintainer approved the surface; every command sits under its verb or is retired; old names point to new ones; the docs match `--help`; `.claude/logs/W106.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
