# AnvilProduceStats

1.20b → 1.20c. *3 changed.*

### `ProdSpdBonusFromAGI`

- **Retuned** `e.ProdAGIspd  ->  cache.DNSM.ProdAGIspd`

### `QuickDespositALL`

- **Retuned** `i  ->  index`
- **Retuned** `r  ->  index2`
- **Removed** `# walks save.ChestOrder[0..floor(save.ChestSlotsOwned) - 1]`
- **Retuned** `o  ->  index3`

### `QuickDespositALLautoALL`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.AnvilPAqd = 0
+ e = save.PlayerDATABASE
  g = 0
- for (g < len(u)):
-     l = keys(save.PlayerDATABASE)[g++]
-     for i in range(len(save.PlayerDATABASE[str(l)].AnvilPA)):
+ while g < len(u):
+     l = keys(e)[g++]
+     for index in range(len(save.PlayerDATABASE[str(l)].AnvilPA)):
          cache.DNSM.AnvilPAqd2 = -1
-         cache.DNSM.AnvilPAqd3 = i
-         if save.PlayerDATABASE[str(l)].AnvilPA[i][0] > 0:
-             for r in range(floor(save.ChestSlotsOwned)): # walks save.ChestOrder[0..floor(save.ChestSlotsOwned) - 1]
-                 if CustomLists.AnvilProductionInfo[floor(cache.DNSM.AnvilPAqd3)][0] == save.ChestOrder[r]:
-                     cache.DNSM.AnvilPAqd2 = r
+         cache.DNSM.AnvilPAqd3 = index
+         if save.PlayerDATABASE[str(l)].AnvilPA[index][0] > 0:
+             for index2 in range(floor(save.ChestSlotsOwned)):
+                 if CustomLists.AnvilProductionInfo[floor(cache.DNSM.AnvilPAqd3)][0] == save.ChestOrder[index2]:
+                     cache.DNSM.AnvilPAqd2 = index2
                      break
-                 if (r == round(save.ChestSlotsOwned - 1)
-                     and cache.DNSM.AnvilPAqd2 == -1):
-                     for o in range(floor(save.ChestSlotsOwned)): # walks save.ChestOrder[0..floor(save.ChestSlotsOwned) - 1]
-                         if "Blank" == save.ChestOrder[o]:
-                             cache.DNSM.AnvilPAqd2 = o
+                 if index2 == round(save.ChestSlotsOwned - 1)
+                     and cache.DNSM.AnvilPAqd2 == -1:
+                     for index3 in range(floor(save.ChestSlotsOwned)):
+                         if "Blank" == save.ChestOrder[index3]:
+                             cache.DNSM.AnvilPAqd2 = index3
                              break
              if cache.DNSM.AnvilPAqd2 != -1:
-                 save.ChestOrder[floor(cache.DNSM.AnvilPAqd2)] = CustomLists.AnvilProductionInfo[i][0]
-                 save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)] = min(2000000000, save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)] + save.PlayerDATABASE[str(l)].AnvilPA[i][0])
+                 save.ChestOrder[floor(cache.DNSM.AnvilPAqd2)] = CustomLists.AnvilProductionInfo[index][0]
+                 save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)] = min(2000000000, save.ChestQuantity[floor(cache.DNSM.AnvilPAqd2)] + save.PlayerDATABASE[str(l)].AnvilPA[index][0])
                  if l == save.UserInfo[0]:
                      giveEXP(
                          2,
-                         save.PlayerDATABASE[str(l)].AnvilPA[i][0]
+                         save.PlayerDATABASE[str(l)].AnvilPA[index][0]
                          * AnvilProduceStats("ProdExpBonus")
-                         * CustomLists.AnvilProductionInfo[i][3]
+                         * CustomLists.AnvilProductionInfo[index][3]
                      )
                  else:
-                     save.PlayerDATABASE[str(l)].Exp0[2] += save.PlayerDATABASE[str(l)].AnvilPA[i][0]
+                     save.PlayerDATABASE[str(l)].Exp0[2] += save.PlayerDATABASE[str(l)].AnvilPA[index][0]
                          * min(25, 1 + 3 * save.PlayerDATABASE[str(l)].AnvilPAstats[3] / 100)
-                         * CustomLists.AnvilProductionInfo[i][3]
-                 save.PlayerDATABASE[str(l)].AnvilPA[i][0] = 0
-                 save.PlayerDATABASE[str(l)].AnvilPA[i][1] = 0
+                         * CustomLists.AnvilProductionInfo[index][3]
+                 save.PlayerDATABASE[str(l)].AnvilPA[index][0] = 0
+                 save.PlayerDATABASE[str(l)].AnvilPA[index][1] = 0
  return round(cache.DNSM.AnvilPAqd)
```
