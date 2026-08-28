# AnvilProduceStats

10 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Cap](#cap)
- [Costs1](#costs1)
- [Costs2](#costs2)
- [LvUps](#lvups)
- [ProdExpBonus](#prodexpbonus)
- [ProdSpdBonus](#prodspdbonus)
- [ProdSpdBonusFromAGI](#prodspdbonusfromagi)
- [ProductionSpeed](#productionspeed)
- [QuickDespositALL](#quickdespositall)
- [QuickDespositALLautoALL](#quickdespositallautoall)

---

### Cap

```
round(min(2000000000, MaxCapacity("bCraft") * (2 + 0.1 * save.AnvilPAstats[5])))
```

**Uses:** `MaxCapacity`  
**Reads:** `AnvilPAstats`  

**Follows on to:** [bCraft](MaxCapacity.md#bcraft)

### Costs1

```
round(
    (pow(save.AnvilPAstats[1], 3) + 50)
    * (1 + save.AnvilPAstats[1] / 100)
    * max(0.1, 1 - cache.DNSM.AlchBubbles.AnvilProdCost / 100)
)
```

**Reads:** `AnvilPAstats`, `DNSM`  

### Costs2

```
round(
    (
        pow(save.AnvilPAstats[2] + 1, 1.5)
        + save.AnvilPAstats[2]
    )
    * max(0.1, 1 - cache.DNSM.AlchBubbles.AnvilProdCost / 100)
)
```

**Reads:** `AnvilPAstats`, `DNSM`  

### LvUps

```
1
```

### ProdExpBonus

```
cache.DNSM.AnvilPAxpDN = (1 + 3 * save.AnvilPAstats[3] / 100)
    * SkillStats("SmithingEXPmulti")
return if cache.DNSM.AnvilPAxpDN < 20 then cache.DNSM.AnvilPAxpDN
    else min(
        20
        + (cache.DNSM.AnvilPAxpDN - 20)
        / (cache.DNSM.AnvilPAxpDN - 20 + 70) * 50, 75
    )
```

**Uses:** `SkillStats`  
**Reads:** `AnvilPAstats`, `DNSM`  

### ProdSpdBonus

```
(
    1
    + (
        StampBonus("AnvilPAspd") + 2
        * save.AnvilPAstats[4]
    ) / 100
)
    * (
        1
        + (
            cache.DNSM.BoxRewards.ProdSpd
            + ArbitraryCode("StatueBonusGiven11")
            + Summoning("VaultUpgBonus", 24, 0)
        ) / 100
    )
    * (1 + cache.DNSM.AlchBubbles.AnvilACTIVE / 100)
    * AnvilProduceStats("ProdSpdBonusFromAGI")
```

**Uses:** `AnvilProduceStats`, `ArbitraryCode`, `StampBonus`, `Summoning`  
**Reads:** `AnvilPAstats`, `DNSM`  

**Follows on to:** [ProdSpdBonusFromAGI](#prodspdbonusfromagi)

### ProdSpdBonusFromAGI

```
if (TotalStats("AGI") < 1000):
    t = (pow(TotalStats("AGI") + 1, 0.37) - 1) / 40
else:
    t = (TotalStats("AGI") - 1000)
        / (TotalStats("AGI") + 2500) * 0.5 + 0.297
e.ProdAGIspd = t
cache.DNSM.ProdAGIspd = 2 * cache.DNSM.ProdAGIspd
return 1 + cache.DNSM.ProdAGIspd
```

**Uses:** `TotalStats`  
**Reads:** `DNSM`  

### ProductionSpeed

```
AnvilProduceStats("ProdSpdBonus")
    * (1 + SkillStats("TownProdSpeedPCT") / 100)
```

**Uses:** `AnvilProduceStats`, `SkillStats`  

**Follows on to:** [ProdSpdBonus](#prodspdbonus), [TownProdSpeedPCT](SkillStats.md#townprodspeedpct)

### QuickDespositALL

```
cache.DNSM.AnvilPAqd = 0
for i in range(len(save.AnvilPA)):
    cache.DNSM.AnvilPAqd2 = -1
    cache.DNSM.AnvilPAqd3 = i
    if save.AnvilPA[i][0] > 0:
        for r in range(floor(save.ChestSlotsOwned)): # walks save.ChestOrder[0..floor(save.ChestSlotsOwned)
          - 1]
            if (CustomLists.AnvilProductionInfo[floor(cache.DNSM.AnvilPAqd3)][0] == save.ChestOrder[r]):
                cache.DNSM.AnvilPAqd2 = r
                break
            if (r == round(save.ChestSlotsOwned - 1) and cache.DNSM.AnvilPAqd2 == -1):
                for o in range(floor(save.ChestSlotsOwned)): # walks save.ChestOrder[0..floor(save.ChestSlotsOwned)
                  - 1]
                    if ("Blank" == save.ChestOrder[o]):
                        cache.DNSM.AnvilPAqd2 = o
                        break
        if cache.DNSM.AnvilPAqd2 != -1:
            save.ChestOrder[floor(cache.DNSM.AnvilPAqd2)] = CustomLists.AnvilProductionInfo[i][0]
            save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)] = min(2000000000, save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)]
              + save.AnvilPA[i][0])
            giveEXP(
                2,
                save.AnvilPA[i][0]
                * AnvilProduceStats("ProdExpBonus")
                * CustomLists.AnvilProductionInfo[i][3]
            )
            save.AnvilPA[i][0] = 0
            save.AnvilPA[i][1] = 0
return round(cache.DNSM.AnvilPAqd)
```

**Uses:** `AnvilProduceStats`, `giveEXP`  
**Reads:** `AnvilPA`, `ChestOrder`, `ChestQuantity`, `ChestSlotsOwned`, `CustomLists`, `DNSM`  

**Follows on to:** [ProdExpBonus](#prodexpbonus)

### QuickDespositALLautoALL

```
cache.DNSM.AnvilPAqd = 0
g = 0
for (g < len(u)):
    l = keys(save.PlayerDATABASE)[g++]
    for i in range(len(save.PlayerDATABASE[str(l)].AnvilPA)):
        cache.DNSM.AnvilPAqd2 = -1
        cache.DNSM.AnvilPAqd3 = i
        if save.PlayerDATABASE[str(l)].AnvilPA[i][0] > 0:
            for r in range(floor(save.ChestSlotsOwned)): # walks save.ChestOrder[0..floor(save.ChestSlotsOwned)
              - 1]
                if CustomLists.AnvilProductionInfo[floor(cache.DNSM.AnvilPAqd3)][0] == save.ChestOrder[r]:
                    cache.DNSM.AnvilPAqd2 = r
                    break
                if (r == round(save.ChestSlotsOwned
                  - 1) and cache.DNSM.AnvilPAqd2 == -1):
                    for o in range(floor(save.ChestSlotsOwned)): # walks save.ChestOrder[0..floor(save.ChestSlotsOwned)
                      - 1]
                        if "Blank" == save.ChestOrder[o]:
                            cache.DNSM.AnvilPAqd2 = o
                            break
            if cache.DNSM.AnvilPAqd2 != -1:
                save.ChestOrder[floor(cache.DNSM.AnvilPAqd2)] = CustomLists.AnvilProductionInfo[i][0]
                save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)] = min(2000000000, save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)]
                  + save.PlayerDATABASE[str(l)].AnvilPA[i][0])
                if l == save.UserInfo[0]:
                    giveEXP(
                        2,
                        save.PlayerDATABASE[str(l)].AnvilPA[i][0]
                        * AnvilProduceStats("ProdExpBonus")
                        * CustomLists.AnvilProductionInfo[i][3]
                    )
                else:
                    save.PlayerDATABASE[str(l)].Exp0[2] += save.PlayerDATABASE[str(l)].AnvilPA[i][0]
                        * min(25, 1 + 3 * save.PlayerDATABASE[str(l)].AnvilPAstats[3]
                          / 100)
                        * CustomLists.AnvilProductionInfo[i][3]
                save.PlayerDATABASE[str(l)].AnvilPA[i][0] = 0
                save.PlayerDATABASE[str(l)].AnvilPA[i][1] = 0
return round(cache.DNSM.AnvilPAqd)
```

**Uses:** `AnvilProduceStats`, `giveEXP`  
**Reads:** `ChestOrder`, `ChestQuantity`, `ChestSlotsOwned`, `CustomLists`, `DNSM`, `PlayerDATABASE`, `UserInfo`  

**Follows on to:** [ProdExpBonus](#prodexpbonus)

**Engine residue:** `post-increment`, `uncounted-loop`
