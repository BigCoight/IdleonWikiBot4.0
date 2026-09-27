# Task A14 — The archived images are gzip streams, not PNGs

**Status: ABSORBED INTO TASK 16, 2026-08-26 (decision 86).** Not cancelled --
the bug is real and still needs fixing. What changed is that it stopped needing
its own task.

Decision 85 keeps every `default.pak`, which makes every image recoverable, so
`blobs/` is demoted from archive to **cache**. A cache is not migrated, it is
rebuilt -- and a rebuild is correct by construction, which removes the risky half
of this task: a 16,232-file migration inside the one directory with no backup.

What survives, and now lives in Task A16:

- decompress the bytes so a cached image is what its extension says
- pass through anything that is not gzipped, rather than assuming
- the open question of whether the content hash should cover the packed bytes or
  the image, which the asset diff depends on either way

The rest of this brief is kept as the record of how the bug was found and what
was measured.

## The bug

Every file in `archive/blobs/` is named `<hash>.png` and is not a PNG.

```
archive/blobs/00/0002097c533b2f24.png
  first bytes  1f 8b 08 00 ...      gzip
  a PNG starts 89 50 4e 47 0d 0a 1a 0a
```

**Measured: all 16,232 blobs begin `1f 8b 08`. Not one is a PNG.** Decompressing
that example yields a valid 525x152 PNG, so nothing is lost — but no image viewer
opens any of them, and side-by-side art was the whole justification for a 38.6 MB
store that decision 30 accepted as a permanent cost.

## The cause

`default.pak` stores its assets compressed, and `extract/pak.py:Pak.read()`
returns what is stored. `store/blobs.py` is agnostic — it takes bytes and a
suffix, and the suffix comes from the asset id, which says `.png`.

The module already knew about the compression. Its own docstrings say
`resources.mbs` and `scenes.mbs` come back "still gzipped", and both readers
decompress. The knowledge was never carried across to images.

## The second question, which is the real one

`extract/runner.py` hashes `pak.read(asset)`. **So the content hash covers the
compressed bytes, not the image.**

That is not obviously wrong, but it has a consequence: a future build that
recompresses an unchanged image at a different zlib setting changes the hash, and
the asset diff reports a redraw that did not happen. This project's standing
warning applies — when a comparison reports implausibly much changing, suspect the
comparison. The gzip headers carry no timestamp (`MTIME` is zero in the sample),
so the risk is not live today, but it is one compression-flag change away.

The three options, none of which a worker should pick alone:

1. **Store decompressed, keep hashing compressed bytes.** Smallest change. But
   the blob's name is then not the hash of the blob's content, and
   "content-addressed store" stops being true.
2. **Store decompressed, hash decompressed bytes.** Correct, and makes the hash
   mean the image. Costs a migration: every `_assets.json` hash in every archived
   version changes, so the asset diff hits the same one-time boundary decision 52
   describes for the logic reformat.
3. **Store decompressed, keep the packed hash as identity, add an image hash
   alongside.** Both properties, one more field in the manifest, and the diff can
   say whether the *file* changed or the *picture* changed — which is arguably
   the more useful report.

## Scope

- Decompress image bytes before storing them, so a blob is what its extension
  says.
- Handle an asset that is *not* compressed. Do not assume every entry is gzipped
  because all 16,232 currently are — check the magic and pass raw bytes through
  if it is absent, rather than raising on a future uncompressed asset.
- **Migrate the existing store.** All 16,232 are recoverable by decompression, so
  this is a rewrite in place, not a re-extract. `archive/` is gitignored and has
  no second copy (decision 50), so **copy before rewriting**, verify, then remove
  the copy. Do not migrate in place on the only copy.
- Check the non-image kinds. 408 SOUND, 44 MUSIC, 323 BINARY and 92 TEXT assets
  are catalogued; the store holds images only today, but `Pak.read` is shared and
  anything else reading it has the same problem.
- Verify by opening. A test that asserts the first eight bytes are the PNG magic
  is the cheap version; decoding width and height out of the IHDR is the honest
  one, and it is four lines.

## Why this matters more than its size suggests

Task A07's rule browser and changelog view are specified to show redrawn art side
by side. That does not work today and would have been discovered by whoever built
it, after the archive had grown. Fixing it now costs one migration; fixing it
after Task A13 back-fills 93 more versions costs a much larger one.

**Sequence this before Task A13.**

## Open questions — ask before building

1. **Which of the three hash options?** Recommend the third — it separates "the
   packed file changed" from "the picture changed", and the asset diff has wanted
   that distinction since it was written.
2. **Does the migration re-verify against the pak, or trust the decompression?**
   1.19's pak is still installed so its blobs can be checked against the source.
   Recommend checking what can be checked and recording what cannot.

## Acceptance

- Every blob in `archive/blobs/` opens as the image its extension claims.
- A test decodes a stored blob's dimensions from its IHDR rather than only
  checking magic bytes.
- The migration is reversible until verified, and the count before and after
  matches at 16,232.
- An uncompressed asset passes through rather than raising.
- Tests, ruff, mypy clean.
