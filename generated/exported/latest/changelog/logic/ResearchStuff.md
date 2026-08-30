# ResearchStuff

1.20b → 1.20c. *5 changed.*

### `Grid_Bonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if i == 1 then round(save.Research[0][floor(t)]) else if i == 2 then if t == 31 then 25
-     * save.Research[0][floor(t)] else if t == 67 or t == 68 or t == 107
-     then ResearchStuff("Grid_Bonus", t, 0)
-     * len(save.Research[11]) else if t == 94
-     then ResearchStuff("Grid_Bonus", t, 0)
-     * ResearchStuff("TotalObsLVs", 0, 0) else if t == 112
-     then ResearchStuff("Grid_Bonus", t, 0)
-     * ResearchStuff("TotalOccurrencesFound", 0, 0) else if t == 151
-     then save.OptionsListAccount[500] else if t == 168
-     then ResearchStuff("Grid_Bonus", t, 0)
+ if i == 1:
+     return round(save.Research[0][floor(t)])
+ elif i == 2:
+     if t == 31:
+         return 25 * save.Research[0][floor(t)]
+     elif t == 67
+         or t == 68
+         or t == 107:
+         return ResearchStuff("Grid_Bonus", t, 0)
+             * len(save.Research[11])
+     elif t == 94:
+         return ResearchStuff("Grid_Bonus", t, 0)
+             * ResearchStuff("TotalObsLVs", 0, 0)
+     elif t == 112:
+         return ResearchStuff("Grid_Bonus", t, 0)
+             * ResearchStuff("TotalOccurrencesFound", 0, 0)
+     elif t == 151:
+         return save.OptionsListAccount[500]
+     elif t == 168:
+         return ResearchStuff("Grid_Bonus", t, 0)
              * floor(Minehead("GlimboTotalTrades", 0, 0) / 100)
-     else ResearchStuff("Grid_Bonus", t, 0)
-     else if save.Research[1][floor(t)] == -1
-     then CustomLists.ResGridSquares[floor(t)][2]
+     else:
+         return ResearchStuff("Grid_Bonus", t, 0)
+ elif save.Research[1][floor(t)] == -1:
+     return CustomLists.ResGridSquares[floor(t)][2]
          * save.Research[0][floor(t)]
          * max(1, ResearchStuff("Grid_Bonus_Allmulti", 0, 0))
-     else CustomLists.ResGridSquares[floor(t)][2]
+ else:
+     return CustomLists.ResGridSquares[floor(t)][2]
          * save.Research[0][floor(t)]
          * (
              1
              + CustomLists.Research[5 = Grid_Bonus][floor(save.Research[1][floor(t)])] / 100
          )
          * max(1, ResearchStuff("Grid_Bonus_Allmulti", 0, 0))
```

### `Grid_CanWeSelect`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t < 0 then 0 else if t % 20 >= 9 and t % 20 <= 10 and t >= 100 and t <= 140 or save.Research[0][floor(t)] >= 1 then 1 else if "Name" == CustomLists.ResGridSquares[floor(t)][0] then 0 else (cache.DNSM.Res_SqSel = 0
- t < 20 or save.Research[0][floor(max(0, min(239, round(t - 20))))] >= 1 and cache.DNSM.Res_SqSel = 1
+ if t < 0:
+     return 0
+ elif t % 20 >= 9
+     and t % 20 <= 10
+     and t >= 100
+     and t <= 140
+     or save.Research[0][floor(t)] >= 1:
+     return 1
+ elif "Name" == CustomLists.ResGridSquares[floor(t)][0]:
+     return 0
+ else:
+     cache.DNSM.Res_SqSel = 0
+     if t >= 20:
+         if save.Research[0][floor(max(0, min(239, round(t - 20))))] >= 1:
+             cache.DNSM.Res_SqSel = 1
      if t % 20 != 0
          and save.Research[0][floor(max(0, min(239, round(t - 1))))] >= 1:
          cache.DNSM.Res_SqSel = 1
      if t % 20 != 19
          and save.Research[0][floor(max(0, min(239, round(t + 1))))] >= 1:
          cache.DNSM.Res_SqSel = 1
- t >= 220 or save.Research[0][floor(max(0, min(239, round(t + 20))))] >= 1 and cache.DNSM.Res_SqSel = 1
- if cache.DNSM.Res_SqSel == 1:
-     1
- else:
-     0)
+     if t < 220:
+         if save.Research[0][floor(max(0, min(239, round(t + 20))))] >= 1:
+             cache.DNSM.Res_SqSel = 1
+     return if cache.DNSM.Res_SqSel == 1 then 1 else 0
```

