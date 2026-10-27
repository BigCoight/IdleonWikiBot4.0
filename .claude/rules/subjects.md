---
paths:
  - "idleonwikibot/subjects/**"
  - "idleonwikibot/core/wiki/subject*.py"
  - "wiki/Module_*.lua"
---

# Subjects: one wiki page's data

**Seam:** `Subject` and `Table` (`core/wiki/subject.py`) with `columns.py`; the page's look is `Module:<Subject>` built on `Module:GameTable` (`T.draw`, `T.subject`), written once by `wiki-module` and then the wiki's. `data.json` holds data only.

**Before writing a helper:** search `docs/library.md` (every shared function by need). A copy of one fails `tests/test_banned_patterns.py`, `tests/test_identical_functions.py` or `tests/test_package_habits.py`, each naming the helper to use.

**Check:** `test_constants_guard` (no typed number without its declaration, `overrides/constants`), the subject's own test in `tests/`, and `wiki-data` for the page.

- New subject: `python -m idleonwikibot new-subject`; walkthrough in `docs/adding-a-wiki-table.md`.
- Game text through `spaced` or `GameText`; numbers through `core/wiki/numbers.py` `figure`; lists of names through `core/wiki/words.py` `listed`; a note from a fill through `core/wiki/effect_notes.py` `noted`.
- A subject reads repositories and facts, never raw sections.
- A value the build holds is read, not typed; a table must stand with its notes page emptied.

**The shape every subject takes** (`.claude/context/decisions/subject-pipeline.md`; the model is `subjects/world_2/arcade/arcade.py`):
- Tables declared, one line each: `Table(<View or repository>, row=<RowModel>, key=...)`; no string method names, no wrapper methods.
- Row models at the top of the subject's file, typed (no `Any`, no plain `str` for an item: `ItemId`; `Amount`, `Chance`, `Unit`, `LevelCurve`); built from their View row with `model_validate(..., from_attributes=True)`.
- Joins, grouping, totals and game maths live in Views (`repos/<place>/<subject>_page_views.py`), the View's row model beside it.
- No validation in a subject: no `needs`, `FactMissing`, `raise`, raw `load(...)` of an override, casts or regex over game text. A requirement is declared and becomes a problem on the version.
- `tests/test_subject_shape.py` checks every subject for this; its exception list (subjects not yet rebuilt) only shrinks.
