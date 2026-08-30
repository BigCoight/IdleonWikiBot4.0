# Summoning

1.20b → 1.20c. *17 changed.*

### `AllMasterclassCostReduxPrefix`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.OptionsListAccount[480] < Thingies("LegendPTS_bonus", 23, 0)
-     then if save.BundlesReceived.bon_p == 1 then 0.05 else 0.2
-     else if save.BundlesReceived.bon_p == 1 then 0.25 else 1
+ if save.OptionsListAccount[480] < Thingies("LegendPTS_bonus", 23, 0):
+     return if save.BundlesReceived.bon_p == 1 then 0.05 else 0.2
+ elif save.BundlesReceived.bon_p == 1:
+     return 0.25
+ else:
+     return 1
```

### `GrimoireBoneQTYbase`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if Summoning("GrimoireBoneType", t, 0) >= 3 then pow(max(1, t - 3699), 0.9)
-     else if Summoning("GrimoireBoneType", t, 0) >= 2 then pow(max(1, t - 739), 0.9)
-     else if Summoning("GrimoireBoneType", t, 0) >= 1 then pow(max(1, t - 189), 0.9) else pow(max(1, t), 0.9)
+ if Summoning("GrimoireBoneType", t, 0) >= 3:
+     return pow(max(1, t - 3699), 0.9)
+ elif Summoning("GrimoireBoneType", t, 0) >= 2:
+     return pow(max(1, t - 739), 0.9)
+ elif Summoning("GrimoireBoneType", t, 0) >= 1:
+     return pow(max(1, t - 189), 0.9)
+ else:
+     return pow(max(1, t), 0.9)
```

### `GrimoireBoneType`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if floor(t) == 6000 or floor(t) == 12500 or floor(t) == 22000 or floor(t) == 350000 then 0 else if floor(t) == 400000 then 1 else if t >= 3700 then min(floor(t / 27) % 4, 3) else if t >= 740 then min(floor(t / 27) % 3, 2) else if t >= 190 then min(floor(t / 27) % 2, 1) else 0
+ if floor(t) in (6000, 12500, 22000, 350000):
+     return 0
+ elif floor(t) == 400000:
+     return 1
+ elif t >= 3700:
+     return min(floor(t / 27) % 4, 3)
+ elif t >= 740:
+     return min(floor(t / 27) % 3, 2)
+ elif t >= 190:
+     return min(floor(t / 27) % 2, 1)
+ else:
+     return 0
```

### `GrimoireUpgBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 9 or t == 11 or t == 26 or t == 36 or t == 39 or t == 17 or t == 32 or t == 45 then save.Grimoire[round(t)]
+ return if t in (9, 11, 26, 36, 39, 17, 32, 45) then save.Grimoire[round(t)]
      * CustomLists.GrimoireUpg[floor(t)][5]
      else save.Grimoire[round(t)]
      * CustomLists.GrimoireUpg[floor(t)][5]
      * (1 + Summoning("GrimoireUpgBonus", 36, 0) / 100)
```

### `HighestLvPlayer`

- **Retuned** `cache.DNSM.HiLvPl_qyxw  ->  temp`
- **Added** `cache.DNSM.HiLvPl_qyxw = temp`
- **Retuned** `r  ->  index`
- **Retuned** `_  ->  temp = cache.DNSM.HiLvPl_qyxw temp`
- **Retuned** `_  ->  temp`

### `RooBonuses`

- **Removed** `_ = [] i = _`
- **Removed** `_`

### `RooCatchFishQTY`

- **Added** Summoning("EventShopOwned", 52, 0), as a multiplier, 4 per unit
  <br>`* (1 + 4 * Summoning("EventShopOwned", 52, 0))`

### `RooCost`

- **Added** Summoning("EventShopOwned", 52, 0), as a reduction, 3 per unit
  <br>`* 1 / (1 + 3 * Summoning("EventShopOwned", 52, 0))`

### `RooRESETbon`

- **Retuned** `_  ->  temp`
- **Retuned** `i.RooDN3  ->  cache.DNSM.RooDN3`

### `RooShinyMulti`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t < 0 then (i = cache.DNSM
- "RooTotalShiny" in i and t != -99 or (cache.DNSM.RooDN2 = 1
+ if t < 0:
+     if not (cache.DNSM.RooTotalShiny is set
+         and t != -99):
+         cache.DNSM.RooDN2 = 1
          cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 0, 0)
          cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 1, 0)
          cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 2, 0)
          cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 3, 0)
          cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 4, 0)
          cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 5, 0)
- cache.DNSM.RooTotalShiny = cache.DNSM.RooDN2)
- cache.DNSM.RooTotalShiny) else (cache.DNSM.RooDN1 = 1
+         cache.DNSM.RooTotalShiny = cache.DNSM.RooDN2
+     return cache.DNSM.RooTotalShiny
+ else:
+     cache.DNSM.RooDN1 = 1
      if t == 0:
          cache.DNSM.RooDN1 = 30
      elif t == 1:
          cache.DNSM.RooDN1 = 50
      elif t == 2:
          cache.DNSM.RooDN1 = 100
      elif t == 3:
          cache.DNSM.RooDN1 = 150
      elif t == 4:
          cache.DNSM.RooDN1 = 250
      elif t == 5:
          cache.DNSM.RooDN1 = 500
- 1 + cache.DNSM.RooDN1 * log(max(1, save.OptionsListAccount[round(281 + t)])) / 100)
+     return 1 + cache.DNSM.RooDN1
+         * log(max(1, save.OptionsListAccount[round(281 + t)])) / 100
```

