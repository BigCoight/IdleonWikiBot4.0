# RoyalG

63 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ActiveKillClear](#activekillclear)
- [ArmoryUpgBonus](#armoryupgbonus)
- [ArmoryUpgCost](#armoryupgcost)
- [ArmoryUpgTotal](#armoryupgtotal)
- [ArmoryUpgUNLOCKED](#armoryupgunlocked)
- [BarExpRate](#barexprate)
- [BarExpRate_Base](#barexprate_base)
- [CanWeDoubleConnect](#canwedoubleconnect)
- [GEDunlocked](#gedunlocked)
- [GuardianRoyalRadius](#guardianroyalradius)
- [HasOutpost](#hasoutpost)
- [isMapPurified](#ismappurified)
- [KingdomEnabled](#kingdomenabled)
- [MapButtonsUnlock](#mapbuttonsunlock)
- [MapOutpostBarUnlocked](#mapoutpostbarunlocked)
- [MapOutpostBarUnlockedTot](#mapoutpostbarunlockedtot)
- [MapWorldsUnlocked](#mapworldsunlocked)
- [MarbleDrop](#marbledrop)
- [OrbletMultiDrop](#orbletmultidrop)
- [OutpostCost](#outpostcost)
- [OutpostEXPformula](#outpostexpformula)
- [OutpostEXPrank](#outpostexprank)
- [OutpostEXPreq](#outpostexpreq)
- [OutpostEXPreqPREV](#outpostexpreqprev)
- [OutpostKillsReq](#outpostkillsreq)
- [OutpostLV_Bonuses](#outpostlv_bonuses)
- [OutpostPTSleft](#outpostptsleft)
- [OutpostPurifyBonus](#outpostpurifybonus)
- [OutpostRange](#outpostrange)
- [OutpostResourceRate](#outpostresourcerate)
- [OutpostROGbon](#outpostrogbon)
- [OutpostTypesAllowed](#outposttypesallowed)
- [OutpostTypesUnlocked](#outposttypesunlocked)
- [OutpostUnitSlots](#outpostunitslots)
- [ParchmentDouble](#parchmentdouble)
- [ParchmentDrop](#parchmentdrop)
- [ParchmentRecycle](#parchmentrecycle)
- [PassiveUnitsz](#passiveunitsz)
- [RatDMG](#ratdmg)
- [RatResp](#ratresp)
- [ResNodeQTYmax](#resnodeqtymax)
- [ResNodes_LVUP](#resnodes_lvup)
- [ResNodes_LVUPbon](#resnodes_lvupbon)
- [RI_chance](#ri_chance)
- [RI_mobs](#ri_mobs)
- [SavageCollection](#savagecollection)
- [SF_bonus](#sf_bonus)
- [SF_costo](#sf_costo)
- [SF_maxLV](#sf_maxlv)
- [SF_unlocked](#sf_unlocked)
- [SF_weOwn](#sf_weown)
- [Statue_CanAfford](#statue_canafford)
- [Statue_Cost](#statue_cost)
- [StatueBon](#statuebon)
- [StatueEXPmulti](#statueexpmulti)
- [StatueUpgOdds](#statueupgodds)
- [TotalStatz](#totalstatz)
- [TotalSupports](#totalsupports)
- [TotalUnitsz](#totalunitsz)
- [UnitSpecEffect](#unitspeceffect)
- [UnitsUnlocked](#unitsunlocked)
- [XtraClearKillz](#xtraclearkillz)
- [Yi_OutpostInfo](#yi_outpostinfo)

---

### ActiveKillClear

```python
if RoyalG("ArmoryUpgBonus", 58, 0) >= 1
    then (1 + RoyalG("ArmoryUpgBonus", 58, 0) / 100)
    * RoyalG("XtraClearKillz", 0, 0) else 0
```

**Uses:** `RoyalG`  

### ArmoryUpgBonus

**Inputs:** `t`

```python
save.RoyalG[2][floor(t)]
    * CustomLists.ArmoryUpg[floor(t)][5]
```

**Reads:** `CustomLists`, `RoyalG`  

### ArmoryUpgCost

**Inputs:** `t`

```python
if save.RoyalG[2][46] < 3
    and CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)] == 46
    or save.RoyalG[2][58] < 1
    and CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)] == 58
    then if CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)] == 46 then 2 else 3 else 25
    * Summoning("AllMasterclassCostRedux", 0, 0) * pow(1.24, t) * (3 + 5 * t)
    * (
        1
        / (
            1
            + (
                max(0, ceil((5 - CustomLists.Research[43 = ArmoryUpgradeOrder].indexOf(str(t)))
                  / 5))
                * JellyOperation("RoG_BonusQTY", 11, 0)
                + max(0, ceil((10 - CustomLists.Research[43 = ArmoryUpgradeOrder].indexOf(str(t)))
                  / 10))
                * JellyOperation("RoG_BonusQTY", 26, 0)
            ) / 100
        )
    )
    * CustomLists.ArmoryUpg[floor(CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)])][1]
    * pow(
        CustomLists.ArmoryUpg[floor(CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)])][2],
        save.RoyalG[2][round(CustomLists.Research[43 = ArmoryUpgradeOrder][floor(t)])]
    )
```

**Uses:** `JellyOperation`, `Summoning`, `indexOf`  
**Reads:** `CustomLists`, `RoyalG`  

**Engine residue:** `index-search`

### ArmoryUpgTotal

```python
if cache.DNSM.rArmoryTotLV is not set:
    cache.DNSM.rArmoryTotLV = 0
    for index in range(len(CustomLists.ArmoryUpg)):
        cache.DNSM.rArmoryTotLV += save.RoyalG[2][index]
return cache.DNSM.rArmoryTotLV
```

**Reads:** `CustomLists`, `DNSM`, `RoyalG`  

### ArmoryUpgUNLOCKED

```python
cache.DNSM.rArmoryDN = 0
for index in range(len(CustomLists.ArmoryUpg)):
    if RoyalG("ArmoryUpgTotal", 0, 0) >= CustomLists.ArmoryUpg[index][6]:
        cache.DNSM.rArmoryDN += 1
return round(min(cache.DNSM.rArmoryDN, len(CustomLists.Research[43 = ArmoryUpgradeOrder])))
```

**Uses:** `RoyalG`  
**Reads:** `CustomLists`, `DNSM`  

### BarExpRate

**Inputs:** `t`, `i`

```python
cache.DNSM.rBarXPdn2 = 1
if len(save.RoyalMaps[floor(i)]) > 3:
    cache.DNSM.rBarXPdn2 += RoyalG("OutpostLV_Bonuses", 2, 0)
        * save.RoyalMaps[floor(i)][2] / 100
    if save.RoyalMaps[floor(i)][12] >= 1:
        cache.DNSM.rBarXPdn2 = 2 * cache.DNSM.rBarXPdn2
return RoyalG("BarExpRate_Base", t, 1)
    * cache.DNSM.rBarXPdn2
    * (1 + 200 * RoyalG("isMapPurified", i, 0) / 100)
    * (
        1
        + RoyalG("OutpostEXPrank", i, 1)
        * RoyalG("ArmoryUpgBonus", 72, 0) / 100
    )
    * (
        1
        + RoyalG("SupportEXP", 0, 0)
        * RoyalG("TotalSupports", i, 0) / 100
    )
    * (1 + JellyOperation("RoG_BonusQTY", 1, 0) / 100)
```

**Uses:** `JellyOperation`, `RoyalG`  
**Reads:** `DNSM`, `RoyalMaps`  

### BarExpRate_Base

**Inputs:** `t`

```python
cache.DNSM.rBarXPdn = 1 + Thingies("OrbletMarketBonus", 6, 0) / 100
if t == 4:
    cache.DNSM.rBarXPdn *= (1 + Spelunk("ShopUpgBonus", 65, 0) / 100)
if RoyalG("ArmoryUpgBonus", 77, 0) >= 1 and t == save.RoyalG[3][7]:
    cache.DNSM.rBarXPdn *= (1 + RoyalG("ArmoryUpgBonus", 77, 0) / 100)
return (1 + RoyalG("UnitSpecEffect", ["1", "3", "5", "6", "7"][floor(t)], 0) / 100)
    * cache.DNSM.rBarXPdn
```

**Uses:** `RoyalG`, `Spelunk`, `Thingies`  
**Reads:** `DNSM`, `RoyalG`  

### CanWeDoubleConnect

```python
1
```

### GEDunlocked

```python
if RoyalG("ArmoryUpgBonus", 57, 0) >= 1 then 1 else 0
```

**Uses:** `RoyalG`  

### GuardianRoyalRadius

```python
180
```

### HasOutpost

**Inputs:** `t` (read, then reused as a counter)

```python
if t != 120
    and t != 216
    and t != 306
    and t != 41
    and t != 39
    and t != 43
    and t != 8
    and t != 9
    and t % 50 != 0:
    t = str(t) in CustomMaps.NonAFKscreens
        or CustomLists.MapDetails[floor(t)][2][0] == 9999
else:
    t = true
return if t then 0 else 1
```

**Reads:** `CustomLists`, `CustomMaps`  

### isMapPurified

**Inputs:** `t`

```python
if len(save.RoyalMaps[floor(t)]) < 2 then 0
    else min(RoyalG("OutpostEXPrank", t, 4), 1)
```

**Uses:** `RoyalG`  
**Reads:** `RoyalMaps`  

### KingdomEnabled

```python
if save.CharacterClass != 16
    or isShiftDown() then 0 else 1
```

**Reads:** `CharacterClass`  

### MapButtonsUnlock

**Inputs:** `t`

```python
if t == 0
    and RoyalG("ArmoryUpgBonus", 30, 0) == 1 or t == 1
    and RoyalG("ArmoryUpgBonus", 31, 0) == 1 or t == 2
    and RoyalG("ArmoryUpgBonus", 32, 0) == 1 then 1 else 0
```

**Uses:** `RoyalG`  

### MapOutpostBarUnlocked

**Inputs:** `t`

```python
if t == 0:
    return if save.RoyalG[2][27] >= 1 then 1 else 0
elif t == 1:
    return if save.RoyalG[2][29] >= 1 then 1 else 0
elif t == 2:
    return if save.RoyalG[2][73] >= 1 then 1 else 0
elif t == 3:
    return if save.RoyalG[2][74] >= 1 then 1 else 0
elif t == 4 and save.RoyalG[2][75] >= 1:
    return 1
else:
    return 0
```

**Reads:** `RoyalG`  

### MapOutpostBarUnlockedTot

```python
cache.DNSM.rArmoryDN = 0
for index in range(10):
    cache.DNSM.rArmoryDN = round(
        cache.DNSM.rArmoryDN
        + RoyalG("MapOutpostBarUnlocked", index, 0)
    )
return cache.DNSM.rArmoryDN
```

**Uses:** `RoyalG`  
**Reads:** `DNSM`  

### MapWorldsUnlocked

```python
round(
    1
    + RoyalG("ArmoryUpgBonus", 2, 0)
    + RoyalG("ArmoryUpgBonus", 3, 0)
    + RoyalG("ArmoryUpgBonus", 4, 0)
    + RoyalG("ArmoryUpgBonus", 5, 0)
    + RoyalG("ArmoryUpgBonus", 6, 0)
    + RoyalG("ArmoryUpgBonus", 7, 0)
    + RoyalG("ArmoryUpgBonus", 8, 0)
)
```

**Uses:** `RoyalG`  

### MarbleDrop

**Inputs:** `t`

```python
1 / (1000 + 300 * pow(t, 2))
    * max(1, getbonus2(1, 232, -1))
    * (
        1
        + (
            RoyalG("ArmoryUpgBonus", 41, 0)
            + SushiStuff("RoG_BonusQTY", 62, 0)
            + ArcadeBonus(71 = +{% Marble Drop Rate)
            + Companions(172 = Imperial Ogre)
            + EtcBonus("107" = % MARBLE DROP)
        ) / 100
    )
    * (1 + 50 * Spelunk("DoWeHaveLoreN1", 9, 0) / 100)
```

**Uses:** `ArcadeBonus`, `Companions`, `EtcBonus`, `RoyalG`, `Spelunk`, `SushiStuff`, `getbonus2`  

### OrbletMultiDrop

```python
Talent(1, 234 = LIL' ORBLETS) + SushiStuff("RoG_BonusQTY", 59, 0)
```

**Uses:** `SushiStuff`, `Talent`  

### OutpostCost

**Inputs:** `i`

```python
if i == 0 then 12 else if i == 1 then 2 else 1
```

### OutpostEXPformula

**Inputs:** `t`, `i`

```python
if i == 4 then 100000 * pow(10, t) else if i == 2 then (50 + 50 * t)
  * pow(1.8, t) else (10 + 5 * t)
  * pow(1.3, t)
```

### OutpostEXPrank

**Inputs:** `t`, `i`

```python
cache.DNSM.rArmoryDN = 0
while save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i):
    cache.DNSM.rArmoryDN = round(cache.DNSM.rArmoryDN + 1)
return cache.DNSM.rArmoryDN
```

**Uses:** `RoyalG`  
**Reads:** `DNSM`, `RoyalMaps`  

**Engine residue:** `uncounted-loop`

### OutpostEXPreq

**Inputs:** `t`, `i`

```python
cache.DNSM.rArmoryDN = 0
while save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i):
    cache.DNSM.rArmoryDN = round(cache.DNSM.rArmoryDN + 1)
return RoyalG(
    "OutpostEXPformula",
    cache.DNSM.rArmoryDN, i
)
```

**Uses:** `RoyalG`  
**Reads:** `DNSM`, `RoyalMaps`  

**Engine residue:** `uncounted-loop`

### OutpostEXPreqPREV

**Inputs:** `t`, `i`

```python
cache.DNSM.rArmoryDN = 0
while save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i):
    cache.DNSM.rArmoryDN = round(cache.DNSM.rArmoryDN + 1)
return if cache.DNSM.rArmoryDN == 0 then 0
    else RoyalG(
        "OutpostEXPformula",
        round(cache.DNSM.rArmoryDN - 1), i
    )
```

**Uses:** `RoyalG`  
**Reads:** `DNSM`, `RoyalMaps`  

**Engine residue:** `uncounted-loop`

### OutpostKillsReq

**Inputs:** `t`

```python
if str(t) in CustomMaps.RG_KillReq
    then CustomMaps.RG_KillReq[str(t)] else 3
    * (25 + 5 * t + CustomLists.MapDetails[floor(t)][0][0]
      * pow(1.3 - 0.01 * floor(t / 50), 0.2 * (t - 50 * floor(t / 50)))
      * pow(4, floor(t / 50)) * (1 + 29 * min(1, floor(t / 50))))
```

**Reads:** `CustomLists`, `CustomMaps`  

### OutpostLV_Bonuses

**Inputs:** `t`, `i`

```python
if t == 0:
    return 1
elif t == 1:
    return if i == 0 then 5 else 250
elif t == 2:
    return 10
else:
    return 1
```

### OutpostPTSleft

**Inputs:** `t`

```python
cache.DNSM.rArmoryPTS = 0
if len(save.RoyalMaps[floor(t)]) > 3:
    cache.DNSM.rArmoryPTS = 2 + JellyOperation("RoG_BonusQTY", "3 15 32 43 48 52 61 61".split(" ")[floor(min(7, round(floor(t / 50))))], 0)
      + (RoyalG("ArmoryUpgBonus", round(9 + floor(t / 50)), 0) + RoyalG("OutpostEXPrank", t, 0))
    if RoyalG("ArmoryUpgBonus", 71, 0) >= 1:
        cache.DNSM.rArmoryPTS += floor(
            RoyalG("OutpostEXPrank", t, 0)
            / (11 - RoyalG("ArmoryUpgBonus", 71, 0))
        )
    if save.RoyalMaps[floor(t)][12] >= 1:
        cache.DNSM.rArmoryPTS += 10
    cache.DNSM.rArmoryPTS = round(
        cache.DNSM.rArmoryPTS
        - save.RoyalMaps[floor(t)][0]
        * RoyalG("OutpostCost", t, 0)
    )
    cache.DNSM.rArmoryPTS = round(
        cache.DNSM.rArmoryPTS
        - save.RoyalMaps[floor(t)][1]
        * RoyalG("OutpostCost", t, 1)
    )
    cache.DNSM.rArmoryPTS = round(
        cache.DNSM.rArmoryPTS
        - save.RoyalMaps[floor(t)][2]
        * RoyalG("OutpostCost", t, 2)
    )
return cache.DNSM.rArmoryPTS
```

**Uses:** `JellyOperation`, `RoyalG`, `split`  
**Reads:** `DNSM`, `RoyalMaps`  

### OutpostPurifyBonus

```python
200 + RoyalG("ArmoryUpgBonus", 1, 0)
```

**Uses:** `RoyalG`  

### OutpostRange

**Inputs:** `t`

```python
floor(min(999, 80 + Thingies("OrbletMarketBonus", 8, 0)
  + (RoyalG("OutpostLV_Bonuses", 1, 1)
  * (save.RoyalMaps[floor(t)][1] / (save.RoyalMaps[floor(t)][1] + 100))
  + (RoyalG("UnitSpecEffect", 2, 0) * RoyalG("TotalUnitsz", t, 2) + RoyalG("OutpostEXPrank", t, 3) * RoyalG("ArmoryUpgBonus", 74, 0)))))
```

**Uses:** `RoyalG`, `Thingies`  
**Reads:** `RoyalMaps`  

### OutpostResourceRate

**Inputs:** `t`

```python
125
    * (1 + Companions(141 = Coralcave Guardian))
    * (
        1
        + (
            Thingies("OrbletMarketBonus", 1, 0)
            + SushiStuff("RoG_BonusQTY", 60, 0)
            + min(50, cache.DNSM.AlchBubbles.W14)
            + ArcadeBonus(70 = +{% Kingdom Resources)
            + RoyalG("ArmoryUpgBonus", 70, 0)
        ) / 100
    )
    * (
        1
        + RoyalG("OutpostPurifyBonus", 0, 0)
        * RoyalG("isMapPurified", t, 0) / 100
    )
    * (
        1
        + RoyalG("SupportCollection", 0, 0)
        * RoyalG("TotalSupports", t, 0) / 100
    )
    * (
        1
        + RoyalG("OutpostLV_Bonuses", 1, 0)
        * save.RoyalMaps[floor(t)][1] / 100
    )
    * (
        1
        + RoyalG("OutpostEXPrank", t, 2)
        * RoyalG("ArmoryUpgBonus", 73, 0) / 100
    )
    * (
        1
        + RoyalG("TotalStatz", 0, 0)
        * RoyalG("ArmoryUpgBonus", 18, 0) / 100
    )
    * (
        1
        + RoyalG("TotalStatz", 1, 0)
        * RoyalG("ArmoryUpgBonus", 50, 0) / 100
    )
    * (
        1
        + RoyalG("TotalStatz", 2, 0)
        * RoyalG("ArmoryUpgBonus", 51, 0) / 100
    )
    * (
        1
        + floor(max(0, save.Lv0[0] - 1000) / 100)
        * RoyalG("ArmoryUpgBonus", 52, 0) / 100
    )
    * (
        1
        + RoyalG("UnitSpecEffect", 0, 0)
        * RoyalG("TotalUnitsz", t, 0) / 100
    )
    * (
        1
        + (
            getbonus2(1, 225, -1)
            + getbonus2(1, 226, -1)
        ) / 100
    )
    * max(1, getbonus2(1, 230, -1))
    * (
        1
        + RoyalG("TotalStatz", 3, 0)
        * RoyalG("ArmoryUpgBonus", 53, 0) / 100
    )
    * (1 + Thingies("ZenithMarketBonus", 10, 0) / 100)
    * min(5, 1 + 10 * max(0, round(save.RoyalMaps[floor(t)][0] - 6)) / 100)
```

**Uses:** `ArcadeBonus`, `Companions`, `RoyalG`, `SushiStuff`, `Thingies`, `getbonus2`  
**Reads:** `DNSM`, `Lv0`, `RoyalMaps`  

### OutpostROGbon

**Inputs:** `t`

```python
if save.RoyalG[3][2] == t:
    RoyalG_value = max(1, RoyalG("TotalStatz", 4, 0) - 6)
        / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6))
    if t == 0:
        return 1 + RoyalG_value * 10
    elif t == 1:
        return 1 + RoyalG_value * 2
    elif t == 2:
        return 1 + RoyalG_value
    elif t == 3:
        return 1 + RoyalG_value * 4
    else:
        return 1
else:
    return 1
```

**Uses:** `RoyalG`  
**Reads:** `RoyalG`  

### OutpostTypesAllowed

**Inputs:** `t`

```python
if t == 1
    then round(RoyalG("ArmoryUpgBonus", 42, 0)) else if t == 2
    then round(RoyalG("ArmoryUpgBonus", 44, 0)) else 999
```

**Uses:** `RoyalG`  

### OutpostTypesUnlocked

```python
round(
    1
    + min(1, RoyalG("ArmoryUpgBonus", 42, 0))
    + min(1, RoyalG("ArmoryUpgBonus", 44, 0))
)
```

**Uses:** `RoyalG`  

### OutpostUnitSlots

**Inputs:** `t`

```python
min(9, min(7, 1 + save.RoyalMaps[floor(t)][0]))
```

**Reads:** `RoyalMaps`  

### ParchmentDouble

```python
RoyalG("ArmoryUpgBonus", 39, 0) / 100
```

**Uses:** `RoyalG`  

### ParchmentDrop

```python
if RoyalG("ArmoryUpgBonus", 37, 0) >= 1 then 0.001
    * (
        1
        + (
            RoyalG("ArmoryUpgBonus", 38, 0)
            + Thingies("OrbletMarketBonus", 9, 0)
            + Companions(172 = Imperial Ogre)
            + JellyOperation("RoG_BonusQTY", 40, 0)
        ) / 100
    ) else 0.001
```

**Uses:** `Companions`, `JellyOperation`, `RoyalG`, `Thingies`  

### ParchmentRecycle

```python
min(0.75, RoyalG("ArmoryUpgBonus", 40, 0) / 100)
```

**Uses:** `RoyalG`  

### PassiveUnitsz

**Inputs:** `t`, `i`

```python
if i == 0:
    return ceil(max(0, RoyalG("OutpostEXPrank", t, 2)) / 4)
      + min(1, save.RoyalMaps[floor(t)][12])
elif i == 1:
    return ceil(max(0, RoyalG("OutpostEXPrank", t, 2) - 1) / 4)
elif i == 2:
    return ceil(max(0, RoyalG("OutpostEXPrank", t, 2) - 2) / 4)
elif i == 3:
    return ceil(max(0, RoyalG("OutpostEXPrank", t, 2) - 3) / 4)
else:
    return 0
```

**Uses:** `RoyalG`  
**Reads:** `RoyalMaps`  

### RatDMG

```python
(10 + RoyalG("ArmoryUpgBonus", 35, 0))
    * (1 + RoyalG("ArmoryUpgBonus", 36, 0) / 100)
```

**Uses:** `RoyalG`  

### RatResp

```python
max(
    5, 60
    / (
        1
        + (
            RoyalG("ArmoryUpgBonus", 33, 0)
            + RoyalG("ArmoryUpgBonus", 34, 0)
        ) / 100
    )
)
```

**Uses:** `RoyalG`  

### ResNodeQTYmax

**Inputs:** `t`

```python
5
    * CustomLists.RoyalResources[floor(t)][2]
    * pow(1.5, save.RoyalG[5][floor(t)]) * pow(5, floor(t / 20))
```

**Reads:** `CustomLists`, `RoyalG`  

### ResNodes_LVUP

```python
if RoyalG("ArmoryUpgBonus", 0, 0) >= 1 then 1 else 0
```

**Uses:** `RoyalG`  

### ResNodes_LVUPbon

```python
25
```

### RI_chance

```python
Talent(1, 229 = REGAL INTERVENTION) / 100
    * (1 + Thingies("OrbletMarketBonus", 5, 0) / 100)
      + JellyOperation("RoG_BonusQTY", 56, 0)
      / 1000
```

**Uses:** `JellyOperation`, `Talent`, `Thingies`  

### RI_mobs

```python
floor(
    Talent(2, 229 = REGAL INTERVENTION)
    + 10 * RoyalG(
        "isMapPurified",
        save.CurrentMap, 0
    )
    + SushiStuff("RoG_BonusQTY", 61, 0)
    + JellyOperation("RoG_BonusQTY", 35, 0)
)
```

**Uses:** `JellyOperation`, `RoyalG`, `SushiStuff`, `Talent`  
**Reads:** `CurrentMap`  

### SavageCollection

```python
5 * (1 + RoyalG("ArmoryUpgBonus", 69, 0) / 100)
```

**Uses:** `RoyalG`  

### SF_bonus

**Inputs:** `t`

```python
2
    * (
        300 * save.RoyalG[22][floor(t)]
        + 100 * floor(save.RoyalG[22][floor(t)] / 2)
        + 200 * floor(save.RoyalG[22][floor(t)] / 3)
    )
```

**Reads:** `RoyalG`  

### SF_costo

**Inputs:** `t`

```python
10 * (t + 1) * pow(5, save.RoyalG[22][floor(t)])
```

**Reads:** `RoyalG`  

### SF_maxLV

```python
round(3 + min(1, MenagerieStuff("UnlockOwned", 17, 0)))
```

**Uses:** `MenagerieStuff`  

### SF_unlocked

```python
if RoyalG("ArmoryUpgBonus", 78, 0) >= 1 then 1 else 0
```

**Uses:** `RoyalG`  

### SF_weOwn

**Inputs:** `t`

```python
save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED[("RGshard"
  + CustomLists.StatueInfo[floor(t)][4])]
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Statue_CanAfford

**Inputs:** `t`

```python
if save.RoyalG[0][floor(t)] == 0:
    return if save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED["RGshard"
      + t] >= RoyalG("Statue_Cost", 0, 0) then 1 else 0
elif save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.RGenh >= RoyalG("Statue_Cost", 0, 0):
    return 1
else:
    return 0
```

**Uses:** `RoyalG`  
**Reads:** `PixelHelperActor`, `RoyalG`  

**Engine residue:** `engine-behavior`

### Statue_Cost

```python
1
```

### StatueBon

**Inputs:** `t`

```python
if save.RoyalG[0][floor(t)] == 0 then 0
    else (1 + RoyalG("ArmoryUpgBonus", 45, 0) / 100)
    * (
        CustomLists.Research[41 = RoyalStatueBaseBonus][floor(t)]
        + CustomLists.Research[42 = RoyalStatueBonusPerLevel][floor(t)]
        * max(0, save.RoyalG[0][floor(t)] - 1)
    )
```

**Uses:** `RoyalG`  
**Reads:** `CustomLists`, `RoyalG`  

### StatueEXPmulti

**Inputs:** `t`

```python
1 + RoyalG("SF_bonus", t, 0) / 100
```

**Uses:** `RoyalG`  

### StatueUpgOdds

**Inputs:** `t`

```python
if save.RoyalG[0][floor(t)] == 0 then 1
  / "25 50 100 250 500 1000 2500 10000".split(" ")[floor(t)] else 1
    / (10 * ceil((25 + 15 * pow(t, 2))
      * max(1, 1 + (save.RoyalG[0][floor(t)] - 1) / 4)
      / 10))
```

**Uses:** `split`  
**Reads:** `RoyalG`  

### TotalStatz

**Inputs:** `t`

```python
s = cache.DNSM
if cache.DNSM.TotKngdSt is not set:
    s = cache.DNSM
    s.TotKngdSt = new StringMap()
s = cache.DNSM.TotKngdSt
if cache.DNSM.TotKngdSt[str(t)] is not set:
    cache.DNSM.TKnS_DN = 0
    if t == 0:
        for index in range(len(save.RoyalG[5])):
            s = cache.DNSM
            s.TKnS_DN = cache.DNSM.TKnS_DN + save.RoyalG[5][index]
    elif t == 1:
        for index2 in range(len(save.RoyalMaps)):
            if len(save.RoyalMaps[index2]) >= 3:
                s = cache.DNSM
                s.TKnS_DN = cache.DNSM.TKnS_DN + (
                    save.RoyalMaps[index2][0]
                    + save.RoyalMaps[index2][1]
                    + save.RoyalMaps[index2][2]
                )
    elif t == 2:
        for index3 in range(len(save.RoyalMaps)):
            if len(save.RoyalMaps[index3]) >= 3
                and RoyalG("OutpostEXPrank", index3, 4) >= 1:
                s = cache.DNSM
                s.TKnS_DN = cache.DNSM.TKnS_DN + 1
    elif t == 3:
        for index4 in range(8):
            s = cache.DNSM
            s.TKnS_DN = cache.DNSM.TKnS_DN + getLOG(save.RoyalG[1][10 * index4])
    elif t == 4:
        for index5 in range(len(save.RoyalMaps)):
            if len(save.RoyalMaps[index5]) >= 3:
                s = cache.DNSM
                s.TKnS_DN = cache.DNSM.TKnS_DN + 1
    s = cache.DNSM.TotKngdSt
    s[str(t)] = cache.DNSM.TKnS_DN
return cache.DNSM.TotKngdSt[str(t)]
```

**Uses:** `RoyalG`, `getLOG`  
**Reads:** `DNSM`, `RoyalG`, `RoyalMaps`  

### TotalSupports

**Inputs:** `t`

```python
s = cache.DNSM
if cache.DNSM.RG_suppo is not set:
    s = cache.DNSM
    o = new StringMap()
    s.RG_suppo = o
    for temp in range(len(save.RoyalMaps)):
        if len(save.RoyalMaps[temp]) >= 3 and save.RoyalMaps[temp][10] == 1:
            s = cache.DNSM.RG_suppo
            r = str(round(save.RoyalMaps[temp][8] - 1000))
            o = cache.DNSM.RG_suppo
            s[r] = o[str(round(save.RoyalMaps[temp][8] - 1000))] + 1
            s = cache.DNSM.RG_suppo
            r = str(round(save.RoyalMaps[temp][9] - 1000))
            o = cache.DNSM.RG_suppo
            temp = str(round(save.RoyalMaps[temp][9] - 1000))
            s[r] = o[temp] + 1
s = cache.DNSM.RG_suppo
return if cache.DNSM.RG_suppo[str(t)] is set
    then cache.DNSM.RG_suppo[str(t)] else 0
```

**Reads:** `DNSM`, `RoyalMaps`  

### TotalUnitsz

**Inputs:** `t`, `i`

```python
s = cache.DNSM
if cache.DNSM.TotUnitzAllMapz is not set:
    s = cache.DNSM
    s.TotUnitzAllMapz = new StringMap()
s = cache.DNSM.TotUnitzAllMapz
if cache.DNSM.TotUnitzAllMapz[str(t)] is not set:
    o = []
    s = cache.DNSM
    cache.DNSM.TUAM_DL = o
    cache.DNSM.TUAM_DL.push(0)
    cache.DNSM.TUAM_DL.push(0)
    cache.DNSM.TUAM_DL.push(0)
    cache.DNSM.TUAM_DL.push(0)
    for index in range(9):
        if round(str(save.RoyalMaps[floor(t)][11]).charAt(index) - 2) >= 0:
            cache.DNSM.TUAM_DL[round(str(save.RoyalMaps[floor(t)][11]).charAt(index)
              - 2)] = round(cache.DNSM.TUAM_DL[round(str(save.RoyalMaps[floor(t)][11]).charAt(index)
              - 2)] + 1)
    cache.DNSM.TUAM_DL[0] = round(cache.DNSM.TUAM_DL[0] + RoyalG("PassiveUnitsz", t, 0))
    cache.DNSM.TUAM_DL[1] = round(cache.DNSM.TUAM_DL[1] + RoyalG("PassiveUnitsz", t, 1))
    cache.DNSM.TUAM_DL[2] = round(cache.DNSM.TUAM_DL[2] + RoyalG("PassiveUnitsz", t, 2))
    cache.DNSM.TUAM_DL[3] = round(cache.DNSM.TUAM_DL[3] + RoyalG("PassiveUnitsz", t, 3))
    s = cache.DNSM.TotUnitzAllMapz
    s[str(t)] = cache.DNSM.TUAM_DL
return cache.DNSM.TotUnitzAllMapz[str(t)][floor(i)]
```

**Uses:** `RoyalG`, `charAt`, `push`  
**Reads:** `DNSM`, `RoyalMaps`  

### UnitSpecEffect

**Inputs:** `t`

```python
if t == 0:
    return 50 + RoyalG("ArmoryUpgBonus", 19, 0)
elif t == 1:
    return RoyalG("ArmoryUpgBonus", 20, 0)
elif t == 2:
    return 25 + RoyalG("ArmoryUpgBonus", 21, 0)
elif t == 3:
    return RoyalG("ArmoryUpgBonus", 22, 0)
elif t == 4:
    return 4000
        * (1 + RoyalG("ArmoryUpgBonus", 23, 0) / 100)
        * RoyalG("XtraClearKillz", 0, 0)
elif t == 5:
    return RoyalG("ArmoryUpgBonus", 24, 0)
elif t == 6:
    return RoyalG("ArmoryUpgBonus", 25, 0)
elif t == 7:
    return RoyalG("ArmoryUpgBonus", 26, 0)
else:
    return 0
```

**Uses:** `RoyalG`  

### UnitsUnlocked

**Inputs:** `t`

```python
if t == 0
    then round(min(4, 1 + (min(1, RoyalG("ArmoryUpgBonus", 27, 0))
      + min(1, RoyalG("ArmoryUpgBonus", 28, 0))
      + min(1, RoyalG("ArmoryUpgBonus", 29, 0))))) else 0
```

**Uses:** `RoyalG`  

### XtraClearKillz

```python
max(1, getbonus2(1, 231, -1))
    * (
        1
        + (
            Thingies("OrbletMarketBonus", 3, 0)
            + Spelunk("BigFishBonuses", 6, 0)
        ) / 100
    )
    * (1 + JellyOperation("RoG_BonusQTY", 2, 0) / 100)
```

**Uses:** `JellyOperation`, `Spelunk`, `Thingies`, `getbonus2`  

### Yi_OutpostInfo

```python
round(68 - 6 * RoyalG("MapOutpostBarUnlockedTot", 0, 0))
```

**Uses:** `RoyalG`  
