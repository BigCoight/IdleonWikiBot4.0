# Task A81 — A test that survives its own project

The maintainer, 2026-09-04: *"repos can change so tests should be able to handle
that"*.

`test_export_differences` has gone red four times this year, and **not once
because the export was wrong.** Every time, it was because this project did the
thing it exists to do.

**Everything below was measured 2026-09-04. Re-take it.**

## What the file costs

`overrides/names/export_differences.toml` — 672 lines, **185 entries** (94
`changed`, 91 `gone`), each a hand-written reason.

Nine commits have touched it. **Six of them are Task A68**, whose whole job was
consolidating repositories. A seventh is Task A70's, and is why `main` is red now.

Of the 185 reasons, **52 are not facts about the export at all** — they are
cross-references: *"As `X`"* (19), *"`X`, as `X`"* (11), *"The same row as `X`"*
(7). One fact, restated per field because the file has one row per field.

## The failure mode, exactly

**Naming an unnamed column costs two red complaints and neither is a problem.**
Task A70 named three: `x5 → tournamentPower`, `x6 → upgradeCost`,
`x7 → tournamentPowerPlus`. The test now says:

```
gone     CompanionRepo.x5   differs from the fork and is not declared
changed  CompanionRepo.x5   is declared and no longer differs; delete the entry
```

The same rename, twice, in opposite directions. **Naming an unnamed column is
decision 22 — it is the project's main activity — and this test charges it a
tax.**

`ts_values` has a rename detector and it paired `x4 → recycleCrystals` correctly.
It could not pair the other three because the fork's export is from **a different
build of the game** (its newest file is 2026-08-27), so the values themselves
have moved. The fork is not a fixed reference and never will be.

## The second failure mode: misalignment reported as disagreement

`GemShopRepo`, joined `key=key`: **ours has 109 rows, theirs has 125.**

```
section  differs in 125 of 125     cost          121 of 125
         maxPurchases 102 of 125   costIncrement  54 of 125
```

`section` disagreeing on *every* row is not 125 findings, it is **one**: the rows
are not lining up. Our own data is coherent — 109 rows, 58 distinct costs, 16
sections, no empty `cost` or `maxPurchases`. A test that cannot tell *the rows
do not pair* from *the values disagree* will keep producing four alarming
numbers where the honest output is one sentence.

## What to build

**A test that fails on a difference nobody has explained, and not on this
project renaming its own fields.** Those are separable and today they are not
separated.

The shape is the worker's to propose. Things worth weighing:

- **A rename should carry its entry across.** The reason did not change when the
  name did. `ts_values` already finds renames; a declaration keyed on a name
  cannot survive one.
- **A field this project names for the first time is a class, not an entry.**
  The fork left it unnamed; we named it. That is the same sentence 91 times and
  it will be said again next patch.
- **Misalignment is one complaint.** When the join drops 16 of 125 rows, say
  that, once, instead of every field it makes look wrong.
- **A stale entry may not simply become a warning.** The file's header is right
  that *"a stale reason reads exactly like a live one"*, and that argument has
  to be answered rather than dropped.

## What must not happen

**The guard must not get weaker.** It exists because `BuildingRepo.bonus` was an
empty string in all 27 rows *"for exactly as long as nobody looked"* — no
compiler and no test on either side catches that. A field that keeps its name
and changes what it holds must still stop the suite, and an undeclared
substantive difference must still be a failure.

The measure of success is not that the test passes. It is that **the next task
that renames a field does not have to touch this file at all**, while a field
that quietly changes meaning still goes red.

## Acceptance

- **`main` goes green without writing a prose reason for Task A70's renames.**
  Those three are the worked example: the test should absorb them.
- **A test that renaming a field, with its values intact, does not go red** —
  written against a fixture, so it keeps holding.
- **A test that a field whose values change under the same name still goes red.**
  This is the one the guard exists for and it must be shown intact.
- **`GemShopRepo`'s misalignment reports as misalignment**, with the row counts,
  rather than as four field disagreements.
- **The 52 cross-reference entries** are either justified as they are or
  collapsed; say which and why.
- **`costIncrement` is 0 in 68 of our 109 rows** — say whether that is correct
  or a read failing quietly. It is not this task's to fix, but it is this task's
  to answer, because the test currently buries it.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`tests/test_export_differences.py` is the guard; `core/tools/port/ts_values.py`
holds the rename detector, the `Verdict` buckets and the two documented ways of
getting value-matching wrong; `core/tools/port/declared_differences.py` loads the
file; `reports/typescript-against-3.0.md` carries the stamp naming which two
trees were compared.
