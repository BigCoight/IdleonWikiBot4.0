# Task 08 — Split `cli.py`, then clean the codebase

**Absorbs Task 02 (decision 94). Unblocked** — Tasks 03, 04 and 06 all landed,
and Task 02 was the only thing left in front of this one. Rather than spawn a
worker to do 02 and a second worker to read the same codebase again and sweep it,
this task does both, in that order.

**Step one: `.claude/tasks/02-cli-package.md`, verbatim.** `cli.py` is 848 lines
and `build_parser` is most of it. Land the package split, green, as its own
commit on your branch.

**Step two: the sweep below.** Do not start it until step one is green — the
sweep's whole premise is that the structural tasks have landed, and the split is
the last one.

**One thing to check before you begin:** Task 16 adds `archive relabel` and
`archive forget` subcommands. If it has landed, your split must carry them; if it
is in flight, say so and expect to merge `main` into your branch before you
finish. This is the one place on the board where two tasks touch the same
surface.

This is the sweep that happens
*after* the structural tasks land, not instead of them. Running it first would
re-do work those tasks are already scoped to do, and running it during them
guarantees conflicts in the same files.

The maintainer asked for a full codebase-wide cleanup and refactor on 2026-08-25.

## Measured first — the codebase is in better shape than "refactor" implies

Re-measured 2026-08-25. These numbers supersede the ones in `current_state.md`,
which predate `store/` and Task 06.

| | Then (2026-08-23) | Now |
| --- | ---: | ---: |
| Python files | 225 | **234** |
| Lines | 14,801 | **16,957** |
| Functions over 40 lines | 20 of 530 | **27 of 964** (2.8%) |

**97.2% of functions are under 40 lines.** This is not a codebase that needs
tearing up, and a worker who arrives intending a grand restructure will make it
worse. The job is a sweep for consistency and residue, plus a small number of
named hot spots — most of which other tasks already own.

Longest functions as measured:

```
228    0 br  cli.py:476              build_parser          -> Task 02
115    0 br  cli.py:716              _add_archive_commands -> Task 02
104   37 br  tools/port.py:138       survey                -> see below
101   10 br  extract/runner.py:156   extract_bundle        -> Task 04
 81   19 br  tools/port.py:270       emit                  -> see below
 70    6 br  store/capture.py:128    capture
 68   12 br  store/capture.py:249    _store_images
 67    3 br  store/update.py:60      run_update
 63   15 br  tools/asset_families.py:283  write_report
 55   16 br  extract/manifest.py:226 read_manifest
 55    8 br  repos/misc/asset_repo.py:53  build
 54   15 br  export/validate.py:61   compare_repo
```

Largest modules: `cli.py` **841** (was 538 — Task 01 added three commands and made
Task 02 more urgent), `logic/rewrite.py` 606, `extract/evaluate.py` 512,
`extract/runner.py` 403, `tools/asset_families.py` 396.

## What is in scope

Everything the other tasks do not already own.

1. **`store/`** — three functions over 60 lines (`capture`, `_store_images`,
   `run_update`). Written under time pressure at the end of Task 01 and never
   swept. The first candidate.
2. **`tools/port.py:emit`** — 81 lines, 19 branches, now the worst function in
   the tree. `survey` used to hold that title at 104 lines and 37 branches;
   **Task 09 already fixed it to 52 and 7** while rebuilding the coverage
   tracker, which also settled the question of whether this generator was
   throwaway — it is not, the port gap is roughly three times what the old
   tracker claimed. `emit` was left untouched.
3. **`logic/rewrite.py:_collect_inlinable`** — 45 lines, 17 branches, the
   densest function outside `tools/`. It decides which minifier temporaries can
   be substituted away, and the rule it encodes is already pinned by a test
   (`i++` counts as a write).

   **It arrived here by deferral and nearly fell through the floor.** It was
   Task 04's "also in scope" rider, held back on 2026-08-25 so 04 could run
   beside Task 06, which was rewriting that area. Task 04's brief says it
   "belongs to Task 08" if 06 does not take it. 06 did not, and this brief did
   not name it until the Task 03 residue sweep caught it unowned. Extract the
   "is this written more than once?" question into a named helper.

4. **`tools/asset_families.py`** — evidence-gathering and reporting are mixed in
   one module. Task 10 will lean on this.
5. **Consistency sweep across all 251 files.** This is the part that actually
   makes it read as one author:
   - `#:` attribute docs present where the standard says they should be
   - `--` for em dashes in Python comments; real em dashes in the markdown docs
   - module docstrings that say what the module is *for*, not what it contains
   - `Raises:` documented wherever a caller could be surprised
   - no `except Exception: pass`, no bare literals indexing a row
   - `X | None` rather than `Optional[X]`
   - test names that are statements about behaviour
6. **One repository per file, one model per file** — broken in five places,
   found by Task 09 while building the coverage tracker and measured again during
   the 2026-08-25 sweep:

   ```
   repos/world4/territory_fight_repo.py   TerritoryFightRepo + InfiniteTerritoryRepo
   repos/world7/orion_upgrade_repo.py     OrionUpgradeRepo + PoppyUpgradeRepo
   models/dungeons/keychain_bonus.py      two models
   models/world2/post_office_upgrade.py   two models
   models/world4/territory_fight.py       two models
   ```

   This is not only a style point. `tools/port.py`'s already-ported test matched
   *model module stems*, and these doubled-up files made it report three ported
   repositories as still outstanding. Splitting them makes the coverage number
   more accurate, so **coordinate with Task 09** — it owns that tracker.

7. **Dead code and stale references.** Names that survived a rename, imports
   nothing uses, docs pointing at files that moved.

## What is out of scope

- `extract/evaluate.py` (512 lines) and the node-dispatch bulk of
  `logic/rewrite.py`. One method per syntax node — long because the grammar is,
  cohesive, readable top to bottom. **Do not touch them.** This has been the
  standing position since the start and nothing has changed it.
- Anything Tasks 02, 03, 04 or 06 own. If one of those has not landed yet, leave
  its files alone rather than getting ahead of it.
- Behaviour. This task changes no output. Every export, every rule, every row
  identical before and after.

## The rule this task lives or dies by

**A refactor that changes behaviour is a bug with good intentions.** The pipeline
is the test: run a full extract, export and logic pass before and after, and diff
the results. They must be byte-identical. Say so in the report, with the row and
problem counts.

Where a change genuinely should alter output, it is not part of this task. Raise
it, and it becomes its own task.

## Open questions — ask before building

1. ~~**Is `tools/port.py` still throwaway?**~~ **Answered by events.** Task 09
   rebuilt it rather than retiring it, so it has a future and `emit` should be
   fixed like anything else.
2. **How far should the consistency sweep go?** A full pass over 251 files is a
   large diff that touches nearly everything and makes `git log` harder to read
   for a while. The alternative is sweeping only files another task has already
   opened. Recommend the full pass, once, now that git exists to make it
   reviewable.

## Acceptance

- Full pipeline output byte-identical before and after.
- No function over 40 lines outside the explicitly excluded modules, or a written
  reason for each that remains.
- Tests, ruff, mypy clean. Test count not lower than when the task started.
- `current_state.md`'s structural table re-measured and updated.
