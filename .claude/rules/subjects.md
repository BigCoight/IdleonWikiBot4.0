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

**The shape every subject takes** is [`context/decisions/subject-pipeline.md`](../context/decisions/subject-pipeline.md), the rules as they stand: a subject is declarations over repositories (`Table`, `Keyed`, `Values`, `Sampled`, `Join`), a `Shown` row only for a display column, and nothing else. Its table of patterns a subject never holds is what the shape check fails on, each naming where the work belongs.
- `tests/test_subject_shape.py` checks every subject for this, `hand code` (every statement inside a function other than a `Shown` row's `of`) among it; its exception list (subjects not yet rebuilt) only shrinks. A subject on the list is rebuilt or left as it is; new work in it goes into a repository, never into its functions.
