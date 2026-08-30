# Holes

1.20b → 1.20c. *14 changed.*

### `AmpDebuff`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then (5000 + 800 * save.Holes[12][0])
-     * pow(1.25, save.Holes[12][0]) else if t == 1
-     then (6000 + 4000 * save.Holes[12][1])
-     * pow(1.3, save.Holes[12][1]) else if t == 2 then 5
-     * save.Holes[12][2] else if t == 3
-     then (1 + save.Holes[12][3])
-     * pow(1.05, save.Holes[12][3]) else if t == 4
-     then (1 + save.Holes[12][4])
-     * pow(1.07, save.Holes[12][4]) else if t == 5
-     then 1 + save.Holes[12][5] else if t == 6 then 4
-     * save.Holes[12][6]
-     else save.Holes[12][7] / 10
+ if t == 0:
+     return (5000 + 800 * save.Holes[12][0])
+         * pow(1.25, save.Holes[12][0])
+ elif t == 1:
+     return (6000 + 4000 * save.Holes[12][1])
+         * pow(1.3, save.Holes[12][1])
+ elif t == 2:
+     return 5 * save.Holes[12][2]
+ elif t == 3:
+     return (1 + save.Holes[12][3])
+         * pow(1.05, save.Holes[12][3])
+ elif t == 4:
+     return (1 + save.Holes[12][4])
+         * pow(1.07, save.Holes[12][4])
+ elif t == 5:
+     return 1 + save.Holes[12][5]
+ elif t == 6:
+     return 4 * save.Holes[12][6]
+ else:
+     return save.Holes[12][7] / 10
```

### `AmpStoneMAX`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 2 then 20 else if t == 4 then 30 else if t == 5 then 20 else if t == 6 then 24 else if t == 7 then 40 else 100
+ if t == 2:
+     return 20
+ elif t == 4:
+     return 30
+ elif t == 5:
+     return 20
+ elif t == 6:
+     return 24
+ elif t == 7:
+     return 40
+ else:
+     return 100
```

### `B_UPG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (len(save.Holes) == 0
-     or save.Holes[13][floor(t)] == 0):
+ if len(save.Holes) == 0
+     or save.Holes[13][floor(t)] == 0:
      return 0
- if (t == 14):
+ if t == 14:
      if cache.DNSM.HoleozDNb14 is not set:
          cache.DNSM.HoleozDNb14 = 0
-         for s in range(10):
-             cache.DNSM.HoleozDNb14 += save.Holes[8][s]
+         for index in range(10):
+             cache.DNSM.HoleozDNb14 += save.Holes[8][index]
          cache.DNSM.HoleozDNb14 *= (20 + Holes("StudyBolaiaBonuses", 0, 0))
      return cache.DNSM.HoleozDNb14
- if (t == 45):
+ if t == 45:
      if cache.DNSM.HoleozDNb45 is not set:
          cache.DNSM.HoleozDNb45 = 0
-         for s in range(len(save.Holes[16])):
-             cache.DNSM.HoleozDNb45 += save.Holes[16][s]
+         for index2 in range(len(save.Holes[16])):
+             cache.DNSM.HoleozDNb45 += save.Holes[16][index2]
      return max(1, pow(1.1, floor(cache.DNSM.HoleozDNb45 / 25)))
