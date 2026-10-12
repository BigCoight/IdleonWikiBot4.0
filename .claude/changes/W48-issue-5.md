---
task: W48
bump: minor
format: false
renderer: false
---
- **Gaming calculators read as their bonus**: an upgrade whose words draw a
  multiplier (`}x`, `x{`) gives "At This Level" as that multiplier, written
  `x` (King Rat Upgrade 2 at level 100: 4x); a percentage keeps `%`. The
  Gaming data page's import, Acorn Shop and King Rat rows carry
  `bonus_unit`.
- **Crown chance by evolution 1 to 10**, each with the King Rat screen's
  estimate for the next crown: the chance with the reader's multiplier
  (a page field, `crownmulti`), divided by 1.111 for every crown reclaimed.
  The crown rules give how a found crown's plant and evolution are picked,
  with their formulas.
- A calculator formula may read the page field `crownmulti`
  (`core.wiki.cost_formula.PAGE_INPUTS`).
- Tests ran in the worktree against the main checkout's 1.22 extract, with the
  Gaming shop facts read from the 1.22 bundle (run
  `extract --version 1.22 --facts-only` on the main checkout if they are not
  yet in its extract). The touched test files pass; the whole suite was not
  run.
