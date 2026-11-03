# Task T2 — One generated folder, in main's checkout; a branch writes only its own overlay

**Model:** Opus · **Effort:** `high` · **Size:** L — a path resolver every command and test goes through. About 65 files reach for the generated roots, and 8 more build `"generated"` paths by hand.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-11-03: IdleonWork reached about 127 GB. Main's `generated/` is 21.2 GB, `wt-W121`'s is a second full copy at 19.9 GB, and every worktree builds its own. Asked for "one source of generated, without links that would cause you to delete them, and for them to not be git tracked". Choices made:

- **Where it lives:** main's checkout `generated/`. Every worktree reads it in place, the way `archive-old/` is read today (`paths.old_archive_root`, `IDLEON_OLD_ARCHIVE`). There are no junctions or symlinks anywhere.
- **A branch's runs:** a worktree writes only what it rebuilds, into an overlay of its own inside main's generated folder (`generated/branches/<branch>/`). It reads everything else from the shared folder. Main's output is never overwritten by a branch. An overlay is removed with its branch at merge, by name and never in bulk.
- **Tracking:** `generated/exported/latest/` stays tracked as the reviewable copy of the newest build's export. Everything else under `generated/` stays untracked, as it is now (`history/` included: untrack it).

## The work

1. **`paths.py`:** `GENERATED_ROOT` becomes the main checkout's `generated/`, with an environment variable to point elsewhere (the `IDLEON_OLD_ARCHIVE` pattern). Add the overlay root for the running branch (none on main).
2. **One resolver for reads and writes:**
   - A read looks in the overlay first, then the shared folder.
   - A write from a worktree goes to the overlay.
   - Every reach for `GENERATED_ROOT`, `SECTIONS_ROOT`, `EXPORTED_ROOT` and `CACHE_ROOT`, and every hand-built `"generated"` path, goes through it.
   - A guard test fails on a new hand-built generated path.
3. **The tracked `latest/`:** decide which checkout's copy is written (main's tracked files, or the branch's own checkout so its diff shows in its commits) and say why in the docs. `history/` is removed from git's index; the files stay.
4. **Existing tools:**
   - `output_compare`'s scratch trees and the facts history already point at main.
   - "Worktree builds write into main's generated" stops being a hazard once branch writes land in the overlay.
   - The app's job logs and run log stay main's.
5. **Docs and rules:**
   - `docs/` and `CLAUDE.md`'s layout line updated.
   - `.claude/WORKER.md`: a worktree has no `generated/` of its own; its runs fill its overlay.
   - Remove a worktree's own `generated/` only after the code reads main's. That removal is listed by path in the change note and done at merge with the maintainer's go, never in bulk.

## Added 2026-11-03: the re-derived cache, kept once and lean (the maintainer)

A build's game data is about 20 MB, but its `generated/cache/rederived/<hash>/` entry is about 178 MB:

| Part | Size |
| --- | --- |
| `find.sqlite` | 69 MB |
| TypeScript exports | 34 MB |
| `data.json` | 21 MB |
| exported JSON, Markdown, assets and rules | ~40 MB |
| `sections/` | 12 MB |

W121 re-derived all 228 builds into its own worktree (44 GB), while main's cache holds 19. The format version (20) is unchanged; the history pages simply need every build.

- **TypeScript is written for the newest build only** (the maintainer). `export`, re-derive and output-compare write no `ts/` for any other build: the default turns, not a flag each caller remembers. The `ts/` already in older builds' exports and cache entries is removed by the rule that names them.
- An entry keeps only what its readers need: no search index unless a reader needs one. Check `core/store/rederive.py` and every reader of the entry first.
- Entries live once, in the shared cache. A branch that re-derives with the same format and renderer versions writes to the shared cache, since the stamp makes the entry the same whichever branch built it. Only an entry with a different stamp goes to the overlay.
- **Compressed, and each thing kept once.** Measured on one build:
  - `data.json` is 20.5 MB, every repository's rows as indented JSON, and gzips to 1.3 MB.
  - `exported/` (without the index) is 39.5 MB and gzips to 2.8 MB; it holds the same rows again, one file per repository.
  - `sections/` is 11 MB and gzips to 1.2 MB.

  So each build's text is about 73 MB that gzips to about 5.7 MB. Rules:
  - The cache keeps one copy of the rows. Choose `data.json` or `exported/` by what readers use.
  - It is stored gzipped (`.json.gz`), read through one opener in `core/store`. A guard test fails a reader that opens an entry file directly.
  - `find.sqlite` (69 MB) is built only for the build the app is searching, on demand, and is never cached per build.

  Target: a cached build at about 6 MB, all 228 in about 1.5 GB instead of 44 GB. Apply the same to main's `generated/sections` and `exported` where only the bot reads them. Keep `exported/latest`, tracked and readable, as plain JSON.
- The `.building-*` leftovers of interrupted runs (four in main's cache today) are removed by the rule that names them, never by a directory sweep.

## Order, and nothing re-derived

- **Part A, now:** the one shared folder read in place, branch overlays, TypeScript for the newest build only, the search index built when needed, and compressed `sections`/`exported` on main.
- **Part B, after W121 merges:** compressed cache entries kept once. W121 is rewriting the re-derived cache's stamp (a fingerprint per stage instead of one code digest) in `core/store/`. Part B builds on W121's stamp, never beside it. Until W121 is on main, Part B is the only piece of this task that waits.
- **Nothing is re-extracted or re-derived.** Existing entries and folders are converted where they stand: their JSON gzipped, `ts/` and `find.sqlite` removed, and the stamp carried over unchanged, since the content is the same. A converted entry is checked against its source before the original is removed. The 228 builds W121 re-derived (in `wt-W121`, moving to main after W121 merges) are converted, not rebuilt.

## The newest build stays as it is (the maintainer)

The newest build is never compacted or cached. Its `sections/`, `exported/<version>/` and `exported/latest/` stay plain, uncompressed JSON, with TypeScript and the search index, exactly as today. `latest/` stays tracked. Compression, removing TypeScript and the on-demand index apply only to older builds. When a new build arrives, the one it replaces becomes an older build and is compacted then.

## Acceptance

- A fresh worktree runs the pages and tests without building a `generated/` of its own.
- A branch's rebuild leaves main's files byte-identical.
- Removing a worktree cannot reach the shared folder.
- No link anywhere under IdleonWork.

**CHECK, DON'T RECALL.**
