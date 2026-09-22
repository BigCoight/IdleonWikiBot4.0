# Holes

105 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllMonuments_BonusLVs](#allmonuments_bonuslvs)
- [AmpDebuff](#ampdebuff)
- [AmpMulti](#ampmulti)
- [AmpStoneMAX](#ampstonemax)
- [AmpStonesOwned](#ampstonesowned)
- [B_UPG](#b_upg)
- [BellBonuss](#bellbonuss)
- [BellCosts](#bellcosts)
- [BellExpPerHR](#bellexpperhr)
- [BellEXPreq](#bellexpreq)
- [BellMethodsNewODDS](#bellmethodsnewodds)
- [BellMethodsOwned](#bellmethodsowned)
- [BellMethodsQTY](#bellmethodsqty)
- [BellTypesOwned](#belltypesowned)
- [BellUpgAfford](#bellupgafford)
- [BolaiaStudyRate](#bolaiastudyrate)
- [Bravery_BlueChestChanceDEC](#bravery_bluechestchancedec)
- [Bravery_MaxDMG](#bravery_maxdmg)
- [Bravery_MinDMG](#bravery_mindmg)
- [Bravery_MonsterHP](#bravery_monsterhp)
- [Bravery_OpalRewardChanceDEC](#bravery_opalrewardchancedec)
- [Bravery_SwordsOwned](#bravery_swordsowned)
- [BucketFillRate](#bucketfillrate)
- [BucketsOwned](#bucketsowned)
- [BuildCost](#buildcost)
- [CanFightMatriarch](#canfightmatriarch)
- [CanWeAfford_Harp](#canweafford_harp)
- [CanWeAfford_Jar](#canweafford_jar)
- [CanWeAfford_Well](#canweafford_well)
- [CanWeAffordCreate](#canweaffordcreate)
- [CanWeAffordMeasurement](#canweaffordmeasurement)
- [CanWeEnhanceCosmo](#canweenhancecosmo)
- [CavernsOwned](#cavernsowned)
- [CosmoBonusQTY](#cosmobonusqty)
- [CosmoPtsLeft](#cosmoptsleft)
- [CosmoUpgCoded](#cosmoupgcoded)
- [CosSchBlt](#cosschblt)
- [createOpal](#createopal)
- [EnhanceMaxLV](#enhancemaxlv)
- [FearMAX](#fearmax)
- [HarpEXPgain](#harpexpgain)
- [HarpNewNote_Cost](#harpnewnote_cost)
- [HarpNoteProduced](#harpnoteproduced)
- [HarpOpalOdds](#harpopalodds)
- [HarpPOWperHR](#harppowperhr)
- [HarpStringAllBonus](#harpstringallbonus)
- [HarpStringExpREQ](#harpstringexpreq)
- [HarpStringLVbonus](#harpstringlvbonus)
- [HoundNextOpalScoreReq](#houndnextopalscorereq)
- [J_Dismissals](#j_dismissals)
- [J_Happiness](#j_happiness)
- [J_StartCoins](#j_startcoins)
- [J_StartHealth](#j_starthealth)
- [JarAesthetic](#jaraesthetic)
- [JarBreakAllUnlocked](#jarbreakallunlocked)
- [JarEnchantChance](#jarenchantchance)
- [JarExtraUI](#jarextraui)
- [JarNewCollectibleChance](#jarnewcollectiblechance)
- [JarNewJar_Cost](#jarnewjar_cost)
- [JarOpalChance](#jaropalchance)
- [JarPosition](#jarposition)
- [JarProductionPerHR](#jarproductionperhr)
- [JarProductionREQ](#jarproductionreq)
- [JarProductionSlots](#jarproductionslots)
- [JarRupieExtraChance](#jarrupieextrachance)
- [JarRupieValue](#jarrupievalue)
- [JarTypesOwned](#jartypesowned)
- [Justice_BlueChestChanceDEC](#justice_bluechestchancedec)
- [Justice_OpalRewardChanceDEC](#justice_opalrewardchancedec)
- [LampBonuses](#lampbonuses)
- [LampWishCost](#lampwishcost)
- [LampWishPerDay](#lampwishperday)
- [MaxRerolls](#maxrerolls)
- [MaxRevisions](#maxrevisions)
- [MeasurementBaseBonus](#measurementbasebonus)
- [MeasurementBonusTOTAL](#measurementbonustotal)
- [MeasurementCost](#measurementcost)
- [MeasurementMulti](#measurementmulti)
- [MeasurementQTYfound](#measurementqtyfound)
- [MeasurementsOwned](#measurementsowned)
- [MonarchHP](#monarchhp)
- [MonumentHRbonuses](#monumenthrbonuses)
- [MonumentHRbonusMULTI](#monumenthrbonusmulti)
- [MonumentHRbonusPCT](#monumenthrbonuspct)
- [MonumentRewardMulti](#monumentrewardmulti)
- [MonumentRewardMulti_MaxLinearTime](#monumentrewardmulti_maxlineartime)
- [MonumentROGbonuses](#monumentrogbonuses)
- [MotherlodeEffBase](#motherlodeeffbase)
- [MPcostboost](#mpcostboost)
- [MushKillsLeft](#mushkillsleft)
- [OpalsOwnedToInvest](#opalsownedtoinvest)
- [PocketDivOwned](#pocketdivowned)
- [PreventUI](#preventui)
- [RingExtraLVdec](#ringextralvdec)
- [SchematicsAvailable](#schematicsavailable)
- [SedimentMax](#sedimentmax)
- [StringSlots](#stringslots)
- [StringTypesOwned](#stringtypesowned)
- [StringXpos](#stringxpos)
- [TotalOreREQ](#totalorereq)
- [VillagerExpPerHour](#villagerexpperhour)
- [VillagerExpREQ](#villagerexpreq)
- [VillagerLV](#villagerlv)
- [VillagersOwned](#villagersowned)
- [WellOpal_cost](#wellopal_cost)

---

### AllMonuments_BonusLVs

```python
max(1, 1 + Companions(135 = Royal Egg) / 100)
```

**Uses:** `Companions`  

### AmpDebuff

**Inputs:** `t`

```python
if t == 0:
    return (5000 + 800 * save.Holes[12][0])
        * pow(1.25, save.Holes[12][0])
elif t == 1:
    return (6000 + 4000 * save.Holes[12][1])
        * pow(1.3, save.Holes[12][1])
elif t == 2:
    return 5 * save.Holes[12][2]
elif t == 3:
    return (1 + save.Holes[12][3])
        * pow(1.05, save.Holes[12][3])
elif t == 4:
    return (1 + save.Holes[12][4])
        * pow(1.07, save.Holes[12][4])
elif t == 5:
    return 1 + save.Holes[12][5]
elif t == 6:
    return 4 * save.Holes[12][6]
else:
    return save.Holes[12][7] / 10
```

**Reads:** `Holes`  

### AmpMulti

```python
cache.DNSM.HoleozDNamptot = 0
for index in range(8):
    cache.DNSM.HoleozDNamptot += save.Holes[12][index]
return 0.5
    * Holes("B_UPG", 23, 1)
    * floor(cache.DNSM.HoleozDNamptot
      / 10) + (11 * save.Holes[12][0]
      + (9 * save.Holes[12][1] + (8
      * save.Holes[12][2] + (10 * save.Holes[12][3] + (8 * save.Holes[12][4] + (7 * save.Holes[12][5] + (10 * save.Holes[12][6] + 7 * save.Holes[12][7])))))))
      / 100 + 1
```

**Uses:** `Holes`  
**Reads:** `DNSM`, `Holes`  

### AmpStoneMAX

**Inputs:** `t`

```python
if t == 2:
    return 20
elif t == 4:
    return 30
elif t == 5:
    return 20
elif t == 6:
    return 24
elif t == 7:
    return 40
else:
    return 100
```

### AmpStonesOwned

```python
round(
    1
    + Holes("B_UPG", 16, 1)
    + Holes("B_UPG", 17, 1)
    + Holes("B_UPG", 18, 1)
    + Holes("B_UPG", 19, 1)
    + Holes("B_UPG", 20, 1)
    + Holes("B_UPG", 21, 1)
    + Holes("B_UPG", 22, 1)
)
```

**Uses:** `Holes`  

### B_UPG

**Inputs:** `t` (read, then reused as a counter), `i`

```python
if len(save.Holes) == 0 or save.Holes[13][floor(t)] == 0:
    return 0
if t == 14:
    if cache.DNSM.HoleozDNb14 is not set:
        cache.DNSM.HoleozDNb14 = 0
        for index in range(10):
            cache.DNSM.HoleozDNb14 += save.Holes[8][index]
        cache.DNSM.HoleozDNb14 *= (20 + Holes("StudyBolaiaBonuses", 0, 0))
    return cache.DNSM.HoleozDNb14
if t == 45:
    if cache.DNSM.HoleozDNb45 is not set:
        cache.DNSM.HoleozDNb45 = 0
        for index2 in range(len(save.Holes[16])):
            cache.DNSM.HoleozDNb45 += save.Holes[16][index2]
    return max(1, pow(1.1, floor(cache.DNSM.HoleozDNb45 / 25)))
if t == 46:
    return 5 * save.Holes[11][26]
elif t == 47:
    return 25 * save.Holes[11][26]
elif t == 48:
    return 10 * save.Holes[11][26]
elif t == 49:
    return i
        * (
            save.Holes[11][1]
            + save.Holes[11][3] * Holes("B_UPG", 50, 1)
            + save.Holes[11][5] * Holes("B_UPG", 79, 1)
            + save.Holes[11][7] * Holes("B_UPG", 98, 1)
        )
elif t == 52:
    return 60 * floor(getLOG(save.Holes[9][0]))
elif t == 53:
    return 4 * floor(getLOG(save.Holes[9][13]))
elif t == 54:
    return pow(1.2, floor(getLOG(save.Holes[9][15])))
elif t == 55:
    return 10 * floor(getLOG(save.Holes[9][11]))
elif t == 56:
    return pow(1.3, floor(getLOG(save.Holes[9][2])))
elif t == 57:
    return 20 * floor(getLOG(save.Holes[9][1]))
elif t == 58:
    return 5 * getLOG(save.Holes[11][32])
elif t == 59:
    return (
        save.Holes[11][33]
        + save.Holes[11][34]
        + save.Holes[11][35]
        + save.Holes[11][36]
    ) / 100 * 10
elif t == 82 or t == 83 or t == 84:
    return i * save.Holes[11][55]
else:
    return i
```

**Uses:** `Holes`, `getLOG`  
**Reads:** `DNSM`, `Holes`  

### BellBonuss

**Inputs:** `t`

```python
save.Holes[17][floor(t)]
    * CustomLists.HolesInfo[59 = BellBonuss][round(2 * t + 1)]
```

**Reads:** `CustomLists`, `Holes`  

### BellCosts

**Inputs:** `t`

```python
if t == 0 then CustomLists.HolesInfo[42 = BellCosts][floor(t)]
    * pow(1.25, save.Holes[16][floor(t)]) else if t == 2
    then CustomLists.HolesInfo[42 = BellCosts][floor(t)]
    * pow(1.5, save.Holes[16][floor(t)])
    else CustomLists.HolesInfo[42 = BellCosts][floor(t)]
    * pow(1.1, save.Holes[16][floor(t)])
```

**Reads:** `CustomLists`, `Holes`  

### BellExpPerHR

**Inputs:** `t`

```python
if t == 0:
    return 10
        * (1 + Holes("MonumentROGbonuses", 0, 7) / 100)
        * (1 + Holes("MeasurementBonusTOTAL", 2, 0) / 100)
        * (
            1
            + (
                Holes("BellMethodsQTY", 0, 0)
                + Holes("BellMethodsQTY", 2, 0)
                + Holes("BellMethodsQTY", 4, 0)
                + Holes("BellMethodsQTY", 5, 0)
            ) / 100
        )
        * (1 + Holes("JarCollectibleBonus", 11, 0) / 100)
        * (1 + Holes("JarCollectibleBonus", 36, 0) / 100)
elif t == 1:
    return 10
        * (1 + Holes("MonumentROGbonuses", 0, 7) / 100)
        * (1 + Holes("MeasurementBonusTOTAL", 2, 0) / 100)
        * (1 + Holes("BellMethodsQTY", 3, 0) / 100)
elif t == 2:
    return 10 * (1 + Holes("BellMethodsQTY", 1, 0) / 100)
else:
    return 10
```

**Uses:** `Holes`  

### BellEXPreq

**Inputs:** `t`

```python
if t == 0:
    return (5 + 3 * save.Holes[18][1])
        * pow(1.05, save.Holes[18][1])
elif t == 1:
    return (
        10
        + 10 * save.Holes[18][3]
        + pow(save.Holes[18][3], 2.5)
    )
        * pow(1.75, save.Holes[18][3])
elif t == 2:
    return 100 * pow(3, save.Holes[18][5])
else:
    return 25
```

**Reads:** `Holes`  

### BellMethodsNewODDS

```python
min(
    0.6
    / max(1, 0.8 * save.Holes[18][5] + 1)
    * (
        1
        + Holes("B_UPG", 43, 25)
        * save.Holes[11][31] / 100
    ), 0.9
)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### BellMethodsOwned

```python
min(6, save.Holes[18][5] + 1)
```

**Reads:** `Holes`  

### BellMethodsQTY

**Inputs:** `t`

```python
2
    * save.Holes[16][floor(t)]
    * max(
        1,
        Holes("B_UPG", 45, 0)
        * CustomLists.HolesInfo[61 = BellMethodsQTY][floor(t)]
    )
```

**Uses:** `Holes`  
**Reads:** `CustomLists`, `Holes`  

### BellTypesOwned

```python
3
```

### BellUpgAfford

**Inputs:** `t`

```python
if t == 0:
    cache.DNSM.HoleozDN = save.Money
elif t == 1:
    cache.DNSM.HoleozDN = save.Holes[9][3]
elif t == 2:
    cache.DNSM.HoleozDN = save.Gaming[0]
elif t == 3:
    cache.DNSM.HoleozDN = save.Holes[9][14]
elif t == 4:
    cache.DNSM.HoleozDN = save.Divinity[39]
elif t == 5:
    cache.DNSM.HoleozDN = save.Holes[9][25]
return if cache.DNSM.HoleozDN >= Holes(
    "BellCosts", t, 0
) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `DNSM`, `Divinity`, `Gaming`, `Holes`, `Money`  

### BolaiaStudyRate

```python
100
    * (1 + Holes2("Fountain_BonTOT", 1, 14) / 100)
    * (
        1
        + (
            5
            + Holes("B_UPG", 85, 2)
            + Holes("B_UPG", 87, 3)
            + Holes("B_UPG", 88, 5)
            + Holes("B_UPG", 99, 5)
        )
        * Holes("VillagerLV", 4, 0) / 100
    )
    * (
        1
        + (
            Holes("JarCollectibleBonus", 16, 0)
            + StampBonus("VillageStudy")
            + Holes("CosmoBonusQTY", 1, 4)
        ) / 100
    )
```

**Uses:** `Holes`, `Holes2`, `StampBonus`  

### Bravery_BlueChestChanceDEC

```python
0.001 * (1 + SushiStuff("RoG_BonusQTY", 52, 0) / 100)
```

**Uses:** `SushiStuff`  

### Bravery_MaxDMG

```python
(
    25 + 10
    * floor(save.Holes[14][0] / 6)
    * Holes("B_UPG", 24, 1)
)
    * (1 + Holes("MeasurementBonusTOTAL", 1, 0) / 100)
    * (
        1
        + Holes("B_UPG", 40, 10)
        * save.PixelHelperActor[25].ActorEvents_670._GenINFO[89] / 100
    )
    * (1 + 10 * save.PixelHelperActor[25].ActorEvents_670._GenINFO[127] / 100)
```

**Uses:** `Holes`  
**Reads:** `Holes`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Bravery_MinDMG

```python
3 + floor(save.Holes[14][0] / 6)
    * Holes("B_UPG", 24, 1) + Holes("StudyBolaiaBonuses", 3, 0) / 100
    * Holes("Bravery_MaxDMG", 0, 0)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### Bravery_MonsterHP

```python
(10 + 15 * save.PixelHelperActor[25].ActorEvents_670._GenINFO[76])
    * pow(1.3, save.PixelHelperActor[25].ActorEvents_670._GenINFO[76])
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Bravery_OpalRewardChanceDEC

```python
min(
    0.5,
    pow(0.5, save.Holes[7][3])
    * (1 + Holes("MonumentROGbonuses", 0, 5) / 100)
)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### Bravery_SwordsOwned

```python
round(min(9, 3 + (2 * Holes("MonumentHRbonuses", 0, 1)
  + (Holes("MonumentHRbonuses", 0, 3) + (Holes("MonumentHRbonuses", 0, 5) + Holes("MonumentHRbonuses", 0, 7))))))
```

**Uses:** `Holes`  

### BucketFillRate

**Inputs:** `t`

```python
cache.DNSM.HoleBktFr = 1
if t < Holes2("HolezBucketGoldOwned", 0, 0):
    cache.DNSM.HoleBktFr = max(1, Holes2("HolezBucketGoldMult", 0, 0))
return cache.DNSM.HoleBktFr
    * (
        Holes("B_UPG", 58, 0)
        + Holes("B_UPG", 59, 0)
        + (10 + (Holes("B_UPG", 1, 5) + Holes("B_UPG", 26, 5)))
          * (1 + Holes("B_UPG", 14, 0) / 100)
          * (1 + save.GemItemsPurchased[2] / 2)
          * (1 + Holes("MonumentROGbonuses", 0, 1) / 100)
          * (1 + Holes("LampBonuses", 99, 0) / 100)
          * (1 + Holes("GambitBonuses", 3, 0) / 100)
          * max(1, Holes("B_UPG", 15, 1) * pow(1.1, save.Holes[11][1]))
          * (1 + Holes("MeasurementBonusTOTAL", 5, 0) / 100)
          * (1 + Holes("BellBonuss", 0, 0) / 100)
          * (1 + Holes("JarCollectibleBonus", 8, 0) / 100)
          * (1 + StampBonus("CavernRes") / 100)
          * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100)
    )
```

**Uses:** `Holes`, `Holes2`, `StampBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`, `Holes`  

### BucketsOwned

```python
round(
    1
    + Holes("B_UPG", 3, 1)
    + Holes("B_UPG", 4, 1)
    + Holes("B_UPG", 5, 1)
    + Holes("B_UPG", 6, 1)
    + Holes("B_UPG", 7, 1)
    + Holes("B_UPG", 8, 1)
    + Holes("B_UPG", 9, 1)
    + Holes("B_UPG", 10, 1)
    + Holes("B_UPG", 11, 1)
)
```

**Uses:** `Holes`  

### BuildCost

**Inputs:** `t`

```python
BuildCost_entry = floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])
if "1" == CustomLists.HolesBuildings[BuildCost_entry][4]:
    return max(0.01, pow(0.85, save.Holes[21][5]))
        * CustomLists.HolesBuildings[BuildCost_entry][3]
elif CustomLists.HolesBuildings[BuildCost_entry][2] < 10:
    return 50 * max(0.01, pow(0.85, save.Holes[21][5])) * pow(1.28, t + floor(t / 2.7))
elif CustomLists.HolesBuildings[BuildCost_entry][2] < 20:
    return 50 * max(0.01, pow(0.85, save.Holes[21][5]))
      * pow(1.28, t - 16 + floor((t - 16) / 2.7))
      * pow(1.23, min(max(0, (t - 16) / 2), 14))
else:
    return 40 * max(0.01, pow(0.85, save.Holes[21][5]))
      * pow(1.34, t - 54 + floor((t - 54) / 2.7))
      * pow(1.26, min(max(0, (t - 54) / 2), 14))
```

**Reads:** `CustomLists`, `Holes`  

### CanFightMatriarch

```python
if Holes("MushKillsLeft", 0, 0) <= 0 then 1 else 0
```

**Uses:** `Holes`  

### CanWeAfford_Harp

```python
if save.Holes[11][20] < 9
    and save.Holes[9][round(10 + save.Holes[11][20])] >= Holes("HarpNewNote_Cost", 0, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### CanWeAfford_Jar

```python
if save.Holes[11][37 = Jar types owned] < 9
    and save.Holes[9][round(20 + save.Holes[11][37 = Jar types owned])] >= Holes("JarNewJar_Cost", 0, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### CanWeAfford_Well

```python
if save.Holes[9][0] >= Holes("WellOpal_cost", 0, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### CanWeAffordCreate

**Inputs:** `t`

```python
if t == -1
    or save.Holes[13][floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])] == 1 then 0
    else if save.Holes[9][floor(CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][2])] >= Holes("BuildCost", t, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `CustomLists`, `Holes`  

### CanWeAffordMeasurement

**Inputs:** `t`

```python
if save.Holes[9][floor(CustomLists.HolesInfo[50 = CanWeAffordMeasurement][floor(t)])] >= Holes("MeasurementCost", t, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `CustomLists`, `Holes`  

### CanWeEnhanceCosmo

```python
if save.Holes[5][2] >= 1 then 1 else 0
```

**Reads:** `Holes`  

### CavernsOwned

```python
min(18, Holes("VillagerLV", 0, 0))
```

**Uses:** `Holes`  

### CosmoBonusQTY

**Inputs:** `t`, `i`

```python
if t == 2 and i == 1
    then floor(max(1, pow(3, save.Holes[round(4 + t)][floor(i)])))
    else floor(
        CustomLists.CosmoUpgrades[floor(t)][floor(i)][0]
        * save.Holes[round(4 + t)][floor(i)]
    )
```

**Reads:** `CustomLists`, `Holes`  

### CosmoPtsLeft

```python
s = round(
    Holes("VillagerLV", 2, 0)
    + save.GemItemsPurchased[4]
)
cache.DNSM.HoleozDN = s
for s in range(3):
    cache.DNSM.HoleozDN1 = s
    for s in range(len(CustomLists.HolesInfo[round(2 + cache.DNSM.HoleozDN1)])):
        cache.DNSM.HoleozDN -= save.Holes[round(4 + cache.DNSM.HoleozDN1)][s]
return round(cache.DNSM.HoleozDN)
```

**Uses:** `Holes`  
**Reads:** `CustomLists`, `DNSM`, `GemItemsPurchased`, `Holes`  

### CosmoUpgCoded

**Inputs:** `t`

```python
if t == 0 then 5 else 7
```

### CosSchBlt

**Inputs:** `t` (read, then reused as a counter)

```python
if cache.DNSM.CosSchBlt is not set or t == -1:
    cache.DNSM.CosSchBlt = 0
    for index in range(len(save.Holes[13])):
        if save.Holes[13][index] == 1:
            cache.DNSM.CosSchBlt = round(cache.DNSM.CosSchBlt + 1)
return cache.DNSM.CosSchBlt
```

**Reads:** `DNSM`, `Holes`  

### createOpal

**Inputs:** `t`, `i`

```python
save.PixelHelperActor[25].ActorEvents_670._TRIGGEREDtext = "d"
save.PixelHelperActor[25].shout("_customEvent_CavernStuffz")
Engine.engine.gameAttributes.PopupType = 0
Engine.engine.gameAttributes.DummyText2 = "OpalFound"
Engine.engine.gameAttributes.DummyNumber2 = 0
createRecycledActor(
    getActorType(262), t, i, 0
)
return 0
```

**Uses:** `shout`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### EnhanceMaxLV

**Inputs:** `t`, `i`

```python
CustomLists.HolesInfo[round(56 + t)][floor(i)]
```

**Reads:** `CustomLists`  

### FearMAX

```python
50
```

### HarpEXPgain

```python
if randomFloat() < 0.01 and Holes("StudyBolaiaBonuses", 5, 99) == 1
    then (1 + Holes("StudyBolaiaBonuses", 5, 0))
    * (1 + Holes("StudyBolaiaBonuses", 5, 99))
    * (save.PixelHelperActor[25].ActorEvents_670._GenINFO[112] / 100)
    * Holes("HarpStringAllBonus", 0, 0)
    * (1 + Holes("HarpStringLVbonus", 4, 0) / 100)
    * (1 + Holes("MeasurementBonusTOTAL", 6, 0) / 100)
    * (1 + save.GemItemsPurchased[2] / 2)
    * (1 + Holes2("Fountain_BonTOT", 1, 15) / 100)
    else (1 + Holes("StudyBolaiaBonuses", 5, 99))
    * (save.PixelHelperActor[25].ActorEvents_670._GenINFO[112] / 100)
    * Holes("HarpStringAllBonus", 0, 0)
    * (1 + Holes("HarpStringLVbonus", 4, 0) / 100)
    * (1 + Holes("MeasurementBonusTOTAL", 6, 0) / 100)
    * (1 + save.GemItemsPurchased[2] / 2)
    * (1 + Holes2("Fountain_BonTOT", 1, 15) / 100)
```

**Uses:** `Holes`, `Holes2`  
**Reads:** `GemItemsPurchased`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### HarpNewNote_Cost

```python
150
    * pow(1 + save.Holes[11][20], 1.5)
    * pow(4.5, save.Holes[11][20])
```

**Reads:** `Holes`  

### HarpNoteProduced

**Inputs:** `t`

```python
save.PixelHelperActor[25].ActorEvents_670._GenINFO[112] / 100
    * Holes("HarpStringAllBonus", 0, 0)
    * max(
        1,
        Holes("B_UPG", 41, 1)
        * pow(1.1, save.Holes[11][3])
    )
    * (
        1
        + (
            Holes("HarpStringLVbonus", 0, 0)
            + Holes("HarpStringLVbonus", 3, 0)
            + Holes("HarpStringLVbonus", 5, 0)
        ) / 100
    )
    * (1 + Holes("HarpStringLVbonus", 1, 0) / 100)
    * (1 + Holes("LampBonuses", 99, 0) / 100)
    * (1 + Holes("GambitBonuses", 3, 0) / 100)
    * (1 + Holes("MonumentROGbonuses", 1, 1) / 100)
    * (1 + Holes("MeasurementBonusTOTAL", 3, 0) / 100)
    * (1 + Holes("MeasurementBonusTOTAL", 8, 0) / 100)
    * (1 + Holes("BellBonuss", 2, 0) / 100)
    * (1 + save.GemItemsPurchased[2] / 2)
    * (1 + Holes("JarCollectibleBonus", 20, 0) / 100)
    * (1 + StampBonus("CavernRes") / 100)
    * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100) / pow(4, t)
```

**Uses:** `Holes`, `Holes2`, `StampBonus`  
**Reads:** `GemItemsPurchased`, `Holes`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### HarpOpalOdds

```python
min(
    1,
    Holes("HarpStringAllBonus", 0, 0)
    * (
        1
        - pow(
            1
            - pow(0.2, save.Holes[7][5] + 1),
            max(1, save.PixelHelperActor[25].ActorEvents_670._GenINFO[112] / 100)
        )
    )
)
```

**Uses:** `Holes`  
**Reads:** `Holes`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### HarpPOWperHR

```python
200 * (1 + Holes("HarpStringLVbonus", 2, 0) / 100)
```

**Uses:** `Holes`  

### HarpStringAllBonus

```python
1 + (
    Holes("B_UPG", 39, 15)
    + Holes("B_UPG", 37, 20) * save.PixelHelperActor[25].ActorEvents_670._GenINFO[128]
    + Holes("B_UPG", 38, 30) * save.PixelHelperActor[25].ActorEvents_670._GenINFO[129]
) / 100
```

**Uses:** `Holes`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### HarpStringExpREQ

**Inputs:** `t`

```python
(4 + save.Holes[19][round(2 * t)])
    * pow(1.15, save.Holes[19][round(2 * t)])
```

**Reads:** `Holes`  

### HarpStringLVbonus

**Inputs:** `t`

```python
CustomLists.HolesInfo[47 = HarpStringLVbonus][floor(t)]
    * save.Holes[19][round(2 * t)]
```

**Reads:** `CustomLists`, `Holes`  

### HoundNextOpalScoreReq

```python
12
    * (
        150
        + (30 + save.Holes[7][2])
        * save.Holes[7][2]
    )
    * pow(1.5, save.Holes[7][2])
```

**Reads:** `Holes`  

### J_Dismissals

```python
round(
    Holes("MonumentHRbonuses", 1, 2)
    + Holes("MonumentHRbonuses", 1, 4)
    + 2 * Holes("MonumentHRbonuses", 1, 7)
)
```

**Uses:** `Holes`  

### J_Happiness

```python
round(3 + 7 * Holes("MonumentHRbonuses", 1, 5))
```

**Uses:** `Holes`  

### J_StartCoins

```python
round(
    (
        5
        + Log2(save.Holes[14][2])
        * Holes("B_UPG", 61, 1)
    )
    * (
        0.5 * Holes("MonumentHRbonuses", 1, 3)
        + 1.5 * Holes("MonumentHRbonuses", 1, 6) + 1
    )
)
```

**Uses:** `Holes`, `Log2`  
**Reads:** `Holes`  

### J_StartHealth

```python
round(
    1
    + Holes("MonumentHRbonuses", 1, 1)
    + Holes("MonumentHRbonuses", 1, 4)
    + 2 * Holes("MonumentHRbonuses", 1, 7)
)
```

**Uses:** `Holes`  

### JarAesthetic

```python
round(min(Holes("B_UPG", 62, 1)
  + (Holes("B_UPG", 63, 1) + (Holes("B_UPG", 64, 1) + (Holes("B_UPG", 65, 1) + (Holes("B_UPG", 66, 1) + (Holes("B_UPG", 67, 1) + Holes("B_UPG", 68, 1)))))), 7))
```

**Uses:** `Holes`  

### JarBreakAllUnlocked

```python
0
```

### JarEnchantChance

```python
cache.DNSM.HoleozDN = 0
for index in range(40):
    if save.Holes[24][index] >= 2:
        cache.DNSM.HoleozDN += (save.Holes[24][index] - 1)
return 0.35
    / (
        1
        + pow(cache.DNSM.HoleozDN, 1.23)
        + pow(1.1, cache.DNSM.HoleozDN)
    )
    * (1 + Holes("JarCollectibleBonus", 9, 0) / 100)
    * max(
        1,
        Holes("B_UPG", 73, 1)
        * pow(1.1, getLOG(save.Holes[11][39]))
    )
    * (1 + Holes("JarCollectibleBonus", 18, 0) / 100)
    * (1 + Holes("StudyBolaiaBonuses", 10, 0) / 100)
    * (1 + Holes("JarCollectibleBonus", 26, 0) / 100)
    * (1 + Holes("JarCollectibleBonus", 34, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 2, 15) / 100)
```

**Uses:** `Holes`, `Holes2`, `getLOG`  
**Reads:** `DNSM`, `Holes`  

### JarExtraUI

**Inputs:** `t`

```python
if t == 1:
    return if save.Holes[11][37 = Jar types owned] >= 2 then 1 else 0
elif t == 2 and Holes("B_UPG", 75, 1) >= 1:
    return 1
else:
    return 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### JarNewCollectibleChance

```python
cache.DNSM.HoleozDN = 0
cache.DNSM.HoleozDN3 = 0
for s in range(10):
    if Holes("B_UPG", 76, 1) == 1:
        cache.DNSM.HoleozDN3 += ceil(getLOG(save.Holes[9][round(20 + s)]))
s = (1 + Holes("JarCollectibleBonus", 7, 0) / 100)
    * max(1, pow(1.02, cache.DNSM.HoleozDN3))
    * (1 + Holes("JarCollectibleBonus", 25, 0) / 100)
    * (1 + GamingStatType("PaletteBonus", 2, 0) / 100)
    * (1 + FarmingStuffs("ExoticBonusQTY", 52, 0) / 100)
    * max(
        1,
        pow(1.05, len(save.Spelunk[6]))
        * GamingStatType("SuperBitType", 32, 0)
    )
cache.DNSM.HoleozDN2 = s
for s in range(40):
    if save.Holes[24][s] >= 1:
        cache.DNSM.HoleozDN += 1
return if cache.DNSM.HoleozDN == 0 then 0.25
    else if cache.DNSM.HoleozDN < 16 then 0.2
    * cache.DNSM.HoleozDN2
    / (1 + pow(cache.DNSM.HoleozDN, 1.9)) else 0.2
    * cache.DNSM.HoleozDN2
    / (
        (1 + pow(cache.DNSM.HoleozDN, 1.9))
        * pow(1.5, max(0, cache.DNSM.HoleozDN - 16))
    )
```

**Uses:** `FarmingStuffs`, `GamingStatType`, `Holes`, `getLOG`  
**Reads:** `DNSM`, `Holes`, `Spelunk`  

### JarNewJar_Cost

```python
50
    * pow(1 + save.Holes[11][37 = Jar types owned], 1.5)
    * pow(4.8, save.Holes[11][37 = Jar types owned])
```

**Reads:** `Holes`  

### JarOpalChance

```python
0.25
    * pow(0.43, save.Holes[7][10])
    * (1 + Holes("JarCollectibleBonus", 2, 0) / 100)
    * (1 + Holes("JarCollectibleBonus", 14, 0) / 100)
    * (1 + Holes("JarCollectibleBonus", 27, 0) / 100)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### JarPosition

**Inputs:** `t`, `i`

```python
if t == 0:
    cache.DNSM.HoleozDN = randomInt(90, 810)
    while cache.DNSM.HoleozDN > 492 and cache.DNSM.HoleozDN < 607:
        cache.DNSM.HoleozDN = randomInt(90, 810)
    return cache.DNSM.HoleozDN
if t == 1:
    return if i > 366 and i < 537 then randomInt(323, 330) else randomInt(312, 330)
elif t == 2:
    return 484
else:
    return 0
```

**Reads:** `DNSM`  

**Engine residue:** `uncounted-loop`

### JarProductionPerHR

```python
36000
    * (
        1
        + (
            Holes("JarCollectibleBonus", 1, 0)
            + Holes("JarCollectibleBonus", 15, 0)
            + Holes("JarCollectibleBonus", 24, 0)
            + Holes("MeasurementBonusTOTAL", 12, 0)
        ) / 100
    )
    * (
        1
        + Holes("B_UPG", 72, 10)
        * getLOG(save.Holes[11][38]) / 100
    )
```

**Uses:** `Holes`, `getLOG`  
**Reads:** `Holes`  

### JarProductionREQ

**Inputs:** `t`

```python
(1000 + 2000 * t)
    / (
        (1 + Holes("B_UPG", 67, 30) / 100)
        * (
            1
            + Holes("B_UPG", 74, 5)
            * getLOG(save.Holes[11][round(max(0, t - 1) + 40)]) / 100
        )
    )
```

**Uses:** `Holes`, `getLOG`  
**Reads:** `Holes`  

### JarProductionSlots

```python
if Holes("B_UPG", 66, 1) == 1 then 3
    else if Holes("B_UPG", 63, 1) == 1 then 2 else 1
```

**Uses:** `Holes`  

### JarRupieExtraChance

```python
(
    Holes("BellBonuss", 4, 0)
    + Holes("CosmoBonusQTY", 0, 3)
    + Holes("B_UPG", 64, 50)
) / 100
```

**Uses:** `Holes`  

### JarRupieValue

```python
(
    1
    + Holes("B_UPG", 62, 1)
    + Holes("B_UPG", 65, 2)
    + Holes("B_UPG", 68, 4)
)
    * max(1, pow(1.5, save.OptionsListAccount[355]))
    * (1 + Holes("LampBonuses", 99, 0) / 400)
    * (1 + Holes("MonumentROGbonuses", 2, 1) / 100)
    * (
        1
        + (
            Holes("MeasurementBonusTOTAL", 10, 0)
            + Holes("MeasurementBonusTOTAL", 14, 0)
        ) / 100
    )
    * max(
        1,
        Holes("B_UPG", 80, 1)
        * pow(1.1, save.Holes[11][5])
    )
    * (1 + save.Holes[11][60] / 100)
    * (1 + Holes("JarCollectibleBonus", 3, 0) / 100)
    * (1 + Holes("JarCollectibleBonus", 17, 0) / 100)
    * (1 + Holes("JarCollectibleBonus", 28, 0) / 100)
    * (
        1
        + (
            Holes("JarCollectibleBonus", 0, 0)
            + Holes("JarCollectibleBonus", 6, 0)
            + Holes("JarCollectibleBonus", 13, 0)
            + Holes("JarCollectibleBonus", 21, 0)
            + Holes("JarCollectibleBonus", 33, 0)
        ) / 100
    )
    * (1 + StampBonus("CavernRes") / 100)
    * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100)
```

**Uses:** `Holes`, `Holes2`, `StampBonus`  
**Reads:** `Holes`, `OptionsListAccount`  

### JarTypesOwned

```python
round(save.Holes[11][37 = Jar types owned])
```

**Reads:** `Holes`  

### Justice_BlueChestChanceDEC

```python
0.001 * (1 + SushiStuff("RoG_BonusQTY", 52, 0) / 100)
```

**Uses:** `SushiStuff`  

### Justice_OpalRewardChanceDEC

```python
min(
    0.5,
    pow(0.5, save.Holes[7][9])
    * (1 + Holes("MonumentROGbonuses", 1, 5) / 100)
    * (1 + Holes("StudyBolaiaBonuses", 9, 0) / 100)
)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### LampBonuses

**Inputs:** `t`, `i`

```python
if t == 99:
    return 25
        * save.Holes[21][7]
        * (1 + Thingies("ZenithMarketBonus", 2, 0) / 100)
else:
    cache.DNSM.HoleozDT = "25,10,8;15,40,10;20,35,12;5,1,1;2,2,2"
    return str(str(cache.DNSM.HoleozDT).split(";")[floor(t)]).split(",")[floor(i)]
        * save.Holes[21][floor(min(11, round(4 + 2 * t)))]
        * (1 + Thingies("ZenithMarketBonus", 2, 0) / 100)
```

**Uses:** `Thingies`, `split`  
**Reads:** `DNSM`, `Holes`  

### LampWishCost

**Inputs:** `t`

```python
Holes_entry = save.Holes[21][floor(t)]
if t == 0:
    return if Holes_entry < 11 then floor(1
      + (2 * Holes_entry + pow(Holes_entry, 2))) else 999999
elif t == 2:
    return floor(1 + (2 * Holes_entry + pow(Holes_entry, 1.7)))
else:
    return floor(
        Holes_entry
        * CustomLists.LampWishes[floor(t)][2]
        + CustomLists.LampWishes[floor(t)][1]
    )
```

**Reads:** `CustomLists`, `Holes`  

### LampWishPerDay

```python
if Holes("CavernsOwned", 0, 0) < 6 then 0
    else 1 + (
        Holes("MeasurementBonusTOTAL", 4, 0)
        + Holes("CosmoBonusQTY", 0, 2)
        + Holes("BellBonuss", 3, 0)
        + Holes("MonumentROGbonuses", 1, 7)
        + 100 * Holes("StudyBolaiaBonuses", 6, 0)
    ) / 100
```

**Uses:** `Holes`  

### MaxRerolls

```python
round(
    5
    * Holes("MonumentHRbonuses", 0, 2) + 10
    * Holes("MonumentHRbonuses", 0, 6)
)
```

**Uses:** `Holes`  

### MaxRevisions

```python
Holes("MonumentHRbonuses", 0, 4)
```

**Uses:** `Holes`  

### MeasurementBaseBonus

**Inputs:** `t`

```python
if "TOT" in str(CustomLists.HolesInfo[55 = MeasurementBaseBonus][floor(t)])
    then (1 + Holes("CosmoBonusQTY", 1, 3) / 100)
    * (
        StringTools.replace(str(CustomLists.HolesInfo[55 = MeasurementBaseBonus][floor(t)]), "TOT", "")
        * save.Holes[22][floor(t)]
        / (100 + save.Holes[22][floor(t)])
    )
    else (1 + Holes("CosmoBonusQTY", 1, 3) / 100)
    * CustomLists.HolesInfo[55 = MeasurementBaseBonus][floor(t)]
    * save.Holes[22][floor(t)]
```

**Uses:** `Holes`  
**Reads:** `CustomLists`, `Holes`  

### MeasurementBonusTOTAL

**Inputs:** `t`

```python
Holes("MeasurementBaseBonus", t, 0)
    * Holes(
        "MeasurementMulti",
        CustomLists.HolesInfo[52 = MeasurementBonusTOTAL][floor(t)], 0
    )
```

**Uses:** `Holes`  
**Reads:** `CustomLists`  

### MeasurementCost

**Inputs:** `t`

```python
1
    / (1 + Holes2("Fountain_BonTOT", 2, 14) / 100)
    * (250 + 50 * save.Holes[22][floor(t)]) * pow(1.6, t - 6 * floor(t / 10))
    * pow(1.1, save.Holes[22][floor(t)])
```

**Uses:** `Holes2`  
**Reads:** `Holes`  

### MeasurementMulti

**Inputs:** `t`

```python
if Holes("MeasurementQTYfound", t, 99) < 5 then 1 + 18
    * Holes("MeasurementQTYfound", t, 99)
    / 100
    else 1 + (
        18
        * Holes("MeasurementQTYfound", t, 99) + 8
        * (Holes("MeasurementQTYfound", t, 99) - 5)
    ) / 100
```

**Uses:** `Holes`  

### MeasurementQTYfound

**Inputs:** `t` (read, then reused as a counter), `i`

```python
if t == 0:
    cache.DNSM.HoleozDNm = save.Holes[11][28]
    return if i == 99
        then getLOG(cache.DNSM.HoleozDNm)
        else cache.DNSM.HoleozDNm
if t == 1:
    cache.DNSM.HoleozDNm = len(save.FarmCrop)
    return if i == 99 then cache.DNSM.HoleozDNm
        / 14 else cache.DNSM.HoleozDNm
if t == 2:
    if cache.DNSM.TomeQTY is set:
        cache.DNSM.HoleozDNm = cache.DNSM.TomeQTY[5]
        return if i == 99 then cache.DNSM.HoleozDNm
            / 500 else cache.DNSM.HoleozDNm
    else:
        return 0
if t == 3:
    cache.DNSM.HoleozDNm = save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
    return if i == 99 then cache.DNSM.HoleozDNm
        / 2500 else cache.DNSM.HoleozDNm
if t == 4:
    if cache.DNSM.TomeQTY is set:
        cache.DNSM.HoleozDNm = cache.DNSM.TomeQTY[11]
        return if i == 99 then cache.DNSM.HoleozDNm
            / 5000 + max(0, cache.DNSM.HoleozDNm - 18000)
            / 1500 else cache.DNSM.HoleozDNm
    else:
        return 0
if t == 5:
    return 0
if t == 6:
    cache.DNSM.HoleozDNm = WorkbenchStuff("OverkillQTY", 0, 0)
      + (WorkbenchStuff("OverkillQTY", 1, 0)
      + (WorkbenchStuff("OverkillQTY", 2, 0)
      + (WorkbenchStuff("OverkillQTY", 3, 0)
      + (WorkbenchStuff("OverkillQTY", 4, 0) + (WorkbenchStuff("OverkillQTY", 5, 0) + WorkbenchStuff("OverkillQTY", 6, 0))))))
    return if i == 99 then cache.DNSM.HoleozDNm
        / 125 else cache.DNSM.HoleozDNm
if t == 7:
    cache.DNSM.HoleozDNm = save.Tasks[0][1][0]
    return if i == 99 then getLOG(cache.DNSM.HoleozDNm)
        / 2 else cache.DNSM.HoleozDNm
if t == 8:
    cache.DNSM.HoleozDNm = len(save.Cards[1])
    return if i == 99 then cache.DNSM.HoleozDNm
        / 150 else cache.DNSM.HoleozDNm
if t == 9:
    cache.DNSM.HoleozDNm = 0
    for index in range(len(save.Holes[26])):
        cache.DNSM.HoleozDNm += save.Holes[26][index]
    return if i == 99 then cache.DNSM.HoleozDNm
        / 6 else cache.DNSM.HoleozDNm
if t == 10:
    cache.DNSM.HoleozDNm = save.Holes[11][63]
    return if i == 99
        then max(0, getLOG(cache.DNSM.HoleozDNm) - 2)
        else cache.DNSM.HoleozDNm
else:
    return 0
```

**Uses:** `WorkbenchStuff`, `getLOG`  
**Reads:** `Cards`, `DNSM`, `FarmCrop`, `Holes`, `PixelHelperActor`, `Tasks`  

**Engine residue:** `engine-behavior`

### MeasurementsOwned

```python
min(save.Holes[1][3], 17)
```

**Reads:** `Holes`  

### MonarchHP

```python
100000000000 * pow(7.5, save.Holes[11][26])
```

**Reads:** `Holes`  

### MonumentHRbonuses

**Inputs:** `t`, `i`

```python
if save.Holes[14][round(1 + 2 * t)] > i then 1 else 0
```

**Reads:** `Holes`  

### MonumentHRbonusMULTI

```python
1 + Minehead("BonusQTY", 19, 0) / 100
```

**Uses:** `Minehead`  

### MonumentHRbonusPCT

```python
Holes("MonumentROGbonuses", 0, 8)
  + (Holes("MonumentROGbonuses", 1, 8)
  + Holes("MonumentROGbonuses", 2, 8)
  + (Summoning("WinBonus", 25, 0)
  + (Holes("JarCollectibleBonus", 19, 0)
  + (Holes("B_UPG", 81, 20) + (Holes("MeasurementBonusTOTAL", 11, 0) + (ArcadeBonus(42 = +{% Monument AFK) + (10 * AchieveStatus(311 = Hug from Timmy) + Windwalker("CompassBonus", 55, 0))))))))
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `Holes`, `Summoning`, `Windwalker`  

### MonumentRewardMulti

**Inputs:** `t`

```python
(
    min(
        save.Holes[11][round(11 + t)],
        Holes("MonumentRewardMulti_MaxLinearTime", t, 0)
    ) / 72000
    + (
        pow(
            1
            + max(
                0,
                save.Holes[11][round(11 + t)]
                - Holes("MonumentRewardMulti_MaxLinearTime", t, 0)
            ) / 72000, 0.3
        ) - 1
    )
)
    * (1 + Summoning2("MeritocBonusz", 7, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 27, 0) / 100)
```

**Uses:** `Holes`, `Summoning2`, `Thingies`  
**Reads:** `Holes`  

### MonumentRewardMulti_MaxLinearTime

**Inputs:** `t`

```python
if t == 1 then 86400
    * (
        2
        + (
            Holes("B_UPG", 70, 2)
            + Holes("B_UPG", 96, 2)
            + 10 * GamingStatType("SuperBitType", 31, 0)
        )
        + 14 * Holes("StudyBolaiaBonuses", 9, 99)
        + Thingies("LegendPTS_bonus", 27, 0) / 24
    ) else 86400
    * (
        2
        + Holes("B_UPG", 70, 2)
        + Holes("B_UPG", 96, 2)
        + 10 * GamingStatType("SuperBitType", 31, 0)
        + Thingies("LegendPTS_bonus", 27, 0) / 24
    )
```

**Uses:** `GamingStatType`, `Holes`, `Thingies`  

### MonumentROGbonuses

**Inputs:** `t`, `i`

```python
Holes_entry = save.Holes[15][round(10 * t + i)]
MonumentROGbonuses_entry = CustomLists.HolesInfo[37 = MonumentROGbonuses][round(10
  * t + i)]
cache.DNSM.HoleozDN = 1
if i != 9:
    cache.DNSM.HoleozDN = 1 + Holes("MonumentROGbonuses", t, 9) / 100
    cache.DNSM.HoleozDN += Holes("CosmoBonusQTY", 0, 0) / 100
if t == 0:
    cache.DNSM.HoleozDN *= (1 + Holes2("Fountain_BonTOT", 0, 13) / 100)
if t == 1:
    cache.DNSM.HoleozDN *= (1 + Holes2("Fountain_BonTOT", 1, 13) / 100)
if t == 2:
    cache.DNSM.HoleozDN *= (1 + Holes2("Fountain_BonTOT", 2, 13) / 100)
return if MonumentROGbonuses_entry < 30 then Holes_entry * MonumentROGbonuses_entry
    * max(1, cache.DNSM.HoleozDN) else 0.1
    * ceil(Holes_entry / (250 + Holes_entry)
      * 10 * MonumentROGbonuses_entry
      * max(1, cache.DNSM.HoleozDN))
```

**Uses:** `Holes`, `Holes2`  
**Reads:** `CustomLists`, `DNSM`, `Holes`  

### MotherlodeEffBase

**Inputs:** `t`

```python
20000 * (1 + 99 * floor(t / 3)) * pow(1.8, 1 + save.Holes[11][round(1 + 2 * t)])
```

**Reads:** `Holes`  

### MPcostboost

```python
if save.CurrentMap == 216
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 2
    then Holes("AmpDebuff", 4, 0) else 1
```

**Uses:** `Holes`, `indexOf`  
**Reads:** `CurrentMap`, `GetPlayersUsernames`, `Holes`, `UserInfo`  

**Engine residue:** `index-search`

### MushKillsLeft

```python
max(
    0, 5000
    * pow(3.4, save.Holes[11][26])
    - save.Holes[11][27]
)
```

**Reads:** `Holes`  

### OpalsOwnedToInvest

```python
save.PixelHelperActor[25].ActorEvents_670._GenINFO[69]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### PocketDivOwned

**Inputs:** `t`

```python
if CustomLists.GodsInfo[floor(save.Holes[11][29])][13] == t
    and Holes("CosmoBonusQTY", 2, 0) > 0
    or CustomLists.GodsInfo[floor(save.Holes[11][30])][13] == t
    and Holes("CosmoBonusQTY", 2, 0) > 1 then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `CustomLists`, `Holes`  

### PreventUI

```python
if save.CurrentMap == 216
    and (
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[79] != 0
        or save.PixelHelperActor[25].ActorEvents_670._GenINFO[139] != 0
        or save.Holes[11][18] < 1.6
    ) then 1 else 0
```

**Reads:** `CurrentMap`, `Holes`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RingExtraLVdec

```python
if Holes("B_UPG", 60, 1)
    * randomFloat() > 0.8 then 2
    else (
        Holes("B_UPG", 42, 30)
        + Holes("B_UPG", 60, 30)
    ) / 100
```

**Uses:** `Holes`  

### SchematicsAvailable

```python
min(
    min(
        105,
        round(
            1
            + 3 * save.Holes[1][1]
            + floor(save.Holes[1][1] / 5)
        )
    ),
    len(CustomLists.HolesBuildings)
)
```

**Reads:** `CustomLists`, `Holes`  

### SedimentMax

**Inputs:** `t`

```python
100
    * pow(1.5, save.Holes[8][floor(t)])
    * (1 + CustomLists.HolesInfo[21 = SedimentMax][floor(t)] / 100)
```

**Reads:** `CustomLists`, `Holes`  

### StringSlots

```python
min(
    15,
    round(
        1
        + Holes("CosmoBonusQTY", 0, 1)
        + Holes("B_UPG", 32, 1)
        + Holes("B_UPG", 33, 1)
        + Holes("B_UPG", 34, 1)
        + Holes("B_UPG", 35, 1)
        + Holes("B_UPG", 36, 1)
    )
)
```

**Uses:** `Holes`  

### StringTypesOwned

```python
round(min(7, min(1, save.Holes[19][0])
  + (min(1, save.Holes[19][2]) + (min(1, save.Holes[19][4]) + (min(1, save.Holes[19][6]) + (min(1, save.Holes[19][8]) + (min(1, save.Holes[19][10]) + min(1, save.Holes[19][12]))))))))
```

**Reads:** `Holes`  

### StringXpos

**Inputs:** `t`

```python
if Holes("StringSlots", 0, 0) < 8
    then round(496 - 26 * (Holes("StringSlots", 0, 0) - 1) + 52 * t)
    else if Holes("StringSlots", 0, 0) < 12
    then round(496 - 22 * (Holes("StringSlots", 0, 0) - 1) + 44 * t)
    else round(496 - 18 * (Holes("StringSlots", 0, 0) - 1) + 36 * t)
```

**Uses:** `Holes`  

### TotalOreREQ

**Inputs:** `t`

```python
(1 + 99 * floor(t / 3))
    * (
        200
        * pow(2.2, 1 + save.Holes[11][round(1 + 2 * t)])
        / (
            1
            + (
                Holes("JarCollectibleBonus", 5, 0)
                + Holes("StudyBolaiaBonuses", 1, 0) * save.Holes[11][1]
                + Holes("StudyBolaiaBonuses", 7, 0) * save.Holes[11][3]
                + Holes("StudyBolaiaBonuses", 11, 0) * save.Holes[11][5]
                + Holes("StudyBolaiaBonuses", 16, 0) * save.Holes[11][7]
            ) / 100
        )
    )
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### VillagerExpPerHour

**Inputs:** `t`

```python
if t == 0 and Holes("CavernsOwned", 0, 0) < 13:
    cache.DNSM.HoleozDxp = pow(1.5, save.OptionsListAccount[355])
else:
    cache.DNSM.HoleozDxp = 1
if t == 2:
    cache.DNSM.HoleozDxp = 1 + Holes2("Fountain_BonTOT", 0, 14) / 100
return max(1, cache.DNSM.HoleozDxp)
    * (100 + Holes("B_UPG", 0, 25))
    * max(
        1,
        (1 + Windwalker("CompassBonus", 59, 0) / 100)
        * (1 + Thingies("LegendPTS_bonus", 12, 0) / 100)
        * (1 + Ninja("PristineBon", 21, 0) / 100)
        * (1 + 2 * Companions(13 = Samurai Guardian))
        * (1 + ArbitraryCode("StatueBonusGiven28") / 100)
        * (
            1
            + (
                Holes("JarCollectibleBonus", 4, 0)
                + Holes("JarCollectibleBonus", 10, 0)
                + Holes("JarCollectibleBonus", 12, 0)
                + Holes("JarCollectibleBonus", 22, 0)
                + Holes("JarCollectibleBonus", 29, 0)
                + Holes("JarCollectibleBonus", 35, 0)
            ) / 100
        )
        * (1 + 25 * Summoning("EventShopOwned", 6, 0) / 100)
        * (1 + Thingies("LoreEpiBon", 1, 0) / 100)
        * (1 + 50 * save.BundlesReceived.bun_u / 100)
    )
    * save.Holes[3][floor(t)]
    * (1 + save.Holes[23][floor(t)])
    * (1 + FarmingStuffs("ExoticBonusQTY", 51, 0) / 100)
    * (1 + ArcadeBonus(38 = +{% Villager XP multi) / 100)
    * (1 + Summoning("GrimoireUpgBonus", 29, 0) / 100)
    * (1 + ArcaneType("ArcaneUpgBonus", 32, 0) / 100)
    * (
        1
        + Holes("CosmoBonusQTY", 1, 5)
        * floor(Holes("LeastOpalsInVillager", 0, 0) / 5) / 100
    )
    * (
        1
        + (
            Holes("MonumentROGbonuses", 0, 3)
            + Holes("MonumentROGbonuses", 1, 3)
            + Holes("MonumentROGbonuses", 2, 3)
            + Holes("MeasurementBonusTOTAL", 7, 0)
            + floor(save.Holes[3][floor(t)] / 10) * Holes("CosmoBonusQTY", 1, 0)
            + Holes("CosmoBonusQTY", 1, 1) * Holes("CosSchBlt", 0, 0)
            + Holes("CosmoBonusQTY", 1, 2)
            + Holes("B_UPG", 48, 0)
            + min(4 * RunCodeOfTypeXforThingY("CardLv", "caveB"), 50)
            + Holes("BellBonuss", 1, 0)
            + Holes("MeasurementBonusTOTAL", 0, 0)
            + Summoning("WinBonus", 21, 0)
            + Summoning("VaultUpgBonus", 73, 0)
        ) / 100
    )
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `ArcaneType`, `Companions`, `FarmingStuffs`, `Holes`, `Holes2`, `Ninja`, `RunCodeOfTypeXforThingY`, `Summoning`, `Thingies`, `Windwalker`  
**Reads:** `BundlesReceived`, `DNSM`, `Holes`, `OptionsListAccount`  

### VillagerExpREQ

**Inputs:** `t`

```python
if Holes("VillagerLV", t, 0) == 1 and t == 0:
    return 5
elif t == 0:
    return 10
        * (
            (10 + 7 * pow(Holes("VillagerLV", t, 0), 2.1))
            * pow(2.1, Holes("VillagerLV", t, 0))
            * (1 + 0.75 * max(0, Holes("VillagerLV", t, 0) - 4))
            * pow(
                3.4,
                min(1, max(0, floor((100000 + save.DoOnceREAL) / 100247.3)))
                * max(0, Holes("VillagerLV", t, 0) - 12)
            ) - 1.5
        )
elif t == 1:
    return 30
        * (10 + 6 * pow(Holes("VillagerLV", t, 0), 1.8))
        * pow(1.57, Holes("VillagerLV", t, 0))
elif t == 2:
    return 50
        * (10 + 5 * pow(Holes("VillagerLV", t, 0), 1.7))
        * pow(1.4, Holes("VillagerLV", t, 0))
elif t == 3:
    return 120
        * (30 + 10 * pow(Holes("VillagerLV", t, 0), 2))
        * pow(2, Holes("VillagerLV", t, 0))
elif t == 4:
    return 500
        * (10 + 5 * pow(Holes("VillagerLV", t, 0), 1.3))
        * pow(1.13, Holes("VillagerLV", t, 0))
else:
    return 10 * pow(10, 20)
```

**Uses:** `Holes`  
**Reads:** `DoOnceREAL`  

### VillagerLV

**Inputs:** `t`

```python
save.Holes[1][floor(t)]
```

**Reads:** `Holes`  

### VillagersOwned

```python
cache.DNSM.HoleozDN = 1
if save.Holes[1][0] >= 1:
    cache.DNSM.HoleozDN = 1
if save.Holes[1][1] >= 1:
    cache.DNSM.HoleozDN = 2
if save.Holes[1][2] >= 1:
    cache.DNSM.HoleozDN = 3
if save.Holes[1][3] >= 1:
    cache.DNSM.HoleozDN = 4
if save.Holes[1][4] >= 1:
    cache.DNSM.HoleozDN = 5
return round(max(1, cache.DNSM.HoleozDN))
```

**Reads:** `DNSM`, `Holes`  

### WellOpal_cost

```python
cache.DNSM.HoleozWellOpz = (
    1
    + 3 * save.Holes[11][9]
    + pow(save.Holes[11][9], 2)
)
    * pow(
        3.5
        + save.Holes[11][9] / 10,
        save.Holes[11][9]
    )
if cache.DNSM.HoleozWellOpz < 1000000000:
    return if save.Holes[11][9] == 1 then 6
        else if save.Holes[11][9] == 2 then 60
        else floor(cache.DNSM.HoleozWellOpz)
else:
    return cache.DNSM.HoleozWellOpz
```

**Reads:** `DNSM`, `Holes`  
