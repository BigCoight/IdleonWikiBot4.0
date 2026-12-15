# RunCodeOfTypeXforThingY

19 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [atan2convert](#atan2convert)
- [BuyPrice](#buyprice)
- [CardLv](#cardlv)
- [CardsTillNextLV](#cardstillnextlv)
- [ChanceToHarvest](#chancetoharvest)
- [IsRGsuperAllowed](#isrgsuperallowed)
- [JusticeAccept](#justiceaccept)
- [JusticeReject](#justicereject)
- [KillroyRoom](#killroyroom)
- [MaxOverkillTierz](#maxoverkilltierz)
- [ObolRerollCostFrag](#obolrerollcostfrag)
- [ObolRerollCostMoney](#obolrerollcostmoney)
- [OverkillStuffs](#overkillstuffs)
- [RevProwCalc](#revprowcalc)
- [SellPrice](#sellprice)
- [ShopQtyBonus](#shopqtybonus)
- [Stat2num](#stat2num)
- [TalentBannedforAllLV](#talentbannedforalllv)
- [WhatPetComingFromBoxVisual](#whatpetcomingfromboxvisual)

---

### atan2convert

**Inputs:** `t`

```python
if t >= 0 then 360 + -1 * t else -1 * t
```

### BuyPrice

**Inputs:** `t`

```python
4
    * save.ItemDefinitionsGET[t].sellPrice
    * (1 - GetBribeBonus("2" = Mandatory Fire Sale) / 100)
```

**Uses:** `GetBribeBonus`  
**Reads:** `ItemDefinitionsGET`  

### CardLv

**Inputs:** `t`

```python
cache.DNSM.cardLvCalco = 0
if save.Cards[0][t] > 0:
    cache.DNSM.cardLvCalco = 1
for index in range(round(4 + (RiftStuff("5starCards", 0) + Spelunk("6starCards", 0, 0)))):
    if "Boss3B" == t:
        if save.Cards[0][t] > 1.5 * pow(index + 1 + floor(index / 3), 2):
            cache.DNSM.cardLvCalco = index + 2
    elif len(save.PixelHelperActor[6].ActorEvents_312._GenINFO) < 46:
        cache.DNSM.cardLvCalco = 0
    elif save.Cards[0][t] > save.PixelHelperActor[6].ActorEvents_312._GenINFO[45][t][2] * pow(index + 1 + (floor(index / 3) + (16 * floor(index / 4) + 100 * floor(index / 5))), 2):
        cache.DNSM.cardLvCalco = index + 2
return if t in str(save.OptionsListAccount[603]).split(",")
    and cache.DNSM.cardLvCalco < 7 then 7
    else if t in str(save.OptionsListAccount[155]).split(",")
    and cache.DNSM.cardLvCalco < 6 then 6
    else cache.DNSM.cardLvCalco
```

**Uses:** `RiftStuff`, `Spelunk`, `split`  
**Reads:** `Cards`, `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### CardsTillNextLV

**Inputs:** `t`

```python
cache.DNSM.cardLvCalco2 = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45][t][2]
    * pow(RunCodeOfTypeXforThingY("CardLv", t)
      + (floor(RunCodeOfTypeXforThingY("CardLv", t)
      / 4) + (16 * floor(RunCodeOfTypeXforThingY("CardLv", t) / 5)
      + 100 * floor(RunCodeOfTypeXforThingY("CardLv", t) / 6))), 2)
      - save.Cards[0][t]
return if cache.DNSM.cardLvCalco2 < 1000000
    then ceil(cache.DNSM.cardLvCalco2)
    else cache.DNSM.cardLvCalco2
```

**Uses:** `RunCodeOfTypeXforThingY`  
**Reads:** `Cards`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ChanceToHarvest

**Inputs:** `t`

```python
r = save.OtherPlayers
if null != r[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy:
    r = cache.DNSM
    s = save.OtherPlayers
    temp = s[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType
else:
    r = cache.DNSM
    temp = save.AFKtarget
r.Chnc2HarvTxt = temp
if "Mining" == t:
    r = cache.DNSM
    temp = SkillStats("MiningEfficiency")
    s = save.MonsterDefinitionsGET
    temp /= s[str(cache.DNSM.Chnc2HarvTxt)].Defence
    r.Chnc2HarvDN = temp
elif "Choppin" == t:
    r = cache.DNSM
    temp = SkillStats("ChoppinEfficiency")
    s = save.MonsterDefinitionsGET
    temp /= s[str(cache.DNSM.Chnc2HarvTxt)].Defence
    r.Chnc2HarvDN = temp
elif "Catching" == t:
    r = cache.DNSM
    temp = SkillStats("CatchingEfficiency")
    s = save.MonsterDefinitionsGET
    temp /= s[str(cache.DNSM.Chnc2HarvTxt)].Defence
    r.Chnc2HarvDN = temp
elif "Fishing" == t:
    r = cache.DNSM
    temp = SkillStats("FishingEfficiency")
    s = save.MonsterDefinitionsGET
    temp /= s[str(cache.DNSM.Chnc2HarvTxt)].Defence
    r.Chnc2HarvDN = temp
elif "Cooking" == t:
    r = cache.DNSM
    temp = SkillStats("CookingEfficiency")
    s = save.MonsterDefinitionsGET
    temp /= s[str(cache.DNSM.Chnc2HarvTxt)].Defence
    r.Chnc2HarvDN = temp
elif "Laboratory" == t:
    r = cache.DNSM
    temp = SkillStats("LaboratoryEfficiency")
    s = save.MonsterDefinitionsGET
    temp /= s[str(cache.DNSM.Chnc2HarvTxt)].Defence
    r.Chnc2HarvDN = temp
elif "Spelunking" == t:
    r = cache.DNSM
    temp = Spelunk("SpelunkingEfficiency", 0, 0)
    s = save.MonsterDefinitionsGET
    temp /= s[str(cache.DNSM.Chnc2HarvTxt)].Defence
    r.Chnc2HarvDN = temp
else:
    cache.DNSM.Chnc2HarvDN = 0
return if cache.DNSM.Chnc2HarvDN >= 0.25
    then min(
        1.512
        * (cache.DNSM.Chnc2HarvDN - 0.0763)
        / (cache.DNSM.Chnc2HarvDN + 5), 1
    ) else 0
```

**Uses:** `SkillStats`, `Spelunk`  
**Reads:** `AFKtarget`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`, `OtherPlayers`, `UserInfo`  

**Follows on to:** [CatchingEfficiency](SkillStats.md#catchingefficiency), [ChoppinEfficiency](SkillStats.md#choppinefficiency), [FishingEfficiency](SkillStats.md#fishingefficiency), [MiningEfficiency](SkillStats.md#miningefficiency)

### IsRGsuperAllowed

```python
if RoyalG("ArmoryUpgBonus", 56, 0) >= 1 then 1 else 0
```

**Uses:** `RoyalG`  

### JusticeAccept

**Inputs:** `t`

```python
JusticeCases_entry = str(CustomLists.HolesInfo[62 = JusticeCases][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])])
if t in str(JusticeCases_entry.split("|")[2]):
    cache.DNSM.JusticeAcceptzDN = 0
    for s in range(len(str(JusticeCases_entry.split("|")[2]).split("."))):
        if t in str(str(JusticeCases_entry.split("|")[2]).split(".")[s]):
            cache.DNSM.JusticeAcceptzDN = StringTools.replace(str(str(JusticeCases_entry.split("|")[2]).split(".")[s]), t, "")
            if t in str(JusticeCases_entry.split("|")[4]):
                s = cache.DNSM
                s.JusticeAcceptzDN = round(
                    cache.DNSM.JusticeAcceptzDN
                    * ceil((save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] + 1)
                      / 5)
                )
            if "THE_HARBINGER" == str(RunCodeOfType("Justice_EnemyName")) and "c" == t:
                cache.DNSM.JusticeAcceptzDN = round(
                    cache.DNSM.JusticeAcceptzDN
                    * (1 + 0.25 * floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[131]
                      / 13))
                )
    return cache.DNSM.JusticeAcceptzDN
return 0
```

**Uses:** `RunCodeOfType`, `split`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Follows on to:** [Justice_EnemyName](RunCodeOfType.md#justice_enemyname)

**Engine residue:** `engine-behavior`

### JusticeReject

**Inputs:** `t`

```python
JusticeCases_entry = str(CustomLists.HolesInfo[62 = JusticeCases][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])])
if t in str(JusticeCases_entry.split("|")[3]):
    cache.DNSM.JusticeAcceptzDN = 0
    for s in range(len(str(JusticeCases_entry.split("|")[3]).split("."))):
        if t in str(str(JusticeCases_entry.split("|")[3]).split(".")[s]):
            cache.DNSM.JusticeAcceptzDN = StringTools.replace(str(str(JusticeCases_entry.split("|")[3]).split(".")[s]), t, "")
            if t in str(JusticeCases_entry.split("|")[4]):
                s = cache.DNSM
                s.JusticeAcceptzDN = round(
                    cache.DNSM.JusticeAcceptzDN
                    * ceil((save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] + 1)
                      / 5)
                )
    return cache.DNSM.JusticeAcceptzDN
return 0
```

**Uses:** `split`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### KillroyRoom

```python
if save.NONdummies[46] > 0 then 1 else 0
```

**Reads:** `NONdummies`  

### MaxOverkillTierz

```python
round(49 + save.OptionsListAccount[670])
```

**Reads:** `OptionsListAccount`  

### ObolRerollCostFrag

**Inputs:** `t`

```python
ceil(0.8 * save.ItemDefinitionsGET[t].sellPrice)
```

**Reads:** `ItemDefinitionsGET`  

### ObolRerollCostMoney

**Inputs:** `t`

```python
round(2 * pow(50 * pow(save.ItemDefinitionsGET[t].sellPrice, 1.5), 1.5))
```

**Reads:** `ItemDefinitionsGET`  

### OverkillStuffs

**Inputs:** `t` (read, then reused as a counter)

```python
if save.CurrentMap >= 300:
    cache.DNSM.OverkillEXPONENT = 5
else:
    cache.DNSM.OverkillEXPONENT = 2
if t == 0:
    if RunCodeOfTypeXforThingY("OverkillStuffs", "2") == 1:
        return save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal
    else:
        return save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal
            * cache.DNSM.OverkillEXPONENT
            * pow(
                cache.DNSM.OverkillEXPONENT,
                RunCodeOfTypeXforThingY("OverkillStuffs", "2") - 1
            )
if t == 1:
    return save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal
        * cache.DNSM.OverkillEXPONENT
        * pow(
            cache.DNSM.OverkillEXPONENT,
            RunCodeOfTypeXforThingY("OverkillStuffs", "2")
        )
if t == 2:
    cache.DNSM.S2Nz4 = 1
    while if cache.DNSM.S2Nz4 < round(RunCodeOfTypeXforThingY("MaxOverkillTierz", "0")) then (t = DamageDealed("Max"), r = save.MonsterDefinitionsGET, e = save.AFKtarget, t = t >= r[e].MonsterHPTotal * cache.DNSM.OverkillEXPONENT * pow(cache.DNSM.OverkillEXPONENT, cache.DNSM.S2Nz4)) else (t = false), t:
        t = DamageDealed("Max")
        r = save.AFKtarget
        if t >= save.MonsterDefinitionsGET[r].MonsterHPTotal * cache.DNSM.OverkillEXPONENT * pow(cache.DNSM.OverkillEXPONENT, cache.DNSM.S2Nz4 + 9):
            r = cache.DNSM
            r.S2Nz4 = round(cache.DNSM.S2Nz4 + 10)
        else:
            t = cache.DNSM
            t.S2Nz4 = round(cache.DNSM.S2Nz4 + 1)
    return min(
        RunCodeOfTypeXforThingY("MaxOverkillTierz", "0"),
        cache.DNSM.S2Nz4
    )
if t == 3:
    t = DamageDealed("Max")
    if t >= save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal * cache.DNSM.OverkillEXPONENT
        and save.TowerInfo[2] > 0.5:
        t = PlayerAccTot()
        t = t > 1.5
            * save.MonsterDefinitionsGET[save.AFKtarget].Defence
    else:
        t = false
    return if t then 1 else 0
else:
    return 1
```

**Uses:** `DamageDealed`, `PlayerAccTot`, `RunCodeOfTypeXforThingY`  
**Reads:** `AFKtarget`, `CurrentMap`, `DNSM`, `MonsterDefinitionsGET`, `TowerInfo`  

**Follows on to:** [Max](DamageDealed.md#max)

**Engine residue:** `uncounted-loop`

### RevProwCalc

**Inputs:** `t`

```python
cache.DNSM.RevProwCalcDN = 1
r = save.MonsterDefinitionsGET
if "FIGHTING" == r[save.AFKtarget].AFKtype:
    cache.DNSM.RevProwCalcDN = 1
else:
    r = save.MonsterDefinitionsGET
    if "MINING" == r[save.AFKtarget].AFKtype:
        r = cache.DNSM
        r.RevProwCalcDN = 0.25 + ArbitraryCode("MiningProwess")
    else:
        r = save.MonsterDefinitionsGET
        if "CHOPPIN" == r[save.AFKtarget].AFKtype:
            r = cache.DNSM
            r.RevProwCalcDN = 0.25 + ArbitraryCode("ChopProwess")
        else:
            r = save.MonsterDefinitionsGET
            if "FISHING" == r[save.AFKtarget].AFKtype:
                r = cache.DNSM
                r.RevProwCalcDN = 0.25 + ArbitraryCode("FishProwess")
            else:
                r = save.MonsterDefinitionsGET
                if "CATCHING" == r[save.AFKtarget].AFKtype:
                    r = cache.DNSM
                    r.RevProwCalcDN = 0.25 + ArbitraryCode("CatchProwess")
                else:
                    r = save.MonsterDefinitionsGET
                    if "COOKING" == r[save.AFKtarget].AFKtype:
                        r = cache.DNSM
                        r.RevProwCalcDN = 0.25 + ArbitraryCode("CookingProwess")
                    else:
                        r = save.MonsterDefinitionsGET
                        if "LABORATORY" == r[save.AFKtarget].AFKtype:
                            r = cache.DNSM
                            r.RevProwCalcDN = 0.25 + ArbitraryCode("LaboratoryProwess")
                        else:
                            r = save.MonsterDefinitionsGET
                            if "SPELUNKING" == r[save.AFKtarget].AFKtype:
                                r = cache.DNSM
                                r.RevProwCalcDN = 0.25
                                  + ArbitraryCode("SpelunkingProwess")
if "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return CustomMaps.FishPools[save.AFKtarget][3][2]
        * pow(round(t), 1 / cache.DNSM.RevProwCalcDN)
else:
    return save.MonsterDefinitionsGET[save.AFKtarget].Defence / 0.1
        * pow(round(t), 1 / cache.DNSM.RevProwCalcDN)
```

**Uses:** `ArbitraryCode`  
**Reads:** `AFKtarget`, `CustomMaps`, `DNSM`, `MonsterDefinitionsGET`  

**Follows on to:** [CatchProwess](ArbitraryCode.md#catchprowess), [ChopProwess](ArbitraryCode.md#chopprowess), [FishProwess](ArbitraryCode.md#fishprowess), [MiningProwess](ArbitraryCode.md#miningprowess)

### SellPrice

**Inputs:** `t`

```python
r = cache.DNSM.ItemzzSellPricesz
if cache.DNSM.ItemzzSellPricesz[t] is set:
    return cache.DNSM.ItemzzSellPricesz[t]
else:
    r = save.ItemDefinitionsGET
    return if t in save.ItemDefinitionsGET
        then round(
            save.ItemDefinitionsGET[t].sellPrice
            * (
                1
                + (
                    GetBribeBonus("4" = Artificial Demand)
                    + cache.DNSM.AlchVials.ShopSell
                ) / 100
            )
        ) else 1
```

**Uses:** `GetBribeBonus`  
**Reads:** `DNSM`, `ItemDefinitionsGET`  

### ShopQtyBonus

```python
1 + (
    25 * AchieveStatus(306 = Sneaky Stealing)
    + GetBribeBonus("6" = Overstock Regulations)
    + StampBonus("ShopQty")
) / 100
```

**Uses:** `AchieveStatus`, `GetBribeBonus`, `StampBonus`  

### Stat2num

**Inputs:** `t`

```python
temp = t
cache.DNSM.S2Nz3 = temp
if cache.DNSM.S2Nz3 < 1000:
    temp = (pow(cache.DNSM.S2Nz3 + 1, 0.37) - 1) / 40
else:
    temp = (cache.DNSM.S2Nz3 - 1000)
        / (cache.DNSM.S2Nz3 + 2500) * 0.5 + 0.297
cache.DNSM.S2Nz3 = temp
return cache.DNSM.S2Nz3
```

**Reads:** `DNSM`  

### TalentBannedforAllLV

**Inputs:** `t`

```python
if t >= 49 and t <= 59 or t == 149 or t == 374 or t == 539 or t == 505 or t > 614 then 1 else 0
```

### WhatPetComingFromBoxVisual

**Inputs:** `t`

```python
if t == 0
    then (
        r = cache.DNSM, temp = randomFloat(), r.PetViz29 = temp,
        if cache.DNSM.PetViz29 < 0.002
        then randomInt(
            floor(PetSetInfo(999, 0)),
            round(PetSetInfo(999, 2))
        )
        else if cache.DNSM.PetViz29 < 0.01
        then randomInt(
            floor(PetSetInfo(999, 3)),
            round(PetSetInfo(999, 3) + -1)
        )
        else if cache.DNSM.PetViz29 < 0.05
        then randomInt(
            floor(PetSetInfo(999, 4)),
            round(PetSetInfo(999, 4) + -2)
        )
        else if cache.DNSM.PetViz29 < 0.2
        then randomInt(
            floor(PetSetInfo(999, 5)),
            round(PetSetInfo(999, 5) + -2)
        )
        else randomInt(
            floor(PetSetInfo(999, 6)),
            round(PetSetInfo(999, 6) + -2)
        )
    ) else if t == 1
    then (
        r = cache.DNSM, temp = randomFloat(), r.PetViz29 = temp,
        if cache.DNSM.PetViz29 < 0.006
        then randomInt(
            floor(PetSetInfo(999, 0)),
            round(PetSetInfo(999, 2))
        )
        else if cache.DNSM.PetViz29 < 0.02
        then randomInt(
            floor(PetSetInfo(999, 3)),
            round(PetSetInfo(999, 3) + -1)
        )
        else if cache.DNSM.PetViz29 < 0.1
        then randomInt(
            floor(PetSetInfo(999, 4)),
            round(PetSetInfo(999, 4) + -2)
        )
        else if cache.DNSM.PetViz29 < 0.35
        then randomInt(
            floor(PetSetInfo(999, 5)),
            round(PetSetInfo(999, 5) + -2)
        )
        else randomInt(
            floor(PetSetInfo(999, 6)),
            round(PetSetInfo(999, 6) + -2)
        )
    ) else if t == 2
    then (
        r = cache.DNSM, temp = randomFloat(), r.PetViz29 = temp,
        if cache.DNSM.PetViz29 < 0.014
        then randomInt(
            floor(PetSetInfo(999, 0)),
            round(PetSetInfo(999, 2))
        )
        else if cache.DNSM.PetViz29 < 0.039
        then randomInt(
            floor(PetSetInfo(999, 3)),
            round(PetSetInfo(999, 3) + -1)
        )
        else if cache.DNSM.PetViz29 < 0.219
        then randomInt(
            floor(PetSetInfo(999, 4)),
            round(PetSetInfo(999, 4) + -2)
        )
        else if cache.DNSM.PetViz29 < 0.62
        then randomInt(
            floor(PetSetInfo(999, 5)),
            round(PetSetInfo(999, 5) + -2)
        )
        else randomInt(
            floor(PetSetInfo(999, 6)),
            round(PetSetInfo(999, 6) + -2)
        )
    )
    else (
        r = cache.DNSM, temp = randomFloat(), r.PetViz29 = temp,
        if cache.DNSM.PetViz29 < 0.03
        then randomInt(
            floor(PetSetInfo(999, 0)),
            round(PetSetInfo(999, 2))
        )
        else if cache.DNSM.PetViz29 < 0.075
        then randomInt(
            floor(PetSetInfo(999, 3)),
            round(PetSetInfo(999, 3) + -1)
        )
        else if cache.DNSM.PetViz29 < 0.315
        then randomInt(
            floor(PetSetInfo(999, 4)),
            round(PetSetInfo(999, 4) + -2)
        )
        else if cache.DNSM.PetViz29 < 0.88
        then randomInt(
            floor(PetSetInfo(999, 5)),
            round(PetSetInfo(999, 5) + -2)
        )
        else randomInt(
            floor(PetSetInfo(999, 6)),
            round(PetSetInfo(999, 6) + -2)
        )
    )
```

**Uses:** `PetSetInfo`  
**Reads:** `DNSM`  
