# WeeklyBoss

4 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BossHPmax](#bosshpmax)
- [BossID](#bossid)
- [BossTask](#bosstask)
- [TaskQTY](#taskqty)

---

### BossHPmax

```
CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][4]
    * pow(
        CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][5],
        save.OptionsListAccount[187]
    )
```

**Uses:** `WeeklyBoss`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### BossID

```
max(
    0,
    min(
        len(CustomLists.WeeklyBOSS) - 1,
        floor(
            n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[37]
              / 1000
            * len(CustomLists.WeeklyBOSS)
        )
    )
)
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### BossTask

```
n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[38][floor(save.OptionsListAccount[185])]
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TaskQTY

```
if (save.OptionsListAccount[185] >= len(save.GetPlayersUsernames)):
    return 0
if (WeeklyBoss("BossTask", 0) == 0):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[1]
if (WeeklyBoss("BossTask", 0) == 1):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[4]
if (WeeklyBoss("BossTask", 0) == 2):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[3]
if (WeeklyBoss("BossTask", 0) == 3):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[9]
if (WeeklyBoss("BossTask", 0) == 4):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[5]
if (WeeklyBoss("BossTask", 0) == 5):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[6]
if (WeeklyBoss("BossTask", 0) == 6):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[7]
if (WeeklyBoss("BossTask", 0) == 7):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[10]
if (WeeklyBoss("BossTask", 0) == 8):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[12]
if (WeeklyBoss("BossTask", 0) == 9):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[14]
if (WeeklyBoss("BossTask", 0) == 24):
    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[8]
if (WeeklyBoss("BossTask", 0) == 10):
    return PlayerHPmax()
if (WeeklyBoss("BossTask", 0) == 11):
    return PlayerMPmax()
if (WeeklyBoss("BossTask", 0) == 12):
    return PlayerAccTot()
if (WeeklyBoss("BossTask", 0) == 13):
    return TotalStats("Defence")
if (WeeklyBoss("BossTask", 0) == 14):
    return 100 * PlayerSpeedBonus()
if (WeeklyBoss("BossTask", 0) == 15):
    return MaxCapacity("bCraftOtherPlayer")
if (WeeklyBoss("BossTask", 0) == 16):
    return ArbitraryCode("TotalQuestsComplete")
if (WeeklyBoss("BossTask", 0) == 17):
    return ceil(getLOG(CustomLists.MapDetails[53 = TaskQTY][0][0]
      - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[53][0]))
return if WeeklyBoss("BossTask", 0) == 18 then e = save.PlayerDATABASE
e[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[0] else if WeeklyBoss("BossTask", 0) == 19 then i = CustomLists.MapDetails[1 = TaskQTY][0][0]
ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[1][0])) else if WeeklyBoss("BossTask", 0) == 20 then i = CustomLists.MapDetails[116 = TaskQTY][0][0]
ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[116][0])) else if WeeklyBoss("BossTask", 0) == 21 then i = CustomLists.MapDetails[205 = TaskQTY][0][0]
ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[205][0])) else if WeeklyBoss("BossTask", 0) == 22 then ceil(getLOG(DamageDealed("Max"))) else if WeeklyBoss("BossTask", 0) == 23 then i = CustomLists.MapDetails[158 = TaskQTY][0][0]
ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[158][0])) else 0
```

**Uses:** `ArbitraryCode`, `DamageDealed`, `MaxCapacity`, `PlayerAccTot`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeedBonus`, `TotalStats`, `WeeklyBoss`, `getLOG`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `OptionsListAccount`, `PlayerDATABASE`  

**Follows on to:** [Max](DamageDealed.md#max), [bCraftOtherPlayer](MaxCapacity.md#bcraftotherplayer)
