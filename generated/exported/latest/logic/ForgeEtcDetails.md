# ForgeEtcDetails

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BarsMade](#barsmade)

---

### BarsMade

**Inputs:** `t`

```python
e = cache.DNSM
i = 1 + round(ForgeStats(4)) / 100
e.ForgeETCdn = i
e = save.ItemDefinitionsGET
n = str(save.ForgeItemOrder[floor(3 * t + 1)])
if "DoubleBarsForge" == e[n].Effect:
    e = cache.DNSM
    i = cache.DNSM.ForgeETCdn
    n = str(save.ForgeItemOrder[floor(3 * t + 1)])
    i *= 1 + save.ItemDefinitionsGET[n].Amount
        * FoodBonuses(
            save.ItemDefinitionsGET[n].Effect + "EffectBonus"
        ) / 100
    e.ForgeETCdn = i
if save.GemItemsPurchased[104] > t:
    e = cache.DNSM
    e.ForgeETCdn = 1.5 * cache.DNSM.ForgeETCdn
return cache.DNSM.ForgeETCdn
```

**Uses:** `FoodBonuses`, `ForgeStats`  
**Reads:** `DNSM`, `ForgeItemOrder`, `GemItemsPurchased`, `ItemDefinitionsGET`  
