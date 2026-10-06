# ReturnClasses

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ReturnClasses](#returnclasses)

---

### ReturnClasses

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
cache.DNSM.AllClassDList = []
cache.DNSM.AllClassDN = 0
if e < 6:
    e |= 0
    for index in range(e):
        cache.DNSM.AllClassDList.push(index + 1)
else:
    cache.DNSM.AllClassDN = e - 6 - 12 * floor((e - 6) / 12)
    if cache.DNSM.AllClassDN > 7:
        cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil(cache.DNSM.AllClassDN / 12)
        )
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil((cache.DNSM.AllClassDN - 5) / 2)
        )
        cache.DNSM.AllClassDList.push(
            12 * floor((e - 6) / 12)
            + (cache.DNSM.AllClassDN - 4) + 6
        )
    elif cache.DNSM.AllClassDN > 3:
        cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil(cache.DNSM.AllClassDN / 12)
        )
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil((cache.DNSM.AllClassDN - 1) / 2)
        )
    elif cache.DNSM.AllClassDN > 1:
        cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))
        cache.DNSM.AllClassDList.push(
            6 + 12 * floor((e - 6) / 12)
            + ceil(cache.DNSM.AllClassDN / 12)
        )
    elif cache.DNSM.AllClassDN > 0:
        cache.DNSM.AllClassDList.push(6 + 12 * floor((e - 6) / 12))
    cache.DNSM.AllClassDList.push(e)
return cache.DNSM.AllClassDList
```

**Uses:** `push`  
**Reads:** `DummyNumbersStatManager`  
