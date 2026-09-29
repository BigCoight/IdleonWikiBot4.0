# What improves this -- 1.20d

The game states what a thing *does*, one row at a time, and nowhere states what improves any one number. This is that, assembled: every row of every repository whose text says it grants a bonus somebody has named.

## Unclassified fields

**19 field(s) carry text and no entry in `overrides/names/bonus_fields.toml` says what they are.** They were not read. Somebody opens each one, decides, and writes it down.

| Repository | Field | Strings |
| --- | --- | ---: |
| `BreedingGeneRepo` | `lowerLetter` | 1 |
| `EquipmentSetMemberRepo` | `effect` | 192 |
| `ItemRepo` | `itemSet.effect` | 189 |
| `ItemRepo` | `sources[].page` | 182 |
| `ItemRepo` | `specific.bonus` | 160 |
| `ItemRepo` | `specific.cardData.effect` | 273 |
| `ItemRepo` | `specific.description` | 1010 |
| `ItemRepo` | `specific.goldenFoodData.effect` | 17 |
| `ItemRepo` | `specific.misc1` | 25 |
| `ItemRepo` | `specific.misc2` | 30 |
| `ItemRepo` | `specific.stampData.effect` | 128 |
| `ItemRepo` | `specific.stampData.upgradeText` | 128 |
| `ItemRepo` | `specific.statueData.effect` | 32 |
| `ItemSourceRepo` | `item` | 1 |
| `ItemSourceRepo` | `sources[].page` | 184 |
| `OrionFeatherRepo` | `featherRequirement` | 29 |
| `SpelunkingElixirRepo` | `description` | 12 |
| `TextMarkReadoutRepo` | `at` | 75 |
| `TextMarkReadoutRepo` | `readings[].value` | 17 |

## Coverage

| | |
| --- | ---: |
| statements of an effect | 11449 |
| bonuses grouped | 33 |
| rows placed under one | 2045 |
| by the game's own key | 108 |
| by a hand-written phrase | 2035 |
| proposed by a word match | 65 |
| statements no bonus reaches | 5243 |

## What each field is

**215 (repository, field) pairs across 152 repositories**, every one of them read by a person. The unit is the pair and never the repository: `SpecificItemRepo` writes `effect` at four paths and it means a sentence at one, a machine key at another and a statistic's name at a third.

| Verdict | Pairs |
| --- | ---: |
| Effect | 144 |
| Flavour | 22 |
| Requirement | 16 |
| Label | 12 |
| Mixed | 12 |
| Reward | 8 |
| Continuation | 1 |

## The wiki's own tabs, both directions

### Pet Damage

`Template:Skillingbonus/Breeding`, read 2026-09-03. The tab lists **5**; we reach **4** of them and hold **6** it does not.

| The wiki lists | We found it as |
| --- | --- |
| Electrolyte | ELECTROLYTE |
| Croissant | Croissant |
| Wedding Cake | Wedding Cake |
| Power Bowower | Power Bowower |
| Curviture of the Paw | **nothing** |

