# Task 76 — The changelog nobody counted

**Numbered at merge, 2026-09-03.** Written unnumbered as residue by Task 66, which
is the rule: a worker finds something real and out of scope, writes it a brief,
and the architect gives it a number. This is the first one to arrive that way.

The maintainer, 2026-09-03, asking for exactly this: *"a task to reproduce the
changelog pages that 3.0 had, since those need updating."* That is what section 1
measures and what the acceptance counts.

Task 66 rendered the wiki's two-column changelog and **compared it against
nothing**, because nothing asked it to. 3.0 shipped **72 changelog files** and
`wiki-diff` does not read `_changes/` at all — so there is a reference sitting
on disk that no instrument has ever looked at, and the form we write matches it
by eye.

Found while writing that renderer, not while failing to finish it. The three
pieces below are about `core/diff/changelog.py` and the reference export, not
about the serialiser.

**Everything below was measured on 2026-09-01 against `../IdleonWikiBot3.0-master`
and our 1.20d. Re-take it; do not trust it.**

## 1. A reference nobody has compared to

**72 files, 8 categories**: `Arcade` 1, `Dungeon` 2, `Enemy` 4, `Item` 6,
`Misc` 17, `Npc` 1, `Talents` 2, `Worlds` 39.

The layout already matches what `wiki-changes` writes — one file per repository
under its category, which is 3.0's `_changes/<Category>/<Repo>.txt`. **What is
missing is the comparison**, and `core/wiki/compare.py` already does exactly this
job for entity pages: 1,391 of 2,481 identical, with four classes of difference
named and the rest left to a person.

Two things are known to stop a changelog page matching, and both are measured:

- **`{{patchnote/head|changed=Pendant}}` groups changed rows by the *kind* of
  thing each one is.** A `RowLine` does not carry a kind, so every page we write
  gets one heading named after the repository instead. 3.0's
  `_changes/Item/SpecificItemRepo.txt` carries **12** — `Pendant`, `Card`,
  `Ore`, `Quest Item`, `Shoes`, `Premium Helmet`, `Event Item`, `Nametag`,
  `Storage`, and three repeats across the two columns. The kind is an item's
  `Type`, which the repository holds and the changelog row does not.
- The values, below.

## 2. `PatchPages` cuts values for reading, and the cut reaches the page

`VALUE_LIMIT = 70` in `core/diff/changelog.py`, applied by `_cut` and
`_windowed`. It is right for the app, where a reader wants the window around the
change. **It is wrong in wikitext**, and the first changelog page written came
out carrying it:

```
{{patchnote|description|… to see the Lucky Pet winners list! Who knows, maybe…|…|1}}
```

**An ellipsis published to a public wiki is the project's own first principle
broken** — a value that looks like a value and is not one. `VALUE_LIMIT` is a
module constant threaded through eight private helpers, so a caller cannot ask
for the whole value without changing shared display code, which is why Task 66
did not do it. **The app's own changelog must come out byte-identical**, and
that is measured rather than asserted.

This one is also a defect in what Task 66 shipped: the changelog pages it writes
today carry elisions. Whoever takes this should read it that way and fix it
first.

## 3. An instrument for the largest class, which nobody built

`wiki-diff` names four classes of difference that belong to the reference and
refuses to classify the rest: **1,610 lines where a value is simply different.**
Task 66 called those "the game moved" **by reading a sample by hand** — Djonnut's
quest rewritten, Desert Davey's gate from Lv. 35 to Lv. 50, Green Mushroom 15 HP
to 32 — and said so in its report.

**The archive holds fifty captures and can answer this by measurement.** If a
value differs between two of our own builds, the game moved; if it is identical
in every build we hold and different from 3.0's, it is ours. That turns the
largest class from one worker's reading into a count, and it is the class a
reader has most reason to distrust.

## Acceptance

- **A number for the changelog**: of 3.0's 72 files, how many we reproduce and
  every class of difference named with which side is right.
- **No elision reaches a page**, and the app's own changelog is byte-identical —
  measured, not asserted.
- **The 1,610 counted rather than read**, against our own archive, with the
  count of each side.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`.claude/context/state/wiki.md` holds every measurement Task 66 took, including
how the reference export was dated — its `wikitext/` is **not one age**, so a
changelog file's own vintage is worth establishing before its differences are
read. `core/wiki/changes.py` is the renderer, `core/wiki/compare.py` the
instrument, and 3.0's `exported/wikitext/_changes/` the reference.
