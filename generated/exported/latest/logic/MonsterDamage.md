# MonsterDamage

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MonsterDamage](#monsterdamage)

---

### MonsterDamage

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
cache.DNSM.MonsterDmgRedux2 = TotalStats("Defence")
cache.DNSM.MonsterDmgRedux = (e - 2.5 * pow(cache.DNSM.MonsterDmgRedux2, 0.8))
    / max(
        1
        + cache.DNSM.MonsterDmgRedux2 / max(e, 1)
        * (pow(cache.DNSM.MonsterDmgRedux2, 1.5) / 100), 1
    )
if GetBuffBonuses(108, 1) != 0:
    cache.DNSM.MonsterDmgRedux = 2 * cache.DNSM.MonsterDmgRedux
if GetBuffBonuses(122, 1) != 0:
    cache.DNSM.MonsterDmgRedux *= max(0.05, 1 - Talent(1, 122 = BRICKY SKIN) / 100)
if cache.DNSM.MonsterDmgRedux < 0.5:
    cache.DNSM.MonsterDmgRedux = 0
return if cache.DNSM.MonsterDmgRedux < 1000000
    then max(ceil(cache.DNSM.MonsterDmgRedux), 0)
    else cache.DNSM.MonsterDmgRedux
```

**Uses:** `GetBuffBonuses`, `Talent`, `TotalStats`  
**Reads:** `DNSM`  

**Follows on to:** [Defence](TotalStats.md#defence)
