# DungeonCalc

18 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ArcadeCost](#arcadecost)
- [BonusCalcs](#bonuscalcs)
- [DungeonCredit_Bonus](#dungeoncredit_bonus)
- [DungeonCredit_Bonus2](#dungeoncredit_bonus2)
- [DungeonKeychainFrag_Bonus](#dungeonkeychainfrag_bonus)
- [DungShop_WepMaxLV](#dungshop_wepmaxlv)
- [Enhance_DRcost](#enhance_drcost)
- [EquipRarityUPchance](#equiprarityupchance)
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

```
if save.ArcadeUpg[floor(t)] == 100:
    return 5
elif t == 39:
    return round(
        max(0.6, 1 - StampBonus("GoldBallz") / 100)
        * (5 + 3 * save.ArcadeUpg[floor(t)])
    )
elif t == 51 or t == 54 or t == 999:
    return round(
        max(0.6, 1 - StampBonus("GoldBallz") / 100)
        * (
            10
            + 5 * save.ArcadeUpg[floor(t)]
            + pow(save.ArcadeUpg[floor(t)], 1.43)
        )
    )
elif t >= 70:
    return round(
        max(0.6, 1 - StampBonus("GoldBallz") / 100)
        * (
            20
            + 10 * save.ArcadeUpg[floor(t)]
            + pow(save.ArcadeUpg[floor(t)], 1.92)
        )
    )
elif t >= 62:
    return round(
        max(0.6, 1 - StampBonus("GoldBallz") / 100)
        * (
            20
            + 10 * save.ArcadeUpg[floor(t)]
            + pow(save.ArcadeUpg[floor(t)], 1.69)
        )
    )
elif t >= 55 and t != 60 and t != 61:
    return round(
        max(0.6, 1 - StampBonus("GoldBallz") / 100)
        * (
            20
            + 10 * save.ArcadeUpg[floor(t)]
            + pow(save.ArcadeUpg[floor(t)], 1.83)
        )
    )
else:
    return round(
        max(0.6, 1 - StampBonus("GoldBallz") / 100)
        * (
            5
            + 3 * save.ArcadeUpg[floor(t)]
            + pow(save.ArcadeUpg[floor(t)], 1.3)
        )
    )
```

**Uses:** `StampBonus`  
**Reads:** `ArcadeUpg`  

### BonusCalcs

**Inputs:** `t` (read, then reused as a counter)

```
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
    e = len(t = keys(temp))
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
            i = len(temp = keys(temp))
            r = 0
            while r < i:
                s = temp[r++]
                if "0" != CustomMaps.DungItems[str(s)][3]:
                    cache.DNSM.DungeonStatsB.allGreyDmg = 0
temp = cache.DNSM.DungeonStatsA
e = len(t = keys(temp))
o = 0
while o < e:
    temp = t[o++]
    i = cache.DNSM.DungeonStats
    i[str(temp)] = cache.DNSM.DungeonStatsA[str(temp)]
      + (cache.DNSM.DungeonStatsB[str(temp)] + cache.DNSM.DungeonStatsC[str(temp)])
temp = cache.DNSM.DungeonStatsB
e = len(t = keys(temp))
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

```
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

```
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

```
max(
    1,
    save.NONdummies[42]
    * DungeonStat("DungeonPassesUsedAtOnce")
)
```

**Uses:** `DungeonStat`  
**Reads:** `NONdummies`  

**Follows on to:** [DungeonPassesUsedAtOnce](DungeonStat.md#dungeonpassesusedatonce)

### DungShop_WepMaxLV

```
23
```

### Enhance_DRcost

**Inputs:** `t`

```
if t == 3
    then floor(
        (
            5
            + save.DungUpg[4][floor(t)]
            + pow(
                2.23
                * save.DungUpg[4][floor(t)], 1.65 + 0.05
                * save.DungUpg[4][floor(t)]
            )
        )
        * pow(1.5, floor(save.DungUpg[4][floor(t)] / 5))
    )
    else floor(2 + pow(2.23 * save.DungUpg[4][floor(t)], 1.65))
```

**Reads:** `DungUpg`  

### EquipRarityUPchance

**Inputs:** `t`

```
if t < 4 then 0.35
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100) else if t < 8 then 0.28
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100) else 0.22
    * (1 + cache.DNSM.DungeonStats.rareEquips / 100)
```

**Reads:** `DNSM`  

### NpcShopCost

**Inputs:** `t`

```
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

```
floor(
    2
    + pow(1.5 * save.DungUpg[1][floor(t)], 1.04)
    * pow(
        1.024
        + (save.DungUpg[1][floor(t)] - 60)
        / (save.DungUpg[1][floor(t)] + 60) * 0.01
        * floor((save.DungUpg[1][floor(t)] + 940) / 1000),
        save.DungUpg[1][floor(t)]
    )
)
```

**Reads:** `DungUpg`  

### PassiveStatCost2

**Inputs:** `t`

```
floor(
    1
    + pow(1.7 * save.DungUpg[5][floor(t)], 1.05)
    * pow(
        1.027
        + (save.DungUpg[5][floor(t)] - 30)
        / (save.DungUpg[5][floor(t)] + 30) * 0.01
        * floor((save.DungUpg[5][floor(t)] + 970) / 1000),
        save.DungUpg[5][floor(t)]
    )
)
```

**Reads:** `DungUpg`  

### RNGdropID

**Inputs:** `t` (read, then reused as a counter)

```
DungUpg_entry = save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)]
cache.DNSM.RNGdropIDdn = randomFloatBetween(0, 100)
cache.DNSM.RNGdropIDdn2 = -1
if t == -1:
    cache.DNSM.RNGdropIDdn2 = 35
elif t == -2:
    cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
    while DungUpg_entry == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
elif t == -3:
    cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
    while DungUpg_entry == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
elif t == -4:
    cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
    t = 0
    while t < 20 and (t++, DungUpg_entry == -1):
        cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
elif cache.DNSM.RNGdropIDdn > 99.7 - (0.1 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.06)
    and t > 3
    and (save.NONdummies[21] == 2 or save.NONdummies[21] == 3):
    cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
    while DungUpg_entry == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
elif cache.DNSM.RNGdropIDdn > 99 - (0.3 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.2)
    and t > 2
    and (save.NONdummies[21] == 1 or save.NONdummies[21] == 3):
    cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
    while DungUpg_entry == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
elif cache.DNSM.RNGdropIDdn > 93 - (1.8 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 1.2)
    and t > 1:
    cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
    while DungUpg_entry == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
elif cache.DNSM.RNGdropIDdn > 78 - (3.75 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 2.5)
    and t > 0:
    cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
    while DungUpg_entry == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
else:
    cache.DNSM.RNGdropIDdn2 = randomInt(0, 19)
    while DungUpg_entry == -1:
        cache.DNSM.RNGdropIDdn2 = randomInt(0, 19)
return cache.DNSM.RNGdropIDdn2
```

**Uses:** `CardBonus`, `DungeonCalc`  
**Reads:** `DNSM`, `DungUpg`, `NONdummies`  

**Engine residue:** `post-increment`, `uncounted-loop`

### RngUpgCost

**Inputs:** `t`

```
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

```
round(15 * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

### Sellprice_Equipment

**Inputs:** `t`

```
round(10 * pow(t + 1, 1.5) * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

### Sellprice_Weapon

**Inputs:** `t`

```
round((10 + 2 * (t + 1)) * max(1, DungeonStat("sellPrice")))
```

**Uses:** `DungeonStat`  

### TraitBonus

**Inputs:** `t`

```
if t in save.DungUpg[2] then 1 else 0
```

**Reads:** `DungUpg`  

### TraitLvReq

**Inputs:** `t`

```
if t < 8 then round(5 * (1 + t)) else 50
```
