# The archive, as built and measured

**Measured, not estimated. Re-measure before trusting it.**

**49 captures**, 1.00 to 1.20b, every one with its bundle and its pak. Tracked in
git (decision 140), paks in LFS. Capture directories are named by **short hash**,
never by label (decision 88).

## What a capture holds

```
archive/
  index.json              hash-keyed; no directory named after a label
  bundles/<hash>.js.gz    ~4.5 MB (23.5 MB raw, 5.6:1)
  paks/<hash>.pak         ~43 MB, raw -- gzip returns 1.03:1
  <hash>/                 the four derived artefacts, at-the-time, plus <label>.md
  blobs/                  frozen, never written to again
```

Measured on 1.20: inputs **47.9 MB**, derived artefacts **12.3 MB** — so keeping
the artefacts alongside the inputs (decision 97) costs **+25.7%**.

`VersionEntry.from_json` still reads a row with neither `directory` nor
`formatVersion`, so an older register answers unchanged.

## Encoding, measured against the alternatives

Committing 1.18 then 1.19 into a throwaway repository and running
`git gc --aggressive`:

| `data.json` encoding | git, marginal | on disk |
| --- | ---: | ---: |
| minified | 369,365 | 4.86 MB |
| `json.dumps(indent=1)` | 377,119 | 6.38 MB |
| **`compact()`** (chosen, decision 33) | 380,807 | 7.07 MB |

**Raw beats gzip in history** — 364 KB marginal against 572 KB — because
consecutive builds are near-identical and git deltas them, while a gzip stream
defeats delta compression and costs its full size forever.

## Per-patch churn

**1.20b → 1.20c** (2026-08-30, the first patch taken live since Task A32):

| | |
| --- | ---: |
| asset rows 1.20b / 1.20c | 18,311 / 18,390 |
| distinct blobs | 16,833 / 16,910 |
| new distinct blobs the patch introduced | **104** |
| what they cost | **0.9 MB** |
| blobs no longer referenced | 27 |

**A tenth of 1.19 → 1.20's 4.6 MB, and a hotfix is why.** The 79 new asset rows
are 52 `CardPlaying` faces plus fonts and event-shop art; nothing structural
moved. So the ~55 MB a year below is a per-*release* figure and a hotfix does not
pay it -- the series needs both kinds in it before that rate means anything.

Decision 30 asked for this at the second capture. 1.19 → 1.20:

| | |
| --- | ---: |
| distinct blobs 1.19 / 1.20 | 16,232 / 16,570 |
| new distinct blobs the patch introduced | **414** |
| what they cost | **4.6 MB** |

**The brief's "a few hundred KB per patch" was an assumption and is about ten
times low.** At a dozen patches a year the blob cache grows ~55 MB annually —
which no longer matters, because it is a cache.

Within-version duplication: 1.19's 17,069 images are 16,232 distinct blobs, so
837 are byte-identical to another. Re-capturing reports "0 new, 17069 already
stored" and rewrites nothing — **every stored blob is read back and compared
rather than trusted.**

## `archive/blobs/` is frozen, and it had to be

Decision 86 demoted it to a cache because *"with the paks kept they are
recoverable"*. **Measured while implementing Task A16, that was not yet true**:
only 1.20's pak was archived, and **76 blobs totalling 2.5 MB were referenced by
1.19 and by nothing else** — the *before* half of redrawn art. Deleting the
directory would have destroyed them.

All **16,646** begin `1f 8b 08`. All 76 orphans decompress to valid PNGs and were
seeded into `cache/blobs/` through the same verified path — the archived filename
**is** the packed hash, so the bytes are checked before they are touched.

## Re-derivation works, and is fast

`rederive` on 1.20's archived bundle and pak: extract, export and decipher in
**31 seconds**; the second call is **0.3 seconds** — it lists the cache.

Against 1.20's own at-capture artefacts, game held constant:

| Artefact | Identical? | What differs |
| --- | --- | --- |
| `rules.json` | **yes**, byte for byte | |
| `manifest.json` | no | only `version` and `source` — provenance strings. All 313 sections identical |
| `assets.json` | no | **only** the new `imageHash` key |
| `data.json` | no | **`Misc/AssetRepo` only. No field added or removed; 35 rows changed** |

Those 35 are every `Titan*` asset gaining a `displayName`, because a family
binding was confirmed *after* 1.20 was captured.

**That is a gap in decision 96 and it is worth stating plainly: the format
version does not catch an overrides edit.** It is bumped when a model's *shape*
changes, and this changed no shape — but a 1.20 → 1.21 report will show 35 assets
gaining names **as though the game named them**. Re-derivation fixes it; the
warning that points at re-derivation will not fire.

## The format warning fired, and what it was right and wrong about

**2026-08-30, 1.20b (fmt 3) → 1.20c (fmt 5): decision 96's warning fired for the
first time on a pair that mattered.** Task A19 had found it stuck at 0 on both
sides; Task A43 is the first comparison to cross a real boundary. Quoted:

