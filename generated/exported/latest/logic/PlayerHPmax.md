# PlayerHPmax

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [PlayerHPmax](#playerhpmax)

---

### PlayerHPmax

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if Dungon() != -1:
    return DungeonStat("HP")
if Summoning("GrimoireWraith", 0, 0) == 1:
    return Summoning("Grimoire_HP", 0, 0)
if Windwalker("CompassTempest", 0, 0) == 1:
    return Windwalker("Compass_HP", 0, 0)
cache.DNSM.PlayerHPmaxLIST = []
cache.DNSM.PlayerHPmaxDN = 0
cache.DNSM.PlayerHPmaxDN += (
    TotalFoodBonuses("HpBaseBoosts")
    + ArbitraryCode("StatueBonusGiven4")
)
cache.DNSM.PlayerHPmaxLIST.push(
    15
    + CardBonus(1 = +{ Base HP)
    + cache.DNSM.AlchBubbles.BaseHP
    + (
        StampBonus("BaseHP")
        + cache.DNSM.PlayerHPmaxDN
    )
    + cache.DNSM.BoxRewards.baseHP
    + (
        Talent(1, 0 = HEALTH BOOSTER)
        + Talent(1, 642 = UBERCHARGED HEALTH)
    )
    + pow(
        TotalStats("STR")
        * (1 + Talent(1, 95 = STRENGTH IN NUMBERS) / 100), 1.05
    )
)
cache.DNSM.PlayerHPmaxDN = 0
cache.DNSM.PlayerHPmaxLIST.push(
    (
        1
        + (
            Talent(1, 92 = HEALTH OVERDRIVE)
            + Talent(1, 272 = HEMA OVERDRIVE)
            + EtcBonus("15" = % MAX HP)
        ) / 100
    )
    * (1 + Shrine(1 = Isaccian Shrine) / 100)
    * GoldFoodBonuses("MaxHPpct")
    * (1 + cache.DNSM.BoxRewards.pctHP / 100)
    * (1 - GetBuffBonuses(108, 1) / 100)
    * (
        1
        + (
            cache.DNSM.FamBonusQTYs[18]
            + CardBonus(8 = +{% Total HP)
        ) / 100
    )
    * (1 + cache.DNSM.StarSigns.TotalHP / 100)
)
cache.DNSM.PlayerHPmaxLIST.push(1)
if save.CurrentMap > 19 and save.CurrentMap < 24:
    cache.DNSM.PlayerHPmaxLIST[2] = 164
if save.QuestComplete.Cactolyte3 == 0
    and save.CharacterClass == 2
    and save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Quest47 >= 1:
    cache.DNSM.PlayerHPmaxLIST[0] = 1
    cache.DNSM.PlayerHPmaxLIST[1] = 1
    cache.DNSM.PlayerHPmaxLIST[2] = 1
return cache.DNSM.PlayerHPmaxLIST[0]
    * cache.DNSM.PlayerHPmaxLIST[1]
    * cache.DNSM.PlayerHPmaxLIST[2]
```

**Uses:** `ArbitraryCode`, `CardBonus`, `DungeonStat`, `Dungon`, `EtcBonus`, `GetBuffBonuses`, `GoldFoodBonuses`, `Shrine`, `StampBonus`, `Summoning`, `Talent`, `TotalFoodBonuses`, `TotalStats`, `Windwalker`, `push`  
**Reads:** `CharacterClass`, `CurrentMap`, `DNSM`, `DummyNumbersStatManager`, `PixelHelperActor`, `QuestComplete`  

**Follows on to:** [HP](DungeonStat.md#hp), [STR](TotalStats.md#str)

**Engine residue:** `engine-behavior`
