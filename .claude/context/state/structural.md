# Structural debt, and what the workers found

Measured, not estimated. Re-measure before trusting it.

## Structural debt, re-measured 2026-08-25 (after Task 03)

The pre-Task-01 table that used to sit here has been deleted rather than
annotated: three of its seven rows named modules that no longer exist, and a
table of solved problems reads as a list of open ones.

| | 2026-08-23 | 2026-08-25 |
| --- | ---: | ---: |
| Python files | 225 | **251** |
| Lines | 14,801 | **19,686** |
| Functions over 40 lines | 20 of 530 | **36 of 1,117** (3.2%) |

The share over 40 lines has gone 3.8% -> 2.8% -> 3.2% while the codebase grew by
a third. Tasks 04 and 09 removed the two worst functions; Tasks 09, 10 and 03
added new ones. Nothing here needs tearing up.

Longest functions now:

```
228    0 br  cli.py:483                   build_parser            -> Task 02
115    0 br  cli.py:723                   _add_archive_commands   -> Task 02
 81   19 br  tools/port.py:452            emit                    -> Task 08
 76   15 br  tools/port_coverage.py:342   render
 70    6 br  store/capture.py:128         capture                 -> Task 08
 68   12 br  store/capture.py:249         _store_images           -> Task 08
 67    3 br  store/update.py:60           run_update              -> Task 08
 66   15 br  tools/asset_families.py:372  write_report            -> Task 08
 63    9 br  repos/misc/asset_repo.py:61  build
 60   17 br  tools/port_coverage.py:226   classify
```

Resolved since the last measurement:

- **`tools/port.py:survey`, 104 lines and 37 branches** -- the worst function in
  the tree at every previous measurement -- is gone. Task 09 restructured it to
  52 lines and 7 branches. `emit` at 81/19 inherits the title.
- **`extract/runner.py:extract_bundle`, 101 lines** -- gone. Task 04 split the
  module 403 -> 115 lines across five passes.
- **`logic/diff.py`, 374 lines doing three jobs** -- gone. Task 03 moved it to
  `diff/logic.py` (242) with the tokeniser in `diff/tokens.py` (79) and the
  canonicaliser in `diff/canonical.py` (249).

Still open, and named here so it is not lost: **`logic/rewrite.py:_collect_inlinable`,
45 lines and 17 branches.** It was Task 04's deferred rider, held back so 04 could
run beside Task 06. Neither picked it up afterwards. It belongs to Task 08.

`cli.py` is now **848 lines**, up from 538, and is the last untouched hot spot.
Task 02 is the most overdue thing on the board.
