# RunCodeOfType

1.20b → 1.20c. *2 removed, 13 changed.*

**Rules gone (2):** `Event_EndedSentence`, `Event_EndedSentence2`

### `COMP_foodCost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if round(save.OptionsListAccount[351]) == 1
-     then if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 4 then "250"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 3 then "180"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 2 then "150"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 1 then "120" else "100"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 3 then "250"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 2 then "200"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 1 then "130"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 0 then "70" else "0"
+ if round(save.OptionsListAccount[351]) == 1:
+     if save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 4:
+         return "250"
+     elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 3:
+         return "180"
+     elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 2:
+         return "150"
+     elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 1:
+         return "120"
+     else:
+         return "100"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 3:
+     return "250"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 2:
+     return "200"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 1:
+     return "130"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 0:
+     return "70"
+ else:
+     return "0"
```

### `COMP_foodtypeOdds`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if round(save.OptionsListAccount[351]) == 1
-     then if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 4 then "3"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 3 then "2"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 2 then "1.6"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 1 then "1.25" else "1"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 0 then "0.2,0.4,0.4,1.33,1.33,1.33,5,5,5,26.66,26.66,26.66"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 1 then "0.6,0.7,0.7,2.66,2.66,2.66,8.33,8.33,8.33,21.66,21.66,21.66"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 2 then "1.4,1.25,1.25,6,6,6,13.36,13.36,13.36,12.66,12.66,12.66"
-     else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 3 then "3,2.25,2.25,8,8,8,18.83,18.83,18.83,4,4,4" else "1"
+ if round(save.OptionsListAccount[351]) == 1:
+     if save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 4:
+         return "3"
+     elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 3:
+         return "2"
+     elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 2:
+         return "1.6"
+     elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 1:
+         return "1.25"
+     else:
+         return "1"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 0:
+     return "0.2,0.4,0.4,1.33,1.33,1.33,5,5,5,26.66,26.66,26.66"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 1:
+     return "0.6,0.7,0.7,2.66,2.66,2.66,8.33,8.33,8.33,21.66,21.66,21.66"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 2:
+     return "1.4,1.25,1.25,6,6,6,13.36,13.36,13.36,12.66,12.66,12.66"
+ elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 3:
+     return "3,2.25,2.25,8,8,8,18.83,18.83,18.83,4,4,4"
+ else:
+     return "1"
```

