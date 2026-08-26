# Releases

This project's own version history. **Not the game's** — game patches are in
[`docs/changelog/`](docs/changelog/), one file per captured build, and the two
must not be confused. This file says what *we* changed; that directory says what
*Krome* changed.

## How a version is assigned

A worker never picks a number. It writes a fragment to `changes/` declaring a
**level**, and the number is assigned when its branch merges into `main`.

That is collision-proof by construction rather than by locking: work happens in
parallel, but merging into `main` is a queue of one. Decision 95 has the
reasoning, and the incident behind it — two concurrent workers once both claimed
decision 46.

| | Meaning |
| --- | --- |
| **minor** — `4.N.0` | a new capability: a repository ported, a command added, a diff that did not exist |
| **patch** — `4.x.N` | a fix or a refactor; the exported output is byte-identical |

Major stays at **4**. It is the rewrite generation, not a semver slot.

**`format`** is a separate flag and a separate counter. Set it when the *shape*
of the exported data changes — a field added to a model, a repository's keys
altered. It is stamped into each capture's `index.json` entry, and two captures
with different format versions cannot be honestly compared until the older one is
re-derived. Decision 96.

Do not judge that flag; measure it. Export the same capture with the old code and
the new, and compare the keys.

## A note on the command name

Older entries say `python -m cli`. The whole codebase moved into one package
(decision 102) and the command became `python -m idleonwikibot`; nothing after it
changed. Those entries are left as they were written, because a release note
records what was true on the day rather than being a document kept current. The
release that made the move says so in its own entry.

---

## 4.1.1 — 2026-08-26

- `release` kept only the first line of a multi-line bullet, so 4.1.0 went into
  `RELEASES.md` as a column of half-sentences. A bullet now keeps the lines that
  continue it, and a paragraph after a blank line is workings rather than release
  notes and stays in the fragment. 4.1.0's entry has been rewritten from the
  fragment it was made from.

## 4.1.0 — 2026-08-26

- **The archive keeps the game's own inputs.** Every capture now stores
  `bundles/<hash>.js.gz` and `paks/<hash>.pak`, with no flag to remember, because
  Steam overwrites `N.js` in place and an input not kept on the day is gone. On
  1.20 that is 47.9 MB; the four derived artefacts are kept alongside them at a
  further 12.3 MB, +25.7%, so a capture still records what our code produced at
  the time as well as what the game shipped.
- **The label is data.** It moved out of `archive/` into `overrides/versions.toml`,
  keyed by the bundle hash, and no archived file is named after it any more.
  `archive relabel` renames a capture by editing one line and touching no
  archived byte; `archive forget` removes one without a hand-edit, and never
  deletes an archived bundle or pak unless `--inputs` asks it to.
- **Archived images open.** Every one of the 16,646 stored blobs was a gzip
  stream saved under a `.png` name, so no preview in the app had ever rendered.
  They are unpacked on read into `cache/blobs/`, outside `archive/` and freely
  deletable, and checked by decoding the IHDR rather than by sniffing eight bytes.
- **`python -m cli images --version <n>` writes the art under readable names** --
  17,440 PNGs from 1.20's archived pak in 26 seconds, none skipped. A display
  name is not unique (352 of them cover 1,566 images, `DONTFILL` alone 278), so a
  shared one becomes `DONTFILL (Ccards27).png`; the 76.1% with no display name
  keep the game's own internal name, which is unique across all 17,440. Names are
  made unique case-insensitively -- the first run silently overwrote three
  pictures whose names differed only in case.
- **Assets carry two hashes.** `hash` covers the bytes the pak stores, `imageHash`
  the picture they decompress to, so the diff can say whether the *file* changed
  or the *picture* did. A file that was merely recompressed is reported as
  repacked rather than redrawn. On 1.19 → 1.20, 101 packed hashes moved and all
  101 were genuine redraws, so it has caught nothing yet.
- **`changelog --rederive` rebuilds both captures from their archived bundles**
  with today's code, into a cache outside `archive/`. 31 seconds for 1.20's whole
  pipeline; 0.3 seconds the second time. Every report now states whether it
  compared at-the-time or re-derived artefacts, and a comparison across differing
  format versions warns and points at the switch. A capture with no bundle cannot
  be re-derived and the tool says so rather than doing half the job.
- **`python -m cli release` assigns version numbers** from the fragments in
  `changes/`, on `main` after a merge. It refuses a dirty tree and refuses an
  empty `changes/`. Every existing capture is stamped format version 0 --
  provenance unknown.
- Per-patch blob churn measured for the first time (decision 30 asked for it at
  the second capture): 1.19 → 1.20 added **414 distinct blobs, 4.6 MB**, about ten
  times the "few hundred KB" that had been assumed.
- 552 tests, up from 510; `ruff` and `mypy --strict` clean over 310 files.

## 4.0.0 — 2026-08-26

The rewrite, as it stands at the point versioning begins. Everything below
predates this file and is recorded as one release rather than invented as many.

**Format version 0.** Every capture taken before this release is stamped `0`,
meaning *provenance unknown, re-derive before comparing across the boundary*.
That includes 1.19, whose `data.json` was re-derived by hand on 2026-08-26 but
whose `rules.json`, `assets.json` and `manifest.json` cannot be — see
`archive/1.19/PROVENANCE.md`.

The first capture stamped `1` will be the next one taken. That comparison will be
the first the tool flags as needing re-derivation, and also the first that can
actually be fixed, because 1.20's bundle and pak are archived.

### What exists

- **Extraction** from the shipped `N.js` by tree-sitter AST parsing, replacing
  3.0's regular expressions — 313 sections on build `25daf0ee63c5`.
- **68 repositories** and their pydantic models, exported as JSON, TypeScript
  interfaces and wiki lists.
- **1,070 deciphered logic rules**, simplified from the engine's own output.
- **A version archive**: `update` reads the installed build, runs the pipeline,
  files the capture and prints what changed since the last one. Six captures.
- **Four comparisons** — sections, assets, logic and data — behind one
  `Comparison` protocol.
- **A local app**: `python -m cli app` serves the changelog, a rule browser and a
  data browser with a data↔logic cross-reference.
- **18,311 catalogued assets**, 27.3% of them named, in a content-addressed
  store.
- 510 tests; `ruff` and `mypy --strict` clean.

### Known, and deliberately carried

- Archived images are gzip streams with a `.png` extension and do not open.
  Fixed while rebuilding the cache in Task 16.
- 1.19's non-data artefacts are frozen as old-code output, permanently.
- 41% of 3.0's item data is ported; the rest is tracked in
  `docs/still-to-port.md`.
