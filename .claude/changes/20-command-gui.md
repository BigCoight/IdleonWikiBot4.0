---
task: 20
bump: minor
format: false
---
- The app runs commands. A fourth view beside the changelog, rule and data
  browsers: a grouped command list, a form per command, and a run view that
  shows the command line, streams the output, and reports the exit code and
  elapsed time. The three existing views are unchanged.
- Every form is generated from the parser rather than written -- 17 top-level
  commands, 20 runnable leaves, 102 arguments -- so a command added to `cli/`
  appears with no other change, carrying the same help text `--help` prints.
- Runs are real subprocesses, and the command line shown above the output is the
  argv that ran. Output arrives while the command is still going, so a
  ten-minute `update` cannot be told from a hang. `update` finishing offers the
  changelog it just wrote.
- Three commands are deliberately not offered -- `archive forget`, `release` and
  `app` -- each listed with the reason. Anything reaching `archive/` asks for the
  capture's label typed back rather than an OK button; `--force` is never a
  checkbox ticked in passing; one run happens at a time and a second is refused
  by name.
- Every run is recorded to `generated/runs.jsonl` with its command line, exit
  code, start time and duration.
- `tests/test_cli.py` had been missing `sprites` since it landed: it listed
  sixteen commands by hand and only checked that the names it knew appeared in
  order, so a registered-but-unlisted command passed. It now asserts the set of
  registered commands equals the stated tuple.

`format: false` is measured structurally rather than by re-exporting: nothing on
the export path changed. The branch touches `app/`, `templates/app/`,
`paths.py` and tests, and not one file under `export/`, `models/`, `repos/`,
`logic/` or `store/`, so the keys a capture exports cannot have moved.

40 tests added: `tests/test_app_commands.py` (11), `tests/test_app_runner.py`
(19), eight more in `tests/test_app_server.py`, and one each in `test_cli.py`
and `test_paths.py`. 1,290 pass, ruff and mypy clean over 399 files.
