---
task: architect
bump: patch
format: false
---
- Fixed the dispatch template's branch step, which was losing workers their
  branch: branching is now its own step, the command is idempotent, and the
  commit step refuses to run on `main`.
- Added "read narrowly" to step 1 - the source is ~293,000 tokens and was the
  read-in nobody had measured.
- Recorded decisions 110, 111 and 115.
