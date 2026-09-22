# ColosseumAction

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [score](#score)

---

### score

**Inputs:** `e`, `i`

```python
(
    if save.CurrentMap == 265 then (cache.DNSM.ColoGenInfo[31] = cache.DNSM.ColoGenInfo[31]
      + e / 300 * 0.2 * floor(cache.DNSM.ColoGenInfo[30]
      / 0.2), t = Engine.engine, r = i
      + "{" + round(e / 100 * 0.2 * floor(cache.DNSM.ColoGenInfo[30]
      / 0.2))) else if save.CurrentMap == 215 then (cache.DNSM.ColoGenInfo[31] = cache.DNSM.ColoGenInfo[31]
      + e / 30 * 0.2 * floor(cache.DNSM.ColoGenInfo[30]
      / 0.2), t = Engine.engine, r = i
      + "{" + round(e / 10 * 0.2 * floor(cache.DNSM.ColoGenInfo[30]
      / 0.2))) else (cache.DNSM.ColoGenInfo[31] = cache.DNSM.ColoGenInfo[31]
      + 0.2 * e * floor(cache.DNSM.ColoGenInfo[30]
      / 0.2), t = Engine.engine, r = i
      + "{" + round(0.2 * e * floor(cache.DNSM.ColoGenInfo[30]
      / 0.2))), t.gameAttributes.dummyDisplayPopup = r, Engine.engine.gameAttributes.DummyText = "etcPixelDropLol", Engine.engine.gameAttributes.dummyDamageDealt = 0, Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null",
    createRecycledActor(getActorType(34), 8, 457, 2), Engine.engine.gameAttributes.dummyDisplayEXPTYPE = "Null"
)
```

**Reads:** `CurrentMap`, `DNSM`  
