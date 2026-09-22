# DamageMultipliers

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DamageMultipliers](#damagemultipliers)

---

### DamageMultipliers

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
i = []
cache.DNSM.DmgMultiLst = i
if "Boss" in e:
    i = TotalStats("WIS")
    cache.DNSM.BossDmgWIS = i
    if cache.DNSM.BossDmgWIS < 1000:
        i = (pow(cache.DNSM.BossDmgWIS + 1, 0.37) - 1) / 40
    else:
        i = (cache.DNSM.BossDmgWIS - 1000)
            / (cache.DNSM.BossDmgWIS + 2500) * 0.5 + 0.255
    cache.DNSM.BossDmgWIS = i
    cache.DNSM.DmgMultiLst.push(
        1
        + (
            cache.DNSM.BossDmgWIS / 1.2
            + EtcBonus("5" = % BOSS DAMAGE)
        ) / 100
    )
if "Monster" in e:
    cache.DNSM.DmgMultiLst.push(1)
return cache.DNSM.DmgMultiLst
```

**Uses:** `EtcBonus`, `TotalStats`, `push`  
**Reads:** `DNSM`  

**Follows on to:** [WIS](TotalStats.md#wis)
