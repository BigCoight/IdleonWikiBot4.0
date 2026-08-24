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
- 341 tests, `ruff` and `mypy --strict` clean over 228 files.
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