### `TomeBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if null == n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo then 0 else if t == 0 then 10
-     * pow(floor(n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84] / 100), 0.7)
+ if null == save.PixelHelperActor[4].ActorEvents_229._GenInfo:
+     return 0
+ elif t == 0:
+     return 10
+         * pow(floor(save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] / 100), 0.7)
          * (
              1
              + (
                  Summoning("GrimoireUpgBonus", 17, 0)
                  + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
              ) / 100
-     ) else if t == 1
-     then if save.OptionsListAccount[196] == 1 then 4
-     * pow(floor(max(0, n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84] - 4000) / 100), 0.7)
-     * (
-         1
-         + (
-             Summoning("GrimoireUpgBonus", 17, 0)
-             + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
-         ) / 100
-     ) else 0 else if t == 2
-     then if save.OptionsListAccount[197] == 1 then 2
-     * pow(floor(max(0, n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84] - 8000) / 100), 0.7)
-     * (
-         1
-         + (
-             Summoning("GrimoireUpgBonus", 17, 0)
-             + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
-         ) / 100
-     ) else 0 else if t == 3
-     then cache.DNSM.AlchBubbles.W8 else if t == 4
-     then cache.DNSM.AlchBubbles.A9 else if t == 5
-     then cache.DNSM.AlchBubbles.M9 else if t == 6
-     then if Summoning("EventShopOwned", 0, 0) == 1 then 4
-     * pow(floor(n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84] / 1000), 0.4)
+         )
+ elif t == 1:
+     return if save.OptionsListAccount[196] == 1 then 4
+         * pow(floor(max(0, save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] - 4000) / 100), 0.7)
          * (
              1
              + (
… 1 unchanged lines
                  + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
              ) / 100
          ) else 0
-     else if t == 7 and Summoning("EventShopOwned", 27, 0) == 1 then 3
-     * pow(floor(n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84] / 1000), 0.3)
+ elif t == 2:
+     return if save.OptionsListAccount[197] == 1 then 2
+         * pow(floor(max(0, save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] - 8000) / 100), 0.7)
          * (
              1
              + (
… 1 unchanged lines
                  + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
              ) / 100
          ) else 0
