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
| Compass | Compass, Wind Walker | 140 |  | 2 |  |  |
| Alchemy Bubbles | Alchemy, Contact Lense, Alchemy/Vials (+6) | 120 | 3 | 8 | 63 | Each cauldron page draws its own Essence bubble (60, or 100 in High-IQ); the 'differs' crossed cauldrons. |
| Upgrade Vault | Upgrade Vault, Research, Sailing (+6) | 73 |  | 2 | 1 |  |
| Meals | Cooking, Breeding, Laboratory (+1) | 70 |  |  | 1 |  |
| Arcade | Arcade, Coins, Forging (+2) | 60 |  | 9 |  |  |
| Summoning | Summoning | 59 |  |  |  |  |
| Exotic Market | Farming | 58 |  |  |  |  |
| Shiny Pets | Breeding | 56 |  |  | 6 |  |
| Grimoire | Grimoire, Death Bringer | 47 |  |  |  |  |
| Tesseract | Tesseract, Arcane Cultist | 46 |  | 1 |  |  |
| Fountain | The Caverns, The Caverns/Sentinel Passages | 39 |  | 12 |  |  |
| Spelunking Shop | Spelunking | 38 |  | 6 |  |  |
| Royal Armory | Royal Armory, Royal Guardian | 30 |  | 15 | 1 | The `$` rows that follow their own level now come from the repository row, as the Armory page reads them. |
| Prayers | Prayers, Worship, Rooted Soul (+8) | 29 | 1 | 2 |  | The one 'differs' compares the page's bonus with the list's curse; both agree with the game. |
| RNG Items | Dungeons, Frostbite Tundra Achievements, Achievements (+7) | 29 |  |  |  | Same once the list counts the item's own level (offset −1), as Module:DungeonItems does. |
| Legend Talents | Legend Talents, Research | 28 |  |  |  |  |
| Gaming Palette | Gaming | 27 |  |  |  |  |
| Sneaking | Sneaking, Coral Reef, Alchemy/Vials | 22 |  | 8 |  |  |
| Sushi Station | Sushi Station | 21 |  | 7 |  |  |
| Cove | The Caverns, The Caverns/Sentinel Passages | 19 |  |  |  | Each upgrade's `$` is its bonus as a discount (`Cglunko_upgCost`): the list now draws it. |
| Spelunking Lore | Spelunking, Chapter Two 'Decay Surrounds', Amber Stamp (+9) | 18 |  |  |  |  |
| Cosmo Upgrades | The Caverns, Forging, Smithing (+1) | 14 |  | 2 |  | Beeg Beeg Forge compounds, `floor(3^level)` (`CosmoBonusQTY`): the list now draws it so. |
| Minehead | Minehead, Mr Minehead's Depth Charge | 14 |  |  |  |  |
| Cards | Cards, Alien Hive Chunk Card, Alien Hive Chunk (+9) | 12 |  | 240 |  |  |
| Guild Bonuses | Guild Bonuses, Guilds, Tips and Tricks (+1) | 12 |  |  |  |  |
| Atom Collider | Atom Collider, Cooking, Tips and Tricks | 11 |  |  |  |  |
| Farming Market | Farming, Farming/Market | 7 |  |  |  |  |
| Monuments | The Caverns, The Caverns/Shallow Caverns, The Tome (+6) | 7 | 17 | 1 |  | The rewards table gives scale and cap, no per-level value; the 'differs' are other rows. |
| Zenith Market | Zenith Market | 7 |  |  |  |  |
| Salt Lick | Salt Lick, Dioxide Synthesis, Meaty Traps (+9) | 5 |  |  |  |  |
| Land Ranks | Farming | 4 |  | 15 |  |  |
| Royal Statues | Royal Guardian | 4 |  |  |  | Same: `1 + (base + per × (level − 1)) / 100`. |
| Dancing Coral | Coral Reef, Dancing Coral, Neon Coral (+5) | 3 |  | 3 |  |  |
| Coral Kid | Coral Reef, Divinity, Coral Kid (+2) | 2 |  | 4 |  |  |
| Divinity | Divinity, Elemental Sorcerer, Research (+9) |  |  | 15 |  |  |
| Emperor | Emperor |  |  | 9 |  |  |
| Family Bonuses | Family bonus, Arcane Cultist, Archer (+5) |  | 1 | 9 | 7 | Drawn on the class pages; the matches there are other rows. |
| Jar Collectibles | The Caverns/Underground Overgrowth |  |  | 35 |  |  |
| Measurements | The Caverns, The Caverns/Minau, The Caverns/Cosmo (+2) |  | 15 | 2 |  | The measurements table gives text and stat, no per-level value; the 'differs' are other rows. |
| Orblet Market | Orblet, Alchemy/Kazam Cauldron, Alchemy/Power Cauldron (+9) |  | 1 | 1 | 6 | Found by name on the cauldron pages (a bubble is also called BARGAIN); the upgrades are on Royal Guardian. |
| Orion | Orion |  |  |  | 6 |  |
| Passive Stats | Dungeons, Death Bringer, Arcane Cultist (+9) |  | 7 | 1 |  | The Dungeons page lists the passives as a hand-written table of maximums; the 'differs' rows are RNG items the stat's name matched. Not drawn per level. |
| Poppy | Poppy |  |  |  | 6 |  |
| Post Office | Post Office, Smithing, Post Office/calculator (+1) |  |  | 56 |  |  |
| Research | Research |  |  | 48 |  |  |
| Shrines | Construction, Spontaneity Salts, Rooted Soul (+9) |  | 7 | 1 |  | The shrine articles say "15% Base / 3% per Level" by hand: right, not drawn per level. |
| Stamps | Stamps, Agile Stamp, Copper Chopper (+9) |  |  | 119 |  |  |
| Stickers | Farming |  |  | 7 |  |  |
| Talents | Talents, Divine Knight, Gaming (+8) |  | 3 | 115 | 218 | Drawn on the class pages (Module:Talent) without a per-level value; W37 redraws them as cards. |
| The Bell | The Caverns |  |  | 1 | 6 |  |

Totals: 1131 same, 55 differ, 756 drawn without a per-level value, 321 on no page found.

