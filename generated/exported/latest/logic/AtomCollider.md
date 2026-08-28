# AtomCollider

5 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AtomBonuses](#atombonuses)
- [AtomBubbleUpgCost](#atombubbleupgcost)
- [AtomMaxLv](#atommaxlv)
- [AtomsAvailableAtAll](#atomsavailableatall)
- [AtomsUnlocked](#atomsunlocked)

---

### AtomBonuses

**Inputs:** `t`

```
if ("Tutorial" in getCurrentSceneName()):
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
        * save.OptionsListAccount[134]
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

```
floor(i / 1000000000 * (t + 1) * pow(1.04, t) * 100)
```

### AtomMaxLv

```
round(
    20
    + 10 * GamingStatType("SuperBitType", 23, 0)
    + Windwalker("CompassBonus", 53, 0)
    + 20 * Summoning("EventShopOwned", 28, 0)
)
```

**Uses:** `GamingStatType`, `Summoning`, `Windwalker`  

### AtomsAvailableAtAll

```
round(
    11
    + min(1, Windwalker("CompassBonus", 47, 0))
    + min(1, Windwalker("CompassBonus", 58, 0))
    + min(1, Minehead("BonusQTY", 7, 0))
    + min(1, SushiStuff("RoG_BonusQTY", 22, 0))
)
```

**Uses:** `Minehead`, `SushiStuff`, `Windwalker`  

### AtomsUnlocked

```
if "Tutorial" in getCurrentSceneName() then 0
    else n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[112]
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`