- return if t == 46 then 5
-     * save.Holes[11][26] else if t == 47 then 25
-     * save.Holes[11][26] else if t == 48 then 10
-     * save.Holes[11][26] else if t == 49 then i
+ if t == 46:
+     return 5 * save.Holes[11][26]
+ elif t == 47:
+     return 25 * save.Holes[11][26]
+ elif t == 48:
+     return 10 * save.Holes[11][26]
+ elif t == 49:
+     return i
          * (
              save.Holes[11][1]
              + save.Holes[11][3] * Holes("B_UPG", 50, 1)
              + save.Holes[11][5] * Holes("B_UPG", 79, 1)
              + save.Holes[11][7] * Holes("B_UPG", 98, 1)
-     ) else if t == 52 then 60
-     * floor(getLOG(save.Holes[9][0])) else if t == 53 then 4
-     * floor(getLOG(save.Holes[9][13])) else if t == 54
-     then pow(1.2, floor(getLOG(save.Holes[9][15]))) else if t == 55 then 10
-     * floor(getLOG(save.Holes[9][11])) else if t == 56
-     then pow(1.3, floor(getLOG(save.Holes[9][2]))) else if t == 57 then 20
-     * floor(getLOG(save.Holes[9][1])) else if t == 58 then 5
-     * getLOG(save.Holes[11][32]) else if t == 59
-     then (
+         )
+ elif t == 52:
+     return 60 * floor(getLOG(save.Holes[9][0]))
+ elif t == 53:
+     return 4 * floor(getLOG(save.Holes[9][13]))
+ elif t == 54:
+     return pow(1.2, floor(getLOG(save.Holes[9][15])))
+ elif t == 55:
+     return 10 * floor(getLOG(save.Holes[9][11]))
+ elif t == 56:
+     return pow(1.3, floor(getLOG(save.Holes[9][2])))
+ elif t == 57:
+     return 20 * floor(getLOG(save.Holes[9][1]))
+ elif t == 58:
+     return 5 * getLOG(save.Holes[11][32])
+ elif t == 59:
+     return (
          save.Holes[11][33]
          + save.Holes[11][34]
          + save.Holes[11][35]
          + save.Holes[11][36]
-     ) / 100 * 10 else if t == 82 or t == 83 or t == 84 then i
-     * save.Holes[11][55] else i
+     ) / 100 * 10
+ elif t == 82
+     or t == 83
+     or t == 84:
+     return i * save.Holes[11][55]
+ else:
+     return i
```

### `BellEXPreq`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then (5 + 3 * save.Holes[18][1])
-     * pow(1.05, save.Holes[18][1]) else if t == 1
-     then (
+ if t == 0:
+     return (5 + 3 * save.Holes[18][1])
+         * pow(1.05, save.Holes[18][1])
+ elif t == 1:
+     return (
          10
          + 10 * save.Holes[18][3]
          + pow(save.Holes[18][3], 2.5)
      )
-     * pow(1.75, save.Holes[18][3]) else if t == 2 then 100
-     * pow(3, save.Holes[18][5]) else 25
+         * pow(1.75, save.Holes[18][3])
+ elif t == 2:
+     return 100 * pow(3, save.Holes[18][5])
+ else:
+     return 25
```

### `BellExpPerHR`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then 10
+ if t == 0:
+     return 10
          * (1 + Holes("MonumentROGbonuses", 0, 7) / 100)
          * (1 + Holes("MeasurementBonusTOTAL", 2, 0) / 100)
          * (
              1
              + (
                  Holes("BellMethodsQTY", 0, 0)
                  + Holes("BellMethodsQTY", 2, 0)
                  + Holes("BellMethodsQTY", 4, 0)
                  + Holes("BellMethodsQTY", 5, 0)
              ) / 100
          )
          * (1 + Holes("JarCollectibleBonus", 11, 0) / 100)
-     * (1 + Holes("JarCollectibleBonus", 36, 0) / 100) else if t == 1 then 10
+         * (1 + Holes("JarCollectibleBonus", 36, 0) / 100)
+ elif t == 1:
+     return 10
          * (1 + Holes("MonumentROGbonuses", 0, 7) / 100)
          * (1 + Holes("MeasurementBonusTOTAL", 2, 0) / 100)
-     * (1 + Holes("BellMethodsQTY", 3, 0) / 100) else if t == 2 then 10
-     * (1 + Holes("BellMethodsQTY", 1, 0) / 100) else 10
+         * (1 + Holes("BellMethodsQTY", 3, 0) / 100)
+ elif t == 2:
+     return 10 * (1 + Holes("BellMethodsQTY", 1, 0) / 100)
+ else:
+     return 10
```

### `BuildCost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "1" == CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][4]
-     then max(0.01, pow(0.85, save.Holes[21][5]))
+ if "1" == CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][4]:
+     return max(0.01, pow(0.85, save.Holes[21][5]))
          * CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][3]
