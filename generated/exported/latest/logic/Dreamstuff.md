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

```python
max(1, min(4, 1 + 100 * Sailing("ArtifactBonus", 31, 0) / 100))
```

**Uses:** `Sailing`  

### BarFillReq

```python
cache.DNSM.DreamDN1 = 0
for index in range(14): # walks save.Dream[2..15]
    cache.DNSM.DreamDN1 += save.Dream[round(2 + index)]
return (120 + 40 * cache.DNSM.DreamDN1)
    * pow(1.02, cache.DNSM.DreamDN1)
```

**Reads:** `DNSM`, `Dream`  

### CloudBonus

**Inputs:** `t`

```python
if save.WeeklyBoss["d_" + t] == -1 then 1 else 0
```

**Reads:** `WeeklyBoss`  

### CloudsOwned

```python
round(min(5, save.Dream[2]))
```

**Reads:** `Dream`  

### CloudsTask

**Inputs:** `t`

```python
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

```python
152 * t + 13 * floor(t / 2) + 43
```

### CloudY

**Inputs:** `t`

```python
14 + 105 * (t - 2 * floor(t / 2))
```

### UpgMaxLV

**Inputs:** `t`

```python
Summoning_value = Summoning("WinBonus", 24, 0) + 10
    * GamingStatType("SuperBitType", 35, 0)
DreamUpg_entry = CustomLists.DreamUpg[floor(t)][2]
if t == 3:
    return round(
        DreamUpg_entry
        + 3 * Dreamstuff("CloudBonus", 6)
        + 4 * Dreamstuff("CloudBonus", 15)
    )
elif t == 4:
    return round(
        DreamUpg_entry + Summoning_value
        + 5 * Dreamstuff("CloudBonus", 12)
        + 10 * Dreamstuff("CloudBonus", 18)
        + 10 * Dreamstuff("CloudBonus", 34)
        + 10 * Dreamstuff("CloudBonus", 39)
    )
elif t == 5:
    return round(DreamUpg_entry + (Summoning_value + 6 * Dreamstuff("CloudBonus", 32)))
elif t == 8:
    return round(
        DreamUpg_entry + Summoning_value
        + 5 * Dreamstuff("CloudBonus", 21)
        + 10 * Dreamstuff("CloudBonus", 26)
    )
elif t == 9:
    return round(DreamUpg_entry + (Summoning_value + 4 * Dreamstuff("CloudBonus", 25)))
elif t == 10:
    return round(DreamUpg_entry + (Summoning_value + 4 * Dreamstuff("CloudBonus", 30)))
elif t == 11:
    return round(DreamUpg_entry + (Summoning_value + 15 * Dreamstuff("CloudBonus", 35)))
elif t == 7:
    return round(DreamUpg_entry + Summoning_value)
elif t == 12:
    return round(
        DreamUpg_entry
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
    return round(DreamUpg_entry)
```

**Uses:** `Dreamstuff`, `GamingStatType`, `Summoning`  
**Reads:** `CustomLists`  

### UpgUnlocked

```python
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
