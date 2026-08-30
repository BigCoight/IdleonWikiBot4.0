# Divinity

1.20b → 1.20c. *4 changed.*

### `BlesssBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "Tutorial" in getCurrentSceneName() then 0 else if t == 2 then (s = max(1, SkillStats("AllEfficiencies") + pow((cache.DNSM.AlchBubbles.MinEff + cache.DNSM.AlchBubbles.ChopEff) / 100, 2) + pow((TotalStats("STR") + (TotalStats("AGI") + TotalStats("WIS"))) / 3, 0.5) / 7)
- cache.DNSM.BlessyBunDN = s
- save.Divinity[floor(28 + t)] * CustomLists.GodsInfo[floor(t)][14] * min(1.8, max(0.1, 4 * pow((cache.DNSM.BlessyBunDN + 10000) / max(10 * cache.DNSM.BlessyBunDN + 10, 1) * 0.01, 2)))) else save.Divinity[floor(28 + t)] * CustomLists.GodsInfo[floor(t)][14] * (1 + 0.05 * Ninja("EmporiumBonus", 33, 0) * max(0, save.Divinity[25] - 10))
+ if "Tutorial" in getCurrentSceneName():
+     return 0
+ elif t == 2:
+     cache.DNSM.BlessyBunDN = max(
+         1, SkillStats("AllEfficiencies")
+         + pow(
+             (
+                 cache.DNSM.AlchBubbles.MinEff
+                 + cache.DNSM.AlchBubbles.ChopEff
+             ) / 100, 2
+         )
+         + pow(
+             (
+                 TotalStats("STR")
+                 + TotalStats("AGI")
+                 + TotalStats("WIS")
+             ) / 3, 0.5
+         ) / 7
+     )
+     return save.Divinity[floor(28 + t)]
+         * CustomLists.GodsInfo[floor(t)][14]
+         * min(
+             1.8,
+             max(
+                 0.1, 4
+                 * pow(
+                     (cache.DNSM.BlessyBunDN + 10000)
+                     / max(10 * cache.DNSM.BlessyBunDN + 10, 1) * 0.01, 2
+                 )
+             )
+         )
+ else:
+     return save.Divinity[floor(28 + t)]
+         * CustomLists.GodsInfo[floor(t)][14]
+         * (
+             1 + 0.05
+             * Ninja("EmporiumBonus", 33, 0)
+             * max(0, save.Divinity[25] - 10)
+         )
```

### `Bonus_MAJOR`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if ("Tutorial" in getCurrentSceneName()):
+ if "Tutorial" in getCurrentSceneName():
      return 0
- if (Companions(0 = King Doot) == 1
+ if Companions(0 = King Doot) == 1
      or Holes("PocketDivOwned", i, 0) == 1
      or Divinity("W7divChosen", 0, 0) == round(i)
      or ResearchStuff("Grid_Bonus", 173, 0) >= 1
      and i == 2
      or save.GemItemsPurchased[9] == 1
-     and i == 0):
+     and i == 0:
      return 1
- if (i == 6):
-     return if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[87] == 1 then 1 else 0
- if (i == 8):
-     return if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[210] == 1 then 1 else 0
- if (save.Divinity[floor(t + 12)] == -1):
+ if i == 6:
+     return if save.PixelHelperActor[23].ActorEvents_577._GenINFO[87] == 1 then 1 else 0
+ if i == 8:
+     return if save.PixelHelperActor[23].ActorEvents_577._GenINFO[210] == 1 then 1 else 0
+ if save.Divinity[floor(t + 12)] == -1:
      return 0
- if (CustomLists.GodsInfo[floor(save.Divinity[floor(t + 12)])][13] == i):
+ if CustomLists.GodsInfo[floor(save.Divinity[floor(t + 12)])][13] == i:
      return 1
- r = str(save.GetPlayersUsernames[floor(t)])
- if save.PlayerDATABASE[r].SkillLevels[505] > 0:
-     r = str(save.GetPlayersUsernames[floor(t)])
-     s = CustomLists.GodsInfo[floor(s - 10 * floor(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505] / 10))][13] == i
+ if save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505] > 0:
+     temp = CustomLists.GodsInfo
+     s = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505]
+     s = temp[floor(s - 10 * floor(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505] / 10))][13] == i
  else:
      s = false
- return if s then (s = save.Divinity[25]
- r = str(save.GetPlayersUsernames[floor(t)])
- r = str(save.GetPlayersUsernames[floor(t)])
- if s > save.PlayerDATABASE[r].SkillLevels[505] - 10 * floor(save.PlayerDATABASE[r].SkillLevels[505] / 10):
-     1
+ if s:
+     s = save.Divinity[25]
+     temp = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505]
+     return if s > temp - 10
+         * floor(
+             save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505] / 10
+         ) then 1 else 0
  else:
-     0) else 0
+     return 0
```

