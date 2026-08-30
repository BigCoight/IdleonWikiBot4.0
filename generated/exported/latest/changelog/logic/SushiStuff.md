# SushiStuff

1.20b → 1.20c. *6 changed.*

### `FireplaceEffect`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then SushiStuff("FireplaceEffect", 99, 0) else if t == 1 then 150
-     * SushiStuff("FireplaceEffect", 99, 0) else if t == 2 then 20
-     * SushiStuff("FireplaceEffect", 99, 0) else if t == 3 then 100
-     * SushiStuff("FireplaceEffect", 99, 0) else if t == 99
-     then (1 + SushiStuff("KnowledgeBonusTOT", 9, 0) / 100)
-     * (1 + SushiStuff("FireplaceSparkMulti", 0, 0) / 100) else 0
+ if t == 0:
+     return SushiStuff("FireplaceEffect", 99, 0)
+ elif t == 1:
+     return 150 * SushiStuff("FireplaceEffect", 99, 0)
+ elif t == 2:
+     return 20 * SushiStuff("FireplaceEffect", 99, 0)
+ elif t == 3:
+     return 100 * SushiStuff("FireplaceEffect", 99, 0)
+ elif t == 99:
+     return (1 + SushiStuff("KnowledgeBonusTOT", 9, 0) / 100)
+         * (1 + SushiStuff("FireplaceSparkMulti", 0, 0) / 100)
+ else:
+     return 0
```

### `KnowledgeBonusSpecific`

- **Removed** `= KnowledgeBonusTOT`

### `KnowledgeBonusTOT`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ e = cache.DNSM
  if cache.DNSM.KNWLG_sushtot is not set
      or i == -1:
      n = []
-     cache.DNSM = n
      cache.DNSM.KNWLG_sushtot = n
      i = 0
-     for (i < len(CustomLists.Research[34 = KnowledgeBonusTOT])):
-         i++
+     while i < len(CustomLists.Research[34]):
+         i += 1
          cache.DNSM.KNWLG_sushtot.push(0)
      for n in range(round(SushiStuff("MaxTier", 0, 0) + 1)):
-         cache.DNSM.KNWLG_sushtot[floor(CustomLists.Research[33 = KnowledgeBonusTOT][n])] += SushiStuff("KnowledgeBonusSpecific", n, 0)
+         cache.DNSM.KNWLG_sushtot[floor(CustomLists.Research[33][n])] += SushiStuff("KnowledgeBonusSpecific", n, 0)
  return cache.DNSM.KNWLG_sushtot[floor(t)]
```

### `SlotEffect`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 1 then 50
-     * SushiStuff("SlotEffect", 99, 0) else if t == 2 then 0.2
-     * SushiStuff("SlotEffect", 99, 0) else if t == 3
-     then SushiStuff("SlotEffect", 99, 0) else if t == 99
-     then 1 + SushiStuff("KnowledgeBonusTOT", 8, 0) / 100 else 0
+ if t == 1:
+     return 50 * SushiStuff("SlotEffect", 99, 0)
+ elif t == 2:
+     return 0.2 * SushiStuff("SlotEffect", 99, 0)
+ elif t == 3:
+     return SushiStuff("SlotEffect", 99, 0)
+ elif t == 99:
+     return 1 + SushiStuff("KnowledgeBonusTOT", 8, 0) / 100
+ else:
+     return 0
```

### `UniqueSushi`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ e = cache.DNSM
  if cache.DNSM.UNQ_sushi is not set
      or t == -1:
-     i = 0
      cache.DNSM.UNQ_sushi = 0
-     for (i < round(SushiStuff("MaxTier", 0, 0) + 1) and (n = i++
-     save.Sushi[5][n] >= 0)):
-         cache.DNSM.UNQ_sushi = n + 1
+     for index in range(round(SushiStuff("MaxTier", 0, 0) + 1)):
+         if save.Sushi[5][index] < 0:
+             break
+         cache.DNSM.UNQ_sushi = index + 1
  return round(cache.DNSM.UNQ_sushi)
```

### `isButtonUnlocked`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0
-     then if SushiStuff("UpgradeQTY", 42, 0) > 0 then 1 else 0 else if t == 1
-     then if SushiStuff("UpgradeQTY", 17, 0) > 0 then 1 else 0 else if t == 2
-     then if SushiStuff("UpgradeQTY", 18, 0) > 0 then 1 else 0
-     else if SushiStuff("UpgradeQTY", 19, 0) > 0 then 1 else 0
+ if t == 0:
+     return if SushiStuff("UpgradeQTY", 42, 0) > 0 then 1 else 0
+ elif t == 1:
+     return if SushiStuff("UpgradeQTY", 17, 0) > 0 then 1 else 0
+ elif t == 2:
+     return if SushiStuff("UpgradeQTY", 18, 0) > 0 then 1 else 0
+ elif SushiStuff("UpgradeQTY", 19, 0) > 0:
+     return 1
+ else:
+     return 0
```
