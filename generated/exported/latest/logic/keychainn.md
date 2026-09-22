# keychainn

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [keychainn](#keychainn)

---

### keychainn

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
cache.DNSM.GenKeychainzDN = randomInt(0, 100)
cache.DNSM.GenKeychainzDN2 = randomInt(0, 100)
if e == 0:
    while str(cache.DNSM.GenKeychainzDN) not in CustomLists.RANDOlist[45]:
        cache.DNSM.GenKeychainzDN = randomInt(0, 100)
    while str(cache.DNSM.GenKeychainzDN2) not in CustomLists.RANDOlist[45]:
        cache.DNSM.GenKeychainzDN2 = randomInt(0, 100)
elif e == 1:
    while str(cache.DNSM.GenKeychainzDN) not in CustomLists.RANDOlist[46]:
        cache.DNSM.GenKeychainzDN = randomInt(0, 100)
    while str(cache.DNSM.GenKeychainzDN2) not in CustomLists.RANDOlist[46]:
        cache.DNSM.GenKeychainzDN2 = randomInt(0, 100)
elif e == 2:
    while str(cache.DNSM.GenKeychainzDN) not in CustomLists.RANDOlist[47]:
        cache.DNSM.GenKeychainzDN = randomInt(0, 100)
    while str(cache.DNSM.GenKeychainzDN2) not in CustomLists.RANDOlist[47]:
        cache.DNSM.GenKeychainzDN2 = randomInt(0, 100)
else:
    cache.DNSM.GenKeychainzDN = 0
if randomFloat() < 0.225:
    cache.DNSM.GenKeychainzDN2 = cache.DNSM.GenKeychainzDN
cache.DNSM.GenKeychainzL = []
cache.DNSM.GenKeychainzL.push(CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN)][0])
cache.DNSM.GenKeychainzL.push("0")
cache.DNSM.GenKeychainzL.push(0)
cache.DNSM.GenKeychainzL.push("0")
cache.DNSM.GenKeychainzL.push(0)
cache.DNSM.GenKeychainzL[1] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN)][1]
if randomFloat() < 0.125:
    cache.DNSM.GenKeychainzL[2] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN)][4]
elif randomFloat() < 0.37:
    cache.DNSM.GenKeychainzL[2] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN)][3]
else:
    cache.DNSM.GenKeychainzL[2] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN)][2]
cache.DNSM.GenKeychainzL[3] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN2)][1]
if randomFloat() < 0.125:
    cache.DNSM.GenKeychainzL[4] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN2)][4]
elif randomFloat() < 0.37:
    cache.DNSM.GenKeychainzL[4] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN2)][3]
else:
    cache.DNSM.GenKeychainzL[4] = CustomLists.DungKEYCHAINS[floor(cache.DNSM.GenKeychainzDN2)][2]
return cache.DNSM.GenKeychainzL
```

**Uses:** `push`  
**Reads:** `CustomLists`, `DNSM`  

**Engine residue:** `uncounted-loop`
