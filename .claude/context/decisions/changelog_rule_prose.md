# Changelog: every changed rule read as prose

The maintainer, 2026-10-22, on the 1.23b → 1.24 changelog: "try teach all rules".

## Measured before the work

Rules shown whole (`NOT_ISOLATED`) per pair with saved rules:

| Pair | Changed | Shown whole |
| --- | --- | --- |
| 1.20a → 1.20d | 26 | 2 |
| 1.20d → 1.21 | 9 | 2 |
| 1.21 → 1.22 | 50 | 11 |
| 1.22 → 1.23 | 87 | 32 |
| 1.23 → 1.23a | 18 | 0 |
| 1.23a → 1.23b | 1 | 0 |
| 1.23b → 1.24 | 33 | 5 |
| **total** | 224 | **52** |

`ResearchStuff.Grid_PTSearned` is shown whole on four of the seven pairs: a term
appended at the tail of a right-nested sum moves every closing bracket, and the
token matcher reports the brackets.

The five on 1.24, read from the code:

| Rule | What changed |
| --- | --- |
| `JellyOperation.FeverBonus` | `t == 1 or t == 2 or t == 3 → 100` became three branches; `t == 2` returns 300 |
| `MenagerieStuff.NightmarinerBon` | a new outer gate, `if MenagerieStuff("UnlockOwned", 13, 0) == 1 then … else 1`; the `t == 0` / else split was already there |
| `ResearchStuff.Grid_PTSearned` | one addend, `Summoning("EventShopOwned", 64, 0)` |
| `ResearchStuff.ResearchEXPmulti` | three edits: a factor `max(1, min(15, 1 + EtcBonus 108 / 100))` added; `(1 + KillroyBonuses 5 / 100)` became `max(1, KillroyBonuses 5)`; `0.15 * CompLV2(54)` became `0.5 *` |
| `Summoning.VaultUpgMaxLV` | nothing moved: the new rule `VaultUpgMaxLV_most` is added into `bon_u_value` and into the last branch, which is now rounded |

## Decisions

1. **Rules are diffed by expression tree first; the token route stays as the
   fallback.** Each side is parsed into statements (`if`/`elif`/`else` chains,
   `return`, assignments) and expressions (with nested inline conditionals).
   Sums and products are flattened, so bracket nesting does not matter, and
   their terms are matched by the game calls they name. A rule the parser
   cannot read takes the token route, and the run counts those.
   *Why:* every one of the five is structure the token matcher cannot see;
   none is a change without a reading.
2. **A rewrite stays whole.** A statement whose whole expression was replaced
   by an unrelated one (not a leaf retuned) is not read as a term change.
3. **An if/elif chain is compared case by case.** A condition joined with `or`
   is split into its cases; a case whose result changed is named by its
   condition (`t == 2`: 100 → 300). A case added or removed is named the same
   way.
4. **A retuned constant is read in its term.** A call whose rule returns only
   0 or 1 is a switch: `(1 + 20 * X)` reads as ×21 → ×1.2 when on. Any other
   input reads as a rate per unit. A larger result is a buff, except in a rule
   whose result is a cost, requirement or time (its name holds Cost, REQ,
   Time or ToNext, or it is listed in `overrides/names/rule_directions.toml`),
   where a smaller one is.
5. **Game text is the call's own annotation**, the `= text` the annotator
   writes. The Pet Arena crucible is added to `logic_ids.toml`: a resolver may
   name the call's first argument (`selector`) and an offset read from a named
   `RANDOlist` entry's length (`offset_list`), so
   `Breeding("PetArenaCrucBonus", "0", 15, 0)` reads "1.20X CLASS EXP". Where
   the text states a multiplier (`1.20X`), the reading says whether the code
   now matches it.
6. **A call to a rule new in the same patch is read beneath the edit**: the
   new rule's body, one line.
