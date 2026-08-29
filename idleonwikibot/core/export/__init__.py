"""Stage 3: repositories written out, in the three shapes the wiki and the site want.

* `repo/` -- keyed JSON, one file per repository, placeholders left out.
* `list/` -- the same rows in order, placeholders kept. Position carries meaning
  because the game indexes into these arrays, so a padded row cannot be dropped
  from the middle.
* `ts/` -- TypeScript interfaces, enums and data.

The TypeScript export raises `UnsupportedType` rather than emitting `any`. A
generated `any` is the exact shape of failure this project refuses: it compiles,
it looks like an answer, and it is not one.
"""
