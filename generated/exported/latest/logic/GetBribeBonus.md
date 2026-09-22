# GetBribeBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GetBribeBonus](#getbribebonus)

---

### GetBribeBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if save.BribeStatus[round(e)] == 1
    then CustomLists.BribeDescriptions[round(e)][5] else 0
```

**Reads:** `BribeStatus`, `CustomLists`  
