# What each numbered slot of a `save.<attribute>` holds

CHECKED BY: `naming`: each run rebuilds every route from the build's code and reports an entry another route contradicts as contested; the loader refuses an entry without a verdict.

**One file per container.** `Holes.toml` holds every entry whose
`container = "Holes"`, and no other file may hold one -- a container
spread over two files is a name recorded twice with nothing saying which
was meant. They are read back as one list, so nothing above
`repos/_core/overrides/` can tell there is more than one file.

**Code appends to these files and never edits them.** `naming
--write-proposals` adds an entry for a proposal a route worked out and has
nowhere else to live, written `verdict = "proposed"` with the route and the
score behind it; the review view writes one decision at a time. **An entry
already in a file is never touched** -- not its name, not its verdict, not its
evidence -- so a regeneration cannot lose a word you typed, and where you and a
route disagree what stands is what you wrote. (This paragraph said nothing in
the project wrote these files at all, which was true until Task A55.)

`save.OptionsListAccount[369]` is a number the shipped data cannot explain --
it is a slot in the player's cloud save, not a row of a table. Two routes
reach it, and an entry here says which one it came from.

```toml
[[entry]]
container = "OptionsListAccount"   # the ENGINE's name, not the save key
index = 369
name = "Emperor kills"
verdict = "proposed"               # proposed | confirmed
source = "write"                   # write | idleon-efficiency | developer
evidence = "written in `_customEvent_EmperorDed`; idleon-efficiency reads
            OptLacc[369] as emperor.emperorKills"
```

## A slot may be any number of brackets deep

The save is not flat. `save.Holes[11][37]` is the number of jar types owned,
and until this file took a path there was no way to write it down -- the key
was `(container, one index)`, so the only name that could be recorded landed
on `[11]` and was printed over whatever the read went on to do.

```toml
[[entry]]
container = "Holes"
path = [11, 37]
name = "Jar types owned"
```

`index = 11` and `path = [11]` mean the same thing; both spellings are read,
and giving both in one entry is an error rather than a precedence rule.
Measured on 1.20a: of 1,051 two-dimensional reads across 486 distinct paths,
1,009 are two brackets deep, 35 are three and 7 are four.

## A run of slots is one entry, spelled `span`

A loop that walks `save.FarmUpg[20]` through `[99]` gets that written onto its
header by the renderer, and the run of eighty is a subject in its own right.

```toml
[[entry]]
container = "FarmUpg"
span = [20, 99]
name = "Exotic Market levels"
verdict = "confirmed"
source = "idleon-efficiency"
evidence = "`farming.exoticMarketLevels = upgradesData.slice(20, 100)`, ..."
```

**A span's name and its members' names are different claims, and neither
implies the other.** "Exotic Market levels" says what the group is; it says
nothing about what slot 44 holds, and an entry for slot 44 would say nothing
about the group. So the two are kept apart all the way down: a span never
appears in the slot atlas and a slot never appears in the span atlas, and a
span cannot collide with the slot at its first index.

`span` is refused alongside `index` or `path` — an entry saying two things about
which slots it names is a mistake to show, not a precedence rule to invent — and
a span that ends at or before it starts is refused too, because it would record
a name against no slots at all while looking answered in the file.

**Why nothing derives these.** Every naming route in the package keys on a slot
being read *individually* somewhere the game attaches a word to it, and a span
is by definition read only in bulk inside a loop. Measured: in every container
that has a span, the named indices sit *outside* it — Divinity names 24, 25, 26,
27 and 39 against a span of 12..23; FarmUpg names 1 and 19 against a span
starting at 20. It is a structural blind spot, so a span is written down here or
it is `unreachable`.

**Three routes reach a run and none of them names one**, which is why the code
appends slot entries here and never span entries. The bundle's own loops walk
the run; the run is one block of a partition those loops cut the container into;
and the game measures the run's slots against a block it named —
`save.TowerInfo[66 + i]` against `WorkbenchStuff("TowerBuildReq", i, 0)`. All
three say something true about a run and none of them is a word for it: what a
run of slots is measured against is a fact about it, exactly as what a write
puts into a slot is. `reports/save-spans.md` prints all three per run, as
quotes, so a person writing an entry here has the evidence in front of them.

Regenerate it with:

```bash
python -m idleonwikibot.core.tools.saves.save_spans
```

**`data/domain/data/*Repo.ts` is not evidence for a span or anything else.**
Those files are generated from this bot's own output, so a name taken from one
is our data handed back to us wearing a different hat. Only
`data/domain/world-*/**.tsx`, where idleon-efficiency reads the save itself,
counts — and commented-out lines there do not, because several of those files
carry pasted game source behind `//`. This has already caught one reader:
`TowerInfo[9..17]` was "confirmed" out of `ConstructionBuildingRepo.ts` and had to be
withdrawn. It is `unreachable` and it stays that way until somebody reads a real
save.

Every depth is looked up independently, so a row name and a slot name can both
appear on one read: `save.Holes[1 ?Villager levels][3]`.

## Do not name a row that holds several unrelated things

