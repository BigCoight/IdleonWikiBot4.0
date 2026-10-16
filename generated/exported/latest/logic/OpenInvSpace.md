# OpenInvSpace

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [OpenInvSpace](#openinvspace)

---

### OpenInvSpace

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
cache.DNSM.OpInvSpaceDN = 0
for index in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
    if "Blank" == save.InventoryOrder[index] and save.ItemQuantity[index] == 0:
        cache.DNSM.OpInvSpaceDN += 1
return round(cache.DNSM.OpInvSpaceDN)
```

**Reads:** `DNSM`, `InventoryOrder`, `InventorySlotsOwned`, `ItemQuantity`  
