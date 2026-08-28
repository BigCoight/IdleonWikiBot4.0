# RunCodeOfType

18 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllowUI](#allowui)
- [Bravery_EnemyName](#bravery_enemyname)
- [COMP_foodCost](#comp_foodcost)
- [COMP_foodtypeOdds](#comp_foodtypeodds)
- [Costs2TypeAnvilPA](#costs2typeanvilpa)
- [Event_BigPetName](#event_bigpetname)
- [Event_BoxDrop](#event_boxdrop)
- [Event_BoxDropNAME](#event_boxdropname)
- [Event_EndedSentence](#event_endedsentence)
- [Event_EndedSentence2](#event_endedsentence2)
- [Event_Game_Name](#event_game_name)
- [Event_InProgSentence](#event_inprogsentence)
- [Event_SpectacularPetCost](#event_spectacularpetcost)
- [Event_SpectacularPetType](#event_spectacularpettype)
- [Justice_EnemyName](#justice_enemyname)
- [KillTempMonsters](#killtempmonsters)
- [StampNames](#stampnames)
- [YourClass](#yourclass)

---

### AllowUI

```
if save.MenuType2 == 70 or Holes("PreventUI", 0, 0) == 1 or save.MenuType2 == 59 or save.MenuType2 == 35 or save.MenuType2 == 63 or save.MenuType2 == 87 or save.MenuType2 == 97 and n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[28] == 1 or save.MenuType2 == 82 and n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[49] == -1 or n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[135] > 0 or n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[57] == 1 or n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._GenINFO[10] == 1 or n.__cast(save.PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498"), da)._GenINFO[15] != -1 or n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[10] != -1 or n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[90] != 0 then "no" else "yes"
```

**Uses:** `Holes`, `__cast`, `getBehavior`  
**Reads:** `MenuType2`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### Bravery_EnemyName

```
if n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[76] < len(CustomLists.HolesInfo[33 = Bravery_EnemyName]) then CustomLists.HolesInfo[33 = Bravery_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[76])] else ";]_BORED_GAMER_"
  + round(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[76] + 1 - len(CustomLists.HolesInfo[33 = Bravery_EnemyName]))
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### COMP_foodCost

```
if round(save.OptionsListAccount[351]) == 1 then if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 4 then "250"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 3 then "180"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 2 then "150"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 1 then "120" else "100"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 3 then "250"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 2 then "200"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 1 then "130"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 0 then "70" else "0"
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### COMP_foodtypeOdds

```
if round(save.OptionsListAccount[351]) == 1 then if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 4 then "3"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 3 then "2"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 2 then "1.6"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[160] == 1 then "1.25" else "1"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 0 then "0.2,0.4,0.4,1.33,1.33,1.33,5,5,5,26.66,26.66,26.66"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 1 then "0.6,0.7,0.7,2.66,2.66,2.66,8.33,8.33,8.33,21.66,21.66,21.66"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 2 then "1.4,1.25,1.25,6,6,6,13.36,13.36,13.36,12.66,12.66,12.66"
    else if n.__cast(save.PixelHelperActor[23].behaviors.getBehavior("ActorEvents_577"), Ba)._GenINFO[194] == 3 then "3,2.25,2.25,8,8,8,18.83,18.83,18.83,4,4,4" else "1"
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### Costs2TypeAnvilPA

```
if save.AnvilPAstats[2] < 5 then "Grasslands1"
    else if save.AnvilPAstats[2] < 15 then "Grasslands2"
    else if save.AnvilPAstats[2] < 25 then "Grasslands3"
    else if save.AnvilPAstats[2] < 40 then "Jungle1"
    else if save.AnvilPAstats[2] < 55 then "Jungle3"
    else if save.AnvilPAstats[2] < 70 then "Forest1"
    else if save.AnvilPAstats[2] < 85 then "Forest3"
    else if save.AnvilPAstats[2] < 100 then "DesertA1"
    else if save.AnvilPAstats[2] < 115 then "DesertA3"
    else if save.AnvilPAstats[2] < 130 then "DesertB1"
    else if save.AnvilPAstats[2] < 150 then "DesertB3"
    else if save.AnvilPAstats[2] < 175 then "DesertC1"
    else if save.AnvilPAstats[2] < 200 then "DesertC2"
    else if save.AnvilPAstats[2] < 225 then "DesertC4"
    else if save.AnvilPAstats[2] < 250 then "SnowA2"
    else if save.AnvilPAstats[2] < 280 then "SnowB1"
    else if save.AnvilPAstats[2] < 310 then "SnowB3"
    else if save.AnvilPAstats[2] < 350 then "SnowC1"
    else if save.AnvilPAstats[2] < 375 then "SnowA4"
    else if save.AnvilPAstats[2] < 410 then "GalaxyA1"
    else if save.AnvilPAstats[2] < 440 then "GalaxyA3"
    else if save.AnvilPAstats[2] < 470 then "GalaxyA4"
    else if save.AnvilPAstats[2] < 500 then "GalaxyB1"
    else if save.AnvilPAstats[2] < 540 then "GalaxyB3"
    else if save.AnvilPAstats[2] < 600 then "GalaxyC1" else "GalaxyC4"
```

**Reads:** `AnvilPAstats`  

### Event_BigPetName

```
"Bin_Goosey"
```

### Event_BoxDrop

```
"Quest49"
```

### Event_BoxDropNAME

```
"Coolers"
```

### Event_EndedSentence

```
"Summer_Event_ends_July_8th"
```

### Event_EndedSentence2

```
"Event_ends_July_8th"
```

### Event_Game_Name

```
"Buried_Treasure"
```

### Event_InProgSentence

```
"Get_Event_Points_by_playing_Buried_Treasure!_Collect_50_Coolers"
```

### Event_SpectacularPetCost

```
"295"
```

### Event_SpectacularPetType

```
"169"
```

### Justice_EnemyName

```
str(CustomLists.HolesInfo[63 = Justice_EnemyName][floor(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[0])]).toUpperCase()
```

**Uses:** `__cast`, `getBehavior`, `split`, `toUpperCase`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### KillTempMonsters

```
for r in range(len(save.MapMonstersList)):
    cache.DNSM.KTMdznn3 = len(save.MapMonstersList)
    if n.__cast(
        save.MapMonstersList[round(cache.DNSM.KTMdznn3
          - (r + 1))].behaviors.getBehavior("ActorEvents_1"), C
    )._TempMonster == 1:
        save.MonsterHP[round(cache.DNSM.KTMdznn3 - r)] = -69.42069
return "NONE"
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `DNSM`, `MapMonstersList`, `MonsterHP`  

**Engine residue:** `engine-behavior`, `engine-cast`

### StampNames

```
if floor(cache.DummyNumbersStatManager.NAME_OF_STAMP / 1000) == 0:
    i = "StampA" + round(
        cache.DummyNumbersStatManager.NAME_OF_STAMP - 1000
        * floor(cache.DummyNumbersStatManager.NAME_OF_STAMP / 1000) + 1
    )
elif floor(cache.DummyNumbersStatManager.NAME_OF_STAMP / 1000) == 1:
    i = "StampB" + round(
        cache.DummyNumbersStatManager.NAME_OF_STAMP - 1000
        * floor(cache.DummyNumbersStatManager.NAME_OF_STAMP / 1000) + 1
    )
else:
    i = "StampC" + round(
        cache.DummyNumbersStatManager.NAME_OF_STAMP - 1000
        * floor(cache.DummyNumbersStatManager.NAME_OF_STAMP / 1000) + 1
    )
return t[i].displayName
```

**Reads:** `DummyNumbersStatManager`, `ItemDefinitionsGET`  

### YourClass

```
if save.CharacterClass < 5 or save.CharacterClass < 6 then "BEGINNER"
    else if save.CharacterClass < 18 then "WARRIOR"
    else if save.CharacterClass < 30 then "ARCHER"
    else if save.CharacterClass < 250 then "MAGE" else "NONE"
```

**Reads:** `CharacterClass`  
