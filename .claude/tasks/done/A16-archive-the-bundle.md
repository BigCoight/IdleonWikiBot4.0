# Task A16 — Archive the game's inputs, not its outputs

**Status: ready. Absorbs Task A14.** Decisions 70, 85, 86 and 87 settle the shape;
decision 71 settles the scope. Do not reopen them.

## Why

Decision 50 kept the archive out of git because *"the package generates all the
data"*. Decision 70 followed that to its conclusion — keep the **input**. Decision
85 finished the thought: keep **both** inputs, the bundle and the pak, *"so we can
reference back to them"*.

With both archived, everything the game ships is reproducible from what is kept.

Measured on build 24933264:

| | Size |
| --- | ---: |
| `N.js` raw / gzipped | 23.5 MB / **4.2 MB** (5.5:1) |
| `default.pak` | **41.4 MB**, gzip returns 1.03:1 — store it raw |
| Per capture | **~45.6 MB** |

Roughly 550 MB a year at a dozen patches. That is the cost, and it is accepted.

## What a capture holds

```
archive/
  index.json
  bundles/<short-hash>.js.gz     4.2 MB
  paks/<short-hash>.pak         41.4 MB, uncompressed on purpose
  <label>/                      legacy only -- see below
```

**Named by hash, not by label** (decision 88). Decision 27 always said the
`sha256` is the identity and the label is an annotation, but the existing
implementation put the label in the directory name, which quietly made it
identity. That bit the first time a label had to change: `--force` replaces *by
label*, so re-capturing under a new name leaves two entries for one bundle, and
undoing a mislabelled capture meant hand-editing `index.json` and deleting a
directory inside the one place with no second copy.

So the label moves to a hand-maintained `overrides/versions.toml`, keyed by
`sha256`, with the Steam build id beside it -- the hash-to-version table the
maintainer asked for. Relabelling then edits one line and touches no archived
bytes.

**Add `archive relabel` and `archive forget`** so neither operation is ever a
hand-edit again.

`default.pak` is **not** a loose file. It lives inside `app.asar` at
`distBuild/static/game/lib/default.pak`, and `extract/pak.py:load_pak` already
reads it from there — do not reimplement that.

**A capture holds the derived JSON as well** (decision 97, answered 2026-08-26).
This reverses what this brief originally said. Decision 70's "no derived JSON"
and decision 90's "a capture is what our code produced at the time" cannot both
hold: an inputs-only capture has no at-the-time artefact, so every comparison
touching it is silently re-derived by today's code -- the normalised mode
decision 90 rejected -- and `formatVersion` would stamp nothing. Measured, the
artefacts cost **+25.7%** on a capture already accepted at 45.6 MB (12,343,765
bytes against 47,938,144). `changelog` still extracts from the archived bundle
when an artefact is genuinely absent, and on request for re-derivation.

## `blobs/` becomes a cache — this is the Task A14 half

Decision 86. `blobs/` held images because they were otherwise unrecoverable. With
paks kept they are recoverable, so it is no longer the only copy of anything.

- A **new** cache at `cache/blobs/` holds the decompressed bytes and is freely
  deletable. `archive/blobs/` itself is **frozen, not moved and not deleted**
  (decision 98, answered 2026-08-26). Decision 86 demoted it on the grounds that
  the paks make its contents recoverable; measured, only 1.20's pak is archived,
  and **76 blobs totalling 2,531,807 bytes belong to 1.19 and nothing else** --
  the *before* half of redrawn art, which is what the store was built for. It is
  grandfathered exactly as 2.28's derived JSON is.
- It is **rebuilt from the pak wherever a pak exists**, which from 1.21 on is
  every capture. For the captures that have no pak the cache is **seeded** by
  decompressing `archive/blobs/`, which is lossless and fully checkable: the
  archived filename is the packed hash, so the packed bytes verify before
  decompression and the picture verifies by decoding its IHDR after.
- **Fix the decompression while rebuilding.** `default.pak` stores assets
  compressed and `Pak.read()` returns what is stored, so a cached image must be
  decompressed to be what its extension claims. Check the magic and pass through
  anything that is not gzipped, rather than assuming.
- Verify by decoding: a test that reads a cached image's width and height out of
  its IHDR, not one that checks the first eight bytes.

### The question Task A14 raised, which survives

`extract/assets_pass.py` hashes what `Pak.read()` returns, so **the content hash
covers the compressed bytes, not the image.** A future build that recompresses an
unchanged image at a different setting would report a redraw that never happened.

Three options, and this one is genuinely open:

1. Keep hashing packed bytes. Smallest change; the cache key stops meaning "this
   image".
2. Hash the decompressed image. Correct, and every archived `_assets.json` hash
   changes — the one-time boundary decision 52 describes.
3. Keep the packed hash as identity and add an image hash beside it. The asset
   diff can then say whether the *file* changed or the *picture* changed, which is
   the more useful report.

