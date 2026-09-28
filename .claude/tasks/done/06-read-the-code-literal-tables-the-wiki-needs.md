# Task 6 — Review Task 5's repositories, build the Caverns repositories, and read the code-literal tables the wiki needs

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `core/extract/` or
`core/logic/` (the pass), new repositories, `repos/world6/ninja_upgrade_repo.py`
· **Runs in `../wt-06`**, whose branch holds Task 5's merge and its mapping,
`.claude/context/state/wiki-table-sources.md`.

## What and why

W6's inventory (`.claude/context/state/wiki-tables.md`, *Families that need a
repository the bot does not have*) finds **3,696 hand-kept game rows in 382
tables** with no repository. Task 5 took the custom-list group. What is left for
the bot is the group `new-repo` cannot reach: **values written as literals in the
game's code**, not in a list. The wiki agent asked for them in this order, by rows
waiting.

## Part 0 — Review Task 5 first

**Task 5 was not dispatched by the maintainer.** An inventory worker built it
unasked — three background subagents, one commit, `a272a6a` — and nobody checked
it before this branch took its merge (`00bf19b`). Everything after builds on it,
so it is reviewed first, as work nobody has read.

- **Its 34 new repositories.** For each: are the columns proved — by a rule that
  reads them, or by the data — or guessed from position? Decision 22 applies to
  every name it gave. A verdict per repository: kept, fixed, or removed, with
  the evidence.
- **Its 7 changed repositories**, and the three defects it says it fixed —
  `GameClassRepo` pairing each class's family bonus with the next class's name,
  `Owlz` column 4 moved off the Orion and Poppy upgrades, and the pet arena's
  wave-2 `Mob3`. Confirm each against the game.
- **What it missed.** The mapping proposed 46 new repositories; Task 5 made 32,
  plus `OrionBonusRepo` and `PoppyBonusRepo`, which the mapping did not propose.
  **The 14 it left are every `HolesInfo` (Caverns) list** — `Sediment`,
  `DenAmplifier`, `MonumentUnlock`, `MonumentReward`, `BraveryEnemy`,
  `BraveryLine`, `HarpString`, `Measurement`, `BellMethod`, `JusticeCase`,
  `JarType`, `JarCollectible`, `BolaiaStudy`, `GambitBonus` — skipped on purpose,
  because the wiki side reads `HolesInfo` directly in
  `core/wiki/subjects/caverns/`. **The maintainer ruled 2026-09-28: build all
  14** — repositories first, and the wiki reads repositories (decision in
  `context/decisions/foundations.md`, *Repositories first*). Also missing:
  `NinjaUpgradeRepo`'s unlock levels (row 6 below).
- **Every raw read the wiki makes gets a repository to read instead.** Beyond
  the 14: `HolesBuildings` and `RandoListo2` in
  `core/wiki/subjects/caverns/workshop.py` (their repositories exist; add what
  the page reads and they lack), and `QuestsToRECLAIM`, read raw through
  `NpcRepo` in `core/wiki/data_pages.py`. The wiki modules are on branch
  `item-templates-of-our-own`; read them there, change none of them — **the
  switch is the wiki agent's.** Hand it a table: each raw read, and the
  repository and field that now carries it.
- **`tests/test_task05_part_c.py`** is named for a task, not for what it tests.
  Rename it.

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

## Extension — the event gaps W3 part 1 found

Added 2026-09-28 by the maintainer's ruling ("All of it in Task 6"). W3 part 1
(`.claude/context/state/events.md`) mapped where every event's data lives and
found what no repository carries (§7) and what only the developer can answer
(§8).

- **The 11 gaps of §7**: the minigame odds and selector; the running event and
  its end; the `Event_*` names; the event box monsters drop, with its gates, roll,
  daily cap, 50th-box play and tokens; the box items opened outside
  `OpenEventBox*` (Gem Envelope `Quest71`, Skeleton Key `Quest120`); the jackpot
  pity; the Idle Skilling Crossover rewards; the Daily Dig's reward kinds; the
  code-literal pass run on an archived build by label; both forms of ribbon
  prize. Each is built, or reported with what blocks it.
- **The editions**: event data from 1.02, 1.04c, 1.07, 1.09a, 1.14a, 1.19b and
  1.22, by label; 1.00 only for Summer Break 2025's Buried Treasure odds and
  prizes. Each value is traced per edition, and the event repositories export
  for every one.
- **The 8 questions of §8** are filed as written questions
  (`overrides/tables/written_questions.toml`), each named with its section, and
  the developer list regenerated.
- **Every new field** is added to `wiki-reads-repositories.md` for W3 part 2.

## Already decided

Decision 22 — an admitted gap beats an invented value. Decision 24 — a count or
width that matches is not evidence. The wiki side takes formula tables and
presentation; none of that is this task's.

## Acceptance

- **A verdict on each of Task 5's 41 repositories**, new and changed, with the
  evidence.
- **The 14 Caverns repositories built**, and the raw-read -> repository table
  written to `.claude/context/state/wiki-reads-repositories.md` for the wiki agent.
- **Every value the wiki reads today comes through its repository unchanged.**
  The wiki agent's W9 switches to these repositories and requires its pages
  byte-identical, so a value the repository reshapes — a rounding, a parsed
  string, a dropped row — surfaces there as a defect. Check each raw read against
  its repository field on 1.22 before handing the table over.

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
