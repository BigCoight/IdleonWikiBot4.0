---
task: 37
bump: minor
format: false
renderer: false
---
- The labelling screen reads a section of any shape. It measures the section's
  levels and offers the presets the table-backed repositories already read
  (`.claude/context/state/table_shapes.md`: 187 repositories in 17 patterns,
  136 with a preset): flat rows, nested levels of any depth, a dict keyed by
  id, one element of a ragged section, split on a separator, fixed-size groups
  and parallel lists. Each level is named and becomes a field; nested rows are
  keyed `world:position`. The writer generates each preset's `build()` and
  recognises it on reopening.
- A column's note is optional; the screen is redesigned around a shape panel,
  column cards with wrapped samples, and fixed tables that open a row on click.
- The capture view offers the largest structure around a click first (chain,
  equality chain, screen fills), declares a click inside a dispatch branch on
  that branch, tints code a fact already reads and names the fact, highlights
  the searched string, names functions by their class, and draws only the
  newest offer.
- Every wait shows a bar: the preparing page with elapsed time against the
  last making and its step, any page script waiting on a 202, the capture
  offers, the labeller, and the loading placeholders.
- One stylesheet across the pages: framed tables whose long cells clamp and
  open on click, control bars, badges, panels. No page scrolls sideways at
  1280 px.

`format` is false by the file list: no commit of this task touches
`core/export/`, `repos/` or `models/`. `renderer` is false: nothing under
`core/logic/` changes.
