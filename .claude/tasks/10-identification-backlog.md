# Task 10 — The identification backlog

**Status: `scenes.mbs` is done. The rest is open and stays open** — it is not a
task that finishes, and it needs the maintainer's wiki knowledge rather than more code.

This gathers the unchecked identification work that has been tracked in `docs/`
and listed under "outstanding, not in this job" since the start. The maintainer asked on
2026-08-25 for the unchecked items to be put on the board. This is them.

## What is outstanding

Re-measured 2026-08-25, after the first round of work.

| Item | Count | Tracked in |
| --- | ---: | --- |
| Unidentified asset families | 325 | `docs/asset-families.md` |
| — of those, ones the bundle builds by name | 53 | the "This round" section |
| Unidentified ragged-section indices | 24 | `docs/unknown-indexes.md` |
| Suspected fork off-by-ones | 3 | below |
| ~~Save-state slots no table can name~~ | ~~2,093~~ | **closed as a dead end** |
| ~~Assets nameable from `scenes.mbs`~~ | ~~318~~ | **done** |

The three off-by-ones are `Spelunky[34] = SmokeMeat_Multi`,
`Spelunky[37] = CharismaBonus` and `HolesInfo[52] = MeasurementBonusTOTAL`. The maintainer's
answer on 2026-08-25 was **"leave them for now, lets come back to it"** — so the
bindings stand, `evidence` stays `"rule"`, and this stays open. It was deferred
deliberately; do not re-derive it as a new finding.

Assets today: 17,936 catalogued, **4,898 named** — 2,393 by item, 1,113 by family
binding, 1,074 by the Stencyl resource table, **318 by the scene table**. Naming
is at **27.3%**, up from 25.5%.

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
tables" is not reproducible — Task 06 rewrote the text it was counted over — so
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
evidence in the logic rules, which Task 06 has now made far more readable;
propose bindings with their evidence.

**Cannot:** confirm a binding. That is the maintainer's, and it is the whole point of the
override files being hand-maintained. A worker that writes into `overrides/` on its
own judgement has broken the pattern this project is built on.

Task 07's rule browser will make this materially easier — searching 997 readable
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
correct outcome when the evidence runs out — and it will. **53 of the 325 qualify
today**, so the rounds run out of evidence long before they run out of families.

Confirm what you can into `overrides/asset_families.toml`, then regenerate: each
binding that lands gives the next round better evidence than this one had.

## Open questions — all four answered 2026-08-25

The question round is closed. Recorded in `context/decisions_log.md` under
"Task 10 — the identification backlog" with the reasoning.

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
## Phase 0 - move three directories (decision 115)

**Do this first, land it green as its own commit, before any naming work.** You
write to `overrides/asset_families.toml`, so the move has to happen before you
start or it lands twice.

| Now | Moves to |
| --- | --- |
| `docs/changelog/` | `generated/exported/changelog/` |
| `overrides/` | `idleonwikibot/overrides/` |
| `changes/` | `.claude/changes/` |

Root goes 13 entries -> 10. Use `git mv` so the history follows.

**The trap, and it is the whole reason this is spelled out.** `generated/` is
gitignored; `docs/changelog/` is **committed on purpose** and its pages are the
only part of a patch's record git holds, because the archive is local. Moving it
under `generated/` would silently stop that. **Add a negation rule** so the
directory moves and the pages stay tracked, and keep the explanatory comment that
sits in `.gitignore` today - it carries the reasoning, and the rule is worth
little without it.

Everything routes through `idleonwikibot/paths.py` (decision 103): 24 references
across 10 files, and `CHANGELOG_ROOT`, `OVERRIDES_DIR` and `CHANGES_ROOT` are all
already named there. `OVERRIDES_DIR` moves from `REPO_ROOT` to `PACKAGE_ROOT` -
which is the exact distinction decision 103 exists for, so re-derive it rather
than editing by feel. `tests/test_paths.py` pins these; update it deliberately.

Check `store/release.py` finds `changes/` in its new home, and that `update`
still writes a changelog page where the app and `docs` links expect it.

**Verify:** `git ls-files generated/exported/changelog/` lists the pages, tests
green, and `python -m idleonwikibot release` still consumes a fragment.

## Resolve internal names to shipped display names — decision 109

**This half is a lookup, not a guess.** The rest of Task 10 proposes and waits for
confirmation because it is inference. This does not: the game ships the display
name, the repository just never reads it. Apply it directly, and keep the two
halves apart -- the firewall is the same one Task 11 carries between provable
rewrites and inferred names.

### The join

`scripts.MonsterDefinitions` and six `scripts.ItemDefinitions*` tables are dicts
keyed by internal id. Two shapes only:

| Shape | Tables | Entries |
| --- | --- | ---: |
| `.Name` | `scripts.MonsterDefinitions` | 410 |
| `.common.displayName` | `scripts.ItemDefinitions`, `2`-`6` | 2,460 |

2,796 distinct ids carry a shipped name. Worked: `babaMummy` -> `King_Doot`,
`slimeB` -> `Glunko_The_Massive`, `ram` -> `Dedotated_Ram`.

### The gap, measured on 1.20

6,300 repository rows have a key with a shipped name, but **`ItemDetailRepo` and
`MonsterRepo` already resolve theirs.** The real gap is **899 rows across six
repositories**:

| Repository | Nameable | Rows |
| --- | ---: | ---: |
| `RecipeRepo` | 410 | 410 |
| `CardDropChanceRepo` | 228 | 228 |
| `CompanionRepo` | 167 | 173 |
| `StorageOrderRepo` | 81 | 90 |
| `TrapBoxRepo` | 7 | 7 |
| `SaltLickRepo` | 6 | 6 |

Re-measure before building. This was taken with a two-level probe; a deeper or
differently-shaped table would not have been seen, and the first version of this
probe undercounted by 3.9x for exactly that reason.

### Build a mechanism, not six patches

The maintainer asked for *"a way to name it"*. So: one resolver any repository
opts into, not a lookup pasted into six of them. `RecipeRepo` and `MonsterRepo`
already carry an `internalName` field -- follow whatever they do rather than
inventing a second convention.

**Report what it cannot name.** Six companions and nine `StorageOrderRepo` rows
have no shipped name; those are the interesting rows, and a resolver that hides
them turns a visible gap into an invisible one.

### Watch for

- **`slimeB` is a duplicate key in `CompanionRepo`** and one of the 19 recorded
  problems. Naming may explain it -- two rows, one id -- or may not. Say which.
- A name is `Underscore_Separated`. Decide once whether the repositories store it
  raw or spaced, and say why.
- Localised names live in parallel `*LANG` arrays, one row per language, English
  first. **Out of scope** unless asked -- English is what the wiki publishes.

### Acceptance

- One resolver, used by all six repositories, not six copies.
- 899 rows gain a display name; the rows that cannot are listed, not dropped.
- The two already-resolved repositories are unchanged.
- Tests, ruff, mypy clean.
