# CauldronStats

1.20b → 1.20c. *6 changed.*

### `CauldronCosts`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[17] == 1 then round(CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)] * pow(CustomLists.AlchemyDescription[floor(t)][floor(i)][4], save.CauldronInfo[10][floor(i)])) else if "Liquid" == str(CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)]).substring(0, round(len(str(CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)])) - 1)) then CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)] + floor(save.CauldronInfo[floor(t)][floor(i)] / 20) else if "Bits" == CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)] then CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)] * pow(2, save.CauldronInfo[floor(t)][floor(i)]) * max(0.1, pow(0.75, save.OptionsListAccount[62])) * max(0.9, 1 - 0.1 * AchieveStatus(108 = S-M-R-T)) else (if i > 14:
+ if save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 1:
+     return round(
+         CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
+         * pow(
+             CustomLists.AlchemyDescription[floor(t)][floor(i)][4],
+             save.CauldronInfo[10][floor(i)]
+         )
+     )
+ elif "Liquid" == str(CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)]).substring(0, round(len(str(CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)])) - 1)):
+     return CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)] + floor(save.CauldronInfo[floor(t)][floor(i)] / 20)
+ elif "Bits" == CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)]:
+     return CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
+         * pow(2, save.CauldronInfo[floor(t)][floor(i)])
+         * max(0.1, pow(0.75, save.OptionsListAccount[62]))
+         * max(0.9, 1 - 0.1 * AchieveStatus(108 = S-M-R-T))
+ else:
+     if i > 14:
          s = CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
              * pow(
                  1.37 - 0.28
… 9 unchanged lines
                  / (50 + save.CauldronInfo[floor(t)][floor(i)]),
                  save.CauldronInfo[floor(t)][floor(i)]
              )
- e.CauldStatDN1 = s
+     cache.DNSM.CauldStatDN1 = s
      if t == 0:
          s = cache.DNSM.CauldStatDN1
              * max(0.05, 1 - cache.DNSM.AlchBubbles.BubbleCostOr / 100)
… 6 unchanged lines
      else:
          s = cache.DNSM.CauldStatDN1
              * max(0.05, 1 - cache.DNSM.AlchBubbles.BubbleCostYe / 100)
- e.CauldStatDN1 = s
+     cache.DNSM.CauldStatDN1 = s
      cache.DNSM.CauldStatDN1 *= max(0.1, 1 - CauldronStats("CauldronLvsBrewBonus", t, 2, 0) / 100)
          * max(
              0.05, 1
… 8 unchanged lines
          cache.DNSM.CauldStatDN1 = 1000000000
      if cache.DNSM.CauldStatDN1 < 1:
          cache.DNSM.CauldStatDN1 = 1
- round(cache.DNSM.CauldStatDN1))
+     return round(cache.DNSM.CauldStatDN1)
```

### `CauldronLvsBrewBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t < 4 then if i == 0
-     then round(5 * save.CauldronInfo[8][floor(t)][0][1]) else if i == 1
-     then round(10 * (1 + 0.05 * save.CauldronInfo[8][floor(t)][1][1]))
-     / 10 else if i == 2
-     then round(
+ if t < 4:
+     if i == 0:
+         return round(5 * save.CauldronInfo[8][floor(t)][0][1])
+     elif i == 1:
+         return round(10 * (1 + 0.05 * save.CauldronInfo[8][floor(t)][1][1])) / 10
+     elif i == 2:
+         return round(
              10
              * ArbitraryCode5Inputs(
                  "decay", 90, 100,
                  save.CauldronInfo[8][floor(t)][2][1], 0, 0
              )
-     )
-     / 10
-     else round(2 * save.CauldronInfo[8][floor(t)][3][1]) else if i == 2
-     then round(save.CauldronInfo[8][floor(t)][floor(i)][1])
-     else round(2 * save.CauldronInfo[8][floor(t)][floor(i)][1])
+         ) / 10
+     else:
+         return round(2 * save.CauldronInfo[8][floor(t)][3][1])
+ elif i == 2:
+     return round(save.CauldronInfo[8][floor(t)][floor(i)][1])
+ else:
+     return round(2 * save.CauldronInfo[8][floor(t)][floor(i)][1])
```

### `LiquidCap`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
… 8 unchanged lines
      else:
          cache.DNSM.CauldStatDN1bb = SaltLick(5 = +{% Liquid rate and Capacity for all liqu…) / 100 + 2
  cache.DNSM.CauldStatDNh20 = cache.DNSM.AlchBubbles.LqdCap
-     * max(pow(n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[87] / 25, 0.3), 0)
- return if t == 0
-     then (
+     * max(pow(save.PixelHelperActor[5].ActorEvents_232._GenINFO[87] / 25, 0.3), 0)
+ if t == 0:
+     return (
          1
          + cache.DNSM.CauldStatDN1bb
          + (
… 10 unchanged lines
              + cache.DNSM.CauldStatDNh20
              + StampBonus("LiquidCap")
              + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
-     ) else if t == 1
-     then if n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[56] >= 2
+         )
+ elif t == 1:
+     return if save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] >= 2
          then (
              1
              + cache.DNSM.CauldStatDN1bb
… 11 unchanged lines
              + cache.DNSM.CauldStatDNh20
              + StampBonus("LiquidCap")
              + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
-     ) else 0 else if t == 2
-     then if n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[56] >= 3
+         ) else 0
+ elif t == 2:
+     return if save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] >= 3
          then (
              1
              + cache.DNSM.CauldStatDN1bb
… 12 unchanged lines
              + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
              + cache.DNSM.AlchVials.Liquid3Cap
          ) else 0
-     else if n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[56] >= 4
-     then (
+ elif save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] >= 4:
+     return (
          1
          + cache.DNSM.CauldStatDN1bb
          + (
… 9 unchanged lines
              + cache.DNSM.CauldStatDNh20
              + StampBonus("LiquidCap")
              + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
-     ) else 0
+         )
+ else:
+     return 0
```

