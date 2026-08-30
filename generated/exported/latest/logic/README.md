# Game logic

Rewritten from the game bundle, version **1.20d**.

The game keeps its rules in large functions that dispatch on a string.
Each of those is a page here, and each named rule inside it a section.

These are a faithful rewrite, not an evaluation: nothing is computed or
guessed, and anything that could not be simplified is shown as it was.
Numeric ids are resolved to names where `overrides/names/logic_ids.toml` knows
how — so `Talent(1, 26)` reads `Talent(1, 26 = CMON OUT CRYSTALS)`.

**167 of 1069 rules still carry engine residue**, flagged in place and listed in `_residue.json`.

| Function | Rules |
| --- | ---: |
| [Holes](Holes.md) | 102 |
| [Spelunk](Spelunk.md) | 82 |
| [Summoning](Summoning.md) | 68 |
| [Thingies](Thingies.md) | 66 |
| [RoyalG](RoyalG.md) | 63 |
| [ResearchStuff](ResearchStuff.md) | 48 |
| [Windwalker](Windwalker.md) | 42 |
| [Holes2](Holes2.md) | 41 |
| [FarmingStuffs](FarmingStuffs.md) | 37 |
| [Minehead](Minehead.md) | 36 |
| [SushiStuff](SushiStuff.md) | 36 |
| [Sailing](Sailing.md) | 30 |
| [Ninja](Ninja.md) | 28 |
| [Bubbastuff](Bubbastuff.md) | 27 |
| [GamingStatType](GamingStatType.md) | 25 |
| [ArbitraryCode](ArbitraryCode.md) | 24 |
| [PetStuff](PetStuff.md) | 22 |
| [WorkbenchStuff](WorkbenchStuff.md) | 20 |
| [DungeonCalc](DungeonCalc.md) | 18 |
| [Breeding](Breeding.md) | 18 |
| [RunCodeOfTypeXforThingY](RunCodeOfTypeXforThingY.md) | 17 |
| [RunCodeOfType](RunCodeOfType.md) | 16 |
| [RiftStuff](RiftStuff.md) | 16 |
| [Gallery](Gallery.md) | 15 |
| [CauldronStats](CauldronStats.md) | 14 |
| [Labb](Labb.md) | 14 |
| [Summoning2](Summoning2.md) | 12 |
| [MaxCapacity](MaxCapacity.md) | 11 |
| [CookingR](CookingR.md) | 11 |
| [AnvilProduceStats](AnvilProduceStats.md) | 10 |
| [RandomEvent](RandomEvent.md) | 10 |
| [DungeonStat](DungeonStat.md) | 9 |
| [Dreamstuff](Dreamstuff.md) | 9 |
| [Divinity](Divinity.md) | 7 |
| [HourlyKillRate](HourlyKillRate.md) | 6 |
| [FishingToolkit](FishingToolkit.md) | 6 |
| [TaskStuff](TaskStuff.md) | 6 |
| [Refinery](Refinery.md) | 6 |
| [SkillStats](SkillStats.md) | 5 |
| [AtomCollider](AtomCollider.md) | 5 |
| [DamageDealed](DamageDealed.md) | 4 |
| [TrappingStuffs](TrappingStuffs.md) | 4 |
| [WeeklyBoss](WeeklyBoss.md) | 4 |
| [PostOfficeINFO](PostOfficeINFO.md) | 3 |
| [ArcaneType](ArcaneType.md) | 3 |
| [Stuff2](Stuff2.md) | 2 |
| [createPolygon](createPolygon.md) | 1 |
| [ForgeEtcDetails](ForgeEtcDetails.md) | 1 |
| [playerfitsinshape](playerfitsinshape.md) | 1 |
| [KilledMonsterType](KilledMonsterType.md) | 1 |
| [AFKcode](AFKcode.md) | 1 |
| [DoActionOnActor](DoActionOnActor.md) | 1 |
| [performETCaction](performETCaction.md) | 1 |
| [TowerStats](TowerStats.md) | 1 |
| [DungAction](DungAction.md) | 1 |
| [ItemUsed](ItemUsed.md) | 1 |
| [ActionBlock](ActionBlock.md) | 1 |

**1069 rules across 57 functions.**
