# 1.19 -> test-probe

Written 2026-08-26 07:15:07.

| Version | Bundle | Steam build | Captured |
| --- | --- | --- | --- |
| 1.19 | `1251d9b28be3` | 23860451 | 2026-08-25 11:17:49 |
| test-probe | `25daf0ee63c5` | 24933264 | 2026-08-26 07:13:15 |

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.19 -> test-probe

NEW sections (25)
    ArmoryUpg
    BuffChanger
    OrbletMarket
    RG_KillReq
    RoyalResources
    _customBlock_initialize4
    fetchPlayerRaid
    freeLevelUpRoll
    getAvailableTournamentBackgrounds
    getCurrentRaidDay
    getHighestUnlockedRaid
    getLevelUpData
    getPlayerRaid
    getPlayerRaidDay
    getPlayerRaidDifficulty
    getPlayerRaidWinnings
    getRaidLineupList
    getRaidRewards
    getSuperPowerAvailSlots
    getSuperPowerList
    getTournamentBackground
    hasDoneLevelUpFree
    isRaidRegisterationClosed
    isRegisteredForCurrentRaid
    statusPlayerRaid

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (23)
    ArcadeShopInfo: 70 -> 72 entries (+2)
    CompanionDB: 170 -> 174 entries (+4)
    GemPopupBundleMessages: 54 -> 56 entries (+2)
    GemShopExtraDisplay: 24 -> 25 entries (+1)
    IDforETCbonus: 106 -> 107 entries (+1)
    MonsterDrops: 364 -> 365 entries (+1)
    Research: 40 -> 44 entries (+4)
    SlabItemSort: 1911 -> 1925 entries (+14)
    SpelunkRocks: 9 -> 10 entries (+1)
    SpelunkUpg: 53 -> 68 entries (+15)
    TalentMultiDisp: 54 -> 56 entries (+2)
    Tome: 118 -> 121 entries (+3)
    TournyRewards: 3 -> 4 entries (+1)
    TournyStuff: 34 -> 43 entries (+9)
    ZenithMarket: 10 -> 11 entries (+1)
    _assets: 17936 -> 18311 entries (+375)
    _resources: 686 -> 691 entries (+5)
    _scenes: 159 -> 160 entries (+1)
    scripts.CustomMaps: 89 -> 93 entries (+4)
    scripts.ItemDefinitions: 482 -> 487 entries (+5)
    scripts.ItemDefinitions4: 423 -> 425 entries (+2)
    scripts.ItemDefinitions6: 481 -> 493 entries (+12)
    scripts.MonsterDefinitions: 405 -> 410 entries (+5)

```

## 2. DATA -- which rows and fields moved

```
Data: 1.19 -> test-probe

21 of 68 repositories changed

ArcadeBonusRepo: +2
    + Bonus 70
    + Bonus 71

CardRepo: +1 ~272
    + Z27
    ~ A0
        category: null -> Blunder Hills
        order: null -> 1
    ~ A1
        category: null -> Blunder Hills
        order: null -> 2
    ~ A10
        category: null -> Blunder Hills
        order: null -> 11
    ~ A11
        category: null -> Blunder Hills
        order: null -> 12
    ~ A12
        category: null -> Blunder Hills
        order: null -> 13
    ~ A13
        category: null -> Blunder Hills
        order: null -> 14
    ~ A14
        category: null -> Blunder Hills
        order: null -> 15
    ~ A15
        category: null -> Bosses
        order: null -> 4
    ~ A16
        category: null -> Blunder Hills
        order: null -> 16
    ~ A2
        category: null -> Blunder Hills
        order: null -> 3
    ~ A3
        category: null -> Blunder Hills
        order: null -> 4
    ~ A4
        category: null -> Blunder Hills
        order: null -> 5
    ~ A5
        category: null -> Blunder Hills
        order: null -> 6
    ~ A6
        category: null -> Blunder Hills
        order: null -> 7
    ~ A7
        category: null -> Blunder Hills
        order: null -> 8
    ~ A8
        category: null -> Blunder Hills
        order: null -> 9
    ~ A9
        category: null -> Blunder Hills
        order: null -> 10
    ~ B1
        category: null -> Yum Yum Desert
        order: null -> 1
    ~ B10
        category: null -> Yum Yum Desert
        order: null -> 10
    ~ B11
        category: null -> Yum Yum Desert
        order: null -> 11
    ~ ... and 252 more

