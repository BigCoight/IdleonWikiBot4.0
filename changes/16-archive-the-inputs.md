---
task: 16
bump: minor        # minor = new capability, patch = fix or refactor
format: false      # measured: the exported keys do not move -- see below
---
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

`format: false` is measured, not judged. `_assets.json` gains `imageHash`, so the
asset diff was run both ways across the boundary: 1.19 against 1.20's at-capture
list and against the re-derived one with the key present give identical results
(375 added, 0 removed, 153 redrawn, 17,783 unchanged). The exported keys do not
move at all -- re-deriving 1.20 and comparing to its own capture leaves
`data.json` differing in 35 `Misc/AssetRepo` values from an overrides edit, with
no field added or removed anywhere.
