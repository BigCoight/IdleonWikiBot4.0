# TotalFoodBonuses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [TotalFoodBonuses](#totalfoodbonuses)

---

### TotalFoodBonuses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
cache.DNSM.playHPbasePOT2 = 0
for n in range(floor(save.FoodSlotsOwned)):
    if "Blank" != save.EquipmentOrder[2][n] and save.EquipmentQuantity[2][n] != 0:
        s = save.ItemDefinitionsGET
        r = str(save.EquipmentOrder[2][n])
        if s[r].Effect == e:
            s = cache.DNSM
            r = save.ItemDefinitionsGET
            s.playHPbasePOT1 = r[str(save.EquipmentOrder[2][n])]
            n = cache.DNSM
            n.playHPbasePOT2 = cache.DNSM.playHPbasePOT2
              + cache.DNSM.playHPbasePOT1.Amount
                * FoodBonuses(
                    cache.DNSM.playHPbasePOT1.Effect + "EffectBonus"
                )
return cache.DNSM.playHPbasePOT2
```

**Uses:** `FoodBonuses`  
**Reads:** `DNSM`, `EquipmentOrder`, `EquipmentQuantity`, `FoodSlotsOwned`, `ItemDefinitionsGET`  