### `Costs2TypeAnvilPA`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.AnvilPAstats[2] < 5 then "Grasslands1"
-     else if save.AnvilPAstats[2] < 15 then "Grasslands2"
-     else if save.AnvilPAstats[2] < 25 then "Grasslands3"
-     else if save.AnvilPAstats[2] < 40 then "Jungle1"
-     else if save.AnvilPAstats[2] < 55 then "Jungle3"
-     else if save.AnvilPAstats[2] < 70 then "Forest1"
-     else if save.AnvilPAstats[2] < 85 then "Forest3"
-     else if save.AnvilPAstats[2] < 100 then "DesertA1"
-     else if save.AnvilPAstats[2] < 115 then "DesertA3"
-     else if save.AnvilPAstats[2] < 130 then "DesertB1"
-     else if save.AnvilPAstats[2] < 150 then "DesertB3"
-     else if save.AnvilPAstats[2] < 175 then "DesertC1"
-     else if save.AnvilPAstats[2] < 200 then "DesertC2"
-     else if save.AnvilPAstats[2] < 225 then "DesertC4"
-     else if save.AnvilPAstats[2] < 250 then "SnowA2"
-     else if save.AnvilPAstats[2] < 280 then "SnowB1"
-     else if save.AnvilPAstats[2] < 310 then "SnowB3"
-     else if save.AnvilPAstats[2] < 350 then "SnowC1"
-     else if save.AnvilPAstats[2] < 375 then "SnowA4"
-     else if save.AnvilPAstats[2] < 410 then "GalaxyA1"
-     else if save.AnvilPAstats[2] < 440 then "GalaxyA3"
-     else if save.AnvilPAstats[2] < 470 then "GalaxyA4"
-     else if save.AnvilPAstats[2] < 500 then "GalaxyB1"
-     else if save.AnvilPAstats[2] < 540 then "GalaxyB3"
-     else if save.AnvilPAstats[2] < 600 then "GalaxyC1" else "GalaxyC4"
+ if save.AnvilPAstats[2] < 5:
+     return "Grasslands1"
+ elif save.AnvilPAstats[2] < 15:
+     return "Grasslands2"
+ elif save.AnvilPAstats[2] < 25:
+     return "Grasslands3"
+ elif save.AnvilPAstats[2] < 40:
+     return "Jungle1"
+ elif save.AnvilPAstats[2] < 55:
+     return "Jungle3"
+ elif save.AnvilPAstats[2] < 70:
+     return "Forest1"
+ elif save.AnvilPAstats[2] < 85:
+     return "Forest3"
+ elif save.AnvilPAstats[2] < 100:
+     return "DesertA1"
+ elif save.AnvilPAstats[2] < 115:
+     return "DesertA3"
+ elif save.AnvilPAstats[2] < 130:
+     return "DesertB1"
+ elif save.AnvilPAstats[2] < 150:
+     return "DesertB3"
+ elif save.AnvilPAstats[2] < 175:
+     return "DesertC1"
+ elif save.AnvilPAstats[2] < 200:
+     return "DesertC2"
+ elif save.AnvilPAstats[2] < 225:
+     return "DesertC4"
+ elif save.AnvilPAstats[2] < 250:
+     return "SnowA2"
+ elif save.AnvilPAstats[2] < 280:
+     return "SnowB1"
+ elif save.AnvilPAstats[2] < 310:
+     return "SnowB3"
+ elif save.AnvilPAstats[2] < 350:
+     return "SnowC1"
+ elif save.AnvilPAstats[2] < 375:
+     return "SnowA4"
+ elif save.AnvilPAstats[2] < 410:
+     return "GalaxyA1"
+ elif save.AnvilPAstats[2] < 440:
+     return "GalaxyA3"
+ elif save.AnvilPAstats[2] < 470:
+     return "GalaxyA4"
+ elif save.AnvilPAstats[2] < 500:
+     return "GalaxyB1"
+ elif save.AnvilPAstats[2] < 540:
+     return "GalaxyB3"
+ elif save.AnvilPAstats[2] < 600:
+     return "GalaxyC1"
+ else:
+     return "GalaxyC4"
```

### `Event_BigPetName`

- **Retuned** `"Bin_Goosey"  ->  "Verminous"`

### `Event_BoxDrop`

- **Retuned** `"Quest49"  ->  "Quest109"`

### `Event_BoxDropNAME`

- **Retuned** `"Coolers"  ->  "Baskets"`

### `Event_Game_Name`

- **Retuned** `"Buried_Treasure"  ->  "Singed_Cards"`

### `Event_InProgSentence`

- **Retuned** `"Get_Event_Points_by_playing_Buried_Treasure!_Collect_50_Coolers"  ->  "Get_Event_Points_by_playing_High_Low!_Collect_50_Baskets"`

### `Event_SpectacularPetCost`

- **Retuned** `"295"  ->  "375"`

### `Event_SpectacularPetType`

- **Retuned** `"169"  ->  "174"`

### `Justice_EnemyName`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return str(CustomLists.HolesInfo[63 = Justice_EnemyName][floor(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[0])]).toUpperCase()
+ return str(CustomLists.HolesInfo[63][floor(str(CustomLists.HolesInfo[62][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])]).split("|")[0])]).toUpperCase()
```

### `StampNames`

- **Retuned** `t  ->  save.ItemDefinitionsGET`

### `YourClass`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.CharacterClass < 5
-     or save.CharacterClass < 6 then "BEGINNER"
-     else if save.CharacterClass < 18 then "WARRIOR"
-     else if save.CharacterClass < 30 then "ARCHER"
-     else if save.CharacterClass < 250 then "MAGE" else "NONE"
+ if save.CharacterClass < 5
+     or save.CharacterClass < 6:
+     return "BEGINNER"
+ elif save.CharacterClass < 18:
+     return "WARRIOR"
+ elif save.CharacterClass < 30:
+     return "ARCHER"
+ elif save.CharacterClass < 250:
+     return "MAGE"
+ else:
+     return "NONE"
```
