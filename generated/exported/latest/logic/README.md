# Game logic

Rewritten from the game bundle, version **1.21**.

The game keeps its rules in large functions that dispatch on a string.
Each of those is a page here, and each named rule inside it a section.

These are a faithful rewrite, not an evaluation: nothing is computed or
guessed, and anything that could not be simplified is shown as it was.
Numeric ids are resolved to names where `overrides/names/logic_ids.toml` knows
how — so `Talent(1, 26)` reads `Talent(1, 26 = CMON OUT CRYSTALS)`.

**229 of 1499 rules still carry engine residue**, flagged in place and listed in `_residue.json`.

| Function | Rules |
| --- | ---: |
| [Holes](Holes.md) | 105 |
| [Spelunk](Spelunk.md) | 83 |
| [Summoning](Summoning.md) | 70 |
| [Holes2](Holes2.md) | 68 |
| [Thingies](Thingies.md) | 67 |
| [RoyalG](RoyalG.md) | 63 |
| [ResearchStuff](ResearchStuff.md) | 48 |
| [Windwalker](Windwalker.md) | 44 |
| [GamingStatType](GamingStatType.md) | 42 |
| [FarmingStuffs](FarmingStuffs.md) | 41 |
| [WorkbenchStuff](WorkbenchStuff.md) | 39 |
| [SushiStuff](SushiStuff.md) | 39 |
| [Bubbastuff](Bubbastuff.md) | 38 |
| [ArcaneType](ArcaneType.md) | 37 |
| [Minehead](Minehead.md) | 36 |
| [Sailing](Sailing.md) | 33 |
| [ArbitraryCode](ArbitraryCode.md) | 31 |
| [PetStuff](PetStuff.md) | 29 |
| [SkillStats](SkillStats.md) | 28 |
| [Ninja](Ninja.md) | 28 |
| [Breeding](Breeding.md) | 27 |
| [Summoning2](Summoning2.md) | 27 |
| [DungeonStat](DungeonStat.md) | 25 |
| [ActionBlock](ActionBlock.md) | 22 |
| [DungeonCalc](DungeonCalc.md) | 21 |
| [RunCodeOfType](RunCodeOfType.md) | 18 |
| [RunCodeOfTypeXforThingY](RunCodeOfTypeXforThingY.md) | 18 |
| [CookingR](CookingR.md) | 17 |
| [skillstats2](skillstats2.md) | 16 |
| [WorshipStuff](WorshipStuff.md) | 16 |
| [TrappingStuffs](TrappingStuffs.md) | 16 |
| [RiftStuff](RiftStuff.md) | 16 |
| [Gallery](Gallery.md) | 16 |
| [TotalStats](TotalStats.md) | 15 |
| [CauldronStats](CauldronStats.md) | 15 |
| [Labb](Labb.md) | 15 |
| [ArbitraryCode5Inputs](ArbitraryCode5Inputs.md) | 14 |
| [killmonsterQuest](killmonsterQuest.md) | 14 |
| [Divinity](Divinity.md) | 14 |
| [FishingToolkit](FishingToolkit.md) | 13 |
| [MaxCapacity](MaxCapacity.md) | 12 |
| [Dreamstuff](Dreamstuff.md) | 11 |
| [fontorealz](fontorealz.md) | 11 |
| [AFKgainrates](AFKgainrates.md) | 10 |
| [AnvilProduceStats](AnvilProduceStats.md) | 10 |
| [RandomEvent](RandomEvent.md) | 10 |
| [WeeklyBoss](WeeklyBoss.md) | 10 |
| [DungAction](DungAction.md) | 9 |
| [Stuff2](Stuff2.md) | 9 |
| [TaskStuff](TaskStuff.md) | 7 |
| [Refinery](Refinery.md) | 7 |
| [AtomCollider](AtomCollider.md) | 7 |
| [ActionWaitTime](ActionWaitTime.md) | 6 |
| [HourlyKillRate](HourlyKillRate.md) | 6 |
| [AFKcode](AFKcode.md) | 6 |
| [cauldronp2wbonuses](cauldronp2wbonuses.md) | 5 |
| [TowerStats](TowerStats.md) | 5 |
| [DamageDealed](DamageDealed.md) | 4 |
| [ForgeEtcDetails](ForgeEtcDetails.md) | 3 |
| [PostOfficeINFO](PostOfficeINFO.md) | 3 |
| [2inputs](2inputs.md) | 3 |
| [ItemUsed](ItemUsed.md) | 3 |
| [create](create.md) | 2 |
| [KilledMonsterType](KilledMonsterType.md) | 2 |
| [performETCaction](performETCaction.md) | 2 |
| [Trigg](Trigg.md) | 2 |
| [Tower2Stats](Tower2Stats.md) | 2 |
| [createPolygon](createPolygon.md) | 1 |
| [FoodBonuses](FoodBonuses.md) | 1 |
| [AdjustImgInst](AdjustImgInst.md) | 1 |
| [playerfitsinshape](playerfitsinshape.md) | 1 |
| [DoActionOnActor](DoActionOnActor.md) | 1 |
| [GoldFoodBonuses](GoldFoodBonuses.md) | 1 |
| [OfficeboxOrders](OfficeboxOrders.md) | 1 |
| [FontyType](FontyType.md) | 1 |

**1499 rules across 75 functions.**
