# Holes2

68 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CanWeAfford_Fountain](#canweafford_fountain)
- [CanWeAfford_FountainUPG](#canweafford_fountainupg)
- [CanWeAfford_Marbleize](#canweafford_marbleize)
- [CanWeAffordTemple](#canweaffordtemple)
- [CanWeBreakAll](#canwebreakall)
- [CanWeBUY_Marbleize](#canwebuy_marbleize)
- [Cglunko_AFKgains](#cglunko_afkgains)
- [Cglunko_Bdig](#cglunko_bdig)
- [Cglunko_DoublePickup](#cglunko_doublepickup)
- [Cglunko_DR](#cglunko_dr)
- [Cglunko_MKbase](#cglunko_mkbase)
- [Cglunko_MKtier](#cglunko_mktier)
- [Cglunko_Pdig](#cglunko_pdig)
- [Cglunko_Respawn](#cglunko_respawn)
- [Cglunko_upgBon](#cglunko_upgbon)
- [Cglunko_upgCost](#cglunko_upgcost)
- [Cost_FountainUPG](#cost_fountainupg)
- [Fount_CurrencyALLmulti](#fount_currencyallmulti)
- [Fount_CurrencyBaseValue](#fount_currencybasevalue)
- [Fount_CurrencyKEEP](#fount_currencykeep)
- [Fount_CurrencyTotValue](#fount_currencytotvalue)
- [Fount_DesireMulti](#fount_desiremulti)
- [Fount_DuckChance](#fount_duckchance)
- [Fount_DuckMulti](#fount_duckmulti)
- [Fount_GenerateCoin](#fount_generatecoin)
- [Fount_LuckyCoinChance](#fount_luckycoinchance)
- [Fount_LuckyCoinValue](#fount_luckycoinvalue)
- [Fount_LuckyCoinValuePER](#fount_luckycoinvalueper)
- [Fount_MarbleizeCost](#fount_marbleizecost)
- [Fount_MarblePerFill](#fount_marbleperfill)
- [Fount_RoyalChance](#fount_royalchance)
- [Fount_RoyalMulti](#fount_royalmulti)
- [Fount_SpaceXY](#fount_spacexy)
- [Fountain_BonTOT](#fountain_bontot)
- [Fountain_MarbleBon](#fountain_marblebon)
- [Fountain_MarbleBonNEXT](#fountain_marblebonnext)
- [Fountain_OpalCost](#fountain_opalcost)
- [Fountain_UpgUnlocked](#fountain_upgunlocked)
- [Fountain_WatersOwned](#fountain_watersowned)
- [FountainBar_ActiveSpdMulti](#fountainbar_activespdmulti)
- [FountainBar_DoWeHave](#fountainbar_dowehave)
- [FountainBar_REQ](#fountainbar_req)
- [FountainBar_Speed](#fountainbar_speed)
- [Gambit_SummoningDoublersLeft](#gambit_summoningdoublersleft)
- [GambitBonuses](#gambitbonuses)
- [GambitChallengeUnlocked](#gambitchallengeunlocked)
- [GambitPts](#gambitpts)
- [GambitPTSmulti](#gambitptsmulti)
- [GambitPtsREQ](#gambitptsreq)
- [HolezBucketGoldMult](#holezbucketgoldmult)
- [HolezBucketGoldOwned](#holezbucketgoldowned)
- [JarCollectibleBonus](#jarcollectiblebonus)
- [JarRupieTypeGiven](#jarrupietypegiven)
- [LeastOpalsInVillager](#leastopalsinvillager)
- [MaxCoinz](#maxcoinz)
- [MaxStackSize](#maxstacksize)
- [SpacesOwned](#spacesowned)
- [StudyBolaiaBonuses](#studybolaiabonuses)
- [StudyReqForBolaia](#studyreqforbolaia)
- [TempleExtraTorches](#templeextratorches)
- [TempleTorchBonuses](#templetorchbonuses)
- [TempleTorchCost](#templetorchcost)
- [W_attempts](#w_attempts)
- [W_attemptsGainPerRound](#w_attemptsgainperround)
- [W_instamatches](#w_instamatches)
- [W_timePerMatch](#w_timepermatch)
- [Wisdom_OpalRewardChanceDEC](#wisdom_opalrewardchancedec)
- [XtraMushKillz](#xtramushkillz)

---

### CanWeAfford_Fountain

```python
if save.Holes[9][round(30 + min(9, floor(save.Holes[7][15]
  / 5)))] >= Holes("Fountain_OpalCost", 0, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### CanWeAfford_FountainUPG

**Inputs:** `t`, `i`

```python
if save.Holes[9][round(30 + CustomLists.HoleFountUPG[floor(t)][floor(i)][3])] >= Holes2("Cost_FountainUPG", t, i) then 1 else 0
```

**Uses:** `Holes2`  
**Reads:** `CustomLists`, `Holes`  

### CanWeAfford_Marbleize

**Inputs:** `t`, `i`

```python
if save.Holes[11][81] >= Holes2("Fount_MarbleizeCost", t, i) then 1 else 0
```

**Uses:** `Holes2`  
**Reads:** `Holes`  

### CanWeAffordTemple

**Inputs:** `t`

```python
if save.Holes[11][56] >= Holes("TempleTorchCost", t, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### CanWeBreakAll

```python
if Holes("B_UPG", 69, 1) == 1 then 1 else 0
```

**Uses:** `Holes`  

### CanWeBUY_Marbleize

**Inputs:** `t`, `i`

```python
if t + ("temp" + i) in CustomLists.HolesInfo[76 = Holes2] then 0 else 1
```

**Reads:** `CustomLists`  

### Cglunko_AFKgains

```python
(
    10
    + Holes2("Cglunko_upgBon", 8, 0)
    + Holes2("Cglunko_upgBon", 13, 0)
) / 100
```

**Uses:** `Holes2`  

### Cglunko_Bdig

```python
ceil(getLOG(save.OptionsListAccount[654]))
  + (ceil(getLOG(save.OptionsListAccount[655]))
  + (ceil(getLOG(save.OptionsListAccount[656]))
  + (ceil(getLOG(save.OptionsListAccount[657]))
  + (ceil(getLOG(save.OptionsListAccount[658])) + ceil(getLOG(save.OptionsListAccount[659]))))))
```

**Uses:** `getLOG`  
**Reads:** `OptionsListAccount`  

### Cglunko_DoublePickup

```python
min(
    (
        Holes("B_UPG", 101, 10)
        + Holes("B_UPG", 103, 10)
        + Holes("B_UPG", 105, 10)
    ) / 100, 3
)
```

**Uses:** `Holes`  

### Cglunko_DR

```python
(
    1
    + (
        Holes2("Cglunko_upgBon", 1, 0)
        + Holes2("Cglunko_upgBon", 17, 0)
        + Holes2("Cglunko_upgBon", 21, 0)
    ) / 100
)
    * (1 + Holes2("Cglunko_upgBon", 3, 0) / 100)
    * (1 + Holes2("Cglunko_upgBon", 12, 0) / 100)
    * (
        1
        + Holes2("Cglunko_upgBon", 10, 0)
        * Holes2("Cglunko_Bdig", 0, 0) / 100
    )
    * (
        1
        + Holes2("Cglunko_upgBon", 22, 0)
        * Holes2("Cglunko_Pdig", 0, 0) / 100
    )
    * (
        1
        + Holes2("Cglunko_upgBon", 4, 0)
        * ceil(getLOG(save.OptionsListAccount[668])) / 100
    )
    * (
        1
        + Holes2("Cglunko_upgBon", 18, 0)
        * ceil(getLOG(save.OptionsListAccount[200])) / 100
    )
```

**Uses:** `Holes2`, `getLOG`  
**Reads:** `OptionsListAccount`  

### Cglunko_MKbase

```python
Holes2("Cglunko_upgBon", 15, 0)
```

**Uses:** `Holes2`  

### Cglunko_MKtier

```python
Holes2("Cglunko_upgBon", 6, 0)
```

**Uses:** `Holes2`  

### Cglunko_Pdig

```python
ceil(getLOG(save.OptionsListAccount[660]))
  + (ceil(getLOG(save.OptionsListAccount[661]))
  + (ceil(getLOG(save.OptionsListAccount[662]))
  + (ceil(getLOG(save.OptionsListAccount[663]))
  + (ceil(getLOG(save.OptionsListAccount[664])) + ceil(getLOG(save.OptionsListAccount[665]))))))
```

**Uses:** `getLOG`  
**Reads:** `OptionsListAccount`  

### Cglunko_Respawn

```python
Holes2("Cglunko_upgBon", 2, 0)
```

**Uses:** `Holes2`  

### Cglunko_upgBon

**Inputs:** `t`

```python
save.OptionsListAccount[round(630 + t)]
    * CustomLists.RandoListo2[13 = Cglunko_upgBon][floor(t)]
```

**Reads:** `CustomLists`, `OptionsListAccount`  

### Cglunko_upgCost

**Inputs:** `t`

```python
cache.DNSM.Cglunko_upgCost = (
    pow(
        CustomLists.RandoListo2[14 = Cglunko_upgCost][floor(t)],
        save.OptionsListAccount[round(630 + t)]
    )
    + save.OptionsListAccount[round(630 + t)]
)
    * (1 / (1 + Holes2("Cglunko_upgBon", 7, 0) / 100))
if t % 2 == 1:
    cache.DNSM.Cglunko_upgCost = 5 * cache.DNSM.Cglunko_upgCost
if round(save.OptionsListAccount[604]) < Holes("StudyBolaiaBonuses", 17, 0):
    cache.DNSM.Cglunko_upgCost = 0.85 * cache.DNSM.Cglunko_upgCost
return if cache.DNSM.Cglunko_upgCost < 1000000
    then floor(max(1, cache.DNSM.Cglunko_upgCost))
    else cache.DNSM.Cglunko_upgCost
```

**Uses:** `Holes`, `Holes2`  
**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`  

### Cost_FountainUPG

**Inputs:** `t`, `i`

```python
FountainUpgradeLevels_entry = save.Holes[31 = Fountain upgrade levels][floor(t)][floor(i)]
HoleFountUPG_entry = CustomLists.HoleFountUPG[floor(t)][floor(i)][4]
return if HoleFountUPG_entry == 1 then (FountainUpgradeLevels_entry
  + HoleFountUPG_entry)
    * pow(CustomLists.HoleFountUPG[floor(t)][floor(i)][5], FountainUpgradeLevels_entry) else HoleFountUPG_entry
    * pow(CustomLists.HoleFountUPG[floor(t)][floor(i)][5], FountainUpgradeLevels_entry)
```

**Reads:** `CustomLists`, `Holes`  

### Fount_CurrencyALLmulti

```python
(1 + Holes2("Fountain_BonTOT", 0, 0) / 100)
    * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100)
    * (
        1
        + (
            Holes2("Fountain_BonTOT", 0, 1)
            + Holes2("Fountain_BonTOT", 1, 1)
            + Holes2("Fountain_BonTOT", 2, 1)
            + Holes2("Fountain_BonTOT", 1, 12)
        ) / 100
    )
    * max(
        1,
        Holes("B_UPG", 94, 1)
        * pow(1.1, save.Holes[11][7])
    )
    * (1 + Holes2("Fountain_BonTOT", 1, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 2, 0) / 100)
    * (1 + 25 * Holes("CosmoBonusQTY", 0, 4) / 100)
    * (1 + Holes("LampBonuses", 99, 0) / 400)
    * (1 + Holes("MeasurementBonusTOTAL", 16, 0) / 100)
    * (1 + Holes("BellBonuss", 6, 0) / 100)
```

**Uses:** `Holes`, `Holes2`  
**Reads:** `Holes`  

### Fount_CurrencyBaseValue

**Inputs:** `t`

```python
if t == 0 then 1 + Holes2("Fountain_BonTOT", 0, 2)
    * (1 + Holes2("Fountain_BonTOT", 0, 2) / 100)
    * (
        1
        + getLOG(save.Holes[9][3])
        * Holes2("Fountain_BonTOT", 0, 19) / 100
    ) else if t == 1
    then 1 + Holes2("Fountain_BonTOT", 0, 3)
    * (1 + Holes2("Fountain_BonTOT", 0, 5) / 100)
    * (
        1
        + getLOG(save.Holes[9][3])
        * Holes2("Fountain_BonTOT", 0, 19) / 100
    ) else if t == 2
    then 1 + Holes2("Fountain_BonTOT", 0, 4)
    * (1 + Holes2("Fountain_BonTOT", 0, 6) / 100)
    * (
        1
        + getLOG(save.Holes[9][3])
        * Holes2("Fountain_BonTOT", 0, 19) / 100
    ) else if t == 3
    then 1 + Holes2("Fountain_BonTOT", 1, 2)
    * (1 + Holes2("Fountain_BonTOT", 0, 7) / 100)
    * (
        1
        + getLOG(save.Holes[9][16])
        * Holes2("Fountain_BonTOT", 1, 19) / 100
    ) else if t == 4
    then 1 + Holes2("Fountain_BonTOT", 1, 3)
    * (1 + Holes2("Fountain_BonTOT", 1, 5) / 100)
    * (
        1
        + getLOG(save.Holes[9][16])
        * Holes2("Fountain_BonTOT", 1, 19) / 100
    ) else if t == 5
    then 1 + Holes2("Fountain_BonTOT", 1, 4)
    * (1 + Holes2("Fountain_BonTOT", 1, 6) / 100)
    * (
        1
        + getLOG(save.Holes[9][16])
        * Holes2("Fountain_BonTOT", 1, 19) / 100
    ) else if t == 6
    then 1 + Holes2("Fountain_BonTOT", 2, 2)
    * (1 + Holes2("Fountain_BonTOT", 1, 7) / 100)
    * (
        1
        + getLOG(save.Holes[9][20])
        * Holes2("Fountain_BonTOT", 2, 19) / 100
    ) else if t == 7
    then 1 + Holes2("Fountain_BonTOT", 2, 3)
    * (1 + Holes2("Fountain_BonTOT", 2, 5) / 100)
    * (
        1
        + getLOG(save.Holes[9][20])
        * Holes2("Fountain_BonTOT", 2, 19) / 100
    ) else if t == 8
    then 1 + Holes2("Fountain_BonTOT", 2, 4)
    * (1 + Holes2("Fountain_BonTOT", 2, 6) / 100)
    * (
        1
        + getLOG(save.Holes[9][20])
        * Holes2("Fountain_BonTOT", 2, 19) / 100
    )
    else 1 + Holes2("Fountain_BonTOT", 2, 7) / 100
```

**Uses:** `Holes2`, `getLOG`  
**Reads:** `Holes`  

### Fount_CurrencyKEEP

```python
0.1 + Holes2("Fountain_BonTOT", 0, 8)
    / (100 + Holes2("Fountain_BonTOT", 0, 8)) * 0.5
```

**Uses:** `Holes2`  

### Fount_CurrencyTotValue

**Inputs:** `t`

```python
if t == save.Holes[11][82] then if t >= 6
    then pow(
        Holes2("Fount_DesireMulti", 0, 0)
        * Holes2("Fount_CurrencyBaseValue", t, 0)
        * Holes2("Fount_CurrencyALLmulti", 0, 0), 0.5
    )
    * Holes2("Fount_LuckyCoinValue", t, 0)
    * Holes2("Fount_DuckMulti", 0, 0)
    else Holes2("Fount_DesireMulti", 0, 0)
    * Holes2("Fount_CurrencyBaseValue", t, 0)
    * Holes2("Fount_CurrencyALLmulti", 0, 0)
    * Holes2("Fount_LuckyCoinValue", t, 0)
    * Holes2("Fount_DuckMulti", 0, 0) else if t >= 6
    then pow(
        Holes2("Fount_DesireMulti", 0, 0)
        * Holes2("Fount_CurrencyBaseValue", t, 0)
        * Holes2("Fount_CurrencyALLmulti", 0, 0), 0.5
    )
    * Holes2("Fount_LuckyCoinValue", t, 0)
    * Holes2("Fount_DuckMulti", 0, 0)
    else Holes2("Fount_CurrencyBaseValue", t, 0)
    * Holes2("Fount_CurrencyALLmulti", 0, 0)
    * Holes2("Fount_LuckyCoinValue", t, 0)
    * Holes2("Fount_DuckMulti", 0, 0)
```

**Uses:** `Holes2`  
**Reads:** `Holes`  

### Fount_DesireMulti

```python
1 + Holes2("Fountain_BonTOT", 1, 11) / 100
```

**Uses:** `Holes2`  

### Fount_DuckChance

```python
0.3333333333333333
    * (
        1
        + (
            Holes2("Fountain_BonTOT", 2, 12)
            + Holes2("Fountain_BonTOT", 2, 10)
        ) / 100
    )
    * pow(0.2, save.OptionsListAccount[601])
```

**Uses:** `Holes2`  
**Reads:** `OptionsListAccount`  

### Fount_DuckMulti

```python
pow(
    1
    + Holes2("Fountain_BonTOT", 2, 11) / 100,
    save.OptionsListAccount[601]
)
```

**Uses:** `Holes2`  
**Reads:** `OptionsListAccount`  

### Fount_GenerateCoin

```python
r = []
cache.DNSM.FountDL1 = r
cache.DNSM.FountDL1.push(0)
if Holes2("Fountain_UpgUnlocked", 0, 3) >= 1:
    cache.DNSM.FountDL1.push(1)
if Holes2("Fountain_UpgUnlocked", 0, 4) >= 1:
    cache.DNSM.FountDL1.push(2)
if Holes2("Fountain_UpgUnlocked", 1, 2) >= 1:
    cache.DNSM.FountDL1.push(3)
if Holes2("Fountain_UpgUnlocked", 1, 3) >= 1:
    cache.DNSM.FountDL1.push(4)
if Holes2("Fountain_UpgUnlocked", 1, 4) >= 1:
    cache.DNSM.FountDL1.push(5)
if Holes2("Fountain_UpgUnlocked", 2, 2) >= 1:
    cache.DNSM.FountDL1.push(6)
if Holes2("Fountain_UpgUnlocked", 2, 3) >= 1:
    cache.DNSM.FountDL1.push(7)
if Holes2("Fountain_UpgUnlocked", 2, 4) >= 1:
    cache.DNSM.FountDL1.push(8)
for r in range(10): # walks save.Number2Letter[0..9]
    if str(save.Number2Letter[r]) in str(save.Holes[11][83]):
        HxOverrides.remove(cache.DNSM.FountDL1, r)
if len(cache.DNSM.FountDL1) == 0:
    cache.DNSM.FountDL1.push(0)
return if len(cache.DNSM.FountDL1) > 0
    then cache.DNSM.FountDL1[randomInt(0, round(len(cache.DNSM.FountDL1) - 1))] else 0
```

**Uses:** `Holes2`, `push`  
**Reads:** `DNSM`, `Holes`, `Number2Letter`  

### Fount_LuckyCoinChance

**Inputs:** `t`

```python
if Holes2("Fountain_BonTOT", 2, 8) == 0 then 0 else 0.001
    * (
        1
        + (
            Holes2("Fountain_BonTOT", 2, 8)
            + Holes2("Fountain_BonTOT", 2, 10)
        ) / 100
    )
    * pow(0.25, save.Holes[30][floor(t)])
```

**Uses:** `Holes2`  
**Reads:** `Holes`  

### Fount_LuckyCoinValue

**Inputs:** `t`

```python
1 + save.Holes[30][floor(t)]
    * Holes2("Fount_LuckyCoinValuePER", 0, 0) / 100
```

**Uses:** `Holes2`  
**Reads:** `Holes`  

### Fount_LuckyCoinValuePER

```python
25 + Holes2("Fountain_BonTOT", 2, 9)
```

**Uses:** `Holes2`  

### Fount_MarbleizeCost

**Inputs:** `t`, `i`

```python
FountainUpgradeMarbles_entry = save.Holes[32 = Fountain upgrade marbles][floor(t)][floor(i)]
return if t >= 2 then 250000 * pow(2
  * (5 + FountainUpgradeMarbles_entry), FountainUpgradeMarbles_entry) else if i == 13 then 1500
  * pow(10 + 5 * FountainUpgradeMarbles_entry, FountainUpgradeMarbles_entry) else 500
  * pow(5 + FountainUpgradeMarbles_entry, FountainUpgradeMarbles_entry)
```

**Reads:** `Holes`  

### Fount_MarblePerFill

```python
100
    * (1 + Holes2("Fountain_BonTOT", 1, 10) / 100)
    * (1 + Holes("StudyBolaiaBonuses", 15, 0) / 100)
    * (1 + 10 * Holes("CosmoBonusQTY", 0, 4) / 100)
```

**Uses:** `Holes`, `Holes2`  

### Fount_RoyalChance

```python
0.0033333333333333335 * (1 + Holes2("Fountain_BonTOT", 1, 8) / 100)
```

**Uses:** `Holes2`  

### Fount_RoyalMulti

```python
5 + Holes2("Fountain_BonTOT", 1, 9) / 100
```

**Uses:** `Holes2`  

### Fount_SpaceXY

**Inputs:** `t`, `i`

```python
if i == 0:
    if t < 4:
        return 131 + 69 * round(t)
    elif t < 8:
        return 615 + 69 * round(t - 4)
    elif t < 12:
        return 95 + 69 * round(t - 8)
    else:
        return 648 + 69 * round(t - 12)
elif i == 2:
    return 484
elif t < 8:
    return round(375 + Holes2("Fount_SpaceXY", 0, 2))
else:
    return round(389 + Holes2("Fount_SpaceXY", 0, 2))
```

**Uses:** `Holes2`  

### Fountain_BonTOT

**Inputs:** `t`, `i`

```python
temp = cache.DNSM
if cache.DNSM.FountBonT is not set or t == -1:
    r = []
    temp = cache.DNSM
    cache.DNSM.FountBonT = r
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    for r in range(3):
        cache.DNSM.FountBonTdn = r
        for index in range(20):
            cache.DNSM.FountBonT[floor(cache.DNSM.FountBonTdn)].push(Holes2("Fountain_MarbleBon", cache.DNSM.FountBonTdn, index)
              * save.Holes[31 = Fountain upgrade levels][floor(cache.DNSM.FountBonTdn)][index]
              * CustomLists.HoleFountUPG[floor(cache.DNSM.FountBonTdn)][index][6])
return if t == -1 then 0 else round(cache.DNSM.FountBonT[floor(t)][floor(i)])
```

**Uses:** `Holes2`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Holes`  

### Fountain_MarbleBon

**Inputs:** `t`, `i`

```python
if save.Holes[32 = Fountain upgrade marbles][floor(t)][floor(i)] == 0 then 1 else 1.5
  + 0.5
    * save.Holes[32 = Fountain upgrade marbles][floor(t)][floor(i)]
```

**Reads:** `Holes`  

### Fountain_MarbleBonNEXT

**Inputs:** `t`, `i`

```python
1.5 + 0.5 * (save.Holes[32 = Fountain upgrade marbles][floor(t)][floor(i)] + 1)
```

**Reads:** `Holes`  

### Fountain_OpalCost

```python
100
    * pow(1 + save.Holes[7][15], 1.5)
    * pow(4.8, save.Holes[7][15])
```

**Reads:** `Holes`  

### Fountain_UpgUnlocked

**Inputs:** `t`, `i`

```python
if CustomLists.HoleFountUPG[floor(t)][floor(i)][1] == -1
    or save.Holes[31 = Fountain upgrade levels][floor(t)][floor(CustomLists.HoleFountUPG[floor(t)][floor(i)][1])] >= 10 or t == 0 and (i == 14 or i == 2)
    and save.Holes[31 = Fountain upgrade levels][floor(t)][floor(CustomLists.HoleFountUPG[floor(t)][floor(i)][1])] >= 1 then 1 else 0
```

**Reads:** `CustomLists`, `Holes`  

### Fountain_WatersOwned

```python
min(
    2, min(1, save.Holes[31 = Fountain upgrade levels][0][0])
    + min(1, save.Holes[31 = Fountain upgrade levels][1][0])
    + min(1, save.Holes[31 = Fountain upgrade levels][2][0])
)
```

**Reads:** `Holes`  

### FountainBar_ActiveSpdMulti

```python
1 + min(4, 4 * Holes2("Fountain_BonTOT", 0, 12))
  + Holes2("Fountain_BonTOT", 0, 12)
  / 100
```

**Uses:** `Holes2`  

### FountainBar_DoWeHave

**Inputs:** `t`

```python
if t == 0:
    return if Holes("CavernsOwned", 0, 0) >= 15 then 1 else 0
elif t == 1:
    return if Holes2("Fountain_BonTOT", 1, 10) >= 1 then 1 else 0
elif Holes2("Fountain_BonTOT", 2, 12) >= 1:
    return 1
else:
    return 0
```

**Uses:** `Holes`, `Holes2`  

### FountainBar_REQ

**Inputs:** `t`

```python
if t == 0 then 7200 else if t == 1 then 36000 else 90000
```

### FountainBar_Speed

**Inputs:** `t`

```python
if t == 0 then (1 + Holes2("Fountain_BonTOT", 0, 9) / 100)
    * (1 + ArcadeBonus(68 = }x Fountain Speed) / 100) else 1
```

**Uses:** `ArcadeBonus`, `Holes2`  

### Gambit_SummoningDoublersLeft

```python
cache.DNSM.HoleozDNSumDumb = 0
for index in range(len(save.Holes[28])):
    if save.Holes[28][index] != -1:
        cache.DNSM.HoleozDNSumDumb = round(cache.DNSM.HoleozDNSumDumb + 1)
return max(
    0,
    round(
        Holes("GambitBonuses", 0, 0) + 10
        * Summoning("EventShopOwned", 15, 0)
        - cache.DNSM.HoleozDNSumDumb
    )
)
```

**Uses:** `Holes`, `Summoning`  
**Reads:** `DNSM`, `Holes`  

### GambitBonuses

**Inputs:** `t`

```python
GambitBonuses_entry = str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)])
if "Tutorial" in getCurrentSceneName()
    or Holes("GambitPts", 777, 0) < Holes("GambitPtsREQ", t, 0):
    return 0
elif t == 0:
    return max(
        1,
        ceil(
            Log2(Holes("GambitPts", 777, 0)) - 8
            + (getLOG(Holes("GambitPts", 777, 0)) - 1)
        )
    )
elif GambitBonuses_entry.split("|")[1] == 1:
    return GambitBonuses_entry.split("|")[0] * getLOG(Holes("GambitPts", 777, 0))
else:
    return GambitBonuses_entry.split("|")[0]
```

**Uses:** `Holes`, `Log2`, `getLOG`, `split`  
**Reads:** `CustomLists`  

### GambitChallengeUnlocked

**Inputs:** `t`

```python
if t == 0 or Holes("B_UPG", round(88 + t), 1) == 1 then 1 else 0
```

**Uses:** `Holes`  

### GambitPts

**Inputs:** `t`

```python
Holes_entry = save.Holes[11][round(t + 65)]
if t == 99:
    return Holes("GambitPts", 0, 0)
      + (Holes("GambitPts", 1, 0) + (Holes("GambitPts", 2, 0)
      + (Holes("GambitPts", 3, 0) + (Holes("GambitPts", 4, 0) + Holes("GambitPts", 5, 0)))))
elif t == 777:
    return Holes("GambitPts", 99, 0)
        * Holes("GambitPTSmulti", 0, 0)
elif t == 0:
    return 100 * (Holes_entry + (3
      * floor(Holes_entry / 10) + 10
      * floor(Holes_entry / 60)))
else:
    return 200 * (Holes_entry + (3
      * floor(Holes_entry / 10) + 10
      * floor(Holes_entry / 60)))
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### GambitPTSmulti

```python
1 + (
    Holes("MeasurementBonusTOTAL", 13, 0)
    + Holes("StudyBolaiaBonuses", 13, 0)
    + Holes("B_UPG", 78, 10)
    + Holes("MonumentROGbonuses", 2, 7)
    + Holes("JarCollectibleBonus", 23, 0)
    + Holes("JarCollectibleBonus", 30, 0)
    + ArcaneType("ArcaneUpgBonus", 47, 0)
) / 100
```

**Uses:** `ArcaneType`, `Holes`  

### GambitPtsREQ

**Inputs:** `t`

```python
2000 + 1000 * (t + 1) * (1 + t / 5) * pow(1.26, t)
```

### HolezBucketGoldMult

```python
1 + Holes2("Fountain_BonTOT", 0, 15) / 100
```

**Uses:** `Holes2`  

### HolezBucketGoldOwned

```python
round(
    max(0, min(1, Holes2("Fountain_BonTOT", 0, 15)))
    + min(Holes("B_UPG", 104, 1), 1)
)
```

**Uses:** `Holes`, `Holes2`  

### JarCollectibleBonus

**Inputs:** `t`

```python
save.Holes[24][floor(t)]
    * str(CustomLists.HolesInfo[67 = JarCollectibleBonus][floor(t)]).split("|")[1]
    * (1 + Thingies("LegendPTS_bonus", 29, 0) / 100)
```

**Uses:** `Thingies`, `split`  
**Reads:** `CustomLists`, `Holes`  

### JarRupieTypeGiven

**Inputs:** `t`

```python
if t == 0:
    return if save.Holes[9][21] >= 1000 then randomInt(0, 2)
        else if save.Holes[9][20] >= 100 then randomInt(0, 1) else 0
elif t == 3:
    return if save.Holes[9][24] >= 500000 then randomInt(3, 5)
        else if save.Holes[9][23] >= 10000 then randomInt(3, 4) else 3
elif t == 5:
    return 10
elif t == 6:
    return if save.Holes[9][27] >= 50000000 then randomInt(6, 8)
        else if save.Holes[9][26] >= 6000000 then randomInt(6, 7) else 6
elif t == 8:
    return 11
else:
    return 9
```

**Reads:** `Holes`  

### LeastOpalsInVillager

```python
r = save.Holes[3][0]
cache.DNSM.holzLestOpz = r
for r in range(len(save.Holes[1])):
    if save.Holes[1][r] >= 1 and save.Holes[3][r] < cache.DNSM.holzLestOpz:
        cache.DNSM.holzLestOpz = save.Holes[3][r]
return cache.DNSM.holzLestOpz
```

**Reads:** `DNSM`, `Holes`  

### MaxCoinz

```python
round(
    Holes2("SpacesOwned", 0, 0)
    * Holes2("MaxStackSize", 0, 0)
)
```

**Uses:** `Holes2`  

### MaxStackSize

```python
min(
    50, 3
    + Holes("B_UPG", 97, 3)
    + Holes2("Fountain_BonTOT", 0, 11)
    + Holes("CosmoBonusQTY", 0, 4)
)
```

**Uses:** `Holes`, `Holes2`  

### SpacesOwned

```python
min(16, 1 + Holes2("Fountain_BonTOT", 0, 10))
```

**Uses:** `Holes2`  

### StudyBolaiaBonuses

**Inputs:** `t`, `i`

```python
Holes_entry = save.Holes[26][floor(t)]
if "Tutorial" in getCurrentSceneName():
    return 0
elif i == 99:
    return if Holes_entry >= 1 then 1 else 0
elif t == 9:
    return if Holes_entry >= 1 then 50
      + Holes_entry * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)] else 0
elif t == 3:
    return if Holes_entry >= 1 then min(32, 12
      + Holes_entry * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)]) else 0
else:
    return Holes_entry * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)]
```

**Reads:** `CustomLists`, `Holes`  

### StudyReqForBolaia

**Inputs:** `t`

```python
4000 * pow(1.25, save.Holes[26][floor(t)]) * pow(1.5, floor(t / 5))
```

**Reads:** `Holes`  

### TempleExtraTorches

```python
Holes("BellBonuss", 5, 0) + (Holes("StudyBolaiaBonuses", 14, 0)
  + Holes("B_UPG", 77, 25))
```

**Uses:** `Holes`  

### TempleTorchBonuses

**Inputs:** `t`

```python
if t == 0 then 1 + 10
    * save.Holes[11][57] / 100 else if t == 1 then 0.05
    * Holes("TempleTorchBonuses", 0, 0)
    * pow(0.7, save.Holes[11][55])
    * Log2(max(5, save.Holes[11][56] / 4)) else 5
    * save.Holes[11][59]
```

**Uses:** `Holes`, `Log2`  
**Reads:** `Holes`  

### TempleTorchCost

**Inputs:** `t`

```python
if t == 0 then 3
    * pow(1.075, save.Holes[11][57]) + save.Holes[11][57] else if t == 1
    then max(5, save.Holes[11][56] / 4) else 10
    * pow(1.1, save.Holes[11][59]) + 2
    * save.Holes[11][59]
```

**Reads:** `Holes`  

### W_attempts

```python
if save.PixelHelperActor[25].ActorEvents_670._GenINFO[210] == 1 then 30
    else round(
        5
        + Holes("StudyBolaiaBonuses", 12, 0)
        + 4 * Holes("MonumentHRbonuses", 2, 4)
        + floor(2 * getLOG(save.Holes[14][4]))
    )
```

**Uses:** `Holes`, `getLOG`  
**Reads:** `Holes`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### W_attemptsGainPerRound

```python
if save.PixelHelperActor[25].ActorEvents_670._GenINFO[210] == 1 then 0
    else round(
        2
        * Holes("MonumentHRbonuses", 2, 1)
        + Holes("MonumentHRbonuses", 2, 6)
    )
```

**Uses:** `Holes`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### W_instamatches

```python
if save.PixelHelperActor[25].ActorEvents_670._GenINFO[210] == 1 then 0
    else round(
        4
        * Holes("MonumentHRbonuses", 2, 3) + 5
        * Holes("MonumentHRbonuses", 2, 7)
    )
```

**Uses:** `Holes`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### W_timePerMatch

```python
if save.PixelHelperActor[25].ActorEvents_670._GenINFO[210] == 1 then 1000 else 12.6
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Wisdom_OpalRewardChanceDEC

```python
min(
    0.5,
    pow(0.5, save.Holes[7][12])
    * (1 + Holes("MonumentROGbonuses", 2, 5) / 100)
)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### XtraMushKillz

```python
1 + Holes("StudyBolaiaBonuses", 8, 0) / 100
```

**Uses:** `Holes`  
