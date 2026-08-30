# Windwalker

1.20b → 1.20c. *8 changed.*

### `CompassDustQTYbase`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if Windwalker("CompassDustType", t, 0) >= 3 then pow(max(1, t - 4999) / 3, 0.9)
-     else if Windwalker("CompassDustType", t, 0) >= 2 then pow(max(1, t - 999) / 3, 0.9)
-     else if Windwalker("CompassDustType", t, 0) >= 1 then pow(max(1, t - 349) / 2, 0.9) else pow(max(1, t) / 2, 0.9)
+ if Windwalker("CompassDustType", t, 0) >= 3:
+     return pow(max(1, t - 4999) / 3, 0.9)
+ elif Windwalker("CompassDustType", t, 0) >= 2:
+     return pow(max(1, t - 999) / 3, 0.9)
+ elif Windwalker("CompassDustType", t, 0) >= 1:
+     return pow(max(1, t - 349) / 2, 0.9)
+ else:
+     return pow(max(1, t) / 2, 0.9)
```

### `CompassDustType`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if floor(t) == 145000 or floor(t) == 72000 or floor(t) == 2700 or floor(t) == -1 then 0 else if floor(t) == 310 or floor(t) == 770 or floor(t) == 1500 or floor(t) == 29000 then 1 else if floor(t) == 400000 or floor(t) == 98500 or floor(t) == 865 or floor(t) == -1 then 2 else if floor(t) == 89000 or floor(t) == 12500 or floor(t) == 50000 or floor(t) == -1 then 3 else if t >= 5000 then min(floor(t / 35) % 4, 3) else if t >= 1000 then min(floor(t / 35) % 3, 2) else if t >= 350 then min(floor(t / 35) % 2, 1) else 0
+ if floor(t) in (145000, 72000, 2700, -1):
+     return 0
+ elif floor(t) in (310, 770, 1500, 29000):
+     return 1
+ elif floor(t) in (400000, 98500, 865, -1):
+     return 2
+ elif floor(t) in (89000, 12500, 50000, -1):
+     return 3
+ elif t >= 5000:
+     return min(floor(t / 35) % 4, 3)
+ elif t >= 1000:
+     return min(floor(t / 35) % 3, 2)
+ elif t >= 350:
+     return min(floor(t / 35) % 2, 1)
+ else:
+     return 0
```

### `Compass_DMG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
… 1 unchanged lines
  if "Tempest" in str(save.EquipmentOrder[0][1]):
      i = save.ItemDefinitionsGET[str(save.EquipmentOrder[0][1])].Weapon_Power + save.EquipmentMap[0][1].Weapon_Power
      cache.DNSM.WWzWepAtk = i
- for _ in range(2):
-     if "Tempest" in str(save.EquipmentOrder[0][round(5 + 2 * _)]):
-         cache.DNSM.WWzWepAtk += save.ItemDefinitionsGET[str(save.EquipmentOrder[0][round(5 + 2 * _)])].Weapon_Power + save.EquipmentMap[0][round(5 + 2 * _)].Weapon_Power
+ for index in range(2):
+     if "Tempest" in str(save.EquipmentOrder[0][round(5 + 2 * index)]):
+         i = cache.DNSM.WWzWepAtk
+         i += save.ItemDefinitionsGET[str(save.EquipmentOrder[0][round(5 + 2 * index)])].Weapon_Power + save.EquipmentMap[0][round(5 + 2 * index)].Weapon_Power
+         cache.DNSM.WWzWepAtk = i
  return 5 + (
      Windwalker("CompassBonus", 14, 0)
      + Windwalker("CompassBonus", 15, 0)
… 42 unchanged lines
```

### `CurrentEffect`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 0, 0)
+ if Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 0, 0)
      and Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 2, 0)
      and Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 3, 0)
-     and Windwalker("EffectAmount", 1, 0) > 0 then 1
-     else if Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 1, 0)
+     and Windwalker("EffectAmount", 1, 0) > 0:
+     return 1
+ elif Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 1, 0)
      and Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 2, 0)
      and Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 3, 0)
-     and Windwalker("EffectAmount", 0, 0) > 0 then 0
-     else if Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 0, 0)
+     and Windwalker("EffectAmount", 0, 0) > 0:
+     return 0
+ elif Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 0, 0)
      and Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 1, 0)
      and Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 3, 0)
-     and Windwalker("EffectAmount", 2, 0) > 0 then 2
-     else if Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 0, 0)
+     and Windwalker("EffectAmount", 2, 0) > 0:
+     return 2
+ elif Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 0, 0)
      and Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 1, 0)
      and Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 2, 0)
-     and Windwalker("EffectAmount", 3, 0) > 0 then 3 else -1
+     and Windwalker("EffectAmount", 3, 0) > 0:
+     return 3
+ else:
+     return -1
```

### `TempestRingDrop`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if floor(t / 2) % 42 < 9 then if Windwalker("CompassBonus", 12, 0) >= 1 then floor(t / 2) % 42 else -1 else if t == 460 or t == 1260 or t == 2300 or t == 8500 or t == 80000 then 3 else -1
+ if floor(t / 2) % 42 < 9:
+     return if Windwalker("CompassBonus", 12, 0) >= 1 then floor(t / 2) % 42 else -1
+ elif t in (460, 1260, 2300, 8500, 80000):
+     return 3
+ else:
+     return -1
```

### `TempestWeaponXtraPowerChance`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then 0 else if t == 1
-     then Windwalker("CompassBonus", 117, 0) else if t == 2
-     then Windwalker("CompassBonus", 109, 0) else if t == 3
-     then Windwalker("CompassBonus", 114, 0)
-     else Windwalker("CompassBonus", 108, 0)
+ if t == 0:
+     return 0
+ elif t == 1:
+     return Windwalker("CompassBonus", 117, 0)
+ elif t == 2:
+     return Windwalker("CompassBonus", 109, 0)
+ elif t == 3:
+     return Windwalker("CompassBonus", 114, 0)
+ else:
+     return Windwalker("CompassBonus", 108, 0)
```

### `TempestWepDrop`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if floor(t / 3) % 16 < 5 then if Windwalker("CompassBonus", 3, 0) >= 1 then floor(t / 3) % 16 else -1 else if t == 670 or t == 2500 or t == 130000 then 4 else if t == 1850 or t == 7000 or t == 19000 or t == 160000 then 3 else -1
+ if floor(t / 3) % 16 < 5:
+     return if Windwalker("CompassBonus", 3, 0) >= 1 then floor(t / 3) % 16 else -1
+ elif t == 670
+     or t == 2500
+     or t == 130000:
+     return 4
+ elif t in (1850, 7000, 19000, 160000):
+     return 3
+ else:
+     return -1
```

### `TitanWeakness`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if CustomLists.Titans[floor(t)][2] < 50 then 0
-     else if CustomLists.Titans[floor(t)][2] < 100 then 3
-     else if CustomLists.Titans[floor(t)][2] < 150 then 2
-     else if CustomLists.Titans[floor(t)][2] < 200 then 1
-     else CustomLists.Titans[floor(t)][11] % 4
+ if CustomLists.Titans[floor(t)][2] < 50:
+     return 0
+ elif CustomLists.Titans[floor(t)][2] < 100:
+     return 3
+ elif CustomLists.Titans[floor(t)][2] < 150:
+     return 2
+ elif CustomLists.Titans[floor(t)][2] < 200:
+     return 1
+ else:
+     return CustomLists.Titans[floor(t)][11] % 4
```
