# W6 notes audit: game facts carried as notes

Date: 2026-09-29. Tool: `.claude/scratch/notes_audit.py` (each subject drafted with an
empty notes page; every note compared with the cell it replaces). Rule: a table must
hold every game fact with its notes page emptied (decision to follow).

## Measures

- 1,207 drawn rows across 27 subjects; **233 rows draw an X** where the game fills a
  value at runtime.
- 1,550 notes; the kinds below are per note.

## A. In the data or a repository, not drawn (no new extraction)

| Subject | Column | Notes | Source |
|---|---|---|---|
| Upgrade Vault | cost | 62 | `TieredUpgrade.base_cost`, `cost_scaling` (data page leaves them out) |
| Grimoire | bone | 52 | `GrimoireUpg` column 3 (`x1`): all 52 notes match 0-3 = Femur... |
| Tesseract | tachyon | 57 | `TesseractUpgrade.cost_type`: all 57 notes match 0-5 = Singulon... |
| Research | observations.found | 43 | `Occurrences` column 2 (a map index, to confirm) |
| Coral Reef | fish.place | 4 | `CoralReefFish.map_id` via `MapDispName` |
| Coral Reef | dancing.bonus | 6 | `DancingCoral` text, per level, shrine |
| Breeding | territories/spices | 78 | the spice items' names (to confirm) |
| Weekly Battles | tasks (X) | 25 | the level each task needs (to locate) |
| Minehead | research | 30 | the research level each upgrade needs (to locate) |
| Alchemy | icon1 | 22 | crop, spice and other first materials: kinds the module does not map |
| Star Signs | 1, 5 | 99 | the sign's number and where it unlocks (to locate) |
| Dungeon Items | world, achievement | 80 | parked as no source; to recheck |

## B. X placeholders: values the game computes in code (code facts)

Rows with X by subject: Weekly Battles 42, Sneaking 39, Farming 27, Legend Talents 21,
Worship 17, Upgrade Vault 16, Minehead 14, Bubba 12, Tesseract 11, Grimoire 8,
Coral Reef (Coral Kid) 6, Orion 6, Poppy 5, Summoning 4, Research 2, Clamworks 1,
Equinox 1, Guilds 1. Coral Kid's costs and unlock levels are code (model says so).

## C. Links only (Data:Autolink, not notes)

About 90 notes are the drawn text plus links: Equinox 42, Multi Meritocracy 19,
Sneaking 17, Zenith Market 5, others 1-3.

## D. The wiki's own (stay notes)

Pictures, coral names (the game draws corals only as pictures), footnotes (refn, †),
editors' commentary in Notes columns, row highlights (Upgrade Vault 61), wiki names
that differ from the game's (Cooking meal names).

## Also found

- Upgrade Vault: Stamp Bonanza draws "Sword, Heart," and stops: the text is cut.
- Upgrade Vault: Mining Payday draws Max Level 100 where the wiki says 40.
