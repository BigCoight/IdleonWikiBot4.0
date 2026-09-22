# CritChance

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CritChance](#critchance)

---

### CritChance

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if Dungon() != -1:
    return DungeonStat("CRITCHANCE")
if Summoning("GrimoireWraith", 0, 0) == 1:
    return Summoning("Grimoire_CRITPCT", 0, 0)
if Windwalker("CompassTempest", 0, 0) == 1:
    return Windwalker("Compass_CRITPCT", 0, 0)
if ArcaneType("TesseractArcanist", 0, 0) == 1:
    return ArcaneType("Arcane_CRITPCT", 0, 0)
if save.CurrentMap == 43:
    return 10
t = TotalStats("AGI")
cache.DNSM.CritChanceAGI = t
if cache.DNSM.CritChanceAGI < 1000:
    t = (pow(cache.DNSM.CritChanceAGI + 1, 0.37) - 1) / 40
else:
    t = (cache.DNSM.CritChanceAGI - 1000)
        / (cache.DNSM.CritChanceAGI + 2500) * 0.5 + 0.255
cache.DNSM.CritChanceAGI = t
return 5 + CardSetBonuses(0 = {% EXP if below Lv 50, "9")
  + (CardBonus(13 = +{% Critical Chance)
  + min(1.5 * RunCodeOfTypeXforThingY("CardLv", "w4c3"), 50)
  + (Talent(1, 640 = MEGA CRIT) + EtcBonus("23" = % CRIT CHANCE)
  + (prayersReal(11, 0) + MealBonus("Crit")
  + ArbitraryCode("StatueBonusGiven13")
  + cache.DNSM.StarSigns.CritChance)))
  + (Talent(1, 267 = I SEE YOU) + (Talent(1, 447 = FARSIGHT)
  + 5 * AchieveStatus(184 = Dungeon Wallop)
  + (cache.DNSM.BoxRewards.critchance
  + TalentCalc(645 = OVERACCURATE CRIT))
  + (cache.DNSM.CritChanceAGI / 2.3
  * 100 + cache.DNSM.AlchBubbles.CritChance)))
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcaneType`, `CardBonus`, `CardSetBonuses`, `DungeonStat`, `Dungon`, `EtcBonus`, `MealBonus`, `RunCodeOfTypeXforThingY`, `Summoning`, `Talent`, `TalentCalc`, `TotalStats`, `Windwalker`, `prayersReal`  
**Reads:** `CurrentMap`, `DNSM`  

**Follows on to:** [AGI](TotalStats.md#agi), [CRITCHANCE](DungeonStat.md#critchance)
