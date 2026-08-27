---
task: 31
bump: patch
format: false
---
- The 30 tests reading the real, installed corpus no longer hard-code `"1.19"`.
  A session-scoped fixture, `tests/conftest.py:newest_capture_label`, asks the
  archive for its most recent capture's label instead, so a future capture
  loss or relabel costs test data, not thirty broken tests.
- Every pinned number was re-measured against `1.20a` rather than adjusted:
  all of it held (World 6's row counts and field values are unchanged from
  1.19), so no assertion changed and none was weakened.

`format: false` — no exported field, key or type changed; only test fixtures
moved.
