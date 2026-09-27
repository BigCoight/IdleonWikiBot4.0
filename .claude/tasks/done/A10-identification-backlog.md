# Task A10 — The identification backlog

> **FOLDED INTO TASK 09, 2026-08-26 (decision 94). Do not dispatch.**
> The naming loop is unchanged and still open -- 36 of 305 families, 27.2% of
> assets named. What changed is that it shares a worker with the porting loop,
> because both are rounds over `repos/`, `tools/` and `overrides/` and could
> never have run in parallel. The live spec is
> [`09-port-gap.md`](../04-port-gap.md); this file is kept as the record of what
> each round measured and closed.


**Status: `scenes.mbs` is done. The rest is open and stays open** — it is not a
task that finishes, and it needs the maintainer's wiki knowledge rather than more code.

This gathers the unchecked identification work that has been tracked in `docs/`
and listed under "outstanding, not in this job" since the start. The maintainer asked on
2026-08-25 for the unchecked items to be put on the board. This is them.

## What is outstanding

Re-measured 2026-08-26 on 1.20a. The 2026-08-25 figures were 1.19's.

| Item | Count | Tracked in |
| --- | ---: | --- |
| Unidentified asset families | 270 | `docs/asset-families.md` |
| — of those, ones the bundle builds by name | 54 | the "This round" section |
| — excluded: already named another way | 72 | decision 122 |
| Unidentified ragged-section indices | 24 | `docs/unknown-indexes.md` |
| Suspected fork off-by-ones | 3 | below |
| Repository rows with no shipped name | 260 | `docs/shipped-names.md` |
| ~~Save-state slots no table can name~~ | ~~2,093~~ | **closed as a dead end** |
| ~~Assets nameable from `scenes.mbs`~~ | ~~318~~ | **done** |
| ~~Rows nameable from the definition tables~~ | ~~2,455~~ | **done** |

The three off-by-ones are `Spelunky[34] = SmokeMeat_Multi`,
`Spelunky[37] = CharismaBonus` and `HolesInfo[52] = MeasurementBonusTOTAL`. The maintainer's
answer on 2026-08-25 was **"leave them for now, lets come back to it"** — so the
bindings stand, `evidence` stays `"rule"`, and this stays open. It was deferred
deliberately; do not re-derive it as a new finding.

Assets on 1.20a: 18,311 catalogued, **4,978 named** — 2,412 by item, 1,163 by
family binding, 1,083 by the Stencyl resource table, 320 by the scene table.
Naming is at **27.2%**. (1.19 was 17,936 and 4,898 at 27.3%; the percentage moves
down because 1.20a ships 375 more files, not because anything was lost.)

## `scenes.mbs` — done, 2026-08-25

`extract/scenes.py` reads it; the runner writes `sections/<v>/_scenes.json`; and
`AssetRepo` names both `scene-<id>.mbs` and `scene-<id>.scn` from it, as
`NamedBy.Scene`. **318 files named**, exactly the figure the brief predicted.

The format, since the brief only knew the directory stride:

```
0x00  version 2, magic af9290c0
0x0c  offset of the trailing name-offset table (= where the string pool ends)
0x1c  count                                    (= 159)
0x24  count x 12-byte (id, ordinal, 0)
      count length-prefixed ASCII names, in directory order
      (capacity, stride) then one uint32 offset per name, back into the pool
```

Only the id is taken from the directory: the second word is the entry's own
1-based position and the third is always zero.

**The mapping was verified, not assumed**, which matters because getting it wrong
names 318 files confidently and incorrectly:

- The pool parse ends exactly on the offset the header names, with no bytes over.
- The file's own 159 name-offsets match the 159 positions the parse walked.
- Every `scene-<id>.mbs` carries its own name as the first string in its own
  string pool, and agreed with the table **159 times out of 159**.

That third check overturned a wrong first reading. The game sends banned and
kicked players to `fb.get().scenes[15]`, which reads as though it ought to be
`PlayerSelect`; it is `SewerB`. The individual scene files settled it.

