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
- A rule on each row of another repository is declared, never built by hand: one `Rule` with a `Mode` (`repos/_core/rule_declaration.py`, `new-repo --rule ... --over ...`): `PRICED` (a formula), `STEPPED` (a save slot at a step), `SUMMED` (a cost to max), `AT` (at a level the row holds) or `TESTED` (at each level the code tests on its own), joined to its thing as one column by a `Combined`'s `Join(..., into=)`. Every term comes from the build and the fresh-account profile; no bound of the bot's (a page's range is the subject's `Sampled`). `health` counts a `build()` that runs a rule by hand.
- An override is a file named in `repos/_core/overrides/loader.py` `FOLDER_OF`; it names what it controls, its evidence, and carries a check that refuses when a build contradicts it.
- Game data only: no wikitext, links or wiki imports in this layer.
- A repository never reaches for the bundle; a model never reaches for a repository.
