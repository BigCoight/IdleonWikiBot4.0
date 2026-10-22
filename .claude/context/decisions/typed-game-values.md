# Typed game values read from the game

Decided by the maintainer, 2026-10-21.

- **Section indices**: repositories look the index up by name in `overrides/names/section_indexes/`. Each entry gains an `expect` check (row id, name or width) that refuses when a build contradicts it. Unnamed indices get entries first. Widths and counts are read from list lengths. Reason: the index lives in one place and a shifted index fails a check instead of publishing another table's values.
- **Guard**: a registry `overrides/constants.toml` (name, kind `game-claim` or `wiki-choice`, check). A test walks module-level numbers, ranges and id lists in `subjects/` and `repos/`; a constant passes only if read from the game or listed. Reason: matches the override rule; wiki choices need no game check.
- **Repositories**: this task may edit and add repositories (agreed with the Architect).
- **Cost copies** stay with the cost task; only the arcade `LEVELS` range is taken.
- **Decipher text-match tests**: one check function in `core/wiki/` run by `update-checklist`; the slow tests call the same function.
- **Order**: guard (with every offender registered), class A, index lookups, class B, override checks, checklist moves; one commit per piece.
