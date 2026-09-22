# CritDamage

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CritDamage](#critdamage)

---

### CritDamage

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if Dungon() != -1:
    return DungeonStat("CRITDMG")
if Summoning("GrimoireWraith", 0, 0) == 1:
    return Summoning("Grimoire_CRITDMG", 0, 0)
if Windwalker("CompassTempest", 0, 0) == 1:
    return Windwalker("Compass_CRITDMG", 0, 0)
if ArcaneType("TesseractArcanist", 0, 0) == 1:
    return ArcaneType("Arcane_CRITDMG", 0, 0)
if save.CurrentMap == 43:
    return 1.65
t = TotalStats("STR")
cache.DNSM.CritDmgSTR = t
if cache.DNSM.CritDmgSTR < 1000:
    t = (pow(cache.DNSM.CritDmgSTR + 1, 0.37) - 1) / 40
else:
    t = (cache.DNSM.CritDmgSTR - 1000)
        / (cache.DNSM.CritDmgSTR + 2500) * 0.5 + 0.255
cache.DNSM.CritDmgSTR = t
return 1.2 + (
    Talent(1, 87 = CRITIKILL)
    + ArbitraryCode("StatueBonusGiven5")
    + Talent(2, 447 = FARSIGHT)
    + StampBonus("CritDmg")
    + 100 * cache.DNSM.CritDmgSTR / 1.8
    + cache.DNSM.AlchBubbles.critDMG
    + CardBonus(19 = +{% Critical Damage) - prayersReal(11, 1)
    + Talent(1, 76 = KNUCKLEBUSTER)
    + EtcBonus("22" = % CRIT DAMAGE)
    + GetBuffBonuses(167, 1)
) / 100
```

**Uses:** `ArbitraryCode`, `ArcaneType`, `CardBonus`, `DungeonStat`, `Dungon`, `EtcBonus`, `GetBuffBonuses`, `StampBonus`, `Summoning`, `Talent`, `TotalStats`, `Windwalker`, `prayersReal`  
**Reads:** `CurrentMap`, `DNSM`  

**Follows on to:** [CRITDMG](DungeonStat.md#critdmg), [STR](TotalStats.md#str)
