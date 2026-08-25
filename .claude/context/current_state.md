# Current state

Everything below is measured, not estimated. Re-measure before trusting it.

## Working

- Extraction is fully AST-based and handles the minified Steam bundle and the
  prettified historical codefiles identically. 308 sections from 685 candidates --
  308 rather than 307 since `_scenes` joined `_assets` and `_resources`.
- 61 repositories build. 12 problems, all genuine duplicate names in the game's
  own data. Zero validation failures.
- Verified against a 3.0 export at 2.28: 13/32 byte-identical, every difference
  explained — intended renames, 3.0 silently dropping substitution slots, a real
  3.0 bug in `SaltLickRepo`, and `-1` vs `null` from 3.0's `Integer` coercion.
- 997 logic rules rewritten with nothing unhandled, published as markdown pages.
  Task 06 simplified them: 264 still carry engine residue (down from 271
  multi-statement), flagged in place and in `_residue.json`. See below.
- 17,936 assets catalogued, **4,898 named (27.3%)** -- 318 of them by the scene
  table, read for the first time on 2026-08-25.
- Four diffs: `sections-diff`, `data-diff`, `logic-diff`, `assets-diff`.
- 418 tests, `ruff` and `mypy --strict` clean over 241 files, confirmed
  2026-08-25 with Task 09's triage landed. The 241 includes `tools/` for the
  first time (decision 55); it was 232 without it.
- The version archive holds five captures and 16,232 image blobs.

## The archive, built 2026-08-24

Task 01 closed the gap. `archive/` holds one directory per capture plus a
content-addressed image store, and the four comparisons read it rather than the
live trees -- audited with an import hook: a `changelog` run opens
`archive/index.json` and the two captures' files, and nothing at all under
`sections/` or `exported/`.

Captured, in capture order. **The order runs backwards from the labels**, because
the game was renumbered after 2.52:

| # | Label | Bundle | Steam | manifest | assets | rules | data | blobs |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 2.28 | `cf2cc5b44c78` | -- | 274 | -- | -- | -- | -- |
| 2 | 2.32 | `daa8ac92be7d` | -- | 276 | 14,196 | -- | -- | 0 |
| 3 | 2.35 | `489aa2330cbd` | -- | 275 | -- | -- | -- | -- |
| 4 | 1.18 | `44e982ebabc3` | -- | 305 | -- | 994 | 60 | -- |
| 5 | 1.19 | `1251d9b28be3` | 23860451 | 307 | 17,936 | 997 | 61 | 16,232 |

`--` is not captured, and is stored as `null` rather than `0`. 2.32's `blobs: 0`
is the other case and is a real zero: it has an asset list, written without
content hashes because the installed pak does not match that bundle, so none of
its images can be identified.

Sizes on disk, measured:

| | Bytes |
| --- | ---: |
| `archive/blobs/` | 40,467,039 -- 38.6 MiB, 16,232 files, 256 shards |
| `archive/1.19/` | 10,243,656 -- `data.json` is 7,071,186 of it |
| `archive/1.18/` | 2,386,245 |
| `archive/2.32/` | 1,701,358 |
| `archive/2.28/` and `archive/2.35/` | 164,968 and 165,285 |

Those are bytes on disk. `data.json` is 6,811,710 characters; the difference
is CRLF, which is what `write_text` produces on Windows and what every other
file this project writes already has. It round-trips exactly, so it costs
disk and nothing else.

`data.json` is larger than the 4,745 KB the brief predicted because it is written
with the project's `compact()` encoder rather than minified (decision 33).
Measured against the alternatives by committing 1.18 then 1.19 into a throwaway
repository and running `git gc --aggressive`:

| `data.json` encoding | git, marginal | on disk |
| --- | ---: | ---: |
| minified | 369,365 | 4.86 MB |
| `json.dumps(indent=1)` | 377,119 | 6.38 MB |
| `compact()` | 380,807 | 7.07 MB |

### It is a git repository now, and the archive is not in it

One commit on `main`, no remote, nothing pushed. Decision 50 then made the
archive local, so the repository is **300.79 KiB** and holds the code alone --
it was 41.13 MiB with the archive in it.

