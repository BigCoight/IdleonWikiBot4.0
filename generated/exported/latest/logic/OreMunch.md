# OreMunch

9 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CanWeAfford](#canweafford)
- [CostQTY](#costqty)
- [CostReduxPerRank](#costreduxperrank)
- [CostType](#costtype)
- [EXP_perHR](#exp_perhr)
- [ExpReq](#expreq)
- [RankREQ_forBonus](#rankreq_forbonus)
- [TotalCostRedux](#totalcostredux)
- [UpgBonus](#upgbonus)

---

### CanWeAfford

**Inputs:** `t` (read, then reused as a counter), `i`

```python
if save.Research[19][round(2 * t)] >= OreMunch("RankREQ_forBonus", i, t):
    t = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED[("Ore"
      + OreMunch("CostType", t, i))] >= OreMunch("CostQTY", t, i)
else:
    t = false
return if t then 1 else 0
```

**Uses:** `OreMunch`  
**Reads:** `PixelHelperActor`, `Research`  

**Engine residue:** `engine-behavior`

### CostQTY

**Inputs:** `t`, `i`

```python
OreMunch("TotalCostRedux", t, 0)
    * CustomLists.OreMunch[floor(t)][floor(i)][1]
    * pow(
        CustomLists.OreMunch[floor(t)][floor(i)][2],
        save.Research[20][round(5 * t + i)]
    )
```

**Uses:** `OreMunch`  
**Reads:** `CustomLists`, `Research`  

### CostReduxPerRank

```python
1 + OreMunch("UpgBonus", 1, 1)
```

**Uses:** `OreMunch`  

### CostType

**Inputs:** `t`, `i`

```python
round(2 * t + 1 + floor(i / 3))
```

### EXP_perHR

```python
(1 + Companions(179 = Ore Muncher) / 100)
    * (1 + ArcadeBonus(76 = }x Ore Muncher EXP) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 210, 0) / 100)
    * (
        1
        + (
            OreMunch("UpgBonus", 0, 1)
            + OreMunch("UpgBonus", 2, 1)
            + OreMunch("UpgBonus", 4, 1)
            + OreMunch("UpgBonus", 6, 1)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `Companions`, `OreMunch`, `ResearchStuff`  

### ExpReq

**Inputs:** `t`

```python
pow(save.Research[19][round(2 * t)], 2)
  + (5 * pow(1.12, save.Research[19][round(2 * t)])
  + 3 * save.Research[19][round(2 * t)])
```

**Reads:** `Research`  

### RankREQ_forBonus

**Inputs:** `t`

```python
if t == 2 then 5 else if t == 3 then 15 else if t == 4 then 25 else 0
```

### TotalCostRedux

**Inputs:** `t`

```python
max(
    0.001, 1
    / (
        1
        + save.Research[19][round(2 * t)]
        * OreMunch("CostReduxPerRank", t, 0) / 100
    )
    * (1 / (1 + OreMunch("UpgBonus", 3, 1) / 100))
    * (1 / (1 + OreMunch("UpgBonus", 5, 1) / 100))
    * (1 / (1 + 2 * Summoning("EventShopOwned", 70, 0)))
)
```

**Uses:** `OreMunch`, `Summoning`  
**Reads:** `Research`  

### UpgBonus

**Inputs:** `t`, `i`

```python
CustomLists.OreMunch[floor(t)][floor(i)][3]
    * save.Research[20][round(5 * t + i)]
```

**Reads:** `CustomLists`, `Research`  
