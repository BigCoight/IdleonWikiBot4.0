# PetStuff

22 rules, rewritten from the game bundle.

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

---

### BasicAttackCDreq

```
cache.DNSM.PetszzDN1 = 8
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 28:
        cache.DNSM.PetszzDN1 = 0.9 * cache.DNSM.PetszzDN1
return cache.DNSM.PetszzDN1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### BlockChance

```
_ = PetStuff("TotalFriendlyEffect", "l", 0, 0) + 20
    * min(1, PetStuff("TotalFriendlyEffect", "o", 0, 0))
cache.DNSM.PetszzDN1 = _
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 1:
        cache.DNSM.PetszzDN1 += 12
return min(90, cache.DNSM.PetszzDN1)
```

**Uses:** `PetStuff`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### CritChance

**Inputs:** `t`, `i`

```
_ = 5 + PetStuff("TotalFriendlyEffect", "c", 0, 0)
cache.DNSM.PetszzDN1 = _
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 9:
        cache.DNSM.PetszzDN1 += 10
if "Basic" != t and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][1] == 8:
    cache.DNSM.PetszzDN1 += 30
e = 0
for (e < floor(PetStuff("TotalFriendlyEffect", "d", 0, 0))):
    e++
    cache.DNSM.PetszzDN1 += (100 - cache.DNSM.PetszzDN1) / 8
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 29:
        cache.DNSM.PetszzDN1 = min(100, cache.DNSM.PetszzDN1 + 20)
return cache.DNSM.PetszzDN1
```

**Uses:** `PetStuff`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `post-increment`, `uncounted-loop`

### CritDMG

**Inputs:** `t`, `i`

```
_ = 1.5 + 5 * PetStuff("TotalFriendlyEffect", "c", 0, 0) / 100
cache.DNSM.PetszzDN1 = _
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 8:
        cache.DNSM.PetszzDN1 += 0.25
if "Basic" != t and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][1] == 8:
    cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
return cache.DNSM.PetszzDN1
```

**Uses:** `PetStuff`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### DontResetTrekProgChance

**Inputs:** `i`

```
cache.DNSM.PetszzDN2 = 0
for _ in range(4):
    if save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 27:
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

```
cache.DNSM.PetszzDN1 = 1
cache.DNSM.PetszzDT1 = ""
for _ in range(len(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38])):
    cache.DNSM.PetszzDT1 += str(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][_][0])
if "a" in str(cache.DNSM.PetszzDT1) and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][1] != 3:
    cache.DNSM.PetszzDN1 += min(
        1.8, 0.3
        * n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT1).indexOf("a")][2]
    )
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 24:
        cache.DNSM.PetszzDN1 = 1.1 * cache.DNSM.PetszzDN1
return cache.DNSM.PetszzDN1
```

**Uses:** `__cast`, `getBehavior`, `indexOf`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`

### non

```
0
```

### PetBonusDMG

```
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
                + n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[118]
            )
            + cache.DNSM.StarSigns[59]
            + ArcadeBonus(30 = +{% Breed Mob DMG)
            + Summoning("VaultUpgBonus", 58, 0)
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `Breeding`, `GamingStatType`, `MealBonus`, `Summoning`, `SushiStuff`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### StartingGeneFill

**Inputs:** `i`

```
cache.DNSM.PetszzDN1 = 0
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 22:
        cache.DNSM.PetszzDN1 = min(100, cache.DNSM.PetszzDN1 + 25)
if i == 26:
    cache.DNSM.PetszzDN1 = 99.5
return cache.DNSM.PetszzDN1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TotalDMG

**Inputs:** `t`, `i`

```
cache.DNSM.PetszzDN1 = save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2]
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1:
        if save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 0:
            cache.DNSM.PetszzDN1 = 1.2 * cache.DNSM.PetszzDN1
        elif save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 31:
            cache.DNSM.PetszzDN1 = 1.4 * cache.DNSM.PetszzDN1
e = 0
for (e < 2):
    i - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2] = e++ < 0 or i
      - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2] > 5 or n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i
      - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2])] == -1 or save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i
      - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2])])][1] != 12 or (cache.DNSM = cache.DNSM
    cache.DNSM.PetszzDN1 = (1.5 * cache.DNSM.PetszzDN1))