**`sections/` and `exported/` are gitignored but rebuild from the installed game
with two commands; `archive/` rebuilds from nothing.** Steam overwrites the
bundle in place, and `archive/blobs/` is the only surviving copy of any art a
later patch redraws. It wants a backup that is not this machine.

### Per-patch churn is still not measured

Only one asset manifest has ever been captured, so the "a few hundred KB per
patch" figure remains an assumption. Measure it at the second capture and record
it under decision 30. What *is* measured now is the within-version duplication:
1.19's 17,069 images are 16,232 distinct blobs, so 837 are byte-identical to
another. Re-capturing 1.19 reports "0 new, 17069 already stored" and rewrites
nothing -- every stored blob is read back and compared rather than trusted.

## Assets, measured

`_assets.json` on 1.19, by kind:

| Kind | Count | Size |
| --- | ---: | ---: |
| IMAGE | 17,069 | 39.0 MB |
| SOUND | 408 | 12.3 MB |
| MUSIC | 44 | 38.8 MB |
| BINARY | 323 | 0.3 MB |
| TEXT | 92 | 0.2 MB |
| **Total** | **17,936** | **90.6 MB** |

Images deduplicated by content hash: **16,232 distinct blobs, 38.6 MB** — 837 of
the 17,069 are byte-identical to another. Of the image bulk, `assets/data` is
16,122 files and 28.9 MB, `assets/graphics/1x` is 946 files and 10.1 MB.

That 38.6 MB is the one-off seed for the content-addressed blob store in decision
30. **Per-patch image churn is not measured** — only one asset manifest has ever
been captured. Measure it at the second capture.

### Naming, re-measured 2026-08-25 after the scene table landed

| Route | Assets named |
| --- | ---: |
| Item — the filename *is* an item's internal name | 2,393 |
| Family — a hand-confirmed binding in `asset_families.toml` | 1,113 |
| Resource — Stencyl's `resources.mbs` | 1,074 |
| **Scene — Stencyl's `scenes.mbs`, new** | **318** |
| **Named** | **4,898 of 17,936 — 27.3%** |
| Unnamed | 13,038 |

Up from 4,580 and 25.5%. The 318 are `scene-<id>.mbs` and `scene-<id>.scn`, two
files per map across 159 maps — the whole `scene-` family, which is why the
estimate of "~318" turned out exact.

**`scenes.mbs` only reads where the installed `default.pak` matches the bundle**,
the same constraint `_resources.json` has. So 1.19 has scene names and the other
four captures never can: their paks are gone.

The largest unnamed families now are `FarmCrop` (330), `UISkillIcon` (295),
`sprite-2-` (233), `CookingPlate` (215) and `Plat` (203). 1,699 unnamed files have
no trailing number at all, so they have no family to bind.

## Which versions hold which artefacts

Superseded by the capture table above, with two corrections to what this section
used to say:

- **2.32 was extracted without a `sha256`.** `extract_bundle` records none when
  handed a bare `Path`, and the hash is the archive's identity, so capture
  refused it. Re-extracted from `codefiles/idleon2.32.txt`: it now hashes
  `daa8ac92be7d` and yields 276 extracted sections rather than the 273 recorded
  before.
- **2.32 does have an `_assets.json`**, 14,196 entries, where the old table said
  it had none. It carries no content hashes -- the extractor found the installed
  pak did not match that bundle and skipped hashing rather than reading 14,196
  assets at the wrong offsets and producing 14,196 plausible-looking ones.

## Logic output after Task 06, measured 2026-08-25

Task 06 landed. The loop idioms, container aliases, chained assignments and yoda
comparisons are gone, and `_residue.json` now records what survived: **264 of 997
rules** across six categories.

| Residue category | Rules |
| --- | ---: |
| `engine-cast` — `__cast(...)` | 134 |
| `engine-behavior` — `.getBehavior(`, `PixelHelperActor` | 132 |
| `uncounted-loop` | 128 |
| `post-increment` | 122 |
| `has-own-property` | 65 |
| `index-search` — `.indexOf(` | 29 |

Expression noise the residue detector does not track:

| Pattern | Rules | Sites |
| --- | ---: | ---: |
| Inline `if X then Y else Z` | 350 | 789 |
| `pow(x, n)` | 189 | 422 |
| `("" + x)` | 85 | 335 |
| `.length` | 125 | 284 |
| Brackets wrapping the whole RHS | 116 | 264 |
| `x = (x + 1)` → `x += 1` | 95 | 195 |
| Arithmetic identities `* 1`, `+ 0` | 50 | ~74 |
| `Object.keys(x)` | 9 | 31 |
| `else:` + lone `if` → `elif` | 19 | 22 |

