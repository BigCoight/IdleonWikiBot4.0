# AtomCollider

7 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AtomBonuses](#atombonuses)
- [AtomBubbleUpgCost](#atombubbleupgcost)
- [AtomCost](#atomcost)
- [AtomMaxLv](#atommaxlv)
- [AtomsAvailableAtAll](#atomsavailableatall)
- [AtomsUnlocked](#atomsunlocked)
- [AtomThreshold](#atomthreshold)

---

### AtomBonuses

**Inputs:** `t`

```python
if "Tutorial" in getCurrentSceneName():
    return 0
if cache.DNSM.AtomBonCalc1 is not set:
    cache.DNSM.AtomBonCalc1 = 0
    for s in range(9): # walks save.TowerInfo[9..17]
        if save.TowerInfo[9 + s] > 50:
            cache.DNSM.AtomBonCalc1 += max(0, save.TowerInfo[9 + s] - 50)
    cache.DNSM.AtomBonCalc2 = 0
    for s in range(len(save.Meals[0])):
        if save.Meals[0][s] >= 30:
            cache.DNSM.AtomBonCalc2 += 1
cache.DNSM.AtomBonDN = save.Atoms[floor(t)]
    * CustomLists.AtomInfo[floor(t)][4]
if t == 0:
    cache.DNSM.AtomBonDN = min(
        90,
        cache.DNSM.AtomBonDN
        * save.OptionsListAccount[134 = Days since Hydrogen atom upgrade]
    )
elif t == 5:
    cache.DNSM.AtomBonDN = 2 * cache.DNSM.AtomBonCalc1
elif t == 8:
    cache.DNSM.AtomBonDN = pow(
        1
        + cache.DNSM.AtomBonDN / 100,
        cache.DNSM.AtomBonCalc2
    )
return cache.DNSM.AtomBonDN
```

**Reads:** `Atoms`, `CustomLists`, `DNSM`, `Meals`, `OptionsListAccount`, `TowerInfo`  

### AtomBubbleUpgCost

**Inputs:** `t`, `i`

```python
floor(i / 1000000000 * (t + 1) * pow(1.04, t) * 100)
```

### AtomCost

**Inputs:** `t`

```python
cache.DNSM.AtomCostDN = 1
    / (
        1
        + (
            GamingStatType("PaletteBonus", 35, 0)
            + StampBonus("AtomCost")
            + AtomCollider("AtomBonuses", 9, 0)
            + (
                10 * GamingStatType("SuperBitType", 21, 0)
                + Summoning("GrimoireUpgBonus", 51, 0)
                + Windwalker("CompassBonus", 50, 0)
            )
            + cache.DNSM.AlchBubbles.Y5
            + save.TowerInfo[8] / 10
            + 7 * save.Tasks[2][4][6]
            + Bubbastuff("BubbaRoG_Bonuses", 7, 0)
        ) / 100
    )
    * (
        CustomLists.AtomInfo[floor(t)][3]
        + CustomLists.AtomInfo[floor(t)][1]
        * save.Atoms[floor(t)]
    )
    * pow(
        CustomLists.AtomInfo[floor(t)][2],
        save.Atoms[floor(t)]
    )
return if cache.DNSM.AtomCostDN < 1000000
    then floor(cache.DNSM.AtomCostDN)
    else cache.DNSM.AtomCostDN
```

**Uses:** `AtomCollider`, `Bubbastuff`, `GamingStatType`, `StampBonus`, `Summoning`, `Windwalker`  
**Reads:** `Atoms`, `CustomLists`, `DNSM`, `Tasks`, `TowerInfo`  

### AtomMaxLv

```python
round(
    20
    + 10 * GamingStatType("SuperBitType", 23, 0)
    + Windwalker("CompassBonus", 53, 0)
    + 20 * Summoning("EventShopOwned", 28, 0)
    + MenagerieStuff("BoostQTY", 17, 0)
)
```

**Uses:** `GamingStatType`, `MenagerieStuff`, `Summoning`, `Windwalker`  

### AtomsAvailableAtAll

```python
round(
    11
    + min(1, Windwalker("CompassBonus", 47, 0))
    + min(1, Windwalker("CompassBonus", 58, 0))
    + min(1, JellyOperation("RoG_BonusQTY", 17, 0))
    + min(1, Minehead("BonusQTY", 7, 0))
    + min(1, SushiStuff("RoG_BonusQTY", 22, 0))
    + min(1, MenagerieStuff("UnlockOwned", 16, 0))
)
```

**Uses:** `JellyOperation`, `MenagerieStuff`, `Minehead`, `SushiStuff`, `Windwalker`  

### AtomsUnlocked

```python
if "Tutorial" in getCurrentSceneName() then 0
    else save.PixelHelperActor[23].ActorEvents_577._GenINFO[112]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### AtomThreshold

```python
if save.OptionsListAccount[133] == 0 then 15000000
    else if save.OptionsListAccount[133] == 1 then 25000000
    else if save.OptionsListAccount[133] == 2 then 100000000
    else if save.OptionsListAccount[133] == 3 then 250000000 else 1050000000
```

**Reads:** `OptionsListAccount`  
