# Which bot tables take cards

W19, 2026-10-03. Every table drawn through `Module:GameTable` on the 64 articles that use it, probed with
the sandbox rule in `scribunto-console` (saves nothing): 219 calls, 133 tables, no errors. Decision 19:
a text column gives **upgrade** cards, names and numbers give **numbers** cards; `style=table` keeps a
table. The recommendation column is for the maintainer to confirm or change, table by table.

Reasons for keeping a table: entries side by side (`perRow`); columns without headings (a card would
have no labels); a progression read down its columns (levels and costs); one column; three short
columns or fewer (fits a phone as a table).

## Totals

| Recommended | Tables |
| --- | ---: |
| upgrade | 71 |
| table | 44 |
| numbers | 11 |
| board | 7 |

## Tables

| Table | Rows | Columns | Rule | Recommended | Why | Articles |
| --- | ---: | --- | --- | --- | --- | --- |
| Alchemy.charge `charge` (Charge Requirement for each bubble) | 35 | Unlocked, Charge needed | table | **table** | entries side by side (perRow) | Alchemy |
| Alchemy.gift `gift` (Level up Gift drops) | 16 | Type, Name, Chance, Condition, Notes | upgrade | **upgrade** | the rule | Alchemy |
| Alchemy.shop `shop1` (Liquid Shop 1) | 9 | (none), Name, Description, Base Cost, Notes | upgrade | **upgrade** | the rule | Alchemy |
| Alchemy.shop `shop2` (Liquid Shop 2) | 9 | (none), Name, Description, Base Cost, Notes | upgrade | **upgrade** | the rule | Alchemy |
| Alchemy.shopCosts `costs` (Bargain Tag Costs) | 14 | Purchase, Cost | numbers | **table** | a progression read down its columns | Alchemy |
| Alchemy.shopCosts `costs` (Decent Obol Costs) | 4 | Purchase, Cost, Cumulative Cost, Average Cost | numbers | **table** | a progression read down its columns | Alchemy |
| Alchemy.shopCosts `costs` (Grand Obol Costs) | 4 | Purchase, Cost, Cumulative Cost, Average Cost | numbers | **table** | a progression read down its columns | Alchemy |
| Alchemy.shopCosts `costs` (Mediocre Obol Costs) | 4 | Purchase, Cost, Cumulative Cost, Average Cost | numbers | **table** | a progression read down its columns | Alchemy |
| Alchemy.shopCosts `costs` (Water Costs) | 16 | Purchase, Cost, Cumulative Cost, Average Cost | numbers | **table** | a progression read down its columns | Alchemy |
| Alchemy.shopOdds `odds` (Decent Obols) | 17 | (none), Name, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Alchemy |
| Alchemy.shopOdds `odds` (Grand Obols) | 20 | (none), Name, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Alchemy |
| Alchemy.shopOdds `odds` (Mediocre Obols) | 8 | (none), Name, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Alchemy |
| Alchemy.shopOdds `odds` (Weak UPG Stones) | 5 | (none), Name, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Alchemy |
| Alchemy.sigils `sigils` | 24 | Sigil Name, Points to Unlock Points to Boost, Effect (Unlocked/Boosted/Ionized/Ethereal/Eclectic) | upgrade | **upgrade** | the rule | Alchemy |
| Alchemy.vialLevels `vialLevels` (Vials by Level) | 13 | Vial Level, Vial Color, Required Material, Required Liquid, Total Materials, Total Liquid | numbers | **numbers** | the rule | Alchemy/Vials |
| Alchemy.vials `vials` (Vials) | 86 | Name, Item, Score+, Liquid, Description | upgrade | **upgrade** | the rule | Alchemy/Vials |
| BonusBallot.bonuses `bonuses` | 34 | Image, Buff, Type | upgrade | **upgrade** | the rule | Bonus Ballot |
| Breeding.arena `arena` | 16 | Rounds Defeated, Reward Unlocked | numbers | **table** | three short columns or fewer: fits a phone as a table | Breeding |
| Breeding.arenaWaves `arenaWaves` (Pet Arena First 200 Waves) | 50 | (none), (none), (none), (none), (none), (none) | numbers | **table** | columns without headings: a card would have no labels | Breeding |
| Breeding.eggs `eggs` | 11 | Egg, Base Exp, Mob Power Cap, Next Mob Chance, Chance To Rank Up | numbers | **numbers** | the rule | Breeding |
| Breeding.genetics `genetics` | 34 | Genetic, Type, Cooldown, Genetic Effects | upgrade | **upgrade** | the rule | Breeding |
| Breeding.hearts `hearts` | 10 | Image, Heart, Multi Required, Days to Obtain | numbers | **table** | a progression read down its columns | Breeding |
| Breeding.mobs `mobs` | 17 | Name, Normal, Shiny, Genetic, Shiny Effect, (none), Unlocked From | numbers | **numbers** | the rule | Breeding |
| Breeding.shinyLevels `shinyLevels` | 20 | Level, Days to Obtain | table | **table** | entries side by side (perRow) | Breeding |
| Breeding.spices `spices` (Territory & Spices) | 27 | Territory Name, Forage Amount, Foraged Spice | numbers | **table** | three short columns or fewer: fits a phone as a table | Breeding |
| Breeding.territories `territories` (Territory Fights) | 27 | Territory Name, Group Name, Total Health, Enemies | upgrade | **upgrade** | the rule | Breeding |
| Breeding.upgrades `upgrades` | 13 | Level Unlocked, Upgrade, Max Level, Total Upgrade Costs, Description | upgrade | **upgrade** | the rule | Breeding |
| Bubba.bonuses `bonuses` | 7 | Image, Bonus per Level | numbers | **table** | three short columns or fewer: fits a phone as a table | Bubba the Chonky Seal's Arctic Market of Meats |
| Bubba.gifts `gifts` | 6 | Gift, (none), Description | upgrade | **upgrade** | the rule | Bubba the Chonky Seal's Arctic Market of Meats |
| Bubba.megaflesh `megaflesh` | 12 | Megaflesh, (none), Description | upgrade | **upgrade** | the rule | Bubba the Chonky Seal's Arctic Market of Meats |
| Bubba.upgrades `upgrades` | 28 | Upgrade, (none), Effect | upgrade | **upgrade** | the rule | Bubba the Chonky Seal's Arctic Market of Meats |
| Clamworks.promotions `promotions` | 15 | Level, Effect | numbers | **table** | three short columns or fewer: fits a phone as a table | The Clamworks |
| Clamworks.upgrades `upgrades` | 9 | Upgrade, Effect | upgrade | **upgrade** | the rule | The Clamworks |
| Cooking.meals `meals` | 74 | Name, Effect, Flavor Text | upgrade | **upgrade** | the rule | Cooking |
| CoralReef.corals `corals` | 4 | Coral, Bonus, Max Level, Initial cost, Cost increase multi, Level Costs | upgrade | **upgrade** | the rule | Coral Reef |
| CoralReef.dancing `dancing` | 9 | Coral Type, Cost, Bonus | upgrade | **upgrade** | the rule | Dancing Coral |
| CoralReef.fish `fish` | 4 | Fish, Coral Unlocked, Location, POW Required | numbers | **numbers** | the rule | Coral Reef |
| CoralReef.kid `kid` | 6 | Upgrade #, Effect, Unlocked at, Upgrade cost | upgrade | **upgrade** | the rule | Coral Kid |
| Equinox.dreams `dreams` | 36 | №, Dream, Upgrade/Unlock | upgrade | **upgrade** | the rule | Equinox |
| Equinox.nightmares `nightmares` | 41 | Nightmare, Upgrade/Unlock | upgrade | **upgrade** | the rule | Equinox |
| Equinox.upgrades `upgrades` | 14 | Upgrade, Description, Unlocks | upgrade | **upgrade** | the rule | Equinox |
| Events.box | 41 | Item, Chance, Amount | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Anniversary/2024, Events/Anniversary/2025, Events/Ann |
| Events.prizes (5th Year Ticket Prizes) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Anniversary/2026 |
| Events.prizes (Bittersweet Bites Prizes) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Valenslimes Day/2026 |
| Events.prizes (Buried Treasure Prizes) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Summer Break/2025, Events/Summer Break/2026 |
| Events.prizes (Pots o' Gold Prizes) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Goldrush/2026 |
| Events.prizes (Prize Wheel) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Cropfall/2025 |
| Events.prizes (Singed Cards) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Cropfall/2026 |
| Events.prizes (Ticket Prizes) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Giftmas/2025 |
| Events.prizes (Wheel Spin Prizes) | 6 | Prize, Chance | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Anniversary/2025, Events/Giftmas/2024, Events/Valensl |
| Events.shop | 12 | Upgrade, 18}} Price, Description | upgrade | **upgrade** | the rule | Events/Anniversary/2026, Events/Goldrush/2026, Events/Valens |
| Events.shop (Giftmas Shop) | 12 | Upgrade, 18}} Price, Description | upgrade | **upgrade** | the rule | Events/Giftmas/2025 |
| Events.shop (Shop) | 8 | Upgrade, 18}} Price, Description | upgrade | **upgrade** | the rule | Events/Anniversary/2025, Events/Cropfall/2025, Events/Cropfa |
| Events.uses | 3 | Outcome, Chance, Amount | numbers | **table** | three short columns or fewer: fits a phone as a table | Events/Summer Break/2026 |
| Farming.crops `crops` | 21 | Name, Evo-Chance, Time to collect, Base Exp | numbers | **numbers** | the rule | Farming |
| Farming.landRanks `landRanks` | 20 | Image, Land Rank, Name, Value, Bonus | upgrade | **upgrade** | the rule | Farming |
| Farming.seeds `seeds` | 7 | Name, Base Evolution Chance, Available Crops Amount, Notes | numbers | **numbers** | the rule | Farming |
| Farming.stickers `stickers` | 9 | Image, Sticker, Seed Type, Bonus | upgrade | **upgrade** | the rule | Farming |
| Gaming.palette `palette` | 37 |  | board | **board** | already a board (p.cards) | Gaming |
| Gaming.superbits `superbits-0` | 24 |  | board | **board** | already a board (p.cards) | Gaming |
| Gaming.superbits `superbits-1` | 24 |  | board | **board** | already a board (p.cards) | Gaming |
| Gaming.superbits `superbits-2` | 21 |  | board | **board** | already a board (p.cards) | Gaming |
| Grimoire.upgrades `upgrades` (All Grimoire upgrades) | 55 | Image, Name, Bonus, Bone Type, Upg To Unlock, Max level, Notes | upgrade | **upgrade** | the rule | Death Bringer |
| Guilds.giftbox `giftbox` (Guild Giftboxes) | 20 | Item Type, Name, Quantity, Chance, Notes | numbers | **numbers** | the rule | Guild Giftbox |
| Guilds.tasks `tasks` (Daily Guild Tasks) | 13 | Task, Objective, GP, Notes, Rotates | upgrade | **upgrade** | the rule | Guilds |
| Guilds.tasks `tasks` (Weekly Guild Tasks) | 7 | Task, Objective, GP, Notes, Rotates | upgrade | **upgrade** | the rule | Guilds |
| JellyOperator.cellLevels `cellLevels` | 19 | LV, EXP to Next LV, EXP from LV 0, Cell DMG Bonus | numbers | **table** | a progression read down its columns | Jelly |
| JellyOperator.cells `cells` | 8 | Cell, (none), Unlocked By, Slots, Base DMG, Attacks Every, Base DPS, Passive (All Cells), Special | numbers | **numbers** | the rule | Jelly |
| JellyOperator.obstructions `obstructions` | 72 | #, Obstruction, (none), HP, Time Limit, Critical Condition Kill Every, Bonus for Removing It | upgrade | **upgrade** | the rule | Jelly |
| JellyOperator.tiers `tiers` | 25 | LV, Cost of LV, Total Cost | numbers | **table** | a progression read down its columns | Jelly |
| JellyOperator.upgrades `upgrades` | 40 | #, Upgrade, (none), Max LV, Effect, Research LV, First Cost, Cost ×/LV, Cost to Max | upgrade | **upgrade** | the rule | Jelly |
| Killroy.rooms `Rooms` | 6 | Upgrade, Runs to unlock, Effect, Formula | upgrade | **upgrade** | the rule | Killroy's Slaughterhouse |
| Killroy.shop `skull-shop-1` | 10 |  | board | **board** | already a board (p.cards) | Killroy's Slaughterhouse |
| Killroy.shop `skull-shop-2` | 5 |  | board | **board** | already a board (p.cards) | Killroy's Slaughterhouse |
| Killroy.shop `skull-shop-3` | 5 |  | board | **board** | already a board (p.cards) | Killroy's Slaughterhouse |
| Laboratory.chips `chips` (Chip Table) | 22 | Image, Name, Effect, Repository Cost, Next Available | upgrade | **upgrade** | the rule | Laboratory |
| Laboratory.jewels `jewels` (Jewel Table) | 24 | Image, Name, Effect (Base/Spelunker Obol Node), Jewel Spinner Cost, Next Available | upgrade | **upgrade** | the rule | Laboratory |
| Laboratory.nodes `nodes` | 18 | Image, Name, Effect | upgrade | **upgrade** | the rule | Laboratory |
| LegendTalents.talents `talents` | 40 | Image, Name, Description, MaxLV | upgrade | **upgrade** | the rule | Legend Talents |
| Minehead.opponents `opponents` | 32 | Minehead, Introduction, Bonus, Hp, Depth Charges | upgrade | **upgrade** | the rule | Mr Minehead's Depth Charge |
| Minehead.upgrades `upgrades` | 30 | Name, (none), Max Level, Description, Research Level Required | upgrade | **upgrade** | the rule | Mr Minehead's Depth Charge |
| MultiMeritocracy.bonuses `bonuses` | 27 | Image, Buff | upgrade | **upgrade** | the rule | Multi Meritocracy |
| Orion.bonuses `bonuses` | 6 | Image, Stat Bonus per Upgrade | numbers | **table** | three short columns or fewer: fits a phone as a table | Orion the Great Horned Owl's Feather Enterprise |
| Orion.megas `megas` | 10 | Image, Name, Description | upgrade | **upgrade** | the rule | Orion the Great Horned Owl's Feather Enterprise |
| Orion.upgrades `upgrades` | 9 | Image, Name, Feathers to Unlock, Bonus Per Level | upgrade | **upgrade** | the rule | Orion the Great Horned Owl's Feather Enterprise |
| Poppy.bonuses `bonuses` | 7 | Image, Bonus per Level | numbers | **table** | three short columns or fewer: fits a phone as a table | Poppy the Kangaroo Mouse's Fish Pond |
| Poppy.megas `megas` | 12 | Megafish, (none), Description | upgrade | **upgrade** | the rule | Poppy the Kangaroo Mouse's Fish Pond |
| Poppy.tarUpgrades `tarUpgrades` | 8 | Upgrade, (none), Effect | upgrade | **upgrade** | the rule | Poppy the Kangaroo Mouse's Fish Pond |
| Poppy.upgrades `upgrades` | 12 | Upgrade, (none), Effect | upgrade | **upgrade** | the rule | Poppy the Kangaroo Mouse's Fish Pond |
| Research.observations `observations` | 43 | Observation, Research level required, Roll required, Location Hint, Location Found | upgrade | **upgrade** | the rule | Research |
| Research.postyNotes `postyNotes` | 14 | Posty Note, Description, Level unlocked | upgrade | **upgrade** | the rule | Research |
| Research.shapes `shapes` | 10 | Image, Shape, Effect | upgrade | **upgrade** | the rule | Research |
| Sneaking.charms `charms` | 25 | Item, Description, Drop Rate, Source | upgrade | **upgrade** | the rule | Sneaking |
| Sneaking.emporium `emporium` | 47 | Bonus, Description, Price, Notes | upgrade | **upgrade** | the rule | Sneaking |
| Sneaking.floors `floors` | 12 | (none), (none), (none), (none), (none), (none), (none) | upgrade | **table** | columns without headings: a card would have no labels | Sneaking |
| Sneaking.gems `gems` | 8 | (none), (none), (none), (none) | upgrade | **table** | columns without headings: a card would have no labels | Sneaking |
| Sneaking.helmets `helmets` | 15 | Name, Drop Rate, Source | numbers | **table** | three short columns or fewer: fits a phone as a table | Sneaking |
| Sneaking.pristine `pristine` | 23 | (none), (none) | table | **table** | entries side by side (perRow) | Sneaking |
| Sneaking.scientist `scientist` | 10 | Image, Name, Bonus | upgrade | **upgrade** | the rule | Farming |
| Sneaking.symbols `symbols` | 3 | Item, Bonus | numbers | **table** | three short columns or fewer: fits a phone as a table | Sneaking |
| Sneaking.untie `untie` | 11 | Character, Floor | numbers | **table** | three short columns or fewer: fits a phone as a table | Sneaking |
| Sneaking.upgrades `upgrades` | 28 | Upgrade, Bonus, 24px}} Cost | upgrade | **upgrade** | the rule | Sneaking |
| Sneaking.weapons `weapons` | 12 | (none), (none), (none), (none) | numbers | **table** | columns without headings: a card would have no labels | Sneaking |
| Spelunking.pageReads (Levels per Read) | 48 | Levels gained, Fewest pages that can give it, Fewest pages that always give it | numbers | **table** | a progression read down its columns | Spelunking |
| Summoning.upgrades `blue` (Blue Essence Upgrades) | 10 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Summoning.upgrades `cyan` (Cyan Essence Upgrades) | 13 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Summoning.upgrades `green` (Green Essence Upgrades) | 9 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Summoning.upgrades `purple` (Purple Essence Upgrades) | 9 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Summoning.upgrades `red` (Red Essence Upgrades) | 9 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Summoning.upgrades `teal` (Teal Essence Upgrades) | 11 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Summoning.upgrades `white` (White Essence Upgrades) | 10 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Summoning.upgrades `yellow` (Yellow Essence Upgrades) | 11 | Image, Name, Description, link=]] Cost, Max Lvl | upgrade | **upgrade** | the rule | Summoning |
| Tesseract.upgrades `upgrades` (All Tesseract upgrades) | 63 | Image, Name, Bonus, Tachyon Type, Upg To Unlock, Max level | upgrade | **upgrade** | the rule | Arcane Cultist |
| UpgradeVault.glimbo `glimbo` | 22 | Material Required, Vault Upgrade, Glimbo BOGO Offer | numbers | **table** | three short columns or fewer: fits a phone as a table | Glimbo's Swap Meet |
| UpgradeVault.upgrades `upgrades` (Upgrade Vault Bonuses) | 90 | Upgrade, Bonus, Cost, Upgrades Required, Notes | upgrade | **upgrade** | the rule | Upgrade Vault |
| WeeklyBattles.actions `attackActions` (List Of Possible Attack Actions) | 9 | Action | upgrade | **table** | one column: already a list | Weekly Battles |
| WeeklyBattles.actions `buffActions` (List Of Possible Buff Actions) | 8 | Action | upgrade | **table** | one column: already a list | Weekly Battles |
| WeeklyBattles.actions `miscActions` (List Of Possible Misc Actions) | 5 | Action | upgrade | **table** | one column: already a list | Weekly Battles |
| WeeklyBattles.items `items` (Item Rewards) | 9 | Item, Price, Description | upgrade | **upgrade** | the rule | Weekly Battles |
| WeeklyBattles.tasks `tasks` (List Of Possible Tasks) | 25 | Task, Description | upgrade | **upgrade** | the rule | Weekly Battles |
| WindWalker.abominations `abominations` (Abominations) | 35 | Area, Name, HP, Weakness, Upgrade, Upgrade cost | numbers | **numbers** | the rule | Wind Walker |
| WindWalker.compass `compassAbomination` (Abominations) | 35 | Name, Description, Cost, Max Lv. | upgrade | **upgrade** | the rule | Wind Walker |
| WindWalker.compass `compassElemental` (Elemental Path) | 25 | Name, Description, Cost, Max Lv. | upgrade | **upgrade** | the rule | Wind Walker |
| WindWalker.compass `compassFighter` (Fighter Path) | 32 | Name, Description, Cost, Max Lv. | upgrade | **upgrade** | the rule | Wind Walker |
| WindWalker.compass `compassMisc` (Misc.) | 4 | Name, Description, Cost, Max Lv. | upgrade | **upgrade** | the rule | Wind Walker |
| WindWalker.compass `compassNomadic` (Nomadic Path) | 39 | Name, Description, Cost, Max Lv. | upgrade | **upgrade** | the rule | Wind Walker |
| WindWalker.compass `compassSurvival` (Survival Path) | 27 | Name, Description, Cost, Max Lv. | upgrade | **upgrade** | the rule | Wind Walker |
| Worship.prayers `prayers` (Prayers) | 19 | Wave Unlocked, Prayer, Bonus, Range, Curse, Range | numbers | **numbers** | the rule | Worship |
| Worship.ranks `ranks` | 17 | Ranks, Skulls, Health Scaling | numbers | **table** | three short columns or fewer: fits a phone as a table | Worship |
| Worship.sizes `sizes` | 4 | Size, Speed, Health, Notes | upgrade | **upgrade** | the rule | Worship |
| Worship.totems `totems` (Totems) | 8 | Name, Img, Skill Req, Charge Req, Reward, Area | numbers | **numbers** | the rule | Worship |
| Worship.towers `towers` (Towers) | 9 | (none), (none), Description, Base Cost, Traits | upgrade | **upgrade** | the rule | Worship |
| ZenithMarket.purchases `purchases` | 11 | Name, Bonus (per level), Max Level, Cost to unlock, Cost to Max | upgrade | **upgrade** | the rule | Zenith Market |

Not drawn through `Module:GameTable`'s `p.draw` and so not in this list: Research's Grid (a
hand-built table; it becomes a B3 board), and the subject functions that build their own wikitext.
