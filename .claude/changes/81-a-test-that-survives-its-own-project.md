---
task: 81
bump: patch
format: false
renderer: false
---
- **A repository whose rows never pair no longer passes by saying nothing.**
  When no row pairs, no field is compared, so nothing reaches `changed` and
  nothing reaches `gone` -- and a repository nobody can compare looked exactly
  like a repository with nothing wrong. `BubbleRepo` (244 rows against the
  fork's 6) and `TalentTreeRepo` (46 against 35) were both in that state.
- **`unpaired` is a third kind of declared difference**, keyed by repository
  because there is no field to name, declared and going stale like the other
  two. The complaint carries both row counts: "the rows do not pair" without
  them says nothing anybody can act on.
- **`Verdict` carries `ours_rows` and `theirs_rows`**, both defaulting to the
  number paired, so every existing caller means what it meant.
- **The guard is not weaker.** A field that keeps its name and changes what it
  holds still fails undeclared -- the `BuildingRepo.bonus` case -- and a field
  renamed with its values intact still needs no entry, which is the case that
  had to stay free because naming an unnamed column is what this project does.
  Both are now held by a test rather than by inspection.

7 tests in the file become 14, checked against the real trees as well as
fixtures. **`main` is green** without a prose reason written for Task 70's
renames, which was the point.

Written by the architect at merge from the branch's own commit message: the
task did not write one, which step 9 asks for.
