---
task: 40
bump: minor
format: false
---
- The package top level is now the three folders a person adds to -- `models/`,
  `repos/`, `overrides/` -- plus `reports/` for what the tools write and `core/`
  for all the machinery. Eleven packages moved; nothing was flattened or
  rewritten on the way.
- `tools/` is five subpackages grouped by what each module reads: `checks/` (15
  modules, the bulk), `assets/`, `saves/`, `port/`, `reports/`.
- `docs/` is the manual and nothing else: three hand-written pages plus a
  generated `commands.md`. The eleven tool-written reports moved to
  `idleonwikibot/reports/`, with a README saying which tool writes each.
- **One word per concept across the whole CLI.** `--version` is always which
  build; a pair of builds is always two positionals; an explicit input file is
  always `--bundle` or `--pak`. `--label` is gone.
- **`--version 1.19` now reads the archived 1.19 bundle**, rather than naming an
  output directory while parsing whatever Steam had installed. A label the
  archive does not hold warns unmissably and falls back.
- **Nothing is named by hand any more.** Bare `update` hashes the installed
  build, reports it if it is already captured, and otherwise reads the build's
  own stated version out of `RANDOlist` and letters a hotfix itself. Measured
  across the whole archive first: 49 captures, 21 stating their label exactly,
  28 agreeing via a hotfix suffix, none silent and none ambiguous.
- The CLI had been saying for months that the game does not state its version and
  a name must therefore be supplied. It was false in nine places, and all nine
  are corrected.
- On the read side `--version` is optional and means the newest capture, in build
  order, and every command says which build it chose and which file it read.
- New `commands`: every command, what it does and what it needs, printed or
  written to `docs/commands.md`. Generated off the real parser, so it cannot
  drift from the CLI it documents.
- New `new-repo`: writes a model, a repository and a test for one section,
  pre-filled from row 0 of the real data with each cell's value beside the column
  it binds. Types are left as a marked decision rather than guessed.
- `export`, `images` and `sprites` show progress bars backed by real counts --
  150 repositories, 14,914 pictures, 219 sheets. Every other long command names
  the step it is on, because nothing else has an honest denominator.
- The captures table is 21 releases rather than 49 flat rows, buttons look like
  buttons, the destructive path says what it is before the typing, streamed
  output tells an error from a progress line, and `--version` offers the archived
  labels instead of an empty text box.
- **Fixed: the rule and data browsers were opening on the oldest build in the
  archive.** They read capture order where they meant build order, and capture
  order has run newest-first since 48 builds were recovered in one afternoon.

`format: false`, measured rather than judged: 1.20b exported with this code and
compared file by file against the committed export produced before it --
**652 files across `repo/`, `list/` and `ts/`, byte-identical, no file gained or
lost.** Moving a module and renaming an argument cannot change the data, and this
confirms nothing else did either.

The move touched 627 import references, which is zero risk -- a missed one is an
`ImportError` that mypy and 2,148 tests catch. The real work was the 57 lines
across 11 live documents, plus six generated reports regenerated rather than
hand-edited. `.claude/tasks/done/` and `prompts/done/` are deliberately left
alone: a finished task records what a worker was told at the time.
