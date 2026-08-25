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

