---
task: map-of-shared-helpers
bump: minor
format: false
renderer: false
---
- New command `library` writes `docs/library.md`: the shared functions and classes of the package grouped by the need they answer (game text, numbers, places, pictures, parse-tree nodes, rules, overrides, wiki tables, wiki reads and writes, tests), one line each with module and first docstring sentence (335 lines). A test regenerates it and fails when it differs.
- New guard tests, each failing with the helper to use: a banned-pattern table (`.replace("_", " ")`, `.10g` number formats, typed world names, the inline whole-or-float form, and the folded helpers `js_round`, the subjects' shared readers and `every_node`), no two functions with one body, no new import of another module's private name, no import upward between models, repositories/facts and subjects, no dead function, no `._call(` outside the wiki client, no `print()` in library code, no broad `except`. Today's cases sit in exception lists that only shrink: 109 `.replace("_", " ")` in 85 files, 241 private-name imports in 75 files, 6 upward imports, 45 `._call(` in 16 files, 28 `print()` in 10 files, 17 broad `except` in 14 files.
- Removed five functions nothing reached: `newest_bridge`, `_container_reads`, `Corpus.sections_of_length`, `VersionTable.sha_of`, `_despace`.
- Measured in a worktree without `generated/`: the new tests and `test_cli.py`, `test_docs.py`, `test_file_sizes.py` ran; `test_cli.py::test_a_written_proposal_is_marked_and_warned_about` fails the same way on `main` (no generated data). Each guard was shown to fail on a planted copy.
