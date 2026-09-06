# TaskStuff

7 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AvailableUnlocks](#availableunlocks)
- [MeritsGiven](#meritsgiven)
- [RecipesUnlockedNUM](#recipesunlockednum)
- [TaskPointREQ](#taskpointreq)
- [UnlockColumnsOpened](#unlockcolumnsopened)
- [UnlockPtsFORMULA](#unlockptsformula)
- [UnlockPtsOwned](#unlockptsowned)

---

### AvailableUnlocks

```python
cache.DNSM.taskppNum2 = 0
for index in range(7):
    cache.DNSM.taskppNum = index
    for index2 in range(len(save.Tasks[3][floor(cache.DNSM.taskppNum)])):
        if save.Tasks[3][floor(cache.DNSM.taskppNum)][index2] == 1:
            cache.DNSM.taskppNum2 += 1
return round(
    save.PixelHelperActor[6].ActorEvents_312._GenINFO[18]
    - cache.DNSM.taskppNum2
)
```

**Reads:** `DNSM`, `PixelHelperActor`, `Tasks`  

**Engine residue:** `engine-behavior`

### MeritsGiven

**Inputs:** `t`

```python
round(1 + floor(t / 5))
```

### RecipesUnlockedNUM

```python
cache.DNSM.taskppNum2 = 0
for index in range(7):
    cache.DNSM.taskppNum = index
    for index2 in range(len(save.Tasks[3][floor(cache.DNSM.taskppNum)])):
        if save.Tasks[3][floor(cache.DNSM.taskppNum)][index2] == 1:
            cache.DNSM.taskppNum2 += 1
return round(cache.DNSM.taskppNum2)
```

**Reads:** `DNSM`, `Tasks`  

### TaskPointREQ

**Inputs:** `t`

```python
if t == 1
    then round(TaskStuff("UnlockPtsFORMULA", save.PixelHelperActor[6].ActorEvents_312._GenINFO[18], "0"))
    else round(TaskStuff("UnlockPtsFORMULA", round(save.PixelHelperActor[6].ActorEvents_312._GenINFO[18]
      + 1), "0"))
```

**Uses:** `TaskStuff`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### UnlockColumnsOpened

```python
cache.DNSM.taskppNum3 = 1
for index in range(6):
    if round(save.PixelHelperActor[6].ActorEvents_312._GenINFO[20][index] - TaskStuff("RecipesUnlockedNUM", 0, "0")) <= 0
        and save.CurrenciesOwned.AnvilTabsOwned > index + 1:
        cache.DNSM.taskppNum3 += 1
return round(cache.DNSM.taskppNum3)
```

**Uses:** `TaskStuff`  
**Reads:** `CurrenciesOwned`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### UnlockPtsFORMULA

**Inputs:** `t`

```python
9 * t + (2 * max(0, t - 5) + (7 * max(0, t - 12) + 11 * max(0, t - 20))) + 1
```

### UnlockPtsOwned

```python
if TaskStuff("UnlockPtsFORMULA", 1, "0") > save.Tasks[4][0]:
    return 0
for index in range(150):
    cache.DNSM.taskppNum2 = -10
    cache.DNSM.taskppNum = 10 * (index + 1)
    if TaskStuff("UnlockPtsFORMULA", cache.DNSM.taskppNum, "0") > save.Tasks[4][0]:
        for index2 in range(10):
            if not (TaskStuff("UnlockPtsFORMULA", cache.DNSM.taskppNum - (index2 + 1), "0") > save.Tasks[4][0]):
                cache.DNSM.taskppNum2 = cache.DNSM.taskppNum - (index2 + 1)
                break
    if cache.DNSM.taskppNum2 > -1:
        break
return cache.DNSM.taskppNum2
```

**Uses:** `TaskStuff`  
**Reads:** `DNSM`, `Tasks`  