Recommend the third. Ask before building.

## The archive is mixed, deliberately

`2.28`, `2.32`, `2.35` and `1.18` came from codefiles and have **no bundle and no
pak**. They keep their derived JSON, because it is all they have and decision 71
says nothing is deleted.

So the archive holds two shapes at once, by design. `index.json` must say which
shape each entry is, and every reader must handle both — the case decision 36's
"a capture records what it lacks" was written for. Verify that rather than
assuming it.

**Two pieces of this task were done by hand on 2026-08-26**, before the task ran,
because both were time-critical. Neither is yours to redo; both are yours to
subsume:

- **1.20's bundle and pak are already archived**, at exactly the layout below:
  `archive/bundles/25daf0ee63c5.js.gz` (4.5 MB, 5.6:1) and
  `archive/paks/25daf0ee63c5.pak` (43.4 MB). The round trip was verified. Your
  `capture` must produce the same files for the next build and must not
  duplicate these.
- **1.19's `data.json` was re-derived** and `index.json`'s `repositories` for
  1.19 corrected from 61 to 68. `archive/1.19/PROVENANCE.md` records what was
  re-derived and what could not be; **fold it into `index.json` and delete the
  file.** The at-capture originals are in `.rederive-backup/1.19-at-capture/`
  (gitignored) — leave them until the maintainer has an off-machine backup.

**Only the currently installed build can be back-filled.** Measured
2026-08-26: no bundle or pak is archived for any capture, and Steam has already
overwritten 1.19 with 1.20. So 1.19 can never be re-derived — only re-exported
from the surviving `sections/1.19/`, which is old-code output for the extraction
half of the pipeline. 1.20's inputs were back-filled by hand on the day, so
the standing rule is what you build: **every capture archives its inputs,
automatically, with no flag.** Re-deriving an old capture is the maintainer's
call, made when a comparison needs it (decision 90). Leave every
capture's derived JSON alone rather than deleting the only copy of something
during a change to how copies are kept.

Every patch that lands before this task does is another capture that can never be
re-derived. That is the whole reason it is next.

## Extraction on demand, and re-derivation

`changelog` reads four artefacts per side. With inputs-only captures it must
produce them:

1. If the derived artefact is on disk, use it.
2. Else if a bundle is archived, extract and export from it, then use that.
3. Else say what is missing and which command produces it — the existing
   `MissingArtefact` path.

**Decision 90 gives that same machinery a second reason to run.** An archived
artefact is what our code produced at the time and is never rewritten. So when
our own models change, an old capture's artefact goes stale relative to a new
one, and the diff reports our change as the game's. Measured: 1.19 → 1.20
reported `CardRepo: +1 ~272`, `category: null -> Blunder Hills`, because Task 4
added that field after 1.19 was archived. The game changed one card.

The fix is **re-derivation, not rewriting**: run step 2 deliberately on both
sides, from their archived bundles, with today's code, into the cache outside
`archive/`. Add the switch that asks for it — `changelog --rederive` or
equivalent, name it as you see fit.

**The report must say which mode produced it.** Two at-the-time artefacts answer
"what changed between these builds as we saw them"; two re-derived ones answer
"what changed in the game". A reader who cannot tell which they are holding makes
exactly the mistake this came from. Print it in the header, both in the CLI
report and the app's changelog view.

Better still if it can tell the reader *when* re-deriving would help — the two
captures were produced by different code — but only if that is cheap to know.
Do not invent a code-version stamp for it without asking; recording one in the
index is a reasonable thing to propose, not to assume.

**Cache what step 2 produces, and not inside `archive/`.** Re-extracting 23.5 MB
of JavaScript to answer the same question twice is waste; putting the answer in
`archive/` puts regenerable data back into the one directory that has no second
copy, which is the whole thing decision 50 avoided.

## Build `release`, and the format version — decisions 95 and 96

This is here rather than in its own task because it touches `index.json` and the
re-derive path, both of which you are already rewriting. **It also unblocks every
other task**: step 7 of the dispatch template now ends `python -m idleonwikibot release`,
and until that command exists every worker has to stop and say so. You are the
bootstrap.

**`python -m idleonwikibot release`**, run on `main` after a merge:

1. Read every fragment in `changes/` (format in `changes/README.md`).
2. Take the highest `bump` across them — `minor` beats `patch`.
3. Bump `[tool.idleonwikibot] version` in `pyproject.toml`; bump `format_version`
   too if any fragment says `format: true`.
4. Prepend an entry to `RELEASES.md` with the date, the version, and the
   fragments' bullets. Do not rewrite what is already there.
5. Delete the consumed fragments, and commit that as its own commit on `main`.
6. **Refuse to run on a dirty tree, or with no fragments.** Both mean something
   went wrong upstream, and inventing a release is worse than stopping.

