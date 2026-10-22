# Breeding

29 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [1stMulti](#1stmulti)
- [2ndMulti](#2ndmulti)
- [3rdMulti](#3rdmulti)
- [4thMulti](#4thmulti)
- [5thMulti](#5thmulti)
- [BaseBreedChance](#basebreedchance)
- [BREED_RIG](#breed_rig)
- [BreedabilitySpdMulti](#breedabilityspdmulti)
- [crystalmob_DropMulti](#crystalmob_dropmulti)
- [FenceYardSlots](#fenceyardslots)
- [GeneticCost](#geneticcost)
- [GeneticsPerTrashPet](#geneticspertrashpet)
- [maxTerritoryScroll](#maxterritoryscroll)
- [PetArenaBonus](#petarenabonus)
- [PetArenaCrucBonus](#petarenacrucbonus)
- [PetBattleSlots](#petbattleslots)
- [PetQTYonBreed](#petqtyonbreed)
- [PetUpgBONUS](#petupgbonus)
- [PetUpgCostREAL](#petupgcostreal)
- [PetUpgMaxLV](#petupgmaxlv)
- [ShinyBonusS](#shinybonuss)
- [ShinySpdMulti](#shinyspdmulti)
- [SpecialPassives](#specialpassives)
- [SpecialzOverLVL](#specialzoverlvl)
- [TerritoryID](#territoryid)
- [TotalBreedChance](#totalbreedchance)
- [TotalEggCapacity](#totaleggcapacity)
- [TotalTimeForEgg](#totaltimeforegg)
- [TotPetsFound](#totpetsfound)

---

### 1stMulti

**Inputs:** `i`, `s`

```python
1 + ceil(100 * pow(save.Breeding[floor(4 + i)][floor(s)] / 10, 1.9)) / 100
```

**Reads:** `Breeding`  

### 2ndMulti

**Inputs:** `i`, `s`

```python
if save.PixelHelperActor[22].ActorEvents_548._GenINFO[53][0] == 1
    then 1 + log(max(1, pow(save.Breeding[floor(i + 13)][floor(s)] + 1, 0.725))) else 1
```

**Reads:** `Breeding`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### 3rdMulti

```python
if save.PixelHelperActor[22].ActorEvents_548._GenINFO[53][1] == 1
    then 1 + (
        0.25
        * pow(save.Breeding[0][0], 1.4)
        + pow(save.Breeding[0][0] / 3, 6)
    ) else 1
```

**Reads:** `Breeding`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### 4thMulti

```python
if save.PixelHelperActor[22].ActorEvents_548._GenINFO[53][2] == 1
    then if save.PixelHelperActor[22].ActorEvents_548._GenINFO[44] == 0 then 1 else 1
      + 0.1
    * save.PixelHelperActor[22].ActorEvents_548._GenINFO[44]
      + max(1, min(3, 1 + 0.15 * save.Breeding[2][7]))
    * pow(
        save.Breeding[1][floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[44]
          - 1)]
        / (
            len(CustomLists.PetStats[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[44]
              - 1)])
            - len(CustomLists.PetStats[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[44]
              - 1)]) / 2
        ), 3
    ) else 1
```

**Reads:** `Breeding`, `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### 5thMulti

```python
if save.PixelHelperActor[22].ActorEvents_548._GenINFO[53][3] == 1
    then max(1, pow(save.OptionsListAccount[86] + 1, 0.3)) else 1
```

**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### BaseBreedChance

**Inputs:** `i`, `s`

```python
BaseBreedChance_entry = CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
if save.PixelHelperActor[22].ActorEvents_548._GenINFO[49] == 1:
    return if i > 1 then (1 + save.OptionsListAccount[126] / 100)
      * pow(0.92, s + 8 * (i - 1))
        * (0.000001 + 0.002 / max(1, BaseBreedChance_entry)) else (1
          + save.OptionsListAccount[126]
          / 100) * (0.000001 + 0.002 / max(1, BaseBreedChance_entry))
elif s + 2 > save.Breeding[1][floor(i)]:
    return 1 / max(1, BaseBreedChance_entry)
else:
    return 1
```

**Reads:** `Breeding`, `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### BREED_RIG

**Inputs:** `i`, `s`

```python
if i == 0 and s == 0:
    return if save.Exp0[11] == 0
        and save.Lv0[11] == 1 then 1
        else if save.Exp0[11] < 5
        * SkillStats("BreedingEXPmulti")
        and save.Lv0[11] == 1 then 2 else 0
else:
    return 0
```

**Uses:** `SkillStats`  
**Reads:** `Exp0`, `Lv0`  

### BreedabilitySpdMulti

```python
(
    1
    + (
        Breeding("PetUpgBONUS", "0", 3, 0)
        + MealBonus("Breed")
        + 20 * AchieveStatus(218 = I Like This Mob)
        + cache.DNSM.StarSigns["57a"]
    ) / 100
)
    * (1 + FarmingStuffs("CropSCbonus", 5, 0) / 100)
    * (1 + Holes("LampBonuses", 0, 1) / 100)
    * (1 + ArcadeBonus(49 = }x Breedability Rate) / 100)
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `Breeding`, `FarmingStuffs`, `Holes`, `MealBonus`  
**Reads:** `DNSM`  

### crystalmob_DropMulti

**Inputs:** `t`

```python
if t.indexOf("Crystal") == 0 then ArbitraryCode("CrystalEmbiggener") else 1
```

**Uses:** `ArbitraryCode`, `indexOf`  

**Follows on to:** [CrystalEmbiggener](ArbitraryCode.md#crystalembiggener)

**Engine residue:** `engine-namespace`, `index-search`

### FenceYardSlots

```python
round(
    5
    + save.Breeding[2][4]
    + 2 * save.GemItemsPurchased[125]
)
```

**Reads:** `Breeding`, `GemItemsPurchased`  

### GeneticCost

**Inputs:** `i`, `s`

```python
Breeding_entry = save.Breeding[floor(i + 4)][floor(s)]
return (10 + (5 + s + Breeding_entry) + pow(max(s - 3, 1), 1.7))
  * pow(max(s + 1 - 6, 1), 1.12)
  * pow(1.052 + 0.01 * floor(Breeding_entry / 10), Breeding_entry)
  * max(0.01, 1 - Breeding("PetUpgBONUS", "0", 1, 0) / 100)
```

**Uses:** `Breeding`  
**Reads:** `Breeding`  

### GeneticsPerTrashPet

```python
floor(
    (randomInt(3, 5) + (randomFloat() + Holes("B_UPG", 52, 0) / 100))
    * (
        1
        + (
            Breeding("PetArenaCrucBonus", "0", 0 = 1.25X GREY DNA FROM TRASHING, 0)
            + Breeding("PetArenaCrucBonus", "0", 6 = 1.25X GREY DNA FROM TRASHING, 0)
            + Breeding("PetArenaCrucBonus", "0", 11 = 1.25X GREY DNA FROM TRASHING, 0)
            + Breeding("PetArenaCrucBonus", "0", 13 = 1.25X GREY DNA FROM TRASHING, 0)
        ) / 4
    )
)
```

**Uses:** `Breeding`, `Holes`  

### maxTerritoryScroll

```python
min(
    20
    + save.Summon[3][2],
    len(CustomLists.TerritoryInfo) - 3
)
```

**Reads:** `CustomLists`, `Summon`  

### PetArenaBonus

**Inputs:** `i`

```python
if cache.DNSM.CalcTalentMAP.arena > i then 1 else 0
```

**Reads:** `DNSM`  

### PetArenaCrucBonus

**Inputs:** `i`

```python
if cache.DNSM.CalcTalentMAP.arenaCruc > i then 1 else 0
```

**Reads:** `DNSM`  

### PetBattleSlots

```python
round(
    2
    + Breeding("PetArenaBonus", "0", 0, 0)
    + Breeding("PetArenaBonus", "0", 4, 0)
    + Breeding("PetArenaBonus", "0", 8, 0)
    + Breeding("PetArenaBonus", "0", 12, 0)
)
```

**Uses:** `Breeding`  

### PetQTYonBreed

**Inputs:** `i`

```python
cache.DNSM.PetszzBrDN1 = pow(
    4
    * save.Lv0[11]
    + pow(save.Lv0[11] / 2, 3), 0.85
)
cache.DNSM.PetszzBrDN1 *= min(2.1, max(1, getbonus2(1, 373, -1)))
  * (0.2 * i + 0.3 * floor((i + 1) / 4) + 1)
    * (min(1.2 + save.Lv0[11] / 12, 4)
      * pow(2.71828, -10 * randomFloatBetween(0, max(0.1, 1 - (i + 4) / 12 * 0.9)))
      + 1)
return cache.DNSM.PetszzBrDN1
```

**Uses:** `getbonus2`  
**Reads:** `DNSM`, `Lv0`  

### PetUpgBONUS

**Inputs:** `i`

```python
Breeding_entry = save.Breeding[2][floor(i)]
return if i == 0 then Breeding_entry else if i == 1 then 4
  * Breeding_entry else if i == 2 then Breeding_entry else if i == 3 then 25
  * Breeding_entry else if i == 4 then Breeding_entry else if i == 5 then (1
  + 0.25 * Breeding_entry) * min(2, max(1, 1
  + 0.1 * AchieveStatus(221 = Gilded Shells))) else if i == 6 then 6
  * Breeding_entry else if i == 7 then 1
  + 0.15 * Breeding_entry else if i == 8 then 1
  + 2 * Breeding_entry else if i == 9 then 1
  + 0.02 * Breeding_entry else if i == 10 then 10
  * Breeding_entry else if i == 11 then ceil(12
  * pow(Breeding_entry, 0.698)) else if i == 12 then 5
  * Breeding_entry else 0
```

**Uses:** `AchieveStatus`  
**Reads:** `Breeding`  

### PetUpgCostREAL

**Inputs:** `i`, `s`

```python
CustomLists.PetUpgradeINFO[floor(i)][floor(4 + 2 * s)]
    * (1 + save.Breeding[2][floor(i)])
    * pow(
        CustomLists.PetUpgradeINFO[floor(i)][floor(2 * s + 5)],
        save.Breeding[2][floor(i)]
    )
```

**Reads:** `Breeding`, `CustomLists`  

### PetUpgMaxLV

**Inputs:** `i`

```python
if i == 6
    then Minehead("BonusQTY", 3, 0) + CustomLists.PetUpgradeINFO[floor(i)][8]
    else CustomLists.PetUpgradeINFO[floor(i)][8]
```

**Uses:** `Minehead`  
**Reads:** `CustomLists`  

### ShinyBonusS

**Inputs:** `i`

```python
if "Tutorial" not in getCurrentSceneName():
    temp = cache.DNSM
    if cache.DNSM.ShinyBonusS is not set:
        temp = cache.DNSM
        temp.ShinyBonusS = new StringMap()
        for r in range(4):
            cache.DNSM.PetszzBrDNq = r
            for r in range(len(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)])):
                if save.Breeding[floor(22 + cache.DNSM.PetszzBrDNq)][r] > 0:
                    temp = cache.DNSM
                    temp.PetszzBrDN2 = CustomLists.RANDOlist[90][floor(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)][r][5])]
                    temp = cache.DNSM.ShinyBonusS
                    r = cache.DNSM.ShinyBonusS[str(cache.DNSM.PetszzBrDN2)]
                      + round(Breeding("SpecialPassives", "Lv", cache.DNSM.PetszzBrDNq, r)
                      * CustomLists.RANDOlist[92][floor(cache.DNSM.PetszzBrDN2)])
                    temp[str(cache.DNSM.PetszzBrDN2)] = r
    return cache.DNSM.ShinyBonusS[str(i)]
return 0
```

**Uses:** `Breeding`  
**Reads:** `Breeding`, `CustomLists`, `DNSM`  

### ShinySpdMulti

```python
(
    1
    + (
        MainframeBonus(115)
        + Breeding("ShinyBonusS", "Nah", 16, -1)
        + FarmingStuffs("CropSCbonus", 5, 0)
        + cache.DNSM.StarSigns["57b"]
        + Breeding("PetUpgBONUS", "0", 12, 0)
    ) / 100
)
    * (1 + Summoning("WinBonus", 17, 0) / 100)
    * (1 + 10 * Breeding("SpecialzOverLVL", "0", 0, 0) / 100)
    * (1 + Holes("LampBonuses", 0, 1) / 100)
```

**Uses:** `Breeding`, `FarmingStuffs`, `Holes`, `MainframeBonus`, `Summoning`  
**Reads:** `DNSM`  

### SpecialPassives

**Inputs:** `t` (read, then reused as a counter), `i`, `s`

```python
if "Lv" == t:
    cache.DNSM.PetszzBrDN1 = 1
    for index in range(round(19 + 10 * MenagerieStuff("UnlockOwned", 11, 0))):
        if save.Breeding[floor(i + 22)][floor(s)] > floor((1 + pow(index + 1, 1.6)) * pow(1.7, index + 1)):
            cache.DNSM.PetszzBrDN1 = index + 2
    return cache.DNSM.PetszzBrDN1
if "REQ" == t:
    cache.DNSM.PetszzBrDN2 = Breeding("SpecialPassives", "Lv", i, s)
    return floor(
        (1 + pow(cache.DNSM.PetszzBrDN2, 1.6))
        * pow(1.7, cache.DNSM.PetszzBrDN2)
    )
else:
    return 1
```

**Uses:** `Breeding`, `MenagerieStuff`  
**Reads:** `Breeding`, `DNSM`  

### SpecialzOverLVL

```python
if cache.DNSM.PetLvOvr is not set:
    cache.DNSM.PetLvOvr = 0
    for index in range(4):
        cache.DNSM.PetLVOvrDN = index
        for index2 in range(len(CustomLists.PetStats[floor(cache.DNSM.PetLVOvrDN)])):
            cache.DNSM.PetLvOvr = round(
                cache.DNSM.PetLvOvr
                + max(
                    0,
                    Breeding(
                        "SpecialPassives", "Lv",
                        cache.DNSM.PetLVOvrDN, index2
                    ) - 20
                )
            )
return cache.DNSM.PetLvOvr
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`  

### TerritoryID

**Inputs:** `i`, `s`

```python
if s == 42 then i else if save.PixelHelperActor[22].ActorEvents_548._GenINFO[10] == 14.5 and i == 14.5 then 14 else round(i
  + floor((i + 86.1) / 100))
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalBreedChance

**Inputs:** `i`, `s`

```python
if cache.DNSM.PetszzBrTOTALKITCHEN is not set:
    for index in range(10):
        cache.DNSM.PetszzBrDN1 = index
        if save.Cooking[index][0] == 0:
            break
        cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][6]
        cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][7]
        o = cache.DNSM
        o.PetszzBrTOTALKITCHEN = cache.DNSM.PetszzBrTOTALKITCHEN
          + save.Cooking[floor(cache.DNSM.PetszzBrDN1)][8]
return (1 + 10 * save.GemItemsPurchased[119] / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials.NewPet
            + cache.DNSM.AlchBubbles.NewPetRift
            * save.Rift[0]
        ) / 100
    )
    * (1 + StampBonus("NewPet") / 100)
    * (1 + MealBonus("Npet") / 100)
    * pow(
        max(1, Breeding("PetUpgBONUS", "0", 9, 0)),
        cache.DNSM.PetszzBrTOTALKITCHEN / 100
    )
    * Breeding("BaseBreedChance", "0", i, s)
    * Breeding("1stMulti", "0", i, s)
    * Breeding("2ndMulti", "0", i, s)
    * Breeding("3rdMulti", "0", i, s)
    * Breeding("4thMulti", "0", i, s)
    * Breeding("5thMulti", "0", i, s)
```

**Uses:** `Breeding`, `MealBonus`, `StampBonus`  
**Reads:** `Cooking`, `DNSM`, `GemItemsPurchased`, `Rift`  

### TotalEggCapacity

**Inputs:** `t` (read, then reused as a counter)

```python
GemItemsPurchased_value = 3 + (
    Breeding("PetUpgBONUS", "0", 2, 0)
    + save.GemItemsPurchased[119]
    + save.Tasks[2][3][2]
)
if "UsingEggInv" == t:
    cache.DNSM.PetszzBrDN1 = 0
    for index in range(floor(GemItemsPurchased_value)):
        if save.Breeding[0][index] == 0
            or save.Breeding[0][round(GemItemsPurchased_value - 1)] != 0:
            cache.DNSM.PetszzBrDN1 = round(cache.DNSM.PetszzBrDN1 + 1)
    return cache.DNSM.PetszzBrDN1
return round(GemItemsPurchased_value)
```

**Uses:** `Breeding`  
**Reads:** `Breeding`, `DNSM`, `GemItemsPurchased`, `Tasks`  

### TotalTimeForEgg

```python
7200
    / (
        1
        + (
            MainframeBonus(111)
            + MealBonus("TimeEgg")
            + cache.DNSM.AlchBubbles.EggInc
            + 10 * AchieveStatus(220 = Shiny Shells)
            + 15 * RiftStuff("RiftSkillBonus,10", 1)
            + Summoning("VotingBonusz", 16, 0)
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `MainframeBonus`, `MealBonus`, `RiftStuff`, `Summoning`  
**Reads:** `DNSM`  

### TotPetsFound

```python
save.PixelHelperActor[22].ActorEvents_548._GenINFO[110]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`
