# FishingToolkit

6 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [D1](#d1)
- [D2](#d2)
- [D3](#d3)
- [EXP](#exp)
- [POW](#pow)
- [SPEED](#speed)

---

### D1

```
max(
    0, cache.DNSM.FishTKdl[1]
    + EtcBonus("12" = YELLOW DEPTH)
    + cache.DNSM.FishTKdl2[1] - FishingToolkit("D0") / 3
)
```

**Uses:** `EtcBonus`, `FishingToolkit`  
**Reads:** `DNSM`  

### D2

```
max(
    0, cache.DNSM.FishTKdl[2]
    + EtcBonus("13" = RED DEPTH)
    + cache.DNSM.FishTKdl2[2] - FishingToolkit("D0") / 3
)
```

**Uses:** `EtcBonus`, `FishingToolkit`  
**Reads:** `DNSM`  

### D3

```
max(
    0, cache.DNSM.FishTKdl[3]
    + EtcBonus("14" = PURPLE DEPTH)
    + cache.DNSM.FishTKdl2[3] - FishingToolkit("D0") / 3
)
```

**Uses:** `EtcBonus`, `FishingToolkit`  
**Reads:** `DNSM`  

### EXP

```
cache.DNSM.FishTKdl[4]
```

**Reads:** `DNSM`  

### POW

```
cache.DNSM.FishTKdl[6]
```

**Reads:** `DNSM`  

### SPEED

```
cache.DNSM.FishTKdl[5]
```

**Reads:** `DNSM`  
