# SushiStuff

36 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BonusCookTierPCT](#bonuscooktierpct)
- [CanWeBuyUpg](#canwebuyupg)
- [CurrencyGain](#currencygain)
- [CurrencyMulti](#currencymulti)
- [CurrencyperHR](#currencyperhr)
- [CurrencyPerSlot](#currencyperslot)
- [CurrencyPerTier](#currencypertier)
- [FireplaceEffect](#fireplaceeffect)
- [FireplaceSparkMulti](#fireplacesparkmulti)
- [FireTypesUnlocked](#firetypesunlocked)
- [FreeShaker](#freeshaker)
- [FuelCap](#fuelcap)
- [FuelCost](#fuelcost)
- [FuelGen](#fuelgen)
- [isButtonUnlocked](#isbuttonunlocked)
- [KnowledgeBonusSpecific](#knowledgebonusspecific)
- [KnowledgeBonusTOT](#knowledgebonustot)
- [KnowledgeLVunlocked](#knowledgelvunlocked)
- [KnowledgeXP_base](#knowledgexp_base)
- [KnowledgeXP_multi](#knowledgexp_multi)
- [KnowledgeXP_req](#knowledgexp_req)
- [MaxCookTier](#maxcooktier)
- [MaxTier](#maxtier)
- [MoneyHRdispUnlocked](#moneyhrdispunlocked)
- [NewSushiInstaMoney](#newsushiinstamoney)
- [OrangeFireSum](#orangefiresum)
- [OvertunedMulti](#overtunedmulti)
- [PerfectOdds](#perfectodds)
- [SaffronHRS](#saffronhrs)
- [SlotEffect](#sloteffect)
- [SlotsOwned](#slotsowned)
- [UniqueSushi](#uniquesushi)
- [UpgCost](#upgcost)
- [UpgLvREQ](#upglvreq)
- [UpgradeQTY](#upgradeqty)
- [ViewTiersUnlocked](#viewtiersunlocked)

---

### BonusCookTierPCT

```
SushiStuff("UpgradeQTY", 7, 0) + SushiStuff("KnowledgeBonusTOT", 2, 0)
```

**Uses:** `SushiStuff`  

### CanWeBuyUpg

**Inputs:** `t`

```
if (
    save.Sushi[2][floor(CustomLists.Research[32 = UpgCost][floor(max(0, round(t - 1)))])] >= 1 or t == 0
)
    and save.Sushi[4][3] >= SushiStuff("UpgCost", t, 0)
    and (
        save.Sushi[2][floor(CustomLists.Research[32 = UpgCost][floor(t)])] < CustomLists.SushiUPG[floor(CustomLists.Research[32 = UpgCost][floor(t)])][1]
        or CustomLists.SushiUPG[floor(CustomLists.Research[32 = UpgCost][floor(t)])][1] > 998
    ) then 1 else 0
```

**Uses:** `SushiStuff`  
**Reads:** `CustomLists`, `Sushi`  

### CurrencyGain

```
SushiStuff("CurrencyperHR", 0, 0)
```

**Uses:** `SushiStuff`  

### CurrencyMulti

```
(1 + ArcadeBonus(67 = +{% Sushi Bucks) / 100)
    * (1 + 100 * Summoning("EventShopOwned", 45, 0) / 100)
    * pow(1.1, SushiStuff("UniqueSushi", 0, 0))
    * (1 + min(1, save.BundlesReceived.bon_v))
    * (
        1
        + (
            SushiStuff("UpgradeQTY", 30, 0)
            + SushiStuff("UpgradeQTY", 31, 0)
            + SushiStuff("UpgradeQTY", 32, 0)
            + SushiStuff("UpgradeQTY", 33, 0)
            + SushiStuff("UpgradeQTY", 34, 0)
            + 100 * GamingStatType("SuperBitType", 67, 0)
        ) / 100
    )
    * (1 + SushiStuff("KnowledgeBonusTOT", 0, 0) / 100)
    * (1 + Minehead("Button_Bonuses", 2, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 189, 0) / 100)
    * (1 + SushiStuff("UpgradeQTY", 40, 0) / 100)
    * max(1, min(1.25, 1 + Minehead("BonusQTY", 11, 0) / 100))
    * (
        1
        + (
            SushiStuff("UpgradeQTY", 41, 0)
            + SushiStuff("UpgradeQTY", 43, 0)
        ) / 100
    )
    * (1 + SushiStuff("OvertunedMulti", 0, 0) / 100)
    * (1 + AtomCollider("AtomBonuses", 14, 0) / 100)
    * (1 + 100 * save.Sailing[3][39] / 100)
```

**Uses:** `ArcadeBonus`, `AtomCollider`, `GamingStatType`, `Minehead`, `ResearchStuff`, `Summoning`, `SushiStuff`  
**Reads:** `BundlesReceived`, `Sailing`  

### CurrencyperHR

**Inputs:** `t`

```
if cache.DNSM.TotBuckzGen is not set or t == -1:
    cache.DNSM.TotBuckzGen = 0
    for index in range(120):
        if save.Sushi[0][index] >= 0:
            cache.DNSM.TotBuckzGen += SushiStuff("CurrencyPerSlot", index, 0)
return cache.DNSM.TotBuckzGen
```

**Uses:** `SushiStuff`  
**Reads:** `DNSM`, `Sushi`  

### CurrencyPerSlot

**Inputs:** `t`

```
cache.DNSM.Sushi7zDN = 1
if save.Sushi[1][floor(t)] == 1:
    cache.DNSM.Sushi7zDN *= (1 + SushiStuff("SlotEffect", 1, 0) / 100)
if save.Sushi[3][floor(t % 15)] == 1:
    cache.DNSM.Sushi7zDN *= (1 + SushiStuff("FireplaceEffect", 1, 0) / 100)
return cache.DNSM.Sushi7zDN
    * SushiStuff("CurrencyMulti", 0, 0)
    * SushiStuff(
        "CurrencyPerTier",
        save.Sushi[0][floor(t)], 0
    )
```

**Uses:** `SushiStuff`  
**Reads:** `DNSM`, `Sushi`  

### CurrencyPerTier

**Inputs:** `t`

```
if t < 10 then "1 3 8 20 50 115 250 560 1220 2650 2650".split(" ")[floor(t)] else if t < 16 then pow(2.46
  - t / 100, t) + (5 * t + pow(t, 2)) else pow(2.31, t)
```

**Uses:** `split`  

### FireplaceEffect

**Inputs:** `t`

```
if t == 0:
    return SushiStuff("FireplaceEffect", 99, 0)
elif t == 1:
    return 150 * SushiStuff("FireplaceEffect", 99, 0)
elif t == 2:
    return 20 * SushiStuff("FireplaceEffect", 99, 0)
elif t == 3:
    return 100 * SushiStuff("FireplaceEffect", 99, 0)
elif t == 99:
    return (1 + SushiStuff("KnowledgeBonusTOT", 9, 0) / 100)
        * (1 + SushiStuff("FireplaceSparkMulti", 0, 0) / 100)
else:
    return 0
```

**Uses:** `SushiStuff`  

### FireplaceSparkMulti

```
0.2
    * Log2(save.Sushi[4][2]) + getLOG(save.Sushi[4][2])
```

**Uses:** `Log2`, `getLOG`  
**Reads:** `Sushi`  

### FireTypesUnlocked

```
round(
    min(1, SushiStuff("UpgradeQTY", 24, 0))
    + min(1, SushiStuff("UpgradeQTY", 25, 0))
    + min(1, SushiStuff("UpgradeQTY", 26, 0))
    + min(1, SushiStuff("UpgradeQTY", 27, 0))
)
```

**Uses:** `SushiStuff`  

### FreeShaker

```
min(
    0.6,
    (
        SushiStuff("UpgradeQTY", 21, 0)
        + SushiStuff("KnowledgeBonusTOT", 5, 0)
        + ResearchStuff("Grid_Bonus", 188, 0)
    ) / 100
)
```

**Uses:** `ResearchStuff`, `SushiStuff`  

### FuelCap

```
(200 + SushiStuff("KnowledgeBonusTOT", 3, 0))
    * (1 + min(1, save.BundlesReceived.bon_v))
    * (
        1
        + (
            SushiStuff("UpgradeQTY", 1, 0)
            + SushiStuff("UpgradeQTY", 2, 0)
            + SushiStuff("UpgradeQTY", 3, 0)
            + SushiStuff("UpgradeQTY", 4, 0)
            + SushiStuff("UpgradeQTY", 5, 0)
        ) / 100
    )
    * (1 + save.Sushi[2][2] / 100)
    * (1 + save.Sushi[2][3] / 100)
    * (1 + save.Sushi[2][4] / 100)
    * (1 + save.Sushi[2][5] / 100)
```

**Uses:** `SushiStuff`  
**Reads:** `BundlesReceived`, `Sushi`  

### FuelCost

**Inputs:** `t`

```
if t == 5 then 176 else 10 * pow(1.83, t) - pow(t, 2)
```

### FuelGen

```
50
    * (1 + min(1, save.BundlesReceived.bon_v))
    * (
        1
        + (
            SushiStuff("UpgradeQTY", 8, 0)
            + SushiStuff("UpgradeQTY", 9, 0)
            + SushiStuff("UpgradeQTY", 10, 0)
            + SushiStuff("UpgradeQTY", 11, 0)
            + SushiStuff("UpgradeQTY", 12, 0)
        ) / 100
    )
    * (1 + cache.DNSM.OrngSushSumz / 100)
    * (1 + SushiStuff("KnowledgeBonusTOT", 4, 0) / 100)
    * (1 + SushiStuff("KnowledgeBonusSpecific", 27, 0) / 100)
    * (1 + SushiStuff("KnowledgeBonusSpecific", 36, 0) / 100)
    * (1 + SushiStuff("KnowledgeBonusSpecific", 45, 0) / 100)
    * (1 + save.Sushi[2][9] / 100)
    * (1 + save.Sushi[2][10] / 100)
    * (1 + save.Sushi[2][11] / 100)
    * (1 + save.Sushi[2][12] / 100)
```

**Uses:** `SushiStuff`  
**Reads:** `BundlesReceived`, `DNSM`, `Sushi`  

### isButtonUnlocked

**Inputs:** `t`

```
if t == 0:
    return if SushiStuff("UpgradeQTY", 42, 0) > 0 then 1 else 0
elif t == 1:
    return if SushiStuff("UpgradeQTY", 17, 0) > 0 then 1 else 0
elif t == 2:
    return if SushiStuff("UpgradeQTY", 18, 0) > 0 then 1 else 0
elif SushiStuff("UpgradeQTY", 19, 0) > 0:
    return 1
else:
    return 0
```

**Uses:** `SushiStuff`  

### KnowledgeBonusSpecific

**Inputs:** `t`

```
max(
    0,
    CustomLists.Research[35 = KnowledgeBonusSpecific][floor(CustomLists.Research[33][floor(t)])]
    * save.Sushi[7][floor(t)]
    * min(2, 1 + save.Sushi[5][floor(t)]) * (1 + t / 30)
)
```

**Reads:** `CustomLists`, `Sushi`  

### KnowledgeBonusTOT

**Inputs:** `t`, `i` (read, then reused as a counter)

```
e = cache.DNSM
if cache.DNSM.KNWLG_sushtot is not set or i == -1:
    n = []
    cache.DNSM.KNWLG_sushtot = n
    i = 0
    while i < len(CustomLists.Research[34]):
        i += 1
        cache.DNSM.KNWLG_sushtot.push(0)
    for n in range(round(SushiStuff("MaxTier", 0, 0) + 1)):
        cache.DNSM.KNWLG_sushtot[floor(CustomLists.Research[33][n])] += SushiStuff("KnowledgeBonusSpecific", n, 0)
return cache.DNSM.KNWLG_sushtot[floor(t)]
```

**Uses:** `SushiStuff`, `push`  
**Reads:** `CustomLists`, `DNSM`  

**Engine residue:** `uncounted-loop`

### KnowledgeLVunlocked

```
if SushiStuff("UpgradeQTY", 13, 0) > 0 then 1 else 0
```

**Uses:** `SushiStuff`  

### KnowledgeXP_base

```
1 + SushiStuff("UpgradeQTY", 37, 0) / 10
```

**Uses:** `SushiStuff`  

### KnowledgeXP_multi

**Inputs:** `t`

```
cache.DNSM.Sushi7zDN = 0
if save.Sushi[3][floor(t % 15)] == 3:
    cache.DNSM.Sushi7zDN = SushiStuff("FireplaceEffect", 3, 0)
return (1 + SushiStuff("UpgradeQTY", 38, 0) / 100)
    * (1 + cache.DNSM.Sushi7zDN / 100)
    * (1 + SushiStuff("KnowledgeBonusTOT", 1, 0) / 100)
```

**Uses:** `SushiStuff`  
**Reads:** `DNSM`, `Sushi`  

### KnowledgeXP_req

**Inputs:** `t`

```
(3 + (t + pow(t, 1.5))) * pow(1.5, max(0, t - 2))
```

### MaxCookTier

```
round(SushiStuff("UpgradeQTY", 6, 0))
```

**Uses:** `SushiStuff`  

### MaxTier

```
62
```

### MoneyHRdispUnlocked

```
if SushiStuff("UpgradeQTY", 41, 0) > 0 then 1 else 0
```

**Uses:** `SushiStuff`  

### NewSushiInstaMoney

```
round(SushiStuff("UpgradeQTY", 22, 0) / 60)
```

**Uses:** `SushiStuff`  

### OrangeFireSum

**Inputs:** `t`

```
if cache.DNSM.OrngSushSumz is not set or t == -1:
    cache.DNSM.OrngSushSumz = 0
    for index in range(120):
        if save.Sushi[0][index] >= 0 and save.Sushi[3][index % 15] == 0:
            cache.DNSM.OrngSushSumz += (save.Sushi[0][index] + 1)
                * SushiStuff("FireplaceEffect", 0, 0)
return cache.DNSM.OrngSushSumz
```

**Uses:** `SushiStuff`  
**Reads:** `DNSM`, `Sushi`  

### OvertunedMulti

```
5
    * Log2(save.Sushi[4][1] / 1000000) + 10
    * getLOG(save.Sushi[4][1] / 1000000)
```

**Uses:** `Log2`, `getLOG`  
**Reads:** `Sushi`  

### PerfectOdds

**Inputs:** `t`

```
0.6 * pow(0.81, t) / (1 + t / 8) * (1 + SushiStuff("KnowledgeBonusTOT", 10, 0) / 100)
```

**Uses:** `SushiStuff`  

### SaffronHRS

```
round(1 + SushiStuff("UpgradeQTY", 22, 0))
```

**Uses:** `SushiStuff`  

### SlotEffect

**Inputs:** `t`

```
if t == 1:
    return 50 * SushiStuff("SlotEffect", 99, 0)
elif t == 2:
    return 0.2 * SushiStuff("SlotEffect", 99, 0)
elif t == 3:
    return SushiStuff("SlotEffect", 99, 0)
elif t == 99:
    return 1 + SushiStuff("KnowledgeBonusTOT", 8, 0) / 100
else:
    return 0
```

**Uses:** `SushiStuff`  

### SlotsOwned

**Inputs:** `t`, `i`

```
if i == 99
    then min(
        120, SushiStuff("SlotsOwned", 0, 0)
        + SushiStuff("SlotsOwned", 1, 0)
        + SushiStuff("SlotsOwned", 2, 0)
        + SushiStuff("SlotsOwned", 3, 0)
    ) else if t == 0 then 10 else 0
```

**Uses:** `SushiStuff`  

### UniqueSushi

**Inputs:** `t`

```
e = cache.DNSM
if cache.DNSM.UNQ_sushi is not set or t == -1:
    cache.DNSM.UNQ_sushi = 0
    for index in range(round(SushiStuff("MaxTier", 0, 0) + 1)):
        if save.Sushi[5][index] < 0:
            break
        cache.DNSM.UNQ_sushi = index + 1
return round(cache.DNSM.UNQ_sushi)
```

**Uses:** `SushiStuff`  
**Reads:** `DNSM`, `Sushi`  

### UpgCost

**Inputs:** `t`

```
cache.DNSM.Sushi7zUpgCostDN = 1
if CustomLists.SushiUPG[floor(CustomLists.Research[32 = UpgCost][floor(t)])][4] != 0:
    cache.DNSM.Sushi7zUpgCostDN = CustomLists.SushiUPG[floor(CustomLists.Research[32 = UpgCost][floor(t)])][4]
return max(0.1, cache.DNSM.Sushi7zUpgCostDN)
  * (5 + t + pow(max(0, t - 1), 2))
  * pow(1.5 + max(0, t - 3) / 16, max(0, t - 4))
  * pow(1.3, max(0, t - 20))
    * (1 / (1 + SushiStuff("UpgradeQTY", 36, 0) / 100))
    * max(
        0.1, 1
        - max(
            SushiStuff("RoG_BonusQTY", 26, 0),
            SushiStuff("RoG_BonusQTY", 44, 0)
        ) / 100
    )
    * (1 / (1 + SushiStuff("KnowledgeBonusTOT", 6, 0) / 100))
    * pow(
        CustomLists.SushiUPG[floor(CustomLists.Research[32 = UpgCost][floor(t)])][2],
        save.Sushi[2][floor(CustomLists.Research[32 = UpgCost][floor(t)])]
    )
```

**Uses:** `SushiStuff`  
**Reads:** `CustomLists`, `DNSM`, `Sushi`  

### UpgLvREQ

**Inputs:** `t`

```
floor(1 + (min(2, t) + min(4, t)
  + (3 * t - max(0, t - 4) - max(0, t - 8) + (floor(t / 6) + floor(t / 17)))))
```

### UpgradeQTY

**Inputs:** `t`

```
CustomLists.SushiUPG[floor(t)][3]
    * save.Sushi[2][floor(t)]
```

**Reads:** `CustomLists`, `Sushi`  

### ViewTiersUnlocked

```
if SushiStuff("UpgradeQTY", 43, 0) > 0 then 1 else 0
```

**Uses:** `SushiStuff`  
