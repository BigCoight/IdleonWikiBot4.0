---
task: 77
bump: patch
format: false
renderer: false
---
- **A test names the build it is about.** 170 tests across 8 files asked the
  archive for whatever capture was newest, which made each assertion a claim
  about an unknown corpus: the same line meant one build today and another after
  the next capture, and a build moving read as a bug in the reader.
- **A build that is not extracted here is a skip, not a failure**, which is what
  makes naming one safe. `conftest.extracted(label)` and `exported(label)` look
  one up and skip with the reason where it is absent.
- **Every skipped build is named at the end of the run**, with how many tests it
  cost and the command that brings it in. A skip nobody sees is worse than a
  failure: a checkout missing one capture otherwise stops checking twenty-odd
  things and still reports success. Read off the skip reports rather than a
  counter, because `-n auto` runs every test in a worker.
- **A fresh worktree now runs green and says what it did not check**: with
  `generated/` absent, 2,898 pass, 80 skip and two builds are named, where it
  used to be 13 failures with no explanation.
- `unread_sections.sections_read()` expanded a repository's declared prefix
  against `1.20a` whichever build it was asked about, so a report on any other
  build compared one build's prefixes with another build's tables and called the
  difference unread. `version` is a required argument of it and of
  `extracted_sections` now.
- `extracted_sections` returned an **empty set** for a build that was not
  extracted. That reads straight into *tables read of total* and makes a missing
  capture look like an extractor that wrote nothing; it raises instead, naming
  the command.

`format` and `renderer` measured: nothing under `core/logic/` is touched and no
module that writes a section is changed. The one production file this touches is
a report tool, which reads sections and writes markdown.

With every build present the suite is what it was: **3,026 passed, 2 skipped**.
The change is only in what happens when a build is missing.