> These two captures were written by different shapes of exported data -- format
> version 3 against 5. Fields our own models gained or lost between them will be
> reported below as though the game changed them.

**Both readings were run and compared block by block, and the result is sharper
than the warning's own wording:**

| Block | Plain vs re-derived |
| --- | --- |
| DATA | **byte-identical** |
| ASSETS | **byte-identical** |
| SECTIONS | identical but for the heading line |
| LOGIC | **247 changed rules → 20** |

**The whole contamination was in the logic and none of it was in the data.**
Formats 4 and 5 were Tasks A33 and A37 changing how the logic *renders* -- `s` to
`index`, `for (b < d)` to `while b < d`, `n.__cast(...)` unwrapped -- and no
model's shape moved. **227 of the 247 changed rules were ours.**

So the warning's text over-claims: it names *fields our own models gained or
lost* as the risk, and this crossing had none. **The mechanism is right and the
sentence is wrong for the case that finally fired it.** A format bump means "the
shape of *something* moved", and which artefact it moved in is exactly what a
reader needs and is not told. Reported, not fixed -- see decision 137's rule that
a patch day does not also change the code.

## `format` decided by measurement, not judgement

`_assets.json` gained `imageHash`. Run both ways:

```
1.19 vs 1.20 at-capture   (no imageHash): added 375 removed 0 redrawn 153 unchanged 17783
1.19 vs 1.20 re-derived (imageHash present): added 375 removed 0 redrawn 153 unchanged 17783
```

Identical. The key is additive, absence is already a case the diff handles and
announces (`image_hashed=False`), and identity still runs off `hash`. So
**`format: false`**, measured.

## The image export

From the archived pak, **26 seconds**: 17,440 written, 0 skipped, ~1,570
disambiguated. 500 randomly sampled files decode their IHDR.

**The first run wrote 17,440 and left 17,437 on disk.** Three pictures were
silently overwritten by **case-insensitive collisions on Windows** —
`Trench Fish`/`trench fish`, `BasketBall`/`Basketball`, `FireBomb`/`Firebomb`.
The uniqueness check now folds case.

> **A uniqueness check that does not match the filesystem's own idea of sameness
> is not a uniqueness check.**

Naming evidence (decision 99): **352 display names are shared by 1,566 images**,
`DONTFILL` alone covering 278; the internal name has **0 collisions across all
17,440**; **16,477 of 17,440 live in `assets/data`**, which is why mirroring the
pak path buys nothing.

## Two grandfathered oddities

- **2.28, 2.32, 2.35 came from 3.0's codefiles.** They keep label-named
  directories and derived JSON, and get **no row in `versions.toml`** (decision
  93) — a table keyed by hash does not get a null key.
- **2.32's `_assets.json` carries no content hashes.** The extractor found the
  installed pak did not match that bundle and **skipped hashing rather than
  reading 14,196 assets at the wrong offsets and producing 14,196
  plausible-looking ones.** Its `blobs: 0` is a real zero; `--` elsewhere means
  not captured and is stored as `null`.

## archive-old/ from a worktree (Task 13, measured 2026-10-02)

- From `wt-13`, `OLD_ARCHIVE_ROOT` is the main checkout's `archive-old/`, and
  `Archive(OLD_ARCHIVE_ROOT)` lists **167** captures. `archive-old/` held
  **1,116 files** before three extractions and exports from the worktree and
  the same 1,116 after, with identical paths, sizes and mtimes. No link exists in the
  worktree.
- One build from each era, extracted and exported from the worktree into its
  own `generated/` (sections count matches `archive-old/index.json`):

  | build | pak | sections | repositories (at capture) | absent | failed | problems |
  |---|---|---|---|---|---|---|
  | 2021-04-02 | none archived; installed | 157 | 143 (75) | 190 | 2 | 345 |
  | O1.81 | archived | 259 | 207 (162) | 126 | 2 | 205 |
  | O2.41 | archived | 290 | 279 (257) | 56 | 0 | 157 |

  The four failures have a brief:
  `tasks/stat-bonus-and-asset-repos-build-on-builds-before-their-tables.md`.
- `extract --version 1.21` with the installed (1.22) pak writes **314**
  sections: the pak does not match 1.21's manifest, so `_behaviours`,
  `_gameattributes`, `_maps`, `_resources` and `_scenes` are dropped. With
  1.21's archived pak it writes **319**, file for file the main checkout's
  `generated/sections/1.21` but for `_manifest.json` and `_customblocks.json`
  (the latter identical between the two codes).
- 53 of `archive-old/`'s 167 captures hold no pak: every dated build from
  2021-04-02 to 2023-01-30.
- `overrides/archive/versions.toml` names O2.28, O2.32 and O2.35 under three
  hashes no archive holds; `archive-old/` names them under three others. The
  section above, "2.28, 2.32, 2.35 ... get no row", no longer describes the table.
  Brief: `tasks/label-table-rows-for-bundles-no-archive-holds.md`.
