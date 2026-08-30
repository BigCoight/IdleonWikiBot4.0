# Spelunk

1.20b → 1.20c. *9 changed.*

### `AmberDenominator`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if Spelunk("ShopUpgBonus", 66, 0) >= 1 then 1000000000000000042420637374017961984
-     else if Spelunk("ShopUpgBonus", 51, 0) >= 1 then 1000000000000000000000
-     else if Spelunk("ShopUpgBonus", 41, 0) >= 1 then 1000000000
-     else if Spelunk("ShopUpgBonus", 20, 0) >= 1 then 1000 else 1
+ if Spelunk("ShopUpgBonus", 66, 0) >= 1:
+     return 1000000000000000000000000000000000000
+ elif Spelunk("ShopUpgBonus", 51, 0) >= 1:
+     return 1000000000000000000000
+ elif Spelunk("ShopUpgBonus", 41, 0) >= 1:
+     return 1000000000
+ elif Spelunk("ShopUpgBonus", 20, 0) >= 1:
+     return 1000
+ else:
+     return 1
```

### `AmberIndex`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if Spelunk("AmberDenominator", 0, 0) == 1000000000000000042420637374017961984 then 4
-     else if Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000 then 3
-     else if Spelunk("AmberDenominator", 0, 0) == 1000000000 then 2
-     else if Spelunk("AmberDenominator", 0, 0) == 1000 then 1 else 0
+ if Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000000000000000000:
+     return 4
+ elif Spelunk("AmberDenominator", 0, 0) == 1000000000000000000000:
+     return 3
+ elif Spelunk("AmberDenominator", 0, 0) == 1000000000:
+     return 2
+ elif Spelunk("AmberDenominator", 0, 0) == 1000:
+     return 1
+ else:
+     return 0
```

### `BigFishBonuses`

- **Retuned** `_  ->  temp`
- **Removed** `_ = [] e = _`
- **Removed** `_`
- **Retuned** `r  ->  index`

### `OverstimBonus2`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then Spelunk("ShopUpgBonus", 59, 1)
-     * save.Spelunk[4][8] else if t == 1
-     then Spelunk("ShopUpgBonus", 60, 1)
-     * save.Spelunk[4][8] else if t == 2
-     then Spelunk("ShopUpgBonus", 61, 1)
-     * save.Spelunk[4][8] else 0
+ if t == 0:
+     return Spelunk("ShopUpgBonus", 59, 1)
+         * save.Spelunk[4][8]
+ elif t == 1:
+     return Spelunk("ShopUpgBonus", 60, 1)
+         * save.Spelunk[4][8]
+ elif t == 2:
+     return Spelunk("ShopUpgBonus", 61, 1)
+         * save.Spelunk[4][8]
+ else:
+     return 0
```

### `RockTypeCreated`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.SpelunkyDN = 0
- for r in range(floor(max(0, round(len(CustomLists.SpelunkRocks[floor(i)]) - 2)))):
-     if t >= CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6]:
-         if !(randomFloat() < (t - CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6]) / max(1, t - CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6] + 2 * CustomLists.SpelunkRocks[floor(i)][round(r + 1)][6]) * 1.5):
+ for index in range(floor(max(0, round(len(CustomLists.SpelunkRocks[floor(i)]) - 2)))):
+     if t >= CustomLists.SpelunkRocks[floor(i)][round(index + 1)][6]:
+         if not (randomFloat() < (t - CustomLists.SpelunkRocks[floor(i)][round(index + 1)][6]) / max(1, t - CustomLists.SpelunkRocks[floor(i)][round(index + 1)][6] + 2 * CustomLists.SpelunkRocks[floor(i)][round(index + 1)][6]) * 1.5):
              break
-         cache.DNSM.SpelunkyDN = round(r + 1)
+         cache.DNSM.SpelunkyDN = round(index + 1)
  return round(cache.DNSM.SpelunkyDN)
```

### `ShopUpgBonus`

- **Retuned** `_  ->  temp`
- **Removed** `e = _`
- **Added** `temp = cache.DNSM.SpelunkyUpgDN`
- **Retuned** `cache.DNSM.SpelunkyUpgDN  ->  temp`

### `SpelunkingOreValue`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype then save.MonsterDefinitionsGET = save.MonsterDefinitionsGET
- floor(max(pow(Spelunk("SpelunkingEfficiency", 0, 0) / (10 * save.MonsterDefinitionsGET[save.AFKtarget].Defence), 0.25 + ArbitraryCode("SpelunkingProwess")), 1)) else 1
+ if "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+     return floor(max(pow(Spelunk("SpelunkingEfficiency", 0, 0) / (10 * save.MonsterDefinitionsGET[save.AFKtarget].Defence), 0.25 + ArbitraryCode("SpelunkingProwess")), 1))
+ else:
+     return 1
```

### `StaminaMax`

- **Retuned** `_  ->  temp`
- **Retuned** `e.SpelunkyDN  ->  cache.DNSM.SpelunkyDN`

### `isBigFishUpgUnlocked`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.SpelunkyDN = 0
+ e = save.PlayerDATABASE
  i = 0
- for (i < len(s = keys(save.PlayerDATABASE))):
-     _ = keys(save.PlayerDATABASE)[i++]
-     cache.DNSM.SpelunkyDN += save.PlayerDATABASE[str(_)].Lv0[0]
+ while i < len(s = keys(e)):
+     temp = keys(e)[i++]
+     e = cache.DNSM
+     e.SpelunkyDN = cache.DNSM.SpelunkyDN + save.PlayerDATABASE[str(temp)].Lv0[0]
  return if cache.DNSM.SpelunkyDN > Spelunk(
      "BigFishUpgLVREQ", t, 0
  ) or t == 0 then 1 else 0
```
