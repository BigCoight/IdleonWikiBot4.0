# SaltLick

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [SaltLick](#saltlick)

---

### SaltLick

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if save.SaltLick[floor(e)] > 0
    then save.SaltLick[floor(e)]
    * CustomLists.SaltLicks[floor(e)][3] else 0
```

**Reads:** `CustomLists`, `SaltLick`  
