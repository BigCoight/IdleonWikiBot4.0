# ForgeSpeeed

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ForgeSpeeed](#forgespeeed)

---

### ForgeSpeeed

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
t = cache.DNSM
i = round(ForgeStats(2)) / 100
t.ForgeSpeedzDN = i
t = save.ItemDefinitionsGET
n = str(save.ForgeItemOrder[floor(3 * e + 1)])
if "SpeedForge" == t[n].Effect:
    t = cache.DNSM
    i = cache.DNSM.ForgeSpeedzDN
    n = str(save.ForgeItemOrder[floor(3 * e + 1)])
    i *= 1 + save.ItemDefinitionsGET[n].Amount
        * FoodBonuses(
            save.ItemDefinitionsGET[n].Effect + "EffectBonus"
        ) / 100
    t.ForgeSpeedzDN = i
if save.GemItemsPurchased[104] > e:
    t = cache.DNSM
    t.ForgeSpeedzDN = 1.5 * cache.DNSM.ForgeSpeedzDN
return 0.25 * cache.DNSM.ForgeSpeedzDN
```

**Uses:** `FoodBonuses`, `ForgeStats`  
**Reads:** `DummyNumbersStatManager`, `ForgeItemOrder`, `GemItemsPurchased`, `ItemDefinitionsGET`  
