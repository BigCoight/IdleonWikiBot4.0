# The app's jobs, progress, navigation and commit button

Decided with the maintainer, 2026-10-14, on real input (`update`'s progress
calls in `core/store/update.py`; `git status` and HEAD `10a93ee9` in main).

- **A command reports progress through `core.cli.progress`: `stage`, `counter`
  and `note`.** On a terminal it prints today's text. Under the app (the
  environment carries `IDLEONWIKIBOT_JOB=1`) it also prints one
  `@@progress {json}` line, which the app reads and the log view hides. The bar
  is stage *k of n* from the command's declared stage list, plus a count when
  the stage has one. **Why:** parsing the human text reads a message as a
  step: `store/update.py`'s "no packed asset blob (...); assets will not be
  hashed" would show as the current stage. A message goes through `note`.
- **A job's log is `generated/jobs/<YYYYmmdd-HHMMSS>-<command>.log`; the
  newest 100 are kept**, older ones pruned when a job starts. `runs.jsonl`
  entries carry `log` and `status` (`done`, `failed`, `cancelled`).
- **A second job is queued, except `update`:** an `update` is refused while
  any job runs or waits, naming it; other jobs queue, behind an `update`
  too. **Why:** a queued
  `update` starting later could read a Steam install that changed under it.
- **Undo is `git reset --mixed HEAD~1`, only when HEAD carries the app's
  trailer (`Committed-from: app`) and is on no remote branch.** The changes
  return to the commit view; nothing is lost. Otherwise Undo is refused,
  saying why.
- **The commit view lists every changed file with its diff; all are ticked
  except paths under `.claude/`; only ticked files are committed.** It refuses
  on a detached HEAD or during a merge.
- **Touched tests are the changed `tests/test_*.py` files plus the tests that
  name a changed module's dotted path.** They run as a job when the view
  opens; Commit is disabled while they run, and asks a second time when any
  is red.
- **Navigation:** Update (Run update, Report, Changelog, Review, Not yet
  read) - Data (Data, Find, Catalogue, Label, Rules, Handlers) - Facts (Facts,
  Capture) - Wiki (the `wiki-*` commands) - Tools (Commands, Jobs, Commit).
- **A label save writes its files in the request and returns; its ruff, mypy
  and pytest check runs as a job**, with the bar on the label page.
