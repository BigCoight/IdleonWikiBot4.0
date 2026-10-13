# Notes survey: values against the game, names, remarks, templates, written sources

Read-only, measured 2026-10-13 on the live wiki (api.php) and the 1.22 build.

## Method

- `notes_audit.py` (unchanged): 151 pages, 3,005 note values; 72 flagged, 72 kept, 0 failing.
- `render_diff.py`: every article reading a `Data:` notes page (471 articles, 50 notes pages, 0 failed)
  drawn twice through `action=parse`, once as it stands and once with the notes page emptied
  (TemplateSandbox: `templatesandboxtitle=<notes page>`, empty text). Each differing cell is a chunk:
  what the notes show against what the module draws from the game. 1,804 unique chunks
  (`render_unique.json`): replaces 964, adds 635, removes 113, replaces with different numbers 92.
- `survey.py`: each `TableNote` column note against the row's data fields (1,149 column notes); the
  default reader's reach; every note template's calls and parameters; the 157 written item sources
  against `Module:ItemSource/data.json`.

## Gaps in the check

- `notes.audit` skips every table declared `notes=False` whose module still reads
  `Data:<Subject> Notes` (Farming 331 values, Area 141, Worlds 199 among them), and every call naming a
  table it does not know: 597 calls on pages it reads were never compared.
- Seven notes pages have no subject class behind them (3D Printer, Boss, Coins, Crystal Monster,
  Drop Rate, Skilling Bonus, Tome Bonus): the bonus lists' pages, checked only by `bonus_rows.json`.
- No test compares a note with the cell it replaces.

## Incorrect values

