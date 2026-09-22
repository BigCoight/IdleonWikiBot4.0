# FlurboShop

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [FlurboShop](#flurboshop)

---

### FlurboShop

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
t = cache.DNSM
if cache.DNSM.FlurboStats is not set:
    t = cache.DNSM
    t.FlurboStats = new StringMap()
    for index in range(8):
        t = cache.DNSM.FlurboStats
        t[str(index)] = ArbitraryCode5Inputs(str(CustomLists.DungPassiveStats2[index][3]), CustomLists.DungPassiveStats2[index][1], CustomLists.DungPassiveStats2[index][2], save.DungUpg[5][index], 0, 0)
return cache.DNSM.FlurboStats[str(e)]
```

**Uses:** `ArbitraryCode5Inputs`  
**Reads:** `CustomLists`, `DNSM`, `DungUpg`  