### `MaxCauldronQTY`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.CauldStatDN1 = CauldronStats("NumBubblesUnlocked", t, 0, 0)
- return if cache.DNSM.CauldStatDN1 == 0 then 0.01
-     else if cache.DNSM.CauldStatDN1 == 1 then 0.15
-     else if cache.DNSM.CauldStatDN1 == 2 then 0.75
-     else if cache.DNSM.CauldStatDN1 == 3 then 5
-     else if cache.DNSM.CauldStatDN1 == 4 then 20
-     else 1 + pow(3 * (cache.DNSM.CauldStatDN1 - 3), 2.2)
+ if cache.DNSM.CauldStatDN1 == 0:
+     return 0.01
+ elif cache.DNSM.CauldStatDN1 == 1:
+     return 0.15
+ elif cache.DNSM.CauldStatDN1 == 2:
+     return 0.75
+ elif cache.DNSM.CauldStatDN1 == 3:
+     return 5
+ elif cache.DNSM.CauldStatDN1 == 4:
+     return 20
+ else:
+     return 1 + pow(3 * (cache.DNSM.CauldStatDN1 - 3), 2.2)
          * pow(1.3, cache.DNSM.CauldStatDN1 - 3)
```

### `NumBubblesUnlocked`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- i = 0
  cache.DNSM.CauldStatDN3 = 0
- for (i < len(save.CauldronInfo[floor(t)]) and (s = i++
- save.CauldronInfo[floor(t)][s] != 0)):
-     cache.DNSM.CauldStatDN3 = s + 1
+ for index in range(len(save.CauldronInfo[floor(t)])):
+     if save.CauldronInfo[floor(t)][index] == 0:
+         break
+     cache.DNSM.CauldStatDN3 = index + 1
  return cache.DNSM.CauldStatDN3
```

### `ResearchSpeed`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ e = save.PlayerDATABASE
  if str(save.GetPlayersUsernames[floor(t)]) in save.PlayerDATABASE:
-     if ("gimmeBrewSPDnonLiquid" != save.DummyText3
-         and (save.CauldronJobs[1][floor(t)] > 3 or save.CauldronJobs[1][floor(t)] == -1 and (n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[17] == 1 or n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[17] == 3))):
-         return if save.CauldronJobs[1][floor(t)] > 99.9 or save.CauldronJobs[1][floor(t)] == -1 and n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._GenINFO[17] == 3 then round(10 * Labb("SigilBonusSpeed", "Blank", 0, 0)) / 10 else save.PlayerDATABASE = save.PlayerDATABASE
-         pow(
-             2
+     if "gimmeBrewSPDnonLiquid" != save.DummyText3
+         and (save.CauldronJobs[1][floor(t)] > 3 or save.CauldronJobs[1][floor(t)] == -1 and (save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 1 or save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 3)):
+         if save.CauldronJobs[1][floor(t)] > 99.9
+             or save.CauldronJobs[1][floor(t)] == -1
+             and save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 3:
+             return round(10 * Labb("SigilBonusSpeed", "Blank", 0, 0)) / 10
+         else:
+             e = save.PlayerDATABASE
+             return pow(2 * (e[str(save.GetPlayersUsernames[floor(t)])].Lv0[5] + 2), 0.65)
+     e = cache.DNSM
+     s = cauldronp2wbonuses("CauldronBonus", 3, 0, "0")
+     temp = s
+         * save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[5]
+     e.CauldStatDN7 = temp
+     if save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]:
+         e = cache.DNSM
+         e.CauldStatDN7 = cache.DNSM.CauldStatDN7
              * (
-                 save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[5] + 2
-             ), 0.65
-         )
-     s = cauldronp2wbonuses("CauldronBonus", 3, 0, "0")
-     _ = s
-         * save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[5]
-     cache.DNSM.CauldStatDN7 = _
-     if save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]:
-         cache.DNSM.CauldStatDN7 *= (
                  1
                  + RunCodeOfTypeXforThingY(
                      "Stat2num",
                      str(TotalStats("WIS"))
                  ) / 0.6
              )
-         cache.DNSM.CauldStatDN7 *= (
+         e = cache.DNSM
+         e.CauldStatDN7 = cache.DNSM.CauldStatDN7
+             * (
                  1
                  + (
                      Talent(1, 491 = BUSY BREWIN')
… 1 unchanged lines
                  ) / 100
              )
      else:
-         _ = 1 + save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[491] / 100
-         cache.DNSM.CauldStatDN7 *= _
+         e = cache.DNSM
+         s = cache.DNSM.CauldStatDN7
+         temp = 1 + save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[491] / 100
+         s *= temp
              * (
                  1
                  + RunCodeOfTypeXforThingY(
… 1 unchanged lines
                      str(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].PersonalValuesMap.StatList[2])
                  ) / 0.6
              )
-     return round(pow(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[5], 0.8))
+         e.CauldStatDN7 = s
+     e = save.PlayerDATABASE
+     return round(pow(e[str(save.GetPlayersUsernames[floor(t)])].Lv0[5], 0.8))
          * (
              1
              + (
… 9 unchanged lines
```
