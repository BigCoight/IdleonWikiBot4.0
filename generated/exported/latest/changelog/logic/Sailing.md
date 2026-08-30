# Sailing

1.20b → 1.20c. *6 changed.*

### `ArtifactBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (i == 1):
-     return if save.Sailing[3][floor(t)] == 2
-         then CustomLists.ArtifactInfo[floor(t)][6]
-         else if save.Sailing[3][floor(t)] == 3
-         then CustomLists.ArtifactInfo[floor(t)][8]
-         else if save.Sailing[3][floor(t)] == 4
-         then CustomLists.ArtifactInfo[floor(t)][10]
-         else if save.Sailing[3][floor(t)] == 5
-         then CustomLists.ArtifactInfo[floor(t)][12]
-         else if save.Sailing[3][floor(t)] == 6
-         then CustomLists.ArtifactInfo[floor(t)][14] else 0
- if (t == -1):
+ if i == 1:
+     if save.Sailing[3][floor(t)] == 2:
+         return CustomLists.ArtifactInfo[floor(t)][6]
+     elif save.Sailing[3][floor(t)] == 3:
+         return CustomLists.ArtifactInfo[floor(t)][8]
+     elif save.Sailing[3][floor(t)] == 4:
+         return CustomLists.ArtifactInfo[floor(t)][10]
+     elif save.Sailing[3][floor(t)] == 5:
+         return CustomLists.ArtifactInfo[floor(t)][12]
+     elif save.Sailing[3][floor(t)] == 6:
+         return CustomLists.ArtifactInfo[floor(t)][14]
+     else:
+         return 0
+ if t == -1:
      r = []
-     s = r
+     s = cache.DNSM
      cache.DNSM.SailzArtiBonusL = r
      i = 0
      cache.DNSM.SailzArtiBonusDN = 0
-     for (i < len(CustomLists.ArtifactInfo)):
-         i++
+     while i < len(CustomLists.ArtifactInfo):
+         i += 1
          cache.DNSM.SailzArtiBonusL.push(0)
-     for _ in range(len(CustomLists.ArtifactInfo)):
-         if save.Sailing[3][_] == 0:
-             cache.DNSM.SailzArtiBonusL[_] = 0
+     for index in range(len(CustomLists.ArtifactInfo)):
+         if save.Sailing[3][index] == 0:
+             cache.DNSM.SailzArtiBonusL[index] = 0
          else:
-             cache.DNSM.SailzArtiBonusL[_] = CustomLists.ArtifactInfo[_][3]
-         if _ == 2
-             or _ == 10
-             or _ == 18
-             or _ == 20
-             or _ == 999:
-             cache.DNSM.SailzArtiBonusL[_] *= (1 + MainframeBonus(15) / 100)
+             cache.DNSM.SailzArtiBonusL[index] = CustomLists.ArtifactInfo[index][3]
+         if index in (2, 10, 18, 20, 999):
+             cache.DNSM.SailzArtiBonusL[index] *= (1 + MainframeBonus(15) / 100)
                  * Sailing("SlabboBonus_AllMulti", 0, 0)
                  * floor(max(0, len(save.Cards[1]) - 500) / 10)
-         elif (_ == 1):
-             cache.DNSM.SailzArtiBonusL[_] *= cache.DNSM.CalcTalentMAP[620]
-         elif (_ == 11):
-             cache.DNSM.SailzArtiBonusL[_] *= min(cache.DNSM.CalcTalentMAP[620], 200 + 200 * (save.Sailing[3][11] - 1))
-         elif (_ == 3):
-             cache.DNSM.SailzArtiBonusL[_] *= save.Lv0[13]
-         elif (_ == 23):
-             cache.DNSM.SailzArtiBonusL[_] *= save.Lv0[15]
-         elif (_ == 5):
-             cache.DNSM.SailzArtiBonusL[_] *= save.Lv0[13]
-         elif (_ == 25):
-             cache.DNSM.SailzArtiBonusL[_] *= floor(TotalStats(str(CustomMaps.ClassStatTypes[str(ReturnClasses(save.CharacterClass)[0])][0])) / 100)
-         elif (_ == 8):
+         elif index == 1:
+             cache.DNSM.SailzArtiBonusL[index] *= cache.DNSM.CalcTalentMAP[620]
+         elif index == 11:
+             cache.DNSM.SailzArtiBonusL[index] *= min(cache.DNSM.CalcTalentMAP[620], 200 + 200 * (save.Sailing[3][11] - 1))
+         elif index == 3:
+             cache.DNSM.SailzArtiBonusL[index] *= save.Lv0[13]
+         elif index == 23:
+             cache.DNSM.SailzArtiBonusL[index] *= save.Lv0[15]
+         elif index == 5:
+             cache.DNSM.SailzArtiBonusL[index] *= save.Lv0[13]
+         elif index == 25:
+             r = cache.DNSM.SailzArtiBonusL
+             o = cache.DNSM.SailzArtiBonusL[index]
+             s = CustomMaps.ClassStatTypes
+             r[index] = o
+                 * floor(
+                     TotalStats(str(s[str(ReturnClasses(save.CharacterClass)[0])][0])) / 100
+                 )
+         elif index == 8:
              cache.DNSM.SailzArtiBonusDN = 0