MonsterRepo: +5 ~30
    + fm_rat
    + r0a
    + r0b
    + r0c
    + r0d
    ~ ChestA1
        name: Bronze Chest(w1) -> Bronze Chest(W1)
    ~ ChestA2
        name: Bronze Chest(w2) -> Bronze Chest(W2)
    ~ ChestA3
        name: Bronze Chest(w3) -> Bronze Chest(W3)
    ~ ChestA4
        name: Bronze Chest(w4) -> Bronze Chest(W4)
    ~ ChestA5
        name: Bronze Chest(w5) -> Bronze Chest(W5)
    ~ ChestA6
        name: Bronze Chest(w6) -> Bronze Chest(W6)
    ~ ChestA7
        name: Bronze Chest(w7) -> Bronze Chest(W7)
    ~ ChestA8
        name: Bronze Chest(w8) -> Bronze Chest(W8)
    ~ ChestB1
        name: Silver Chest(w1) -> Silver Chest(W1)
    ~ ChestB2
        name: Silver Chest(w2) -> Silver Chest(W2)
    ~ ChestB3
        name: Silver Chest(w3) -> Silver Chest(W3)
    ~ ChestB4
        name: Silver Chest(w4) -> Silver Chest(W4)
    ~ ChestB5
        name: Silver Chest(w5) -> Silver Chest(W5)
    ~ ChestB6
        name: Silver Chest(w6) -> Silver Chest(W6)
    ~ ChestB7
        name: Silver Chest(w7) -> Silver Chest(W7)
    ~ ChestB8
        name: Silver Chest(w8) -> Silver Chest(W8)
    ~ ChestC1
        name: Golden Chest(w1) -> Golden Chest(W1)
    ~ ChestC2
        name: Golden Chest(w2) -> Golden Chest(W2)
    ~ ChestC3
        name: Golden Chest(w3) -> Golden Chest(W3)
    ~ ChestC4
        name: Golden Chest(w4) -> Golden Chest(W4)
    ~ ... and 10 more

CardDropChanceRepo: only in test-probe

FishingToolkitRepo: only in test-probe

ItemDetailRepo: +19
    + CardsZ27
    + EquipmentCape21
    + EquipmentCape22
    + EquipmentGown8
    + EquipmentHats140
    + EquipmentRingsChat13
    + EquipmentRingsChat14
    + EquipmentRingsChat15
    + Orblet
    + RGenh
    + RGenhB
    + RGshard0
    + RGshard1
    + RGshard2
    + RGshard3
    + RGshard4
    + RGshard5
    + RGshard6
    + RGshard7

RecipeRepo: only in test-probe

SpecificItemRepo: only in test-probe

StampDescriptionRepo: only in test-probe

StatueRepo: ~32
    ~ 0
        effect: @base Damage -> @Base Damage
    ~ 1
        effect: %@move Speed -> %@Move Speed
    ~ 10
        effect: %@class Exp -> %@Class Exp
    ~ 11
        effect: %@product Spd -> %@Product Spd
    ~ 12
        effect: %@alchemy Exp -> %@Alchemy Exp
    ~ 13
        effect: %@crit Chance -> %@Crit Chance
    ~ 14
        effect: %@accuracy -> %@Accuracy
    ~ 15
        effect: @trappin Power -> @Trappin Power
    ~ 16
        effect: @worship Power -> @Worship Power
    ~ 17
        effect: %@skill Exp -> %@Skill Exp
    ~ 18
        effect: %@cons Exp -> %@Cons Exp
    ~ 19
        effect: %@coins -> %@Coins
    ~ 2
        effect: @mining Power -> @Mining Power
    ~ 20
        effect: %@cooking Exp -> %@Cooking Exp
    ~ 21
        effect: %@breeding Exp -> %@Breeding Exp
    ~ 22
        effect: %@damage -> %@Damage
    ~ 23
        effect: %@divinity Exp -> %@Divinity Exp
    ~ 24
        effect: %@sailing Spd -> %@Sailing Spd
    ~ 25
        effect: %@farming Exp -> %@Farming Exp
    ~ 26
        effect: %@stealth -> %@Stealth
    ~ ... and 12 more

StorageOrderRepo: only in test-probe

TrapBoxRepo: only in test-probe

