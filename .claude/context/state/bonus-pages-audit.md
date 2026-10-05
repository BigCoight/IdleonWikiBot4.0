# The systems' own pages against the bonus lists

For each system whose bonus rows carry a curve, the pages that draw it (the page the
list links to, and every page a search finds its rows on, changelogs left out) were
read live, each bonus's row found by name or by the game's text. **Same**: the page
draws the bonus per level and gives the list's value at levels 1, 10 and 100 (its
`{`, its `}` as one plus it over 100 or as `(1 + {per level})`, or its `$`). **No
per-level**: the row is there with no per-level value. **No row**: no page found
lists it. Audit: `.claude/scratch/W32/pages_audit.py`; rows in
`bonus-pages-audit.json` beside it.

| System | Pages | Same | Differs | No per-level | No row | Note |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Cards | Cards, Alien Hive Chunk Card, Alien Hive Chunk (+9) | 256 |  |  |  |  |
| Compass | Compass, Wind Walker | 141 |  | 2 |  |  |
| Alchemy Bubbles | Alchemy, Contact Lense, Alchemy/Vials (+6) | 121 | 3 | 8 | 64 | Each cauldron page draws its own Essence bubble (60, or 100 in High-IQ); the 'differs' crossed cauldrons. |
| Stamps | Stamps, Agile Stamp, Copper Chopper (+9) | 119 |  |  |  |  |
| Upgrade Vault | Upgrade Vault, Sailing, Research (+6) | 74 |  | 2 | 1 |  |
| Meals | Cooking, Breeding, Farming (+3) | 72 |  |  |  |  |
| Arcade | Arcade, Smithing, Trapping (+6) | 69 | 1 |  |  |  |
| Talents | Talents, Divine Knight, Gaming (+5) | 61 | 12 | 4 | 260 | Drawn on the class pages as talent cards from the game's own scalings; the 'differs' are other rows a name matched. |
| Summoning | Summoning | 60 |  |  |  |  |
| Exotic Market | Farming, Sailing | 58 |  |  |  |  |
| Shiny Pets | Breeding | 56 |  |  | 6 |  |
| Sneaking | Sneaking, Coral Reef, Alchemy/Vials | 56 | 1 |  |  |  |
| Research | Research, Farming, Cooking (+1) | 48 |  |  |  |  |
| Grimoire | Grimoire, Death Bringer | 47 |  |  |  |  |
| Tesseract | Tesseract, Arcane Cultist | 46 |  | 1 |  |  |
| Spelunking Shop | Spelunking | 41 |  | 3 |  |  |
| Fountain | The Caverns, The Caverns/Sentinel Passages | 39 |  | 12 |  |  |
| Jar Collectibles | The Caverns/Underground Overgrowth | 35 |  |  |  |  |
| Royal Armory | Royal Armory, Royal Guardian | 30 |  | 15 | 1 | The `$` rows that follow their own level now come from the repository row, as the Armory page reads them. |
| Prayers | Prayers, Worship, Rooted Soul (+5) | 29 | 1 | 2 |  | The one 'differs' compares the page's bonus with the list's curse; both agree with the game. |
| RNG Items | Dungeons, Frostbite Tundra Achievements, Achievements (+9) | 29 |  |  |  | Same once the list counts the item's own level (offset −1), as Module:DungeonItems does. |
| Legend Talents | Legend Talents, Crystal Monster, Research | 28 |  |  |  |  |
| Gaming Palette | Gaming, Sailing | 27 |  |  |  |  |
| Monuments | The Caverns, The Caverns/Shallow Caverns, The Tome (+7) | 23 | 2 |  |  | The rewards table gives scale and cap, no per-level value; the 'differs' are other rows. |
| Sushi Station | Sushi Station | 21 |  | 7 |  |  |
| Post Office | Post Office, Smithing, Post Office/calculator (+4) | 20 | 40 |  |  | Each box bonus is drawn per box spent, the same curve counted from the box's threshold (its offset); the list counts the bonus level. |
| Cove | The Caverns, The Caverns/Sentinel Passages, Drop Rate | 19 |  |  |  | Each upgrade's `$` is its bonus as a discount (`Cglunko_upgCost`): the list now draws it. |
| Land Ranks | Farming | 19 |  |  |  |  |
| Spelunking Lore | Spelunking, Chapter Two 'Decay Surrounds', Amber Stamp (+9) | 18 |  |  |  |  |
| Divinity | Divinity, Elemental Sorcerer, Research (+9) | 17 |  |  |  |  |
| Measurements | The Caverns, The Caverns/Minau, The Caverns/Cosmo (+2) | 16 | 1 |  |  | The measurements table gives text and stat, no per-level value; the 'differs' are other rows. |
| Cosmo Upgrades | The Caverns, Forging, Smithing (+1) | 14 |  | 2 |  | Beeg Beeg Forge compounds, `floor(3^level)` (`CosmoBonusQTY`): the list now draws it so. |
| Minehead | Minehead, Mr Minehead's Depth Charge | 14 |  |  |  |  |
| Guild Bonuses | Guild Bonuses, Guilds, Tips and Tricks (+1) | 13 |  |  |  |  |
| Atom Collider | Atom Collider, Cooking, Tips and Tricks (+3) | 11 |  |  |  |  |
| Emperor | Emperor, Sneaking, Drop Rate (+1) | 9 |  |  |  |  |
| Shrines | Construction, Spontaneity Salts, Clover Shrine (+9) | 9 |  |  |  | The shrine articles say "15% Base / 3% per Level" by hand: right, not drawn per level. |
| Passive Stats | Dungeons, Death Bringer, Arcane Cultist (+9) | 8 |  |  |  | The Dungeons page lists the passives as a hand-written table of maximums; the 'differs' rows are RNG items the stat's name matched. Not drawn per level. |
| Farming Market | Farming, Farming/Market | 7 |  |  |  |  |
| Stickers | Farming, Sailing | 7 |  |  |  |  |
| Zenith Market | Zenith Market | 7 |  |  |  |  |
| Salt Lick | Salt Lick, Explosive Salts, Redox Salts (+9) | 5 |  |  |  |  |
| Coral Kid | Coral Reef, Divinity, Coral Kid (+2) | 4 | 2 |  |  |  |
| Dancing Coral | Coral Reef, Dancing Coral, Neon Coral (+5) | 4 | 2 |  |  |  |
| Orion | Orion, Smithing, Worship (+5) | 4 | 2 |  |  |  |
| Royal Statues | Royal Guardian, Drop Rate | 4 |  |  |  | Same: `1 + (base + per × (level − 1)) / 100`. |
| Family Bonuses | Family bonus, Arcane Cultist, Archer (+3) | 3 | 2 | 2 | 11 | Drawn on the class pages; the matches there are other rows. |
| Poppy | Poppy, Coins | 3 | 4 |  |  |  |
| The Bell | The Caverns | 2 | 5 |  |  |  |
| Orblet Market | Orblet, Alchemy/Kazam Cauldron, Alchemy/Quicc Cauldron (+9) |  | 1 | 1 | 6 | Found by name on the cauldron pages (a bubble is also called BARGAIN); the upgrades are on Royal Guardian. |

Totals: 1823 same, 79 differ, 61 drawn without a per-level value, 349 on no page found.