if "Basic" != t and PetStuff("TotalFriendlyEffect", "i", 0, 0) > 0:
    cache.DNSM.PetszzDN1 = 2.5 * cache.DNSM.PetszzDN1
    AddPetEffect("i", 999, -1)
cache.DNSM.PetszzDN1 *= randomFloatBetween(0.7, 1.3)
  * PetStuff("PetBonusDMG", "0", 0, 0)
if cache.DNSM.PetszzDN1 < 100000000:
    cache.DNSM.PetszzDN1 = ceil(cache.DNSM.PetszzDN1)
return cache.DNSM.PetszzDN1
```

**Uses:** `AddPetEffect`, `PetStuff`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `post-increment`, `uncounted-loop`

### TotalEnemyHP

```
cache.DNSM.PetszzDN1 = 0
if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[10] == 14.5:
    for _ in range(5):
        if not str(CustomLists.TerritoryInfo[14 = TotalEnemyHP][8
          + 4 * _]).startswith("Mob"):
            cache.DNSM.PetszzDN1 += CustomLists.TerritoryInfo[14 = TotalEnemyHP][9
              + 4 * _]
else:
    for _ in range(5):
        if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[10], 0))][8
          + 4 * _]).startswith("Mob"):
            cache.DNSM.PetszzDN1 += CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[10], 0))][9
              + 4 * _]
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TotalEnemyHPcurrent

```
cache.DNSM.PetszzDN1 = 0
for _ in range(5):
    if not str(CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[10], 0))][8
      + 4 * _]).startswith("Mob"):
        cache.DNSM.PetszzDN1 += n.__cast(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[21][_
          + 6].behaviors.getBehavior("ActorEvents_1"), C)._MonsterHPtot
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TotalFriendlyEffect

**Inputs:** `t`

```
cache.DNSM.PetszzDT2 = ""
for _ in range(len(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38])):
    cache.DNSM.PetszzDT2 += str(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][_][0])
return if t in str(cache.DNSM.PetszzDT2) then if "c" == t then if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] < 20 then n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] else 20
  + 10
    * (
        n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2]
          - 20
    )
    / (
        n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2]
          + 10
    )
    else n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] else 0
```

**Uses:** `__cast`, `getBehavior`, `indexOf`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`

### TotalHP

**Inputs:** `i`

```
_ = pow(
    5
    * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2], 0.8
)
cache.DNSM.PetszzDN1 = _
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 19:
        cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)] != -1 and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][1] == 33:
    cache.DNSM.PetszzDN1 = 20 * cache.DNSM.PetszzDN1
if cache.DNSM.PetszzDN1 < 100000000:
    cache.DNSM.PetszzDN1 = floor(cache.DNSM.PetszzDN1)
return cache.DNSM.PetszzDN1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PetsStored`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TotalPetHP

```
cache.DNSM.PetszzDN1 = 0
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1:
        cache.DNSM.PetszzDN1 += n.__cast(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[21][_].behaviors.getBehavior("ActorEvents_1"), C)._MonsterHPtotal2
return cache.DNSM.PetszzDN1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TotalPetHPcurrent

```
cache.DNSM.PetszzDN1 = 0
for _ in range(6):
    if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1:
        cache.DNSM.PetszzDN1 += n.__cast(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[21][_].behaviors.getBehavior("ActorEvents_1"), C)._MonsterHPtot
return cache.DNSM.PetszzDN1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TotalTrekkingFightPOW

**Inputs:** `i`

```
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
for _ in range(4):
    if "none" != save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))]:
        cache.DNSM.PetszzDN3 += PetStuff(
            "Trek_FightPower", "0", _,
            Breeding("TerritoryID", "0", i, 42)
        )
for _ in range(12):
    if save.Pets[floor(_ + (27 + 4
      * max(Breeding("TerritoryID", "0", i, 42) - 1, 0)))] != -1 and save.Pets[floor(_
      + (27 + 4 * max(Breeding("TerritoryID", "0", i, 42) - 1, 0)))][1] == 10:
        cache.DNSM.PetszzDN3 = 1.5 * cache.DNSM.PetszzDN3
return cache.DNSM.PetszzDN3
```

**Uses:** `Breeding`, `PetStuff`  
**Reads:** `Breeding`, `DNSM`, `Pets`  

### TotalTrekkingFightPowREQ

**Inputs:** `i`

