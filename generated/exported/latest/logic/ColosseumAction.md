# ColosseumAction

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [score](#score)

---

### score

**Inputs:** `e`, `i`

```python
if save.CurrentMap == 265:
    cache.DNSM.ColoGenInfo[31] += e
      / 300 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2)
    r = i + "{" + round(e / 100 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2))
elif save.CurrentMap == 215:
    cache.DNSM.ColoGenInfo[31] += e / 30 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2)
    r = i + "{" + round(e / 10 * 0.2 * floor(cache.DNSM.ColoGenInfo[30] / 0.2))
else:
    cache.DNSM.ColoGenInfo[31] += 0.2 * e * floor(cache.DNSM.ColoGenInfo[30] / 0.2)
    r = i + "{" + round(0.2 * e * floor(cache.DNSM.ColoGenInfo[30] / 0.2))
save.dummyDisplayPopup = r
save.DummyText = "etcPixelDropLol"
save.dummyDamageDealt = 0
save.dummyDisplayEXPTYPE = "Null"
createRecycledActor(
    getActorType(34), 8, 457, 2
)
return (save.dummyDisplayEXPTYPE = "Null")
```

**Reads:** `CurrentMap`, `DNSM`, `DummyText`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  
