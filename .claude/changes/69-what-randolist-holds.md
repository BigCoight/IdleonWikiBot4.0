---
task: 69
bump: minor
format: true
renderer: false
---
- `RANDOlist` entry names are worked out and recorded in one place. The store is
  `overrides/tables/randolist.toml`, which already named 91 of the 115 rows and
  now names 94; the section-index files keep saying only what *reads* a row,
  which is a different question and worth keeping.
- Three rows named that nothing had named: `killroy_rooms_w6` (14 map ids, all
  14 of Spirited Valley's maps), `ninja_knowledge_desc` and
  `ninja_upgrade_bonus_desc`. Their keys reach the export.
- A new question in the developer list, for entries no route reaches -- nothing
  reads them, nothing names them, and every value is a number, so they cannot
  name themselves either. **68 entries across 8 ragged sections**, and it is the
  one question that prints its entries' values, because the numbers are the
  whole of it.
- Anything asking whether a ragged entry is nameless now reads both name stores.
  Reading only the section-index files calls **31 already-answered `RANDOlist`
  entries nameless**.
- Pinned: the two modules that hold the whole of `RANDOlist` and pick something
  out of it subscript no row by a literal number, checked on the syntax tree.
  The release banner is found by its shape, and it is found in **51 of 51**
  archived captures that carry the list, exactly one version each.

`format` measured by building `RandoListRepo` on 1.20d with the old override
file and the new and comparing the exported keys: the keyed view gains
`killroy_rooms_w6`, `ninja_knowledge_desc` and `ninja_upgrade_bonus_desc`, and
three entries of the ordered view carry a name where they carried `""`. So
`true`.

`renderer` measured as unchanged inputs rather than by re-deciphering, which
needs a bundle this branch does not have: the annotator reads
`overrides/names/section_indexes/` and nothing else names a ragged entry for it,
that directory is untouched on this branch, and no module under `core/logic/`
reads the `randolist` override at all. So `false`.

The brief's premise did not survive measurement and the record should say so.
It described the 24 section-index entries as the whole of `RANDOlist`'s naming;
`overrides/tables/randolist.toml` had 91 rows named, verified against 1.20d at
90 matching their sample, 1 volatile, 0 failing. Thirty-two content names had
been worked out from the rows before that file was found and **28 of them
duplicated a name already there**. None was written.

Two names that would have been confidently wrong, kept here because both passed
the checks that were supposed to catch that. Rows 68-72 hold 15, 11, 13, 13 and
13 map ids, each 100% of a single world with nothing contradicting it -- and
they are not that world's map list. They are `killroy_rooms_w1..w5`, a subset:
15 of Blunder Hills' 23 maps, 11 of Yum-Yum Desert's 14. Row 66 is 12 class
names, `FILLER`, then 18 skill names; the game ships 29 classes, and the row is
`class_not_out`. Corroborating a name against another table checks the
membership and never the claim.

Twenty-one of the 115 rows end unnamed and that is the honest figure: 20 that
neither store names, and row 98, which carries only a reader's name. Six of them
reach the developer list; the rest hold words and are this project's own
unfinished work rather than a question for anyone else.
