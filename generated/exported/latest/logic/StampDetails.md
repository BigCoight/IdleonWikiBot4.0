# StampDetails

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [StampDetails](#stampdetails)

---

### StampDetails

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if floor(e / 1000) == 0
    then str(save.ItemDefinitionsGET["StampA"
      + round(e - 1000 * floor(e / 1000) + 1)].desc_line1).split(",") else if floor(e
      / 1000) == 1
    then str(save.ItemDefinitionsGET["StampB"
      + round(e - 1000 * floor(e / 1000) + 1)].desc_line1).split(",")
    else str(save.ItemDefinitionsGET["StampC"
      + round(e - 1000 * floor(e / 1000) + 1)].desc_line1).split(",")
```

**Uses:** `split`  
**Reads:** `ItemDefinitionsGET`  