The identity count is approximate — the probe also matches `* 1.5`. The rest are
exact. Tasks 11 and 12 are scoped from this table.

**Input names are entirely unnamed.** 902 of 997 rules declare inputs, 1,802
names in total, and **every one is one or two characters**: `t` in 902 rules, `i`
in 826, `s` in 71, `n` twice, `r` once. Task 12.

## Logic output quality, measured 2026-08-24

**997 rules**, not the 994 quoted throughout these documents until now. Surveyed
over `exported/1.19/logic/_rules.json`.

| | Rules | Share |
| --- | ---: | ---: |
| Single-line — already readable | 726 | 72.8% |
| Multi-statement — engine garbage survives here | 271 | 27.2% |

Longest rule: 234 lines. **27 of 56 files open with a multi-statement rule**,
which is why the first thing on a page is so often the worst thing on it.

Patterns across all 997:

| Pattern | Rules | Occurrences |
| --- | ---: | ---: |
| Yoda comparison — `9 > i`, `0 == t` | 467 | 1,827 |
| Container alias — `e = save.DNSM` … `e.Field = s` | 115 / 124 | 350 / 307 |
| `for (cond):` header with no loop variable | 164 | 266 |
| Post-increment `y++` | 159 | 352 |
| Loop-counter idiom `s = i++` | 124 | 191 |
| Chained assignment `i = save.X.Y = 0` | 119 | 177 |
| Short-circuit as a statement — `cond && (…)` | 112 | 206 |
| `-1 != …indexOf(…)` | 30 | 36 |

Yoda comparisons reach well past the 271: `Minehead.Button_uHave` is a single line
with 61 hits.

**Why the intermediates survive.** `logic/rewrite.py:_collect_inlinable` inlines a
temporary only if it is assigned exactly once in the whole rule (line 147). In a
procedural rule `s` and `e` are reassigned constantly, so nothing qualifies. The
question it asks is global; the pattern is local. Measured: **829 temporaries are
assigned and consumed on the very next line**, across 191 rules, and **750 of the
829 are a lone intermediate, not a chain** — only 38 run 2–3 deep. A peephole over
adjacent statements gets 90.5% of it with no dataflow analysis.

A first attempt at this measurement counted temporaries used exactly once across a
whole rule and found zero, which was the wrong question asked confidently. Recorded
because it is the shape of mistake this project keeps making.

## Logic simplification, done -- measured 2026-08-25

Task 06 landed. The survey above is the before; this is the after, over the same
`exported/1.19/logic/_rules.json` re-generated through the new pipeline.

- **Notation** (rewriter, on the AST): the literal moves to the right of a
  comparison (`9 > i` → `i < 9`, both `<=`/`>=` directions pinned by tests),
  `&&`/`||` become `and`/`or`, `-1 != x.indexOf(y)` becomes `y in x`. This alone
  changed 492 rules, including single-line ones nobody thought were broken.
- **Statement structure** (rewriter): a `&&` or `?:` in statement position becomes
  `if` / `if…elif…else`; a comma-operator sequence used as a condition or a
  `return` has its side effects hoisted out ahead. No `&&`/`||` survives anywhere.
- **Peephole** (`logic/simplify.py`, on the rendered text): de-alias
  (`e = save.DNSM` … `e.Field = s` → `save.DNSM.Field = s`), loop idiom
  (`for (i = 0; i < 9): / s = i++` → `for s in range(9):`), chained-assignment
  split, adjacent-intermediate collapse, and a drop of the `X = X` no-ops the old
  inliner leaves.

Residue, by pattern, over 997 rules (`logic/residue.py`):

| | Rules |
| --- | ---: |
| Clean of all recognised engine garbage | **733** |
| Still carrying residue | **264** |

| Residue pattern | Rules |
| --- | ---: |
| engine-cast (`__cast`) | 134 |
| engine-behavior (`getBehavior`, `_GenINFO`, `PixelHelperActor`) | 132 |
| uncounted-loop (a `for (…)` the range idiom did not reach) | ~131 |
| post-increment (`i++` in an unconverted loop) | ~125 |
| has-own-property | 65 |
| index-search (`.indexOf(` not turned into `in`) | 29 |

