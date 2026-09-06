# TowerStats

5 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [atkcd](#atkcd)
- [cost](#cost)
- [damage](#damage)
- [maxlv](#maxlv)
- [range](#range)

---

### atkcd

**Inputs:** `t`, `i`

```python
if t == 0 then floor(100 * max(1, 4.2
  - 2.65 * i / (i + 10))) / 100 else if t == 1 then floor(100
  * (5.15 - 3.2 * i / (i + 7))) / 100 else if t == 2 then floor(100
  * (6.4 - 3.7 * i / (i + 7))) / 100 else if t == 3 then max(1.6, floor(100
  * (7 - 3.5 * i / (i + 7))) / 100) else if t == 4 or t == 5 then floor(100
  * (10 - 3 * i / (i + 7)))
    / 100 else if t == 6
    then floor((10 - 3 * i / (i + 7))
      * (1 / (1 + (save.TowerInfo[floor(9 + t)] - 1)
      * CustomLists.TowerInfo[floor(9 + t)][2]
      / 100)) * 100) / 100 else if t == 7 then floor(100
      * (10 - 3 * i / (i + 7))) / 100 else if t == 8 then floor(100
      * (14 - 4 * i / (i + 7))) / 100 else 1
```

**Reads:** `CustomLists`, `TowerInfo`  

### cost

**Inputs:** `t`, `i`

```python
TowerInfo_entry2 = save.TowerInfo[floor(9 + t)]
TowerInfo_entry = CustomLists.TowerInfo[floor(9 + t)][3]
return if t == 0 then floor((2
  + 3 * i) * pow(1.57, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 1 then floor((3
  + 3.5 * i) * pow(1.58, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 2 then floor((4
  + 4 * i) * pow(1.61, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 3 then floor((4
  + 3 * i) * pow(1.5, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 4 then floor((5
  + 4 * i) * pow(1.63, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 5 then floor((2
  + 2 * i) * pow(1.55, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 6 then floor((6
  + 4.5 * i) * pow(1.6, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 7 then floor((10
  + 4.8 * i) * pow(1.63, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else if t == 8 then floor((15
  + 5 * i) * pow(1.65, i) * max(0.05, 1
  - (TowerInfo_entry2 - 1) * TowerInfo_entry
  / 100)) else 1
```

**Reads:** `CustomLists`, `TowerInfo`  

### damage

**Inputs:** `t`, `i`

```python
value = pow(1.2 - 0.193 * i / (20 + i), i)
TowerInfo_entry2 = save.TowerInfo[floor(9 + t)]
TowerInfo_entry = CustomLists.TowerInfo[floor(9 + t)][2]
cache.DNSM.TBtowDMGe = (1 + AtomCollider("AtomBonuses", 5, 0) / 100)
    * (
        1
        + max(
            0,
            save.Dream[7]
            * save.PixelHelperActor[7].ActorEvents_340._GenINFO[85] / 100
        )
    )
    * (1 + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][0][10][9] / 100)
if t == 0:
    cache.DNSM.TBtowDMGe *= i * pow(1.2 - 0.193 * i / (15 + i), i)
      * (1 + (TowerInfo_entry2 - 1) * TowerInfo_entry / 100)
elif t == 1:
    cache.DNSM.TBtowDMGe *= (2 + 1.4 * i * pow(1.23 - 0.225 * i / (20 + i), i))
      * (1 + (TowerInfo_entry2 - 1) * TowerInfo_entry / 100)
elif t == 2:
    cache.DNSM.TBtowDMGe = 3 * cache.DNSM.TBtowDMGe
      * i * pow(1.13 - 0.125 * i / (30 + i), i)
      * (1 + (TowerInfo_entry2 - 1) * TowerInfo_entry / 100)
elif t == 3:
    cache.DNSM.TBtowDMGe = 3 * cache.DNSM.TBtowDMGe * i
elif t == 4:
    cache.DNSM.TBtowDMGe *= (13 + 5 * i)
      * value * (1 + (TowerInfo_entry2 - 1) * TowerInfo_entry / 100)
elif t == 5:
    cache.DNSM.TBtowDMGe = 0
elif t == 6:
    cache.DNSM.TBtowDMGe = 2 * cache.DNSM.TBtowDMGe
      * i * value * (1 + (TowerInfo_entry2 - 1) * TowerInfo_entry / 100)
elif t == 7:
    cache.DNSM.TBtowDMGe *= (1 + i)
      * value * (1 + (TowerInfo_entry2 - 1) * TowerInfo_entry / 100)
elif t == 8:
    cache.DNSM.TBtowDMGe *= (8 + 2 * i) * value
return if cache.DNSM.TBtowDMGe < 1000000000
    then floor(cache.DNSM.TBtowDMGe)
    else cache.DNSM.TBtowDMGe
```

**Uses:** `AtomCollider`  
**Reads:** `CustomLists`, `DNSM`, `Dream`, `PixelHelperActor`, `TowerInfo`  

**Engine residue:** `engine-behavior`

### maxlv

**Inputs:** `t`

```python
if t in (0, 1, 2, 3, 4, 5, 6, 7, 8) then 5 else 1
```

### range

**Inputs:** `t`, `i`

```python
if t == 0 or t == 1 or t == 2 then floor(80 + 150 * i / (i + 7)) else if t == 3
    then floor(85 + 25 * i / (i + 7)
      + (save.TowerInfo[floor(9 + t)] - 1)
      * CustomLists.TowerInfo[floor(9 + t)][2]) else if t == 4 then floor(250
      + 150 * i / (i + 7)) else if t == 5
    then floor(
        250
        * (
            1
            + (save.TowerInfo[floor(9 + t)] - 1)
            * CustomLists.TowerInfo[floor(9 + t)][2] / 100
        )
    ) else if t == 6 or t == 7 then 275 else if t == 8
    then floor(
        50 + 25 * i / (i + 7)
        + (save.TowerInfo[floor(9 + t)] - 1) * CustomLists.TowerInfo[floor(9 + t)][2]
    ) else 1
```

**Reads:** `CustomLists`, `TowerInfo`  
