# The labelling screen: measurements

Measured 2026-10-06 on `task-23-labelling-screen`, against `main` at 3686b1de,
on 1.22 (bundle 49a106e5ea60).

## What there is to label

| | 1.22 |
|---|---:|
| Sections no repository reads | 121 |
| of them rows of values | 40 (the screen lists 48 row-shaped, counting the `LANG` and empty `fillerzz4` tables it also shows) |
| of them new since 1.21 | 0 |
| Repositories | 424, 425 with the one labelled here |
| with exactly the generated `build()` (one section, one loop, `from_row`, `add`) | 46 |
| one section, `from_row`, hand-written `build()` | 34 |
| several sections, `from_row` | 19 |
| Keyed repositories in the export | 376: 204 keyed by names, 172 by numbers |

A small-integer column matches every number-keyed repository at 100%:
`EvolvingBundles[0]` against `TalentRepo`, `TalentDetailRepo`,
`ResearchGridBonusRepo`. Name-keyed matches in unread sections: `TournyRewards`
columns 0-2 (5, 4 and 4 of 4-5 values `SpecificItemRepo` keys), `StartingHat[0]`
(4 of 4).

## The handler record

`exported/<label>/logic/_handlers.json` is written for 0 of the 3 exported
builds. `logic --version 1.22 --markdown` writes it in 7 min 22 s: 462 handlers,
1,486 distinct `Section[...]` reads, 481 of them ending in a computed `[*]`.
Every column of `EvolvingBundles` is named by at least one handler.

## Acceptance

**A new 1.22 section, end to end in the screen.** `EvolvingBundles` (18 rows x 6)
labelled `GemShopEvolvingBundleRepo` in the app over `main`'s sections: names and
evidence typed, each type applied by its button (none before; the first preview
refused all six columns for want of a type), columns 0-2 `asked`, keyed on
`code`. Save wrote the model, repository, test and change fragment and its check
passed: ruff, mypy (3 files), the test (1 passed), `export --only` (18 rows keyed
`bin_a`..`bin_r`); no wiki subject reads it.

**An existing repository, reopened and renamed.** `DivinityStyleRepo` (hand-written
`build()`, shown read-only) column 1 `desc` -> `description`. Save rewrote one
field line of the model, wrote `[fields.DivinityStyleRepo] desc = "description"`
into `renamed.toml` and moved the `bonus_fields.toml` path; its check's mypy
named the one reader, `core/wiki/subjects/divinity.py:71`, which was then edited
by hand. After it:

- `repo/` and `list/` `DivinityStyleRepo.json`: equal, as parsed, to the old
  export with the key `desc` renamed; 8 rows.
- TypeScript: the model's and the data's only change is the key.
- `Module:Divinity/data.json` as built by the subject: byte-identical.

## The export, old code against new

`export --version 1.22` from the same sections, `main`'s code and the branch's:
422 -> 423 repositories, 1,854 -> 1,858 files, 92 problems both, the same 92.
Differences: `GemShopEvolvingBundleRepo` (repo, list, TypeScript data and model,
and its `sources.json` entry) and `DivinityStyleRepo`'s four files (the rename).
`column(refers=)` and `never_shown` change nothing exported: no repository
declares either yet.

## Tests

The touched tests -- 33 files -- on a copy of the branch with `main`'s sections
for 1.22, 1.20a and 1.20d: 610 passed, 2 skipped, 2 failed. Both failures fail on
`main` as well (`test_item_routes`: `AlchemyLevelUpGiftFacts` has no route
verdict; `test_ts_export`: `LevelCurve.x1`, `.x2`). `mypy` over the changed files
is clean with imports followed silently; following imports reports the 4 errors
`main` has in `core/wiki/item_page.py` and `core/cli/wiki_item_migrate.py`.
