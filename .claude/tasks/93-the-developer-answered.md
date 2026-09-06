# Task 93 — The developer answered

The maintainer supplied the game's developer's own notes on their tables,
2026-09-06. Saved verbatim at **`docs/developer-notes.md`** with a header saying
what it is and where it is thin.

**This is the largest naming gain available to this project, and it arrives as
evidence rather than inference.** Decision 22 has held every guess out of the
models for a year; this is the author saying what the columns are.

**Everything below was measured 2026-09-06 on `main`. Re-take it.**

## What it answers

`reports/questions-for-the-developer.md` question 3 asks about **173 columns
across 46 tables**. The document covers **16 of those tables — 75 columns, 43%**:

| table | columns answered |
| --- | --- |
| `ColosseumInfo` | 0, 1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 14 |
| `CoralReef` | 1–12 |
| `Titans` | 1–12 *(but read the caution below)* |
| `Occurrences` | 1, 2, 3, 4, 5, 6 |
| `OrbletMarket` | 1, 2, 3, 4, 5 |
| `SpelunkRocks` | 2, 4, 5, 6, 7 |
| `Owlz` | 1, 2, 3, 6 |
| `PetStats` | 1, 2, 3, 4 |
| `ArcaneUpg`, `ArmoryUpg`, `UpgradeVault` | 3, 7, 8 each |
| `PrayerInfo` | 3, 4 |
| `ButtonTasks`, `GamingPalette`, `WeeklySHOP`, `ZenithMarket` | one each |

**And question 10.** `ButtonTasks` column 2's vocabulary — `exponent` on 34 rows,
`linear` on 17, `step` on 6, which no row explained — is spelled out:

```
exponent = B * N^#      # = total button clicks
linear   = B + N * #
step     = B + floor(#/N)
```

That is the second family of curves **Task 83 sent to the developer list** and
could not fold into `Scaling`. It is now answerable.

**Six more tables** are documented that question 3 never asked about, because we
already read them or do not read them at all: `EmperorBon`, `MineheadUPG`,
`SushiUPG`, `AlchemyDescription`, `PlayerCapacities`, `CosmoUpgrades`. Check each
against what we hold — a table we read *correctly* by luck is worth confirming.

**And four `RANDOlist` indices**: 26 is Legend talent ordering, 32 the order of
sushi upgrades, 43 the Royal Armory order of upgrades, and 55 is what `PetStats`
fills its breed-difficulty from.

## Three kinds of answer, and only one is a name

- **A name.** `ArcaneUpg` column 3 is `Cost TYPE`. Take it.
- **`filler`.** The developer saying the column holds nothing. **This is a real
  answer and better than `x7`** — it says nobody need look again. It is not the
  same as unknown and should not be recorded as if it were.
- **"I do not remember."** `Titans` columns 5–8: *"none of these were used, they
  were gonna be for elemental resistence"*, then *"huh i guess i went with
  something else, i thought they had elemental resistence"*. **These stay
  unnamed.** The author's own uncertainty is not a licence to guess, and our
  measurement already says 5–8 hold `1` in all 35 rows.

## What to build

- **Take every name the document gives**, on the model that reads the column,
  and say on each that the developer's notes are where it came from. A reader
  must be able to tell a name with an author behind it from a derived one —
  Task 86 built exactly that distinction and this is its largest use.
- **Record `filler` as `filler`**, distinctly from unknown.
- **Update question 3.** It should shrink by what is answered and keep what is
  not, so the next list to the developer is the remaining ~98 rather than all
  173 again.
- **Answer question 10** and tell Task 83's Group B finding it is settled:
  either `ButtonTasks` folds into `Scaling` now, or say why it still does not.
- **Check the six extra tables** against what we hold.

## What must not happen

- **No inference from a neighbouring entry.** The document is incomplete and
  three entries are cut off mid-comment. A table's shape does not imply the next
  table's.
- **Nothing is renamed that the document does not name.** This is not a naming
  sweep — Task 86 was, and it is done. This is transcription with a citation.
- **`Titans` 5–8 stay as they are.**

## Acceptance

- **Every name taken, with the document cited on the field.** Count them against
  the 75.
- **Question 3 shrunk to what is still open**, with the new count in its opening
  line.
- **Question 10 answered**, and Task 83's Group B either folded in or explained.
- **The six unasked tables checked** — agreeing, or a finding.
- **`filler` distinguished from unknown**, shown on a field of each.
- **`Titans` 5–8 unchanged**, and the reason recorded where the next reader
  meets it.
- `format` measured — renaming a field moves the export. Tests, `ruff`,
  `mypy --strict` clean; test count has not fallen.

## If you need more

`docs/developer-notes.md` is the document and its header says where it is thin.
`reports/questions-for-the-developer.md` questions 3 and 10 are what it answers.
`core/tools/reports/unnamed_columns.py` explains why the question is asked per
column of a section rather than per field. Task 86's decisions in
`.claude/context/decisions/foundations.md` are how a measured name is told from
an inherited one.
