# ForgeEtcDetails

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BarsMade](#barsmade)

---

### BarsMade

**Inputs:** `t`

```
cache.DNSM.ForgeETCdn = 1 + round(ForgeStats(4)) / 100
n = str(save.ForgeItemOrder[floor(3 * t + 1)])
if ("DoubleBarsForge" == save.ItemDefinitionsGET[n].Effect):
    n = str(save.ForgeItemOrder[floor(3 * t + 1)])
    n = str(save.ForgeItemOrder[floor(3 * t + 1)])
    cache.DNSM.ForgeETCdn *= 1 + save.ItemDefinitionsGET[n].Amount
        * FoodBonuses(
            save.ItemDefinitionsGET[n].Effect + "EffectBonus"
        ) / 100
if save.GemItemsPurchased[104] > t:
    cache.DNSM.ForgeETCdn = 1.5 * cache.DNSM.ForgeETCdn
return cache.DNSM.ForgeETCdn
```

**Uses:** `FoodBonuses`, `ForgeStats`  
**Reads:** `DNSM`, `ForgeItemOrder`, `GemItemsPurchased`, `ItemDefinitionsGET`  
