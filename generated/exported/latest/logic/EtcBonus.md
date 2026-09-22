# EtcBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [EtcBonus](#etcbonus)

---

### EtcBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if cache.DNSM.TotalStatsETCmap[str(CustomMaps.IDforETCbonus[e])] is set:
    return cache.DNSM.TotalStatsETCmap[str(CustomMaps.IDforETCbonus[e])]
else:
    return 0
```

**Reads:** `CustomMaps`, `DNSM`  
