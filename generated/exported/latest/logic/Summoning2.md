# Summoning2

12 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BonusAmountcook](#bonusamountcook)
- [BonusMultiCook](#bonusmulticook)
- [ExpRateCook](#expratecook)
- [ExpReqCook](#expreqcook)
- [fillerio](#fillerio)
- [isMasteryUnlocked](#ismasteryunlocked)
- [MeritocBonusz](#meritocbonusz)
- [MeritocBonuszMulti](#meritocbonuszmulti)
- [MeritocCanVote](#meritoccanvote)
- [PtsLeftCook_P](#ptsleftcook_p)
- [PtsLeftCook_Y](#ptsleftcook_y)
- [RankREQcook](#rankreqcook)

---

### BonusAmountcook

**Inputs:** `t`, `i` (read, then reused as a counter)

```python
if i == 99:
    if t == 0:
        return getLOG(save.CookMaster[1][3])
            * Summoning2("BonusAmountcook", t, 0)
    if t == 1:
        if cache.DNSM.CkMst_AcLvT is not set:
            cache.DNSM.CkMst_AcLvT = 0
            for index in range(len(save.GetPlayersUsernames)):
                temp = cache.DNSM.CkMst_AcLvT
                temp += save.PlayerDATABASE[str(save.GetPlayersUsernames[index])].Lv0[10]
                cache.DNSM.CkMst_AcLvT = temp
        return max(0, cache.DNSM.CkMst_AcLvT - 1000)
            * Summoning2("BonusAmountcook", t, 0)
    if t == 2:
        return max(0, save.Meals[0][73] - 75)
            * Summoning2("BonusAmountcook", t, 0)
    if t == 3:
        return Summoning2("BonusAmountcook", t, 0)
            / (25 + Summoning2("BonusAmountcook", t, 0)) * 250
    if t == 4:
        if cache.DNSM.CkMst_RbLvT is not set:
            cache.DNSM.CkMst_RbLvT = 0
            for index2 in range((len(save.Ribbon) - 28)):
                cache.DNSM.CkMst_RbLvT += save.Ribbon[28 + index2]
        return cache.DNSM.CkMst_RbLvT
            * Summoning2("BonusAmountcook", t, 0)
    return (save.CookMaster[1][0] + 1)
        * Summoning2("BonusAmountcook", t, 0)
return CustomLists.RandoListo2[8 = BonusAmountcook][floor(t)]
    * save.CookMaster[2][floor(t)]
```

**Uses:** `Summoning2`, `getLOG`  
**Reads:** `CookMaster`, `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Meals`, `PlayerDATABASE`, `Ribbon`  

### BonusMultiCook

**Inputs:** `t`

```python
1 + 100
    * save.CookMaster[0][floor(t)]
    / (save.CookMaster[0][floor(t)] + 5) / 100
```

**Reads:** `CookMaster`  

### ExpRateCook

```python
2
    * (1 + Summoning2("BonusAmountcook", 0, 99) / 100)
    * (1 + Summoning2("BonusAmountcook", 1, 99) / 100)
    * (1 + Summoning2("BonusAmountcook", 2, 99) / 100)
    * (1 + Summoning2("BonusAmountcook", 4, 99) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 190, 0) / 100)
    * (1 + 40 * GamingStatType("SuperBitType", 68, 0) / 100)
    * (1 + Summoning2("BonusAmountcook", 5, 99) / 100)
    * (1 + 2 * Companions(87 = Rift Spooker))
    * (1 + Holes2("Fountain_BonTOT", 2, 17) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials["7cookmastery"]
            + ArcadeBonus(69 = +{% Cook Mastery EXP)
            + SaltLick(10 = +{% Cooking Mastery EXP gain a feature un…)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `Companions`, `GamingStatType`, `Holes2`, `ResearchStuff`, `SaltLick`, `Summoning2`  
**Reads:** `DNSM`  

### ExpReqCook

```python
100
    * pow(2.5, save.CookMaster[1][0])
    * pow(5, max(0, save.CookMaster[1][0] - 40))
```

**Reads:** `CookMaster`  

### fillerio

```python
0
```

### isMasteryUnlocked

```python
if save.Rift[0] > 58
    or Companions(87 = Rift Spooker) > 0.1 then 1 else 0
```

**Uses:** `Companions`  
**Reads:** `Rift`  

### MeritocBonusz

**Inputs:** `t`

```python
if "GemShop" == getCurrentSceneName()
    or "Tutorial" in getCurrentSceneName()
    or "PlayerSelect" == getCurrentSceneName() then 0
    else if t == save.OptionsListAccount[453]
    then CustomLists.NinjaInfo[41 = MeritocBonusz][round(1 + 3 * t)]
    * Summoning("MeritocBonuszMulti", 0, 0) else 0
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### MeritocBonuszMulti

```python
if save.KillsLeft2Advance[250][0] <= 0
    then (1 + Companions(161 = Poppy) / 100)
    * (
        min(1, max(0.25, 0.25 + Summoning2("MeritocCanVote", 0, 0)))
        + (
            5 * Thingies("ClamWorkBonus", 3, 0)
            + Companions(39 = Pufferblob)
            + Thingies("LegendPTS_bonus", 24, 0)
            + ArcadeBonus(59 = +{% Meritocracy Bonus)
            + 20 * Summoning("EventShopOwned", 23, 0)
            + SushiStuff("RoG_BonusQTY", 51, 0)
        ) / 100
    ) else 0
```

**Uses:** `ArcadeBonus`, `Companions`, `Summoning`, `Summoning2`, `SushiStuff`, `Thingies`  
**Reads:** `KillsLeft2Advance`  

### MeritocCanVote

```python
if save.OptionsListAccount[472] == 1 then 1 else 0
```

**Reads:** `OptionsListAccount`  

### PtsLeftCook_P

```python
cache.DNSM.CookMastDN = 0
for index in range(len(save.CookMaster[2])):
    cache.DNSM.CookMastDN = round(
        cache.DNSM.CookMastDN
        + save.CookMaster[2][index]
    )
return max(
    0,
    round(
        save.CookMaster[1][0]
        + (
            1
            + 5 * Summoning("EventShopOwned", 54, 0)
            + 5 * Companions(87 = Rift Spooker)
        )
        - cache.DNSM.CookMastDN
    )
)
```

**Uses:** `Companions`, `Summoning`  
**Reads:** `CookMaster`, `DNSM`  

### PtsLeftCook_Y

```python
cache.DNSM.CookMastDN = 0
for index in range(len(save.CookMaster[0])):
    cache.DNSM.CookMastDN = round(
        cache.DNSM.CookMastDN
        + save.CookMaster[0][index]
    )
return max(
    0,
    round(
        save.CookMaster[1][0]
        + (
            1
            + 5 * Summoning("EventShopOwned", 54, 0)
            + 5 * Companions(87 = Rift Spooker)
        )
        + ResearchStuff(
            "Grid_Bonus", 190, 1
        ) - cache.DNSM.CookMastDN
    )
)
```

**Uses:** `Companions`, `ResearchStuff`, `Summoning`  
**Reads:** `CookMaster`, `DNSM`  

### RankREQcook

**Inputs:** `t`

```python
"0 1 5 10 25 100 150 250 500".split(" ")[floor(t)]
```

**Uses:** `split`  
