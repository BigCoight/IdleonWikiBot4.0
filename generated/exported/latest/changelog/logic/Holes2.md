# Holes2

1.20b → 1.20c. *11 changed.*

### `Cost_FountainUPG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if CustomLists.HoleFountUPG[floor(t)][floor(i)][4] == 1
-     then (
+ HoleFountUPG_entry = CustomLists.HoleFountUPG[floor(t)][floor(i)][4]
+ return if HoleFountUPG_entry == 1 then (save.Holes[31][floor(t)][floor(i)] + HoleFountUPG_entry)
+     * pow(
+         CustomLists.HoleFountUPG[floor(t)][floor(i)][5],
          save.Holes[31][floor(t)][floor(i)]
-         + CustomLists.HoleFountUPG[floor(t)][floor(i)][4]
-     )
+     ) else HoleFountUPG_entry
      * pow(
          CustomLists.HoleFountUPG[floor(t)][floor(i)][5],
          save.Holes[31][floor(t)][floor(i)]
      )
-     else CustomLists.HoleFountUPG[floor(t)][floor(i)][4]
-     * pow(
-         CustomLists.HoleFountUPG[floor(t)][floor(i)][5],
-         save.Holes[31][floor(t)][floor(i)]
-     )
```

### `Fount_GenerateCoin`

- **Removed** `_ = r`

### `Fount_SpaceXY`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if i == 0 then if t < 4 then 131 + 69 * round(t) else if t < 8 then 615 + 69 * round(t - 4) else if t < 12 then 95 + 69 * round(t - 8) else 648 + 69
-     * round(t - 12) else if i == 2 then 484 else if t < 8
-     then round(375 + Holes2("Fount_SpaceXY", 0, 2))
-     else round(389 + Holes2("Fount_SpaceXY", 0, 2))
+ if i == 0:
+     if t < 4:
+         return 131 + 69 * round(t)
+     elif t < 8:
+         return 615 + 69 * round(t - 4)
+     elif t < 12:
+         return 95 + 69 * round(t - 8)
+     else:
+         return 648 + 69 * round(t - 12)
+ elif i == 2:
+     return 484
+ elif t < 8:
+     return round(375 + Holes2("Fount_SpaceXY", 0, 2))
+ else:
+     return round(389 + Holes2("Fount_SpaceXY", 0, 2))
```

### `FountainBar_DoWeHave`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then if Holes("CavernsOwned", 0, 0) >= 15 then 1 else 0 else if t == 1
-     then if Holes2("Fountain_BonTOT", 1, 10) >= 1 then 1 else 0
-     else if Holes2("Fountain_BonTOT", 2, 12) >= 1 then 1 else 0
+ if t == 0:
+     return if Holes("CavernsOwned", 0, 0) >= 15 then 1 else 0
+ elif t == 1:
+     return if Holes2("Fountain_BonTOT", 1, 10) >= 1 then 1 else 0
+ elif Holes2("Fountain_BonTOT", 2, 12) >= 1:
+     return 1
+ else:
+     return 0
```

### `Fountain_BonTOT`

- **Added** `temp = cache.DNSM`
- **Added** `temp =`
- **Removed** `= r`
- **Retuned** `_  ->  index`

### `Fountain_UpgUnlocked`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if CustomLists.HoleFountUPG[floor(t)][floor(i)][1] == -1
-     or save.Holes[31][floor(t)][floor(CustomLists.HoleFountUPG[floor(t)][floor(i)][1])] >= 10 or t == 0 and (i == 14 or i == 2)
-     and save.Holes[31][floor(t)][floor(CustomLists.HoleFountUPG[floor(t)][floor(i)][1])] >= 1 then 1 else 0
+ HoleFountUPG_entry = CustomLists.HoleFountUPG[floor(t)][floor(i)][1]
+ return if HoleFountUPG_entry == -1
+     or save.Holes[31][floor(t)][floor(HoleFountUPG_entry)] >= 10 or t == 0 and (i == 14 or i == 2)
+     and save.Holes[31][floor(t)][floor(HoleFountUPG_entry)] >= 1 then 1 else 0
```

