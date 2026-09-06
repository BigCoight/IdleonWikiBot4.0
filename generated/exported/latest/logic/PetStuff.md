# PetStuff

29 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BasicAttackCDreq](#basicattackcdreq)
- [BlockChance](#blockchance)
- [CritChance](#critchance)
- [CritDMG](#critdmg)
- [DontResetTrekProgChance](#dontresettrekprogchance)
- [GeneFillRate](#genefillrate)
- [non](#non)
- [PetBonusDMG](#petbonusdmg)
- [StartingGeneFill](#startinggenefill)
- [TotalDMG](#totaldmg)
- [TotalEnemyHP](#totalenemyhp)
- [TotalEnemyHPcurrent](#totalenemyhpcurrent)
- [TotalFriendlyEffect](#totalfriendlyeffect)
- [TotalHP](#totalhp)
- [TotalPetHP](#totalpethp)
- [TotalPetHPcurrent](#totalpethpcurrent)
- [TotalTrekkingFightPOW](#totaltrekkingfightpow)
- [TotalTrekkingFightPowREQ](#totaltrekkingfightpowreq)
- [TotalTrekkingHR](#totaltrekkinghr)
- [TotalTrekkingREQ](#totaltrekkingreq)
- [Trek_FightPower](#trek_fightpower)
- [Trekking](#trekking)
- [Xoffset_Leash](#xoffset_leash)
- [Xoffset_PetDisplay](#xoffset_petdisplay)
- [Yoffset_PetDisplay](#yoffset_petdisplay)
- [Yoffset_PetDisplaySPECIFIC](#yoffset_petdisplayspecific)
- [Yoffset_PetFIGHT](#yoffset_petfight)
- [Yoffset_PetReset](#yoffset_petreset)
- [Yoffset_PetSpawn](#yoffset_petspawn)

---

### BasicAttackCDreq

```python
cache.DNSM.PetszzDN1 = 8
for index in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][index] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][index])][1] == 28:
        cache.DNSM.PetszzDN1 = 0.9 * cache.DNSM.PetszzDN1
return cache.DNSM.PetszzDN1
```

**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### BlockChance

```python
temp = PetStuff("TotalFriendlyEffect", "l", 0, 0) + 20
    * min(1, PetStuff("TotalFriendlyEffect", "o", 0, 0))
cache.DNSM.PetszzDN1 = temp
for temp in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 1:
        cache.DNSM.PetszzDN1 += 12
return min(90, cache.DNSM.PetszzDN1)
```

**Uses:** `PetStuff`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### CritChance

**Inputs:** `t`, `i`

```python
temp = 5 + PetStuff("TotalFriendlyEffect", "c", 0, 0)
cache.DNSM.PetszzDN1 = temp
for temp in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 9:
        cache.DNSM.PetszzDN1 += 10
if "Basic" != t
    and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][1] == 8:
    cache.DNSM.PetszzDN1 += 30
e = 0
while e < floor(PetStuff("TotalFriendlyEffect", "d", 0, 0)):
    e += 1
    cache.DNSM.PetszzDN1 += (100 - cache.DNSM.PetszzDN1) / 8
for temp in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 29:
        cache.DNSM.PetszzDN1 = min(100, cache.DNSM.PetszzDN1 + 20)
return cache.DNSM.PetszzDN1
```

**Uses:** `PetStuff`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `uncounted-loop`

### CritDMG

**Inputs:** `t`, `i`

```python
temp = 1.5 + 5 * PetStuff("TotalFriendlyEffect", "c", 0, 0) / 100
cache.DNSM.PetszzDN1 = temp
for temp in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 8:
        cache.DNSM.PetszzDN1 += 0.25
if "Basic" != t
    and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][1] == 8:
    cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
return cache.DNSM.PetszzDN1
```

**Uses:** `PetStuff`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### DontResetTrekProgChance

**Inputs:** `i`

```python
cache.DNSM.PetszzDN2 = 0
for index in range(4):
    if save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 27:
        if randomFloat() < 0.5:
            cache.DNSM.PetszzDN2 = 1
        break
if randomFloat() < 0:
    cache.DNSM.PetszzDN2 = 1
return cache.DNSM.PetszzDN2
```

**Uses:** `Breeding`  
**Reads:** `DNSM`, `Pets`  

### GeneFillRate

**Inputs:** `i`

```python
cache.DNSM.PetszzDN1 = 1
cache.DNSM.PetszzDT1 = ""
for temp in range(len(save.PixelHelperActor[22].ActorEvents_548._GenINFO[38])):
    cache.DNSM.PetszzDT1 += str(save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][temp][0])
if "a" in str(cache.DNSM.PetszzDT1)
    and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][1] != 3:
    cache.DNSM.PetszzDN1 += min(
        1.8, 0.3
        * save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT1).indexOf("a")][2]
    )
for temp in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 24:
        cache.DNSM.PetszzDN1 = 1.1 * cache.DNSM.PetszzDN1
return cache.DNSM.PetszzDN1
```

**Uses:** `indexOf`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`

### non

```python
0
```

### PetBonusDMG

```python
(1 + Breeding("PetUpgBONUS", "0", 6, 0) / 100)
    * (1 + GamingStatType("PaletteBonus", 26, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 10, 0) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials.PetDmg
            + (
                5 * AchieveStatus(222 = Barley Lost)
                + MealBonus("PetDmg")
                + save.PixelHelperActor[22].ActorEvents_548._GenINFO[118]
            )
            + cache.DNSM.StarSigns[59]
            + ArcadeBonus(30 = +{% Breed Mob DMG)
            + Summoning("VaultUpgBonus", 58, 0)
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `Breeding`, `GamingStatType`, `MealBonus`, `Summoning`, `SushiStuff`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### StartingGeneFill

**Inputs:** `i`

```python
cache.DNSM.PetszzDN1 = 0
for index in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][index] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][index])][1] == 22:
        cache.DNSM.PetszzDN1 = min(100, cache.DNSM.PetszzDN1 + 25)
if i == 26:
    cache.DNSM.PetszzDN1 = 99.5
return cache.DNSM.PetszzDN1
```

**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalDMG

**Inputs:** `t`, `i`

```python
r = cache.DNSM
temp = save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][2]
r.PetszzDN1 = temp
for temp in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1:
        if save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 0:
            r = cache.DNSM
            r.PetszzDN1 = 1.2 * cache.DNSM.PetszzDN1
        elif save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 31:
            cache.DNSM.PetszzDN1 = 1.4 * cache.DNSM.PetszzDN1
e = 0
while e < 2:
    if not (i - 1 + 2 * temp = e++ < 0
        or i - 1 + 2 * temp > 5
        or save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i - 1 + 2 * temp)] == -1
        or save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i - 1 + 2 * temp)])][1] != 12):
        r = cache.DNSM
        r.PetszzDN1 = 1.5 * cache.DNSM.PetszzDN1
if "Basic" != t and PetStuff("TotalFriendlyEffect", "i", 0, 0) > 0:
    r = cache.DNSM
    r.PetszzDN1 = 2.5 * cache.DNSM.PetszzDN1
    AddPetEffect("i", 999, -1)
r = cache.DNSM
r.PetszzDN1 = cache.DNSM.PetszzDN1 * randomFloatBetween(0.7, 1.3)
    * PetStuff("PetBonusDMG", "0", 0, 0)
if cache.DNSM.PetszzDN1 < 100000000:
    r = cache.DNSM
    r.PetszzDN1 = ceil(cache.DNSM.PetszzDN1)
return cache.DNSM.PetszzDN1
```

**Uses:** `AddPetEffect`, `PetStuff`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `post-increment`, `uncounted-loop`

### TotalEnemyHP

```python
cache.DNSM.PetszzDN1 = 0
if save.PixelHelperActor[22].ActorEvents_548._GenINFO[10] == 14.5:
    for index in range(5):
        if not str(CustomLists.TerritoryInfo[14 = TotalEnemyHP][8 + 4 * index]).startswith("Mob"):
            cache.DNSM.PetszzDN1 += CustomLists.TerritoryInfo[14 = TotalEnemyHP][9
              + 4 * index]
else:
    for index2 in range(5):
        if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", save.PixelHelperActor[22].ActorEvents_548._GenINFO[10], 0))][8 + 4 * index2]).startswith("Mob"):
            cache.DNSM.PetszzDN1 += CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", save.PixelHelperActor[22].ActorEvents_548._GenINFO[10], 0))][9
              + 4 * index2]
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalEnemyHPcurrent

```python
cache.DNSM.PetszzDN1 = 0
for index in range(5):
    if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", save.PixelHelperActor[22].ActorEvents_548._GenINFO[10], 0))][8 + 4 * index]).startswith("Mob"):
        cache.DNSM.PetszzDN1 += save.PixelHelperActor[22].ActorEvents_548._GenINFO[21][index
          + 6].ActorEvents_1._MonsterHPtot
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalFriendlyEffect

**Inputs:** `t`

```python
cache.DNSM.PetszzDT2 = ""
for index in range(len(save.PixelHelperActor[22].ActorEvents_548._GenINFO[38])):
    cache.DNSM.PetszzDT2 += str(save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][index][0])
if t in str(cache.DNSM.PetszzDT2):
    return if "c" == t
        then if save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] < 20
        then save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] else 20
          + 10
        * (
            save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2]
              - 20
        )
        / (
            save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2]
              + 10
        )
        else save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2]
else:
    return 0
```

**Uses:** `indexOf`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`

### TotalHP

**Inputs:** `i`

```python
temp = pow(
    5
    * save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][2], 0.8
)
cache.DNSM.PetszzDN1 = temp
for temp in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
        and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 19:
        cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)] != -1
    and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][1] == 33:
    cache.DNSM.PetszzDN1 = 20 * cache.DNSM.PetszzDN1
if cache.DNSM.PetszzDN1 < 100000000:
    cache.DNSM.PetszzDN1 = floor(cache.DNSM.PetszzDN1)
return cache.DNSM.PetszzDN1
```

**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalPetHP

```python
cache.DNSM.PetszzDN1 = 0
for index in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][index] != -1:
        cache.DNSM.PetszzDN1 += save.PixelHelperActor[22].ActorEvents_548._GenINFO[21][index].ActorEvents_1._MonsterHPtotal2
return cache.DNSM.PetszzDN1
```

**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalPetHPcurrent

```python
cache.DNSM.PetszzDN1 = 0
for index in range(6):
    if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][index] != -1:
        cache.DNSM.PetszzDN1 += save.PixelHelperActor[22].ActorEvents_548._GenINFO[21][index].ActorEvents_1._MonsterHPtot
return cache.DNSM.PetszzDN1
```

**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotalTrekkingFightPOW

**Inputs:** `i`

```python
cache.DNSM.PetszzDN3 = 0
if save.Breeding[2][6] > 0:
    cache.DNSM.PetszzDN3 += PetStuff(
        "Trekking", "0", 0,
        Breeding("TerritoryID", "0", i, 42)
    )
        * (Breeding("PetUpgBONUS", "0", 6, 0) / 100)
    cache.DNSM.PetszzDN3 += PetStuff(
        "Trekking", "0", 1,
        Breeding("TerritoryID", "0", i, 42)
    )
        * (Breeding("PetUpgBONUS", "0", 6, 0) / 100)
    cache.DNSM.PetszzDN3 += PetStuff(
        "Trekking", "0", 2,
        Breeding("TerritoryID", "0", i, 42)
    )
        * (Breeding("PetUpgBONUS", "0", 6, 0) / 100)
    cache.DNSM.PetszzDN3 += PetStuff(
        "Trekking", "0", 3,
        Breeding("TerritoryID", "0", i, 42)
    )
        * (Breeding("PetUpgBONUS", "0", 6, 0) / 100)
for temp in range(4):
    if "none" != save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))]:
        cache.DNSM.PetszzDN3 += PetStuff(
            "Trek_FightPower", "0", temp,
            Breeding("TerritoryID", "0", i, 42)
        )
for temp in range(12):
    if save.Pets[floor(temp + (27 + 4 * max(Breeding("TerritoryID", "0", i, 42) - 1, 0)))] != -1
        and save.Pets[floor(temp + (27 + 4 * max(Breeding("TerritoryID", "0", i, 42) - 1, 0)))][1] == 10:
        cache.DNSM.PetszzDN3 = 1.5 * cache.DNSM.PetszzDN3
return cache.DNSM.PetszzDN3
```

**Uses:** `Breeding`, `PetStuff`  
**Reads:** `Breeding`, `DNSM`, `Pets`  

### TotalTrekkingFightPowREQ

**Inputs:** `i`

```python
cache.DNSM.PetszzDN2 = CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", i, 0))][2]
return cache.DNSM.PetszzDN2
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`  

### TotalTrekkingHR

**Inputs:** `i`

```python
cache.DNSM.PetszzDN2 = 0
for temp in range(4):
    if "none" != save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))]:
        r = cache.DNSM
        r.PetszzDN2 = cache.DNSM.PetszzDN2 + PetStuff(
            "Trekking", "0", temp,
            Breeding("TerritoryID", "0", i, 42)
        )
            * (1 + Summoning("VaultUpgBonus", 56, 0) / 100)
for temp in range(4):
    if save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 3:
        r = cache.DNSM
        r.PetszzDN2 = 1.3 * cache.DNSM.PetszzDN2
e = 0
while e < 12:
    Breeding_value = 4 * (Breeding("TerritoryID", "0", i, 42) - 1)
    if temp = e++ + Breeding_value >= 0
        and save.Pets[floor(27 + (temp + Breeding_value))] != -1
        and save.Pets[floor(temp + (27 + Breeding_value))][1] == 18:
        r = cache.DNSM
        r.PetszzDN2 = 1.2 * cache.DNSM.PetszzDN2
for temp in range(4):
    Pets_entry = save.Pets[floor(temp
      + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1]
    if Pets_entry == 14:
        cache.DNSM.PetszzDN3 = 1
        for index in range(4):
            if "none" != save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][0]
                and CustomLists.PetGenes[floor(save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])][1] == 0:
                cache.DNSM.PetszzDN3 = 0
                break
        if cache.DNSM.PetszzDN3 == 1:
            r = cache.DNSM
            r.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
    elif Pets_entry == 13:
        cache.DNSM.PetszzDN3 = 0
        for s in range(4):
            if "none" != save.Pets[floor(s + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][0]
                and CustomLists.PetGenes[floor(save.Pets[floor(s + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])][1] == 0:
                cache.DNSM.PetszzDN3 = 1
                break
        if cache.DNSM.PetszzDN3 == 1:
            s = cache.DNSM
            s.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
    elif Pets_entry == 26:
        cache.DNSM.PetszzDLz = []
        for s in range(4):
            if save.Pets[floor(s + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] in cache.DNSM.PetszzDLz:
                break
            if s == 3:
                s = cache.DNSM
                s.PetszzDN2 = 4 * cache.DNSM.PetszzDN2
            else:
                cache.DNSM.PetszzDLz.push(save.Pets[floor(s
                  + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])
return cache.DNSM.PetszzDN2
```

**Uses:** `Breeding`, `PetStuff`, `Summoning`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Pets`  

**Engine residue:** `post-increment`, `uncounted-loop`

### TotalTrekkingREQ

**Inputs:** `i`

```python
cache.DNSM.PetszzDN1 = 0
for index in range(4):
    if save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 16:
        cache.DNSM.PetszzDN1 += 1
cache.DNSM.PetszzDN1 = 1 + 0.02 / (cache.DNSM.PetszzDN1 / 5 + 1)
cache.DNSM.PetszzDN1 = (
    CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", i, 42))][1]
    + save.Territory[floor(Breeding("TerritoryID", "0", i, 42))][1]
)
    * pow(
        cache.DNSM.PetszzDN1,
        save.Territory[floor(Breeding("TerritoryID", "0", i, 42))][1]
    )
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`, `Pets`, `Territory`  

### Trek_FightPower

**Inputs:** `i`, `s`

```python
cache.DNSM.PetszzDN1 = 0
if CustomLists.PetGenes[floor(save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1])][1] == 0:
    cache.DNSM.PetszzDN1 = save.Pets[floor(i
      + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2]
if save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 6:
    cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`, `Pets`  

### Trekking

**Inputs:** `i`, `s`

```python
Pets_entry = save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1]
cache.DNSM.PetszzDN1 = 0
if CustomLists.PetGenes[floor(Pets_entry)][1] == 1:
    cache.DNSM.PetszzDN1 = save.Pets[floor(i
      + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2]
if Pets_entry == 2:
    cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
if Pets_entry == 15:
    for index in range(4):
        if not not (save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2] < save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2]):
            break
        if index == 3:
            cache.DNSM.PetszzDN1 = 3 * cache.DNSM.PetszzDN1
if s > 0
    and Pets_entry == 20
    and save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s - 1, 42)))][1] == 20:
    cache.DNSM.PetszzDN1 = 5 * cache.DNSM.PetszzDN1
if s > 0 and Pets_entry == 33:
    for index2 in range(4):
        if save.Pets[floor(index2 + (27 + 4 * Breeding("TerritoryID", "0", s - 1, 42)))][1] == 2:
            cache.DNSM.PetszzDN1 = 10 * cache.DNSM.PetszzDN1
            break
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`, `Pets`  

### Xoffset_Leash

**Inputs:** `t`

```python
if "caveC" == t then 10 else if "w7d1" == t then 20 else 0
```

### Xoffset_PetDisplay

**Inputs:** `t`

```python
if "none" == t then 0 else 36 - save.PixelHelperActor[22].ActorEvents_548._MobWidth[t]
  / 2
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Yoffset_PetDisplay

**Inputs:** `t`

```python
if "none" == t then 0
    else 54 - save.MonsterDefinitionsGET[t].HeightOfMonster
      + PetStuff("Yoffset_PetDisplaySPECIFIC", t, 0, 0)
```

**Uses:** `PetStuff`  
**Reads:** `MonsterDefinitionsGET`  

### Yoffset_PetDisplaySPECIFIC

**Inputs:** `t`

```python
if "jarSand" == t then -4 else if "frogBIG" == t then -29 else if "stache" == t then 37 else if "skele" == t or "skele2" == t then -8 else if "snakeG" == t or "snakeR" == t then -5 else if "snailZ" == t then 2 else if "sandgiant" == t then -3 else if "speaker" == t then -12 else if "FishSmall" == t then 66 else if "FishMed" == t then 58 else if "eye" == t then 19 else if "ram" == t then -6 else if "w4a2" == t then -2 else if "w4b5" == t then -11 else if "w4c4" == t then 6 else 0
```

### Yoffset_PetFIGHT

**Inputs:** `t`

```python
if "jarSand" == t then -3 else if "potato" == t then 1 else if "skele" == t or "skele2" == t then -4 else if "frogBIG" == t or "ram" == t then -9 else if "snakeG" == t then -6 else if "eye" == t then 0 else if "w4b5" == t then -7 else 0
```

### Yoffset_PetReset

**Inputs:** `t`

```python
if "babaMummy" == t then -4 else if "ram" == t then -6 else if "jarSand" == t then -4 else if "frogBIG" == t then -29 else if "Crystal4" == t then -2 else if "snakeR" == t then -4 else 0
```

### Yoffset_PetSpawn

**Inputs:** `t`

```python
if "jarSand" == t then -1 else if "frogBIG" == t then -10 else if "stache" == t then 6 else if "skele" == t or "skele2" == t then -3 else if "snakeG" == t or "snakeR" == t or "snailZ" == t then 1 else if "sandgiant" == t then -1 else if "speaker" == t then -4 else if "ram" == t then -2 else if "eye" == t or "slimeG" == t then 1 else 0
```
