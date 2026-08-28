# Holes2

41 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CanWeAfford_Fountain](#canweafford_fountain)
- [CanWeAfford_FountainUPG](#canweafford_fountainupg)
- [CanWeAffordTemple](#canweaffordtemple)
- [CanWeBreakAll](#canwebreakall)
- [Cost_FountainUPG](#cost_fountainupg)
- [Fount_CurrencyKEEP](#fount_currencykeep)
- [Fount_GenerateCoin](#fount_generatecoin)
- [Fount_SpaceXY](#fount_spacexy)
- [Fountain_BonTOT](#fountain_bontot)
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

```
if save.Holes[9][round(30 + min(9, floor(save.Holes[7][15]
  / 5)))] >= Holes("Fountain_OpalCost", 0, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### CanWeAfford_FountainUPG

**Inputs:** `t`, `i`

```
if save.Holes[9][round(30 + CustomLists.HoleFountUPG[floor(t)][floor(i)][3])] >= Holes2("Cost_FountainUPG", t, i) then 1 else 0
```

**Uses:** `Holes2`  
**Reads:** `CustomLists`, `Holes`  

### CanWeAffordTemple

**Inputs:** `t`

```
if save.Holes[11][56] >= Holes("TempleTorchCost", t, 0) then 1 else 0
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### CanWeBreakAll

```
if Holes("B_UPG", 69, 1) == 1 then 1 else 0
```

**Uses:** `Holes`  

### Cost_FountainUPG

**Inputs:** `t`, `i`

```
if CustomLists.HoleFountUPG[floor(t)][floor(i)][4] == 1 then (save.Holes[31][floor(t)][floor(i)]
  + CustomLists.HoleFountUPG[floor(t)][floor(i)][4])
    * pow(
        CustomLists.HoleFountUPG[floor(t)][floor(i)][5],
        save.Holes[31][floor(t)][floor(i)]
    )
    else CustomLists.HoleFountUPG[floor(t)][floor(i)][4]
    * pow(
        CustomLists.HoleFountUPG[floor(t)][floor(i)][5],
        save.Holes[31][floor(t)][floor(i)]
    )
```

**Reads:** `CustomLists`, `Holes`  

### Fount_CurrencyKEEP

```
0.1 + Holes2("Fountain_BonTOT", 0, 8)
    / (100 + Holes2("Fountain_BonTOT", 0, 8)) * 0.5
```

**Uses:** `Holes2`  

### Fount_GenerateCoin

```
r = []
_ = r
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
return if len(cache.DNSM.FountDL1) > 0 then cache.DNSM.FountDL1[randomInt(0, round(len(cache.DNSM.FountDL1)
  - 1))] else 0
```

**Uses:** `Holes2`, `push`  
**Reads:** `DNSM`, `Holes`, `Number2Letter`  

### Fount_SpaceXY

**Inputs:** `t`, `i`

```
if i == 0 then if t < 4 then 131
  + 69 * round(t) else if t < 8 then 615
  + 69 * round(t - 4) else if t < 12 then 95
  + 69 * round(t - 8) else 648 + 69
    * round(t - 12) else if i == 2 then 484
    else if t < 8 then round(375 + Holes2("Fount_SpaceXY", 0, 2))
    else round(389 + Holes2("Fount_SpaceXY", 0, 2))
```

**Uses:** `Holes2`  

### Fountain_BonTOT

**Inputs:** `t`, `i`

```
if cache.DNSM.FountBonT is not set or t == -1:
    r = []
    cache.DNSM = r
    cache.DNSM.FountBonT = r
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    cache.DNSM.FountBonT.push([])
    for r in range(3):
        cache.DNSM.FountBonTdn = r
        for _ in range(20):
            cache.DNSM.FountBonT[floor(cache.DNSM.FountBonTdn)].push(Holes2("Fountain_MarbleBon", cache.DNSM.FountBonTdn, _)
              * save.Holes[31][floor(cache.DNSM.FountBonTdn)][_]
              * CustomLists.HoleFountUPG[floor(cache.DNSM.FountBonTdn)][_][6])
return if t == -1 then 0 else round(cache.DNSM.FountBonT[floor(t)][floor(i)])
```

**Uses:** `Holes2`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Holes`  

### Fountain_OpalCost

```
100
    * pow(1 + save.Holes[7][15], 1.5)
    * pow(4.8, save.Holes[7][15])
```

**Reads:** `Holes`  

### Fountain_UpgUnlocked

**Inputs:** `t`, `i`

```
if CustomLists.HoleFountUPG[floor(t)][floor(i)][1] == -1 or save.Holes[31][floor(t)][floor(CustomLists.HoleFountUPG[floor(t)][floor(i)][1])] >= 10 or t == 0 and (i == 14 or i == 2) and save.Holes[31][floor(t)][floor(CustomLists.HoleFountUPG[floor(t)][floor(i)][1])] >= 1 then 1 else 0
```

**Reads:** `CustomLists`, `Holes`  

### Fountain_WatersOwned

```
min(
    2, min(1, save.Holes[31][0][0])
    + min(1, save.Holes[31][1][0])
    + min(1, save.Holes[31][2][0])
)
```

**Reads:** `Holes`  

### FountainBar_ActiveSpdMulti

```
1 + min(4, 4 * Holes2("Fountain_BonTOT", 0, 12))
  + Holes2("Fountain_BonTOT", 0, 12)
  / 100
```

**Uses:** `Holes2`  

### FountainBar_DoWeHave

**Inputs:** `t`

```
if t == 0 then if Holes("CavernsOwned", 0, 0) >= 15 then 1 else 0
    else if t == 1 then if Holes2("Fountain_BonTOT", 1, 10) >= 1 then 1 else 0
    else if Holes2("Fountain_BonTOT", 2, 12) >= 1 then 1 else 0
```

**Uses:** `Holes`, `Holes2`  

### FountainBar_REQ

**Inputs:** `t`

```
if t == 0 then 7200 else if t == 1 then 36000 else 90000
```

### FountainBar_Speed

**Inputs:** `t`

```
if t == 0 then (1 + Holes2("Fountain_BonTOT", 0, 9) / 100)
    * (1 + ArcadeBonus(68 = +{% Fountain Speed) / 100) else 1
```

**Uses:** `ArcadeBonus`, `Holes2`  

### Gambit_SummoningDoublersLeft

```
cache.DNSM.HoleozDNSumDumb = 0
for r in range(len(save.Holes[28])):
    if (save.Holes[28][r] != -1):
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

```
if "Tutorial" in getCurrentSceneName() or Holes("GambitPts", 777, 0) < Holes("GambitPtsREQ", t, 0) then 0
    else if t == 0 then max(
        1,
        ceil(
            Log2(Holes("GambitPts", 777, 0)) - 8
            + (getLOG(Holes("GambitPts", 777, 0)) - 1)
        )
    )
    else if str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[1] == 1 then str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[0]
    * getLOG(Holes("GambitPts", 777, 0))
    else str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[0]
```

**Uses:** `Holes`, `Log2`, `getLOG`, `split`  
**Reads:** `CustomLists`  

### GambitChallengeUnlocked

**Inputs:** `t`

```
if t == 0 or Holes("B_UPG", round(88 + t), 1) == 1 then 1 else 0
```

**Uses:** `Holes`  

### GambitPts

**Inputs:** `t`

```
if t == 99 then Holes("GambitPts", 0, 0)
  + (Holes("GambitPts", 1, 0) + (Holes("GambitPts", 2, 0)
  + (Holes("GambitPts", 3, 0) + (Holes("GambitPts", 4, 0) + Holes("GambitPts", 5, 0)))))
    else if t == 777 then Holes("GambitPts", 99, 0)
    * Holes("GambitPTSmulti", 0, 0) else if t == 0 then 100
    * (
        save.Holes[11][round(t + 65)]
        + 3 * floor(save.Holes[11][round(t + 65)] / 10)
        + 10 * floor(save.Holes[11][round(t + 65)] / 60)
    ) else 200
    * (
        save.Holes[11][round(t + 65)]
        + 3 * floor(save.Holes[11][round(t + 65)] / 10)
        + 10 * floor(save.Holes[11][round(t + 65)] / 60)
    )
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### GambitPTSmulti

```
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

```
2000 + 1000 * (t + 1) * (1 + t / 5) * pow(1.26, t)
```

### HolezBucketGoldMult

```
1 + Holes2("Fountain_BonTOT", 0, 15) / 100
```

**Uses:** `Holes2`  

### HolezBucketGoldOwned

```
round(
    max(0, min(1, Holes2("Fountain_BonTOT", 0, 15)))
    + min(Holes("B_UPG", 104, 1), 1)
)
```

**Uses:** `Holes`, `Holes2`  

### JarCollectibleBonus

**Inputs:** `t`

```
save.Holes[24][floor(t)]
    * str(CustomLists.HolesInfo[67 = JarCollectibleBonus][floor(t)]).split("|")[1]
    * (1 + Thingies("LegendPTS_bonus", 29, 0) / 100)
```

**Uses:** `Thingies`, `split`  
**Reads:** `CustomLists`, `Holes`  

### JarRupieTypeGiven

**Inputs:** `t`

```
if t == 0 then if save.Holes[9][21] >= 1000 then randomInt(0, 2)
    else if save.Holes[9][20] >= 100 then randomInt(0, 1) else 0
    else if t == 3 then if save.Holes[9][24] >= 500000 then randomInt(3, 5)
    else if save.Holes[9][23] >= 10000 then randomInt(3, 4) else 3 else if t == 5 then 10
    else if t == 6 then if save.Holes[9][27] >= 50000000 then randomInt(6, 8)
    else if save.Holes[9][26] >= 6000000 then randomInt(6, 7) else 6 else if t == 8 then 11 else 9
```

**Reads:** `Holes`  

### LeastOpalsInVillager

```
cache.DNSM.holzLestOpz = save.Holes[3][0]
for r in range(len(save.Holes[1])):
    if save.Holes[1][r] >= 1 and save.Holes[3][r] < cache.DNSM.holzLestOpz:
        cache.DNSM.holzLestOpz = save.Holes[3][r]
return cache.DNSM.holzLestOpz
```

**Reads:** `DNSM`, `Holes`  

### MaxCoinz

```
round(
    Holes2("SpacesOwned", 0, 0)
    * Holes2("MaxStackSize", 0, 0)
)
```

**Uses:** `Holes2`  

### MaxStackSize

```
min(
    50, 3
    + Holes("B_UPG", 97, 3)
    + Holes2("Fountain_BonTOT", 0, 11)
    + Holes("CosmoBonusQTY", 0, 4)
)
```

**Uses:** `Holes`, `Holes2`  

### SpacesOwned

```
min(16, 1 + Holes2("Fountain_BonTOT", 0, 10))
```

**Uses:** `Holes2`  

### StudyBolaiaBonuses

**Inputs:** `t`, `i`

```
if "Tutorial" in getCurrentSceneName() then 0
    else if i == 99 then if save.Holes[26][floor(t)] >= 1 then 1 else 0
    else if t == 9 then if save.Holes[26][floor(t)] >= 1 then 50
      + save.Holes[26][floor(t)]
    * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)] else 0
    else if t == 3 then if save.Holes[26][floor(t)] >= 1 then min(32, 12
      + save.Holes[26][floor(t)] * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)]) else 0
    else save.Holes[26][floor(t)]
    * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)]
```

**Reads:** `CustomLists`, `Holes`  

### StudyReqForBolaia

**Inputs:** `t`

```
4000 * pow(1.25, save.Holes[26][floor(t)]) * pow(1.5, floor(t / 5))
```

**Reads:** `Holes`  

### TempleExtraTorches

```
Holes("BellBonuss", 5, 0) + (Holes("StudyBolaiaBonuses", 14, 0)
  + Holes("B_UPG", 77, 25))
```

**Uses:** `Holes`  

### TempleTorchBonuses

**Inputs:** `t`

```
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

```
if t == 0 then 3
    * pow(1.075, save.Holes[11][57]) + save.Holes[11][57]
    else if t == 1 then max(5, save.Holes[11][56] / 4) else 10
    * pow(1.1, save.Holes[11][59]) + 2
    * save.Holes[11][59]
```

**Reads:** `Holes`  

### W_attempts

```
if n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[210] == 1 then 30
    else round(
        5
        + Holes("StudyBolaiaBonuses", 12, 0)
        + 4 * Holes("MonumentHRbonuses", 2, 4)
        + floor(2 * getLOG(save.Holes[14][4]))
    )
```

**Uses:** `Holes`, `__cast`, `getBehavior`, `getLOG`  
**Reads:** `Holes`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### W_attemptsGainPerRound

```
if n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[210] == 1 then 0
    else round(
        2
        * Holes("MonumentHRbonuses", 2, 1)
        + Holes("MonumentHRbonuses", 2, 6)
    )
```

**Uses:** `Holes`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### W_instamatches

```
if n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[210] == 1 then 0
    else round(
        4
        * Holes("MonumentHRbonuses", 2, 3) + 5
        * Holes("MonumentHRbonuses", 2, 7)
    )
```

**Uses:** `Holes`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### W_timePerMatch

```
if n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[210] == 1 then 1000 else 12.6
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### Wisdom_OpalRewardChanceDEC

```
min(
    0.5,
    pow(0.5, save.Holes[7][12])
    * (1 + Holes("MonumentROGbonuses", 2, 5) / 100)
)
```

**Uses:** `Holes`  
**Reads:** `Holes`  

### XtraMushKillz

```
1 + Holes("StudyBolaiaBonuses", 8, 0) / 100
```

**Uses:** `Holes`  
