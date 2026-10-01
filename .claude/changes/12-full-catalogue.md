---
task: 12
bump: minor
format: false
renderer: false
---
- **`sweep` walks the whole manifest list.** It no longer stops at the first
  build that states no version, and captures one.
- **Every build has a name.** A build published before the renumbering of
  6 November 2025 takes an `O`: `O1.91`, `O2.41`. A build stating no version
  takes its UTC publication date: `2021-04-02`, then `2021-04-02a`. The
  codefile rows become `O2.28`, `O2.32`, `O2.35`. Labels held outside a run are
  avoided, not counted from. After naming, `versions.toml` is put in
  publication order; a capture taken by `update` is dated by its capture time.
- **`Z.js` is read.** The bundle is `N.js` or, up to 2023, `Z.js`; an asar
  holding neither is refused rather than hashed whole.
  `extract/old_exporter.py` finds the older exporter's `__map_reserved` guard by
  its shape and binds it, so a `Z.js` extracts its definitions. An `N.js` has
  no guard and reads exactly as before.
- **Export tolerates old builds.** A repository is absent when it, or a
  required dependency, lacks a section, and the summary names the section. A
  `Repo | None` dependency is optional; `ItemRepo`'s set membership is.
  `export_all(tolerant=True)`, used only by `sweep`, records a repository that
  raises and goes on.
- **Items build on builds older than their side tables.** The NPC quests,
  weekly boss, Flurbo and skull shops, card drop chances, keychain bonuses,
  Slab order and map scenes are optional dependencies: `ItemRepo` builds 1,770
  items on January 2023 and 930 on April 2021, where it was absent.
- **`sweep` files a build before 1.00 in `archive-old/`** (`--old-archive-root`)
  and every other in `archive/`, skips a manifest either holds, and names each
  in its own table.
- **A recipe that is its own ingredient ends `AnvilRecipeRepo._totals`.** The
  6 July 2025 build's `FillerMaterial` hung `export`.
- **`sweep` always archives the bundle**, pak or no pak; `--version-table`
  names the table when code and archive are in different checkouts. A
  re-capture with no manifest id keeps the recorded one.
- **The catalogue:** 220 captures, every one with its bundle; every one of the
  225 listed manifests has a verdict in `docs/steam-catalogue.md`. The 53 from
  `1.00` on are in `archive/`; the 167 before it are a local copy in
  `archive-old/`, which git ignores and no test reads. `archive/index.json`
  regains 21 manifest ids a re-capture had written as `null`.

`format: false`: 1.21 exported with `main`'s code and with this branch's is
identical (330 repositories, 1,303 files, `diff -rq` empty); 1.22 extracted
with both is identical (316 files). `renderer: false`: no rendered logic text
moved.

**Merge note for the architect.** `archive-old/` (167 captures, 6.8 GB) is the
maintainer's local copy and is **never committed**. It sits untracked in the
main checkout; this branch adds `archive-old/` to `.gitignore`.
- Merge the branch first, so the ignore rule is on `main` before anything under
  `archive*` is staged. Do not `git add -A` or `git add archive*` before that.
- Leave `archive-old/` where it is: on disk, uncommitted, not moved or cleaned.
- Then commit only `archive/`: `index.json` (21 manifest ids restored) and the
  46 signpost `.md` files. `git status --short archive-old` must print nothing
  after the merge.
