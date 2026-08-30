# CookingR

1.20b → 1.20c. *3 changed.*

### `CookingFireREQlv`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- cache.DNSM.CookinPossibleRecpsDN1 = CookingR("CookingFireREQ", t, 0)
+ s = cache.DNSM
+ s.CookinPossibleRecpsDN1 = CookingR("CookingFireREQ", t, 0)
  e = 0
  cache.DNSM.CookinPossibleRecpsDN2 = 0
- for (e < 100 and (e++
- save.Cooking[floor(t)][10] >= cache.DNSM.CookinPossibleRecpsDN1)):
-     cache.DNSM.CookinPossibleRecpsDN1 *= CookingR("CookingFireREQlvMULTI", 0, 0)
+ while e < 100
+     and (e++, save.Cooking[floor(t)][10] >= cache.DNSM.CookinPossibleRecpsDN1):
+     s = cache.DNSM
+     s.CookinPossibleRecpsDN1 = cache.DNSM.CookinPossibleRecpsDN1
+         * CookingR("CookingFireREQlvMULTI", 0, 0)
      cache.DNSM.CookinPossibleRecpsDN2 += 1
  return cache.DNSM.CookinPossibleRecpsDN2
```

### `CookingSPEED`

- **Added** Summoning("EventShopOwned", 53, 0), as a multiplier
  <br>`* (1 + Summoning("EventShopOwned", 53, 0))`

### `PossibleRecipes2`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ s = cache.DNSM
  r = []
- cache.DNSM.CookinPossibleRecps = r
+ s.CookinPossibleRecps = r
  if t != -1:
      for i in range(4):
-         cache.DNSM.CookinPossibleRecpsDN1 = save.Cooking[floor(t)][2 + i]
+         s = cache.DNSM
+         s.CookinPossibleRecpsDN1 = save.Cooking[floor(t)][2 + i]
          if cache.DNSM.CookinPossibleRecpsDN1 != -1:
              cache.DNSM.CookinPossibleRecps.push(CustomLists.RANDOlist[49 = PossibleRecipes2][floor(cache.DNSM.CookinPossibleRecpsDN1)])
      cache.DNSM.CookinPossibleRecpsDN1 = 0
      cache.DNSM.CookinPossibleRecpsDN3 = 0
      for i in range(4):
-         cache.DNSM.CookinPossibleRecpsDN1 += max(0, save.Cooking[floor(t)][2 + i])
+         s = cache.DNSM
+         s.CookinPossibleRecpsDN1 = cache.DNSM.CookinPossibleRecpsDN1 + max(
+             0,
+             save.Cooking[floor(t)][2 + i]
+         )
          if save.Cooking[floor(t)][2 + i] != -1:
-             cache.DNSM.CookinPossibleRecpsDN3 += 1
+             i = cache.DNSM
+             i.CookinPossibleRecpsDN3 = cache.DNSM.CookinPossibleRecpsDN3 + 1
      if cache.DNSM.CookinPossibleRecpsDN1 < 71:
+         s = cache.DNSM
          r = min(55, cache.DNSM.CookinPossibleRecpsDN1)
      elif cache.DNSM.CookinPossibleRecpsDN1 < 87:
+         s = cache.DNSM
          r = min(65, round(cache.DNSM.CookinPossibleRecpsDN1 - 14))
      else:
+         s = cache.DNSM
          r = round(cache.DNSM.CookinPossibleRecpsDN1 - 22)
-     cache.DNSM.CookinPossibleRecpsDN1 = r
+     s.CookinPossibleRecpsDN1 = r
      if cache.DNSM.CookinPossibleRecpsDN1 > 0.5:
-         cache.DNSM.CookinPossibleRecpsDN2 = min(cache.DNSM.CookinPossibleRecpsDN3, 3)
-         for i in range(floor(cache.DNSM.CookinPossibleRecpsDN2)):
-             round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (i - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))) in cache.DNSM.CookinPossibleRecps
-                 or str(round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (i - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2)))))) in CustomLists.RANDOlist[49 = PossibleRecipes2]
-                 or round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (i - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))) < 74
-                 and cache.DNSM.CookinPossibleRecps.push(round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (i - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))))
+         s = cache.DNSM
+         s.CookinPossibleRecpsDN2 = min(cache.DNSM.CookinPossibleRecpsDN3, 3)
+         for index in range(floor(cache.DNSM.CookinPossibleRecpsDN2)):
+             if not (round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))) in cache.DNSM.CookinPossibleRecps
+                 or str(round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2)))))) in CustomLists.RANDOlist[49 = PossibleRecipes2]):
+                 if round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))) < 74:
+                     cache.DNSM.CookinPossibleRecps.push(round(min(73, max(0, cache.DNSM.CookinPossibleRecpsDN1 + (index - floor((cache.DNSM.CookinPossibleRecpsDN2 - 1) / 2))))))
  r = []
- cache.DNSM = r
+ s = cache.DNSM
  cache.DNSM.CookinPossibleRecps2 = r
  e = 0
- for (e < len(cache.DNSM.CookinPossibleRecps)):
-     e++
+ while e < len(cache.DNSM.CookinPossibleRecps):
+     e += 1
      cache.DNSM.CookinPossibleRecpsDN1 = 99999
      i = 0
-     s = n.__cast(cache.DNSM.CookinPossibleRecps, Array)
-     for (i < len(s)):
+     s = cache.DNSM.CookinPossibleRecps
+     while i < len(s):
          r = s[i]
-         ++i
+         i += 1
          if r < cache.DNSM.CookinPossibleRecpsDN1
              and r not in cache.DNSM.CookinPossibleRecps2:
              cache.DNSM.CookinPossibleRecpsDN1 = r
      cache.DNSM.CookinPossibleRecps2.push(cache.DNSM.CookinPossibleRecpsDN1)
- n.__cast(save.PixelHelperActor[21].behaviors.getBehavior("ActorEvents_510"), cc)._GenINFO[69] = cache.DNSM.CookinPossibleRecps2
+ save.PixelHelperActor[21].ActorEvents_510._GenINFO[69] = cache.DNSM.CookinPossibleRecps2
  return 0
```