+ elif t == 3:
+     return cache.DNSM.AlchBubbles.W8
+ elif t == 4:
+     return cache.DNSM.AlchBubbles.A9
+ elif t == 5:
+     return cache.DNSM.AlchBubbles.M9
+ elif t == 6:
+     return if Summoning("EventShopOwned", 0, 0) == 1 then 4
+         * pow(floor(save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] / 1000), 0.4)
+         * (
+             1
+             + (
+                 Summoning("GrimoireUpgBonus", 17, 0)
+                 + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
+             ) / 100
+         ) else 0
+ elif t == 7
+     and Summoning("EventShopOwned", 27, 0) == 1:
+     return 3
+         * pow(floor(save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] / 1000), 0.3)
+         * (
+             1
+             + (
+                 Summoning("GrimoireUpgBonus", 17, 0)
+                 + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
+             ) / 100
+         )
+ else:
+     return 0
```

### `TomePCT`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if cache.DNSM.TomeQTY is set
-     then if Summoning("isTomeUnlocked", t, 0) == 0 then 0
-     else if CustomLists.Tome[floor(t)][2] == 0
-     then if cache.DNSM.TomeQTY[floor(t)] < 0 then 0
+ if cache.DNSM.TomeQTY is set:
+     if Summoning("isTomeUnlocked", t, 0) == 0:
+         return 0
+     elif CustomLists.Tome[floor(t)][2] == 0:
+         return if cache.DNSM.TomeQTY[floor(t)] < 0 then 0
              else pow(
                  1.7
                  * cache.DNSM.TomeQTY[floor(t)]
… 2 unchanged lines
                      + CustomLists.Tome[floor(t)][1]
                  ), 0.7
              )
-     else if CustomLists.Tome[floor(t)][2] == 1 then 2.4
+     elif CustomLists.Tome[floor(t)][2] == 1:
+         return 2.4
              * getLOG(cache.DNSM.TomeQTY[floor(t)])
              / (
                  2
                  * getLOG(cache.DNSM.TomeQTY[floor(t)])
                  + CustomLists.Tome[floor(t)][1]
              )
-     else if CustomLists.Tome[floor(t)][2] == 2
-     then min(
+     elif CustomLists.Tome[floor(t)][2] == 2:
+         return min(
              1,
              cache.DNSM.TomeQTY[floor(t)]
              / CustomLists.Tome[floor(t)][1]
          )
-     else if CustomLists.Tome[floor(t)][2] == 3
-     then if cache.DNSM.TomeQTY[floor(t)] > 5
+     elif CustomLists.Tome[floor(t)][2] == 3:
+         return if cache.DNSM.TomeQTY[floor(t)] > 5
              * CustomLists.Tome[floor(t)][1] then 0
              else pow(
                  1.2
… 8 unchanged lines
                      - cache.DNSM.TomeQTY[floor(t)]
                  ), 5
              )
-     else if CustomLists.Tome[floor(t)][2] == 4
-     then pow(
+     elif CustomLists.Tome[floor(t)][2] == 4:
+         return pow(
              2
              * min(
                  CustomLists.Tome[floor(t)][1],
… 6 unchanged lines
                  )
                  + CustomLists.Tome[floor(t)][1]
              ), 0.7
-     ) else 0 else 0
+         )
+     else:
+         return 0
+ else:
+     return 0
```

### `UnitCost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[146] == 9 then if i == 1
+ if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 9:
+     return if i == 1
          then ceil(
              floor(save.OptionsListAccount[319] / 8)
              + min(
… 5 unchanged lines
              floor(save.OptionsListAccount[319] / 8)
              + CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1)
          )
-     else if n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[146] == 10
-     or n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[146] == 11 then if i == 1
+ elif save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 10
+     or save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 11:
+     return if i == 1
          then ceil(
-         (1 + floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 120) / 2)
+             (1 + floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 120) / 2)
              * (
-             ceil(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 15)
-             + 5 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 60)
+                 ceil(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 15)
+                 + 5 * floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 60)
                  + CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1)
              )
          ) else if i == 3
          then ceil(
-         (1 + floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 120) / 2)
+             (1 + floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 120) / 2)
              * (
                  3
-             + ceil(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 15)
-             + 5 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 60) + 35 * randomFloatBetween(0.5, 2)
+                 + ceil(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 15)
+                 + 5 * floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 60) + 35 * randomFloatBetween(0.5, 2)
              )
          )
          else ceil(
-         (1 + floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 120) / 2)
+             (1 + floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 120) / 2)
              * (
-             ceil(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 15)
-             + 5 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 60)
+                 ceil(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 15)
+                 + 5 * floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 60)
                  + CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 2)
              )
