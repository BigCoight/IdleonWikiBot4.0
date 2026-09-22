# Dungon

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Dungon](#dungon)

---

### Dungon

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
if save.CurrentMap == 39 or save.CurrentMap == 70 or save.CurrentMap == 118:
    return 0
elif save.CurrentMap == 40:
    return 1
elif save.CurrentMap == 71:
    return 2
elif save.CurrentMap == 119:
    return 3
else:
    return -1
```

**Reads:** `CurrentMap`  
