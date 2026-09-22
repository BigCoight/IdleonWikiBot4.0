# StampCostss

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [StampCostss](#stampcostss)

---

### StampCostss

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
MatCostStamp_value = max(0.1, 1 - cache.DNSM.AlchVials.MatCostStamp / 100)
cache.DNSM.StampCostLIST = []
cache.DNSM.StampCostNumber = save.StampLevel[floor(e)][floor(t)]
if "broStampCheckFR81" == save.DummyText3
    or abs(save.StampLevelMAX[floor(e)][floor(t)] - cache.DNSM.StampCostNumber) < 0.1
    or cache.DNSM.StampCostNumber == save.StampLevelMAX[floor(e)][floor(t)]:
    cache.DNSM.StampCostLIST.push(StampDetails(t + 1000 * e)[5])
    cache.DNSM.StampCostLIST.push(
        StampDetails(t + 1000 * e)[6]
        * max(0.1, 1 - AtomCollider("AtomBonuses", 0, 0) / 100)
        * (1 / (1 + Labb("SigilBonus", "Blank", 6, 0) / 100))
        * pow(
            StampDetails(t + 1000 * e)[7],
            pow(
                round(
                    cache.DNSM.StampCostNumber
                    / StampDetails(t + 1000 * e)[4]
                ) - 1, 0.8
            )
        )
    )
    if save.OptionsListAccount[154 = Gilded stamps owned] > 0:
        cache.DNSM.StampCostLIST[1] = 0.05 * cache.DNSM.StampCostLIST[1]
    cache.DNSM.StampCostLIST[1] *= (1 / (1 + Summoning2("MeritocBonusz", 14, 0) / 100))
else:
    cache.DNSM.StampCostLIST.push("Money")
    cache.DNSM.StampCostLIST.push(
        StampDetails(t + 1000 * e)[8]
        * (1 - GetBribeBonus("0" = Insider Trading) / 100)
        * pow(
            max(
                1.05,
                StampDetails(t + 1000 * e)[9]
                - cache.DNSM.StampCostNumber
                / (
                    cache.DNSM.StampCostNumber + 5
                    * StampDetails(t + 1000 * e)[4]
                ) * 0.25
            ),
            cache.DNSM.StampCostNumber
            * (10 / StampDetails(t + 1000 * e)[4])
        )
    )
if "Money" != cache.DNSM.StampCostLIST[0]:
    if cache.DNSM.StampCostLIST[1] > 2000000000:
        cache.DNSM.StampCostLIST[1] *= MatCostStamp_value
    else:
        cache.DNSM.StampCostLIST[1] = floor(cache.DNSM.StampCostLIST[1])
        cache.DNSM.StampCostLIST[1] = floor(cache.DNSM.StampCostLIST[1]
          * MatCostStamp_value)
    if cache.DNSM.StampCostLIST[1] < 1:
        cache.DNSM.StampCostLIST[1] = 1
else:
    cache.DNSM.StampCostLIST[1] *= MatCostStamp_value
return cache.DNSM.StampCostLIST
```

**Uses:** `AtomCollider`, `GetBribeBonus`, `Labb`, `StampDetails`, `Summoning2`, `push`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `DummyText3`, `OptionsListAccount`, `StampLevel`, `StampLevelMAX`  
