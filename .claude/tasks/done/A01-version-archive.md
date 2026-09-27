# Task A01 — Version archive

**Priority: highest.** Every patch that lands before this exists destroys history
that cannot be recovered.

**Status: DONE 2026-08-25.** Left `store/`, `archive/` with five captures, and
the `update` / `archive` / `changelog` commands.

**Originally:** unblocked. All five open questions were answered on 2026-08-24,
plus a
sixth that arose from checking the Task A05 image proposal, and a further six that
surfaced while implementing. The answers are recorded as decisions 25–37 in
`.claude/context/decisions_log.md` with the reasoning; this brief has been
rewritten to match them. Do not reopen them.

## Problem

The maintainer: *"We also have to figure out a way to store the split jsons per version as I
want to just run a command of get the N from the latest, compare to the last."*

Three of the four diffs read files that `.gitignore` throws away, and Steam
overwrites the bundle in place. Once the game updates, the previous build is gone.

## Requirements

1. Capture, per version, everything the four comparisons need — and nothing else.
2. Keyed on bundle `sha256`, because the game carries no version number.
3. Survive the bundle being overwritten. Capture happens at extraction time.
4. Re-running on an already-captured build must be a no-op that says so.
5. Tolerate a version with artefacts missing. This is not hypothetical: `1.18` has
   no `_assets.json`, and the historical codefiles (`2.28`, `2.32`, `2.35`) have
   neither assets nor an export. A capture that lacks an artefact records that it
   lacks it; a diff that needs a missing artefact says which command produces it.

## Precondition — this is not a git repository

There is no `.git`. The `.gitignore` at the root describes rules nothing is
enforcing, and the `!sections/*/_manifest.json` exception it claims preserves
history preserves nothing — those files survive because nobody has deleted them.

`git init` is part of this task and has been done: one commit, `main`, no
remote, nothing pushed.

**The archive itself is not in it.** Decision 50 supersedes 25, 34 and 35: the maintainer
chose a local archive after it had been built and committed, so `archive/` is
gitignored and the repository holds only the code. The measurements below still
stand and are why the archive is raw JSON rather than gzipped, but the git cost
they were weighing is no longer being paid at all -- the repository is 300.79 KiB
instead of 41.13 MiB.

The consequence to keep in view: `archive/` is now the only thing here with no
second copy. `sections/` and `exported/` are gitignored too, and rebuild from the
installed game with two commands. A capture rebuilds from nothing.

## Storage — raw JSON, committed

The archive is stored **uncompressed**. The original brief proposed per-file
gzip; measured, that is the worse option even before decision 50 took it out of
git -- two versions cost 364 KB marginal as raw JSON against 572 KB gzipped,
because consecutive builds are near-identical and git deltas them while a gzip
stream defeats delta compression. Raw is readable, and now that the archive is
local (decision 50) the only remaining cost is working-tree size, which is
accepted.

The Python package that manages it is `store/`, not `archive/` -- the two cannot
share a directory name, and the data keeps the name a human types (decision 32).

```
archive/
  index.json
  <label>/
    manifest.json      section inventory              173 KB
    assets.json        asset list + content hashes  2,430 KB
    rules.json         deciphered logic               495 KB
    data.json          every keyed repo, merged     4,745 KB
  blobs/
    <aa>/<hash>.png    one copy of every distinct image ever seen
```

An absent artefact is recorded as `null` in `index.json`, never as `0`. A zero
that means "not captured" and a zero that means "captured, and empty" are
different facts, and only one of them is a number.

Sizes are measured on 1.19, not estimated. Raw total per version is 7.8 MB;
gzipped it would be 869 KB, which is what the earlier numbers in `current_state.md`
refer to.

`index.json` is the register of what exists:

```json
{
  "versions": [
    {
      "label": "1.19",
      "sha256": "1251d9b28be3...",
      "steamBuild": "23860451",
      "captured": "2026-08-24T13:09:00",
      "sections": 307,
      "repositories": 61,
      "assets": 17936,
      "rules": 994
    }
  ]
}
```

Order in `index.json` is capture order, which is what "the last one" means. **Do
not sort by label.** The labels are hand-supplied and do not sort: `sections/`
already holds `1.18` and `1.19` beside `2.28`, `2.32` and `2.35`, two different
numbering schemes in one directory.

### Merging the keyed exports

`exported/<v>/repo/` is **61 JSON files in 8 category directories**, totalling
6.4 MB pretty-printed. An earlier draft of this brief said ~250 files; that was
wrong. Merged into one object keyed by repository name and written without
indentation it is 4.7 MB, and it is one open instead of 61.

Settled as decision 33. The merged object is keyed by the **category-relative
path** -- `Worlds/6/JadeUpgradeRepo`, not `JadeUpgradeRepo` -- because the stem
alone drops the category that `RepoDiff.category` wants, and the relative path
splits back into the two fields exactly. `_keyed_exports` was keyed by stem and
derived the category as `path.parent.name`, which is wrong for a nested one:
`Misc/Equinox/DreamChallengeRepo.json` gave `Equinox` and lost `Misc`. Both
shapes -- an archived `data.json` and a live `exported/<v>/repo/` directory --
now produce the same relative-path keys.

It is written with the project's own `compact()` encoder rather than minified.
Measured over a 1.18-then-1.19 commit pair, `compact()` costs 11 KB more per
version in git history than minified (380,807 against 369,365 bytes marginal) and
7.07 MB of working tree against 4.86 MB. That buys an archive that diffs the same
way the export it mirrors does, which is what decision 25 committed it for.

### Images — a content-addressed blob store

