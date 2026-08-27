---
task: 09
bump: minor
format: false
---
- `TalentTreeRepo` ported, the last repository that could be. **Coverage 130 of 159 (82%)**, from 75 of 160 (47%) when the task began. The export is 133 repositories, 585 files, 31 problems.
- **Every repository that can be ported is ported.** The 29 outstanding are not work left undone: 24 read a ragged-section index nobody has named, 3 sit behind those, and 2 are transcribed from the bundle's actor setup rather than from any section. The logic cannot settle the indices -- `_rules.json` reads 16 `HolesInfo` entries and every one is already named, while none of the unnamed ones appears at all.
- **A talent tab carries talent ids, not talents.** 3.0 embedded a full copy of each talent -- name, description, both formulas and its attack move -- in every tab that showed it, so a talent on two tabs was two copies to keep in step.
- **The layout is derived, not written down.** `TalentOrder` is one flat run of 680 ids: 41 class tabs of 15, then 5 special tabs of 13. 3.0 wrote the 615 where the special tabs start as a literal; it is `classes x 15` here, so a class added to the game moves the special tabs by itself. The arithmetic is checked against the section's length on every run.
- `NOPE` joins the placeholder list: it is the game's name for a class slot it keeps but has not filled, 12 of the 41.
