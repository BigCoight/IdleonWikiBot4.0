# FamilyBonsuesREAL

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [FamilyBonsuesREAL](#familybonsuesreal)

---

### FamilyBonsuesREAL

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`, `i`

```python
cache.DNSM.FamBonusLz = CustomLists.ClassFamilyBonuses[floor(e)]
return if t == 0
    then ArbitraryCode5Inputs(
        str(cache.DNSM.FamBonusLz[3]),
        cache.DNSM.FamBonusLz[1],
        cache.DNSM.FamBonusLz[2],
        max(0, round(i - CustomLists.ClassAccountBonus[floor(e)][1])), 0, 0
    )
    else ArbitraryCode5Inputs(
        str(cache.DNSM.FamBonusLz[6]),
        cache.DNSM.FamBonusLz[4],
        cache.DNSM.FamBonusLz[5],
        max(0, round(i - CustomLists.ClassAccountBonus[floor(e)][1])), 0, 0
    )
```

**Uses:** `ArbitraryCode5Inputs`  
**Reads:** `CustomLists`, `DNSM`  
