# Task A110 — Four sections stored the other way up

**Task A105's residue**, kept at
`.claude/tasks/done/a-section-stored-the-other-way-up.md`. **Read it.**

105 read **39 sections and left four.** They are not hard; they are stored
**transposed**, and the addressing every reading uses does not reach them.

An ordinary section is a list of rows, and a row is a list of columns — so
`SpelunkUpg[38][12]` is one upgrade's sentence, and *column 12* names the same
thing on every row. **These four are a list of purposes**, and each purpose is a
list running across the things, so the index that means *which upgrade* and the
index that means *what about it* are the other way round.

`readouts.toml` is keyed by section, row and occurrence. For a transposed
section there is no row to key on.

## What to build

- **A section can say which way up it is**, and a reading addresses it
  accordingly. The four are named in the residue with what each holds.
- **The 39 that already work must not move.** They are 86 readings and 681
  settled marks, clean on 1.21 and 1.20d, and that is the property that makes
  this safe to add to.

## Acceptance

- **The four sections read**, with their sayable and unsayable counts as 105
  reported for the other 39.
- **The 39 unchanged**, byte-identical — the check 105 built for exactly this.
- **A section with no entry still renders as it does today.**
- `format` measured. Tests, `ruff`, `mypy --strict` clean; test count has not
  fallen.

## If you need more

`.claude/tasks/done/A105-the-rest-of-the-marks.md` and its change note say what
the machinery does; `overrides/tables/readouts.toml` is the file whose key needs
a second shape; the residue names the four sections.
