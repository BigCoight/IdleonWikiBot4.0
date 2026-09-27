# Task A71 — Where a thing comes from, and what it is for

`SourceRepo`, `UsesRepo` and `DetDropsRepo` exist and are thin. **732 of 2,461
items have no source of any kind, and 1,853 are used by nothing we record.**
The information is in the export already, spread across repositories nothing
joins.

The maintainer, 2026-09-02: *"a comprehensive used in / source repo and detdrop
repo based on drop tables, quests, and random tidbits of code."*

**Everything below was measured on the 1.20d export, 2026-09-02. Re-take it.**

## What the three hold now

| | rows | entries | |
| --- | ---: | ---: | --- |
| `SourceRepo` | 1,684 | 2,771 | typed, 10 kinds |
| `DetDropsRepo` | 826 | 5,835 | untyped — `{source, chance, quantity}` |
| `UsesRepo` | 608 | 1,625 | untyped |

`SourceRepo`'s ten kinds, which is the vocabulary to extend rather than replace:

```
Drop 1043 · Quest 596 · Recipe 412 · Custom 305 · Vendor 149
GemShop 125 · PostOffice 88 · SkullShop 20 · FlurboShop 19 · AnvilProduce 14
```

**`Custom` is the hand-written 305** — `overrides/tables/custom_sources.toml`,
49 entries, which already replaced *"405 lines of Python, 43 `addToSource` calls
covering 299 items"* from 3.0. That file is where a tidbit of code goes when the
game connects nothing.

## The gap, in numbers

| | |
| --- | ---: |
| items with **no source at all** | **732** |
| of those, obvious placeholders (`FILLER`, `DONTFILL`) | 59 |
| **genuinely unaccounted** | **673** |
| items with **no recorded use** | **1,853** of 2,461 |

## Where the answers are hiding

**46 of 168 repositories reference an item id.** Twenty-one of them reference
items that no source and no use records:

```
AssetRepo 634 · SlabItemSortRepo 438 · ItemSetRepo 182 · RandoListRepo 86
KeychainBonusRepo 21 · FishPoolRepo 13 · EnemyRepo 8 · EnemyTableRepo 8
SubTableRepo 6 · StorageOrderRepo 5 · WeeklyShopRepo 5 · ...
```

**And this is the trap, not the answer.** `AssetRepo` referencing 634 items means
those items **have a picture**. `SlabItemSortRepo`'s 438 means they are **in the
slab**. Neither is where a player gets anything. `FishPoolRepo`, `WeeklyShopRepo`
and `KeychainBonusRepo` are plausibly real. **A reference is not a source, and
sorting the two is the task** — the same shape as decision 24, where a
coincidence of size has twice been mistaken for evidence.

## What to build

**Phase 1 — decide what each of the 46 is.** For every repository that
references an item: does it **source** it, **use** it, or merely **mention** it?
A table, with the answer and one line of reason each. **The mentions are as much
the deliverable as the sources** — they are what stops the next person mining
`AssetRepo` for drops.

**Phase 1b — search the code, which is where the unconventional ones are.**
The maintainer, 2026-09-02: *"I want the repo to search through the code for non
conventional sources or uses."* The exports are tables; the bundle grants items
in code that no table describes. Measured on 1.20d:

| call | calls | literal | known items | **new to `SourceRepo`** |
| --- | ---: | ---: | ---: | ---: |
| `_customBlock_DropSomething` | 328 | 250 | 113 | **54** |
| `addNewItem` | 36 | 36 | 36 | **16** |
| `_customBlock_givReward` | 24 | 23 | 23 | **0** |

**Seventy items from two patterns**, and `givReward` yielding nothing is worth
reporting too — a route that pays nothing is a route nobody need try again.

Three things in that table are traps rather than wins:

- **78 `DropSomething` calls have a computed first argument.** What they drop is
  decided at runtime. Do not guess: an item sourced from a call whose argument
  nobody resolved is invented. The logic renderer can read the expression; it
  cannot evaluate it, and decision 22 settles what to do when it cannot.
- **Nine literal arguments are prefixes, not items** — `Bone`, `Dust`, `CardsX`,
  `Soul`, `TalentPoint`, `RGshard`, `DungCredits`, `Tach`. The game appends a
  tier at runtime, so `Bone` means four items and expanding it blindly invents
  the ones that do not exist. Establish the suffix range from the item list, not
  from the call.
- **These calls are not the only shape.** Search for the shape, not the name:
  the three above were found by looking for anything that reads like giving,
  dropping or rewarding. Say what else you searched for and what it found,
  including the searches that found nothing.

**Phase 2 — mine the ones that are real**, into `SourceRepo`'s existing
vocabulary, adding a kind only where none fits and saying why.

**Phase 3 — type `DetDropsRepo` and `UsesRepo`.** Both carry bare dicts where
`SourceRepo` carries a kind. 5,835 and 1,625 entries with no type between them.

**Phase 4 — the residue goes where residue goes.** Items still unaccounted after
mining are a finding, not a failure. **Decision 22: an admitted gap beats an
invented source**, and 673 is a number worth publishing rather than burying.

## Already decided

Decisions 22, 24 and 94 stand. `custom_sources.toml` is the home for a source
the game does not connect — **hand-written data lives in `overrides/`, never in
Python**, which is what that file was made to end. **Do not reintroduce
`addToSource`.**

`SourceRepo`, `UsesRepo` and `DetDropsRepo` are read by the wiki export (Task A66)
and compared against the fork (Task A65). **A field added is a consumer change**
and is declared where 65 declares them.

## Acceptance

- **The code search is reported as a table** — every pattern tried, its call
  count, and how many items it added, **including the patterns that added none**.
- **No item is sourced from a computed argument nobody resolved**, and no prefix
  is expanded past the items that exist. State both counts.
- **All 46 repositories classified** — sources, uses, or mentions — with a line
  of reason each, and the mentions listed by name.
- **The 732 and the 1,853 re-measured after mining**, with the fall stated. A
  small fall honestly explained beats a large one nobody can check.
- **Every new source names the repository it was mined from**, so a wrong one can
  be traced to its route rather than argued about.
- **`DetDropsRepo` and `UsesRepo` entries carry a kind**, from the same
  vocabulary `SourceRepo` uses.
- **Nothing hand-written enters Python.** New tidbits go to
  `overrides/tables/custom_sources.toml`.
- **Items still unaccounted are reported with a count and a sample**, not padded.
- The export is regenerated; a data diff shows only the new fields and rows.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`repos/item/` for the three repositories; `overrides/tables/custom_sources.toml`
for the hand-written kind and its header's account of what it replaced;
`core/wiki/source.py` and `drops.py` for how the wiki export consumes them;
`export_differences.toml` for where a consumer-visible change is declared;
`context/decisions/identification.md` for decision 24 and the two times a
coincidence was read as evidence here.