| Page | Row | The note | The game | Code |
|---|---|---|---|---|
| Weekly Battles Notes | tasks 18, 20, 21, 22, 24 | Requires 100 K Crabcake (Green Mushroom, Ram, Stiltmole, Choccie) kills | `5 Digits of Crabcake Kills`: `Math.ceil(getLOG(kills))` ≥ 5, `getLOG = ln(max(x,1))/2.30259`, so 10,001 kills or more | `_customBlock_WeeklyBoss` BossTask 17, 19…; `getLOG` |
| Equinox Notes | dream (Mob Arena) | Reach round 115 in the **Pet Arena** … 4 **Pets** | … the **Mob Arena** … 4 **Mobs** | dream text |
| Equinox Notes | dream (cogs) | … with **Double Ultimate** Cogs | … with **Ulti Double** Cogs | dream text |
| Tesseract Notes | Fractal Tesseract | +1.00x higher bonuses (a calculator starting at 1.00) | (1 + {0.01 per level})x | data drawn per level |
| Killroy Notes | Shop tier 2 header | After unlocking Killroy Prime from The Rift | Opens at Rift level 50 | Killroy shop rows |
| Cooking Notes | meals | Turkey a la Thank, Head Chef Bread, Misterloin Steak … (8) | Turkey of Thank, Chef Geustloaf, MrLoin Steak … | meal names |
| Caverns Notes | Reanimated Hand | Reanimated Hand | Reainmated Hand (the game's misspelling) | case text |

The Dungeon rooms' `pass`/`wazam` notes repeat the game's score where they give one (20, 100, 10, 27 …);
none contradicts it. The Dungeon notes for rooms 25, 26, 14, 16, 33 replace a score with a description
and no number.

## Notes repeating the game (to delete)

- Rewordings of game text the module draws: Equinox 5, Button 17 (`Res. XP` → `Research XP`),
  Killroy 6 (headers and reader names), Caverns 2, Area 2 (`The Ol Straightaway`), Card Pack 4
  (`Yum Yum Desert Cards*`, three `{{ItemDisplay|…}}*` cards), Post Office 24 (the box name moved out of
  its field).
- Bubba More Sides: `+{1 per level}` written over the game's `+{` and `$` (the highest roll).

## Game facts in notes (to draw)

- Weekly Battles: the kill threshold a "Digits" task asks (5 tasks).
- Farming: "and defeating Greg Lore Boss in Spelunking" added to a crop requirement.
- Equinox: "Unlocks Dreamer Damage Special Talent Book" for `New Star Talent`.
- Breeding: `from` on Green Mushroom, Sandy Pot, Sheepie, Purp Mushroom (the unlock order); spice
  names `Spice 1`…`Spice 23` → `Grasslands Spice` … (43 cells): the territory's name.
- Verminous (`EnemyNote`): `area`, `world`.
- The 31 bonus rows not read (Skilling Bonus 29, 3D Printer 1, Coral Reef 1).
- About 60 rule remarks, listed in W43's survey with their code.

## Wiki names (kept: the game has none, or a placeholder)

Worship totems 8 (`Totem 1` → `Goblin Gorfest`) and ranks 17 (`Rank 7` → `Lava Tier 2`); Boss attacks 21
(`Attack 1` → `Fireball`); Coral Reef corals 5 (`Coral 0` → `Brain Coral`); Farming crops 223
(`Basic 1` → `Apple`, `SUSHI` → `Sushi 9`); Area labels 140 (`B10 - Birch Enclave`); Arcade buckets 6;
Skilling 30; Minigames 12; Dungeons 7; Construction 5; Gallery 3.

`Data:Worlds Notes` names two features by the Worship note's totem name (`Forest Outskirts/Goblin Gorfest`):
emptied, Worship's notes leave those two Worlds notes matching no row.

## Hidden rows and pictures

Worlds hides 17 features (`hide=1`: souls, NPCs, enemies); Portal Requirements, Colosseum, Random Events
replace 5 pictures; Post Office fills one empty picture (`File:.png`). Alchemy/Vials draws 84
`Item <name>` labels only with the notes page emptied (to trace).

## Note templates

| Template | Calls | Pages | Fields used | Stores Cargo |
|---|---|---|---|---|
| CavernsNote | 12 | 1 | description 6, challenge 6, display 5, note 1 | no |
| SkillMasteryNote | 8 | 1 | note 7, display 1 | no |
| SailingNote | 2 | 1 | display 2 | no |
| TalentNote | 80 | 1 | note 75, max 4, source 2 | yes |
| TomeNote | 94 | 1 | display 94, note 1 | yes |
| TasksNote | 52 | 1 | note 52 | yes |
| NPCNote | 73 | 73 | note 73 | yes |
| QuestNote | 111 | 47 | note 110 | yes |
| CompanionNote | 51 | 1 | inPetMart 36, petMartPrice 36, hasUpgrade 26 | yes |
| EnemyNote, GemShopNote, SpelunkingNote | 1 each | 1 each | area/world; image; none | yes |

`TableNote` covers every field of the three page-text templates (cell, note).

## Written item sources repeating a game source (157 calls)

| Written | Items | The game's source |
|---|---|---|
| Weekly Battles, On Rotation | Gold Pocketwatch, Silver Pocketwatch, Pink Headband, The Crow Perch | WeeklyShop (`WeeklyBossShopRepo`) |
| Dungeons / Igloo's Basement | Palm Tree Log, Ice Dollar, Platinum Ore (Dungeon), Wispy Tree Log | Dungeon |
| Character Creation | Baseball Hat, Grey Beret, Propeller Cap, Traffic Cone | Custom: Starter Hat |
| Mimics, Quest | Sesame Seed | Drop: Active Mimics (1/100) |
| Fishing Minigame | Megalodon | Custom: Catch the Megalodon |
| Sprout Spirit | Straw Hat | Drop: Sprout Spirit |

Event-named written sources (about 70: `Giftmas 2024` on Leafy Ring beside the game's `EventBox: Golden
Oyster`; `Giftmas 2025` beside `EventMinigame`) name the event, the game the box: not the same source on
their face. 22 written sources stand alone (no game source for the item).

## Mutation calculator (Gaming)

- Chance to evolve per growth cycle at Mutate level L: `0.13 + 0.11·L/(150+L)`, shown
  `floor(1e4·x)/100` % (`GamingStatType("SproutGrowthCHANCEperMUT")`).
- Bit cost of the next level: `(25 + 10·(L+1) + (L+1)²) · 1.3^L` (`GamingStatType("MutateUpgCosts")`).
- Both held: `facts/world5/gaming_shop_rules.py`, `GamingShopUpgradeRepo` row `mutate` (level `Gaming[7]`).
- The section today: `{{#invoke:Gaming|mutations}}` (the mutations list). The calculator is a card
  beside it in the Fertilizer form (`{{#invoke:Gaming|fertilizer}}`).
