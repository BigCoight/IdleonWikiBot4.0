# Spelunk

83 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [4thtabUnlocked](#4thtabunlocked)
- [6starCards](#6starcards)
- [AmberDailyHaul](#amberdailyhaul)
- [AmberDenominator](#amberdenominator)
- [AmberDropChance](#amberdropchance)
- [AmberDropChance2nd](#amberdropchance2nd)
- [AmberGain](#ambergain)
- [AmberIndex](#amberindex)
- [AutoFullClearNECESSARY](#autofullclearnecessary)
- [BestToolUnlocked](#besttoolunlocked)
- [BigFishBonuses](#bigfishbonuses)
- [BigFishCost](#bigfishcost)
- [BigFishUpgLVREQ](#bigfishupglvreq)
- [BiggestHaulUnlocked](#biggesthaulunlocked)
- [blingbagDropChance](#blingbagdropchance)
- [BonusDMG](#bonusdmg)
- [CanWeOveruseStamina](#canweoverusestamina)
- [CanWeUseAUTO](#canweuseauto)
- [CanWeUseElixir](#canweuseelixir)
- [CavesUnlocked](#cavesunlocked)
- [ChapterBonus](#chapterbonus)
- [DoWeHaveLoreN1](#dowehaveloren1)
- [DuperBits](#duperbits)
- [ElixirEffectQTY](#elixireffectqty)
- [ElixirEquippedStatus](#elixirequippedstatus)
- [ElixirMaxDupes](#elixirmaxdupes)
- [ElixirMemorizeSlots](#elixirmemorizeslots)
- [ElixirNotUsed](#elixirnotused)
- [ElixirSlotsOwned](#elixirslotsowned)
- [ElixirsOwned](#elixirsowned)
- [ElixirsUnlocked](#elixirsunlocked)
- [EscapeRopeChance](#escaperopechance)
- [ExaltDropChance](#exaltdropchance)
- [GoldPieceDropChance](#goldpiecedropchance)
- [GrandDiscoveries_FindChance](#granddiscoveries_findchance)
- [GrandDiscoveries_Total](#granddiscoveries_total)
- [GridCoord](#gridcoord)
- [HolesToNextFloor](#holestonextfloor)
- [isBigFishUpgUnlocked](#isbigfishupgunlocked)
- [ManicUnlocked](#manicunlocked)
- [MaxDailyPageReads](#maxdailypagereads)
- [MiscDropChance](#miscdropchance)
- [NovaBlastHitChance](#novablasthitchance)
- [OmnipotentArtifactsUnlocked](#omnipotentartifactsunlocked)
- [OverstimBonus](#overstimbonus)
- [OverstimBonus2](#overstimbonus2)
- [OverstimBonus_PerLV](#overstimbonus_perlv)
- [OverstimFillRate](#overstimfillrate)
- [OverstimQtyREQ](#overstimqtyreq)
- [OverstimQtyREQ2](#overstimqtyreq2)
- [OverstimUnlocked](#overstimunlocked)
- [PageReadingLVgains](#pagereadinglvgains)
- [PlayerSelectSlots](#playerselectslots)
- [POW](#pow)
- [POW_base](#pow_base)
- [POW_multi](#pow_multi)
- [PrismaDropChance](#prismadropchance)
- [QuickRefUnlocked](#quickrefunlocked)
- [RockAmber](#rockamber)
- [RockHP](#rockhp)
- [RockPOWreq](#rockpowreq)
- [RockTypeCreated](#rocktypecreated)
- [ShadowStrikeChance](#shadowstrikechance)
- [ShadowStrikeQTY](#shadowstrikeqty)
- [ShopUpgBonus](#shopupgbonus)
- [ShopUpgBuyable](#shopupgbuyable)
- [ShopUpgCost](#shopupgcost)
- [ShopUpgMaxLV](#shopupgmaxlv)
- [ShopUpgVisible](#shopupgvisible)
- [SpelunkingEfficiency](#spelunkingefficiency)
- [SpelunkingExpMulti](#spelunkingexpmulti)
- [SpelunkingMultiOre](#spelunkingmultiore)
- [SpelunkingOreValue](#spelunkingorevalue)
- [SpelunkingSpeed](#spelunkingspeed)
- [StaminaBarWidth](#staminabarwidth)
- [StaminaCostMulti](#staminacostmulti)
- [StaminaMax](#staminamax)
- [StaminaRegenRate](#staminaregenrate)
- [TollExitTax](#tollexittax)
- [ToolkitUnlocked](#toolkitunlocked)
- [ToolUnlocked](#toolunlocked)
- [TrackometerUnlocked](#trackometerunlocked)
- [w7itemDropChance](#w7itemdropchance)

---

### 4thtabUnlocked

```python
0
```

### 6starCards

```python
if save.Spelunk[0][2] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### AmberDailyHaul

```python
Spelunk("ShopUpgBonus", 13, 0) / 100
    * (1 + Minehead("BonusQTY", 22, 0) / 100)
```

**Uses:** `Minehead`, `Spelunk`  

### AmberDenominator

```python
if Spelunk("ShopUpgBonus", 66, 0) >= 1:
    return 1000000000000000000000000000000000000
elif Spelunk("ShopUpgBonus", 51, 0) >= 1:
    return 1000000000000000000000
elif Spelunk("ShopUpgBonus", 41, 0) >= 1:
    return 1000000000
elif Spelunk("ShopUpgBonus", 20, 0) >= 1:
    return 1000
else:
    return 1
```

**Uses:** `Spelunk`  

### AmberDropChance

```python
min(
    0.8, 1
    / (1 + 9 * Spelunk("ShopUpgBonus", 67, 0))
    * (
        (
            Spelunk("ShopUpgBonus", 7, 0)
            + Spelunk("ShopUpgBonus", 52, 0)
        ) / 100
    )
)
```

**Uses:** `Spelunk`  

### AmberDropChance2nd

```python
1
    / (1 + 19 * Spelunk("ShopUpgBonus", 67, 0))
    * (
        (
            5
            + Spelunk("ShopUpgBonus", 42, 0)
            + Spelunk("ElixirEffectQTY", 6, 0)
              * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][6]
        ) / 100
    )
```

**Uses:** `Spelunk`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### AmberGain

```python
cache.DNSM.SpelunkyDNamb = 0
if save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][3] > 0.5:
    cache.DNSM.SpelunkyDNamb = 0.1
        * Spelunk("ElixirEffectQTY", 3, 0)
        * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][3]
cache.DNSM.SpelunkyDNamb2 = 0
if save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][12] > 0.5:
    cache.DNSM.SpelunkyDNamb2 = 10
      * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][12]
return (1 + cache.DNSM.SpelunkyDNamb / 100)
    * (1 + cache.DNSM.SpelunkyDNamb2 / 100)
    * (1 + 14 * Spelunk("ShopUpgBonus", 67, 0))
    * (1 + ArcadeBonus(55 = }x Spelunking Amber) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 28, 0) / 100)
    * (
        1
        + (
            FarmingStuffs("CropSCbonus", 8, 0)
            + Holes("LampBonuses", 3, 0)
            + StampBonus("spelunkamb")
            + cache.DNSM.AlchVials["7amber"]
            + cache.DNSM.MealBonusesS.SplkAmb
        ) / 100
    )
    * (1 + Thingies("DancingCoralBonus", 2, 0) / 100)
    * (
        1
        + (
            min(5 * RunCodeOfTypeXforThingY("CardLv", "w7a7"), 40)
            + min(10 * RunCodeOfTypeXforThingY("CardLv", "w7a7"), 100)
        ) / 100
    )
    * (1 + Summoning("WinBonus", 28, 0) / 100)
    * (
        1
        + (
            Spelunk("ShopUpgBonus", 7, 1)
            + Spelunk("ShopUpgBonus", 20, 0)
            + Spelunk("ShopUpgBonus", 41, 0)
            + Spelunk("ShopUpgBonus", 51, 0)
        ) / 100
    )
    * (
        1
        + Spelunk("ShopUpgBonus", 6, 0)
        * Spelunk("OverstimBonus", 0, 0) / 100
    )
    * (1 + 50 * RiftStuff("RiftSkillBonus,18", 6) / 100)
    * (1 + Spelunk("ShopUpgBonus", 44, 0) / 100)
    * (1 + Spelunk("ShopUpgBonus", 8, 0) / 100)
    * (1 + Spelunk("ShopUpgBonus", 60, 0) / 100)
    * (1 + Thingies("LoreEpiBon", 4, 0) / 100)
    * max(1, Spelunk("ChapterBonus", 1, 3))
    * max(1, Spelunk("ChapterBonus", 5, 1))
    * max(1, Spelunk("ChapterBonus", 4, 1))
    * (1 + FarmingStuffs("ExoticBonusQTY", 43, 0) / 100)
    * (1 + Spelunk("ShopUpgBonus", 9, 0) / 100)
    * (1 + Spelunk("ShopUpgBonus", 10, 0) / 100)
    * (
        1
        + Spelunk("ShopUpgBonus", 21, 0)
        * (save.PixelHelperActor[26].ActorEvents_713._GenINFO[70] + 1) / 150
    )
    * (
        1
        + Spelunk("ShopUpgBonus", 35, 0)
        * save.PixelHelperActor[26].ActorEvents_713._GenINFO[90] / 100
    )
```

**Uses:** `ArcadeBonus`, `FarmingStuffs`, `Holes`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Spelunk`, `StampBonus`, `Summoning`, `SushiStuff`, `Thingies`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### AmberIndex

```python
if Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000000000000000000:
    return 4
elif Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000:
    return 3
elif Spelunk("AmberDenominator", 0, 0) == 1000000000:
    return 2
elif Spelunk("AmberDenominator", 0, 0) == 1000:
    return 1
else:
    return 0
```

**Uses:** `Spelunk`  

### AutoFullClearNECESSARY

```python
if save.OptionsListAccount[538] == 1 then 1 else 0
```

**Reads:** `OptionsListAccount`  

### BestToolUnlocked

```python
cache.DNSM.SpelunkyDN = 0
for index in range(5):
    if Spelunk("ToolUnlocked", round(5 - index), 0) == 1:
        cache.DNSM.SpelunkyDN = round(5 - index)
        break
return round(cache.DNSM.SpelunkyDN)
```

**Uses:** `Spelunk`  
**Reads:** `DNSM`  

### BigFishBonuses

**Inputs:** `t`

```python
if t != -1:
    temp = cache.DNSM.BigFishBon is not set
else:
    temp = true
if temp:
    cache.DNSM.BigFishBon = []
    for index in range(len(CustomLists.Spelunky[18 = BigFishCost])):
        cache.DNSM.BigFishBon.push(
            save.Spelunk[11][index]
            / (100 + save.Spelunk[11][index])
            * str(CustomLists.Spelunky[18 = BigFishCost][index]).split(",")[2]
        )
return cache.DNSM.BigFishBon[floor(max(0, t))]
```

**Uses:** `push`, `split`  
**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### BigFishCost

**Inputs:** `t`

```python
pow(1.15, save.Spelunk[11][floor(t)])
    * pow(10.01, str(CustomLists.Spelunky[18 = BigFishCost][floor(t)]).split(",")[3])
```

**Uses:** `split`  
**Reads:** `CustomLists`, `Spelunk`  

### BigFishUpgLVREQ

**Inputs:** `t`

```python
4000 + (300 + 50 * max(0, t - 2)) * t
```

### BiggestHaulUnlocked

```python
if Spelunk("ShopUpgBonus", 11, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### blingbagDropChance

**Inputs:** `t`

```python
if save.GemItemsPurchased[44] == 0 then 0 else (0.025 - t / (t + 50) * 0.014)
    * max(1, 1 + 50 * (save.GemItemsPurchased[44] - 1) / 100)
```

**Reads:** `GemItemsPurchased`  

### BonusDMG

```python
1 + Spelunk("ShopUpgBonus", 33, 0) / 100
```

**Uses:** `Spelunk`  

### CanWeOveruseStamina

```python
if GamingStatType("SuperBitType", 36, 0) == 1 then 1 else 0
```

**Uses:** `GamingStatType`  

### CanWeUseAUTO

```python
if (
    Spelunk("ShopUpgBonus", 12, 0) == 1
    or save.GemItemsPurchased[43] >= 1
)
    and save.OptionsListAccount[478] >= 15 then 1 else 0
```

**Uses:** `Spelunk`  
**Reads:** `GemItemsPurchased`, `OptionsListAccount`  

### CanWeUseElixir

**Inputs:** `t`

```python
if t == 0
    and save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][floor(t)] >= 1 or t == 2
    and save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][floor(t)] >= 1 then 0 else 1
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### CavesUnlocked

```python
cache.DNSM.SpelunkyDN = 1
for index in range(9):
    if save.Spelunk[0][index] >= 1:
        cache.DNSM.SpelunkyDN = 2 + index
return cache.DNSM.SpelunkyDN
```

**Reads:** `DNSM`, `Spelunk`  

### ChapterBonus

**Inputs:** `t`, `i`

```python
cache.DNSM.SpelunkyChDN = 1
if CustomLists.SpelunkChapters[floor(t)][floor(i)][4] == 1:
    cache.DNSM.SpelunkyChDN = 1 + Sailing("ArtifactBonus", 35, 0) / 100
return cache.DNSM.SpelunkyChDN
    * ArbitraryCode5Inputs(
        str(CustomLists.SpelunkChapters[floor(t)][floor(i)][3]),
        CustomLists.SpelunkChapters[floor(t)][floor(i)][1],
        CustomLists.SpelunkChapters[floor(t)][floor(i)][2],
        save.Spelunk[8][round(4 * t + i)], 0, 0
    )
```

**Uses:** `ArbitraryCode5Inputs`, `Sailing`  
**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### DoWeHaveLoreN1

**Inputs:** `t`

```python
if save.Spelunk[0][floor(t)] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### DuperBits

```python
if save.Spelunk[0][1] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### ElixirEffectQTY

**Inputs:** `t`

```python
CustomLists.Spelunky[17 = ElixirEffectQTY][floor(t)]
```

**Reads:** `CustomLists`  

### ElixirEquippedStatus

```python
cache.DNSM.SpelunkyDN = 0
if save.Spelunk[7][0] != -1:
    cache.DNSM.SpelunkyDN = 1
if save.Spelunk[7][1] != -1:
    cache.DNSM.SpelunkyDN = 1
if save.Spelunk[7][2] != -1:
    cache.DNSM.SpelunkyDN = 1
if save.Spelunk[7][3] != -1:
    cache.DNSM.SpelunkyDN = 1
if save.Spelunk[7][4] != -1:
    cache.DNSM.SpelunkyDN = 1
return cache.DNSM.SpelunkyDN
```

**Reads:** `DNSM`, `Spelunk`  

### ElixirMaxDupes

```python
round(min(5, Spelunk("ShopUpgBonus", 25, 0)))
```

**Uses:** `Spelunk`  

### ElixirMemorizeSlots

```python
round(Spelunk("ShopUpgBonus", 57, 0))
```

**Uses:** `Spelunk`  

### ElixirNotUsed

```python
min(
    0.6,
    (
        Spelunk("ShopUpgBonus", 26, 0)
        + Spelunk("ChapterBonus", 3, 2)
    ) / 100
)
```

**Uses:** `Spelunk`  

### ElixirSlotsOwned

```python
round(min(5, 1 + Spelunk("ShopUpgBonus", 24, 0)))
```

**Uses:** `Spelunk`  

### ElixirsOwned

```python
round(min(12, Spelunk("ShopUpgBonus", 23, 0)))
```

**Uses:** `Spelunk`  

### ElixirsUnlocked

```python
if Spelunk("ShopUpgBonus", 23, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### EscapeRopeChance

```python
0.25
```

### ExaltDropChance

```python
1
    / (
        60
        * pow(
            8,
            save.Spelunk[4][3]
            + save.PixelHelperActor[26].ActorEvents_713._GenINFO[88]
        )
    )
    * (1 + Spelunk("ShopUpgBonus", 27, 0) / 100)
```

**Uses:** `Spelunk`  
**Reads:** `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`

### GoldPieceDropChance

```python
0.0001 * (1 + Spelunk("ShopUpgBonus", 30, 0) / 100)
```

**Uses:** `Spelunk`  

### GrandDiscoveries_FindChance

**Inputs:** `t`, `i`

```python
if i == 999 then 0.00004
    * (1 + Spelunk("ShopUpgBonus", 43, 0) / 100)
    * (1 + Thingies("ZenithMarketBonus", 6, 0) / 100)
    * (1 + Spelunk("ChapterBonus", 4, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 31, 0) / 100)
    * (
        1
        + save.Lv0[19]
        * (
            Minehead("BonusQTY", 14, 0)
            + SushiStuff("RoG_BonusQTY", 21, 0)
        ) / 100
    )
    * (1 + Holes2("Cglunko_upgBon", 20, 0) / 100)
    * max(1, getbonus2(1, 238, -1))
    * (1 + Spelunk("ShopUpgBonus", 55, 0) / 100)
    * max(1, Spelunk("ChapterBonus", 6, 1)) else 0.00004
    * (1 + Spelunk("ShopUpgBonus", 43, 0) / 100)
    * (1 + Thingies("ZenithMarketBonus", 6, 0) / 100)
    * (1 + Spelunk("ChapterBonus", 4, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 31, 0) / 100)
    * (1 / pow(2, save.Spelunk[44][floor(t)]))
    * (1 + min(4, 4 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][9]))
    * (
        1
        + save.Lv0[19]
        * (
            Minehead("BonusQTY", 14, 0)
            + SushiStuff("RoG_BonusQTY", 21, 0)
        ) / 100
    )
    * (1 + Holes2("Cglunko_upgBon", 20, 0) / 100)
    * max(1, getbonus2(1, 238, -1))
    * (1 + Spelunk("ShopUpgBonus", 55, 0) / 100)
    * max(1, Spelunk("ChapterBonus", 6, 1))
```

**Uses:** `Holes2`, `JellyOperation`, `Minehead`, `Spelunk`, `SushiStuff`, `Thingies`, `getbonus2`  
**Reads:** `Lv0`, `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`

### GrandDiscoveries_Total

```python
cache.DNSM.SpelunkyGrD = 0
for index in range(len(CustomLists.SpelunkRocks)):
    cache.DNSM.SpelunkyGrD = round(
        cache.DNSM.SpelunkyGrD
        + save.Spelunk[44][index]
    )
return cache.DNSM.SpelunkyGrD
```

**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### GridCoord

**Inputs:** `t`, `i`

```python
if t == 0 then round(477 + 36 * (i - 12 * floor(i / 12))
  + -36 * floor(i / 12)) else round(26
  + 18 * (i - 12 * floor(i / 12))
  + 18 * floor(i / 12))
```

### HolesToNextFloor

```python
floor(min(3, max(1, 1 + (randomFloat() + (Spelunk("ShopUpgBonus", 18, 0) + cache.DNSM.AlchBubbles.M11) / 100))))
```

**Uses:** `Spelunk`  
**Reads:** `DNSM`  

### isBigFishUpgUnlocked

**Inputs:** `t`

```python
cache.DNSM.SpelunkyDN = 0
e = save.PlayerDATABASE
s = keys(e)
o = len(s)
i = 0
while i < o:
    temp = s[i++]
    e = cache.DNSM
    e.SpelunkyDN = cache.DNSM.SpelunkyDN + save.PlayerDATABASE[str(temp)].Lv0[0]
return if cache.DNSM.SpelunkyDN > Spelunk(
    "BigFishUpgLVREQ", t, 0
) or t == 0 then 1 else 0
```

**Uses:** `Spelunk`  
**Reads:** `DNSM`, `PlayerDATABASE`  

**Engine residue:** `post-increment`, `uncounted-loop`

### ManicUnlocked

```python
if Spelunk("ShopUpgBonus", 53, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### MaxDailyPageReads

```python
5 + 3 * RiftStuff("RiftSkillBonus,18", 4)
```

**Uses:** `RiftStuff`  

### MiscDropChance

```python
0.002 * (1 + Spelunk("ShopUpgBonus", 29, 0) / 100)
```

**Uses:** `Spelunk`  

### NovaBlastHitChance

```python
Spelunk("ShopUpgBonus", 38, 0) / 100
```

**Uses:** `Spelunk`  

### OmnipotentArtifactsUnlocked

```python
if save.Spelunk[0][0] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### OverstimBonus

```python
Spelunk("OverstimBonus_PerLV", 0, 0)
    * save.Spelunk[4][1]
```

**Uses:** `Spelunk`  
**Reads:** `Spelunk`  

### OverstimBonus2

**Inputs:** `t`

```python
if t == 0:
    return Spelunk("ShopUpgBonus", 59, 1)
        * save.Spelunk[4][8]
elif t == 1:
    return Spelunk("ShopUpgBonus", 60, 1)
        * save.Spelunk[4][8]
elif t == 2:
    return Spelunk("ShopUpgBonus", 61, 1)
        * save.Spelunk[4][8]
else:
    return 0
```

**Uses:** `Spelunk`  
**Reads:** `Spelunk`  

### OverstimBonus_PerLV

```python
30 + Spelunk("ShopUpgBonus", 6, 0)
```

**Uses:** `Spelunk`  

### OverstimFillRate

```python
Spelunk("ChapterBonus", 2, 2)
```

**Uses:** `Spelunk`  

### OverstimQtyREQ

```python
100 * pow(1.3, save.Spelunk[4][1])
```

**Reads:** `Spelunk`  

### OverstimQtyREQ2

```python
1000 * pow(1.5, save.Spelunk[4][8])
```

**Reads:** `Spelunk`  

### OverstimUnlocked

```python
if Spelunk("ShopUpgBonus", 6, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### PageReadingLVgains

**Inputs:** `t`

```python
floor((1 + (Log2(t / 100) + 3 * getLOG(t / 100)) + randomFloat())
  * (1 + Spelunk("ChapterBonus", 3, 3) / 100))
```

**Uses:** `Log2`, `Spelunk`, `getLOG`  

### PlayerSelectSlots

**Inputs:** `t`

```python
CustomLists.Spelunky[0 = PlayerSelectSlots][floor(t)]
```

**Reads:** `CustomLists`  

### POW

```python
cache.DNSM.SpelunkyDNpow = 1
if save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][4] > 0.5:
    cache.DNSM.SpelunkyDNpow = 5
        / pow(
            1
            + Spelunk("ElixirEffectQTY", 4, 0) / 100,
            save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][4] - 1
        )
return if save.OptionsListAccount[478] < 8 then 2
    else Spelunk("POW_base", 0, 0)
    * Spelunk("POW_multi", 0, 0)
    * cache.DNSM.SpelunkyDNpow
```

**Uses:** `Spelunk`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### POW_base

```python
1 + Spelunk("ShopUpgBonus", 0, 0)
```

**Uses:** `Spelunk`  

### POW_multi

```python
(1 + Summoning("WinBonus", 27, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 20, 0) / 100)
    * (1 + Thingies("ClamWorkBonus", 11, 0))
    * (
        30 * Breeding("PetArenaCrucBonus", "0", 3 = 1.30X TOTAL SPELUNKING POW, 0)
        + 50 * Breeding("PetArenaCrucBonus", "0", 8 = 1.50X TOTAL SPELUNKING POW, 0) + 1
    )
    * (1 + MenagerieStuff("BoostQTY", 22, 0) / 100)
    * (1 + OreMunch("UpgBonus", 1, 2) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 38, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 21, 0) / 100)
    * (1 + Minehead("Button_Bonuses", 6, 0) / 100)
    * (1 + 15 * save.Tasks[2][6][0] / 100)
    * max(1, pow(2, save.GemItemsPurchased[43]))
    * (
        max(1, Spelunk("ChapterBonus", 1, 2))
        * max(1, Spelunk("ChapterBonus", 5, 0))
        * max(1, Spelunk("ChapterBonus", 4, 2))
        * max(1, Spelunk("ChapterBonus", 6, 2))
        * max(1, Companions(143 = Boomy Mine))
        * max(1, 100 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][10])
        / (1 + min(99, 99 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][9]))
    )
    * (1 + Spelunk("ShopUpgBonus", 1, 0) / 100)
    * (1 + Thingies("DancingCoralBonus", 1, 0) / 100)
    * (
        1
        + (
            FarmingStuffs("CropSCbonus", 8, 0)
            + Sailing("SlabboBonus", 6, 0)
            + GamingStatType("MSA_Bonus", 9, 0)
            + cache.DNSM.MealBonusesS.SplkPOW
        ) / 100
    )
    * (1 + Spelunk("ShopUpgBonus", 2, 0) / 100)
    * (1 + save.OptionsListAccount[500] / 100)
    * (1 + Spelunk("ShopUpgBonus", 3, 0) / 100)
    * (1 + FarmingStuffs("StickerBonus", 6, 0) / 100)
    * (1 + GamingStatType("PaletteBonus", 13, 0) / 100)
    * (1 + Spelunk("ShopUpgBonus", 46, 0) / 100)
    * (1 + Spelunk("ShopUpgBonus", 54, 0) / 100)
    * (
        1
        + (
            FarmingStuffs("ExoticBonusQTY", 42, 0)
            + min(4 * RunCodeOfTypeXforThingY("CardLv", "w7a5"), 30)
        ) / 100
    )
    * (
        1
        + (
            Spelunk("ShopUpgBonus", 14, 0)
            + Spelunk("ShopUpgBonus", 15, 0)
            + Spelunk("ShopUpgBonus", 16, 0)
            + Spelunk("ShopUpgBonus", 17, 0)
        ) / 100
    )
```

**Uses:** `Breeding`, `Companions`, `FarmingStuffs`, `GamingStatType`, `JellyOperation`, `MenagerieStuff`, `Minehead`, `OreMunch`, `RunCodeOfTypeXforThingY`, `Sailing`, `Spelunk`, `Summoning`, `SushiStuff`, `Thingies`  
**Reads:** `DNSM`, `GemItemsPurchased`, `OptionsListAccount`, `PixelHelperActor`, `Tasks`  

**Engine residue:** `engine-behavior`

### PrismaDropChance

```python
1
    / (
        100
        * pow(
            1.5,
            save.Spelunk[4][4]
            + save.PixelHelperActor[26].ActorEvents_713._GenINFO[89]
        )
    )
    * (1 + Spelunk("ShopUpgBonus", 28, 0) / 100)
```

**Uses:** `Spelunk`  
**Reads:** `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`

### QuickRefUnlocked

```python
if save.KillsLeft2Advance[250][0] <= 0 then 1 else 0
```

**Reads:** `KillsLeft2Advance`  

### RockAmber

**Inputs:** `t`, `i`

```python
if CustomLists.SpelunkRocks[floor(i)][floor(t)][4] == 1 then max(1, 2 * min(2, i))
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][3]
    * (1 + 0.25 * (CustomLists.SpelunkRocks[floor(i)][floor(t)][5]
      - 1) * (save.PixelHelperActor[26].ActorEvents_713._GenINFO[70]
      - CustomLists.SpelunkRocks[floor(i)][floor(t)][6])) else max(1, 2
      * min(2, i))
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][3]
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RockHP

**Inputs:** `t`, `i`

```python
if CustomLists.SpelunkRocks[floor(i)][floor(t)][4] == 1
    then floor(
        CustomLists.SpelunkRocks[floor(i)][floor(t)][2]
        + (CustomLists.SpelunkRocks[floor(i)][floor(t)][5] - 1)
        * (
            save.PixelHelperActor[26].ActorEvents_713._GenINFO[70]
            - CustomLists.SpelunkRocks[floor(i)][floor(t)][6]
        )
    )
    else round(CustomLists.SpelunkRocks[floor(i)][floor(t)][2])
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RockPOWreq

**Inputs:** `t`, `i`

```python
if save.PixelHelperActor[26].ActorEvents_713._GenINFO[70] >= 3
    and save.OptionsListAccount[478] < 10 then 100000000
    else if CustomLists.SpelunkRocks[floor(i)][floor(t)][4] == 1 then 100
    * CustomLists.SpelunkRocks[floor(i)][0][7]
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][1]
    * pow(
        CustomLists.SpelunkRocks[floor(i)][floor(t)][5],
        round(max(0, save.PixelHelperActor[26].ActorEvents_713._GenINFO[70]
          - CustomLists.SpelunkRocks[floor(i)][floor(t)][6]))
    ) else 100
    * CustomLists.SpelunkRocks[floor(i)][0][7]
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][1]
```

**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RockTypeCreated

**Inputs:** `t`, `i`

```python
cache.DNSM.SpelunkyDN = 0
for index in range(floor(max(0, round(len(CustomLists.SpelunkRocks[floor(i)]) - 2)))):
    SpelunkRocks_entry = CustomLists.SpelunkRocks[floor(i)][round(index + 1)][6]
    if t >= SpelunkRocks_entry:
        if not (randomFloat() < (t - SpelunkRocks_entry) / max(1, t - SpelunkRocks_entry + 2 * SpelunkRocks_entry) * 1.5):
            break
        cache.DNSM.SpelunkyDN = round(index + 1)
return round(cache.DNSM.SpelunkyDN)
```

**Reads:** `CustomLists`, `DNSM`  

### ShadowStrikeChance

```python
Spelunk("ShopUpgBonus", 31, 0)
    * (1 + min(0.5, save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][7])) / 100
```

**Uses:** `Spelunk`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ShadowStrikeQTY

```python
floor(
    1
    + (
        Spelunk("ShopUpgBonus", 32, 0)
        + Spelunk("ElixirEffectQTY", 7, 0)
        * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][7]
    ) / 100 + randomFloat()
)
```

**Uses:** `Spelunk`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ShopUpgBonus

**Inputs:** `t`, `i` (read, then reused as a counter)

```python
if i == 1:
    return CustomLists.SpelunkUpg[floor(t)][4]
        * max(0, save.Spelunk[5][floor(t)])
if t != -1:
    temp = cache.DNSM.SpelunkyUpgTOT is not set
else:
    temp = true
if temp:
    temp = []
    cache.DNSM.SpelunkyUpgTOT = temp
    for r in range(len(CustomLists.SpelunkUpg)):
        cache.DNSM.SpelunkyUpgTOT.push(Spelunk("ShopUpgBonus", r, 1))
    cache.DNSM.SpelunkyUpgDN = 0
    for r in range(len(save.GetPlayersUsernames)):
        temp = cache.DNSM.SpelunkyUpgDN
        cache.DNSM.SpelunkyUpgDN = round(
            temp
            + max(
                0,
                save.PlayerDATABASE[str(save.GetPlayersUsernames[r])].Lv0[19]
            )
        )
    cache.DNSM.SpelunkyUpgTOT[0] *= cache.DNSM.SpelunkyUpgDN
    cache.DNSM.SpelunkyUpgTOT[8] *= (1 + cache.DNSM.SpelunkyUpgDN / 100)
    cache.DNSM.SpelunkyUpgTOT[1] *= (1 + 5 * len(save.Spelunk[6]) / 100)
    cache.DNSM.SpelunkyUpgTOT[10] *= (1 + 5 * len(save.Spelunk[6]) / 100)
    cache.DNSM.SpelunkyUpgDN = 0
    for r in range(len(save.Spelunk[1])):
        cache.DNSM.SpelunkyUpgDN = round(
            cache.DNSM.SpelunkyUpgDN
            + save.Spelunk[1][r]
        )
    cache.DNSM.SpelunkyUpgTOT[2] *= (2 + cache.DNSM.SpelunkyUpgDN / 100)
    cache.DNSM.SpelunkyUpgTOT[9] *= (1 + cache.DNSM.SpelunkyUpgDN / 100)
    cache.DNSM.SpelunkyUpgDN = 0
    for r in range(len(save.Spelunk[2])):
        cache.DNSM.SpelunkyUpgDN = round(
            cache.DNSM.SpelunkyUpgDN
            + ceil(getLOG(save.Spelunk[2][r]))
        )
    cache.DNSM.SpelunkyUpgTOT[3] *= (1 + 3 * cache.DNSM.SpelunkyUpgDN / 100)
    cache.DNSM.SpelunkyUpgTOT[7] = 15 + cache.DNSM.SpelunkyUpgTOT[7]
        / (250 + cache.DNSM.SpelunkyUpgTOT[7]) * 45
    cache.DNSM.SpelunkyUpgTOT[19] = max(10, 50 - cache.DNSM.SpelunkyUpgTOT[19])
    cache.DNSM.SpelunkyUpgTOT[25] = 1 + cache.DNSM.SpelunkyUpgTOT[25]
    cache.DNSM.SpelunkyUpgTOT[38] = 20 + cache.DNSM.SpelunkyUpgTOT[38]
    cache.DNSM.SpelunkyUpgTOT[44] *= Spelunk("GrandDiscoveries_Total", 0, 0)
    cache.DNSM.SpelunkyUpgTOT[45] *= Spelunk("GrandDiscoveries_Total", 0, 0)
    cache.DNSM.SpelunkyUpgTOT[46] *= Spelunk("GrandDiscoveries_Total", 0, 0)
    cache.DNSM.SpelunkyUpgDN = 0
    for r in range(len(save.Spelunk[1])):
        cache.DNSM.SpelunkyUpgDN = round(
            cache.DNSM.SpelunkyUpgDN
            + save.Spelunk[47][r]
        )
    cache.DNSM.SpelunkyUpgTOT[54] *= (1 + 5 * cache.DNSM.SpelunkyUpgDN / 100)
    cache.DNSM.SpelunkyUpgTOT[55] *= (1 + 5 * cache.DNSM.SpelunkyUpgDN / 100)
    cache.DNSM.SpelunkyUpgTOT[56] *= (1 + 5 * cache.DNSM.SpelunkyUpgDN / 100)
    cache.DNSM.SpelunkyUpgTOT[59] *= save.Spelunk[4][8]
    cache.DNSM.SpelunkyUpgTOT[60] *= save.Spelunk[4][8]
    cache.DNSM.SpelunkyUpgTOT[61] *= save.Spelunk[4][8]
return if cache.DNSM.SpelunkyUpgTOT is set
    then cache.DNSM.SpelunkyUpgTOT[floor(max(0, t))] else 0
```

**Uses:** `Spelunk`, `getLOG`, `push`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`, `Spelunk`  

### ShopUpgBuyable

**Inputs:** `t`

```python
if save.Spelunk[4][0] >= Spelunk("ShopUpgCost", t, 0)
    and save.Spelunk[5][floor(t)] < Spelunk("ShopUpgMaxLV", t, 0)
    and Spelunk("ShopUpgVisible", t, 0) == 1 then 1 else 0
```

**Uses:** `Spelunk`  
**Reads:** `Spelunk`  

### ShopUpgCost

**Inputs:** `t`

```python
Spelunk_entry = save.Spelunk[5][floor(t)]
temp = 1
    / (
        1
        + max(
            0,
            getbonus2(1, 235, -1)
            * cache.DNSM.CalcTalentMAP[235]
        ) / 100
    )
cache.DNSM.SpelunkyDN = temp
    * (1 / (1 + cache.DNSM.MealBonusesS.SplkUpg
      * max(1, min(2, 1 + floor(save.PlayerDATABASE[str(save.GetPlayersUsernames[0])].Lv0[19] / 50)))
      / 100)) * (10 + Spelunk_entry)
    * max(
        0.1, 1
        - (
            max(
                SushiStuff("RoG_BonusQTY", 6, 0),
                SushiStuff("RoG_BonusQTY", 27, 0)
            )
            + JellyOperation("RoG_BonusQTY", 22, 0)
        ) / 100
    )
    * CustomLists.SpelunkUpg[floor(t)][1]
    * pow(9.5, CustomLists.SpelunkUpg[floor(t)][7])
    * pow(6.3, CustomLists.SpelunkUpg[floor(t)][8])
if t >= 52:
    cache.DNSM.SpelunkyDN = 10000000 * cache.DNSM.SpelunkyDN
if t >= 66:
    cache.DNSM.SpelunkyDN = 1000000000 * cache.DNSM.SpelunkyDN
return if Spelunk_entry == -1 then cache.DNSM.SpelunkyDN else 0.25
    * cache.DNSM.SpelunkyDN
    * pow(CustomLists.SpelunkUpg[floor(t)][2], Spelunk_entry)
      + (pow(Spelunk_entry, 2) + 5 * Spelunk_entry)
```

**Uses:** `JellyOperation`, `SushiStuff`, `getbonus2`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`, `Spelunk`  

### ShopUpgMaxLV

**Inputs:** `t`

```python
if CustomLists.SpelunkUpg[floor(t)][9] == 1
    then CustomLists.SpelunkUpg[floor(t)][3]
    else round(CustomLists.SpelunkUpg[floor(t)][3])
```

**Reads:** `CustomLists`  

### ShopUpgVisible

**Inputs:** `t`

```python
if t == 0
    or save.Spelunk[5][floor(CustomLists.SpelunkUpg[floor(t)][6])] >= 0 then 1 else 0
```

**Reads:** `CustomLists`, `Spelunk`  

### SpelunkingEfficiency

```python
(
    10
    + Spelunk("ChapterBonus", 0, 0)
    + Spelunk("ChapterBonus", 1, 0)
)
    * max(1, 1 + (SkillStats("AllEfficiencies") - 1) / 20)
    * (1 + 30 * RiftStuff("RiftSkillBonus,18", 1) / 100)
    * (1 + Spelunk("ShopUpgBonus", 56, 0) / 100)
    * (1 + Spelunk("ChapterBonus", 0, 1) / 100)
    * max(1, getbonus2(1, 237, -1))
    * (
        1
        + (
            StampBonus("spelunkeff")
            + CardBonus(98 = +{% Spelunking Efficiency)
            + cache.DNSM.AlchVials["7spelunkeff"]
            + cache.DNSM.AlchBubbles.A11
        ) / 100
    )
```

**Uses:** `CardBonus`, `RiftStuff`, `SkillStats`, `Spelunk`, `StampBonus`, `getbonus2`  
**Reads:** `DNSM`  

**Follows on to:** [AllEfficiencies](SkillStats.md#allefficiencies)

### SpelunkingExpMulti

```python
max(
    1,
    Holes("GambitBonuses", 14, 0) / 100
    + (
        1
        + (
            25 * RiftStuff("RiftSkillBonus,18", 0)
            + FarmingStuffs("ExoticBonusQTY", 47, 0)
            + CardBonus(97 = +{% Spelunking EXP)
            + Spelunk("ChapterBonus", 1, 1)
            + Spelunk("ChapterBonus", 6, 0)
            + Spelunk("ChapterBonus", 3, 1)
        ) / 100
    )
    * (
        1
        + (
            ArcadeBonus(56 = +{% Spelunk XP multi)
            + Spelunk("ShopUpgBonus", 59, 0)
        ) / 100
    )
    * max(1, RandomEvent("KillroyBonuses", 5, 0))
    * SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            Spelunk("ShopUpgBonus", 45, 0)
            + GoldFoodBonuses("SpelunkEXPz")
            + cache.DNSM.MealBonusesS.SplkExp
            + StampBonus("spelunkxp")
            + ArbitraryCode("StatueBonusGiven30")
        ) / 100
    )
    * (1 + SkillStats("AllSkillxpz") / 10 / 100)
    * max(1, getbonus2(2, 236, -1))
    * (1 + min(1, GetSetBonus("PREHISTORIC_SET", "Bonus", 0, 0) / 100))
)
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `CardBonus`, `FarmingStuffs`, `GetSetBonus`, `GoldFoodBonuses`, `Holes`, `RandomEvent`, `RiftStuff`, `SkillStats`, `Spelunk`, `StampBonus`, `getbonus2`  
**Reads:** `DNSM`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti), [AllSkillxpz](SkillStats.md#allskillxpz)

### SpelunkingMultiOre

```python
min(
    100, 2
    + cache.DNSM.AlchBubbles.W11
    + JellyOperation("RoG_BonusQTY", 47, 0)
)
```

**Uses:** `JellyOperation`  
**Reads:** `DNSM`  

### SpelunkingOreValue

```python
if "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return floor(max(pow(Spelunk("SpelunkingEfficiency", 0, 0)
      / (10 * save.MonsterDefinitionsGET[save.AFKtarget].Defence), 0.25
      + ArbitraryCode("SpelunkingProwess")), 1))
else:
    return 1
```

**Uses:** `ArbitraryCode`, `Spelunk`  
**Reads:** `AFKtarget`, `MonsterDefinitionsGET`  

### SpelunkingSpeed

```python
max(
    2, 40
    / (
        1
        + (
            Talent(1, 637 = ACTION FRENZY)
            + EtcBonus("61" = % ALL SKILL SPEED)
            + round(MainframeBonus(112) / 20)
            + cache.DNSM.AlchVials["7spelunkspd"]
            + Spelunk("ChapterBonus", 0, 2)
            + getbonus2(2, 237, -1)
        ) / 100
    )
)
```

**Uses:** `EtcBonus`, `MainframeBonus`, `Spelunk`, `Talent`, `getbonus2`  
**Reads:** `DNSM`  

### StaminaBarWidth

**Inputs:** `t`

```python
min(364, ceil(75 + (5 * Log2(t) + (10 * getLOG(t) + min(20, t / 8)))))
```

**Uses:** `Log2`, `getLOG`  

### StaminaCostMulti

```python
(1 + min(2, 2 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][9]))
    * max(1, 4 * save.PixelHelperActor[26].ActorEvents_713._GenINFO[107][10])
    * (1 + 29 * save.Spelunk[4][10])
```

**Reads:** `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`

### StaminaMax

**Inputs:** `t`

```python
if t >= len(save.GetPlayersUsernames):
    cache.DNSM.SpelunkyDN = 25
else:
    if save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]:
        temp = max(0, save.Lv0[19])
    else:
        temp = max(
            0,
            save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[19]
        )
    cache.DNSM.SpelunkyDN = temp
return floor(
    Spelunk("ShopUpgBonus", 61, 0)
    + (
        20
        * save.Tasks[2][6][2] + 10
        * Companions(148 = Glowfish)
    )
    + (14 + (cache.DNSM.SpelunkyDN
      + (Spelunk("ShopUpgBonus", 4, 0)
      * floor(cache.DNSM.SpelunkyDN / 10)
      + (Spelunk("ChapterBonus", 2, 0) + (15 * RiftStuff("RiftSkillBonus,18", 3) + (Spelunk("ShopUpgBonus", 5, 0) + (Spelunk("ChapterBonus", 3, 0) + getbonus2(1, 236, -1))))))))
      * (1 + Spelunk("BigFishBonuses", 1, 0)
      / 100) * (1 + Companions(148 = Glowfish)
      / 100)
)
```

**Uses:** `Companions`, `RiftStuff`, `Spelunk`, `getbonus2`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`, `Tasks`, `UserInfo`  

### StaminaRegenRate

```python
5
    * (1 + Summoning2("MeritocBonusz", 17, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 30, 0) / 100)
    * max(1, RoyalG("OutpostROGbon", 2, 0))
    * (1 + SushiStuff("RoG_BonusQTY", 11, 0) / 100)
    * (
        1
        + (
            Spelunk("ShopUpgBonus", 5, 0)
            + cache.DNSM.AlchBubbles.Y11
            + Spelunk("ChapterBonus", 2, 1)
            + Spelunk("ChapterBonus", 5, 2)
            + 10 * RiftStuff("RiftSkillBonus,18", 5)
            + min(2 * RunCodeOfTypeXforThingY("CardLv", "w7a10"), 20)
        ) / 100
    )
```

**Uses:** `RiftStuff`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Spelunk`, `Summoning2`, `SushiStuff`, `Thingies`  
**Reads:** `DNSM`  

### TollExitTax

```python
1 - Spelunk("ShopUpgBonus", 19, 0) / 100
```

**Uses:** `Spelunk`  

### ToolkitUnlocked

```python
if Spelunk("ShopUpgBonus", 14, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### ToolUnlocked

**Inputs:** `t`

```python
if t == 0 or t == 1
    and Spelunk("ShopUpgBonus", 14, 0) >= 1 or t == 2
    and Spelunk("ShopUpgBonus", 15, 0) >= 1 or t == 3
    and Spelunk("ShopUpgBonus", 16, 0) >= 1 or t == 4
    and Spelunk("ShopUpgBonus", 17, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### TrackometerUnlocked

```python
if Spelunk("ShopUpgBonus", 59, 1) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### w7itemDropChance

**Inputs:** `t`

```python
t / (t + 40) * 0.2
```
