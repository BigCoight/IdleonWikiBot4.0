# fontorealz

14 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BubbaBonus](#bubbabonus)
- [BubbaTraits](#bubbatraits)
- [DG_BonusFonty](#dg_bonusfonty)
- [FriendBonusLV](#friendbonuslv)
- [JellyName](#jellyname)
- [PetRarityFonty](#petrarityfonty)
- [PokerCardSuits](#pokercardsuits)
- [RibbonTierz](#ribbontierz)
- [SpelunkyAmber](#spelunkyamber)
- [StatueFlairs](#statueflairs)
- [SumCozt](#sumcozt)
- [SushiLVs](#sushilvs)
- [SushiTiers](#sushitiers)
- [TournyRank](#tournyrank)

---

### BubbaBonus

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t >= 1000
    then getFont(652) else if t >= 500
    then getFont(651) else if t >= 100
    then getFont(650)
    else getFont(95)
```

### BubbaTraits

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t >= 100
    then getFont(652) else if t >= 50
    then getFont(651) else if t >= 10
    then getFont(650)
    else getFont(95)
```

### DG_BonusFonty

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t == 0
    then getFont(220) else if t == 1
    then getFont(221) else if t == 2
    then getFont(222) else if t == 3
    then getFont(749) else if t == 4
    then getFont(753)
    else getFont(779)
```

### FriendBonusLV

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t > 8000
    then getFont(564) else if t > 5000
    then getFont(324) else if t > 3000
    then getFont(323) else if t > 1000
    then getFont(322)
    else getFont(319)
```

### JellyName

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t == 0
    then getFont(251) else if t == 1
    then getFont(244) else if t == 2
    then getFont(151) else if t == 3
    then getFont(108) else if t == 4
    then getFont(33) else if t == 5
    then getFont(107)
    else getFont(33)
```

### PetRarityFonty

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t <= 0
    then getFont(475) else if t <= 2
    then getFont(223) else if t <= 5
    then getFont(352) else if t <= 8
    then getFont(137)
    else getFont(109)
```

### PokerCardSuits

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t == 0
    then getFont(137) else if t == 1
    then getFont(475) else if t == 2
    then getFont(315)
    else getFont(223)
```

### RibbonTierz

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t <= 4
    then getFont(95) else if t <= 9
    then getFont(650) else if t <= 14
    then getFont(651) else if t <= 19
    then getFont(652)
    else getFont(751)
```

### SpelunkyAmber

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

```python
if Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000000000000000000
    then getFont(244)
    else if Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000
    then getFont(74)
    else if Spelunk("AmberDenominator", 0, 0) == 1000000000
    then getFont(151)
    else if Spelunk("AmberDenominator", 0, 0) == 1000
    then getFont(108)
    else getFont(107)
```

**Uses:** `Spelunk`  

### StatueFlairs

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t == 1
    then getFont(108) else if t == 2
    then getFont(151) else if t == 3
    then getFont(107) else if t == 4
    then getFont(244) else if t == 5
    then getFont(251) else if t == 6
    then getFont(74)
    else getFont(33)
```

### SumCozt

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t == 0
    then getFont(33) else if t == 1
    then getFont(151) else if t == 2
    then getFont(251) else if t == 3 or t == 7
    then getFont(108) else if t == 4
    then getFont(244) else if t == 5
    then getFont(107) else if t == 6
    then getFont(151)
    else getFont(33)
```

### SushiLVs

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t <= 4
    then getFont(95) else if t <= 9
    then getFont(650) else if t <= 24
    then getFont(651) else if t <= 49
    then getFont(652) else if t <= 99
    then getFont(751)
    else getFont(752)
```

### SushiTiers

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t <= 9
    then getFont(95) else if t <= 19
    then getFont(650) else if t <= 29
    then getFont(651) else if t <= 39
    then getFont(652) else if t <= 49
    then getFont(751)
    else getFont(752)
```

### TournyRank

**Presentation:** which font a value is drawn in, by how big it is, rather than a game rule.

**Inputs:** `t`

```python
if t == 4
    then getFont(752) else if t == 3
    then getFont(751) else if t == 2
    then getFont(652) else if t == 1
    then getFont(651)
    else getFont(650)
```
