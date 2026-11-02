# FarmingStuffs

43 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AttemptMegacropGrowth](#attemptmegacropgrowth)
- [BasketUpgQTY](#basketupgqty)
- [BeanTradeQTY](#beantradeqty)
- [CropsBonusValue](#cropsbonusvalue)
- [CropSCbonMulti](#cropscbonmulti)
- [CropSCbonus](#cropscbonus)
- [CropsFound](#cropsfound)
- [CropsOnVine](#cropsonvine)
- [CropType](#croptype)
- [ExoticBonusQTY](#exoticbonusqty)
- [ExoticLVQTY](#exoticlvqty)
- [ExoticOrganicsLEFT](#exoticorganicsleft)
- [ExoticPurchasesAllowed](#exoticpurchasesallowed)
- [FarmingEXP](#farmingexp)
- [GrowthRate](#growthrate)
- [GrowthReq](#growthreq)
- [LandRank5thColumnMaxLV](#landrank5thcolumnmaxlv)
- [LandRankEXPmulti](#landrankexpmulti)
- [LandRankUpgBonusTOTAL](#landrankupgbonustotal)
- [LankRankEXPreq](#lankrankexpreq)
- [LankRankPTSleft](#lankrankptsleft)
- [LankRankUpgBonus](#lankrankupgbonus)
- [MarketCostQTY](#marketcostqty)
- [MarketCostType](#marketcosttype)
- [MarketMaxLV](#marketmaxlv)
- [MarketUpgUnlocked](#marketupgunlocked)
- [MedalSeedsAvailable](#medalseedsavailable)
- [NewPlotUnlocked](#newplotunlocked)
- [NextCropChance](#nextcropchance)
- [NextCropChanceDENOM](#nextcropchancedenom)
- [NextOGchance](#nextogchance)
- [NumberOfBigStickers](#numberofbigstickers)
- [OGmulti](#ogmulti)
- [OGunlocked](#ogunlocked)
- [PCTofExoticPurchasesFREE](#pctofexoticpurchasesfree)
- [PlotOwned](#plotowned)
- [PlotRankGain](#plotrankgain)
- [StickerBonus](#stickerbonus)
- [StickerDMGmulti](#stickerdmgmulti)
- [StickerOdds](#stickerodds)
- [StickerOddsMulti](#stickeroddsmulti)
- [StickersPerRow](#stickersperrow)
- [TotalStickers](#totalstickers)

---

### AttemptMegacropGrowth

**Inputs:** `t`, `i`

```python
if ResearchStuff("FarmingStickersUnlocked", 0, 0) == 1
    and randomFloat() < FarmingStuffs("StickerOdds", t, 0) * max(1, i) then 1 else 0
```

**Uses:** `FarmingStuffs`, `ResearchStuff`  

### BasketUpgQTY

**Inputs:** `t`, `i`

```python
PixelHelperActor_value = save.PixelHelperActor[24].ActorEvents_623._GenINFO[71][round(floor(i
  / 2) + floor(i / 7))]
FarmUpg_entry = save.FarmUpg[round(2 + i + 8)]
return if t == 0 then save.FarmUpg[round(2 + i + 8 * min(1, t))]
    * CustomLists.MarketInfo[round(i
      + 8 * min(1, t))][8] else if t == 99 then if i == 7 then 1
      + FarmUpg_entry
    * CustomLists.MarketInfo[round(i + 8)][8] * PixelHelperActor_value
    / 100 else if i == 1 then max(1, FarmingStuffs("BasketUpgQTY", 99, 7))
    * pow(1 + FarmUpg_entry * CustomLists.MarketInfo[round(i + 8)][8]
      / 100, PixelHelperActor_value) else if i == 5 then if FarmUpg_entry >= 1 then 1 else 0
    else max(1, FarmingStuffs("BasketUpgQTY", 99, 7))
    * (1 + FarmUpg_entry * CustomLists.MarketInfo[round(i + 8)][8]
      * PixelHelperActor_value / 100) else if i == 1 or i == 3
    then 1 + save.FarmUpg[round(2 + i + 8 * t)]
    * CustomLists.MarketInfo[round(i + 8 * t)][8]
    / 100 else save.FarmUpg[round(2 + i + 8 * t)]
    * CustomLists.MarketInfo[round(i + 8 * t)][8]
```

**Uses:** `FarmingStuffs`  
**Reads:** `CustomLists`, `FarmUpg`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### BeanTradeQTY

```python
cache.DNSM.FarmiBeanDN = 0
e = save.FarmCrop
t = keys(e)
o = len(t)
u = 0
while u < o:
    h = t[u++]
    e = cache.DNSM
    e.FarmiBeanDN2 = h
    for index in range(len(CustomLists.SeedInfo)):
        if cache.DNSM.FarmiBeanDN2 <= CustomLists.SeedInfo[index][3]:
            e = cache.DNSM
            e.FarmiBeanDN = cache.DNSM.FarmiBeanDN
              + save.FarmCrop[str(h)] * pow(2.5, index)
                * pow(
                    1.08,
                    cache.DNSM.FarmiBeanDN2
                    - CustomLists.SeedInfo[index][2]
                )
            break
return pow(cache.DNSM.FarmiBeanDN, 0.5)
    * (1 + FarmingStuffs("BasketUpgQTY", 0, 6) / 100)
    * (
        1
        + (
            25 * Ninja("EmporiumBonus", 15, 0)
            + 5 * AchieveStatus(363 = Crop Flooding)
            + FarmingStuffs("ExoticBonusQTY", 16, 0)
            + FarmingStuffs("ExoticBonusQTY", 17, 0)
            + FarmingStuffs("ExoticBonusQTY", 18, 0)
            + Summoning("VaultUpgBonus", 85, 0)
        ) / 100
    )
    * (1 + FarmingStuffs("ExoticBonusQTY", 19, 0) / 100)
    * (1 + FarmingStuffs("ExoticBonusQTY", 20, 0) / 100)
```

**Uses:** `AchieveStatus`, `FarmingStuffs`, `Ninja`, `Summoning`  
**Reads:** `CustomLists`, `DNSM`, `FarmCrop`  

**Engine residue:** `post-increment`, `uncounted-loop`

### CropsBonusValue

**Inputs:** `t`, `i`

```python
if i == 69420
    then min(
        10000
        * (
            1
            + (
                FarmingStuffs("ExoticBonusQTY", 23, 0)
                + FarmingStuffs("ExoticBonusQTY", 24, 0)
                + FarmingStuffs("ExoticBonusQTY", 25, 0)
            ) / 100
        ),
        round(
            (1 + FarmingStuffs("LandRankUpgBonusTOTAL", 1, 0) / 100)
            * max(1, FarmingStuffs("BasketUpgQTY", 99, 6))
            * (
                1
                + (
                    FarmingStuffs("LankRankUpgBonus", 1, 0)
                    * save.FarmRank[0][floor(t)]
                    + Summoning("VotingBonusz", 29, 0)
                ) / 100
            )
        )
    )
    else min(
        10000
        * (
            1
            + (
                FarmingStuffs("ExoticBonusQTY", 23, 0)
                + FarmingStuffs("ExoticBonusQTY", 24, 0)
                + FarmingStuffs("ExoticBonusQTY", 25, 0)
            ) / 100
        ),
        round(
            max(
                1,
                floor(
                    1 + randomFloat()
                    + (
                        FarmingStuffs("BasketUpgQTY", 0, 5)
                        + FarmingStuffs("ExoticBonusQTY", 28, 0)
                        + FarmingStuffs("ExoticBonusQTY", 29, 0)
                    ) / 100
                )
            )
            * (1 + FarmingStuffs("LandRankUpgBonusTOTAL", 1, 0) / 100)
            * max(1, FarmingStuffs("BasketUpgQTY", 99, 6))
            * (
                1
                + (
                    FarmingStuffs("LankRankUpgBonus", 1, 0)
                    * save.FarmRank[0][floor(t)]
                    + Summoning("VotingBonusz", 29, 0)
                ) / 100
            )
        )
    )
```

**Uses:** `FarmingStuffs`, `Summoning`  
**Reads:** `FarmRank`  

### CropSCbonMulti

```python
(1 + MainframeBonus(17) / 100)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 22, 0)
            + FarmingStuffs("ExoticBonusQTY", 40, 0)
            + Summoning("VaultUpgBonus", 79, 0)
        ) / 100
    )
```

**Uses:** `FarmingStuffs`, `MainframeBonus`, `Summoning`  

### CropSCbonus

**Inputs:** `t`

```python
if t == 0 and Ninja("EmporiumBonus", 27, 0) == 1:
    return 20
        * round(len(save.FarmCrop))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 1 and Ninja("EmporiumBonus", 24, 0) == 1:
    return pow(1.02, round(len(save.FarmCrop)))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 2 and Ninja("EmporiumBonus", 25, 0) == 1:
    return 8
        * round(len(save.FarmCrop))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 3 and Ninja("EmporiumBonus", 26, 0) == 1:
    return pow(1.1, round(len(save.FarmCrop)))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 4 and Ninja("EmporiumBonus", 23, 0) == 1:
    return 15
        * round(len(save.FarmCrop))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 5 and Ninja("EmporiumBonus", 28, 0) == 1:
    return 7
        * round(len(save.FarmCrop))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 6 and Ninja("EmporiumBonus", 29, 0) == 1:
    return 0.1
        * round(len(save.FarmCrop))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 7 and Ninja("EmporiumBonus", 38, 0) == 1:
    return round(max(0, len(save.FarmCrop) - 100))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 8 and Ninja("EmporiumBonus", 40, 0) == 1:
    return 5
        * round(max(0, len(save.FarmCrop) - 200))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
elif t == 9 and Ninja("EmporiumBonus", 44, 0) == 1:
    return round(max(0, floor((len(save.FarmCrop) - 200) / 10)))
        * FarmingStuffs("CropSCbonMulti", 0, 0)
else:
    return 0
```

**Uses:** `FarmingStuffs`, `Ninja`  
**Reads:** `FarmCrop`  

### CropsFound

```python
len(save.FarmCrop)
```

**Reads:** `FarmCrop`  

### CropsOnVine

```python
floor(
    1 + randomFloat()
    + (
        FarmingStuffs("BasketUpgQTY", 0, 1)
        + 20 * save.GemItemsPurchased[139]
        + FarmingStuffs("ExoticBonusQTY", 31, 0)
        + FarmingStuffs("ExoticBonusQTY", 32, 0)
        + FarmingStuffs("ExoticBonusQTY", 33, 0)
    ) / 100
)
```

**Uses:** `FarmingStuffs`  
**Reads:** `GemItemsPurchased`  

### CropType

**Inputs:** `t`

```python
round(
    CustomLists.SeedInfo[floor(max(0, save.FarmPlot[floor(t)][0]))][2]
    + save.FarmPlot[floor(t)][2]
)
```

**Reads:** `CustomLists`, `FarmPlot`  

### ExoticBonusQTY

**Inputs:** `t`

```python
if cache.DNSM.ExoticFarmBon is not set or t == -1:
    cache.DNSM.ExoticFarmBon = []
    cache.DNSM.ExoticFarmDN = 0
    for index in range(80): # walks save.FarmUpg[20..99 = Exotic Market levels]
        cache.DNSM.ExoticFarmDN += ceil(save.FarmUpg[round(20 + index)])
        if CustomLists.MarketExoticInfo[index][4] == 1:
            cache.DNSM.ExoticFarmBon.push(
                CustomLists.MarketExoticInfo[index][3]
                * (
                    save.FarmUpg[round(20 + index)]
                    / (1000 + save.FarmUpg[round(20 + index)])
                )
            )
        else:
            cache.DNSM.ExoticFarmBon.push(
                CustomLists.MarketExoticInfo[index][3]
                * save.FarmUpg[round(20 + index)]
            )
        if index in save.Spelunk[50]:
            cache.DNSM.ExoticFarmBon[index] = 2 * cache.DNSM.ExoticFarmBon[index]
        if index == 39:
            cache.DNSM.ExoticFarmBon[index] = min(50, cache.DNSM.ExoticFarmBon[index])
    cache.DNSM.ExoticFarmBon.push(cache.DNSM.ExoticFarmDN)
    if cache.DNSM.ExoticFarmDN is set:
        deletee.ExoticFarmDN
return if t == -1 then 0 else if t == 99
    then cache.DNSM.ExoticFarmBon[80]
    else cache.DNSM.ExoticFarmBon[floor(t)]
```

**Uses:** `push`  
**Reads:** `CustomLists`, `DNSM`, `FarmUpg`, `Spelunk`  

### ExoticLVQTY

**Inputs:** `t`, `i`

```python
if i in save.Spelunk[50]
    then ceil(
        1.5 * (Log2(t) / 2 + getLOG(t))
        * (1 + FarmingStuffs("ExoticBonusQTY", 38, 0) / 100)
        * (1 + Thingies("LegendPTS_bonus", 8, 0) / 100)
    )
    else ceil(
        (Log2(t) / 2 + getLOG(t))
        * (1 + FarmingStuffs("ExoticBonusQTY", 38, 0) / 100)
        * (1 + Thingies("LegendPTS_bonus", 8, 0) / 100)
    )
```

**Uses:** `FarmingStuffs`, `Log2`, `Thingies`, `getLOG`  
**Reads:** `Spelunk`  

### ExoticOrganicsLEFT

```python
round(
    MenagerieStuff("OrganicLabelOwned", 0, 0)
    - len(save.Spelunk[50])
)
```

**Uses:** `MenagerieStuff`  
**Reads:** `Spelunk`  

### ExoticPurchasesAllowed

```python
round(
    4
    + Minehead("BonusQTY", 8, 0)
    + 8 * Summoning("EventShopOwned", 43, 0)
    + SushiStuff("RoG_BonusQTY", 33, 0)
    + 3 * Dreamstuff("CloudBonus", 66)
    + JellyOperation("RoG_BonusQTY", 34, 0)
)
```

**Uses:** `Dreamstuff`, `JellyOperation`, `Minehead`, `Summoning`, `SushiStuff`  

### FarmingEXP

```python
max(1, FarmingStuffs("BasketUpgQTY", 99, 4))
    * SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            FarmingStuffs("BasketUpgQTY", 0, 3)
            + GamingStatType("MSA_Bonus", 6, 0)
            + 25 * RiftStuff("RiftSkillBonus,15", 0)
            + MealBonus("zFarmExp")
            + ArcadeBonus(36 = +{% Farming EXP)
            + FarmingStuffs("ExoticBonusQTY", 21, 0)
            + Summoning("VaultUpgBonus", 77, 0)
        ) / 100
    )
    * (1 + FarmingStuffs("ExoticBonusQTY", 22, 0) / 100)
    * (1 + Summoning("WinBonus", 8, 0) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials["6FarmEXP"]
            + (
                ArbitraryCode("StatueBonusGiven25")
                + 2 * RunCodeOfTypeXforThingY("CardLv", "w6b2")
                + Ninja("PristineBon", 9, 0)
            )
            + MainframeBonus(16)
            + cache.DNSM.StarSigns[66]
            + GuildBonuses(14 = Skilley Skillet)
            + 10 * AchieveStatus(360 = Science Undergrad)
            + 15 * AchieveStatus(356 = Major Overgrowth)
            + Summoning("VotingBonusz", 29, 0)
        ) / 100
    )
    * (
        1
        + (
            Breeding("ShinyBonusS", "Nah", 24, -1) + 2
            * save.Tasks[2][5][2]
        ) / 100
    )
    * (1 + FarmingStuffs("LandRankUpgBonusTOTAL", 4, 0) / 100)
    * (1 + getbonus2(1, 206, -1) / 100)
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `FarmingStuffs`, `GamingStatType`, `GuildBonuses`, `MainframeBonus`, `MealBonus`, `Ninja`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `Summoning`, `getbonus2`  
**Reads:** `DNSM`, `Tasks`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)

### GrowthRate

```python
max(1, FarmingStuffs("BasketUpgQTY", 99, 2))
    * (
        1
        + (
            FarmingStuffs("BasketUpgQTY", 0, 2)
            + cache.DNSM.AlchVials["6FarmSpd"]
            + FarmingStuffs("ExoticBonusQTY", 30, 0)
        ) / 100
    )
    * (1 + Summoning("WinBonus", 2, 0) / 100)
```

**Uses:** `FarmingStuffs`, `Summoning`  
**Reads:** `DNSM`  

### GrowthReq

**Inputs:** `t`

```python
if save.FarmPlot[floor(t)][0] == 6 then 25200
    * FarmingStuffs("GrowthRate", 0, 0) else 14400
    * pow(1.5, save.FarmPlot[floor(t)][0])
```

**Uses:** `FarmingStuffs`  
**Reads:** `FarmPlot`  

### LandRank5thColumnMaxLV

```python
round(
    1
    + (
        Summoning("GrimoireUpgBonus", 9, 0)
        + ceil(FarmingStuffs("ExoticBonusQTY", 15, 0))
    )
    + Thingies("LegendPTS_bonus", 3, 0)
)
```

**Uses:** `FarmingStuffs`, `Summoning`, `Thingies`  

### LandRankEXPmulti

```python
FarmingStuffs("PlotRankGain", 0, 0)
```

**Uses:** `FarmingStuffs`  

### LandRankUpgBonusTOTAL

**Inputs:** `t`

```python
if t == 0:
    return (1 + FarmingStuffs("LankRankUpgBonus", 3, 0) / 100)
        * (1 + FarmingStuffs("LankRankUpgBonus", 10, 0) / 100)
        * (1 + FarmingStuffs("LankRankUpgBonus", 15, 0) / 100)
elif t == 1:
    return FarmingStuffs("LankRankUpgBonus", 8, 0)
      + FarmingStuffs("LankRankUpgBonus", 17, 0)
elif t == 2:
    return FarmingStuffs("LankRankUpgBonus", 6, 0)
      + FarmingStuffs("LankRankUpgBonus", 13, 0)
elif t == 3:
    return FarmingStuffs("LankRankUpgBonus", 7, 0)
      + (FarmingStuffs("LankRankUpgBonus", 11, 0)
      + FarmingStuffs("LankRankUpgBonus", 18, 0))
elif t == 4:
    return FarmingStuffs("LankRankUpgBonus", 5, 0)
      + (FarmingStuffs("LankRankUpgBonus", 12, 0)
      + FarmingStuffs("LankRankUpgBonus", 16, 0))
else:
    return 1
```

**Uses:** `FarmingStuffs`  

### LankRankEXPreq

**Inputs:** `t`

```python
(
    7 * save.FarmRank[0][floor(t)]
    + 25 * floor(save.FarmRank[0][floor(t)] / 5) + 10
)
    * pow(1.11, save.FarmRank[0][floor(t)])
```

**Reads:** `FarmRank`  

### LankRankPTSleft

```python
cache.DNSM.FarmiDNm = 0
for i in range(36):
    cache.DNSM.FarmiDNm = round(
        cache.DNSM.FarmiDNm
        + save.FarmRank[0][i]
    )
for i in range(20):
    cache.DNSM.FarmiDNm = round(
        cache.DNSM.FarmiDNm
        - save.FarmRank[2][i]
    )
return cache.DNSM.FarmiDNm
```

**Reads:** `DNSM`, `FarmRank`  

### LankRankUpgBonus

**Inputs:** `t`

```python
if t in (4, 9, 14, 19) then max(1, getbonus2(1, 207, -1))
    * (1 + FarmingStuffs("ExoticBonusQTY", 14, 0) / 100)
    * CustomLists.NinjaInfo[36 = LankRankUpgBonus][floor(t)]
    * save.FarmRank[2][floor(t)]
    else max(1, getbonus2(1, 207, -1))
    * (1 + FarmingStuffs("ExoticBonusQTY", 14, 0) / 100)
    * (
        1.7
        * CustomLists.NinjaInfo[36 = LankRankUpgBonus][floor(t)]
        * save.FarmRank[2][floor(t)]
        / (save.FarmRank[2][floor(t)] + 80)
    )
```

**Uses:** `FarmingStuffs`, `getbonus2`  
**Reads:** `CustomLists`, `FarmRank`  

### MarketCostQTY

**Inputs:** `t`, `i`

```python
cache.DNSM.FarmiDNmcqty = max(
    0.001, 1
    - Thingies("EmperorBon", 2, 0)
    / (Thingies("EmperorBon", 2, 0) + 100)
)
    * CustomLists.MarketInfo[round(i + 8 * t)][4]
    * pow(
        CustomLists.MarketInfo[round(i + 8 * t)][5],
        save.FarmUpg[round(2 + i + 8 * t)]
    )
if t == 0:
    cache.DNSM.FarmiDNmcqty *= max(0.1, 1
      - FarmingStuffs("ExoticBonusQTY", 34, 0)
      / 100)
        * max(0.1, 1 - FarmingStuffs("ExoticBonusQTY", 35, 0) / 100)
if t == 1:
    cache.DNSM.FarmiDNmcqty *= max(0.1, 1
      - FarmingStuffs("ExoticBonusQTY", 36, 0)
      / 100)
        * max(0.1, 1 - FarmingStuffs("ExoticBonusQTY", 37, 0) / 100)
return if cache.DNSM.FarmiDNmcqty < 100000000
    then floor(cache.DNSM.FarmiDNmcqty)
    else cache.DNSM.FarmiDNmcqty
```

**Uses:** `FarmingStuffs`, `Thingies`  
**Reads:** `CustomLists`, `DNSM`, `FarmUpg`  

### MarketCostType

**Inputs:** `t`, `i`

```python
if i == 0 and t == 0:
    temp = CustomLists.MarketInfo[0 = MarketCostType][2]
      + CustomLists.MarketInfo[0 = MarketCostType][3]
        * (
            save.FarmUpg[2]
            + 2 * floor(save.FarmUpg[2] / 3)
            + floor(save.FarmUpg[2] / 4)
        )
elif t == 3:
    temp = CustomLists.MarketExoticInfo[floor(save.PixelHelperActor[24].ActorEvents_623._GenINFO[181][floor(i)])][2]
else:
    temp = CustomLists.MarketInfo[round(i + 8 * t)][2]
      + CustomLists.MarketInfo[round(i + 8 * t)][3]
        * save.FarmUpg[round(2 + i + 8 * t)]
cache.DNSM.FarmiDNmct = temp
return if cache.DNSM.FarmiDNmct < 100000000
    then floor(cache.DNSM.FarmiDNmct)
    else cache.DNSM.FarmiDNmct
```

**Reads:** `CustomLists`, `DNSM`, `FarmUpg`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### MarketMaxLV

**Inputs:** `t`, `i`

```python
if i == 0 or t == 1 and i == 5
    then floor(CustomLists.MarketInfo[round(i + 8 * t)][7])
    else floor(
        ResearchStuff("Grid_Bonus", 171, 0)
        + CustomLists.MarketInfo[round(i + 8 * t)][7]
    )
```

**Uses:** `ResearchStuff`  
**Reads:** `CustomLists`  

### MarketUpgUnlocked

**Inputs:** `t`

```python
if t == 3:
    return 8
cache.DNSM.FarmiDN = 8
for index in range(8):
    if FarmingStuffs("CropsFound", 1, 0) < CustomLists.MarketInfo[round(index + 8 * t)][6]:
        cache.DNSM.FarmiDN = index
        break
return cache.DNSM.FarmiDN
```

**Uses:** `FarmingStuffs`  
**Reads:** `CustomLists`, `DNSM`  

### MedalSeedsAvailable

```python
min(50, Spelunk("DoWeHaveLoreN1", 3, 0))
```

**Uses:** `Spelunk`  

### NewPlotUnlocked

```python
0
```

### NextCropChance

**Inputs:** `t`

```python
Lv0_entry = save.Lv0[16]
if Lv0_entry < 2:
    return 0
elif t == 99:
    return (1 + FarmingStuffs("BasketUpgQTY", 0, 4) / 100)
        * (1 + Summoning("WinBonus", 10, 0) / 100)
        * (1 + Holes("LampBonuses", 2, 0) / 100)
        * (1 + SushiStuff("RoG_BonusQTY", 35, 0) / 100)
        * (1 + cache.DNSM.AlchBubbles.W10AllCharz / 100)
        * (1 + cache.DNSM.AlchBubbles.Y6 / 100)
        * (1 + cache.DNSM.AlchVials["6FarmEvo"] / 100)
        * (1 + 50 * RunCodeOfTypeXforThingY("CardLv", "w7b5") / 100)
        * (1 + MealBonus("zCropEvo") / 100)
        * (1 + Summoning("VaultUpgBonus", 78, 0) / 100)
        * (1 + Holes("MonumentROGbonuses", 2, 4) / 100)
        * (1 + StampBonus("CropEvo") / 100)
        * (1 + Summoning("GrimoireUpgBonus", 14, 0) / 100)
        * (
            1
            + MealBonus("zCropEvoSumm")
            * ceil((save.Lv0[18] + 1) / 50) / 100
        )
        * (1 + 5 * AchieveStatus(355 = Lil' Overgrowth) / 100)
        * max(1, RandomEvent("KillroyBonuses", 1, 0))
        * max(1, FarmingStuffs("BasketUpgQTY", 99, 1))
        * (1 + 15 * RiftStuff("RiftSkillBonus,15", 1) / 100)
        * (1 + cache.DNSM.StarSigns[65] * Lv0_entry / 100)
        * max(1, FarmingStuffs("LandRankUpgBonusTOTAL", 0, 0))
        * max(1, getbonus2(1, 205, -1))
        * (
            1
            + (
                FarmingStuffs("LankRankUpgBonus", 0, 0)
                * save.FarmRank[0][0]
                + Summoning("VotingBonusz", 29, 0)
            ) / 100
        )
        * (1 + FarmingStuffs("ExoticBonusQTY", 0, 0) / 100)
        * (1 + Minehead("Button_Bonuses", 5, 0) / 100)
        * (1 + FarmingStuffs("ExoticBonusQTY", 1, 0) / 100)
        * (1 + FarmingStuffs("StickerBonus", 4, 0) / 100)
        * (1 + FarmingStuffs("ExoticBonusQTY", 2, 0) / 100)
        * (1 + FarmingStuffs("ExoticBonusQTY", 3, 0) / 100)
        * (
            1
            + (
                max(0, Lv0_entry - 50) * FarmingStuffs("ExoticBonusQTY", 4, 0)
                + max(0, Lv0_entry - 100) * FarmingStuffs("ExoticBonusQTY", 5, 0)
                + max(0, Lv0_entry - 150) * FarmingStuffs("ExoticBonusQTY", 6, 0)
                + max(0, Lv0_entry - 200) * FarmingStuffs("ExoticBonusQTY", 7, 0)
                + max(0, Lv0_entry - 250) * FarmingStuffs("ExoticBonusQTY", 8, 0)
            ) / 100
        )
elif FarmingStuffs("CropType", t, 0) == CustomLists.SeedInfo[floor(save.FarmPlot[floor(t)][0])][3]:
    return 0
else:
    return (1 + FarmingStuffs("BasketUpgQTY", 0, 4) / 100)
        * (1 + Summoning("WinBonus", 10, 0) / 100)
        * (1 + Holes("LampBonuses", 2, 0) / 100)
        * (1 + SushiStuff("RoG_BonusQTY", 35, 0) / 100)
        * (1 + cache.DNSM.AlchBubbles.W10AllCharz / 100)
        * (1 + cache.DNSM.AlchBubbles.Y6 / 100)
        * (1 + cache.DNSM.AlchVials["6FarmEvo"] / 100)
        * (1 + 50 * RunCodeOfTypeXforThingY("CardLv", "w7b5") / 100)
        * (1 + MealBonus("zCropEvo") / 100)
        * (1 + Summoning("VaultUpgBonus", 78, 0) / 100)
        * (1 + Holes("MonumentROGbonuses", 2, 4) / 100)
        * (1 + StampBonus("CropEvo") / 100)
        * (1 + Summoning("GrimoireUpgBonus", 14, 0) / 100)
        * (
            1
            + MealBonus("zCropEvoSumm")
            * ceil((save.Lv0[18] + 1) / 50) / 100
        )
        * (1 + 5 * AchieveStatus(355 = Lil' Overgrowth) / 100)
        * max(1, RandomEvent("KillroyBonuses", 1, 0))
        * max(1, FarmingStuffs("BasketUpgQTY", 99, 1))
        * (1 + 15 * RiftStuff("RiftSkillBonus,15", 1) / 100)
        * (1 + cache.DNSM.StarSigns[65] * Lv0_entry / 100)
        * max(1, FarmingStuffs("LandRankUpgBonusTOTAL", 0, 0))
        * max(1, getbonus2(1, 205, -1))
        * (
            1
            + (
                FarmingStuffs("LankRankUpgBonus", 0, 0)
                * save.FarmRank[0][floor(t)]
                + Summoning("VotingBonusz", 29, 0)
            ) / 100
        )
        * (1 + FarmingStuffs("ExoticBonusQTY", 0, 0) / 100)
        * (1 + Minehead("Button_Bonuses", 5, 0) / 100)
        * (1 + FarmingStuffs("ExoticBonusQTY", 1, 0) / 100)
        * (1 + FarmingStuffs("StickerBonus", 4, 0) / 100)
        * (1 + FarmingStuffs("ExoticBonusQTY", 2, 0) / 100)
        * (1 + FarmingStuffs("ExoticBonusQTY", 3, 0) / 100)
        * (
            1
            + (
                max(0, Lv0_entry - 50) * FarmingStuffs("ExoticBonusQTY", 4, 0)
                + max(0, Lv0_entry - 100) * FarmingStuffs("ExoticBonusQTY", 5, 0)
                + max(0, Lv0_entry - 150) * FarmingStuffs("ExoticBonusQTY", 6, 0)
                + max(0, Lv0_entry - 200) * FarmingStuffs("ExoticBonusQTY", 7, 0)
                + max(0, Lv0_entry - 250) * FarmingStuffs("ExoticBonusQTY", 8, 0)
            ) / 100
        )
        * save.PixelHelperActor[24].ActorEvents_623._GenINFO[68][floor(save.FarmPlot[floor(t)][0])]
        * pow(
            FarmingStuffs(
                "NextCropChanceDENOM",
                CustomLists.SeedInfo[floor(save.FarmPlot[floor(t)][0])][6], 0
            ),
            save.FarmPlot[floor(t)][2]
        )
```

**Uses:** `AchieveStatus`, `FarmingStuffs`, `Holes`, `MealBonus`, `Minehead`, `RandomEvent`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `StampBonus`, `Summoning`, `SushiStuff`, `getbonus2`  
**Reads:** `CustomLists`, `DNSM`, `FarmPlot`, `FarmRank`, `Lv0`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### NextCropChanceDENOM

**Inputs:** `t`

```python
if t == 0.00006942 then 1 / pow(10, 110) else t
```

### NextOGchance

**Inputs:** `t`

```python
pow(0.4, save.FarmPlot[floor(t)][5] + 1)
    * max(1, FarmingStuffs("BasketUpgQTY", 1, 3))
    * (1 + Ninja("PristineBon", 11, 0) / 100)
    * (1 + cache.DNSM.StarSigns[67] / 100)
    * (1 + 2 * save.Tasks[2][5][2] / 100)
    * (1 + 15 * AchieveStatus(365 = Big Time Land Owner) / 100)
    * (1 + FarmingStuffs("LandRankUpgBonusTOTAL", 3, 0) / 100)
    * (1 + FarmingStuffs("ExoticBonusQTY", 26, 0) / 100)
    * (1 + FarmingStuffs("ExoticBonusQTY", 27, 0) / 100)
```

**Uses:** `AchieveStatus`, `FarmingStuffs`, `Ninja`  
**Reads:** `DNSM`, `FarmPlot`, `Tasks`  

### NumberOfBigStickers

```python
7
```

### OGmulti

**Inputs:** `t`

```python
min(1000000000, max(1, pow(2, save.FarmPlot[floor(t)][5])))
```

**Reads:** `FarmPlot`  

### OGunlocked

```python
if save.FarmUpg[10] >= 1 then 1 else 0
```

**Reads:** `FarmUpg`  

### PCTofExoticPurchasesFREE

```python
min(80, 30 * Summoning("EventShopOwned", 43, 0))
  + min(25, 25 * Minehead("BonusQTY", 8, 0))
```

**Uses:** `Minehead`, `Summoning`  

### PlotOwned

```python
round(min(36, 1 + (FarmingStuffs("BasketUpgQTY", 0, 0)
  + (save.GemItemsPurchased[135] + min(3, save.Tasks[2][5][2])))))
```

**Uses:** `FarmingStuffs`  
**Reads:** `GemItemsPurchased`, `Tasks`  

### PlotRankGain

```python
(1 + MenagerieStuff("BoostQTY", 19, 0) / 100)
    * (1 + getbonus2(1, 206, -1) / 100)
    * (
        1
        + (
            FarmingStuffs("BasketUpgQTY", 0, 7)
            + (
                FarmingStuffs("ExoticBonusQTY", 9, 0)
                + FarmingStuffs("ExoticBonusQTY", 10, 0)
            )
            + FarmingStuffs("ExoticBonusQTY", 11, 0)
        ) / 100
    )
    * (1 + FarmingStuffs("ExoticBonusQTY", 12, 0) / 100)
    * (1 + FarmingStuffs("ExoticBonusQTY", 13, 0) / 100)
```

**Uses:** `FarmingStuffs`, `MenagerieStuff`, `getbonus2`  

### StickerBonus

**Inputs:** `t`, `i`

```python
if t != 1 and t != 2
    or not (
        i == 99
        and MenagerieStuff("UnlockOwned", 22, 0) == 1 or i == 100
        and MenagerieStuff("UnlockOwned", 22, 0) == 0
    )
    then (
        1
        + (
            ResearchStuff("Grid_Bonus", 68, 2) + 30
            * Summoning("EventShopOwned", 37, 0)
        ) / 100
    )
    * (1 + 20 * GamingStatType("SuperBitType", 62, 0) / 100)
    * save.Research[9][floor(t)]
    * CustomLists.Research[25 = StickerBonus][floor(t)] else 0
```

**Uses:** `GamingStatType`, `MenagerieStuff`, `ResearchStuff`, `Summoning`  
**Reads:** `CustomLists`, `Research`  

### StickerDMGmulti

```python
if ResearchStuff("FarmingStickerDMG_unlocked", 0, 0) == 1
    then 1 + ResearchStuff("Grid_Bonus", 47, 0)
    * FarmingStuffs("TotalStickers", 0, 0) / 100 else 1
```

**Uses:** `FarmingStuffs`, `ResearchStuff`  

### StickerOdds

**Inputs:** `t`

```python
FarmingStuffs("StickerOddsMulti", 0, 0)
    / (
        5000 * pow(7, t)
        * pow(
            max(10 - save.Research[9][floor(t)], 5),
            save.Research[9][floor(t)]
        )
    )
```

**Uses:** `FarmingStuffs`  
**Reads:** `Research`  

### StickerOddsMulti

```python
max(
    1,
    pow(2, min(12, save.OptionsListAccount[607])) + 1500
    * max(0, save.OptionsListAccount[607] - 11)
)
    * (1 + ResearchStuff("Grid_Bonus", 67, 2) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 88, 0) / 100)
    * (1 + FarmingStuffs("StickerBonus", 5, 0) / 100)
    * (1 + ArcadeBonus(64 = +{% Megacrop Chance) / 100)
    * (
        1 + 0.02
        * GamingStatType("SuperBitType", 55, 0)
        * max(0, save.Lv0[16] - 300)
    )
    * (1 + SushiStuff("RoG_BonusQTY", 55, 0) / 100)
    * (1 + Companions(109 = Gelatinous Cuboid))
```

**Uses:** `ArcadeBonus`, `Companions`, `FarmingStuffs`, `GamingStatType`, `ResearchStuff`, `SushiStuff`  
**Reads:** `Lv0`, `OptionsListAccount`  

### StickersPerRow

```python
cache.DNSM.StickerDN = 18
while FarmingStuffs("TotalStickers", 0, 0) > 4 * cache.DNSM.StickerDN:
    cache.DNSM.StickerDN = floor(2.25 * cache.DNSM.StickerDN)
return cache.DNSM.StickerDN
```

**Uses:** `FarmingStuffs`  
**Reads:** `DNSM`  

**Engine residue:** `uncounted-loop`

### TotalStickers

```python
if cache.DNSM.TotStickrz is not set:
    cache.DNSM.TotStickrz = 0
    for index in range(len(save.Research[9])):
        cache.DNSM.TotStickrz = round(
            cache.DNSM.TotStickrz
            + save.Research[9][index]
        )
return round(cache.DNSM.TotStickrz)
```

**Reads:** `DNSM`, `Research`  
