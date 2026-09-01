# Task 67 — The rest of the wiki

Task 66 gave the wiki nine of eleven repositories and **1,391 of 2,481 shared
pages identical byte for byte**. This is what it did not finish, and the largest
piece is not a repository: **the changelog it wrote has no number behind it at
all.**

**Everything below was measured on 2026-09-01 against `../IdleonWikiBot3.0-master`
and our 1.20d. Re-take it; do not trust it.** `wiki-diff` is the instrument and
it already exists.

## 1. The changelog nobody has counted

Task 66 wrote `wiki-changes`, which renders the two-column `GenericFlex` page,
and **compared it against nothing**. 3.0 has **72 changelog files in 8
categories** and `wiki-diff` does not look at `_changes/` at all.

- **This is the acceptance gap, not a polish item.** Phase 2 of task 66 shipped
  a form that matches 3.0's by eye and by no measurement.
- The layout already matches: one file per repository under its category, which
  is 3.0's own `_changes/<Category>/<Repo>.txt`.
- **Two known reasons a page cannot match yet**, both recorded and neither
  fixed:
  - `{{patchnote/head|changed=Bow}}` groups changed rows by the *kind* of thing
    each one is. `RowLine` does not carry a kind, so every page currently gets
    one heading named after the repository.
  - A long value reaches the page as a **70-character window** with an ellipsis
    in it, because `PatchPages` cuts values for reading. `VALUE_LIMIT` in
    `core/diff/changelog.py` would have to be threaded through `build` for a
    caller to ask for the whole thing. **Publishing an elision to a public wiki
    is the thing to fix first.**

## 2. Two repositories that cannot emit, for want of a column

Both are missing *data*, not code. Neither was faked.

| Repository | pages | what is missing |
| --- | ---: | --- |
| `VendorRepo` | 8 | The price a shop charges. `VendorStock` carries the item and the quantity and nothing else; 3.0's `Vendor` had `purchasePrice`. The page also needs the shop's map name — it writes `{{Vendoritem/head|Blunder Hills Shop}}` and `vendor=Blunder Hills`, and we key vendors by map index (`0`, `27`, `50`…). |
| `TalentTreeRepo` | 37 | A talent's `form1`, `x1`, `x2` (416 of each), `form2`, `y1`, `y2` (97), and `manacost`, `cooldown`, `actiontime` (87). `TalentDescriptions` ships **four parallel lists** and `TalentRepo` reads two of them. |

**A repository gaining a field changes the exported shape**, so both are a
`format` bump and the flag is measured, not judged.

## 3. 129 pages 3.0 has and we do not, unexamined

**60 items and 69 monsters**, plus 414 pages we write that 3.0 has not. Nobody
has sorted them, and the first ten of each say the answer is mixed:

- `Blank`, `Cape` — filler 3.0 wrote a page for and we are right to exclude.
- `Astro Bronze Chest` **and** `Astro Bronze Chest(W4)` — the same chest under
  two names, so at least some of the 69 are one thing counted twice.
- `Chaotic Kattlecruk`, `Chaotic Kattlecruk Card`, `Dog Bone` — real things that
  are in neither `ItemRepo` nor `EnemyRepo` under that display name. Renamed
  since, removed since, or named differently by us: **nobody has looked.**

**The card pages were exactly this shape and turned out to be ours** — 227 of
them filed under `CardsA0` because the aggregate carries no display name — so
this list is worth sorting rather than assuming it is vintage.

## 4. The attribution that is a reading and not a measurement

`wiki-diff` names four classes of difference that belong to the reference and
refuses to classify the rest: **1,610 lines where a value is simply different.**
Task 66 called every one of those "the game moved" **by hand, from a sample**.

- **The instrument exists and was not built.** Our archive holds fifty captures.
  If a value differs between two of *our* builds, the game moved; if it is the
  same in every build we hold and different from 3.0's, it is ours.
- That turns the largest class from one worker's reading into a count.

## 5. The uploader has never seen a wiki

- **No run has ever been made against the live site**, not even a dry one. The
  transport is four `urllib` calls that have been exercised only against a stub.
- **`{{patchnote}}`'s column order is a decision, not a reading.** It is written
  old-then-new on the maintainer's call because nothing measurable settled it.
  `Template:Patchnote` on the live wiki settles it, and it has not been read.
- The bot marker, the category and the manifest are all in place and tested; a
  first dry run against the real wiki is what is left.

## 6. `recipefrom`, deliberately left

379 anvil slots on 6 pages carry it. It is a fourth scraped cache: 35 of its 84
values are the word `Start` and the rest link into pages this project does not
model. **Task 66 decided against lifting it.** Revisit only if the anvil's pages
are wanted byte-identical; it is not a defect.

## Acceptance

- **A number for the changelog**: of 3.0's 72 `_changes` files, how many we
  reproduce and what each class of difference is. `wiki-diff` learns to read
  `_changes/`.
- **No elision reaches a page.** A value on a changelog page is the whole value.
- **All eleven repositories emit**, with `VendorRepo`'s and `TalentTreeRepo`'s
  file counts beside 3.0's.
- **The 129 are sorted** into "3.0 should not have written it", "we name it
  differently", and "the game removed it", with a count for each.
- **The 1,610 are counted rather than read**, against our own archive.
- **One dry run against the live wiki, pasted**, and `Template:Patchnote` read.
  **Nothing uploaded** without the maintainer saying so.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`.claude/context/state/wiki.md` holds every measurement task 66 took, including
how the reference export was dated. `core/wiki/` is the serialiser and
`core/wiki/compare.py` the instrument; `overrides/tables/wiki_pages.toml` is the
lifted prose. 3.0's `exported/wikitext/_changes/` is the changelog reference and
`exported/repo/Item/Sources/` holds the caches that were not lifted.
