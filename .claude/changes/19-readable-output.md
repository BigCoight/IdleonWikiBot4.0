---
task: 19
bump: minor
format: false
---
- The changelog is now a page per repository and per logic function, written as
  `changelog.md` plus `changelog/data/` and `changelog/logic/` and served by the
  app at `/changelog/<kind>/<slug>`. 1.19 -> 1.20 is an index and 33 pages.
- Rows are named rather than keyed: `Green Mushroom Card  (A0)`, fields labelled
  and ordered by the model, rows in the game's own order rather than the
  alphabet. Models may override with `Meta.labels` and `Meta.hide`; nothing is
  hidden by default and what is hidden is counted.
- A repository or logic function that arrived or vanished whole gets its own
  page listing what it brought or took away, instead of one line on the index.
- The logic diff reads a changed fragment as a sentence with its maths under it:
  32 of 67 term changes on 1.19 -> 1.20, with the count of both printed. A
  fragment that is not one whole term keeps its raw form.
- Compiler temporaries renamed between builds are no longer reported as edits at
  all -- 75 term edits become 67 on 1.19 -> 1.20, and the eight that go are
  exactly `pb -> qb` and its kind.
- A row that reports itself changed now always says what changed. A field one
  capture has and the other has not was compared as equal, which had `AssetRepo`
  reporting 18,311 changed rows with nothing underneath.
- The 74 unnamed columns of the game's tables are asked of the developer by
  section and column with sample values, and every placeholder field must now
  declare which column it reads.

The `format` flag is measured, not judged: `generated/exported/1.20a/` was
written with the pre-task code and with this branch's and the two `repo/` trees
are byte-identical. The three models that gained `column()` declarations
(`Prayer`, `OwlUpgrade`) export exactly what they did before, field order
included -- the first attempt reordered `Prayer` and was corrected.
