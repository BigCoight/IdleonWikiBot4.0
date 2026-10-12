# Task W43 — Every game fact on a notes page read from the code

**Model:** Opus · **Size:** XL · **Touches:** repositories and code facts (new fields and new repositories), the subject modules and their bot modules, every notes page and Cargo note table, `StatBonusRepo` and `Module:Bonuses` (the "From the notes" rows), `.claude/scratch/notes_audit.py`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"notes are not a data source" rule.
**This task builds its own repositories and code facts** (the maintainer,
2026-10-06).


**Starts after W34 merges** (the maintainer, 2026-10-06): a subject this task
writes or changes follows W34's final form in `idleonwikibot/subjects/`. W34's
direction changed on 2026-10-07: the data page keeps data only, and the layout
lives in `Module:<Subject>`, generated once by the bot and then the wiki's
(`Module:GameTable` a library). Read W34's decisions and `Help:Bot Data/Modules`
when it merges, and merge `main` first.

**Facts and repositories use Task 21's pattern** (merged 2026-10-06): a new
fact is one declaration in `idleonwikibot/facts/<system>/` (`name`, `at=`,
`read=`, `gives=`), found automatically; a repository reads it with
`self.fact(DECL)`, `self.rule(DECL, key)` or `self.rules(DECL)`; a class built
only from facts and rules is named `…Facts` (`renamed.toml` records a rename).
`docs/adding-a-data-type.md` has the worked example; try one fact with
`extract --version 1.22 --facts-only --only <fact>`.

**A new fact is declared as a shape first** (Task 25, merged 2026-10-07): a
JavaScript pattern with typed `$holes`, anchored on a string, block or name and
matched once on the canonical tree; `Pieces` reads several patterns into one
record, `Chain` runs a threshold chain. Draw the code with
`/capture?find=<a string>` in the app, click the pieces, name the holes and
save (it writes the declaration and its test); `/facts` shows a fact's value
over every archived build after `facts-history`. A hand reader is the fallback
where no shape fits. `docs/adding-a-data-type.md` ("Shapes") describes both.

## What the maintainer asked

> Trace them properly. I want as much that is note bound to be from the code,
> for everything on the wiki

Shown: the Divinity EXP bonus list's "From the notes" family, holding W5 Merit
(+5% Divinity EXP per level) and the Gem Shop's Divinity Sparkie (+25%), both
game bonuses the stat-formula tracing missed.

## What there is, measured 2026-10-06

- **68 notes pages, 2,360 note calls.** The largest: Farming 331, Skilling
  Bonus 213, Worlds 199, Cooking 169, Area 141, Star Signs 130, Talent 121, Tasks
  112, Tome 110, Caverns 96, Dungeon 61, Companion 50, Dungeon Items 48,
  Breeding 44, Bonus Ballot 34.
- **Cargo note tables**: WrittenSourceData 157 rows, TalentNotes 121,
  QuestNotes 119, TomeNotes 110, NPCNotes 74, CompanionNotes 50.
- **The bonus lists' "From the notes" family** (W32): about 244 rows on the
  bonus notes pages (Skilling Bonus 213, Drop Rate 23, 3D Printer 5, Crystal
  Monster 2, Coins 1) that the stat-formula tracing did not find; many are
  merits, Gem Shop items, pets and other game bonuses.
- **Notes read as values by declared tables** (W34, 2026-10-06): `Data:Button
  Notes` bonuses `name=` and tasks `text=`; `Data:Coral Reef Notes` fish
  `coralName=` and kid `after=`; `Data:The Rift Notes` bonuses `link=` and
  `after=`; `Data:Weekly Battles Notes` items `also=`. Of these, only Coral
  Kid's King Doot line is in the game's code (the screen swaps the upgrade text
  to Ballthezar's when companion 0 is owned); the maintainer left it to this
  task.
- **Caverns monument Buff Type** (`Data:Caverns Notes`, 30 `type=` notes, one
  per reward): how each reward stacks is in `MonumentROGbonuses` and its
  callers, not in the text's `x`/`%` marks. Reward 10 (Bonuses Multi, `}x`) is
  added to Cosmo's bonus, `1 + multi/100 + Cosmo/100`, so the notes say
  Additive; reward 6 (Opal chance, `+{%`) is its own factor on the base chance
  (`Bravery_OpalRewardChanceDEC` and the others), so the notes say
  Multiplicative. The other 24 notes match the marks.
- **The audit**: `.claude/scratch/notes_audit.py` compares each note with the
  cell its module draws with the notes page emptied (empty, links, differs,
  editors).

## What it builds

1. **Every note classified**: a game fact the code holds (read it), a game fact
   the code holds only in a save (stays, marked), or the wiki's own (a name, a
   picture, a strategy, a map position): with the code line for each game fact.
2. **The game facts read from the code**: new fields on repositories, new
   repositories and code facts where none hold them, the subjects publishing
   them, the modules drawing them; then the note deleted. For the bonus lists,
   each "From the notes" row traced into `StatBonusRepo` (the stat formula that
   reads it) and drawn in its family, with its curve.
3. **The wiki's own notes kept**, and the heading of what is left on the bonus
   lists renamed from "From the notes" to what it is ("Not yet read from the
   game" for a game fact still untraced).
4. **The check**: `notes_audit.py` extended to fail on a note that states a
   game fact the code holds, and run over every notes page at the end.

## Added 2026-10-08 (the maintainer)

> notes in invoke params, notes should ALWAYS be on a separate note page only

**Builds:** every note passed in an article's call found and moved to its
subject's notes page: `note=` and similar arguments, a `{{Tooltip}}` in a
`headN=` (the Caverns monument tables' Cap tooltip is one), explanatory text in
a cell argument. The module then takes no such argument, so a call cannot carry
one again; the survey counts them per page first.

## Added 2026-10-12 (issue #4, tomxc)

> Cards in Bonus Ballot page's table are using editor notes as the title display. Check what other tables are using notes as titles.

**Builds:** every table whose card title comes from a note found and drawn from the game's name instead.

## How it runs

1. **Read-only, a stop**: every note classified, with counts per page and the
   code line for each game fact; the plan of new fields and repositories.
2. **Repositories and facts**, in batches, each with its tests.
3. **Subjects, modules and notes pages**, page set by page set with the
   maintainer's go: the data republished, the module reading it, the note
   deleted, each page rendering with the same or more information.

## Coordination

- **W34** (subjects declared, running) converts every subject and declares its
  notes. **Repositories and facts are W43's** and do not collide. A subject or
  module W43 changes is agreed with W34 first, subject by subject: whichever has
  it converts it, and the other builds on that.
- **W40** extends `StatBonusRepo` with two Gaming stats: W43 starts on
  `StatBonusRepo` after W40 merges, or agrees the order with it.
- **W44** (every bonus tagged with how it stacks) owns buff-type notes, such
  as the Caverns monuments' `type=`, and the stacking tags in
  `StatBonusRepo`: W43 leaves those notes to it and agrees the order of work
  in `StatBonusRepo`.
- **W35's written sources** (157 rows left) are part of this audit.
- Messages to the wiki agent only when it must act (ready to merge, a clash, a blocker).

## Acceptance

- Every note on the wiki is classified; no note states a game fact the code
  holds.
- No "From the notes" row on a bonus list is a game bonus the formulas read.
- `notes_audit.py` fails on a note standing in for code, and passes at the end.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
