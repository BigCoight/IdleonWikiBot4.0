# Stuff2

1.20b → 1.20c. *1 changed.*

### `CardsCollected`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ n = cache.DNSM
  if cache.DNSM.UnqCardzCol is not set
      or t == -1:
      cache.DNSM.UnqCardzCol = 0
-     for i in range(len(CustomLists.CardStuff)):
-         cache.DNSM.Stf2_DN1 = i
-         for r in range(len(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)])):
-             if "Blank" != CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][r][0]:
-                 if str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][r][0]) in save.Cards[0]:
-                     if save.Cards[0][str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][r][0])] >= 1:
-                         cache.DNSM.UnqCardzCol = round(cache.DNSM.UnqCardzCol + 1)
+     for index in range(len(CustomLists.CardStuff)):
+         cache.DNSM.Stf2_DN1 = index
+         for index2 in range(len(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)])):
+             if "Blank" != CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0]:
+                 n = save.Cards[0]
+                 if str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0]) in save.Cards[0]:
+                     n = save.Cards[0]
+                     if n[str(CustomLists.CardStuff[floor(cache.DNSM.Stf2_DN1)][index2][0])] >= 1:
+                         n = cache.DNSM
+                         n.UnqCardzCol = round(cache.DNSM.UnqCardzCol + 1)
  return cache.DNSM.UnqCardzCol
```
