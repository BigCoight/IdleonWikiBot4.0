# PlayerMPmax

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [PlayerMPmax](#playermpmax)

---

### PlayerMPmax

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if Dungon() != -1:
    return DungeonStat("MP")
else:
    cache.DNSM.PlayerMPmaxLIST = []
    cache.DNSM.PlayerMPmaxDN = 1
    cache.DNSM.PlayerMPmaxLIST.push(
        10
        + CardBonus(3 = +{ Base MP)
        + cache.DNSM.AlchBubbles.BaseMP
        + StampBonus("BaseMP")
        + Talent(1, 1 = MANA BOOSTER)
        + TotalStats("WIS")
        + cache.DNSM.BoxRewards.baseMP
    )
    cache.DNSM.PlayerMPmaxDN = 1
    cache.DNSM.PlayerMPmaxLIST.push(
        (
            1
            + (
                Talent(1, 452 = MANA OVERDRIVE)
                + Talent(1, 272 = HEMA OVERDRIVE)
            ) / 100
        )
        * (
            1
            + (
                cache.DNSM.BoxRewards.pctMP
                + CardBonus(29 = +{% Total MP)
            ) / 100
        )
    )
    cache.DNSM.PlayerMPmaxLIST.push(1)
    return cache.DNSM.PlayerMPmaxLIST[0]
        * cache.DNSM.PlayerMPmaxLIST[1]
        * cache.DNSM.PlayerMPmaxLIST[2]
```

**Uses:** `CardBonus`, `DungeonStat`, `Dungon`, `StampBonus`, `Talent`, `TotalStats`, `push`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

**Follows on to:** [MP](DungeonStat.md#mp), [WIS](TotalStats.md#wis)
