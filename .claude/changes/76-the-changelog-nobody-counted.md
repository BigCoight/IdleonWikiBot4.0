---
task: 76
bump: minor
format: false
renderer: false
---
- **A changelog page compares like for like.** 46 of the 51 captures were
  written at format 3 and 5 at format 12, and `wiki-changes` compared them as
  recorded -- so a field one of our own models gained reached a published page
  looking exactly like the game changing it. On 1.19b to 1.20 that was **9,243
  of 29,895 field lines** and **29 whole pages of repositories that never
  changed**. It re-derives both captures whenever the format versions differ,
  and says so; `--at-the-time` opts out.
- **No value on a page is cut.** `VALUE_LIMIT` is threaded through the eight
  helpers as a parameter instead of read from the module, and `wiki-changes`
  asks for whole values. **57 ellipses on 11 pages** are gone. The app and the
  terminal keep the limit, and their changelog is byte-identical -- measured
  over 76 files and 5,190 lines of report, where only the timestamp differs.
- **No value on a page is JSON.** A container one side has and the other has not
  now opens into its fields, and a whole list into its elements, so a new
  monster's drops read as drops rather than as
  `{"item": "Coral5", "chance": 2e-09, "quantity": 1, "kind": "Item", "q…`.
- **Nothing on a page is markdown.** A page note is prose on a wiki, and the
  emphasis a terminal wants is four visible asterisks there.
- **Changed rows are grouped by the kind of thing they are**, which the model
  declares as `Meta.kind` -- one field name, the way `Meta.title` already
  declares which field names a row. Declared on three models; every other
  repository holds one sort of thing and keeps its single heading. All nine of
  the reference's `SpecificItemRepo` headings come back from our `type` field.
- **A page's published name is derived rather than filed.**
  `_changes/<Category>/<Repo>.txt` is where the file goes; `Changelog/<version>/<Name>`
  is what the wiki calls it, split on the class name's capitals, with
  `SpecificItemRepo -> Items` kept as the one override the reference carries.
- **Which repositories publish is a list a person keeps**, in
  `overrides/layout/changelog_pages.toml`, with the evidence per entry. Eleven
  of 177 are excluded: `ItemRepo`, whose six fields are four joins and two
  names and which reads no section of its own; seven carried whole by another
  repository's row with nothing left over; and three whose every name a larger
  publishing repository has. A name in the file that no repository has is
  refused, so a rename cannot start a page publishing again in silence.
- **`wiki.settle` counts the class `wiki-diff` refuses to classify.** A value
  that differs between two builds we hold was moved by the game; one that is the
  same in all 51 has no evidence either way, and is reported as that rather than
  as ours. Of 1,606 unclassified parameter lines, **440 are proven the game's
  and 1,166 never moved** -- against a previous reading of "the game, in every
  case looked at".

Nothing is published. `format` measured: exporting 1.20d before and after gives
**782 files identical on both sides**, because `Meta.kind` is class
configuration rather than a field. `renderer` false: nothing under `core/logic/`
is touched.