The acceptance rule `AtomCollider.AtomBonuses` now reads as pseudocode -- loop
idiom, alias and chained assignment all gone. Pinned in `tests/test_residue.py`.

**The diff normalisation (decision 40) reaches notation but not structure.** Of
the 514 rules the reformat rewrote, the canonicaliser (`diff/canonical.py` since
Task 03's move) converges 254 -- every single-line rule -- so a build captured
before the reformat and one after compare equal on those. The other 260 are
multi-statement and their reformat is structural, which cannot be reproduced
from an archived text without the old bundle. Those show as changed only across
the one-time pre/post boundary; every future capture is new-format and compares
cleanly (new-vs-new identical → 0 changed, verified). `exported/1.19/logic/`
was regenerated in the new form, but the *archive's* copy of 1.19 (what the
changelog reads) is still old-format from Task 01 -- re-capturing it is a
`store` follow-up noted in decision 52.

**That boundary is now visible in a live command, not only in the archive.**
Measured 2026-08-25 while verifying Task 03: `logic-diff 1.18 1.19` (which reads
`exported/<v>/logic/`, not the archive) reports **278 changed rules**, because
1.19's `exported/` tree was regenerated by Task 06 and 1.18's was not. 1.18's
bundle is not one of the 93 fully-gone historical ones -- `idleon1.18.txt`
survives in the 3.0 fork's `codefiles/` -- so re-capturing it, not only 1.19,
is possible if wanted.

## The port gap from 3.0, measured 2026-08-25

**There are two 3.0 trees on disk, and every earlier number in these documents
measured the wrong one.**

| Tree | Repositories | Era |
| --- | ---: | --- |
| `Desktop/IdleonWork/IdleonWikiBot3.0` -- the maintainer's own | 120 | 2.28, no World 6/7 |
| `Downloads/IdleonWikiBot3.0-master/IdleonWikiBot3.0-master` -- the fork | 165 | current |

The fork is a **strict superset by repository name** -- `set(own) - set(fork)` is
empty -- and it is what `docs/still-to-port.md` was always generated from. Eight
4.0 repositories exist only in the fork, so it was already the port source in
practice. Decision 53 states it.

It is **not** a superset by field. Measured across the 145 models both trees
share, exactly one is poorer in the fork: `NpcHead`, missing `birthWeight`,
`starSign` and `mothersMaidenName` -- the three fields decision 4 keeps by name.
Every other shared model is identical or richer.

### Coverage

| Bucket | Count |
| --- | ---: |
| Ported under the same name | 54 |
| Renamed, evidenced by a shared section | 4 |
| Dropped (decision 3) | 5 |
| Outstanding | 102 |
| **Total in the fork** | **165** |
| New in 4.0, no source counterpart | 3 |

**58 of 160 -- 36%.** The three with no counterpart are `AssetRepo`,
`GuildIconRepo` and `TitanRepo`; no fork repository reads `Titans` or
`GuildIcons`.

Outstanding, by what makes it hard:

| Group | Count |
| --- | ---: |
| Depends on other repositories | 34 |
| Indexed into a ragged section | 28 |
| Section is not a flat table | 17 |
| Reads more than one section | 11 |
| Field mapping cannot be trusted | 6 |
| Not a parsed section (hand-authored constants) | 3 |
| Section is not available in 1.19 | 2 |
| Custom parsing | 1 |

The generator can emit **none** of them: `tools/port --write` produces 0. Every
remaining repository needs a hand port.

### Why the old tracker said 39

`survey` recorded 38 of 165 candidates and dropped **127 before any record**,
through six unrecorded `continue`s:

| Dropped silently because | Count |
| --- | ---: |
| Already ported | 51 |
| Depends on other repositories | 34 |
| Section is not a flat list of string rows | 17 |
| Reads two or more sections | 12 |
| Declares no section | 6 |
| Section alias unresolvable, or not extracted | 4 |

It was stale the other way too: three of its 38 entries were already ported. Its
already-ported test matched *model module stems*, and `repos/world4/
territory_fight_repo.py` and `repos/world7/orion_upgrade_repo.py` each hold two
repository classes -- which is also a breach of the one-repository-per-file rule
in `coding_style.md`, and is worth fixing on its own.

