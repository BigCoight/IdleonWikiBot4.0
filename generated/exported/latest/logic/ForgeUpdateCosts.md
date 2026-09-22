# ForgeUpdateCosts

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ForgeUpdateCosts](#forgeupdatecosts)

---

### ForgeUpdateCosts

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
FurnaceLevels_entry = save.FurnaceLevels[floor(e)]
cache.DNSM.ForgeCostReduxALL = 1
if e == 0:
    return round(200 * pow(5.4, pow(FurnaceLevels_entry, 0.83))
      * cache.DNSM.ForgeCostReduxALL)
elif e == 1:
    return if FurnaceLevels_entry < 5
        then round(50 * pow(2.5, pow(FurnaceLevels_entry, 0.51))
          * cache.DNSM.ForgeCostReduxALL)
        else round(400 * pow(1.41, FurnaceLevels_entry - 5)
          * cache.DNSM.ForgeCostReduxALL)
elif e == 2:
    return if FurnaceLevels_entry < 5
        then round(50 * pow(2.5, pow(FurnaceLevels_entry, 0.51))
          * cache.DNSM.ForgeCostReduxALL)
        else round(400 * pow(1.2, FurnaceLevels_entry - 5)
          * cache.DNSM.ForgeCostReduxALL)
elif e == 3:
    return if FurnaceLevels_entry < 5
        then round(50 * pow(2.5, pow(FurnaceLevels_entry, 0.51))
          * cache.DNSM.ForgeCostReduxALL)
        else round(400 * pow(1.21, FurnaceLevels_entry - 5)
          * cache.DNSM.ForgeCostReduxALL)
elif e == 4:
    return if FurnaceLevels_entry < 5
        then round(50 * pow(2.5, pow(FurnaceLevels_entry, 0.51))
          * cache.DNSM.ForgeCostReduxALL)
        else round(400 * pow(1.25, FurnaceLevels_entry - 5)
          * cache.DNSM.ForgeCostReduxALL)
elif e == 5:
    return if FurnaceLevels_entry < 5
        then round(50 * pow(2.5, pow(FurnaceLevels_entry, 0.51))
          * cache.DNSM.ForgeCostReduxALL)
        else round(400 * pow(1.33, FurnaceLevels_entry - 5)
          * cache.DNSM.ForgeCostReduxALL)
else:
    return 9999999
```

**Reads:** `DummyNumbersStatManager`, `FurnaceLevels`  