-             for r in range(len(save.GetPlayersUsernames)):
-                 cache.DNSM.SailzArtiBonusDN += WorkbenchStuff("PlayerBuildSpd", r, 0)
-             cache.DNSM.SailzArtiBonusL[_] *= getLOG(cache.DNSM.SailzArtiBonusDN)
-         elif _ == 13:
-             cache.DNSM.SailzArtiBonusL[_] *= getLOG(save.Meals[2][0])
-         elif _ == 27:
-             cache.DNSM.SailzArtiBonusL[_] *= getLOG(save.Sailing[1][0])
-         elif _ == 29:
-             cache.DNSM.SailzArtiBonusL[_] *= getLOG(save.Divinity[39])
-         if "The_artifact's_main_bonus_is_doubled!" == CustomLists.ArtifactInfo[_][5]
-             and save.Sailing[3][_] == 2:
-             cache.DNSM.SailzArtiBonusL[_] = 2 * cache.DNSM.SailzArtiBonusL[_]
-         elif "The_artifact's_main_bonus_is_tripled!" == CustomLists.ArtifactInfo[_][7]
-             and save.Sailing[3][_] == 3:
-             cache.DNSM.SailzArtiBonusL[_] = 3 * cache.DNSM.SailzArtiBonusL[_]
-         elif "The_artifact's_main_bonus_is_quadrupled!" == CustomLists.ArtifactInfo[_][9]
-             and save.Sailing[3][_] == 4:
-             cache.DNSM.SailzArtiBonusL[_] = 4 * cache.DNSM.SailzArtiBonusL[_]
-         elif "The_artifact's_main_bonus_is_quintupled!" == CustomLists.ArtifactInfo[_][11]
-             and save.Sailing[3][_] == 5:
-             cache.DNSM.SailzArtiBonusL[_] = 5 * cache.DNSM.SailzArtiBonusL[_]
-         elif "The_artifact's_main_bonus_is_sixtupled!" == CustomLists.ArtifactInfo[_][13]
-             and save.Sailing[3][_] == 6:
-             cache.DNSM.SailzArtiBonusL[_] = 6 * cache.DNSM.SailzArtiBonusL[_]
+             for index2 in range(len(save.GetPlayersUsernames)):
+                 s = cache.DNSM
+                 s.SailzArtiBonusDN = cache.DNSM.SailzArtiBonusDN + WorkbenchStuff(
+                     "PlayerBuildSpd", index2, 0
+                 )
+             cache.DNSM.SailzArtiBonusL[index] *= getLOG(cache.DNSM.SailzArtiBonusDN)
+         elif index == 13:
+             cache.DNSM.SailzArtiBonusL[index] *= getLOG(save.Meals[2][0])
+         elif index == 27:
+             cache.DNSM.SailzArtiBonusL[index] *= getLOG(save.Sailing[1][0])
+         elif index == 29:
+             cache.DNSM.SailzArtiBonusL[index] *= getLOG(save.Divinity[39])
+         if "The_artifact's_main_bonus_is_doubled!" == CustomLists.ArtifactInfo[index][5]
+             and save.Sailing[3][index] == 2:
+             cache.DNSM.SailzArtiBonusL[index] = 2 * cache.DNSM.SailzArtiBonusL[index]
+         elif "The_artifact's_main_bonus_is_tripled!" == CustomLists.ArtifactInfo[index][7]
+             and save.Sailing[3][index] == 3:
+             cache.DNSM.SailzArtiBonusL[index] = 3 * cache.DNSM.SailzArtiBonusL[index]
+         elif "The_artifact's_main_bonus_is_quadrupled!" == CustomLists.ArtifactInfo[index][9]
+             and save.Sailing[3][index] == 4:
+             cache.DNSM.SailzArtiBonusL[index] = 4 * cache.DNSM.SailzArtiBonusL[index]
+         elif "The_artifact's_main_bonus_is_quintupled!" == CustomLists.ArtifactInfo[index][11]
+             and save.Sailing[3][index] == 5:
+             cache.DNSM.SailzArtiBonusL[index] = 5 * cache.DNSM.SailzArtiBonusL[index]
+         elif "The_artifact's_main_bonus_is_sixtupled!" == CustomLists.ArtifactInfo[index][13]
+             and save.Sailing[3][index] == 6:
+             cache.DNSM.SailzArtiBonusL[index] = 6 * cache.DNSM.SailzArtiBonusL[index]
  if t == 25
      and save.Sailing[3][25] != 0:
      cache.DNSM.SailzArtiBonusL[25] = CustomLists.ArtifactInfo[25 = ArtifactBonus][3]
