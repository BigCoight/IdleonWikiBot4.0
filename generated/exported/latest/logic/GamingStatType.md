# GamingStatType

25 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ExtraLuckFromEvo](#extraluckfromevo)
- [FertilizerUpgCosts](#fertilizerupgcosts)
- [GamingExpPCT](#gamingexppct)
- [LogBookBitBonus](#logbookbitbonus)
- [LogCoordX](#logcoordx)
- [LogCoordY](#logcoordy)
- [LogGameMulti](#loggamemulti)
- [LVupChance](#lvupchance)
- [MSA_Bonus](#msa_bonus)
- [MutateUpgCosts](#mutateupgcosts)
- [PaletteBonus](#palettebonus)
- [PaletteLuck](#paletteluck)
- [PalUnlockChance](#palunlockchance)
- [RatBitMulti](#ratbitmulti)
- [RatCrownOdds](#ratcrownodds)
- [RatCurrencyGain](#ratcurrencygain)
- [RatShopBonuses](#ratshopbonuses)
- [RatShopCost](#ratshopcost)
- [SnailStuff](#snailstuff)
- [SproutCapacity](#sproutcapacity)
- [SproutValueBase](#sproutvaluebase)
- [SproutValueNonPlantMulti](#sproutvaluenonplantmulti)
- [SproutValueTOTAL](#sproutvaluetotal)
- [SuperBitType](#superbittype)
- [TotalSelectorSlots](#totalselectorslots)

---

### ExtraLuckFromEvo

**Inputs:** `t`

```
"1 1.5 2 3 5 10 25 100".split(" ")[floor(min(7, max(0, t)))]
```

**Uses:** `split`  

### FertilizerUpgCosts

**Inputs:** `t`

```
if t == 0 then (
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
    else if t == 1 then (
        2
        + 5 * save.Gaming[2]
        + pow(save.Gaming[2], 2)
    )
    * pow(1.22, save.Gaming[2])
    else if t == 2 then if save.Gaming[3] < 11 then (25
      * (save.Gaming[3] + 1) + pow(save.Gaming[3] + 1, 3))
    * pow(
        5 + 3.7
        * save.Gaming[3],
        save.Gaming[3]
    ) else 9999
    * pow(10, 39 + 2 * save.Gaming[3]) else 69420
```

**Reads:** `Gaming`  

### GamingExpPCT

```
StampBonus("GamingExp") + (MealBonus("GamingExp")
  + (cache.DNSM.AlchVials.GameXP
  + (getbonus2(1, 176, -1) + (Talent(1, 104 = TEMPESTUOUS EMOTIONS) + (10 * save.Tasks[2][4][4] + (25 * RiftStuff("RiftSkillBonus,14", 0) + (GuildBonuses(14 = Skilley Skillet) + Summoning("VaultUpgBonus", 69, 0))))))))
```

**Uses:** `GuildBonuses`, `MealBonus`, `RiftStuff`, `StampBonus`, `Summoning`, `Talent`, `getbonus2`  
**Reads:** `DNSM`, `Tasks`  

### LogBookBitBonus

**Inputs:** `t`

```
max(1, pow(1.08, t) + cache.DNSM.AlchBubbles.Y3 * t / 100)
```

**Reads:** `DNSM`  

### LogCoordX

**Inputs:** `t`, `i`

```
if t > 98 then round(45 + 44.55
  * (i - 15 * floor(i / 15))) else if t > 84 or t > 72 then round(45
  + 47.92 * (i - 14 * floor(i / 14))) else if t > 66 then round(45
  + 56.7 * (i - 12 * floor(i / 12))) else round(53
  + 60 * (i - 11 * floor(i / 11)))
```

### LogCoordY

**Inputs:** `t`, `i`

```
if t > 98 then round(92 + 50 * floor(i / 15)) else if t > 84 then round(92
  + 50 * floor(i / 14)) else if t > 72 then round(92
  + 60 * floor(i / 14)) else if t > 66 then round(92
  + 60 * floor(i / 12)) else round(92
  + 60 * floor(i / 11))
```

### LogGameMulti

```
max(1, pow(1.2, save.OptionsListAccount[497] - 1))
```

**Reads:** `OptionsListAccount`  

### LVupChance

**Inputs:** `t`

```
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

### MSA_Bonus

**Inputs:** `t`

```
if (len(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO) > 114):
    if (t == 0 and GamingStatType("SuperBitType", 7, 0) == 1):
        return floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 1 and GamingStatType("SuperBitType", 13, 0) == 1):
        return 13 * floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 2 and GamingStatType("SuperBitType", 3, 0) == 1):
        return floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 3 and GamingStatType("SuperBitType", 20, 0) == 1):
        return 50 * floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 4 and GamingStatType("SuperBitType", 11, 0) == 1):
        return 1.12 * floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 5 and GamingStatType("SuperBitType", 16, 0) == 1):
        return floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 6 and Ninja("EmporiumBonus", 12, 0) == 1):
        return 1.75 * floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 7 and Ninja("EmporiumBonus", 13, 0) == 1):
        return 2 * floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 8 and Ninja("EmporiumBonus", 14, 0) == 1):
        return 1.5 * floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          / 10)
    if (t == 9 and GamingStatType("SuperBitType", 27, 0) == 1):
        return 2.5 * max(0, floor((n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          - 300) / 10))
    if (t == 10 and GamingStatType("SuperBitType", 44, 0) == 1):
        return 0.3 * max(0, floor((n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[114]
          - 300) / 10))
    if t == 11:
        GamingStatType("SuperBitType", 46, 0)
return 0
```

**Uses:** `GamingStatType`, `Ninja`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### MutateUpgCosts

```
(
    25
    + 10 * (save.Gaming[7] + 1)
    + pow(save.Gaming[7] + 1, 2)
)
    * pow(1.3, save.Gaming[7])
```

**Reads:** `Gaming`  

### PaletteBonus

**Inputs:** `t`

```
if cache.DNSM.PaletteBonz is not set or t == -1:
    i = []
    cache.DNSM = i
    cache.DNSM.PaletteBonz = i
    cache.DNSM.PaletteDNz = 0
    for r in range(37):
        if CustomLists.GamingPalette[r][5] == 1:
            cache.DNSM.PaletteBonz.push(
                save.Spelunk[9][r]
                / (save.Spelunk[9][r] + 25)
                * CustomLists.GamingPalette[r][4]
            )
        else:
            cache.DNSM.PaletteBonz.push(
                save.Spelunk[9][r]
                * CustomLists.GamingPalette[r][4]
            )
        cache.DNSM.PaletteDNz += save.Spelunk[9][r]
        if (GamingStatType("SuperBitType", 49, 0) == 1 and r == 25 or GamingStatType("SuperBitType", 51, 0) == 1 and r == 13 or GamingStatType("SuperBitType", 52, 0) == 1 and r == 31 or GamingStatType("SuperBitType", 54, 0) == 1 and r == 18 or GamingStatType("SuperBitType", 58, 0) == 1 and r == 3 or GamingStatType("SuperBitType", 61, 0) == 1 and r == 12):
            cache.DNSM.PaletteBonz[r] *= (2
              + 0.5 * GamingStatType("SuperBitType", 59, 0))
        cache.DNSM.PaletteBonz[r] *= (1 + Thingies("LegendPTS_bonus", 10, 0) / 100)
            * (1 + 0.5 * Spelunk("DoWeHaveLoreN1", 8, 0))
    cache.DNSM.PaletteBonz.push(round(cache.DNSM.PaletteDNz))
    if cache.DNSM.PaletteDNz is set:
        deletee.PaletteDNz
return if t == -1 then 0 else cache.DNSM.PaletteBonz[floor(t)]
```

**Uses:** `GamingStatType`, `Spelunk`, `Thingies`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### PaletteLuck

```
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

```
GamingStatType("PaletteLuck", 0, 0)
    * (1 / CustomLists.GamingPalette[floor(t)][8])
```

**Uses:** `GamingStatType`  
**Reads:** `CustomLists`  

### RatBitMulti

```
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

```
min(
    1, 0.05
    * (1 + 0.5 * GamingStatType("SuperBitType", 60, 0))
    * (1 + SushiStuff("RoG_BonusQTY", 31, 0) / 100)
    * (1 + (GamingStatType("RatShopBonuses", 2, 0)
      + (save.GamingSprout[33][0] + ArcadeBonus(65 = +{% New Crown Chance)))
      / 100) * pow(1.5, t)
)
```

**Uses:** `ArcadeBonus`, `GamingStatType`, `SushiStuff`  
**Reads:** `GamingSprout`  

### RatCurrencyGain

```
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

```
if t == 0 then 5
    * save.GamingSprout[33][round(t + 1)] else if t == 1 then 3
    * save.GamingSprout[33][round(t + 1)] else 2
    * save.GamingSprout[33][round(t + 1)]
```

**Reads:** `GamingSprout`  

### RatShopCost

**Inputs:** `t`

```
2
    * (
        pow(1.15, save.GamingSprout[33][round(t + 1)])
        + save.GamingSprout[33][round(t + 1)]
    )
```

**Reads:** `GamingSprout`  

### SnailStuff

**Inputs:** `t`, `i`

```
if t == 0 then if save.GamingSprout[32][1] > 24 then min(1, (1
  - 0.6 * pow(save.GamingSprout[32][1] - 24, 0.16))
  * (1 + Holes("B_UPG", 53, 0) / 100)
  * (1 + 50 * save.GamingSprout[32][2]
  / (3 + save.GamingSprout[32][2])
  / 100))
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
    else if t == 1 then if save.GamingSprout[32][1] > 24 then max(0, (pow(save.GamingSprout[32][1]
      + -24, 0.19) - 0.9) / (1 + 60
      * save.GamingSprout[32][2] / (3
      + save.GamingSprout[32][2]) / 100))
    else max(
        0,
        (pow(save.GamingSprout[32][1] + 1, 0.07) - 1)
        / (
            1 + 300
            * save.GamingSprout[32][2]
            / (100 + save.GamingSprout[32][2]) / 100
        )
    )
    else if t == 2 then pow(2, max(0, min(25, save.GamingSprout[32][1])))
    * pow(1.5, max(0, min(25, save.GamingSprout[32][1] - 25)))
    else if t == 3 then if save.GamingSprout[32][1] < 25 or GamingStatType("MaxSnailLV", 0, 0) == 25 then round(3
      - 2 * i) else round(5 + 25 * i) else 0
```

**Uses:** `GamingStatType`, `Holes`  
**Reads:** `GamingSprout`  

### SproutCapacity

```
round(min(24, 3 + save.Gaming[3] + save.GemItemsPurchased[133]))
```

**Reads:** `Gaming`, `GemItemsPurchased`  

### SproutValueBase

```
(1 + 4 * save.Gaming[1])
    * pow(1.065, save.Gaming[1])
```

**Reads:** `Gaming`  

### SproutValueNonPlantMulti

```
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
        n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[73]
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

**Uses:** `AchieveStatus`, `Companions`, `FarmingStuffs`, `GamingStatType`, `Holes`, `MealBonus`, `ResearchStuff`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Summoning`, `Summoning2`, `SushiStuff`, `Thingies`, `__cast`, `getBehavior`, `getbonus2`  
**Reads:** `DNSM`, `Gaming`, `GamingSprout`, `Lv0`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### SproutValueTOTAL

**Inputs:** `t`

```
cache.DNSM.SproutzEvo = 3
cache.DNSM.SproutzVal = 1
if save.GamingSprout[floor(t)][1] == 3:
    cache.DNSM.SproutzEvo += 1
if save.GamingSprout[floor(t)][1] == 2:
    cache.DNSM.SproutzVal = 3
elif (save.GamingSprout[floor(t)][1] == 5):
    cache.DNSM.SproutzVal = 2
elif (save.GamingSprout[floor(t)][1] == 7):
    cache.DNSM.SproutzVal = 7
elif (save.GamingSprout[floor(t)][1] == 8):
    cache.DNSM.SproutzVal = 1
    s = 0
    for (s < 7 and (r = s++
    randomFloat() < 0.7 - 0.08 * r)):
        cache.DNSM.SproutzVal = pow(2, r + 1)
cache.DNSM.SproutzDNz = 1
if len(n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO) > 131 and GamingStatType("SuperBitType", 0, 0) == 1:
    cache.DNSM.SproutzDNz = pow(1.03, n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[131])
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

**Uses:** `GamingStatType`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `GamingSprout`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `post-increment`, `uncounted-loop`

### SuperBitType

**Inputs:** `t`

```
if str(save.Number2Letter[floor(t)]) in str(save.Gaming[12]) then 1 else 0
```

**Reads:** `Gaming`, `Number2Letter`  

### TotalSelectorSlots

```
round(
    2
    + GamingStatType("SuperBitType", 42, 0)
    + Ninja("EmporiumBonus", 41, 0)
)
```

**Uses:** `GamingStatType`, `Ninja`  
