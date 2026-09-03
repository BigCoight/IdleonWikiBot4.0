---
task: 75
bump: patch
format: false
renderer: false
---
- A capture whose `_resources` predates the fields the reader needs now
  **refuses**, naming the capture, the section and the one command that brings
  that capture current. It used to answer: each record's own id read back as
  text, `'f'` where the answer is `Scenery2` and `'k'` for `GrassMaps`, with
  nothing raised and no count moved.
- **The typecode fallback is deleted.** It was a second reader of one section,
  and reading a build's table by another build's key is what produced those
  names -- a typecode is a position in the build's own type list, not a fixed
  number.
- **`formatVersion` cannot make this judgement**, so nothing is compared against
  it. It is stamped when a capture is *taken*: all five captures stamped with
  the current number held the older shape, having been captured hours before the
  extractor changed, so a comparison would have called five stale captures
  current.
- **Nothing is bulk re-derived.** All 46 older captures keep their bundle and
  pak, so any one of them is one command away when it is actually needed.
- `test_every_registered_repository_builds` reads a repository's problem **off
  the problem** rather than off how far the warning list moved. A repository is
  built once per version and cached, and `BonusRepo` sweeps the loader and
  builds all 177 first, so the count had stopped measuring anything: it called
  `CompanionRepo` silent on 46 captures where it had recorded 49 problems saying
  exactly why. **A table that is legitimately shorter on an older build was
  deciding whether the suite was green.**
- **The newest capture is the archive's own newest.** The test fixture dated
  captures from the transcribed manifest list, and the five newest record no
  manifest, so `1.20d` sorted below `1.19b` and every test drawing on it was
  checking a build five older than the one it named.
- A capture that cannot answer **skips** with the refusal as its reason, rather
  than failing. The corpus being old is not a fault in the code under test.

`format` measured: the same capture re-extracted with this branch reproduces
**319 of its 320 section files byte-for-byte**, `_manifest.json` among them. The
one that differs is `_resources.json`, which is Task 61's change and is declared
in Task 61's fragment.

`renderer` measured: nothing under `core/logic/` is touched and no section the
deciphered logic reads changed.

The export is unchanged wherever it can be produced at all: on a capture that
can be read, **17,908 `AssetRepo` rows, 0 added, 0 removed, 0 changed**. What
changes is only what happens for a capture that could not be read honestly.

Verified against `main`'s 51 captures rather than the worktree's own tree, which
holds none: **3,026 passed, 2 skipped, 0 failed**, from 54 failing. Test count
3,026 -> 3,028.
