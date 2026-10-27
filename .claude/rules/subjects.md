---
paths:
  - "idleonwikibot/subjects/**"
  - "idleonwikibot/core/wiki/subject*.py"
  - "wiki/Module_*.lua"
---

# Subjects: one wiki page's data

**Seam:** `Subject` and `Table` (`core/wiki/subject.py`) with `columns.py`; the page's look is `Module:<Subject>` built on `Module:GameTable` (`T.draw`, `T.subject`), written once by `wiki-module` and then the wiki's. `data.json` holds data only.

**Before writing a helper:** search `docs/library.md` (every shared function by need). A copy of one fails `tests/test_banned_patterns.py`, `tests/test_identical_functions.py` or `tests/test_package_habits.py`, each naming the helper to use.

**Check:** `test_constants_guard` (no new typed game value outside `overrides/tables/constants.toml`), the subject's own test in `tests/`, and `wiki-data` for the page.

- New subject: `python -m idleonwikibot new-subject`; walkthrough in `docs/adding-a-wiki-table.md`.
- Game text through `spaced` or `GameText`; numbers through `core/wiki/numbers.py` `figure`; lists of names through `core/wiki/words.py` `listed`; a note from a fill through `core/wiki/effect_notes.py` `noted`.
- A subject reads repositories and facts, never raw sections.
- A value the build holds is read, not typed; a table must stand with its notes page emptied.
