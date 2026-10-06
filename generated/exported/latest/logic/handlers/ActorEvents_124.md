# ActorEvents_124

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customBlock_CreateMonster](#_customblock_createmonster)
- [_customBlock_MonsterKill](#_customblock_monsterkill)

---

### _customBlock_CreateMonster

**Inputs:** `e`, `i`, `s`

**Tables:** `RiftStuff[3][*]`, `WorshipBASEinfos[*][0]`

```python
RiftStuff_entry = CustomLists.RiftStuff[3][floor(RiftStuff("Mob", 0))]
save.dummyMonsterID = save.MonstersOnScreen[floor(save.CurrentMap)]
  + (getValueForScene(save.SceneEvents_n, "_NumberOfEnemiesTEMP") + 1)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP",
    getValueForScene(
        save.SceneEvents_n, "_NumberOfEnemiesTEMP"
    ) + 1
)
save.dummyMonsterTYPE = e
save.dummyMonsterNODE = i
save.DummyNumber = 1
save.DummyText3
save.DummyText3
if "Tree" == save.MonsterDefinitionsGET[e].Type:
    createRecycledActor(
        getActorType(1), s,
        save.NodeY[floor(i)] - 100
        + (save.MonsterDefinitionsGET[e].HeightOfMonster - 50) / 2, 2
    )
elif "Fish" == save.MonsterDefinitionsGET[e].Type:
    createRecycledActor(
        getActorType(1), s,
        save.NodeY[floor(i)] + 60, 2
    )
elif "PetByYourSide" == save.DummyText3
    or "PetInFenceYard" == save.DummyText3
    or "PetInTerritoryBattle" == save.DummyText3:
    i = getActorType(1)
    r = PetStuff(
        "Yoffset_PetSpawn",
        save.dummyMonsterTYPE, 0, 0
    )
    o = save.NodeY[floor(save.dummyMonsterNODE)]
    o -= save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster
    createRecycledActor(
        i, s, r
        + (
            o
            + (
                save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster - 50
            ) / 2
        ), 2
    )
else:
    i = getActorType(1)
    r = save.NodeY[floor(save.dummyMonsterNODE)]
    o = r - save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster
    createRecycledActor(
        i, s, o
        + (
            save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster - 50
        ) / 2, 2
    )
if "PetSummonSpawn" != save.DummyText3:
    i = save.MonsterHP
    r = floor(save.dummyMonsterID)
    i[r] = save.MonsterDefinitionsGET[save.dummyMonsterTYPE].MonsterHPTotal
if "BigBadGiantMonster" == save.DummyText3:
    i = save.MonsterHP
    r = floor(save.dummyMonsterID)
    i[r] = 40
        * save.MonsterDefinitionsGET[save.dummyMonsterTYPE].MonsterHPTotal
elif "PiratePlunderMonster" == save.DummyText3:
    i = save.MonsterHP
    r = floor(save.dummyMonsterID)
    i[r] = save.MonsterDefinitionsGET[save.dummyMonsterTYPE].MonsterHPTotal
        * max(10, Talent(1, 318 = PIRATE FLAG))
    if save.CurrentMap == 166:
        save.MonsterHP[floor(save.dummyMonsterID)] = RiftStuff("mobHP", 0)
            * max(10, Talent(1, 318 = PIRATE FLAG))
        if RiftStuff_entry != 0:
            getLastCreatedActor().setFilter([createHueFilter(RiftStuff_entry)])
        getLastCreatedActor().ActorEvents_1._MonsterType = "riftAll"
if "SuperBigBadGiantMonster" == save.DummyText3:
    i = save.MonsterHP
    r = floor(save.dummyMonsterID)
    i[r] = 100
        * save.MonsterDefinitionsGET[save.dummyMonsterTYPE].MonsterHPTotal
if "WorshipMobboSpawn" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][0]
        * save.PixelHelperActor[7].ActorEvents_340._GenINFO[24][0]
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
if "ArcaneMobSpawn" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = 10
      * save.MapMonstersList[0].ActorEvents_1._MonsterHPtot
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
if "CaveHound" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] *= max(1, Holes("AmpDebuff", 3, 0)
      * save.PixelHelperActor[25].ActorEvents_670._GenINFO[64])
        * pow(1.08, save.PixelHelperActor[25].ActorEvents_670._GenINFO[63])
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    getLastCreatedActor().ActorEvents_1._SizeMulti = min(
        4.5,
        (
            save.PixelHelperActor[25].ActorEvents_670._GenINFO[64]
            + min(3.5, 2 + 0.25 * floor((save.PixelHelperActor[25].ActorEvents_670._GenINFO[63]
              + randomInt(0, 70)) / 250))
        )
    )
    if getLastCreatedActor().getXVelocity() < 0:
        getLastCreatedActor().growTo(
            round(-100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    else:
        getLastCreatedActor().growTo(
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    i = getLastCreatedActor().ActorEvents_1._Monster0ffsetY
    getLastCreatedActor().ActorEvents_1._Monster0ffsetY = i
      + (12 * (getLastCreatedActor().ActorEvents_1._SizeMulti - 2))
if "reindeer" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = 3
        * save.MapMonstersList[0].ActorEvents_1._MonsterHPtot
        * pow(1.13, save.PixelHelperActor[8].ActorEvents_481._GenINFO[132])
    if save.MonsterHP[floor(save.dummyMonsterID)] < 1:
        save.MonsterHP[floor(save.dummyMonsterID)] = 1000000000
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
if not ("MonarchMush" != save.DummyText3 and "CenturionGolem" != save.DummyText3):
    if "MonarchMush" == save.DummyText3:
        save.MonsterHP[floor(save.dummyMonsterID)] = Holes("MonarchHP", 0, 0)
    else:
        save.MonsterHP[floor(save.dummyMonsterID)] = 250 * DamageDealed("Max")
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    getLastCreatedActor().ActorEvents_1._SizeMulti = 3.8
    if getLastCreatedActor().getXVelocity() < 0:
        getLastCreatedActor().growTo(
            round(-100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    else:
        getLastCreatedActor().growTo(
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    getLastCreatedActor().ActorEvents_1._Monster0ffsetY = 100
if "WormholeMobSpawn" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = 3
        * save.MonsterHP[floor(save.dummyMonsterID)]
        * pow(
            min(1.11, 1.04 + 0.01 * floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[83]
              / 20)),
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[83]
        )
    if save.CurrentMap == 166:
        save.MonsterHP[floor(save.dummyMonsterID)] = 3
            * RiftStuff("mobHP", 0)
            * pow(
                min(1.11, 1.04 + 0.01 * floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[83]
                  / 20)),
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[83]
            )
        RiftStuff_entry
        getLastCreatedActor().ActorEvents_1._MonsterType = "riftAll"
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    getLastCreatedActor().ActorEvents_1._SizeMulti = min(4.5, (1
      + 0.5 * floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[83] / 20)))
    if getLastCreatedActor().getXVelocity() < 0:
        getLastCreatedActor().growTo(
            round(-100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    else:
        getLastCreatedActor().growTo(
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    save.CurrentMap
if "GraveyardMobSpawn" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = 2
        * save.MonsterHP[floor(save.dummyMonsterID)]
    if save.CurrentMap == 166:
        save.MonsterHP[floor(save.dummyMonsterID)] = 2 * RiftStuff("mobHP", 0)
        getLastCreatedActor().ActorEvents_1._MonsterType = "riftAll"
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    getLastCreatedActor().ActorEvents_1._SizeMulti = 2
    if getLastCreatedActor().getXVelocity() < 0:
        getLastCreatedActor().growTo(
            round(-100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    else:
        getLastCreatedActor().growTo(
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
if "RiftBossSpawn" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = 30 * RiftStuff("mobHP", 0)
    getLastCreatedActor().ActorEvents_1._MonsterType = "riftAll"
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    getLastCreatedActor().ActorEvents_1._SizeMulti = 4.62
    getLastCreatedActor().growTo(
        round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
        round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
          / 100, 0.01, Easing.linear
    )
    if RiftStuff_entry != 0:
        getLastCreatedActor().setFilter([createHueFilter(RiftStuff_entry)])
if "RandomEventBossSpawn" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = 300
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    if "rocky" == getLastCreatedActor().ActorEvents_1._MonsterType:
        getLastCreatedActor().ActorEvents_1._SizeMulti = 7
        getLastCreatedActor().growTo(
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
    elif "iceknight" == getLastCreatedActor().ActorEvents_1._MonsterType
        or "Meteor" == getLastCreatedActor().ActorEvents_1._MonsterType:
        getLastCreatedActor().ActorEvents_1._SizeMulti = 3
        getLastCreatedActor().growTo(
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
            round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
              / 100, 0.01, Easing.linear
        )
elif "PartyOutsideDungMob" == save.DummyText3:
    save.MonsterHP[floor(save.dummyMonsterID)] = 10
        * save.MonsterHP[floor(save.dummyMonsterID)]
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    getLastCreatedActor().ActorEvents_1._SizeMulti = 3
    getLastCreatedActor().growTo(
        round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti) / 100,
        round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
          / 100, 0.01, Easing.linear
    )
elif Dungon() != -1:
    if Dungon() == 2:
        if getValueForScene(save.SceneEvents_n, "_RoomID") != 8:
            save.MonsterHP[floor(save.dummyMonsterID)] = ceil((1
              + ((save.NONdummies[24] - 1)
              / 6 + pow(floor((save.NONdummies[24] - 1) / 5) * (save.NONdummies[24] - 5), 1.35)))
              * CustomMaps.DungMobs[e][0]
              * save.PixelHelperActor[9].ActorEvents_498._GenINFO[5])
    else:
        save.MonsterHP[floor(save.dummyMonsterID)] = ceil(CustomMaps.DungMobs[e][0]
          * save.PixelHelperActor[9].ActorEvents_498._GenINFO[5])
    getLastCreatedActor().ActorEvents_1._MonsterHPtot = save.MonsterHP[floor(save.dummyMonsterID)]
    save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
save.MapMonstersList.push(getLastCreatedActor())
save.MonsterAlive[floor(save.dummyMonsterID)] = 1
save.MonsterWillDie[floor(save.dummyMonsterID)] = 0
if save.CurrentMap == 216:
    getLastCreatedActor().moveToTop()
```

**Uses:** `DamageDealed`, `Dungon`, `Holes`, `PetStuff`, `RiftStuff`, `Talent`, `WorshipStuff`, `getXVelocity`, `growTo`, `moveToTop`, `push`, `setFilter`  
**Reads:** `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyText3`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `NONdummies`, `NodeY`, `PixelHelperActor`, `SceneEvents_n`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  

### _customBlock_MonsterKill

**Inputs:** `e`

**Tables:** `NinjaInfo[30]`, `NonAFKmonsters`, `RiftStuff[2][*]`

```python
MultiKillPlay_value = cache.DNSM.AlchVials.MultiKillPlay / 100
if Talent(1, 280 = SMELTIN' ERRYDAY) / 100 > randomFloat():
    AFKcode(
        "Forge",
        Talent(2, 280 = SMELTIN' ERRYDAY)
    )
if Talent(1, 362 = WHALE WALLOP) > 0.5
    and TalentEnh(362 = WHALE WALLOP) > 0.5
    and randomFloat() < 0.5:
    AFKcode("Pets", 3)
if GetBuffBonuses(490, 1) > 0:
    save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[19] += Talent(1, 490 = CRANIUM COOKING)
        * (1 + cache.DNSM.AlchBubbles.AlchemyACTIVE / 100)
    AFKcode(
        "Cauldron",
        Talent(1, 490 = CRANIUM COOKING)
        * (1 + cache.DNSM.AlchBubbles.AlchemyACTIVE / 100)
    )
if GetBuffBonuses(585, 1) > 0 and ArcaneType("TesseractArcanist", 0, 0) == 1:
    for index in range(3):
        if "StatusArc" + index in e.ActorEvents_1._StatusList
            and len(save.MapBon[floor(save.CurrentMap)]) >= 3:
            save.MapBon[floor(save.CurrentMap)][index] += 1
            if save.PixelHelperActor[26].ActorEvents_713._GenINFO[42][0] == 1
                and save.PixelHelperActor[26].ActorEvents_713._GenINFO[42][30] == 0:
                save.PixelHelperActor[26].ActorEvents_713._GenINFO[42][5] = round(save.PixelHelperActor[26].ActorEvents_713._GenINFO[42][5]
                  - 1)
    if randomFloat() < ArcaneType("PrismaBubDropChance", 0, 0):
        save.PixelHelperActor[26].ActorEvents_713._GenINFO[43] = round(save.PixelHelperActor[26].ActorEvents_713._GenINFO[43]
          + 1)
        DropSomething(
            "Quest99", 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
            e.getX() + e.ActorEvents_1._Monster0ffsetX
              - 18, e.ActorEvents_1._MonsterNODE
        )
if GetBuffBonuses(168, 1) > 0
    and e.ActorEvents_1._MonsterType not in "crabcakeB shovelY sheepB slimeR snakeY filler".split(" ")
    and "StatusRoyal" in e.ActorEvents_1._StatusList:
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] = floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[77]
      + min(2, 1 + (ResearchStuff("Grid_Bonus", 191, 0) / 100 + randomFloat())))
    save.OptionsListAccount[138] += 1
    Reg_ach_add_status(239, 1)
if save.CurrentMap == 166:
    ActionBlock("RiftTaskProgress", "add", 0, 1)
    ActionBlock("RiftTaskProgress", "name", 14, 1)
    ActionBlock("RiftTaskProgress", "name", 15, 1)
    if "StatusSkull0" in e.ActorEvents_1._StatusList:
        ActionBlock("RiftTaskProgress", "name", 3, 1)
    if RiftStuff("Task", 0) == 2 and randomFloat() < TotalStats("Drop_Rarity") / 4000:
        DropSomething(
            "Quest74", 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
            e.getX() + e.ActorEvents_1._Monster0ffsetX
              - 18, e.ActorEvents_1._MonsterNODE
        )
    if RiftStuff("Task", 0) == 5
        or RiftStuff("Task", 0) == 12
        or RiftStuff("Task", 0) == 13:
        t = 0
        save.DummyNumber = 0
        while t < 6:
            i = t
            t += 1
            if i == 0
                and len(e.ActorEvents_1._StatusList) == 0
                or "StatusSkull" + i in e.ActorEvents_1._StatusList:
                if "StatusSkull" + i in e.ActorEvents_1._StatusList:
                    ActionBlock("RiftTaskProgress", "add", 12, round(1 + floor(i / 2)))
                    ActionBlock("RiftTaskProgress", "add", 13, round(1 + floor(i / 2)))
                save.dummyActor = []
                save.dummyActor.push(save.MapMonstersList[randomInt(0, len(save.MapMonstersList)
                  - 1)])
                s = 0
                while s < 150:
                    s += 1
                    save.dummyActor[0] = save.MapMonstersList[randomInt(0, len(save.MapMonstersList)
                      - 1)]
                    if save.MonsterAlive[floor(save.dummyActor[0].ActorEvents_1._MonsterID)] == 1
                        and save.dummyActor[0].ActorEvents_1._PetStatus == 0
                        and save.MonsterHP[floor(save.dummyActor[0].ActorEvents_1._MonsterID)] > 0.1
                        and save.dummyActor[0].ActorEvents_1._MonsterID != e.ActorEvents_1._MonsterID:
                        save.DummyNumber = 1
                        break
                if save.DummyNumber == 1:
                    if len(e.ActorEvents_1._StatusList) == 0:
                        if RiftStuff("Task", 0) == 5 or randomFloat() < 0.5:
                            AddStatusToMonster(
                                "StatusSkull0",
                                save.dummyActor[0], round(150 + 10 * i)
                            )
                    elif randomFloat() < 0.45:
                        AddStatusToMonster(
                            "StatusSkull" + round(i + 1),
                            save.dummyActor[0], round(150 + 10 * i)
                        )
                    save.MonsterHP[floor(save.dummyActor[0].ActorEvents_1._MonsterID)] = pow(1.5, i
                      + 1) * save.dummyActor[0].ActorEvents_1._MonsterHPtot
        if "StatusSkull6" in e.ActorEvents_1._StatusList:
            ActionBlock("RiftTaskProgress", "name", 5, 1)
if save.CurrentMap == 216
    and save.MonsterHP[floor(e.ActorEvents_1._MonsterID)] != -69.42069:
    if "caveA" == e.ActorEvents_1._MonsterType:
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[60] += 10
          * pow(1.1, floor(e.ActorEvents_1._PersNum2 / 100))
          * (1 + 20 * e.ActorEvents_1._PersNum2 / (e.ActorEvents_1._PersNum2 + 1000))
            * max(1, Holes("AmpMulti", 0, 0))
            * (
                1
                + save.PixelHelperActor[25].ActorEvents_670._GenINFO[185]
                * Holes("StudyBolaiaBonuses", 2, 0) / 100
            )
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[130] += 1
        if save.CharacterClass >= 0
            and save.CharacterClass < 7
            and save.PixelHelperActor[25].ActorEvents_670._GenINFO[130] > save.Holes[11][33]:
            save.Holes[11][33] = save.PixelHelperActor[25].ActorEvents_670._GenINFO[130]
        elif save.CharacterClass >= 7
            and save.CharacterClass < 18
            and save.PixelHelperActor[25].ActorEvents_670._GenINFO[130] > save.Holes[11][34]:
            save.Holes[11][34] = save.PixelHelperActor[25].ActorEvents_670._GenINFO[130]
        elif save.CharacterClass >= 18
            and save.CharacterClass < 30
            and save.PixelHelperActor[25].ActorEvents_670._GenINFO[130] > save.Holes[11][35]:
            save.Holes[11][35] = save.PixelHelperActor[25].ActorEvents_670._GenINFO[130]
        elif save.CharacterClass >= 30
            and save.CharacterClass < 999
            and save.PixelHelperActor[25].ActorEvents_670._GenINFO[130] > save.Holes[11][36]:
            save.Holes[11][36] = save.PixelHelperActor[25].ActorEvents_670._GenINFO[130]
        if "StatusSkull3" in e.ActorEvents_1._StatusList:
            save.PixelHelperActor[25].ActorEvents_670._GenINFO[184] = 1
            save.PixelHelperActor[25].ActorEvents_670._GenINFO[185] += 1
            save.PixelHelperActor[25].ActorEvents_670._GenINFO[62] = 1
    elif "caveB" == e.ActorEvents_1._MonsterType
        and e.ActorEvents_1._SizeMulti == 3.8
        and e.ActorEvents_1._TempMonster == 1:
        save.Holes[11][27] = 0
        save.Holes[11][26] = round(save.Holes[11][26] + 1)
        save.Holes[7][8] = round(save.Holes[7][8] + 1)
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[118] = Holes("createOpal", e.getXCenter(), 200)
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[118] = 0
    elif "caveC" == e.ActorEvents_1._MonsterType
        and e.ActorEvents_1._SizeMulti == 3.8
        and e.ActorEvents_1._TempMonster == 1:
        save.Holes[11][55] = round(save.Holes[11][55] + 1)
        save.Holes[7][14] = round(save.Holes[7][14] + 1)
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[118] = Holes("createOpal", e.getXCenter(), 200)
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[118] = 0
if e.ActorEvents_1._MonsterType not in CustomLists.NonAFKmonsters
    and e.ActorEvents_1._TempMonster == 0
    and "Tutorial" not in getCurrentSceneName()
    and save.Lv0[0] > 19:
    if min(ArbitraryCode("CrystalSpawnCAP"), ArbitraryCode("CrystalSpawn")) > randomFloat()
        or save.OptionsListAccount[101] < Thingies("GuaranteedCrystalMobs", 0, 0):
        if Summoning("GrimoireWraith", 0, 0) == 0
            and Windwalker("CompassTempest", 0, 0) == 0
            and ArcaneType("TesseractArcanist", 0, 0) == 0
            and (save.CharacterClass != 4 and save.CharacterClass != 5 or not (GetBuffBonuses(45, 1) > 0))
            and save.PixelHelperActor[27].ActorEvents_741._GenINFO[130] == 0
            and "caveD" != e.ActorEvents_1._MonsterType
            and "fm_rat" != e.ActorEvents_1._MonsterType:
            save.PixelHelperActor[27].ActorEvents_741._GenINFO[130] = 1
            if save.CurrentMap < 350
                and save.CurrentMap != 166
                and save.CurrentMap != 306:
                save.DummyText3 = "nah"
                save.OptionsListAccount[101] += 1
                UnlockHint(0, 20)
                save.DummyNumber = e.ActorEvents_1._MonsterNODE
                save.DummyText = "Crystal" + floor(save.CurrentMap / 50)
                temp = CustomMaps.MonsterDrops
                t = temp[save.DummyText][0]
                temp = CustomMaps.MonsterDrops
                t[2] = 100 * temp[e.ActorEvents_1._MonsterType][0][2]
                temp = save.MonsterDefinitionsGET
                i = temp[save.DummyText]
                temp = save.MonsterDefinitionsGET
                r = 15 * temp[e.ActorEvents_1._MonsterType].MonsterHPTotal
                i.MonsterHPTotal = r
                temp = save.MonsterDefinitionsGET
                i = temp[save.DummyText]
                r = 30 * ArbitraryCode("CrystalEmbiggener")
                temp = save.MonsterDefinitionsGET
                t = r * temp[e.ActorEvents_1._MonsterType].ExpGiven
                i.ExpGiven = t
                temp = save.MonsterDefinitionsGET
                i = temp[save.DummyText]
                temp = save.MonsterDefinitionsGET
                r = 2.5 * temp[e.ActorEvents_1._MonsterType].Defence
                i.Defence = r
                temp = save.MonsterDefinitionsGET
                t = temp[save.DummyText].Damages
                temp = save.MonsterDefinitionsGET
                t[0] = 2.5 * temp[e.ActorEvents_1._MonsterType].Damages[0]
                CreateMonster(
                    save.DummyText,
                    save.DummyNumber,
                    randomInt(
                        floor(save.NodeX[floor(save.DummyNumber)]),
                        floor(save.NodeLength[floor(save.DummyNumber)])
                    ) + 50
                )
    elif ArbitraryCode("GiantMob") > randomFloat()
        and save.CurrentMap != 166
        and save.CurrentMap != 43
        and save.CurrentMap != 216
        and save.CurrentMap != 306:
        if randomFloat() >= cache.DNSM.AlchBubbles.GiantsACTIVE / 100:
            save.OptionsListAccount[57] = 1 + save.OptionsListAccount[57]
        UnlockHint(2, 12)
        save.DummyNumber = e.ActorEvents_1._MonsterNODE
        save.DummyText = e.ActorEvents_1._MonsterType
        save.DummyText3 = "BigBadGiantMonster"
        CreateMonster(
            save.DummyText,
            save.DummyNumber,
            randomInt(
                floor(save.NodeX[floor(save.DummyNumber)]),
                floor(save.NodeLength[floor(save.DummyNumber)])
            ) + 50
        )
        save.DummyText3 = "nah"
    if GetBuffBonuses(318, 1) > 0 and save.CurrentMap != 306:
        if randomFloat() < 0.02 + 0.02 * TalentEnh(318 = PIRATE FLAG)
            or save.PixelHelperActor[8].ActorEvents_481._GenINFO[80] > 39
            or TalentEnh(318 = PIRATE FLAG) == 1
            and save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] >= 100:
            if save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] >= 100
                and TalentEnh(318 = PIRATE FLAG) == 1:
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] -= 25
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[80] = 0
            save.DummyText3 = "PiratePlunderMonster"
            if save.CurrentMap == 166:
                CreateMonster(
                    str(CustomLists.RiftStuff[2 = WormholeMob][floor(RiftStuff("Mob", 0))]), e.ActorEvents_1._MonsterNODE,
                    e.getXCenter()
                )
            else:
                CreateMonster(
                    e.ActorEvents_1._MonsterType, e.ActorEvents_1._MonsterNODE,
                    e.getXCenter()
                )
            AddStatusToMonster(
                "StatusPlunder",
                getLastCreatedActor(), 3600000
            )
            save.DummyText3 = "nah"
        elif save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] == 0:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[80] += 1
save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[9] += 1
if save.PixelHelperActor[3].ActorEvents_201._GenINFO[29] != 0
    and save.PixelHelperActor[3].ActorEvents_201._GenINFO[35] > 0:
    temp = save.MonsterDefinitionsGET
    ColosseumAction(temp[e.ActorEvents_1._MonsterType].ExpGiven, "score", "KILL")
    temp = save.MonsterDefinitionsGET
    if "a" == temp[e.ActorEvents_1._MonsterType].SpecialType:
        ColosseumAction(0.6, "multi", "eh")
    else:
        ColosseumAction(0.02, "multi", "eh")
if e.ActorEvents_1._TempMonster == 0
    and getValueForScene(save.SceneEvents_n, "_DefaultExpType") == 0:
    for index2 in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
        save.KillsLeft2Advance[floor(save.CurrentMap)][index2] -= (1
          + Summoning("VaultUpgBonus", 43, 0)
          / 100)
            * (ArbitraryCode("KillPerKill") + MultiKillPlay_value)
if "StatusPtyMob" in e.ActorEvents_1._StatusList
    and getValueForScene(save.SceneEvents_n, "_DefaultExpType") == 0:
    for index3 in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
        save.KillsLeft2Advance[floor(save.CurrentMap)][index3] -= 5
          * (ArbitraryCode("KillPerKill") + MultiKillPlay_value)
KilledMonsterType(e.ActorEvents_1._MonsterType)
if save.QuestComplete.Scripticus2 == 0 and "mushG" == e.ActorEvents_1._MonsterType:
    save.QuestStatus.Scripticus2[0] += 1
if save.QuestComplete.Promotheus4 == 0 and "babayaga" == e.ActorEvents_1._MonsterType:
    save.QuestStatus.Promotheus4[0] = 1
if save.QuestComplete.Picnic_Stowaway3 == 0
    and e.ActorEvents_1._TempMonster == 1
    and save.CurrentMap == 2
    and "mushG" == e.ActorEvents_1._MonsterType:
    save.QuestStatus.Picnic_Stowaway3[0] += 1
if save.QuestComplete.Typhoon1 == 0
    and e.ActorEvents_1._TempMonster == 1
    and save.CurrentMap == 2
    and "frogG" == e.ActorEvents_1._MonsterType:
    save.QuestStatus.Typhoon1[0] += 1
if "caveB" == e.ActorEvents_1._MonsterType:
    save.Holes[11][27] += (ArbitraryCode("KillPerKill") + MultiKillPlay_value)
        * Holes("XtraMushKillz", 0, 0)
    save.Holes[11][28] += (ArbitraryCode("KillPerKill") + MultiKillPlay_value)
        * Holes("XtraMushKillz", 0, 0)
elif "caveC" == e.ActorEvents_1._MonsterType:
    save.Holes[11][63] += (ArbitraryCode("KillPerKill") + MultiKillPlay_value)
if save.QuestComplete.Masterius1 == 0
    and save.QuestStatus.Masterius1[0] == 0
    and save.CharacterClass == 10:
    temp = save.NONdummies[62]
    if e.ActorEvents_1._MonsterType not in save.NONdummies[62]
        and len(save.NONdummies[62]) < 25:
        save.DummyText3 = "KillDialogueEarly"
        save.DummyNumber = 5
        if len(save.NONdummies[62]) < 25:
            save.DummyText = str(DialogueETC("Inner_Voice", "BOOOOM_TAKE_THAT!temp"
              + round(len(save.NONdummies[62]) + 1)
              + "_MONSTERS_DOWN,_ONLY_" + round(25 - (len(save.NONdummies[62]) + 1))
              + "_TO_GO!!", Player("actor")[0].getX()
              - 65, Player("actor")[0].getY()
              - 35))
        temp = save.NONdummies[62]
        temp[e.ActorEvents_1._MonsterType] = 1
        if len(save.NONdummies[62]) >= 25:
            save.QuestStatus.Masterius1[0] = 1
            temp = save.NONdummies[62]
            temp.asdf = str(DialogueETC("Inner_Voice", "BIG_TIME_W!_LETS_GO!_WE_WIPED_EM!_THEY_DONE_WITH!_LETS_GO_GET_OUR_MASTER_CLASS!", Player("actor")[0].getX()
              - 65, Player("actor")[0].getY()
              - 35))
if "mimicA" == e.ActorEvents_1._MonsterType
    and save.NPCdialogue.Bandit_Bob > 17
    and randomInt(1, 100) == 1:
    DropSomething(
        "Quest45", 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
        e.getX() + e.ActorEvents_1._Monster0ffsetX - 18, e.ActorEvents_1._MonsterNODE
    )
if "mushP" == e.ActorEvents_1._MonsterType and randomInt(1, 50) == 1:
    DropSomething(
        "OilBarrel2", 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
        e.getX() + e.ActorEvents_1._Monster0ffsetX - 18, e.ActorEvents_1._MonsterNODE
    )
if "fm_rat" == e.ActorEvents_1._MonsterType:
    if save.CharacterClass == 16:
        if randomFloat() < RoyalG("ParchmentDrop", 0, 0):
            DropSomething(
                "RGenh",
                floor(1 + RoyalG("ParchmentDouble", 0, 0)), 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
                e.getX() + e.ActorEvents_1._Monster0ffsetX
                  - 18, e.ActorEvents_1._MonsterNODE
            )
    else:
        DropSomething(
            "RGenhB", 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
            e.getX() + e.ActorEvents_1._Monster0ffsetX
              - 18, e.ActorEvents_1._MonsterNODE
        )
if save.CharacterClass == 16
    and "Crystal" not in e.ActorEvents_1._MonsterType
    and save.RoyalG[2][41] >= 1
    and save.RoyalG[3][1] == 0
    and len(save.RoyalMaps[floor(save.CurrentMap)]) > 2
    and randomFloat() < RoyalG("MarbleDrop", floor(save.CurrentMap / 50), 0) * max(1, 100 - save.RoyalG[3][5]):
    save.RoyalG[3][5] += 1
    DropSomething(
        "RGshard"
        + floor(
            save.CurrentMap / 50
        ), 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0, e.getX()
          + e.ActorEvents_1._Monster0ffsetX
          - 18, e.ActorEvents_1._MonsterNODE
    )
if "jarSand" == e.ActorEvents_1._MonsterType:
    if save.QuestComplete.Cowbo_Jones1 == 0:
        if save.QuestStatus.Cowbo_Jones1[0] > 4
            and save.QuestStatus.Cowbo_Jones1[0] < 10000:
            save.QuestStatus.Cowbo_Jones1[0] = 99999
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 16
            save.DummyText2 = str(DialogueETC("Lava_Flame2", "Whatcha_up_to_gamer?temp@_A_quest?_Cool._@_Wait,_HOW_many_kills??_Dude_He's_obviously_pranking_you..._@temp...there,_I_edited_your_Savefile._Go_complete_the_quest,_and_I'll_tell_him_to_stop_pranking.", 434, 50))
        elif save.QuestStatus.Cowbo_Jones1[0] < 10:
            save.QuestStatus.Cowbo_Jones1[0] += 1
    if save.QuestComplete.Cowbo_Jones2 == 0 and "Blank" == save.EquipmentOrder[0][0]:
        save.QuestStatus.Cowbo_Jones2[0] += 1
if "rockG" == e.ActorEvents_1._MonsterType:
    HxOverrides.remove(save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[5], 6)
if "slimeG" == e.ActorEvents_1._MonsterType
    and save.QuestComplete.Stiltzcho1 == 0
    and save.QuestStatus.Stiltzcho1[0] < 15:
    save.QuestStatus.Stiltzcho1[0] += 1
if "penguin" == e.ActorEvents_1._MonsterType:
    if save.QuestComplete.Yondergreen4 == 0 and randomInt(1, 120) == 1:
        DropSomething(
            "Quest62", 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
            e.getX() + e.ActorEvents_1._Monster0ffsetX
              - 18, e.ActorEvents_1._MonsterNODE
        )
elif save.QuestComplete.Eliteus1 == 0 and save.CurrentMap == 154:
    save.QuestStatus.Eliteus1[0] += 1
if save.QuestComplete.Picnic_Stowaway7 == 0 and save.CurrentMap == 24:
    if "jarSand" == e.ActorEvents_1._MonsterType:
        Script.engine.SceneEvents_25._SJkill = 1
        save.dummyDisplayPopup = "Quest10"
        save.DummyNumber = 1
        save.DummyList2 = save.dummyActor
        save.dummyActor = []
        save.dummyActor.push(0)
        save.dummyActor.push(0)
        save.dummyActor.push(e.ActorEvents_1._MonsterNODE)
        save.dummyActor.push(0)
        createRecycledActor(
            getActorType(44),
            e.getX() + e.ActorEvents_1._Monster0ffsetX - 18,
            save.NodeY[floor(e.ActorEvents_1._MonsterNODE)] - 36, 0
        )
        save.dummyActor = save.DummyList2
elif "ChestB1" == e.ActorEvents_1._MonsterType:
    if save.AnvilCraftStatus[0][38] == -1:
        DropSomething(
            "SmithingRecipes1", 0, 38, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
            e.getX() + e.ActorEvents_1._Monster0ffsetX
              - 18, e.ActorEvents_1._MonsterNODE
        )
elif save.CurrentMap == 72:
    if save.NONdummies[58] == 2
        and e.ActorEvents_1._SizeMulti > 2
        and len(e.ActorEvents_1._MonsterType) == 8
        and "Crystal" in e.ActorEvents_1._MonsterType:
        if randomFloat() < 0.01:
            cache.DNSM.KillcrzDTz = "Timecandy5"
        elif randomFloat() < 0.03:
            cache.DNSM.KillcrzDTz = "Timecandy4"
        elif randomFloat() < 0.08:
            cache.DNSM.KillcrzDTz = "Timecandy3"
        elif randomFloat() < 0.25:
            cache.DNSM.KillcrzDTz = "Timecandy2"
        else:
            cache.DNSM.KillcrzDTz = "Timecandy1"
        DropSomething(
            str(cache.DNSM.KillcrzDTz), 1, 0, 0, 0, e.ActorEvents_1._MonsterNODE, 0,
            e.getX() + e.ActorEvents_1._Monster0ffsetX
              - 18, e.ActorEvents_1._MonsterNODE
        )
elif not ("w6a5" != e.ActorEvents_1._MonsterType
    or save.QuestComplete.Woodlin_Elder3 != 0
    and save.QuestComplete.Woodlin_Elder4 != 0
    and save.QuestComplete.Woodlin_Elder5 != 0):
    temp = cache.DNSM
    temp.w6a5KlQ = cache.DNSM.w6a5KlQ + 1
if "Tutorial" not in getCurrentSceneName()
    and Ninja("EmporiumBonus", 7, 0) >= 0.5
    and e.ActorEvents_1._MonsterType in CustomLists.NinjaInfo[30 = OverkillQTY]:
    save.Ninja[105][CustomLists.NinjaInfo[30 = OverkillQTY].indexOf(e.ActorEvents_1._MonsterType)] += floor(e.ActorEvents_1._PersNum
      + 1)
if e.ActorEvents_1._TempMonster == 0
    and "Tutorial" not in getCurrentSceneName()
    and len(FirebaseStorage.getPartyMembers()) >= 2:
    r = FirebaseStorage.getPartyMembers()
    save.DummyList = r
    for i in range(len(save.DummyList)):
        temp = save.OtherPlayers
        if str(save.DummyList[i][0]) not in save.OtherPlayers:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[123] = new StringMap()
            break
        if round(i + 1) == len(save.DummyList):
            FirebaseStorage.partyOther(
                "PK@"
                + save.UserInfo[0], 0, 0, 0
            )
            i = save.PixelHelperActor[8].ActorEvents_481._GenINFO[123]
            e = str(save.UserInfo[0])
            r = save.PixelHelperActor[8].ActorEvents_481._GenINFO[123]
            r = 1 + r[str(save.UserInfo[0])]
            i[e] = r
```

**Uses:** `AFKcode`, `ActionBlock`, `AddStatusToMonster`, `ArbitraryCode`, `ArcaneType`, `ColosseumAction`, `CreateMonster`, `DialogueETC`, `DropSomething`, `GetBuffBonuses`, `Holes`, `KilledMonsterType`, `Ninja`, `Player`, `Reg_ach_add_status`, `ResearchStuff`, `RiftStuff`, `RoyalG`, `Summoning`, `Talent`, `TalentEnh`, `Thingies`, `TotalStats`, `UnlockHint`, `Windwalker`, `getX`, `getXCenter`, `getY`, `indexOf`, `push`, `split`  
**Reads:** `AnvilCraftStatus`, `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyText`, `DummyText2`, `DummyText3`, `EquipmentOrder`, `Holes`, `KillsLeft2Advance`, `Lv0`, `MapBon`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `NONdummies`, `NPCdialogue`, `Ninja`, `NodeLength`, `NodeX`, `NodeY`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `RoyalG`, `RoyalMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyDisplayPopup`  
