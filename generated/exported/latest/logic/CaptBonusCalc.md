# CaptBonusCalc

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CaptBonusCalc](#captbonuscalc)

---

### CaptBonusCalc

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
if t < 0:
    return 0
cache.DNSM.CaptnBonuz = 0
if save.Captains[floor(t)][1] == e:
    cache.DNSM.CaptnBonuz += save.Captains[floor(t)][3]
        * save.Captains[floor(t)][5]
if save.Captains[floor(t)][2] == e:
    cache.DNSM.CaptnBonuz += save.Captains[floor(t)][3]
        * save.Captains[floor(t)][6]
return cache.DNSM.CaptnBonuz
```

**Reads:** `Captains`, `DNSM`  
