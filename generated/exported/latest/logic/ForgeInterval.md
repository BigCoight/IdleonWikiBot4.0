# ForgeInterval

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ForgeInterval](#forgeinterval)

---

### ForgeInterval

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
if "Blank" != str(save.ForgeItemOrder[floor(3 * e)]):
    return save.ItemDefinitionsGET[str(save.ForgeItemOrder[floor(3 * e)])].Cooldown
        / FoodBonuses("OreSmithTime")
return 9999999
```

**Uses:** `FoodBonuses`  
**Reads:** `ForgeItemOrder`, `ItemDefinitionsGET`  
