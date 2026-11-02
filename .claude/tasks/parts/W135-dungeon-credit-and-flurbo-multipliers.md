# Task W135 — Dungeon credit and flurbo multipliers as rules facts

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** M — two rules facts over `DungeonCalc`, run against the build, and the Random Events formula columns that show them.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer's answer on the Random Events boss drops. Each boss's drop is one credit or one flurbo (`RandomEventRewardRepo.currencies`, chance and quantity from `MonsterDrops`); the game multiplies the amount when the drop is picked up, so one can become millions. The page shows the chance and the quantity today and no formula.

## The work

1. `DungeonCalc("DungeonCredit_Bonus", 1)` and `DungeonCalc("DungeonCredit_Bonus2", 1)` as rules facts (`GameRule.at`, `core/logic/rule_environment.py`), not a regex over code. The pick-up code multiplies the dropped amount by the first for `DungCredits1` and by the second for `DungCredits2`, then rounds the fraction up with that chance.
2. The terms read from the game: Fractal Island bonus, cards 65 and 67, the dungeon traits, the dungeon level steps (`floor(level / 5)` credits, `floor(level / 10)` flurbos), the server multipliers `Dungeon_CredMulti` and `Dungeon_FlurboMulti`, passes used at once, `NONdummies[42]`, the voting bonus 14, and the gambit bonus 2 with party size (flurbos). Name each term as the game does; a term the repositories do not hold yet is asked on the developer list.
3. `Module:RandomEvents`: a formula beside each boss's credit and flurbo columns (`T.costs`-style calculator or the page's own formula display), with an input per term the player owns.

## Acceptance

Each term read from the game, none typed. The formula checked against the code by running it with the game's own values. Sandboxed with a change list before any live write; renders clean at 375 px and desktop. **CHECK, DON'T RECALL.**