-     else if CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][2] < 10 then 50
-     * max(0.01, pow(0.85, save.Holes[21][5]))
-     * pow(1.28, t + floor(t / 2.7))
-     else if CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][2] < 20 then 50
-     * max(0.01, pow(0.85, save.Holes[21][5])) * pow(1.28, t - 16 + floor((t - 16) / 2.7)) * pow(1.23, min(max(0, (t - 16) / 2), 14)) else 40
-     * max(0.01, pow(0.85, save.Holes[21][5])) * pow(1.34, t - 54 + floor((t - 54) / 2.7)) * pow(1.26, min(max(0, (t - 54) / 2), 14))
+ elif CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][2] < 10:
+     return 50 * max(0.01, pow(0.85, save.Holes[21][5])) * pow(1.28, t + floor(t / 2.7))
+ elif CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(t)])][2] < 20:
+     return 50 * max(0.01, pow(0.85, save.Holes[21][5])) * pow(1.28, t - 16 + floor((t - 16) / 2.7)) * pow(1.23, min(max(0, (t - 16) / 2), 14))
+ else:
+     return 40 * max(0.01, pow(0.85, save.Holes[21][5])) * pow(1.34, t - 54 + floor((t - 54) / 2.7)) * pow(1.26, min(max(0, (t - 54) / 2), 14))
```

### `JarExtraUI`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 1
-     then if save.Holes[11][37] >= 2 then 1 else 0
-     else if t == 2 and Holes("B_UPG", 75, 1) >= 1 then 1 else 0
+ if t == 1:
+     return if save.Holes[11][37] >= 2 then 1 else 0
+ elif t == 2
+     and Holes("B_UPG", 75, 1) >= 1:
+     return 1
+ else:
+     return 0
```

### `JarPosition`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t == 0):
+ if t == 0:
      cache.DNSM.HoleozDN = randomInt(90, 810)
-     for (cache.DNSM.HoleozDN > 492
-         and cache.DNSM.HoleozDN < 607):
+     while cache.DNSM.HoleozDN > 492
+         and cache.DNSM.HoleozDN < 607:
          cache.DNSM.HoleozDN = randomInt(90, 810)
      return cache.DNSM.HoleozDN
- return if t == 1 then if i > 366 and i < 537 then randomInt(323, 330) else randomInt(312, 330) else if t == 2 then 484 else 0
+ if t == 1:
+     return if i > 366 and i < 537 then randomInt(323, 330) else randomInt(312, 330)
+ elif t == 2:
+     return 484
+ else:
+     return 0
```

### `LampBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 99 then 25 * save.Holes[21][7] * (1 + Thingies("ZenithMarketBonus", 2, 0) / 100) else (cache.DNSM.HoleozDT = "25,10,8;15,40,10;20,35,12;5,1,1;2,2,2"
- str(str(cache.DNSM.HoleozDT).split(";")[floor(t)]).split(",")[floor(i)] * save.Holes[21][floor(min(11, round(4 + 2 * t)))] * (1 + Thingies("ZenithMarketBonus", 2, 0) / 100))
+ if t == 99:
+     return 25
+         * save.Holes[21][7]
+         * (1 + Thingies("ZenithMarketBonus", 2, 0) / 100)
+ else:
+     cache.DNSM.HoleozDT = "25,10,8;15,40,10;20,35,12;5,1,1;2,2,2"
+     return str(str(cache.DNSM.HoleozDT).split(";")[floor(t)]).split(",")[floor(i)]
+         * save.Holes[21][floor(min(11, round(4 + 2 * t)))]
+         * (1 + Thingies("ZenithMarketBonus", 2, 0) / 100)
```

### `LampWishCost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then if save.Holes[21][floor(t)] < 11
+ if t == 0:
+     return if save.Holes[21][floor(t)] < 11
          then floor(
              1
              + 2 * save.Holes[21][floor(t)]
              + pow(save.Holes[21][floor(t)], 2)
-     ) else 999999 else if t == 2
-     then floor(
+         ) else 999999
+ elif t == 2:
+     return floor(
          1
          + 2 * save.Holes[21][floor(t)]
          + pow(save.Holes[21][floor(t)], 1.7)
      )
