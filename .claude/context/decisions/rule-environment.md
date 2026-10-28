# The rule environment: where a rule's terms come from

The maintainer's rulings for the machinery that runs the game's rules against a build. The subject rules this serves are [subject-pipeline.md](subject-pipeline.md).

## Order of work (the maintainer, 2026-10-28)

1. **The rule fact declares its inputs.** When the facts pass reads a rule, it classifies every free term it reads: game data (the section of the build, `CustomLists.h.HoleFountUPG`), save (an attribute and its slot path, named through `names/save_indexes/`), scratch (`DNSM`, the save-container verdict `cache`), engine state (the scene, a server variable), a call to another rule, or an argument. It also records the section row each argument picks and the save slots read by number. One reader does this for every rules fact; nothing is classified per rule.
   - **The branches rules call are stored once per build** (the maintainer, 2026-10-28), in the `rule_calls` fact, not copied into each rules fact: on 1.24, 74 rules facts held 1,378 copies of 244 branches (2.09 MB); stored once they take 0.35 MB.
2. **One runner** evaluates a rule fact against a build from that declaration: data from the build's sections, save and engine values from the fresh-account profile, calls by running the stored branch, scratch per run. Only the page's own inputs are passed in.
3. **A repository names only which rule goes with which row** (the maintainer, 2026-10-28). Where the rule's arguments pick a row of a section, the rows' arguments are their keys' positions and the source must read that section; a stepped rule's slot is the one save slot it reads by number. Which repository's rows a rule runs on (`over=`) stays declared: the code does not say it, and 20 repositories read `HolesInfo`.
4. **No bound of the bot's in a repository** (the maintainer, 2026-10-28). How far a page lists a stepped rule is the subject's `Sampled` source, its range a `bot_parameter` there.

## The fresh-account profile

A new account after its first load, with the tutorial done.

| Term | Value | Why |
| --- | --- | --- |
| Any save slot nothing names | 0 (an empty list where the rule pushes onto it) | the engine starts every save grid empty (`_gameattributes.json`); a slot never written reads 0 |
| `DoOnceREAL` | the value the last one-time update writes (389.1 on 1.24), pending until read as a fact | every load runs every one-time update. Measured: villager 0's EXP at level 13 is 6,263,857,208 at 389.1 (the live page) and 1,842,310,933 at the engine's start value 0 |
| The current scene | not the Tutorial | `GambitBonuses` is 0 in the Tutorial; the live page's Gambit formula is the one outside it |

A page that wants another value names the slot by its save name (`slot("Well opals bought")`), never by a code path.

## Runs and proof

- The facts of 1.24 are regenerated from this branch (`extract --version 1.24 --facts-only`) when the reader is done. `facts-history` is the maintainer's, at merge.
- The proof compares 1.24's values against `task-W113`'s export and against the live `Module:Caverns/data.json` (built from 1.23); a difference the 1.23 to 1.24 patch explains is listed row by row.

## Measured at the start

- The six proof rules each reach one to three branches: `Cglunko_upgCost` calls `Cglunko_upgBon` and `StudyBolaiaBonuses`; `MeasurementCost` calls `Fountain_BonTOT`, which calls `Fountain_MarbleBon`; `GambitBonuses` calls `GambitPts`, `GambitPtsREQ` and the whole functions `Log2` and `getLOG`; `VillagerExpREQ` calls `VillagerLV`.
- `_customBlock_Holes` hands every key it does not hold to `_customBlock_Holes2` (its last arm is `_customBlock_Holes2(e,t,i)`): a call follows that arm as the code writes it.
