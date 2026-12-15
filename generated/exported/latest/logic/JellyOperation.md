# JellyOperation

40 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BloodcellDaily](#bloodcelldaily)
- [BossAtkCD](#bossatkcd)
- [BossHP](#bosshp)
- [BossTime](#bosstime)
- [CanBuySlots](#canbuyslots)
- [CanLvUpUnits](#canlvupunits)
- [CanWeBuyUpg](#canwebuyupg)
- [CellDMG](#celldmg)
- [CellExpREQ](#cellexpreq)
- [CellLV_tot](#celllv_tot)
- [CellSPD](#cellspd)
- [CritConditionUnlocked](#critconditionunlocked)
- [CurrencyMulti](#currencymulti)
- [DailyTries](#dailytries)
- [DPSmulti](#dpsmulti)
- [DPSunlocked](#dpsunlocked)
- [EXPMulti](#expmulti)
- [FeverBonus](#feverbonus)
- [FEVERunlocked](#feverunlocked)
- [leftright](#leftright)
- [MainAtkCD](#mainatkcd)
- [MainAtkDMG](#mainatkdmg)
- [ObstAdj](#obstadj)
- [OrganelleSPD](#organellespd)
- [RevivesTotal](#revivestotal)
- [RoG_BonusQTY](#rog_bonusqty)
- [RoidMulti](#roidmulti)
- [ROIDunlocked](#roidunlocked)
- [SlotPurchasesLeft](#slotpurchasesleft)
- [SlotUnlocked](#slotunlocked)
- [SteroidTimeTOT](#steroidtimetot)
- [UnitOffset](#unitoffset)
- [UnitsOwned](#unitsowned)
- [UnitSumAtk](#unitsumatk)
- [UnitSumAtkCD](#unitsumatkcd)
- [updown](#updown)
- [UpgCost](#upgcost)
- [UpgLvREQ](#upglvreq)
- [UpgradeQTY](#upgradeqty)
- [VirusesAllowed](#virusesallowed)

---

### BloodcellDaily

```python
save.Research[7][14]
    * (JellyOperation("UpgradeQTY", 38, 0) / 100)
```

**Uses:** `JellyOperation`  
**Reads:** `Research`  

### BossAtkCD

**Inputs:** `t`

```python
max(10, 120 - t / 6 * 20)
```

### BossHP

**Inputs:** `t`

```python
if t < 12 then "100 200 400 1000 2000 4000 6000 10000 15000 30000 50000 100000".split(" ")[floor(t)] else 100000
  * pow(1.65, t - 11) * (1 + 0.9 * floor((t + -11) / 12))
```

**Uses:** `split`  

### BossTime

**Inputs:** `t`

```python
30 + 5 * floor(t / 12)
```

### CanBuySlots

```python
if JellyOperation("UpgradeQTY", 9, 0) == 1 then 1 else 0
```

**Uses:** `JellyOperation`  

### CanLvUpUnits

```python
if JellyOperation("UpgradeQTY", 10, 0) >= 1 then 1 else 0
```

**Uses:** `JellyOperation`  

### CanWeBuyUpg

**Inputs:** `t`

```python
JellyUpgradeOrder_entry = floor(CustomLists.Research[44 = JellyUpgradeOrder][floor(t)])
return if (
    save.Research[17][floor(CustomLists.Research[44 = JellyUpgradeOrder][floor(max(0, round(t - 1)))])] >= 1 or t == 0
)
    and save.Research[7][11] >= JellyOperation("UpgCost", t, 0)
    and (
        save.Research[17][JellyUpgradeOrder_entry] < CustomLists.JellyUPG[JellyUpgradeOrder_entry][1]
        or CustomLists.JellyUPG[JellyUpgradeOrder_entry][1] > 998
    ) then 1 else 0
```

**Uses:** `JellyOperation`  
**Reads:** `CustomLists`, `Research`  

### CellDMG

```python
(
    1
    + (
        JellyOperation("UpgradeQTY", 18, 0)
        + JellyOperation("UpgradeQTY", 19, 0)
        + JellyOperation("UpgradeQTY", 20, 0)
        + GamingStatType("PaletteBonus", 1, 0)
    ) / 100
)
    * (1 + Thingies("LegendPTS_bonus", 41, 0) / 100)
    * (1 + 10 * save.Sailing[3][40] / 100)
    * (1 + JellyOperation("UpgradeQTY", 21, 0) / 100)
    * (1 + JellyOperation("UpgradeQTY", 22, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 185, 0) / 100)
    * (
        1
        + JellyOperation("UpgradeQTY", 32, 0)
        * floor(JellyOperation("CellLV_tot", 0, 0) / 100) / 100
    )
    * (
        1
        + (
            JellyOperation("FeverBonus", 0, 0)
            + JellyOperation("FeverBonus", 1, 0)
            + JellyOperation("FeverBonus", 4, 0)
        ) / 100
    )
```

**Uses:** `GamingStatType`, `JellyOperation`, `ResearchStuff`, `Thingies`  
**Reads:** `Sailing`  

### CellExpREQ

**Inputs:** `t`

```python
20 * pow(1.3, save.Research[16][floor(t)])
```

**Reads:** `Research`  

### CellLV_tot

```python
if cache.DNSM.CellLV_tot is not set:
    cache.DNSM.CellLV_tot = 0
    for index in range(9):
        cache.DNSM.CellLV_tot += save.Research[16][index]
return cache.DNSM.CellLV_tot
```

**Reads:** `DNSM`, `Research`  

### CellSPD

```python
1 + (
    JellyOperation("FeverBonus", 4, 1)
    + JellyOperation("FeverBonus", 5, 0)
) / 100
```

**Uses:** `JellyOperation`  

### CritConditionUnlocked

```python
if JellyOperation("UpgradeQTY", 36, 0) == 1 then 1 else 0
```

**Uses:** `JellyOperation`  

### CurrencyMulti

```python
(
    1
    + (
        JellyOperation("UpgradeQTY", 23, 0)
        + JellyOperation("UpgradeQTY", 24, 0)
        + JellyOperation("UpgradeQTY", 25, 0)
        + JellyOperation("UpgradeQTY", 33, 0) * JellyOperation("CellLV_tot", 0, 0) + 11
    ) / 100
)
    * (1 + ArcadeBonus(72 = }x Jelly Bloodcells) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 187, 0) / 100)
    * (1 + JellyOperation("FeverBonus", 2, 0) / 100)
    * (1 + Thingies("Have_ban_j", 0, 0))
    * (1 + OreMunch("UpgBonus", 4, 3) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 24, 0) / 100)
    * JellyOperation("DPSmulti", 23, 0)
    * (1 + JellyOperation("UpgradeQTY", 26, 0) / 100)
    * (1 + JellyOperation("UpgradeQTY", 27, 0) / 100)
    * (1 + Summoning("EventShopOwned", 56, 0))
    * (1 + AtomCollider("AtomBonuses", 15, 0) / 100)
```

**Uses:** `ArcadeBonus`, `AtomCollider`, `JellyOperation`, `OreMunch`, `ResearchStuff`, `Summoning`, `Thingies`  

### DailyTries

```python
round(2 + ResearchStuff("Grid_Bonus", 186, 1))
```

**Uses:** `ResearchStuff`  

### DPSmulti

```python
1 + (
    min(2, Log2(save.Research[7][12] / 100) / 20)
    + getLOG(save.Research[7][12]) / 50 * 15
    / (getLOG(save.Research[7][12] / 50) + 20)
)
```

**Uses:** `Log2`, `getLOG`  
**Reads:** `Research`  

### DPSunlocked

```python
if JellyOperation("UpgradeQTY", 12, 0) >= 1 then 1 else 0
```

**Uses:** `JellyOperation`  

### EXPMulti

```python
(1 + JellyOperation("FeverBonus", 3, 0) / 100)
    * (
        1
        + (
            JellyOperation("UpgradeQTY", 30, 0)
            + JellyOperation("UpgradeQTY", 31, 0)
            + JellyOperation("UpgradeQTY", 10, 0)
        ) / 100
    )
    * (1 + JellyOperation("UpgradeQTY", 11, 0) / 100)
```

**Uses:** `JellyOperation`  

### FeverBonus

**Inputs:** `t`, `i`

```python
if save.Research[7][13] != t or JellyOperation("FEVERunlocked", 0, 0) != 1:
    return 0
elif t == 0:
    return save.PixelHelperActor[27].ActorEvents_741._GenINFO[240]
elif t == 1:
    return 100
elif t == 2:
    return 300
elif t == 3:
    return 100
elif t == 4:
    return if i == 0 then 50 else 25
elif t == 5:
    return 40
else:
    return 0
```

**Uses:** `JellyOperation`  
**Reads:** `PixelHelperActor`, `Research`  

**Engine residue:** `engine-behavior`

### FEVERunlocked

```python
if JellyOperation("UpgradeQTY", 16, 0) >= 1 then 1 else 0
```

**Uses:** `JellyOperation`  

### leftright

**Inputs:** `t`

```python
if t < 7 then 0 else if t < 11 then 1 else 2
```

### MainAtkCD

**Inputs:** `t`

```python
cache.DNSM.JelBaseCD = 1.5 * "145 60 400 160 750 200 10 20 30".split(" ")[floor(t)]
return cache.DNSM.JelBaseCD
    * (1 / JellyOperation("CellSPD", 0, 0))
    * JellyOperation("UnitSumAtkCD", 0, 0)
```

**Uses:** `JellyOperation`, `split`  
**Reads:** `DNSM`  

### MainAtkDMG

**Inputs:** `t`

```python
cache.DNSM.JelBaseCD = "1 1.2 12 6 20 1 2 4 1".split(" ")[floor(t)]
return 5
    * cache.DNSM.JelBaseCD
    * JellyOperation("CellDMG", 0, 0)
    * JellyOperation("UnitSumAtk", 0, 0)
    * (
        1
        + save.Research[16][floor(t)]
        * (1 + JellyOperation("UpgradeQTY", 17, 0)) / 100
    )
    * (1 + save.PixelHelperActor[27].ActorEvents_741._GenINFO[241] / 100)
    * (1 + len(save.PixelHelperActor[27].ActorEvents_741._GenINFO[235]) / 10)
```

**Uses:** `JellyOperation`, `split`  
**Reads:** `DNSM`, `PixelHelperActor`, `Research`  

**Engine residue:** `engine-behavior`

### ObstAdj

**Inputs:** `t`

```python
if JellyOperation("UpgradeQTY", 13, 0) >= 1
    and t in save.PixelHelperActor[27].ActorEvents_741._GenINFO[243]
    then 1 + JellyOperation("UpgradeQTY", 13, 0) / 100 else 1
```

**Uses:** `JellyOperation`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### OrganelleSPD

**Inputs:** `t`, `i`

```python
if t in save.PixelHelperActor[27].ActorEvents_741._GenINFO[234] or i == 99
    then 1.5 + min(0.25, max(0, SushiStuff("RoG_BonusQTY", 63, 0) / 100)) else 1
```

**Uses:** `SushiStuff`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RevivesTotal

```python
JellyOperation("UpgradeQTY", 35, 0)
```

**Uses:** `JellyOperation`  

### RoG_BonusQTY

**Inputs:** `t`, `i`

```python
if save.Research[7][9] > t or i == 99
    then CustomLists.Research[47 = RoG_BonusQTY][floor(t)] else 0
```

**Reads:** `CustomLists`, `Research`  

### RoidMulti

```python
1 + (50 + JellyOperation("UpgradeQTY", 29, 0)) / 100
```

**Uses:** `JellyOperation`  

### ROIDunlocked

```python
if JellyOperation("UpgradeQTY", 29, 0) >= 1 then 1 else 0
```

**Uses:** `JellyOperation`  

### SlotPurchasesLeft

```python
round(
    JellyOperation("UpgradeQTY", 9, 0)
    + (
        JellyOperation("UpgradeQTY", 8, 0)
        + JellyOperation("RoG_BonusQTY", 44, 0)
        + Thingies("Have_ban_j", 0, 0)
        + min(3, ceil(save.Spelunk[18][41] / 2))
        + 3 * Summoning("EventShopOwned", 57, 0)
    )
    - len(save.Research[18])
)
```

**Uses:** `JellyOperation`, `Summoning`, `Thingies`  
**Reads:** `Research`, `Spelunk`  

### SlotUnlocked

**Inputs:** `t`

```python
i = cache.DNSM
if cache.DNSM.JellySlotz is not set:
    s = []
    cache.DNSM.JellySlotz = s
    for s in range(len(CustomLists.Research[50 = SlotUnlocked])):
        cache.DNSM.JellyDN1 = s
        if s in save.Research[18]:
            for index in range(floor(str(CustomLists.Research[50 = SlotUnlocked][floor(cache.DNSM.JellyDN1)]).split(",")[2])):
                cache.DNSM.JellyDN2 = index
                for index2 in range(floor(str(CustomLists.Research[50 = SlotUnlocked][floor(cache.DNSM.JellyDN1)]).split(",")[1])):
                    cache.DNSM.JellySlotz.push(round(str(CustomLists.Research[50 = SlotUnlocked][floor(cache.DNSM.JellyDN1)]).split(",")[0]
                      + index2 + 18 * cache.DNSM.JellyDN2))
    cache.DNSM.JellySlotz.push(77)
    cache.DNSM.JellySlotz.push(95)
    cache.DNSM.JellySlotz.push(78)
    cache.DNSM.JellySlotz.push(96)
    if save.Research[7][9] > 0:
        cache.DNSM.JellySlotz.push(76)
        cache.DNSM.JellySlotz.push(94)
    if save.Research[7][9] > 1:
        cache.DNSM.JellySlotz.push(75)
        cache.DNSM.JellySlotz.push(93)
return if t in cache.DNSM.JellySlotz then 1 else 0
```

**Uses:** `push`, `split`  
**Reads:** `CustomLists`, `DNSM`, `Research`  

### SteroidTimeTOT

```python
300
```

### UnitOffset

**Inputs:** `t`

```python
if t == 3 then -1 else if t == 7 then -2 else 0
```

### UnitsOwned

```python
round(min(8, JellyOperation("UpgradeQTY", 0, 0)
  + (JellyOperation("UpgradeQTY", 1, 0)
  + (JellyOperation("UpgradeQTY", 2, 0) + (JellyOperation("UpgradeQTY", 3, 0) + (JellyOperation("UpgradeQTY", 4, 0) + (JellyOperation("UpgradeQTY", 5, 0) + (JellyOperation("UpgradeQTY", 6, 0) + JellyOperation("UpgradeQTY", 7, 0)))))))))
```

**Uses:** `JellyOperation`  

### UnitSumAtk

```python
(1 + 200 * save.PixelHelperActor[27].ActorEvents_741._GenINFO[233][7] / 100)
    * (
        1
        + (
            50
            * save.PixelHelperActor[27].ActorEvents_741._GenINFO[233][2] + 10
            * save.PixelHelperActor[27].ActorEvents_741._GenINFO[233][0]
        ) / 100
    )
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### UnitSumAtkCD

```python
1
    / (1 + 50 * save.PixelHelperActor[27].ActorEvents_741._GenINFO[233][6] / 100)
    * (
        1
        / (
            1
            + (
                25
                * save.PixelHelperActor[27].ActorEvents_741._GenINFO[233][3] + 15
                * save.PixelHelperActor[27].ActorEvents_741._GenINFO[233][1]
            ) / 100
        )
    )
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### updown

**Inputs:** `t`

```python
if t < 3 then 0 else if t < 7 then 1 else 2
```

### UpgCost

**Inputs:** `t`

```python
JellyUpgradeOrder_entry = floor(CustomLists.Research[44 = JellyUpgradeOrder][floor(t)])
cache.DNSM.JellzUpgCostDN = 1
if CustomLists.JellyUPG[JellyUpgradeOrder_entry][4] != 0:
    cache.DNSM.JellzUpgCostDN = CustomLists.JellyUPG[JellyUpgradeOrder_entry][4]
return if t == 0 then 0 else max(0.1, cache.DNSM.JellzUpgCostDN)
  * (1 + t / 7) * (6 + 5 * t + pow(max(0, t), 2))
  * pow(1.4 + max(0, t - 3) / 30, max(0, t - 4))
  * pow(1.3, max(0, t - 20))
    * (1 / (1 + JellyOperation("UpgradeQTY", 34, 0) / 100))
    * pow(
        CustomLists.JellyUPG[JellyUpgradeOrder_entry][2],
        save.Research[17][JellyUpgradeOrder_entry]
    )
```

**Uses:** `JellyOperation`  
**Reads:** `CustomLists`, `DNSM`, `Research`  

### UpgLvREQ

**Inputs:** `t`

```python
15 + (2 * t + (floor(t / 15) + -1 * floor(t / 11)))
```

### UpgradeQTY

**Inputs:** `t`

```python
if round(t) in save.Spelunk[53] then 2
    * CustomLists.JellyUPG[floor(t)][3]
    * save.Research[17][floor(t)]
    else CustomLists.JellyUPG[floor(t)][3]
    * save.Research[17][floor(t)]
```

**Reads:** `CustomLists`, `Research`, `Spelunk`  

### VirusesAllowed

```python
round(1 + JellyOperation("UpgradeQTY", 15, 0))
```

**Uses:** `JellyOperation`  
