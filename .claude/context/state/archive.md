# The archive, as built and measured

Measured, not estimated. Re-measure before trusting it.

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


## Task 16, 2026-08-26: the inputs are archived and the art opens

Measured, not estimated. Re-measure before trusting it.

### What a capture now holds

```
archive/
  index.json              hash-keyed; no label, no directory named after one
  bundles/<hash>.js.gz    4.5 MB on 1.20 (23.5 MB raw, 5.6:1)
  paks/<hash>.pak         43.4 MB, raw -- gzip returns 1.03:1
  <hash>/                 the four derived artefacts, at-the-time
  blobs/                  frozen, never written to again
```

Measured on 1.20: inputs **47,938,144 bytes**, derived artefacts **12,343,765** --
so keeping the artefacts alongside the inputs (decision 97) costs **+25.7%**.

The six existing captures keep their label-named directories. Nothing moved;
`index.json` gained a `directory` field that says where each one is, and
`VersionEntry.from_json` still reads a row that has neither `directory` nor
`formatVersion`, so an older register answers unchanged.

### `archive/blobs/` is frozen, and it had to be

Decision 86 demoted the blob store to a cache because *"with the paks kept they
are recoverable"*. **Measured while implementing this, that is not yet true.**
Only 1.20's pak is archived, and **76 blobs totalling 2,531,807 bytes are
referenced by 1.19 and by nothing else** -- the *before* half of redrawn art,
which is what decision 30 built the store for. Deleting the directory would have
destroyed them.

All **16,646** blobs begin `1f 8b 08`. All 76 orphans decompress to valid PNGs
and are now seeded into `cache/blobs/` through the same verified path everything
else uses -- the archived filename *is* the packed hash, so the bytes are checked
before they are touched.

### Per-patch churn, measured at last

Decision 30 asked for this at the second capture and it has been outstanding
since. 1.19 -> 1.20:

| | |
| --- | ---: |
| distinct blobs 1.19 / 1.20 | 16,232 / 16,570 |
| new distinct blobs the patch introduced | **414** |
| what they cost | **4,614,231 bytes** |

The brief's "a few hundred KB per patch" was an assumption and is **about ten
times low**. At a dozen patches a year the blob cache grows ~55 MB annually --
which no longer matters, because it is a cache.

### The image export

`python -m idleonwikibot images --version 1.20`, from the archived pak, **26 seconds**:
**17,440 written, 17,440 on disk, 0 skipped**, 1,575 disambiguated, 43.9 MB.
500 randomly sampled files decode their IHDR.

Re-run on 1.20a 2026-08-26 with the per-family layout (decision 123): **17,440
written, 0 skipped, 1,572 disambiguated, 907 directories, 4,322 in `_loose/`**.
The top level is 908 entries and no loose files, and all 17,440 basenames are
still distinct -- the layout moved files, it did not rename any.

The first run wrote 17,440 and left **17,437** on disk. Three pictures were
silently overwritten by **case-insensitive collisions on Windows** --
`Trench Fish`/`trench fish`, `BasketBall`/`Basketball`, `FireBomb`/`Firebomb`.
The uniqueness check now folds case, which is the only version of it that is true
on the filesystem this runs on. Worth remembering: a uniqueness check that does
not match the filesystem's own idea of sameness is not a uniqueness check.

Naming evidence, measured on 1.20 (decision 99): **352 display names are shared
by 1,566 images**, `DONTFILL` alone covering 278 and `NPCs` 121; the internal
name has **0 collisions across all 17,440**; every image is a `.png`; **16,477 of
17,440 live in `assets/data`**, which is why mirroring the pak path buys nothing.

### Re-derivation works, and is fast

`rederive` on 1.20's archived bundle and pak: extract, export and decipher in
**31 seconds**, into `cache/rederived/25daf0ee63c5/`. The second call is **0.3
seconds** -- it lists the cache.

Compared against 1.20's own at-capture artefacts, with the game held constant:

| Artefact | Identical? | What differs, and why |
| --- | --- | --- |
| `rules.json` | **yes**, byte for byte | |
| `manifest.json` | no | only `version` and `source` -- provenance strings. All **313** sections identical |
| `assets.json` | no | **only** the new `imageHash` key. Identical once it is dropped |
| `data.json` | no | **`Misc/AssetRepo` only. No field added or removed; 35 rows changed** |

Those 35 rows are every `Titan*` asset gaining a `displayName`, because Task 10
confirmed the `Titan` family binding *after* 1.20 was captured.

**That is a gap in decision 96 and it is worth stating plainly: the format
version does not catch an overrides edit.** It is bumped when a model's shape
changes, and this changed no shape -- but a 1.20 -> 1.21 report will show 35
assets gaining names as though the game named them. Re-derivation fixes it; the
warning that points at re-derivation will not fire.

### `format` for this task, measured rather than judged

`_assets.json` gains `imageHash`, so the obvious worry is whether that poisons a
comparison across the boundary. Run both ways:

```
1.19 vs 1.20 at-capture   (no imageHash): added 375 removed 0 redrawn 153 unchanged 17783
1.19 vs 1.20 re-derived (imageHash present): added 375 removed 0 redrawn 153 unchanged 17783
```

Identical. The key is additive, absence is already a case the diff handles and
announces (`image_hashed=False`), and identity still runs off `hash`. And the
exported keys do not move at all: the only `data.json` difference is 35 values
from an overrides file. So **`format: false`**, measured.
