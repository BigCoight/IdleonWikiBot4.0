# Task W128 — Every repository keeps only the rows the game reaches

**Model:** Opus · **Effort:** `high` · **Size:** L · **Depends on:** Task 11
merged (its handler export lists each handler's `Section[column]` reads) ·
**Touches:** `repos/`, `core/extract/` (code facts), `overrides/`, `tests/`

## What and why

The maintainer, 2026-10-03: `Module:Breeding/data.json` lists a territory
called `BRuh` that the game never shows. Junk rows like it are to be left out
of generated data. The rule for which rows count comes from the code that
shows each row, and it applies to **every repository, not only this one**.

The example, measured on 1.22. `TerritoryInfo` has 29 rows, and
`BreedingTerritoryFightRepo` exports 27 of them, `BRuh` included:

- **The territory screen reaches places `0 … maxTerritoryScroll − 1`.**
  `maxTerritoryScroll = min(20 + Summon[3][2], TerritoryInfo.length − 3)`, so
  at most 26 places.
- **Each place goes through `TerritoryID`:**
  `round(i + floor((i + 86.1) / 100))`. Places 0–13 are rows 0–13; places
  14–25 are rows 15–26. Row 14 is never a territory.
- **Row 14 (`BRuh`, `PetFightBGz.png`, three `shovelR`) is the Pet Arena's
  fight.** The arena button sets `_GenINFO[10] = 14.5`, and `TerritoryID`
  returns 14 for 14.5. The arena copies row 14 fresh each run and scales its
  enemies by the round (`_GenINFO[66]`).
- **Rows 27–28 (`Filler_Filler`) are beyond `length − 3`.** No code reaches
  them.
- **Enemy slots whose id starts with `Mob`** (`Mob4`, `Mob5`) are skipped by
  every reader (`0 != id.indexOf("Mob")`).

The `cooking_spices` code fact already reads `TerritoryID`'s `offset` and
`per`; `CookingSpiceRepo` uses it.

36 sections on 1.22 contain the word `Filler`, so the BRuh pattern is not
unique. A table can also be read through a remap, a loop bound short of its
length, a fixed list of indices, or a skip condition.

## What to build

1. **An inventory, per repository.** For each repository, find how the game
   reaches the rows of its sections, from Task 11's handler export and the rule
   corpus: loop bounds, index remaps, fixed indices, skip conditions. Classify
   each repository as **every row reached**, **a subset by a rule** (name the
   rule and the code), or **not settled**. Write the table to
   `.claude/context/state/reached-rows.md`, with counts.
2. **Repositories keep the reached rows.** Where a subset is settled, the
   repository builds only those rows. The rule is read from the code as a code
   fact (as `cooking_spices` does), never from a hand list of indices, so that a
   new build's rows follow the game. **Nothing vanishes silently.** Every
   repository that leaves rows out records them, with the reason, in the
   export's list of unreached rows; the shape is the question round's to
   settle.
3. **The Pet Arena's fight gets its own repository**, built from row 14 as the
   arena loads it: the enemies and their base health, and the per-round scaling
   if a code fact can carry it. The maintainer approved this, 2026-10-03.
4. **The wiki's JSON follows.** Re-export 1.22 and report each
   `generated/exported/1.22/wiki/*.json` that changes, and how. The wiki side
   (`core/wiki/subjects/`) is the wiki agent's. If a subject needs a change
   beyond reading the repository, write it into the state file for the wiki
   agent and leave the file alone.

## Questions for the round

- **How unreached rows are recorded:** a list beside each repository's export,
  one report across all repositories, or both? Show each on `TerritoryInfo`.
- **A bound that depends on the save** (`20 + Summon[3][2]`): the table's own
  limit (`length − 3`) is the bound, and the player's progress is not. Confirm
  this against one other such table.
- **Repositories keyed by row index:** does dropping a row renumber them? It
  must not. Show what the keys become.

## Already decided

- Repositories first; the wiki reads repositories.
- The bot publishes what the game says. A row the game never shows is not
  game data for the wiki, but it stays visible in the bot's own record.
- Code facts come from extraction; after a change to `core/extract/`,
  regenerate facts before judging the export.

## Acceptance

- The inventory covers every repository with counts per class.
- `BreedingTerritoryFightRepo` on 1.22 exports 26 territories, without `BRuh`
  or `Filler_Filler`. Its rule is read from code facts, and a test covers it.
- `PetArenaFightRepo`, or a name under Task 8's naming rule, exports row 14.
- Every repository that drops rows lists them with a reason. The 1.22 export
  is compared before and after: every row that disappears is accounted for.
- `Breeding-data.json` regenerated without `BRuh`. The other wiki JSON
  changes are listed.
- Tests, `ruff`, `mypy --strict` on what you touch; `format: true` measured.
