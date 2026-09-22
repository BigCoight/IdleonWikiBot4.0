# PlayerSpeedBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [PlayerSpeedBonus](#playerspeedbonus)

---

### PlayerSpeedBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
cache.DNSM.PlayerSpeedBonusDN = 0
e = cache.DNSM
t = new StringMap()
e.PlayerSpeedBonusMAP = t
for t in range(floor(save.FoodSlotsOwned)):
    if "Blank" != save.EquipmentOrder[2][t] and save.EquipmentQuantity[2][t] != 0:
        e = save.ItemDefinitionsGET
        s = str(save.EquipmentOrder[2][t])
        if "MoveSpdBoosts" == e[s].Effect:
            e = cache.DNSM
            s = save.ItemDefinitionsGET
            e.PlayerSpeedBonusMAP = s[str(save.EquipmentOrder[2][t])]
            e = cache.DNSM
            e.PlayerSpeedBonusDN = cache.DNSM.PlayerSpeedBonusDN
              + cache.DNSM.PlayerSpeedBonusMAP.Amount
                * FoodBonuses(
                    cache.DNSM.PlayerSpeedBonusMAP.Effect + "EffectBonus"
                )
e = cache.DNSM
e.PlayerSpeedBonusDN = cache.DNSM.PlayerSpeedBonusDN + (
    Talent(1, 266 = FEATHERWEIGHT)
    + StampBonus("PctMoveSpd")
    + GetBuffBonuses(273, 1)
    + save.OptionsListAccount[438]
)
e = cache.DNSM
t = TotalStats("AGI")
e.PlayerSpeedAGI = t
if cache.DNSM.PlayerSpeedAGI < 1000:
    e = cache.DNSM
    t = (pow(cache.DNSM.PlayerSpeedAGI + 1, 0.4) - 1) / 40
else:
    e = cache.DNSM
    t = (cache.DNSM.PlayerSpeedAGI - 1000)
        / (cache.DNSM.PlayerSpeedAGI + 2500) * 0.5 + 0.371
e.PlayerSpeedAGI = t
e = cache.DNSM
t = (
    cache.DNSM.PlayerSpeedBonusDN
    + ArbitraryCode("StatueBonusGiven1")
    + cache.DNSM.StarSigns.MoveSpd
    + EtcBonus("1" = % MOVEMENT SPEED)
    + CardBonus(6 = +{ Move Spd)
    + Talent(1, 77 = FEATHER FLIGHT)
)
    / 100 + cache.DNSM.PlayerSpeedAGI / 2.2 + 1
e.PlayerSpeedBonusDN = t
if Dungon() != -1:
    e = cache.DNSM
    e.PlayerSpeedBonusDN = 1 + (DungeonStat("SPEED") + 0.06)
if cache.DNSM.PlayerSpeedBonusDN <= 2:
    if cache.DNSM.PlayerSpeedBonusDN > 1.75 or Dungon() != -1:
        e = cache.DNSM
        t = min(
            2,
            floor(
                100
                * (
                    cache.DNSM.PlayerSpeedBonusDN
                    + Talent(1, 641 = TIPTOE QUICKNESS) / 100
                )
            ) / 100
        )
    else:
        e = cache.DNSM
        t = min(
            1.75,
            floor(
                100
                * (
                    cache.DNSM.PlayerSpeedBonusDN
                    + (
                        SaltLick(7 = +{% Movement Speed. Doesn't work if you'r…)
                        + chipBonuses("move")
                        + Talent(1, 641 = TIPTOE QUICKNESS)
                        + Labb("SigilBonus", "Blank", 13, 0)
                    ) / 100
                )
            ) / 100
        )
    e.PlayerSpeedBonusDN = t
if "Tutorial" in getCurrentSceneName():
    cache.DNSM.PlayerSpeedBonusDN = 1.55
if Windwalker("CompassTempest", 0, 0) == 1:
    e = cache.DNSM
    e.PlayerSpeedBonusDN = 1 + Windwalker("Compass_MoveSpeed", 0, 0) / 100
if save.CurrentMap == 266:
    cache.DNSM.PlayerSpeedBonusDN = 1.75
return floor(100 * cache.DNSM.PlayerSpeedBonusDN) / 100
```

**Uses:** `ArbitraryCode`, `CardBonus`, `DungeonStat`, `Dungon`, `EtcBonus`, `FoodBonuses`, `GetBuffBonuses`, `Labb`, `SaltLick`, `StampBonus`, `Talent`, `TotalStats`, `Windwalker`, `chipBonuses`  
**Reads:** `CurrentMap`, `DNSM`, `DummyNumbersStatManager`, `EquipmentOrder`, `EquipmentQuantity`, `FoodSlotsOwned`, `ItemDefinitionsGET`, `OptionsListAccount`  

**Follows on to:** [AGI](TotalStats.md#agi), [SPEED](DungeonStat.md#speed)
