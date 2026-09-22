# Companions

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Companions](#companions)

---

### Companions

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if e == 918:
    return 0
t = cache.DNSM
if cache.DNSM.CompanionBon is set:
    t = cache.DNSM.CompanionBon
    return if cache.DNSM.CompanionBon[str(e)] is set
        then if e == 0 and save.Lv0[14] < 2 then 0
        else cache.DNSM.CompanionBon[str(e)] else 0
else:
    return 0
```

**Reads:** `DNSM`, `Lv0`  
