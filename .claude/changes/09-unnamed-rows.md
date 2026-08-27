---
task: 09
bump: minor
format: false
---
- **The developer question list gained a fourth question: what are these called?** 66 internal ids reach the game's tables with no display name in the item or monster definitions, so nothing in the data says what a player sees for them. They are asked by the table they came from, never by the repository that read it, because the document has to be readable by someone who has never seen this project.
- Getting there meant fixing three things that would have wasted the reader's attention:
- **`UsesRepo` filed 319 uses under ids like `"0"`.** A recipe or bubble can ask for a meal, a liquid, a spice or a quantity of jade, and the component builder strips those to a bare index -- `Meal0` becomes item `0` of kind `Meal`. Only components that name an item are indexed now; the rest are counted and reported.
- **`SourceRepo` filed 740 of 1,782 drops under things that are not items** -- coins, a link to another drop table, and the packed codes for a recipe or a talent book. The drop's own `kind` says which is which, and the same filter applies to quest rewards.
- **`GemShopRepo` reported 0 of 144 rows named**, because its key is the shop's own label -- `2 HOUR LANTERN` -- and asking the item namespace about that is the category error `repos/names.py` exists to prevent. It no longer opts in; the row carries `item` for whoever wants the name.
- A model's repr can no longer reach the document. `row_id` falls back to one when a row carries no id field it can read, which was sending `PetStat(pet_id='_', x1=0.0, ...)` to someone outside the project; `pet_id` is an id field now, and anything that still looks like a repr is refused.
- The game's own padding is not asked about: `FILLER` is not something anybody forgot to name, and neither is the single `Z` that fills 161 of the map table's 327 slots.
- Shipped-name coverage is **9,580 of 9,896 rows across 23 repositories**, up from 2,455 of 2,715 across 15 when the naming work started.
