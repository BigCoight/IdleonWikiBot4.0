# Dreamstuff

11 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllShimmerBonuses](#allshimmerbonuses)
- [BarFillRate](#barfillrate)
- [BarFillReq](#barfillreq)
- [CloudBonus](#cloudbonus)
- [CloudsOwned](#cloudsowned)
- [CloudsTask](#cloudstask)
- [CloudX](#cloudx)
- [CloudY](#cloudy)
- [IsBarFULL](#isbarfull)
- [UpgMaxLV](#upgmaxlv)
- [UpgUnlocked](#upgunlocked)

---

### AllShimmerBonuses

```python
max(1, min(10, 1 + 100 * Sailing("ArtifactBonus", 31, 0) / 100))
```

**Uses:** `Sailing`  

### BarFillRate

```python
60
    * (1 + max(0, min(0.5, 0.5 * save.BundlesReceived.bun_q)))
    * (1 + Summoning("VotingBonusz", 32, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 86, 0) / 100)
    * (1 + Thingies("LoreEpiBon", 8, 0) / 100)
    * (1 + Companions(15 = Leek Spirit))
    * (1 + Holes("CosmoBonusQTY", 2, 5) / 100)
    * (1 + 0.5 * Summoning("EventShopOwned", 3, 0))
    * (1 + Thingies("LegendPTS_bonus", 35, 0) / 100)
    * (1 + save.OptionsListAccount[320] / 10)
    * (1 + ArcaneType("ArcaneUpgBonus", 37, 0) / 100)
    * (1 + RoyalG("ArmoryUpgBonus", 76, 0) / 100)
    * (1 + 3 * Dreamstuff("CloudBonus", 45) / 100)
    * (1 + OreMunch("UpgBonus", 0, 3) / 100)
    * (1 + 5 * Dreamstuff("CloudBonus", 49) / 100)
    * (1 + 6 * Dreamstuff("CloudBonus", 52) / 100)
    * (1 + 7 * Dreamstuff("CloudBonus", 59) / 100)
    * (1 + 7 * Dreamstuff("CloudBonus", 67) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials.EqBar
            + 10 * Dreamstuff("CloudBonus", 3)
            + 15 * Dreamstuff("CloudBonus", 9)
            + 20 * Dreamstuff("CloudBonus", 14)
            + 25 * Dreamstuff("CloudBonus", 19)
            + 30 * Dreamstuff("CloudBonus", 22)
            + 35 * Dreamstuff("CloudBonus", 24)
            + 40 * Dreamstuff("CloudBonus", 29)
            + ArcadeBonus(41 = +{% Equinox Fill Rate)
            + Thingies("EmperorBon", 5, 0)
            + 60 * Dreamstuff("CloudBonus", 38)
            + 65 * Dreamstuff("CloudBonus", 40)
            + 75 * Dreamstuff("CloudBonus", 44)
            + 90 * Dreamstuff("CloudBonus", 46)
            + 100 * Dreamstuff("CloudBonus", 48)
            + 120 * Dreamstuff("CloudBonus", 51)
            + 150 * Dreamstuff("CloudBonus", 54)
            + 160 * Dreamstuff("CloudBonus", 56)
            + 170 * Dreamstuff("CloudBonus", 57)
            + 185 * Dreamstuff("CloudBonus", 60)
            + 190 * Dreamstuff("CloudBonus", 62)
            + 195 * Dreamstuff("CloudBonus", 63)
            + 200 * Dreamstuff("CloudBonus", 65)
            + 220 * Dreamstuff("CloudBonus", 68)
            + 250 * Dreamstuff("CloudBonus", 74)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `ArcaneType`, `Companions`, `Dreamstuff`, `Holes`, `OreMunch`, `ResearchStuff`, `RoyalG`, `Summoning`, `Thingies`  
**Reads:** `BundlesReceived`, `DNSM`, `OptionsListAccount`  

### BarFillReq

```python
cache.DNSM.DreamDN1 = 0
for index in range(14): # walks save.Dream[2..15 = Equinox upgrade levels]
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

### IsBarFULL

```python
if save.Dream[0] >= Dreamstuff("BarFillReq", 0) then 1 else 0
```

**Uses:** `Dreamstuff`  
**Reads:** `Dream`  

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
