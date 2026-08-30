---
task: architect
bump: patch
format: false
---
- Task 45 absorbs the two defects Task 43 found and was told not to fix: bare
  `logic` resolves the installed build by hash instead of the newest capture, so
  Rule 4 is implemented in five commands of six; and `sections-diff 1.20b 1.20c`
  prints `1.20a -> 1.20c`, the right comparison under the wrong name.
- Board tidied: the value check reads **973 of 1,070**, not the 865 it carried
  from before Task 37; a duplicated counters line removed; Task 44 unblocked.
