# Dreamstuff

1.20b → 1.20c. *2 changed.*

### `CloudsTask`

- **Retuned** `cache.DNSM.DreamDL  ->  cache.DNSM n = [] i.DreamDL`

### `UpgMaxLV`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 3
-     then round(
+ if t == 3:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + 3 * Dreamstuff("CloudBonus", 6)
          + 4 * Dreamstuff("CloudBonus", 15)
-     ) else if t == 4
-     then round(
+     )
+ elif t == 4:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 10 * GamingStatType("SuperBitType", 35, 0)
… 1 unchanged lines
          + 10 * Dreamstuff("CloudBonus", 18)
          + 10 * Dreamstuff("CloudBonus", 34)
          + 10 * Dreamstuff("CloudBonus", 39)
-     ) else if t == 5
-     then round(
+     )
+ elif t == 5:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 10 * GamingStatType("SuperBitType", 35, 0)
          + 6 * Dreamstuff("CloudBonus", 32)
-     ) else if t == 8
-     then round(
+     )
+ elif t == 8:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 10 * GamingStatType("SuperBitType", 35, 0)
          + 5 * Dreamstuff("CloudBonus", 21)
          + 10 * Dreamstuff("CloudBonus", 26)
-     ) else if t == 9
-     then round(
+     )
+ elif t == 9:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 10 * GamingStatType("SuperBitType", 35, 0)
          + 4 * Dreamstuff("CloudBonus", 25)
-     ) else if t == 10
-     then round(
+     )
+ elif t == 10:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 10 * GamingStatType("SuperBitType", 35, 0)
          + 4 * Dreamstuff("CloudBonus", 30)
-     ) else if t == 11
-     then round(
+     )
+ elif t == 11:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 10 * GamingStatType("SuperBitType", 35, 0)
          + 15 * Dreamstuff("CloudBonus", 35)
-     ) else if t == 7
-     then round(
+     )
+ elif t == 7:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 10 * GamingStatType("SuperBitType", 35, 0)
-     ) else if t == 12
-     then round(
+     )
+ elif t == 12:
+     return round(
          CustomLists.DreamUpg[floor(t)][2]
          + Summoning("WinBonus", 24, 0)
          + 5 * Dreamstuff("CloudBonus", 37)
… 7 unchanged lines
          + 7 * Dreamstuff("CloudBonus", 64)
          + 8 * Dreamstuff("CloudBonus", 75)
      )
-     else round(CustomLists.DreamUpg[floor(t)][2])
+ else:
+     return round(CustomLists.DreamUpg[floor(t)][2])
```
