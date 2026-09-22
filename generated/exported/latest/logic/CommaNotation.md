# CommaNotation

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CommaNotation](#commanotation)

---

### CommaNotation

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
cache.DNSM.CommaDT1 = ""
cache.DNSM.CommaDT2 = str(round(e))
cache.DNSM.CommaDT3 = ""
if e > 1000000000:
    cache.DNSM.CommaDT2 = str(round(e / 1000000))
    cache.DNSM.CommaDT3 = "M"
    if e > 1000000000000000:
        cache.DNSM.CommaDT2 = str(round(e / 1000000000000))
        cache.DNSM.CommaDT3 = "T"
        if e > 1000000000000000000000:
            cache.DNSM.CommaDT2 = str(round(e / 1000000000000000000))
            cache.DNSM.CommaDT3 = "QQ"
cache.DNSM.CommaDN1 = floor((len(str(cache.DNSM.CommaDT2)) - 1) / 3) + 1
i = len(str(cache.DNSM.CommaDT2)) - 3
    * floor((len(str(cache.DNSM.CommaDT2)) - 1) / 3)
cache.DNSM.CommaDN2 = i
e = 0
while e < floor(cache.DNSM.CommaDN1):
    if i = e++ == 0:
        cache.DNSM.CommaDT1 = str(cache.DNSM.CommaDT2).substring(0, floor(cache.DNSM.CommaDN2))
    else:
        cache.DNSM.CommaDT1 += "," + str(cache.DNSM.CommaDT2).substring(floor(cache.DNSM.CommaDN2
          + 3 * (i - 1)), floor(cache.DNSM.CommaDN2
          + 3 * i))
if "" != cache.DNSM.CommaDT3:
    cache.DNSM.CommaDT1 += str(cache.DNSM.CommaDT3)
return cache.DNSM.CommaDT1
```

**Uses:** `substring`  
**Reads:** `DNSM`  

**Engine residue:** `post-increment`, `uncounted-loop`