Per decision 30. `blobs/<hash>.<ext>` holds one copy of every distinct image the
archive has ever seen, under the content hash `_assets.json` already records. Any
version's bytes are then reachable from the hash in that version's manifest.

This replaces the scheme in Task A05, which proposed archiving "the images that
changed in this capture". That does not work: those bytes come from the *current*
pak, so they are the *after* image, and the *before* belongs to a pak Steam has
already overwritten. It would have shown after-only images while appearing to show
a comparison.

Measured on 1.19: 16,232 distinct image blobs, 38.6 MB. That is a one-off seed at
the first capture; later captures write only blobs not already present. PNGs are
already deflated, so git cannot shrink this and the cost is permanent.

Blobs are sharded two hex characters deep and their bytes are verified whenever a
blob is already present, because the manifest's hash is `sha256` truncated to 16
characters and a 64-bit store that silently served the wrong image is the
plausible-looking value the first principle forbids (decision 34).

**Measure per-patch churn at the second capture and record the real number in
`decisions_log.md` under decision 30.** The "a few hundred KB per patch" figure in
circulation is an assumption — there has only ever been one asset manifest.

Sounds and music are 51 MB between them and no changelog shows them. Store images
only; if a non-image is ever wanted, that is a separate decision.

## Commands

```bash
python -m idleonwikibot update --label 1.20 [--force]
```

The one-command flow the maintainer asked for:

1. Locate the install, hash the bundle. `extract/source.py` already supplies both
   `sha256` and the Steam `build_id`; do not reimplement either.
2. If that `sha256` is already in `index.json` — print "already captured as 1.19"
   and stop, unless `--force`.
3. Extract, export, decipher logic.
4. Write the archive entry, and any image blobs not already in the store.
5. Compare against the **previous entry in capture order**, print the combined
   report, and write `docs/changelog/<label>.md` (decision 28).

`--label` is supplied by hand (decision 27). `sha256` is the identity; the label
is an annotation and the buildid is recorded alongside. A capture with no label
must fail loudly rather than inventing one.

```bash
python -m idleonwikibot archive list                             # what is captured
python -m idleonwikibot archive capture --version 1.18 --label 1.18   # import what is on disk
python -m idleonwikibot changelog [<old>] [<new>]                # defaults to the last two
```

`archive capture` imports a version that has already been extracted and exported,
without going near the Steam install. It is what puts the five versions already in
`sections/` into the archive (decision 37), and it is the only way an old build
gets in at all. `changelog` prints; only `update` writes
`docs/changelog/<label>.md`, so re-running a comparison cannot clobber the report
of a different patch. Pass `--markdown DIR` to `changelog` to write one anyway.

`changelog` is the four diffs in one report, in this order — inventory first,
because a new section means the bot is missing data, and that outranks a number
moving:

1. sections — what the bundle gained or lost
2. data — which rows and fields moved
3. logic — which rules changed
4. assets — what art was added, removed or redrawn

All four diffs already expose `render()` and `needs_attention`, so the combined
report can drive them uniformly. Their `render()` signatures differ (`limit`,
`fields`); do not paper over that with `**kwargs`. Task A03 will formalise the
shape — leave it discoverable, do not pre-build the protocol here.

## Settled — do not reopen

| Question | Answer | Decision |
| --- | --- | --- |
| Commit to git, or local? | `git init`; archive raw JSON, but local | 25, 50 |
| Full export or digest? | Full keyed export | 26 |
| Labelling | Manual `--label`, buildid recorded | 27 |
| Markdown changelog? | Yes, `docs/changelog/<label>.md` | 28 |
| Retention | All versions | 29 |
| Redrawn art | Content-addressed blob store, all images | 30 |
| Package name vs data directory | Code `store/`, data `archive/` | 32 |
| `data.json` encoding and keys | `compact()`, keyed by category-relative path | 33 |
| Blobs sharded and verified on write? | Yes | 34 |
| Archive in git? | **No -- `archive/` is local** | 50 |
| First commit | One: the source alone | 50 |
| mypy scope | Widened to `store`, `logic`, `export` | 36 |
| Back-fill scope | The five on disk; the 93 codefiles are a separate task | 37 |

## Acceptance

- `python -m idleonwikibot update` on an unchanged install prints "already captured" and
  exits 0 without rewriting anything.
- `python -m idleonwikibot changelog` with no arguments compares the last two captures.
- Round-trip test: archive a version, delete `sections/` and `exported/`, and the
  four diffs still run against it.
- A capture missing an artefact is readable, and a diff that needs the missing one
  names the command that produces it rather than reporting no changes.
- An image blob already in the store is not rewritten, and the capture says how
  many blobs were new.
- Tests for: capture, no-op re-capture, `--force`, capture-order ordering with
  labels that do not sort, and a version whose artefacts are missing.

## Found while implementing

- **`sections/2.32/_manifest.json` records no `sha256`.** `extract_bundle` sets
  `sha256=""` when handed a bare `Path`, and the report writes `None`. Since the
  hash is the archive's identity, capture refuses that version and says to
  re-extract it. Fixed by re-extracting from `codefiles/idleon2.32.txt`.
- **The asset diff's names survive in the archive without archiving `list/`.**
  `load_names` reads `exported/<v>/list/Misc/AssetRepo.json`, but `AssetRepo` is
  keyed by `path` and its keyed and ordered exports are identical -- 17,936 rows
  each, 4,580 named, no placeholders -- so the merged `data.json` already carries
  them.
- **93 historical bundles still exist on disk.** See decision 37. The archive
  could be back-filled to May 2021, without assets, as its own task.
