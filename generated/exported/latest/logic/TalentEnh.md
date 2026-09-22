# TalentEnh

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [TalentEnh](#talentenh)

---

### TalentEnh

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
if e == -1:
    t = cache.DNSM
    i = new StringMap()
    t.TalENHNC = i
    if getbonus2(1, 49, -1) >= 25:
        cache.DNSM.TalENHNC[42] = 1
    if getbonus2(1, 49, -1) >= 50:
        cache.DNSM.TalENHNC[318] = 1
    if getbonus2(1, 49, -1) >= 75:
        cache.DNSM.TalENHNC[497] = 1
    if getbonus2(1, 49, -1) >= 100:
        t = cache.DNSM.TalENHNC
        t[79] = Talent(1, 79 = SLEEPIN' ON THE JOB)
    if getbonus2(1, 49, -1) >= 125:
        t = cache.DNSM.CalcTalentMAP
        if cache.DNSM.CalcTalentMAP["49_4"] is not set:
            cache.DNSM.CalcTalentMAP["49_4"] = 0
        t = cache.DNSM.TalENHNC
        t[146] = pow(1.1, cache.DNSM.CalcTalentMAP["49_4"])
    if getbonus2(1, 49, -1) >= 150:
        cache.DNSM.TalENHNC[362] = 1
    if getbonus2(1, 49, -1) >= 175:
        cache.DNSM.TalENHNC[43] = 1
    if getbonus2(1, 49, -1) >= 200:
        t = cache.DNSM.TalENHNC
        t[536] = getbonus2(1, 536, -1)
    if getbonus2(1, 49, -1) >= 225:
        cache.DNSM.TalENHNC[165] = 1
    if getbonus2(1, 49, -1) >= 250 and Talent(1, 35 = LUCKY CHARMS) > 0:
        t = cache.DNSM
        i = TotalStats("LUK")
        t.ExpGainLUK = i
        if cache.DNSM.ExpGainLUK < 1000:
            t = cache.DNSM
            i = (pow(cache.DNSM.ExpGainLUK + 1, 0.37) - 1) / 30
        else:
            t = cache.DNSM
            i = (cache.DNSM.ExpGainLUK - 1000)
                / (cache.DNSM.ExpGainLUK + 2500) * 0.8 + 0.3963
        t.ExpGainLUK = i
        t = cache.DNSM.TalENHNC
        t[35] = cache.DNSM.ExpGainLUK
            * (1 + Talent(1, 35 = LUCKY CHARMS) / 100) / 1.8
t = cache.DNSM
if cache.DNSM.TalENHNC is set:
    t = cache.DNSM.TalENHNC
    return if cache.DNSM.TalENHNC[str(e)] is set
        then cache.DNSM.TalENHNC[str(e)] else 0
else:
    return 0
```

**Uses:** `Talent`, `TotalStats`, `getbonus2`  
**Reads:** `DNSM`  

**Follows on to:** [LUK](TotalStats.md#luk)
