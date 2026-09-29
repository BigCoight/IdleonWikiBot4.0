# Task W14 — Create the Jelly Operation page from game data

**Model:** Opus · **Size:** M · **Touches:** `core/wiki/subjects/`, `wiki/`, a new article

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What the maintainer asked, as given

> Create new page for the Jelly Operator game. Include tables for Jelly Operator
> upgrades, and a separate table for all of the opponent HPs and bonuses for
> beating them. Also create a third table with info on each cell type, and
> their stats, along with level EXP scaling information and anything else that
> Claude deems useful to include as information. In the table of Jelly Operator
> upgrades, display per level value increases, and in special cases, individual
> sub tables that explain each tier of unlock within specific upgrades such as
> Feverizer upgrade.

## What there is, measured 2026-09-29

- No page exists under `Jelly Operator` or `Jelly Operation`. The game calls it
  **Jelly Operation**: a cell battler saved under `save.Research`, added in
  1.22.
- `JellyUpgradeRepo` (Task 1) reads `JellyUPG`: 40 upgrades, ordered by
  `Research[44]`, with the level cap, cost growth, bonus per level and
  description.
- The `JellyOperation` rules are deciphered (40 rules). The opponents, the
  cell types, their stats and the EXP scaling are not yet in a repository that
  this task has checked.

## What to build

1. **The page**, a new article, with:
   - the upgrades: per-level increase and cost; and for an upgrade with unlock
     tiers, such as Feverizer, a sub-table of each tier;
   - the opponents: HP and the bonus for beating each;
   - the cell types: stats, and level EXP scaling;
   - anything else the game's Jelly code holds that a player uses.
2. **Data**: one subject module per data page, and game data only through
   repositories. What no repository holds goes to the Master Architect, unless
   the maintainer gives this task W6's allowance to build it (question 3). Say
   which, per table.
3. The page links from where Research's other systems are listed.

## Open questions

1. **The title**: `Jelly Operation`, the game's name, or `Jelly Operator` as
   asked? A redirect can carry the other.
2. **Which upgrades get tier sub-tables**, beyond Feverizer, found in the code.
3. **Missing repositories** (opponents, cells, EXP scaling): sent to the Master
   Architect, or built here as W6 was allowed to?

## Acceptance

- Every value is from the game on 1.22, with a test per table.
- Numbers through `{{Numdisplay}}`, chances through `{{Chancedisplay}}`.
- The page is shown on the sandbox first and created with the maintainer's go.
