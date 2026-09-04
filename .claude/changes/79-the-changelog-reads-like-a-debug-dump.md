---
task: 79
bump: minor
format: false
renderer: false
---
- A changelog page stops printing fields written for us. `Meta.hide` was
  declared, wired into all four renderers and empty; `Source` and `Asset` now
  declare theirs, each entry with its reason. On 1.19b -> 1.20 a patch's field
  lines fall from **9,268 to 5,753** and its pages from 10,932 lines to 7,045.
- **A row that arrived or vanished whole no longer repeats its own heading.**
  Every renderer already names it -- the wiki as the row's own line, the other
  three as `Aegean Coral  (Coral5)` -- so the `Display name` line under it said
  the same words a second time. That is the container-line fault one level up,
  and it is *shown* rather than hidden, so nothing is owed a count. The row's
  **key** still prints: the wiki's heading carries only the name, and `Singed
  Nametag` arrived twice on one page as `EquipmentNametag42` and
  `EquipmentNametagReplica42`.
- **`Meta.hide` is declared by the model that owns the field, and reaches
  wherever that model is held.** `Source` says which of its fields a changelog
  leaves out, and that answer binds on `SourceRepo`'s own rows and on the
  `sources` of an item alike -- `ItemSources` does not and must not restate it.
  `RowStyle` carries the style of whatever each field holds, built from the
  model's annotations.
- **A field left off a page is still counted, at every depth.** "2 more field(s)
  this changelog does not show" is the standing guarantee, and it now covers a
  field hidden three levels inside a row rather than only a top-level one.
- **`AssetRepo` gets no wiki page.** A catalogue of the engine's packed files --
  paths, byte lengths, a preload flag -- is a true record of something a wiki
  reader did not come for, and what a patch does to the *art* is already
  reported by the assets comparison, matched on content rather than on length.
  3,014 of that patch's 9,268 field lines. It is exported as before and keeps
  its page in the app.
- **A row that names an item is drawn as one.** `{{ItemDisplay|Lucky Candle}}`
  on the heading, on the seventeen repositories whose own `names_from` says
  their rows are items. Nothing is guessed: the wiki has no template for a
  monster, and 52 ids are in both of the game's namespaces.
- **A false boolean no longer takes a line on a row that arrived whole.** Such a
  row has no comparison to make, so it says what it is -- and `Runtime: false`
  is the absence of a property rather than a fact about one, which is the
  argument that already drops a null and an empty list. A `true` still prints.

`format: false` measured, not assumed: 1.20d exported by this branch and by
`main` into separate trees and compared file by file. **783 files, every one
byte-identical.** That is the maintainer's constraint -- "ignored in the
changelog but not the exports" -- and two tests now hold it: `core/export/`
imports nothing from `core.diff`, checked by walking the syntax tree of every
module under it, and every field any model hides is still in that model's
exported schema.

`renderer: false`: nothing here reads or writes the deciphered logic.

**Two of the brief's three faults were already gone.** The parent row that
printed its own children's JSON was fixed by commit `6ade7db`; re-rendered
today, a container line carries no value and no page in either pair holds an
ellipsis. The engine symbols in `Reference` were fixed at the source by task 80
-- they still appear on a page because the changelog compares *archived*
artefacts and every capture predates the format 13 bump, so they clear on the
next capture rather than needing anything here.

The collapse lines survive intact, including the one the brief singled out:
`1533 rows changed only in Order. It rose by 2 on 1180 and by 1 on 353.` The
only ones lost are `AssetRepo`'s `Size` collapses, which went with its page and
are what the assets comparison says better.
