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

**Inputs:** `t`

```python
StampBonus_value = max(0.6, 1 - StampBonus("GoldBallz") / 100)
ArcadeUpg_entry = save.ArcadeUpg[floor(t)]
if ArcadeUpg_entry == 101:
    return 2
elif ArcadeUpg_entry == 100:
    return 5
elif t == 39:
    return round(StampBonus_value * (5 + 3 * ArcadeUpg_entry))
elif t == 51 or t == 54 or t == 999:
    return round(StampBonus_value
      * (10 + (5 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.43))))
elif t >= 70:
    return round(StampBonus_value
      * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.92))))
elif t >= 62:
    return round(StampBonus_value
      * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.69))))
elif t >= 55 and t != 60 and t != 61:
    return round(StampBonus_value
      * (20 + (10 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.83))))
else:
    return round(StampBonus_value
      * (5 + (3 * ArcadeUpg_entry + pow(ArcadeUpg_entry, 1.3))))
```

**Uses:** `StampBonus`  
**Reads:** `ArcadeUpg`  

### BonusCalcs

**Inputs:** `t` (read, then reused as a counter)

```python
i = cache.DNSM
if cache.DNSM.DungeonStats is not set:
    i = cache.DNSM
    i.DungeonStats = new StringMap()
i = cache.DNSM
if cache.DNSM.DungeonStatsA is not set:
    i = cache.DNSM
    i.DungeonStatsA = new StringMap()
i = cache.DNSM
if cache.DNSM.DungeonStatsB is not set:
    i = cache.DNSM
    i.DungeonStatsB = new StringMap()
i = cache.DNSM
if cache.DNSM.DungeonStatsC is not set:
    i = cache.DNSM
    i.DungeonStatsC = new StringMap()
if t == -1:
    i = cache.DNSM
    i.DungeonStats = new StringMap()
    i = cache.DNSM
    i.DungeonStatsA = new StringMap()
    i = cache.DNSM
    i.DungeonStatsB = new StringMap()
    i = cache.DNSM
    i.DungeonStatsC = new StringMap()
elif t == 0:
    for index in range(8):
        i = cache.DNSM.DungeonStatsA
        r = str(CustomLists.DungPassiveStats[index][5])
        i[r] = round(10 * ArbitraryCode5Inputs(str(CustomLists.DungPassiveStats[index][3]), CustomLists.DungPassiveStats[index][1], CustomLists.DungPassiveStats[index][2], save.DungUpg[1][index], 0, 0))
          / 10
elif t == 1:
    i = cache.DNSM
    s = new StringMap()
    i.DungeonStatsB = s
    cache.DNSM.DungeonStatsB.QTYofItemRAR0 = 0
    cache.DNSM.DungeonStatsB.QTYofItemRAR1 = 0
    cache.DNSM.DungeonStatsB.QTYofItemRAR2 = 0
    cache.DNSM.DungeonStatsB.QTYofItemRAR3 = 0
    temp = save.DungItems
    t = keys(temp)
    e = len(t)
    o = 0
    while o < e:
        temp = t[o++]
        i = cache.DNSM.DungeonStatsB
        r = "QTYofItemRAR" + CustomMaps.DungItems[str(temp)][3]
        s = cache.DNSM.DungeonStatsB
        s = 1 + s[("QTYofItemRAR" + CustomMaps.DungItems[str(temp)][3])]
        i[r] = s
        i = cache.DNSM.DungeonStatsB
        r = str(CustomMaps.DungItems[str(temp)][1])
        s = cache.DNSM.DungeonStatsB
        s = s[str(CustomMaps.DungItems[str(temp)][1])]
          + (CustomMaps.DungItems[str(temp)][6]
          + CustomMaps.DungItems[str(temp)][2]
          * save.DungUpg[0][floor(temp)])
            * save.DungItems[str(temp)]
        i[r] = s
        if "allGreyDmg" == CustomMaps.DungItems[str(temp)][1]:
            temp = save.DungItems
            temp = keys(temp)
            i = len(temp)
            r = 0
            while r < i:
                s = temp[r++]
                if "0" != CustomMaps.DungItems[str(s)][3]:
                    cache.DNSM.DungeonStatsB.allGreyDmg = 0
temp = cache.DNSM.DungeonStatsA
t = keys(temp)
e = len(t)
o = 0
while o < e:
    temp = t[o++]
    i = cache.DNSM.DungeonStats
    i[str(temp)] = cache.DNSM.DungeonStatsA[str(temp)]
      + (cache.DNSM.DungeonStatsB[str(temp)] + cache.DNSM.DungeonStatsC[str(temp)])
temp = cache.DNSM.DungeonStatsB
t = keys(temp)
e = len(t)
o = 0
while o < e:
    temp = t[o++]
    i = cache.DNSM.DungeonStats
    i[str(temp)] = cache.DNSM.DungeonStatsA[str(temp)]
      + (cache.DNSM.DungeonStatsB[str(temp)] + cache.DNSM.DungeonStatsC[str(temp)])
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

**Inputs:** `t`

```python
save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = round(save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
  + t)
return save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### DungeonScoreDivide

**Inputs:** `t`