### `Bonus_Minor`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if ("Tutorial" in getCurrentSceneName()):
+ if "Tutorial" in getCurrentSceneName():
      return 0
  s = []
- e = s
+ e = cache.DNSM
  cache.DNSM.BminorDivQdl = s
  for s in range(10):
      cache.DNSM.BminorDivQdl.push(CustomLists.GodsInfo[s][13])
- if (t == -1):
+ if cache.DNSM == -1:
      cache.DNSM.BminorDivQ = 0
-     for s in range(12): # walks save.Divinity[12..23]
+     for index in range(12): # walks save.Divinity[12..23]
          if Companions(0 = King Doot) != 1
              and Holes("PocketDivOwned", i, 0) != 1
              and save.OptionsListAccount[425] != round(i + 1)
              or i != 3
              and i != 5:
-             if save.Divinity[s + 12] != -1
-                 and CustomLists.GodsInfo[floor(save.Divinity[s + 12])][13] == i:
+             if save.Divinity[index + 12] != -1
+                 and CustomLists.GodsInfo[floor(save.Divinity[index + 12])][13] == i:
                  cache.DNSM.BminorDivQ += Divinity(
-                     "DivMinorBonus", s,
-                     save.Divinity[s + 12]
+                     "DivMinorBonus", index,
+                     save.Divinity[index + 12]
                  )
