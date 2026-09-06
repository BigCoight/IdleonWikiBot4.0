# Stuff2

9 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CardsCollected](#cardscollected)
- [CoinDropMulti](#coindropmulti)
- [GemRewardfromPetMart](#gemrewardfrompetmart)
- [PetBonusTokensLeft](#petbonustokensleft)
- [PetBonusTokensOwned](#petbonustokensowned)
- [PetTournyPOW](#pettournypow)
- [PurpleChestSlugsOwned](#purplechestslugsowned)
- [SupernovaStocked](#supernovastocked)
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

### CoinDropMulti

```python
1 + Companions(38 = Balloonfish)
```

**Uses:** `Companions`  

### GemRewardfromPetMart

**Inputs:** `t`

```python
FirebaseStorage.makeRandom(round(t)), n = r, round(cache.DNSM.Stf2_DN)
cache.DNSM, r = r, round(cache.DNSM.Stf2_DN)
FirebaseStorage.getRandom(), n.Stf2_DN = r, round(cache.DNSM.Stf2_DN)
r, n = r, round(cache.DNSM.Stf2_DN)
cache.DNSM, r = r, round(cache.DNSM.Stf2_DN)
min(500, min(150, max(10, 10 + (floor(130 * pow(cache.DNSM.Stf2_DN, 10)) + 10 * cache.DNSM.Stf2_DN)))
  * FirebaseStorage.getServerVarLoad("GemPM_x")), n.Stf2_DN = r, round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`  

### PetBonusTokensLeft

```python
if "" != save.OptionsListAccount[606]
    then round(
        Stuff2("PetBonusTokensOwned", 0, 0)
        - len(str(save.OptionsListAccount[606]).split(","))
    )
    else round(Stuff2("PetBonusTokensOwned", 0, 0))
```

**Uses:** `Stuff2`, `split`  
**Reads:** `OptionsListAccount`  

### PetBonusTokensOwned

```python
round(
    min(1, save.OptionsListAccount[605])
    + min(1, save.OptionsListAccount[615])
)
```

**Reads:** `OptionsListAccount`  

### PetTournyPOW

**Inputs:** `t`, `i`

```python
if i == 1
    then CustomLists.CompanionDB[floor(t)][9]
    else CustomLists.CompanionDB[floor(t)][7]
```

**Reads:** `CustomLists`  

### PurpleChestSlugsOwned

```python
round(Summoning("EventShopOwned", 48, 0))
```

**Uses:** `Summoning`  

### SupernovaStocked

```python
floor(min(2, 1 + floor(save.ServerGemsReceived / 50000)))
```

**Reads:** `ServerGemsReceived`  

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
