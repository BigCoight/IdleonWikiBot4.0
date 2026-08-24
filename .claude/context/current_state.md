# Current state

Everything below is measured, not estimated. Re-measure before trusting it.

## Working

- Extraction is fully AST-based and handles the minified Steam bundle and the
  prettified historical codefiles identically. 307 sections from 685 candidates.
- 61 repositories build. 12 problems, all genuine duplicate names in the game's
  own data. Zero validation failures.
- Verified against a 3.0 export at 2.28: 13/32 byte-identical, every difference
  explained — intended renames, 3.0 silently dropping substitution slots, a real
  3.0 bug in `SaltLickRepo`, and `-1` vs `null` from 3.0's `Integer` coercion.
- 997 logic rules rewritten with nothing unhandled, published as 58 markdown
  pages. 271 of them still read as engine garbage -- see below, and Task 06.
- 17,936 assets catalogued, 4,580 named.
- Four diffs: `sections-diff`, `data-diff`, `logic-diff`, `assets-diff`.
- 321 tests, `ruff` and `mypy --strict` clean.

## The gap that motivates this job

The diffs work, but **their inputs are not kept**. `.gitignore` excludes
`sections/` and `exported/` with a single exception for `_manifest.json`. So:

| Diff | Input | Archived? |
| --- | --- | --- |
| sections | `sections/<v>/_manifest.json` | yes |
| assets | `sections/<v>/_assets.json` | **no** |
| logic | `exported/<v>/logic/_rules.json` | **no** |
| data | `exported/<v>/repo/**.json` | **no** |

Steam overwrites the bundle in place and old builds cannot be re-fetched. Three of
the four comparisons are therefore one patch away from being impossible. This is
the highest-priority item in the task board.

Sizes, re-measured 2026-08-24 on 1.19, with real gzip rather than an estimate:

| Artefact | Raw | Gzipped | Ratio |
| --- | ---: | ---: | ---: |
| `sections/1.19/_manifest.json` | 173 KB | 14 KB | 12.5:1 |
| `sections/1.19/_assets.json` | 2,430 KB | 293 KB | 8.3:1 |
| `exported/1.19/logic/_rules.json` | 495 KB | 85 KB | 5.8:1 |
| `exported/1.19/repo/` merged, minified | 4,745 KB | 477 KB | 9.9:1 |
| **Total per version** | **7,843 KB** | **869 KB** | **9.0:1** |

Two corrections to figures that were circulating:

- `exported/<v>/repo/` is **61 JSON files in 8 category directories**, not ~250.
  6.4 MB pretty-printed on disk, 4.7 MB merged and minified.
- **Gzip is the wrong choice for an archive kept in git.** Committing 1.18 then
  1.19 into a throwaway repo cost 364 KB marginal as raw JSON against 572 KB
  gzipped. Consecutive builds are near-identical and git deltas them; a gzip
  stream defeats delta compression and costs its full size forever. Raw is
  smaller in history and readable in a diff, at the price of a 7.8 MB working
  tree per version. See decision 25.

## Not a git repository

There is no `.git`. The root `.gitignore` describes rules nothing enforces, and
the `!sections/*/_manifest.json` exception that is supposed to preserve history
preserves nothing — those manifests survive because nobody has deleted them.
Task 01 creates the repository.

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

## Which versions hold which artefacts

Not every captured version has everything, and the archive must tolerate that:

| Version | Sections | `_manifest` | `_assets` | `_resources` | `exported/` |
| --- | ---: | --- | --- | --- | --- |
| 1.18 | 306 | yes | **no** | **no** | yes |
| 1.19 | 308 | yes | yes | yes | yes |
| 2.28 | 275 | yes | **no** | **no** | **no** |
| 2.32 | 274 | yes | **no** | **no** | **no** |
| 2.35 | 276 | yes | **no** | **no** | **no** |

Note the labels. `1.18` and `1.19` sit beside `2.28`, `2.32` and `2.35` — two
numbering schemes in one directory, which is why capture order, not the label, is
what "the last one" means.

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

- 39 repositories still to hand-port from 3.0 (28 ragged-section, 8 field-mapping,
  2 type-blocked, 1 custom parsing). Tracked in `docs/still-to-port.md`.
- 325 asset families unidentified, ranked with evidence in `docs/asset-families.md`.
- 24 ragged-section indices unidentified, in `docs/unknown-indexes.md`.
- 2,093 uses of save-state slots across 76 tables that no table can name.
- Three suspected fork off-by-ones awaiting AJ's wiki knowledge:
  `Spelunky[34]`, `Spelunky[37]`, `HolesInfo[52]`.
- `assets/data/scenes.mbs` decodes to 159 map names but uses a 12-byte directory
  entry rather than the resource table's 8-byte one; reader raises rather than
  guessing. Would name a further ~318 files.
