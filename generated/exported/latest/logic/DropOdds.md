# DropOdds

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DropOdds](#dropodds)

---

### DropOdds

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
cache.DNSM.ItemDropFloat = randomFloat()
cache.DNSM.ChanceREALdrprt = t * TotalStats("Drop_Rarity")
if cache.DNSM.ChanceREALdrprt * e > 2:
    return round(cache.DNSM.ChanceREALdrprt * e)
elif cache.DNSM.ItemDropFloat < pow(1 - cache.DNSM.ChanceREALdrprt, e):
    return 0
elif cache.DNSM.ItemDropFloat < cache.DNSM.ChanceREALdrprt * pow(1 - cache.DNSM.ChanceREALdrprt, e - 1) * e + pow(1 - cache.DNSM.ChanceREALdrprt, e):
    return 1
else:
    return 2
```

**Uses:** `TotalStats`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

**Follows on to:** [Drop_Rarity](TotalStats.md#drop_rarity)