### `Grid_CanWeUseButton`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then if save.Lv0[20] >= 10 then 1 else 0
-     else if t == 1
-     and (
-         save.Lv0[20] >= 20
-         or ResearchStuff("ShapesOwned", 0, 0) >= 1
-     ) then 1 else 0
+ if t == 0:
+     return if save.Lv0[20] >= 10 then 1 else 0
+ elif t == 1
+     and (save.Lv0[20] >= 20 or ResearchStuff("ShapesOwned", 0, 0) >= 1):
+     return 1
+ else:
+     return 0
```

### `Kalei_MultiTot`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ n = cache.DNSM
  if cache.DNSM.ResearchKalMap is not set
      or i == 999:
+     n = cache.DNSM
      r = new StringMap()
-     cache.DNSM.ResearchKalMap = r
-     for s in range(round(len(save.Research[5]) / 4)):
-         if save.Research[5][round(4 * s + 3)] == 2
-             and save.Research[5][round(4 * s + 2)] >= 0:
-             if (save.Research[5][round(4 * s + 2)] % 8 != 7):
-                 _ = str((save.Research[5][round(4 * s + 2)] + 1))
-                 r = r[str((save.Research[5][round(4 * s + 2)] + 1))] + 1
-                 cache.DNSM.ResearchKalMap[_] = r
-             if save.Research[5][round(4 * s + 2)] % 8 != 0:
-                 _ = str((save.Research[5][round(4 * s + 2)] + -1))
-                 r = r[str((save.Research[5][round(4 * s + 2)] + -1))] + 1
-                 cache.DNSM.ResearchKalMap[_] = r
-             if save.Research[5][round(4 * s + 2)] > 7:
-                 _ = str((save.Research[5][round(4 * s + 2)] + -8))
-                 r = r[str((save.Research[5][round(4 * s + 2)] + -8))] + 1
-                 cache.DNSM.ResearchKalMap[_] = r
-             if save.Research[5][round(4 * s + 2)] < 72:
-                 _ = str((save.Research[5][round(4 * s + 2)] + 8))
-                 s = str((save.Research[5][round(4 * s + 2)] + 8))
-                 cache.DNSM.ResearchKalMap[_] = cache.DNSM.ResearchKalMap[s] + 1
+     n.ResearchKalMap = r
+     for index in range(round(len(save.Research[5]) / 4)):
+         if save.Research[5][round(4 * index + 3)] == 2
+             and save.Research[5][round(4 * index + 2)] >= 0:
+             if save.Research[5][round(4 * index + 2)] % 8 != 7:
+                 n = cache.DNSM.ResearchKalMap
+                 temp = str((save.Research[5][round(4 * index + 2)] + 1))
+                 r = cache.DNSM.ResearchKalMap
+                 r = r[str((save.Research[5][round(4 * index + 2)] + 1))] + 1
+                 n[temp] = r
+             if save.Research[5][round(4 * index + 2)] % 8 != 0:
+                 n = cache.DNSM.ResearchKalMap
+                 temp = str((save.Research[5][round(4 * index + 2)] + -1))
+                 r = cache.DNSM.ResearchKalMap
+                 r = r[str((save.Research[5][round(4 * index + 2)] + -1))] + 1
+                 n[temp] = r
+             if save.Research[5][round(4 * index + 2)] > 7:
+                 n = cache.DNSM.ResearchKalMap
+                 temp = str((save.Research[5][round(4 * index + 2)] + -8))
+                 r = cache.DNSM.ResearchKalMap
+                 r = r[str((save.Research[5][round(4 * index + 2)] + -8))] + 1
+                 n[temp] = r
+             if save.Research[5][round(4 * index + 2)] < 72:
+                 n = cache.DNSM.ResearchKalMap
+                 temp = str((save.Research[5][round(4 * index + 2)] + 8))
+                 r = cache.DNSM.ResearchKalMap
+                 index = str((save.Research[5][round(4 * index + 2)] + 8))
+                 n[temp] = r[index] + 1
  return 1 + cache.DNSM.ResearchKalMap[str(t)]
      * ResearchStuff("Kalei_MultiBase", 0, 0)
```

### `SmallCogBonusTOTAL`

- **Removed** `cache.DNSM =`
- **Retuned** `s  ->  index`
