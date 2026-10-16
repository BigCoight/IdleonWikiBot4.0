# ArcadeBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ArcadeBonus](#arcadebonus)

---

### ArcadeBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
cache.DNSM.ArcadBonDL = CustomLists.ArcadeShopInfo[floor(e)]
cache.DNSM.ArcadBonDNz = 1
if save.ArcadeUpg[floor(e)] == 101:
    cache.DNSM.ArcadBonDNz = 2 * cache.DNSM.ArcadBonDNz
elif save.ArcadeUpg[floor(e)] == 102:
    cache.DNSM.ArcadBonDNz = 6 * cache.DNSM.ArcadBonDNz
if Companions(27 = Spirit Reindeer) == 1:
    cache.DNSM.ArcadBonDNz = 2 * cache.DNSM.ArcadBonDNz
return cache.DNSM.ArcadBonDNz
    * ArbitraryCode5Inputs(
        str(cache.DNSM.ArcadBonDL[3]),
        cache.DNSM.ArcadBonDL[1],
        cache.DNSM.ArcadBonDL[2],
        save.ArcadeUpg[floor(e)], 0, 0
    )
```

**Uses:** `ArbitraryCode5Inputs`, `Companions`  
**Reads:** `ArcadeUpg`, `CustomLists`, `DNSM`  
