# prayersReal

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [prayersReal](#prayersreal)

---

### prayersReal

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
i = cache.DNSM
if cache.DNSM.PrayNonEq is not set:
    cache.DNSM.PrayNonEq = 0
    for index in range(len(save.PrayersActive)):
        if save.PrayersActive[index] != -1:
            break
        if index == len(save.PrayersActive) - 1:
            cache.DNSM.PrayNonEq = 1
if GamingStatType("SuperBitType", 9, 0) != 1
    and GamingStatType("SuperBitType", 39, 0) != 1
    or cache.DNSM.PrayNonEq != 1:
    return if e in save.PrayersActive
        then round(
            CustomLists.PrayerInfo[floor(e)][floor(3 + t)]
            * max(1, 1 + (save.PrayersUnlocked[floor(e)] - 1) / 10)
        ) else 0
elif e != 5 and t != 1 and save.PrayersUnlocked[floor(e)] > 0.5:
    return round(
        (
            0.2 * GamingStatType("SuperBitType", 9, 0)
            + 0.2 * GamingStatType("SuperBitType", 39, 0)
            + 0.2 * GamingStatType("SuperBitType", 53, 0)
        )
        * CustomLists.PrayerInfo[floor(e)][3]
        * max(1, 1 + (save.PrayersUnlocked[floor(e)] - 1) / 10)
    )
else:
    return 0
```

**Uses:** `GamingStatType`  
**Reads:** `CustomLists`, `DNSM`, `PrayersActive`, `PrayersUnlocked`  