Three assertions in the earlier gap analysis were wrong, all the same mistake --
a plausible reading asserted without checking. "26 entries exist in neither tree"
(all 39 exist in the fork); "`EnemyRepo` -> `MonsterRepo`?" (no -- `MonsterRepo`
is `EnemyDetailsRepo`, 18 fields matching one for one); "`PostOfficeRepo` ->
`PostOfficeUpgradeRepo`?" (no -- `PostOfficeUpgradesRepo` exists in the fork under
that name, and `PostOfficeRepo` reads a different section).

### Export counts, re-measured

The export is unchanged by this task and the figures elsewhere are stale:
**61 repositories, 253 files, 24,261 rows, 23,998 keyed, 12 problems.** The 12 are
the same genuine duplicate names. `AssetRepo` is 17,936 of the rows; the other 60
repositories are 6,325 between them, which is where the long-quoted "4,683 rows"
has drifted from.

## Structural debt, re-measured 2026-08-25

These supersede the table below, which predates `store/` and Task 06.

| | 2026-08-23 | 2026-08-25 |
| --- | ---: | ---: |
| Python files | 225 | **234** |
| Lines | 14,801 | **16,957** |
| Functions over 40 lines | 20 of 530 | **27 of 964** (2.8%) |

97.2% of functions are under 40 lines. The codebase does not need tearing up.

```
228    0 br  cli.py:476                   build_parser           -> Task 02
115    0 br  cli.py:716                   _add_archive_commands  -> Task 02
104   37 br  tools/port.py:138            survey                 -> SPLIT, now 52/7
101   10 br  extract/runner.py:156        extract_bundle         -> SPLIT, now 52 lines
 81   19 br  tools/port.py:270            emit
 70    6 br  store/capture.py:128         capture                -> Task 08
 68   12 br  store/capture.py:249         _store_images          -> Task 08
 67    3 br  store/update.py:60           run_update             -> Task 08
 63   15 br  tools/asset_families.py:283  write_report
```

`cli.py` has grown from 538 lines to **841** as Task 01 added three commands,
which makes Task 02 more urgent than it was.

**`tools/port.py:survey` is no longer on that list.** Task 09 split it into
`candidates` / `_only_section` / `_model_of` / `_spec` / `_mapping` / `_key`; the
survey proper is **52 lines and 7 branches**, down from 104 and 37, and `cli.py`
now holds the two worst functions in the tree unopposed. Two long functions in
`tools/` are deliberate and flat rather than branchy: `port.py:emit` (81 lines, 16
branches, behaviour unchanged) and the new `port_coverage.render` (76 lines, 7
branches). Both are template writers, the same shape as `build_parser`.

`tools/` is also now inside mypy's `files` list -- 241 files, clean -- which was
the one gap decision 36 left open, and it was left open because the four errors
were all in `survey`.

**`extract/runner.py` split, Task 04, 2026-08-25.** 403 lines and four bolted-on
jobs (sections, assets, resources, and -- landed mid-task by Task 10 -- scenes)
became five modules: `runner.py` (115, orchestration only), `sections.py` (168,
the `Extractor` and the section pass), `report.py` (49, the two dataclasses),
`assets_pass.py` (89), `resource_pass.py` (81), `scene_pass.py` (68, new).
`extract_bundle` itself is 52 lines, down from 100. mypy's file count moves to
**246**. Verified byte-identical: a real `extract --version 1.19` against the
installed build, diffed `-rq` against both the checked-in `sections/1.19` and a
second extraction run from the pre-split code in a scratch `git worktree` --
zero differences in all 309 files either way. `export --version 1.19` still
reports 61 repositories, 12 problems, matching the documented baseline. Detail
and the one deliberate behaviour change (resource/scene failures are now
recorded rather than silently dropped when the manifest cannot be parsed, which
no captured version has ever triggered) are in `decisions_log.md`.

