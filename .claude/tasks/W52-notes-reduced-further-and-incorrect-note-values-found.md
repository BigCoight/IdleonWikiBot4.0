# Task W52 — Notes reduced further, and incorrect note values found

**Merged 2026-10-13** (the maintainer): this brief also holds W53, the Gaming Mutation calculator, below as it was written. One survey stop covers both.

**Model:** Opus · **Size:** L · **Touches:** `.claude/scratch/notes_audit.py`, `StatBonusRepo` and code facts (new fields and facts where none hold the data), subjects and modules whose notes go, every notes page, note templates

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its notes rules ("notes are not a data source"; "a note lives only on its notes page"; "every subject table reads `Data:<Subject> Notes` by default").
**This task builds its own repositories and code facts** (the maintainer, 2026-10-13). **Lean**: fewest calls, batched scripts, short reports. A new fact is a shape first (`/capture`).

## What the maintainer asked (2026-10-13)

> New task, can't keep using old ones since it runs out of context. Search for incorrect values too, try reduce as many notes as possible

## What there is (W43's last audit, 2026-10-13)

151 notes pages, 3,005 note values, 72 flagged, 0 failing. W43's lists are on `main`: `.claude/scratch/W43/survey.md` ("Left after the tracing") and `notes_left.json`.

- **31 bonus rows the stat formulas do not read yet**: `Data:Skilling Bonus Notes` 29 (e.g. Bubble Cauldrons / Changing the Code Bribe), `Data:3D Printer Notes` 1 (W3 Merit Shop), `Data:Coral Reef Notes` 1 (Clamworks 6).
- **3 facts**: Breeding mobs / Sandy Pot / `from`; Verminous (EnemyNote) `area` and `world`.
- **38 wiki names or glosses** (Skilling 11, Worlds 6, Worship 4, Dungeon 3, Dungeons 3, Colosseum 2, Killroy 2, Breeding 1, and one each on Area, Button, Event Pets, Farming, Portal Requirements, Star Signs).
- **About 60 rule remarks** the check does not count: talent behaviour about 40, emporium 7, guild tasks 5, Laboratory 5, NPCs 3, singles; each with where its rule sits in the code.
- **The check's limits**: it does not compare a note with the cell drawn from the game ("differs"), so a note giving a wrong value passes; and it was not checked against `Module:GameTable`'s default notes reader (104195) on every subject.

## What it builds

1. **Incorrect values found**: the audit extended to compare every note with the cell the module draws with the notes page emptied, on every table the default reader reaches. Each note whose value contradicts the game is listed (page, table, row, the note, the game's value, the code line), and corrected: the note deleted where the game's value is right, or the data fixed where the bot reads wrong.
2. **Every game fact out of notes**: the 31 bonus rows traced into `StatBonusRepo`; the 3 facts read from the code; each rule remark whose rule the code holds drawn from the data (a talent's behaviour, an emporium, guild task, Laboratory or NPC rule), the note deleted.
3. **Fewer notes overall**: a wiki name kept only where the game has no name or the game's is unusable (a placeholder, an internal key), and dropped where it repeats the game's; a gloss kept only where it says what the game does not. A subject's own note template kept only where it does more than `{{TableNote}}` now does (cell, tooltip, note, hide, row, before); otherwise its notes move to TableNote and the template is listed for the maintainer to delete.
4. **The check made complete**: `notes_audit.py` fails on a note that states a game fact the code holds or contradicts the game, runs over every notes page and Cargo note table, and passes at the end. Before and after counts reported.

## Added 2026-10-13 (issue #5, tomxc)

> On Gold Pocketwatch page in `Sources for Gold Pocketwatch`, 2 of the sources mentioning weekly boss battle are the same thing. Figure out which one came from user notes and remove that one in favor of the game code source.

Every item source written by editors (`ItemWrittenSourceStore`, `WrittenSourceData`) that repeats a source the game gives is one of this task's notes to remove.

## How it runs

1. **Read-only, a stop**: the extended audit's results (incorrect values, game facts, names, remarks, templates), with counts per page and the plan.
2. **Repositories and facts**, in batches, each with its tests.
3. **Notes pages and modules**, page set by page set, with the maintainer's go: the data republished, the note deleted, each page rendering with the same or more information.

## Coordination

W51 (card drop chance) touches `Module:ItemSources`; agree before changing it. Messages to the wiki agent only when it must act.

## Acceptance

- No note states or contradicts a game fact the code holds; every incorrect value found is fixed.
- The notes count is reduced, with every kept note's reason.
- `notes_audit.py` fails on a note standing in for, or contradicting, the code, and passes at the end.
- **CHECK, DON'T RECALL**: every count re-read from its source.


---

## Merged in: W53 — Gaming: the Mutation calculator

**Model:** Opus · **Size:** S · **Touches:** the Gaming subject and `Module:Gaming` (Mutation section), facts for the mutation's levels, chance and bit costs where none hold them

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, short reports. A new fact is a shape first (`/capture`).

### Source

GitHub issue #5 (tomxc), found 2026-10-13:

> Add a calculator under Gaming page Mutation section for level and % chance to evolve, showing bit costs, similar to the calculator in cards format under Fertilizer section.

### How it runs

1. **Read-only, a stop**: the mutation upgrade's level, evolve-chance and bit-cost formulas with their code lines; the cards drafted on the sandbox at 375 px and desktop, in the Fertilizer section's shape.
2. **Publish** with the maintainer's go.

### Acceptance

The Mutation section has a card calculator: at any level, the % chance to evolve and the bit cost, matching the game at three levels. Issue #5's box ticked on merge. **CHECK, DON'T RECALL.**
