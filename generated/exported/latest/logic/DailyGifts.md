# DailyGifts

17 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BonusQtyBase](#bonusqtybase)
- [BonusQtyColour](#bonusqtycolour)
- [BonusQtyTOTAL](#bonusqtytotal)
- [Calendar_CurrentDay](#calendar_currentday)
- [Calendar_GiftBoxType](#calendar_giftboxtype)
- [Calendar_GiftSkillType](#calendar_giftskilltype)
- [Calendar_RootDay](#calendar_rootday)
- [DayRNG](#dayrng)
- [GiveDailyPlushGains](#givedailyplushgains)
- [PlushieLvMax](#plushielvmax)
- [PlushieLvREQ](#plushielvreq)
- [PlushieOwned](#plushieowned)
- [RewardOdds](#rewardodds)
- [RewardQTY](#rewardqty)
- [RewardType](#rewardtype)
- [SetsAvailable](#setsavailable)
- [TabType](#tabtype)

---

### BonusQtyBase

**Inputs:** `t`, `i`

```python
n = cache.DNSM
if cache.DNSM.PlushBonBase is not set or i == -1:
    cache.DNSM.PlushBonBase = []
    for r in range(len(CustomLists.GiftsSets)):
        cache.DNSM.PlushBonBase.push([])
        cache.DNSM.PlushBonBase[r].push(0)
        cache.DNSM.PlushBonBase[r].push(0)
        cache.DNSM.PlushBonBase[r].push(0)
        cache.DNSM.PlushBonBase[r].push(0)
    for r in range(len(CustomLists.GiftsPlushies)):
        cache.DNSM.PlushBonQ_DN = r
        for index in range(round(DailyGifts("PlushieLvMax", 0, 0) + 1)):
            if "," in str(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushBonQ_DN)][round(5 + index)])
                and "(Daily)" not in str(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushBonQ_DN)][round(5 + index)])
                and DailyGifts("PlushieOwned", cache.DNSM.PlushBonQ_DN, index) == 1:
                cache.DNSM.PlushBonBase[floor(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushBonQ_DN)][0])][floor(str(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushBonQ_DN)][round(5
                  + index)]).split(",")[1])] += str(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushBonQ_DN)][round(5
                  + index)]).split(",")[2]
return if i == -1 then 0 else cache.DNSM.PlushBonBase[floor(t)][floor(i)]
```

**Uses:** `DailyGifts`, `push`, `split`  
**Reads:** `CustomLists`, `DNSM`  

### BonusQtyColour

**Inputs:** `t`, `i`

```python
GiftsSets_entry = CustomLists.GiftsSets[floor(t)][round(13 + i)]
if DailyGifts("BonusQtyTOTAL", t, i) < GiftsSets_entry:
    return 0
elif DailyGifts("BonusQtyTOTAL", t, i) < 5 * GiftsSets_entry:
    return 1
elif DailyGifts("BonusQtyTOTAL", t, i) < 100 * GiftsSets_entry:
    return 2
elif DailyGifts("BonusQtyTOTAL", t, i) < 1000 * GiftsSets_entry:
    return 3
elif DailyGifts("BonusQtyTOTAL", t, i) < 10000 * GiftsSets_entry:
    return 4
else:
    return 5
```

**Uses:** `DailyGifts`  
**Reads:** `CustomLists`  

### BonusQtyTOTAL

**Inputs:** `t`, `i`

```python
save.DailyGifts[0][floor(4 * t + i)] + DailyGifts("BonusQtyBase", t, i)
```

**Uses:** `DailyGifts`  
**Reads:** `DailyGifts`  

### Calendar_CurrentDay

```python
floor((save.TimeAway.GlobalTime - 28800) / 86400)
```

**Reads:** `TimeAway`  

### Calendar_GiftBoxType

**Inputs:** `t`

```python
min(
    floor(
        DailyGifts("DayRNG", round(t), 0)
        * DailyGifts("SetsAvailable", 0, 0)
    ), 1
)
```

**Uses:** `DailyGifts`  

### Calendar_GiftSkillType

**Inputs:** `t`

```python
min(
    floor(
        DailyGifts("DayRNG", round(t + 1723), 0)
        * DailyGifts("SetsAvailable", 0, 0)
    ), 1
)
```

**Uses:** `DailyGifts`  

### Calendar_RootDay

```python
7 * floor((DailyGifts("Calendar_CurrentDay", 0, 0) + 4) / 7) - 4
```

**Uses:** `DailyGifts`  

### DayRNG

**Inputs:** `t`

```python
43758.5453
    * Math.sin(12.9898 * t) - floor(43758.5453 * Math.sin(12.9898 * t))
```

### GiveDailyPlushGains

```python
for index in range(len(CustomLists.GiftsPlushies)):
    cache.DNSM.PlushDayGv_DN = index
    for index2 in range(round(DailyGifts("PlushieLvMax", 0, 0) + 1)):
        if "(Daily)" in str(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushDayGv_DN)][round(5 + index2)])
            and DailyGifts("PlushieOwned", cache.DNSM.PlushDayGv_DN, index2) == 1:
            cache.DNSM.PlushDayGv_Mult = 1
            if CustomLists.GiftsPlushies[floor(cache.DNSM.PlushDayGv_DN)][0] == 0
                and DailyGifts("PlushieOwned", 4, 2) == 1:
                cache.DNSM.PlushDayGv_Mult = 2
            save.DailyGifts[0][floor(4
              * CustomLists.GiftsPlushies[floor(cache.DNSM.PlushDayGv_DN)][0]
              + str(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushDayGv_DN)][round(5
              + index2)]).split(",")[1])] += cache.DNSM.PlushDayGv_Mult
                * str(CustomLists.GiftsPlushies[floor(cache.DNSM.PlushDayGv_DN)][round(5
                  + index2)]).split(",")[2]
return 0
```

**Uses:** `DailyGifts`, `split`  
**Reads:** `CustomLists`, `DNSM`, `DailyGifts`  

### PlushieLvMax

```python
2
```

### PlushieLvREQ

**Inputs:** `t`

```python
if t == 5:
    return 3
elif t == 4:
    return 2
elif t == 3:
    return 4
elif t == 2:
    return 3
elif t == 1:
    return 2
else:
    return 1
```

### PlushieOwned

**Inputs:** `t`, `i`

```python
n = cache.DNSM
if cache.DNSM.PlushieOwnedfr is not set or i == -1:
    cache.DNSM.PlushieOwnedfr = []
    e = 0
    while e < len(CustomLists.GiftsPlushies):
        e += 1
        cache.DNSM.PlushieOwnedfr.push(-1)
    for index in range(len(save.DailyGiftPlush)):
        cache.DNSM.PlushOwn_DN = index
        for index2 in range(floor(min(28, floor(len(save.DailyGiftPlush[floor(cache.DNSM.PlushOwn_DN)]) / 3)))):
            if save.DailyGiftPlush[floor(cache.DNSM.PlushOwn_DN)][round(3 * index2)] >= 0
                and save.DailyGiftPlush[floor(cache.DNSM.PlushOwn_DN)][round(3 * index2 + 1)] > cache.DNSM.PlushieOwnedfr[floor(save.DailyGiftPlush[floor(cache.DNSM.PlushOwn_DN)][round(3 * index2)])]:
                cache.DNSM.PlushieOwnedfr[floor(save.DailyGiftPlush[floor(cache.DNSM.PlushOwn_DN)][round(3
                  * index2)])] = save.DailyGiftPlush[floor(cache.DNSM.PlushOwn_DN)][round(3
                  * index2 + 1)]
return if i == -1 then 0 else if cache.DNSM.PlushieOwnedfr[floor(t)] >= i then 1 else 0
```

**Uses:** `push`  
**Reads:** `CustomLists`, `DNSM`, `DailyGiftPlush`  

**Engine residue:** `uncounted-loop`

### RewardOdds

**Inputs:** `t`, `i`

```python
cache.DNSM.DG_OddsDL = []
cache.DNSM.DG_OddsDL.push(0.03)
cache.DNSM.DG_OddsDL.push(0.02)
cache.DNSM.DG_OddsDL.push(0.01)
cache.DNSM.DG_OddsDL.push(0.01)
cache.DNSM.DG_OddsDL.push(0.07)
cache.DNSM.DG_OddsDL.push(0.09)
cache.DNSM.DG_OddsDL.push(0.09)
cache.DNSM.DG_OddsDL.push(0.13)
cache.DNSM.DG_OddsDL.push(0.55)
if CustomLists.GiftsSets[floor(t)][3] in save.Spelunk[46 = Hats on the Hat Rack]:
    cache.DNSM.DG_OddsDL[0] += cache.DNSM.DG_OddsDL[3]
    cache.DNSM.DG_OddsDL[3] = 0
if CustomLists.GiftsSets[floor(t)][2] in save.Spelunk[54 = Capes on the Cape Vine]:
    cache.DNSM.DG_OddsDL[0] += cache.DNSM.DG_OddsDL[2]
    cache.DNSM.DG_OddsDL[2] = 0
if save.Spelunk[17 = Nametag copies owned][floor(StringTools.replace(str(CustomLists.GiftsSets[floor(t)][1]), "EquipmentNametag", ""))] >= 5:
    cache.DNSM.DG_OddsDL[0] += cache.DNSM.DG_OddsDL[1]
    cache.DNSM.DG_OddsDL[1] = 0
return cache.DNSM.DG_OddsDL[floor(i)]
```

**Uses:** `push`  
**Reads:** `CustomLists`, `DNSM`, `Spelunk`  

### RewardQTY

**Inputs:** `t`

```python
if t == 2 then 20 else if t == 1 then 5 else 1
```

### RewardType

**Inputs:** `t`

```python
cache.DNSM.DG_RNG = randomFloat()
cache.DNSM.DG_rng2 = 8
for index in range(9):
    cache.DNSM.DG_RNG -= DailyGifts("RewardOdds", t, index)
    if cache.DNSM.DG_RNG < 0:
        cache.DNSM.DG_rng2 = index
        break
return cache.DNSM.DG_rng2
```

**Uses:** `DailyGifts`  
**Reads:** `DNSM`  

### SetsAvailable

```python
1
```

### TabType

**Inputs:** `t`

```python
CustomLists.Research[64][floor(t)]
```

**Reads:** `CustomLists`  
