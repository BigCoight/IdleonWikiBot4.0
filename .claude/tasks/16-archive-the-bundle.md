# Task 16 — Archive the bundle, not what it generates

**Status: ready.** Decision 70 settles the shape; decision 71 settles the scope.
Do not reopen either.

## Why

Decision 50 kept the archive out of git because *"the package generates all the
data"*. Decision 70 follows that to its conclusion: if the outputs are generated,
the thing worth keeping is the **input**.

Measured on 1.19:

| | Size |
| --- | ---: |
| `N.js` raw | 23.5 MB |
| `N.js` gzipped | **4.2 MB** (5.5:1) |
| The manifest, rules and data it generates | 7.8 MB raw |

The bundle is **smaller than the artefacts it produces, and it produces them.**
The reverse is impossible — no set of derived JSON reconstructs the bundle. Every
argument the archive was built on gets stronger by storing the input instead.

## What a capture holds from now on

```
archive/
  index.json
  bundles/<label>.js.gz     4.2 MB   the input
  blobs/<aa>/<hash>.png              images, deduped by content hash
  <label>/                           legacy only -- see below
```

**Images stay.** A bundle cannot regenerate them: they need `default.pak`, which
is 41 MB, does not compress because its contents are already compressed, and is
only ever available for the currently installed build. That asymmetry is the whole
reason `blobs/` exists and decision 70 does not touch it.

**The derived JSON goes** for new captures. `changelog` extracts from the archived
bundle when it needs an artefact that is not on disk.

## The archive is mixed, deliberately

`2.28`, `2.32`, `2.35` and `1.18` came from codefiles and have **no bundle**. They
keep their derived JSON, because it is all they have and decision 71 says nothing
is deleted.

So the archive holds two shapes at once, and that is correct rather than
transitional. `index.json` must say which shape each entry is, and every reader
must handle both. Task 01 already built "a capture records what it lacks"
(decision 36) — this is the case that requirement was written for. Verify it
rather than assuming it.

**1.19 is the interesting one.** Its bundle is still installed, so it can have
both. Capture its bundle; leave its derived JSON alone rather than deleting the
only copy of something during a change to how copies are kept.

## Extraction on demand

`changelog` between two versions currently reads four artefacts per side. With
bundles-only captures it must be able to produce them:

1. If the derived artefact is on disk, use it.
2. Else if a bundle is archived, extract and export from it, then use that.
3. Else say precisely what is missing and which command would produce it — the
   existing `MissingArtefact` path.

**Cache what step 2 produces.** Re-extracting 23.5 MB of JavaScript for every
comparison is minutes of work to answer the same question twice. Where the cache
lives — `sections/<label>/` beside the live extraction, or somewhere under
`archive/` — is yours to decide; say why.

**Do not let step 2 write into `archive/`.** The archive holds inputs and images;
a cache is neither, and mixing them puts regenerable data back in the one
directory that has no second copy.

## Scope

- `store/capture.py` stores the bundle, gzipped, named by label.
- `store/entry.py` / `index.json` record which artefacts an entry actually holds.
- `store/report.py` gains the extract-on-demand path above.
- `archive list` shows what each capture holds, so the mixed shapes are visible
  rather than surprising.
- **Do not delete any existing capture's data.** Decision 71 keeps all four.

## Open questions — ask before building

1. **Where does the on-demand extraction cache live**, and is it gitignored? It
   is regenerable, so it should not be anywhere precious.
2. **Does `update` still write the derived JSON to `exported/` as it does now?**
   The live export is what the wiki and the TypeScript build read, so it is
   presumably unchanged — this task is about what the *archive* keeps, not what
   the pipeline emits. Confirm that reading is right.

## Acceptance

- A new capture stores `bundles/<label>.js.gz` and no derived JSON.
- `changelog` between 1.18 and 1.19 still works, across the mixed shapes.
- `changelog` against a bundles-only capture extracts on demand, caches, and is
  fast the second time.
- `archive list` shows what each of the five entries holds.
- Nothing existing is deleted, and `archive/` gains no regenerable data.
- Tests, ruff, mypy clean.

## Depends on

**Task 14 first.** It is already migrating every blob in `archive/`, and two
tasks rewriting that directory at once is how the one thing with no backup gets
lost.
