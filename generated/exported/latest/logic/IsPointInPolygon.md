# IsPointInPolygon

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [IsPointInPolygon](#ispointinpolygon)

---

### IsPointInPolygon

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t`

```python
cache.DNSM.PolyPT_DN0 = 0
cache.DNSM.PolyPT_DN1 = len(t.split(";"))
cache.DNSM.PolyPT_DN2 = 0
cache.DNSM.PolyPT_DN3 = 0
cache.DNSM.PolyPT_DN4 = 0
cache.DNSM.PolyPT_DN5 = 0
cache.DNSM.PolyPT_DN6 = 0
cache.DNSM.PolyPT_DN7 = 0
i = 0
cache.DNSM.PolyPT_DN8 = 0
while i < floor(cache.DNSM.PolyPT_DN1):
    i += 1
    cache.DNSM.PolyPT_DN3 = cache.DNSM.PolyPT_DN2 - 1
    if cache.DNSM.PolyPT_DN3 < 0:
        cache.DNSM.PolyPT_DN3 = cache.DNSM.PolyPT_DN1 - 1
    cache.DNSM.PolyPT_DN4 = str(t.split(";")[floor(cache.DNSM.PolyPT_DN2)]).split(",")[0]
    cache.DNSM.PolyPT_DN5 = str(t.split(";")[floor(cache.DNSM.PolyPT_DN2)]).split(",")[1]
    cache.DNSM.PolyPT_DN6 = str(t.split(";")[floor(cache.DNSM.PolyPT_DN3)]).split(",")[0]
    cache.DNSM.PolyPT_DN7 = str(t.split(";")[floor(cache.DNSM.PolyPT_DN3)]).split(",")[1]
    if cache.DNSM.PolyPT_DN5 > e.split(",")[1]
        and cache.DNSM.PolyPT_DN7 <= e.split(",")[1]
        or cache.DNSM.PolyPT_DN7 > e.split(",")[1]
        and cache.DNSM.PolyPT_DN5 <= e.split(",")[1]:
        cache.DNSM.PolyPT_DN8 = (
            cache.DNSM.PolyPT_DN6
            - cache.DNSM.PolyPT_DN4
        )
            * (
                (e.split(",")[1] - cache.DNSM.PolyPT_DN5)
                / (
                    cache.DNSM.PolyPT_DN7
                    - cache.DNSM.PolyPT_DN5
                )
            ) + cache.DNSM.PolyPT_DN4
        if e.split(",")[0] < cache.DNSM.PolyPT_DN8:
            if cache.DNSM.PolyPT_DN0 == 0:
                cache.DNSM.PolyPT_DN0 = 1
            else:
                cache.DNSM.PolyPT_DN0 = 0
    cache.DNSM.PolyPT_DN2 = round(cache.DNSM.PolyPT_DN2 + 1)
return cache.DNSM.PolyPT_DN0
```

**Uses:** `split`  
**Reads:** `DNSM`  

**Engine residue:** `engine-namespace`, `uncounted-loop`