**The format version** (decision 96) is stamped into each capture's `index.json`
entry at capture time, from `pyproject.toml`. Every existing capture is stamped
**0** — provenance unknown. Then: **a comparison between two captures with
different format versions says so in its header and points at re-derivation.**
That is the whole payoff. Without it, the next model change produces another
`CardRepo: +1 ~272` and someone has to notice by eye.

Your own fragment is the first one `release` ever consumes, so run it on
yourself. If it cannot handle its own release, it will not handle anyone else's.

## Scope

- `store/capture.py` stores the gzipped bundle and the raw pak.
- `store/entry.py` and `index.json` record which artefacts an entry holds.
- `store/blobs.py` moves out of `archive/`, rebuilds rather than migrates, and
  decompresses.
- `store/report.py` gains the extract-on-demand path.
- `archive list` shows what each capture holds, so the mixed shapes are visible.
- `cli release`, `pyproject.toml`'s two version fields, `RELEASES.md`, `changes/`.
- `index.json` gains `formatVersion`; every existing entry is stamped `0`.
- **Delete nothing that exists.** Decision 71 keeps all four legacy captures.

## Open questions — all three answered 2026-08-26

| Question | Answer |
| --- | --- |
| Which of the three hash options? | **Both** (decision 91). Packed hash stays the identity, so no archived `_assets.json` changes; the image hash goes beside it and lets the diff say whether the *file* or the *picture* changed. |
| Where does the rebuilt blob cache live, and is it gitignored? | **Anywhere** (decision 92) — it is a cache. But a per-version export of the images under human-readable names is now required; see below. Both gitignored. |
| Does `update` still write `exported/` as it does now? | **Yes**, unchanged. This task is about what the archive keeps, not what the pipeline emits. |

**Answered 2026-08-26, with evidence** (decision 99). A display name is not a
usable key: measured on 1.20, **352 display names are shared by 1,566 images** --
`DONTFILL` alone covers 278. The bare internal filename *is* unique, **0
collisions across all 17,440 images**, and every image is a `.png`.

So the export writes `<displayName>.png`, disambiguated on collision as
`<displayName> (<internalName>).png`, and the **76.1% with no display name fall
back to the internal name alone**. Mirroring the pak path was rejected: **16,477
of 17,440 images live in `assets/data`**, so it is one flat directory either way,
merely with longer names.

Two further answers taken the same day:

- **`overrides/versions.toml` is written by `capture` and hand-maintained
  thereafter** (decision 100). Otherwise patch day stops being one command.
- **`archive forget` never deletes an archived input unless `--inputs` is
  given** (decision 101). An entry and a derived directory regenerate from the
  bundle; the bundle regenerates from nothing.

## Export the images under human-readable names

Decision 92. The store and the export are different things and both are needed:

| | Keyed by | Deduplicated | Gitignored | For |
| --- | --- | --- | --- | --- |
| the store | content hash | across every version | yes | keeping art a patch has since redrawn |
| the export | the asset's name | no, one per version | yes | looking at, and the wiki |

A hash-named file is unusable by a person; a name-keyed directory cannot
deduplicate or survive a rename. Neither replaces the other.

`exported/` is already gitignored, so the export belongs under it and inherits
that. Write real PNGs — this is where decision 86's decompression has to be
right, and where it will be obvious if it is not.

## Acceptance

- A new capture stores `bundles/<short-hash>.js.gz`, `paks/<short-hash>.pak`
  **and** its derived JSON (decision 97). The label appears in
  `overrides/versions.toml`, written by `capture` and editable by hand.
- `archive relabel` changes a label without touching an archived byte, and
  `archive forget` removes a capture without a hand-edit.
- Every cached image opens as the format its extension claims, proved by decoding
  its dimensions.
- `changelog` between 1.18 and the newest capture works across the mixed shapes.
- Against an inputs-only capture, `changelog` extracts on demand, caches outside
  `archive/`, and is fast the second time.
- `capture` archives the inputs every time, with no flag to remember.
- Re-deriving both sides of 1.19 → 1.20 is **not** possible (1.19 has no bundle),
  and the tool says so plainly instead of half-doing it. Prove the re-derive path
  on a pair that does have both, capturing the next build if that is what it
  takes.
- Every named asset appears in the image export as a real PNG under its own name,
  proved by decoding. The unnamed 72.7% appear under a stated, unique fallback.
- An asset whose packed bytes change but whose picture does not is reported as
  unchanged art, which the packed hash alone cannot do.
- Every report states whether it compared at-the-time or re-derived artefacts.
- `python -m idleonwikibot release` consumes its own fragment and produces 4.1.0, or
  whatever the levels come to — assigned by the tool, not typed by hand.
- `release` refuses a dirty tree and refuses an empty `changes/`.
- A comparison across differing format versions warns in its header; one within
  the same format version does not.
- `archive list` shows what each entry holds.
- Nothing existing is deleted; `archive/` gains no regenerable data.
- Tests, ruff, mypy clean.
