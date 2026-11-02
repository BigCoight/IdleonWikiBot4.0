# Stuff2

19 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ActiveKillPerKill](#activekillperkill)
- [AllDepthTOT](#alldepthtot)
- [CardsCollected](#cardscollected)
- [CoinDropMulti](#coindropmulti)
- [GemRewardfromPetMart](#gemrewardfrompetmart)
- [GoldCapeVinesOwned](#goldcapevinesowned)
- [ManicDepthTOT](#manicdepthtot)
- [PetBonusTokensLeft](#petbonustokensleft)
- [PetBonusTokensOwned](#petbonustokensowned)
- [PetTournyPOW](#pettournypow)
- [PrimeKillroyTOT](#primekillroytot)
- [PurpleChestSlugsOwned](#purplechestslugsowned)
- [SigilLvTOT](#sigillvtot)
- [SumStoneBossTOT](#sumstonebosstot)
- [SupernovaStocked](#supernovastocked)
- [TotalArtifactsFound](#totalartifactsfound)
- [TotalOpalsEarned](#totalopalsearned)
- [TotalPaletteLV](#totalpalettelv)
- [UniqueCardsInGame](#uniquecardsingame)

---

### ActiveKillPerKill

```python
(1 + Summoning("VaultUpgBonus", 43, 0) / 100)
    * (
        ArbitraryCode("KillPerKill")
        + cache.DNSM.AlchVials.MultiKillPlay / 100
    )
```

**Uses:** `ArbitraryCode`, `Summoning`  
**Reads:** `DNSM`  

**Follows on to:** [KillPerKill](ArbitraryCode.md#killperkill)

### AllDepthTOT

```python
cache.DNSM.Stf2_DN = 0
for n in range(len(save.Spelunk[47])):
    cache.DNSM.Stf2_DN += save.Spelunk[47][n]
for n in range(len(save.Spelunk[1])):
    cache.DNSM.Stf2_DN += save.Spelunk[1][n]
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`, `Spelunk`  

### CardsCollected

**Inputs:** `t` (read, then reused as a counter)

```python
e = cache.DNSM
if cache.DNSM.UnqCardzCol is not set or t == -1:
    cache.DNSM.UnqCardzCol = 0
    for index in range(len(CustomLists.CardStuff)):
        cache.DNSM.Stf2_DN1 = index
        for index2 in range(len(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)])):
            if "Blank" != CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0]:
                e = save.Cards[0]
                if str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0]) in save.Cards[0]:
                    e = save.Cards[0]
                    if e[str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0])] >= 1:
                        e = cache.DNSM
                        e.UnqCardzCol = round(cache.DNSM.UnqCardzCol + 1)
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
FirebaseStorage.makeRandom(round(t))
cache.DNSM.Stf2_DN = FirebaseStorage.getRandom()
cache.DNSM.Stf2_DN = min(
    500,
    min(
        150,
        max(
            10, 10
            + floor(130 * pow(cache.DNSM.Stf2_DN, 10))
            + 10 * cache.DNSM.Stf2_DN
        )
    )
    * FirebaseStorage.getServerVarLoad("GemPM_x")
)
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`  

### GoldCapeVinesOwned

```python
round(
    1
    + save.OptionsListAccount[669]
    + 3 * Thingies("Have_ban_o", 0, 0)
)
```

**Uses:** `Thingies`  
**Reads:** `OptionsListAccount`  

### ManicDepthTOT

```python
cache.DNSM.Stf2_DN = 0
for index in range(len(save.Spelunk[1])):
    cache.DNSM.Stf2_DN += save.Spelunk[47][index]
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`, `Spelunk`  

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

### PrimeKillroyTOT

```python
cache.DNSM.Stf2_DN = 0
t = keys(save.KRbest)
i = len(t)
n = 0
while n < i:
    if "SummzTrz" not in str((s = t[n++])):
        cache.DNSM.Stf2_DN += save.KRbest[str(s)]
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`, `KRbest`  

**Engine residue:** `post-increment`, `uncounted-loop`

### PurpleChestSlugsOwned

```python
round(Summoning("EventShopOwned", 48, 0))
```

**Uses:** `Summoning`  

### SigilLvTOT

```python
cache.DNSM.Stf2_DN = 0
for index in range(ceil(len(save.CauldronP2W[4]) / 2)):
    cache.DNSM.Stf2_DN += (save.CauldronP2W[4][1 + 2 * index] + 1)
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `CauldronP2W`, `DNSM`  

### SumStoneBossTOT

```python
cache.DNSM.Stf2_DN = 0
cache.DNSM.Stf2_DN += Thingies("SumStoneTrialz", 0, 0)
cache.DNSM.Stf2_DN += Thingies("SumStoneTrialz", 1, 0)
cache.DNSM.Stf2_DN += Thingies("SumStoneTrialz", 2, 0)
cache.DNSM.Stf2_DN += Thingies("SumStoneTrialz", 3, 0)
cache.DNSM.Stf2_DN += Thingies("SumStoneTrialz", 4, 0)
cache.DNSM.Stf2_DN += Thingies("SumStoneTrialz", 5, 0)
cache.DNSM.Stf2_DN += Thingies("SumStoneTrialz", 6, 0)
return round(cache.DNSM.Stf2_DN)
```

**Uses:** `Thingies`  
**Reads:** `DNSM`  

### SupernovaStocked

```python
floor(min(1, 1 + floor(save.ServerGemsReceived / 50000)))
```

**Reads:** `ServerGemsReceived`  

### TotalArtifactsFound

```python
cache.DNSM.Stf2_DN = 0
for index in range(len(save.Sailing[3])):
    cache.DNSM.Stf2_DN += max(0, save.Sailing[3][index])
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`, `Sailing`  

### TotalOpalsEarned

```python
cache.DNSM.Stf2_DN = round(
    save.GemItemsPurchased[5]
    + Summoning("GrimoireUpgBonus", 11, 0)
    + 25 * Companions(13 = Samurai Guardian)
    + Windwalker("CompassBonus", 52, 0)
    + floor(
        Thingies("EmperorBon", 3, 0)
        + Holes("B_UPG", 102, 1)
    )
    + ArcaneType("ArcaneUpgBonus", 25, 0)
    + SushiStuff("RoG_BonusQTY", 56, 0)
)
for index in range(len(save.Holes[7])):
    cache.DNSM.Stf2_DN = round(
        cache.DNSM.Stf2_DN
        + save.Holes[7][index]
    )
return round(cache.DNSM.Stf2_DN)
```

**Uses:** `ArcaneType`, `Companions`, `Holes`, `Summoning`, `SushiStuff`, `Thingies`, `Windwalker`  
**Reads:** `DNSM`, `GemItemsPurchased`, `Holes`  

### TotalPaletteLV

```python
cache.DNSM.Stf2_DN = 0
for index in range(len(save.Spelunk[9])):
    cache.DNSM.Stf2_DN += save.Spelunk[9][index]
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`, `Spelunk`  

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
