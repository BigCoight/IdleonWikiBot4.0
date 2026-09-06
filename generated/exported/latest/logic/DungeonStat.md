# DungeonStat

25 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Arcade_BallBonus](#arcade_ballbonus)
- [Arcade_MaxClaimTime](#arcade_maxclaimtime)
- [Arcade_SecPerBall](#arcade_secperball)
- [BossDMG](#bossdmg)
- [BossHP_Adjust](#bosshp_adjust)
- [CardChance](#cardchance)
- [cash](#cash)
- [CRITCHANCE](#critchance)
- [CRITDMG](#critdmg)
- [DEF](#def)
- [DMG](#dmg)
- [DropRarity](#droprarity)
- [DropRate_Adjust](#droprate_adjust)
- [DungeonPassesUsedAtOnce](#dungeonpassesusedatonce)
- [HP](#hp)
- [invuln](#invuln)
- [MASTERY](#mastery)
- [MP](#mp)
- [MultiHitPCT](#multihitpct)
- [PartySize](#partysize)
- [sellMultiPCT](#sellmultipct)
- [sellPrice](#sellprice)
- [SPEED](#speed)
- [TimeToEndOfNextHappyHour](#timetoendofnexthappyhour)
- [Weapon_Power](#weapon_power)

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

### BossDMG

```python
CardBonus(71 = +{% Dungeon Boss Dmg)
  + EtcBonus("33" = % BOSS DAMAGE)
  + cache.DNSM.DungeonStats.bossDmg
```

**Uses:** `CardBonus`, `EtcBonus`  
**Reads:** `DNSM`  

### BossHP_Adjust

```python
pow(max(DungeonStat("PartySize") / 0.88, 1), 0.58)
```

**Uses:** `DungeonStat`  

**Follows on to:** [PartySize](#partysize)

### CardChance

```python
1 + CardBonus(64 = +{% Dungeon Card Chance) / 100
```

**Uses:** `CardBonus`  

### cash

```python
1 + (
    cache.DNSM.DungeonStats.monsterCash
    + EtcBonus("40" = % CASH FROM MOBS)
    + CardBonus(69 = +{% Dungeon Money)
) / 100
```

**Uses:** `CardBonus`, `EtcBonus`  
**Reads:** `DNSM`  

### CRITCHANCE

```python
(
    cache.DNSM.DungCRTch = 0, cache.DNSM.DungeonStats.sneakCR > 0.5
    and i = min(
        cache.DNSM.sneakCRVAL
        * cache.DNSM.DungeonStats.sneakCR, 30
    ), cache.DNSM.DungCRTch = i, 5
    + cache.DNSM.DungCRTch
    + 15 * floor(cache.DNSM.DungeonStats.critGodU / 599)
    + cache.DNSM.DungeonStats.critChance
    + cache.DNSM.DungeonStats.dmgCritSpdU * len(cache.DNSM.dmgCritSpdUVAL)
    + EtcBonus("31" = % CRIT CHANCE)
)
```

**Uses:** `EtcBonus`  
**Reads:** `DNSM`  

### CRITDMG

```python
1.2 + (
    cache.DNSM.DungeonStats.critDmg
    + cache.DNSM.DungeonStats.critGodU
    + EtcBonus("35" = % CRIT DMG)
) / 100
```

**Uses:** `EtcBonus`  
**Reads:** `DNSM`  

### DEF

```python
min(
    95, EtcBonus("39" = % BLOCK CHANCE)
    + CardBonus(62 = +{% Block Chance)
    + cache.DNSM.DungeonStats.BlockChance
    + cache.DNSM.DungeonStats.hpMpBloU
    + min(
        0.3
        * cache.DNSM.blockStackVAL,
        cache.DNSM.DungeonStats.blockStack
    )
    + min(cache.DNSM.DungeonStats.defGodU, 30)
)
```

**Uses:** `CardBonus`, `EtcBonus`  
**Reads:** `DNSM`  

### DMG

```python
if GetBuffBonuses(615, 1) == 1 then 1
    else (
        t = cache.DNSM, i = 4
        + CardBonus(63 = +{ Base Dungeon Damage)
        + (
            DungeonCalc("TraitBonus", 7)
            * cache.DNSM.DungeonStats.QTYofItemRAR1 + 5
            * DungeonCalc("TraitBonus", 9)
            * cache.DNSM.DungeonStats.QTYofItemRAR3
        )
        + 3 * DungeonCalc("TraitBonus", 1)
        + TotalStats("STR")
        + (
            cache.DNSM.DungeonStats.baseDmg
            + cache.DNSM.DungeonStats.baseDmg2 * (
                1
                + cache.DNSM.DungeonStats.baseDmgPLUS / 100
            )
            + max(
                0,
                floor(
                    floor(min(DungeonStat("HP"), 150) / 10)
                    * cache.DNSM.DungeonStats.hpDmgArma
                )
            )
        )
        + pow(DungeonStat("Weapon_Power")
          / 3, 2), t.DungDMG = i, i = [], t = cache.DNSM.DungDMGlist = i, cache.DNSM.DungDMGlist.push((1
          + EtcBonus("32" = % TOTAL DAMAGE)
          / 100) * (1 + (cache.DNSM.DungeonStats.pctDmg
          + cache.DNSM.DungeonStats.fullMpDmg
          * floor(min(1, (save.PlayerMP + 1) / DungeonStat("MP") + save.PixelHelperActor[9].ActorEvents_498._GenINFO[89])))
          / 100)), cache.DNSM.DungDMGlist.push(1
          + (cache.DNSM.DungeonStats.dmgCritSpdU
          * len(cache.DNSM.dmgCritSpdUVAL)
          + (cache.DNSM.DungeonStats.dmgTakenU
          + (cache.DNSM.DungeonStats.allGreyDmg + (min(cache.DNSM.DungeonStats.hpMissingDmg, round(max(0, DungeonStat("HP") - save.PlayerHP) / DungeonStat("HP") * 200)) + (min(100, cache.DNSM.DungeonStats.skillingDmg * cache.DNSM.skillingDmgVAL) + (cache.DNSM.DungeonStats.defGodU + CardBonus(72 = +{% Total Dungeon Dmg)))))))
          / 100), cache.DNSM.DungDMG * cache.DNSM.DungDMGlist[0]
          * cache.DNSM.DungDMGlist[1]
          * (1 + 0.5 * save.PixelHelperActor[9].ActorEvents_498._GenINFO[94][5])
    )
```

**Uses:** `CardBonus`, `DungeonCalc`, `DungeonStat`, `EtcBonus`, `GetBuffBonuses`, `TotalStats`, `push`  
**Reads:** `DNSM`, `PixelHelperActor`, `PlayerHP`, `PlayerMP`  

**Follows on to:** [HP](#hp), [MP](#mp), [STR](TotalStats.md#str), [Weapon_Power](#weapon_power)

**Engine residue:** `engine-behavior`

### DropRarity

```python
CardBonus(74 = +{% Dungeon Drop Rate)
  + EtcBonus("41" = % DROP CHANCE)
  + (cache.DNSM.DungeonStats.DropRarity
  + cache.DNSM.DungeonStats.reviveU
  + (cache.DNSM.DungeonStats.DRandHP
  + cache.DNSM.DungeonStats.QTYofItemRAR0
  * DungeonCalc("TraitBonus", 6)))
```

**Uses:** `CardBonus`, `DungeonCalc`, `EtcBonus`  
**Reads:** `DNSM`  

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

**Follows on to:** [WIS](TotalStats.md#wis)

### invuln

```python
cache.DNSM.DungeonStats.invuln
```

**Reads:** `DNSM`  

### MASTERY

```python
min(0.9, 0.25 + EtcBonus("34" = % MASTERY) / 100)
```

**Uses:** `EtcBonus`  

### MP

```python
(
    i = 10
    + CardBonus(61 = +{ Base Dungeon MP)
    + 3 * DungeonCalc(
        "TraitBonus", 8
    ) * cache.DNSM.DungeonStats.QTYofItemRAR2
    + 5 * DungeonCalc("TraitBonus", 2)
    + TotalStats("WIS")
    + (cache.DNSM.DungeonStats.maxMp
      + cache.DNSM.DungeonStats.hpMpBloU), cache.DNSM.PlayerMPmaxDN = i, if DungeonCalc("TraitBonus", 26) == 1 then 1
    else (1 + EtcBonus("38" = % TOTAL MP) / 100)
      * (1 + 100 * floor(cache.DNSM.DungeonStats.manaGodU / 1.9) / 100)
      * cache.DNSM.PlayerMPmaxDN
)
```

**Uses:** `CardBonus`, `DungeonCalc`, `EtcBonus`, `TotalStats`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

**Follows on to:** [WIS](TotalStats.md#wis)

### MultiHitPCT

```python
cache.DNSM.DungeonStats.multiHit
```

**Reads:** `DNSM`  

### PartySize

```python
len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56])
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### sellMultiPCT

```python
cache.DNSM.DungeonStats.sellPrice
```

**Reads:** `DNSM`  

### sellPrice

```python
1 + cache.DNSM.DungeonStats.sellPrice / 100
```

**Reads:** `DNSM`  

### SPEED

```python
(
    cache.DNSM.DungeonStats.MoveSpeed
    + TotalStats("AGI")
    + CardBonus(86 = +{% Dungeon Move Speed)
    + EtcBonus("36" = % MOVE SPEED)
    + 25 * save.PixelHelperActor[9].ActorEvents_498._GenINFO[94][4]
) / 100
```

**Uses:** `CardBonus`, `EtcBonus`, `TotalStats`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Follows on to:** [AGI](TotalStats.md#agi)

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

### Weapon_Power

```python
TotalStats("Dung_Power")
```

**Uses:** `TotalStats`  

**Follows on to:** [Dung_Power](TotalStats.md#dung_power)
