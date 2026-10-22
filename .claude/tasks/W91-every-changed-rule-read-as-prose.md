# Task W91 — Every changed rule read as prose on the changelog

**Model:** Opus · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-22, on the 1.23b → 1.24 changelog: "try teach all rules". 5 of its 33 changed rules say "the change could not be isolated to a term, so the rule is shown whole" (`NOT_ISOLATED`, `core/diff/logic.py`). The changelog only words one term added, removed, retuned or moved in a formula.

## The five on 1.24 (`reports/changelog/1.24/changelog/logic/`)

| Rule | Shape of the change |
| --- | --- |
| JellyOperation `FeverBonus` | a branch inserted into an if/elif chain, the later branches shifted |
| MenagerieStuff `NightmarinerBon` | one expression split into `t == 0` / else branches with different constants |
| ResearchStuff `Grid_PTSearned` | several terms changed inside one nested `floor(...)` |
| ResearchStuff `ResearchEXPmulti` | a long product gaining one factor and changing another |
| Summoning `VaultUpgMaxLV` | part of the rule moved into a new function, `VaultUpgMaxLV_most`, which it now calls |

## The work

Every changed rule gets prose; the whole-rule fallback stays only for a change no reading explains, and the run counts those. At least: a branch added, removed or retuned in an if/elif chain (named by its condition); a rule split into branches; several term edits in one rule, each listed; part of a rule moved into a new or existing function. Ask first whether to diff the deciphered rules structurally (by expression tree) rather than by token runs, shown on these five, before building.

Check every archived pair, not just 1.24: count the `NOT_ISOLATED` rules per pair before and after (`changelog <old> <new> --no-markdown`, or the logic diff directly) and report the table. Run the work from main; 1.24 needs the update branch's code until it merges, so measure 1.24 from `wt-update-1.24` read-only, or after the merge.

## A retuned constant says what it does

The maintainer, on `ExpMulti`: "Retuned a constant, 20 becomes 0.2" hides a large nerf. The term is `* (1 + 20 * Breeding("PetArenaCrucBonus", "0", 15, 0))`, and `PetArenaCrucBonus` is `1` once the crucible arena passes that bonus's round, else `0`. On 1.23b it multiplied class EXP by 21; on 1.24 by 1.2, which is what the game's text has always said ("1.20X CLASS EXP", crucible bonus at round 250, `BreedingArenaBonusRepo`).

- A changed constant is read in its term: name the factor before and after (here ×21 → ×1.2), and say whether it is a buff or a nerf.
- Where the term's source has game text (a bonus row, a description), quote it and say whether the code now matches it.
- Where the factor depends on an unbounded input, say the rate before and after instead.

## Acceptance

The five above read as prose; the fallback count falls across every archived pair; tests in `tests/test_diffs.py` cover each new shape with invariants, not build values. **CHECK, DON'T RECALL.**
