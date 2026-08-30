# Stuff2

2 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CardsCollected](#cardscollected)
- [UniqueCardsInGame](#uniquecardsingame)

---

### CardsCollected

**Inputs:** `t` (read, then reused as a counter)

```python
n = cache.DNSM
if cache.DNSM.UnqCardzCol is not set or t == -1:
    cache.DNSM.UnqCardzCol = 0
    for index in range(len(CustomLists.CardStuff)):
        cache.DNSM.Stf2_DN1 = index
        for index2 in range(len(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)])):
            if "Blank" != CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0]:
                n = save.Cards[0]
                if str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0]) in save.Cards[0]:
                    n = save.Cards[0]
                    if n[str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0])] >= 1:
                        n = cache.DNSM
                        n.UnqCardzCol = round(cache.DNSM.UnqCardzCol + 1)
return cache.DNSM.UnqCardzCol
```

**Reads:** `Cards`, `CustomLists`, `DNSM`  

### UniqueCardsInGame

```python
if cache.DNSM.UnqCardzInGame is not set:
    cache.DNSM.UnqCardzInGame = 0
    for index in range(len(CustomLists.CardStuff)):
        cache.DNSM.Stf2_DN1 = index
        for index2 in range(len(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)])):
            if "Blank" != CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0]:
                cache.DNSM.UnqCardzInGame = round(cache.DNSM.UnqCardzInGame + 1)
return cache.DNSM.UnqCardzInGame
```

**Reads:** `CustomLists`, `DNSM`  
