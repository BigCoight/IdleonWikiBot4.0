# organizeCoinTXT

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [organizeCoinTXT](#organizecointxt)

---

### organizeCoinTXT

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
Engine.engine.gameAttributes.DummyNumber = e
t = Engine.engine
t.gameAttributes.DummyList2 = []
i = []
t = Engine.engine
Engine.engine.gameAttributes.DummyList3 = i
cache.DNSM.OrgCdn1 = 0
cache.DNSM.OrgCdn2 = 0
cache.DNSM.OrgCdtz = ""
cache.DNSM.OrgCdtz2 = ""
e = 0
while e < floor(totalcointypes(0)) and (e++, save.DummyNumber > 10000000000):
    t = Engine.engine
    t.gameAttributes.DummyNumber = save.DummyNumber / 100
    t = cache.DNSM
    t.OrgCdn1 = cache.DNSM.OrgCdn1 + 1
if save.DummyNumber == 0:
    save.DummyList2.push(CustomLists.CoinStrings[0])
    save.DummyList3.push("@@0")
else:
    Engine.engine.gameAttributes.DummyNumber2 = 0
    for i in range(5):
        if save.DummyNumber < pow(100, i):
            break
        t = Engine.engine
        t.gameAttributes.DummyNumber2 = save.DummyNumber2 + 1
    t = cache.DNSM
    t.OrgCdn2 = str(save.DummyNumber).indexOf(".")
    if cache.DNSM.OrgCdn2 < 0:
        cache.DNSM.OrgCdn2 = 10
    t = cache.DNSM
    i = str(save.DummyNumber).substring(0, floor(min(min(10, cache.DNSM.OrgCdn2), len(str(save.DummyNumber)))))
    t.OrgCdtz2 = i
    for i in range(floor(save.DummyNumber2)):
        save.DummyList2.push(CustomLists.CoinStrings[floor(i + cache.DNSM.OrgCdn1)])
        if len(str(cache.DNSM.OrgCdtz2)) - (2 + 2 * i) >= 0
            and "0" != str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2)) - (2 + 2 * i)):
            t = Engine.engine
            t.gameAttributes.DummyText = str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2))
              - (2 + 2 * i)) + str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2))
              - (1 + 2 * i))
        else:
            t = Engine.engine
            t.gameAttributes.DummyText = "@@"
              + str(cache.DNSM.OrgCdtz2).charAt(len(str(cache.DNSM.OrgCdtz2))
              - (1 + 2 * i))
        save.DummyList3.push(save.DummyText)
i = []
t = Engine.engine
Engine.engine.gameAttributes.DummyList = i
save.DummyList.push(save.DummyList2)
save.DummyList.push(save.DummyList3)
return save.DummyList
```

**Uses:** `charAt`, `indexOf`, `push`, `substring`, `totalcointypes`  
**Reads:** `CustomLists`, `DNSM`, `DummyList`, `DummyList2`, `DummyList3`, `DummyNumber`, `DummyNumber2`, `DummyText`  

**Engine residue:** `index-search`, `post-increment`, `uncounted-loop`
