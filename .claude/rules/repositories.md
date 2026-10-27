---
paths:
  - "idleonwikibot/repos/**"
  - "idleonwikibot/models/**"
  - "idleonwikibot/overrides/**"
---

# Repositories and models: one section, typed

**Seam:** a model is one row's type (`models/`, fields snake_case, aliases generated); a repository reads one section into models (`repos/`), reading by name (`section_index`) and never by a typed position. Game text fields are `GameText`; the spaced form is `spaced` in `models/_core/types.py`.

**Before writing a helper:** search `docs/library.md` (every shared function by need). A copy of one fails `tests/test_banned_patterns.py`, `tests/test_identical_functions.py` or `tests/test_package_habits.py`, each naming the helper to use.

**Check:** `export` in strict mode on the newest build, and the repository's test with a row fixture; a repository records a `version.problem(...)` rather than losing the other rows.

- New repository: `python -m idleonwikibot new-repo`; walkthrough in `docs/adding-a-data-type.md`.
- An override is a file named in `repos/_core/overrides/loader.py` `FOLDER_OF`; it names what it controls, its evidence, and carries a check that refuses when a build contradicts it.
- Game data only: no wikitext, links or wiki imports in this layer.
- A repository never reaches for the bundle; a model never reaches for a repository.
