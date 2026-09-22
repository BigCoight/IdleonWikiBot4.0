# RomanNumeralDisp

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [RomanNumeralDisp](#romannumeraldisp)

---

### RomanNumeralDisp

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter), `t` (read, then reused as a counter)

```python
cache.DNSM.Roman_DT1 = t
cache.DNSM.Roman_DN1 = e
cache.DNSM.Roman_DL1 = "500 400 100 90 50 40 10 9 5 4 1".split(" ")
cache.DNSM.Roman_DL2 = "蚀 蚊蚀 蚊 蛤蚊 蛎 蛤蛎 蛤 蛞蛤 蛛 蛞蛛 蛞".split(" ")
for t in range(11):
    while cache.DNSM.Roman_DN1 >= cache.DNSM.Roman_DL1[t]:
        cache.DNSM.Roman_DN1 = round(
            cache.DNSM.Roman_DN1
            - cache.DNSM.Roman_DL1[t]
        )
        cache.DNSM.Roman_DT1 += str(cache.DNSM.Roman_DL2[t])
return cache.DNSM.Roman_DT1
```

**Uses:** `split`  
**Reads:** `DNSM`  

**Engine residue:** `uncounted-loop`
