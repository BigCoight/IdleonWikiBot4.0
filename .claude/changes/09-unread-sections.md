---
task: 09
bump: minor
format: false
---
- **A new sweep answers a question the port tracker cannot: how much of the *game* is modelled.** `docs/unread-sections.md`, from `tools/unread_sections`, lists every table the extractor writes that no repository reads.
- The numbers reframe the port. **133 of the game's 310 tables are read; 177 are not, and 168 of those were never within 3.0's reach either** -- its own reader can name 131 tables. So 4.0 already reads more of the game than 3.0 ever could, and finishing the port finishes 3.0's coverage rather than the game's.
- Each row carries its size, its shape and its first values. Where every row of a table is the same width, the models that read rows of that width are named -- **a hint and never evidence**, in the sense decision 24 fixed: 127 asset families match some table's row count exactly and nearly all of it means nothing. It earns its place anyway, because `ArmoryUpg` is ten columns with the tooltip marker, which is exactly the `TieredUpgrade` shape already built for the Grimoire, the Tesseract and the Vault.
- What the first read turns up, beyond interface scaffolding: the alchemy vials' ingredients, chances and thresholds -- a gap *inside* an area just ported, since `BubbleRepo` has the vials' text and not what they are brewed from; `Occurrences`, a whole content system with descriptions; the class tree and its family and account bonuses; the game's own skill names, which would replace an enum copied from 3.0 by hand; the worship system; two more markets; and its own patch notes.
- `TieredUpgrade` now declares its width, so a short row is reported rather than quietly accepted.
