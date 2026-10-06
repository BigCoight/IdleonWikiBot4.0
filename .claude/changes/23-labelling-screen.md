---
task: 23
bump: minor
format: false
renderer: false
---
- A labelling screen in the app, at `/label`: every row-shaped section of a build,
  and for one section a grid of its columns with their values, a type suggested
  with its evidence and applied only by a click, links to repositories keyed by
  names, and the game's handlers that read each column. Preview shows every file
  a save would change and the rows it would export; Save writes the model, the
  repository, a test, the side-list entries and a change fragment, then runs
  ruff, mypy, the test and an export of the repository. An existing repository
  reopens labelled; only the field lines that change are rewritten, a
  hand-written `build()` is kept, and a rename is recorded in `renamed.toml`.
- `column(n, refers="<Repository>")` declares a column of another repository's
  keys; the export reports every value that is not one.
- A repository declares the rows the game never shows, each a condition on a
  field with its reason (`never_shown`); the base class leaves them out of both
  views.

`format` measured: `export --version 1.22` with `main`'s code and this branch's
differs only by `GemShopEvolvingBundleRepo` and the `DivinityStyleRepo` rename,
each recorded with `format: true` in its own fragment, which the screen wrote.
