---
task: A116
bump: patch
format: false
renderer: false
---
- **The history is out of the prose and the rules are still in it.** 101 files
  changed in docstrings and comments alone. First person goes from **155
  occurrences in 65 files to 2**, past-tense discovery from **45 to 16**,
  `decision N` from **13 to 0** and `Task N` from **3 to 0**. The prose itself
  barely moves -- 32,790 lines of docstring and comment against 32,766 before --
  because the standard says formal is the target rather than short, and a reason
  rewritten in the present tense is the same length as the story it replaces.
- **The heaviest eight files first**, in the order the measurement ranks them:
  `diff/changelog.py`, `repos/overrides.py`, `extract/scene_code.py`,
  `wiki/data_pages.py`, `app/views.py`, `tools/scenes/map_picture.py`,
  `store/archive.py`, `wiki/changes.py`. Between them they carry 3,999 of the
  package's 32,790 prose lines.
- **Every decision and task number is gone from the package, and each one is
  replaced by the rule it stood for.** *"decision 76's exact failure"* now reads
  *"the shipped namesake naming the player's slots"*, which is the thing a reader
  meeting the line needs to know and does not send them to a second file to find
  out. The numbers removed were 22, 29, 39, 65, 76 (x4), 153 and 186, and tasks
  24, 33 and 38.
- **Ten members nothing reads at all are removed**, each named with what it was
  for: `statement_page.ANONYMOUS` (the loop variable a page uses when the body
  never mentions it), `scene_code.PLATFORM_IMAGE` and `BACKGROUND_IMAGE` (the
  filename templates for a map's ground and its sky), `formula.CLICK_CURVES`
  (the three `ButtonTasks` curve names as a set), `harness.run.ENGINE` (the
  attribute the game hangs its `Engine` on -- `engine_holders` matches the
  literal itself, and the `:func:` the comment pointed at does not exist),
  `fountain_upgrade.NO_PREREQUISITE` (the -1 in column 1),
  `overrides.confirmed_save_indexes` (the confirmed slot names as a plain
  mapping), `reading.is_term` (a one-line alias for `balanced`),
  `changelog_render.render_index` (a page list for a terminal, against the live
  `index_markdown`) and `dispatch.unextractable_of` (one function's refused
  branches, against the whole-bundle `scan(...).refused` every caller uses). No
  test named any of the ten.
- **Three facts that lived only in a docstring moved before it lost them.** The
  `PlatE<n>`/`Plat144_<x>` note is on the attribute the platform number comes out
  of; the three `ButtonTasks` writes and their equivalences to `bigBase` and
  `intervalAdd` are on the `_BRANCHES` entries that register them; and the two
  observations about the 3.0 fork's changelog -- that `intToWiki` filtered, and
  that the `Drop: Drop: []` unwrap was written by hand -- are in
  `context/decisions/port.md`.
- **61 files are over the 400-line cap**, reported rather than fixed: six over
  1,300 (`extract/scene_code.py` 1,817, `repos/overrides.py` 1,551,
  `diff/changelog.py` 1,550, `tools/scenes/map_picture.py` 1,421,
  `app/views.py` 1,398, `wiki/data_pages.py` 1,362) and 55 between 403 and 866.

`format` and `renderer` are measured, not judged. Exporting 1.21 with this code
and with `main`'s writes **803 files either side and `diff -r` reports nothing**.
For the deciphered corpus the proof is stronger than a comparison: parsing every
changed file on both sides and stripping the docstrings gives **identical syntax
trees for 101 of the 110**, and the nine that differ are the dead-code removals,
which nothing imports. Comments never reach a parse tree at all. The corpus is
1,678 rules and 906,771 characters, unchanged by any of it.

The five marker counts are taken with the brief's own words -- `we|our|us`, and
`turned out|used to|nobody had` -- so they compare against what it measured. A
wider sweep, adding `no longer`, `previously`, `at the time`, `has since` and
half a dozen more, runs 207 to 11 and 125 to 83; every one of the 83 survivors is
a statement about the game or an archived capture rather than about this project,
and `no longer` accounts for 36 of them.

**Three kinds of marker are deliberately left**, and the rule for them is in
`context/decisions/foundations.md`: a word that names an identifier (`ts_values`
documents its tuples as `(theirs, ours)` because the field beside them is
`only_ours`), a quotation of the developer's own note, and a date on a
measurement that will drift.
