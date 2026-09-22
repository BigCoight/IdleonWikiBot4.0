# FishingToolkit

14 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [D0](#d0)
- [D1](#d1)
- [D2](#d2)
- [D3](#d3)
- [EffReq1](#effreq1)
- [EffReq2](#effreq2)
- [EffReq3](#effreq3)
- [EXP](#exp)
- [Pct1](#pct1)
- [Pct2](#pct2)
- [Pct3](#pct3)
- [Pct4](#pct4)
- [POW](#pow)
- [SPEED](#speed)

---

### D0

```python
i = []
t = i
cache.DNSM.FishTKdl2 = i
cache.DNSM.FishTKdn3 = 0
CurrentMap_value = save.CurrentMap == 61
    and (
        if cache.DNSM.FishTKdn3 == 2
        then cache.DNSM.FishTKdl2[2] = 45
        else if cache.DNSM.FishTKdn3 == 1
        then cache.DNSM.FishTKdl2[3] = 54
        else cache.DNSM.FishTKdn3 == 0
        and cache.DNSM.FishTKdl2[3] = 70
    )
i = []
t = i
cache.DNSM.FishTKdl3 = i
cache.DNSM.FishTKdl2.push(0)
cache.DNSM.FishTKdl2.push(0)
cache.DNSM.FishTKdl2.push(0)
cache.DNSM.FishTKdl2.push(0)
t = cache.DNSM
t.FishTKdn3 = save.PersonalValuesMap.FishingSpotIndex
if save.CurrentMap == 54 then if cache.DNSM.FishTKdn3 == 1 then cache.DNSM.FishTKdl2[0] = 40 else CurrentMap_value
30, cache.DNSM.FishTKdl2[1] = 40 else CurrentMap_value
5 else cache.DNSM.FishTKdn3 == 0 and cache.DNSM.FishTKdl2[1] = 40 else CurrentMap_value
25, cache.DNSM.FishTKdl2[2] = 40 else CurrentMap_value
5 else if save.CurrentMap == 55 then if cache.DNSM.FishTKdn3 == 2 then cache.DNSM.FishTKdl2[2] = 40 else CurrentMap_value
35 else if cache.DNSM.FishTKdn3 == 1 then cache.DNSM.FishTKdl2[2] = 40 else CurrentMap_value
15, cache.DNSM.FishTKdl2[3] = 40 else CurrentMap_value
30 else cache.DNSM.FishTKdn3 == 0 and cache.DNSM.FishTKdl2[3] = 40 else CurrentMap_value
return cache.DNSM.FishTKdl[0] + cache.DNSM.FishTKdl2[0]
```

**Uses:** `push`  
**Reads:** `CurrentMap`, `DNSM`, `PersonalValuesMap`  

### D1

```python
max(
    0, cache.DNSM.FishTKdl[1]
    + EtcBonus("12" = YELLOW DEPTH)
    + cache.DNSM.FishTKdl2[1] - FishingToolkit("D0") / 3
)
```

**Uses:** `EtcBonus`, `FishingToolkit`  
**Reads:** `DNSM`  

**Follows on to:** [D0](#d0)

### D2

```python
max(
    0, cache.DNSM.FishTKdl[2]
    + EtcBonus("13" = RED DEPTH)
    + cache.DNSM.FishTKdl2[2] - FishingToolkit("D0") / 3
)
```

**Uses:** `EtcBonus`, `FishingToolkit`  
**Reads:** `DNSM`  

**Follows on to:** [D0](#d0)

### D3

```python
max(
    0, cache.DNSM.FishTKdl[3]
    + EtcBonus("14" = PURPLE DEPTH)
    + cache.DNSM.FishTKdl2[3] - FishingToolkit("D0") / 3
)
```

**Uses:** `EtcBonus`, `FishingToolkit`  
**Reads:** `DNSM`  

**Follows on to:** [D0](#d0)

### EffReq1

```python
cache.DNSM.FishTKdl3[3][0]
```

**Reads:** `DNSM`  

### EffReq2

```python
cache.DNSM.FishTKdl3[3][1]
```

**Reads:** `DNSM`  

### EffReq3

```python
cache.DNSM.FishTKdl3[3][2]
```

**Reads:** `DNSM`  

### EXP

```python
cache.DNSM.FishTKdl[4]
```

**Reads:** `DNSM`  

### Pct1

```python
floor(
    100
    * (
        100
        - (
            FishingToolkit("Pct2")
            + FishingToolkit("Pct3")
            + FishingToolkit("Pct4")
        )
    )
) / 100
```

**Uses:** `FishingToolkit`  

**Follows on to:** [Pct2](#pct2), [Pct3](#pct3), [Pct4](#pct4)

### Pct2

```python
if cache.DNSM.FishTKdn2 >= FishingToolkit("EffReq1")
    then floor(
        100
        * (
            1.5
            * cache.DNSM.FishTKdn2
            / (cache.DNSM.FishTKdn2 + 10) * 20
            * (
                2
                * FishingToolkit("D1")
                / (FishingToolkit("D1") + 100) + 1
            )
            - (
                FishingToolkit("Pct3") / 3
                + FishingToolkit("Pct4") / 5
            )
        )
    ) / 100 else 0
```

**Uses:** `FishingToolkit`  
**Reads:** `DNSM`  

**Follows on to:** [D1](#d1), [EffReq1](#effreq1), [Pct3](#pct3), [Pct4](#pct4)

### Pct3

```python
if cache.DNSM.FishTKdn2 >= FishingToolkit("EffReq2")
    then floor(
        100
        * (
            2
            * cache.DNSM.FishTKdn2
            / (cache.DNSM.FishTKdn2 + 200) * 6
            * (
                2
                * FishingToolkit("D2")
                / (FishingToolkit("D2") + 100) + 1
            )
            - FishingToolkit("Pct4") / 5
        )
    ) / 100 else 0
```

**Uses:** `FishingToolkit`  
**Reads:** `DNSM`  

**Follows on to:** [D2](#d2), [EffReq2](#effreq2), [Pct4](#pct4)

### Pct4

```python
if cache.DNSM.FishTKdn2 >= FishingToolkit("EffReq3")
    then floor(
        3
        * cache.DNSM.FishTKdn2
        / (cache.DNSM.FishTKdn2 + 800)
        * (
            4
            * FishingToolkit("D3")
            / (FishingToolkit("D3") + 100) + 1
        ) * 100
    ) / 100 else 0
```

**Uses:** `FishingToolkit`  
**Reads:** `DNSM`  

**Follows on to:** [D3](#d3), [EffReq3](#effreq3)

### POW

```python
cache.DNSM.FishTKdl[6]
```

**Reads:** `DNSM`  

### SPEED

```python
cache.DNSM.FishTKdl[5]
```

**Reads:** `DNSM`  