-         elif s < len(save.GetPlayersUsernames):
-             cache.DNSM.BminorDivQ += Divinity(
-                 "DivMinorBonus", s,
+         elif index < len(save.GetPlayersUsernames):
+             e = cache.DNSM
+             e.BminorDivQ = cache.DNSM.BminorDivQ + Divinity(
+                 "DivMinorBonus", index,
                  cache.DNSM.BminorDivQdl.indexOf(i)
              )
      return cache.DNSM.BminorDivQ
- return if Companions(0 = King Doot) == 1 or Holes("PocketDivOwned", i, 0) == 1 or ResearchStuff("Grid_Bonus", 173, 0) >= 1 and i == 2 or save.GemItemsPurchased[9] == 1 and i == 0 then Divinity("DivMinorBonus", t, cache.DNSM.BminorDivQdl.indexOf(i)) else if save.Divinity[floor(t + 12)] == -1 then 0 else if CustomLists.GodsInfo[floor(save.Divinity[floor(t + 12)])][13] == i then Divinity("DivMinorBonus", t, save.Divinity[floor(t + 12)]) else (e = save.PlayerDATABASE
- r = str(save.GetPlayersUsernames[floor(t)])
+ if Companions(0 = King Doot) == 1
+     or Holes("PocketDivOwned", i, 0) == 1
+     or ResearchStuff("Grid_Bonus", 173, 0) >= 1
+     and i == 2
+     or save.GemItemsPurchased[9] == 1
+     and i == 0:
+     return Divinity(
+         "DivMinorBonus",
+         cache.DNSM,
+         cache.DNSM.BminorDivQdl.indexOf(i)
+     )
+ elif save.Divinity[floor(cache.DNSM + 12)] == -1:
+     return 0
+ elif CustomLists.GodsInfo[floor(save.Divinity[floor(cache.DNSM + 12)])][13] == i:
+     return Divinity(
+         "DivMinorBonus",
+         cache.DNSM,
+         save.Divinity[floor(cache.DNSM + 12)]
+     )
+ else:
+     e = save.PlayerDATABASE
+     r = str(save.GetPlayersUsernames[floor(cache.DNSM)])
      if e[r].SkillLevels[505] > 0:
-     r = str(save.GetPlayersUsernames[floor(t)])
-     s = CustomLists.GodsInfo[floor(s - 10 * floor(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[505] / 10))][13] == i
+         e = save.PlayerDATABASE
+         s = e[str(save.GetPlayersUsernames[floor(cache.DNSM)])].SkillLevels[505]
+         e = save.PlayerDATABASE
+         s = CustomLists.GodsInfo[floor(s - 10 * floor(e[str(save.GetPlayersUsernames[floor(cache.DNSM)])].SkillLevels[505] / 10))][13] == i
      else:
          s = false
- if s and (s = save.Divinity[25]
- r = str(save.GetPlayersUsernames[floor(t)])
- r = str(save.GetPlayersUsernames[floor(t)])
- s > save.PlayerDATABASE[r].SkillLevels[505] - 10 * floor(save.PlayerDATABASE[r].SkillLevels[505] / 10)):
-     r = str(save.GetPlayersUsernames[floor(t)])
-     r = str(save.GetPlayersUsernames[floor(t)])
-     Divinity(
-         "DivMinorBonus", t,
-         save.PlayerDATABASE[r].SkillLevels[505] - 10
-         * floor(save.PlayerDATABASE[r].SkillLevels[505] / 10)
+     if s
+         and (s = save.Divinity[25], e = save.PlayerDATABASE, r = str(save.GetPlayersUsernames[floor(cache.DNSM)]), CustomLists.GodsInfo = e[r].SkillLevels[505], e = save.PlayerDATABASE, r = str(save.GetPlayersUsernames[floor(cache.DNSM)]), s > CustomLists.GodsInfo - 10 * floor(e[r].SkillLevels[505] / 10)):
+         e = save.PlayerDATABASE
+         s = e[str(save.GetPlayersUsernames[floor(cache.DNSM)])].SkillLevels[505]
+         e = save.PlayerDATABASE
+         return Divinity(
+             "DivMinorBonus",
+             cache.DNSM, s - 10
+             * floor(
+                 e[str(save.GetPlayersUsernames[floor(cache.DNSM)])].SkillLevels[505] / 10
+             )
          )
      else:
-     0)
+         return 0
```

### `DivPerHr`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t < len(save.GetPlayersUsernames)):
-     if ("Divinity" == save.AFKtarget
+ if t < len(save.GetPlayersUsernames):
+     if "Divinity" == save.AFKtarget
          and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == t
-         or save.Divinity[floor(t)] == 5):
+         or save.Divinity[floor(t)] == 5:
          s = true
      else:
          s = "Divinity" == save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
-     return if s or "Laboratory" == save.AFKtarget and Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 5) == 1 then 1 else (e = save.PlayerDATABASE
-     if "Laboratory" != e[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
+     if s
+         or "Laboratory" == save.AFKtarget
+         and Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 5) == 1:
+         return 1
+     else:
+         return if "Laboratory" != save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
              and save.Holes[11][29] != 1
              and save.Holes[11][30] != 1
              or save.Holes[11][29] != 4
              and save.Holes[11][30] != 4
              and Companions(0 = King Doot) != 1
-         and save.Divinity[round(t + 12)] != 4:
-         0
-     else:
-         1)
+             and save.Divinity[round(t + 12)] != 4 then 0 else 1
  return 0
```
