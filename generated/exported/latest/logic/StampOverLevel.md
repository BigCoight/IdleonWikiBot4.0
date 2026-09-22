# StampOverLevel

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [StampOverLevel](#stampoverlevel)

---

### StampOverLevel

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
StampLevel_entry = save.StampLevel[floor(e / 1000)][floor(e - 1000 * floor(e / 1000))]
if StampDetails(e)[10] > 0 and Ninja("EmporiumBonus", 5, 0) == 0:
    if StampDetails(e)[4] > 1:
        cache.DNSM.StampOL_yourLv = save.Lv0[floor(StampDetails(e)[10])]
        i = StampLevel_entry * (200 / (20 * StampDetails(e)[4]))
        cache.DNSM.StampOL_stampLv = i
        cache.DNSM.StampOL_deficitcoeff = 3
        if cache.DNSM.StampOL_stampLv > cache.DNSM.StampOL_deficitcoeff:
            cache.DNSM.StampOverlevelNumberDUM = cache.DNSM.StampOL_deficitcoeff + (
                cache.DNSM.StampOL_stampLv
                - cache.DNSM.StampOL_deficitcoeff
            )
                * pow(
                    cache.DNSM.StampOL_yourLv
                    / (
                        cache.DNSM.StampOL_stampLv
                        - cache.DNSM.StampOL_deficitcoeff
                    ), 0.75
                )
            i = cache.DNSM.StampOverlevelNumberDUM
                * (20 * StampDetails(e)[4] / 200)
        else:
            i = cache.DNSM.StampOL_stampLv
        cache.DNSM.StampOverlevelNumberDUM = i
    else:
        cache.DNSM.StampOverlevelNumberDUM = StampLevel_entry
    return min(cache.DNSM.StampOverlevelNumberDUM, StampLevel_entry)
return StampLevel_entry
```

**Uses:** `Ninja`, `StampDetails`  
**Reads:** `DummyNumbersStatManager`, `Lv0`, `StampLevel`  
