# GamingStatType

1.20b → 1.20c. *6 changed.*

### `FertilizerUpgCosts`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then (
+ if t == 0:
+     return (
          1
          + 3 * save.Gaming[1]
          + pow(save.Gaming[1], 2)
      )
          * pow(
              min(1.25, max(1.13, 1 + FirebaseStorage.getServerVarLoad("GamingFertCostExpA") / 1000))
              + max(
                  0,
                  min(
                      0.15, 0.18
                      * (save.Gaming[1] - 50)
                      / (save.Gaming[1] + 100)
                  )
              ),
              save.Gaming[1]
-     ) else if t == 1
-     then (
+         )
+ elif t == 1:
+     return (
          2
          + 5 * save.Gaming[2]
          + pow(save.Gaming[2], 2)
      )
-     * pow(1.22, save.Gaming[2]) else if t == 2
-     then if save.Gaming[3] < 11
+         * pow(1.22, save.Gaming[2])
+ elif t == 2:
+     return if save.Gaming[3] < 11
          then (
              25
              * (save.Gaming[3] + 1)
              + pow(save.Gaming[3] + 1, 3)
          )
          * pow(
              5 + 3.7
              * save.Gaming[3],
              save.Gaming[3]
          ) else 9999
-     * pow(10, 39 + 2 * save.Gaming[3]) else 69420
+         * pow(10, 39 + 2 * save.Gaming[3])
+ else:
+     return 69420
```

### `LogCoordX`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t > 98 then round(45 + 44.55 * (i - 15 * floor(i / 15))) else if t > 84 or t > 72 then round(45 + 47.92 * (i - 14 * floor(i / 14))) else if t > 66 then round(45 + 56.7 * (i - 12 * floor(i / 12))) else round(53 + 60 * (i - 11 * floor(i / 11)))
+ if t > 98:
+     return round(45 + 44.55 * (i - 15 * floor(i / 15)))
+ elif t > 84
+     or t > 72:
+     return round(45 + 47.92 * (i - 14 * floor(i / 14)))
+ elif t > 66:
+     return round(45 + 56.7 * (i - 12 * floor(i / 12)))
+ else:
+     return round(53 + 60 * (i - 11 * floor(i / 11)))
```

### `LogCoordY`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t > 98 then round(92 + 50 * floor(i / 15)) else if t > 84 then round(92 + 50 * floor(i / 14)) else if t > 72 then round(92 + 60 * floor(i / 14)) else if t > 66 then round(92 + 60 * floor(i / 12)) else round(92 + 60 * floor(i / 11))
+ if t > 98:
+     return round(92 + 50 * floor(i / 15))
+ elif t > 84:
+     return round(92 + 50 * floor(i / 14))
+ elif t > 72:
+     return round(92 + 60 * floor(i / 14))
+ elif t > 66:
+     return round(92 + 60 * floor(i / 12))
+ else:
+     return round(92 + 60 * floor(i / 11))
```

### `PaletteBonus`

- **Removed** `i = [] cache.DNSM = i`
- **Removed** `i`
- **Retuned** `r  ->  index`

### `SnailStuff`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then if save.GamingSprout[32][1] > 24
+ if t == 0:
+     return if save.GamingSprout[32][1] > 24
          then min(
              1,
              (1 - 0.6 * pow(save.GamingSprout[32][1] - 24, 0.16))
… 13 unchanged lines
                  * save.GamingSprout[32][2]
                  / (25 + save.GamingSprout[32][2]) / 100
              )
-     ) else if t == 1
-     then if save.GamingSprout[32][1] > 24
+         )
+ elif t == 1:
+     return if save.GamingSprout[32][1] > 24
          then max(
              0,
              (pow(save.GamingSprout[32][1] + -24, 0.19) - 0.9)
… 11 unchanged lines
                  * save.GamingSprout[32][2]
                  / (100 + save.GamingSprout[32][2]) / 100
              )
-     ) else if t == 2
-     then pow(2, max(0, min(25, save.GamingSprout[32][1])))
-     * pow(1.5, max(0, min(25, save.GamingSprout[32][1] - 25))) else if t == 3
-     then if save.GamingSprout[32][1] < 25
-     or GamingStatType("MaxSnailLV", 0, 0) == 25 then round(3 - 2 * i) else round(5 + 25 * i) else 0
+         )
+ elif t == 2:
+     return pow(2, max(0, min(25, save.GamingSprout[32][1])))
+         * pow(1.5, max(0, min(25, save.GamingSprout[32][1] - 25)))
+ elif t == 3:
+     return if save.GamingSprout[32][1] < 25
+         or GamingStatType("MaxSnailLV", 0, 0) == 25 then round(3 - 2 * i) else round(5 + 25 * i)
+ else:
+     return 0
```

### `SproutValueTOTAL`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.SproutzEvo = 3
  cache.DNSM.SproutzVal = 1
  if save.GamingSprout[floor(t)][1] == 3:
      cache.DNSM.SproutzEvo += 1
  if save.GamingSprout[floor(t)][1] == 2:
      cache.DNSM.SproutzVal = 3
- elif (save.GamingSprout[floor(t)][1] == 5):
+ elif save.GamingSprout[floor(t)][1] == 5:
      cache.DNSM.SproutzVal = 2
- elif (save.GamingSprout[floor(t)][1] == 7):
+ elif save.GamingSprout[floor(t)][1] == 7:
      cache.DNSM.SproutzVal = 7
- elif (save.GamingSprout[floor(t)][1] == 8):
+ elif save.GamingSprout[floor(t)][1] == 8:
      cache.DNSM.SproutzVal = 1
-     s = 0
-     for (s < 7 and (r = s++
-     randomFloat() < 0.7 - 0.08 * r)):
-         cache.DNSM.SproutzVal = pow(2, r + 1)
+     for index in range(7):
+         if randomFloat() >= 0.7 - 0.08 * index:
+             break
+         cache.DNSM.SproutzVal = pow(2, index + 1)
  cache.DNSM.SproutzDNz = 1
- if len(n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO) > 131
+ if len(save.PixelHelperActor[23].ActorEvents_577._GenINFO) > 131
      and GamingStatType("SuperBitType", 0, 0) == 1:
-     cache.DNSM.SproutzDNz = pow(1.03, n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[131])
+     cache.DNSM.SproutzDNz = pow(1.03, save.PixelHelperActor[23].ActorEvents_577._GenINFO[131])
  return GamingStatType("SproutValueBase", 0, 0)
      * GamingStatType("SproutValueNonPlantMulti", 0, 0)
      * cache.DNSM.SproutzVal
      * pow(
          cache.DNSM.SproutzEvo,
          save.GamingSprout[floor(t)][3]
      )
      * (1 / (1 + 2 * save.GamingSprout[29][1]))
      * cache.DNSM.SproutzDNz
```
