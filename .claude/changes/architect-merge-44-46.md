---
task: architect
bump: patch
format: false
---
- **Task 46 folds into Task 44** (decision 94), because they collide rather than
  because both are tidying: **49 of the 80 files in `tests/` carry the narrative**
  the docstring sweep strips, and the suite half restructures `tests/`.
- Measured for the suite half: **2,173 tests take 213s and 1,931 of them take
  34s.** One test parametrises over all **50 captures** (~57s, **+1.1s every
  patch day**) and its docstring calls that growth a feature -- it was written
  when the archive held one capture.
- `pytest-xdist` approved, on 24 cores. The rule that follows: **parallelism is
  lossless and sampling is lossy, so parallelise first and only sample what is
  still slow.**
- One constraint covers both halves: **remove the weight, keep what it was
  carrying.** Nothing is deleted until it exists somewhere else, and nothing is
  made faster by making it assert less.
