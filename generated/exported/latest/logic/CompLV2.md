# CompLV2

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CompLV2](#complv2)

---

### CompLV2

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if cache.DNSM.CompanionBon is set:
    return if cache.DNSM.CompanionLVz is set
        and cache.DNSM.CompanionLVz[str(e)] >= 1 then 1 else 0
else:
    return 0
```

**Reads:** `DNSM`  