-     ) else if i == 1
-     then ceil(min(CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1), CustomLists.SummonUnits[floor(t)][6] - 1))
-     else ceil(CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1))
+         )
+ elif i == 1:
+     return ceil(min(CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1), CustomLists.SummonUnits[floor(t)][6] - 1))
+ else:
+     return ceil(CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1))
```

### `VaultKillzTotal`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ i = cache.DNSM
  if cache.DNSM.VaultKillzTOT is not set:
-     _ = []
-     cache.DNSM = _
-     cache.DNSM.VaultKillzTOT = _
+     temp = []
+     i = cache.DNSM
+     cache.DNSM.VaultKillzTOT = temp
      for r in range(4):
          cache.DNSM.VaultKillzDN3 = if r == 0 then 14 else if r == 1 then 24 else if r == 2 then 13 else 8
          cache.DNSM.VaultKillzDN4 = 0
-         _ = CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0] - save.KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
-         cache.DNSM.VaultKillzDN4 = _
+         i = cache.DNSM
+         temp = CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0] - save.KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
+         i.VaultKillzDN4 = temp
          r = len(s = keys(save.PlayerDATABASE))
          u = 0
-         for (u < r):
-             _ = s[u++]
-             if save.UserInfo[0] != _:
-                 cache.DNSM.VaultKillzDN4 += (
+         while u < r:
+             temp = s[u++]
+             if save.UserInfo[0] != temp:
+                 o = cache.DNSM
+                 o.VaultKillzDN4 = cache.DNSM.VaultKillzDN4 + (
                      CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0]
-                     - save.PlayerDATABASE[str(_)].KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
+                     - save.PlayerDATABASE[str(temp)].KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
                  )
          cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
      for r in range(4):
… 4 unchanged lines
      cache.DNSM.VaultKillzDN4 = 0
      for r in range(4):
          cache.DNSM.VaultKillzDN3 = r
-         for _ in range(len(save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)])):
-             if save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)][_] == 1:
-                 cache.DNSM.VaultKillzDN4 += 1
+         for index in range(len(save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)])):
+             if save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)][index] == 1:
+                 i = cache.DNSM
+                 i.VaultKillzDN4 = cache.DNSM.VaultKillzDN4 + 1
      cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
      cache.DNSM.VaultKillzDN4 = 0
      for r in range(4):
          cache.DNSM.VaultKillzDN3 = r
-         for _ in range(len(save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)])):
-             cache.DNSM.VaultKillzDN4 = round(
+         for index2 in range(len(save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)])):
+             i = cache.DNSM
+             i.VaultKillzDN4 = round(
                  cache.DNSM.VaultKillzDN4
                  + min(
                      100,
-                     save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)][_]
+                     save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)][index2]
                  )
              )
      cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
-     _ = CustomLists.MapDetails[101 = VaultKillzTotal][0][0] - save.KillsLeft2Advance[101][0]
-     cache.DNSM.VaultKillzDN4 = _
-     r = len(s = keys(save.PlayerDATABASE))
+     i = cache.DNSM
+     temp = CustomLists.MapDetails[101 = VaultKillzTotal][0][0] - save.KillsLeft2Advance[101][0]
+     i.VaultKillzDN4 = temp
+     i = save.PlayerDATABASE
+     r = len(s = keys(i))
      u = 0
-     for (u < r):
-         _ = s[u++]
-         if save.UserInfo[0] != _:
-             cache.DNSM.VaultKillzDN4 += (
+     while u < r:
+         temp = s[u++]
+         if save.UserInfo[0] != temp:
+             i = cache.DNSM
+             i.VaultKillzDN4 = cache.DNSM.VaultKillzDN4 + (
                  CustomLists.MapDetails[101 = VaultKillzTotal][0][0]
-                 - save.PlayerDATABASE[str(_)].KillsLeft2Advance[101][0]
+                 - save.PlayerDATABASE[str(temp)].KillsLeft2Advance[101][0]
              )
      cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
      cache.DNSM.VaultKillzTOT.push(floor(getLOG(cache.DNSM.VaultKillzDN4)))
… 1 unchanged lines
```

