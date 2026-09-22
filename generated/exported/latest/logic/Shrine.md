# Shrine

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Shrine](#shrine)

---

### Shrine

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
if "PlayerSelect" in getCurrentSceneName():
    return 0
t = cache.DNSM
if cache.DNSM.ShrineStuffz723 is set and e != -1:
    return cache.DNSM.ShrineStuffz723[floor(e)]
t = cache.DNSM
cache.DNSM.ShrineStuffz723 = []
for t in range(9): # walks save.ShrineInfo[0..8]
    cache.DNSM.ShrineStuffz723.push(0)
    if (Sailing("ArtifactBonus", 0, 0) >= 1 or save.CurrentMap == save.ShrineInfo[t][0] or MainframeBonus(5) == 1 and floor(save.CurrentMap / 50) == floor(save.ShrineInfo[t][0] / 50))
        and save.ShrineInfo[t][3] > 0.5:
        cache.DNSM.ShrineStuffz723[t] = (1
          + 5 * RunCodeOfTypeXforThingY("CardLv", "Boss3B")
          / 100)
            * (
                (save.ShrineInfo[t][3] - 1)
                * CustomLists.ShrineInfo[t][3]
                + CustomLists.ShrineInfo[t][2]
            )
return 0
```

**Uses:** `MainframeBonus`, `RunCodeOfTypeXforThingY`, `Sailing`, `push`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `ShrineInfo`  
