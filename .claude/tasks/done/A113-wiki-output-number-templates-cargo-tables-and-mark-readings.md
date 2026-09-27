# Task A113 — Number templates, stale Cargo tables, transposed sections, and the questions with no home

**Absorbs tasks A107, A89, A110 and A101** (decision 94, and the maintainer's rule
that bigger tasks cost less than many small ones). All four are what the project
publishes and how it says it — `core/wiki/`, `overrides/tables/`,
`core/tools/reports/` — so one worker loads that context once. Their briefs stay
at `.claude/tasks/done/` and **each is read in full**:

- `107-a-number-on-a-page-uses-the-wikis-own-templates.md`
- `89-the-tables-nobody-has-opened-since-2023.md`
- `110-four-sections-stored-the-other-way-up.md`
- `101-two-questions-the-report-cannot-ask.md`

Four parts. **Part 2 must follow part 1** — both write through
`core/wiki/data_pages.py`, and part 1 changes what a published description says.
The other two are independent.

---

## Part 1 — Number templates on the changelog

A changed monster HP prints **two 34-digit runs in one table cell**, because the
game reaches 3×10³⁵ and task A79 made pages positional.

**Two templates cover each other exactly.** `Numdisplay` renders that as `3 E35`
with the exact figure in a tooltip, and renders `0.001` and `0.000000002` as
**`0`** and errors on `2e-09`. `Chancedisplay` renders `0.000000002` as
**`1 in 500 M`** and takes the notation the other throws on.

**Which template a value gets is a property of the field, not the value.** A
`0.5` meaning half a level sent to `Chancedisplay` publishes as `1 in 2`. And
there is a **third answer**: task A108 writes prices with separators, because
`{{Numdisplay}}` turns 284,977 into `285 K` — *"right for a bonus you read past,
wrong for a price you save up for."*

**Re-measure both templates first.** Task A108 rewrote `Module:NumberFormater`
from the game's own display code and made `Chancedisplay` borrow it, so the
measurements in 107's brief are of the older versions.

**Acceptance.** A rendered page before and after, on a pair with large numbers —
1.21 is quiet and will not show it. The field list, with three answers, as a
proposal. Nothing below 1 reaching `Numdisplay` and nothing but a probability
reaching `Chancedisplay`, checked over every number on every page. The other
three renderers byte-identical.

---

## Part 2 — The stale Cargo tables

The wiki declares **32 Cargo tables**, ten already ours. The rest split by how
they are stored, and that split is the plan: **one page** — `SlabOrder`, 1,847
rows, last edited **2023-01-20**, read by 16 pages — is stale and what our
architecture replaces cleanly. **One page per thing** — `Items`, 1,689 article
infoboxes — is *accurate*, because whoever cares about an article maintains its
row.

**`AreaData` must not be generated whole**: its `x`, `y`, `Size` and colour
columns are hand-placed so the world map draws.

**Acceptance.** `SlabOrder` compared row by row and value by value against ours.
A proposal per one-page table, replace or leave, with the reason. `DefenseList`
answered either way. **Nothing uploaded** — the maintainer decides what reaches
the wiki.

---

## Part 3 — The four transposed sections

Task A105 read **39 sections and left four.** They are stored **transposed**: an
ordinary section is a list of rows so column 12 means the same thing on every
row, but these are a list of **purposes**, each running across the things, so the
index meaning *which thing* and the index meaning *what about it* are swapped and
`readouts.toml` has no row to key on.

**Acceptance.** The four read, with sayable and unsayable counts as 105 gave for
the other 39. **The 39 byte-identical** — the check 105 built for this.

---

## Part 4 — A home for questions nobody can derive

Every question in `questions-for-the-developer.md` is derived by sweeping the
models, which is why it says *do not hand-edit*. **Four findings cannot be
derived** and so sit in briefs instead: what `Qindicator6.png` means, which
`PetStats` column `RandoLIST #55` fills, and the two columns task A105 could not
identify — including `GuildBonuses`, where the sentence says *"if your guild has
] members or less"* and nothing says which column holds the threshold.

Also: the report's header says **1.20d** and the newest capture is 1.21.

**Acceptance.** A written question appears beside the derived ones and is
visibly a written one. **A regeneration keeps it** — one that silently drops is
worse than one in a brief. All four in it. The report's build is the build it
read, or is a pin on purpose.

---

## Across all four

`format` measured. Tests, `ruff`, `mypy --strict` clean; test count has not
fallen. **Never walk the wiki with a browser** — `api.php` only; it has taken
this application down twice. Residue goes in `.claude/tasks/<slug>.md`
unnumbered, and say so in the report.
