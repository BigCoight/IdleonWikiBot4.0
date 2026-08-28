# TaskStuff

6 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AvailableUnlocks](#availableunlocks)
- [MeritsGiven](#meritsgiven)
- [RecipesUnlockedNUM](#recipesunlockednum)
- [TaskPointREQ](#taskpointreq)
- [UnlockColumnsOpened](#unlockcolumnsopened)
- [UnlockPtsOwned](#unlockptsowned)

---

### AvailableUnlocks

```
cache.DNSM.taskppNum2 = 0
for t in range(7):
    cache.DNSM.taskppNum = t
    for s in range(len(save.Tasks[3][floor(cache.DNSM.taskppNum)])):
        if (save.Tasks[3][floor(cache.DNSM.taskppNum)][s] == 1):
            cache.DNSM.taskppNum2 += 1
return round(
    n.__cast(save.PixelHelperActor[6].behaviors.getBehavior("ActorEvents_312"), jb)._GenINFO[18]
    - cache.DNSM.taskppNum2
)
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DNSM`, `PixelHelperActor`, `Tasks`  

**Engine residue:** `engine-behavior`, `engine-cast`

### MeritsGiven

**Inputs:** `t`

```
round(1 + floor(t / 5))
```

### RecipesUnlockedNUM

```
cache.DNSM.taskppNum2 = 0
for t in range(7):
    cache.DNSM.taskppNum = t
    for s in range(len(save.Tasks[3][floor(cache.DNSM.taskppNum)])):
        if save.Tasks[3][floor(cache.DNSM.taskppNum)][s] == 1:
            cache.DNSM.taskppNum2 += 1
return round(cache.DNSM.taskppNum2)
```

**Reads:** `DNSM`, `Tasks`  

### TaskPointREQ

**Inputs:** `t`

```
if t == 1 then round(TaskStuff("UnlockPtsFORMULA", n.__cast(save.PixelHelperActor[6].behaviors.getBehavior("ActorEvents_312"), jb)._GenINFO[18], "0"))
    else round(TaskStuff("UnlockPtsFORMULA", round(n.__cast(save.PixelHelperActor[6].behaviors.getBehavior("ActorEvents_312"), jb)._GenINFO[18]
      + 1), "0"))
```

**Uses:** `TaskStuff`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### UnlockColumnsOpened

```
cache.DNSM.taskppNum3 = 1
for t in range(6):
    if round(
        n.__cast(save.PixelHelperActor[6].behaviors.getBehavior("ActorEvents_312"), jb)._GenINFO[20][t]
        - TaskStuff("RecipesUnlockedNUM", 0, "0")
    ) <= 0 and save.CurrenciesOwned.AnvilTabsOwned > t + 1:
        cache.DNSM.taskppNum3 += 1
return round(cache.DNSM.taskppNum3)
```

**Uses:** `TaskStuff`, `__cast`, `getBehavior`  
**Reads:** `CurrenciesOwned`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### UnlockPtsOwned

```
if (TaskStuff("UnlockPtsFORMULA", 1, "0") > save.Tasks[4][0]):
    return 0
for t in range(150):
    cache.DNSM.taskppNum2 = -10
    cache.DNSM.taskppNum = 10 * (t + 1)
    if TaskStuff("UnlockPtsFORMULA", cache.DNSM.taskppNum, "0") > save.Tasks[4][0]:
        for s in range(10):
            if !(TaskStuff("UnlockPtsFORMULA", cache.DNSM.taskppNum
              - (s + 1), "0") > save.Tasks[4][0]):
                cache.DNSM.taskppNum2 = cache.DNSM.taskppNum - (s + 1)
                break
    if (cache.DNSM.taskppNum2 > -1):
        break
return cache.DNSM.taskppNum2
```

**Uses:** `TaskStuff`  
**Reads:** `DNSM`, `Tasks`  
