"""The machinery: everything that is not a thing a person adds to.

`models/`, `repos/` and `overrides/` stay at the top of the package because
adding a data type means writing in those three and nowhere else -- see
`docs/adding-a-data-type.md`, which is the document this layout exists to make
short. Everything else is the pipeline that reads them, and it lives here.

Named `core` rather than `internal`, `engine`, `lib` or `pipeline`, and each of
those was rejected for a reason:

* `internal` marks a boundary against outside importers, and there are none --
  decision 5 keeps this codebase un-installable on purpose. It also cost twice
  as many wrapped import lines: 15 of the 611 imports that move break the
  90-column limit under `internal`, against 7 under `core`.
* `engine` is already taken by the game's own Stencyl/OpenFL runtime, which
  `extract/shims.py` stubs and `logic/residue.py` reports on. One word would
  mean our machinery in an import line and the game's runtime three lines below.
* `lib` is where vendored or third-party code usually sits. Every line here is
  first-party.
* `pipeline` is true of `extract/`, `export/` and `logic/` and false of `app/`,
  `cli/` and `tools/`.
"""
