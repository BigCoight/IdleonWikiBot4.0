# DungeonCalc

21 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ArcadeCost](#arcadecost)
- [BonusCalcs](#bonuscalcs)
- [DungeonCredit_Bonus](#dungeoncredit_bonus)
- [DungeonCredit_Bonus2](#dungeoncredit_bonus2)
- [DungeonKeychainFrag_Bonus](#dungeonkeychainfrag_bonus)
- [DungeonScoreAdd](#dungeonscoreadd)
- [DungeonScoreDivide](#dungeonscoredivide)
- [DungShop_WepMaxLV](#dungshop_wepmaxlv)
- [Enhance_DRcost](#enhance_drcost)
- [EquipRarityUPchance](#equiprarityupchance)
- [mafdistance](#mafdistance)
- [NpcShopCost](#npcshopcost)
- [PassiveStatCost](#passivestatcost)
- [PassiveStatCost2](#passivestatcost2)
- [RNGdropID](#rngdropid)
- [RngUpgCost](#rngupgcost)
- [Sellprice_Enhancer](#sellprice_enhancer)
- [Sellprice_Equipment](#sellprice_equipment)
- [Sellprice_Weapon](#sellprice_weapon)
- [TraitBonus](#traitbonus)
- [TraitLvReq](#traitlvreq)

---

### ArcadeCost

**Inputs:** `i`

```python
StampBonus_value = max(0.6, 1 - StampBonus("GoldBallz") / 100)
ArcadeUpg_entry = save.ArcadeUpg[floor(i)]
if ArcadeUpg_entry == 101:
    return 2
elif ArcadeUpg_entry == 100:
    return 5
elif i == 39:
    return round(StampBonus_value * (5 + 3 * ArcadeUpg_entry))
elif i == 51 or i == 54 or i == 999:
    return round(StampBonus_value
      * (10 + (5 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.43))))
elif i >= 70:
    return round(StampBonus_value
      * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.92))))
elif i >= 62:
    return round(StampBonus_value
      * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.69))))
elif i >= 55 and i != 60 and i != 61:
    return round(StampBonus_value
      * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.83))))
else:
    return round(StampBonus_value
      * (5 + (3 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.3))))
```

**Uses:** `StampBonus`  
**Reads:** `ArcadeUpg`  

### BonusCalcs

**Inputs:** `i` (read, then reused as a counter)

```python
s = cache.DNSM
if cache.DNSM.DungeonStats is not set:
    s = cache.DNSM
    s.DungeonStats = new StringMap()
s = cache.DNSM
if cache.DNSM.DungeonStatsA is not set:
    s = cache.DNSM
    s.DungeonStatsA = new StringMap()
s = cache.DNSM
if cache.DNSM.DungeonStatsB is not set:
    s = cache.DNSM
    s.DungeonStatsB = new StringMap()
s = cache.DNSM
if cache.DNSM.DungeonStatsC is not set:
    s = cache.DNSM
    s.DungeonStatsC = new StringMap()
if i == -1:
    s = cache.DNSM
    s.DungeonStats = new StringMap()
    s = cache.DNSM
    s.DungeonStatsA = new StringMap()
    s = cache.DNSM
    s.DungeonStatsB = new StringMap()
    s = cache.DNSM
    s.DungeonStatsC = new StringMap()
elif i == 0:
    for index in range(8):
        s = cache.DNSM.DungeonStatsA
        temp = str(CustomLists.DungPassiveStats[index][5])
        s[temp] = round(10 * ArbitraryCode5Inputs(str(CustomLists.DungPassiveStats[index][3]), CustomLists.DungPassiveStats[index][1], CustomLists.DungPassiveStats[index][2], save.DungUpg[1][index], 0, 0))
          / 10
elif i == 1:
    s = cache.DNSM
    r = new StringMap()
    s.DungeonStatsB = r
    cache.DNSM.DungeonStatsB.QTYofItemRAR0 = 0
    cache.DNSM.DungeonStatsB.QTYofItemRAR1 = 0
    cache.DNSM.DungeonStatsB.QTYofItemRAR2 = 0
    cache.DNSM.DungeonStatsB.QTYofItemRAR3 = 0
    o = save.DungItems
    i = keys(o)
    e = len(i)
    u = 0
    while u < e:
        o = i[u++]
        s = cache.DNSM.DungeonStatsB
        temp = "QTYofItemRAR" + CustomMaps.DungItems[str(o)][3]
        r = cache.DNSM.DungeonStatsB
        r = 1 + r[("QTYofItemRAR" + CustomMaps.DungItems[str(o)][3])]
        s[temp] = r
        s = cache.DNSM.DungeonStatsB
        temp = str(CustomMaps.DungItems[str(o)][1])
        r = cache.DNSM.DungeonStatsB
        r = r[str(CustomMaps.DungItems[str(o)][1])]
          + (CustomMaps.DungItems[str(o)][6]
          + CustomMaps.DungItems[str(o)][2]
          * save.DungUpg[0][floor(o)])
            * save.DungItems[str(o)]
        s[temp] = r
        if "allGreyDmg" == CustomMaps.DungItems[str(o)][1]:
            o = save.DungItems
            o = keys(o)
            s = len(o)
            temp = 0
            while temp < s:
                r = o[temp++]
                if "0" != CustomMaps.DungItems[str(r)][3]:
                    cache.DNSM.DungeonStatsB.allGreyDmg = 0
o = cache.DNSM.DungeonStatsA
i = keys(o)
e = len(i)
u = 0
while u < e:
    o = i[u++]
    s = cache.DNSM.DungeonStats
    s[str(o)] = cache.DNSM.DungeonStatsA[str(o)]
      + (cache.DNSM.DungeonStatsB[str(o)] + cache.DNSM.DungeonStatsC[str(o)])
o = cache.DNSM.DungeonStatsB
i = keys(o)
e = len(i)
u = 0
while u < e:
    o = i[u++]
    s = cache.DNSM.DungeonStats
    s[str(o)] = cache.DNSM.DungeonStatsA[str(o)]
      + (cache.DNSM.DungeonStatsB[str(o)] + cache.DNSM.DungeonStatsC[str(o)])
return 1
```

**Uses:** `ArbitraryCode5Inputs`  
**Reads:** `CustomLists`, `CustomMaps`, `DNSM`, `DungItems`, `DungUpg`  

**Engine residue:** `post-increment`, `uncounted-loop`

### DungeonCredit_Bonus

```python
max(
    1,
    (
        1
        + (
            25 * RandomEvent("FractalIslandBonus", 1, 999)
            + CardBonus(65 = +{% Dungeon Credits)
            + save.PixelHelperActor[9].ActorEvents_498._GenINFO[109]
              * (DungeonCalc("TraitBonus", 24)
              + (DungeonCalc("TraitBonus", 25)
              + (DungeonCalc("TraitBonus", 26) + DungeonCalc("TraitBonus", 27))))
        ) / 100
    )
    * (1 + floor(save.PixelHelperActor[9].ActorEvents_498._GenINFO[12] / 5))
    * FirebaseStorage.getServerVarLoad("Dungeon_CredMulti")
    * DungeonStat("DungeonPassesUsedAtOnce")
    * max(1, save.NONdummies[42])
    * (1 + Summoning("VotingBonusz", 14, 0) / 100)
)
```

**Uses:** `CardBonus`, `DungeonCalc`, `DungeonStat`, `RandomEvent`, `Summoning`  
**Reads:** `NONdummies`, `PixelHelperActor`  

**Follows on to:** [DungeonPassesUsedAtOnce](DungeonStat.md#dungeonpassesusedatonce)

**Engine residue:** `engine-behavior`

### DungeonCredit_Bonus2

```python
max(
    1,
    (
        1
        + (
            25
            * RandomEvent("FractalIslandBonus", 1, 999)
            + CardBonus(67 = +{% Dungeon Flurbos)
        ) / 100
        + floor(save.PixelHelperActor[9].ActorEvents_498._GenINFO[12] / 10)
    )
    * FirebaseStorage.getServerVarLoad("Dungeon_FlurboMulti")
    * DungeonStat("DungeonPassesUsedAtOnce")
    * max(1, save.NONdummies[42])
    * (1 + Summoning("VotingBonusz", 14, 0) / 100)
    * (
        1
        + Holes("GambitBonuses", 2, 0)
        * DungeonStat("PartySize") / 100
    )
)
```

**Uses:** `CardBonus`, `DungeonStat`, `Holes`, `RandomEvent`, `Summoning`  
**Reads:** `NONdummies`, `PixelHelperActor`  

**Follows on to:** [DungeonPassesUsedAtOnce](DungeonStat.md#dungeonpassesusedatonce), [PartySize](DungeonStat.md#partysize)

**Engine residue:** `engine-behavior`

### DungeonKeychainFrag_Bonus

```python
max(
    1,
    save.NONdummies[42]
    * DungeonStat("DungeonPassesUsedAtOnce")
)
```

**Uses:** `DungeonStat`  
**Reads:** `NONdummies`  

**Follows on to:** [DungeonPassesUsedAtOnce](DungeonStat.md#dungeonpassesusedatonce)

### DungeonScoreAdd

**Inputs:** `i`

```python
save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = round(save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
  + i)
return save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### DungeonScoreDivide

**Inputs:** `i`

```python
save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = ceil(save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
  / max(i, 0.01))
return save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### DungShop_WepMaxLV

```python
29
```

### Enhance_DRcost

**Inputs:** `i`

```python
DungUpg_entry = save.DungUpg[4][floor(i)]
return if i == 3 then floor((5
  + DungUpg_entry + pow(2.23 * DungUpg_entry, 1.65 + 0.05 * DungUpg_entry))
  * pow(1.5, floor(DungUpg_entry / 5))) else floor(2
  + pow(2.23 * DungUpg_entry, 1.65))
```

**Reads:** `DungUpg`  

### EquipRarityUPchance

**Inputs:** `i`

```python
if i < 4 then 0.35
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100) else if i < 8 then 0.28
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100) else 0.22
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100)
```

**Reads:** `DNSM`  

### mafdistance

**Inputs:** `i`

```python
if i == 0 then 2300 else if i == 1 then 1965 else if i == 3 then 1440 else if i == 2 then 1100 else if i == 4 then 650 else 1
```

### NpcShopCost

**Inputs:** `i`

```python
if i == 0:
    return 20
        * pow(
            1.27 - 0.03
            * DungeonCalc("TraitBonus", 16),
            save.NONdummies[14]
        )
elif i == 1:
    return 30
        * pow(
            1.2 - 0.03
            * DungeonCalc("TraitBonus", 16),
            save.NONdummies[15]
        )
elif i == 2:
    return 40
        * pow(
            1.35 - 0.03
            * DungeonCalc("TraitBonus", 16),
            save.NONdummies[16]
        )
elif i == 3:
    return 15
        * pow(
            1.11 - 0.015
            * DungeonCalc("TraitBonus", 17),
            save.NONdummies[17]
        )
elif i == 4:
    return 15
        * pow(
            1.07 - 0.015
            * DungeonCalc("TraitBonus", 17),
            save.NONdummies[18]
        )
elif i == 5:
    return 20
        * pow(
            1.13 - 0.015
            * DungeonCalc("TraitBonus", 17),
            save.NONdummies[19]
        )
elif i == 6:
    return (
        10
        + 7 * save.NONdummies[20]
        + pow(save.NONdummies[20], 1.75)
    )
        * pow(
            1.15 - 0.01
            * DungeonCalc("TraitBonus", 18),
            save.NONdummies[20]
        )
else:
    return 99999
```

**Uses:** `DungeonCalc`  
**Reads:** `NONdummies`  

### PassiveStatCost

**Inputs:** `i`

```python
DungUpg_entry = save.DungUpg[1][floor(i)]
return floor(2 + pow(1.5 * DungUpg_entry, 1.04)
  * pow(1.024 + (DungUpg_entry - 60)
  / (DungUpg_entry + 60) * 0.01 * floor((DungUpg_entry + 940) / 1000), DungUpg_entry))
```

**Reads:** `DungUpg`  

### PassiveStatCost2

**Inputs:** `i`

```python
DungUpg_entry = save.DungUpg[5][floor(i)]
return floor(1 + pow(1.7 * DungUpg_entry, 1.05)
  * pow(1.027 + (DungUpg_entry - 30)
  / (DungUpg_entry + 30) * 0.01 * floor((DungUpg_entry + 970) / 1000), DungUpg_entry))
```

**Reads:** `DungUpg`  

### RNGdropID

**Inputs:** `i` (read, then reused as a counter)

```python
cache.DNSM.RNGdropIDdn = randomFloatBetween(0, 100)
cache.DNSM.RNGdropIDdn2 = -1
if i == -1:
    cache.DNSM.RNGdropIDdn2 = 35
elif i == -2:
    cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
elif i == -3:
    cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
elif i == -4:
    cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
    i = 0
    while i < 20 and (i++, save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
        cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
elif cache.DNSM.RNGdropIDdn > 99.7 - (0.1 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.06)
    and i > 3
    and (save.NONdummies[21] == 2 or save.NONdummies[21] == 3):
    cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
elif cache.DNSM.RNGdropIDdn > 99 - (0.3 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.2)
    and i > 2
    and (save.NONdummies[21] == 1 or save.NONdummies[21] == 3):
    cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
elif cache.DNSM.RNGdropIDdn > 93 - (1.8 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 1.2)
    and i > 1:
    cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
elif cache.DNSM.RNGdropIDdn > 78 - (3.75 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 2.5)
    and i > 0:
    cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
else:
    cache.DNSM.RNGdropIDdn2 = randomInt(0, 19)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(0, 19)
return cache.DNSM.RNGdropIDdn2
```

**Uses:** `CardBonus`, `DungeonCalc`  
**Reads:** `DNSM`, `DungUpg`, `NONdummies`  

**Engine residue:** `post-increment`, `uncounted-loop`

### RngUpgCost

**Inputs:** `i`

```python
floor(
    (
        1 + 0.7
        * pow(
            save.DungUpg[0][floor(i)], 1.5 + 0.05
            * save.DungUpg[0][floor(i)]
        )
    )
    * (
        1
        + (CustomMaps.DungItems[str(i)][3] + 1)
        * pow(4, (CustomMaps.DungItems[str(i)][3] + 2.348) / 2.348)
    )
)
```

**Reads:** `CustomMaps`, `DungUpg`  

### Sellprice_Enhancer

```python
round(15 * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

**Follows on to:** [sellPrice](DungeonStat.md#sellprice)

### Sellprice_Equipment

**Inputs:** `i`

```python
round(10 * pow(i + 1, 1.5) * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

**Follows on to:** [sellPrice](DungeonStat.md#sellprice)

### Sellprice_Weapon

**Inputs:** `i`

```python
round((10 + 2 * (i + 1)) * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

**Follows on to:** [sellPrice](DungeonStat.md#sellprice)

### TraitBonus

**Inputs:** `i`

```python
if i in save.DungUpg[2] then 1 else 0
```

**Reads:** `DungUpg`  

### TraitLvReq

**Inputs:** `i`

```python
if i < 8 then round(5 * (1 + i)) else 50
```
