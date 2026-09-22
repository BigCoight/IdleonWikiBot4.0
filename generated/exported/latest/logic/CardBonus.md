# CardBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CardBonus](#cardbonus)

---

### CardBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

```python
cache.DNSM.cdb8 = cache.DNSM.CardBonusS[str(CustomMaps.IDforCardBonus[str(e)])]
return if null == cache.DNSM.cdb8 then 0
    else cache.DNSM.cdb8
```

**Reads:** `CustomMaps`, `DNSM`  