This is the wrong-depth mistake, and it is decision 22's failure arriving by a
route that does not look like guessing. `Holes[11]` was recorded here as "Bell
extra calculations", because `idleon-efficiency` writes
`schematic.extraCalculations = holeData[11]`. But that is one consumer taking
the whole row: the same file reads `holeData[11][37]` as owned jars, `[28]` as
gloomie kills, `[63]` as golem kills, `[8]` as a dawg-den best score, `[73]`,
`[74]` and `[75]` as monument rounds, `[index + 65]` as a challenge time and
`[index * 2 (+ 1)]` as a cavren's layer and resource. No single name belongs on
the row, so the entry was removed (Task A27, 2026-08-27) rather than left to
print over nine different things.

`Holes[9]` was narrowed for the same reason and to a lesser degree: it holds
well sediment in its first ten slots and a separate notes block in
`slice(10, 20)`.

## Only `confirmed` binds

A `proposed` entry never binds. It reaches the deciphered logic in exactly one
way -- behind `logic --with-proposals`, and marked `[369 ?Emperor kills]` with
a `?` rather than an `=` so a reader can see nobody has agreed to it. Default
output does not show it, and `archive capture` reads the default output, so a
proposal never reaches a capture. (This paragraph said a proposal "never
reaches the deciphered logic" until 2026-08-28; Task A25 made that untrue and
the file went on asserting it.)

Confirming one is a one-word edit, and until somebody makes it the formulas
keep saying `save.OptionsListAccount[369]`, which admits it is unidentified.
Decision 22: a good-looking wrong name is worse than no name, because the bare
number does not pretend to be an answer.

## Two routes, and what each entry records of them

A name comes from one route -- `source` says which, and is never blended,
because a name transcribed from another project is a different kind of claim
from one read off the game's own code. What the *other* route independently
found about the same slot is recorded beside it:

corroborated_by = "write"      # the game's own writes reach this slot too
write_evidence = "written in `_customEvent_EmperorDed`"
unmatched = true               # ... and share no word with this name

Measured on 1.20c: of 227 transcribed slots, **144 are reached independently
by a write**, 83 are never written at all, and **13 disagree**. The 144 are the
strongest evidence this atlas has; the 13 are a finding, and neither side of
one is quietly preferred. Read the disagreements before acting on one: three
of them are a slot the game encodes as letters against a write from
`Number2Letter`, which agrees in substance and fails only the word test.

## What evidence an entry needs

- `source = "write"` -- the game itself puts something named into the slot, or
  the shape of the write says what kind of thing it is. Name the function and
  quote the write. A slot that is only ever assigned a constant cannot be named
  this way, however obvious the constant looks.
- `source = "idleon-efficiency"` -- transcribed from that project, which reads
  real cloud saves. Their author gave express permission and was a maintainer
  of WikiBot 3.0, so these are well-informed inferences by someone who has read
  this data professionally. They are still inferences, from the same bundle and
  with no documentation behind them, so they arrive `proposed` like everything
  else. Cite the file and line.
- `source = "paired index"` -- the game reads this slot and a shipped table's
  row **at the same index, inside one expression**, so the container is indexed
  by that table's rows and the slot takes the name of the row it lines up with.
  `save.TowerInfo[9 + t]` is read beside `CustomLists.TowerInfo[9 + t][2]`
  ninety times, and rows 9 to 17 of that table are the nine towers. Quote the
  index expression and say how many sites.

  **A literal index is not evidence of this and never will be.** Two arrays read
  at `[0]` near each other are near each other, and taking that as a pairing
  finds `save.Research[1]` against `Research[1]` -- the very mistake the last
  section of this file is about. Nor does the route ever read a *name* to find a
  pairing: `save.AnvilPA` lines up with `AnvilProductionInfo`, which shares no
  word with it.

- `source = "developer"` -- the game's author said so. None yet: the maintainer
  established on 2026-08-27 that no documentation of the save indexes exists.

Where a write-inference and a transcription agree, that is two independent
routes to one answer and the evidence says both. Where they disagree, that is
a finding: record it in the report, do not quietly prefer one.

## A container read only through a variable index cannot be written down

`Territory` is the case. `idleon-efficiency` reads `territory[0]` and
`territory[1]` inside `territory.forEach((territory, index) => ...)`, so the
slots are column 0 and column 1 of *every* row -- `Territory[n][0]` for any n.
A path here is literal all the way down, so there is no key that says that,
and inventing one for row 0 would name a slot after what its whole column
does. It is the only one of the 23 reference keys with a literal-index read
that this file cannot hold.

## The container is the engine's name

The save file spells these differently -- `OptLacc` is `OptionsListAccount`,
`OptL` is `OptionsList`. The mapping is extracted from the game's own
serialiser into `_savekeys.json`; entries here use the engine's name, because
that is what the deciphered logic prints.

**A container never takes its slot names from a shipped section of the same
name.** `save.Research[12]` is the player's research levels, not row 12 of the
`Research` table -- that route put confident wrong labels on 13 of 14 slots and
is why decision 76 closed this subject the first time.

That rule is about names matching, and it still binds. `source = "paired index"`
is a different claim and is allowed: it never looks at either name, only at the
game reading both at one index inside one expression. Where the two happen to
agree -- `save.TowerInfo` with `TowerInfo` -- the agreement is a coincidence of
the developer's naming and is no part of the evidence.

Regenerate the report with:

```bash
python -m idleonwikibot.core.tools.saves.save_slots
```

Edit freely -- the generator only reads these files, it never writes to them.
