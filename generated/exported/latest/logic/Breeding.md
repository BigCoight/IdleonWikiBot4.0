# Breeding

18 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BaseBreedChance](#basebreedchance)
- [BREED_RIG](#breed_rig)
- [BreedabilitySpdMulti](#breedabilityspdmulti)
- [crystalmob_DropMulti](#crystalmob_dropmulti)
- [FenceYardSlots](#fenceyardslots)
- [GeneticCost](#geneticcost)
- [maxTerritoryScroll](#maxterritoryscroll)
- [PetArenaBonus](#petarenabonus)
- [PetBattleSlots](#petbattleslots)
- [PetQTYonBreed](#petqtyonbreed)
- [ShinyBonusS](#shinybonuss)
- [ShinySpdMulti](#shinyspdmulti)
- [SpecialPassives](#specialpassives)
- [TerritoryID](#territoryid)
- [TotalBreedChance](#totalbreedchance)
- [TotalEggCapacity](#totaleggcapacity)
- [TotalTimeForEgg](#totaltimeforegg)
- [TotPetsFound](#totpetsfound)

---

### BaseBreedChance

**Inputs:** `i`, `s`

```
if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[49] == 1 then if i > 1 then (1
  + save.OptionsListAccount[126]
  / 100) * pow(0.92, s + 8 * (i - 1))
    * (
        0.000001 + 0.002
        / max(
            1,
            CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
        )
    )
    else (1 + save.OptionsListAccount[126] / 100)
    * (
        0.000001 + 0.002
        / max(
            1,
            CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
        )
    )
    else if s + 2 > save.Breeding[1][floor(i)] then 1
    / max(
        1,
        CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
    ) else 1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `Breeding`, `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### BREED_RIG

**Inputs:** `i`, `s`

```
if i == 0 and s == 0 then if save.Exp0[11] == 0 and save.Lv0[11] == 1 then 1
    else if save.Exp0[11] < 5
    * SkillStats("BreedingEXPmulti") and save.Lv0[11] == 1 then 2 else 0 else 0
```

**Uses:** `SkillStats`  
**Reads:** `Exp0`, `Lv0`  

### BreedabilitySpdMulti

```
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
    * (1 + ArcadeBonus(49 = +{% Breedability Rate) / 100)
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `Breeding`, `FarmingStuffs`, `Holes`, `MealBonus`  
**Reads:** `DNSM`  

### crystalmob_DropMulti

**Inputs:** `t`

```
if t.indexOf("Crystal") == 0 then ArbitraryCode("CrystalEmbiggener") else 1
```

**Uses:** `ArbitraryCode`, `indexOf`  

**Follows on to:** [CrystalEmbiggener](ArbitraryCode.md#crystalembiggener)

**Engine residue:** `engine-namespace`, `index-search`

### FenceYardSlots

```
round(
    5
    + save.Breeding[2][4]
    + 2 * save.GemItemsPurchased[125]
)
```

**Reads:** `Breeding`, `GemItemsPurchased`  

### GeneticCost

**Inputs:** `i`, `s`

```
(10 + (5 + s + save.Breeding[floor(i + 4)][floor(s)]) + pow(max(s - 3, 1), 1.7))
  * pow(max(s + 1 - 6, 1), 1.12)
    * pow(
        1.052 + 0.01
        * floor(save.Breeding[floor(i + 4)][floor(s)] / 10),
        save.Breeding[floor(i + 4)][floor(s)]
    )
    * max(0.01, 1 - Breeding("PetUpgBONUS", "0", 1, 0) / 100)
```

**Uses:** `Breeding`  
**Reads:** `Breeding`  

### maxTerritoryScroll

```
min(
    20
    + save.Summon[3][2],
    len(CustomLists.TerritoryInfo) - 3
)
```

**Reads:** `CustomLists`, `Summon`  

### PetArenaBonus

**Inputs:** `i`

```
if cache.DNSM.CalcTalentMAP.arena > i then 1 else 0
```

**Reads:** `DNSM`  

### PetBattleSlots

```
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

```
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

### ShinyBonusS

**Inputs:** `i`

```
if ("Tutorial" not in getCurrentSceneName()):
    if cache.DNSM.ShinyBonusS is not set:
        cache.DNSM.ShinyBonusS = new StringMap()
        for t in range(4):
            cache.DNSM.PetszzBrDNq = t
            for o in range(len(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)])):
                if (save.Breeding[floor(22 + cache.DNSM.PetszzBrDNq)][o] > 0):
                    cache.DNSM.PetszzBrDN2 = CustomLists.RANDOlist[90 = ShinyBonusS][floor(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)][o][5])]
                    cache.DNSM.ShinyBonusS[str(cache.DNSM.PetszzBrDN2)] += round(Breeding("SpecialPassives", "Lv", cache.DNSM.PetszzBrDNq, o)
                      * CustomLists.RANDOlist[92 = ShinyBonusS][floor(cache.DNSM.PetszzBrDN2)])
    return cache.DNSM.ShinyBonusS[str(i)]
return 0
```

**Uses:** `Breeding`  
**Reads:** `Breeding`, `CustomLists`, `DNSM`  

### ShinySpdMulti

```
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
    * (1 + Holes("LampBonuses", 0, 1) / 100)
```

**Uses:** `Breeding`, `FarmingStuffs`, `Holes`, `MainframeBonus`, `Summoning`  
**Reads:** `DNSM`  

### SpecialPassives

**Inputs:** `t` (read, then reused as a counter), `i`, `s`

```
if ("Lv" == t):
    cache.DNSM.PetszzBrDN1 = 1
    for t in range(19):
        if save.Breeding[floor(i + 22)][floor(s)] > floor((1 + pow(t + 1, 1.6))
          * pow(1.7, t + 1)):
            cache.DNSM.PetszzBrDN1 = t + 2
    return cache.DNSM.PetszzBrDN1
return if "REQ" == t then cache.DNSM.PetszzBrDN2 = Breeding("SpecialPassives", "Lv", i, s)
floor(
    (1 + pow(cache.DNSM.PetszzBrDN2, 1.6))
    * pow(1.7, cache.DNSM.PetszzBrDN2)
) else 1
```

**Uses:** `Breeding`  
**Reads:** `Breeding`, `DNSM`  

### TerritoryID

**Inputs:** `i`, `s`

```
if s == 42 then i else if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[10] == 14.5 and i == 14.5 then 14 else round(i
  + floor((i + 86.1) / 100))
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TotalBreedChance

**Inputs:** `i`, `s`

```
if cache.DNSM.PetszzBrTOTALKITCHEN is not set:
    e = 0
    for (e < 10 and (t = e++
    cache.DNSM.PetszzBrDN1 = t
    save.Cooking[t][0] != 0)):
        cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][6]
        cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][7]
        cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][8]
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

**Engine residue:** `post-increment`, `uncounted-loop`

### TotalEggCapacity

**Inputs:** `t` (read, then reused as a counter)

```
if ("UsingEggInv" == t):
    cache.DNSM.PetszzBrDN1 = 0
    for t in range(floor(3 + (Breeding("PetUpgBONUS", "0", 2, 0)
      + (save.GemItemsPurchased[119] + save.Tasks[2][3][2])))):
        if save.Breeding[0][t] == 0 or save.Breeding[0][round(3
          + (Breeding("PetUpgBONUS", "0", 2, 0)
          + (save.GemItemsPurchased[119] + save.Tasks[2][3][2]))
          - 1)] != 0:
            cache.DNSM.PetszzBrDN1 = round(cache.DNSM.PetszzBrDN1 + 1)
    return cache.DNSM.PetszzBrDN1
return round(
    3
    + Breeding("PetUpgBONUS", "0", 2, 0)
    + save.GemItemsPurchased[119]
    + save.Tasks[2][3][2]
)
```

**Uses:** `Breeding`  
**Reads:** `Breeding`, `DNSM`, `GemItemsPurchased`, `Tasks`  

### TotalTimeForEgg

```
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

```
n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[110]
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`