Two limits worth knowing. `scenes.mbs` is packed into `default.pak`, so it reads
only when the installed blob matches the bundle — **1.19 only**, and archived 1.18
can never have scene names. And the names are the game's own, typos included:
`Junglej`, `GrasslandaTown`, `zDesertaTown`.

## Save-state slots — closed as a dead end, 2026-08-25

The maintainer's decision. Written up in `docs/architecture.md` as a settled limit rather than
left as a backlog item that might one day close.

Today's measurement over the 997 rules: **1,885 reads of a numbered save slot
across 55 attributes, needing 372 distinct names.** The brief's "2,093 across 76
tables" is not reproducible — Task A06 rewrote the text it was counted over — so
the new figures replace it rather than correcting it.

What decides it is not the count but the trap. Three of the 55 attributes share a
name with a shipped section, and the slots the logic uses fall *inside* the
shipped table's row count 13 times out of 14:

| Attribute | Shipped rows | Slots used | Land inside |
| --- | ---: | --- | ---: |
| `Research` | 40 | 0..12 | 10 of 10 |
| `TowerInfo` | 27 | 2..62 | 2 of 3 |
| `DungItems` | 48 | 46 | 1 of 1 |

So the obvious method — match the attribute to the same-named table, take its row
names — produces confident wrong labels on data that looks well behaved, and trips
a bounds check exactly once. Naming these needs the game's *writes*, a different
analysis over a different part of the bundle. Any future attempt starts there.

## How to work this — the cyclical pattern

This is not a task that gets completed; it is a loop that gets turned. From
`architecture_patterns.md`:

> A generated report never writes a binding. It writes a **ranked proposal with its
> evidence** to `docs/*.md` for a human.

`tools/index_atlas.py` → `overrides/section_indexes.toml` → better logic
annotations → better atlas evidence. `tools/asset_families.py` →
`overrides/asset_families.toml` → named assets → better diffs. Each turn of the
loop makes the next proposal better, which is why the count falls faster later than
it does at the start.

**Size coincidence is not evidence.** This has produced wrong answers twice. 127
asset families match some repository's row count exactly and most of those matches
are meaningless — `MineH` matching `StatueRepo` at 32 apiece says nothing. A
binding needs the game's own code plus a size that fits.

**Minified names are not names.** Calling entry 35 of `Spelunky` "N" is worse than
admitting it is unidentified, because it looks like an answer. This filtering took
verified indices from a false 465 to a real 145 and must not be regressed.

## What a worker can and cannot do here

**Can:** improve the ranking and evidence in the generated reports; find new
evidence in the logic rules, which Task A06 has now made far more readable;
propose bindings with their evidence.

**Cannot:** confirm a binding. That is the maintainer's, and it is the whole point of the
override files being hand-maintained. A worker that writes into `overrides/` on its
own judgement has broken the pattern this project is built on.

Task A07's rule browser will make this materially easier — searching 997 readable
rules for the call that names an index is exactly the query this needs. Consider
whether that is worth waiting for.

## How a round works

Settled with the maintainer on 2026-08-25: **twenty proposals per round.**

`python -m idleonwikibot.tools.asset_families` regenerates `docs/asset-families.md`, which now
opens with a **"This round"** section: the twenty best-evidenced candidates, each
with its evidence and a ready-to-paste TOML stub, above the full ranked table.

A family only enters a round if the bundle builds its filename by name somewhere.
Padding the twenty out with the next-best size matches would fill the round with
exactly the coincidences decision 24 exists to keep out, so a short round is the
correct outcome when the evidence runs out — and it will. **54 of the 270 qualify
today**, so the rounds run out of evidence long before they run out of families.

Since decision 122 a family is also left out when another naming route already
covers every one of its files. Ten of the round's twenty slots were such
families, so the cap was costing real candidates.

Confirm what you can into `overrides/asset_families.toml`, then regenerate: each
binding that lands gives the next round better evidence than this one had.

## Open questions — all four answered 2026-08-25

The question round is closed. Recorded in `context/decisions_log.md` under
"Task A10 — the identification backlog" with the reasoning.

