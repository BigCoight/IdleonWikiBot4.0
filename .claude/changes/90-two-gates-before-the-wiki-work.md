---
task: 90
bump: minor
format: false
renderer: false
---
- The bot can now set a subject's presentation pages up itself. `wiki-pages`
  creates the modules and templates in `wiki/` that make the wiki read a
  subject's Cargo data, so the once-per-subject paste is a command rather than
  fifty-five files by hand. **Created, never edited**: a page already on the
  wiki is reported and left alone, because after the first write it belongs to
  whoever maintains it. `--overwrite` rewrites one anyway, for a template still
  being designed, and prints the diff of what it would replace first.
- `wiki-edit-once` edits **one article, once**, to swap a hand-written table for
  a call to the generated one. It writes no marker and records no ownership, so
  the article stays its editors'; it takes one page and one file and there is no
  way to give it a list. It refuses a page the bot already owns, a page that is
  not there, and a file that would blank one.
- How much of a page the project claims is now one thing rather than two.
  `Ownership` names the three that are real -- **owned** (marked, rewritten every
  run), **created** (marked, written once) and **handed over** (unmarked, written
  once, then somebody's) -- and the marker follows from it. The fourth
  combination, unmarked and rewritten, is a page claimed without saying so and no
  caller can ask for it.
- A handed-over page carries no marker, so the marker guard cannot be what stops
  an article being rewritten from `wiki/`. The bound is the namespace: nothing
  outside `Template:`, `Module:` and `Data:` may be named there, checked against
  the real folder rather than a fixture.
- `wiki/_pages.json` names each file's page, because a filename cannot be turned
  back into a title -- `_` stands for a colon, a slash or a space depending on
  where it falls. A test holds the manifest and the folder in step both ways.
- `credentials_home()` says it returns a file rather than the directory holding
  one. Read as a folder it produces `credentials.toml\credentials.toml`.

Measured against the live wiki, reading only: of the 55 pages in `wiki/`, **33
are already there and 22 are not** -- the NPC, quest and dialogue set that was
built and never pasted.

`format` and `renderer` are both false: no model changed and no exported artefact
moved. Nothing was uploaded by this task.
