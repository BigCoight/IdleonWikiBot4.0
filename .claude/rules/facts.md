---
paths:
  - "idleonwikibot/facts/**"
  - "idleonwikibot/core/extract/**"
  - "idleonwikibot/core/logic/**"
---

# Facts: values the game holds in code

**Seam:** a shape (`facts/shapes/`) declares where a value sits in the game's code; a hand reader exists only where no shape fits, and builds its record through `core/extract/code_literals.py` and `core/extract/nodes.py` (`text`, `own_text`, `field`, `operator`, `call_arguments`, `unwrapped`, `walk`). A rule is a rules fact (`rules_fact`): the reader records what each branch reads by kind and the branches it calls (`rule_calls`), and a term a page sets is declared as a page input; it runs against its build through `core/logic/rule_environment.py`, never with a regex over code.

**Before writing a helper:** search `docs/library.md` (every shared function by need). A copy of one fails `tests/test_banned_patterns.py`, `tests/test_identical_functions.py` or `tests/test_package_habits.py`, each naming the helper to use.

**Check:** `facts-history` (about an hour) before `test_fact_invariants` passes after a change to `facts/`, `models/`, `core/extract` or `core/logic`.

- New fact: `python -m idleonwikibot new-fact`; the record is typed, and a missing anchor raises `FactNotFound`, never a guess.
- A code rewrite in a new build is a new shape in front of the old one (`Variants`), so a fact keeps reading every archived build.
- A node helper that is missing is added to `nodes.py` with a test, not written again in the reader.
- Text a reader returns goes through `GameText` or `spaced`; numbers through `core/wiki/numbers.py`.
