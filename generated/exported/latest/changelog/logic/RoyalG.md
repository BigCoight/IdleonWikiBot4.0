# RoyalG

1.20b → 1.20c. *16 changed.*

### `ArmoryUpgCost`

- **Retuned** a constant, 35 becomes 25
  <br>`35  ->  25`
- **Retuned** a constant, 1.28 becomes 1.24
  <br>`1.28  ->  1.24`
- **Retuned** a constant, 6 becomes 5
  <br>`6  ->  5`

### `BarExpRate`

- **Retuned** `cache.DNSM.rBarXPdn  ->  cache.DNSM.rBarXPdn2`

### `MapOutpostBarUnlocked`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then if save.RoyalG[2][27] >= 1 then 1 else 0 else if t == 1
-     then if save.RoyalG[2][29] >= 1 then 1 else 0 else if t == 2
-     then if save.RoyalG[2][73] >= 1 then 1 else 0 else if t == 3
-     then if save.RoyalG[2][74] >= 1 then 1 else 0
-     else if t == 4 and save.RoyalG[2][75] >= 1 then 1 else 0
+ if t == 0:
+     return if save.RoyalG[2][27] >= 1 then 1 else 0
+ elif t == 1:
+     return if save.RoyalG[2][29] >= 1 then 1 else 0
+ elif t == 2:
+     return if save.RoyalG[2][73] >= 1 then 1 else 0
+ elif t == 3:
+     return if save.RoyalG[2][74] >= 1 then 1 else 0
+ elif t == 4
+     and save.RoyalG[2][75] >= 1:
+     return 1
+ else:
+     return 0
```

### `OutpostEXPrank`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.rArmoryDN = 0
- for (save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i)):
+ while save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i):
      cache.DNSM.rArmoryDN = round(cache.DNSM.rArmoryDN + 1)
  return cache.DNSM.rArmoryDN
```

### `OutpostEXPreq`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.rArmoryDN = 0
- for (save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i)):
+ while save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i):
      cache.DNSM.rArmoryDN = round(cache.DNSM.rArmoryDN + 1)
  return RoyalG(
      "OutpostEXPformula",
      cache.DNSM.rArmoryDN, i
  )
```

### `OutpostEXPreqPREV`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.rArmoryDN = 0
- for (save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i)):
+ while save.RoyalMaps[floor(t)][round(3 + i)] >= RoyalG("OutpostEXPformula", cache.DNSM.rArmoryDN, i):
      cache.DNSM.rArmoryDN = round(cache.DNSM.rArmoryDN + 1)
  return if cache.DNSM.rArmoryDN == 0 then 0
      else RoyalG(
          "OutpostEXPformula",
          round(cache.DNSM.rArmoryDN - 1), i
      )
```

### `OutpostLV_Bonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then 1 else if t == 1 then if i == 0 then 5 else 250 else if t == 2 then 10 else 1
+ if t == 0:
+     return 1
+ elif t == 1:
+     return if i == 0 then 5 else 250
+ elif t == 2:
+     return 10
+ else:
+     return 1
```

### `OutpostROGbon`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.RoyalG[3][2] == t then if t == 0
-     then 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
+ if save.RoyalG[3][2] == t:
+     if t == 0:
+         return 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
+             / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6)) * 10
+     elif t == 1:
+         return 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
+             / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6)) * 2
+     elif t == 2:
+         return 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
              / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6))
-     * 10 else if t == 1 then 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
-     / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6))
-     * 2 else if t == 2 then 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
-     / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6)) else if t == 3
-     then 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
-     / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6)) * 4 else 1 else 1
+     elif t == 3:
+         return 1 + max(1, RoyalG("TotalStatz", 4, 0) - 6)
+             / (40 + max(1, RoyalG("TotalStatz", 4, 0) - 6)) * 4
+     else:
+         return 1
+ else:
+     return 1
```

### `OutpostResourceRate`

- **Added** RoyalG("ArmoryUpgBonus", 70, 0), additive
  <br>`+ RoyalG("ArmoryUpgBonus", 70, 0)`

### `PassiveUnitsz`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if i == 0
-     then floor(max(0, RoyalG("OutpostEXPrank", t, 2)) / 4) + min(1, save.RoyalMaps[floor(t)][12]) else if i == 1
-     then floor(max(0, RoyalG("OutpostEXPrank", t, 2) - 1) / 4) else if i == 2
-     then floor(max(0, RoyalG("OutpostEXPrank", t, 2) - 2) / 4) else if i == 3
-     then floor(max(0, RoyalG("OutpostEXPrank", t, 2) - 3) / 4) else 0
+ if i == 0:
+     return floor(max(0, RoyalG("OutpostEXPrank", t, 2)) / 4) + min(1, save.RoyalMaps[floor(t)][12])
+ elif i == 1:
+     return floor(max(0, RoyalG("OutpostEXPrank", t, 2) - 1) / 4)
+ elif i == 2:
+     return floor(max(0, RoyalG("OutpostEXPrank", t, 2) - 2) / 4)
+ elif i == 3:
+     return floor(max(0, RoyalG("OutpostEXPrank", t, 2) - 3) / 4)
+ else:
+     return 0
```

### `StatueBon`

- **Removed** `= StatueBon`

### `Statue_CanAfford`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.RoyalG[0][floor(t)] == 0
-     then if n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED["RGshard" + t] >= RoyalG("Statue_Cost", 0, 0) then 1 else 0
-     else if n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED.RGenh >= RoyalG("Statue_Cost", 0, 0) then 1 else 0
+ if save.RoyalG[0][floor(t)] == 0:
+     return if save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED["RGshard" + t] >= RoyalG("Statue_Cost", 0, 0) then 1 else 0
+ elif save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.RGenh >= RoyalG("Statue_Cost", 0, 0):
+     return 1
+ else:
+     return 0
```