AssetRepo: +375 ~154
    + assets/data/2CardsZ27.png
    + assets/data/35bg.png
    + assets/data/CardsZ27.png
    + assets/data/CaveAmber4.png
    + assets/data/CaveMainBG9.png
    + assets/data/CaveOverstim2.png
    + assets/data/CaveRockExit9.png
    + assets/data/CaveRocki0.png
    + assets/data/CaveRocki1.png
    + assets/data/CaveRocki10.png
    + assets/data/CaveRocki11.png
    + assets/data/CaveRocki12.png
    + assets/data/CaveRocki13.png
    + assets/data/CaveRocki14.png
    + assets/data/CaveRocki2.png
    + assets/data/CaveRocki3.png
    + assets/data/CaveRocki4.png
    + assets/data/CaveRocki5.png
    + assets/data/CaveRocki6.png
    + assets/data/CaveRocki7.png
    + ... and 355 more
    ~ assets/data/2CardsG2.png
        displayName: Tv -> TV
    ~ assets/data/2CardsY19.png
        displayName: Idleon 4th Anniversary -> IdleOn 4th Anniversary
    ~ assets/data/2CardsY2.png
        displayName: Meaning Of Giftmas -> Meaning of Giftmas
    ~ assets/data/2CardsY24.png
        displayName: Idleon 5th Anniversary -> IdleOn 5th Anniversary
    ~ assets/data/CaveBoss9.png
        size: 3048 -> 4981
    ~ assets/data/CaveDoor9.png
        size: 2348 -> 1880
    ~ assets/data/Ccards16.png
        size: 2152 -> 17069
    ~ assets/data/MTXshopPica5.png
        size: 18733 -> 22886
    ~ assets/data/MfaceT169.png
        size: 107 -> 985
    ~ assets/data/MfaceT170.png
        size: 107 -> 1418
    ~ assets/data/MfaceT171.png
        size: 107 -> 1281
    ~ assets/data/MfaceT172.png
        size: 107 -> 1554
    ~ assets/data/MfaceT173.png
        size: 107 -> 1511
    ~ assets/data/PachiShopICON70.png
        size: 144 -> 1227
    ~ assets/data/PachiShopICON71.png
        size: 144 -> 1360
    ~ assets/data/PatchNotesIG.png
        size: 4554 -> 4719
    ~ assets/data/Plat0.png
        size: 20580 -> 91580
    ~ assets/data/Plat114.png
        size: 12420 -> 12804
    ~ assets/data/Plat131.png
        size: 37869 -> 42795
    ~ assets/data/Plat147.png
        size: 13220 -> 15255
    ~ ... and 134 more

CompanionRepo: +4 ~3
    + r0a
    + r0b
    + r0c
    + r0d
    ~ babaMummy
        x1: -53 -> -66
    ~ fm frog
        desc: Thank you for rescuing me from the Fortune Mill! -> Thanks a million for rescuing me from the Fortune Mill!
    ~ w7a12
        bonus: 1 -> 2
        desc: Not officially in the game and may never be -> 3x Resources from Outposts for Royal Guardian
        x1: 0 -> -31
        x3: 0 -> -35
        x5: 100 -> 200