-     else floor(
+ else:
+     return floor(
          save.Holes[21][floor(t)]
          * CustomLists.LampWishes[floor(t)][2]
          + CustomLists.LampWishes[floor(t)][1]
      )
```

### `MeasurementQTYfound`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t == 0):
+ if t == 0:
      cache.DNSM.HoleozDNm = save.Holes[11][28]
      return if i == 99
          then getLOG(cache.DNSM.HoleozDNm)
          else cache.DNSM.HoleozDNm
- if (t == 1):
+ if t == 1:
      cache.DNSM.HoleozDNm = len(save.FarmCrop)
      return if i == 99 then cache.DNSM.HoleozDNm
          / 14 else cache.DNSM.HoleozDNm
- if (t == 2):
-     return if cache.DNSM.TomeQTY is set then (cache.DNSM = cache.DNSM
+ if t == 2:
+     if cache.DNSM.TomeQTY is set:
          cache.DNSM.HoleozDNm = cache.DNSM.TomeQTY[5]
-     if i == 99:
-         cache.DNSM.HoleozDNm / 500
+         return if i == 99 then cache.DNSM.HoleozDNm
+             / 500 else cache.DNSM.HoleozDNm
      else:
-         cache.DNSM.HoleozDNm) else 0
- if (t == 3):
-     cache.DNSM.HoleozDNm = n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
+         return 0
+ if t == 3:
+     cache.DNSM.HoleozDNm = save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
      return if i == 99 then cache.DNSM.HoleozDNm
          / 2500 else cache.DNSM.HoleozDNm
- if (t == 4):
-     return if cache.DNSM.TomeQTY is set then (cache.DNSM = cache.DNSM
+ if t == 4:
+     if cache.DNSM.TomeQTY is set:
          cache.DNSM.HoleozDNm = cache.DNSM.TomeQTY[11]
-     if i == 99:
-         cache.DNSM.HoleozDNm
-             / 5000 + max(0, cache.DNSM.HoleozDNm - 18000) / 1500
+         return if i == 99 then cache.DNSM.HoleozDNm
+             / 5000 + max(0, cache.DNSM.HoleozDNm - 18000)
+             / 1500 else cache.DNSM.HoleozDNm
      else:
-         cache.DNSM.HoleozDNm) else 0
- if (t == 5):
          return 0
- if (t == 6):
+ if t == 5:
+     return 0
+ if t == 6:
      cache.DNSM.HoleozDNm = WorkbenchStuff("OverkillQTY", 0, 0) + (WorkbenchStuff("OverkillQTY", 1, 0) + (WorkbenchStuff("OverkillQTY", 2, 0) + (WorkbenchStuff("OverkillQTY", 3, 0) + (WorkbenchStuff("OverkillQTY", 4, 0) + (WorkbenchStuff("OverkillQTY", 5, 0) + WorkbenchStuff("OverkillQTY", 6, 0))))))
      return if i == 99 then cache.DNSM.HoleozDNm
          / 125 else cache.DNSM.HoleozDNm
- if (t == 7):
+ if t == 7:
      cache.DNSM.HoleozDNm = save.Tasks[0][1][0]
      return if i == 99 then getLOG(cache.DNSM.HoleozDNm)
          / 2 else cache.DNSM.HoleozDNm
- if (t == 8):
+ if t == 8:
      cache.DNSM.HoleozDNm = len(save.Cards[1])
      return if i == 99 then cache.DNSM.HoleozDNm
          / 150 else cache.DNSM.HoleozDNm
- if (t == 9):
+ if t == 9:
      cache.DNSM.HoleozDNm = 0
-     for s in range(len(save.Holes[26])):
-         cache.DNSM.HoleozDNm += save.Holes[26][s]
+     for index in range(len(save.Holes[26])):
+         cache.DNSM.HoleozDNm += save.Holes[26][index]
      return if i == 99 then cache.DNSM.HoleozDNm
          / 6 else cache.DNSM.HoleozDNm
- return if t == 10 then (e = cache.DNSM
- e.HoleozDNm = save.Holes[11][63]
- if i == 99:
-     max(0, getLOG(cache.DNSM.HoleozDNm) - 2)
+ if t == 10:
+     cache.DNSM.HoleozDNm = save.Holes[11][63]
+     return if i == 99
+         then max(0, getLOG(cache.DNSM.HoleozDNm) - 2)
+         else cache.DNSM.HoleozDNm
  else:
-     cache.DNSM.HoleozDNm) else 0
+     return 0
```

### `MonumentROGbonuses`

- **Added** `HolesInfo_entry = CustomLists.HolesInfo[37 = MonumentROGbonuses][round(10 * t + i)]`
- **Retuned** `CustomLists.HolesInfo[37 = MonumentROGbonuses][round(10 * t + i)]  ->  HolesInfo_entry`

### `VillagerExpREQ`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if Holes("VillagerLV", t, 0) == 1 and t == 0 then 5 else if t == 0 then 10
+ if Holes("VillagerLV", t, 0) == 1
+     and t == 0:
+     return 5
+ elif t == 0:
+     return 10
          * (
              (10 + 7 * pow(Holes("VillagerLV", t, 0), 2.1))
              * pow(2.1, Holes("VillagerLV", t, 0))
              * (1 + 0.75 * max(0, Holes("VillagerLV", t, 0) - 4))
              * pow(
                  3.4,
                  min(1, max(0, floor((100000 + save.DoOnceREAL) / 100247.3)))
                  * max(0, Holes("VillagerLV", t, 0) - 12)
              ) - 1.5
-     ) else if t == 1 then 30
+         )
+ elif t == 1:
+     return 30
          * (10 + 6 * pow(Holes("VillagerLV", t, 0), 1.8))