-     cache.DNSM.SailzArtiBonusL[25] *= floor(TotalStats(str(CustomMaps.ClassStatTypes[str(ReturnClasses(save.CharacterClass)[0])][0])) / 100)
+     r = cache.DNSM.SailzArtiBonusL
+     o = cache.DNSM.SailzArtiBonusL[25]
+     s = CustomMaps.ClassStatTypes
+     r[25] = o
+         * floor(
+             TotalStats(str(s[str(ReturnClasses(save.CharacterClass)[0])][0])) / 100
+         )
      if "The_artifact's_main_bonus_is_doubled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][5]
          and save.Sailing[3][25] == 2:
          cache.DNSM.SailzArtiBonusL[25] = 2 * cache.DNSM.SailzArtiBonusL[25]
… 9 unchanged lines
      if "The_artifact's_main_bonus_is_sixtupled!" == CustomLists.ArtifactInfo[25 = ArtifactBonus][13]
          and save.Sailing[3][25] == 6:
          cache.DNSM.SailzArtiBonusL[25] = 6 * cache.DNSM.SailzArtiBonusL[25]
+ s = cache.DNSM
  return if cache.DNSM.SailzArtiBonusL is set
      then cache.DNSM.SailzArtiBonusL[floor(max(0, t))] else 0
```

### `ArtifactChance`

- **Retuned** `_  ->  temp`
- **Retuned** `t  ->  cache.DNSM`
- **Retuned** `_  ->  index`

### `BoatFrame`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.SailzDN = save.Boats[floor(t)][3] + save.Boats[floor(t)][5]
- return if cache.DNSM.SailzDN < 25 then 0
-     else if cache.DNSM.SailzDN < 50 then 1
-     else if cache.DNSM.SailzDN < 100 then 2
-     else if cache.DNSM.SailzDN < 200 then 3
-     else if cache.DNSM.SailzDN < 300 then 4
-     else if cache.DNSM.SailzDN < 400
-     or ResearchStuff("Grid_Bonus", 105, 1) == 0 then 5 else 6
+ if cache.DNSM.SailzDN < 25:
+     return 0
+ elif cache.DNSM.SailzDN < 50:
+     return 1
+ elif cache.DNSM.SailzDN < 100:
+     return 2
+ elif cache.DNSM.SailzDN < 200:
+     return 3
+ elif cache.DNSM.SailzDN < 300:
+     return 4
+ elif cache.DNSM.SailzDN < 400
+     or ResearchStuff("Grid_Bonus", 105, 1) == 0:
+     return 5
+ else:
+     return 6
```

### `BoatSpeed`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
… 25 unchanged lines
              + Summoning("VaultUpgBonus", 62, 0)
          ) / 125
      )
- return if i == 6
-     then (
+ if i == 6:
+     return (
          10
          + (5 + pow(floor((save.Boats[floor(t)][5] + 1) / 7), 2))
          * (save.Boats[floor(t)][5] + 1)
… 5 unchanged lines
                  save.Boats[floor(t)][0]
              ) / 100
          )
-     * cache.DNSM.SailzDN3 else if i == 4
-     then (
+         * cache.DNSM.SailzDN3
+ elif i == 4:
+     return (
          10
          + (5 + pow(floor(save.Boats[floor(t)][5] / 7), 2))
          * save.Boats[floor(t)][5]
… 6 unchanged lines
              ) / 100
          )
          * cache.DNSM.SailzDN3
