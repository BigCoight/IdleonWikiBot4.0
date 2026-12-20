# Stuff2

28 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ActiveKillPerKill](#activekillperkill)
- [AFK_Hardmode](#afk_hardmode)
- [AFK_Hardmode_Reversal](#afk_hardmode_reversal)
- [AllDepthTOT](#alldepthtot)
- [CardsCollected](#cardscollected)
- [Celestial_KillsREQ](#celestial_killsreq)
- [Celestial_SkullDR](#celestial_skulldr)
- [Celestial_SkullsReq](#celestial_skullsreq)
- [Celestial_TargetName](#celestial_targetname)
- [CelestialSkullBonus](#celestialskullbonus)
- [CoinDropMulti](#coindropmulti)
- [GemRewardfromPetMart](#gemrewardfrompetmart)
- [GoldCapeVinesOwned](#goldcapevinesowned)
- [ManicDepthTOT](#manicdepthtot)
- [PetBonusTokensLeft](#petbonustokensleft)
- [PetBonusTokensOwned](#petbonustokensowned)
- [PetTournyPOW](#pettournypow)
- [PrimeKillroyTOT](#primekillroytot)
- [PurpleChestSlugsOwned](#purplechestslugsowned)
- [ResFund_BonTOT](#resfund_bontot)
- [ResFund_Bonuses](#resfund_bonuses)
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

### AFK_Hardmode

**Inputs:** `i`

```python
if i > 1 then 1 + pow(i - 1, 0.2) else 1
```

### AFK_Hardmode_Reversal

**Inputs:** `i`

```python
1 + pow(i - 1, 5)
```

### AllDepthTOT

```python
cache.DNSM.Stf2_DN = 0
for temp in range(len(save.Spelunk[47])):
    cache.DNSM.Stf2_DN += save.Spelunk[47][temp]
for temp in range(len(save.Spelunk[1])):
    cache.DNSM.Stf2_DN += save.Spelunk[1][temp]
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`, `Spelunk`  

### CardsCollected

**Inputs:** `i` (read, then reused as a counter)

```python
e = cache.DNSM
if cache.DNSM.UnqCardzCol is not set or i == -1:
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

### Celestial_KillsREQ

```python
1000000000000 * pow(1.2, save.OptionsListAccount[670])
```

**Reads:** `OptionsListAccount`  

### Celestial_SkullDR

```python
(10000 + min(30000, 5000 * save.OptionsListAccount[670]))
    * pow(1.15, save.OptionsListAccount[670])
```

**Reads:** `OptionsListAccount`  

### Celestial_SkullsReq

```python
round(
    1
    + save.OptionsListAccount[670]
    + 2 * floor(save.OptionsListAccount[670] / 10)
)
```

**Reads:** `OptionsListAccount`  

### Celestial_TargetName

**Inputs:** `i` (read, then reused as a counter)

```python
if cache.DNSM.CelSkl_T is not set or i == 1:
    cache.DNSM.Stf2_DN = 0
    cache.DNSM.Stf2_DN2 = 0
    cache.DNSM.CelSkl_T = "Nah"
    for index in range(len(CustomLists.DeathNoteMobs)):
        cache.DNSM.Stf2_DN2 = index
        for index2 in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM.Stf2_DN2)])):
            if save.OptionsListAccount[670] == round(cache.DNSM.Stf2_DN):
                cache.DNSM.CelSkl_T = CustomLists.DeathNoteMobs[floor(cache.DNSM.Stf2_DN2)][index2]
            cache.DNSM.Stf2_DN = round(cache.DNSM.Stf2_DN + 1)
return 1
```

**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`  

### CelestialSkullBonus

**Inputs:** `i`

```python
if i == 0:
    return max(1, 1 + 5 * save.OptionsListAccount[670] / 100)
elif i == 1:
    return max(1, 1 + (save.OptionsListAccount[670] - 19) / 100)
elif i == 2:
    return max(1, 1 + 3 * (save.OptionsListAccount[670] - 39) / 100)
else:
    return 1
```

**Reads:** `OptionsListAccount`  

### CoinDropMulti

```python
1 + Companions(38 = Balloonfish)
```

**Uses:** `Companions`  

### GemRewardfromPetMart

**Inputs:** `i`

```python
FirebaseStorage.makeRandom(round(i))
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
    + Summoning("EventShopOwned", 69, 0)
)
```

**Uses:** `Summoning`, `Thingies`  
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
    + min(1, save.OptionsListAccount[674])
)
```

**Reads:** `OptionsListAccount`  

### PetTournyPOW

**Inputs:** `i`, `n`

```python
if n == 1
    then CustomLists.CompanionDB[floor(i)][9]
    else CustomLists.CompanionDB[floor(i)][7]
```

**Reads:** `CustomLists`  

### PrimeKillroyTOT

```python
cache.DNSM.Stf2_DN = 0
s = keys(save.KRbest)
r = len(s)
temp = 0
while temp < r:
    if "SummzTrz" not in str((i = s[temp++])):
        cache.DNSM.Stf2_DN += save.KRbest[str(i)]
return round(cache.DNSM.Stf2_DN)
```

**Reads:** `DNSM`, `KRbest`  

**Engine residue:** `post-increment`, `uncounted-loop`

### PurpleChestSlugsOwned

```python
round(Summoning("EventShopOwned", 48, 0))
```

**Uses:** `Summoning`  

### ResFund_BonTOT

**Inputs:** `i`, `n`

```python
if cache.DNSM.ResFund_TOT is not set or i == -1:
    cache.DNSM.ResFund_TOT = []
    o = []
    cache.DNSM.ResFund_TOTcomp = o
    cache.DNSM.ResFund_TOTcomp.push(0)
    cache.DNSM.ResFund_TOTcomp.push(0)
    cache.DNSM.ResFund_TOTcomp.push(0)
    cache.DNSM.ResFund_TOTcomp.push(0)
    cache.DNSM.ResFund_TOTcomp.push(0)
    for temp in range(5):
        cache.DNSM.ResFund_TOT.push([])
        cache.DNSM.ResFnd_DN = temp
        r = 0
        while r < len(CustomLists.ResourceFundInfo[floor(cache.DNSM.ResFnd_DN)]):
            r += 1
            cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)].push(0)
    for temp in range(5):
        cache.DNSM.ResFnd_DN = temp
        for index in range(len(save.ResFund[floor(cache.DNSM.ResFnd_DN)])):
            if save.ResFund[floor(cache.DNSM.ResFnd_DN)][index] == 1:
                cache.DNSM.ResFund_TOT[floor(cache.DNSM.ResFnd_DN)][floor(CustomLists.ResourceFund[floor(cache.DNSM.ResFnd_DN)][index][3])] += Stuff2("ResFund_Bonuses", cache.DNSM.ResFnd_DN, index)
                cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)] = round(cache.DNSM.ResFund_TOTcomp[floor(cache.DNSM.ResFnd_DN)]
                  + 1)
return if i == -1 then 0 else cache.DNSM.ResFund_TOT[floor(i)][floor(n)]
```

**Uses:** `Stuff2`, `push`  
**Reads:** `CustomLists`, `DNSM`, `ResFund`  

**Engine residue:** `uncounted-loop`

### ResFund_Bonuses

**Inputs:** `i`, `n`

```python
CustomLists.ResourceFund[floor(i)][floor(n)][4]
```

**Reads:** `CustomLists`  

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