-     * pow(1.57, Holes("VillagerLV", t, 0)) else if t == 2 then 50
+         * pow(1.57, Holes("VillagerLV", t, 0))
+ elif t == 2:
+     return 50
          * (10 + 5 * pow(Holes("VillagerLV", t, 0), 1.7))
-     * pow(1.4, Holes("VillagerLV", t, 0)) else if t == 3 then 120
+         * pow(1.4, Holes("VillagerLV", t, 0))
+ elif t == 3:
+     return 120
          * (30 + 10 * pow(Holes("VillagerLV", t, 0), 2))
-     * pow(2, Holes("VillagerLV", t, 0)) else if t == 4 then 500
+         * pow(2, Holes("VillagerLV", t, 0))
+ elif t == 4:
+     return 500
          * (10 + 5 * pow(Holes("VillagerLV", t, 0), 1.3))
-     * pow(1.13, Holes("VillagerLV", t, 0)) else 10 * pow(10, 20)
+         * pow(1.13, Holes("VillagerLV", t, 0))
+ else:
+     return 10 * pow(10, 20)
```

### `WellOpal_cost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.HoleozWellOpz = (
      1
      + 3 * save.Holes[11][9]
      + pow(save.Holes[11][9], 2)
  )
      * pow(
          3.5
          + save.Holes[11][9] / 10,
          save.Holes[11][9]
      )
- return if cache.DNSM.HoleozWellOpz < 1000000000
-     then if save.Holes[11][9] == 1 then 6
+ if cache.DNSM.HoleozWellOpz < 1000000000:
+     return if save.Holes[11][9] == 1 then 6
          else if save.Holes[11][9] == 2 then 60
          else floor(cache.DNSM.HoleozWellOpz)
-     else cache.DNSM.HoleozWellOpz
+ else:
+     return cache.DNSM.HoleozWellOpz
```
