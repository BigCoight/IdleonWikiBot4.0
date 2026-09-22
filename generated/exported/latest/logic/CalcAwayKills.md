# CalcAwayKills

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Killing](#killing)

---

### Killing

**Inputs:** `e`

```python
(
    if e.A > 0 then cache.DNSM.AFKinfoDummyLIST.push(min(e.N
      / (e.R + 0.1), e.K / (e.d / (130 * e.m)
      + e.r * max((e.H / e.D + 0.52) * (1 / (e.A / 100)), 1)))),
    cache.DNSM.AFKinfoDummyLIST.push(min(e.N
      / (e.R + 0.1), e.K / (e.d / (130 * e.m) + e.r * max(e.H / e.D + 0.52, 1))))
    else cache.DNSM.AFKinfoDummyLIST.push(0),
    cache.DNSM.AFKinfoDummyLIST
)
```

**Uses:** `push`  
**Reads:** `DummyNumbersStatManager`  
