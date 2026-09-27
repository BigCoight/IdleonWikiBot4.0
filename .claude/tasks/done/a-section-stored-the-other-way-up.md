# A section stored the other way up has no column to address

Task A105 read 39 sections and left four. They are not hard; they are stored
transposed, and the addressing every reading uses does not reach them.

An ordinary section is a list of rows and a row is a list of columns, so
`SpelunkUpg[38][12]` is one upgrade's sentence and *column 12* names the same
thing on every row. These four are a list of **purposes**, and each purpose is a
whole table: `NinjaInfo[38]` is a list of sentences about damage, `NinjaInfo[10]`
is a list of coin values, `Research[36]` is the sushi unlock text. "Column 33" is
not a column of anything.

**The names are half written.** `overrides/names/section_indexes/` is where a
purpose is identified, and it holds 17 of `NinjaInfo`'s 42 indices and 20 of
`Research`'s 44. **Not one of the indices carrying these marks is among them**
except `Research[36]`, which is `SushiUnlockBonus` and is ready to read today.

Measured on 1.21:

| section | indices carrying a mark | marks |
| --- | --- | ---: |
| `Research` | 4, 19, 24, 36, 40 | 55 |
| `NinjaInfo` | 31, 38, 41 | 43 |
| `Spelunky` | ragged, `}` and `$` across the bonus lists | ~20 |
| `EmperorBon` | six of twelve one-row columns | 6 |

**Name the index first, then read the mark.** Naming needs the rule that reads
it and the evidence the file asks for; a reading written against an index nobody
has identified is a reading about a table nobody can check. `readouts.toml`
already carries a block saying so, with these counts, so the work is visible
from the file that is missing it.

`ReadoutRepo` addresses `group:position` and `_cell` already returns a row that
is the text itself, so **no code has to change** -- the four blocks are override
entries once the indices have names.
