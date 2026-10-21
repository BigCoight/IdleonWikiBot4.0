# Task W72 — Facts that hold across builds, and tests of invariants, not of one build's values

**Model:** Opus · **Size:** L · **Touches:** `facts/` and the shapes (`facts/shapes/`), `core/extract/code_literals.py`, `core/logic/run_rule.py` (bindings), `facts-history`, `tests/` (the build-pinned tests), the guide and `docs/adding-a-data-type.md`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports. Facts, shapes and the rule evaluator are the Master Architect's core: agree each change with it (its session, or `.claude/context/for-the-architect-update-speed.md`) before building.

## What the maintainer asked (2026-10-21)

> Why are we testing something that changes every patch ... These facts need to be robust across versions, the reasons they break investigated and how to make them reliable across versions. Tests should not just be made to pass and change with the code every version.

## What there is

- **Tests pinned to one build**: 166 test files name build 1.22 and 73 tests are `test_build_122_...`, against 18 files for 1.23. Many assert one build's exact values (row counts, a price, a list). Every update breaks them, a worker edits the expected values, and every merge re-extracts 1.22 just so they can run. They prove nothing the next build needs.
- **Facts breaking between builds**: W64's record of 1.23 (`.claude/context/decisions/fact-breaks-build-1-23.md`): a shape names the code exactly, so any added term refuses; the worst breaks are silent (an `Each` piece dropped an arm; three repositories built nothing); subjects asserted facts; new save reads unbound (three repositories broke on 1.23 for that alone). `facts-history` already runs every fact on every archived build.

## What it builds

1. **Why facts break, measured**: run `facts-history` over every archived build and classify every refusal and every silent change by cause (a literal became an expression; an index gained a term; a list gained an arm; a function renamed; a rule removed; a new save read). Report the count per cause and per fact.
2. **Facts that survive the common causes**, in the shapes, not per fact:
   - a hole that takes a bounded expression where a literal was (`round(9 + owned)` where `9` stood);
   - completeness on `Each`: the count of arms declared (from the data, or the highest index plus one), so a missing arm refuses instead of vanishing;
   - unknown save reads and engine calls bound to a new account's value by default, listed, not refused;
   - `retired_in` for a rule the game removed, so "removed" is not "broken";
   - a fact that still cannot read a build says why, in words, on `update-checklist`.
   Success: re-run `facts-history`; the share of builds each fact reads goes up, and no fact changes value silently.
3. **Tests of invariants, not of one build's values**:
   - for every fact and repository, on **every archived build** (through `facts-history` and the export): it reads, it is not empty, its rows satisfy the rules of their kind (costs rise with level, chances within 0 to 1, every id names a row that exists, counts match the game table they come from, two independent sources agree where the bot has two);
   - exact values only in small saved fixtures cut from one build, kept with the test, never read from the live build folder;
   - the 73 `test_build_122_...` tests and the other build-pinned tests converted to those, or deleted where they only restate a build's data. No test names a build number.
4. **No re-extraction after a merge**: once no test reads a build folder by number, a merge needs no facts run; the guide and the merge steps say so.

## How it runs

1. **Read-only, a stop**: the `facts-history` classification; the list of build-pinned tests with what each checks (invariant, fixture, or a build's values); the plan, agreed with the Master Architect for the shape and evaluator changes.
2. **Shapes and bindings**, with `facts-history` re-run as the measure.
3. **Tests converted** in batches, the suite's touched files passing on every archived build.

## Failing on main (added 2026-10-21)

- `tests/test_coral_rules.py::test_build_122_draws_the_reef_from_the_game` fails since the Singularity split (KeyError `cost` on 1.22's Coral Kid rows): a test pinned to one build's values; replace it with an invariant.
- `tests/test_arcade_rotations.py::test_1_22_has_no_history_of_a_later_build` needs the `arcade_bonus_rule` fact on 1.22, extracted before it existed: pinned to one build.
- Clamworks is held on 1.23: the `clamworks_class_exp` fact fails on 1.23's code (`DNSM.h.AlchVials.h["7classexp"]` where the shape expects `OptionsListAccount[464]`), and fill 0:1 reads `MenagerieStuff("ScurgeEXPgain")`, which the Menagerie rules fact lacks. Both reported by W78's refusal checks.
- Shapes that match only the newest code (measured by W79): `clamworks_names` requires 1.23's `9*_GenINFO[$page]` where 1.22 indexes `[0|this._DRI]`; `coral_rules`' cost piece matches nothing on 1.22. Audit every code fact over every archived build for the same.
- Twelve more failed on `main` before W75 and still do: `test_docs`, `test_ts_export`, `test_overrides_store` (`wiki_bonus_tabs` declared with no file, `not_data` undeclared), `test_wiki_titles`, `test_app_docs`, `test_app_progress`, `test_app_crossref`, `test_item_routes`, `test_task_tables`, `test_wiki_data_pages`, `test_derivation_is_a_pure_function`. Each is fixed or turned into an invariant here.

## Acceptance

Every fact's break causes classified; the shape changes in place and measured by `facts-history`; no test names a build number or asserts a live build's values; a merge needs no facts re-run. **CHECK, DON'T RECALL.**
