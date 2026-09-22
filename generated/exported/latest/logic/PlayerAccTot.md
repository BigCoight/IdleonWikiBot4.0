# PlayerAccTot

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [PlayerAccTot](#playeracctot)

---

### PlayerAccTot

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if Dungon() != -1:
    return 999999
if Summoning("GrimoireWraith", 0, 0) == 1:
    return Summoning("Grimoire_ACC", 0, 0)
if Windwalker("CompassTempest", 0, 0) == 1:
    return Windwalker("Compass_ACC", 0, 0)
if ArcaneType("TesseractArcanist", 0, 0) == 1:
    return ArcaneType("Arcane_ACC", 0, 0)
t = CustomMaps.ClassStatTypes
cache.DNSM.PlayerACCDN = TotalStats(str(t[str(ReturnClasses(save.CharacterClass)[0])][1]))
cache.DNSM.PlayerACCDN *= (1 + cache.DNSM.AlchBubbles.AccPct / 100)
    * (
        1
        + (
            GetBuffBonuses(288, 2)
            + CardBonus(17 = +{% Total Accuracy)
            + cache.DNSM.StarSigns.AccPct
            + GetBuffBonuses(124, 1)
            + ArbitraryCode("StatueBonusGiven14")
            + ArcadeBonus(2 = +{% Total Accuracy)
            + FlurboShop(5 = Dungeonic Damage|Talent)
            + GetBribeBonus("21" = Glitched Acc Formula)
            + Companions(23 = Green Mushroom)
        ) / 100
    )
if PlayerSpeedBonus() > 1.99:
    cache.DNSM.PlayerACCDN *= (1 + Talent(2, 641 = TIPTOE QUICKNESS) / 100)
return (
    pow(cache.DNSM.PlayerACCDN / 4, 1.4)
    + cache.DNSM.PlayerACCDN
    + TotalStats("Accuracy")
)
    * (
        1
        + (
            cache.DNSM.PlayerACCDN + 2
            * CardSetBonuses(0 = {% EXP if below Lv 50, "4")
        ) / 200
    )
    * max(
        0.1, 1
        + (
            prayersReal(6, 0)
            - prayersReal(15, 1)
            - prayersReal(16, 1)
        ) / 100
    )
    * (
        1
        + (
            chipBonuses("acc")
            + MealBonus("TotAcc")
            + Summoning("RooBonuses", 3, 0)
            + Summoning("VotingBonusz", 3, 0)
            + GetSetBonus("AMAROK_SET", "Bonus", 0, 0)
        ) / 100
    )
    * (
        1
        + Divinity(
            "Bonus_Minor",
            save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
        ) / 100
    )
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `ArcaneType`, `CardBonus`, `CardSetBonuses`, `Companions`, `Divinity`, `Dungon`, `FlurboShop`, `GetBribeBonus`, `GetBuffBonuses`, `GetSetBonus`, `MealBonus`, `PlayerSpeedBonus`, `ReturnClasses`, `Summoning`, `Talent`, `TotalStats`, `Windwalker`, `chipBonuses`, `indexOf`, `prayersReal`  
**Reads:** `CharacterClass`, `CustomMaps`, `DNSM`, `DummyNumbersStatManager`, `GetPlayersUsernames`, `UserInfo`  

**Follows on to:** [Accuracy](TotalStats.md#accuracy)

**Engine residue:** `index-search`
