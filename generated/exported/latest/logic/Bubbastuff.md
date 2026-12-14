# Bubbastuff

38 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BubbaRoG_Bonuses](#bubbarog_bonuses)
- [CharismaBonus](#charismabonus)
- [CharismaTraitREQ](#charismatraitreq)
- [CharismaTraitSPD](#charismatraitspd)
- [DailyPet_HappinessFromUpg](#dailypet_happinessfromupg)
- [DailyPet_HappinessQTY](#dailypet_happinessqty)
- [DailyPetting](#dailypetting)
- [Dice_Luck](#dice_luck)
- [Dice_MaxSides](#dice_maxsides)
- [Dice_Multi](#dice_multi)
- [Dice_Result](#dice_result)
- [Dice_Rolled](#dice_rolled)
- [DoubleLVchancePCT](#doublelvchancepct)
- [DoWeNeedToSelectGift](#doweneedtoselectgift)
- [GiftPassiveBonus](#giftpassivebonus)
- [GiftSelectionOptions](#giftselectionoptions)
- [HappinessBonus](#happinessbonus)
- [HappinessLoss](#happinessloss)
- [HappinessRank](#happinessrank)
- [MeatProdREQ](#meatprodreq)
- [MeatsliceRate](#meatslicerate)
- [MegafleshOwned](#megafleshowned)
- [RealLV](#reallv)
- [SmokeMeat_10xChancePCT](#smokemeat_10xchancepct)
- [SmokeMeat_2xChancePCT](#smokemeat_2xchancepct)
- [SmokeMeat_Multi](#smokemeat_multi)
- [SmokeMeat_QTYproduced](#smokemeat_qtyproduced)
- [SpareCoins_FindChance](#sparecoins_findchance)
- [SpareCoins_FoundOne](#sparecoins_foundone)
- [SpareCoins_Multi](#sparecoins_multi)
- [SpareCoins_QTYfound](#sparecoins_qtyfound)
- [T_FeatureUnlocked](#t_featureunlocked)
- [TotalQTYofLVs](#totalqtyoflvs)
- [TotalUpgTypesAvailable](#totalupgtypesavailable)
- [TotUpgBonus](#totupgbonus)
- [UpgCost](#upgcost)
- [Xupg](#xupg)
- [Yupg](#yupg)

---

### BubbaRoG_Bonuses

**Inputs:** `t`

```python
cache.DNSM.Bubba_RoG_all = 20
    * Bubbastuff("MegafleshOwned", 1, 0)
      + (20 * Bubbastuff("MegafleshOwned", 3, 0)
      + (20 * Bubbastuff("MegafleshOwned", 6, 0)
      + (20 * Bubbastuff("MegafleshOwned", 9, 0)
      + 20 * Bubbastuff("MegafleshOwned", 11, 0))))
return max(
    0,
    (1 + cache.DNSM.Bubba_RoG_all / 100)
    * (1 + Companions(51 = Santas Little Helper))
    * CustomLists.Spelunky[33 = Bubbastuff][round(t)]
    * ceil((save.Bubba[1][3] - (t - 1)) / 7)
)
```

**Uses:** `Bubbastuff`, `Companions`  
**Reads:** `Bubba`, `CustomLists`, `DNSM`  

### CharismaBonus

**Inputs:** `t`

```python
if round(t + 1) == save.Bubba[0][15 = Emulsified charisma] then 3
    * save.Bubba[3][floor(t)]
    * CustomLists.Spelunky[37 = CharismaBonus][floor(t)]
    * (1 + Bubbastuff("TotUpgBonus", 13, 0) / 100)
    else save.Bubba[3][floor(t)]
    * CustomLists.Spelunky[37 = CharismaBonus][floor(t)]
    * (1 + Bubbastuff("TotUpgBonus", 13, 0) / 100)
```

**Uses:** `Bubbastuff`  
**Reads:** `Bubba`, `CustomLists`  

### CharismaTraitREQ

```python
cache.DNSM.Bubba_CharismaTot = 0
for index in range(6):
    cache.DNSM.Bubba_CharismaTot = round(
        cache.DNSM.Bubba_CharismaTot
        + save.Bubba[3][index]
    )
return 20
    * (1 + cache.DNSM.Bubba_CharismaTot / 20)
    * pow(1.03, cache.DNSM.Bubba_CharismaTot)
```

**Reads:** `Bubba`, `DNSM`  

### CharismaTraitSPD

```python
(1 + Bubbastuff("TotUpgBonus", 6, 0) / 100)
    * (1 + Bubbastuff("GiftPassiveBonus", 2, 999) / 100)
```

**Uses:** `Bubbastuff`  

### DailyPet_HappinessFromUpg

```python
(
    min(1, Bubbastuff("TotUpgBonus", 5, 0))
    + Bubbastuff("TotUpgBonus", 5, 0)
    / (Bubbastuff("TotUpgBonus", 5, 0) + 200) * 2
)
    * (
        1
        + (
            Bubbastuff("TotUpgBonus", 20, 0)
            + Bubbastuff("CharismaBonus", 2, 0)
            + Bubbastuff("GiftPassiveBonus", 1, 999)
        ) / 100
    )
```

**Uses:** `Bubbastuff`  

### DailyPet_HappinessQTY

```python
Bubbastuff("TotUpgBonus", 1, 0)
    * (
        1
        + (
            Bubbastuff("TotUpgBonus", 20, 0)
            + Bubbastuff("CharismaBonus", 2, 0)
            + Bubbastuff("GiftPassiveBonus", 1, 999)
        ) / 100
    )
```

**Uses:** `Bubbastuff`  

### DailyPetting

```python
ceil(
    Log2(Bubbastuff("RealLV", 1, 0))
    + min(Bubbastuff("RealLV", 1, 0), 3)
)
```

**Uses:** `Bubbastuff`, `Log2`  

### Dice_Luck

```python
Bubbastuff("CharismaBonus", 3, 0)
  + (Bubbastuff("TotUpgBonus", 22, 0) + Bubbastuff("GiftPassiveBonus", 3, 999))
```

**Uses:** `Bubbastuff`  

### Dice_MaxSides

```python
round(min(20, 6 + Bubbastuff("TotUpgBonus", 16, 0)
  + 5 * Bubbastuff("MegafleshOwned", 4, 0)))
```

**Uses:** `Bubbastuff`  

### Dice_Multi

**Inputs:** `i` (read, then reused as a counter)

```python
cache.DNSM.Bubba_Dice = 0
if i == 99:
    for index in range(8):
        if save.PixelHelperActor[26].ActorEvents_713._GenINFO[152][index] > 0:
            cache.DNSM.Bubba_Dice = max(1, cache.DNSM.Bubba_Dice)
                * (
                    min(save.PixelHelperActor[26].ActorEvents_713._GenINFO[152][index], 6)
                    + max(save.PixelHelperActor[26].ActorEvents_713._GenINFO[152][index]
                      - 6, 0) / 2.5
                )
else:
    for index2 in range(8):
        if save.Bubba[4][index2] > 0:
            cache.DNSM.Bubba_Dice = max(1, cache.DNSM.Bubba_Dice)
                * (
                    min(save.Bubba[4][index2], 6)
                    + max(save.Bubba[4][index2] - 6, 0) / 2.5
                )
return 1 + cache.DNSM.Bubba_Dice / 100
```

**Reads:** `Bubba`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Dice_Result

```python
max(
    1,
    min(
        Bubbastuff("Dice_MaxSides", 0, 0),
        ceil(
            Bubbastuff("Dice_MaxSides", 0, 0)
            * pow(
                randomFloat(),
                max(
                    0.5, 1.4
                    - Bubbastuff("Dice_Luck", 0, 0)
                    / (Bubbastuff("Dice_Luck", 0, 0) + 200) * 0.9
                )
            )
        )
    )
)
```

**Uses:** `Bubbastuff`  

### Dice_Rolled

```python
round(min(8, max(1, 1 + (Bubbastuff("TotUpgBonus", 14, 0) + Bubbastuff("MegafleshOwned", 4, 0)))))
```

**Uses:** `Bubbastuff`  

### DoubleLVchancePCT

```python
Bubbastuff("GiftPassiveBonus", 5, 999) + Bubbastuff("CharismaBonus", 4, 0)
```

**Uses:** `Bubbastuff`  

### DoWeNeedToSelectGift

```python
if Bubbastuff("GiftSelectionOptions", 0, 0) >= 1
    and save.Bubba[0][2 = Equipped gift 1] == 0
    or Bubbastuff("GiftSelectionOptions", 0, 0) >= 2
    and Bubbastuff("MegafleshOwned", 2, 0) == 1
    and save.Bubba[0][3 = Equipped gift 2] == 0 then 1 else 0
```

**Uses:** `Bubbastuff`  
**Reads:** `Bubba`  

### GiftPassiveBonus

**Inputs:** `t`, `i`

```python
if i == 999
    and save.Bubba[0][2 = Equipped gift 1] != round(t + 1)
    and save.Bubba[0][3 = Equipped gift 2] != round(t + 1) then 0
    else CustomLists.Spelunky[41 = GiftPassiveBonus][floor(t)]
    * min(5, 1 + Bubbastuff("TotUpgBonus", 17, 0) / 100)
```

**Uses:** `Bubbastuff`  
**Reads:** `Bubba`, `CustomLists`  

### GiftSelectionOptions

```python
min(6, round(Bubbastuff("TotUpgBonus", 9, 0)))
```

**Uses:** `Bubbastuff`  

### HappinessBonus

```python
1 + 10
    * (
        Log2(save.Bubba[0][1 = Bubba happiness])
        + 25 * getLOG(save.Bubba[0][1 = Bubba happiness])
        + pow(save.Bubba[0][1 = Bubba happiness], 0.75)
    ) / 100
```

**Uses:** `Log2`, `getLOG`  
**Reads:** `Bubba`  

### HappinessLoss

```python
max(1, save.Bubba[0][1 = Bubba happiness] / 13)
```

**Reads:** `Bubba`  

### HappinessRank

```python
min(4, getLOG(pow(max(1, save.Bubba[0][1 = Bubba happiness] / 30 + 1), 1.5)))
```

**Uses:** `getLOG`  
**Reads:** `Bubba`  

### MeatProdREQ

**Inputs:** `t`

```python
if t == 0 then 0 else 50 * pow(2.8 + t / 3.55, t - min(1, floor(t / 4)))
```

### MeatsliceRate

```python
(
    Bubbastuff("TotUpgBonus", 0, 0)
    + Bubbastuff("TotUpgBonus", 7, 0)
    + Bubbastuff("TotUpgBonus", 23, 0)
)
    * (
        1
        + (
            Bubbastuff("TotUpgBonus", 2, 0)
            + Bubbastuff("TotUpgBonus", 11, 0)
            + Bubbastuff("TotUpgBonus", 19, 0)
            + Bubbastuff("TotUpgBonus", 24, 0) * getLOG(save.OptionsListAccount[267])
        ) / 100
    )
    * Bubbastuff("HappinessBonus", 0, 0)
    * (1 + 2 * Summoning("EventShopOwned", 58, 0))
    * Bubbastuff("Dice_Multi", 0, 0)
    * Bubbastuff("SmokeMeat_Multi", 0, 0)
    * (1 + Bubbastuff("CharismaBonus", 0, 0) / 100)
    * (1 + 2 * Breeding("PetArenaCrucBonus", "0", 10 = 3X BUBBA MEAT GAINS, 0))
    * (1 + SushiStuff("RoG_BonusQTY", 39, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 58, 0) / 100)
    * (1 + OreMunch("UpgBonus", 4, 2) / 100)
    * (
        1
        + Bubbastuff("MegafleshOwned", 0, 0)
        * Bubbastuff("TotalQTYofLVs", 0, 0) / 100
    )
    * (1 + Bubbastuff("GiftPassiveBonus", 0, 999) / 100)
    * Bubbastuff("SpareCoins_Multi", 0, 0)
    * (1 + Summoning("VaultUpgBonus", 65, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 2, 18) / 100)
```

**Uses:** `Breeding`, `Bubbastuff`, `Holes2`, `JellyOperation`, `OreMunch`, `Summoning`, `SushiStuff`, `getLOG`  
**Reads:** `OptionsListAccount`  

### MegafleshOwned

**Inputs:** `t`

```python
if save.Bubba[1][8] > t then if t == 11
    then save.Bubba[1][8] - 11 else 1 else 0
```

**Reads:** `Bubba`  

### RealLV

**Inputs:** `t`

```python
round(
    save.Bubba[1][floor(t)]
    + save.Bubba[2][floor(t)]
)
```

**Reads:** `Bubba`  

### SmokeMeat_10xChancePCT

```python
Bubbastuff("GiftPassiveBonus", 4, 999)
```

**Uses:** `Bubbastuff`  

### SmokeMeat_2xChancePCT

```python
Bubbastuff("TotUpgBonus", 25, 0)
```

**Uses:** `Bubbastuff`  

### SmokeMeat_Multi

```python
cache.DNSM.Bubba_SM = 1
for index in range(5):
    if save.Bubba[5][index] > 0:
        cache.DNSM.Bubba_SM *= (
            1
            + save.Bubba[5][index]
            * CustomLists.Spelunky[34 = SmokeMeat_Multi][index] / 100
        )
return cache.DNSM.Bubba_SM
```

**Reads:** `Bubba`, `CustomLists`, `DNSM`  

### SmokeMeat_QTYproduced

```python
(1 + floor(randomFloat() + Bubbastuff("SmokeMeat_2xChancePCT", 0, 0) / 100))
    * (1 + 9 * min(1, floor(randomFloat()
      + Bubbastuff("SmokeMeat_10xChancePCT", 0, 0)
      / 100)))
```

**Uses:** `Bubbastuff`  

### SpareCoins_FindChance

```python
Bubbastuff("TotUpgBonus", 21, 0) / 100
```

**Uses:** `Bubbastuff`  

### SpareCoins_FoundOne

```python
if randomFloat() < 0.001 * (1 + Bubbastuff("MegafleshOwned", 10, 0)):
    save.Bubba[0][12 = Spare coins 4] += Bubbastuff("SpareCoins_QTYfound", 0, 0)
elif randomFloat() < 0.02 * (1 + Bubbastuff("MegafleshOwned", 10, 0)):
    save.Bubba[0][11 = Spare coins 3] += Bubbastuff("SpareCoins_QTYfound", 0, 0)
elif randomFloat() < 0.25 * (1 + Bubbastuff("MegafleshOwned", 10, 0)):
    save.Bubba[0][10 = Spare coins 2] += Bubbastuff("SpareCoins_QTYfound", 0, 0)
else:
    save.Bubba[0][9 = Spare coins 1] += Bubbastuff("SpareCoins_QTYfound", 0, 0)
return 0
```

**Uses:** `Bubbastuff`  
**Reads:** `Bubba`  

### SpareCoins_Multi

```python
1 + (
    save.Bubba[0][9 = Spare coins 1]
    + 5 * save.Bubba[0][10 = Spare coins 2]
    + 25 * save.Bubba[0][11 = Spare coins 3]
    + 100 * save.Bubba[0][12 = Spare coins 4]
) / 100
```

**Reads:** `Bubba`  

### SpareCoins_QTYfound

```python
floor(
    1
    + (
        Bubbastuff("TotUpgBonus", 27, 0)
        + Bubbastuff("CharismaBonus", 5, 0)
    ) / 100 + randomFloat()
)
```

**Uses:** `Bubbastuff`  

### T_FeatureUnlocked

**Inputs:** `t`

```python
if t == 0
    then if Bubbastuff("TotUpgBonus", 1, 0) >= 0.1 then 1 else 0 else if t == 1
    then if Bubbastuff("TotUpgBonus", 6, 0) >= 0.1 then 1 else 0 else if t == 2
    then if Bubbastuff("TotUpgBonus", 9, 0) >= 0.1 then 1 else 0 else if t == 3
    then if Bubbastuff("TotUpgBonus", 12, 0) >= 0.1 then 1 else 0 else if t == 4
    then if Bubbastuff("TotUpgBonus", 15, 0) >= 0.1 then 1 else 0
    else if t == 5 and Bubbastuff("TotUpgBonus", 21, 0) >= 0.1 then 1 else 0
```

**Uses:** `Bubbastuff`  

### TotalQTYofLVs

**Inputs:** `i` (read, then reused as a counter)

```python
if cache.DNSM.Bubba_LVzAll is not set or i == 99:
    cache.DNSM.Bubba_LVzAll = 0
    for index in range(28):
        cache.DNSM.Bubba_LVzAll = round(
            cache.DNSM.Bubba_LVzAll
            + save.Bubba[1][index]
            + save.Bubba[2][index]
        )
return cache.DNSM.Bubba_LVzAll
```

**Reads:** `Bubba`, `DNSM`  

### TotalUpgTypesAvailable

```python
round(save.PixelHelperActor[26].ActorEvents_713._GenINFO[150])
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TotUpgBonus

**Inputs:** `t`

```python
Bubbastuff("RealLV", t, 0)
    * CustomLists.BubbaUpg[floor(t)][3]
```

**Uses:** `Bubbastuff`  
**Reads:** `CustomLists`  

### UpgCost

**Inputs:** `t`

```python
1
    / (1 + Minehead("BonusQTY", 5, 0) / 100)
    * (1 / (1 + Bubbastuff("TotUpgBonus", 4, 0) / 100))
    * (1 / (1 + Bubbastuff("TotUpgBonus", 18, 0) / 100))
    * (1 / (1 + Summoning("EventShopOwned", 58, 0)))
    * MenagerieStuff("BubbaCheapener", t, 0)
    * (1 / (1 + Bubbastuff("TotUpgBonus", 26, 0) / 100))
    * (1 / (1 + Bubbastuff("CharismaBonus", 1, 0) / 100))
    * (
        pow(t + 1, 2)
        * save.Bubba[1][floor(t)] + pow(2.4 + t / 3.65, t)
        * pow(
            CustomLists.BubbaUpg[floor(t)][2],
            save.Bubba[1][floor(t)]
        )
    )
    * CustomLists.BubbaUpg[floor(t)][1]
```

**Uses:** `Bubbastuff`, `MenagerieStuff`, `Minehead`, `Summoning`  
**Reads:** `Bubba`, `CustomLists`  

### Xupg

**Inputs:** `t`

```python
299 - 47.5 * min(6, Bubbastuff("TotalUpgTypesAvailable", 0, 0) - 1 - 7 * floor(t / 7))
  + 95 * (t - 7 * floor(t / 7))
```

**Uses:** `Bubbastuff`  

### Yupg

**Inputs:** `t`

```python
212 - 36 * floor(max(0, Bubbastuff("TotalUpgTypesAvailable", 0, 0) - 1) / 7)
  + 72 * floor(t / 7)
```

**Uses:** `Bubbastuff`  
