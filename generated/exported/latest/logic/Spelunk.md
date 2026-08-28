# Spelunk

82 rules, rewritten from the game bundle.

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

```
0
```

### 6starCards

```
if save.Spelunk[0][2] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### AmberDailyHaul

```
Spelunk("ShopUpgBonus", 13, 0) / 100
    * (1 + Minehead("BonusQTY", 22, 0) / 100)
```

**Uses:** `Minehead`, `Spelunk`  

### AmberDenominator

```
if Spelunk("ShopUpgBonus", 66, 0) >= 1 then 1000000000000000042420637374017961984
    else if Spelunk("ShopUpgBonus", 51, 0) >= 1 then 1000000000000000000000
    else if Spelunk("ShopUpgBonus", 41, 0) >= 1 then 1000000000
    else if Spelunk("ShopUpgBonus", 20, 0) >= 1 then 1000 else 1
```

**Uses:** `Spelunk`  

### AmberDropChance

```
min(
    0.8, 1
    / (1 + 19 * Spelunk("ShopUpgBonus", 67, 0))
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

```
1
    / (1 + 19 * Spelunk("ShopUpgBonus", 67, 0))
    * (
        (
            5
            + Spelunk("ShopUpgBonus", 42, 0)
            + Spelunk("ElixirEffectQTY", 6, 0)
              * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][6]
        ) / 100
    )
```

**Uses:** `Spelunk`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### AmberGain

```
cache.DNSM.SpelunkyDNamb = 0
if n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][3] > 0.5:
    cache.DNSM.SpelunkyDNamb = 0.1
        * Spelunk("ElixirEffectQTY", 3, 0)
        * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][3]
cache.DNSM.SpelunkyDNamb2 = 0
if n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][12] > 0.5:
    cache.DNSM.SpelunkyDNamb2 = 10
      * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][12]
return (1 + cache.DNSM.SpelunkyDNamb / 100)
    * (1 + cache.DNSM.SpelunkyDNamb2 / 100)
    * (1 + 24 * Spelunk("ShopUpgBonus", 67, 0))
    * (1 + ArcadeBonus(55 = +{% Spelunking Amber) / 100)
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
        * (n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[70]
          + 1) / 150
    )
    * (
        1
        + Spelunk("ShopUpgBonus", 35, 0)
        * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[90]
          / 100
    )
```

**Uses:** `ArcadeBonus`, `FarmingStuffs`, `Holes`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Spelunk`, `StampBonus`, `Summoning`, `SushiStuff`, `Thingies`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### AmberIndex

```
if Spelunk("AmberDenominator", 0, 0) == 1000000000000000042420637374017961984 then 4
    else if Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000 then 3
    else if Spelunk("AmberDenominator", 0, 0) == 1000000000 then 2
    else if Spelunk("AmberDenominator", 0, 0) == 1000 then 1 else 0
```

**Uses:** `Spelunk`  

### AutoFullClearNECESSARY

```
if save.OptionsListAccount[538] == 1 then 1 else 0
```

**Reads:** `OptionsListAccount`  

### BestToolUnlocked

```
cache.DNSM.SpelunkyDN = 0
for r in range(5):
    if Spelunk("ToolUnlocked", round(5 - r), 0) == 1:
        cache.DNSM.SpelunkyDN = round(5 - r)
        break
return round(cache.DNSM.SpelunkyDN)
```

**Uses:** `Spelunk`  
**Reads:** `DNSM`  

### BigFishBonuses

**Inputs:** `t`

```
if t != -1:
    _ = cache.DNSM.BigFishBon is not set
else:
    _ = true
if _:
    _ = []
    e = _
    cache.DNSM.BigFishBon = _
    for r in range(len(CustomLists.Spelunky[18 = BigFishCost])):
        cache.DNSM.BigFishBon.push(
            save.Spelunk[11][r]
            / (100 + save.Spelunk[11][r])
            * str(CustomLists.Spelunky[18 = BigFishCost][r]).split(",")[2]
        )
return cache.DNSM.BigFishBon[floor(max(0, t))]
```

**Uses:** `push`, `split`  
**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### BigFishCost

**Inputs:** `t`

```
pow(1.15, save.Spelunk[11][floor(t)])
    * pow(10.01, str(CustomLists.Spelunky[18 = BigFishCost][floor(t)]).split(",")[3])
```

**Uses:** `split`  
**Reads:** `CustomLists`, `Spelunk`  

### BiggestHaulUnlocked

```
if Spelunk("ShopUpgBonus", 11, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### blingbagDropChance

**Inputs:** `t`

```
if save.GemItemsPurchased[44] == 0 then 0 else (0.025 - t / (t + 50) * 0.014)
    * max(1, 1 + 50 * (save.GemItemsPurchased[44] - 1) / 100)
```

**Reads:** `GemItemsPurchased`  

### BonusDMG

```
1 + Spelunk("ShopUpgBonus", 33, 0) / 100
```

**Uses:** `Spelunk`  

### CanWeOveruseStamina

```
if GamingStatType("SuperBitType", 36, 0) == 1 then 1 else 0
```

**Uses:** `GamingStatType`  

### CanWeUseAUTO

```
if (Spelunk("ShopUpgBonus", 12, 0) == 1 or save.GemItemsPurchased[43] >= 1) and save.OptionsListAccount[478] >= 15 then 1 else 0
```

**Uses:** `Spelunk`  
**Reads:** `GemItemsPurchased`, `OptionsListAccount`  

### CanWeUseElixir

**Inputs:** `t`

```
if t == 0 and n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][floor(t)] >= 1 or t == 2 and n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][floor(t)] >= 1 then 0 else 1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### CavesUnlocked

```
cache.DNSM.SpelunkyDN = 1
for r in range(9):
    if save.Spelunk[0][r] >= 1:
        cache.DNSM.SpelunkyDN = 2 + r
return cache.DNSM.SpelunkyDN
```

**Reads:** `DNSM`, `Spelunk`  

### ChapterBonus

**Inputs:** `t`, `i`

```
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

```
if save.Spelunk[0][floor(t)] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### DuperBits

```
if save.Spelunk[0][1] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### ElixirEffectQTY

**Inputs:** `t`

```
CustomLists.Spelunky[17 = ElixirEffectQTY][floor(t)]
```

**Reads:** `CustomLists`  

### ElixirEquippedStatus

```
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

```
round(min(5, Spelunk("ShopUpgBonus", 25, 0)))
```

**Uses:** `Spelunk`  

### ElixirMemorizeSlots

```
round(Spelunk("ShopUpgBonus", 57, 0))
```

**Uses:** `Spelunk`  

### ElixirNotUsed

```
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

```
round(min(5, 1 + Spelunk("ShopUpgBonus", 24, 0)))
```

**Uses:** `Spelunk`  

### ElixirsOwned

```
round(min(12, Spelunk("ShopUpgBonus", 23, 0)))
```

**Uses:** `Spelunk`  

### ElixirsUnlocked

```
if Spelunk("ShopUpgBonus", 23, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### EscapeRopeChance

```
0.25
```

### ExaltDropChance

```
1
    / (
        60
        * pow(
            8,
            save.Spelunk[4][3]
            + n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[88]
        )
    )
    * (1 + Spelunk("ShopUpgBonus", 27, 0) / 100)
```

**Uses:** `Spelunk`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`, `engine-cast`

### GoldPieceDropChance

```
0.0001 * (1 + Spelunk("ShopUpgBonus", 30, 0) / 100)
```

**Uses:** `Spelunk`  

### GrandDiscoveries_FindChance

**Inputs:** `t`, `i`

```
if i == 999 then 0.00004
    * (1 + Spelunk("ShopUpgBonus", 43, 0) / 100)
    * (1 + Thingies("ZenithMarketBonus", 6, 0) / 100)
    * (1 + Spelunk("ChapterBonus", 4, 0) / 100)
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
    * (1 + Spelunk("ShopUpgBonus", 55, 0) / 100) else 0.00004
    * (1 + Spelunk("ShopUpgBonus", 43, 0) / 100)
    * (1 + Thingies("ZenithMarketBonus", 6, 0) / 100)
    * (1 + Spelunk("ChapterBonus", 4, 0) / 100)
    * (1 / pow(2, save.Spelunk[44][floor(t)]))
    * (1 + min(4, 4 * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][9]))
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
```

**Uses:** `Holes2`, `Minehead`, `Spelunk`, `SushiStuff`, `Thingies`, `__cast`, `getBehavior`, `getbonus2`  
**Reads:** `Lv0`, `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`, `engine-cast`

### GrandDiscoveries_Total

```
cache.DNSM.SpelunkyGrD = 0
for r in range(len(CustomLists.SpelunkRocks)):
    cache.DNSM.SpelunkyGrD = round(
        cache.DNSM.SpelunkyGrD
        + save.Spelunk[44][r]
    )
return cache.DNSM.SpelunkyGrD
```

**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### GridCoord

**Inputs:** `t`, `i`

```
if t == 0 then round(477 + 36 * (i - 12 * floor(i / 12))
  + -36 * floor(i / 12)) else round(26
  + 18 * (i - 12 * floor(i / 12))
  + 18 * floor(i / 12))
```

### HolesToNextFloor

```
floor(min(3, 1 + (randomFloat()
  + (Spelunk("ShopUpgBonus", 18, 0) + cache.DNSM.AlchBubbles.M11)
  / 100)))
```

**Uses:** `Spelunk`  
**Reads:** `DNSM`  

### isBigFishUpgUnlocked

**Inputs:** `t`

```
cache.DNSM.SpelunkyDN = 0
i = 0
for (i < len(s = keys(save.PlayerDATABASE))):
    _ = keys(save.PlayerDATABASE)[i++]
    cache.DNSM.SpelunkyDN += save.PlayerDATABASE[str(_)].Lv0[0]
return if cache.DNSM.SpelunkyDN > Spelunk(
    "BigFishUpgLVREQ", t, 0
) or t == 0 then 1 else 0
```

**Uses:** `Spelunk`  
**Reads:** `DNSM`, `PlayerDATABASE`  

**Engine residue:** `post-increment`, `uncounted-loop`

### ManicUnlocked

```
if Spelunk("ShopUpgBonus", 53, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### MaxDailyPageReads

```
5 + 3 * RiftStuff("RiftSkillBonus,18", 4)
```

**Uses:** `RiftStuff`  

### MiscDropChance

```
0.002 * (1 + Spelunk("ShopUpgBonus", 29, 0) / 100)
```

**Uses:** `Spelunk`  

### NovaBlastHitChance

```
Spelunk("ShopUpgBonus", 38, 0) / 100
```

**Uses:** `Spelunk`  

### OmnipotentArtifactsUnlocked

```
if save.Spelunk[0][0] >= 1 then 1 else 0
```

**Reads:** `Spelunk`  

### OverstimBonus

```
Spelunk("OverstimBonus_PerLV", 0, 0)
    * save.Spelunk[4][1]
```

**Uses:** `Spelunk`  
**Reads:** `Spelunk`  

### OverstimBonus2

**Inputs:** `t`

```
if t == 0 then Spelunk("ShopUpgBonus", 59, 1)
    * save.Spelunk[4][8]
    else if t == 1 then Spelunk("ShopUpgBonus", 60, 1)
    * save.Spelunk[4][8]
    else if t == 2 then Spelunk("ShopUpgBonus", 61, 1)
    * save.Spelunk[4][8] else 0
```

**Uses:** `Spelunk`  
**Reads:** `Spelunk`  

### OverstimBonus_PerLV

```
30 + Spelunk("ShopUpgBonus", 6, 0)
```

**Uses:** `Spelunk`  

### OverstimFillRate

```
Spelunk("ChapterBonus", 2, 2)
```

**Uses:** `Spelunk`  

### OverstimQtyREQ

```
100 * pow(1.3, save.Spelunk[4][1])
```

**Reads:** `Spelunk`  

### OverstimQtyREQ2

```
1000 * pow(1.5, save.Spelunk[4][8])
```

**Reads:** `Spelunk`  

### OverstimUnlocked

```
if Spelunk("ShopUpgBonus", 6, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### PageReadingLVgains

**Inputs:** `t`

```
floor((1 + (Log2(t / 100) + 3 * getLOG(t / 100)) + randomFloat())
  * (1 + Spelunk("ChapterBonus", 3, 3) / 100))
```

**Uses:** `Log2`, `Spelunk`, `getLOG`  

### PlayerSelectSlots

**Inputs:** `t`

```
CustomLists.Spelunky[0 = PlayerSelectSlots][floor(t)]
```

**Reads:** `CustomLists`  

### POW

```
cache.DNSM.SpelunkyDNpow = 1
if n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][4] > 0.5:
    cache.DNSM.SpelunkyDNpow = 5
        / pow(
            1
            + Spelunk("ElixirEffectQTY", 4, 0) / 100,
            n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][4]
              - 1
        )
return if save.OptionsListAccount[478] < 8 then 2
    else Spelunk("POW_base", 0, 0)
    * Spelunk("POW_multi", 0, 0)
    * cache.DNSM.SpelunkyDNpow
```

**Uses:** `Spelunk`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### POW_base

```
1 + Spelunk("ShopUpgBonus", 0, 0)
```

**Uses:** `Spelunk`  

### POW_multi

```
(1 + Summoning("WinBonus", 27, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 20, 0) / 100)
    * (1 + Minehead("Button_Bonuses", 6, 0) / 100)
    * max(1, pow(2, save.GemItemsPurchased[43]))
    * (
        max(1, Spelunk("ChapterBonus", 1, 2))
        * max(1, Spelunk("ChapterBonus", 5, 0))
        * max(1, Spelunk("ChapterBonus", 4, 2))
        * max(1, Companions(143 = Boomy Mine))
        * max(1, 100 * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][10])
        / (1 + min(99, 99 * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][9]))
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

**Uses:** `Companions`, `FarmingStuffs`, `GamingStatType`, `Minehead`, `RunCodeOfTypeXforThingY`, `Sailing`, `Spelunk`, `Summoning`, `SushiStuff`, `Thingies`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `GemItemsPurchased`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### PrismaDropChance

```
1
    / (
        100
        * pow(
            1.5,
            save.Spelunk[4][4]
            + n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[89]
        )
    )
    * (1 + Spelunk("ShopUpgBonus", 28, 0) / 100)
```

**Uses:** `Spelunk`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`, `engine-cast`

### QuickRefUnlocked

```
if save.KillsLeft2Advance[250][0] <= 0 then 1 else 0
```

**Reads:** `KillsLeft2Advance`  

### RockAmber

**Inputs:** `t`, `i`

```
if CustomLists.SpelunkRocks[floor(i)][floor(t)][4] == 1 then max(1, 2 * min(2, i))
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][3]
    * (1 + 0.25 * (CustomLists.SpelunkRocks[floor(i)][floor(t)][5]
      - 1) * (n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[70]
      - CustomLists.SpelunkRocks[floor(i)][floor(t)][6])) else max(1, 2
      * min(2, i))
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][3]
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### RockHP

**Inputs:** `t`, `i`

```
if CustomLists.SpelunkRocks[floor(i)][floor(t)][4] == 1 then floor(CustomLists.SpelunkRocks[floor(i)][floor(t)][2]
  + (CustomLists.SpelunkRocks[floor(i)][floor(t)][5]
  - 1) * (n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[70]
  - CustomLists.SpelunkRocks[floor(i)][floor(t)][6]))
    else round(CustomLists.SpelunkRocks[floor(i)][floor(t)][2])
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### RockPOWreq

**Inputs:** `t`, `i`

```
if n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[70] >= 3 and save.OptionsListAccount[478] < 10 then 100000000
    else if CustomLists.SpelunkRocks[floor(i)][floor(t)][4] == 1 then 100
    * CustomLists.SpelunkRocks[floor(i)][0][7]
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][1]
    * pow(
        CustomLists.SpelunkRocks[floor(i)][floor(t)][5],
        round(max(0, n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[70]
          - CustomLists.SpelunkRocks[floor(i)][floor(t)][6]))
    ) else 100
    * CustomLists.SpelunkRocks[floor(i)][0][7]
    * CustomLists.SpelunkRocks[floor(i)][floor(t)][1]
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### RockTypeCreated

**Inputs:** `t`, `i`

```
cache.DNSM.SpelunkyDN = 0
for r in range(floor(max(0, round(len(CustomLists.SpelunkRocks[floor(i)]) - 2)))):
    if t >= CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6]:
        if !(
            randomFloat() < (t - CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6])
            / max(
                1, t
                - CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6] + 2
                * CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6]
            ) * 1.5
        ):
            break
        cache.DNSM.SpelunkyDN = round(r + 1)