### `GambitBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "Tutorial" in getCurrentSceneName()
-     or Holes("GambitPts", 777, 0) < Holes("GambitPtsREQ", t, 0) then 0 else if t == 0
-     then max(
+ if "Tutorial" in getCurrentSceneName()
+     or Holes("GambitPts", 777, 0) < Holes("GambitPtsREQ", t, 0):
+     return 0
+ elif t == 0:
+     return max(
          1,
          ceil(
              Log2(Holes("GambitPts", 777, 0)) - 8
              + (getLOG(Holes("GambitPts", 777, 0)) - 1)
          )
      )
-     else if str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[1] == 1
-     then str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[0]
+ elif str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[1] == 1:
+     return str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[0]
          * getLOG(Holes("GambitPts", 777, 0))
-     else str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[0]
+ else:
+     return str(CustomLists.HolesInfo[71 = GambitBonuses][floor(t)]).split("|")[0]
```

### `GambitPts`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 99
-     then Holes("GambitPts", 0, 0) + (Holes("GambitPts", 1, 0) + (Holes("GambitPts", 2, 0) + (Holes("GambitPts", 3, 0) + (Holes("GambitPts", 4, 0) + Holes("GambitPts", 5, 0))))) else if t == 777
-     then Holes("GambitPts", 99, 0)
-     * Holes("GambitPTSmulti", 0, 0) else if t == 0 then 100
-     * (
-         save.Holes[11][round(t + 65)]
-         + 3 * floor(save.Holes[11][round(t + 65)] / 10)
-         + 10 * floor(save.Holes[11][round(t + 65)] / 60)
-     ) else 200
+ if t == 99:
+     return Holes("GambitPts", 0, 0) + (Holes("GambitPts", 1, 0) + (Holes("GambitPts", 2, 0) + (Holes("GambitPts", 3, 0) + (Holes("GambitPts", 4, 0) + Holes("GambitPts", 5, 0)))))
+ elif t == 777:
+     return Holes("GambitPts", 99, 0)
+         * Holes("GambitPTSmulti", 0, 0)
+ elif t == 0:
+     return 100
          * (
              save.Holes[11][round(t + 65)]
              + 3 * floor(save.Holes[11][round(t + 65)] / 10)
              + 10 * floor(save.Holes[11][round(t + 65)] / 60)
          )
+ else:
+     return 200
+         * (
+             save.Holes[11][round(t + 65)]
+             + 3 * floor(save.Holes[11][round(t + 65)] / 10)
+             + 10 * floor(save.Holes[11][round(t + 65)] / 60)
+         )
```

### `JarRupieTypeGiven`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then if save.Holes[9][21] >= 1000 then randomInt(0, 2)
-     else if save.Holes[9][20] >= 100 then randomInt(0, 1) else 0 else if t == 3
-     then if save.Holes[9][24] >= 500000 then randomInt(3, 5)
-     else if save.Holes[9][23] >= 10000 then randomInt(3, 4) else 3 else if t == 5 then 10 else if t == 6
-     then if save.Holes[9][27] >= 50000000 then randomInt(6, 8)
-     else if save.Holes[9][26] >= 6000000 then randomInt(6, 7) else 6 else if t == 8 then 11 else 9
+ if t == 0:
+     return if save.Holes[9][21] >= 1000 then randomInt(0, 2)
+         else if save.Holes[9][20] >= 100 then randomInt(0, 1) else 0
+ elif t == 3:
+     return if save.Holes[9][24] >= 500000 then randomInt(3, 5)
+         else if save.Holes[9][23] >= 10000 then randomInt(3, 4) else 3
+ elif t == 5:
+     return 10
+ elif t == 6:
+     return if save.Holes[9][27] >= 50000000 then randomInt(6, 8)
+         else if save.Holes[9][26] >= 6000000 then randomInt(6, 7) else 6
+ elif t == 8:
+     return 11
+ else:
+     return 9
```

### `LeastOpalsInVillager`

- **Retuned** `cache.DNSM.holzLestOpz  ->  r`
- **Added** `cache.DNSM.holzLestOpz = r`

### `StudyBolaiaBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "Tutorial" in getCurrentSceneName() then 0 else if i == 99
-     then if save.Holes[26][floor(t)] >= 1 then 1 else 0 else if t == 9
-     then if save.Holes[26][floor(t)] >= 1
+ if "Tutorial" in getCurrentSceneName():
+     return 0
+ elif i == 99:
+     return if save.Holes[26][floor(t)] >= 1 then 1 else 0
+ elif t == 9:
+     return if save.Holes[26][floor(t)] >= 1
          then 50 + save.Holes[26][floor(t)]
-     * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)] else 0 else if t == 3
-     then if save.Holes[26][floor(t)] >= 1
+         * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)] else 0
+ elif t == 3:
+     return if save.Holes[26][floor(t)] >= 1
          then min(
              32, 12
              + save.Holes[26][floor(t)]
              * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)]
          ) else 0
-     else save.Holes[26][floor(t)]
+ else:
+     return save.Holes[26][floor(t)]
          * CustomLists.HolesInfo[70 = StudyBolaiaBonuses][floor(t)]
```