RandoListRepo: ~2
    ~ dcredits_to_rank
        elements: ["0", "4", "10", "18", "28", "40", "70", "110", "160", "230… -> ["0", "4", "10", "18", "28", "40", "70", "110", "160", "230…
    ~ patch_notes
        elements: ["Summer_Event_v1.19", "*The_Summer_Event_is_HERE!_Collect_… -> ["Royal_Guardian_v1.20", "*The_newest_masterclass_is_here,_…

TalentRepo: ~16
    ~ 199
        bonus: +{% chance % +}% range -> +{% chance & +}% range
    ~ 225
        bonus:  -> +{% Resource Collection
        description:  -> Teleports you to the Royal Castle. Also, +{% Resource Colle…
        name:  -> Castle Convene
    ~ 226
        bonus:  -> +{% Resource Collection
        description:  -> Opens the Royal Armory, letting you spend Royal Resources t…
        name:  -> Royal Armory
    ~ 227
        bonus:  -> +0.1 sec duration
        description:  -> Spawn a Guardian Disciple for { sec, who throw daggerangs a…
        name:  -> Guardian Disciple
    ~ 228
        bonus:  -> +{s Orb Duration
        description:  -> The Orb lasts +{ seconds longer, and now gets +2 kills from…
        name:  -> Orb Of Verisimilitude
    ~ 229
        bonus:  -> +{% chance & +} mobs
        description:  -> When D.I. respawns all monsters, there's a {% chance that }…
        name:  -> Regal Intervention
    ~ 230
        bonus:  -> +{x Resource Collection
        description:  -> All outposts get a {x boost to their Resource Collection Ra…
        name:  -> Industrial Politics
    ~ 231
        bonus:  -> +{x Mob Clearing
        description:  -> All forms of clearing mobs to build outposts, via Militia o…
        name:  -> Warbound Politics
    ~ 232
        bonus:  -> +{x Marble Drop Rate
        description:  -> Monsters in outposts drop Marble {x more often
        name:  -> Aesthetic Politics
    ~ 234
        bonus:  -> +{% chance for 2x Orblets
        description:  -> The Orb drops 1 orblet every 1000 kills, with a {% chance t…
        name:  -> Lil' Orblets
    ~ 235
        bonus:  -> {% Cheaper Upg
        description:  -> All Spelunking Shop upgrades are {% cheaper for every total…
        name:  -> Amber Hoard
    ~ 236
        bonus:  -> +{% Max & }x EXP
        description:  -> +{% Max Stamina and }x Spelunking EXP gain. This works on a…
        name:  -> Spelunking Specialty
    ~ 237
        bonus:  -> {x Eff & }% Speed
        description:  -> {x Spelunking Efficiency and +}% Spelunking Speed for findi…
        name:  -> Pit O' Pages
    ~ 238
        bonus:  -> {x G.D. chance
        description:  -> {x higher Grand Discovery Chance in Spelunking. Works on al…
        name:  -> Grand Vein
    ~ 239
        bonus:  -> +{% DR per Grade
        description:  -> +{% Drop Rate per Resource Grade across all worlds.
        name:  -> Graded Rate
    ~ 599
        description: Backup needed? How about {x Tachyon Gain and -} kills neede… -> Backup needed? How about {x Tachyon Gain and } less kills n…

BigFishBonusRepo: +1
    + Advice on Settlement

LegendTalentRepo: ~1
    ~ 6 O'Clock Crystals
        bonusValue: 2000 -> 300
        description: You know how you're guaranteed to spawn $ Crystal Mobs ever… -> }x more Guaranteed Crystal Mobs every day. You currently ge…

ResearchGridBonusRepo: ~1
    ~ 191
        bonus: desc -> Regal Mobs now have a {% chance to give +3 kills for your R…
        name: Name -> Royal Rewards
        x1: 1 -> 4
        x2: 1 -> 10

UpgradeRepo: +15 ~1
    + Amber Supply Swap
    + Amber-Track
    + Doublethink Memory
    + Elixir Memorization
    + Fire Hardhat
    + Manic Discoveries
    + Manic Efficiency
    + Manic Mode
    + Manic POW
    + Maxima-Track
    + Paper Hardhat
    + Royal Hardhat
    + Stamina Trackometer
    + Striped Hardhat
    + The Pink Amber Purposefully-Misleading-Part of the Contract
    ~ Amber Be Here
        costBase: 10000000 -> 1

ZenithMarketRepo: +1 ~1
    + KINGDOMERCIAL
    ~ CLASSY GOGO
        description: }x Class EXP gain, for now... -> }x Class EXP gain
        unlockCost: 25000 -> 10000

```

## 3. LOGIC -- which of the game's rules changed

```
Logic: 1.19 -> test-probe

NEW functions (1)
    RoyalG

REMOVED functions (0)
    none

NEW rules (10)
    RunCodeOfTypeXforThingY.IsRGsuperAllowed
    Spelunk.ElixirMemorizeSlots
    Spelunk.ManicUnlocked
    Spelunk.OverstimBonus2
    Spelunk.OverstimQtyREQ2
    Spelunk.TrackometerUnlocked
    Summoning.AllMasterclassCostReduxPrefix
    Thingies.OrbletMarketBonus
    Thingies.OrbletMarketCost
    Thingies.ZenithAutoEXPchance

REMOVED rules (0)
    none

CHANGED rules (37)
    ArbitraryCode.CrystalSpawn
        added    + (Companions(171 = Armadillo) + CardBonus(14 = + { % Crystal Mob Spawn Chance))
        removed  * (1 + CardBonus(14 = + { % Crystal Mob Spawn Chance) / 100)
    ArbitraryCode.KillPerKill
        added    RoyalG("StatueBon", 2, 0) / 100) * (1 +)
    DamageDealed.Max
        retuned  o  ->  _
        added    0) + Spelunk("ShopUpgBonus", 64)
        added    * (1 + RoyalG("StatueBon", 0, 0) / 100)
        added    Companions(170 = Magician Grub))) * (1 +)
    Dreamstuff.BarFillReq
        removed  round
    DungeonCalc.ArcadeCost
        added    else if t >= 70 then round(max(0.6, 1 - StampBonus("GoldBallz") / 100) * (20 + (10 * save.ArcadeUpg[floor(t)] + pow(save.ArcadeUpg[floor(t)], 1.92))))
    Gallery.PodiumsOwned_Lv4
        added    + min(1, CompLV2(28))
    MaxCapacity.AllCapBonuses
        added    + 30 * CompLV2(2)
    Minehead.CurrencyGain
        added    max(1, RoyalG("OutpostROGbon", 3, 0)) *
        added    + CompLV2(143)
    Minehead.Glimbo_Cost
        retuned  0.2  ->  0.01
    RandomEvent.EventType
        retuned  _ + +  ->  Object.keys(e)
    ResearchStuff.Grid_PTSearned
        added    + 5 * CompLV2(153)
    ResearchStuff.ResearchEXPmulti
        added    + Spelunk("ShopUpgBonus", 63, 0)
        added    + CompLV2(153)) * (1 + 0.15 * CompLV2(54))
        added    * max(1, RoyalG("OutpostROGbon", 1, 0))
    Sailing.BoatArtiMulti
        added    + CompLV2(154)
    Spelunk.AmberDenominator
        added    if Spelunk("ShopUpgBonus", 66, 0) >= 1 then 1000000000000000042420637374017961984 else
    Spelunk.AmberDropChance
        added    1 / (1 + 19 * Spelunk("ShopUpgBonus", 67, 0)) *
    Spelunk.AmberDropChance2nd
        added    1 / (1 + 19 * Spelunk("ShopUpgBonus", 67, 0)) *
        retuned  pb  ->  qb
    Spelunk.AmberGain
        retuned  pb  ->  qb
        added    * (1 + 24 * Spelunk("ShopUpgBonus", 67, 0))
        added    Spelunk("ShopUpgBonus", 60, 0) / 100) * (1 +)
    Spelunk.AmberIndex
        added    if Spelunk("AmberDenominator", 0, 0) == 1000000000000000042420637374017961984 then 4 else
    Spelunk.CavesUnlocked
        retuned  8  ->  9
    Spelunk.GrandDiscoveries_FindChance
        added    * max(1, getbonus2(1, 238, - 1)) * (1 + Spelunk("ShopUpgBonus", 55, 0) / 100)
        retuned  32  ->  43
        retuned  pb  ->  qb
    Spelunk.POW_multi
        retuned  pb  ->  qb
        added    Spelunk("ShopUpgBonus", 54, 0) / 100) * (1 +)
    Spelunk.ShopUpgBonus
        retuned  o  ->  _
        added    _
        removed  u
        retuned  u  ->  o
        retuned  _  ->  r
        retuned  o  ->  r = "" + save.GetPlayersUsernames[r] round(save.DNSM.SpelunkyUpgDN + max(0, i[r].Lv0[19]))
        retuned  o  ->  save.DNSM.SpelunkyUpgDN
        retuned  "" + save.GetPlayersUsernames[_]  ->  r
        retuned  o  ->  round(save.DNSM.SpelunkyUpgDN + max(0, i[r].Lv0[19]))
        retuned  _  ->  r]))) for
        added    s = 0 save.DNSM.SpelunkyUpgDN = 0 o = save.Spelunk[1].length ; s < o) : r = s + + save.DNSM.SpelunkyUpgDN = round(save.DNSM.SpelunkyUpgDN + save.Spelunk[47][r]) save.DNSM.SpelunkyUpgTOT[54] = save.DNSM.SpelunkyUpgTOT[54] * (1 + 5 * save.DNSM.SpelunkyUpgDN / 100) save.DNSM.SpelunkyUpgTOT[55] = save.DNSM.SpelunkyUpgTOT[55] * (1 + 5 * save.DNSM.SpelunkyUpgDN / 100) save.DNSM.SpelunkyUpgTOT[56] = save.DNSM.SpelunkyUpgTOT[56] * (1 + 5 * save.DNSM.SpelunkyUpgDN / 100) save.DNSM.SpelunkyUpgTOT[59] = save.DNSM.SpelunkyUpgTOT[59] * save.Spelunk[4][8] save.DNSM.SpelunkyUpgTOT[60] = save.DNSM.SpelunkyUpgTOT[60] * save.Spelunk[4][8] save.DNSM.SpelunkyUpgTOT[61] = save.DNSM.SpelunkyUpgTOT[61] * save.Spelunk[4][8]
    Spelunk.ShopUpgCost
        retuned  save.DNSM.SpelunkyDN  ->  _
        retuned  o  ->  max(0, getbonus2(1, 235, - 1) * save.DNSM.CalcTalentMAP[235]) / 100) save.DNSM.SpelunkyDN = (_ * (1 / (1 + save.DNSM.MealBonusesS.SplkUpg)))
        added    if t >= 52 : save.DNSM.SpelunkyDN = (10000000 * save.DNSM.SpelunkyDN) if t >= 66 : save.DNSM.SpelunkyDN = (1000000000 * save.DNSM.SpelunkyDN)
    Spelunk.SpelunkingEfficiency
        added    "ShopUpgBonus", 56, 0) / 100) * (1 + Spelunk)
        added    * max(1, Talent(1, 237 = PIT O ' PAGES))
    Spelunk.SpelunkingExpMulti
        added    + Spelunk("ShopUpgBonus", 59, 0)
        added    max(1, getbonus2(2, 236, - 1)) *
    Spelunk.SpelunkingSpeed
        added    + Talent(2, 237 = PIT O ' PAGES)
    Spelunk.StaminaCostMulti
        retuned  pb  ->  qb
        added    * (1 + 29 * save.Spelunk[4][10])
    Spelunk.StaminaMax
        retuned  o  ->  _
        added    Spelunk("ShopUpgBonus", 61, 0) +
        added    + getbonus2(1, 236, - 1)
    Spelunk.StaminaRegenRate
        added    * max(1, RoyalG("OutpostROGbon", 2, 0))
    Summoning.AllMasterclassCostRedux
        retuned  if save.OptionsListAccount[480] <  ->  Summoning("AllMasterclassCostReduxPrefix", 0, 0) * (1 / (1 +))
        retuned  "LegendPTS_bonus", 23  ->  "OrbletMarketBonus", 7
        retuned  then if save.BundlesReceived.bon_p == 1 then 0.05 else 0.2 else if save.BundlesReceived.bon_p == 1 then 0.25 else 1  ->  / 100
    ... and 7 more

unchanged: 960
```

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.19 -> test-probe

NEW art (375)
    assets/data/2CardsZ27.png  (Verminous)
    assets/data/35bg.png
    assets/data/CardsZ27.png  (DONTFILL)
    assets/data/CaveAmber4.png
    assets/data/CaveMainBG9.png
    assets/data/CaveOverstim2.png
    assets/data/CaveRockExit9.png
    assets/data/CaveRocki0.png
    assets/data/CaveRocki1.png
    assets/data/CaveRocki10.png
    assets/data/CaveRocki11.png
    assets/data/CaveRocki12.png
    assets/data/CaveRocki13.png
    assets/data/CaveRocki14.png
    assets/data/CaveRocki2.png
    assets/data/CaveRocki3.png
    assets/data/CaveRocki4.png
    assets/data/CaveRocki5.png
    assets/data/CaveRocki6.png
    assets/data/CaveRocki7.png
    assets/data/CaveRocki8.png
    assets/data/CaveRocki9.png
    assets/data/CaveShopUpg53.png
    assets/data/CaveShopUpg54.png
    assets/data/CaveShopUpg55.png
    assets/data/CaveShopUpg56.png
    assets/data/CaveShopUpg57.png
    assets/data/CaveShopUpg58.png
    assets/data/CaveShopUpg59.png
    assets/data/CaveShopUpg60.png
    assets/data/CaveShopUpg61.png
    assets/data/CaveShopUpg62.png
    assets/data/CaveShopUpg63.png
    assets/data/CaveShopUpg64.png
    assets/data/CaveShopUpg65.png
    assets/data/CaveShopUpg66.png
    assets/data/CaveShopUpg67.png
    assets/data/CaveTile9.png
    assets/data/ChatBoxBOT13.png
    assets/data/ChatBoxBOT14.png
    ... and 335 more

REMOVED art (0)
    none

REDRAWN (153)
    assets/data/CaveBoss9.png  [3,048 -> 4,981 bytes]
    assets/data/CaveDoor9.png  [2,348 -> 1,880 bytes]
    assets/data/Ccards16.png  [2,152 -> 17,069 bytes]
    assets/data/MTXshopPica5.png  [18,733 -> 22,886 bytes]
    assets/data/MfaceT169.png  [107 -> 985 bytes]
    assets/data/MfaceT170.png  [107 -> 1,418 bytes]
    assets/data/MfaceT171.png  [107 -> 1,281 bytes]
    assets/data/MfaceT172.png  [107 -> 1,554 bytes]
    assets/data/MfaceT173.png  [107 -> 1,511 bytes]
    assets/data/PachiShopICON70.png  [144 -> 1,227 bytes]
    assets/data/PachiShopICON71.png  [144 -> 1,360 bytes]
    assets/data/PatchNotesIG.png  [4,554 -> 4,719 bytes]
    assets/data/Plat0.png  [20,580 -> 91,580 bytes]
    assets/data/Plat114.png  [12,420 -> 12,804 bytes]
    assets/data/Plat131.png  [37,869 -> 42,795 bytes]
    assets/data/Plat147.png  [13,220 -> 15,255 bytes]
    assets/data/Plat157.png  [31,845 -> 31,774 bytes]
    assets/data/Plat196.png  [323,216 -> 145,826 bytes]
    assets/data/Plat2.png  [4,978 -> 46,585 bytes]
    assets/data/Plat72.png  [4,676 -> 4,750 bytes]
    assets/data/TournyBG.png  [10,778 -> 11,122 bytes]
    assets/data/TournyBracket0.png  [10,778 -> 11,128 bytes]
    assets/data/TournyBracket1.png  [10,770 -> 11,079 bytes]
    assets/data/TournyBracket2.png  [10,797 -> 11,106 bytes]
    assets/data/TournyBracket3.png  [10,769 -> 11,115 bytes]
    assets/data/TournyBracket4.png  [10,813 -> 11,133 bytes]
    assets/data/TournyLeaderboard0.png  [5,740 -> 5,397 bytes]
    assets/data/TournyLeaderboard1.png  [5,523 -> 5,175 bytes]
    assets/data/TournyLeaderboard2.png  [5,869 -> 5,523 bytes]
    assets/data/TournyLeaderboard3.png  [5,922 -> 5,553 bytes]
    assets/data/TournyLeaderboard4.png  [5,880 -> 5,488 bytes]
    assets/data/TournyMatchBG0_0.png  [35,675 -> 43,873 bytes]
    assets/data/TournyPetMart.png  [13,503 -> 13,508 bytes]
    assets/data/TournyTitle.png  [10,560 -> 10,561 bytes]
    assets/data/UIMap4b.png  [7,239 -> 7,017 bytes]
    assets/data/UISkillIcon225.png  (Castle Convene)  [106 -> 3,463 bytes]
    assets/data/UISkillIcon226.png  (Royal Armory)  [106 -> 2,541 bytes]
    assets/data/UISkillIcon227.png  (Guardian Disciple)  [106 -> 2,577 bytes]
    assets/data/UISkillIcon228.png  (Orb Of Verisimilitude)  [106 -> 2,306 bytes]
    assets/data/UISkillIcon229.png  (Regal Intervention)  [106 -> 2,554 bytes]
    ... and 113 more

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (40)
    RAupg                        84
    RGres                        80
    font-                        60
    RGresB                       50
    scene-                       21
    CaveRocki                    15
    CaveShopUpg                  15
    UISkillIcon                  15
    Dung_Rank                    11
    Plat                         9
    RGshard                      8
    UImap                        8
    UIbuttons                    8
    sprite-673-                  6
    TournyDivR                   5
    sprite-2-                    5
    MfaceT                       5
    TournyBracket                5
    TournyLeaderboard            5
    Sushi                        4
    ChatBoxBOT                   3
    ChatBoxMID                   3
    ChatBoxTop                   3
    EquipmentRingsChat           3
    RGfence_                     3
    RGfencea                     3
    RGfenceb                     3
    RGmapB                       3
    TournyRankR                  3
    EquipmentCape                2
    Plat144_                     2
    RGstatBG                     2
    TournyMatchBG1_              2
    TournyMatchBG2_              2
    TournyPetMart                2
    sprite-574-                  2
    sprite-576-                  2
    PachiShopICON                2
    UImapbg                      2
    sprite-32-                   2

unchanged: 17783
```
