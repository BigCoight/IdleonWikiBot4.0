# Dreamstuff

9 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllShimmerBonuses](#allshimmerbonuses)
- [BarFillReq](#barfillreq)
- [CloudBonus](#cloudbonus)
- [CloudsOwned](#cloudsowned)
- [CloudsTask](#cloudstask)
- [CloudX](#cloudx)
- [CloudY](#cloudy)
- [UpgMaxLV](#upgmaxlv)
- [UpgUnlocked](#upgunlocked)

---

### AllShimmerBonuses

```
max(1, min(4, 1 + 100 * Sailing("ArtifactBonus", 31, 0) / 100))
```

**Uses:** `Sailing`  

### BarFillReq

```
cache.DNSM.DreamDN1 = 0
for index in range(14): # walks save.Dream[2..15]
    cache.DNSM.DreamDN1 += save.Dream[round(2 + index)]
return (120 + 40 * cache.DNSM.DreamDN1)
    * pow(1.02, cache.DNSM.DreamDN1)
```

**Reads:** `DNSM`, `Dream`  

### CloudBonus

**Inputs:** `t`

```
if save.WeeklyBoss["d_" + t] == -1 then 1 else 0
```

**Reads:** `WeeklyBoss`  

### CloudsOwned

```
round(min(5, save.Dream[2]))
```

**Reads:** `Dream`  

### CloudsTask

**Inputs:** `t`

```
i = cache.DNSM
n = []
i.DreamDL = n
for n in range(len(CustomLists.DreamChallenge)):
    if save.WeeklyBoss["d_" + n] != -1:
        cache.DNSM.DreamDL.push(n)
return if t < len(cache.DNSM.DreamDL)
    and (
        cache.DNSM.DreamDL[floor(t)] < 36
        or ResearchStuff("Grid_Bonus", 86, 1) >= 1
    )
    then round(cache.DNSM.DreamDL[floor(t)]) else -1
```

**Uses:** `ResearchStuff`, `push`  
**Reads:** `CustomLists`, `DNSM`, `WeeklyBoss`  

### CloudX

**Inputs:** `t`

```
152 * t + 13 * floor(t / 2) + 43
```

### CloudY

**Inputs:** `t`

```
14 + 105 * (t - 2 * floor(t / 2))
```

### UpgMaxLV

**Inputs:** `t`

```
if t == 3:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + 3 * Dreamstuff("CloudBonus", 6)
        + 4 * Dreamstuff("CloudBonus", 15)
    )
elif t == 4:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 10 * GamingStatType("SuperBitType", 35, 0)
        + 5 * Dreamstuff("CloudBonus", 12)
        + 10 * Dreamstuff("CloudBonus", 18)
        + 10 * Dreamstuff("CloudBonus", 34)
        + 10 * Dreamstuff("CloudBonus", 39)
    )
elif t == 5:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 10 * GamingStatType("SuperBitType", 35, 0)
        + 6 * Dreamstuff("CloudBonus", 32)
    )
elif t == 8:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 10 * GamingStatType("SuperBitType", 35, 0)
        + 5 * Dreamstuff("CloudBonus", 21)
        + 10 * Dreamstuff("CloudBonus", 26)
    )
elif t == 9:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 10 * GamingStatType("SuperBitType", 35, 0)
        + 4 * Dreamstuff("CloudBonus", 25)
    )
elif t == 10:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 10 * GamingStatType("SuperBitType", 35, 0)
        + 4 * Dreamstuff("CloudBonus", 30)
    )
elif t == 11:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 10 * GamingStatType("SuperBitType", 35, 0)
        + 15 * Dreamstuff("CloudBonus", 35)
    )
elif t == 7:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 10 * GamingStatType("SuperBitType", 35, 0)
    )
elif t == 12:
    return round(
        CustomLists.DreamUpg[floor(t)][2]
        + Summoning("WinBonus", 24, 0)
        + 5 * Dreamstuff("CloudBonus", 37)
        + 5 * Dreamstuff("CloudBonus", 42)
        + 5 * Dreamstuff("CloudBonus", 43)
        + 5 * Dreamstuff("CloudBonus", 47)
        + 5 * Dreamstuff("CloudBonus", 50)
        + 5 * Dreamstuff("CloudBonus", 55)
        + 6 * Dreamstuff("CloudBonus", 58)
        + 6 * Dreamstuff("CloudBonus", 61)
        + 7 * Dreamstuff("CloudBonus", 64)
        + 8 * Dreamstuff("CloudBonus", 75)
    )
else:
    return round(CustomLists.DreamUpg[floor(t)][2])
```

**Uses:** `Dreamstuff`, `GamingStatType`, `Summoning`  
**Reads:** `CustomLists`  

### UpgUnlocked

```
round(
    1
    + Dreamstuff("CloudBonus", 0)
    + Dreamstuff("CloudBonus", 2)
    + Dreamstuff("CloudBonus", 5)
    + Dreamstuff("CloudBonus", 7)
    + Dreamstuff("CloudBonus", 10)
    + Dreamstuff("CloudBonus", 13)
    + Dreamstuff("CloudBonus", 17)
    + Dreamstuff("CloudBonus", 20)
    + Dreamstuff("CloudBonus", 23)
    + Dreamstuff("CloudBonus", 28)
    + Dreamstuff("CloudBonus", 31)
    + Dreamstuff("CloudBonus", 36)
)
```

**Uses:** `Dreamstuff`  
