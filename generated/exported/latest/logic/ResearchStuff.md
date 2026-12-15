# ResearchStuff

48 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AFKgainsRatePCT](#afkgainsratepct)
- [CanRotateShapes](#canrotateshapes)
- [CanWeLevelUpObservations](#canwelevelupobservations)
- [FarmingStickerDMG_unlocked](#farmingstickerdmg_unlocked)
- [FarmingStickersUnlocked](#farmingstickersunlocked)
- [GreenSigilsUnlocked](#greensigilsunlocked)
- [GreenSigilTrueDMG](#greensigiltruedmg)
- [Grid_Bonus](#grid_bonus)
- [Grid_Bonus_Allmulti](#grid_bonus_allmulti)
- [Grid_CanWeSelect](#grid_canweselect)
- [Grid_CanWeUpgrade](#grid_canweupgrade)
- [Grid_CanWeUseButton](#grid_canweusebutton)
- [Grid_MaxLV](#grid_maxlv)
- [Grid_PTSavailable](#grid_ptsavailable)
- [Grid_PTSearned](#grid_ptsearned)
- [Grid_PTSspent](#grid_ptsspent)
- [Kalei_MultiBase](#kalei_multibase)
- [Kalei_MultiTot](#kalei_multitot)
- [KaleidoscopeOwned](#kaleidoscopeowned)
- [KingRatUnlocked](#kingratunlocked)
- [MagnifiersOwned](#magnifiersowned)
- [MagnifiersPerSlot](#magnifiersperslot)
- [MaxRoll](#maxroll)
- [MinRoll](#minroll)
- [MSA_BonusRewards](#msa_bonusrewards)
- [ObservationInsightExpRate](#observationinsightexprate)
- [ObservationInsightExpREQ](#observationinsightexpreq)
- [OccurrencesToBeFound](#occurrencestobefound)
- [OccurrenceYspacing](#occurrenceyspacing)
- [OpticalMonocleOwned](#opticalmonocleowned)
- [PostyNotesOwned](#postynotesowned)
- [RefineryTab3Unlocked](#refinerytab3unlocked)
- [RefineryTabsOwned](#refinerytabsowned)
- [ResearchEXPmulti](#researchexpmulti)
- [ResearchEXPrateObj](#researchexprateobj)
- [ResearchEXPrateTOT](#researchexpratetot)
- [RollsPerDay](#rollsperday)
- [ShapesOwned](#shapesowned)
- [SmallCogBonus](#smallcogbonus)
- [SmallCogBonusTOTAL](#smallcogbonustotal)
- [SmallCogSlotsUnlocked](#smallcogslotsunlocked)
- [TheMawIslandUnlocked](#themawislandunlocked)
- [TinyCogsPerDay](#tinycogsperday)
- [TinyCogsUnlocked](#tinycogsunlocked)
- [TotalObsLVs](#totalobslvs)
- [TotalOccurrencesFound](#totaloccurrencesfound)
- [TranscendentArtifactsUnlocked](#transcendentartifactsunlocked)
- [ZuperBitsUnlocked](#zuperbitsunlocked)

---

### AFKgainsRatePCT

```python
100 * AFKgainrates("Research")
```

**Uses:** `AFKgainrates`  

**Follows on to:** [Research](AFKgainrates.md#research)

### CanRotateShapes

```python
if save.Lv0[20] >= 90 then 1 else 0
```

**Reads:** `Lv0`  

### CanWeLevelUpObservations

```python
if ResearchStuff("Grid_Bonus", 91, 1) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### FarmingStickerDMG_unlocked

```python
if ResearchStuff("Grid_Bonus", 47, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### FarmingStickersUnlocked

```python
if ResearchStuff("Grid_Bonus", 88, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### GreenSigilsUnlocked

```python
if ResearchStuff("Grid_Bonus", 128, 0) >= 1
    and Spelunk("DoWeHaveLoreN1", 6, 0) == 1 then 1 else 0
```

**Uses:** `ResearchStuff`, `Spelunk`  

### GreenSigilTrueDMG

```python
if ResearchStuff("GreenSigilsUnlocked", 0, 0) == 1
    then 1 + ResearchStuff("Grid_Bonus", 127, 0)
    * Labb("TotalGreenSigils", "no", 0, 0) / 100 else 1
```

**Uses:** `Labb`, `ResearchStuff`  

### Grid_Bonus

**Inputs:** `t`, `i`

```python
if i == 1:
    return round(save.Research[0][floor(t)])
elif i == 2:
    if t == 31:
        return 25 * save.Research[0][floor(t)]
    elif t == 67 or t == 68 or t == 107:
        return ResearchStuff("Grid_Bonus", t, 0)
            * len(save.Research[11])
    elif t == 94:
        return ResearchStuff("Grid_Bonus", t, 0)
            * ResearchStuff("TotalObsLVs", 0, 0)
    elif t == 112:
        return ResearchStuff("Grid_Bonus", t, 0)
            * ResearchStuff("TotalOccurrencesFound", 0, 0)
    elif t == 151:
        return save.OptionsListAccount[500]
    elif t == 168:
        return ResearchStuff("Grid_Bonus", t, 0)
            * floor(Minehead("GlimboTotalTrades", 0, 0) / 100)
    else:
        return ResearchStuff("Grid_Bonus", t, 0)
elif save.Research[1][floor(t)] == -1:
    return CustomLists.ResGridSquares[floor(t)][2]
        * save.Research[0][floor(t)]
        * max(1, ResearchStuff("Grid_Bonus_Allmulti", 0, 0))
else:
    return CustomLists.ResGridSquares[floor(t)][2]
        * save.Research[0][floor(t)]
        * (
            1
            + CustomLists.Research[5 = Grid_Bonus][floor(save.Research[1][floor(t)])]
              / 100
        )
        * max(1, ResearchStuff("Grid_Bonus_Allmulti", 0, 0))
```

**Uses:** `Minehead`, `ResearchStuff`  
**Reads:** `CustomLists`, `OptionsListAccount`, `Research`  

### Grid_Bonus_Allmulti

```python
1 + (
    Companions(55 = Pirate Deckhand)
    + 5 * min(
        1,
        save.Research[0][173]
        * Companions(0 = King Doot)
    )
    + Dreamstuff("CloudBonus", 71)
    + Dreamstuff("CloudBonus", 72)
    + Dreamstuff("CloudBonus", 76)
    + SushiStuff("RoG_BonusQTY", 53, 0)
) / 100
```

**Uses:** `Companions`, `Dreamstuff`, `SushiStuff`  
**Reads:** `Research`  

### Grid_CanWeSelect

**Inputs:** `t`

```python
if t < 0:
    return 0
elif t % 20 >= 9
    and t % 20 <= 10
    and t >= 100
    and t <= 140
    or save.Research[0][floor(t)] >= 1:
    return 1
elif "Name" == CustomLists.ResGridSquares[floor(t)][0]:
    return 0
else:
    cache.DNSM.Res_SqSel = 0
    if t >= 20:
        if save.Research[0][floor(max(0, min(239, round(t - 20))))] >= 1:
            cache.DNSM.Res_SqSel = 1
    if t % 20 != 0 and save.Research[0][floor(max(0, min(239, round(t - 1))))] >= 1:
        cache.DNSM.Res_SqSel = 1
    if t % 20 != 19 and save.Research[0][floor(max(0, min(239, round(t + 1))))] >= 1:
        cache.DNSM.Res_SqSel = 1
    if t < 220:
        if save.Research[0][floor(max(0, min(239, round(t + 20))))] >= 1:
            cache.DNSM.Res_SqSel = 1
    return if cache.DNSM.Res_SqSel == 1 then 1 else 0
```

**Reads:** `CustomLists`, `DNSM`, `Research`  

### Grid_CanWeUpgrade

**Inputs:** `t`

```python
if t < 0 then 0
    else if save.Research[0][floor(t)] < ResearchStuff("Grid_MaxLV", t, 0)
    and ResearchStuff("Grid_PTSavailable", 0, 0) > 0 then 1 else 0
```

**Uses:** `ResearchStuff`  
**Reads:** `Research`  

### Grid_CanWeUseButton

**Inputs:** `t`

```python
if t == 0:
    return if save.Lv0[20] >= 10 then 1 else 0
elif t == 1 and (save.Lv0[20] >= 20 or ResearchStuff("ShapesOwned", 0, 0) >= 1):
    return 1
else:
    return 0
```

**Uses:** `ResearchStuff`  
**Reads:** `Lv0`  

### Grid_MaxLV

**Inputs:** `t`

```python
round(CustomLists.ResGridSquares[floor(t)][1])
```

**Reads:** `CustomLists`  

### Grid_PTSavailable

```python
round(
    ResearchStuff("Grid_PTSearned", 0, 0)
    - ResearchStuff("Grid_PTSspent", 0, 0)
)
```

**Uses:** `ResearchStuff`  

### Grid_PTSearned

```python
floor(
    save.Lv0[20]
    + 10 * Companions(153 = Rift Stalker)
    + 5 * CompLV2(153)
    + (
        SushiStuff("RoG_BonusQTY", 3, 0)
        + SushiStuff("RoG_BonusQTY", 13, 0)
        + min(10, round(save.Sailing[3][37]))
        + save.Tasks[2][6][3]
        + JellyOperation("RoG_BonusQTY", 4, 0)
        + JellyOperation("RoG_BonusQTY", 57, 0)
        + 5 * Thingies("Have_ban_k", 0, 0)
        + Summoning("EventShopOwned", 64, 0)
        + RiftStuff("RiftSkillBonus,19", 2)
        + RiftStuff("RiftSkillBonus,19", 4)
    )
    + floor(save.Lv0[20] / 10) * round(1
      + (min(1, floor(save.Lv0[20] / 60)) + ResearchStuff("Grid_Bonus", 50, 1)))
)
```

**Uses:** `CompLV2`, `Companions`, `JellyOperation`, `ResearchStuff`, `RiftStuff`, `Summoning`, `SushiStuff`, `Thingies`  
**Reads:** `Lv0`, `Sailing`, `Tasks`  

### Grid_PTSspent

**Inputs:** `t`

```python
if cache.DNSM.Grid_PTSspent is not set or t == -1:
    cache.DNSM.Grid_PTSspent = 0
    for index in range(len(save.Research[0])):
        cache.DNSM.Grid_PTSspent = round(
            cache.DNSM.Grid_PTSspent
            + save.Research[0][index]
        )
return round(cache.DNSM.Grid_PTSspent)
```

**Reads:** `DNSM`, `Research`  

### Kalei_MultiBase

```python
(
    30
    + ResearchStuff("Grid_Bonus", 52, 0)
    + ResearchStuff("Grid_Bonus", 72, 0)
    + 6 * Ninja("EmporiumBonus", 46, 0)
    + JellyOperation("RoG_BonusQTY", 25, 0)
) / 100
```

**Uses:** `JellyOperation`, `Ninja`, `ResearchStuff`  

### Kalei_MultiTot

**Inputs:** `t`, `i` (read, then reused as a counter)

```python
n = cache.DNSM
if cache.DNSM.ResearchKalMap is not set or i == 999:
    n = cache.DNSM
    r = new StringMap()
    n.ResearchKalMap = r
    for s in range(round(len(save.Research[5]) / 4)):
        if save.Research[5][round(4 * s + 3)] == 2
            and save.Research[5][round(4 * s + 2)] >= 0:
            if save.Research[5][round(4 * s + 2)] % 8 != 7:
                n = cache.DNSM.ResearchKalMap
                temp = str((save.Research[5][round(4 * s + 2)] + 1))
                r = cache.DNSM.ResearchKalMap
                r = r[str((save.Research[5][round(4 * s + 2)] + 1))] + 1
                n[temp] = r
            if save.Research[5][round(4 * s + 2)] % 8 != 0:
                n = cache.DNSM.ResearchKalMap
                temp = str((save.Research[5][round(4 * s + 2)] + -1))
                r = cache.DNSM.ResearchKalMap
                r = r[str((save.Research[5][round(4 * s + 2)] + -1))] + 1
                n[temp] = r
            if save.Research[5][round(4 * s + 2)] > 7:
                n = cache.DNSM.ResearchKalMap
                temp = str((save.Research[5][round(4 * s + 2)] + -8))
                r = cache.DNSM.ResearchKalMap
                r = r[str((save.Research[5][round(4 * s + 2)] + -8))] + 1
                n[temp] = r
            if save.Research[5][round(4 * s + 2)] < 72:
                n = cache.DNSM.ResearchKalMap
                temp = str((save.Research[5][round(4 * s + 2)] + 8))
                r = cache.DNSM.ResearchKalMap
                s = str((save.Research[5][round(4 * s + 2)] + 8))
                n[temp] = r[s] + 1
return 1 + cache.DNSM.ResearchKalMap[str(t)]
    * ResearchStuff("Kalei_MultiBase", 0, 0)
```

**Uses:** `ResearchStuff`  
**Reads:** `DNSM`, `Research`  

### KaleidoscopeOwned

```python
round(
    ResearchStuff("Grid_Bonus", 72, 1)
    + Summoning("EventShopOwned", 33, 0)
)
```

**Uses:** `ResearchStuff`, `Summoning`  

### KingRatUnlocked

```python
if ResearchStuff("Grid_Bonus", 108, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### MagnifiersOwned

```python
min(
    80,
    round(
        1
        + (
            ResearchStuff("KaleidoscopeOwned", 0, 0)
            + ResearchStuff("OpticalMonocleOwned", 0, 0)
        )
        + (
            Minehead("BonusQTY", 2, 0)
            + Minehead("BonusQTY", 12, 0)
            + Minehead("BonusQTY", 20, 0)
            + Summoning("EventShopOwned", 34, 0)
            + Companions(153 = Rift Stalker)
            + SushiStuff("RoG_BonusQTY", 8, 0)
        )
        + min(1, floor(save.Lv0[20] / 10))
        + min(1, floor(save.Lv0[20] / 100))
        + min(1, floor(save.Lv0[20] / 130))
        + min(1, floor(save.Lv0[20] / 140))
    )
)
```

**Uses:** `Companions`, `Minehead`, `ResearchStuff`, `Summoning`, `SushiStuff`  
**Reads:** `Lv0`  

### MagnifiersPerSlot

```python
min(
    4,
    round(
        1
        + min(1, floor(save.Lv0[20] / 40))
        + min(1, floor(save.Lv0[20] / 70))
        + min(1, floor(save.Lv0[20] / 120))
    )
)
```

**Reads:** `Lv0`  

### MaxRoll

```python
floor(
    100
    + ResearchStuff("Grid_Bonus", 51, 1)
    + SushiStuff("RoG_BonusQTY", 30, 0)
    + JellyOperation("RoG_BonusQTY", 12, 0)
    + RiftStuff("RiftSkillBonus,19", 6)
)
```

**Uses:** `JellyOperation`, `ResearchStuff`, `RiftStuff`, `SushiStuff`  

### MinRoll

```python
floor(
    1
    + min(
        save.OptionsListAccount[514]
        * ResearchStuff("Grid_Bonus", 31, 1),
        ResearchStuff("Grid_Bonus", 31, 2)
    )
    + RiftStuff("RiftSkillBonus,19", 1)
)
```

**Uses:** `ResearchStuff`, `RiftStuff`  
**Reads:** `OptionsListAccount`  

### MSA_BonusRewards

```python
if ResearchStuff("Grid_Bonus", 170, 0) >= 1
    and save.OptionsListAccount[501] == 0
    then 1 + ResearchStuff("Grid_Bonus", 170, 0) / 100 else 1
```

**Uses:** `ResearchStuff`  
**Reads:** `OptionsListAccount`  

### ObservationInsightExpRate

**Inputs:** `t`

```python
cache.DNSM.ResearchInsightDN = 0
for index in range(round(len(save.Research[5]) / 4)):
    if save.Research[5][round(4 * index + 3)] == 1
        and save.Research[5][round(4 * index + 2)] == t:
        cache.DNSM.ResearchInsightDN += 1
cache.DNSM.ResearchInsightDN = 3
    * cache.DNSM.ResearchInsightDN
    * (
        1
        + (
            ResearchStuff("Grid_Bonus", 92, 0)
            + ResearchStuff("Grid_Bonus", 91, 0)
        ) / 100
    )
    * (1 + 35 * Ninja("EmporiumBonus", 46, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 7, 0) / 100)
    * ResearchStuff("Kalei_MultiTot", t, 0)
return cache.DNSM.ResearchInsightDN
```

**Uses:** `JellyOperation`, `Ninja`, `ResearchStuff`  
**Reads:** `DNSM`, `Research`  

### ObservationInsightExpREQ

**Inputs:** `t`

```python
(2 + 0.7 * t)
    * pow(1.75 + t / 200, save.Research[4][floor(t)])
    * (1 + pow(t, 2) / 100) + save.Research[4][floor(t)]
```

**Reads:** `Research`  

### OccurrencesToBeFound

```python
if save.Lv0[20] < 1 then 0
    else if save.Research[2][0] == 0 then 1
    else min(
        43, 5
        * floor((save.Lv0[20] + 10) / 10)
        - floor(save.Lv0[20] / 20)
        - floor(save.Lv0[20] / 30)
        - floor(save.Lv0[20] / 50)
    )
```

**Reads:** `Lv0`, `Research`  

### OccurrenceYspacing

```python
if ResearchStuff("OccurrencesToBeFound", 0, 0) < 65 then 40
    else if ResearchStuff("OccurrencesToBeFound", 0, 0) < 73 then 37 else 33
```

**Uses:** `ResearchStuff`  

### OpticalMonocleOwned

```python
round(ResearchStuff("Grid_Bonus", 91, 1))
```

**Uses:** `ResearchStuff`  

### PostyNotesOwned

```python
min(14, floor(save.Lv0[20] / 10))
```

**Reads:** `Lv0`  

### RefineryTab3Unlocked

```python
if ResearchStuff("Grid_Bonus", 49, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### RefineryTabsOwned

```python
round(2 + ResearchStuff("RefineryTab3Unlocked", 0, 0))
```

**Uses:** `ResearchStuff`  

### ResearchEXPmulti

```python
(
    1
    + (
        FarmingStuffs("StickerBonus", 1, 99)
        + cache.DNSM.MealBonusesS.ResearchXP
        + Thingies("DancingCoralBonus", 4, 0)
        + FarmingStuffs("CropSCbonus", 9, 0)
        + ResearchStuff("Grid_Bonus", 50, 0)
        + ResearchStuff("Grid_Bonus", 90, 0)
        + ResearchStuff("Grid_Bonus", 110, 0)
        + ResearchStuff("Grid_Bonus", 112, 2)
        + Thingies("ZenithMarketBonus", 8, 0)
        + GamingStatType("MSA_Bonus", 10, 0)
        + Sailing("SlabboBonus", 7, 0)
        + Thingies("LoreEpiBon", 7, 0)
        + min(RunCodeOfTypeXforThingY("CardLv", "w7b1"), 10)
        + min(2 * RunCodeOfTypeXforThingY("CardLv", "w7b4"), 15)
        + min(50, GetSetBonus("PREHISTORIC_SET", "Bonus", 0, 0))
        + ResearchStuff("Grid_Bonus", 94, 2)
        + ResearchStuff("Grid_Bonus", 31, 0)
        + ResearchStuff("Grid_Bonus", 51, 0)
        + min(RunCodeOfTypeXforThingY("CardLv", "w7a11"), 10)
        + min(3 * RunCodeOfTypeXforThingY("CardLv", "w7b8"), 20)
        + Spelunk("ShopUpgBonus", 63, 0)
        + 25 * Breeding("PetArenaCrucBonus", "0", 2 = +25% RESEARCH EXP GAINS, 0)
        + 35 * Breeding("PetArenaCrucBonus", "0", 8 = 1.50X TOTAL SPELUNKING POW, 0)
        + 10 * RiftStuff("RiftSkillBonus,19", 0)
        + 15 * RiftStuff("RiftSkillBonus,19", 3)
        + OreMunch("UpgBonus", 1, 3)
    ) / 100
)
    * (1 + ResearchStuff("Grid_Bonus", 70, 0) / 100)
    * max(1, min(15, 1 + EtcBonus("108" = % RESEARCH EXP) / 100))
    * (1 + FarmingStuffs("StickerBonus", 1, 100) / 100)
    * (1 + 10 * RiftStuff("RiftSkillBonus,19", 5) / 100)
    * (1 + 0.25 * Thingies("ClamWorkBonus", 9, 0))
    * (1 + 3 * save.Dream[14] / 100)
    * (1 + Minehead("Button_Bonuses", 0, 0) / 100)
    * (1 + ArcadeBonus(63 = }x Research XP) / 100)
    * Stuff2("CelestialSkullBonus", 2, 0)
    * max(1, RandomEvent("KillroyBonuses", 5, 0))
    * max(
        1,
        (1 + Companions(52 = Jellofish))
        * (
            1
            + Companions(153 = Rift Stalker)
            + CompLV2(153)
        )
        * (1 + 0.5 * CompLV2(54))
    )
    * (1 + SushiStuff("RoG_BonusQTY", 0, 0) / 100)
    * (1 + Holes2("Cglunko_upgBon", 11, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 2, 16) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 0, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 23, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 46, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 54, 0) / 100)
    * (1 + MenagerieStuff("BoostQTY", 3, 0) / 100)
    * max(1, RoyalG("OutpostROGbon", 1, 0))
```

**Uses:** `ArcadeBonus`, `Breeding`, `CompLV2`, `Companions`, `EtcBonus`, `FarmingStuffs`, `GamingStatType`, `GetSetBonus`, `Holes2`, `JellyOperation`, `MenagerieStuff`, `Minehead`, `OreMunch`, `RandomEvent`, `ResearchStuff`, `RiftStuff`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Sailing`, `Spelunk`, `Stuff2`, `SushiStuff`, `Thingies`  
**Reads:** `DNSM`, `Dream`  

### ResearchEXPrateObj

**Inputs:** `t`

```python
cache.DNSM.ResearchExpIndi2 = 0
for index in range(round(len(save.Research[5]) / 4)):
    if save.Research[5][round(4 * index + 3)] == 0
        and save.Research[5][round(4 * index + 2)] == t:
        cache.DNSM.ResearchExpIndi2 += 1
cache.DNSM.ResearchExpIndi = cache.DNSM.ResearchExpIndi2
  * ((4 + (t / 2 + floor(t / 4)))
  * (1 + pow(t, 1 + t / 15 * 0.4) / 10)
  + (pow(t, 1.5) + 1.5 * t))
cache.DNSM.ResearchExpIndi *= (
    1
    + ResearchStuff("Grid_Bonus", 93, 0)
    * save.Research[4][floor(t)] / 100
)
    * ResearchStuff("Kalei_MultiTot", t, 0)
return cache.DNSM.ResearchExpIndi
```

**Uses:** `ResearchStuff`  
**Reads:** `DNSM`, `Research`  

### ResearchEXPrateTOT

```python
cache.DNSM.ResearchExpTOT = 0
for index in range(floor(ResearchStuff("OccurrencesToBeFound", 0, 0))):
    cache.DNSM.ResearchExpTOT += ResearchStuff("ResearchEXPrateObj", index, 99)
return cache.DNSM.ResearchExpTOT
    * ResearchStuff("ResearchEXPmulti", 0, 0)
```

**Uses:** `ResearchStuff`  
**Reads:** `DNSM`  

### RollsPerDay

```python
round(
    3
    + ResearchStuff("Grid_Bonus", 90, 1)
    + 3 * Summoning("EventShopOwned", 35, 0)
    + SushiStuff("RoG_BonusQTY", 2, 0)
)
```

**Uses:** `ResearchStuff`, `Summoning`, `SushiStuff`  

### ShapesOwned

```python
min(
    10,
    round(
        Thingies("Have_ban_m", 0, 0)
        + Summoning("EventShopOwned", 36, 0)
        + min(
            1,
            max(
                0,
                floor(save.Lv0[20] / 20)
                * Companions(54 = Neonscale)
            )
        )
        + min(
            1,
            floor(save.Lv0[20] / 20)
            * Spelunk("DoWeHaveLoreN1", 7, 0)
        )
        + min(1, floor(save.Lv0[20] / 20))
        + min(1, floor(save.Lv0[20] / 30))
        + min(1, floor(save.Lv0[20] / 50))
        + min(1, floor(save.Lv0[20] / 80))
        + min(1, floor(save.Lv0[20] / 110))
    )
)
```

**Uses:** `Companions`, `Spelunk`, `Summoning`, `Thingies`  
**Reads:** `Lv0`  

### SmallCogBonus

**Inputs:** `t`, `i`

```python
if t == 0 then round(2 * (25 + 25 * pow(i, 2))
  * (1 + i / 5)) else if t == 1 then round(4
  * (25 + 25 * pow(i, 2)) * (1 + i / 5)) else round((25 + 25 * pow(i, 2))
  * (1 + i / 5))
```

### SmallCogBonusTOTAL

**Inputs:** `t`

```python
if cache.DNSM.SCBcogTot is not set or t == -1:
    cache.DNSM.SCBcogTot = []
    cache.DNSM.SCBcogTot.push(0)
    cache.DNSM.SCBcogTot.push(0)
    cache.DNSM.SCBcogTot.push(0)
    for index in range(24): # walks save.CogOrder[228..251]
        CogOrder_entry = str(save.CogOrder[round(228 + index)])
        if "CogSm" in CogOrder_entry:
            cache.DNSM.SCBcogTot[save.Number2Letter.indexOf(CogOrder_entry.charAt(5))] += ResearchStuff("SmallCogBonus", save.Number2Letter.indexOf(CogOrder_entry.charAt(5)), round(CogOrder_entry.substring(6, len(CogOrder_entry))))
return if t == -1 then 0 else round(cache.DNSM.SCBcogTot[floor(t)])
```

**Uses:** `ResearchStuff`, `charAt`, `indexOf`, `push`, `substring`  
**Reads:** `CogOrder`, `DNSM`, `Number2Letter`  

**Engine residue:** `index-search`

### SmallCogSlotsUnlocked

```python
if ResearchStuff("TinyCogsUnlocked", 0, 0) == 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### TheMawIslandUnlocked

```python
if ResearchStuff("Grid_Bonus", 106, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### TinyCogsPerDay

```python
round(
    (
        ResearchStuff("TinyCogsUnlocked", 0, 0)
        + SushiStuff("RoG_BonusQTY", 40, 0)
    )
    * max(1, 1 + Summoning("EventShopOwned", 39, 0))
)
```

**Uses:** `ResearchStuff`, `Summoning`, `SushiStuff`  

### TinyCogsUnlocked

```python
if ResearchStuff("Grid_Bonus", 89, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### TotalObsLVs

**Inputs:** `t`

```python
if cache.DNSM.TotOccLVz is not set or t == -1:
    cache.DNSM.TotOccLVz = 0
    for index in range(floor(ResearchStuff("OccurrencesToBeFound", 0, 0))):
        if save.Research[4][index] >= 1:
            cache.DNSM.TotOccLVz += save.Research[4][index]
return cache.DNSM.TotOccLVz
```

**Uses:** `ResearchStuff`  
**Reads:** `DNSM`, `Research`  

### TotalOccurrencesFound

**Inputs:** `t`

```python
if cache.DNSM.TotOccFnd is not set or t == -1:
    cache.DNSM.TotOccFnd = 0
    for index in range(floor(ResearchStuff("OccurrencesToBeFound", 0, 0))):
        if save.Research[2][index] >= 1:
            cache.DNSM.TotOccFnd += 1
return cache.DNSM.TotOccFnd
```

**Uses:** `ResearchStuff`  
**Reads:** `DNSM`, `Research`  

### TranscendentArtifactsUnlocked

```python
if ResearchStuff("Grid_Bonus", 109, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  

### ZuperBitsUnlocked

```python
if ResearchStuff("Grid_Bonus", 87, 0) >= 1 then 1 else 0
```

**Uses:** `ResearchStuff`  