```python
save.PixelHelperActor[9].ActorEvents_498._GenINFO[54] = ceil(save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
  / max(t, 0.01))
return save.PixelHelperActor[9].ActorEvents_498._GenINFO[54]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### DungShop_WepMaxLV

```python
29
```

### Enhance_DRcost

**Inputs:** `t`

```python
DungUpg_entry = save.DungUpg[4][floor(t)]
return if t == 3 then floor((5
  + DungUpg_entry + pow(2.23 * DungUpg_entry, 1.65 + 0.05 * DungUpg_entry))
  * pow(1.5, floor(DungUpg_entry / 5))) else floor(2
  + pow(2.23 * DungUpg_entry, 1.65))
```

**Reads:** `DungUpg`  

### EquipRarityUPchance

**Inputs:** `t`

```python
if t < 4 then 0.35
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100) else if t < 8 then 0.28
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100) else 0.22
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100)
```

**Reads:** `DNSM`  

### mafdistance

**Inputs:** `t`

```python
if t == 0 then 2300 else if t == 1 then 1965 else if t == 3 then 1440 else if t == 2 then 1100 else if t == 4 then 650 else 1
```

### NpcShopCost

**Inputs:** `t`

```python
if t == 0:
    return 20
        * pow(
            1.27 - 0.03
            * DungeonCalc("TraitBonus", 16),
            save.NONdummies[14]
        )
elif t == 1:
    return 30
        * pow(
            1.2 - 0.03
            * DungeonCalc("TraitBonus", 16),
            save.NONdummies[15]
        )
elif t == 2:
    return 40
        * pow(
            1.35 - 0.03
            * DungeonCalc("TraitBonus", 16),
            save.NONdummies[16]
        )
elif t == 3:
    return 15
        * pow(
            1.11 - 0.015
            * DungeonCalc("TraitBonus", 17),
            save.NONdummies[17]
        )
elif t == 4:
    return 15
        * pow(
            1.07 - 0.015
            * DungeonCalc("TraitBonus", 17),
            save.NONdummies[18]
        )
elif t == 5:
    return 20
        * pow(
            1.13 - 0.015
            * DungeonCalc("TraitBonus", 17),
            save.NONdummies[19]
        )
elif t == 6:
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

**Inputs:** `t`

```python
DungUpg_entry = save.DungUpg[1][floor(t)]
return floor(2 + pow(1.5 * DungUpg_entry, 1.04)
  * pow(1.024 + (DungUpg_entry - 60)
  / (DungUpg_entry + 60) * 0.01 * floor((DungUpg_entry + 940) / 1000), DungUpg_entry))
```

**Reads:** `DungUpg`  

### PassiveStatCost2

**Inputs:** `t`

```python
DungUpg_entry = save.DungUpg[5][floor(t)]
return floor(1 + pow(1.7 * DungUpg_entry, 1.05)
  * pow(1.027 + (DungUpg_entry - 30)
  / (DungUpg_entry + 30) * 0.01 * floor((DungUpg_entry + 970) / 1000), DungUpg_entry))
```

**Reads:** `DungUpg`  

### RNGdropID

**Inputs:** `t` (read, then reused as a counter)

```python
cache.DNSM.RNGdropIDdn = randomFloatBetween(0, 100)
cache.DNSM.RNGdropIDdn2 = -1
if t == -1:
    cache.DNSM.RNGdropIDdn2 = 35
elif t == -2:
    cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
elif t == -3:
    cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
elif t == -4:
    cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
    t = 0
    while t < 20 and (t++, save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
        cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
elif cache.DNSM.RNGdropIDdn > 99.7 - (0.1 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.06)
    and t > 3
    and (save.NONdummies[21] == 2 or save.NONdummies[21] == 3):
    cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
elif cache.DNSM.RNGdropIDdn > 99 - (0.3 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.2)
    and t > 2
    and (save.NONdummies[21] == 1 or save.NONdummies[21] == 3):
    cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
elif cache.DNSM.RNGdropIDdn > 93 - (1.8 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 1.2)
    and t > 1:
    cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
    while save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
elif cache.DNSM.RNGdropIDdn > 78 - (3.75 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 2.5)
    and t > 0:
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

**Inputs:** `t`

```python
floor(
    (
        1 + 0.7
        * pow(
            save.DungUpg[0][floor(t)], 1.5 + 0.05
            * save.DungUpg[0][floor(t)]
        )
    )
    * (
        1
        + (CustomMaps.DungItems[str(t)][3] + 1)
        * pow(4, (CustomMaps.DungItems[str(t)][3] + 2.348) / 2.348)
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

**Inputs:** `t`

```python
round(10 * pow(t + 1, 1.5) * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

**Follows on to:** [sellPrice](DungeonStat.md#sellprice)

### Sellprice_Weapon

**Inputs:** `t`

```python
round((10 + 2 * (t + 1)) * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

**Follows on to:** [sellPrice](DungeonStat.md#sellprice)

### TraitBonus

**Inputs:** `t`

```python
if t in save.DungUpg[2] then 1 else 0
```

**Reads:** `DungUpg`  

### TraitLvReq

**Inputs:** `t`

```python
if t < 8 then round(5 * (1 + t)) else 50
```
