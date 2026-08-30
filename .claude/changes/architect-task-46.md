---
task: architect
bump: patch
format: false
---
- Added Task 46. Measured: **2,173 tests take 213s and 1,931 of them take 34s**.
  Fewer than 60 tests are 90% of the runtime.
- The largest single item grows on its own: `test_export` parametrises over every
  capture -- 50 today, ~57s, **+1.1s every patch day**. Its docstring calls that
  growth a feature; it was written when the archive held one capture.
- The hard constraint: **no test may be deleted or weakened to be faster.** The
  slowest test is the one decision 140 credits with catching 58 sheets named
  after the wrong monster.
