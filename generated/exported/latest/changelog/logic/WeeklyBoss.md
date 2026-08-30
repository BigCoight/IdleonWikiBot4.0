# WeeklyBoss

1.20b → 1.20c. *1 changed.*

### `TaskQTY`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (save.OptionsListAccount[185] >= len(save.GetPlayersUsernames)):
+ PlayerDATABASE_entry = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]
+ if save.OptionsListAccount[185] >= len(save.GetPlayersUsernames):
      return 0
- if (WeeklyBoss("BossTask", 0) == 0):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[1]
- if (WeeklyBoss("BossTask", 0) == 1):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[4]
- if (WeeklyBoss("BossTask", 0) == 2):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[3]
- if (WeeklyBoss("BossTask", 0) == 3):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[9]
- if (WeeklyBoss("BossTask", 0) == 4):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[5]
- if (WeeklyBoss("BossTask", 0) == 5):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[6]
- if (WeeklyBoss("BossTask", 0) == 6):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[7]
- if (WeeklyBoss("BossTask", 0) == 7):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[10]
- if (WeeklyBoss("BossTask", 0) == 8):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[12]
- if (WeeklyBoss("BossTask", 0) == 9):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[14]
- if (WeeklyBoss("BossTask", 0) == 24):
-     return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[8]
- if (WeeklyBoss("BossTask", 0) == 10):
+ if WeeklyBoss("BossTask", 0) == 0:
+     return PlayerDATABASE_entry.Lv0[1]
+ if WeeklyBoss("BossTask", 0) == 1:
+     return PlayerDATABASE_entry.Lv0[4]
+ if WeeklyBoss("BossTask", 0) == 2:
+     return PlayerDATABASE_entry.Lv0[3]
+ if WeeklyBoss("BossTask", 0) == 3:
+     return PlayerDATABASE_entry.Lv0[9]
+ if WeeklyBoss("BossTask", 0) == 4:
+     return PlayerDATABASE_entry.Lv0[5]
+ if WeeklyBoss("BossTask", 0) == 5:
+     return PlayerDATABASE_entry.Lv0[6]
+ if WeeklyBoss("BossTask", 0) == 6:
+     return PlayerDATABASE_entry.Lv0[7]
+ if WeeklyBoss("BossTask", 0) == 7:
+     return PlayerDATABASE_entry.Lv0[10]
+ if WeeklyBoss("BossTask", 0) == 8:
+     return PlayerDATABASE_entry.Lv0[12]
+ if WeeklyBoss("BossTask", 0) == 9:
+     return PlayerDATABASE_entry.Lv0[14]
+ if WeeklyBoss("BossTask", 0) == 24:
+     return PlayerDATABASE_entry.Lv0[8]
+ if WeeklyBoss("BossTask", 0) == 10:
      return PlayerHPmax()
- if (WeeklyBoss("BossTask", 0) == 11):
+ if WeeklyBoss("BossTask", 0) == 11:
      return PlayerMPmax()
- if (WeeklyBoss("BossTask", 0) == 12):
+ if WeeklyBoss("BossTask", 0) == 12:
      return PlayerAccTot()
- if (WeeklyBoss("BossTask", 0) == 13):
+ if WeeklyBoss("BossTask", 0) == 13:
      return TotalStats("Defence")
- if (WeeklyBoss("BossTask", 0) == 14):
+ if WeeklyBoss("BossTask", 0) == 14:
      return 100 * PlayerSpeedBonus()
- if (WeeklyBoss("BossTask", 0) == 15):
+ if WeeklyBoss("BossTask", 0) == 15:
      return MaxCapacity("bCraftOtherPlayer")
- if (WeeklyBoss("BossTask", 0) == 16):
+ if WeeklyBoss("BossTask", 0) == 16:
      return ArbitraryCode("TotalQuestsComplete")
- if (WeeklyBoss("BossTask", 0) == 17):
-     return ceil(getLOG(CustomLists.MapDetails[53 = TaskQTY][0][0] - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[53][0]))
- return if WeeklyBoss("BossTask", 0) == 18 then e = save.PlayerDATABASE
- e[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[0] else if WeeklyBoss("BossTask", 0) == 19 then i = CustomLists.MapDetails[1 = TaskQTY][0][0]
- ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[1][0])) else if WeeklyBoss("BossTask", 0) == 20 then i = CustomLists.MapDetails[116 = TaskQTY][0][0]
- ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[116][0])) else if WeeklyBoss("BossTask", 0) == 21 then i = CustomLists.MapDetails[205 = TaskQTY][0][0]
- ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[205][0])) else if WeeklyBoss("BossTask", 0) == 22 then ceil(getLOG(DamageDealed("Max"))) else if WeeklyBoss("BossTask", 0) == 23 then i = CustomLists.MapDetails[158 = TaskQTY][0][0]
- ceil(getLOG(i - save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].KillsLeft2Advance[158][0])) else 0
+ if WeeklyBoss("BossTask", 0) == 17:
+     i = CustomLists.MapDetails[53][0][0]
+     return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[53][0]))
+ if WeeklyBoss("BossTask", 0) == 18:
+     return PlayerDATABASE_entry.Lv0[0]
+ elif WeeklyBoss("BossTask", 0) == 19:
+     i = CustomLists.MapDetails[1][0][0]
+     return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[1][0]))
+ elif WeeklyBoss("BossTask", 0) == 20:
+     i = CustomLists.MapDetails[116][0][0]
+     return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[116][0]))
+ elif WeeklyBoss("BossTask", 0) == 21:
+     i = CustomLists.MapDetails[205][0][0]
+     return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[205][0]))
+ elif WeeklyBoss("BossTask", 0) == 22:
+     return ceil(getLOG(DamageDealed("Max")))
+ elif WeeklyBoss("BossTask", 0) == 23:
+     i = CustomLists.MapDetails[158][0][0]
+     return ceil(getLOG(i - PlayerDATABASE_entry.KillsLeft2Advance[158][0]))
+ else:
+     return 0
```
