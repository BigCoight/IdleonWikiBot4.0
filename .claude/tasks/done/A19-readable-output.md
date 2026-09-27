# Task A19 — Output a human can read

**Status: done, 2026-08-26.** Three phases, one idea: everything this project
emits was shaped for the machine that wrote it. Decisions 143-150.

## Phase 1 — the 80 unnamed columns go to the developer

**Done.** Measured on 1.20a: **80 placeholder fields across 23 repositories, on
74 distinct columns of 21 sections** — `Owlz` is read by `Feather` and by
`OwlUpgrade` twice over, on the same three columns, so asked per field it is the
same question three times.

Asked per column of a section, with sample values, in
`docs/questions-for-the-developer.md`; the repository and field behind each in
`docs/questions-internal.md`. `check_vocabulary` passes on the rendered text and
is pinned by a test (decision 143).

Every placeholder field now declares its column, and the sweep raises rather
than skipping one that does not. `BigFishBonusRepo` declares
`row_path = (18, ",")` instead, because its rows are inside `Spelunky[18]` and
"`Spelunky` column 2" would name a column that section has not got (144).

## Phase 2 — the changelog reads like the wiki's

**Done.** A page per repository and per logic function, including the ones that
arrived or vanished whole. `changelog.md` is the index;
`changelog/data/<Repo>.md` and `changelog/logic/<Function>.md` are the pages;
the app serves the same at `/changelog/<kind>/<slug>` (145, 146).

`intToWiki`'s naming and ordering came across as *derived by default, declared
by exception* — `Meta.labels` and `Meta.hide`, both empty on every model today.
Its **filtering** did not: `hide` leaves a field out of the table and the row
still says how many. `writeWiki` did not either; a page is structure and three
renderers read it.

Found on the way: a row could report itself changed with nothing under it, 18,311
times in one pair. Fixed and counted (147).

## Phase 3 — the logic diff says what changed

**Done.** A fragment is parsed whole and read as a sentence with its maths
underneath; one unaccounted token means no reading and the raw form stays.
**32 of 67 term changes read as prose** on 1.19 → 1.20, and both counts are
printed (148). Calls keep the bundle's own name; only provable arithmetic shapes
are named (149).

The compiler-temporary edits are gone at the source rather than presented
differently: the term matcher now masks minified names the way the rule-level
comparison already did — 75 term edits become 67, and the eight that go are
exactly the renames (150).

## What this task did not do

- **`format_version` is 0 on both the 1.20 and 1.20a captures** although one
  holds 68 repositories and the other 78, so `format_warning()` never fires on
  that pair. Decision 96's mechanism is right; the number is stale. A `store`
  follow-up, not a changelog one.
- **`PostOffUpgradeInfo`'s six unnamed columns are not asked about.** They are
  one slot of a group repeating three times along a row, which the single
  `row_path` mechanism cannot address. Counted in the internal notes.
- The 35 unread fragments are broken slices of restructured rules. Reading them
  needs the rewriter's parse tree, not a better renderer.
