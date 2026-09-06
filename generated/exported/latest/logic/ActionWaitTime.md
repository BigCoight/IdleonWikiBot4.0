# ActionWaitTime

6 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AFK](#afk)
- [BOW](#bow)
- [Catching](#catching)
- [Fishing](#fishing)
- [Invuln](#invuln)
- [WAND](#wand)

---

### AFK

```python
max(
    0.1,
    (1 + (10 - cache.DNSM.WaitTimeSPD) / 5)
    / (
        1
        + (
            EtcBonus("56" = % BASIC ATK SPEED)
            + MealBonus("AtkSpd")
            + chipBonuses("atkspd")
            + cache.DNSM.AlchBubbles.BAspd
            + cache.DNSM.BoxRewards["12b"]
        ) / 100
    )
)
```

**Uses:** `EtcBonus`, `MealBonus`, `chipBonuses`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### BOW

```python
if Windwalker("CompassTempest", 0, 0) == 1
    then (0.7 + (10 - cache.DNSM.WaitTimeSPD) / 5 + 0.1)
    / (1 + Windwalker("Compass_AttackSpdPCT", 0, 0) / 100)
    else if ArcaneType("TesseractArcanist", 0, 0) == 1
    then 0.1 + (0.7 + (10 - cache.DNSM.WaitTimeSPD) / 5)
    / (1 + ArcaneType("Arcane_AttackSpdPCT", 0, 0) / 100)
    else max(
        0.05,
        (0.7 + (10 - cache.DNSM.WaitTimeSPD) / 5 + 0.1)
        / (
            1
            + (
                EtcBonus("56" = % BASIC ATK SPEED)
                + MealBonus("AtkSpd")
                + chipBonuses("atkspd")
                + cache.DNSM.AlchBubbles.BAspd
                + cache.DNSM.BoxRewards["12b"]
            ) / 100
        )
    )
```

**Uses:** `ArcaneType`, `EtcBonus`, `MealBonus`, `Windwalker`, `chipBonuses`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### Catching

```python
2
```

### Fishing

```python
5
```

### Invuln

```python
if Dungon() != -1
    then 2.65 + DungeonStat("invuln")
    else if Windwalker("CompassTempest", 0, 0) == 1
    then Windwalker("Compass_InvulnSec", 0, 0)
    else 2.65 + Talent(1, 484 = INSTANT INVINCIBILITY)
```

**Uses:** `DungeonStat`, `Dungon`, `Talent`, `Windwalker`  

**Follows on to:** [invuln](DungeonStat.md#invuln)

### WAND

```python
if Windwalker("CompassTempest", 0, 0) == 1
    then 0.16 + (1.2 + (10 - cache.DNSM.WaitTimeSPD) / 5)
    / (1 + Windwalker("Compass_AttackSpdPCT", 0, 0) / 100)
    else if ArcaneType("TesseractArcanist", 0, 0) == 1
    then 0.16 + (1.2 + (10 - cache.DNSM.WaitTimeSPD) / 5)
    / (1 + ArcaneType("Arcane_AttackSpdPCT", 0, 0) / 100)
    else 0.16 + (1.2 + (10 - cache.DNSM.WaitTimeSPD) / 5)
    / (
        1
        + (
            GetBuffBonuses(468, 1)
            + EtcBonus("56" = % BASIC ATK SPEED)
            + chipBonuses("atkspd")
            + MealBonus("AtkSpd")
            + cache.DNSM.AlchBubbles.BAspd
            + cache.DNSM.BoxRewards["12b"]
        ) / 100
    )
```

**Uses:** `ArcaneType`, `EtcBonus`, `GetBuffBonuses`, `MealBonus`, `Windwalker`, `chipBonuses`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  
