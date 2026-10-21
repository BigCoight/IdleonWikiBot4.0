# Facts that hold across builds, and tests of invariants

Agreed with the maintainer on 2026-10-21, on the survey below. The maintainer waived the architect's review of the shape and evaluator changes ("just do it").

## Survey (facts-history over 54 archived builds, 263 facts)

| Refusals | Cause | Builds | Facts |
| --- | --- | --- | --- |
| before the first read | anchor not in the build (the system did not exist) | 1,464 | 44 |
| before the first read | piece text no longer matches | 689 | 16 |
| before the first read | match count changed | 205 | 5 |
| before the first read | hole met an expression | 18 | 1 |
| before the first read | other | 147 | 7 |
| after a read | piece text no longer matches | 13 | 3 (`lab_rotation`, `marble_drops`, `clamworks_class_exp`) |
| after a read | other | 8 | 1 (`anvil_recipe_unlocks`) |

Against the histories of 2026-10-14, four facts repaired for 1.23 by replacing their shape refuse builds they read before: `clamworks_names` 53, `research_grid_fills` 33, `coral_rules` 22, `tiny_cog_roll` 1; each loses 1.22.

| Value changes | Count | Facts |
| --- | --- | --- |
| minified local names only | 207 | 40 |
| byte positions only | 153 | 4 |
| a list gained or lost entries | 124 | 29 |
| text or expression | 112 | 54 |
| numbers | 16 | 9 |

Build-pinned tests: 1,071 test functions in 230 files; 687 assert literal values (source scan).

## Decisions

1. **History compares a canonical form.** `facts-history` drops position fields and renames minified locals in order of appearance before comparing two builds' records. Records and exported data are unchanged. Reason: 360 of 612 recorded changes were renames or offsets, hiding the real ones; changing the records would change the export's shape and every reader.
2. **A fact keeps every build it read.** A hole may take a literal or a bounded expression around it (a limit `9` that becomes `round(9 + MenagerieStuff("UnlockOwned", 21, 0))`). A structural change (Coral Kid's six arms becoming twelve) is a further shape on the same fact, tried newest first. A test fails when a fact reads fewer archived builds than its stored history holds.
3. **Test data.** Fact invariants run over every build's stored value in `generated/facts/history`; a test fails naming the fact when its declaration has changed since the history was written. Repository and subject invariants run on the newest extracted build, never named. Exact values live in small fixtures under `tests/fixtures/`, cut from one build and kept with the test. A merge needs no facts run.
4. **Unbound save reads** were settled before this task (a new account's value, `core/logic/new_account.py`); nothing more is built here.
5. **Value tests read cut fixtures.** A command cuts, from one build, only the sections and facts a test module reads into `tests/fixtures/`, and the module reads that cut instead of a build folder; no test names a build. Re-cutting is a deliberate command. Tests that only restate a build's data are then turned into invariants or deleted, in batches. Chosen over hand rewrites (many sessions, exact-value regressions lost) and over invariants only.
6. **A label as made-up data is allowed.** A test may use a label such as "1.22" in a temporary archive; it may not read a real build by number. A scan of `tests/` fails on a real read named by number.