### `TotalStatz`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- cache.DNSM.TotKngdSt is set or cache.DNSM = cache.DNSM
- cache.DNSM.TotKngdSt = new StringMap()
+ s = cache.DNSM
+ if cache.DNSM.TotKngdSt is not set:
+     s = cache.DNSM
+     s.TotKngdSt = new StringMap()
+ s = cache.DNSM.TotKngdSt
  if cache.DNSM.TotKngdSt[str(t)] is not set:
      cache.DNSM.TKnS_DN = 0
      if t == 0:
-         for _ in range(len(save.RoyalG[5])):
-             cache.DNSM.TKnS_DN += save.RoyalG[5][_]
-     elif (t == 1):
-         for _ in range(len(save.RoyalMaps)):
-             if len(save.RoyalMaps[_]) >= 3:
-                 cache.DNSM.TKnS_DN += (
-                     save.RoyalMaps[_][0]
-                     + save.RoyalMaps[_][1]
-                     + save.RoyalMaps[_][2]
+         for index in range(len(save.RoyalG[5])):
+             s = cache.DNSM
+             s.TKnS_DN = cache.DNSM.TKnS_DN + save.RoyalG[5][index]
+     elif t == 1:
+         for index2 in range(len(save.RoyalMaps)):
+             if len(save.RoyalMaps[index2]) >= 3:
+                 s = cache.DNSM
+                 s.TKnS_DN = cache.DNSM.TKnS_DN + (
+                     save.RoyalMaps[index2][0]
+                     + save.RoyalMaps[index2][1]
+                     + save.RoyalMaps[index2][2]
                  )
-     elif (t == 2):
-         for _ in range(len(save.RoyalMaps)):
-             if len(save.RoyalMaps[_]) >= 3
-                 and RoyalG("OutpostEXPrank", _, 4) >= 1:
-                 cache.DNSM.TKnS_DN += 1
-     elif (t == 3):
-         for _ in range(8):
-             cache.DNSM.TKnS_DN += getLOG(save.RoyalG[1][10 * _])
-     elif (t == 4):
-         for _ in range(len(save.RoyalMaps)):
-             if len(save.RoyalMaps[_]) >= 3:
-                 cache.DNSM.TKnS_DN += 1
-     cache.DNSM.TotKngdSt[str(t)] = cache.DNSM.TKnS_DN
+     elif t == 2:
+         for index3 in range(len(save.RoyalMaps)):
+             if len(save.RoyalMaps[index3]) >= 3
+                 and RoyalG("OutpostEXPrank", index3, 4) >= 1:
+                 s = cache.DNSM
+                 s.TKnS_DN = cache.DNSM.TKnS_DN + 1
+     elif t == 3:
+         for index4 in range(8):
+             s = cache.DNSM
+             s.TKnS_DN = cache.DNSM.TKnS_DN + getLOG(save.RoyalG[1][10 * index4])
+     elif t == 4:
+         for index5 in range(len(save.RoyalMaps)):
+             if len(save.RoyalMaps[index5]) >= 3:
+                 s = cache.DNSM
+                 s.TKnS_DN = cache.DNSM.TKnS_DN + 1
+     s = cache.DNSM.TotKngdSt
+     s[str(t)] = cache.DNSM.TKnS_DN
  return cache.DNSM.TotKngdSt[str(t)]
```

### `TotalSupports`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ s = cache.DNSM
  if cache.DNSM.RG_suppo is not set:
+     s = cache.DNSM
      o = new StringMap()
-     cache.DNSM.RG_suppo = o
-     for _ in range(len(save.RoyalMaps)):
-         if len(save.RoyalMaps[_]) >= 3
-             and save.RoyalMaps[_][10] == 1:
-             r = str(round(save.RoyalMaps[_][8] - 1000))
-             cache.DNSM.RG_suppo[r] = o[str(round(save.RoyalMaps[_][8] - 1000))] + 1
-             r = str(round(save.RoyalMaps[_][9] - 1000))
-             _ = str(round(save.RoyalMaps[_][9] - 1000))
-             cache.DNSM.RG_suppo[r] = cache.DNSM.RG_suppo[_] + 1
+     s.RG_suppo = o
+     for index in range(len(save.RoyalMaps)):
+         if len(save.RoyalMaps[index]) >= 3
+             and save.RoyalMaps[index][10] == 1:
+             s = cache.DNSM.RG_suppo
+             r = str(round(save.RoyalMaps[index][8] - 1000))
+             o = cache.DNSM.RG_suppo
+             s[r] = o[str(round(save.RoyalMaps[index][8] - 1000))] + 1
+             s = cache.DNSM.RG_suppo
+             r = str(round(save.RoyalMaps[index][9] - 1000))
+             o = cache.DNSM.RG_suppo
+             index = str(round(save.RoyalMaps[index][9] - 1000))
+             s[r] = o[index] + 1
+ s = cache.DNSM.RG_suppo
  return if cache.DNSM.RG_suppo[str(t)] is set
      then cache.DNSM.RG_suppo[str(t)] else 0
```

### `TotalUnitsz`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- cache.DNSM.TotUnitzAllMapz is set or cache.DNSM = cache.DNSM
- o = new StringMap()
- cache.DNSM.TotUnitzAllMapz = o
+ s = cache.DNSM
+ if cache.DNSM.TotUnitzAllMapz is not set:
+     s = cache.DNSM
+     s.TotUnitzAllMapz = new StringMap()
+ s = cache.DNSM.TotUnitzAllMapz
  if cache.DNSM.TotUnitzAllMapz[str(t)] is not set:
      o = []
-     cache.DNSM.TotUnitzAllMapz = o
+     s = cache.DNSM
      cache.DNSM.TUAM_DL = o
      cache.DNSM.TUAM_DL.push(0)
      cache.DNSM.TUAM_DL.push(0)
      cache.DNSM.TUAM_DL.push(0)
      cache.DNSM.TUAM_DL.push(0)
-     for _ in range(9):
-         if round(str(save.RoyalMaps[floor(t)][11]).charAt(_) - 2) >= 0:
-             cache.DNSM.TUAM_DL[round(str(save.RoyalMaps[floor(t)][11]).charAt(_) - 2)] = round(cache.DNSM.TUAM_DL[round(str(save.RoyalMaps[floor(t)][11]).charAt(_) - 2)] + 1)
+     for index in range(9):
+         if round(str(save.RoyalMaps[floor(t)][11]).charAt(index) - 2) >= 0:
+             cache.DNSM.TUAM_DL[round(str(save.RoyalMaps[floor(t)][11]).charAt(index) - 2)] = round(cache.DNSM.TUAM_DL[round(str(save.RoyalMaps[floor(t)][11]).charAt(index) - 2)] + 1)
      cache.DNSM.TUAM_DL[0] = round(cache.DNSM.TUAM_DL[0] + RoyalG("PassiveUnitsz", t, 0))
      cache.DNSM.TUAM_DL[1] = round(cache.DNSM.TUAM_DL[1] + RoyalG("PassiveUnitsz", t, 1))
      cache.DNSM.TUAM_DL[2] = round(cache.DNSM.TUAM_DL[2] + RoyalG("PassiveUnitsz", t, 2))
      cache.DNSM.TUAM_DL[3] = round(cache.DNSM.TUAM_DL[3] + RoyalG("PassiveUnitsz", t, 3))
-     cache.DNSM.TotUnitzAllMapz[str(t)] = cache.DNSM.TUAM_DL
+     s = cache.DNSM.TotUnitzAllMapz
+     s[str(t)] = cache.DNSM.TUAM_DL
  return cache.DNSM.TotUnitzAllMapz[str(t)][floor(i)]
```

### `UnitSpecEffect`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then 50 + RoyalG("ArmoryUpgBonus", 19, 0) else if t == 1
-     then RoyalG("ArmoryUpgBonus", 20, 0) else if t == 2
-     then 25 + RoyalG("ArmoryUpgBonus", 21, 0) else if t == 3
-     then RoyalG("ArmoryUpgBonus", 22, 0) else if t == 4 then 4000
+ if t == 0:
+     return 50 + RoyalG("ArmoryUpgBonus", 19, 0)
+ elif t == 1:
+     return RoyalG("ArmoryUpgBonus", 20, 0)
+ elif t == 2:
+     return 25 + RoyalG("ArmoryUpgBonus", 21, 0)
+ elif t == 3:
+     return RoyalG("ArmoryUpgBonus", 22, 0)
+ elif t == 4:
+     return 4000
          * (1 + RoyalG("ArmoryUpgBonus", 23, 0) / 100)
-     * RoyalG("XtraClearKillz", 0, 0) else if t == 5
-     then RoyalG("ArmoryUpgBonus", 24, 0) else if t == 6
-     then RoyalG("ArmoryUpgBonus", 25, 0) else if t == 7
-     then RoyalG("ArmoryUpgBonus", 26, 0) else 0
+         * RoyalG("XtraClearKillz", 0, 0)
+ elif t == 5:
+     return RoyalG("ArmoryUpgBonus", 24, 0)
+ elif t == 6:
+     return RoyalG("ArmoryUpgBonus", 25, 0)
+ elif t == 7:
+     return RoyalG("ArmoryUpgBonus", 26, 0)
+ else:
+     return 0
```
