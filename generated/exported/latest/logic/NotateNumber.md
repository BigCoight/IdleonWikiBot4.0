# NotateNumber

4 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Bits](#bits)
- [Micro](#micro)
- [MultiplierInfo](#multiplierinfo)
- [Whole](#whole)

---

### Bits

**Presentation:** how a number is written out for display, rather than a game rule.

**Inputs:** `e` (read, then reused as a counter)

```python
cache.DNSM.BitzNotatez = e
e = 0
cache.DNSM.BitzNotatez2 = 0
while e < 5:
    e += 1
    if cache.DNSM.BitzNotatez > 1000000000000000000:
        cache.DNSM.BitzNotatez /= 1000000000000000000
        cache.DNSM.BitzNotatez2 += 1
if cache.DNSM.BitzNotatez < 10000:
    return floor(cache.DNSM.BitzNotatez)
      + str(CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)])
elif cache.DNSM.BitzNotatez < 100000:
    return floor(cache.DNSM.BitzNotatez / 100)
        / 10 + "K" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 1000000:
    return floor(cache.DNSM.BitzNotatez / 1000)
      + "K" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 10000000:
    return floor(cache.DNSM.BitzNotatez / 10000)
        / 100 + "M" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 100000000:
    return floor(cache.DNSM.BitzNotatez / 100000)
        / 10 + "M" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 1000000000:
    return floor(cache.DNSM.BitzNotatez / 1000000)
      + "M" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 10000000000:
    return floor(cache.DNSM.BitzNotatez / 10000000)
        / 100 + "B" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 100000000000:
    return floor(cache.DNSM.BitzNotatez / 100000000)
        / 10 + "B" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 1000000000000:
    return floor(cache.DNSM.BitzNotatez / 1000000000)
      + "B" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 10000000000000:
    return floor(cache.DNSM.BitzNotatez / 10000000000)
        / 100 + "T" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 100000000000000:
    return floor(cache.DNSM.BitzNotatez / 100000000000)
        / 10 + "T" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 1000000000000000:
    return floor(cache.DNSM.BitzNotatez / 1000000000000)
      + "T" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 10000000000000000:
    return floor(cache.DNSM.BitzNotatez / 10000000000000)
        / 100 + "Q" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 100000000000000000:
    return floor(cache.DNSM.BitzNotatez / 100000000000000)
        / 10 + "Q" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
elif cache.DNSM.BitzNotatez < 1000000000000000000:
    return floor(cache.DNSM.BitzNotatez / 1000000000000000)
      + "Q" + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
else:
    return floor(
        cache.DNSM.BitzNotatez
        / pow(10, floor(getLOG(cache.DNSM.BitzNotatez))) * 100
    )
        / 100 + "e" + floor(getLOG(cache.DNSM.BitzNotatez))
          + CustomLists.CoinStrings[round(5 + cache.DNSM.BitzNotatez2)]
```

**Uses:** `getLOG`  
**Reads:** `CustomLists`, `DNSM`  

**Engine residue:** `uncounted-loop`

### Micro

**Presentation:** how a number is written out for display, rather than a game rule.

**Inputs:** `e`

```python
if e > 10 then str(round(e)) else if e > 0.1 then str(round(10 * e)
  / 10) else if e > 0.01 then str(round(100 * e)
  / 100) else str(round(1000 * e)
  / 1000)
```

### MultiplierInfo

**Presentation:** how a number is written out for display, rather than a game rule.

**Inputs:** `e`

```python
if e > 1000000 then if round(e / 1000000 * 100) % 100 == 0 then round(e / 1000000)
  + ".00M#" else if round(e / 1000000 * 100) % 10 == 0 then round(e / 1000000 * 10)
  / 10 + "0M#" else round(e / 1000000 * 100)
  / 100 + "M#" else if round(100 * e) % 100 == 0 then round(e)
  + ".00#" else if round(100 * e) % 10 == 0 then round(10 * e)
  / 10 + "0#" else round(100 * e)
  / 100 + "#"
```

### Whole

**Presentation:** how a number is written out for display, rather than a game rule.

**Inputs:** `e`

```python
if e < 10000 then str(floor(e)) else if e < 1000000 then floor(e / 1000)
  + "K" else if e < 10000000 then floor(e / 100000)
  / 10 + "M" else if e < 1000000000 then floor(e / 1000000)
  + "M" else if e < 10000000000 then floor(e / 100000000)
  / 10 + "B" else floor(e / 1000000000)
  + "B"
```