**The four diffs gathered into `diff/`, Task 03, 2026-08-25.** `logic/diff.py`
had grown to 600 lines by the time this task ran (Task 06's canonicaliser,
decision 40), not the 374 the brief quoted, so the package needed six modules
rather than the brief's five: `diff/sections.py` (128), `diff/assets.py` (213),
`diff/logic.py` (242), `diff/data.py` (237), `diff/tokens.py` (79, the formula
tokeniser), `diff/canonical.py` (249, the notation canonicaliser -- new,
not in the original design). `write_rules`/`rules_of`/`load_rules`/
`RULES_FILE` moved to a new `logic/rules.py` instead, since only
`logic/markdown.py` calls the writer. mypy's file count moves to **251**,
`diff` added to `pyproject.toml`. `tests/test_diffs.py` passes with only
import-line changes (420 tests total); a new `tests/test_diff_package.py`
builds a real `list[diff.Comparison]` out of all four diffs so mypy checks the
protocol structurally. Verified against the real pipeline: `sections-diff`,
`data-diff` reproduce the documented baseline (5 of 61 repositories changed);
`changelog 1.18 1.19` runs end to end through the archive; `export --version
1.19` still 61 repositories, 253 files, 12 problems. One pre-existing artefact
surfaced, not caused by this move: `logic-diff 1.18 1.19` now reports 278
changed rules rather than 13, decision 52's named boundary showing up because
1.19's `exported/` tree is post-Task-06 format and 1.18's is not. Detail in
`decisions_log.md`, "Task 03 — the diff package, worker's findings".

## Structural debt, measured

225 files, 14,801 lines. **20 of 530 functions exceed 40 lines** — the codebase is
mostly in good order and does not need a sweeping rewrite. The problems are
concentrated:

| Module | Lines | Problem |
| --- | ---: | --- |
| `cli.py` | 538 | 10 commands in one file; `build_parser` is 226 lines |
| `extract/evaluate.py` | 512 | large but cohesive — a JS evaluator, one method per node type. **Leave it.** |
| `logic/rewrite.py` | 480 | same shape as evaluate. `_collect_inlinable` (44 lines, 17 branches) is the only hot spot |
| `extract/runner.py` | 403 | does three jobs: sections, assets, resources. `extract_bundle` is 100 lines |
| `tools/asset_families.py` | 396 | evidence-gathering and reporting mixed |
| `logic/diff.py` | 374 | tokenising, edit detection and rendering in one module |
| `tools/port.py` | 354 | `survey` 103 lines / 23 branches; `emit` 80. A one-off generator, nearly done |

Longest functions:

```
226   cli.py:301                build_parser        (flat declarations, 0 branches)
103   tools/port.py:138         survey              (23 branches -- the worst)
100   extract/runner.py:156     extract_bundle
 80   tools/port.py:270         emit
 62   tools/asset_families.py   write_report
```

The four diff modules live in three packages (`extract/`, `logic/`, `export/`) and
share an unstated shape (`render()`, `needs_attention`).

## Outstanding work not in this job

- **102 repositories still to port from 3.0**, not 39. Coverage is 58 of 160 --
  36%. Measured 2026-08-25 against the fork, which is the source (decision 53):
  34 blocked behind other repositories, 28 indexed into a ragged section, 17 whose
  section is not a flat table, 11 reading two sections, 6 whose mapping or types
  the generator cannot prove, 3 hand-authored constants, 2 whose section is not
  available, 1 custom key. Tracked in `docs/still-to-port.md`; regenerate with
  `python -m tools.port_coverage --source <fork> --version 1.19`.
- 325 asset families unidentified, ranked with evidence in `docs/asset-families.md`.
  **53 of those are ones the bundle builds by name**; the other 272 have nothing
  but a size behind them. Reviewed twenty at a time — see Task 10.
- 24 ragged-section indices unidentified, in `docs/unknown-indexes.md`.
- Three suspected fork off-by-ones awaiting the maintainer's wiki knowledge:
  `Spelunky[34]`, `Spelunky[37]`, `HolesInfo[52]`. The maintainer deferred these on
  2026-08-25 — "leave them for now" — so the bindings stand and the item is open
  on purpose.

Two items left this list on 2026-08-25 and are not coming back:

- **`scenes.mbs` reads.** `extract/scenes.py`, `_scenes.json`, and a fourth
  `AssetRepo` naming route. 318 files named. See below.
- **Save-state slots are a dead end**, recorded as a settled limit in
  `docs/architecture.md` rather than as work that might one day close.
