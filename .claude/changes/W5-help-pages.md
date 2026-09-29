---
task: W5
bump: minor
format: false
renderer: false
---
- Four help pages for editors, kept in `wiki/`: `Help:Bot Data`, `/Notes`,
  `/Sources` and `/Tables`. They say which pages the bot writes and which are
  the editors', how to add each kind of note, how to correct an item's source,
  how to place each generated table, how numbers are written, why a change does
  not show yet, and how to report a wrong value.
- `handover.NAMESPACES` accepts `Help:`. Nothing else in the code changed.
- `.claude/scratch/w5_check_help.py` compares every documented parameter with
  the live template's source, both ways: 40 templates, no difference. It also
  checks the links (147 titles, none missing), refuses an example that calls a
  store or note template outside a code block, and renders each page with
  `action=parse` (no `class="error"`, no `<BAD NUMBER>`, no `1 in INF`).
- `.claude/scratch/w5_help_index.py` rebuilds the index of 39 notes pages from
  the live wiki. `.claude/scratch/w5_write_help.py` creates the pages and adds
  one paragraph to `Help:Editing`; it writes nothing without `--go`.

`format` is false: no exported data changed, and no code that produces data was
touched. `renderer` is false: no rendered logic text moved.

Suite, in the worktree `wt-W5`: `4005 passed, 283 skipped, 2 failed`, with THE
REAL CORPUS WAS NOT CHECKED (1.04c, 1.20a, 1.20d, 1.21, 1.22 not held here). The
two failures are on `main` too and are not in a file this branch touches:
`test_a_new_page_is_named_in_title_case` (`Template:CompanionTable/price`,
added by W1) and `test_the_commands_page_is_what_the_parser_renders` (the
commands page names `wt-08`'s path). `ruff check idleonwikibot tests` passes;
`mypy` reports 82 errors, 80 on `main`, the two more in
`tests/test_tesseract_rules.py`, which this branch does not touch.
