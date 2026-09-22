# CardSetBonuses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CardSetBonuses](#cardsetbonuses)

---

### CardSetBonuses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `t`

```python
if str(CustomMaps.IDforCardSETbonus[t]) in save.Cards[3]:
    return save.Cards[3][str(CustomMaps.IDforCardSETbonus[t])]
else:
    return 0
```

**Reads:** `Cards`, `CustomMaps`  
