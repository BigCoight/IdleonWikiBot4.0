# GuildSorting

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GuildSorting](#guildsorting)

---

### GuildSorting

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
PixelHelperActor_entry = save.PixelHelperActor[6]
if e == 0:
    return if PixelHelperActor_entry.ActorEvents_312._DummyList2[6] < PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][6] then 1 else 0
if e == 1:
    return if PixelHelperActor_entry.ActorEvents_312._DummyList2[6] >= PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][6] then 1 else 0
if e == 2 or e == 3:
    cache.DNSM.SortingG1 = PixelHelperActor_entry.ActorEvents_312._DummyList2[0]
    i = PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][0]
    cache.DNSM.SortingG2 = i
    if str(cache.DNSM.SortingG1).toLowerCase().charAt(0) in save.Number2Letter:
        i = save.Number2Letter.indexOf(str(cache.DNSM.SortingG1).toLowerCase().charAt(0))
    else:
        i = CustomLists.Num.indexOf(str(cache.DNSM.SortingG1).charAt(0))
    cache.DNSM.SortingG1 = i
    if str(cache.DNSM.SortingG2).toLowerCase().charAt(0) in save.Number2Letter:
        i = save.Number2Letter.indexOf(str(cache.DNSM.SortingG2).toLowerCase().charAt(0))
    else:
        i = CustomLists.Num.indexOf(str(cache.DNSM.SortingG2).charAt(0))
    cache.DNSM.SortingG2 = i
    if e == 2:
        return if cache.DNSM.SortingG1 < cache.DNSM.SortingG2 then 1 else 0
    elif cache.DNSM.SortingG1 >= cache.DNSM.SortingG2:
        return 1
    else:
        return 0
if e == 4:
    return if PixelHelperActor_entry.ActorEvents_312._DummyList2[3] >= PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][3] then 1 else 0
elif e == 5:
    return if PixelHelperActor_entry.ActorEvents_312._DummyList2[3] < PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][3] then 1 else 0
elif e == 6:
    return if PixelHelperActor_entry.ActorEvents_312._DummyList2[4] >= PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][4] then 1 else 0
elif e == 7:
    return if PixelHelperActor_entry.ActorEvents_312._DummyList2[4] < PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][4] then 1 else 0
elif e == 8:
    return if PixelHelperActor_entry.ActorEvents_312._DummyList2[5] >= PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList)
      - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][5] then 1 else 0
elif e == 9
    and PixelHelperActor_entry.ActorEvents_312._DummyList2[5] < PixelHelperActor_entry.ActorEvents_312._GenINFO[55][floor(PixelHelperActor_entry.ActorEvents_312._DummyList[round(len(PixelHelperActor_entry.ActorEvents_312._DummyList) - (PixelHelperActor_entry.ActorEvents_312._DummyRepeatIndex2 + 1))])][5]:
    return 1
else:
    return 0
```

**Uses:** `charAt`, `indexOf`, `toLowerCase`  
**Reads:** `CustomLists`, `DNSM`, `Number2Letter`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`
