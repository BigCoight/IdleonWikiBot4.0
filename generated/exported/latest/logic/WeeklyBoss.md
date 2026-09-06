# WeeklyBoss

10 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BonusBuffAll](#bonusbuffall)
- [BonusDmgAll](#bonusdmgall)
- [BonusDmgATTACK](#bonusdmgattack)
- [BossHPmax](#bosshpmax)
- [BossID](#bossid)
- [BossTask](#bosstask)
- [Choice](#choice)
- [ChoiceQTY](#choiceqty)
- [POW](#pow)
- [TaskQTY](#taskqty)

---

### BonusBuffAll

```python
pow(2, min(1, save.WeeklyBoss.i))
```

**Reads:** `WeeklyBoss`  

### BonusDmgAll

```python
(1 + save.WeeklyBoss.e / 100)
    * pow(2, save.WeeklyBoss.j)
```

**Reads:** `WeeklyBoss`  

### BonusDmgATTACK

```python
1 + (
    save.WeeklyBoss.a
    + save.WeeklyBoss.b
) / 100
```

**Reads:** `WeeklyBoss`  

### BossHPmax

```python
CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][4]
    * pow(
        CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][5],
        save.OptionsListAccount[187]
    )
```

**Uses:** `WeeklyBoss`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### BossID

```python
max(
    0,
    min(
        len(CustomLists.WeeklyBOSS) - 1,
        floor(
            save.PixelHelperActor[24].ActorEvents_623._GenINFO[37] / 1000
            * len(CustomLists.WeeklyBOSS)
        )
    )
)
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### BossTask

```python
save.PixelHelperActor[24].ActorEvents_623._GenINFO[38][floor(save.OptionsListAccount[185])]
```

**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Choice

**Inputs:** `t`

```python
if save.OptionsListAccount[185] >= len(save.GetPlayersUsernames) then 0
    else save.PixelHelperActor[24].ActorEvents_623._GenINFO[46][floor(save.OptionsListAccount[185])][floor(t)]
```

**Reads:** `GetPlayersUsernames`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ChoiceQTY

**Inputs:** `t`

```python
WeeklyACTION_entry2 = CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", t))][2]
WeeklyACTION_entry = CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", t))][1]
return if CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", t))][4] == 0
    then floor(
        WeeklyBoss("BonusDmgATTACK", 0)
        * WeeklyBoss("BonusDmgAll", 0)
        * pow(WeeklyBoss("POW", 0), WeeklyACTION_entry) * WeeklyACTION_entry2
    )
    else if CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", t))][4] == 1
    then floor(
        WeeklyBoss("BonusBuffAll", 0)
        * pow(WeeklyBoss("POW", 0), WeeklyACTION_entry) * WeeklyACTION_entry2
    )
    else floor(pow(WeeklyBoss("POW", 0), WeeklyACTION_entry) * WeeklyACTION_entry2)
```

**Uses:** `WeeklyBoss`  
**Reads:** `CustomLists`  

### POW

```python
max(
    0,
    WeeklyBoss("TaskQTY", 0)
    / max(
        1,
        WeeklyBoss("TaskQTY", 0)
        + CustomLists.WeeklyTASK[floor(WeeklyBoss("BossTask", 0))][1]
    )
)
```

**Uses:** `WeeklyBoss`  
**Reads:** `CustomLists`  

### TaskQTY

```python
PlayerDATABASE_entry = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]
if save.OptionsListAccount[185] >= len(save.GetPlayersUsernames):
    return 0
if WeeklyBoss("BossTask", 0) == 0:
    return PlayerDATABASE_entry.Lv0[1]
if WeeklyBoss("BossTask", 0) == 1:
    return PlayerDATABASE_entry.Lv0[4]
if WeeklyBoss("BossTask", 0) == 2:
    return PlayerDATABASE_entry.Lv0[3]
if WeeklyBoss("BossTask", 0) == 3:
    return PlayerDATABASE_entry.Lv0[9]
if WeeklyBoss("BossTask", 0) == 4:
    return PlayerDATABASE_entry.Lv0[5]
if WeeklyBoss("BossTask", 0) == 5:
    return PlayerDATABASE_entry.Lv0[6]
if WeeklyBoss("BossTask", 0) == 6:
    return PlayerDATABASE_entry.Lv0[7]
if WeeklyBoss("BossTask", 0) == 7:
    return PlayerDATABASE_entry.Lv0[10]
if WeeklyBoss("BossTask", 0) == 8:
    return PlayerDATABASE_entry.Lv0[12]
if WeeklyBoss("BossTask", 0) == 9:
    return PlayerDATABASE_entry.Lv0[14]
if WeeklyBoss("BossTask", 0) == 24:
    return PlayerDATABASE_entry.Lv0[8]
if WeeklyBoss("BossTask", 0) == 10:
    return PlayerHPmax()
if WeeklyBoss("BossTask", 0) == 11:
    return PlayerMPmax()
if WeeklyBoss("BossTask", 0) == 12:
    return PlayerAccTot()
if WeeklyBoss("BossTask", 0) == 13:
    return TotalStats("Defence")
if WeeklyBoss("BossTask", 0) == 14:
    return 100 * PlayerSpeedBonus()
if WeeklyBoss("BossTask", 0) == 15:
    return MaxCapacity("bCraftOtherPlayer")
if WeeklyBoss("BossTask", 0) == 16:
    return ArbitraryCode("TotalQuestsComplete")
if WeeklyBoss("BossTask", 0) == 17:
    i = CustomLists.MapDetails[53][0][0]
    return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[53][0]))
if WeeklyBoss("BossTask", 0) == 18:
    return PlayerDATABASE_entry.Lv0[0]
elif WeeklyBoss("BossTask", 0) == 19:
    i = CustomLists.MapDetails[1][0][0]
    return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[1][0]))
elif WeeklyBoss("BossTask", 0) == 20:
    i = CustomLists.MapDetails[116][0][0]
    return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[116][0]))
elif WeeklyBoss("BossTask", 0) == 21:
    i = CustomLists.MapDetails[205][0][0]
    return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[205][0]))
elif WeeklyBoss("BossTask", 0) == 22:
    return ceil(getLOG(DamageDealed("Max")))
elif WeeklyBoss("BossTask", 0) == 23:
    i = CustomLists.MapDetails[158][0][0]
    return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[158][0]))
else:
    return 0
```

**Uses:** `ArbitraryCode`, `DamageDealed`, `MaxCapacity`, `PlayerAccTot`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeedBonus`, `TotalStats`, `WeeklyBoss`, `getLOG`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `OptionsListAccount`, `PlayerDATABASE`  

**Follows on to:** [Defence](TotalStats.md#defence), [Max](DamageDealed.md#max), [TotalQuestsComplete](ArbitraryCode.md#totalquestscomplete), [bCraftOtherPlayer](MaxCapacity.md#bcraftotherplayer)
