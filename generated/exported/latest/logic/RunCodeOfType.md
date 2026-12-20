# RunCodeOfType

25 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllowUI](#allowui)
- [Bravery_EnemyName](#bravery_enemyname)
- [CanWeSpawnMobs](#canwespawnmobs)
- [CelestSkullBon](#celestskullbon)
- [COMP_foodCost](#comp_foodcost)
- [COMP_foodtypeOdds](#comp_foodtypeodds)
- [Costs2TypeAnvilPA](#costs2typeanvilpa)
- [DamageDisplayFRFR](#damagedisplayfrfr)
- [Event_BigPetName](#event_bigpetname)
- [Event_BoxDrop](#event_boxdrop)
- [Event_BoxDropNAME](#event_boxdropname)
- [Event_CritterTown](#event_crittertown)
- [Event_Game_Name](#event_game_name)
- [Event_GameAnimation](#event_gameanimation)
- [Event_InProgSentence](#event_inprogsentence)
- [Event_NPCtype](#event_npctype)
- [Event_SpectacularPetCost](#event_spectacularpetcost)
- [Event_SpectacularPetType](#event_spectacularpettype)
- [EventShop_Rotation](#eventshop_rotation)
- [ExpMultiFRFR](#expmultifrfr)
- [FILLER](#filler)
- [Justice_EnemyName](#justice_enemyname)
- [KillTempMonsters](#killtempmonsters)
- [StampNames](#stampnames)
- [YourClass](#yourclass)

---

### AllowUI

```python
if save.MenuType2 == 108
    and save.PixelHelperActor[27].ActorEvents_741._GenINFO[221] == 1
    or save.MenuType2 == 70
    or Holes("PreventUI", 0, 0) == 1
    or save.MenuType2 == 59
    or save.MenuType2 == 35
    or save.MenuType2 == 63
    or save.MenuType2 == 87
    or save.MenuType2 == 97
    and save.PixelHelperActor[27].ActorEvents_741._GenINFO[28] == 1
    or save.MenuType2 == 82
    and save.PixelHelperActor[26].ActorEvents_713._GenINFO[49] == -1
    or save.PixelHelperActor[23].ActorEvents_577._GenINFO[135] > 0
    or save.PixelHelperActor[23].ActorEvents_577._GenINFO[57] == 1
    or save.PixelHelperActor[9].ActorEvents_498._GenINFO[10] == 1
    or save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] != -1
    or save.PixelHelperActor[22].ActorEvents_548._GenINFO[10] != -1
    or save.PixelHelperActor[22].ActorEvents_548._GenINFO[90] != 0 then "no" else "yes"
```

**Uses:** `Holes`  
**Reads:** `MenuType2`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Bravery_EnemyName

```python
if save.PixelHelperActor[25].ActorEvents_670._GenINFO[76] < len(CustomLists.HolesInfo[33 = Bravery_EnemyName]) then CustomLists.HolesInfo[33 = Bravery_EnemyName][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[76])] else ";]_BORED_GAMER_"
  + round(save.PixelHelperActor[25].ActorEvents_670._GenINFO[76] + 1 - len(CustomLists.HolesInfo[33 = Bravery_EnemyName]))
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### CanWeSpawnMobs

```python
if "SewerD" not in getCurrentSceneName()
    and "uAquaA6" not in getCurrentSceneName()
    and "wLavaAhole" not in getCurrentSceneName()
    and "Colosseum" not in getCurrentSceneName()
    and "zDesertMummy" not in getCurrentSceneName()
    and "boss" not in getCurrentSceneName().toLowerCase()
    and "BOSS" not in getCurrentSceneName()
    and "Town" not in getCurrentSceneName()
    and "Dungeon" not in getCurrentSceneName()
    and "ySnowD3" not in getCurrentSceneName()
    then (
        if "Monster" == save.MonsterDefinitionsGET[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Type
        and save.NONdummies[46] == 0
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1 then "YES" else "NO"
    ) else "NO"
```

**Uses:** `toLowerCase`  
**Reads:** `CurrentMap`, `CustomLists`, `MonsterDefinitionsGET`, `NONdummies`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### CelestSkullBon

```python
if save.OptionsListAccount[670] < 20
    then StringTools.replace(
        str(NotateNumber(Stuff2("CelestialSkullBonus", 0, 0), "MultiplierInfo")), "#", "x"
    ) + "_Class_EXP"
    else if save.OptionsListAccount[670] < 40
    then StringTools.replace(str(NotateNumber(Stuff2("CelestialSkullBonus", 0, 0), "MultiplierInfo")), "#", "x")
      + "_Class_EXP,temp" + StringTools.replace(str(NotateNumber(Stuff2("CelestialSkullBonus", 1, 0), "MultiplierInfo")), "#", "x")
      + "_Drop_Rate"
    else StringTools.replace(str(NotateNumber(Stuff2("CelestialSkullBonus", 0, 0), "MultiplierInfo")), "#", "x")
      + "_Class_EXP,temp" + StringTools.replace(str(NotateNumber(Stuff2("CelestialSkullBonus", 1, 0), "MultiplierInfo")), "#", "x")
      + "_Drop_Rate,temp" + StringTools.replace(str(NotateNumber(Stuff2("CelestialSkullBonus", 2, 0), "MultiplierInfo")), "#", "x")
      + "_Research_EXP"
```

**Uses:** `NotateNumber`, `Stuff2`  
**Reads:** `OptionsListAccount`  

### COMP_foodCost

```python
if round(save.OptionsListAccount[351]) == 1:
    if save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 4:
        return "250"
    elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 3:
        return "180"
    elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 2:
        return "150"
    elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 1:
        return "120"
    else:
        return "100"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 3:
    return "250"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 2:
    return "200"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 1:
    return "130"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 0:
    return "70"
else:
    return "0"
```

**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### COMP_foodtypeOdds

```python
if round(save.OptionsListAccount[351]) == 1:
    if save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 4:
        return "3"
    elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 3:
        return "2"
    elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 2:
        return "1.6"
    elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[160] == 1:
        return "1.25"
    else:
        return "1"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 0:
    return "0.2,0.4,0.4,1.33,1.33,1.33,5,5,5,26.66,26.66,26.66"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 1:
    return "0.6,0.7,0.7,2.66,2.66,2.66,8.33,8.33,8.33,21.66,21.66,21.66"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 2:
    return "1.4,1.25,1.25,6,6,6,13.36,13.36,13.36,12.66,12.66,12.66"
elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[194] == 3:
    return "3,2.25,2.25,8,8,8,18.83,18.83,18.83,4,4,4"
else:
    return "1"
```

**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Costs2TypeAnvilPA

```python
if save.AnvilPAstats[2] < 5:
    return "Grasslands1"
elif save.AnvilPAstats[2] < 15:
    return "Grasslands2"
elif save.AnvilPAstats[2] < 25:
    return "Grasslands3"
elif save.AnvilPAstats[2] < 40:
    return "Jungle1"
elif save.AnvilPAstats[2] < 55:
    return "Jungle3"
elif save.AnvilPAstats[2] < 70:
    return "Forest1"
elif save.AnvilPAstats[2] < 85:
    return "Forest3"
elif save.AnvilPAstats[2] < 100:
    return "DesertA1"
elif save.AnvilPAstats[2] < 115:
    return "DesertA3"
elif save.AnvilPAstats[2] < 130:
    return "DesertB1"
elif save.AnvilPAstats[2] < 150:
    return "DesertB3"
elif save.AnvilPAstats[2] < 175:
    return "DesertC1"
elif save.AnvilPAstats[2] < 200:
    return "DesertC2"
elif save.AnvilPAstats[2] < 225:
    return "DesertC4"
elif save.AnvilPAstats[2] < 250:
    return "SnowA2"
elif save.AnvilPAstats[2] < 280:
    return "SnowB1"
elif save.AnvilPAstats[2] < 310:
    return "SnowB3"
elif save.AnvilPAstats[2] < 350:
    return "SnowC1"
elif save.AnvilPAstats[2] < 375:
    return "SnowA4"
elif save.AnvilPAstats[2] < 410:
    return "GalaxyA1"
elif save.AnvilPAstats[2] < 440:
    return "GalaxyA3"
elif save.AnvilPAstats[2] < 470:
    return "GalaxyA4"
elif save.AnvilPAstats[2] < 500:
    return "GalaxyB1"
elif save.AnvilPAstats[2] < 540:
    return "GalaxyB3"
elif save.AnvilPAstats[2] < 600:
    return "GalaxyC1"
else:
    return "GalaxyC4"
```

**Reads:** `AnvilPAstats`  

### DamageDisplayFRFR

```python
if DamageDealed("Max") < 9999999 then ceil(DamageDealed("Min"))
  + ("~" + ceil(DamageDealed("Max"))) else if DamageDealed("Max") < 999999999 then ceil(DamageDealed("Min")
  / 1000) / 1000 + "[~" + ceil(DamageDealed("Max")
  / 1000) / 1000 + "[" else if DamageDealed("Max") < 99999999999 then ceil(DamageDealed("Min")
  / 100000) / 10 + "[~" + ceil(DamageDealed("Max")
  / 100000) / 10 + "[" else if DamageDealed("Max") < 9999999999999 then ceil(DamageDealed("Min")
  / 1000000) + "[~" + ceil(DamageDealed("Max")
  / 1000000) + "[" else if DamageDealed("Max") < 999999999999999 then ceil(DamageDealed("Min")
  / 1000000000) / 1000 + "!~" + ceil(DamageDealed("Max")
  / 1000000000) / 1000 + "!" else if DamageDealed("Max") < 100000000000000000 then ceil(DamageDealed("Min")
  / 100000000000) / 10 + "!~" + ceil(DamageDealed("Max")
  / 100000000000) / 10 + "!" else if DamageDealed("Max") < 10000000000000000000 then ceil(DamageDealed("Min")
  / 1000000000000) + "!~" + ceil(DamageDealed("Max")
  / 1000000000000) + "!" else if DamageDealed("Max") < 1000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 1000000000000000)
  / 1000 + "~" + ceil(DamageDealed("Max")
  / 1000000000000000) / 1000 else if DamageDealed("Max") < 100000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 100000000000000000)
  / 10 + "~" + ceil(DamageDealed("Max")
  / 100000000000000000) / 10 else if DamageDealed("Max") < 10000000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 1000000000000000000)
  + "~" + ceil(DamageDealed("Max")
  / 1000000000000000000) else if DamageDealed("Max") < 1000000000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 1000000000000000000
  / 1000) / 1000 + "棘~" + ceil(DamageDealed("Max")
  / 1000000000000000000 / 1000) / 1000
  + "棘" else if DamageDealed("Max") < 10000000000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 1000000000000000000
  / 100000) / 10 + "棘~" + ceil(DamageDealed("Max")
  / 1000000000000000000 / 100000)
  / 10 + "棘" else if DamageDealed("Max") < 1000000000000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 1000000000000000000
  / 1000000) + "棘~" + ceil(DamageDealed("Max")
  / 1000000000000000000 / 1000000)
  + "棘" else if DamageDealed("Max") < 1000000000000000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 1000000000000000000
  / 1000000000) / 1000 + "賃~" + ceil(DamageDealed("Max")
  / 1000000000000000000 / 1000000000)
  / 1000 + "賃" else if DamageDealed("Max") < 10000000000000000000000000000000000 then "|"
  + ceil(DamageDealed("Min") / 1000000000000000000
  / 100000000000) / 10 + "賃~" + ceil(DamageDealed("Max")
  / 1000000000000000000 / 100000000000)
  / 10 + "賃" else "|" + ceil(DamageDealed("Min")
  / 1000000000000000000 / 1000000000000)
  + "賃~" + ceil(DamageDealed("Max")
  / 1000000000000000000 / 1000000000000)
  + "賃"
```

**Uses:** `DamageDealed`  

**Follows on to:** [Max](DamageDealed.md#max), [Min](DamageDealed.md#min)

### Event_BigPetName

```python
"Guppy"
```

### Event_BoxDrop

```python
"Quest113"
```

### Event_BoxDropNAME

```python
"Presents"
```

### Event_CritterTown

```python
"Critter7"
```

### Event_Game_Name

```python
"The_Ticket"
```

### Event_GameAnimation

```python
"Ticketz"
```

### Event_InProgSentence

```python
"Get_Event_Points_by_playing_the_Ticket!_Collect_50_Presents"
```

### Event_NPCtype

```python
"Giftmas_Blobulyte"
```

### Event_SpectacularPetCost

```python
"390"
```

### Event_SpectacularPetType

```python
"178"
```

### EventShop_Rotation

```python
"3,25,41,68,38,42,69,70,71,46,47,72"
```

### ExpMultiFRFR

```python
cache.DNSM.ExArbiN = ExpMulti(0)
if cache.DNSM.ExArbiN >= 1000000000000000:
    return floor(cache.DNSM.ExArbiN / 1000000000000) + "!["
elif cache.DNSM.ExArbiN >= 100000000000000:
    return floor(cache.DNSM.ExArbiN / 100000000000) / 10 + "!["
elif cache.DNSM.ExArbiN >= 10000000000000:
    return floor(cache.DNSM.ExArbiN / 10000000000) / 100 + "!["
elif cache.DNSM.ExArbiN >= 1000000000:
    return floor(cache.DNSM.ExArbiN / 1000000) + "[{"
elif cache.DNSM.ExArbiN >= 100000000:
    return floor(cache.DNSM.ExArbiN / 100000) / 10 + "[{"
elif cache.DNSM.ExArbiN >= 10000000:
    return floor(cache.DNSM.ExArbiN / 10000) / 100 + "[{"
elif cache.DNSM.ExArbiN >= 1000:
    return floor(cache.DNSM.ExArbiN) + "{"
else:
    return str(NotateNumber(cache.DNSM.ExArbiN, "MultiplierInfo"))
```

**Uses:** `ExpMulti`, `NotateNumber`  
**Reads:** `DNSM`  

### FILLER

```python
"NONE"
```

### Justice_EnemyName

```python
str(CustomLists.HolesInfo[63 = Justice_EnemyName][floor(str(CustomLists.HolesInfo[62 = JusticeCases][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])]).split("|")[0])]).toUpperCase()
```

**Uses:** `split`, `toUpperCase`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### KillTempMonsters

```python
for index in range(len(save.MapMonstersList)):
    cache.DNSM.KTMdznn3 = len(save.MapMonstersList)
    if save.MapMonstersList[round(cache.DNSM.KTMdznn3 - (index + 1))].ActorEvents_1._TempMonster == 1:
        save.MonsterHP[round(cache.DNSM.KTMdznn3 - index)] = -69.42069
return "NONE"
```

**Reads:** `DNSM`, `MapMonstersList`, `MonsterHP`  

### StampNames

```python
NAME_OF_STAMP_value = round(
    cache.DNSM.NAME_OF_STAMP - 1000
    * floor(cache.DNSM.NAME_OF_STAMP / 1000) + 1
)
if floor(cache.DNSM.NAME_OF_STAMP / 1000) == 0:
    i = "StampA" + NAME_OF_STAMP_value
elif floor(cache.DNSM.NAME_OF_STAMP / 1000) == 1:
    i = "StampB" + NAME_OF_STAMP_value
else:
    i = "StampC" + NAME_OF_STAMP_value
return save.ItemDefinitionsGET[i].displayName
```

**Reads:** `DummyNumbersStatManager`, `ItemDefinitionsGET`  

### YourClass

```python
if save.CharacterClass < 5 or save.CharacterClass < 6:
    return "BEGINNER"
elif save.CharacterClass < 18:
    return "WARRIOR"
elif save.CharacterClass < 30:
    return "ARCHER"
elif save.CharacterClass < 250:
    return "MAGE"
else:
    return "NONE"
```

**Reads:** `CharacterClass`  
