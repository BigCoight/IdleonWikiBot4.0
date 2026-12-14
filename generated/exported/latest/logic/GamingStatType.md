# GamingStatType

44 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AcornShopBonus](#acornshopbonus)
- [AcornShopCost](#acornshopcost)
- [BlackStarsLEFT](#blackstarsleft)
- [BoxCost](#boxcost)
- [CanWeDoubleBlackstar](#canwedoubleblackstar)
- [ExtraLuckFromEvo](#extraluckfromevo)
- [FertilizerUpgCosts](#fertilizerupgcosts)
- [GamingExpPCT](#gamingexppct)
- [GamingPOINGmulti](#gamingpoingmulti)
- [ImportItemBonus](#importitembonus)
- [ImportItemCOST](#importitemcost)
- [LogBookBitBonus](#logbookbitbonus)
- [LogCoordX](#logcoordx)
- [LogCoordY](#logcoordy)
- [LogGameMulti](#loggamemulti)
- [LVreq](#lvreq)
- [LVupChance](#lvupchance)
- [MaxSnailLV](#maxsnaillv)
- [MSA_Bonus](#msa_bonus)
- [MutateUpgCosts](#mutateupgcosts)
- [NewMutantChanceDEC](#newmutantchancedec)
- [PaletteBonus](#palettebonus)
- [PaletteLuck](#paletteluck)
- [PalUnlockChance](#palunlockchance)
- [PongScore](#pongscore)
- [RatBitMulti](#ratbitmulti)
- [RatCrownOdds](#ratcrownodds)
- [RatCurrencyGain](#ratcurrencygain)
- [RatShopBonuses](#ratshopbonuses)
- [RatShopCost](#ratshopcost)
- [SaveSprinkler](#savesprinkler)
- [ShellRankREQ](#shellrankreq)
- [SnailStuff](#snailstuff)
- [SproutCapacity](#sproutcapacity)
- [SproutGrowthCHANCE](#sproutgrowthchance)
- [SproutGrowthCHANCEperMUT](#sproutgrowthchancepermut)
- [SproutGrowthTime](#sproutgrowthtime)
- [SproutMaxEvo](#sproutmaxevo)
- [SproutValueBase](#sproutvaluebase)
- [SproutValueNonPlantMulti](#sproutvaluenonplantmulti)
- [SproutValueTOTAL](#sproutvaluetotal)
- [SuperbitCost](#superbitcost)
- [SuperBitType](#superbittype)
- [TotalSelectorSlots](#totalselectorslots)

---

### AcornShopBonus

**Inputs:** `t`

```python
if t == 0 then 1 + 8
    * save.GamingSprout[27][2]
    / (250 + save.GamingSprout[27][2]) else if t == 1
    then pow(3 * save.GamingSprout[27][3], 0.8)
    else pow(save.OptionsListAccount[415], 0.8)
```

**Reads:** `GamingSprout`, `OptionsListAccount`  

### AcornShopCost

**Inputs:** `t`

```python
if t == 2 then 4 + save.OptionsListAccount[415] + 3
    * max(0, save.OptionsListAccount[415] - 5)
    else 1 + save.GamingSprout[27][floor(2 + t)] + 2
    * max(0, save.GamingSprout[27][floor(2 + t)] - 5)
```

**Reads:** `GamingSprout`, `OptionsListAccount`  

### BlackStarsLEFT

```python
cache.DNSM.PaletteDNz = 0
for index in range(37):
    cache.DNSM.PaletteDNz += save.Spelunk[49][index]
return round(
    MenagerieStuff("BlackStarsOwned", 0, 0)
    - cache.DNSM.PaletteDNz
)
```

**Uses:** `MenagerieStuff`  
**Reads:** `DNSM`, `Spelunk`  

### BoxCost

**Inputs:** `t`

```python
CustomLists.GamingBoxes[floor(t)][1]
    * pow(10, CustomLists.GamingBoxes[floor(t)][2])
```

**Reads:** `CustomLists`  

### CanWeDoubleBlackstar

```python
1
```

### ExtraLuckFromEvo

**Inputs:** `t`

```python
"1 1.5 2 3 5 10 25 100".split(" ")[floor(min(7, max(0, t)))]
```

**Uses:** `split`  

### FertilizerUpgCosts

**Inputs:** `t`

```python
if t == 0:
    return (
        1
        + 3 * save.Gaming[1]
        + pow(save.Gaming[1], 2)
    )
        * pow(
            min(1.25, max(1.13, 1 + FirebaseStorage.getServerVarLoad("GamingFertCostExpA")
              / 1000))
            + max(
                0,
                min(
                    0.15, 0.18
                    * (save.Gaming[1] - 50)
                    / (save.Gaming[1] + 100)
                )
            ),
            save.Gaming[1]
        )
elif t == 1:
    return (
        2
        + 5 * save.Gaming[2]
        + pow(save.Gaming[2], 2)
    )
        * pow(1.22, save.Gaming[2])
elif t == 2:
    return if save.Gaming[3] < 11
        then (
            25
            * (save.Gaming[3] + 1)
            + pow(save.Gaming[3] + 1, 3)
        )
        * pow(
            5 + 3.7
            * save.Gaming[3],
            save.Gaming[3]
        ) else 9999
        * pow(10, 39 + 2 * save.Gaming[3])
else:
    return 69420
```

**Reads:** `Gaming`  

### GamingExpPCT

```python
StampBonus("GamingExp") + (MealBonus("GamingExp")
  + (cache.DNSM.AlchVials.GameXP
  + (getbonus2(1, 176, -1) + (Talent(1, 104 = TEMPESTUOUS EMOTIONS) + (10 * save.Tasks[2][4][4] + (25 * RiftStuff("RiftSkillBonus,14", 0) + (GuildBonuses(14 = Skilley Skillet) + Summoning("VaultUpgBonus", 69, 0))))))))
```

**Uses:** `GuildBonuses`, `MealBonus`, `RiftStuff`, `StampBonus`, `Summoning`, `Talent`, `getbonus2`  
**Reads:** `DNSM`, `Tasks`  

### GamingPOINGmulti

```python
max(1 + pow(save.Gaming[10], 0.5) / 100, 1)
```

**Reads:** `Gaming`  

### ImportItemBonus

**Inputs:** `t`

```python
GamingSprout_entry = save.GamingSprout[floor(25 + t)][0]
return if t == 1 then floor(10
  * (1 + pow(60 * GamingSprout_entry / (250 + GamingSprout_entry), 1.7)))
  / 10 else if t == 2 then round(5
  * GamingSprout_entry) else if t == 5 then floor(60
  * GamingSprout_entry / (100 + GamingSprout_entry)
  * 10) / 10 else round(GamingSprout_entry)
```

**Reads:** `GamingSprout`  

### ImportItemCOST

**Inputs:** `t`

```python
CustomLists.GamingBoxes[floor(t)][1]
    * pow(10, CustomLists.GamingBoxes[floor(t)][2]) / 4
    * pow(1.4, save.GamingSprout[floor(25 + t)][0])
```

**Reads:** `CustomLists`, `GamingSprout`  

### LogBookBitBonus

**Inputs:** `t`

```python
max(1, pow(1.08, t) + cache.DNSM.AlchBubbles.Y3 * t / 100)
```

**Reads:** `DNSM`  

### LogCoordX

**Inputs:** `t`, `i`

```python
if t > 98:
    return round(45 + 44.55 * (i - 15 * floor(i / 15)))
elif t > 84 or t > 72:
    return round(45 + 47.92 * (i - 14 * floor(i / 14)))
elif t > 66:
    return round(45 + 56.7 * (i - 12 * floor(i / 12)))
else:
    return round(53 + 60 * (i - 11 * floor(i / 11)))
```

### LogCoordY

**Inputs:** `t`, `i`

```python
if t > 98:
    return round(92 + 50 * floor(i / 15))
elif t > 84:
    return round(92 + 50 * floor(i / 14))
elif t > 72:
    return round(92 + 60 * floor(i / 14))
elif t > 66:
    return round(92 + 60 * floor(i / 12))
else:
    return round(92 + 60 * floor(i / 11))
```

### LogGameMulti

```python
max(1, pow(1.2, save.OptionsListAccount[497] - 1))
```

**Reads:** `OptionsListAccount`  

### LVreq

**Inputs:** `t`

```python
if t == 0 then -1 else if t == 1 then 10 else if t == 2 then 20 else if t == 3 then 40 else if t == 4 then 150 else 99999
```

### LVupChance

**Inputs:** `t`

```python
GamingStatType("PaletteLuck", 0, 0)
    * (
        1
        / (
            CustomLists.GamingPalette[floor(t)][6]
            * pow(
                max(1.2, CustomLists.GamingPalette[floor(t)][7] - 0.05),
                save.Spelunk[9][floor(t)]
            )
        )
    )
```

**Uses:** `GamingStatType`  
**Reads:** `CustomLists`, `Spelunk`  

### MaxSnailLV

```python
round(
    10 * GamingStatType("SuperBitType", 29, 0)
    + (
        5
        * GamingStatType("SuperBitType", 30, 0) + 10
        * GamingStatType("SuperBitType", 40, 0)
    ) + 25
)
```

**Uses:** `GamingStatType`  

### MSA_Bonus

**Inputs:** `t`

```python
if len(save.PixelHelperActor[8].ActorEvents_481._GenINFO) > 114:
    PixelHelperActor_value = floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[114]
      / 10)
    if t == 0 and GamingStatType("SuperBitType", 7, 0) == 1:
        return PixelHelperActor_value
    if t == 1 and GamingStatType("SuperBitType", 13, 0) == 1:
        return 13 * PixelHelperActor_value
    if t == 2 and GamingStatType("SuperBitType", 3, 0) == 1:
        return PixelHelperActor_value
    if t == 3 and GamingStatType("SuperBitType", 20, 0) == 1:
        return 50 * PixelHelperActor_value
    if t == 4 and GamingStatType("SuperBitType", 11, 0) == 1:
        return 1.12 * PixelHelperActor_value
    if t == 5 and GamingStatType("SuperBitType", 16, 0) == 1:
        return PixelHelperActor_value
    if t == 6 and Ninja("EmporiumBonus", 12, 0) == 1:
        return 1.75 * PixelHelperActor_value
    if t == 7 and Ninja("EmporiumBonus", 13, 0) == 1:
        return 2 * PixelHelperActor_value
    if t == 8 and Ninja("EmporiumBonus", 14, 0) == 1:
        return 1.5 * PixelHelperActor_value
    if t == 9 and GamingStatType("SuperBitType", 27, 0) == 1:
        return 2.5 * max(0, floor((save.PixelHelperActor[8].ActorEvents_481._GenINFO[114]
          - 300) / 10))
    if t == 10 and GamingStatType("SuperBitType", 44, 0) == 1:
        return 0.3 * max(0, floor((save.PixelHelperActor[8].ActorEvents_481._GenINFO[114]
          - 300) / 10))
    if t == 11:
        GamingStatType("SuperBitType", 46, 0)
return 0
```

**Uses:** `GamingStatType`, `Ninja`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### MutateUpgCosts

```python
(
    25
    + 10 * (save.Gaming[7] + 1)
    + pow(save.Gaming[7] + 1, 2)
)
    * pow(1.3, save.Gaming[7])
```

**Reads:** `Gaming`  

### NewMutantChanceDEC

```python
if save.Gaming[4] == 0
    then min(
        0.8, 7
        * save.Gaming[5]
        / (100 + save.Gaming[5])
        * (1 + Summoning("VotingBonusz", 21, 0) / 100)
    )
    else min(
        0.99, 42
        * save.Gaming[5]
        / (100 + save.Gaming[5])
        * pow(0.31, save.Gaming[4])
        * (1 + Summoning("VotingBonusz", 21, 0) / 100)
        * (
            1 + 10
            * pow(
                max(
                    0,
                    save.OptionsListAccount[342]
                    / (
                        70
                        * pow(1.7, save.Gaming[4])
                        + save.OptionsListAccount[342]
                    )
                ), 2
            )
        )
    )
```

**Uses:** `Summoning`  
**Reads:** `Gaming`, `OptionsListAccount`  

### PaletteBonus

**Inputs:** `t`

```python
if cache.DNSM.PaletteBonz is not set or t == -1:
    cache.DNSM.PaletteBonz = []
    cache.DNSM.PaletteDNz = 0
    for index in range(37):
        if CustomLists.GamingPalette[index][5] == 1:
            cache.DNSM.PaletteBonz.push(
                save.Spelunk[9][index]
                / (save.Spelunk[9][index] + 25)
                * CustomLists.GamingPalette[index][4]
            )
        else:
            cache.DNSM.PaletteBonz.push(
                save.Spelunk[9][index]
                * CustomLists.GamingPalette[index][4]
            )
        cache.DNSM.PaletteDNz += save.Spelunk[9][index]
        if GamingStatType("SuperBitType", 49, 0) == 1
            and index == 25
            or GamingStatType("SuperBitType", 51, 0) == 1
            and index == 13
            or GamingStatType("SuperBitType", 52, 0) == 1
            and index == 31
            or GamingStatType("SuperBitType", 54, 0) == 1
            and index == 18
            or GamingStatType("SuperBitType", 58, 0) == 1
            and index == 3
            or GamingStatType("SuperBitType", 61, 0) == 1
            and index == 12:
            cache.DNSM.PaletteBonz[index] *= (2
              + 0.5 * GamingStatType("SuperBitType", 59, 0))
        cache.DNSM.PaletteBonz[index] *= (1 + Thingies("LegendPTS_bonus", 10, 0) / 100)
            * max(
                1, 1
                + save.Spelunk[49][index]
                + floor(save.Spelunk[49][index] / 2)
            )
            * (1 + 0.5 * Spelunk("DoWeHaveLoreN1", 8, 0))
    cache.DNSM.PaletteBonz.push(round(cache.DNSM.PaletteDNz))
    if cache.DNSM.PaletteDNz is set:
        deletee.PaletteDNz
return if t == -1 then 0 else cache.DNSM.PaletteBonz[floor(t)]
```

**Uses:** `GamingStatType`, `Spelunk`, `Thingies`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### PaletteLuck

```python
(1 + GamingStatType("SuperBitType", 42, 0))
    * (1 + SushiStuff("RoG_BonusQTY", 42, 0) / 100)
    * (1 + Summoning2("MeritocBonusz", 8, 0) / 100)
    * (1 + GamingStatType("RatShopBonuses", 1, 0) / 100)
    * (1 + 0.3 * GamingStatType("SuperBitType", 65, 0))
    * (
        1
        + (
            GamingStatType("PaletteBonus", 3, 0)
            + (4 * save.Lv0[15] * Spelunk("DoWeHaveLoreN1", 8, 0)
              + GamingStatType("PaletteBonus", 37, 0)
              + Thingies("LoreEpiBon", 5, 0))
              * GamingStatType("SuperBitType", 38, 0)
            + max(
                0, 3
                * (save.Lv0[15] - 200)
                * GamingStatType("SuperBitType", 45, 0)
            )
            + 20 * max(0, save.GamingSprout[32][1] - 25)
              * GamingStatType("SuperBitType", 28, 0)
            + GamingStatType("AcornShopBonus", 2, 0)
            + FarmingStuffs("ExoticBonusQTY", 44, 0)
            + 100 * Ninja("EmporiumBonus", 41, 0)
            + ArcadeBonus(58 = +{% Palette Luck)
            + ResearchStuff("Grid_Bonus", 107, 2)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `FarmingStuffs`, `GamingStatType`, `Ninja`, `ResearchStuff`, `Spelunk`, `Summoning2`, `SushiStuff`, `Thingies`  
**Reads:** `GamingSprout`, `Lv0`  

### PalUnlockChance

**Inputs:** `t`

```python
GamingStatType("PaletteLuck", 0, 0)
    * (1 / CustomLists.GamingPalette[floor(t)][8])
```

**Uses:** `GamingStatType`  
**Reads:** `CustomLists`  

### PongScore

**Inputs:** `t`

```python
cache.DNSM.RallyHitsP = save.PixelHelperActor[23].ActorEvents_577._GenINFO[62]
cache.DNSM.GoalsP = save.PixelHelperActor[23].ActorEvents_577._GenINFO[65]
if t == 0:
    return 5 * (1 + cache.DNSM.GoalsP)
elif t == 1:
    return 2 * (1 + cache.DNSM.GoalsP)
elif t == 2 or t == 2:
    return 50 * (1 + cache.DNSM.GoalsP)
else:
    return 0
```

**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RatBitMulti

```python
max(
    1,
    pow(1.13, len(save.Research[11]))
    + (
        100
        * min(10, len(save.Research[11])) + 50
        * max(0, len(save.Research[11]) - 10)
    ) / 100
)
```

**Reads:** `Research`  

### RatCrownOdds

**Inputs:** `t`

```python
min(
    1, 0.05
    * (1 + 0.5 * GamingStatType("SuperBitType", 60, 0))
    * (1 + SushiStuff("RoG_BonusQTY", 31, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 42, 0) / 100)
    * (1 + (GamingStatType("RatShopBonuses", 2, 0)
      + (save.GamingSprout[33][0] + ArcadeBonus(65 = +{% New Crown Chance)))
      / 100) * pow(1.5, t)
)
```

**Uses:** `ArcadeBonus`, `GamingStatType`, `JellyOperation`, `SushiStuff`  
**Reads:** `GamingSprout`  

### RatCurrencyGain

```python
if ResearchStuff("KingRatUnlocked", 0, 0) == 0 then 0
    else (1 + 0.5 * GamingStatType("SuperBitType", 50, 0))
    * (
        1
        + (
            GamingStatType("PaletteBonus", 34, 0)
            + ResearchStuff("Grid_Bonus", 108, 0)
        ) / 100
    )
    * (1 + len(save.Research[11]) / 100)
    * (1 + GamingStatType("RatShopBonuses", 0, 0) / 100)
```

**Uses:** `GamingStatType`, `ResearchStuff`  
**Reads:** `Research`  

### RatShopBonuses

**Inputs:** `t`

```python
if t == 0 then 5
    * save.GamingSprout[33][round(t + 1)] else if t == 1 then 3
    * save.GamingSprout[33][round(t + 1)] else 2
    * save.GamingSprout[33][round(t + 1)]
```

**Reads:** `GamingSprout`  

### RatShopCost

**Inputs:** `t`

```python
2
    * (
        pow(1.15, save.GamingSprout[33][round(t + 1)])
        + save.GamingSprout[33][round(t + 1)]
    )
```

**Reads:** `GamingSprout`  

### SaveSprinkler

```python
if save.GemItemsPurchased[131] == 1 then 0.3
    else if save.GemItemsPurchased[131] == 2 then 0.43
    else if save.GemItemsPurchased[131] == 3 then 0.53
    else if save.GemItemsPurchased[131] == 4 then 0.6 else 0
```

**Reads:** `GemItemsPurchased`  

### ShellRankREQ

**Inputs:** `t`

```python
if t <= 0 then 0 else (15 * t + pow(5 * t, 1.2)) * pow(1.25, t) - 17
```

### SnailStuff

**Inputs:** `t`, `i`

```python
if t == 0:
    return if save.GamingSprout[32][1] > 24
        then min(
            1,
            (1 - 0.6 * pow(save.GamingSprout[32][1] - 24, 0.16))
            * (1 + Holes("B_UPG", 53, 0) / 100)
            * (
                1 + 50
                * save.GamingSprout[32][2]
                / (3 + save.GamingSprout[32][2]) / 100
            )
        )
        else min(
            1,
            (1 - 0.1 * pow(save.GamingSprout[32][1], 0.71))
            * (1 + Holes("B_UPG", 53, 0) / 100)
            * (
                1 + 110
                * save.GamingSprout[32][2]
                / (25 + save.GamingSprout[32][2]) / 100
            )
        )
elif t == 1:
    return if save.GamingSprout[32][1] > 24
        then max(
            0,
            (pow(save.GamingSprout[32][1] + -24, 0.19) - 0.9)
            / (
                1 + 60
                * save.GamingSprout[32][2]
                / (3 + save.GamingSprout[32][2]) / 100
            )
        )
        else max(
            0,
            (pow(save.GamingSprout[32][1] + 1, 0.07) - 1)
            / (
                1 + 300
                * save.GamingSprout[32][2]
                / (100 + save.GamingSprout[32][2]) / 100
            )
        )
elif t == 2:
    return pow(2, max(0, min(25, save.GamingSprout[32][1])))
        * pow(1.5, max(0, min(25, save.GamingSprout[32][1] - 25)))
elif t == 3:
    return if save.GamingSprout[32][1] < 25
        or GamingStatType("MaxSnailLV", 0, 0) == 25 then round(3
          - 2 * i) else round(5 + 25 * i)
else:
    return 0
```

**Uses:** `GamingStatType`, `Holes`  
**Reads:** `GamingSprout`  

### SproutCapacity

```python
round(min(24, 3 + save.Gaming[3] + save.GemItemsPurchased[133]))
```

**Reads:** `Gaming`, `GemItemsPurchased`  

### SproutGrowthCHANCE

**Inputs:** `t`

```python
GamingSprout_entry2 = save.GamingSprout[floor(t)][1]
GamingSprout_entry = save.GamingSprout[floor(t)][3]
return if t == -1
    then min(
        1,
        GamingStatType("SproutGrowthCHANCEperMUT", 0, 0)
        * max(1, FarmingStuffs("CropSCbonus", 1, 0))
    ) else if GamingSprout_entry == 8
    then min(
        1,
        pow(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0), GamingSprout_entry + 1)
        * (max(1, FarmingStuffs("CropSCbonus", 1, 0))
          / (10000000 * (1 + 2 * floor(GamingSprout_entry2 / 10))))
    ) else if GamingSprout_entry == 7
    then min(
        1,
        pow(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0), GamingSprout_entry + 1)
        * (max(1, FarmingStuffs("CropSCbonus", 1, 0))
          / (250000 * (1 + 5 * floor(GamingSprout_entry2 / 10))))
    ) else if GamingSprout_entry == 6
    then min(
        1,
        pow(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0), GamingSprout_entry + 1)
        * (max(1, FarmingStuffs("CropSCbonus", 1, 0))
          / (50000 * (1 + 100 * floor(GamingSprout_entry2 / 10))))
    ) else if GamingSprout_entry == 5
    then min(
        1,
        pow(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0), GamingSprout_entry + 1)
        * (max(1, FarmingStuffs("CropSCbonus", 1, 0))
          / (5000 * (1 + 200 * floor(GamingSprout_entry2 / 10))))
    ) else if GamingSprout_entry == 4
    then min(
        1,
        pow(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0), GamingSprout_entry + 1)
        * (max(1, FarmingStuffs("CropSCbonus", 1, 0))
          / (250 * (1 + 500 * floor(GamingSprout_entry2 / 10))))
    ) else if GamingSprout_entry == 3
    then min(
        1,
        pow(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0), GamingSprout_entry + 1)
        * (max(1, FarmingStuffs("CropSCbonus", 1, 0))
          / (20 * (1 + 1000 * floor(GamingSprout_entry2 / 10))))
    )
    else min(
        1,
        pow(GamingStatType("SproutGrowthCHANCEperMUT", 0, 0), GamingSprout_entry + 1)
        * (max(1, FarmingStuffs("CropSCbonus", 1, 0))
          / (1 + 2000 * floor(GamingSprout_entry2 / 10)))
    )
```

**Uses:** `FarmingStuffs`, `GamingStatType`  
**Reads:** `GamingSprout`  

### SproutGrowthCHANCEperMUT

```python
0.13 + 0.11
    * save.Gaming[7]
    / (150 + save.Gaming[7])
```

**Reads:** `Gaming`  

### SproutGrowthTime

```python
5000
    * (1 + 99 * save.OptionsListAccount[411])
    / (
        (1 + 2 * save.Gaming[2] / 100)
        * (1 + GamingStatType("PaletteBonus", 8, 0) / 100)
        * (1 + GamingStatType("PaletteBonus", 11, 0) / 100)
        * (
            1
            + (
                GamingStatType("AcornShopBonus", 1, 0)
                + Divinity("Bonus_Minor", -1, 6)
            ) / 100
        )
        * (
            1
            + (3 + GamingStatType("ImportItemBonus", 4, 0) / 100)
            * save.GamingSprout[29][1]
        )
    )
```

**Uses:** `Divinity`, `GamingStatType`  
**Reads:** `Gaming`, `GamingSprout`, `OptionsListAccount`  

### SproutMaxEvo

```python
min(
    9, GamingStatType("SuperBitType", 48, 0)
    + GamingStatType("SuperBitType", 57, 0)
    + min(
        round(
            3
            + GamingStatType("SuperBitType", 1, 0)
            + GamingStatType("SuperBitType", 5, 0)
            + GamingStatType("SuperBitType", 18, 0)
            + Ninja("EmporiumBonus", 6, 0)
        ), 7
    )
)
```

**Uses:** `GamingStatType`, `Ninja`  

### SproutValueBase

```python
(1 + 4 * save.Gaming[1])
    * pow(1.065, save.Gaming[1])
```

**Reads:** `Gaming`  

### SproutValueNonPlantMulti

```python
(1 + 99 * save.OptionsListAccount[411])
    * (1 + ResearchStuff("Grid_Bonus", 87, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 29, 0) / 100)
    * (1 + Sailing("ArtifactBonus", 20, 0) / 100)
    * max(1, 1 + Companions(53 = Koi Fish))
    * (1 + cache.DNSM.AlchVials["7bits"] / 100)
    * (1 + Sailing("ArtifactBonus", 23, 0) / 100)
    * (1 + Holes("MonumentROGbonuses", 0, 4) / 100)
    * (1 + 15 * RiftStuff("RiftSkillBonus,14", 1) / 100)
    * (1 + GamingStatType("MSA_Bonus", 3, 0) / 100)
    * (1 + OreMunch("UpgBonus", 0, 4) / 100)
    * max(1, GamingStatType("SnailStuff", 2, 0))
    * (1 + 20 * RunCodeOfTypeXforThingY("CardLv", "w7b2") / 100)
    * max(1, GamingStatType("AcornShopBonus", 0, 0))
    * max(1, save.Gaming[8])
    * (
        1
        + save.GamingSprout[28][2]
        * GamingStatType("ImportItemBonus", 3, 0) / 100
    )
    * max(
        1,
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[73]
        * GamingStatType("LogGameMulti", 0, 0)
        * GamingStatType("RatBitMulti", 0, 0)
    )
    * (
        1
        + (
            MealBonus("GamingBits")
            + cache.DNSM.AlchVials.GameBits
        ) / 100
    )
    * (
        1
        + getbonus2(1, 177, -1)
        * save.Lv0[15] / 100
    )
    * max(1, min(25, GamingStatType("GamingPOINGmulti", 0, 0)))
    * (
        1
        + (
            AchieveStatus(296 = Lucky Harvest)
            + AchieveStatus(307 = Broken Controller)
        ) / 20
    )
    * (1 + Summoning("WinBonus", 16, 0) / 100)
    * (1 + Holes("LampBonuses", 1, 1) / 100)
    * (1 + Thingies("EmperorBon", 7, 0) / 100)
    * (1 + GamingStatType("PaletteBonus", 7, 0) / 100)
    * (1 + GamingStatType("PaletteBonus", 18, 0) / 100)
    * (1 + Summoning2("MeritocBonusz", 1, 0) / 100)
    * (1 + FarmingStuffs("StickerBonus", 3, 0) / 100)
    * (1 + Summoning("VaultUpgBonus", 68, 0) / 100)
```

**Uses:** `AchieveStatus`, `Companions`, `FarmingStuffs`, `GamingStatType`, `Holes`, `MealBonus`, `OreMunch`, `ResearchStuff`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Summoning`, `Summoning2`, `SushiStuff`, `Thingies`, `getbonus2`  
**Reads:** `DNSM`, `Gaming`, `GamingSprout`, `Lv0`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### SproutValueTOTAL

**Inputs:** `t`

```python
cache.DNSM.SproutzEvo = 3
cache.DNSM.SproutzVal = 1
if save.GamingSprout[floor(t)][1] == 3:
    cache.DNSM.SproutzEvo += 1
if save.GamingSprout[floor(t)][1] == 2:
    cache.DNSM.SproutzVal = 3
elif save.GamingSprout[floor(t)][1] == 5:
    cache.DNSM.SproutzVal = 2
elif save.GamingSprout[floor(t)][1] == 7:
    cache.DNSM.SproutzVal = 7
elif save.GamingSprout[floor(t)][1] == 8:
    cache.DNSM.SproutzVal = 1
    for index in range(7):
        if randomFloat() >= 0.7 - 0.08 * index:
            break
        cache.DNSM.SproutzVal = pow(2, index + 1)
cache.DNSM.SproutzDNz = 1
if len(save.PixelHelperActor[23].ActorEvents_577._GenINFO) > 131
    and GamingStatType("SuperBitType", 0, 0) == 1:
    cache.DNSM.SproutzDNz = pow(1.03, save.PixelHelperActor[23].ActorEvents_577._GenINFO[131])
return GamingStatType("SproutValueBase", 0, 0)
    * GamingStatType("SproutValueNonPlantMulti", 0, 0)
    * cache.DNSM.SproutzVal
    * pow(
        cache.DNSM.SproutzEvo,
        save.GamingSprout[floor(t)][3]
    )
    * (1 / (1 + 2 * save.GamingSprout[29][1]))
    * cache.DNSM.SproutzDNz
```

**Uses:** `GamingStatType`  
**Reads:** `DNSM`, `GamingSprout`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### SuperbitCost

**Inputs:** `t`

```python
CustomLists.GamingUpg[floor(t)][1]
    * pow(10, CustomLists.GamingUpg[floor(t)][2])
```

**Reads:** `CustomLists`  

### SuperBitType

**Inputs:** `t`

```python
if str(save.Number2Letter[floor(t)]) in str(save.Gaming[12]) then 1 else 0
```

**Reads:** `Gaming`, `Number2Letter`  

### TotalSelectorSlots

```python
round(
    2
    + GamingStatType("SuperBitType", 42, 0)
    + Ninja("EmporiumBonus", 41, 0)
)
```

**Uses:** `GamingStatType`, `Ninja`  
