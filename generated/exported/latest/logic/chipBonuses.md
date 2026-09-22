# chipBonuses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [chipBonuses](#chipbonuses)

---

### chipBonuses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if cache.DNSM.ChipBbonusz is set:
    if save.UserInfo[0] != cache.DNSM.ChipBbonusz.PlayerNAME:
        ActionBlock("RecalcChipBonuses", "0", 0, 0)
        return if cache.DNSM.ChipBbonusz is set
            then cache.DNSM.ChipBbonusz[e] else 0
    else:
        return cache.DNSM.ChipBbonusz[e]
else:
    ActionBlock("RecalcChipBonuses", "0", 0, 0)
    return if cache.DNSM.ChipBbonusz is set
        then cache.DNSM.ChipBbonusz[e] else 0
```

**Uses:** `ActionBlock`  
**Reads:** `DNSM`, `UserInfo`  