| We hold | From | In its own words |
| --- | --- | --- |
| Arena Spirit | `TalentRepo` | Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG |
| BEAST MASTER | `TalentTreeRepo` | Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG |
| Blooming Axe | `BreedingUpgradeRepo` | +}% Mob Damage |
| Bonus 30 | `ArcadeBonusRepo` | +{% Breed Mob DMG |
| Lilac Purple | `GamingPaletteRepo` | }x Mob Damage in Breeding fights |
| Pet Punchies | `VaultUpgradeRepo` | +{% Mob Damage for all Mobs, so you can win Mob |

### Shiny Chance/Speed

`Template:Skillingbonus/Breeding`, read 2026-09-03. The tab lists **13**; we reach **12** of them and hold **3** it does not.

| The wiki lists | We found it as |
| --- | --- |
| Paint Bucket | Paint Bucket |
| Giant's Eye | Giants Eye |
| Petting the Rift | PETTING THE RIFT |
| Shiny Green Mushroom | Green Mushroom |
| Shiny Wode Board | Wode Board |
| Shiny Crescent Spud | Crescent Spud |
| Shiny Quenchie | Quenchie |
| Emerald Ulthurite | Emerald Ulthurite |
| Grand Martial of Shinytown | Grand Martial of Shinytown |
| World 4 Stuff | World 4 Stuff *(proposed only)* |
| Science Crayon | Science Crayon |
| Breedabilli | Breedabilli |
| Summoning | **nothing** |

| We hold | From | In its own words |
| --- | --- | --- |
| Bonuses/World 4/7 | `GemShopItemRepo` | Unlocks 2 Fenceyard slots, which are great for Breedability Mobs and Shiny Mobs! |
| Failsafe Restitution Cloud | `BreedingUpgradeRepo` | Unlocks the 5th Breeding Multiplier, Failure. This increases every time you fail to get a new/shiny Mob, up to a max, and depletes when you succeed. |
| shiny_bonus | `RandoListRepo` | +{%_Faster_Shiny_Mob_Lv_Up_Rate |

## The index

One table per bonus, in the columns the wiki uses: what the row is called, which of the game's systems it is in, and **its own words**. The substitution markers are left in -- what number goes where depends on the row's columns and the player's level, and a filled-in number would be a plausible value in place of a real one.

### Total Damage

*Combat.* the meals key `TotDmg` on `+{% Total Damage` and the stamps key `PctDmg` on the same words. The game's own keys for it: `totdmg`, `pctdmg`.

| Name | Category | Description |
| --- | --- | --- |
| 0:% TOTAL DAMAGE | `DungeonEnhancementRepo` | % TOTAL DAMAGE |
| 10:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 11:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 12:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 13:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 14:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 15 | `BreedingArenaBonusRepo` | 1.40X TOTAL DAMAGE |
| 15:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 16:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 17:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 1:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 2 | `BreedingArenaBonusRepo` | 1.20X TOTAL DAMAGE |
| 2 | `OrionBonusRepo` | +{% Total DMG |
| 2:% TOTAL DAMAGE | `DungeonEnhancementRepo` | % TOTAL DAMAGE |
| 32 | `EtcBonusRepo` | % TOTAL DAMAGE |
| 4 | `BubbaBonusRepo` | +{% Total DMG |
| 4 | `PoppyBonusRepo` | +{% Total DMG |
| 42 | `CardBonusRepo` | +{% Total Damage |
| 45 | `EtcBonusRepo` | % TOTAL DAMAGE |
| 4:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 5 | `MeritocracyBonusRepo` | Multiplies your Total Damage dealt to monsters by }x |
| 7:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| 96 | `CardBonusRepo` | +{% Total Damage Multi |
| 9:2 | `RiftSkillMasteryRepo` | +5% TOTAL DAMAGE |
| ARCANE CULTIST | `GameClassRepo` | +{% TOTAL DMG MULTIPLIER |
| Ancient Golem | `CompanionRepo` | 10x Total Damage |
| Animal Farm | `LabBonusRepo` | +1% Total Damage for every different species you have bred within Mob Breeding. You just need to breed the Mob type one time for it to count! @ - @ Total Bonus: {% |
| Anti-Rodent Power Move II | `ArmoryUpgradeRepo` | Boosts the total damage you deal within the Royal Castle by +{% |
| Arcanist Cataclysm | `TesseractUpgradeRepo` | +{% Total Damage in Arcanist Form |
| Arcanist Cataclysm II | `TesseractUpgradeRepo` | +{% Total Damage in Arcanist Form |
| Arcanist Cataclysm III | `TesseractUpgradeRepo` | +{% Total Damage in Arcanist Form |
| Arcanist Cataclysm IV | `TesseractUpgradeRepo` | +{% Total Damage in Arcanist Form |
| Arcanist Cataclysm V | `TesseractUpgradeRepo` | +{% Total Damage in Arcanist Form |
| BLOOD BERSERKER | `GameClassRepo` | +{% TOTAL DAMAGE |
| BOW JACK | `AlchemyBubbleRepo` | +{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles. |
| BRIAR PATCH | `ExoticMarketUpgradeRepo` | +{% Total Damage @ (Not Farming Related) |
| BRITTLEY SPEARS | `AlchemyBubbleRepo` | +{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles. |
| Balance of Precision | `WorshipPrayerRepo` | -{% Total Damage |
| Battleaxe Stamp | `SpecificItemRepo` | +{% Total Damage |
| Beefy For Real | `WorshipPrayerRepo` | +{% Total Damage |
| Black Diamond Ulthurite | `LabJewelRepo` | 'Unadulterated Banking Fury' gives an additional +}% Total Damage per greened stack. |
| Blighted Chizoar Shard Cape | `SpecificItemRepo` | 8% Total Damage |
| Blitzkrieg Troll Card | `CardRepo` | +{% Total Damage |
| Blitzkrieg Troll Card | `SpecificItemRepo` | +{% Total Damage |
| Bloodbone Card | `CardRepo` | +{% Total Damage |
| Bloodbone Card | `SpecificItemRepo` | +{% Total Damage |
| Bonus 46 | `ArcadeBonusRepo` | +{% Total Damage |
| Bronzehead | `MineheadOpponentRepo` | }x Total Damage and }x Drop Rate! @ (NOTE:All Bonuses earned from beating Opponents affect the rest of the game) |
| Bug Power En Masse$ | `VaultUpgradeRepo` | +{% Total Damage per POW 10 bugs caught. |
| CHAPTER CHUG | `AlchemyBubbleRepo` | +{% Total Damage MULTIPLIER! Yesss multi yeeeesss I know how it is I'm chill with it |
| Cactus Chain | `DungeonKeychainBonusRepo` | % Total Damage |
| Cactus Chain | `SpecificItemRepo` | +[1.5, 2.5, 3] % Total Damage |
| Cattle Core Soothsayer Staff | `SpecificItemRepo` | 12% Total Damage |
| Chaotic Amarok Pendant | `SpecificItemRepo` | 20% Total Damage |
| Chaotic Emperor Card | `CardRepo` | +{% Total Damage Multi |
| Chaotic Emperor Card | `SpecificItemRepo` | +{% Total Damage Multi |
| Chippy | `CompanionRepo` | 2x Total Damage, and 2x Class EXP gain |
| Chizoar Bodyplate | `SpecificItemRepo` | 3% Total Damage |
| Chizoar Helmet | `SpecificItemRepo` | 15% Total Damage |
| Chizoars Blankie | `SpecificItemRepo` | 27% Total Damage |
| Chizoars Caustic Scarf | `SpecificItemRepo` | 40% Total Damage |
| Citringe Card | `CardRepo` | +{% Total Damage |
| Citringe Card | `SpecificItemRepo` | +{% Total Damage |
| Combat Stamp | `StampDescriptionRepo` | +{% Total Damage |
| Combat Stamp:1 | `StampBonusIndexRepo` | PctDmg |
| Crackled Skull Destroyer | `SpecificItemRepo` | 15% Total Damage |
| Crystal Steak | `SailingArtifactRepo` | +{% total damage per 100 main stat, STR AGI WIS or LUK based on your class. Total Bonus: +}% dmg |
| Curse Of Mr Looty Booty | `TalentDetailRepo` | +{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared? |
| Curse Of Mr Looty Booty | `TalentRepo` | +{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared? |
| DMG OF THE MOON | `AlchemyBubbleRepo` | +{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus. |
| DMG OF THE SOUL | `AlchemyBubbleRepo` | +{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus. |
| DMG OF THE SUN | `AlchemyBubbleRepo` | +{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus. |
| Damarian Major | `StarSignRepo` | +25% Total Damage |
| DeEmGe | `CoveUpgradeRepo` | Boost Total Damage for all chars by }x |
| Deaths Storage Unit | `PostOfficeBoxUpgradeRepo` | % Total Damage |
| Dementia Sword Stamp | `SpecificItemRepo` | +{% Total Damage |
| Devious Slippers of the Divine | `SpecificItemRepo` | 8% Total Damage |
| Diabolical Continuit | `SpecificItemRepo` | 6% Total Damage |
| Diabolical Flesh Ripper | `SpecificItemRepo` | 6% Total Damage |
| Diabolical Opticule | `SpecificItemRepo` | 6% Total Damage |
| Diamond Axe Stamp | `SpecificItemRepo` | +{% Total Damage |
| Doodlefish Card | `CardRepo` | +{% Total Damage Multi |
| Doodlefish Card | `SpecificItemRepo` | +{% Total Damage Multi |
| Doublestring Godshooter | `SpecificItemRepo` | 60% Total Damage |
| Dr Defecaus Card | `CardRepo` | +{% Total Damage |
| Dr Defecaus Card | `SpecificItemRepo` | +{% Total Damage |
| Dreadnaught Skull | `SpecificItemRepo` | 3% Total Damage |
| Dungeon | `DungeonPassiveRepo` | Total Dmg |
| Easter Egg Backpack | `SpecificItemRepo` | 10% Total Damage |
| Elegant Spear | `SpecificItemRepo` | 25% Total Damage |
| Fatty Doodoo | `StarSignRepo` | +2% Total Damage |
| Fibers of Absence | `WorshipPrayerRepo` | -{% Total Damage |
| Fire Hardhat | `SpelunkingUpgradeRepo` | +{% Total Damage for all characters for like, fighting monsters and stuff and things! |
| Flutterbis | `DivinityGodRepo` | +{% Total Damage |
| Frog | `BreedingPetRepo` | +{% Total Damage |
| Frog | `CompanionRepo` | +10% Total Damage |
| Frost Prince | `SpecificItemRepo` | 8% Total Damage |
| Frost Prince | `SpecificItemRepo` | 8% Total Damage |
| Frozen Obol of Chizoar's Rage | `SpecificItemRepo` | 4% Total Damage |
| Fun Hippoete | `SailingArtifactRepo` | +{% total dmg per power of 10 Construction Build Rate. @ Total Bonus: +}% dmg |
| Galvanic Software | `LabChipRepo` | +{% Total Damage |
| Gaming Lootcrate | `PostOfficeBoxUpgradeRepo` | % Total Damage |
| Gelatinous Cuboid | `BreedingPetRepo` | +{% Total Damage |
| Gingerbread Nametag | `SpecificItemRepo` | 50% Total Damage |
| Gingerbread Nametag | `SpecificItemRepo` | 50% Total Damage |
| Golden Kebabs | `SpecificItemRepo` | Increases Total Damage to all monsters by [%. |
| Hyper Obol of Mega Damagio | `SpecificItemRepo` | 12% Total Damage |
| Hyper Obol of Supa Damagio | `SpecificItemRepo` | 3% Total Damage |
| JOURNEYMAN | `TalentTreeRepo` | +{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared? |
| Kattlekruk | `DivinityGodRepo` | +{% Total Damage |
| Knockout! | `VaultUpgradeRepo` | +{% Total Damage per Knockout! |
| Knuckle Sabers | `SpecificItemRepo` | 8% Total Damage |
| LUSTRE_SET | `EquipmentSetRepo` | +{% Total Damage |
| MATTY STAFFORD | `AlchemyBubbleRepo` | +{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles. |
| Magician Grub | `CompanionRepo` | 1.25x Total Damage |
| Magma Core Battleskirt | `SpecificItemRepo` | 4% Total Damage |
| Magma Core Lavarunners | `SpecificItemRepo` | 4% Total Damage |
| Magma Core Wavemaille | `SpecificItemRepo` | 4% Total Damage |
| Magma Maul | `SpecificItemRepo` | 12% Total Damage |
| Magnifique Godcaster | `SpecificItemRepo` | 60% Total Damage |
| Maroon Four | `GamingPaletteRepo` | }x total Damage for all players |
| Massive Fig | `CookingMealRepo` | +{% Total Damage |
| Massive Godbreaker | `SpecificItemRepo` | 60% Total Damage |
| Megalodon | `SpecificItemRepo` | 10% Total Damage |
| Megalodon | `SpecificItemRepo` | 10% Total Damage |
| Mittens of the Gods | `SpecificItemRepo` | 120% Total Damage |
| Molten Core Knucklers | `SpecificItemRepo` | 10% Total Damage |
| Molten Obol of Dead Divine | `SpecificItemRepo` | 2% Total Damage |
| Muscles on Muscles | `BribeRepo` | Boosts Total Damage by +2% |
| Neon - Damage N' Cheapener | `AtomColliderRepo` | Increases your total damage by +{%. Also, reduces the cost of all atom upgrades by {% too. |
| Neutron Ice Ring | `SpecificItemRepo` | 4% Total Damage |
| Nutto | `BreedingPetRepo` | +{% Total Damage |
| Octoplop | `CookingMealRepo` | +{% Total Damage |
| One of the Divine | `SpecificItemRepo` | 35% Total Damage |
| One of the Divine | `SpecificItemRepo` | 35% Total Damage |
| Onion | `CookingMealRepo` | +{% Total Damage |
| Opera Mask | `SailingArtifactRepo` | +{% total damage per power of 10 gold bars owned in sailing. Total Bonus: +}% dmg |
| POWER TRIONE | `AlchemyBubbleRepo` | +{% Total Damage per 250 STR, but only for warriors! No triple dipping into AGI and WIS! Also this, but for beginners with LUK! |
| POWER TRITHREE | `AlchemyBubbleRepo` | +{% Total Damage per 250 WIS, but only for mages! No triple dipping into STR and AGI! |
| POWER TRITWO | `AlchemyBubbleRepo` | +{% Total Damage per 250 AGI, but only for archers! No triple dipping into STR and WIS! |
| Panda | `BreedingPetRepo` | +{% Total Damage |
| Pentastud Slapper | `SpecificItemRepo` | 25% Total Damage |
| Photoshopped Dmg Range | `BribeRepo` | Boosts Total Damage by +2%. |
| Pincermin | `BreedingPetRepo` | +{% Total Damage |
| Plumpcakes | `CookingMealRepo` | +{% Total Damage |
| Polearm Stamp | `SpecificItemRepo` | +{% Total Damage |
| Pristine Longbow | `SpecificItemRepo` | 25% Total Damage |
| Reinforced Science Pencil | `JadeEmporiumUpgradeRepo` | Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+20% Total Damage' per Crop! |
| Riftwalker Wings | `SpecificItemRepo` | 20% Total Damage |
| Ruble Cuble | `SailingArtifactRepo` | +{% Total Dmg for every 10 items found after 500, as shown at The Slab. @ Total Bonus: +}% dmg |
| Sanctum of DMG | `HoleBuildingRepo` | +100% Total Damage for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{% |
| Scurvy C'arr'ate | `PostOfficeBoxUpgradeRepo` | % Total Damage |
| Sediment Core Grunkler | `SpecificItemRepo` | 12% Total Damage |
| Seed of Damage | `FarmingLandRankUpgradeRepo` | Gives a +{% Total Damage bonus to all characters |
| Serrated Chest of the Divine | `SpecificItemRepo` | 6% Total Damage |
| Shardsure Leif | `SpecificItemRepo` | 6% Total Damage |
| Skull Lance | `SpecificItemRepo` | 15% Total Damage |
| Skull of Major Damage | `GrimoireUpgradeRepo` | +{% Total DMG bonus for all characters, always! |
| Skulled Helmet of the Divine | `SpecificItemRepo` | 30% Total Damage |
| Skullslip Hallow | `SpecificItemRepo` | 6% Total Damage |
| Slimsharp Fin | `SpecificItemRepo` | 6% Total Damage |
| Slimy Necklace | `SpecificItemRepo` | 15% Total Damage |
| Snowman Card | `CardRepo` | +{% Total Damage |
| Snowman Card | `SpecificItemRepo` | +{% Total Damage |
| Soylent Nigiri | `SushiRepo` | }x Total DMG |
| Sparkle Log | `SneakingItemRepo` | }x Total DMG |
| Sparky Marble Staff | `SpecificItemRepo` | 25% Total Damage |
| Spiked Leggings of the Divine | `SpecificItemRepo` | 6% Total Damage |
| Spine Tingler Sniper | `SpecificItemRepo` | 15% Total Damage |
| Splosion Stamp | `SpecificItemRepo` | +{% Total Damage |
| Sprout Spirit Card | `CardRepo` | +{% Total Damage |
| Sprout Spirit Card | `SpecificItemRepo` | +{% Total Damage |
| Staff of the Undead Plague | `SpecificItemRepo` | 15% Total Damage |
| Star Blobulyte Galaxy Chain | `DungeonKeychainBonusRepo` | % Total Damage |
| Star Blobulyte Galaxy Chain | `SpecificItemRepo` | +[3, 4, 7] % Total Damage |
| Steve Sword | `SpecificItemRepo` | +{% Total Damage. Also grats on 1 million followers! |
| Stick Snapping | `VaultUpgradeRepo` | +{% Total Damage per POW 10 Branch Kills. |
| Strung Tooth of the Divine | `SpecificItemRepo` | 20% Total Damage |
| Tenacity Ring | `SpecificItemRepo` | 6% Total Damage |
| The Buff Guy | `StarSignRepo` | +1% Total Damage |
| The Bulwark | `StarSignRepo` | +20% Total Damage |
| The Fiesty | `StarSignRepo` | +6% Total Damage |
| The Overachiever | `StarSignRepo` | +15% Total Damage |
| The True Lantern | `SailingArtifactRepo` | +{% total dmg per power of 10 Particles owned in atom collider. @ Total Bonus: +}% dmg |
| Tomahawk Stamp | `SpecificItemRepo` | +{% Total Damage |
| Tome Expert Nametag | `SpecificItemRepo` | 10% Total Damage |
| Tome Expert Nametag | `SpecificItemRepo` | 10% Total Damage |
| Turkey of Thank | `CookingMealRepo` | +{% Total Damage |
| Unadulterated Banking Fury | `LabBonusRepo` | +2% Total Damage for each 'green stack' of resources in your bank. A 'green stack' is a stack in your Storage Chest with 10 million or more items, since the number turns Green after 10M! @ - @ Total Bonus: {% |
| Valenslime | `CompanionRepo` | {15% Total Damage |
| Void Axe Stamp | `SpecificItemRepo` | +{% Total Damage |
| Woodular Shrine | `ConstructionShrineRepo` | Boosts Total Damage of players on this map by +{%. @ AFK Time to next Lv: @ } |
| Wraith Destruction | `GrimoireUpgradeRepo` | +{% Total Damage in Wraith Form |
| Wraith Destruction II | `GrimoireUpgradeRepo` | +{% Total Damage in Wraith Form |
| Wraith Destruction III | `GrimoireUpgradeRepo` | +{% Total Damage in Wraith form |
| Wraith Destruction IV | `GrimoireUpgradeRepo` | +{% Total Damage in Wraith Form |

### Base Damage

*Combat.* stamps, post office boxes and dungeon items all key this, and all three write `Base Damage` beside it. The game's own keys for it: `basedmg`, `basedmg`, `basedmg2`.

| Name | Category | Description |
| --- | --- | --- |
| 1 | `OrionBonusRepo` | +{ Base DMG |
| 16 | `EtcBonusRepo` | BASE DAMAGE |
| 4 | `CardBonusRepo` | +{ Base Damage |
| Anti-Rodent Power Move I | `ArmoryUpgradeRepo` | Boosts the base damage you deal within the Royal Castle by +{ |
| Arcanist Damage | `TesseractUpgradeRepo` | +{ Base Damage in Arcanist Form |
| Arcanist Damage II | `TesseractUpgradeRepo` | +{ Base Damage in Arcanist Form |
| Arcanist Damage III | `TesseractUpgradeRepo` | +{ Base Damage in Arcanist Form |
| Arcanist Damage IV | `TesseractUpgradeRepo` | +{ Base Damage in Arcanist Form |
| Arcanist Damage V | `TesseractUpgradeRepo` | +{ Base Damage in Arcanist Form |
| Armadillo | `DungeonItemRepo` | +{ base damage for every 10 Max HP you have. Also gives 2 Helping Hearts, because he loves u! |
| Avast Yar Stamp | `SpecificItemRepo` | +{ Base Damage |
| BEGINNER | `GameClassRepo` | Base Damage |
| BIG MEATY CLAWS | `AlchemyBubbleRepo` | Increases base damage by +$. This bonus increases based on how much Max HP you have above 250. |
| Base Damage I | `MineheadUpgradeRepo` | Boosts your base damage in the classic game of Depth Charge by +{ |
| Base Damage II | `MineheadUpgradeRepo` | Boosts your base damage in the classic game of Depth Charge by +{ |
| Base Damage III | `MineheadUpgradeRepo` | Boosts your base damage in the classic game of Depth Charge by +{ |
| Beginner Traits | `DungeonTraitRepo` | +3 Base Damage |
| Bonus 0 | `ArcadeBonusRepo` | +{ Base Damage |
| Bored Bean Card | `CardRepo` | +{ Base Damage |
| Bored Bean Card | `SpecificItemRepo` | +{ Base Damage |
| Bronze Obol of Puny Damage | `SpecificItemRepo` | 5Base Damage |
| Can of Varnish | `DungeonItemRepo` | Rusty Blades gives +{% more base DMG. Also comes with 1 Rusty Blade, what a deal! |
| Civil War Memory Box | `PostOfficeBoxUpgradeRepo` | Base Damage |
| Combat Stamp | `StampDescriptionRepo` | +{ Base Damage |
| Combat Stamp:0 | `StampBonusIndexRepo` | BaseDmg |
| Cowbo Galloneer | `SpecificItemRepo` | 25Base Damage |
| Dementia Obol of Infinite Damage | `SpecificItemRepo` | 100Base Damage |
| Dungeon | `DungeonPassiveRepo` | Base Damage |
| Gilded Axe Stamp | `SpecificItemRepo` | +{ Base Damage |
| Golden Nomwich | `SpecificItemRepo` | Increases Base Damage Dealt to all monsters by [. |
| Golden Obol of Big Boy Damage | `SpecificItemRepo` | 20Base Damage |
| Longsword Stamp | `SpecificItemRepo` | +{ Base Damage |
| NAME I GUESS | `AlchemyBubbleRepo` | Increases base damage by +$. This bonus increases based on how much Max MP you have above 150. |
| PLUNGING SWORD | `AlchemySigilRepo` | Boosts base damage by +{ |
| Platinum Obol of Lethal Damage | `SpecificItemRepo` | 50Base Damage |
| Power | `StatueRepo` | @Base Damage |
| Power Statue | `SpecificItemRepo` | Base Damage |
| QUICK SLAP | `AlchemyBubbleRepo` | Increases base damage by +$. This bonus increases based on how much Movement Speed you have above 110%. |
| Rusty Blade | `DungeonItemRepo` | Increases your base damage by +{ |
| Scimitar Stamp | `SpecificItemRepo` | +{ Base Damage |
| Silver Obol of Little Damage | `SpecificItemRepo` | 10Base Damage |
| Slice N Dice | `VaultUpgradeRepo` | +{ Base Damage per POW 10 Carrot Kills. |
| Slush Skull | `SpecificItemRepo` | 250Base Damage |
| Strategery Traits | `DungeonTraitRepo` | Each green RNG items also gives +1 base dmg |
| Sword Stamp | `SpecificItemRepo` | +{ Base Damage |
| Tempest Damage | `CompassUpgradeRepo` | Boosts your Base Damage in Tempest Form by +{ |
| Tempest Mega Damage | `CompassUpgradeRepo` | Boosts your Base Damage in Tempest Form by +{ |
| Void Sword Stamp | `SpecificItemRepo` | +{ Base Damage |
| Wartooth Chain | `DungeonKeychainBonusRepo` | Base Damage |
| Wartooth Chain | `SpecificItemRepo` | +[5, 10, 20] Base Damage |
| Wraith Damage | `GrimoireUpgradeRepo` | +{ Base Damage in Wraith Form |
| Wraith Damage II | `GrimoireUpgradeRepo` | +{ Base Damage in Wraith Form |
| Wraith Damage III | `GrimoireUpgradeRepo` | +{ Base Damage in Wraith Form |
| Wraith Damage IV | `GrimoireUpgradeRepo` | +{ Base Damage in Wraith Form |
| Wraith Damage V | `GrimoireUpgradeRepo` | +{ Base Damage in Wraith Form |

### Weapon Power

*Combat.* no key names it; 51 statements write the words and nothing else in the game uses them. The game's own keys for it: none.

| Name | Category | Description |
| --- | --- | --- |
| 18 | `CardBonusRepo` | +{ Weapon Power |
| 91 | `CardBonusRepo` | +{ Weapon Power (Passive) |
| ARCHER | `TalentTreeRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| Animalistic Ferocity | `TalentDetailRepo` | +{ Weapon Power per power of 10 Mob Power of mob in 1st slot of Stored Mobs. |
| Animalistic Ferocity | `TalentRepo` | +{ Weapon Power per power of 10 Mob Power of mob in 1st slot of Stored Mobs. |
| BARBARIAN | `GameClassRepo` | +{ WEAPON POWER |
| BEAST MASTER | `TalentTreeRepo` | +{ Weapon Power per power of 10 Mob Power of mob in 1st slot of Stored Mobs. |
| BEGINNER | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| BLOOD BERSERKER | `TalentTreeRepo` | +{ Weapon Power for every 10 Cooking Lvs of this character. |
| BOW POWER | `AlchemyBubbleRepo` | +{% more Weapon Power from your weapon, but only if its a Bow! |
| BUBONIC CONJUROR | `TalentTreeRepo` | +{ Weapon Power for every 10 Lab Lvs of this character |
| Beginner Best Class | `TalentDetailRepo` | +1 Base Weapon Power every 10 Lvs of your best Beginner. Caps at +{. |
| Beginner Best Class | `TalentRepo` | +1 Base Weapon Power every 10 Lvs of your best Beginner. Caps at +{. |
| Believer Strength | `TalentDetailRepo` | +{ Weapon Power for every 10 Divinity Lvs of this character. |
| Believer Strength | `TalentRepo` | +{ Weapon Power for every 10 Divinity Lvs of this character. |
| Bonus 17 | `ArcadeBonusRepo` | +{ Weapon Power |
| CALM BASICS | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| Carry A Big Stick | `TalentDetailRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| Carry A Big Stick | `TalentRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| Choccie Card | `CardRepo` | +{ Weapon Power |
| Choccie Card | `SpecificItemRepo` | +{ Weapon Power |
| Crew Rowing Strength | `TalentDetailRepo` | +{ Weapon Power for every 10 Sailing Lvs of this character. |
| Crew Rowing Strength | `TalentRepo` | +{ Weapon Power for every 10 Sailing Lvs of this character. |
| DIVINE KNIGHT | `TalentTreeRepo` | +{ Weapon Power for every 10 Gaming Lvs of this character. |
| DUSTER STUDS | `AlchemySigilRepo` | Boosts weapon power by +{ |
| Deaths Storage Unit | `PostOfficeBoxUpgradeRepo` | Weapon Power |
| Dedotated Ram Card | `CardRepo` | +{ Weapon Power |
| Dedotated Ram Card | `SpecificItemRepo` | +{ Weapon Power |
| ELEMENTAL SORCERER | `TalentTreeRepo` | +{ Weapon Power for every 10 Divinity Lvs of this character. |
| Flurbo | `DungeonPassiveRepo` | Weapon Power |
| Gamer Strength | `TalentDetailRepo` | +{ Weapon Power for every 10 Gaming Lvs of this character. |
| Gamer Strength | `TalentRepo` | +{ Weapon Power for every 10 Gaming Lvs of this character. |
| Glunko The Massive Card | `CardRepo` | +{ Weapon Power |
| Glunko The Massive Card | `SpecificItemRepo` | +{ Weapon Power |
| High Polymer Limbs | `TalentDetailRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| High Polymer Limbs | `TalentRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| KRAKENADE | `AlchemyBubbleRepo` | +{ Weapon Power. Unleash the kraken... |
| MAGE | `TalentTreeRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| Ned Kelly | `StarSignRepo` | +2 Weapon Power |
| Pincermin Card | `CardRepo` | +{ Weapon Power |
| Pincermin Card | `SpecificItemRepo` | +{ Weapon Power |
| Poker Chip | `LabChipRepo` | Your weapon gives 1.{x more Weapon Power. *Can Only Equip 1 per player* |
| Power Overwhelming | `TalentDetailRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| Power Overwhelming | `TalentRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| Power of Pow | `GuildBonusRepo` | +{ Weapon Power |
| Purgatory Stalker Card | `CardRepo` | +{ Weapon Power (Passive) |
| Purgatory Stalker Card | `SpecificItemRepo` | +{ Weapon Power (Passive) |
| RAGE BASICS | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| Radiant Amarok Card | `CardRepo` | +{ Weapon Power |
| Radiant Amarok Card | `SpecificItemRepo` | +{ Weapon Power |
| SAVVY BASICS | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| SIEGE BREAKER | `TalentTreeRepo` | +{ Weapon Power for every 10 Sailing Lvs of this character. |
| SPEAR POWAH | `AlchemyBubbleRepo` | +{% more Weapon Power from your weapon, but only if its a Spear! |
| Sharpened Axe | `TalentDetailRepo` | Increases Base Weapon Power by {. This increases damage!! |
| Sharpened Axe | `TalentRepo` | Increases Base Weapon Power by {. This increases damage!! |
| Special Talent 1 | `TalentTreeRepo` | +1 Base Weapon Power every 10 Lvs of your best Beginner. Caps at +{. |
| TAIL TIME | `AlchemyBubbleRepo` | +{ Weapon Power. This is gonna be OP in later worlds I can already tell. |
| Tempest Damage IV | `CompassUpgradeRepo` | +{% damage in Tempest Form @ Also, Weapon Power from your Tempest Equipment is giving you $ DMG! |
| Tough Steaks | `TalentDetailRepo` | +{ Weapon Power for every 10 Cooking Lvs of this character. |
| Tough Steaks | `TalentRepo` | +{ Weapon Power for every 10 Cooking Lvs of this character. |
| WAND PAWUR | `AlchemyBubbleRepo` | +{% more Weapon Power from your weapon, but only if its a Wand! Or a fisticuff I guess... |
| WARRIOR | `TalentTreeRepo` | The effect Weapon Power has on Damage Dealt is increased by {% |
| Weapon Improvement | `CompassUpgradeRepo` | Tempest Weapons dropped by mobs now have higher weapon power the more HP the mob has! @ Also, +{% Tempest DMG! |
| Weapon Relevancy | `CosmoUpgradeRepo` | The effect Weapon Power has on DMG is {% higher. |
| Wired In Power | `TalentDetailRepo` | +{ Weapon Power for every 10 Lab Lvs of this character |
| Wired In Power | `TalentRepo` | +{ Weapon Power for every 10 Lab Lvs of this character |

### Accuracy

*Combat.* three keys across meals, bubbles and stamps, each on a line saying accuracy. The game's own keys for it: `baseacc`, `accpct`, `totacc`.

| Name | Category | Description |
| --- | --- | --- |
| 17 | `CardBonusRepo` | +{% Total Accuracy |
| 23 | `CardBonusRepo` | +{ Base accuracy |
| 28 | `EtcBonusRepo` | ACCURACY |
| 3 | `BallotBonusRepo` | Increases Defence and Accuracy by +{% for all characters |
| 3 | `PoppyBonusRepo` | +{% Accuracy |
| 4 | `CardSetBonusRepo` | {% DEF and ACC |
| 94 | `EtcBonusRepo` | % ARCANIST ACC |
| AMAROK_SET | `EquipmentSetRepo` | +{% Accuracy and Defence |
| ARCANE CULTIST | `TalentTreeRepo` | +{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total |
| Abomination Slayer II | `CompassUpgradeRepo` | You have slain the bored bean abomination! @ +{ Base Tempest Accuracy |
| Abomination Slayer XX | `CompassUpgradeRepo` | You have slain the purple mushroom abomination! @ +{% Tempest Accuracy |
| Abomination Slayer XXV | `CompassUpgradeRepo` | You have slain the squid abomination! @ +{% Tempest Accuracy per POW 10 HP |
| Abomination Slayer XXXI | `CompassUpgradeRepo` | You have slain the sprout abomination! @ +{% Tempest Accuracy |
| Arcanist Accuracy | `TesseractUpgradeRepo` | +{ Base Accuracy in Arcanist Form |
| Arcanist Accuracy II | `TesseractUpgradeRepo` | +{ Base Accuracy in Arcanist Form |
| Arcanist Accuracy III | `TesseractUpgradeRepo` | +{ Base Accuracy in Arcanist Form |
| Arcanist Accuracy IV | `TesseractUpgradeRepo` | +{ Base Accuracy in Arcanist Form |
| Arcanist Accuracy V | `TesseractUpgradeRepo` | +{ Base Accuracy in Arcanist Form |
| Arcanist of All Trades | `TesseractUpgradeRepo` | +{% Defence and Accuracy in Arcanist Form |
| Arcanist of All Trades II | `TesseractUpgradeRepo` | +{% Defence and Accuracy in Arcanist Form |
| Arcanist of All Trades III | `TesseractUpgradeRepo` | +{% Defence and Accuracy in Arcanist Form |
| BOWMAN | `TalentTreeRepo` | Attack range is increased by +{ Pixels, and +}% accuracy, for a few minutes |
| Balance of Pain | `WorshipPrayerRepo` | -{% Total Defence and Accuracy |
| Balance of Precision | `WorshipPrayerRepo` | +{% Total Accuracy |
| Balanced Spirit | `TalentDetailRepo` | Boosts Accuracy and DEF by +{%, but lowers damage by -}% |
| Balanced Spirit | `TalentRepo` | Boosts Accuracy and DEF by +{%, but lowers damage by -}% |
| Beefy For Real | `WorshipPrayerRepo` | -{% Total Defence and Accuracy |
| Bonus 2 | `ArcadeBonusRepo` | +{% Total Accuracy |
| Box of Unwanted Stats | `PostOfficeBoxUpgradeRepo` | Base Accuracy |
| Bullseye | `StatueRepo` | %@Accuracy |
| Bullseye | `TalentDetailRepo` | Increases base Accuracy when attacking all monsters by { |
| Bullseye | `TalentRepo` | Increases base Accuracy when attacking all monsters by { |
| Bullseye | `VaultUpgradeRepo` | +{ Accuracy. Useful when you start missing! |
| Bullseye Stamp | `SpecificItemRepo` | +{ Base Accuracy. |
| Bullseye Statue | `SpecificItemRepo` | %Accuracy |
| Butter Bar | `SpecificItemRepo` | Increases your Base Accuracy by [. And tastes great! |
| Cedar Pendant | `SpecificItemRepo` | 13Accuracy |
| Centaurii | `StarSignRepo` | +10% Accuracy |
| Cheesy Bread | `CookingMealRepo` | +{% Total Accuracy |
| Combat Stamp | `StampDescriptionRepo` | +{ Base Accuracy |
| Combat Stamp:4 | `StampBonusIndexRepo` | BaseAcc |
| Copper Ore Card | `CardRepo` | +{ Base accuracy |
| Copper Ore Card | `SpecificItemRepo` | +{ Base accuracy |
| Cranium Hoarding | `GrimoireUpgradeRepo` | +{% Wraith Accuracy per POW 10 Craniums owned |
| Cultist Ring | `SpecificItemRepo` | 5% Arcanist Acc |
| DEATH BRINGER | `TalentTreeRepo` | +{% Wraith DMG and Accuracy per 100 Grimoire Upgrades total |
| Doubulon Hoarding | `TesseractUpgradeRepo` | +{% Arcanist Accuracy per POW 10 Brown Tachyons owned |
| ELUSIVE INSTINCT | `DenAmplifierRepo` | Hounds now require { Accuracy for 100% hit chance |
| Extendo Rangeo | `TalentDetailRepo` | Attack range is increased by +{ Pixels, and +}% accuracy, for a few minutes |
| Extendo Rangeo | `TalentRepo` | Attack range is increased by +{ Pixels, and +}% accuracy, for a few minutes |
| FLY IN MY DRINK | `AlchemyBubbleRepo` | Eww go get me another one, I can't drink this! ...what, why are you looking at me like that? OH right, uh, this gives +{ base Accuracy. |
| Flurbo | `DungeonPassiveRepo` | Accuracy |
| Frisbee Ring | `SpecificItemRepo` | 35Accuracy |
| Frostbite Tundra | `CardSetRepo` | {% DEF and ACC |
| Ghoulish Power | `TalentDetailRepo` | +{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total |
| Ghoulish Power | `TalentRepo` | +{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total |
| Glitched Acc Formula | `BribeRepo` | Boosts Total Accuracy by +2% |
| Green Mushroom | `CompanionRepo` | +15% Accuracy |
| Grounded Software | `LabChipRepo` | +{% Total Accuracy |
| Leafy Chain | `DungeonKeychainBonusRepo` | Accuracy |
| Leafy Chain | `SpecificItemRepo` | +[2, 3, 5] Accuracy |
| Marauder Style | `TalentDetailRepo` | +{% Wraith DMG and Accuracy per 100 Grimoire Upgrades total |
| Marauder Style | `TalentRepo` | +{% Wraith DMG and Accuracy per 100 Grimoire Upgrades total |
| Medallion Magnate | `CompassUpgradeRepo` | Medallions now show up visually next to the monster's name in its Card Info. @ Also, +{% Tempest Damage AND Accuracy per Medallion collected. |
| Neyeptune Card | `CardRepo` | +{% Total Accuracy |
| Neyeptune Card | `SpecificItemRepo` | +{% Total Accuracy |
| Overaccurate Crit | `TalentDetailRepo` | +{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance. |
| Overaccurate Crit | `TalentRepo` | +{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance. |
| Precision Power | `TalentDetailRepo` | +{% Dmg per Refinery Rank if accuracy is 1.5x higher than needed for 100% hit chance |
| Precision Power | `TalentRepo` | +{% Dmg per Refinery Rank if accuracy is 1.5x higher than needed for 100% hit chance |
| Robinhood | `StarSignRepo` | +4% Accuracy |
| SHAQURACY | `AlchemyBubbleRepo` | Your secondary stat (WIS for warrior, STR for archer, AGI for mage) gives +{% more Accuracy than normal. |
| SQUIRE | `TalentTreeRepo` | Boosts Accuracy and DEF by +{%, but lowers damage by -}% |
| Sand Castle Card | `CardRepo` | +{% Total Accuracy |
| Sand Castle Card | `SpecificItemRepo` | +{% Total Accuracy |
| Snehebatu | `DivinityGodRepo` | +{% accuracy and +{% defence |
| Special Talent 3 | `TalentTreeRepo` | +{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy. |
| Stardust Hoarding | `CompassUpgradeRepo` | +{% Tempest Accuracy per POW 10 Stardust owned @ Total Bonus: $% |
| Target Stamp | `SpecificItemRepo` | +{ Base Accuracy |
| Tempest Accuracy | `CompassUpgradeRepo` | +{ Base Accuracy in Tempest Form |
| Tempest Accuracy I | `CompassUpgradeRepo` | +{% accuracy in Tempest Form |
| Tempest Accuracy II | `CompassUpgradeRepo` | +{% accuracy in Tempest Form |
| Tempest Accuracy III | `CompassUpgradeRepo` | +{% accuracy in Tempest Form @ +{% Multishot chance in Tempest Form |
| Tempest Accuracy IV | `CompassUpgradeRepo` | +{% accuracy in Tempest Form |
| Tempest Accuracy V | `CompassUpgradeRepo` | +{% accuracy in Tempest Form |
| Tempest Accuracy VI | `CompassUpgradeRepo` | +{% accuracy in Tempest Form |
| Tempest Accuracy VII | `CompassUpgradeRepo` | +{% accuracy in Tempest Form |
| Tempest Accuracy VIII | `CompassUpgradeRepo` | +{% accuracy in Tempest Form |
| Tempest Accuracy..? | `CompassUpgradeRepo` | +{% accur.. wait, accuracy? What are you doing in this section? |
| Tempest Bullseye | `CompassUpgradeRepo` | +{ Base Accuracy in Tempest Form |
| Tempest One Huuuundred and Eighty | `CompassUpgradeRepo` | +{ Base Accuracy in Tempest Form |
| Tiptoe Quickness | `TalentDetailRepo` | +{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy. |
| Tiptoe Quickness | `TalentRepo` | +{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy. |
| Tripleshot Stamp | `SpecificItemRepo` | +{ Base Accuracy |
| Veiny Logs Card | `CardRepo` | +{% Total Accuracy |
| Veiny Logs Card | `SpecificItemRepo` | +{% Total Accuracy |
| WIND WALKER | `TalentTreeRepo` | +{% Tempest Defence and Accuracy per 100 Compass Upgrades total |
| Windborne | `TalentDetailRepo` | +{% Tempest Defence and Accuracy per 100 Compass Upgrades total |
| Windborne | `TalentRepo` | +{% Tempest Defence and Accuracy per 100 Compass Upgrades total |
| Wood Mushroom Card | `CardRepo` | +{% Total Accuracy |
| Wood Mushroom Card | `SpecificItemRepo` | +{% Total Accuracy |
| Wraith Accuracy | `GrimoireUpgradeRepo` | +{ Base Accuracy in Wraith Form |
| Wraith Accuracy II | `GrimoireUpgradeRepo` | +{ Base Accuracy in Wraith Form |
| Wraith Accuracy III | `GrimoireUpgradeRepo` | +{ Base Accuracy in Wraith Form |
| Wraith Accuracy IV | `GrimoireUpgradeRepo` | +{ Base Accuracy in Wraith Form |
| Wraith Accuracy V | `GrimoireUpgradeRepo` | +{ Base Accuracy in Wraith Form |
| Wraith of all Trades | `GrimoireUpgradeRepo` | +{% Accuracy, Defence, and HP in Wraith Form |
| Wraith of all Trades II | `GrimoireUpgradeRepo` | +{% Accuracy, Defence, and HP in Wraith Form |

### Defence

*Combat.* the meals key `Def` on `+{ Base DEF`; the spelling is British throughout the game. The game's own keys for it: `basedef`, `def`, `alldef`.

| Name | Category | Description |
| --- | --- | --- |
| 1 | `PoppyBonusRepo` | +{ Defence |
| 15 | `CardBonusRepo` | +{% Defence from Equipment |
| 16 | `MeritocracyBonusRepo` | Get }x more Worship PTS while playing Tower Defence |
| 26 | `CardBonusRepo` | +{ Base Defence |
| 3 | `BallotBonusRepo` | Increases Defence and Accuracy by +{% for all characters |
| 50 | `EtcBonusRepo` | BASE DEFENCE |
| 7 | `EtcBonusRepo` | % DEFENCE |
| 87 | `EtcBonusRepo` | % TEMPEST DEFENCE |
| AMAROK_SET | `EquipmentSetRepo` | +{% Accuracy and Defence |
| ARCANE CULTIST | `TalentTreeRepo` | +{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total |
| Abomination Slayer IV | `CompassUpgradeRepo` | You have slain the gigafrog abomination! @ +{ Base Tempest Defence |
| Abomination Slayer XXIV | `CompassUpgradeRepo` | You have slain the worm abomination! @ +{% Tempest Defence |
| Abomination Slayer XXXII | `CompassUpgradeRepo` | You have slain the woodlin abomination! @ +{% Tempest Defence |
| Amarok Paws | `SpecificItemRepo` | 3% Defence |
| Apple | `CookingMealRepo` | +{ Base DEF |
| Arcanist Defence | `TesseractUpgradeRepo` | +{ Base Defence in Arcanist Form |
| Arcanist Defence II | `TesseractUpgradeRepo` | +{ Base Defence in Arcanist Form |
| Arcanist Defence III | `TesseractUpgradeRepo` | +{ Base Defence in Arcanist Form |
| Arcanist Defence IV | `TesseractUpgradeRepo` | +{ Base Defence in Arcanist Form |
| Arcanist of All Trades | `TesseractUpgradeRepo` | +{% Defence and Accuracy in Arcanist Form |
| Arcanist of All Trades II | `TesseractUpgradeRepo` | +{% Defence and Accuracy in Arcanist Form |
| Arcanist of All Trades III | `TesseractUpgradeRepo` | +{% Defence and Accuracy in Arcanist Form |
| Balance of Pain | `WorshipPrayerRepo` | -{% Total Defence and Accuracy |
| Beefy For Real | `WorshipPrayerRepo` | -{% Total Defence and Accuracy |
| Bonus 1 | `ArcadeBonusRepo` | +{ Base Defence |
| Box of Unwanted Stats | `PostOfficeBoxUpgradeRepo` | Base Defence |
| Bricky Skin | `TalentDetailRepo` | Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use! |
| Bricky Skin | `TalentRepo` | Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use! |
| Buckler Stamp | `SpecificItemRepo` | +{ Base Defence |
| Bulwark Style | `TalentDetailRepo` | +{% Wraith Defence and HP per 100 Grimoire Upgrades total |
| Bulwark Style | `TalentRepo` | +{% Wraith Defence and HP per 100 Grimoire Upgrades total |
| CRAB JUICE | `AlchemyBubbleRepo` | +{ Starting points in Worship Tower Defence. Of course, a true balloon monkey wouldn't accept handouts like this. |
| Cannoli | `CookingMealRepo` | +{% PTS in Tower Defence |
| Combat Stamp | `StampDescriptionRepo` | +{ Base Defence |
| Combat Stamp:5 | `StampBonusIndexRepo` | BaseDef |
| DEATH BRINGER | `TalentTreeRepo` | +{% Wraith Defence and HP per 100 Grimoire Upgrades total |
| Defenders Dignity | `SpecificItemRepo` | 4% Defence |
| Dementia Boots | `SpecificItemRepo` | 7% Defence |
| Dementia Helmet | `SpecificItemRepo` | 6% Defence |
| Dementia Shins | `SpecificItemRepo` | 3% Defence |
| Diabolical Abdomen | `SpecificItemRepo` | 11% Defence |
| Diabolical Headcase | `SpecificItemRepo` | 16% Defence |
| Diabolical Toe Tips | `SpecificItemRepo` | 13% Defence |
| Diabolical Trimed Leg Guards | `SpecificItemRepo` | 13% Defence |
| Donut Card | `CardRepo` | +{% Defence from Equipment |
| Donut Card | `SpecificItemRepo` | +{% Defence from Equipment |
| Efaunt Hipilium | `SpecificItemRepo` | 5% Defence |
| FMJ | `AlchemyBubbleRepo` | +{% more defence from Equipment. Also, +1 base Def per Class LV, up to +{. |
| Fatty Doodoo | `StarSignRepo` | +5% Defence |
| Firewalled Defence | `BribeRepo` | Boosts Total Defence by +2% |
| Flurbo | `DungeonPassiveRepo` | Defence |
| Forest Soul Card | `CardRepo` | +{% Defence from Equipment |
| Forest Soul Card | `SpecificItemRepo` | +{% Defence from Equipment |
| Ghoulish Power | `TalentDetailRepo` | +{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total |
| Ghoulish Power | `TalentRepo` | +{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total |
| Gilded Key Chain | `DungeonKeychainBonusRepo` | % Defence |
| Gilded Key Chain | `SpecificItemRepo` | +[3, 5, 8] % Defence |
| Gold Helmet | `SpecificItemRepo` | 3% Defence |
| Golden Giftmas Box Card | `CardRepo` | +{% Defence from Equipment |
| Golden Giftmas Box Card | `SpecificItemRepo` | +{% Defence from Equipment |
| Golden Meat Pie | `SpecificItemRepo` | Increases your Total Defence by [%. |
| Granite Obol of Amarok's Stare | `SpecificItemRepo` | 4% Defence |
| Grounded Nanochip | `LabChipRepo` | +{% Total Defence |
| Lustre Chestplate | `SpecificItemRepo` | 6% Defence |
| Lustre Scales | `SpecificItemRepo` | 9% Defence |
| Lustre Shieldshoe | `SpecificItemRepo` | 10% Defence |
| Lustre Veil | `SpecificItemRepo` | 12% Defence |
| METAL EXTERIOR | `AlchemySigilRepo` | Boosts defence by nothing. Also gives +{% Class EXP |
| Maccie Card | `CardRepo` | +{% Defence from Equipment |
| Maccie Card | `SpecificItemRepo` | +{% Defence from Equipment |
| Moondust Hoarding | `CompassUpgradeRepo` | +{% Tempest Defence per POW 10 Moondust owned @ Total Bonus: $% |
| Murmillo Helm | `SpecificItemRepo` | 12% Defence |
| Murmollio | `StarSignRepo` | +10% Defence |
| Ned Kelly | `StarSignRepo` | +6% Defence |
| Oak Logs Card | `CardRepo` | +{ Base Defence |
| Oak Logs Card | `SpecificItemRepo` | +{ Base Defence |
| Plasti Doug Card | `CardRepo` | +{ Base Defence |
| Plasti Doug Card | `SpecificItemRepo` | +{ Base Defence |
| Platinum Boots | `SpecificItemRepo` | 5% Defence |
| Platinum Helmet | `SpecificItemRepo` | 5% Defence |
| Poisonic Frog | `CompanionRepo` | +15% Defence |
| Protectors Pride | `SpecificItemRepo` | 6% Defence |
| Radiant Amarok Backstabber | `SpecificItemRepo` | 10% Defence |
| Rustic Key Chain | `DungeonKeychainBonusRepo` | % Defence |
| Rustic Key Chain | `SpecificItemRepo` | +[1, 2, 4] % Defence |
| SQUIRE | `TalentTreeRepo` | Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use! |
| Sheepie Card | `CardRepo` | +{% Defence from Equipment |
| Sheepie Card | `SpecificItemRepo` | +{% Defence from Equipment |
| Shield Stamp | `SpecificItemRepo` | +{ Base Defence |
| Shieldiest Statues | `TalentDetailRepo` | 'Power', 'Mining', and 'Defence' statues give {% higher bonuses |
| Shieldiest Statues | `TalentRepo` | 'Power', 'Mining', and 'Defence' statues give {% higher bonuses |
| Simple Key Chain | `DungeonKeychainBonusRepo` | Base Defence |
| Simple Key Chain | `SpecificItemRepo` | +[1, 2, 5] Base Defence |
| Snehebatu | `DivinityGodRepo` | +{% accuracy and +{% defence |
| Steel Guard | `VaultUpgradeRepo` | +{ Defence. Useful when monsters start hurting! |
| Tempest Defence | `CompassUpgradeRepo` | +{ Base Defence in Tempest Form |
| Tempest Defence I | `CompassUpgradeRepo` | +{% defence in Tempest Form |
| Tempest Defence II | `CompassUpgradeRepo` | +{% defence in Tempest Form @ +{% Movement Speed in Tempest Form |
| Tempest Defence III | `CompassUpgradeRepo` | +{% defence in Tempest Form |
| Tempest Defence IV | `CompassUpgradeRepo` | +{% defence in Tempest Form |
| Tempest Defence V | `CompassUpgradeRepo` | +{% defence in Tempest Form |
| Tempest Defence VI | `CompassUpgradeRepo` | +{% defence in Tempest Form |
| Tempest Ring of Defense | `SpecificItemRepo` | 25% Tempest Defence |
| The Forsaken | `StarSignRepo` | -50% Defence |
| Thicc Skin | `StatueRepo` | @Base Defence |
| Thicc Skin Statue | `SpecificItemRepo` | Base Defence |
| Trimmed Rune Platelegs | `SpecificItemRepo` | 10% Defence |
| Valenslime Card | `CardRepo` | +{% Defence from Equipment |
| Valenslime Card | `SpecificItemRepo` | +{% Defence from Equipment |
| Void Imperium Helmet | `SpecificItemRepo` | 8% Defence |
| Void Imperium Kicks | `SpecificItemRepo` | 8% Defence |
| Void Imperium Shardshins | `SpecificItemRepo` | 7% Defence |
| WIND WALKER | `TalentTreeRepo` | +{% Tempest Defence and Accuracy per 100 Compass Upgrades total |
| Windborne | `TalentDetailRepo` | +{% Tempest Defence and Accuracy per 100 Compass Upgrades total |
| Windborne | `TalentRepo` | +{% Tempest Defence and Accuracy per 100 Compass Upgrades total |
| Worship Totem HP | `GamingSuperbitRepo` | +5 Max HP for Worship Totem during Tower Defence summon battle |
| Worship Totem HPr | `GamingSuperbitRepo` | +10 Max HP for Worship Totem during Tower Defence summon battle |
| Wraith Defence | `GrimoireUpgradeRepo` | +{ Base Defence in Wraith Form |
| Wraith Defence II | `GrimoireUpgradeRepo` | +{ Base Defence in Wraith Form |
| Wraith Defence III | `GrimoireUpgradeRepo` | +{ Base Defence in Wraith Form |
| Wraith Defence IV | `GrimoireUpgradeRepo` | +{ Base Defence in Wraith Form |
| Wraith Defence V | `GrimoireUpgradeRepo` | +{ Base Defence in Wraith Form |
| Wraith of all Trades | `GrimoireUpgradeRepo` | +{% Accuracy, Defence, and HP in Wraith Form |
| Wraith of all Trades II | `GrimoireUpgradeRepo` | +{% Accuracy, Defence, and HP in Wraith Form |

### Crit Chance

*Combat.* the meals key `Crit` on `+{% Crit Chance`, and the post office writes `% Critical Chance` for the same thing. The game's own keys for it: `crit`, `critchance`, `critchance`.

| Name | Category | Description |
| --- | --- | --- |
| +{% dmg to monsters below 60% HP | `WorshipTowerTraitRepo` | All towers in range gain +{% crit chance |
| 0:% CRIT CHANCE | `DungeonEnhancementRepo` | % CRIT CHANCE |
| 13 | `CardBonusRepo` | +{% Critical Chance |
| 23 | `EtcBonusRepo` | % CRIT CHANCE |
| 31 | `EtcBonusRepo` | % CRIT CHANCE |
| 81 | `CardBonusRepo` | +{% Critical Chance (Passive) |
| 9 | `CardSetBonusRepo` | {% Crit Chance |
| ARCANE CULTIST | `TalentTreeRepo` | +{% Arcanist Critical Hit chance per 10 Laboratory LV |
| Abomination Slayer VII | `CompassUpgradeRepo` | You have slain the sandypot abomination! @ +{% Tempest Crit Chance |
| Amplifier | `BreedingGeneRepo` | When in combat, all Mobs have +10% Crit Chance |
| Arcanist Crits | `TesseractUpgradeRepo` | +{% Critical Hit chance in Arcanist Form |
| Beholder | `StatueRepo` | %@Crit Chance |
| Beholder Statue | `SpecificItemRepo` | %Crit Chance |
| CALM BASICS | `TalentTreeRepo` | Increases Critical Hit Chance by {% |
| CHEAP SHOT | `AlchemyBubbleRepo` | +{% critical Chance, as it increases the chance for your attack to hit the monster's privates, and for the monster to be male. |
| Circular Criticals | `WorshipPrayerRepo` | +{% Critical Hit Chance |
| Civil War Memory Box | `PostOfficeBoxUpgradeRepo` | % Critical Chance |
| DEATH BRINGER | `TalentTreeRepo` | +{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency |
| Dead Book | `DungeonItemRepo` | +{% Dmg and Crit chance for each monster type you defeat, even before getting this. |
| Dungeon | `DungeonPassiveRepo` | Crit Chance |
| Eclectic Ordeal | `SpecificItemRepo` | 5% Crit Chance |
| Efaunt Trunculus | `SpecificItemRepo` | 2% Crit Chance |
| Famine O' Fish | `TalentDetailRepo` | +{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency |
| Famine O' Fish | `TalentRepo` | +{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency |
| Farsight | `TalentDetailRepo` | Increases Crit Chance by {% and Crit Dmg by }% |
| Farsight | `TalentRepo` | Increases Crit Chance by {% and Crit Dmg by }% |
| Fastidious | `BreedingGeneRepo` | Permanently gives all Mobs +1% Crit Chance, +5% Crit DMG, and +2% ability regen speed. After 20 stacks, additional stacks give less bonus. |
| Fastihoop | `BreedingGeneRepo` | When in combat, all Mobs have a +20% crit chance |
| Flombeige Card | `CardRepo` | +{% Critical Chance (Passive) |
| Flombeige Card | `SpecificItemRepo` | +{% Critical Chance (Passive) |
| Frozen Tart Chain | `DungeonKeychainBonusRepo` | % Crit Chance |
| Frozen Tart Chain | `SpecificItemRepo` | +[1.5, 2.5, 3] % Crit Chance |
| Horn of the Foal | `DungeonItemRepo` | +15% Crit Chance, +{% Crit Dmg, and -60% max HP. Oh, and Non Crits deal no damage. |
| Hyperion Nebula | `CardSetRepo` | {% Crit Chance |
| I See You | `TalentDetailRepo` | Increases Critical Hit Chance by {% |
| I See You | `TalentRepo` | Increases Critical Hit Chance by {% |
| Labotomizer | `TalentDetailRepo` | +{% Arcanist Critical Hit chance per 10 Laboratory LV |
| Labotomizer | `TalentRepo` | +{% Arcanist Critical Hit chance per 10 Laboratory LV |
| Mega Crit | `TalentDetailRepo` | +{% Crit chance. If over 100% crit chance, can Mega Crit for +}% more dmg. |
| Mega Crit | `TalentRepo` | +{% Crit chance. If over 100% crit chance, can Mega Crit for +}% more dmg. |
| Megalodon | `SpecificItemRepo` | 15% Crit Chance |
| Megalodon | `SpecificItemRepo` | 15% Crit Chance |
| Miasma | `BreedingGeneRepo` | Fully heal all Mobs. Also, for 60 sec all enemies have -100% crit chance and all Mobs have +20% block chance. Always starts 100% filled |
| Mutton | `CookingMealRepo` | +{% Crit Chance |
| Opticular | `BreedingGeneRepo` | Permanently boosts the Crit Chance of all Mobs. Only recharges when an attack Critical Hits |
| Overaccurate Crit | `TalentDetailRepo` | +{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance. |
| Overaccurate Crit | `TalentRepo` | +{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance. |
| Pumpin' Power | `TalentDetailRepo` | +{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs |
| Pumpin' Power | `TalentRepo` | +{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs |
| Rat Card | `CardRepo` | +{% Critical Chance |
| Rat Card | `SpecificItemRepo` | +{% Critical Chance |
| SAVVY BASICS | `TalentTreeRepo` | Increases Crit Chance by {% and Crit Dmg by }% |
| Sharp Eye | `DungeonItemRepo` | Increases critical hit chance by +{%. Critical hits are epic! |
| Sneaky Cap | `DungeonItemRepo` | For every minute you go undamaged, +{% crit chance, up to +30%. |
| Sniper | `BreedingGeneRepo` | Fires a bullet at farthest enemy. 200% Damage, +30% Crit chance, 4x Crit DMG |
| Special Talent 2 | `TalentTreeRepo` | +{% Crit chance. If over 100% crit chance, can Mega Crit for +}% more dmg. |
| Special Talent 3 | `TalentTreeRepo` | +{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance. |
| Tempest Crits | `CompassUpgradeRepo` | +{% Critical Hit chance in Tempest Form |
| The Fallen Titan | `StarSignRepo` | +4% Crit Chance |
| WIND WALKER | `TalentTreeRepo` | +{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs |
| Wraith Crits | `GrimoireUpgradeRepo` | +{% Crit Chance in Wraith Form |
| Xylobone Card | `CardRepo` | +{% Critical Chance |
| Xylobone Card | `SpecificItemRepo` | +{% Critical Chance |

### Crit Damage

*Combat.* keyed by both bubbles and stamps, and kept apart from crit chance because the game does. The game's own keys for it: `critdmg`.

| Name | Category | Description |
| --- | --- | --- |
| 0:% CRIT DMG | `DungeonEnhancementRepo` | % CRIT DMG |
| 19 | `CardBonusRepo` | +{% Critical Damage |
| 22 | `EtcBonusRepo` | % CRIT DAMAGE |
| 35 | `EtcBonusRepo` | % CRIT DMG |
| 88 | `EtcBonusRepo` | % TEMPEST CRIT DMG |
| Abomination Slayer XVI | `CompassUpgradeRepo` | You have slain the snowman abomination! @ +{% Tempest Critical Damage |
| Adornment of the High Priest | `SpecificItemRepo` | 30% Crit Damage |
| Arcanist Supercharge | `TesseractUpgradeRepo` | +{% Critical Damage in Arcanist Form |
| BAPPITY BOOPITY | `AlchemyBubbleRepo` | +{% critical Damage. Badabing, badaboom! Or in Italian, Babadabinga, babadaboomahh! |
| Blackhole Bow | `SpecificItemRepo` | 5% Crit Damage |
| Blizzard Bow | `SpecificItemRepo` | 5% Crit Damage |
| Circular Criticals | `WorshipPrayerRepo` | -{% Critical Damage |
| Combat Stamp | `StampDescriptionRepo` | +{% Critical Damage |
| Combat Stamp:7 | `StampBonusIndexRepo` | CritDmg |
| DEATH BRINGER | `TalentTreeRepo` | +{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency |
| DIVINE KNIGHT | `TalentTreeRepo` | While active if all mobs on screen are dead, instantly revive all. Also +{% crit dmg |
| Deuscythe | `SpecificItemRepo` | 5% Crit Damage |
| Divine Intervention | `TalentDetailRepo` | While active if all mobs on screen are dead, instantly revive all. Also +{% crit dmg |
| Divine Intervention | `TalentRepo` | While active if all mobs on screen are dead, instantly revive all. Also +{% crit dmg |
| Egg Capsule Card | `CardRepo` | +{% Critical Damage |
| Egg Capsule Card | `SpecificItemRepo` | +{% Critical Damage |
| Famine O' Fish | `TalentDetailRepo` | +{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency |
| Famine O' Fish | `TalentRepo` | +{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency |
| Farsight | `TalentDetailRepo` | Increases Crit Chance by {% and Crit Dmg by }% |
| Farsight | `TalentRepo` | Increases Crit Chance by {% and Crit Dmg by }% |
| Fastidious | `BreedingGeneRepo` | Permanently gives all Mobs +1% Crit Chance, +5% Crit DMG, and +2% ability regen speed. After 20 stacks, additional stacks give less bonus. |
| Grey Gatsby | `SpecificItemRepo` | 5% Crit Damage |
| Horn of the Foal | `DungeonItemRepo` | +15% Crit Chance, +{% Crit Dmg, and -60% max HP. Oh, and Non Crits deal no damage. |
| Kachow | `StatueRepo` | %@Crit Damage |
| Kachow Statue | `SpecificItemRepo` | %Crit Damage |
| Kapow Stamp | `SpecificItemRepo` | +{% Critical Damage |
| Kapow! | `TalentDetailRepo` | Increases Crit Damage by {% |
| Kapow! | `TalentRepo` | Increases Crit Damage by {% |
| Mashed Potato Card | `CardRepo` | +{% Critical Damage |
| Mashed Potato Card | `SpecificItemRepo` | +{% Critical Damage |
| SAVVY BASICS | `TalentTreeRepo` | Increases Crit Chance by {% and Crit Dmg by }% |
| Sniper | `BreedingGeneRepo` | Fires a bullet at farthest enemy. 200% Damage, +30% Crit chance, 4x Crit DMG |
| Spriggly Storm | `SpecificItemRepo` | 5% Crit Damage |
| Sucker Punch | `DungeonItemRepo` | Increases Critical Damage by +{% |
| Tempest Maxhit | `CompassUpgradeRepo` | +{% Crit DMG in Tempest Form |
| Tempest Ring of Death | `SpecificItemRepo` | 30% Tempest Crit Dmg |
| The Ice Breaker | `SpecificItemRepo` | 5% Crit Damage |
| Thermister Card | `CardRepo` | +{% Critical Damage |
| Thermister Card | `SpecificItemRepo` | +{% Critical Damage |
| Wraith Strikeforce | `GrimoireUpgradeRepo` | +{% Crit DMG in Wraith Form |

### Boss Damage

*Combat.* stamps and dungeon items share the key; a separate multiplier from total damage in the game's own maths. The game's own keys for it: `bossdmg`.

| Name | Category | Description |
| --- | --- | --- |
| 0:% BOSS DAMAGE | `DungeonEnhancementRepo` | % BOSS DAMAGE |
| 1:% BOSS DAMAGE | `DungeonEnhancementRepo` | % BOSS DAMAGE |
| 33 | `EtcBonusRepo` | % BOSS DAMAGE |
| 5 | `EtcBonusRepo` | % BOSS DAMAGE |
| 71 | `CardBonusRepo` | +{% Dungeon Boss Dmg |
| Boss Decimation | `VaultUpgradeRepo` | +{% Boss Damage |
| Boss Skull | `DungeonItemRepo` | Increases boss damage by +{% |
| Cactopunk Card | `CardRepo` | +{% Dungeon Boss Dmg |
| Cactopunk Card | `SpecificItemRepo` | +{% Dungeon Boss Dmg |
| Chat Ring | `SpecificItemRepo` | 0% Boss Damage |
| Combat Stamp:18 | `StampBonusIndexRepo` | BossDmg |
| Death Wish | `SpecificItemRepo` | 5% Boss Damage |
| Gor Bowzor | `StarSignRepo` | +12% Boss Damage |
| Pugilist Demise | `SpecificItemRepo` | 20% Boss Damage |
| Skeletal Obol of Efaunt's Gaze | `SpecificItemRepo` | 5% Boss Damage |
| Sukka Foo | `SpecificItemRepo` | {}% Boss Damage |
| The Fallen Titan | `StarSignRepo` | +3% Boss Damage |
| The Used Bandaid | `SpecificItemRepo` | 0% Boss Damage |
| YumYum Sheriff | `SpecificItemRepo` | 12% Boss Damage |
| YumYum Sheriff | `SpecificItemRepo` | 12% Boss Damage |

### Movement Speed

*Combat.* the dungeon items key `MoveSpeed`; the cards write `Move Spd` and the etc bonuses `% MOVEMENT SPEED`. The game's own keys for it: `movespeed`, `movspd`.

| Name | Category | Description |
| --- | --- | --- |
| 1 | `EtcBonusRepo` | % MOVEMENT SPEED |
| 1:% MOVE SPEED | `DungeonEnhancementRepo` | % MOVE SPEED |
| 36 | `EtcBonusRepo` | % MOVE SPEED |
| 5 Minute Mile | `CompassUpgradeRepo` | +{% Movement Speed in Tempest Mode. @ Have you ever run a 5 minute mile? I haven't, but I'll edit this if I ever do! |
| 6 | `CardBonusRepo` | +{ Move Spd |
| 86 | `CardBonusRepo` | +{% Dungeon Move Speed |
| ARCHER | `TalentTreeRepo` | Temporarily boosts Movement Speed by {% for } minutes |
| Abomination Slayer III | `CompassUpgradeRepo` | You have slain the carrot abomination! @ +{% Tempest Move Speed |
| BEGINNER | `TalentTreeRepo` | Increases Movement Speed by {% |
| Baby Boa Card | `CardRepo` | +{ Move Spd |
| Baby Boa Card | `SpecificItemRepo` | +{ Move Spd |
| Blue Hedgehog | `StarSignRepo` | +4% Movement Speed |
| CALM BASICS | `TalentTreeRepo` | Increases Movement Speed by {% so you can outrun those slowpoke Warriors and Mages |
| Combat Stamp | `StampDescriptionRepo` | +{% Movement Speed |
| Conquistador Plume | `SpecificItemRepo` | 8% Movement Speed |
| Crows Nest | `SpecificItemRepo` | 5% Movement Speed |
| Dungeon | `DungeonPassiveRepo` | Move Speed |
| Efaunts Broken Ankles | `SpecificItemRepo` | 2% Movement Speed |
| Fatty Doodoo | `StarSignRepo` | -3% Movement Speed |
| Feather Flight | `TalentDetailRepo` | Increases Movement Speed by {% |
| Feather Flight | `TalentRepo` | Increases Movement Speed by {% |
| Feather Stamp | `SpecificItemRepo` | +{% Movement Speed |
| Featherweight | `TalentDetailRepo` | Increases Movement Speed by {% so you can outrun those slowpoke Warriors and Mages |
| Featherweight | `TalentRepo` | Increases Movement Speed by {% so you can outrun those slowpoke Warriors and Mages |
| Flap Flops | `SpecificItemRepo` | 3% Movement Speed |
| Flexo Bendo | `StarSignRepo` | +2% Movement Speed |
| Flip Flops | `SpecificItemRepo` | 2% Movement Speed |
| Floop Flops | `SpecificItemRepo` | 4% Movement Speed |
| Flux Flops | `SpecificItemRepo` | 5% Movement Speed |
| Grounded Motherboard | `LabChipRepo` | +{% Move Speed if total is less than 170% |
| Microphone | `SpecificItemRepo` | 5% Movement Speed |
| Platinum Obol of Blinding Speed | `SpecificItemRepo` | 2% Movement Speed |
| QUICK SLAP | `AlchemyBubbleRepo` | Increases base damage by +$. This bonus increases based on how much Movement Speed you have above 110%. |
| Red Sneaker Chain | `DungeonKeychainBonusRepo` | % Movement Speed |
| Red Sneaker Chain | `SpecificItemRepo` | +[1, 1.5, 2] % Movement Speed |
| Robinhood | `StarSignRepo` | +2% Movement Speed |
| Sandulls | `DungeonItemRepo` | Increases your Move Speed by +{% |
| Sanic Ring | `SpecificItemRepo` | 1% Movement Speed |
| Special Talent 3 | `TalentTreeRepo` | +{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy. |
| Speed | `StatueRepo` | %@Move Speed |
| Speed Statue | `SpecificItemRepo` | %Move Speed |
| Strafe | `TalentDetailRepo` | Temporarily boosts Movement Speed by {% for } minutes |
| Strafe | `TalentRepo` | Temporarily boosts Movement Speed by {% for } minutes |
| TUFT OF HAIR | `AlchemySigilRepo` | Boosts movement speed by +{% if under 175% |
| Tempest Defence II | `CompassUpgradeRepo` | +{% defence in Tempest Form @ +{% Movement Speed in Tempest Form |
| The Bulwark | `StarSignRepo` | -12% Movement Speed |
| Tiptoe Quickness | `TalentDetailRepo` | +{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy. |
| Tiptoe Quickness | `TalentRepo` | +{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy. |
| Vengeful Grandfrogger Card | `CardRepo` | +{% Dungeon Move Speed |
| Vengeful Grandfrogger Card | `SpecificItemRepo` | +{% Dungeon Move Speed |

### Multikill

*Combat.* the game's key is `Overkill` and every line it sits on says multikill -- a case where the key alone would name the page wrongly. The game's own keys for it: `overkill`.

| Name | Category | Description |
| --- | --- | --- |
| 11 | `CardSetBonusRepo` | {% Multikill Per Tier |
| 29 | `EtcBonusRepo` | % MULTIKILL |
| 3 | `ClamworksUpgradeRepo` | Boosts pearl value based on your Multikill! Currently gives }x |
| 71 | `EtcBonusRepo` | % MULTIKILL PER TIER |
| 80 | `CardBonusRepo` | +{% Multikill per tier |
| 9 | `HoleMeasurementRepo` | +{% MULTIKILL PER TIER |
| Baby Boa | `BreedingPetRepo` | +{% Multikill Per Tier |
| Balance of Pain | `WorshipPrayerRepo` | +{% Multikill per Damage Tier |
| Big Hit Multkill | `CoveUpgradeRepo` | Boost your Multikill Per Dmg Tier here to {% |
| Bloque | `BreedingPetRepo` | +{% Multikill Per Tier |
| Bonus 8 | `ArcadeBonusRepo` | +{% Multikill per Tier |
| Bronze Obol of Multikill | `SpecificItemRepo` | 1% Multikill |
| Clammie Card | `CardRepo` | +{% Multikill per tier |
| Clammie Card | `SpecificItemRepo` | +{% Multikill per tier |
| Coins For Charon | `TalentDetailRepo` | +{% cash per Multikill Damage Tier, as shown by the purple multiplier in AFK Info |
| Coins For Charon | `TalentRepo` | +{% cash per Multikill Damage Tier, as shown by the purple multiplier in AFK Info |
| Crown of the Gods | `SpecificItemRepo` | 22% Multikill Per Tier |
| Cullingo | `StarSignRepo` | +15% Total Multikill |
| Death Note | `ConstructionBuildingRepo` | +{% Multikill Bonus |
| Dedotated Ram | `BreedingPetRepo` | +{% Multikill Per Tier |
| Dementia Obol of Killionaire | `SpecificItemRepo` | 10% Multikill |
| Drip of the Gods | `SpecificItemRepo` | 12% Multikill Per Tier |
| Emperor Geta | `SpecificItemRepo` | 20% Multikill Per Tier |
| Emperor Kabuto | `SpecificItemRepo` | 30% Multikill Per Tier |
| Emperor Sokutai Ho | `SpecificItemRepo` | 25% Multikill Per Tier |
| Emperor Zubon | `SpecificItemRepo` | 20% Multikill Per Tier |
| Golden Obol of Ultrakill | `SpecificItemRepo` | 3% Multikill |
| Hallowed Tail Pendant | `SpecificItemRepo` | 30% Multikill |
| Hyper Obol of Decimation | `SpecificItemRepo` | 6% Multikill Per Tier |
| Hyper Obol of Destruction | `SpecificItemRepo` | 2% Multikill Per Tier |
| Killian Maximus | `StarSignRepo` | +3% Multikill Per Tier |
| MR MASSACRE | `AlchemyBubbleRepo` | +{% Multikill per damage tier. Remember, damage tier is shown by the Purple Bar in AFK info, and multikill is bigtime for resources |
| Mana Is Life | `TalentDetailRepo` | {% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature) |
| Mana Is Life | `TalentRepo` | {% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature) |
| Master Of The System | `TalentDetailRepo` | +{% Multikill per tier per 5 maps of Speedrun highscore. Applies to all characters. |
| Master Of The System | `TalentRepo` | +{% Multikill per tier per 5 maps of Speedrun highscore. Applies to all characters. |
| Misc Stamp | `StampDescriptionRepo` | +{% Base Multikill Rate, for all worlds. |
| Misc Stamp:13 | `StampBonusIndexRepo` | Overkill |
| Monolithialism | `TalentDetailRepo` | +{% MultiKill per unique Onyx Statue you have |
| Monolithialism | `TalentRepo` | +{% MultiKill per unique Onyx Statue you have |
| Multikill | `CoveUpgradeRepo` | Boost base Multikill here by +{% |
| Multikill Stamp | `SpecificItemRepo` | +{% Base Multikill Rate, for all worlds. |
| Nuget Cake Fedora | `SpecificItemRepo` | 15% Multikill |
| Pincer Hand Chain | `DungeonKeychainBonusRepo` | % Multikill |
| Pincer Hand Chain | `SpecificItemRepo` | +[5, 7, 12] % Multikill |
| Platinum Obol of Killimanjaro | `SpecificItemRepo` | 5% Multikill |
| Purple Salt | `SaltLickRepo` | +{% Multikill Rate for all worlds. All of them! |
| Rat | `BreedingPetRepo` | +{% Multikill Per Tier |
| Robe of the Gods | `SpecificItemRepo` | 16% Multikill Per Tier |
| SLOWERGY DRINK | `AlchemyBubbleRepo` | +{% Base Multikill per Multikill Tier for all worlds. Stack them skulls! |
| Silver Obol of Megakill | `SpecificItemRepo` | 2% Multikill |
| Sovereign Emperor Card | `CardRepo` | +{% Multikill per tier |
| Sovereign Emperor Card | `SpecificItemRepo` | +{% Multikill per tier |
| Special Talent 3 | `TalentTreeRepo` | +{% cash per Multikill Damage Tier, as shown by the purple multiplier in AFK Info |
| Special Talent 4 | `TalentTreeRepo` | +{% MultiKill per unique Onyx Statue you have |
| Spirited Valley | `CardSetRepo` | {% Multikill Per Tier |
| Suggma Card | `CardRepo` | +{% Multikill per tier |
| Suggma Card | `SpecificItemRepo` | +{% Multikill per tier |
| Tatters of the Gods | `SpecificItemRepo` | 14% Multikill Per Tier |
| Tome Elite Nametag | `SpecificItemRepo` | 12% Multikill Per Tier |
| Tome Elite Nametag | `SpecificItemRepo` | 12% Multikill Per Tier |
| Trilobite Rock | `SailingArtifactRepo` | +{% multikill per damage tier. |
| Utilitarian Capsule | `PostOfficeBoxUpgradeRepo` | % Multikill per Tier |
| VOIDWALKER | `TalentTreeRepo` | Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning. |
| Vman Nametag | `SpecificItemRepo` | 10% Multikill Per Tier |
| Vman Nametag | `SpecificItemRepo` | 10% Multikill Per Tier |
| Void Radius | `TalentDetailRepo` | Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning. |
| Void Radius | `TalentRepo` | Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning. |
| WIZARD | `TalentTreeRepo` | {% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature) |
| Wood Chip | `LabChipRepo` | +{% Multikill per Damage Tier for all worlds |
| Woodlin Spirit Card | `CardRepo` | +{% Multikill per tier |
| Woodlin Spirit Card | `SpecificItemRepo` | +{% Multikill per tier |

### Class EXP

*Progression.* bubbles and post office boxes key it `MonsterEXP` while writing `Class EXP`; the bare words `exp gain` are deliberately not a phrase here, because every skill has its own. The game's own keys for it: `monsterexp`, `monsterexp`.

| Name | Category | Description |
| --- | --- | --- |
| 0 | `OrionBonusRepo` | +{% Class XP |
| 100 | `CardBonusRepo` | +{% Class EXP Multi |
| 12 | `CardSetBonusRepo` | {% Class Exp (Multi) |
| 15 | `BallotBonusRepo` | All your characters gain +{% more Class EXP from monsters |
| 1:6 | `MonumentRewardRepo` | +{% Class EXP Gain |
| 2 | `CoralKidUpgradeRepo` | God Rank now also gives }x Class EXP to all players! @ Total Bonus:$x Class EXP |
| 27 | `MeritocracyBonusRepo` | Multiplies Class EXP gain by }x |
| 3 | `DancingCoralUpgradeRepo` | }x Class EXP gain |
| 3 | `WeeklyBossActionRepo` | Tired and slightly agitated, you take a tea drinking break, giving +{% Class EXP for all characters. |
| 35 | `TalentEnhancementRepo` | Lucky Charms also gives you Skill EXP equal to the Class EXP that LUK gives you, which is }% |
| 70 | `EquinoxChallengeRepo` | 1.05x Class EXP multi |
| 78 | `EtcBonusRepo` | % CLASS EXP MULTI |
| 8 | `ClamworksPromotionRepo` | }x Class EXP multi |
| 84 | `EtcBonusRepo` | % BONUS CLASS EXP |
| 94 | `CardBonusRepo` | +{% Class EXP (Passive) |
| Active Learning | `VaultUpgradeRepo` | }x more Class EXP gained from defeating monsters |
| Activelius | `StarSignRepo` | +15% Class EXP when |
| All That Glitters Nametag | `SpecificItemRepo` | 50% Class Exp Multi |
| All That Glitters Nametag | `SpecificItemRepo` | 50% Class Exp Multi |
| Baby Boa | `CompanionRepo` | +10% Class EXP |
| Baby Troll | `CompanionRepo` | {100% Class EXP and 1.50x Class EXP Multi |
| Baby on Board | `VaultUpgradeRepo` | +{% Class EXP Gain for your Lowest LV Player |
| Beastly Orblauncher | `SpecificItemRepo` | 25% Class Exp Multi |
| Better Button | `ResearchGridBonusRepo` | All button bonuses are +{% bigger, which is ballin' since all button upgrades sans Class EXP are multiplicative! |
| Big Brain Major | `StarSignRepo` | +6% Class EXP gain |
| Big Brain Time | `WorshipPrayerRepo` | +{% Class EXP |
| Biggole Wurm | `BreedingPetRepo` | +{% Class EXP |
| Blonde Hairpiece | `SpecificItemRepo` | 1% Class Exp Multi |
| Bonus 12 | `ArcadeBonusRepo` | +{% Class EXP gain |
| Bonus 60 | `ArcadeBonusRepo` | +{% Class XP multi |
| Borzoi Topper | `SpecificItemRepo` | 1% Class Exp Multi |
| Box of Unwanted Stats | `PostOfficeBoxUpgradeRepo` | Base Accuracy |
| Bubbulyte Card | `CardRepo` | +{% Class EXP (Passive) |
| Bubbulyte Card | `SpecificItemRepo` | +{% Class EXP (Passive) |
| Bunny | `CompanionRepo` | 3x Class EXP gain |
| CLASSY GOGO | `ZenithMarketUpgradeRepo` | }x Class EXP gain |
| CRABOMAYSE | `AlchemyBubbleRepo` | +{% Class EXP gain MULTIPLIER! What? No, don't thank Lava, thank ME!!! I'm the one giving you my bonus! |
| Chains of the Gilded Vaultguard | `SpecificItemRepo` | 100% Class Exp Multi |
| Charcoal Hat | `SpecificItemRepo` | 2% Class Exp Multi |
| Chippy | `CompanionRepo` | 2x Total Damage, and 2x Class EXP gain |
| Clammie | `CompanionRepo` | {100% Class EXP and Drop Rate |
| Class EXP Boost | `FountainUpgradeRepo` | Boosts Class EXP gain by }x |
| Classy Discoveries | `GamingSuperbitRepo` | 1.01x Class EXP per Spelunk Discovery.           Total Bonus: {x EXP |
| Combat Stamp | `StampDescriptionRepo` | +{% Class EXP Multi |
| Convert Better, Darnit! | `TalentDetailRepo` | EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill |
| Convert Better, Darnit! | `TalentRepo` | EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill |
| Corgi Topper | `SpecificItemRepo` | 2% Class Exp Multi |
| Cropfall Nametag | `SpecificItemRepo` | 25% Bonus Class Exp |
| Cropfall Nametag | `SpecificItemRepo` | 25% Bonus Class Exp |
| Crystal Crescent | `SpecificItemRepo` | 200% Class Exp Multi |
| Crystal Custard | `CompanionRepo` | {100% Drop Rate and Class Exp |
| Crystal Glunko | `CompanionRepo` | 1.50x Damage, 1.40x Class EXP, 1.30x Drop Rate, and 1.20x extra Kills |
| Diamond Horns | `SpecificItemRepo` | 8% Class Exp Multi |
| Eamsy Earl Card | `CardRepo` | +{% Class EXP Multi |
| Eamsy Earl Card | `SpecificItemRepo` | +{% Class EXP Multi |
| Eggroll | `CompanionRepo` | 3x Class EXP gain |
| Evergreen Robe | `SpecificItemRepo` | 100% Bonus Class Exp |
| Exp | `StatueRepo` | %@Class Exp |
| Exp Book Statue | `SpecificItemRepo` | %Class Exp |
| Exp Converter | `TalentDetailRepo` | {% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose. |
| Exp Converter | `TalentRepo` | {% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose. |
| Exp Cultivation | `TalentDetailRepo` | +{% Class EXP for all characters. |
| Exp Cultivation | `TalentRepo` | +{% Class EXP for all characters. |
| Experienced Gamer | `GamingSuperbitRepo` | 1.10x Class EXP for all players |
| Farmer Brimest | `SpecificItemRepo` | 5% Class Exp Multi |
| Flurbo | `DungeonPassiveRepo` | Class Exp |
| GRIND TIME | `AlchemyBubbleRepo` | +{% Class EXP. The go-to active bubble for anyone who wants to reach max level faster and finally start playing the game! |
| Gilded Emperor Wings | `SpecificItemRepo` | 25% Class Exp Multi |
| Gloomie Expie | `HoleBuildingRepo` | +25% Class EXP gain for each Colony of Gloomie Mushrooms defeated! @ Total Bonus: +{% |
| Goharut | `DivinityGodRepo` | +{% Class EXP |
| Golden Nigiri | `SpecificItemRepo` | Increases Class EXP gain by [%. |
| Gud EXP Stamp | `SpecificItemRepo` | +{% Class EXP Multi |
| Husky Hat | `SpecificItemRepo` | 2% Class Exp Multi |
| INTELLEAF | `ExoticMarketUpgradeRepo` | +{% Class EXP @ (Not Farming Related) |
| IRON_SET | `EquipmentSetRepo` | +{% Class EXP Gain |
| Just Exp | `TalentDetailRepo` | +{% Class EXP |
| Just Exp | `TalentRepo` | +{% Class EXP |
| Kelpfish Card | `CardRepo` | +{% Class EXP Multi |
| Kelpfish Card | `SpecificItemRepo` | +{% Class EXP Multi |
| Legendary Brown Fever | `ResearchGridBonusRepo` | Raises the Max LV of certain Brown Legend Talents by + . Also, }x Class EXP gain! |
| Legendary Green Fever | `ResearchGridBonusRepo` | Raises the Max LV of certain Green Legend Talents by + . Also, }x Class EXP gain! |
| Legendary Red Fever | `ResearchGridBonusRepo` | Raises the Max LV of certain Red Legend Talents by + . @ Also, }x Class EXP gain! |
| Legendary Yellow Fever | `ResearchGridBonusRepo` | Raises the Max LV of certain Yellow Legend Talents by + . Also, }x Class EXP gain! |
| Lucky Charms | `TalentDetailRepo` | LUK's effect on Class EXP Gain is increased by {% |
| Lucky Charms | `TalentRepo` | LUK's effect on Class EXP Gain is increased by {% |
| MAESTRO | `TalentTreeRepo` | LUK's effect on Class EXP Gain is increased by {% |
| METAL EXTERIOR | `AlchemySigilRepo` | Boosts defence by nothing. Also gives +{% Class EXP |
| MIMICRAUGHT | `AlchemyBubbleRepo` | +{% EXP from monsters. Sorry, I know this is a lame bonus. Send me an email if you want me change it to +{% NPC dialogue talking speed. |
| MSA Class EXP | `GamingSuperbitRepo` | MSA now gives +1% bonus Class EXP per 10 total Waves |
| Mega Mongo Sticker | `FarmingStickerRepo` | Multiplies Class EXP gain for all of your players by a staggering }x |
| Moon of Experience | `CompassUpgradeRepo` | +{% Class EXP for all characters |
| Noobie Gains | `GamingSuperbitRepo` | Your lowest Leveled character gets 1.5x Class EXP |
| Prehistoric Battlehair | `SpecificItemRepo` | 30% Class Exp Multi |
| Prehistoric Bracers | `SpecificItemRepo` | 15% Class Exp Multi |
| Prehistoric Pantaloons | `SpecificItemRepo` | 20% Class Exp Multi |
| Prehistoric Parka | `SpecificItemRepo` | 25% Class Exp Multi |
| Pufferblob Card | `CardRepo` | +{% Class EXP Multi |
| Pufferblob Card | `SpecificItemRepo` | +{% Class EXP Multi |
| Raptor Shardslinger | `SpecificItemRepo` | 25% Class Exp Multi |
| Reinforced Headband | `SpecificItemRepo` | 2% Class Exp Multi |
| Rudolph Antlers | `SpecificItemRepo` | 1% Class Exp Multi |
| Sabertoothed Gorehacker | `SpecificItemRepo` | 25% Class Exp Multi |
| Sanctum of EXP | `HoleBuildingRepo` | +40% Class EXP for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{% |
| Sandy Pot | `BreedingPetRepo` | +{% Class EXP |
| Santa Snake | `CompanionRepo` | {25% Class EXP, {25% Drop Rate, 1.01x Class EXP, and 1.01x Drop Rate |
| Schoolin' the Fish$ | `VaultUpgradeRepo` | +{% Class EXP per POW 10 fish caught. |
| Shimmerfin Deep | `CardSetRepo` | {% Class Exp (Multi) |
| Shiny Medallions | `TalentDetailRepo` | Mobs now give {x Class EXP for ALL characters if you own their medallion! Use this talent to view collection! |
| Shiny Medallions | `TalentRepo` | Mobs now give {x Class EXP for ALL characters if you own their medallion! Use this talent to view collection! |
| Skull of Major Experience | `GrimoireUpgradeRepo` | +{% Class EXP bonus for all characters, always! |
| Slayer Abominator | `TalentDetailRepo` | For every abomination you kill, all characters get a {x Class EXP bonus... this will get MASSIVE... |
| Slayer Abominator | `TalentRepo` | For every abomination you kill, all characters get a {x Class EXP bonus... this will get MASSIVE... |
| Snowman | `BreedingPetRepo` | +{% Class EXP |
| Special Talent 1 | `TalentTreeRepo` | {% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose. |
| Special Talent 2 | `TalentTreeRepo` | +{% Class EXP |
| Spectacular 4th Year Nametag | `SpecificItemRepo` | 144% Class Exp Multi |
| Spectacular 4th Year Nametag | `SpecificItemRepo` | 144% Class Exp Multi |
| Starstrut Ring | `SpecificItemRepo` | 7% Class Exp Multi |
| Sun Hat | `SpecificItemRepo` | 1% Class Exp Multi |
| THUMB POW | `AlchemyBubbleRepo` | When converting Skill EXP into Class EXP using the 'EXP CONVERTER' star talent, you'll get {% more Class EXP than you usually do. |
| Talon of the Hawk | `SpecificItemRepo` | 30% Class Exp Multi |
| The Big Brain | `StarSignRepo` | +3% Class EXP gain |
| The Book Worm | `StarSignRepo` | +1% Class EXP Gain |
| Time Traveler Top Hat | `SpecificItemRepo` | 30% Class Exp Multi |
| Tobiko Temaki | `SushiRepo` | }x Class EXP gain |
| Tome Pro Nametag | `SpecificItemRepo` | 15% Class Exp Multi |
| Tome Pro Nametag | `SpecificItemRepo` | 15% Class Exp Multi |
| True Crown | `SpecificItemRepo` | 150% Class Exp Multi |
| VOIDWALKER | `TalentTreeRepo` | +{% Class EXP for all characters. |
| WIND WALKER | `TalentTreeRepo` | Mobs now give {x Class EXP for ALL characters if you own their medallion! Use this talent to view collection! |
| Whale | `CompanionRepo` | 2x Class EXP gain and 2x All Skill EXP gain |
| Whallamus | `CompanionRepo` | 10x Class EXP and {10 Legend Talent PTS |
| Wicked Smart | `VaultUpgradeRepo` | +{% Class EXP Gain. |
| Wonderful 5th Year Nametag | `SpecificItemRepo` | 55% Class Exp Multi |
| Wonderful 5th Year Nametag | `SpecificItemRepo` | 55% Class Exp Multi |

### Skill EXP

*Progression.* kept apart from class EXP because the game pays them from different pools. The game's own keys for it: `skillexp`.

| Name | Category | Description |
| --- | --- | --- |
| 0:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 0:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 10 | `MeritocracyBonusRepo` | Multiplies Skill EXP gain by }x |
| 10:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 10:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 11:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 11:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 12:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 12:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 13:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 13:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 14:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 14:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 15:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 15:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 16:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 16:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 17:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 17:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 1:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 1:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 27 | `EtcBonusRepo` | % SKILL EXP |
| 2:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 2:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 3 | `CardSetBonusRepo` | {% Skill EXP Gain |
| 3 | `OrionBonusRepo` | +{% Skill XP |
| 35 | `TalentEnhancementRepo` | Lucky Charms also gives you Skill EXP equal to the Class EXP that LUK gives you, which is }% |
| 3:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 3:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 4:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 4:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 50 | `CardBonusRepo` | +{% Skill EXP |
| 536 | `TalentEnhancementRepo` | Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left. |
| 5:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 5:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 6:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 6:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 7:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 7:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 88 | `CardBonusRepo` | +{% Skill EXP (Passive) |
| 8:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 8:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| 95 | `CardBonusRepo` | +{% All Skill EXP (Passive) |
| 9:3 | `RiftSkillMasteryRepo` | +10% ALL SKILL EXP |
| 9:6 | `RiftSkillMasteryRepo` | +25% ALL SKILL EXP |
| Acorn Topper | `SpecificItemRepo` | 15% Skill Exp |
| Arctis | `DivinityGodRepo` | Whenever you level up a skill thats over Lv 50, a Divinity Pearl will drop which gives +40% exp to any skill under Lv 50! |
| BUBONIC CONJUROR | `TalentTreeRepo` | Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left. |
| Balance of Proficiency | `WorshipPrayerRepo` | +{% Skill EXP Gain |
| Bloo Creamer | `SpecificItemRepo` | 15% Skill Exp |
| Blooming Vine | `SpecificItemRepo` | 50% Skill Exp |
| Bloque | `CompanionRepo` | +20% All Skill EXP |
| Bonus 18 | `ArcadeBonusRepo` | +{% Skill EXP gain |
| CHIZOAR_SET | `EquipmentSetRepo` | +{% All Skill EXP Gain |
| Chaotic Efaunt Card | `CardRepo` | +{% Skill EXP |
| Chaotic Efaunt Card | `SpecificItemRepo` | +{% Skill EXP |
| Cheese Nub Card | `CardRepo` | +{% Skill EXP (Passive) |
| Cheese Nub Card | `SpecificItemRepo` | +{% Skill EXP (Passive) |
| Clammie | `BreedingPetRepo` | +{% Skill EXP |
| Club Maestro | `SpecificItemRepo` | 35% Skill Exp |
| Club Maestro | `SpecificItemRepo` | 35% Skill Exp |
| Crabcake | `BreedingPetRepo` | +{% Skill EXP |
| EhExPee Statue | `SpecificItemRepo` | %Skill Exp |
| Ehexpee | `StatueRepo` | %@Skill Exp |
| Eternal Flames of The Divine | `SpecificItemRepo` | 40% Skill Exp |
| Evertree Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Evertree Trunk you've whittled! |
| Farmtastic Boost | `FarmingLandRankUpgradeRepo` | Increases Farming Skill EXP gained by +{% |
| Farmtastic Megaboost | `FarmingLandRankUpgradeRepo` | Increases Farming Skill EXP gained by +{% |
| Farmtastic Superboost | `FarmingLandRankUpgradeRepo` | Increases Farming Skill EXP gained by +{% |
| Flurbo | `DungeonPassiveRepo` | Skilling Exp |
| Fractalfly Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Undying Hive Layer you've destroyed! |
| Golden Ham | `SpecificItemRepo` | Increases Skill EXP earned from all skills by [%. |
| Green Tube | `TalentRepo` | Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left. |
| Left Hand of Learning | `TalentDetailRepo` | +{% Skill EXP Gain for your other characters, if their Skill LV is lower than Maestro's. |
| Left Hand of Learning | `TalentRepo` | +{% Skill EXP Gain for your other characters, if their Skill LV is lower than Maestro's. |
| Lucky Charms | `TalentRepo` | Lucky Charms also gives you Skill EXP equal to the Class EXP that LUK gives you, which is }% |
| MAESTRO | `TalentTreeRepo` | +{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills. |
| MSA Skill EXP | `GamingSuperbitRepo` | MSA now gives +1% bonus Skill Exp per 10 total Waves |
| Maestro Transfusion | `TalentDetailRepo` | +{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills. |
| Maestro Transfusion | `TalentRepo` | +{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills. |
| Master of Nothing | `SpecificItemRepo` | 70% Skill Exp |
| Master of Nothing | `SpecificItemRepo` | 70% Skill Exp |
| Medium Resources | `CardSetRepo` | {% Skill EXP Gain |
| Motherlode Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Motherlode Layer you've destroyed! |
| Native Headdress | `SpecificItemRepo` | 1% Skill Exp |
| Nebula Royal | `SpecificItemRepo` | 50% Skill Exp |
| Nebula Royal | `SpecificItemRepo` | 50% Skill Exp |
| Sir Savvy | `StarSignRepo` | +3% Skill EXP gain |
| Sir Savvy Major | `StarSignRepo` | +6% Skill EXP gain |
| Skilled Dimwit | `WorshipPrayerRepo` | -{% Skill EXP Gain |
| Skilley Skillet | `GuildBonusRepo` | +{% Skill EXP for all skills |
| Spring Flowers Nametag | `SpecificItemRepo` | 15% Skill Exp |
| Spring Flowers Nametag | `SpecificItemRepo` | 15% Skill Exp |
| Spring Splendor Card | `CardRepo` | +{% All Skill EXP (Passive) |
| Spring Splendor Card | `SpecificItemRepo` | +{% All Skill EXP (Passive) |
| THUMB POW | `AlchemyBubbleRepo` | When converting Skill EXP into Class EXP using the 'EXP CONVERTER' star talent, you'll get {% more Class EXP than you usually do. |
| The Spirit Matrix | `JadeEmporiumUpgradeRepo` | Even further extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to W6 Skill exp gain! |
| Thermister | `BreedingPetRepo` | +{% Skill EXP |
| Trench Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Bottomless Trench Depth you've cast down to! |
| Unending Energy | `WorshipPrayerRepo` | +{% Class and Skill EXP |
| Whale | `CompanionRepo` | 2x Class EXP gain and 2x All Skill EXP gain |

### Skill Efficiency

*Progression.* the meals key `Seff` on `+{% Skill Efficiency`. The game's own keys for it: `seff`.

| Name | Category | Description |
| --- | --- | --- |
| 0:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 1 | `TomeBonusRepo` | +{% Skill Eff |
| 10:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 11:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 12:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 13:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 14:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 15:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 16:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 17:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 1:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 2 | `CardSetBonusRepo` | {% Skill Efficiency |
| 2:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 3:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 48 | `EtcBonusRepo` | % SKILL EFFICIENCY |
| 4:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 5:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 6:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 7:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 84 | `CardBonusRepo` | +{% All Skill Efficiency |
| 8:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| 93 | `CardBonusRepo` | +{% Skill Efficncy (Passive) |
| 9:4 | `RiftSkillMasteryRepo` | +5% ALL SKILL EFFICIENCY |
| BEAST MASTER | `TalentTreeRepo` | AGI has a {% larger impact on Skill Efficiency. Also, +} AGI. |
| BLOOD BERSERKER | `TalentTreeRepo` | STR has a {% larger impact on Skill Efficiency. Also, +} STR. |
| BUBONIC CONJUROR | `TalentTreeRepo` | WIS has a {% larger impact on Skill Efficiency. Also, +} WIS. |
| Balance of Proficiency | `WorshipPrayerRepo` | -{% Skill Efficiency |
| Bramble of the Emperor | `SpecificItemRepo` | 25% Skill Efficiency |
| Chaotic Troll Card | `CardRepo` | +{% All Skill Efficiency |
| Chaotic Troll Card | `SpecificItemRepo` | +{% All Skill Efficiency |
| Corn | `CookingMealRepo` | +{% Skill Efficiency |
| Crystal Capybara Card | `CardRepo` | +{% Skill Efficncy (Passive) |
| Crystal Capybara Card | `SpecificItemRepo` | +{% Skill Efficncy (Passive) |
| DABAR SPECIAL | `AlchemyBubbleRepo` | +{% Total Skill efficiency, but not multiplicative so that it drowns in the sea of bonuses you already have. |
| DIVINE KNIGHT | `TalentTreeRepo` | STR has a {% larger impact on Skill Efficiency. Also, +} STR. |
| Dairy Dunk | `SpecificItemRepo` | 5% Skill Efficiency |
| Dawn Stopwatch | `SpecificItemRepo` | 1% Skill Efficiency |
| ELEMENTAL SORCERER | `TalentTreeRepo` | WIS has a {% larger impact on Skill Efficiency. Also, +} WIS. |
| Easy Resources | `CardSetRepo` | {% Skill Efficiency |
| Evertree Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Evertree Trunk you've whittled! |
| Fractalfly Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Undying Hive Layer you've destroyed! |
| Funny Hat | `SpecificItemRepo` | 6% Skill Efficiency |
| Gilded Efaunt Dislodged Tusks | `SpecificItemRepo` | 10% Skill Efficiency |
| Gilded Obol of the Emperor | `SpecificItemRepo` | 10% Skill Efficiency |
| Hotdog Hero | `SpecificItemRepo` | 5% Skill Efficiency |
| Idle Skiller | `SpecificItemRepo` | 15% Skill Efficiency |
| Idle Skiller | `SpecificItemRepo` | 15% Skill Efficiency |
| MAESTRO | `TalentTreeRepo` | +{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills. |
| Maestro Transfusion | `TalentDetailRepo` | +{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills. |
| Maestro Transfusion | `TalentRepo` | +{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills. |
| Molti | `CompanionRepo` | {5% All Skill Efficiency |
| Motherlode Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Motherlode Layer you've destroyed! |
| Multi Tool | `GuildBonusRepo` | +{% Total Skill Efficiency |
| Multitool Stamp | `SpecificItemRepo` | +{ All Skill Efficiency |
| Nobisect | `DivinityGodRepo` | +{ All Skill Efficiency |
| Pair Green | `GamingPaletteRepo` | +{% All Skill Efficiency |
| Rex Ring | `SpecificItemRepo` | 5% Skill Efficiency |
| Riceball | `CookingMealRepo` | +{% Skill Efficiency |
| Right Hand of Action | `TalentDetailRepo` | +{% Skill Efficiency for your other characters, if their Skill LV is lower than Maestro's. |
| Right Hand of Action | `TalentRepo` | +{% Skill Efficiency for your other characters, if their Skill LV is lower than Maestro's. |
| SIEGE BREAKER | `TalentTreeRepo` | AGI has a {% larger impact on Skill Efficiency. Also, +} AGI. |
| Serrated Rex Ring | `SpecificItemRepo` | 8% Skill Efficiency |
| Skill Ambidexterity | `TalentDetailRepo` | AGI has a {% larger impact on Skill Efficiency. Also, +} AGI. |
| Skill Ambidexterity | `TalentRepo` | AGI has a {% larger impact on Skill Efficiency. Also, +} AGI. |
| Skill Strengthen | `TalentDetailRepo` | STR has a {% larger impact on Skill Efficiency. Also, +} STR. |
| Skill Strengthen | `TalentRepo` | STR has a {% larger impact on Skill Efficiency. Also, +} STR. |
| Skill Wiz | `TalentDetailRepo` | WIS has a {% larger impact on Skill Efficiency. Also, +} WIS. |
| Skill Wiz | `TalentRepo` | WIS has a {% larger impact on Skill Efficiency. Also, +} WIS. |
| Skilled Dimwit | `WorshipPrayerRepo` | +{% Skill Efficiency |
| Skills Stamp | `StampDescriptionRepo` | +{ All Skill Efficiency |
| Slushy Obol of Much Dilapidation | `SpecificItemRepo` | 3% Skill Efficiency |
| Smitty's Bubble Blowing Hat | `SpecificItemRepo` | 3% Skill Efficiency |
| Special Talent 1 | `TalentTreeRepo` | Each Completed Quest on any character gives +0.10% All Skill efficiency. Total bonus caps at +{% |
| Special Talent 3 | `TalentTreeRepo` | Stamps giving Skill Efficiency will give {x higher bonuses. |
| Studious Quester | `TalentDetailRepo` | Each Completed Quest on any character gives +0.10% All Skill efficiency. Total bonus caps at +{% |
| Studious Quester | `TalentRepo` | Each Completed Quest on any character gives +0.10% All Skill efficiency. Total bonus caps at +{% |
| Toilet Paper Postage | `TalentDetailRepo` | Stamps giving Skill Efficiency will give {x higher bonuses. |
| Toilet Paper Postage | `TalentRepo` | Stamps giving Skill Efficiency will give {x higher bonuses. |
| Trench Trickledown | `HoleBuildingRepo` | +15% All Skill Efficiency, and +10% All Skill EXP gain per Bottomless Trench Depth you've cast down to! |
| Whipped Cocoa | `CookingMealRepo` | +{% Skill Efficiency |
| Wig Bandana | `SpecificItemRepo` | 5% Skill Efficiency |
| Zero Point Stopwatch | `SpecificItemRepo` | 5% Skill Efficiency |

### AFK Gains

*Progression.* the post office keys `fightAFK` on `% Fight AFK Gains`; `away gains` is the game's other wording for the same thing. The game's own keys for it: `fightafk`, `afkgains`.

| Name | Category | Description |
| --- | --- | --- |
| 0:8 | `MonumentRewardRepo` | +{% All Monument AFK Gain |
| 10 | `CardSetBonusRepo` | {% Fight AFK Gain Rate |
| 15 | `GambitBonusRepo` | +{% Research AFK Gains rate |
| 19 | `MeritocracyBonusRepo` | When you claim 48hrs or less of AFK gains on a Masterclass, you get }x more AFK items |
| 1:2 | `TaskShopUpgradeRepo` | +2% AFK Gains for your first { |
| 1:8 | `MonumentRewardRepo` | +{% All Monument AFK Gain |
| 20 | `EtcBonusRepo` | % FIGHT AFK GAIN |
| 24 | `EtcBonusRepo` | % SKILL AFK GAIN |
| 2:8 | `MonumentRewardRepo` | +{% All Monument AFK Gain |
| 33 | `CardBonusRepo` | +{% Mining Away Gains |
| 36 | `CardBonusRepo` | +{% Choppin Away Gains |
| 39 | `CardBonusRepo` | +{% Fishing Away Gains |
| 3rd Anniversary IdleOn Nametag | `SpecificItemRepo` | 3% All Afk Gain |
| 3rd Anniversary IdleOn Nametag | `SpecificItemRepo` | 3% All Afk Gain |
| 41 | `CardBonusRepo` | +{% Catching Away Gains |
| 43 | `CardBonusRepo` | +{% Fighting AFK gain rate |
| 46 | `CardBonusRepo` | +{% Skill AFK gain rate |
| 4th Anniversary IdleOn Nametag | `SpecificItemRepo` | 14% All Afk Gain |
| 4th Anniversary IdleOn Nametag | `SpecificItemRepo` | 14% All Afk Gain |
| 5 | `PoppyBonusRepo` | +{% AFK Gains |
| 59 | `EtcBonusRepo` | % ALL AFK GAIN |
| 6 | `BallotBonusRepo` | +{% AFK gain for both fighting and skills for all characters |
| 64 | `EtcBonusRepo` | % FISH AFK GAIN |
| 7 | `CardSetBonusRepo` | {% Skill AFK Gain Rate |
| 79 | `TalentEnhancementRepo` | Sleepin on the Job also counts for Skilling AFK Gains rate, as opposed to just Fighting AFK Gains. |
| 92 | `EtcBonusRepo` | % AFK GAINS MULTI |
| 97 | `EtcBonusRepo` | % CATCH AFK GAIN |
| 99 | `CardBonusRepo` | +{% Spelunking AFK Gain |
| AFK EXPEXP | `AlchemyBubbleRepo` | +{% chance for Double EXP when claiming AFK gains. You'll know this happens because it literally tells you it happened! |
| AFKeylogging | `BribeRepo` | Boosts Skill AFK Gains Rate by +2%. |
| Abyssal Robe | `SpecificItemRepo` | 60% All Afk Gain |
| Active Afk'Er | `TalentDetailRepo` | AFK Gains Rate for all Specialized Skills is increased by {% |
| Active Afk'Er | `TalentRepo` | AFK Gains Rate for all Specialized Skills is increased by {% |
| Aethermoon Nametag | `SpecificItemRepo` | 80% All Afk Gain |
| Aethermoon Nametag | `SpecificItemRepo` | 80% All Afk Gain |
| Amarok Card | `CardRepo` | +{% Skill AFK gain rate |
| Amarok Card | `SpecificItemRepo` | +{% Skill AFK gain rate |
| Angel Wings | `SpecificItemRepo` | 11% All Afk Gain |
| Attacks On Simmer | `TalentDetailRepo` | Attack moves boost your AFK gains +{% more than they normally do |
| Attacks On Simmer | `TalentRepo` | Attack moves boost your AFK gains +{% more than they normally do |
| Axolotl | `CompanionRepo` | {50% AFK Gains |
| BARBARIAN | `TalentTreeRepo` | +{% Away Gains for Fishing only. Just fishing. It totally doesn't boost anything else! |
| BEAST MASTER | `GameClassRepo` | +{% ALL SKILL AFK GAINS |
| BEGINNER | `TalentTreeRepo` | AFK Gains Rate for Fighting is increased by {% |
| BLOOD BERSERKER | `TalentTreeRepo` | +{% Cooking AFK Gains rate. Gotta wait for things to cool by the window sill! |
| Baller | `SpecificItemRepo` | 3% All Afk Gain |
| Baller | `SpecificItemRepo` | 3% All Afk Gain |
| Beeg Egg | `SpecificItemRepo` | 10% Afk Gains Multi |
| Big Ol Giftmas Box Card | `CardRepo` | +{% Catching Away Gains |
| Big Ol Giftmas Box Card | `SpecificItemRepo` | +{% Catching Away Gains |
| Bloach Card | `CardRepo` | +{% Fishing Away Gains |
| Bloach Card | `SpecificItemRepo` | +{% Fishing Away Gains |
| Blubbery Icecream | `SpecificItemRepo` | 8% Afk Gains Multi |
| Blunder Hero | `SpecificItemRepo` | 3% Skill Afk Gain |
| Blunder Hero | `SpecificItemRepo` | 3% Skill Afk Gain |
| Bonus 6 | `ArcadeBonusRepo` | +{% AFK Gains Rate |
| Boop Card | `CardRepo` | +{% Fighting AFK gain rate |
| Boop Card | `SpecificItemRepo` | +{% Fighting AFK gain rate |
| Bored Bean | `CompanionRepo` | {5% AFK Gains Rate for Fighting and Skills |
| Bramble of the Emperor | `SpecificItemRepo` | 50% Skill Afk Gain |
| Bug Hunting Supplies | `PostOfficeBoxUpgradeRepo` | % Catchin AFK Gain |
| Bunny Card | `CardRepo` | +{% Skill AFK gain rate |
| Bunny Card | `SpecificItemRepo` | +{% Skill AFK gain rate |
| Buried Church Card | `CardRepo` | +{% Spelunking AFK Gain |
| Buried Church Card | `SpecificItemRepo` | +{% Spelunking AFK Gain |
| Butterfly Pendant | `SpecificItemRepo` | 5% Catch Afk Gain |
| CALM BASICS | `TalentTreeRepo` | AFK Gains Rate for Fighting is increased by {% |
| Catching Some Zzz's | `TalentDetailRepo` | +{% Away Gains for Fishing only. Just fishing. It totally doesn't boost anything else! |
| Catching Some Zzz's | `TalentRepo` | +{% Away Gains for Fishing only. Just fishing. It totally doesn't boost anything else! |
| Chaotic Amarok Card | `CardRepo` | +{% Fighting AFK gain rate |
| Chaotic Amarok Card | `SpecificItemRepo` | +{% Fighting AFK gain rate |
| Civil War Memory Box | `PostOfficeBoxUpgradeRepo` | % Fight AFK Gains |
| Clownhead | `MineheadOpponentRepo` | +{% extra AFK gains for research |
| Coastiolyte Card | `CardRepo` | +{% Fishing Away Gains |
| Coastiolyte Card | `SpecificItemRepo` | +{% Fishing Away Gains |
| Comatose Major | `StarSignRepo` | +4% Skill AFK Gain |
| Conductive Processor | `LabChipRepo` | +{% Skilling AFK Gain Rate *Can Only Equip 1 per player* |
| Conductive Software | `LabChipRepo` | +{% Fighting AFK Gain Rate *Can Only Equip 1 per player* |
| Containment of the Zrgyios | `SpecificItemRepo` | 4% All Afk Gain |
| Crystal Skull of Esquire Vnoze | `SpecificItemRepo` | 4% All Afk Gain |
| DIVINE KNIGHT | `TalentTreeRepo` | +{% Chance to get Gaming AFK progress when claiming AFK gains, but not from candy. |
| DREAM CATCHER | `AlchemySigilRepo` | Boosts all Skill AFK gain rates by +{% |
| DREAM OF IRONFISH | `AlchemyBubbleRepo` | +{% Mining and Fishing AFK GAINS rate. Wow, how bias can you get... giving the warrior's bubble TWO afk gain bonuses. |
| Dawn Stopwatch | `SpecificItemRepo` | 2% Skill Afk Gain |
| Demented Spiritlord Card | `CardRepo` | +{% Fighting AFK gain rate |
| Demented Spiritlord Card | `SpecificItemRepo` | +{% Fighting AFK gain rate |
| Double Exp | `GamingSuperbitRepo` | +15% chance for Double Exp whenever claiming AFK gains |
| Dreadlo Ore Card | `CardRepo` | +{% Mining Away Gains |
| Dreadlo Ore Card | `SpecificItemRepo` | +{% Mining Away Gains |
| Dust Mote Card | `CardRepo` | +{% Catching Away Gains |
| Dust Mote Card | `SpecificItemRepo` | +{% Catching Away Gains |
| Dwarven Supplies | `PostOfficeBoxUpgradeRepo` | % Mining AFK Gain |
| Effervescent Logs Card | `CardRepo` | +{% Choppin Away Gains |
| Effervescent Logs Card | `SpecificItemRepo` | +{% Choppin Away Gains |
| Ender Pearl | `SailingArtifactRepo` | +1% Research AFK gains rate! |
| Eternal Flames of The Divine | `SpecificItemRepo` | 3% All Afk Gain |
| FLY IN MIND | `AlchemyBubbleRepo` | +{% Catching AFK Gains Rate. Now you too can dream about bugs in your sleep, just like I do all the time!!!! |
| Falloween Nametag | `SpecificItemRepo` | 3% Skill Afk Gain |
| Falloween Nametag | `SpecificItemRepo` | 3% Skill Afk Gain |
| Flurbo | `DungeonPassiveRepo` | AFK Gains |
| Flycicle Card | `CardRepo` | +{% Catching Away Gains |
| Flycicle Card | `SpecificItemRepo` | +{% Catching Away Gains |
| Frostyman Nametag | `SpecificItemRepo` | 25% All Afk Gain |
| Frostyman Nametag | `SpecificItemRepo` | 25% All Afk Gain |
| Fruitfly Card | `CardRepo` | +{% Catching Away Gains |
| Fruitfly Card | `SpecificItemRepo` | +{% Catching Away Gains |
| Funky Hat | `SpecificItemRepo` | 1% Afk Gains Multi |
| GAMER AT HEART | `AlchemyBubbleRepo` | When claiming AFK Gains, +{% chance to gain an equal amount of time for Gaming progress! |
| Gemhead | `MineheadOpponentRepo` | +{% AFK gains for Research! This affects offline Research, you get 100% gains if you're online! Current Research AFK rate: $%. |
| Giant Rose | `SpecificItemRepo` | 7% All Afk Gain |
| Giant Starflower | `SpecificItemRepo` | 13% All Afk Gain |
| Giftmas Snoozy Cap | `SpecificItemRepo` | 10% All Afk Gain |
| Goharut | `DivinityGodRepo` | When claiming non-candy AFK gains, also progress one of the following by the AFK time! (Refinery, 3D Printer, Cooking, Mob Breeding, Sailing, or Gaming) |
| Golden Cheese | `SpecificItemRepo` | Claiming AFK gains levels up shrines [% faster. |
| Golden Dumpling | `SpecificItemRepo` | Increases all AFK Gains rate by [%. |
| Grand Egg Nametag | `SpecificItemRepo` | 25% Afk Gains Multi |
| Grand Egg Nametag | `SpecificItemRepo` | 25% Afk Gains Multi |
| Gum Drop | `StarSignRepo` | 8+ Hour AFK gains |
| Gum Drop Major | `StarSignRepo` | 40+ Hour AFK gains |
| Hard Resources | `CardSetRepo` | {% Skill AFK Gain Rate |
| Heroic Spirit | `SpecificItemRepo` | 10% Afk Gains Multi |
| Heroic Spirit | `SpecificItemRepo` | 10% Afk Gains Multi |
| Idle Brawling | `TalentDetailRepo` | AFK Gains Rate for Fighting is increased by {% |
| Idle Brawling | `TalentRepo` | AFK Gains Rate for Fighting is increased by {% |
| Idle Casting | `TalentDetailRepo` | AFK Gains Rate for Fighting is increased by {% |
| Idle Casting | `TalentRepo` | AFK Gains Rate for Fighting is increased by {% |
| Idle Shooting | `TalentDetailRepo` | AFK Gains Rate for Fighting is increased by {% |
| Idle Shooting | `TalentRepo` | AFK Gains Rate for Fighting is increased by {% |
| Idle Skilling | `TalentDetailRepo` | AFK Gains Rate for all Specialized Skills is increased by {% |
| Idle Skilling | `TalentRepo` | AFK Gains Rate for all Specialized Skills is increased by {% |
| Island Adventurer Nametag | `SpecificItemRepo` | 10% Fight Afk Gain |
| Island Adventurer Nametag | `SpecificItemRepo` | 10% Fight Afk Gain |
| Jumbo Shrimp Card | `CardRepo` | +{% Fishing Away Gains |
| Jumbo Shrimp Card | `SpecificItemRepo` | +{% Fishing Away Gains |
| Kraken Card | `CardRepo` | +{% Fishing Away Gains |
| Kraken Card | `SpecificItemRepo` | +{% Fishing Away Gains |
| MINCERAFT GEM | `JarCollectibleRepo` | +{% Monument AFK Gain rate. |
| Mama Troll Card | `CardRepo` | +{% Skill AFK gain rate |
| Mama Troll Card | `SpecificItemRepo` | +{% Skill AFK gain rate |
| Maple Logs Card | `CardRepo` | +{% Choppin Away Gains |
| Maple Logs Card | `SpecificItemRepo` | +{% Choppin Away Gains |
| Master of Nothing | `SpecificItemRepo` | 10% All Afk Gain |
| Master of Nothing | `SpecificItemRepo` | 10% All Afk Gain |
| Midnight Stopwatch | `SpecificItemRepo` | 2% Fight Afk Gain |
| Molten Obol of Dead Divine | `SpecificItemRepo` | 5% All Afk Gain |
| Moon of Sleep | `CompassUpgradeRepo` | +{% AFK Gains for all characters |
| Mr No Sleep | `StarSignRepo` | -6% AFK Gain |
| Nightshade Nametag | `SpecificItemRepo` | 4% All Afk Gain |
| Nightshade Nametag | `SpecificItemRepo` | 4% All Afk Gain |
| Nine Dart Finish | `SpecificItemRepo` | 9% Afk Gains Multi |
| Nine Dart Finish | `SpecificItemRepo` | 9% Afk Gains Multi |
| OCTOSODA | `AlchemyBubbleRepo` | +{% AFK Gains rate for Spelunking |
| Omniphau | `DivinityGodRepo` | +{% AFK Gains for ALL characters! |
| Persephones Bouquet | `SpecificItemRepo` | 15% Skill Afk Gain |
| Pirate Deckhand Card | `CardRepo` | +{% Research AFK gain (Passive) |
| Pirate Deckhand Card | `SpecificItemRepo` | +{% Research AFK gain (Passive) |
| Platinum Ore Card | `CardRepo` | +{% Mining Away Gains |
| Platinum Ore Card | `SpecificItemRepo` | +{% Mining Away Gains |
| Plunder Cranny Card | `CardRepo` | +{% Spelunking AFK Gain |
| Plunder Cranny Card | `SpecificItemRepo` | +{% Spelunking AFK Gain |
| Powered Down Research | `ResearchGridBonusRepo` | Further increases your Research AFK Gains rate by +{%, in your unending quest for 100% |
| Prehistoric Battlehair | `SpecificItemRepo` | 25% All Afk Gain |
| Prehistoric Bracers | `SpecificItemRepo` | 10% All Afk Gain |
| Prehistoric Pantaloons | `SpecificItemRepo` | 15% All Afk Gain |
| Prehistoric Parka | `SpecificItemRepo` | 20% All Afk Gain |
| Prehistoric Skull | `SpecificItemRepo` | 6% All Afk Gain |
| Prehistoric Traps | `SpecificItemRepo` | 6% All Afk Gain |
| Prehistrium Ore Card | `CardRepo` | +{% Mining Away Gains |
| Prehistrium Ore Card | `SpecificItemRepo` | +{% Mining Away Gains |
| Primordial Shrine | `ConstructionShrineRepo` | Boosts AFK Gain Rate on this map by +{%. @ AFK Time to next Lv: @ } |
| RAGE BASICS | `TalentTreeRepo` | AFK Gains Rate for Fighting is increased by {% |
| REM Fighting | `GuildBonusRepo` | +{% Fight AFK gain rate |
| RIP Tide | `CompanionRepo` | {30% AFK gains for World 7 skills, and {1 Worldclass Showcase Slot in Gallery |
| Rando Event Looty | `TalentDetailRepo` | +{% AFK Gains Rate per Random Event Rare Item found |
| Rando Event Looty | `TalentRepo` | +{% AFK Gains Rate per Random Event Rare Item found |
| Reliquarium Nametag | `SpecificItemRepo` | 20% Afk Gains Multi |
| Reliquarium Nametag | `SpecificItemRepo` | 20% Afk Gains Multi |
| Research AFK Gains | `ResearchGridBonusRepo` | +{% Research AFK Gains. This affects OFFLINE gains for Research, Minehead, Insight... everything Research related! |
| Rift Stalker | `CompanionRepo` | {10 Research PTS, {20% Research AFK Gains, 2x Research EXP Gain, and {1 Magnifier |
| Riftwalker Wings | `SpecificItemRepo` | 4% All Afk Gain |
| Rock Smart | `HoleBuildingRepo` | After much thought, this schematic has decided to give +20% Monument AFK gain, and +2 Starting Attempts for the Wisdom Story per POW 10 Wisdom Monument Hours. |
| Ruck Sack | `WorshipPrayerRepo` | -{% AFK Gain Rate |
| S. Snoozer Major | `StarSignRepo` | +4% Fight AFK Gain |
| SAILOR AT HEART | `AlchemyBubbleRepo` | When claiming AFK Gains, +{% chance to gain an equal amount of time for Sailing progress! |
| SAVVY BASICS | `TalentTreeRepo` | AFK Gains Rate for Fighting is increased by {% |
| Samurai Guardian Card | `CardRepo` | +{% All AFK Gains(Passive) |
| Samurai Guardian Card | `SpecificItemRepo` | +{% All AFK Gains(Passive) |
| Sealed Fishheads | `PostOfficeBoxUpgradeRepo` | % Fishin AFK Gain |
| Seaweed Logs Card | `CardRepo` | +{% Choppin Away Gains |
| Seaweed Logs Card | `SpecificItemRepo` | +{% Choppin Away Gains |
| Shellslug Card | `CardRepo` | +{% Spelunking AFK Gain |
| Shellslug Card | `SpecificItemRepo` | +{% Spelunking AFK Gain |
| Shrine World Order Bill | `LegendTalentRepo` | Introduces a bill to congress that will make Shrines gain EXP from AFK gains no matter what world you're in! |
| Silkshard Robe | `SpecificItemRepo` | 25% Afk Gains Multi |
| Silly Snoozer | `StarSignRepo` | +2% Fight AFK Gain |
| Silver Stopwatch | `SpecificItemRepo` | 2% Fight Afk Gain |
| Skullfish Pendant | `SpecificItemRepo` | 5% Fish Afk Gain |
| Sleepin' On The Job | `TalentDetailRepo` | AFK Gains Rate for Fighting is increased by {% |
| Sleepin' On The Job | `TalentRepo` | AFK Gains Rate for Fighting is increased by {% |
| Sleeping on the Job | `BribeRepo` | Boosts fighting AFK Gains Rate by +5% |
| Sleepy Drops | `CoveUpgradeRepo` | Boost AFK Gains rate here by +{% |
| Sleepy Drops+ | `CoveUpgradeRepo` | Boost AFK Gains rate here by +{% |
| Sleepy Joe Armstrong | `EventShopUpgradeRepo` | +20% AFK Gains for all things IdleOn related |
| Sleepy Skiller | `GuildBonusRepo` | +{% Skill AFK gain rate |
| Sleepy Time | `VaultUpgradeRepo` | +{% AFK Gains for Fighting and Skilling |
| Smolderin' Plateau | `CardSetRepo` | {% Fight AFK Gain Rate |
| Snehebatu | `DivinityGodRepo` | +30% AFK Gains for all activities! |
| Snowflake Nametag | `SpecificItemRepo` | 3% All Afk Gain |
| Snowflake Nametag | `SpecificItemRepo` | 3% All Afk Gain |
| Special Talent 1 | `TalentTreeRepo` | +{% AFK Gains Rate for both Fighting and Skills |
| Special Talent 3 | `TalentTreeRepo` | +{% AFK Gains Rate per Random Event Rare Item found |
| Spectacular 4th Year Nametag | `SpecificItemRepo` | 44% All Afk Gain |
| Spectacular 4th Year Nametag | `SpecificItemRepo` | 44% All Afk Gain |
| Spice Spillage | `TalentDetailRepo` | +{% chance to claim all Mob spices when claiming 1hr+ AFK gains. |
| Spice Spillage | `TalentRepo` | +{% chance to claim all Mob spices when claiming 1hr+ AFK gains. |
| Spirited Mane | `SpecificItemRepo` | 1% Afk Gains Multi |
| TREE SLEEPER | `AlchemyBubbleRepo` | +{% Choppin' AFK Gains Rate. Ain't nothin' like sittin' down at the ol' tree and havin' a snooze n' a sleep! |
| Tako Sashimi | `SushiRepo` | +{% Research AFK gains |
| Taped Up Timber | `PostOfficeBoxUpgradeRepo` | % Choppin AFK Gain |
| The Big Comatose | `StarSignRepo` | +2% Skill AFK Gain |
| The Classic | `SpecificItemRepo` | 2% Afk Gains Multi |
| The Divine Scarf | `SpecificItemRepo` | 25% All Afk Gain |
| The Forsaken | `StarSignRepo` | +6% Fight AFK Gain |
| The OG Skiller | `StarSignRepo` | +1% Skill AFK gain |
| The Overachiever | `StarSignRepo` | -7% Fight AFK Gain |
| Tick Tock | `TalentDetailRepo` | +{% AFK Gains Rate for both Fighting and Skills |
| Tick Tock | `TalentRepo` | +{% AFK Gains Rate for both Fighting and Skills |
| Time Candy Chain | `DungeonKeychainBonusRepo` | % All Afk Gain |
| Time Candy Chain | `SpecificItemRepo` | +[2, 3, 5] % All Afk Gain |
| Timeless Watch | `SpecificItemRepo` | 40% All Afk Gain |
| Tome Journeyman Nametag | `SpecificItemRepo` | 7% Fight Afk Gain |
| Tome Journeyman Nametag | `SpecificItemRepo` | 7% Fight Afk Gain |
| Tome Legend Nametag | `SpecificItemRepo` | 20% Afk Gains Multi |
| Tome Legend Nametag | `SpecificItemRepo` | 20% Afk Gains Multi |
| Tropilogs Card | `CardRepo` | +{% Choppin Away Gains |
| Tropilogs Card | `SpecificItemRepo` | +{% Choppin Away Gains |
| Tuna Maki | `SushiRepo` | +{% Research AFK gains... if you're at 100%, I have good news and bad news... |
| Tundra Logs Card | `CardRepo` | +{% Choppin Away Gains |
| Tundra Logs Card | `SpecificItemRepo` | +{% Choppin Away Gains |
| Undying Passion | `TalentDetailRepo` | +{% Chance to get Gaming AFK progress when claiming AFK gains, but not from candy. |
| Undying Passion | `TalentRepo` | +{% Chance to get Gaming AFK progress when claiming AFK gains, but not from candy. |
| VOIDWALKER | `GameClassRepo` | +{% FIGHTING AFK GAINS |
| VOID_SET | `EquipmentSetRepo` | +{% AFK Gains |
| Waiting To Cool | `TalentDetailRepo` | +{% Cooking AFK Gains rate. Gotta wait for things to cool by the window sill! |
| Waiting To Cool | `TalentRepo` | +{% Cooking AFK Gains rate. Gotta wait for things to cool by the window sill! |
| Zerg Rushogen | `WorshipPrayerRepo` | +{% AFK Gain Rate |
| Zero Point Stopwatch | `SpecificItemRepo` | 4% All Afk Gain |

### Talent Points

*Progression.* 44 statements say talent points and the game abbreviates it `Pts` about half the time. The game's own keys for it: `talentpts`.

| Name | Category | Description |
| --- | --- | --- |
| 1 | `ClamworksPromotionRepo` | +1 Legend Talent PTS |
| 4 | `ClamworksPromotionRepo` | +1 Legend Talent PTS |
| 4:0 | `TaskShopUpgradeRepo` | +{ Talent Pts for Tab 4, so you can |
| 5:0 | `TaskShopUpgradeRepo` | +{ Talent Pts for the 5th tab, which |
| 78 | `CardBonusRepo` | +{ Star Talent Pts (Passive) |
| ASH AGUA | `AlchemyBubbleRepo` | +{ Talent Points for Tab 4 |
| Abomination Slayer VIII | `CompassUpgradeRepo` | You have slain the crabcake abomination! @ +{ Windwalker Talent PTS |
| BARBARIAN | `TalentTreeRepo` | +{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings! |
| BEGINNER | `TalentTreeRepo` | Gives { Star Talent Points. Star Talents are found later in the game |
| BOWMAN | `TalentTreeRepo` | +{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents? |
| BUFF BOI TALENT | `AlchemyBubbleRepo` | +{ Talent Points for EACH tab! But it's just for warriors, don't tell the other classes!! NOTE: Doesn't affect Master Class |
| BUNNY BREW | `AlchemyBubbleRepo` | +{ Talent Points for Tab 3. |
| Back To Basics | `TalentDetailRepo` | +{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings! |
| Back To Basics | `TalentRepo` | +{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings! |
| CALM BASICS | `TalentTreeRepo` | Gives { Star Talent Points. Star Talents are found later in the game |
| Cryosnake | `BreedingPetRepo` | +{ Star Talent Pts |
| Earlier Education | `TalentDetailRepo` | +{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya? |
| Earlier Education | `TalentRepo` | +{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya? |
| Evolving Talent | `VaultUpgradeRepo` | +{ Talent Points for Warrior, Archer, and Mage! |
| Exiled Throne | `SpelunkingTunnelRepo` | 1.50x chance for Marble Drops on Royal Guardians, and +50 Royal Guardian Talent PTS! |
| FAST BOI TALENT | `AlchemyBubbleRepo` | +{ Talent Points for EACH tab, but just for Archers! Oh, and also for the SECRET class... NOTE: Doesn't affect Master Class |
| Falloween Pumpkin Card | `CardRepo` | +{ Star Talent Pts (Passive) |
| Falloween Pumpkin Card | `SpecificItemRepo` | +{ Star Talent Pts (Passive) |
| Flurbo | `DungeonPassiveRepo` | Talent Pts |
| Flying Worm | `CompanionRepo` | {30 Talent Points for all classes |
| Frost Flake | `BreedingPetRepo` | +{ Tab 3 Talent Pts |
| Gilded Efaunt Card | `CardRepo` | +{ Star Talent Pts (Passive) |
| Gilded Efaunt Card | `SpecificItemRepo` | +{ Star Talent Pts (Passive) |
| HUNTER | `TalentTreeRepo` | +{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents? |
| JOURNEYMAN | `TalentTreeRepo` | Gives { Star Talent Points. |
| Jman Was Better | `TalentDetailRepo` | +{ Talent Points for the 'Journeyman' tab. Maestro not worth the wait, eh? |
| Jman Was Better | `TalentRepo` | +{ Talent Points for the 'Journeyman' tab. Maestro not worth the wait, eh? |
| Legend Scroll | `EventShopUpgradeRepo` | Get +2 more Legend Talent PTS for World 7 |
| Live Squid | `SushiRepo` | +{ Legend Talent Point. Sponsored by Whallamus. |
| Lunarheim | `SpelunkingTunnelRepo` | +30 Max LV for Cooking Meals! @ +1 Super Talent PTS! @ +2 Gallery Slots! |
| MAESTRO | `TalentTreeRepo` | +{ Talent Points for the 'Journeyman' tab. Maestro not worth the wait, eh? |
| Mafioso | `BreedingPetRepo` | +{ Tab 2 Talent Pts |
| Mimic | `BreedingPetRepo` | +{ Tab 1 Talent Pts |
| Misc Stamp | `StampDescriptionRepo` | +{ Talent Points for Tab 1 |
| My Talent is Best Talent | `CompassUpgradeRepo` | +{ Talent PTS for the Wind Walker class only |
| My Talents, and Mine Alone | `TesseractUpgradeRepo` | +{ Talent PTS for the Arcane Cultist class only |
| Natural Talent | `VaultUpgradeRepo` | +{ Talent Points. Go spend them! |
| Obsidian | `SailingArtifactRepo` | +1 Legend Talent PTS to spend at Whallamus in World 7! |
| Ok fine, Talents for Thee too | `GrimoireUpgradeRepo` | +{ Talent PTS for all other Master Classes |
| Previous Points | `TalentDetailRepo` | +{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents? |
| Previous Points | `TalentRepo` | +{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents? |
| RAGE BASICS | `TalentTreeRepo` | Gives { Star Talent Points. Star Talents are found later in the game |
| RAMIFICOCTION | `AlchemyBubbleRepo` | +{ Talent Points for Tab 1. Shout out to that 1 person who'll make it this far without knowing what talents are, you're my hero! |
| Royal Hardhat | `SpelunkingUpgradeRepo` | +{ Talent PTS for your Royal Guardians! |
| Royal Talent Points I | `ArmoryUpgradeRepo` | +{ Talent PTS for the Royal Guardian class. |
| Royal Talent Points II | `ArmoryUpgradeRepo` | +{ Talent PTS for the Royal Guardian class. |
| Royal Talent Points III | `ArmoryUpgradeRepo` | +{ Talent PTS for the Royal Guardian class. |
| Royal Talent Points IV | `ArmoryUpgradeRepo` | +{ Talent PTS for the Royal Guardian class. |
| SAVVY BASICS | `TalentTreeRepo` | Gives { Star Talent Points. Star Talents are found later in the game |
| SHAMAN | `TalentTreeRepo` | +{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya? |
| SIPPY SOUL | `AlchemyBubbleRepo` | +{ Talent Points for Tab 2. |
| SMART BOI TALENT | `AlchemyBubbleRepo` | Sorry, mages don't get anything... Ok fine, you can have +{ Talent Points for each tab. NOTE: Doesn't affect Master Class |
| SQUIRE | `TalentTreeRepo` | +{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings! |
| Snelbie | `BreedingPetRepo` | +{ Tab 4 Talent Pts |
| Soda Can Card | `CardRepo` | +{ Star Talent Pts (Passive) |
| Soda Can Card | `SpecificItemRepo` | +{ Star Talent Pts (Passive) |
| Special Talent | `VaultUpgradeRepo` | +{ Star Talent Points |
| Special Talent 1 | `TalentTreeRepo` | Gives { Special Talent Points. |
| Star Dazzle | `GuildBonusRepo` | +{ Star Talent Points |
| Star Player | `TalentDetailRepo` | Gives { Star Talent Points. Star Talents are found later in the game |
| Star Player | `TalentRepo` | Gives { Star Talent Points. Star Talents are found later in the game |
| Star Scraper | `BribeRepo` | Get +33 Star Talent points, right now, for all characters, no questions asked. |
| Stonks! | `TalentDetailRepo` | Gives { Special Talent Points. |
| Stonks! | `TalentRepo` | Gives { Special Talent Points. |
| Stunning Talent | `VaultUpgradeRepo` | +{ Talent Points for your Subclass. Talk to |
| Super Duper Talents | `LegendTalentRepo` | Super Talent PTS give +{ more LVs to talents than they normally do |
| Super Talent Points | `LegendTalentRepo` | You get +1 Super Talent Point at Class LV 500, LV 600, LV 700 and so on. Spend these on Talents to give them +$ LV! |
| Supernova Player | `TalentDetailRepo` | Gives { Star Talent Points. |
| Supernova Player | `TalentRepo` | Gives { Star Talent Points. |
| TALENT POINT | `AlchemyBubbleRepo` | Gives a redeemable talent point for the 2nd Talent Tab. Applies to all characters. Also, this item's cost will never reset, never ever ever! |
| TALENTED | `OrbletMarketUpgradeRepo` | +{ Talent Points for Royal Guardians |
| TWO STARZ | `AlchemySigilRepo` | Gives +{ Star Talent points to spend as you wish |
| Talent I Stamp | `SpecificItemRepo` | +{ Talent Points for Tab 1 |
| Talent II Stamp | `SpecificItemRepo` | +{ Talent Points for Tab 2 |
| Talent III Stamp | `SpecificItemRepo` | +{ Talent Points for Tab 3 |
| Talent IV Stamp | `SpecificItemRepo` | +{ Talent Points for Tab 4 |
| Talent S Stamp | `SpecificItemRepo` | +{ Talent Points for Star Tab |
| Talent V Stamp | `SpecificItemRepo` | +{ Talent Points for Tab 5 |
| Talented Masters | `CompassUpgradeRepo` | +{ Talent PTS for all other Master Classes |
| Talented Reinvestor | `TalentDetailRepo` | Gives { extra Talent Point in the 'Calm Basics' Talent Tab |
| Talented Reinvestor | `TalentRepo` | Gives { extra Talent Point in the 'Calm Basics' Talent Tab |
| Talents for Me, not for Thee | `GrimoireUpgradeRepo` | +{ Talent PTS for the Death Bringer class only |
| The Fuzzy Dice | `StarSignRepo` | +3 Talent Points |
| VOIDWALKER | `TalentTreeRepo` | Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills. |
| Void Trial Rerun | `TalentDetailRepo` | Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills. |
| Void Trial Rerun | `TalentRepo` | Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills. |
| WIZARD | `GameClassRepo` | +{ STAR TAB TALENT POINTS |
| WIZARD | `TalentTreeRepo` | +{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya? |
| Whallamus | `CompanionRepo` | 10x Class EXP and {10 Legend Talent PTS |

### Drop Rate

*Economy.* the only key in three of the five vocabularies at once -- bubbles, stamps and post office boxes. The game's own keys for it: `droprate`, `droprarity`.

| Name | Category | Description |
| --- | --- | --- |
| 10 | `CardBonusRepo` | +{% Total Drop Rate |
| 101 | `CardBonusRepo` | +{% Drop Rate Multi |
| 11 | `EmperorBonusRepo` | +{% Drop Rate |
| 15 | `HoleMeasurementRepo` | +{% DROP RATE |
| 2 | `EtcBonusRepo` | % DROP RATE |
| 2 | `TomeBonusRepo` | +{% Drop Rate |
| 27 | `BallotBonusRepo` | Increases Drop Rate for all your characters by +{% |
| 2:6 | `MonumentRewardRepo` | +{% Player Drop Rate |
| 3rd Anniversary Ice Cream Topper | `SpecificItemRepo` | 3% Drop Rate |
| 3rd Anniversary IdleOn Nametag | `SpecificItemRepo` | 3% Drop Rate |
| 3rd Anniversary IdleOn Nametag | `SpecificItemRepo` | 3% Drop Rate |
| 4 | `OrionBonusRepo` | +{% Drop Rate |
| 5th Anniversary IdleOn Nametag | `SpecificItemRepo` | 5% Drop Rate Multi |
| 5th Anniversary IdleOn Nametag | `SpecificItemRepo` | 5% Drop Rate Multi |
| 6 | `CardSetBonusRepo` | {% Drop Rate |
| 6 | `ClamworksUpgradeRepo` | Boosts the drop rate of pearls by }x |
| 69 | `EquinoxChallengeRepo` | 1.05x Drop Rate multi |
| 74 | `CardBonusRepo` | +{% Dungeon Drop Rate |
| 91 | `EtcBonusRepo` | % DROP RATE MULTI |
| 99 | `EtcBonusRepo` | % BONUS DROP RATE |
| ANEARFUL | `AlchemyBubbleRepo` | +{% Card drop rate. Even works offline, just like it always has! What do you mean this used to say something different...? |
| ARCHER | `TalentTreeRepo` | Monster drop rate increased by {% |
| Aethermoon Nametag | `SpecificItemRepo` | 10% Drop Rate |
| Aethermoon Nametag | `SpecificItemRepo` | 10% Drop Rate |
| Ancient Golem Card | `CardRepo` | +{% Total Drop Rate (Passive) |
| Ancient Golem Card | `SpecificItemRepo` | +{% Total Drop Rate (Passive) |
| Ancientfish Card | `CardRepo` | +{% Drop Rate Multi |
| Ancientfish Card | `SpecificItemRepo` | +{% Drop Rate Multi |
| Angelite | `DungeonItemRepo` | If you die, use up this item and revive instantly without losing 2 RNG items. Also +{% drop Rate. |
| Angler of the Iliunne | `SpecificItemRepo` | 10% Drop Rate |
| Annihilator of the Yggdrasil | `SpecificItemRepo` | 10% Drop Rate |
| Archlord Of The Pirates | `TalentDetailRepo` | +{% EXP and Drop Rate per POW 10 kills of Plunderous Mobs. Applies to all characters! |
| Archlord Of The Pirates | `TalentRepo` | +{% EXP and Drop Rate per POW 10 kills of Plunderous Mobs. Applies to all characters! |
| Balling Nametag | `SpecificItemRepo` | 40% Drop Rate |
| Balling Nametag | `SpecificItemRepo` | 40% Drop Rate |
| Bamboo Hat | `SpecificItemRepo` | 1% Drop Rate Multi |
| Bandit Bob Mask | `SpecificItemRepo` | 2% Drop Rate |
| Bonus 27 | `ArcadeBonusRepo` | +{% Drop Rate |
| Bonus 71 | `ArcadeBonusRepo` | +{% Marble Drop Rate |
| Bop Box Card | `CardRepo` | +{% Total Drop Rate |
| Bop Box Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Boss Battle Spillover | `TalentDetailRepo` | +{% Drop Rate for each difficulty of weekly boss battle defeated this week. |
| Boss Battle Spillover | `TalentRepo` | +{% Drop Rate for each difficulty of weekly boss battle defeated this week. |
| Bronze Obol of Pop | `SpecificItemRepo` | 2% Drop Rate |
| Bronzehead | `MineheadOpponentRepo` | }x Total Damage and }x Drop Rate! @ (NOTE:All Bonuses earned from beating Opponents affect the rest of the game) |
| C2 Card Spotter | `GuildBonusRepo` | +{% Card Drop Rate |
| Card Retirement | `VaultUpgradeRepo` | Cards that give Card Drop Rate bonuses become |
| Card Stamp | `SpecificItemRepo` | +{% Card Drop Rate. Go get them cards boy-o! |
| Carrotman Mask | `SpecificItemRepo` | 1% Drop Rate Multi |
| Chains of the Gilded Vaultguard | `SpecificItemRepo` | 40% Drop Rate Multi |
| Chaotic Amarok Pendant | `SpecificItemRepo` | 5% Drop Rate |
| Choccie | `BreedingPetRepo` | +{% Drop Rate |
| Clammie | `CompanionRepo` | {100% Class EXP and Drop Rate |
| Clover Shrine | `ConstructionShrineRepo` | Boosts Drop Rate of players on this map by +{%. @ AFK Time to next Lv: @ } |
| Cobalt Robe | `SpecificItemRepo` | 60% Drop Rate |
| Combat Stamp | `StampDescriptionRepo` | +{% Drop Rate |
| Combat Stamp:19 | `StampBonusIndexRepo` | DropRate |
| Containment of the Zrgyios | `SpecificItemRepo` | 10% Drop Rate |
| Coralcave Guardian Card | `CardRepo` | +{% Drop Rate Multi |
| Coralcave Guardian Card | `SpecificItemRepo` | +{% Drop Rate Multi |
| Corsair Uniform | `SpecificItemRepo` | 50% Bonus Drop Rate |
| Cotton Candy | `SneakingItemRepo` | }x Drop Rate |
| Crown of the Gods | `SpecificItemRepo` | 15% Drop Rate |
| Crystal Carrot Card | `CardRepo` | +{% Total Drop Rate |
| Crystal Carrot Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Crystal Custard | `CompanionRepo` | {100% Drop Rate and Class Exp |
| Crystal Glunko | `CompanionRepo` | 1.50x Damage, 1.40x Class EXP, 1.30x Drop Rate, and 1.20x extra Kills |
| Crystal Glunko Card | `CardRepo` | +{% Total Drop Rate (Passive) |
| Crystal Glunko Card | `SpecificItemRepo` | +{% Total Drop Rate (Passive) |
| Crystal Skull of Esquire Vnoze | `SpecificItemRepo` | 10% Drop Rate |
| Curse Of Mr Looty Booty | `TalentDetailRepo` | +{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared? |
| Curse Of Mr Looty Booty | `TalentRepo` | +{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared? |
| DIVINE KNIGHT | `TalentTreeRepo` | +1% active EXP and Drop Rate per mob kill shown above Orb. Orb lasts for { sec |
| DROPPIN LOADS | `AlchemyBubbleRepo` | +{% Drop Rate. Thanks to this upgrade, you can get even MORE angry when you keep not getting that rare item you're grinding for! |
| Deadbones Nametag | `SpecificItemRepo` | 25% Drop Rate Multi |
| Deadbones Nametag | `SpecificItemRepo` | 25% Drop Rate Multi |
| Dementia Obol of Infinisixes | `SpecificItemRepo` | 15% Drop Rate |
| Dementia Obol of Pop Pop Pop Pop | `SpecificItemRepo` | 9% Drop Rate |
| Destroyer of the Mollo Gomme | `SpecificItemRepo` | 10% Drop Rate |
| Devious Slippers of the Divine | `SpecificItemRepo` | 15% Drop Rate |
| Divine Design | `ResearchGridBonusRepo` | <. Also, +{% Drop Rate. |
| Domeo Magmus Card | `CardRepo` | +{% Total Drop Rate (Passive) |
| Domeo Magmus Card | `SpecificItemRepo` | +{% Total Drop Rate (Passive) |
| Doublestring Godshooter | `SpecificItemRepo` | 20% Drop Rate |
| Drip of the Gods | `SpecificItemRepo` | 30% Drop Rate |
| Drop Rate Crossfire | `TesseractUpgradeRepo` | {% of your Drop Rate affects Prisma Bubble drop chance |
| Droplier | `CoveUpgradeRepo` | Mulitply Drop Rate here in this Cove by }x |
| Droplier+ | `CoveUpgradeRepo` | Mulitply Drop Rate here in this Cove by }x |
| Drops for Days | `VaultUpgradeRepo` | +{% Drop Rate, also known by the |
| Druipi Major | `StarSignRepo` | +12% Drop Rate |
| Dungeon | `DungeonPassiveRepo` | Drop Rarity |
| EFAUNT_SET | `EquipmentSetRepo` | +{% Drop Rate |
| Efaunt Helmet | `SpecificItemRepo` | 5% Drop Rate |
| Emperor Card | `CardRepo` | +{% Total Drop Rate |
| Emperor Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Emperor Geta | `SpecificItemRepo` | 40% Drop Rate |
| Emperor Kabuto | `SpecificItemRepo` | 25% Drop Rate |
| Emperor Sokutai Ho | `SpecificItemRepo` | 40% Drop Rate |
| Emperor Zubon | `SpecificItemRepo` | 35% Drop Rate |
| Event | `CardSetRepo` | {% Drop Rate |
| Evergreen Robe | `SpecificItemRepo` | 75% Drop Rate |
| Fanned Blossomage | `SpecificItemRepo` | 2% Drop Rate Multi |
| Faux Jewels | `EquinoxUpgradeRepo` | {5% Drop Rate. This is additive, so it's great but not THAT great. DR is DR though right? @   @ Total Bonus: {}% Drop |
| Five Aces in the Deck | `BribeRepo` | Card drop rate boosted by 1.20x for all areas of the game. |
| Giftmas Blobulyte Card | `CardRepo` | +{% Total Drop Rate |
| Giftmas Blobulyte Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Gilded Emperor Wings | `SpecificItemRepo` | 10% Drop Rate |
| Glimbo Insider Trading Secrets | `ResearchGridBonusRepo` | +{% Drop Rate TRUE Multi per 100 Glimbo Trades! @ Total Bonus:^x DR |
| Gloomie Lootie | `HoleBuildingRepo` | +5% Drop Rate for each Colony of Gloomie Mushrooms defeated! Drop rate here as in like, the one for stuff outside of the Caverns. @ Total Bonus: +{% |
| Gold Charm | `GuildBonusRepo` | +{% Total Drop Rate |
| Goldberry | `SpecificItemRepo` | 10% Drop Rate |
| Golden Cake | `SpecificItemRepo` | Increases Drop Rate by [%. |
| Golden Hardhat | `SpelunkingUpgradeRepo` | +{% Drop Rate. For all characters, all the time, except for the past. Only works starting now! |
| Golden Obol of Poppity Pop | `SpecificItemRepo` | 4% Drop Rate |
| Golden Obol of Triple Sixes | `SpecificItemRepo` | 7% Drop Rate |
| Golden Sixes Stamp | `SpecificItemRepo` | +{% Drop Rate |
| Graded Rate | `TalentDetailRepo` | +{% Drop Rate per Resource Grade across all worlds. |
| Graded Rate | `TalentRepo` | +{% Drop Rate per Resource Grade across all worlds. |
| Greatest Drop Party Ever | `LegendTalentRepo` | +{% Drop Rate for all players! @ This bonus is additive, not a multiplier. |
| Green Beanie | `SpecificItemRepo` | 3% Drop Rate |
| Grounded Processor | `LabChipRepo` | +{% Drop Rate if total is less than 5.00x |
| Grumpy Obol of the Grandfrogger | `SpecificItemRepo` | 1% Drop Rate |
| Hyper Obol of Lucky Rolls | `SpecificItemRepo` | 4% Drop Rate |
| Hyper Obol of Rare Drops | `SpecificItemRepo` | 10% Drop Rate |
| IdleOn 4th Anniversary Card | `CardRepo` | +{% Drop Rate (Passive) |
| IdleOn 4th Anniversary Card | `SpecificItemRepo` | +{% Drop Rate (Passive) |
| Imperial Ogre | `CompanionRepo` | {20% Marble and Parchment drop rate for Royal Guardians |
| JOURNEYMAN | `TalentTreeRepo` | +{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared? |
| King Doot Card | `CardRepo` | +{% Total Drop Rate |
| King Doot Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Leprechaun Hat | `SpecificItemRepo` | 2% Drop Rate |
| Liars Craps | `DungeonItemRepo` | +{% drop rate, -{% Max HP. |
| Luckier Lad | `SpecificItemRepo` | 50% Drop Rate |
| Luckier Lad | `SpecificItemRepo` | 50% Drop Rate |
| Luckiest Lad | `SpecificItemRepo` | 777% Drop Rate |
| Luckulyte Card | `CardRepo` | +{% Drop Rate (Passive) |
| Luckulyte Card | `SpecificItemRepo` | +{% Drop Rate (Passive) |
| Lucky Lad | `SpecificItemRepo` | 7% Drop Rate |
| Lucky Lad | `SpecificItemRepo` | 7% Drop Rate |
| Lucky Slug | `CompanionRepo` | {15% Drop Rate |
| Magma Obol of Big Time Domeo | `SpecificItemRepo` | 14% Drop Rate |
| Magni Pufferfin Card | `CardRepo` | +{% Drop Rate Multi |
| Magni Pufferfin Card | `SpecificItemRepo` | +{% Drop Rate Multi |
| Magnifique Godcaster | `SpecificItemRepo` | 20% Drop Rate |
| Mallay | `CompanionRepo` | 1.30x Drop Rate |
| Mama Troll | `CompanionRepo` | {100% Drop Rate and 1.50x Drop Rate Multi |
| Mantaray Card | `CardRepo` | +{% Drop Rate Multi |
| Mantaray Card | `SpecificItemRepo` | +{% Drop Rate Multi |
| Massive Godbreaker | `SpecificItemRepo` | 20% Drop Rate |
| Midas Minded | `WorshipPrayerRepo` | +{% Drop Rate |
| Mimic Card | `CardRepo` | +{% Total Drop Rate |
| Mimic Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Minichief Spirit Card | `CardRepo` | +{% Total Drop Rate |
| Minichief Spirit Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Misc Stamp | `StampDescriptionRepo` | +{% Card Drop Rate. Go get them cards boy-o! |
| Mister Brightside Card | `CardRepo` | +{% Total Drop Rate |
| Mister Brightside Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Mittens of the Gods | `SpecificItemRepo` | 40% Drop Rate |
| Molten Cloak | `SpecificItemRepo` | 30% Drop Rate |
| Mr Blueberry Card | `CardRepo` | +{% Total Drop Rate |
| Mr Blueberry Card | `SpecificItemRepo` | +{% Total Drop Rate |
| Nine Dart Finish | `SpecificItemRepo` | 9% Drop Rate Multi |
| Nine Dart Finish | `SpecificItemRepo` | 9% Drop Rate Multi |
| Nine Dart Finish | `SpecificItemRepo` | 777% Drop Rate |
| Non Predatory Loot Box | `PostOfficeBoxUpgradeRepo` | % Drop Rate |
| One of the Divine | `SpecificItemRepo` | 42% Drop Rate |
| One of the Divine | `SpecificItemRepo` | 42% Drop Rate |
| Orb Of Remembrance | `TalentDetailRepo` | +1% active EXP and Drop Rate per mob kill shown above Orb. Orb lasts for { sec |
| Orb Of Remembrance | `TalentRepo` | +1% active EXP and Drop Rate per mob kill shown above Orb. Orb lasts for { sec |
| PARCHMORE | `OrbletMarketUpgradeRepo` | +{% Parchment of Enchantment Drop Rate from Verminous Rats |
| POMMELION SEED | `ExoticMarketUpgradeRepo` | +{% Drop Rate @ (Not Farming Related) |
| Parasite | `SpecificItemRepo` | 3% Drop Rate |
| Parchment Surplus | `ArmoryUpgradeRepo` | Boosts the drop rate of Parchments of Enchantment by +{% |
| Pardoned Turkey | `SpecificItemRepo` | 2% Drop Rate |
| Pirate Booty | `StarSignRepo` | +5% Drop Rate |
| Platinum Obol of Poppity Poppy | `SpecificItemRepo` | 6% Drop Rate |
| Platinum Obol of Yahtzee Sixes | `SpecificItemRepo` | 10% Drop Rate |
| Polkadot Beanie | `SpecificItemRepo` | 1% Drop Rate |
| Pot of Gold Nametag | `SpecificItemRepo` | 30% Drop Rate Multi |
| Pot of Gold Nametag | `SpecificItemRepo` | 30% Drop Rate Multi |
| Quenchie | `CompanionRepo` | +15% Drop Rate |
| ROYAL GUARDIAN | `GameClassRepo` | +{% DROP RATE MULTIPLIER |
| ROYAL GUARDIAN | `TalentTreeRepo` | +{% Drop Rate per Resource Grade across all worlds. |
| Rabbit Paw | `DungeonItemRepo` | Increases your Drop Rate by +{% |
| Relic Chain | `DungeonKeychainBonusRepo` | % Drop Rate |
| Relic Chain | `SpecificItemRepo` | +[3, 5, 8] % Drop Rate |
| Reliquarium Nametag | `SpecificItemRepo` | 20% Drop Rate Multi |
| Reliquarium Nametag | `SpecificItemRepo` | 20% Drop Rate Multi |
| Robbinghood | `TalentDetailRepo` | Monster drop rate increased by {% |
| Robbinghood | `TalentRepo` | Monster drop rate increased by {% |
| Robe of the Gods | `SpecificItemRepo` | 30% Drop Rate |
| SHIPINABOTTLE | `AlchemyBubbleRepo` | +{% Drop Rate MULTIPLIER! It's golden and pirate themed, of course it gives DR! |
| SIEGE BREAKER | `TalentTreeRepo` | +{% EXP and Drop Rate per POW 10 kills of Plunderous Mobs. Applies to all characters! |
| Sanctum of LOOT | `HoleBuildingRepo` | +20% Drop Rate for each Sanctum of Ancient Golems you've cleared! @ Total Bonus: +{% |
| Santa Snake | `CompanionRepo` | {25% Class EXP, {25% Drop Rate, 1.01x Class EXP, and 1.01x Drop Rate |
| Science Highlighter | `JadeEmporiumUpgradeRepo` | Adds a new bonus type to your crop scientist! Specifically '+1% Drop Rate' per Crop after 100! So having 105 crops would only give +5% |
| Seal Team Skipper Hat | `SpecificItemRepo` | 100% Drop Rate |
| Seed of Loot | `FarmingLandRankUpgradeRepo` | Increases the Drop Rate of all characters by +{% |
| Siege Captain Cap | `SpecificItemRepo` | 10% Drop Rate |
| Silver Obol of Double Sixes | `SpecificItemRepo` | 5% Drop Rate |
| Silver Obol of Pop Pop | `SpecificItemRepo` | 3% Drop Rate |
| Singed Tome | `EventShopUpgradeRepo` | Adds a new Drop Rate Multi bonus to the Tome in World 4 |
| Skull of Major Droprate | `GrimoireUpgradeRepo` | +{% Drop Rate bonus for all characters, always! |
| Skulled Helmet of the Divine | `SpecificItemRepo` | 10% Drop Rate |
| Slime | `BreedingPetRepo` | +{% Drop Rate |
| Slop Drop | `CoveUpgradeRepo` | Boost Drop Rate here in The Cove by {% |
| Slop Drop+ | `CoveUpgradeRepo` | Boost Drop Rate here by +{% |
| Slop Drop++ | `CoveUpgradeRepo` | Boost Drop Rate here in Cavern 18 by {% |
| Snakenhotep Card | `CardRepo` | +{% Dungeon Drop Rate |
| Snakenhotep Card | `SpecificItemRepo` | +{% Dungeon Drop Rate |
| Special Talent 4 | `TalentTreeRepo` | +{% Drop Rate for each difficulty of weekly boss battle defeated this week. |
| Starry Hairpins | `SpecificItemRepo` | 1% Drop Rate |
| Straw Hat | `SpecificItemRepo` | 5% Drop Rate |
| Strawbiggy | `SpecificItemRepo` | 4% Drop Rate |
| Strung Steamy | `SpecificItemRepo` | 3% Drop Rate |
| Sweet Chocolate Nametag | `SpecificItemRepo` | 10% Drop Rate |
| Sweet Chocolate Nametag | `SpecificItemRepo` | 10% Drop Rate |
| TROVE | `AlchemySigilRepo` | Boosts drop rate by +{% |
| Tatters of the Gods | `SpecificItemRepo` | 25% Drop Rate |
| The Luck Factor | `CompassUpgradeRepo` | Boosts the drop chance of ALL Tempest items, including medallions, by {% of your normal Drop Rate. @ Total Bonus: +$% Tempest Drop Rate |
| Tome Apprentice Nametag | `SpecificItemRepo` | 5% Drop Rate |
| Tome Apprentice Nametag | `SpecificItemRepo` | 5% Drop Rate |
| Tome Legend Nametag | `SpecificItemRepo` | 20% Drop Rate Multi |
| Tome Legend Nametag | `SpecificItemRepo` | 20% Drop Rate Multi |
| Treasure Nametag | `SpecificItemRepo` | 25% Drop Rate |
| Treasure Nametag | `SpecificItemRepo` | 25% Drop Rate |
| Ultra Unboxer | `SpecificItemRepo` | 3% Drop Rate |
| Ultra Unboxer | `SpecificItemRepo` | 3% Drop Rate |
| Unagi Nigiri | `SushiRepo` | }x Drop Rate |
| Vigilant Obol of Ice Guard | `SpecificItemRepo` | 8% Drop Rate |
| Wrangler of the Qoxzul | `SpecificItemRepo` | 10% Drop Rate |
| Xylobone | `BreedingPetRepo` | +{% Drop Rate |

### Card Drop Chance

*Economy.* shared by bubbles and stamps, and the wording never varies. The game's own keys for it: `carddrop`.

| Name | Category | Description |
| --- | --- | --- |
| 12 | `CardBonusRepo` | +{% Card Drop Chance |
| 26 | `EtcBonusRepo` | % CARD DROP CHANCE |
| 8 Ball Chain | `DungeonKeychainBonusRepo` | % Card Drop Chance |
| 8 Ball Chain | `SpecificItemRepo` | +[3, 6, 10] % Card Drop Chance |
| ANEARFUL | `AlchemyBubbleRepo` | +{% Card drop rate. Even works offline, just like it always has! What do you mean this used to say something different...? |
| Bronze Obol of Cards | `SpecificItemRepo` | 1% Card Drop Chance |
| C2 Card Spotter | `GuildBonusRepo` | +{% Card Drop Rate |
| CARD CHAMP | `AlchemyBubbleRepo` | +{% Card Drop Chance for all card types, even Party Dungeon cards! |
| Card Retirement | `VaultUpgradeRepo` | Cards that give Card Drop Rate bonuses become |
| Card Stamp | `SpecificItemRepo` | +{% Card Drop Rate. Go get them cards boy-o! |
| Cardiovascular! | `TalentDetailRepo` | +{% additional card drop chance. It's multiplicative, so it always helps! |
| Cardiovascular! | `TalentRepo` | +{% additional card drop chance. It's multiplicative, so it always helps! |
| Cards Galore | `TalentDetailRepo` | +{% Card Drop Chance. As with all card drop bonuses, this affects AFK too. |
| Cards Galore | `TalentRepo` | +{% Card Drop Chance. As with all card drop bonuses, this affects AFK too. |
| Dementia Obol of Cards | `SpecificItemRepo` | 10% Card Drop Chance |
| Egggulyte Card | `CardRepo` | +{% Card Drop Chance |
| Egggulyte Card | `SpecificItemRepo` | +{% Card Drop Chance |
| Five Aces in the Deck | `BribeRepo` | Card drop rate boosted by 1.20x for all areas of the game. |
| Gigafrog Card | `CardRepo` | +{% Card Drop Chance |
| Gigafrog Card | `SpecificItemRepo` | +{% Card Drop Chance |
| Golden Obol of Cards | `SpecificItemRepo` | 5% Card Drop Chance |
| JOURNEYMAN | `TalentTreeRepo` | +{% Card Drop Chance. As with all card drop bonuses, this affects AFK too. |
| Misc Stamp | `StampDescriptionRepo` | +{% Card Drop Rate. Go get them cards boy-o! |
| Misc Stamp:5 | `StampBonusIndexRepo` | CardDrop |
| Platinum Obol of Cards | `SpecificItemRepo` | 7% Card Drop Chance |
| Pokaminni | `StarSignRepo` | +15% Card Drop |
| Silver Obol of Cards | `SpecificItemRepo` | 3% Card Drop Chance |
| Sir Stache Card | `CardRepo` | +{% Card Drop Chance |
| Sir Stache Card | `SpecificItemRepo` | +{% Card Drop Chance |
| Snelbie Card | `CardRepo` | +{% Card Drop Chance |
| Snelbie Card | `SpecificItemRepo` | +{% Card Drop Chance |
| Special Talent 2 | `TalentTreeRepo` | +{% additional card drop chance. It's multiplicative, so it always helps! |

### Coins from Monsters

*Economy.* the meals key `Cash` on `+{% Cash from Monsters`; the talents and artifacts say coins for the same thing, which is why both words are phrases. The game's own keys for it: `cash`, `monstercash`, `money`.

| Name | Category | Description |
| --- | --- | --- |
| 11 | `CardBonusRepo` | +{% Money from Monsters |
| 14 | `BreedingArenaBonusRepo` | 2X MONSTER CASH |
| 2:% CASH FROM MOBS | `DungeonEnhancementRepo` | % CASH FROM MOBS |
| 40 | `EtcBonusRepo` | % CASH FROM MOBS |
| 5 | `BreedingArenaBonusRepo` | 1.5X MONSTER CASH |
| 6 | `BellBonusRepo` | +{% COINS FROM FOUNTAIN |
| 7 | `GambitBonusRepo` | } Coins from monsters 梦 |
| 90 | `CardBonusRepo` | +{% Money from mobs (Passive) |
| Aji Sashimi | `SushiRepo` | }x extra coins dropped by monsters |
| Baba Yaga Card | `CardRepo` | +{% Money from Monsters |
| Baba Yaga Card | `SpecificItemRepo` | +{% Money from Monsters |
| Balloonfish | `CompanionRepo` | 4x Coins from monsters, and 4x Masterclass drops |
| Bandit Bob Card | `CardRepo` | +{% Money from Monsters |
| Bandit Bob Card | `SpecificItemRepo` | +{% Money from Monsters |
| Bonus 10 | `ArcadeBonusRepo` | +{% Cash from Mobs |
| Bonus 11 | `ArcadeBonusRepo` | +{% Cash from Mobs |
| Bored to Death | `VaultUpgradeRepo` | +{% Coins from Monsters per POW 10 Bean Kills. |
| Bubble Money | `VaultUpgradeRepo` | +{% Coins from Mobs for each time you upgrade |
| Bunt Cake | `CookingMealRepo` | +{% Cash from Monsters |
| Coin Toss | `TalentDetailRepo` | Throws a coin which deals {% Dmg. Damage also increases the more money you have |
| Coin Toss | `TalentRepo` | Throws a coin which deals {% Dmg. Damage also increases the more money you have |
| Cool Bird | `CompanionRepo` | 4x Coins from Mobs |
| DIETER DRINK | `AlchemyBubbleRepo` | Monsters drop +{% more money. |
| DOLLAR OF AGILITY | `AlchemyBubbleRepo` | +{% Cash from Monsters for every 250 AGI. The extra agility allows the dollars to stretch in size and increase in value! |
| Dilapidated Slush Card | `CardRepo` | +{% Money from Monsters |
| Dilapidated Slush Card | `SpecificItemRepo` | +{% Money from Monsters |
| Dirty Money | `VaultUpgradeRepo` | +{% Coins from Monsters per POW 10 Poop Kills |
| Dustwalker | `TalentDetailRepo` | +{% Coins dropped by mobs for every POW 10 dust ever collected, for all characters! |
| Dustwalker | `TalentRepo` | +{% Coins dropped by mobs for every POW 10 dust ever collected, for all characters! |
| Equinox Broadbass | `CompanionRepo` | 1.50x Coins from monsters |
| Flurbo | `DungeonPassiveRepo` | Monster Cash |
| Fungi Finger Pocketer | `LabBonusRepo` | +2% extra cash from monsters for every 1 million Green Mushroom kills your account has, which can be viewed at Death Note. @ - @ Total Bonus: {% |
| GOLD_SET | `EquipmentSetRepo` | }x Coins Dropped by Monsters |
| Glimbo Linguistics | `ResearchGridBonusRepo` | You can now speak to Glimbo, and make trades with him! Also boosts coins dropped by monsters by }x! |
| Golden Bread | `SpecificItemRepo` | Boosts coins dropped by mobs by [%. |
| Government Subsidy | `EventShopUpgradeRepo` | Get 1.60x more coins from defeating monsters! |
| Gumball Necklace | `SneakingItemRepo` | }x Money from Monsters |
| Jawbreaker | `WorshipPrayerRepo` | +{% Coins from Monsters |
| MAESTRO | `TalentTreeRepo` | Throws a coin which deals {% Dmg. Damage also increases the more money you have |
| Maneki Kat | `SailingArtifactRepo` | +{% coins from all monsters per class level of your highest leveled character. Total Bonus: +}% coins |
| Meaning of Giftmas Card | `CardRepo` | +{% Money from Monsters |
| Meaning of Giftmas Card | `SpecificItemRepo` | +{% Money from Monsters |
| Molti Card | `CardRepo` | +{% Money from mobs (Passive) |
| Molti Card | `SpecificItemRepo` | +{% Money from mobs (Passive) |
| Monster Tax | `VaultUpgradeRepo` | +{% Coins dropped by Monsters. |
| NICKEL OF WISDOM | `AlchemyBubbleRepo` | +{% Cash from Monsters for every 250 WIS. Wisdom allows the nickel to trick others into thinking its a Dime, increasing its value! |
| Nutto Card | `CardRepo` | +{% Money from Monsters |
| Nutto Card | `SpecificItemRepo` | +{% Money from Monsters |
| PENNY OF STRENGTH | `AlchemyBubbleRepo` | +{% Cash from Monsters for every 250 STR. The pennies reflect your strength in themselves, thus making them more valuable! |
| Potluck | `CompanionRepo` | 2.5x Coins from Mobs |
| Potluck Card | `CardRepo` | +{% Money from Monsters |
| Potluck Card | `SpecificItemRepo` | +{% Money from Monsters |
| Purp Mushroom Card | `CardRepo` | +{% Money from Monsters |
| Purp Mushroom Card | `SpecificItemRepo` | +{% Money from Monsters |
| Sacrilegious Kattlekruk Card | `CardRepo` | +{% Money from Monsters |
| Sacrilegious Kattlekruk Card | `SpecificItemRepo` | +{% Money from Monsters |
| Salad | `CookingMealRepo` | +{% Cash from Monsters |
| Science Environmentally Sourced Pencil | `JadeEmporiumUpgradeRepo` | Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+15% Cash from Mobs' per crop found! |
| Spare Change | `TalentDetailRepo` | All Regular Monsters drop {% more money |
| Spare Change | `TalentRepo` | All Regular Monsters drop {% more money |
| Tax Ledger | `DungeonItemRepo` | Monsters drop +{% more Cash to spend at NPC shop. |
| Tobo Twins | `SushiRepo` | }x extra coins dropped by monsters |
| Utilitarian Capsule | `PostOfficeBoxUpgradeRepo` | % Cash from Mobs |
| WIND WALKER | `GameClassRepo` | {千 COINS FROM MOBS |
| WIND WALKER | `TalentTreeRepo` | +{% Coins dropped by mobs for every POW 10 dust ever collected, for all characters! |

### Carry Capacity

*Economy.* one stamp key, and every other statement writes the words out. The game's own keys for it: `allcarrycap`.

| Name | Category | Description |
| --- | --- | --- |
| BEGINNER | `TalentTreeRepo` | Carry Capacity for materials is increased by {% |
| Bag o Heads Stamp | `SpecificItemRepo` | +{% Carry Capacity for Fishing Items |
| Bottomless Bags | `BribeRepo` | Boosts Carry Capacity by +5% |
| Bugsack Stamp | `SpecificItemRepo` | +{% Carry Capacity for Catching Items |
| Choppin' Bag Stamp | `SpecificItemRepo` | {} Choppin Carry Cap |
| Dedotated Ram | `CompanionRepo` | Use Storage Chest from anywhere, and +30% Carry Capacity |
| Extra Bags | `TalentDetailRepo` | Carry Capacity for materials is increased by {% |
| Extra Bags | `TalentRepo` | Carry Capacity for materials is increased by {% |
| Gigafrog | `CompanionRepo` | {25% Carry Capacity for all item types |
| Lil' Mining Baggy Stamp | `SpecificItemRepo` | {} Mining Carry Cap |
| Mason Jar Stamp | `SpecificItemRepo` | +{% Carry Capacity for ALL item types! |
| Matty Bag Stamp | `SpecificItemRepo` | {} Material Carry Cap |
| Misc Stamp | `StampDescriptionRepo` | +{% Carry Capacity for ALL item types! |
| Misc Stamp:1 | `StampBonusIndexRepo` | AllCarryCap |
| Mr No Sleep | `StarSignRepo` | +30% Carry Cap |
| Pack Mule | `StarSignRepo` | +10% Carry Cap |
| Pantheon Shrine | `ConstructionShrineRepo` | Boosts Carry Capacity of players on this map by +{%. @ AFK Time to next Lv: @ } |
| Ruck Sack | `WorshipPrayerRepo` | +{% Carry Capacity |
| Rucksack | `GuildBonusRepo` | +{% Total Carry Cap |
| Skills Stamp | `StampDescriptionRepo` | +{% Carry Capacity for Fishing Items |
| Special Talent 2 | `TalentTreeRepo` | Deposits your items to storage, and destroys items on ground. PASSIVE: +{% Carry Cap |
| Telekinetic Storage | `TalentDetailRepo` | Deposits your items to storage, and destroys items on ground. PASSIVE: +{% Carry Cap |
| Telekinetic Storage | `TalentRepo` | Deposits your items to storage, and destroys items on ground. PASSIVE: +{% Carry Cap |
| The OG Skiller | `StarSignRepo` | +5% Carry Cap |
| Zerg Rushogen | `WorshipPrayerRepo` | -{% Carry Capacity |

### Meal Cooking Speed

*Cooking.* three keys for one effect -- the meals themselves write `Mcook` and `zMealFarm` on identical text. The game's own keys for it: `mcook`, `mealcook`, `zmealfarm`.

| Name | Category | Description |
| --- | --- | --- |
| Blood Marrow | `TalentDetailRepo` | +{% Multiplicative Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu |
| Blood Marrow | `TalentRepo` | +{% Multiplicative Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu |
| Burned Mello | `CookingMealRepo` | +{% Meal Cooking Spd |
| Cooked Meal Stamp | `SpecificItemRepo` | +{% Meal Cooking Speed |
| Corndog | `CookingMealRepo` | +{% Meal Cooking Speed |
| DREADNOG | `AlchemyBubbleRepo` | +{% Cooking Speed for meals. No, MEALS, not meel, dont cook him!! Stop!! STOP!!!! |
| Double Cherry | `CookingMealRepo` | +{% Meal Cooking Spd |
| Egg | `CookingMealRepo` | +{% Meal Cooking Speed |
| Kitchen Dream-mare | `VaultUpgradeRepo` | }x meal cooking speed |
| LONG ISLAND TEA | `AlchemyBubbleRepo` | +{% Meal Cooking Speed |
| MSA Mealing | `GamingSuperbitRepo` | MSA now gives +10% bonus Meal Cooking speed per 10 total Waves |
| Skills Stamp | `StampDescriptionRepo` | +{% Meal Cooking Speed |
| Skills Stamp:34 | `StampBonusIndexRepo` | MealCook |
| Soda | `CookingMealRepo` | +{% Meal Cooking Speed |
| VOIDWALKER | `TalentTreeRepo` | +{% Multiplicative Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu |

### Recipe Cooking Speed

*Cooking.* a different pot from meal cooking, keyed separately by the game and kept separate here. The game's own keys for it: `rcook`.

| Name | Category | Description |
| --- | --- | --- |
| Canopy | `CookingMealRepo` | +{% Recipe Cooking Spd |
| Pie | `CookingMealRepo` | +{% Recipe Cooking Spd |
| SPOOK PINT | `AlchemyBubbleRepo` | +{% New Recipe Cooking Speed |
| Skills Stamp | `StampDescriptionRepo` | +{% New Recipe Cooking Speed |
| Spice Stamp | `SpecificItemRepo` | +{% New Recipe Cooking Speed |

### Refinery Speed

*Construction.* the meals key the polymer tab separately; the cycle wording is the game's own for the same clock. The game's own keys for it: `polyrefspd`, `refspd`.

| Name | Category | Description |
| --- | --- | --- |
| 0 | `RiftConstructMasteryRepo` | +1% REFINERY SPD PER 10 TOT LV |
| 33 | `BallotBonusRepo` | Boosts Refinery Cycle Speed by +{% |
| Bonus 25 | `ArcadeBonusRepo` | +{% Refinery Speed |
| Bored Bean | `BreedingPetRepo` | +{% Faster Refinery Speed |
| DIVINE KNIGHT | `GameClassRepo` | +{% Refinery Speed |
| Demon Genie | `BreedingPetRepo` | +{% Faster Refinery Speed |
| Explosive Salts | `SaltLickRepo` | +{% Refinery Speed for all cycle types. In other words, cycles take less time. |
| Gilded Cyclical Tubing | `LabBonusRepo` | All refinery cycles occur 3x faster. Faster cycles means more salts! |
| Misc Stamp | `StampDescriptionRepo` | +{% Faster refinery cycles |
| More Soot More Salt | `LegendTalentRepo` | Refinery cycles are }x faster |
| PIPE GAUGE | `AlchemySigilRepo` | Increases the speed of refinery cycles by +{% |
| Polymer Refinery | `ResearchGridBonusRepo` | Unlocks a new tab in the Refinery, POLYMERIZATION! Also, +{% faster refinery cycles for ALL tabs! |
| RED MALT | `AlchemyBubbleRepo` | +{% Refinery Cycle Speed. I just want to see you squirm a bit more as you decide where to spend your precious salts hahahaha!! |
| Refinery Stamp | `SpecificItemRepo` | +{% Faster refinery cycles |
| Refinery Throttle | `TalentDetailRepo` | Automatically trigger { Refinery Cycles. Still costs materials, though. |
| Refinery Throttle | `TalentRepo` | Automatically trigger { Refinery Cycles. Still costs materials, though. |
| SQUIRE | `TalentTreeRepo` | Automatically trigger { Refinery Cycles. Still costs materials, though. |
| Tasty Treat | `CookingMealRepo` | +{% Polymer Refinery Spd |
| Whale | `BreedingPetRepo` | +{% Faster Refinery Speed |

### Printer Sample Size

*Construction.* an arcade bonus, a salt lick and a class family bonus all say sample size and nothing else does. The game's own keys for it: `sample`.

| Name | Category | Description |
| --- | --- | --- |
| 2:4 | `TaskShopUpgradeRepo` | +0.5% Printer Sample Size per purchase. |
| 60 | `EtcBonusRepo` | % SAMPLE SIZE |
| Amplestample Stamp | `SpecificItemRepo` | {}% Sample Size |
| Biggole Mole | `CompanionRepo` | 3d Printer samples grow {1%/day for 100 days |
| Bonus 5 | `ArcadeBonusRepo` | +{% Sample Size |
| Gold Relic | `SailingArtifactRepo` | All 3d printer samples grow by +2% per day for 40 days. Resets when taking a sample. Bonus shown in 3d Printer. |
| MAESTRO | `GameClassRepo` | +{% PRINTER SAMPLE SIZE |
| MAESTRO | `TalentTreeRepo` | Print { Hours of printer samples instantly. }% chance to have no cooldown! |
| Moon of Print | `CompassUpgradeRepo` | 3d Printer Samples grow by +{% every day for 100 days |
| Printer Go Brrr | `TalentDetailRepo` | Print { Hours of printer samples instantly. }% chance to have no cooldown! |
| Printer Go Brrr | `TalentRepo` | Print { Hours of printer samples instantly. }% chance to have no cooldown! |
| SAMPLE IT | `AlchemyBubbleRepo` | +{% Sample Size when taking samples for the 3d printer. Finally, your statisitcal analysis will be accurate! |
| SNOW SLURRY | `AlchemyBubbleRepo` | +{% Printer sample size. My my there are a lot of these 'sample size' bonuses in the game... too many... |
| SQUIRE | `TalentTreeRepo` | +{% Sample Size when taking Samples for the 3d printer. |
| Stample Stamp | `SpecificItemRepo` | {}% Sample Size |
| Super Samples | `TalentDetailRepo` | +{% Sample Size when taking Samples for the 3d printer. |
| Super Samples | `TalentRepo` | +{% Sample Size when taking Samples for the 3d printer. |
| The Royal Sampler | `WorshipPrayerRepo` | +{% 3d Printer Sample Size |
| Utilitarian Capsule | `PostOfficeBoxUpgradeRepo` | % Printer Sample Size |

### Lab EXP

*Laboratory.* the meals key `Lexp` on `+{% Lab EXP`. The game's own keys for it: `lexp`.

| Name | Category | Description |
| --- | --- | --- |
| 31 | `BallotBonusRepo` | Increases Lab EXP gain by +{% |
| 536 | `TalentEnhancementRepo` | Green Tube now boosts 'All Skill Exp' instead of just Lab Exp for all players to the left. |
| 65 | `EtcBonusRepo` | % LAB EXP |
| 79 | `CardBonusRepo` | +{% Lab EXP gain |
| BLOAT DRAFT | `AlchemyBubbleRepo` | +{% Lab EXP gain. Strange, you'd think someone dumb enough to drink a bloated blobfish drink wouldn't get bonus lab exp at all... |
| BUBONIC CONJUROR | `TalentTreeRepo` | Players to the left of you in Lab get +{% Lab EXP, including you. |
| Bonus 29 | `ArcadeBonusRepo` | +{% Lab EXP gain |
| Conductive Nanochip | `LabChipRepo` | +{% Lab EXP Gain |
| Crystal Capybara | `CompanionRepo` | 1.75x Lab EXP and Divinity EXP Gain |
| Essence Transferral | `TalentDetailRepo` | {% of Lab EXP earned by this character is also given to your lowest Lab Lv player |
| Essence Transferral | `TalentRepo` | {% of Lab EXP earned by this character is also given to your lowest Lab Lv player |
| Garlicles Bread | `CookingMealRepo` | +{% Lab EXP |
| Gelatinous Cuboid Card | `CardRepo` | +{% Lab EXP gain |
| Gelatinous Cuboid Card | `SpecificItemRepo` | +{% Lab EXP gain |
| Green Tube | `TalentDetailRepo` | Players to the left of you in Lab get +{% Lab EXP, including you. |
| Green Tube | `TalentRepo` | Players to the left of you in Lab get +{% Lab EXP, including you. |
| LAB TESSTUBE | `AlchemySigilRepo` | Boosts Lab EXP gain by +{% |
| Lab Knowledge | `VaultUpgradeRepo` | +{% Lab EXP Gain for all players |
| Lab Tube Stamp | `SpecificItemRepo` | +{% Lab Exp Gain |
| MATRIX EVOLVED | `AlchemyBubbleRepo` | +{% Lab EXP Gain. Also +{% ineptitude to face the reality of what's REALLY going on behind the scenes... |
| Nobisect | `DivinityGodRepo` | This character is always active within the Lab Mainframe. However, they will not gain any Lab EXP! |
| Pretzel | `CookingMealRepo` | +{% Lab EXP |
| Purple Rhombol | `LabJewelRepo` | All players get +}% Lab EXP gain. |
| Sawdust | `CookingMealRepo` | +{% Lab EXP |
| Science Spare Parts | `PostOfficeBoxUpgradeRepo` | % Lab EXP gain |
| Scienscion | `StarSignRepo` | +20% Lab EXP Gain |
| Sesame Salmon Muramajor | `SushiRepo` | }x Lab EXP gain |
| Skills Stamp | `StampDescriptionRepo` | +{% Lab Exp Gain |
| Souped Lab Ring | `SpecificItemRepo` | 25% Lab Exp |
| Upload Squared | `TalentDetailRepo` | +{% Lab EXP and Efficiency for this character only |
| Upload Squared | `TalentRepo` | +{% Lab EXP and Efficiency for this character only |

### Line Width in Lab

*Laboratory.* two meal keys for one effect, one a percentage and one in pixels, and both write `Line Width in Lab`. The game's own keys for it: `linepct`, `pxline`.

| Name | Category | Description |
| --- | --- | --- |
| 13 | `BreedingArenaBonusRepo` | +20% LINE WIDTH FOR ALL PLAYERS |
| 83 | `CardBonusRepo` | +{px Line Width (Passive) |
| BUBONIC CONJUROR | `TalentTreeRepo` | Players to the right of you in Lab get +{% Line Width, including you. |
| Black Diamond Rhinestone | `LabJewelRepo` | All meals now give a 1.}x higher bonus! Go ahead and check it out at the Dinner Menu! @ Doesn't apply to the meal that gives Line Width bonus. |
| Conductive Motherboard | `LabChipRepo` | +{% Line Width within Mainframe |
| Crystal Custard Card | `CardRepo` | +{px Line Width (Passive) |
| Crystal Custard Card | `SpecificItemRepo` | +{px Line Width (Passive) |
| Eel | `CookingMealRepo` | +{% Line Width in Lab |
| Mallay | `BreedingPetRepo` | +{% Line Width in Lab |
| Pancakes | `CookingMealRepo` | +{Px Line Width in Lab |
| Purple Tube | `TalentDetailRepo` | Players to the right of you in Lab get +{% Line Width, including you. |
| Purple Tube | `TalentRepo` | Players to the right of you in Lab get +{% Line Width, including you. |
| Sapphire Rhombol | `LabJewelRepo` | Even if this jewel is off, all players within a 150px radius of this jewel, shown by the circle, have +25% Line Width. @ Also gives +}% Breeding EXP, but only when active. |
| Wild Boar | `CookingMealRepo` | +{Px Line Width in Lab |

### Sailing Speed

*Sailing.* shared by bubbles and stamps; the captains say `Boat Speed` for the same clock. The game's own keys for it: `sailspd`, `sailing`.

| Name | Category | Description |
| --- | --- | --- |
| 0 | `SailingCaptainBonusRepo` | +{% Boat Speed |
| 10 AD Tablet | `SailingArtifactRepo` | +{% Sailing Speed for every 10 items found after 500, as shown at The Slab. @ Total Bonus: +}% speed |
| 12:1 | `RiftSkillMasteryRepo` | +15% BOAT SAILING SPEED |
| 24 | `BallotBonusRepo` | Boosts Sailing Captain EXP gain and Sailing Speed by }x |
| 87 | `CardBonusRepo` | +{% Sailing Speed (Passive) |
| 92 | `CardBonusRepo` | +{% Sailing Speed (Passive) |
| BOATY BUBBLE | `AlchemyBubbleRepo` | +{% Sailing Speed for all boats |
| Bagur | `DivinityGodRepo` | +{% Sailing Speed |
| Crawler Card | `CardRepo` | +{% Sailing Speed (Passive) |
| Crawler Card | `SpecificItemRepo` | +{% Sailing Speed (Passive) |
| Goharut | `DivinityGodRepo` | +{% Sailing Speed |
| Kattlekruk Card | `CardRepo` | +{% Sailing Speed (Passive) |
| Kattlekruk Card | `SpecificItemRepo` | +{% Sailing Speed (Passive) |
| MSA Sailing | `GamingSuperbitRepo` | MSA now gives +1% bonus Sailing Speed per 10 total Waves |
| OJ JOOCE | `AlchemyBubbleRepo` | +{% Sailing Speed. If only there was a way to also lower the minimum sailing time... I'm sure you'll find it eventually... |
| Popped Corn | `CookingMealRepo` | +{% Sailing Speed |
| Purrmep | `DivinityGodRepo` | +{% Boat Sailing speed and +{% Gaming Plant grow speed |
| Sailboat Stamp | `SpecificItemRepo` | +{% Sailing Speed |
| Skills Stamp | `StampDescriptionRepo` | +{% Sailing Speed |
| Skills Stamp:40 | `StampBonusIndexRepo` | SailSpd |
| Speedy Sailing | `VaultUpgradeRepo` | +{% Faster Sailing speed for all boats! |

### Artifact Find Chance

*Sailing.* no key outside sailing writes it, and both wordings appear on artifacts and captains alike. The game's own keys for it: `artifactchance`.

| Name | Category | Description |
| --- | --- | --- |
| 1:2 | `MonumentRewardRepo` | }x Artifact Find Chance |
| 20 | `BallotBonusRepo` | Boosts Artifact Find chance in Sailing by }x |
| 3 | `SailingCaptainBonusRepo` | +{% Artifact Find Chance |
| 3 | `TomeEpilogueBonusRepo` | }x Artifact Find |
| 5 LEAF CLOVER | `ExoticMarketUpgradeRepo` | }x Artifact Find Chance @ (Not Farming Related) |
| Artifact Attraction | `LabBonusRepo` | Artifact find chance is 1.5x higher! If you've found all artifacts at max rarity, then this bonus changes to 1,000x artifact find chance! |
| Artifact Pilfering | `BribeRepo` | Boosts Artifact find chance by a pleasantly large +20% |
| Artifacto Discoveries | `GamingSuperbitRepo` | 1.02x Artifact chance per Spelunk Discovery.          Total Bonus: {x |
| Artifosho | `StarSignRepo` | +15% Artifact Find |
| Bonus 32 | `ArcadeBonusRepo` | +{% Artifact Find |
| Bonus 66 | `ArcadeBonusRepo` | +{% Artifact Find |
| Bright Cyan | `GamingPaletteRepo` | }x Artifact Find chance |
| Chocotastic Muffin Sticker | `FarmingStickerRepo` | Increases Artifact Find Chance by a measly, almost imperceivable +{% |
| Cucumber Uramaki | `SushiRepo` | }x artifact find chance |
| Fauxory Tusk | `SailingArtifactRepo` | +{% artifact find chance per sailing LV. @ Total Bonus: +}% artifact chance |
| Glimbo | `CompanionRepo` | 1.60x Kills multi, and 2x Artifact Find Chance for Sailing! |
| Glowing Veil | `SneakingItemRepo` | }x Artifact Find Chance |
| Litterfish | `CompanionRepo` | 1.25x Artifact Find chance (World 5 feature) |
| Mamooth | `BreedingPetRepo` | +{% Higher Artifact Find Chance |
| Noble Sluggo | `EventShopUpgradeRepo` | Roams your dock, giving 1.50x Artifact Find chance |
| Revival of the Undead Battalion | `ResearchGridBonusRepo` | Your Sailing Boats turn into the Undead Battalion at LV 400+ These boats find 3x more Treasure, are 3x faster, and have 3x higher Artifact Find Chance! |
| Soda Can | `BreedingPetRepo` | +{% Higher Artifact Find Chance |
| TURTLE TISANE | `AlchemyBubbleRepo` | +{% Artifact find chance, Sigil SPD, Cooking SPD, and Construction Build rate. All MULTIPLICATIVE! A very special vial indeed... |
| The Artifact Matrix | `JadeEmporiumUpgradeRepo` | Extends the Laboratory Event Horizon, adding another bonus to connect to! In particular, a boost to Artifact Find Chance! |
| The Endercaptain | `JadeEmporiumUpgradeRepo` | Adds the Endercaptain to Recruitment pool. They're very rare, and have a hidden account-wide +25% Loot Multi and Artifact Find. |
| The Maw | `ResearchGridBonusRepo` | Unlocks a new island in Sailing, THE MAW! @ Also, }x Artifact Find Chance. You'll need it. |
| Transcendent Artifacts | `ResearchGridBonusRepo` | Unlocks Transcendent Sailing Artifacts tier, and boosts Artifact Find Chance by a smol +{% |
| Tune of Artifaction | `HoleBuildingRepo` | Gives you +10% Artifact Find Chance for every Power of 10 Natural Notes you have. @ Total Bonus: +{% Artifact Find Chance |
| Tyson | `BreedingPetRepo` | +{% Higher Artifact Find Chance |

### Pet Damage

*Breeding.* the game keys three rows `PetDmg` and writes `Mob Fighting Damage` on every one of them; `Pet Damage` appears nowhere in the export and is what a player searches for. The game's own keys for it: `petdmg`.

| Name | Category | Description |
| --- | --- | --- |
| Arena Spirit | `TalentDetailRepo` | Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG |
| Arena Spirit | `TalentRepo` | Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG |
| BEAST MASTER | `TalentTreeRepo` | Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG |
| Blooming Axe | `BreedingUpgradeRepo` | +}% Mob Damage |
| Bonus 30 | `ArcadeBonusRepo` | +{% Breed Mob DMG |
| Croissant | `CookingMealRepo` | +{% Mob Fighting Damage |
| ELECTROLYTE | `AlchemyBubbleRepo` | +{% Mob Team Damage |
| Lilac Purple | `GamingPaletteRepo` | }x Mob Damage in Breeding fights |
| Pet Punchies | `VaultUpgradeRepo` | +{% Mob Damage for all Mobs, so you can win Mob |
| Power Bowower | `StarSignRepo` | +30% Mob DMG for |
| Wedding Cake | `CookingMealRepo` | +{% Mob Fighting Damage |

### Shiny Pet Chance and Speed

*Breeding.* the breeding shinies; `shiny` alone is refused as a phrase because Trapping's Shiny Critters would land here. The game's own keys for it: none.

| Name | Category | Description |
| --- | --- | --- |
| Breedabilli | `StarSignRepo` | +15% Shiny Mob LV spd |
| Crescent Spud | `BreedingPetRepo` | +{% Faster Shiny Mob Lv Up Rate |
| Emerald Ulthurite | `LabJewelRepo` | Shiny Mobs in the Fenceyard level up their Passive Bonuses +}% faster |
| Failsafe Restitution Cloud | `BreedingUpgradeRepo` | Unlocks the 5th Breeding Multiplier, Failure. This increases every time you fail to get a new/shiny Mob, up to a max, and depletes when you succeed. |
| Giants Eye | `SailingArtifactRepo` | +{% Shiny Mob breed chance per day. Stacks until successfully breeding a shiny! |
| Grand Martial of Shinytown | `BreedingUpgradeRepo` | Boosts the rate at which Shiny Mobs level up from being in the fenceyard. This will help you rack up those 100+ Day requirements! |
| Green Mushroom | `BreedingPetRepo` | +{% Faster Shiny Mob Lv Up Rate |
| PETTING THE RIFT | `AlchemyBubbleRepo` | +{% Shiny Mob Chance for every new Rift level you reach. Go find the Rift Ripper, above the Octodars in World 4. |
| Paint Bucket | `BreedingUpgradeRepo` | Unlocks Shiny Mob Breeding. Shiny Mobs come in 1 of 5 colours, and boost their Special Passive bonus when in the Fenceyard. |
| Quenchie | `BreedingPetRepo` | +{% Faster Shiny Mob Lv Up Rate |
| Science Crayon | `JadeEmporiumUpgradeRepo` | Adds a new bonus type to your crop scientist's Data Sheet! Specifically '+7% Shiny Mob Lv Up Rate and Mob Breeding Rate' per Crop! |
| Wode Board | `BreedingPetRepo` | +{% Faster Shiny Mob Lv Up Rate |

### Breedability

*Breeding.* the meals key `Breed` on `+{% Mob Breedability Rate`. The game's own keys for it: `breed`.

| Name | Category | Description |
| --- | --- | --- |
| Bonus 49 | `ArcadeBonusRepo` | +{% Breedability Rate |
| Breedability Mobs | `BreedingUpgradeRepo` | Unlocks Breedability, which increases chance to breed new Mobs. Put a 'pink' Mobs in the Fenceyard to increase their multiplier. |
| Breedabilli | `StarSignRepo` | +35% Breedable Spd |
| Breeder | `BreedingGeneRepo` | When in Fence Yard, increases Breedability Multiplier of this Mob species |
| Eggplant | `CookingMealRepo` | +{% Mob Breedability Rate |
| Pumpin' Power | `TalentDetailRepo` | +{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs |
| Pumpin' Power | `TalentRepo` | +{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs |
| WIND WALKER | `TalentTreeRepo` | +{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs |

### New Pet Chance

*Breeding.* two keys, bubbles and meals, on `New Mob Breed Odds`; the gem shop says `New Pet Chance` for the same roll. The game's own keys for it: `npet`, `newpet`.

| Name | Category | Description |
| --- | --- | --- |
| Chocala Truffle | `CookingMealRepo` | +{% New Mob Breed Odds |
| DONUT DRINK | `AlchemyBubbleRepo` | +{% Chance to breed a new pet. Multiplicative, so +5% here would change a 1 in 100 to 1 in 95 chance. |
| Donut | `CookingMealRepo` | +{% New Mob Breed Odds |
| Egg Stamp | `SpecificItemRepo` | +{% New Mob Chance |
| Frenk Fries | `CookingMealRepo` | +{% New Mob Breed Odds |
| Pizza | `CookingMealRepo` | +{% New Mob Breed Odds |
| Skills Stamp:38 | `StampBonusIndexRepo` | NewPet |

### Breeding EXP

*Breeding.* the meals key `BrExp` on `+{% Breeding EXP`. The game's own keys for it: `brexp`.

| Name | Category | Description |
| --- | --- | --- |
| 10:0 | `RiftSkillMasteryRepo` | +25% BREEDING EXP GAIN |
| 16 | `BallotBonusRepo` | Speeds up Egg Incubation time and Breeding EXP gain by +{% |
| 76 | `CardBonusRepo` | +{% Breeding EXP (Passive) |
| BEAST MASTER | `TalentTreeRepo` | +{% Breeding EXP gain, no matter which player you hatch eggs on! |
| Breeding Knowledge | `VaultUpgradeRepo` | +{% Breeding EXP Gain. |
| CAPACHINO | `AlchemyBubbleRepo` | +{% Breeding EXP gain |
| Egg | `StatueRepo` | %@Breeding Exp |
| Egg Statue | `SpecificItemRepo` | %Breeding Exp |
| Nest Eggs Stamp | `SpecificItemRepo` | +{% Breeding EXP Gain |
| No Upgrade Selected | `BreedingUpgradeRepo` | TAP AN UPGRADE ABOVE! Also, as a reward for reading this, I'll let you know that upgrading this 'nothing' bonus actually boosts breeding exp gain 1% per LV lmao |
| Sapphire Rhombol | `LabJewelRepo` | Even if this jewel is off, all players within a 150px radius of this jewel, shown by the circle, have +25% Line Width. @ Also gives +}% Breeding EXP, but only when active. |
| Shining Beacon Of Egg | `TalentDetailRepo` | +{% Breeding EXP gain, no matter which player you hatch eggs on! |
| Shining Beacon Of Egg | `TalentRepo` | +{% Breeding EXP gain, no matter which player you hatch eggs on! |
| Skills Stamp | `StampDescriptionRepo` | +{% Breeding EXP Gain |
| Spaghetti | `CookingMealRepo` | +{% Breeding EXP |
| TV Card | `CardRepo` | +{% Breeding EXP (Passive) |
| TV Card | `SpecificItemRepo` | +{% Breeding EXP (Passive) |

### Shiny Critter Chance

*Trapping.* a stamp key and the cards' own wording; this is Trapping and has nothing to do with the breeding shinies above, which is why both exist. The game's own keys for it: `shinychance`.

| Name | Category | Description |
| --- | --- | --- |
| 4 | `MeritocracyBonusRepo` | Multiplies how many Shiny Critters you get from Trapping by }x |
| 53 | `CardBonusRepo` | +{% Shiny Critter Chance |
| Blobfish Card | `CardRepo` | +{% Shiny Critter Chance |
| Blobfish Card | `SpecificItemRepo` | +{% Shiny Critter Chance |
| Bonus Catching | `OrionFeatherRepo` | +?% chance for extra shiny catches |
| Bonus Catching | `PoppyUpgradeRepo` | +?% chance for extra shiny catches |
| CUZ I CATCH EM ALL | `AlchemyBubbleRepo` | {x more likely to catch shiny critters when opening a trap. |
| FUR REFRESHER | `AlchemyBubbleRepo` | +{% higher Shiny Critter chance. This is a multiplier, so +1% from this vial means 1.01x, so 5% shiny chance would go to 5.05%. |
| Froge Card | `CardRepo` | +{% Shiny Critter Chance |
| Froge Card | `SpecificItemRepo` | +{% Shiny Critter Chance |
| HUNTER | `TalentTreeRepo` | {x Shiny Critter chance. Triggers again every 10 Trapping LVs |
| Mousey Card | `CardRepo` | +{% Shiny Critter Chance |
| Mousey Card | `SpecificItemRepo` | +{% Shiny Critter Chance |
| ORANGE MALT | `AlchemyBubbleRepo` | +{% higher Shiny Critter chance. This stacks with the shiny chance from the Fur Refresher vial. You see, they have the same shaped vial. |
| Pingy Card | `CardRepo` | +{% Shiny Critter Chance |
| Pingy Card | `SpecificItemRepo` | +{% Shiny Critter Chance |
| Purp Froge Stamp | `SpecificItemRepo` | +{% Shiny Catch rate, multiplier |
| Reflective Eyesight | `TalentDetailRepo` | {x Shiny Critter chance. Triggers again every 10 Trapping LVs |
| Reflective Eyesight | `TalentRepo` | {x Shiny Critter chance. Triggers again every 10 Trapping LVs |
| Shiny Crab Stamp | `SpecificItemRepo` | +{% Shiny Catch rate, multiplier |
| Shiny Snitch | `WorshipPrayerRepo` | Shiny Critters drop in bundles of { instead of 1. |
| Skills Stamp | `StampDescriptionRepo` | +{% Shiny Catch rate, multiplier |
| Skills Stamp:25 | `StampBonusIndexRepo` | ShinyChance |
| Tuttle Card | `CardRepo` | +{% Shiny Critter Chance |
| Tuttle Card | `SpecificItemRepo` | +{% Shiny Critter Chance |

## The same row twice

**233** rows appear on a bonus's table under two repositories with identical text. The export publishes some rows in two places -- `TalentRepo` nests `TalentDetailRepo`, `OrionFeatherRepo` repeats `OrionUpgradeRepo` -- and this index inherits that rather than picking a winner.

| Published by | Rows |
| --- | ---: |
| CardRepo and SpecificItemRepo | 122 |
| TalentDetailRepo and TalentRepo | 109 |
| OrionFeatherRepo and PoppyUpgradeRepo | 1 |
| BubbaBonusRepo and PoppyBonusRepo | 1 |

## Proposed, and not exported

**163** pairings reached only by the bonus's name appearing, word for word, in the row's text. Nobody has said these two wordings are one bonus, so they are printed here and go no further.

| Bonus | Row | From | In its own words |
| --- | --- | --- | --- |
| accuracy | Usables/Goods & Services/6 | `GemShopItemRepo` | Gives you 40 keychain fragments, enough to claim a Tier 1 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: Base Def, Accuracy, Move speed, Base Dmg, Card Drop rate, Money, Base Stat |
| afk-gains | ALL FOR KILL | `AlchemyBubbleRepo` | Attack Talents give +{% higher bonuses to Offline Gains than they normally do. So you might as well just AFK forever, bye! |
| afk-gains | Advice on Sleeping | `BigFishBonusRepo` | Don't do it while awake. @ +{% Spelunking AFK Gains |
| afk-gains | Bonuses/World 7/6 | `GemShopItemRepo` | Permanently increase your AFK Gains for Research by +2% per purchase! Keep in mind that Research AFK Gains is capped at 100% |
| afk-gains | Usables/Goods & Services/8 | `GemShopItemRepo` | Gives you 300 keychain fragments, enough to claim a Tier 3 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: %DEF, %Stat, %AFK gain, %DMG, mob respawn, Skilling spd, %All stat |
| afk-gains | cove_upgrade_desc | `RandoListo2Repo` | Boost_AFK_Gains_rate_here_by_+{% |
| artifact-chance | Bonuses/World 5/1 | `GemShopItemRepo` | Gives you 1 Miracle Chest from a random island! These have 20x more treasure and 30x higher     Artifact chance, including Ancient Artifacts!              This item restocks each day. |
| artifact-chance | Bonuses/World 5/2 | `GemShopItemRepo` | Each purchase boosts the following Sailing stats by 1.50x:Boat Travel Speed, Loot Value from chests, Artifact Find Chance, and Captain EXP gain per trip. Also reduces minimum travel time by 4 minutes. |
| artifact-chance | shiny_bonus | `RandoListRepo` | +{%_Higher_Artifact_Find_Chance |
| base-damage | 63 | `CardBonusRepo` | +{ Base Dungeon Damage |
| base-damage | King Frog Card | `CardRepo` | +{ Base Dungeon Damage |
| base-damage | Abomination Slayer I | `CompassUpgradeRepo` | You have slain the green mushroom abomination! @ +{ Base Tempest Damage |
| base-damage | Abomination Slayer XXII | `CompassUpgradeRepo` | You have slain the soda abomination! @ +{ Base Tempest Damage |
| base-damage | Usables/Goods & Services/6 | `GemShopItemRepo` | Gives you 40 keychain fragments, enough to claim a Tier 1 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: Base Def, Accuracy, Move speed, Base Dmg, Card Drop rate, Money, Base Stat |
| base-damage | King Frog Card | `SpecificItemRepo` | +{ Base Dungeon Damage |
| base-damage | Sharpened Spikes | `SummoningUpgradeRepo` | Spike damage is increased by {% of your base unit damage. @ Total Bonus Spike DMG: +} |
| base-damage | Bricky Skin | `TalentDetailRepo` | Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use! |
| base-damage | Sharpened Axe | `TalentDetailRepo` | Increases Base Weapon Power by {. This increases damage!! |
| base-damage | Bricky Skin | `TalentRepo` | Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use! |
| base-damage | Sharpened Axe | `TalentRepo` | Increases Base Weapon Power by {. This increases damage!! |
| base-damage | BEGINNER | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| base-damage | CALM BASICS | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| base-damage | RAGE BASICS | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| base-damage | SAVVY BASICS | `TalentTreeRepo` | Increases Base Weapon Power by {. This increases damage!! |
| base-damage | SQUIRE | `TalentTreeRepo` | Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use! |
| boss-damage | 0 | `WeeklyBossActionRepo` | You steady your nerves and strike the boss directly, dealing { damage |
| boss-damage | 11 | `WeeklyBossActionRepo` | You trip and fall dealing { damage lmao, but the boss's HP gets set to 30% from laughing so hard. |
| boss-damage | 13 | `WeeklyBossActionRepo` | You create a portal to the 'oof owie' dimension, so that whatever damage hits the boss next is doubled. |
| boss-damage | 19 | `WeeklyBossActionRepo` | You sense weakness and deal a crushing blow of { damage. If boss is under half HP, damage is dealt twice. |
| boss-damage | 5 | `WeeklyBossActionRepo` | You conjure a friendly spirit, which boosts all damage dealt to boss by {% |
| breedability | I Like This Mob | `AchievementRepo` | Mob Breedability &multiplier goes up &1.20x faster |
| breedability | Bonuses/World 4/7 | `GemShopItemRepo` | Unlocks 2 Fenceyard slots, which are great for Breedability Mobs and Shiny Mobs! |
| breedability | World 4 Stuff | `LampWishRepo` | Uhh, sure, how about these bonuses: @ +{% Cooking Speed @ +}% Shiny Mob LV Up & Breedability Rate @ +~% Lab EXP gain |
| card-drop | Usables/Goods & Services/6 | `GemShopItemRepo` | Gives you 40 keychain fragments, enough to claim a Tier 1 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: Base Def, Accuracy, Move speed, Base Dmg, Card Drop rate, Money, Base Stat |
| carry-capacity | Usables/Inventory & Storage/3 | `GemShopItemRepo` | Each purchase boosts the carry capacity by +25% for all your characters. This starts working immediately, and applies to every item type! |
| class-exp | 2 minute meal | `AchievementRepo` | *{3% Class EXP bonus &for all characters |
| class-exp | Capitalist Win | `AchievementRepo` | *{5% Class EXP for all &characters outside &of dungeons |
| class-exp | Dungeon Pinch | `AchievementRepo` | *{1% Class EXP bonus &for all characters |
| class-exp | Dungeon Slap | `AchievementRepo` | *{2% Class EXP bonus &for all characters |
| class-exp | No Krakens? ): | `AchievementRepo` | {25% Class EXP |
| class-exp | Unreal Overgrowth | `AchievementRepo` | {20% Class EXP |
| class-exp | Advice on Being Smart | `BigFishBonusRepo` | Use 100% of your brain. @ }x Class EXP Gain |
| class-exp | INFINILYTE | `GameClassRepo` | % bonus exp gain for Class level |
| class-exp | shiny_bonus | `RandoListRepo` | +{%_Class_EXP |
| class-exp | Unending Energy | `WorshipPrayerRepo` | +{% Class and Skill EXP |
| crit-chance | Dungeon Wallop | `AchievementRepo` | *{4% Crit Chance Bonus &for all characters &outside of dungeon |
| crit-chance | Usables/Goods & Services/7 | `GemShopItemRepo` | Gives you 120 keychain fragments, enough to claim a Tier 2 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: %DEF, Mining XP, Fishing XP, %DMG, Drop Rate, Atk speed, Crit chance, Multikill |
| defence | Fat Souls | `AchievementRepo` | *Start with {15 &more points in Worship &Tower Defence |
| defence | Usables/Goods & Services/6 | `GemShopItemRepo` | Gives you 40 keychain fragments, enough to claim a Tier 1 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: Base Def, Accuracy, Move speed, Base Dmg, Card Drop rate, Money, Base Stat |
| defence | td_areas | `RandoListRepo` | Tower_Defence_6 |
| defence | types_of_helmet_stats | `RandoListRepo` | Defence |
| drop-rate | Big Big Hampter | `AchievementRepo` | {4% Drop Rate &for all characters |
| drop-rate | Summoning GM | `AchievementRepo` | {6% Drop Rate &for all characters |
| drop-rate | Usables/Goods & Services/6 | `GemShopItemRepo` | Gives you 40 keychain fragments, enough to claim a Tier 1 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: Base Def, Accuracy, Move speed, Base Dmg, Card Drop rate, Money, Base Stat |
| drop-rate | Usables/Goods & Services/7 | `GemShopItemRepo` | Gives you 120 keychain fragments, enough to claim a Tier 2 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: %DEF, Mining XP, Fishing XP, %DMG, Drop Rate, Atk speed, Crit chance, Multikill |
| drop-rate | Usables/Limited Specials/1 | `GemShopItemRepo` | Comes with a small +3% Marble Drop Rate bonus, which will help your Royal Guardian! |
| drop-rate | ninja_knowledge_desc | `RandoListRepo` | Gemstone_Ninja_Knowledge_{_+30%_DROP_RATE |
| drop-rate | shiny_bonus | `RandoListRepo` | +{%_Drop_Rate |
| drop-rate | cove_upgrade_desc | `RandoListo2Repo` | Boost_Drop_Rate_here_in_The_Cove_by_{% |
| drop-rate | 1 | `SneakingMasteryRepo` | Gemstone Ninja Knowledge { +30% DROP RATE |
| lab-exp | 17 | `BallotBonusRepo` | Boosts Sigil EXP gain by }x, still requires Sigils active in Lab |
| lab-exp | MAGMA_SET | `EquipmentSetRepo` | +{% Lab and Divinity EXP Gain |
| lab-exp | Bonuses/World 4/5 | `GemShopItemRepo` | Each purchase soups up 2 lab Tubes. Players in souped-up tubes get 2x Lab EXP gain, and +30% Line Width. Keep in mind, players are placed in tubes in chronological order. |
| lab-exp | World 4 Stuff | `LampWishRepo` | Uhh, sure, how about these bonuses: @ +{% Cooking Speed @ +}% Shiny Mob LV Up & Breedability Rate @ +~% Lab EXP gain |
| line-width | Bonuses/World 4/5 | `GemShopItemRepo` | Each purchase soups up 2 lab Tubes. Players in souped-up tubes get 2x Lab EXP gain, and +30% Line Width. Keep in mind, players are placed in tubes in chronological order. |
| line-width | shiny_bonus | `RandoListRepo` | +{%_Line_Width_in_Lab |
| meal-cooking-speed | Cabbage Patch | `AchievementRepo` | {10% Meal Cooking &Speed |
| meal-cooking-speed | Le Pretzel Bleu | `AchievementRepo` | {20% Meal Cooking &Speed |
| meal-cooking-speed | Fluoride - Void Plate Chef | `AtomColliderRepo` | Multiplies your cooking speed by +{% for every meal at Lv 30+. In other words, every plate with a studded black void plate. Total bonus: >% cooking speed |
| meal-cooking-speed | Bonuses/World 4/2 | `GemShopItemRepo` | Upgrades 1 kitchen, in order from first to last, to a Richelin Kitchen! These have 3x Meal Cooking Speed, 2x New Recipe Speed, and 40% Cheaper Upgrade Costs! |
| meal-cooking-speed | Emerald Pyramite | `LabJewelRepo` | Meal cooking is }% faster for every 25 total upgrade levels across all kitchens. @ Total Bonus: {% speed |
| money | Zero G Scorin' | `AchievementRepo` | {5% Cash from &Monsters |
| money | Cash Money | `TalentDetailRepo` | All monsters drop +{% more coins. Use these coins to buy all sorts of things! |
| money | Cash Money | `TalentRepo` | All monsters drop +{% more coins. Use these coins to buy all sorts of things! |
| money | Special Talent 1 | `TalentTreeRepo` | All monsters drop +{% more coins. Use these coins to buy all sorts of things! |
| money | Collection Cashout | `VaultUpgradeRepo` | Monsters drop +{% more coins for every card |
| movement-speed | Usables/Goods & Services/6 | `GemShopItemRepo` | Gives you 40 keychain fragments, enough to claim a Tier 1 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: Base Def, Accuracy, Move speed, Base Dmg, Card Drop rate, Money, Base Stat |
| multikill | Just Passing By | `AchievementRepo` | *{2% Multikill bonus &for all characters |
| multikill | Too Cute To Live | `AchievementRepo` | *{5% Total Multikill &on all monsters |
| multikill | Wazzzzam! | `AchievementRepo` | *{6% Multikill bonus &for all characters |
| multikill | Usables/Goods & Services/7 | `GemShopItemRepo` | Gives you 120 keychain fragments, enough to claim a Tier 2 Keychain from the Frog Dungeon Lobby! These keychains randomly give the following bonuses: %DEF, Mining XP, Fishing XP, %DMG, Drop Rate, Atk speed, Crit chance, Multikill |
| multikill | shiny_bonus | `RandoListRepo` | +{%_Multikill_Per_Tier |
| multikill | cove_upgrade_desc | `RandoListo2Repo` | Boost_your_Multikill_Per_Dmg_Tier_here_to_{% |
| multikill | cove_upgrade_names | `RandoListo2Repo` | Multikill |
| new-pet-odds | Bonuses/World 4/1 | `GemShopItemRepo` | Boosts the max number of eggs in your breeding nest by +1. ALSO, as an added bonus, you get 1.10x New Mob Breeding Chance for each time you buy this! |
| printer-sample | Saharan Skull | `AchievementRepo` | *{1% Printer Sample &Rate |
| recipe-cooking-speed | Bonuses/World 4/2 | `GemShopItemRepo` | Upgrades 1 kitchen, in order from first to last, to a Richelin Kitchen! These have 3x Meal Cooking Speed, 2x New Recipe Speed, and 40% Cheaper Upgrade Costs! |
| refinery-speed | shiny_bonus | `RandoListRepo` | +{%_Faster_Refinery_Speed |
| sailing-speed | Bonuses/World 5/2 | `GemShopItemRepo` | Each purchase boosts the following Sailing stats by 1.50x:Boat Travel Speed, Loot Value from chests, Artifact Find Chance, and Captain EXP gain per trip. Also reduces minimum travel time by 4 minutes. |
| shiny-pets | Bonuses/World 4/7 | `GemShopItemRepo` | Unlocks 2 Fenceyard slots, which are great for Breedability Mobs and Shiny Mobs! |
| shiny-pets | World 4 Stuff | `LampWishRepo` | Uhh, sure, how about these bonuses: @ +{% Cooking Speed @ +}% Shiny Mob LV Up & Breedability Rate @ +~% Lab EXP gain |
| shiny-pets | shiny_bonus | `RandoListRepo` | +{%_Faster_Shiny_Mob_Lv_Up_Rate |
| skill-efficiency | PROWESESSARY | `AlchemyBubbleRepo` | The Prowess Bonus for every skill is multiplied by {. Prowess lowers the Efficiency needed to get multiple QTY per drop from resources. |
| skill-efficiency | Emerald Navette | `LabJewelRepo` | All players have } higher base efficiency in all skills, and +10% skill action speed. This bonus is applied TWICE if all 5 Green Jewels are active. |
| skill-exp | Cob Enjoyer | `AchievementRepo` | {15% All Skill EXP |
| skill-exp | Long Live Bagur | `AchievementRepo` | {10% All Skill EXP |
| skill-exp | Smokin' Stars | `AchievementRepo` | {20% All Skill EXP |
| skill-exp | Supernatural Gamer | `AchievementRepo` | {10% All Skill EXP |
| skill-exp | EXP BALLOON | `AlchemyBubbleRepo` | A small exp balloon. They give you exp in whatever skill you're currently training! Using them in town will give EXP in the town skill! |
| skill-exp | REELY SMART | `AlchemyBubbleRepo` | +{% Mining and Fishing EXP gain. Y'know what, I'll even DOUBLE that bonus for whichever skill has the lower level! |
| skill-exp | MAESTRO | `GameClassRepo` | % Exp Gained Instantly After Leveling Up a skill |
| skill-exp | Skillium Fancyson | `LegendTalentRepo` | }x higher EXP gain for all skills, except Research and W7 Skill 3! |
| skill-exp | shiny_bonus | `RandoListRepo` | +{%_Skill_EXP |
| skill-exp | Yea I Already Know | `TalentDetailRepo` | Start with {% exp per 250 AGI when you lv up any Specialized Skill. Caps at }%. |
| skill-exp | Crystal Countdown | `TalentDetailRepo` | Killing a Crystal or Giant lowers REQ Exp of a random skill by 2%. Stacks up to {%. |
| skill-exp | Exp Converter | `TalentDetailRepo` | {% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose. |
| skill-exp | Convert Better, Darnit! | `TalentDetailRepo` | EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill |
| skill-exp | Yea I Already Know | `TalentRepo` | Start with {% exp per 250 AGI when you lv up any Specialized Skill. Caps at }%. |
| skill-exp | Crystal Countdown | `TalentRepo` | Killing a Crystal or Giant lowers REQ Exp of a random skill by 2%. Stacks up to {%. |
| skill-exp | Exp Converter | `TalentRepo` | {% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose. |
| skill-exp | Convert Better, Darnit! | `TalentRepo` | EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill |
| skill-exp | ARCHER | `TalentTreeRepo` | Start with {% exp per 250 AGI when you lv up any Specialized Skill. Caps at }%. |
| skill-exp | Special Talent 1 | `TalentTreeRepo` | {% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose. |
| skill-exp | Special Talent 2 | `TalentTreeRepo` | EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill |
| skill-exp | WOOZLE WUZZLE | `ZenithMarketUpgradeRepo` | +{% EXP Gain for the Research skill! |
| talent-points | Artifact Jones | `AchievementRepo` | {20 Star Talent Pts |
| talent-points | Bland Dish | `AchievementRepo` | {6 Tab 1 &Talent Pts |
| talent-points | Bottle Capital | `AchievementRepo` | *{10 Star Tab &Talent Pts |
| talent-points | Buzz Buzz | `AchievementRepo` | *3 'Tab 2' Talent Pts |
| talent-points | Entangled Compounds | `AchievementRepo` | *{5 'Tab 3' Talent Pts |
| talent-points | Glory To Nobisect | `AchievementRepo` | {10 'Tab 4' Talent Pts |
| talent-points | Heyo! | `AchievementRepo` | *5 'Tab 1' Talent Pts &*{1% Arcade balls/hr |
| talent-points | Hunned Times a Day | `AchievementRepo` | {8 Tab 2 &Talent Pts |
| talent-points | I Constructed! | `AchievementRepo` | *{10 'Tab 3' Talent Pts |
| talent-points | I LOVE These Mobs | `AchievementRepo` | {10 Tab 3 &Talent Pts |
| talent-points | POiNG Champion | `AchievementRepo` | {10 'Tab 4' Talent Pts |
| talent-points | The True Emperor | `AchievementRepo` | {12 Tab 4 Talent Pts |
| talent-points | The True King | `AchievementRepo` | {10 Tab 4 Talent Pts |
| talent-points | The True Pirate | `AchievementRepo` | {15 Tab 4 Talent Pts &{1% Total Dmg |
| talent-points | Utter DISRESPECT | `AchievementRepo` | {20 Star Talent Pts |
| talent-points | Wassup Yo! | `AchievementRepo` | *2 'Tab 2' Talent Pts &*{2% Arcade balls/hr |
| talent-points | Usables/Dailies N' Resets/3 | `GemShopItemRepo` | Resets all your talents to Lv 0, and fully refunds all talent points. This does NOT reset any of the                     Star Tab talents.                  This item restocks each week. |
| talent-points | Usables/Dailies N' Resets/4 | `GemShopItemRepo` | Resets all the talents in the Star Tab to Lv 0, and fully refunds all talent points. This does NOT reset other talents, only ones in the Star Tab. This item restocks each week. |
| talent-points | shiny_bonus | `RandoListRepo` | +{_Tab_1_Talent_Pts |
| talent-points | Enhancement Eclipse | `TalentDetailRepo` | Enhances a new Talent for another class every 25 points invested, up to 250. |
| talent-points | Enhancement Eclipse | `TalentRepo` | Enhances a new Talent for another class every 25 points invested, up to 250. |
| total-damage | Big Frog Angry | `AchievementRepo` | *{2% Total DMG for all &characters outside &of dungeons |
| total-damage | Big Frog Big Mad | `AchievementRepo` | *{5% Total DMG for all &characters outside &of dungeons |
| total-damage | Big Frog Big Sad | `AchievementRepo` | *{5% Total DMG for all &characters outside &of dungeons |
| total-damage | Big Frog Furious | `AchievementRepo` | *{3% Total DMG for all &characters outside &of dungeons |
| total-damage | Boss Defeated | `AchievementRepo` | *{2% Total DMG for all &characters outside &of dungeons |
| total-damage | Equinox Visitor | `AchievementRepo` | *{4% Total DMG for all &characters |
| total-damage | Kingpin Defeated | `AchievementRepo` | *{5% Total DMG for all &characters outside &of dungeons |
| total-damage | Manager Defeated | `AchievementRepo` | *{3% Total DMG for all &characters outside &of dungeons |
| total-damage | The True Pirate | `AchievementRepo` | {15 Tab 4 Talent Pts &{1% Total Dmg |
| total-damage | Tomb Completionist | `AchievementRepo` | *{5% Total DMG for all &characters outside &of dungeons |
| total-damage | Tomb Defiler | `AchievementRepo` | *{3% Total DMG for all &characters outside &of dungeons |
| total-damage | Tomb Raider | `AchievementRepo` | *{2% Total DMG for all &characters outside &of dungeons |
| total-damage | Carbon - Wizard Maximizer | `AtomColliderRepo` | All wizard towers in construction get +{ max levels. Also, all wizards get a +2% damage bonus for each wizard tower level above 50 in construction. Total bonus: }% wizard dmg. |
| total-damage | Defstone | `BreedingGeneRepo` | Shoots multiple rocks based on the total number of blocks by your team. Rocks deal 250% Damage. Resets total number of blocks when activated |
| total-damage | Matching Scims | `EquinoxUpgradeRepo` | {10% Damage. This is its own multiplier, so it's EXTRA powerful! @   @ Total Bonus: {}% DMG |
| total-damage | True Golden Edge | `HoleBuildingRepo` | Gives all your players +20% Damage for every Power of 10 Golddust you have. @ Total Bonus: +{% Damage |
| total-damage | shiny_bonus | `RandoListRepo` | +{%_Total_Damage |
| total-damage | cove_upgrade_desc | `RandoListo2Repo` | Boost_Total_Damage_for_all_chars_by_}x |
| total-damage | Sharpened Spikes | `SummoningUpgradeRepo` | Spike damage is increased by {% of your base unit damage. @ Total Bonus Spike DMG: +} |
| total-damage | Whims of the Tide | `SummoningUpgradeRepo` | +{% Total pla... player damage? Am I looking at this right...? Seems like it! @ +{% Total Player Damage Multiplier! |
| total-damage | Elemental Mayhem | `TalentDetailRepo` | +{% Tempest Elemental Damage & +}% MultiShoot Chance per 100 Compass Upgrades total |
| total-damage | Quest KAPOW! | `TalentDetailRepo` | Each Completed Quest on any character gives +1% Damage, up to a total of +{% Damage |
| total-damage | Elemental Mayhem | `TalentRepo` | +{% Tempest Elemental Damage & +}% MultiShoot Chance per 100 Compass Upgrades total |
| total-damage | Quest KAPOW! | `TalentRepo` | Each Completed Quest on any character gives +1% Damage, up to a total of +{% Damage |
| total-damage | Special Talent 1 | `TalentTreeRepo` | Each Completed Quest on any character gives +1% Damage, up to a total of +{% Damage |
| total-damage | WIND WALKER | `TalentTreeRepo` | +{% Tempest Elemental Damage & +}% MultiShoot Chance per 100 Compass Upgrades total |
| weapon-power | types_of_helmet_stats | `RandoListRepo` | Weapon_Power |

## What nothing classifies

**5243 statements** state an effect and no bonus reaches them. That is the honest shape of this: 33 bonuses is a start on a game with hundreds, and the count is published rather than absorbed into the nearest-looking heading.

| Repository | Statements |
| --- | ---: |
| `SpecificItemRepo` | 741 |
| `AlchemyBubbleRepo` | 312 |
| `TalentRepo` | 282 |
| `TalentDetailRepo` | 277 |
| `ResearchGridBonusRepo` | 226 |
| `CompanionRepo` | 181 |
| `SailingArtifactRepo` | 168 |
| `CardRepo` | 150 |
| `CompassUpgradeRepo` | 125 |
| `SushiRepo` | 106 |
| `HoleBuildingRepo` | 95 |
| `StampBonusIndexRepo` | 91 |
| `SummoningUpgradeRepo` | 79 |
| `ArmoryUpgradeRepo` | 76 |
| `EquinoxChallengeRepo` | 75 |

A sample of 30:

- `ArcadeBonusRepo` **Bonus 3** -- +{% Mining EXP gain
- `ArcadeBonusRepo` **Bonus 4** -- +{% Fishing EXP gain
- `ArcadeBonusRepo` **Bonus 7** -- +{ Cap for all Liquids
- `ArcadeBonusRepo` **Bonus 9** -- +{% Catching EXP gain
- `ArcadeBonusRepo` **Bonus 13** -- +{% Shiny Chance
- `ArcadeBonusRepo` **Bonus 14** -- +{% Trapping EXP
- `ArcadeBonusRepo` **Bonus 15** -- +{ Starting TD Pts
- `ArcadeBonusRepo` **Bonus 16** -- +{ Tab 1 Talent Pt
- `ArcadeBonusRepo` **Bonus 19** -- +{ Base STR
- `ArcadeBonusRepo` **Bonus 20** -- +{ Base AGI
- `ArcadeBonusRepo` **Bonus 21** -- +{ Base WIS
- `ArcadeBonusRepo` **Bonus 22** -- +{ Base LUK
- `ArcadeBonusRepo` **Bonus 23** -- +{% Trapping Critters
- `ArcadeBonusRepo` **Bonus 24** -- +{% Worship Souls
- `ArcadeBonusRepo` **Bonus 26** -- +{% Forge Capacity
- `ArcadeBonusRepo` **Bonus 28** -- +{% Cook SPD multi
- `ArcadeBonusRepo` **Bonus 31** -- +{% Nugget Regen
- `ArcadeBonusRepo` **Bonus 33** -- +{% Sailing Loot
- `ArcadeBonusRepo` **Bonus 34** -- +{% W Ess gain
- `ArcadeBonusRepo` **Bonus 35** -- +{% Jade gain
- `ArcadeBonusRepo` **Bonus 36** -- +{% Farming EXP
- `ArcadeBonusRepo` **Bonus 37** -- +{% Divinity EXP
- `ArcadeBonusRepo` **Bonus 38** -- +{% Villager XP multi
- `ArcadeBonusRepo` **Bonus 39** -- +{% Gold Ball Gain
- `ArcadeBonusRepo` **Bonus 40** -- +{% Deathbringer Bones
- `ArcadeBonusRepo` **Bonus 41** -- +{% Equinox Fill Rate
- `ArcadeBonusRepo` **Bonus 42** -- +{% Monument AFK
- `ArcadeBonusRepo` **Bonus 43** -- +{% Sigil Speed
- `ArcadeBonusRepo` **Bonus 44** -- +{% Construction Build
- `ArcadeBonusRepo` **Bonus 45** -- +{% Burger

