# Task 6 — Read the code-literal tables the wiki needs

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `core/extract/` or
`core/logic/` (the pass), new repositories, `repos/world6/ninja_upgrade_repo.py`
· **Starts after Task 5 merges** — its mapping,
`.claude/context/state/wiki-table-sources.md`, is on Task 5's branch.

## What and why

W6's inventory (`.claude/context/state/wiki-tables.md`, *Families that need a
repository the bot does not have*) finds **3,696 hand-kept game rows in 382
tables** with no repository. Task 5 took the custom-list group. What is left for
the bot is the group `new-repo` cannot reach: **values written as literals in the
game's code**, not in a list. The wiki agent asked for them in this order, by rows
waiting.

## What to build

A pass that reads code literals, then a repository per family. Where the pass
lives and what it emits is the question round's first question — show the options
on one real family.

| # | Family | Code | Occurrences in 1.22 | Wiki rows |
| --- | --- | --- | ---: | ---: |
| 1 | Skill mastery bonuses | `_GenINFO[95..98]`, `[112]`, `[113]`; `RANDOlist[101]` | see the trap | 171 in 24 tables on 21 pages |
| 2 | Events, for W3 | minigame prizes and odds; `_customEvent_OpenEventBox`, `2`, `3`; the shop lineup in `scripts.ActorEvents_670` beyond `EventShopRepo`'s `NinjaInfo[39]` | 24, 24, 5; 150 | 655 in 44 tables on 11 pages |
| 3 | Boss dialogue | `_customBlock_DialogueETC`, `_DeadDialogue` | 360, 45 | 88 |
| 4 | Anvil points | `Costs2TypeAnvilPA` | 8 | 52 |
| 5 | Card pack odds | `_event_InvItem5custom` (the mapping proposes `GiftBoxRollRepo`) | 2 | 52 |
| 6 | Ninja upgrade unlock levels | `NinjaUpgradeRepo` rows 17–28: `Spelunk[13][3] > r − 17` | — | Coral Reef "Corals" #2 |

Row 6 is the one extension Task 5 left.

**The trap: `_GenINFO` is an actor's scratch list, not a table.** 30,601
occurrences in 1.22. One actor builds it by `push`; others assign by index —
`_GenINFO[95]` receives a monster type in one place, `[112]` a number read off
another actor. An index into it names nothing without the function writing it.
Find the writer that fills the mastery values and prove it by where the value is
used. The same holds for any family the mapping names by a list index.

## Already decided

Decision 22 — an admitted gap beats an invented value. Decision 24 — a count or
width that matches is not evidence. The wiki side takes formula tables and
presentation; none of that is this task's.

## Acceptance

- **Each family's rows traced to the code site** that holds them, per value.
- **Each repository's rows against the wiki's hand-kept rows**, from the
  inventory: equal, or every difference named.
- `format: true` measured, not judged. Tests, `ruff`, `mypy --strict` clean
  outside Task 3's known errors; the test count does not fall.
- A family that cannot be read soundly is reported with what blocks it, not
  approximated.

## If you need more

`wiki-table-sources.md`'s *Computed in code* and Appendix A hold each family's
tables. `core/logic/dispatch.py` and the corpus already walk function bodies;
reuse before writing a new walker.