| Question | Answer |
| --- | --- |
| Where do the scene names live? | `_scenes.json` plus a fourth `AssetRepo` naming route. No `SceneRepo`, no override binding. |
| The three off-by-ones? | **Leave them for now, come back to it.** Bindings stand, item stays open. |
| Proposals per round? | Twenty, and only ones the bundle builds by name. |
| The save-state slots? | **Dead end**, recorded as a settled limit in `docs/architecture.md`. |

## Acceptance

There is no "done" here. Per round:

- Every proposal carries its evidence, and no proposal is a size coincidence.
- Nothing is written into `overrides/` that the maintainer has not confirmed.
- The naming percentage is re-measured and reported.
- Tests, ruff, mypy clean.

`scenes.mbs` is the one criterion that has closed: it reads, and it named 318.
## Phase 0 - move three directories - DONE 2026-08-26

Decision 115, amended mid-task by decision 116.

| Now | Moved to |
| --- | --- |
| `docs/changelog/` | `generated/exported/<version>/changelog.md` |
| `overrides/` | `idleonwikibot/overrides/` |
| `changes/` | `.claude/changes/` |

**The trap is gone, not solved.** The brief called for a `.gitignore` negation
rule so the pages would move under `generated/` and stay committed. The
maintainer's call mid-task was that they are output like everything else there
and **do not need to be tracked**, and that each page belongs in its own build's
export directory rather than in a directory of its own. So `.gitignore` is back
to plain `generated/`, carrying one sentence saying the pages are in there on
purpose.

`CHANGELOG_ROOT` is gone rather than repointed -- a per-build file is not a
root, and `update` already takes `--exported-root`. `--changelog-root` is
dropped and a test pins that it is: with two roots the page can be written
somewhere the export is not.

Root went 13 -> **11**, not the 10 the brief predicted: only two of the three
moves take a root entry away, since `docs/` still holds the rest of the prose.

## Resolve internal names to shipped display names - DONE 2026-08-26

Decision 109, and decisions 117-121 for what the re-measurement changed.

**Re-measured on 1.20a with a deep probe** (every nesting level, not two).
Two name shapes only, exactly as the brief said: `displayName @ common` (2,460)
and `Name @ <root>` (410), **2,796 distinct ids**. No third shape at any depth.

Three things the brief did not anticipate:

1. **52 ids exist in both tables and mean different things** -- `Copper` is a
   mining node *and* `Copper_Ore`. All 52 are monster-vs-item. Six are live in
   `CompanionRepo`, so a flat map names six companions after gemstones. The
   resolver is namespace-scoped with no fallback (decision 117).
2. **Fifteen repositories qualify, not six** -- 1,522 further rows in nine more.
   The maintainer chose the wider scope (decision 118).
3. **Two of the "six unnameable companions" were an artefact** of
   `Companion.id` being typed `DisplayText`, which despaces (decision 120).

Built: `repos/names.py` (`NameSource`, `ShippedNames`), `Repository.names_from`,
resolution in `add()` before the placeholder and duplicate branches, and
`append_named()` for `MapDataRepo`'s repeats. `tools/shipped_names.py` writes
the census of the 260 rows that could not be named.

**Result: 2,455 of 2,715 rows named.** Verified against a full 1.20a export
built from the previous commit -- 156 JSON exports identical once `displayName`
is stripped, apart from the two Companion keys. `ItemDetailRepo` and
`MonsterRepo` byte-identical. 78 repositories, 30,389 rows, 20 problems, all
unchanged.

`slimeB` is reported, not fixed (decision 121): both rows resolve to the same
name, so naming does not explain the duplicate.

## The round, 2026-08-26

`docs/asset-families.md` regenerated on 1.20a. **270 open, from 330**, because
72 families need no binding at all -- every one of their files is already named,
usually because the filename *is* an item's internal name. **Ten of the round's
twenty slots were such families** (decision 122), so half a sitting's review was
work already done. The twenty are now twenty real questions.

Nothing was written into `overrides/`. Naming: **4,978 of 18,311, 27.2%**.
