# Task 10 — Build the repositories for the wiki's remaining hand-written tables, and an event shop history

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `repos/`,
`models/`, `core/extract/` (code facts), `overrides/`

## What and why

The maintainer, 2026-09-30, through the wiki agent: build the repositories and
fields that let the bot draw the wiki's remaining hand-written tables. The wiki
agent's plan is `.claude/context/state/hand-written-tables-plan.md`; **this task
is its parts 1 to 3**, about 1,160 rows. Each row names the heading in
`.claude/context/state/wiki-table-sources.md` that holds its evidence: the code
or list, the offset, and a wiki row checked against the game. The drawing is
the wiki side's **W16**, whose part 3 waits for this task.

**The plan was drawn from the first inventory pass, before Tasks 5 to 9.** Re-take
every row against `main` before building it. Measured 2026-09-30:
`world_map_label_x`/`_y` already exist (Task 5, now on `MapPortalRepo` after Task
8's renames); `GameClassRepo`'s name offset is fixed (Task 5); the Pet Arena's
column 20 is modelled but named `unreadColumn20` (Task 8 found no code reading
it) — the plan's `hp_by_cycle` needs the code that proves it. Names in the plan
predate Task 8: use the current ones (`renamed.toml`).

## What to build

1. **Fields on existing repositories** (the plan's part 1): map labels (check),
   the Pet Arena's column 20 and HP per cycle, `ObolSlotRepo` with an
   `obol_rules` fact; skilling nodes are `MonsterRepo` rows filtered by
   `afk_type` and need no repository.
2. **Code facts and their repositories** (part 2, about 245 rows): snail ranks
   (`_GenINFO[132]`), island expeditions and shimmer challenges, the guild
   giftbox rolls (`_event_InvItem5custom`, read the way the card packs' roll
   reader reads it), `cog_rolls`, minigame upgrades, the frog cauldron,
   companion food, the Gallery constants, MSA bonuses, Master Class tasks.
3. **Formula repositories with `sections = ()`** (part 3, about 680 rows): the
   derived tables of the plan's Appendix E; the egg rarities, breedability
   hearts and kitchens; the Equinox bar, post office streak, sailing chest and
   ship tier constants. Each formula is the game's, taken from its deciphered
   rule or code and named with it, so a patch that changes the rule is caught.
   Divinity reads `DivCostAfter3` through `ServerVarRepo`, not raw.

4. **An event shop history kept across builds** (added 2026-09-30, the
   maintainer through the wiki agent). The wiki's `Events/Shop` is to list every
   item any event's shop has sold, with the event and the build it came from —
   45 hand-typed rows today. `EventShopUpgradeRepo` reads the current build's
   `NinjaInfo[39]`, and Task 6's `EventShopLineupRepo` each build's lineup from
   code; neither remembers a past event. Build a stored history, **filled once
   from the archived builds and then extended when a capture adds an event —
   never re-read from scratch.** Where it is stored, what keys a row, and how
   `update` appends to it are the question round's to settle; show the options
   on the real editions (1.00, 1.02, 1.04c, 1.07, 1.09a, 1.14a, 1.19b, 1.22). An
   item that returns in a later event is one item with both events, not two rows.
   It reaches the wiki through a repository, like everything else. W16 draws the
   page.

**Not this task's: crops and Cooking's ribbons.** W13 builds them
(`tasks/W13-draw-more-page-tables-from-game-data.md`): check its branch, and
build neither.

**The trap: `_GenINFO` is an actor's scratch list, not a table.** An index into
it names nothing without the function that writes it (Task 6). Prove the writer
of `_GenINFO[132]` before trusting a snail rank. Where a table's names are not in
the game — the plan's crop names are one case — they are the wiki's own and are
labelled so, never published as the game's.

## Already decided

Repositories first; the wiki reads repositories. Task 8's naming rule.
Decision 22 — an admitted gap beats an invented value. Decision 24 — a matching
count is not evidence.

## Acceptance

- The event shop history filled from the archive, extended by `update`, and
  exported as a repository; its storage and keys as the maintainer approved.
- Each row of the plan's parts 1 to 3 built, found already built, or reported
  with what blocks it, in `.claude/context/state/hand-written-tables-plan.md`'s
  own terms, so W16 can read which it can draw.
- Each repository's rows checked against the wiki row the plan names.
- After merging main, `extract --version 1.22 --facts-only` in the main checkout
  before judging the export; problems against main's count, and every new one
  explained.
- `format: true` measured. Tests, `ruff`, `mypy --strict` on what you touch.
