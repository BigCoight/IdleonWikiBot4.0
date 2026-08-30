# AFKcode

1.20b → 1.20c. *1 changed.*

### `AnvilPA`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- for s in range(len(save.AnvilPAselect)):
-     if (save.AnvilPAselect[s] != -1 and save.AnvilPA[floor(save.AnvilPAselect[s])][0] < AnvilProduceStats("Cap") and (save.AnvilPA[floor(save.AnvilPAselect[s])][2] = save.AnvilPA[floor(save.AnvilPAselect[s])][2] + AnvilProduceStats("ProductionSpeed") * t
-     save.AnvilPA[floor(save.AnvilPAselect[s])][2] >= CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[s])][1])):
+ for index in range(len(save.AnvilPAselect)):
+     if save.AnvilPAselect[index] != -1
+         and save.AnvilPA[floor(save.AnvilPAselect[index])][0] < AnvilProduceStats("Cap")
+         and (save.AnvilPA[floor(save.AnvilPAselect[index])][2] = save.AnvilPA[floor(save.AnvilPAselect[index])][2] + AnvilProduceStats("ProductionSpeed") * t, save.AnvilPA[floor(save.AnvilPAselect[index])][2] >= CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1]):
          cache.DNSM.AFKgetDN1 = min(
              AnvilProduceStats("Cap")
-             - save.AnvilPA[floor(save.AnvilPAselect[s])][0],
+             - save.AnvilPA[floor(save.AnvilPAselect[index])][0],
              floor(
-                 save.AnvilPA[floor(save.AnvilPAselect[s])][2]
-                 / CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[s])][1]
+                 save.AnvilPA[floor(save.AnvilPAselect[index])][2]
+                 / CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1]
              )
          )
-         save.AnvilPA[floor(save.AnvilPAselect[s])][2] = min(save.AnvilPA[floor(save.AnvilPAselect[s])][2] - CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[s])][1] * cache.DNSM.AFKgetDN1, CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[s])][1])
-         save.AnvilPA[floor(save.AnvilPAselect[s])][0] += cache.DNSM.AFKgetDN1
-         save.AnvilPA[floor(save.AnvilPAselect[s])][1] += cache.DNSM.AFKgetDN1
+         save.AnvilPA[floor(save.AnvilPAselect[index])][2] = min(save.AnvilPA[floor(save.AnvilPAselect[index])][2] - CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1] * cache.DNSM.AFKgetDN1, CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1])
+         save.AnvilPA[floor(save.AnvilPAselect[index])][0] += cache.DNSM.AFKgetDN1
+         save.AnvilPA[floor(save.AnvilPAselect[index])][1] += cache.DNSM.AFKgetDN1
              * AnvilProduceStats("ProdExpBonus")
-             * CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[s])][3]
-         save.AnvilPA[floor(save.AnvilPAselect[s])][3] += cache.DNSM.AFKgetDN1
+             * CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][3]
+         save.AnvilPA[floor(save.AnvilPAselect[index])][3] += cache.DNSM.AFKgetDN1
          if save.MenuType2 == 17
-             and n.__cast(save.PixelHelperActor[3].behaviors.getBehavior("ActorEvents_201"), tb)._UIinventoryOn4[0] == 1:
-             n.__cast(save.PixelHelperActor[3].behaviors.getBehavior("ActorEvents_201"), tb)._GenINFO[5] = 1
+             and save.PixelHelperActor[3].ActorEvents_201._UIinventoryOn4[0] == 1:
+             save.PixelHelperActor[3].ActorEvents_201._GenINFO[5] = 1
```
