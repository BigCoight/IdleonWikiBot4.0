# givReward

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [arcade](#arcade)

---

### arcade

**Inputs:** `e`, `t` (read, then reused as a counter)

```python
if "Blank" in save.InventoryOrder
    then if e in save.InventoryOrder
    then (save.ItemQuantity[save.InventoryOrder.indexOf(e)] = round(save.ItemQuantity[save.InventoryOrder.indexOf(e)]
      + t))
    else (
        save.ItemQuantity[save.InventoryOrder.indexOf("Blank")] = t,
        save.ItemMap[save.InventoryOrder.indexOf("Blank")] = new StringMap(),
        save.InventoryOrder[save.InventoryOrder.indexOf("Blank")] = e
    )
    else (
        i = save.ArcUnclaim,
        if e in i
        then (
            i = save.ArcUnclaim,
            t = round(save.ArcUnclaim[e] + t), i[e] = t
        )
        else (save.ArcUnclaim[e] = t)
    )
```

**Uses:** `indexOf`  
**Reads:** `ArcUnclaim`, `InventoryOrder`, `ItemMap`, `ItemQuantity`  

**Engine residue:** `index-search`