```
cache.DNSM.PetszzDN2 = CustomLists.TerritoryInfo[floor(Breeding("TerritoryID", "0", i, 0))][2]
return cache.DNSM.PetszzDN2
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`  

### TotalTrekkingHR

**Inputs:** `i`

```
cache.DNSM.PetszzDN2 = 0
for _ in range(4):
    if "none" != save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))]:
        cache.DNSM.PetszzDN2 += PetStuff(
            "Trekking", "0", _,
            Breeding("TerritoryID", "0", i, 42)
        )
            * (1 + Summoning("VaultUpgBonus", 56, 0) / 100)
for _ in range(4):
    if save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 3:
        cache.DNSM.PetszzDN2 = 1.3 * cache.DNSM.PetszzDN2
e = 0
for (e < 12):
    if _ = e++ + 4
        * (Breeding("TerritoryID", "0", i, 42)
          - 1) >= 0 and save.Pets[floor(27
          + (_ + 4 * (Breeding("TerritoryID", "0", i, 42)
          - 1)))] != -1 and save.Pets[floor(_
          + (27 + 4 * (Breeding("TerritoryID", "0", i, 42)
          - 1)))][1] == 18:
        cache.DNSM.PetszzDN2 = 1.2 * cache.DNSM.PetszzDN2
for _ in range(4):
    if save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 14:
        cache.DNSM.PetszzDN3 = 1
        for t in range(4):
            if "none" != save.Pets[floor(t
              + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][0] and CustomLists.PetGenes[floor(save.Pets[floor(t
              + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])][1] == 0:
                cache.DNSM.PetszzDN3 = 0
                break
        if cache.DNSM.PetszzDN3 == 1:
            cache.DNSM.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
    elif (save.Pets[floor(_ + (27
      + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 13):
        cache.DNSM.PetszzDN3 = 0
        for s in range(4):
            if "none" != save.Pets[floor(s
              + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][0] and CustomLists.PetGenes[floor(save.Pets[floor(s
              + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])][1] == 0:
                cache.DNSM.PetszzDN3 = 1
                break
        if cache.DNSM.PetszzDN3 == 1:
            cache.DNSM.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
    elif (save.Pets[floor(_ + (27
      + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 26):
        cache.DNSM.PetszzDLz = []
        t = 0
        for (t < 4 and (s = t++
        save.Pets[floor(s + (27 + 4
          * Breeding("TerritoryID", "0", i, 42)))][1] not in cache.DNSM.PetszzDLz)):
            if s == 3:
                cache.DNSM.PetszzDN2 = 4 * cache.DNSM.PetszzDN2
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

```
cache.DNSM.PetszzDN1 = 0
for _ in range(4):
    if save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 16:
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

```
cache.DNSM.PetszzDN1 = 0
if CustomLists.PetGenes[floor(save.Pets[floor(i
  + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1])][1] == 0:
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

```
cache.DNSM.PetszzDN1 = 0
if CustomLists.PetGenes[floor(save.Pets[floor(i
  + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1])][1] == 1:
    cache.DNSM.PetszzDN1 = save.Pets[floor(i
      + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2]
if save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 2:
    cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
if save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 15:
    e = 0
    for (e < 4 and _ = e++
    !(save.Pets[floor(i + (27 + 4
      * Breeding("TerritoryID", "0", s, 42)))][2] < save.Pets[floor(_
      + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2])):
        if _ == 3:
            cache.DNSM.PetszzDN1 = 3 * cache.DNSM.PetszzDN1
if s > 0 and save.Pets[floor(i
  + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 20 and save.Pets[floor(i
  + (27 + 4 * Breeding("TerritoryID", "0", s - 1, 42)))][1] == 20:
    cache.DNSM.PetszzDN1 = 5 * cache.DNSM.PetszzDN1
if s > 0 and save.Pets[floor(i
  + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 33:
    for _ in range(4):
        if save.Pets[floor(_ + (27 + 4
          * Breeding("TerritoryID", "0", s - 1, 42)))][1] == 2:
            cache.DNSM.PetszzDN1 = 10 * cache.DNSM.PetszzDN1
            break
return cache.DNSM.PetszzDN1
```

**Uses:** `Breeding`  
**Reads:** `CustomLists`, `DNSM`, `Pets`  

**Engine residue:** `post-increment`, `uncounted-loop`