return round(cache.DNSM.SpelunkyDN)
```

**Reads:** `CustomLists`, `DNSM`  

### ShadowStrikeChance

```
Spelunk("ShopUpgBonus", 31, 0)
    * (1 + min(0.5, n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][7]))
      / 100
```

**Uses:** `Spelunk`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### ShadowStrikeQTY

```
floor(
    1
    + (
        Spelunk("ShopUpgBonus", 32, 0)
        + Spelunk("ElixirEffectQTY", 7, 0)
        * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][7]
    ) / 100 + randomFloat()
)
```

**Uses:** `Spelunk`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### ShopUpgBonus

**Inputs:** `t`, `i` (read, then reused as a counter)

```
if (save.PlayerDATABASE == 1):
    return CustomLists.SpelunkUpg[floor(t)][4]
        * max(0, save.Spelunk[5][floor(t)])
if t != -1:
    _ = cache.DNSM.SpelunkyUpgTOT is not set
else:
    _ = true
if _:
    _ = []
    e = _
    cache.DNSM.SpelunkyUpgTOT = _
    for r in range(len(CustomLists.SpelunkUpg)):
        cache.DNSM.SpelunkyUpgTOT.push(Spelunk("ShopUpgBonus", r, 1))
    cache.DNSM.SpelunkyUpgDN = 0
    for r in range(len(save.GetPlayersUsernames)):
        cache.DNSM.SpelunkyUpgDN = round(
            cache.DNSM.SpelunkyUpgDN
            + max(0, i[str(save.GetPlayersUsernames[r])].Lv0[19])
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
return if cache.DNSM.SpelunkyUpgTOT is set then cache.DNSM.SpelunkyUpgTOT[floor(max(0, t))] else 0
```

**Uses:** `Spelunk`, `getLOG`, `push`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`, `Spelunk`  

### ShopUpgBuyable

**Inputs:** `t`

```
if save.Spelunk[4][0] >= Spelunk("ShopUpgCost", t, 0) and save.Spelunk[5][floor(t)] < Spelunk("ShopUpgMaxLV", t, 0) and Spelunk("ShopUpgVisible", t, 0) == 1 then 1 else 0
```

**Uses:** `Spelunk`  
**Reads:** `Spelunk`  

### ShopUpgCost

**Inputs:** `t`

```
_ = 1
    / (
        1
        + max(
            0,
            getbonus2(1, 235, -1)
            * cache.DNSM.CalcTalentMAP[235]
        ) / 100
    )
cache.DNSM.SpelunkyDN = _
    * (
        1
        / (
            1
            + cache.DNSM.MealBonusesS.SplkUpg
            * max(
                1,
                min(
                    2, 1
                    + floor(
                        save.PlayerDATABASE[str(save.GetPlayersUsernames[0])].Lv0[19]
                          / 50
                    )
                )
            ) / 100
        )
    )
    * (10 + save.Spelunk[5][floor(t)])
    * max(
        0.1, 1
        - max(
            SushiStuff("RoG_BonusQTY", 6, 0),
            SushiStuff("RoG_BonusQTY", 27, 0)
        ) / 100
    )
    * CustomLists.SpelunkUpg[floor(t)][1]
    * pow(9.5, CustomLists.SpelunkUpg[floor(t)][7])
    * pow(6.3, CustomLists.SpelunkUpg[floor(t)][8])
if t >= 52:
    cache.DNSM.SpelunkyDN = 10000000 * cache.DNSM.SpelunkyDN
if t >= 66:
    cache.DNSM.SpelunkyDN = 1000000000 * cache.DNSM.SpelunkyDN
return if save.Spelunk[5][floor(t)] == -1 then cache.DNSM.SpelunkyDN else 0.25
    * cache.DNSM.SpelunkyDN
    * pow(CustomLists.SpelunkUpg[floor(t)][2], save.Spelunk[5][floor(t)])
      + (pow(save.Spelunk[5][floor(t)], 2) + 5 * save.Spelunk[5][floor(t)])
```

**Uses:** `SushiStuff`, `getbonus2`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `PlayerDATABASE`, `Spelunk`  

### ShopUpgMaxLV

**Inputs:** `t`

```
if CustomLists.SpelunkUpg[floor(t)][9] == 1 then CustomLists.SpelunkUpg[floor(t)][3]
    else round(CustomLists.SpelunkUpg[floor(t)][3])
```

**Reads:** `CustomLists`  

### ShopUpgVisible

**Inputs:** `t`

```
if t == 0 or save.Spelunk[5][floor(CustomLists.SpelunkUpg[floor(t)][6])] >= 0 then 1 else 0
```

**Reads:** `CustomLists`, `Spelunk`  

### SpelunkingEfficiency

```
(
    10
    + Spelunk("ChapterBonus", 0, 0)
    + Spelunk("ChapterBonus", 1, 0)
)
    * max(1, 1 + (SkillStats("AllEfficiencies") - 1) / 20)
    * (1 + 30 * RiftStuff("RiftSkillBonus,18", 1) / 100)
    * (1 + Spelunk("ShopUpgBonus", 56, 0) / 100)
    * (1 + Spelunk("ChapterBonus", 0, 1) / 100)
    * max(1, Talent(1, 237 = PIT O' PAGES))
      * (1 + (StampBonus("spelunkeff")
      + (CardBonus(98 = +{% Spelunking Efficiency)
      + (cache.DNSM.AlchVials["7spelunkeff"] + cache.DNSM.AlchBubbles.A11)))
      / 100)
```

**Uses:** `CardBonus`, `RiftStuff`, `SkillStats`, `Spelunk`, `StampBonus`, `Talent`  
**Reads:** `DNSM`  

**Follows on to:** [AllEfficiencies](SkillStats.md#allefficiencies)

### SpelunkingExpMulti

```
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
            + Spelunk("ChapterBonus", 3, 1)
        ) / 100
    )
    * (
        1
        + (
            RandomEvent("KillroyBonuses", 5, 0)
            + ArcadeBonus(56 = +{% Spelunk XP multi)
            + Spelunk("ShopUpgBonus", 59, 0)
        ) / 100
    )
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

```
min(99, 2 + cache.DNSM.AlchBubbles.W11)
```

**Reads:** `DNSM`  

### SpelunkingOreValue

```
if "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype then save.MonsterDefinitionsGET = save.MonsterDefinitionsGET
floor(max(pow(Spelunk("SpelunkingEfficiency", 0, 0)
  / (10 * save.MonsterDefinitionsGET[save.AFKtarget].Defence), 0.25
  + ArbitraryCode("SpelunkingProwess")), 1)) else 1
```

**Uses:** `ArbitraryCode`, `Spelunk`  
**Reads:** `AFKtarget`, `MonsterDefinitionsGET`  

### SpelunkingSpeed

```
max(2, 40 / (1 + (Talent(1, 637 = ACTION FRENZY)
  + (EtcBonus("61" = % ALL SKILL SPEED) + (round(MainframeBonus(112) / 20) + (cache.DNSM.AlchVials["7spelunkspd"] + (Spelunk("ChapterBonus", 0, 2) + Talent(2, 237 = PIT O' PAGES))))))
  / 100))
```

**Uses:** `EtcBonus`, `MainframeBonus`, `Spelunk`, `Talent`  
**Reads:** `DNSM`  

### StaminaBarWidth

**Inputs:** `t`

```
min(364, ceil(75 + (5 * Log2(t) + (10 * getLOG(t) + min(20, t / 8)))))
```

**Uses:** `Log2`, `getLOG`  

### StaminaCostMulti

```
(1 + min(2, 2 * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][9]))
    * max(1, 4 * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[107][10])
    * (1 + 29 * save.Spelunk[4][10])
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`, `Spelunk`  

**Engine residue:** `engine-behavior`, `engine-cast`

### StaminaMax

**Inputs:** `t`

```
if t >= len(save.GetPlayersUsernames):
    cache.DNSM.SpelunkyDN = 25
else:
    if save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]:
        _ = max(0, save.Lv0[19])
    else:
        _ = max(
            0,
            save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[19]
        )
    e.SpelunkyDN = _
return floor(
    Spelunk("ShopUpgBonus", 61, 0)
    + (
        14
        + cache.DNSM.SpelunkyDN
        + Spelunk("ShopUpgBonus", 4, 0) * floor(cache.DNSM.SpelunkyDN / 10)
        + Spelunk("ChapterBonus", 2, 0)
        + 15 * RiftStuff("RiftSkillBonus,18", 3)
        + Spelunk("ShopUpgBonus", 5, 0)
        + Spelunk("ChapterBonus", 3, 0)
        + getbonus2(1, 236, -1)
    )
    * (1 + Spelunk("BigFishBonuses", 1, 0) / 100)
)
```

**Uses:** `RiftStuff`, `Spelunk`, `getbonus2`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`, `UserInfo`  

### StaminaRegenRate

```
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

```
1 - Spelunk("ShopUpgBonus", 19, 0) / 100
```

**Uses:** `Spelunk`  

### ToolkitUnlocked

```
if Spelunk("ShopUpgBonus", 14, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### ToolUnlocked

**Inputs:** `t`

```
if t == 0 or t == 1 and Spelunk("ShopUpgBonus", 14, 0) >= 1 or t == 2 and Spelunk("ShopUpgBonus", 15, 0) >= 1 or t == 3 and Spelunk("ShopUpgBonus", 16, 0) >= 1 or t == 4 and Spelunk("ShopUpgBonus", 17, 0) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### TrackometerUnlocked

```
if Spelunk("ShopUpgBonus", 59, 1) >= 1 then 1 else 0
```

**Uses:** `Spelunk`  

### w7itemDropChance

**Inputs:** `t`

```
t / (t + 40) * 0.2
```
