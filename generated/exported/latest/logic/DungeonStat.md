# DungeonStat

9 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Arcade_BallBonus](#arcade_ballbonus)
- [Arcade_MaxClaimTime](#arcade_maxclaimtime)
- [Arcade_SecPerBall](#arcade_secperball)
- [BossHP_Adjust](#bosshp_adjust)
- [DropRate_Adjust](#droprate_adjust)
- [DungeonPassesUsedAtOnce](#dungeonpassesusedatonce)
- [HP](#hp)
- [PartySize](#partysize)
- [TimeToEndOfNextHappyHour](#timetoendofnexthappyhour)

---

### Arcade_BallBonus

```python
if cache.DNSM.Arcade_BallBonus is not set:
    cache.DNSM.Arcade_BallBonus = 0
    for index in range(len(CustomLists.AchBallzBonuses)):
        if AchieveStatus(CustomLists.AchBallzBonuses[index][0]) == 1:
            cache.DNSM.Arcade_BallBonus = round(
                cache.DNSM.Arcade_BallBonus
                + CustomLists.AchBallzBonuses[index][1]
            )
    cache.DNSM.Arcade_BallBonus += (
        cache.DNSM.AlchVials.arcadeBALLZ
        + 5 * save.Tasks[2][1][7]
        + min(50, StampBonus("ArcadeBallz"))
    )
return cache.DNSM.Arcade_BallBonus
```

**Uses:** `AchieveStatus`, `StampBonus`  
**Reads:** `CustomLists`, `DNSM`, `Tasks`  

### Arcade_MaxClaimTime

```python
ceil(3600 * (48 + min(10, StampBonus("ArcadeTimeMax"))))
```

**Uses:** `StampBonus`  

### Arcade_SecPerBall

```python
4000
    / (
        1
        + (
            DungeonStat("Arcade_BallBonus")
            + GetBribeBonus("14" = Weighted Marbles)
        ) / 100
    )
```

**Uses:** `DungeonStat`, `GetBribeBonus`  

**Follows on to:** [Arcade_BallBonus](#arcade_ballbonus)

### BossHP_Adjust

```python
pow(max(DungeonStat("PartySize") / 0.88, 1), 0.58)
```

**Uses:** `DungeonStat`  

**Follows on to:** [PartySize](#partysize)

### DropRate_Adjust

```python
pow(1 / max(DungeonStat("PartySize"), 1), 0.5)
```

**Uses:** `DungeonStat`  

**Follows on to:** [PartySize](#partysize)

### DungeonPassesUsedAtOnce

```python
if prayersReal(14, 0) > 0.5 then 2 else 1
```

**Uses:** `prayersReal`  

### HP

```python
cache.DNSM.PlayerHPmaxDN = 10 + CardBonus(68 = +{ Base Dungeon HP) + 5
    * DungeonCalc("TraitBonus", 0)
      + TotalStats("WIS") + (cache.DNSM.DungeonStats.maxHp
      + cache.DNSM.DungeonStats.hpMpBloU)
cache.DNSM.PlayerHPmaxLIST = []
cache.DNSM.PlayerHPmaxLIST.push(
    1
    + EtcBonus("37" = % TOTAL HP) / 100
)
cache.DNSM.PlayerHPmaxLIST.push(max(0.05, 1 - cache.DNSM.DungeonStats.DRandHP / 100))
return if DungeonCalc("TraitBonus", 24) == 1 then 2
    else cache.DNSM.PlayerHPmaxDN
    * cache.DNSM.PlayerHPmaxLIST[0]
    * cache.DNSM.PlayerHPmaxLIST[1]
```

**Uses:** `CardBonus`, `DungeonCalc`, `EtcBonus`, `TotalStats`, `push`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### PartySize

```python
len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56])
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TimeToEndOfNextHappyHour

```python
cache.DNSM.TimeHappyHourDN1 = 0
for index in range(len(FirebaseStorage.getServerVarLoadList("HappyHours"))):
    if FirebaseStorage.getServerVarLoadList("HappyHours")[index] == 0:
        FirebaseStorage.makeRandom(floor(save.TimeAway.GlobalTime / 604800))
        cache.DNSM.TimeHappyHourDN1 = floor(381600 + 1000 * FirebaseStorage.getRandom())
        if save.TimeAway.GlobalTime - 604800 * floor(save.TimeAway.GlobalTime / 604800) < cache.DNSM.TimeHappyHourDN1:
            break
    elif save.TimeAway.GlobalTime - 604800 * floor(save.TimeAway.GlobalTime / 604800) < FirebaseStorage.getServerVarLoadList("HappyHours")[index]:
        cache.DNSM.TimeHappyHourDN1 = FirebaseStorage.getServerVarLoadList("HappyHours")[index]
        break
return cache.DNSM.TimeHappyHourDN1
```

**Reads:** `DNSM`, `TimeAway`  