### `VaultUpgBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "Tutorial" not in getCurrentSceneName() then if t == 32 or t == 1 or t == 6 or t == 7 or t == 8 or t == 9 or t == 13 or t == 999 or t == 999 or t == 33 or t == 36 or t == 40 or t == 42 or t == 43 or t == 44 or t == 49 or t == 51 or t == 52 or t == 53 or t == 57 or t == 61 or t == 89 or t == 64 or t == 70 or t == 73 or t == 74 or t == 76 or t == 79 or t == 85 or t == 86 or t == 88
-     then save.UpgVault[round(t)]
-     * CustomLists.UpgradeVault[floor(t)][5] else if t == 0
-     then (
+ if "Tutorial" not in getCurrentSceneName():
+     if t in (32, 1, 6, 7, 8, 9, 13, 999, 999, 33, 36, 40, 42, 43, 44, 49, 51, 52, 53, 57, 61, 89, 64, 70, 73, 74, 76, 79, 85, 86, 88):
+         return save.UpgVault[round(t)]
+             * CustomLists.UpgradeVault[floor(t)][5]
+     elif t == 0:
+         return (
              save.UpgVault[round(t)] * CustomLists.UpgradeVault[floor(t)][5]
              + max(0, save.UpgVault[round(t)] - 25)
              + max(0, save.UpgVault[round(t)] - 50)
              + max(0, save.UpgVault[round(t)] - 100)
          )
-     * (1 + Summoning("VaultUpgBonus", 32, 0) / 100) else if t == 60
-     then (
+             * (1 + Summoning("VaultUpgBonus", 32, 0) / 100)
+     elif t == 60:
+         return (
              save.UpgVault[60] * CustomLists.UpgradeVault[60 = VaultUpgBonus][5]
              + max(0, save.UpgVault[60] - 25)
              + max(0, save.UpgVault[60] - 50)
… 4 unchanged lines
              + 10 * max(0, save.UpgVault[60] - 450)
          )
              * (1 + floor(save.UpgVault[60] / 25) / 5)
-     * (1 + Summoning("VaultUpgBonus", 61, 0) / 100) else if t < 32
-     then save.UpgVault[round(t)]
+             * (1 + Summoning("VaultUpgBonus", 61, 0) / 100)
+     elif t < 32:
+         return save.UpgVault[round(t)]
              * CustomLists.UpgradeVault[floor(t)][5]
-     * (1 + Summoning("VaultUpgBonus", 32, 0) / 100) else if t < 61
-     then save.UpgVault[round(t)]
+             * (1 + Summoning("VaultUpgBonus", 32, 0) / 100)
+     elif t < 61:
+         return save.UpgVault[round(t)]
              * CustomLists.UpgradeVault[floor(t)][5]
-     * (1 + Summoning("VaultUpgBonus", 61, 0) / 100) else if t < 89
-     then save.UpgVault[round(t)]
+             * (1 + Summoning("VaultUpgBonus", 61, 0) / 100)
+     elif t < 89:
+         return save.UpgVault[round(t)]
              * CustomLists.UpgradeVault[floor(t)][5]
-     * (1 + Summoning("VaultUpgBonus", 89, 0) / 100) else 0 else 0
+             * (1 + Summoning("VaultUpgBonus", 89, 0) / 100)
+     else:
+         return 0
+ else:
+     return 0
```

### `VaultUpgMaxLV`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if str(t) in CustomLists.Research[26 = VaultUpgMaxLV]
-     then if CustomLists.Research[29 = VaultUpgMaxLV][CustomLists.Research[26 = VaultUpgMaxLV].indexOf(str(t))] == 1
+ if str(t) in CustomLists.Research[26]:
+     return if CustomLists.Research[29][CustomLists.Research[26].indexOf(str(t))] == 1
          then round(
              CustomLists.UpgradeVault[floor(t)][4]
              + max(0, min(10, 10 * save.BundlesReceived.bon_u))
-         + (1 + (ResearchStuff("Grid_Bonus", 169, 1) + Summoning("EventShopOwned", 40, 0))) * save.Research[12][CustomLists.Research[26 = VaultUpgMaxLV].indexOf(str(t))]
+             + (1 + (ResearchStuff("Grid_Bonus", 169, 1) + Summoning("EventShopOwned", 40, 0))) * save.Research[12][CustomLists.Research[26].indexOf(str(t))]
          )
          else round(
              CustomLists.UpgradeVault[floor(t)][4]
              + max(0, min(10, 10 * save.BundlesReceived.bon_u))
-         + save.Research[12][CustomLists.Research[26 = VaultUpgMaxLV].indexOf(str(t))]
+             + save.Research[12][CustomLists.Research[26].indexOf(str(t))]
          )
-     else if CustomLists.UpgradeVault[floor(t)][4] >= 2
-     then round(
+ elif CustomLists.UpgradeVault[floor(t)][4] >= 2:
+     return round(
          CustomLists.UpgradeVault[floor(t)][4]
          + max(0, min(10, 10 * save.BundlesReceived.bon_u))
      )
-     else CustomLists.UpgradeVault[floor(t)][4]
+ else:
+     return CustomLists.UpgradeVault[floor(t)][4]
```

### `WinBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if ("Tutorial" in getCurrentSceneName()):
+ if "Tutorial" in getCurrentSceneName():
      return 0
  if t != -1:
      e = cache.DNSM.SummWinBonus is not set
  else:
      e = true
  if e:
-     _ = []
-     i = _
-     cache.DNSM.SummWinBonus = _
+     cache.DNSM.SummWinBonus = []
      e = 0
-     for (e < 32):
-         e++
+     while e < 32:
+         e += 1
          cache.DNSM.SummWinBonus.push(0)
      for r in range(len(save.Summon[1])):
          if not str(save.Summon[1][r]).startswith("rift"):
-             cache.DNSM.SWinBonDN = CustomLists.SummonEnemies[0 = WinBonus].indexOf(save.Summon[1][r])
+             cache.DNSM.SWinBonDN = CustomLists.SummonEnemies[0].indexOf(save.Summon[1][r])
              cache.DNSM.SWinBonDN2 = round(
-                 CustomLists.SummonEnemies[5 = WinBonus][floor(cache.DNSM.SWinBonDN)] - 1
+                 CustomLists.SummonEnemies[5][floor(cache.DNSM.SWinBonDN)] - 1
              )
-             cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[7 = WinBonus][floor(cache.DNSM.SWinBonDN)]
+             cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[7][floor(cache.DNSM.SWinBonDN)]
      for r in range(floor(save.OptionsListAccount[319])):
-         cache.DNSM.SWinBonDN2 = round(CustomLists.SummonEnemies[9 = WinBonus][r - 40 * floor(r / 40)] - 1)
-         cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[10 = WinBonus][r - 40 * floor(r / 40)]
- return if t == -1 then 0 else if t == 20 or t == 22 or t == 24 or t == 31 then cache.DNSM.SummWinBonus[floor(t)] else if t == 19 then 3.5
+         cache.DNSM.SWinBonDN2 = round(CustomLists.SummonEnemies[9][r - 40 * floor(r / 40)] - 1)
+         cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[10][r - 40 * floor(r / 40)]
+ if t == -1:
+     return 0
+ elif t in (20, 22, 24, 31):
+     return cache.DNSM.SummWinBonus[floor(t)]
+ elif t == 19:
+     return 3.5
          * cache.DNSM.SummWinBonus[floor(t)]
          * (1 + Ninja("PristineBon", 8, 0) / 100)
          * (1 + 10 * save.GemItemsPurchased[11] / 100)
… 5 unchanged lines
                  + AchieveStatus(379 = Spectre Stars)
                  + AchieveStatus(373 = Regalis My Beloved)
                  + GetSetBonus("GODSHARD_SET", "Bonus", 0, 0)
+                 + 50 * Thingies("Have_ban_i", 0, 0)
              ) / 100
-     ) else if t >= 20 and t <= 33
-     then cache.DNSM.SummWinBonus[floor(t)]
+         )
+ elif t >= 20
+     and t <= 33:
+     return cache.DNSM.SummWinBonus[floor(t)]
          * (1 + Ninja("PristineBon", 8, 0) / 100)
          * (1 + 10 * save.GemItemsPurchased[11] / 100)
          * (
… 6 unchanged lines
                  + Summoning("WinBonus", 31, 0)
                  + Thingies("EmperorBon", 8, 0)
                  + GetSetBonus("GODSHARD_SET", "Bonus", 0, 0)
+                 + 50 * Thingies("Have_ban_i", 0, 0)
              ) / 100
-     ) else 3.5
+         )
+ else:
+     return 3.5
          * cache.DNSM.SummWinBonus[floor(t)]
          * (1 + Ninja("PristineBon", 8, 0) / 100)
          * (1 + 10 * save.GemItemsPurchased[11] / 100)
… 7 unchanged lines
                  + Summoning("WinBonus", 31, 0)
                  + Thingies("EmperorBon", 8, 0)
                  + GetSetBonus("GODSHARD_SET", "Bonus", 0, 0)
+                 + 50 * Thingies("Have_ban_i", 0, 0)
              ) / 100
          )
```