-     else if save.Boats[floor(t)][1] >= 0
-     and save.Boats[floor(t)][2] == 0
-     then min(
+ elif save.Boats[floor(t)][1] >= 0
+     and save.Boats[floor(t)][2] == 0:
+     return min(
          (
              10
              + (5 + pow(floor(save.Boats[floor(t)][5] / 7), 2))
… 10 unchanged lines
          * CustomLists.IslandInfo[floor(save.Boats[floor(t)][1])][1]
          / Sailing("Minimumtraveltime", 0, 0)
      )
-     else (
+ else:
+     return (
          10
          + (5 + pow(floor(save.Boats[floor(t)][5] / 7), 2))
          * save.Boats[floor(t)][5]
… 9 unchanged lines
```

### `BoatUpgCostQty`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.SailzDN2 = save.Boats[floor(t)][round(3 + 2 * i)]
- return if Sailing("BoatUpgCostType", t, i) == 0
-     then if (5 + 4 * cache.DNSM.SailzDN2)
+ cache.DNSM.SailzCR = 1 / (1 + max(0, 0.43 * Summoning("EventShopOwned", 55, 0)))
+ if Sailing("BoatUpgCostType", t, i) == 0:
+     return if (5 + 4 * cache.DNSM.SailzDN2)
          * pow(
              1.17 - 0.12
              * cache.DNSM.SailzDN2
              / (cache.DNSM.SailzDN2 + 200),
              cache.DNSM.SailzDN2
-     ) < 1000000
+         )
+         * cache.DNSM.SailzCR < 1000000
          then floor(
              (5 + 4 * cache.DNSM.SailzDN2)
              * pow(
… 2 unchanged lines
                  / (cache.DNSM.SailzDN2 + 200),
                  cache.DNSM.SailzDN2
              )
+             * cache.DNSM.SailzCR
          )
          else (5 + 4 * cache.DNSM.SailzDN2)
          * pow(
… 2 unchanged lines
              / (cache.DNSM.SailzDN2 + 200),
              cache.DNSM.SailzDN2
          )
-     else if Sailing("BoatUpgCostType", t, i) % 2 == 1
-     then if (5 + 2 * cache.DNSM.SailzDN2)
+         * cache.DNSM.SailzCR
+ elif Sailing("BoatUpgCostType", t, i) % 2 == 1:
+     return if (5 + 2 * cache.DNSM.SailzDN2)
          * pow(
              1.15 - 0.1
              * cache.DNSM.SailzDN2
              / (cache.DNSM.SailzDN2 + 200),
              cache.DNSM.SailzDN2
-     ) < 1000000
+         )
+         * cache.DNSM.SailzCR < 1000000
          then floor(
              (5 + 2 * cache.DNSM.SailzDN2)
              * pow(
… 2 unchanged lines
                  / (cache.DNSM.SailzDN2 + 200),
                  cache.DNSM.SailzDN2
              )
+             * cache.DNSM.SailzCR
          )
          else (5 + 2 * cache.DNSM.SailzDN2)
          * pow(
… 2 unchanged lines
              / (cache.DNSM.SailzDN2 + 200),
              cache.DNSM.SailzDN2
          )
-     else if (2 + cache.DNSM.SailzDN2)
-     * pow(
-         1.12 - 0.07
-         * cache.DNSM.SailzDN2
-         / (cache.DNSM.SailzDN2 + 200),
-         cache.DNSM.SailzDN2
-     ) < 1000000
-     then floor(
+         * cache.DNSM.SailzCR
+ elif (2 + cache.DNSM.SailzDN2) * pow(1.12 - 0.07 * cache.DNSM.SailzDN2 / (cache.DNSM.SailzDN2 + 200), cache.DNSM.SailzDN2) * cache.DNSM.SailzCR < 1000000:
+     return floor(
          (2 + cache.DNSM.SailzDN2)
          * pow(
              1.12 - 0.07
… 1 unchanged lines
              / (cache.DNSM.SailzDN2 + 200),
              cache.DNSM.SailzDN2
          )
+         * cache.DNSM.SailzCR
      )
-     else (2 + cache.DNSM.SailzDN2)
+ else:
+     return (2 + cache.DNSM.SailzDN2)
          * pow(
              1.12 - 0.07
              * cache.DNSM.SailzDN2
              / (cache.DNSM.SailzDN2 + 200),
              cache.DNSM.SailzDN2
          )
+         * cache.DNSM.SailzCR
```

### `BoatUpgCostType`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if i == 0 then if t < 4 then 0 else min(30, 1 + 2 * (t - 4)) else if t < 2 then t else if t < 5 then 1 + 2 * (t - 2) else min(30, 2 * (t - 4))
+ if i == 0:
+     return if t < 4 then 0 else min(30, 1 + 2 * (t - 4))
+ elif t < 2:
+     return t
+ elif t < 5:
+     return 1 + 2 * (t - 2)
+ else:
+     return min(30, 2 * (t - 4))
```
