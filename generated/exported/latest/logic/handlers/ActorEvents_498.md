# ActorEvents_498

12 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_Dungeon2Eventb](#_customevent_dungeon2eventb)
- [_customEvent_Dungeon3EventsA](#_customevent_dungeon3eventsa)
- [_customEvent_DungeonStuffs](#_customevent_dungeonstuffs)
- [_customEvent_DungeonStuffs2](#_customevent_dungeonstuffs2)
- [_customEvent_DungeonStuffs3](#_customevent_dungeonstuffs3)
- [_customEvent_DungeonStuffsTWO](#_customevent_dungeonstuffstwo)
- [_event_](#_event_)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_4](#_event_4)
- [_event_PARTYACTIONS](#_event_partyactions)
- [init](#init)

---

### _customEvent_Dungeon2Eventb

**Tables:** `RANDOlist[33][*]`

```python
if this._TRIGGEREDtext.indexOf("Map") == 0:
    if "Map10" == this._TRIGGEREDtext:
        this._GenINFO[1] = 135
        runLater(20, this.actor) given e:
            for index in range(5):
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = pow(2, index)
                if index == 0:
                    CreateMonster("crabcake", 4, 918)
                elif index == 1:
                    CreateMonster("crabcake", 9, 1206)
                elif index == 2:
                    CreateMonster("crabcake", 2, 1584)
                elif index == 3:
                    CreateMonster("crabcake", 0, 776)
                else:
                    CreateMonster("crabcake", 1, 340)
                AddStatusToMonster(
                    "StatusMultiCombat",
                    getLastCreatedActor(), 10000
                )
                if index > 0.5:
                    AddStatusToMonster(
                        "StatusSkull" + round(index),
                        getLastCreatedActor(), 36000
                    )
                getLastCreatedActor().ActorEvents_1._Frozen = 1
                getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
                getLastCreatedActor().setXVelocity(0)
            e = 0
            while e < 10:
                e += 1
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
                CreateMonster(
                    "crabcake", 5,
                    randomInt(
                        floor(save.NodeX[5]),
                        floor(save.NodeLength[5])
                    )
                )
            e = 0
            while e < 4:
                e += 1
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 6
                CreateMonster(
                    "crabcake", 6,
                    randomInt(
                        floor(save.NodeX[6]),
                        floor(save.NodeLength[6])
                    )
                )
                AddStatusToMonster(
                    "StatusSkull2",
                    getLastCreatedActor(), 36000
                )
            save.DummyNumber5 = 9
            save.DummyText3 = "Switch"
            createRecycledActor(
                getActorType(358), 1362,
                floor(
                    save.NodeY[floor(save.DummyNumber5)] - 50
                ), 0
            )
            save.DummyNumber5 = 6
            save.DummyText3 = "Switch"
            createRecycledActor(
                getActorType(358), 1532,
                floor(
                    save.NodeY[floor(save.DummyNumber5)] - 50
                ), 0
            )
            save.DummyNumber5 = 5
            save.DummyText3 = "Switch"
            createRecycledActor(
                getActorType(358), 384,
                floor(
                    save.NodeY[floor(save.DummyNumber5)] - 50
                ), 0
            )
            save.DummyNumber5 = 0
            save.DummyText3 = "Switch"
            createRecycledActor(
                getActorType(358), 930,
                floor(
                    save.NodeY[floor(save.DummyNumber5)] - 50
                ), 0
            )
        runLater(40, this.actor) given e:
            for index2 in range(5): # walks save.MapMonstersList[1..5]
                if index2 == 0 or index2 == 4:
                    save.MapMonstersList[index2 + 1].growTo(3, 3, 0.01, Easing.linear)
                else:
                    save.MapMonstersList[index2 + 1].growTo(-3, 3, 0.01, Easing.linear)
                save.MapMonstersList[index2 + 1].ActorEvents_1._SizeMulti = 3
    elif "Map11" == this._TRIGGEREDtext:
        this._GenINFO[1] = 150
        runLater(20, this.actor):
            save.WeaponType = 12
            save.DummyNumber = 9
            save.DummyNumber3 = 1
            createRecycledActor(
                getActorType(198), 115,
                save.NodeY[9] - 26, 0
            )
            getLastCreatedActor().setXVelocity(
                randomInt(4, 16) * pow(-1, randomInt(0, 1))
            )
            createRecycledActor(
                getActorType(198), 265,
                save.NodeY[9] - 26, 0
            )
            getLastCreatedActor().setXVelocity(
                randomInt(4, 16) * pow(-1, randomInt(0, 1))
            )
            createRecycledActor(
                getActorType(198), 415,
                save.NodeY[9] - 26, 0
            )
            getLastCreatedActor().setXVelocity(
                randomInt(4, 16) * pow(-1, randomInt(0, 1))
            )
            createRecycledActor(
                getActorType(198), 565,
                save.NodeY[9] - 26, 0
            )
            getLastCreatedActor().setXVelocity(
                randomInt(4, 16) * pow(-1, randomInt(0, 1))
            )
        runPeriodically(3000, this.actor) given t:
            if this._GenINFO[49] == 0:
                t = 0
                while t < 8:
                    i = [t++]
                    runLater(1000 * (0.15 + 0.15
                      * i[0]), this.actor) with e = i given t:
                        save.WeaponType = 2
                        save.DummyList = []
                        save.DummyNumber = randomInt(3, 6)
                        save.DummyList.push(randomInt(floor(save.NodeX[floor(save.DummyNumber)]
                          + 40), floor(save.NodeLength[floor(save.DummyNumber)]
                          - 40)))
                        save.DummyList.push(save.NodeY[floor(save.DummyNumber)])
                        createRecycledActor(
                            getActorType(198), 400
                              + 50 * e[0], 584 + 20
                              * pow(-1, e[0]), 0
                        )
        i = 0
        while i < 50:
            s = i++
            runLater(1000 * (1 + 30.4 * s), this.actor) given t:
                if this._GenINFO[49] == 0:
                    t = 0
                    while t < 16:
                        i = [t++]
                        runLater(1000 * (1.9 + 1.9
                          * i[0]), this.actor) with t = i given i:
                            this._DungINFO[0] = floor(t[0] / 2)
                            for index3 in range(8):
                                if index3 != CustomLists.RANDOlist[33][floor(min(7, this._DungINFO[0] + 1))]
                                    and index3 != CustomLists.RANDOlist[33][floor(this._DungINFO[0])]:
                                    save.WeaponType = 10
                                    save.DummyNumber4 = 7
                                    save.DummyNumber3 = 1
                                    createRecycledActor(
                                        getActorType(198), 452 + 53 * index3,
                                        save.NodeY[7] - 26, 0
                                    )
        runPeriodically(3100, this.actor):
            if this._GenINFO[49] == 0:
                save.WeaponType = 0
                createRecycledActor(
                    getActorType(478), 828,
                    save.NodeY[1] - 30, 0
                )
                runLater(1550, this.actor):
                    save.WeaponType = 0
                    createRecycledActor(
                        getActorType(478), 828,
                        save.NodeY[2] - 30, 0
                    )
    elif "Map12" == this._TRIGGEREDtext:
        this._GenINFO[1] = 200
        runLater(20, this.actor):
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 3
            CreateMonster("steak", 0, 800)
            AddStatusToMonster(
                "StatusSkull1",
                getLastCreatedActor(), 36000
            )
            AddStatusToMonster(
                "StatusBuffDmg",
                getLastCreatedActor(), 36000
            )
            save.DummyText3 = "nah"
            getLastCreatedActor().ActorEvents_1._Frozen = 1
            getLastCreatedActor().ActorEvents_1._SizeMulti = 2
            getLastCreatedActor().setXVelocity(-2)
        runLater(40, this.actor):
            save.MapMonstersList[1].growTo(-3, 3, 0.01, Easing.linear)
    elif "Map13" == this._TRIGGEREDtext:
        this._GenINFO[1] = 100
        runLater(20, this.actor) given i:
            for s in range(30):
                runLater(1000 * round(160 * (s + 3) / (s + 18) - 24), this.actor):
                    if this._GenINFO[49] == 0:
                        this._DummyNumber = randomInt(0, 5)
                        while this._DummyNumber == 3 or this._DummyNumber == 4:
                            this._DummyNumber = randomInt(0, 5)
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 3
                        CreateMonster(
                            "target", this._DummyNumber,
                            randomInt(
                                floor(save.NodeX[floor(this._DummyNumber)]),
                                floor(save.NodeLength[floor(this._DummyNumber)])
                            )
                        )
                        getLastCreatedActor().ActorEvents_1._PersNum = 16
            runPeriodically(1000, this.actor) given e:
                for index4 in range((len(save.MapMonstersList) - 1)): # walks save.MonsterHP[2..1 + (len(save.MapMonstersList) - 1)]
                    if save.MonsterHP[index4 + 2] > 0
                        and "target" == save.MapMonstersList[index4 + 1].ActorEvents_1._MonsterType:
                        save.MapMonstersList[index4 + 1].ActorEvents_1._PersNum -= 1
                        if save.MapMonstersList[index4 + 1].ActorEvents_1._PersNum == 2:
                            save.MapMonstersList[index4 + 1].fadeTo(0, 2, Easing.linear)
                        if save.MapMonstersList[index4 + 1].ActorEvents_1._PersNum <= 0:
                            save.MonsterHP[index4 + 2] = -69.42069
    elif "Map14" == this._TRIGGEREDtext:
        this._GenINFO[1] = 200
        runLater(20, this.actor) given t:
            save.DummyNumber5 = 0
            save.DummyText3 = "Switch"
            createRecycledActor(
                getActorType(358), 1103,
                floor(
                    save.NodeY[floor(save.DummyNumber5)] - 50
                ), 0
            )
            t = 0
            while t < 10:
                t += 1
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
                CreateMonster(
                    "steakR", 1,
                    randomInt(
                        floor(save.NodeX[1] + 200),
                        floor(save.NodeLength[1])
                    )
                )
            runPeriodically(4000, this.actor):
                if this._GenINFO[49] == 0:
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
                    CreateMonster(
                        "steakR", 1,
                        randomInt(
                            floor(save.NodeX[1] + 200),
                            floor(save.NodeLength[1])
                        )
                    )
    elif "Map15" == this._TRIGGEREDtext:
        this._GenINFO[54] = 15
        this._GenINFO[1] = 120
        runLater(20, this.actor) given i:
            for s in range(4):
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
                if s == 3:
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 100000
                CreateMonster("crabcake", min(s, 2), round(412 + 330 * floor(s / 3)))
                AddStatusToMonster(
                    "StatusMultiCombat",
                    getLastCreatedActor(), 10000
                )
                getLastCreatedActor().ActorEvents_1._Frozen = 1
                getLastCreatedActor().setXVelocity(0)
                if s == 1:
                    getLastCreatedActor().setFilter([createHueFilter(118)])
                elif s == 2:
                    getLastCreatedActor().setFilter([createHueFilter(224)])
            this._DungINFO[1] = save.MapMonstersList[4]
            i = 0
            while i < 4:
                s = [i++]
                if s[0] == 3:
                    runLater(10, this.actor) with e = s:
                        save.MapMonstersList[e[0]
                          + 1].growTo(-5, 5, 0.01, Easing.linear)
                else:
                    runLater(10, this.actor) with e = s:
                        save.MapMonstersList[e[0]
                          + 1].growTo(-2, 2, 0.01, Easing.linear)
            runPeriodically(9000, this.actor):
                this._DungINFO[1].clearFilters()
                if this._DungINFO[0] == 0:
                    this._DungINFO[1].setFilter([createHueFilter(118)])
                elif this._DungINFO[0] == 1:
                    this._DungINFO[1].setFilter([createHueFilter(224)])
                this._DungINFO[0] += 1
                if this._DungINFO[0] >= 3:
                    this._DungINFO[0] = 0
            runPeriodically(250, this.actor) given t:
                if this._DungINFO[2] > 0:
                    save.MonsterHP[floor(this._DungINFO[1].ActorEvents_1._MonsterID)] -= 0.2
                      * this._DungINFO[1].ActorEvents_1._MonsterHPtot
                    save.dummyDamageDealt = 9999
                    save.DummyList = []
                    save.DummyList.push("PartyMemberDmg")
                    save.DummyText2 = str(CreateDmgPixel(1, this._DungINFO[1], save.DummyList))
                    save.DummyList = []
                elif this._DungINFO[2] < 0:
                    save.MonsterHP[floor(this._DungINFO[1].ActorEvents_1._MonsterID)] += 0.1
                      * this._DungINFO[1].ActorEvents_1._MonsterHPtot
                this._DungINFO[2] = 0
    elif "Map16" == this._TRIGGEREDtext:
        this._GenINFO[1] = 110
        runLater(20, this.actor) given i:
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster("totem", 3, 50)
            AddStatusToMonster(
                "StatusMultiCombat",
                getLastCreatedActor(), 10000
            )
            getLastCreatedActor().ActorEvents_1._Frozen = 1
            getLastCreatedActor().setXVelocity(0)
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster("totem", 3, 1450)
            AddStatusToMonster(
                "StatusMultiCombat",
                getLastCreatedActor(), 10000
            )
            getLastCreatedActor().ActorEvents_1._Frozen = 1
            getLastCreatedActor().setXVelocity(0)
            runLater(10, this.actor):
                save.MapMonstersList[2].growTo(-2, 2, 0.01, Easing.linear)
            i = 0
            while i < 30:
                s = i++
                runLater(1000 * (2 * (s + 1) + 7 * max(s - 3, 0)), this.actor) given i:
                    if this._GenINFO[49] == 0:
                        for index5 in range(2):
                            if this._DungINFO[index5] == 0:
                                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
                                if randomFloat() < 0.37:
                                    this._DT = "crabcake"
                                elif randomFloat() < 0.4:
                                    this._DT = "coconut"
                                elif randomFloat() < 0.2:
                                    this._DT = "steakR"
                                else:
                                    this._DT = "mimicA"
                                CreateMonster(this._DT, 3, round(100
                                  + 1300 * floor(index5)))
                                getLastCreatedActor().ActorEvents_1._Frozen = 1
                                getLastCreatedActor().setXVelocity(round(save.MonsterDefinitionsGET[this._DT].MoveSPEED
                                  * pow(-1, index5 + 2)
                                  * 0.25))
                                if index5 == 1:
                                    getLastCreatedActor().growTo(
                                        -2, 2, 0.01, Easing.linear
                                    )
                                else:
                                    getLastCreatedActor().growTo(
                                        2, 2, 0.01, Easing.linear
                                    )
        runPeriodically(1000, this.actor):
            if this._GenINFO[49] == 0
                and this._DungINFO[0] == 1
                and this._DungINFO[1] == 1:
                this._GenINFO[1] = 0
                this._GenINFO[54] = round(max(this._GenINFO[1]
                  - (save.TimeAway.GlobalTime - this._GenINFO[0]), 1))
    elif "Map17" == this._TRIGGEREDtext:
        this._GenINFO[1] = 120
        createRecycledActor(
            getActorType(53), 1081, 382, 0
        )
        getLastCreatedActor().setAnimation("Rop")
        runLater(20, this.actor) given e:
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 1,
                randomInt(
                    floor(save.NodeX[1]),
                    floor(save.NodeLength[1])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 1,
                randomInt(
                    floor(save.NodeX[1]),
                    floor(save.NodeLength[1])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 3,
                randomInt(
                    floor(save.NodeX[3]),
                    floor(save.NodeLength[3])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 3,
                randomInt(
                    floor(save.NodeX[3]),
                    floor(save.NodeLength[3])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 3,
                randomInt(
                    floor(save.NodeX[3]),
                    floor(save.NodeLength[3])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 3,
                randomInt(
                    floor(save.NodeX[3]),
                    floor(save.NodeLength[3])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 2,
                randomInt(
                    floor(save.NodeX[2]),
                    floor(save.NodeLength[2])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 2,
                randomInt(
                    floor(save.NodeX[2]),
                    floor(save.NodeLength[2])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 2,
                randomInt(
                    floor(save.NodeX[2]),
                    floor(save.NodeLength[2])
                )
            )
            e = 0
            while e < 5:
                e += 1
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
                CreateMonster(
                    "potatoB", 5,
                    randomInt(
                        floor(save.NodeX[5]),
                        floor(save.NodeLength[5])
                    )
                )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 4,
                randomInt(
                    floor(save.NodeX[4]),
                    floor(save.NodeLength[4])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 4,
                randomInt(
                    floor(save.NodeX[4]),
                    floor(save.NodeLength[4])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 4,
                randomInt(
                    floor(save.NodeX[4]),
                    floor(save.NodeLength[4])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 4,
                randomInt(
                    floor(save.NodeX[4]),
                    floor(save.NodeLength[4])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 6,
                randomInt(
                    floor(save.NodeX[6]),
                    floor(save.NodeLength[6])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 6,
                randomInt(
                    floor(save.NodeX[6]),
                    floor(save.NodeLength[6])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 7,
                randomInt(
                    floor(save.NodeX[7]),
                    floor(save.NodeLength[7])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 7,
                randomInt(
                    floor(save.NodeX[7]),
                    floor(save.NodeLength[7])
                )
            )
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = 1
            CreateMonster(
                "potatoB", 7,
                randomInt(
                    floor(save.NodeX[7]),
                    floor(save.NodeLength[7])
                )
            )
    else:
        this._customEvent_Dungeon2EventcReal()
elif this._TRIGGEREDtext.indexOf("DestroyMap") == 0:
    if "DestroyMap10" == this._TRIGGEREDtext
        or "DestroyMap11" == this._TRIGGEREDtext
        or "DestroyMap12" == this._TRIGGEREDtext:
        i = 0
        while i < len(save.MonsterHP):
            s = i
            i += 1
            if s != 1:
                save.MonsterHP[s] = -69.42069
    elif "DestroyMap13" == this._TRIGGEREDtext
        or "DestroyMap15" == this._TRIGGEREDtext
        or "DestroyMap16" == this._TRIGGEREDtext:
        i = 0
        while i < len(save.MonsterHP):
            s = i
            i += 1
            if s != 1:
                save.MonsterHP[s] = -69.42069
    elif "DestroyMap14" == this._TRIGGEREDtext:
        i = 0
        r = getActorsOfType(getActorType(358))
        while i < len(r):
            s = r[i]
            i += 1
            if not (null == s or s.dead or s.recycled):
                if "Switch" == s.getAnimation():
                    recycleActor(s)
        i = 0
        while i < len(save.MonsterHP):
            s = i
            i += 1
            if s != 1:
                save.MonsterHP[s] = -69.42069
    elif "DestroyMap17" == this._TRIGGEREDtext:
        i = 0
        while i < len(save.MonsterHP):
            s = i
            i += 1
            if s != 1:
                save.MonsterHP[s] = -69.42069
        i = 0
        r = getActorsOfType(getActorType(358))
        while i < len(r):
            s = r[i]
            i += 1
            if not (null == s or s.dead or s.recycled):
                recycleActor(s)
    else:
        this._customEvent_Dungeon2EventcReal()
```

**Uses:** `AddStatusToMonster`, `CreateDmgPixel`, `CreateMonster`, `_customEvent_Dungeon2EventcReal`, `clearFilters`, `fadeTo`, `getAnimation`, `growTo`, `indexOf`, `push`, `setAnimation`, `setFilter`, `setXVelocity`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText2`, `DummyText3`, `MapMonstersList`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeLength`, `NodeX`, `NodeY`, `PixelHelperActor`, `TimeAway`, `WeaponType`, `dummyDamageDealt`  

### _customEvent_Dungeon3EventsA

**Tables:** `Dungeon3Jobs`, `Dungeon3Jobs[*][1]`, `Dungeon3Jobs[*][3]`

```python
UserInfo_entry = str(save.UserInfo[0])
if "a" in this._TRIGGEREDtext:
    runLater(40, this.actor) given i:
        i = 0
        while i < 6:
            s = i++
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = pow(12, this._GenINFO[60])
              * max(1, 2 * (this._GenINFO[60] - 1))
              * (pow(s, 1.5) + pow(1.4, s))
            if s == 0:
                CreateMonster("iceknight", 11, 300)
            elif s == 1:
                CreateMonster("iceknight", 9, 1175)
            elif s == 2:
                CreateMonster("iceknight", 5, 150)
            elif s == 3:
                CreateMonster("iceknight", 3, 1626)
            elif s == 4:
                CreateMonster("iceknight", 0, 626)
            else:
                CreateMonster("iceknight", 0, 783)
            AddStatusToMonster(
                "StatusMultiCombat",
                getLastCreatedActor(), 10000
            )
            if s + 2 * this._GenINFO[60] > 0.5:
                AddStatusToMonster(
                    "StatusSkull" + round(s + 2 * this._GenINFO[60]),
                    getLastCreatedActor(), 36000
                )
            getLastCreatedActor().ActorEvents_1._Frozen = 1
            getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
            getLastCreatedActor().setXVelocity(0)
            runLater(40, this.actor) given e:
                e = 0
                i = getActorsOfType(getActorType(1))
                while e < len(i):
                    a = i[e]
                    e += 1
                    if not (null == a or a.dead or a.recycled):
                        if "iceknight" == a.ActorEvents_1._MonsterType
                            and (a.ActorEvents_1._MonsterNODE == 9 or a.ActorEvents_1._MonsterNODE == 5 or a.ActorEvents_1._MonsterNODE == 0 and a.getX() < 700):
                            a.growTo(-2, 2, 0.01, Easing.linear)
        save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = pow(20, this._GenINFO[60])
          * max(1, 4 * (this._GenINFO[60] - 1))
        CreateMonster("iceBossZ", 4, 1047)
        if this._GenINFO[60] == 1:
            getLastCreatedActor().setFilter([createHueFilter(220)])
        elif this._GenINFO[60] == 2:
            getLastCreatedActor().setFilter([createHueFilter(290)])
        AddStatusToMonster(
            "StatusMultiCombat",
            getLastCreatedActor(), 10000
        )
        AddStatusToMonster(
            "StatusBlockFull",
            getLastCreatedActor(), 10000
        )
        getLastCreatedActor().ActorEvents_1._Frozen = 1
        getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
        getLastCreatedActor().setXVelocity(0)
        runLater(40, this.actor) given e:
            e = 0
            i = getActorsOfType(getActorType(1))
            while e < len(i):
                a = i[e]
                e += 1
                if not (null == a or a.dead or a.recycled):
                    if "iceBossZ" == a.ActorEvents_1._MonsterType:
                        a.growTo(-2, 2, 0.01, Easing.linear)
if "b" in this._TRIGGEREDtext:
    runLater(20, this.actor) given t:
        for i in range(5):
            this._DummyNumber = i
            i = 0
            while i < 6:
                i += 1
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = pow(10, this._GenINFO[60])
                  * max(1, 2 * (this._GenINFO[60] - 1))
                if this._DummyNumber == 0:
                    CreateMonster(
                        "flake", 12,
                        randomInt(
                            floor(save.NodeX[12]),
                            floor(save.NodeLength[12])
                        )
                    )
                elif this._DummyNumber == 1:
                    CreateMonster(
                        "mamoth", 8,
                        randomInt(
                            floor(save.NodeX[8]),
                            floor(save.NodeLength[8])
                        )
                    )
                elif this._DummyNumber == 2:
                    CreateMonster(
                        "snowball", 7,
                        randomInt(
                            floor(save.NodeX[7]),
                            floor(save.NodeLength[7])
                        )
                    )
                elif this._DummyNumber == 3:
                    CreateMonster(
                        "thermostat", 2,
                        randomInt(
                            floor(save.NodeX[2]),
                            floor(save.NodeLength[2])
                        )
                    )
                else:
                    CreateMonster(
                        "eye", 1,
                        randomInt(
                            floor(save.NodeX[1]),
                            floor(save.NodeLength[1])
                        )
                    )
                if this._GenINFO[60] > 0:
                    AddStatusToMonster(
                        "StatusSkull" + 2 * this._GenINFO[60],
                        getLastCreatedActor(), 36000
                    )
                getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
if "c" in this._TRIGGEREDtext and this._DungINFO[29] == 0:
    for index in range(5):
        r = 0
        this._DummyNumber = 0
        temp = getActorsOfType(getActorType(1))
        while r < len(temp):
            o = temp[r]
            r += 1
            if not (null == o or o.dead or o.recycled):
                if index == 0
                    and "flake" == o.ActorEvents_1._MonsterType
                    or index == 1
                    and "mamoth" == o.ActorEvents_1._MonsterType
                    or index == 2
                    and "snowball" == o.ActorEvents_1._MonsterType
                    or index == 3
                    and "thermostat" == o.ActorEvents_1._MonsterType
                    or index == 4
                    and "eye" == o.ActorEvents_1._MonsterType:
                    this._DummyNumber += 1
        if this._DummyNumber < 6 + 4 * this._GenINFO[94][1]:
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[5] = pow(10, this._GenINFO[60])
              * max(1, 2 * (this._GenINFO[60] - 1))
            if index == 0 and "0" in this._TRIGGEREDtext:
                runLater(1000 * (12 - 2 * this._GenINFO[94][1]), this.actor):
                    if this._DungINFO[29] == 0:
                        CreateMonster(
                            "flake", 12,
                            randomInt(
                                floor(save.NodeX[12]),
                                floor(save.NodeLength[12])
                            )
                        )
                        if this._GenINFO[60] > 0:
                            AddStatusToMonster(
                                "StatusSkull" + 2 * this._GenINFO[60],
                                getLastCreatedActor(), 36000
                            )
                        getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
            elif index == 1 and "1" in this._TRIGGEREDtext:
                runLater(1000 * (12 - 2 * this._GenINFO[94][1]), this.actor):
                    if this._DungINFO[29] == 0:
                        CreateMonster(
                            "mamoth", 8,
                            randomInt(
                                floor(save.NodeX[8]),
                                floor(save.NodeLength[8])
                            )
                        )
                        if this._GenINFO[60] > 0:
                            AddStatusToMonster(
                                "StatusSkull" + 2 * this._GenINFO[60],
                                getLastCreatedActor(), 36000
                            )
                        getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
            elif index == 2 and "2" in this._TRIGGEREDtext:
                runLater(1000 * (12 - 2 * this._GenINFO[94][1]), this.actor):
                    if this._DungINFO[29] == 0:
                        CreateMonster(
                            "snowball", 7,
                            randomInt(
                                floor(save.NodeX[7]),
                                floor(save.NodeLength[7])
                            )
                        )
                        if this._GenINFO[60] > 0:
                            AddStatusToMonster(
                                "StatusSkull" + 2 * this._GenINFO[60],
                                getLastCreatedActor(), 36000
                            )
                        getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
            elif index == 3 and "3" in this._TRIGGEREDtext:
                runLater(1000 * (12 - 2 * this._GenINFO[94][1]), this.actor):
                    if this._DungINFO[29] == 0:
                        CreateMonster(
                            "thermostat", 2,
                            randomInt(
                                floor(save.NodeX[2]),
                                floor(save.NodeLength[2])
                            )
                        )
                        if this._GenINFO[60] > 0:
                            AddStatusToMonster(
                                "StatusSkull" + 2 * this._GenINFO[60],
                                getLastCreatedActor(), 36000
                            )
                        getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
            elif "4" in this._TRIGGEREDtext:
                runLater(1000 * (12 - 2 * this._GenINFO[94][1]), this.actor):
                    if this._DungINFO[29] == 0:
                        CreateMonster(
                            "eye", 1,
                            randomInt(
                                floor(save.NodeX[1]),
                                floor(save.NodeLength[1])
                            )
                        )
                        if this._GenINFO[60] > 0:
                            AddStatusToMonster(
                                "StatusSkull" + 2 * this._GenINFO[60],
                                getLastCreatedActor(), 36000
                            )
                        getLastCreatedActor().ActorEvents_1._MonsterMoving = 1
if "d" in this._TRIGGEREDtext and this._GenINFO[60] < 2:
    runLater(2400, this.actor):
        startShakingScreen(0.001, 0.8)
    runLater(3200, this.actor):
        startShakingScreen(0.002, 0.8)
    runLater(4000, this.actor) given t:
        startShakingScreen(0.003, 0.8)
        t = save.PlayerMoveMaps[3]
        t[UserInfo_entry].splice(0, 1)
        t = save.PlayerMoveMaps[3]
        if len(t[UserInfo_entry]) > 0:
            t = save.PlayerMoveMaps[3]
            t[UserInfo_entry].splice(0, 1)
        t = save.OtherPlayers
        t[UserInfo_entry].setY(1023)
        t = save.OtherPlayers
        t[UserInfo_entry].setX(900)
        t = save.OtherPlayers
        t[UserInfo_entry].ActorEvents_20._PlayerNode = 13
        t = save.OtherPlayers
        t[UserInfo_entry].ActorEvents_20._MouseClickX = 700
        t = save.PlayerMoveMaps[2]
        t[UserInfo_entry] = 13
        this._GenINFO[60] += 1
        for index2 in range(len(save.MonsterHP)):
            if index2 > 3:
                save.MonsterHP[index2] = -69.42069
        if this._DungINFO[29] == 0:
            this._TRIGGEREDtext = "b"
            this._customEvent_Dungeon2Eventc()
if "e" in this._TRIGGEREDtext:
    runLater(300, this.actor) given t:
        if this._DungINFO[29] == 0:
            this._GenINFO[99] -= 1
            t = this._GenINFO[98][floor(this._GenINFO[96])]
            this._dummynumber = t
            i = CustomLists.Dungeon3Jobs[floor(this._GenINFO[96])][1]
            this._DummyNumber = i
            if this._dummynumber >= this._DummyNumber or this._GenINFO[99] < 0:
                if this._dummynumber >= this._DummyNumber:
                    Reg_ach_add_status(188, 1)
                    if save.QuestComplete.Worldo1 == 0:
                        save.QuestStatus.Worldo1[0] += 1
                    i = randomInt(0, 3)
                    s = save.OtherPlayers
                    temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                    s = save.OtherPlayers
                    o = s[UserInfo_entry].getXCenter() - 16
                    s = save.OtherPlayers
                    DropSomething("Cashb", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
                    if randomFloat() < 0.4:
                        s = save.OtherPlayers
                        i = s[UserInfo_entry].ActorEvents_20._PlayerNode
                        s = save.OtherPlayers
                        temp = s[UserInfo_entry].getXCenter() - 16
                        s = save.OtherPlayers
                        DropSomething("Cashb", 1, 0, 3, 4, i, 0, temp, s[UserInfo_entry].ActorEvents_20._PlayerNode)
                    if randomFloat() < 0.08:
                        i = randomInt(0, 5)
                        s = save.OtherPlayers
                        temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                        s = save.OtherPlayers
                        o = s[UserInfo_entry].getXCenter() - 16
                        s = save.OtherPlayers
                        DropSomething("Cashb", 1, 0, i, 6, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
                    this._GenINFO[100] += 1
                    this._DT2 = "FoodHealth1d"
                    if randomInt(1, 3) == 1:
                        this._DT2 = "FoodHealth2d"
                    elif randomInt(1, 10) == 1:
                        this._DT2 = "FoodHealth3d"
                    t = this._DT2
                    i = randomInt(0, 3)
                    s = save.OtherPlayers
                    temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                    s = save.OtherPlayers
                    o = s[UserInfo_entry].getXCenter() - 16
                    s = save.OtherPlayers
                    DropSomething(t, 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
                if "1" == CustomLists.Dungeon3Jobs[floor(this._GenINFO[96])][3]:
                    DungAction("Dungeon3", -999, this._GenINFO[96])
                elif this._dummynumber >= this._DummyNumber:
                    DungAction(
                        "Dungeon3", -1
                        * CustomLists.Dungeon3Jobs[floor(this._GenINFO[96])][1], this._GenINFO[96]
                    )
                this._GenINFO[99] = 40
                this._GenINFO[97].splice(0, 0, this._GenINFO[96])
                t = 0
                while t < floor(max(0, len(this._GenINFO[97]) - 5)):
                    t += 1
                    this._GenINFO[97].splice(len(this._GenINFO[97]) - 1, 1)
                while this._GenINFO[96] in this._GenINFO[97]:
                    this._GenINFO[96] = randomInt(0, floor(min(8
                      + 3 * this._GenINFO[100], len(CustomLists.Dungeon3Jobs)
                      - 1)))
                    if DungeonStat("PartySize") < 2 and this._GenINFO[96] == 5:
                        this._GenINFO[96] = randomInt(0, 4)
                if this._UIinventoryOn10[50] == 1:
                    removeImage(this._UIinventory10[50])
                this._UIinventory10[50] = addImgInst("Dung3Job"
                  + this._GenINFO[96] + ".png")
                attachImageToActor(this._UIinventory10[50], this.actor, 414, 22, 1)
                this._UIinventoryOn10[50] = 1
                if this._GenINFO[96] == 7:
                    save.dummyMonsterNODE = randomInt(5, 13)
                    save.dummyMonsterTYPE = "Critter6"
                    createRecycledActor(
                        getActorType(356),
                        randomInt(
                            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
                            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
                        ),
                        save.NodeY[floor(save.dummyMonsterNODE)], 0
                    )
                elif this._GenINFO[96] == 16:
                    save.dummyMonsterNODE = randomInt(0, 5)
                    save.dummyMonsterTYPE = "Critter7"
                    createRecycledActor(
                        getActorType(356),
                        randomInt(
                            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
                            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
                        ),
                        save.NodeY[floor(save.dummyMonsterNODE)], 0
                    )
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `DropSomething`, `DungAction`, `DungeonStat`, `Reg_ach_add_status`, `_customEvent_Dungeon2Eventc`, `addImgInst`, `getX`, `getXCenter`, `growTo`, `setFilter`, `setX`, `setXVelocity`, `setY`, `splice`  
**Reads:** `CustomLists`, `MonsterHP`, `NodeLength`, `NodeX`, `NodeY`, `OtherPlayers`, `PixelHelperActor`, `PlayerMoveMaps`, `QuestComplete`, `QuestStatus`, `UserInfo`, `dummyMonsterNODE`, `dummyMonsterTYPE`  

### _customEvent_DungeonStuffs

**Tables:** `DungEquipClassReq[*][0]`, `RANDOlist[27][*]`, `RANDOlist[29]`, `RANDOlist[29][*]`, `RANDOlist[30][*]`, `RANDOlist[37][*]`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(5):
        if this._UIinventoryOn10[5][index] == 1:
            removeImage(this._UIinventory10[5][index])
            removeImage(this._UIinventory10[6][index])
            this._UIinventoryOn10[5][index] = 0
            this._UIinventoryOn10[6][index] = 0
    if this._UIinventoryOn10[6][5] == 1:
        removeImage(this._UIinventory10[6][5])
        this._UIinventoryOn10[6][5] = 0
if "b" in this._TRIGGEREDtext:
    for index2 in range(floor(this._GenINFO[9])):
        if this._UIinventoryOn10[5][index2] == 0:
            this._UIinventory10[5][index2] = addImgInst("Dung_ItemBG"
              + CustomMaps.DungItems[str(this._GenINFO[11][index2])][3]
              + ".png")
            this._UIinventory10[6][index2] = addImgInst("DungItemsB"
              + this._GenINFO[11][index2]
              + ".png")
            this._DN2 = CustomLists.RANDOlist[27][floor(this._GenINFO[9] + 3)]
                * index2 + CustomLists.RANDOlist[27][round(this._GenINFO[9] - 1)]
            attachImageToActor(this._UIinventory10[5][index2], this.actor, floor(this._DN2), 128, 1)
            attachImageToActor(this._UIinventory10[6][index2], this.actor, floor(this._DN2
              + 72), 129, 1)
            this._UIinventoryOn10[5][index2] = 1
            this._UIinventoryOn10[6][index2] = 1
    this._DN2 += 193
    if this._UIinventoryOn10[6][5] == 0:
        attachImageToActor(this._UIinventory10[6][5], this.actor, floor(this._DN2), 89, 1)
        this._UIinventoryOn10[6][5] = 1
if "c" in this._TRIGGEREDtext:
    this._DN2 = 1
    for index3 in range(len(CustomLists.RANDOlist[29])):
        if save.OptionsListAccount[71] < CustomLists.RANDOlist[29][index3]:
            this._DN2 = index3
            break
    this._GenINFO[12] = this._DN2
    save.NONdummies[33] = this._DN2
    this._DN2 = CustomLists.RANDOlist[29][floor(this._GenINFO[12] + -1)]
    this._DN3 = CustomLists.RANDOlist[29][floor(this._GenINFO[12])]
    AdjustImgInst(
        "width", this._UIinventory10[8], 100
        * round((save.OptionsListAccount[71] - this._DN2)
          / (this._DN3 - this._DN2) * 218)
    )
if "z" in this._TRIGGEREDtext:
    this._TRIGGEREDtext = "a"
    this._customEvent_DungeonStuffs2()
    if this._UIinventoryOn10[10] == 1:
        removeImage(this._UIinventory10[10])
        this._UIinventoryOn10[10] = 0
    for index4 in range(len(this._UIinventoryOn10[12])):
        if this._UIinventoryOn10[12][index4] == 1:
            removeImage(this._UIinventory10[12][index4])
            this._UIinventoryOn10[12][index4] = 0
if "d" in this._TRIGGEREDtext:
    if this._UIinventoryOn10[10] == 0:
        attachImageToActor(this._UIinventory10[10], this.actor, 4, 83, 1)
        this._UIinventoryOn10[10] = 1
    this._TRIGGEREDtext = "e"
    this._customEvent_DungeonStuffs2()
if "e" in this._TRIGGEREDtext:
    this._GenINFO[19] = -1
    this._GenINFO[20] = -1
    for index5 in range(6):
        this._DN2 = 11 + (index5 + floor((index5 + 9) / 10))
        if this._DN2 >= 15 and this._DN2 != 18:
            if this._UIinventoryOn10[floor(this._DN2)] == 1:
                removeImage(this._UIinventory10[floor(this._DN2)])
                this._UIinventoryOn10[floor(this._DN2)] = 0
        else:
            for index6 in range(len(this._UIinventoryOn10[floor(this._DN2)])):
                if this._UIinventoryOn10[floor(this._DN2)][index6] == 1:
                    removeImage(this._UIinventory10[floor(this._DN2)][index6])
                    this._UIinventoryOn10[floor(this._DN2)][index6] = 0
    this._TRIGGEREDtext = "b"
    this._customEvent_DungeonStuffs2()
if "f" in this._TRIGGEREDtext:
    this._GenINFO[19] = -1
    this._GenINFO[20] = -1
    for index7 in range(3):
        this._DN2 = 11 + (index7 + floor((index7 + 9) / 10))
        for index8 in range(48):
            if this._UIinventoryOn10[floor(this._DN2)][index8] == 0:
                if this._DN2 == 13:
                    clearFiltersForImage(this._UIinventory10[floor(this._DN2)][index8])
                    if save.DungUpg[0][index8] < -0.5:
                        setFilterForImage(
                            this._UIinventory10[floor(this._DN2)][index8],
                            createBrightnessFilter(-100)
                        )
                    this._DN3 = round(7 + 78 * (index8 - 12 * floor(index8 / 12)))
                    this._DN4 = round(136 + 81 * floor(index8 / 12))
                else:
                    if this._DN2 == 11:
                        this._UIinventory10[floor(this._DN2)][index8] = addImgInst("DungShopSq0.png")
                    elif save.DungUpg[0][index8] > -0.5:
                        this._UIinventory10[floor(this._DN2)][index8] = addImgInst("Blank.png")
                    this._DN3 = round(13 + 78 * (index8 - 12 * floor(index8 / 12)))
                    this._DN4 = round(142 + 81 * floor(index8 / 12))
                attachImageToActor(this._UIinventory10[floor(this._DN2)][index8], this.actor, floor(this._DN3), floor(this._DN4), 1)
                this._UIinventoryOn10[floor(this._DN2)][index8] = 1
if "g" in this._TRIGGEREDtext:
    this._GenINFO[19] = -1
    this._GenINFO[20] = -1
    for index9 in range(5):
        this._DN2 = 19 + index9
        if this._DN2 == 19:
            if this._UIinventoryOn10[floor(this._DN2)] == 1:
                removeImage(this._UIinventory10[floor(this._DN2)])
                this._UIinventoryOn10[floor(this._DN2)] = 0
        else:
            for index10 in range(len(this._UIinventoryOn10[floor(this._DN2)])):
                if this._UIinventoryOn10[floor(this._DN2)][index10] == 1:
                    removeImage(this._UIinventory10[floor(this._DN2)][index10])
                    this._UIinventoryOn10[floor(this._DN2)][index10] = 0
if "h" in this._TRIGGEREDtext:
    if this._UIinventoryOn10[19] == 0:
        attachImageToActor(this._UIinventory10[19], this.actor, 13, 139, 1)
        this._UIinventoryOn10[19] = 1
    if this._GenINFO[12] >= 5:
        for t in range(9):
            this._DN2 = 20
            if this._UIinventoryOn10[floor(this._DN2)][t] == 0:
                attachImageToActor(this._UIinventory10[floor(this._DN2)][t], this.actor, round(26
                  + 227 * floor(t / 3)), round(152
                  + 103 * (t - 3 * floor(t / 3))), 1)
                this._UIinventoryOn10[floor(this._DN2)][t] = 1
        for t in range(2):
            this._DN2 = t
            for index11 in range(28):
                if this._UIinventoryOn10[floor(23 - 2 * this._DN2)][index11] == 0:
                    this._DN3 = CustomLists.RANDOlist[30][4 * index11]
                    this._DN4 = CustomLists.RANDOlist[30][4 * index11 + 1]
                    if this._DN2 == 0:
                        if index11 in save.DungUpg[2]:
                            this._UIinventory10[floor(23
                              - 2 * this._DN2)][index11] = addImgInst("DungTraitA"
                              + round(index11) + ".png")
                        else:
                            this._UIinventory10[floor(23
                              - 2 * this._DN2)][index11] = addImgInst("DungTraitB"
                              + round(index11) + ".png")
                        this._UIinventory10[floor(23
                          - 2 * this._DN2)][index11].set_alpha(1)
                        if this._GenINFO[12] < CustomLists.RANDOlist[30][4 * index11 + 2]:
                            this._UIinventory10[floor(23
                              - 2 * this._DN2)][index11].set_alpha(0)
                    else:
                        this._UIinventory10[floor(23
                          - 2 * this._DN2)][index11].set_alpha(1)
                        if this._GenINFO[12] >= CustomLists.RANDOlist[30][4 * index11 + 2]:
                            this._UIinventory10[floor(23
                              - 2 * this._DN2)][index11].set_alpha(0)
                    attachImageToActor(this._UIinventory10[floor(23
                      - 2 * this._DN2)][index11], this.actor, floor(this._DN3), floor(this._DN4), 1)
                    this._UIinventoryOn10[floor(23 - 2 * this._DN2)][index11] = 1
    for t in range(8):
        this._DN2 = 22
        if this._UIinventoryOn10[floor(this._DN2)][t] == 0:
            attachImageToActor(this._UIinventory10[floor(this._DN2)][t], this.actor, 734, round(178
              + 33 * t), 1)
            this._UIinventoryOn10[floor(this._DN2)][t] = 1
            GrowImgInstREAL(
                this._UIinventory10[floor(this._DN2)][t], 100
                * floor(save.DungUpg[1][t] / 100 * 175), 100, 0.6, "Normal Out"
            )
if "i" in this._TRIGGEREDtext:
    this._GenINFO[19] = -1
    this._GenINFO[20] = -1
    for index12 in range(9):
        this._DN2 = 25 + index12
        if this._DN2 == 25:
            if this._UIinventoryOn10[floor(this._DN2)] == 1:
                removeImage(this._UIinventory10[floor(this._DN2)])
                this._UIinventoryOn10[floor(this._DN2)] = 0
        else:
            for index13 in range(len(this._UIinventoryOn10[floor(this._DN2)])):
                if this._UIinventoryOn10[floor(this._DN2)][index13] == 1:
                    removeImage(this._UIinventory10[floor(this._DN2)][index13])
                    this._UIinventoryOn10[floor(this._DN2)][index13] = 0
if "j" in this._TRIGGEREDtext:
    if this._UIinventoryOn10[25] == 0:
        attachImageToActor(this._UIinventory10[25], this.actor, 13, 142, 1)
        this._UIinventoryOn10[25] = 1
    if this._GenINFO[22][0] == 1:
        if this._UIinventoryOn10[33][0] == 0:
            attachImageToActor(this._UIinventory10[33][0], this.actor, 27, 158, 1)
            this._UIinventoryOn10[33][0] = 1
        for index14 in range(2):
            if save.CharacterClass < 6:
                this._DN2 = 0
            elif save.CharacterClass < 18:
                this._DN2 = 1
            elif save.CharacterClass < 30:
                this._DN2 = 2
            else:
                this._DN2 = 3
            this._DT = str(CustomLists.RANDOlist[37][floor(this._DN2)])
            this._DN3 = if index14 == 1
                then round(ceil((save.DungUpg[4][3] + 1) / 2) - 1)
                else round(1 + save.DungUpg[4][3])
            this._DT += save.Number2Letter[27
              + floor(this._DN3 / 5)] + str(round(this._DN3
              - 5 * floor(this._DN3 / 5)
              + 1))
            if this._DN3 <= -0.5:
                this._DT = "Blank"
            if this._UIinventoryOn10[32][index14] == 0:
                if index14 == 0:
                    this._UIinventory10[32][0] = addImgInst(this._DT + ".png")
                else:
                    this._UIinventory10[32][1] = addImgInst(this._DT + "_x1.png")
                if index14 == 10000000:
                    AdjustImgInst("width", this._UIinventory10[32][index14], 50)
                    AdjustImgInst("height", this._UIinventory10[32][index14], 50)
                attachImageToActor(this._UIinventory10[32][index14], this.actor, round(29
                  + 3 * index14), round(156
                  + 65 * index14), 1)
                this._UIinventoryOn10[32][index14] = 1
    else:
        for index15 in range(2):
            if this._UIinventoryOn10[27][index15] == 0:
                if save.CharacterClass < 6:
                    this._DN2 = 0
                elif save.CharacterClass < 18:
                    this._DN2 = 1
                elif save.CharacterClass < 30:
                    this._DN2 = 2
                else:
                    this._DN2 = 3
                this._DN3 = if index15 == 1
                    then save.DungUpg[4][3]
                    else round(ceil(save.DungUpg[4][3] / 2) - 1)
                this._DT = str(CustomLists.RANDOlist[37][floor(this._DN2)])
                this._DT += save.Number2Letter[27
                  + floor(this._DN3 / 5)] + str(round(this._DN3
                  - 5 * floor(this._DN3 / 5)
                  + 1))
                if this._DN3 <= -0.5:
                    this._DT = "Blank"
                this._UIinventory10[27][index15] = addImgInst(this._DT + ".png")
                attachImageToActor(this._UIinventory10[27][index15], this.actor, round(35
                  + 105 * index15), 169, 1)
                this._UIinventoryOn10[27][index15] = 1
    for t in range(6):
        DungUpg_entry = save.DungUpg[3][t + 4]
        if this._GenINFO[12] >= round(this._GenINFO[23][1 + floor(t / 4)]):
            if t < 4:
                if this._GenINFO[22][1] == 1 and DungUpg_entry != -1:
                    if this._UIinventoryOn10[31][t] == 0:
                        this._UIinventory10[31][t] = addImgInst("DungEqs"
                          + round(5 * t + min(DungUpg_entry, this._GenINFO[105]))
                          + ".png")
                        AdjustImgInst("width", this._UIinventory10[31][t], 50)
                        AdjustImgInst("height", this._UIinventory10[31][t], 50)
                        attachImageToActor(this._UIinventory10[31][t], this.actor, round(240
                          + 115 * t), 164, 1)
                        this._UIinventoryOn10[31][t] = 1
                    if this._UIinventoryOn10[30][t] == 0:
                        this._UIinventory10[30][t] = addImgInst("ClassIcons"
                          + CustomLists.DungEquipClassReq[floor(min(3, DungUpg_entry)
                          + 4 * t)][0] + ".png")
                        attachImageToActor(this._UIinventory10[30][t], this.actor, round(237
                          + 115 * t), 217, 1)
                        this._UIinventoryOn10[30][t] = 1
                elif DungUpg_entry == -1:
                    if this._UIinventoryOn10[29][t] == 0:
                        attachImageToActor(this._UIinventory10[29][t], this.actor, round(259
                          + 101 * t), 171, 1)
                        this._UIinventoryOn10[29][t] = 1
                elif this._UIinventoryOn10[28][t] == 0:
                    this._UIinventory10[28][t] = addImgInst("DungEqs"
                      + round(5 * t + min(DungUpg_entry, this._GenINFO[105]))
                      + ".png")
                    attachImageToActor(this._UIinventory10[28][t], this.actor, round(259
                      + 101 * t), 171, 1)
                    this._UIinventoryOn10[28][t] = 1
            elif this._GenINFO[22][2] == 1 and DungUpg_entry != -1:
                if this._UIinventoryOn10[31][t] == 0:
                    this._UIinventory10[31][t] = addImgInst("DungEqs"
                      + round(5 * t + min(DungUpg_entry, this._GenINFO[105]))
                      + ".png")
                    AdjustImgInst("width", this._UIinventory10[31][t], 50)
                    AdjustImgInst("height", this._UIinventory10[31][t], 50)
                    attachImageToActor(this._UIinventory10[31][t], this.actor, round(250
                      + 115 * t), 164, 1)
                    this._UIinventoryOn10[31][t] = 1
                if this._UIinventoryOn10[30][t] == 0:
                    this._UIinventory10[30][t] = addImgInst("ClassIcons"
                      + CustomLists.DungEquipClassReq[floor(min(3, DungUpg_entry)
                      + 4 * t)][0] + ".png")
                    attachImageToActor(this._UIinventory10[30][t], this.actor, round(247
                      + 115 * t), 217, 1)
                    this._UIinventoryOn10[30][t] = 1
            elif DungUpg_entry == -1:
                if this._UIinventoryOn10[29][t] == 0:
                    attachImageToActor(this._UIinventory10[29][t], this.actor, round(317
                      + 101 * t), 171, 1)
                    this._UIinventoryOn10[29][t] = 1
            elif this._UIinventoryOn10[28][t] == 0:
                this._UIinventory10[28][t] = addImgInst("DungEqs"
                  + round(5 * t + min(DungUpg_entry, this._GenINFO[105]))
                  + ".png")
                attachImageToActor(this._UIinventory10[28][t], this.actor, round(317
                  + 101 * t), 171, 1)
                this._UIinventoryOn10[28][t] = 1
    if not (this._GenINFO[12] >= round(this._GenINFO[23][1])
        or this._UIinventoryOn10[26][0] != 0):
        attachImageToActor(this._UIinventory10[26][0], this.actor, 225, 158, 1)
        this._UIinventoryOn10[26][0] = 1
    if not (this._GenINFO[12] >= round(this._GenINFO[23][5])
        or this._UIinventoryOn10[26][1] != 0):
        attachImageToActor(this._UIinventory10[26][1], this.actor, 695, 158, 1)
        this._UIinventoryOn10[26][1] = 1
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `_customEvent_DungeonStuffs2`, `addImgInst`, `set_alpha`  
**Reads:** `CharacterClass`, `CustomLists`, `CustomMaps`, `DungUpg`, `NONdummies`, `Number2Letter`, `OptionsListAccount`  

### _customEvent_DungeonStuffs2

**Tables:** `RANDOlist[37][*]`

```python
DungUpg_entry = save.DungUpg[3][floor(this._DN2)]
if "a" in this._TRIGGEREDtext:
    if this._GenINFO[16] == 0 and this._GenINFO[18] == 0:
        this._TRIGGEREDtext = "e"
        this._customEvent_DungeonStuffs()
    elif this._GenINFO[16] == 0 and this._GenINFO[18] == 1:
        this._TRIGGEREDtext = "g"
        this._customEvent_DungeonStuffs()
    elif this._GenINFO[16] == 0 and this._GenINFO[18] == 2:
        this._TRIGGEREDtext = "i"
        this._customEvent_DungeonStuffs()
    elif this._GenINFO[16] == 1 and this._GenINFO[18] == 0:
        this._TRIGGEREDtext = "k"
        this._customEvent_DungeonStuffsTWO()
    elif this._GenINFO[16] == 1 and this._GenINFO[18] == 1:
        this._TRIGGEREDtext = "m"
        this._customEvent_DungeonStuffsTWO()
    elif this._GenINFO[16] == 1 and this._GenINFO[18] == 2:
        this._TRIGGEREDtext = "o"
        this._customEvent_DungeonStuffsTWO()
    else:
        this._TRIGGEREDtext = ""
if "b" in this._TRIGGEREDtext:
    this._DN2 = 15
    if this._UIinventoryOn10[floor(this._DN2)] == 1:
        removeImage(this._UIinventory10[floor(this._DN2)])
        this._UIinventoryOn10[floor(this._DN2)] = 0
    this._DN2 = 16
    if this._UIinventoryOn10[floor(this._DN2)] == 1:
        removeImage(this._UIinventory10[floor(this._DN2)])
        this._UIinventoryOn10[floor(this._DN2)] = 0
    this._DN2 = 17
    if this._UIinventoryOn10[floor(this._DN2)] == 1:
        removeImage(this._UIinventory10[floor(this._DN2)])
        this._UIinventoryOn10[floor(this._DN2)] = 0
if "c" in this._TRIGGEREDtext:
    for index in range(3):
        this._DN2 = 15 + index
        if this._UIinventoryOn10[floor(this._DN2)] == 0:
            this._DN3 = CustomMaps.DungItems[str(this._GenINFO[19])][3]
            if index == 0:
                this._UIinventory10[floor(this._DN2)] = addImgInst("Dung_ItemBG"
                  + this._DN3 + ".png")
            elif index == 1:
                this._UIinventory10[floor(this._DN2)] = addImgInst("Dung_ItemBGb"
                  + this._DN3 + ".png")
            else:
                this._UIinventory10[floor(this._DN2)] = addImgInst("DungItemsB"
                  + this._GenINFO[19] + ".png")
                clearFiltersForImage(this._UIinventory10[floor(this._DN2)])
                if save.DungUpg[0][floor(this._GenINFO[19])] < 0:
                    setFilterForImage(
                        this._UIinventory10[floor(this._DN2)],
                        createBrightnessFilter(-100)
                    )
            this._DN3 = round(this._GenINFO[19] - 12 * floor(this._GenINFO[19] / 12))
            this._DN2 = this._DN3 - 4 * floor(this._DN3 / 6)
            attachImageToActor(this._UIinventory10[15
              + index], this.actor, floor(78
              * this._DN2 + 72 * floor((index + 3) / 5)
              + 91), 225 * floor((index + 4)
              / 5) + -224 * floor((index + 3)
              / 5) + 136, 1)
            this._UIinventoryOn10[15 + index] = 1
if "d" in this._TRIGGEREDtext:
    for t in range(len(this._UIinventoryOn10[9])):
        if this._UIinventoryOn10[9][t] == 1:
            removeImage(this._UIinventory10[9][t])
            this._UIinventoryOn10[9][t] = 0
    for t in range(len(this._UIinventoryOn10[9])):
        if this._UIinventoryOn10[9][t] == 0:
            if t == 1:
                this._UIinventory10[9][1] = if this._GenINFO[15] == -1
                    then addImgInst("Dung_LayoutB2.png")
                    else addImgInst("Dung_LayoutB3.png")
            attachImageToActor(this._UIinventory10[9][t], this.actor, 142, 40
              * t + 4, 1)
            this._UIinventoryOn10[9][t] = 1
if "e" in this._TRIGGEREDtext and this._UIinventoryOn10[10] == 1:
    for index2 in range(len(this._UIinventoryOn10[12])):
        if this._UIinventoryOn10[12][index2] == 1:
            removeImage(this._UIinventory10[12][index2])
            this._UIinventoryOn10[12][index2] = 0
        if this._UIinventoryOn10[12][index2] == 0:
            this._UIinventory10[12][index2] = if index2 < 2 and this._GenINFO[15] == index2 or index2 > 1 and this._GenINFO[17] == index2
              - 2
                then addImgInst("DungShopTab" + round(index2 + 1) + "a.png")
                else addImgInst("DungShopTab" + round(index2 + 1) + "b.png")
            if not (this._GenINFO[15] == 1 and index2 + 1 > 2):
                attachImageToActor(this._UIinventory10[12][index2], this.actor, round(169
                  * index2 + 52 * floor((index2 + 18) / 20)
                  + 21), 91, 1)
                this._UIinventoryOn10[12][index2] = 1
if "f" in this._TRIGGEREDtext:
    if "fg" in this._TRIGGEREDtext:
        if "fg0" == this._TRIGGEREDtext:
            if save.CharacterClass < 6:
                this._DN2 = 0
            elif save.CharacterClass < 18:
                this._DN2 = 1
            elif save.CharacterClass < 30:
                this._DN2 = 2
            else:
                this._DN2 = 3
        elif "fg1" == this._TRIGGEREDtext:
            for index3 in range(4):
                if randomFloat() < 0.3 + 0.05 * pow(index3, 2)
                    and save.DungUpg[3][7 - index3] != -1
                    or index3 == 3:
                    this._DN2 = 7 - index3
                    break
        else:
            for index4 in range(2):
                if randomFloat() < 0.4
                    and save.DungUpg[3][9 - index4] != -1
                    or index4 == 1:
                    this._DN2 = 9 - index4
                    break
        this._DT = str(CustomLists.RANDOlist[37][floor(this._DN2)])
        if randomFloat() < DungeonCalc("EquipRarityUPchance", this._DN2):
            save.NONdummies[34][floor(this._DN2)] = min(save.NONdummies[34][floor(this._DN2)]
              + 1, DungUpg_entry)
        this._DT = if this._DN2 < 4
            then this._DT + (
                save.Number2Letter[
                    27
                    + floor(save.NONdummies[34][floor(this._DN2)] / 5)
                ]
                + str(round(save.NONdummies[34][floor(this._DN2)]
                  - 5 * floor(save.NONdummies[34][floor(this._DN2)] / 5)
                  + 1))
            )
            else str(this._DT) + min(save.NONdummies[34][floor(this._DN2)], DungUpg_entry)
        save.DummyMap = new StringMap()
        save.DummyMap.DungRNGstats = 1
        if this._DN2 < 4:
            e = save.DummyMap
            e.Weapon_Power = randomInt(
                -1
                * (1 + floor(save.NONdummies[34][floor(this._DN2)] / 3)), 1
                + floor(save.NONdummies[34][floor(this._DN2)] / 3)
            )
            this._DN5 = floor(save.NONdummies[34][floor(this._DN2)] / 5)
        else:
            e = save.DummyMap
            e.Defence = randomInt(
                -1
                * (2 + floor(save.NONdummies[34][floor(this._DN2)] / 1.5)), 2
                + floor(save.NONdummies[34][floor(this._DN2)] / 1.5)
            )
            this._DN5 = save.NONdummies[34][floor(this._DN2)]
        this._DN3 = randomInt(floor(2 + this._DN5), floor(5 + 3 * this._DN5))
        if randomFloat() < 0.5:
            if randomFloat() < 0.2:
                this._DN4 = this._DN3
            else:
                this._DN4 = floor(this._DN3 / 2)
            save.DummyMap.STR = round(this._DN4)
            this._DN3 = round(this._DN3 - this._DN4)
        if randomFloat() < 0.65:
            if randomFloat() < 0.25:
                this._DN4 = this._DN3
            else:
                this._DN4 = ceil(this._DN3 / 2)
            save.DummyMap.AGI = ceil(this._DN4 / 2.5)
            this._DN3 = round(this._DN3 - this._DN4)
        if randomFloat() < 0.9:
            if randomFloat() < 0.33:
                this._DN4 = this._DN3
            else:
                this._DN4 = ceil(this._DN3 / 2)
            save.DummyMap.WIS = round(this._DN4)
            this._DN3 = round(this._DN3 - this._DN4)
        if randomFloat() < 0.5:
            save.DummyMap.LUK = round(1.5 * this._DN3)
        t = this._DT
        i = randomInt(0, 3)
        e = save.OtherPlayers
        s = str(save.UserInfo[0])
        DropSomething(
            t, 1, 0, i, 4, e[s].ActorEvents_20._PlayerNode, 0,
            (e[s].getXCenter() - 16 + randomInt(-80, 80)), e[s].ActorEvents_20._PlayerNode
        )
    elif randomFloat() < 0.11 * DungeonCalc("TraitBonus", 12) + -0.11 * DungeonCalc("TraitBonus", 13) + 0.55:
        this._DN2 = 0
        if save.DungUpg[3][4] != -1 and randomFloat() < 0.43:
            this._DN2 = 1
        elif save.DungUpg[3][8] != -1 and randomFloat() < 0.3:
            this._DN2 = 2
        DropSomething(
            "DungEnhancer"
            + round(this._DN2), 1, 0, randomInt(0, 3), 4, this._GenINFO[71].ActorEvents_1._MonsterNODE, 0, this._GenINFO[71].getX()
              + this._GenINFO[71].ActorEvents_1._Monster0ffsetX
              - 18, this._GenINFO[71].ActorEvents_1._MonsterNODE
        )
    else:
        this._DN3 = 0
        if save.DungUpg[3][4] != -1:
            this._DN3 += 1
        if save.DungUpg[3][5] != -1:
            this._DN3 += 1
        if save.DungUpg[3][6] != -1:
            this._DN3 += 1
        if save.DungUpg[3][7] != -1:
            this._DN3 += 1
        e = 0
        while e < 7:
            t = e
            e += 1
            if t < 2
                and randomFloat() < -0.02 * DungeonCalc("TraitBonus", 14) + 0.02 * DungeonCalc("TraitBonus", 15) + 0.08
                and save.DungUpg[3][t + 8] != -1:
                this._DN2 = 8 + t
                break
            if t < 6
                and randomFloat() < -0.02 * DungeonCalc("TraitBonus", 14) + 0.02 * DungeonCalc("TraitBonus", 15) + 0.53 - this._DN3 * (0.008 * DungeonCalc("TraitBonus", 14) + -0.008 * DungeonCalc("TraitBonus", 15) + 0.072)
                and save.DungUpg[3][t + 4] != -1:
                this._DN2 = 4 + t
                break
            if save.CharacterClass < 6:
                this._DN2 = 0
            elif save.CharacterClass < 18:
                this._DN2 = 1
            elif save.CharacterClass < 30:
                this._DN2 = 2
            else:
                this._DN2 = 3
        this._DT = str(CustomLists.RANDOlist[37][floor(this._DN2)])
        if randomFloat() < DungeonCalc("EquipRarityUPchance", this._DN2):
            save.NONdummies[34][floor(this._DN2)] = min(save.NONdummies[34][floor(this._DN2)]
              + 1, DungUpg_entry)
        this._DT = if this._DN2 < 4
            then this._DT + (
                save.Number2Letter[
                    27
                    + floor(save.NONdummies[34][floor(this._DN2)] / 5)
                ]
                + str(round(save.NONdummies[34][floor(this._DN2)]
                  - 5 * floor(save.NONdummies[34][floor(this._DN2)] / 5)
                  + 1))
            )
            else str(this._DT) + min(save.NONdummies[34][floor(this._DN2)], DungUpg_entry)
        save.DummyMap = new StringMap()
        save.DummyMap.DungRNGstats = 1
        if this._DN2 < 4:
            e = save.DummyMap
            e.Weapon_Power = randomInt(
                -1
                * (1 + floor(save.NONdummies[34][floor(this._DN2)] / 3)), 1
                + floor(save.NONdummies[34][floor(this._DN2)] / 3)
            )
            this._DN5 = floor(save.NONdummies[34][floor(this._DN2)] / 5)
        else:
            e = save.DummyMap
            e.Defence = randomInt(
                -1
                * (2 + floor(save.NONdummies[34][floor(this._DN2)] / 1.5)), 2
                + floor(save.NONdummies[34][floor(this._DN2)] / 1.5)
            )
            this._DN5 = save.NONdummies[34][floor(this._DN2)]
        this._DN3 = randomInt(floor(2 + this._DN5), floor(5 + 3 * this._DN5))
        if randomFloat() < 0.5:
            if randomFloat() < 0.2:
                this._DN4 = this._DN3
            else:
                this._DN4 = floor(this._DN3 / 2)
            save.DummyMap.STR = round(this._DN4)
            this._DN3 = round(this._DN3 - this._DN4)
        if randomFloat() < 0.65:
            if randomFloat() < 0.25:
                this._DN4 = this._DN3
            else:
                this._DN4 = ceil(this._DN3 / 2)
            save.DummyMap.AGI = ceil(this._DN4 / 2.5)
            this._DN3 = round(this._DN3 - this._DN4)
        if randomFloat() < 0.9:
            if randomFloat() < 0.33:
                this._DN4 = this._DN3
            else:
                this._DN4 = ceil(this._DN3 / 2)
            save.DummyMap.WIS = round(this._DN4)
            this._DN3 = round(this._DN3 - this._DN4)
        if randomFloat() < 0.5:
            save.DummyMap.LUK = round(1.5 * this._DN3)
        DropSomething(
            this._DT, 1, 0, randomInt(0, 3), 4, this._GenINFO[71].ActorEvents_1._MonsterNODE, 0,
            this._GenINFO[71].getX() + this._GenINFO[71].ActorEvents_1._Monster0ffsetX
              - 18, this._GenINFO[71].ActorEvents_1._MonsterNODE
        )
```

**Uses:** `DropSomething`, `DungeonCalc`, `_customEvent_DungeonStuffs`, `_customEvent_DungeonStuffsTWO`, `addImgInst`, `getX`, `getXCenter`  
**Reads:** `CharacterClass`, `CustomLists`, `CustomMaps`, `DummyMap`, `DungUpg`, `NONdummies`, `Number2Letter`, `OtherPlayers`, `UserInfo`  

### _customEvent_DungeonStuffs3

**Tables:** `EquipmentTypeReq[0]`

```python
if "a" in this._TRIGGEREDtext:
    this._DN2 = 34
    if this._DN2 == 34:
        if this._UIinventoryOn10[floor(this._DN2)] == 1:
            removeImage(this._UIinventory10[floor(this._DN2)])
            this._UIinventoryOn10[floor(this._DN2)] = 0
    else:
        for index in range(len(this._UIinventoryOn10[floor(this._DN2)])):
            if this._UIinventoryOn10[floor(this._DN2)][index] == 1:
                removeImage(this._UIinventory10[floor(this._DN2)][index])
                this._UIinventoryOn10[floor(this._DN2)][index] = 0
    this._DN2 = 35
    if this._DN2 == 34:
        if this._UIinventoryOn10[floor(this._DN2)] == 1:
            removeImage(this._UIinventory10[floor(this._DN2)])
            this._UIinventoryOn10[floor(this._DN2)] = 0
    else:
        for index2 in range(len(this._UIinventoryOn10[floor(this._DN2)])):
            if this._UIinventoryOn10[floor(this._DN2)][index2] == 1:
                removeImage(this._UIinventory10[floor(this._DN2)][index2])
                this._UIinventoryOn10[floor(this._DN2)][index2] = 0
if "b" in this._TRIGGEREDtext:
    this._DN2 = this._GenINFO[27][0]
    this._DN3 = this._GenINFO[27][1]
    if this._UIinventoryOn10[34] == 0:
        attachImageToActor(
            this._UIinventory10[34],
            save.OriginPixelActor[5], round(this._DN2), round(this._DN3), 1
        )
        this._UIinventoryOn10[34] = 1
    t = 0
    while t < 8:
        s = t
        t += 1
        if s < 6:
            if this._UIinventoryOn10[35][s] == 0:
                attachImageToActor(
                    this._UIinventory10[35][s],
                    save.OriginPixelActor[5], round(26
                      + 162 * (s - 3 * floor(s / 3))
                      + this._DN2), round(28 + 147
                      * floor(s / 3) + this._DN3), 1
                )
                this._UIinventoryOn10[35][s] = 1
        elif s == 6:
            if this._UIinventoryOn10[35][s] == 0:
                attachImageToActor(
                    this._UIinventory10[35][s],
                    save.OriginPixelActor[5], round(509
                      + this._DN2), round(102
                      + this._DN3), 1
                )
                this._UIinventoryOn10[35][s] = 1
        elif this._UIinventoryOn10[35][s] == 0:
            attachImageToActor(
                this._UIinventory10[35][s],
                save.OriginPixelActor[5], round(488
                  + this._DN2), round(8 + this._DN3), 1
            )
            this._UIinventoryOn10[35][s] = 1
if "c" in this._TRIGGEREDtext:
    if this._UIinventoryOn10[36] == 1:
        removeImage(this._UIinventory10[36])
        this._UIinventoryOn10[36] = 0
    this._DN2 = 37
    for index3 in range(len(this._UIinventoryOn10[floor(this._DN2)])):
        if this._UIinventoryOn10[floor(this._DN2)][index3] == 1:
            removeImage(this._UIinventory10[floor(this._DN2)][index3])
            this._UIinventoryOn10[floor(this._DN2)][index3] = 0
if "d" in this._TRIGGEREDtext:
    if this._UIinventoryOn10[36] == 0:
        this._GenINFO[73] = 0
        this._UIinventory10[36] = addImgInst("DungItemPickup0.png")
        this._UIinventory10[36].set_alpha(0)
        attachImageToActor(
            this._UIinventory10[36], this.actor,
            floor(max(0, min(421, -110 + this._GenINFO[32].getX() - getScreenX()))),
            round(
                -196
                + this._GenINFO[32].getY()
                - getScreenY()
            ), 1
        )
        this._UIinventoryOn10[36] = 1
    if save.ShowItemDescriptionBox == 0:
        save.ShowItemDescriptionBox = 1
        save.ItemToDisplayStats = this._GenINFO[32].ActorEvents_44._DropType
        save.ItemMapToDisplayStats = this._GenINFO[32].ActorEvents_44._DroppedMap
        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = 1
        save.ItemMapToDisplayStats.SuperFunItemDisplayType = "DungeonEquipNEW"
        i = this._GenINFO[47]
        s = save.EquipmentOrder[0]
        r = CustomLists.EquipmentTypeReq[0]
        t = save.ItemDefinitionsGET
        i[0] = s[r.indexOf(t[this._GenINFO[32].ActorEvents_44._DropType].typeGen)]
        i = this._GenINFO[47]
        s = save.EquipmentMap[0]
        r = CustomLists.EquipmentTypeReq[0]
        t = save.ItemDefinitionsGET
        i[1] = FirebaseStorage.deepCopyMap(s[r.indexOf(t[this._GenINFO[32].ActorEvents_44._DropType].typeGen)])
    runLater(30, this.actor) given t:
        if this._GenINFO[30] != -1 and null != this._GenINFO[32]:
            t = save.EquipmentOrder[0]
            i = CustomLists.EquipmentTypeReq[0]
            s = save.ItemDefinitionsGET
            if str(t[i.indexOf(s[this._GenINFO[32].ActorEvents_44._DropType].typeGen)]).startswith("Dung"):
                t = save.EquipmentOrder[0]
                i = CustomLists.EquipmentTypeReq[0]
                s = save.ItemDefinitionsGET
                if "Blank" != t[i.indexOf(s[this._GenINFO[32].ActorEvents_44._DropType].typeGen)]:
                    save.ShowItemDescriptionBox = 1
                    save.ItemToDisplayStats = str(this._GenINFO[47][0])
                    save.ItemMapToDisplayStats = this._GenINFO[47][1]
                    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = 1
                    save.ItemMapToDisplayStats.SuperFunItemDisplayType = "DungeonEquipCURRENT"
    this._GenINFO[89] = 1
    this._GenINFO[37] = DungeonStat("DMG")
    i = this._GenINFO[35]
    s = CustomLists.EquipmentTypeReq[0]
    t = save.ItemDefinitionsGET
    i[2] = s.indexOf(t[this._GenINFO[32].ActorEvents_44._DropType].typeGen)
    this._GenINFO[35][0] = save.EquipmentOrder[0][floor(this._GenINFO[35][2])]
    this._GenINFO[35][1] = save.EquipmentMap[0][floor(this._GenINFO[35][2])]
    save.EquipmentOrder[0][floor(this._GenINFO[35][2])] = save.ItemToDisplayStats
    save.EquipmentMap[0][floor(this._GenINFO[35][2])] = save.ItemMapToDisplayStats
    t = cache.DNSM
    t.TotStatMAP = new StringMap()
    this._GenINFO[36] = ceil(DungeonStat("DMG") - this._GenINFO[37])
    this._GenINFO[89] = 0
    save.EquipmentOrder[0][floor(this._GenINFO[35][2])] = this._GenINFO[35][0]
    save.EquipmentMap[0][floor(this._GenINFO[35][2])] = this._GenINFO[35][1]
    t = cache.DNSM
    t.TotStatMAP = new StringMap()
if "e" in this._TRIGGEREDtext and this._UIinventoryOn10[36] == 0:
    this._UIinventory10[36] = addImgInst("DungItemPickup1.png")
    attachImageToActor(
        this._UIinventory10[36], this.actor,
        floor(max(0, min(648, -110 + this._GenINFO[32].getX() - getScreenX()))),
        round(
            -94
            + this._GenINFO[32].getY()
            - getScreenY()
        ), 1
    )
    this._UIinventoryOn10[36] = 1
    if "DungEnhancer0" != this._GenINFO[32].ActorEvents_44._DropType:
        if "DungEnhancer1" == this._GenINFO[32].ActorEvents_44._DropType:
            for index4 in range(4):
                if this._UIinventoryOn10[37][index4] == 0:
                    this._DN3 = 65
                        * index4 + max(
                            41,
                            min(
                                689, -69
                                + this._GenINFO[32].getX()
                                - getScreenX()
                            )
                        )
                    attachImageToActor(
                        this._UIinventory10[37][index4], this.actor, round(this._DN3),
                        round(
                            -137
                            + this._GenINFO[32].getY()
                            - getScreenY()
                        ), 1
                    )
                    this._UIinventoryOn10[37][index4] = 1
        else:
            for index5 in range(3):
                if this._UIinventoryOn10[37][index5 + 4] == 0:
                    this._DN3 = 65
                        * index5 + max(
                            41,
                            min(
                                689, -37
                                + this._GenINFO[32].getX()
                                - getScreenX()
                            )
                        )
                    attachImageToActor(
                        this._UIinventory10[37][index5
                          + 4], this.actor, round(this._DN3),
                        round(
                            -137
                            + this._GenINFO[32].getY()
                            - getScreenY()
                        ), 1
                    )
                    this._UIinventoryOn10[37][index5 + 4] = 1
if "f" in this._TRIGGEREDtext
    and "DungEnhancer0" != this._GenINFO[32].ActorEvents_44._DropType:
    if "DungEnhancer1" == this._GenINFO[32].ActorEvents_44._DropType:
        for index6 in range(4):
            clearFiltersForImage(this._UIinventory10[37][index6])
            if this._UIinventoryOn10[37][index6] == 1
                and this._GenINFO[72][index6] == 1
                and this._GenINFO[39] != index6:
                setFilterForImage(
                    this._UIinventory10[37][index6],
                    createBrightnessFilter(-50)
                )
    else:
        clearFiltersForImage(this._UIinventory10[37][4])
        if this._UIinventoryOn10[37][4] == 1
            and this._GenINFO[72][4] == 1
            and this._GenINFO[39] != 4:
            setFilterForImage(
                this._UIinventory10[37][4],
                createBrightnessFilter(-50)
            )
        clearFiltersForImage(this._UIinventory10[37][5])
        if this._UIinventoryOn10[37][5] == 1
            and this._GenINFO[72][5] == 1
            and this._GenINFO[39] != 5:
            setFilterForImage(
                this._UIinventory10[37][5],
                createBrightnessFilter(-50)
            )
        clearFiltersForImage(this._UIinventory10[37][6])
        if this._UIinventoryOn10[37][6] == 1
            and this._GenINFO[72][6] == 1
            and this._GenINFO[39] != 6:
            setFilterForImage(
                this._UIinventory10[37][6],
                createBrightnessFilter(-50)
            )
if "g" in this._TRIGGEREDtext:
    for index7 in range(7):
        if this._UIinventoryOn10[35][index7] == 1:
            clearFiltersForImage(this._UIinventory10[35][index7])
            if not (save.NONdummies[12] >= DungeonCalc("NpcShopCost", index7)
                and not (index7 == 1 and save.DungUpg[3][4] == -1 or index7 == 2 and save.DungUpg[3][8] == -1)):
                setFilterForImage(
                    this._UIinventory10[35][index7],
                    createBrightnessFilter(-50)
                )
if "h" in this._TRIGGEREDtext:
    this._DummyList = []
    save.DummyNumberSafe = len(this._GenINFO[79])
    save.DummyText = "Dice"
    createRecycledActor(
        getActorType(209), 0, 0, 0
    )
    this._DummyList.push(getLastCreatedActor())
    this._DummyList.push(0)
    this._GenINFO[79].push(this._DummyList)
    this._DummyList = []
if "i" in this._TRIGGEREDtext:
    for index8 in range(len(this._GenINFO[79])):
        if not not (this._GenINFO[79][index8][1] < 2):
            break
        if round(index8 + 1) == len(this._GenINFO[79]):
            for index9 in range(len(this._GenINFO[79])):
                recycleActor(this._GenINFO[79][index9][0])
            this._GenINFO[79] = []
```

**Uses:** `DungeonCalc`, `DungeonStat`, `addImgInst`, `getX`, `getY`, `indexOf`, `push`, `set_alpha`  
**Reads:** `CustomLists`, `DNSM`, `DummyNumberSafe`, `DummyText`, `DungUpg`, `EquipmentMap`, `EquipmentOrder`, `ItemDefinitionsGET`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `NONdummies`, `OriginPixelActor`, `PixelHelperActor`, `ShowItemDescriptionBox`  

### _customEvent_DungeonStuffsTWO

**Tables:** `RANDOlist[44][*]`

```python
if "z" in this._TRIGGEREDtext:
    if this._GenINFO[84] == -1:
        if this._UIinventoryOn10[48] == 1:
            removeImage(this._UIinventory10[48])
            this._UIinventoryOn10[48] = 0
    else:
        if this._UIinventoryOn10[48] == 0:
            attachImageToActor(this._UIinventory10[48], this.actor, 13, 136, 1)
            setOrderForImage(
                this._UIinventory10[48],
                getOrderForImage(this._UIinventory10[42]) + 1
            )
            this._UIinventoryOn10[48] = 1
        if this._GenINFO[84] < 4:
            this._DN2 = 37 + 80 * this._GenINFO[84]
            this._DN3 = 164
        elif this._GenINFO[84] < 9:
            this._DN2 = 372 + 66 * (this._GenINFO[84] - 4)
            this._DN3 = 164
        else:
            this._DN2 = 163 + 84 * (this._GenINFO[84]
              - 9 - 5 * floor((this._GenINFO[84] - 9) / 5))
            this._DN3 = 264 + 70 * floor((this._GenINFO[84] - 9) / 5)
        setXForImage(this._UIinventory10[48], round(this._DN2))
        setYForImage(this._UIinventory10[48], round(this._DN3))
if "k" in this._TRIGGEREDtext:
    this._GenINFO[84] = -1
    for index in range(7):
        this._DN2 = 42 + index
        if this._DN2 == 42 or this._DN2 == 48 or this._DN2 == 999:
            if this._UIinventoryOn10[floor(this._DN2)] == 1:
                removeImage(this._UIinventory10[floor(this._DN2)])
                this._UIinventoryOn10[floor(this._DN2)] = 0
        else:
            for index2 in range(len(this._UIinventoryOn10[floor(this._DN2)])):
                if this._UIinventoryOn10[floor(this._DN2)][index2] == 1:
                    removeImage(this._UIinventory10[floor(this._DN2)][index2])
                    this._UIinventoryOn10[floor(this._DN2)][index2] = 0
if "l" in this._TRIGGEREDtext:
    this._GenINFO[84] = -1
    if this._UIinventoryOn10[42] == 0:
        attachImageToActor(this._UIinventory10[42], this.actor, 13, 136, 1)
        this._UIinventoryOn10[42] = 1
    for t in range(4):
        this._DN2 = 43
        if this._UIinventoryOn10[floor(this._DN2)][t] == 0:
            attachImageToActor(this._UIinventory10[floor(this._DN2)][t], this.actor, round(37
              + 80 * t), 167, 1)
            this._UIinventoryOn10[floor(this._DN2)][t] = 1
    for t in range(5):
        this._DN2 = 44
        if this._UIinventoryOn10[floor(this._DN2)][t] == 0:
            if t == 0
                or save.SkillLevelsMAX[floor(CustomLists.RANDOlist[44][floor(max(0, t - 1))])] >= 50 + 10 * t:
                this._UIinventoryOn10[floor(1 + this._DN2)][t] = 1
                attachImageToActor(this._UIinventory10[floor(this._DN2)][t], this.actor, round(379
                  + 66 * t), 171, 1)
                attachImageToActor(this._UIinventory10[floor(1
                  + this._DN2)][t], this.actor, round(369
                  + 66 * t), 198, 1)
            else:
                this._UIinventory10[floor(this._DN2)][t] = addImgInst("DungTalent.png")
                attachImageToActor(this._UIinventory10[floor(this._DN2)][t], this.actor, round(379
                  + 66 * t), 171, 1)
            this._UIinventoryOn10[floor(this._DN2)][t] = 1
    for t in range(10):
        this._DN2 = 46
        if this._UIinventoryOn10[floor(this._DN2)][t] == 0:
            if save.DungUpg[6][floor(max(0, t - 1))] >= 1 or t == 0 or t == 5:
                clearFiltersForImage(this._UIinventory10[floor(this._DN2)][t])
            else:
                setFilterForImage(
                    this._UIinventory10[floor(this._DN2)][t],
                    createBrightnessFilter(-90)
                )
            attachImageToActor(this._UIinventory10[floor(this._DN2)][t], this.actor, round(162
              + 84 * (t - 5 * floor(t / 5))), round(262
              + 70 * floor(t / 5)), 1)
            this._UIinventoryOn10[floor(this._DN2)][t] = 1
    for t in range(8):
        this._DN2 = 47
        if this._UIinventoryOn10[floor(this._DN2)][t] == 0:
            attachImageToActor(this._UIinventory10[floor(this._DN2)][t], this.actor, 734, round(178
              + 33 * t), 1)
            this._UIinventoryOn10[floor(this._DN2)][t] = 1
            GrowImgInstREAL(
                this._UIinventory10[floor(this._DN2)][t], 100
                * floor(save.DungUpg[5][t] / 50 * 175), 100, 0.6, "Normal Out"
            )
```

**Uses:** `GrowImgInstREAL`, `addImgInst`  
**Reads:** `CustomLists`, `DungUpg`, `SkillLevelsMAX`  

### _event_

**Inputs:** `graphics`, `i`, `s`

**Tables:** `Dungeon3Jobs[*][0]`, `Dungeon3Jobs[*][1]`, `RANDOlist[27][*]`, `RANDOlist[29][*]`, `RegAchieves[*][0]`, `UnlockinRNGitems[*]`

```python
DungUpg_entry = save.DungUpg[0][floor(this._GenINFO[19])]
DungItems_entry = CustomMaps.DungItems[str(this._GenINFO[19])][7]
if this.wrapper.enabled and this._GenINFO[3] != -1 and save.MenuType2 != 35:
    if save.OptionsListAccount[71] != this._GenINFO[13]:
        this._GenINFO[13] = save.OptionsListAccount[71]
        this._TRIGGEREDtext = "c"
        this._customEvent_DungeonStuffs()
    if this._GenINFO[12] != this._GenINFO[14]:
        this._GenINFO[14] = this._GenINFO[12]
        save.PopupType = 0
        save.DummyNumber = 5
        save.DummyText2 = "DungCredits1.png"
        i = getActorType(40)
        temp = save.OtherPlayers
        s = temp[str(save.UserInfo[0])].getX() + 4
        temp = save.OtherPlayers
        createRecycledActor(
            i, s,
            temp[str(save.UserInfo[0])].getY() - 66, 0
        )
        save.PopupType = 1
        save.DummyNumber = 5
        i = getActorType(40)
        temp = save.OtherPlayers
        s = temp[str(save.UserInfo[0])].getX() + 10
        temp = save.OtherPlayers
        createRecycledActor(
            i, s,
            temp[str(save.UserInfo[0])].getY() - 27, 2
        )
    graphics.setFont(getFont(80))
    if save.OptionsListAccount[77] > 0:
        graphics.drawString("@", 10, 7)
        graphics.drawString(">", 20, 17)
    else:
        graphics.drawString("!", 10, 7)
        graphics.drawString(
            str(round(max(0, save.OptionsListAccount[76] - 1))),
            round(
                24
                - graphics.font.getTextWidth(str(round(save.OptionsListAccount[76])))
                  / Engine.SCALE / 2
            ), 17
        )
    graphics.setFont(getFont(109))
    this._DT = "Rank_" + this._GenINFO[12]
    this._DN2 = 67 - round(
        getFont(109).getTextWidth(this._DT) / Engine.SCALE / 2
    )
    graphics.drawString(this._DT, this._DN2, 13)
    graphics.setFont(getFont(472))
    for m in range(2):
        if m == 0:
            this._DT = if this._GenINFO[3] == 3
                then str(CommaNotation(this._GenINFO[90]))
                else str(CommaNotation(save.OptionsListAccount[72 = Dungeon credits]))
        elif this._GenINFO[3] > 0:
            if this._GenINFO[34] != round(save.NONdummies[12]):
                this._GenINFO[34] = floor(save.NONdummies[12])
                s = [this.attributeTweens._CashDisp]
                if null == s[0]:
                    s[0] = new TweenFloat()
                    s[0].doOnUpdate() with e = s:
                        this._CashDisp = graphics[0].value
                    this.attributeTweens._CashDisp = s[0]
                s[0].tween(this._CashDisp, floor(save.NONdummies[12]), Easing.quadOut, 800)
            this._DT = str(CommaNotation(this._CashDisp))
        else:
            this._DT = str(CommaNotation(save.OptionsListAccount[73]))
        graphics.drawString(
            this._DT,
            round(127 - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE), round(35 + 22
              * m)
        )
    graphics.setFont(getFont(80))
    this._DN2 = save.OptionsListAccount[71]
    this._DN3 = CustomLists.RANDOlist[29][floor(this._GenINFO[12])]
    this._DT = round(this._DN2) + ("/" + round(this._DN3))
    graphics.drawString(
        this._DT,
        round(278 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 521
    )
    if this._GenINFO[3] > 0:
        graphics.setFont(getFont(33))
        for m in range(len(this._GenINFO[6])):
            this._DummyNumber = round(save.DungItems[str(this._GenINFO[6][m])])
            this._DN2 = m
            if this._DummyNumber > 1:
                this._DN2 = round(168 + (this._DN2
                  - floor(this._DN2 / this._GenINFO[7])
                  * this._GenINFO[7]) * (218
                  / (this._GenINFO[7] - 1)))
                this._DN3 = round(27 + 34 * floor(m / this._GenINFO[7]))
                graphics.drawString(str(this._DummyNumber), this._DN2, this._DN3)
        if round(408 + this._GenINFO[2]) != round(this._UIinventory10[1].get_x() / Engine.SCALE):
            setXForImage(this._UIinventory10[1], 408 + this._GenINFO[2])
        if this._GenINFO[3] == 1 or this._GenINFO[3] == 3:
            graphics.setFont(getFont(336))
            this._DummyNumber = round(this._GenINFO[1]
              - (save.TimeAway.GlobalTime - this._GenINFO[0]))
            if this._DummyNumber < 0:
                this._DummyNumber = 0
            this._DN2 = round(this._DummyNumber - 60 * floor(this._DummyNumber / 60))
            this._DT2 = if this._DN2 > 9 then str(this._DN2) else "0" + this._DN2
            this._DN2 = floor(this._DummyNumber / 60)
            this._DT = if this._DN2 > 9 then str(this._DN2) else "0" + this._DN2
            if this._GenINFO[3] == 3:
                graphics.drawString("^", round(513 + this._GenINFO[2] - 36), 8)
                graphics.drawString(this._DT
                  + ":" + this._DT2, 513 + this._GenINFO[2], 17)
                if this._GenINFO[91] == 1:
                    graphics.setFont(getFont(544))
                    graphics.drawString("c", 617, 8)
                this._texto = getFont(316)
                this._DL1 = []
                this._DL1.push(230)
                this._DL1.push(1)
                this._DL1.push("")
                this._DL1.push(this._texto)
                this._DummyList2 = linesofText(
                    StringTools.replace(str(CustomLists.Dungeon3Jobs[floor(this._GenINFO[96])][0]), "{", str(this._GenINFO[99])), this._DL1
                )
                graphics.setFont(getFont(109))
                for m in range(len(this._DummyList2)):
                    graphics.drawString(str(this._DummyList2[m]), 417, 48 + 13 * m)
                this._dummynumber = this._GenINFO[98][floor(this._GenINFO[96])]
                this._DummyNumber = CustomLists.Dungeon3Jobs[floor(this._GenINFO[96])][1]
                this._DT = this._dummynumber + ("/" + this._DummyNumber)
                if this._dummynumber >= this._DummyNumber:
                    graphics.setFont(getFont(137))
                else:
                    graphics.setFont(getFont(315))
                graphics.drawString(
                    this._DT,
                    round(438 - graphics.font.getTextWidth(this._DT)
                      / Engine.SCALE / 2), 12
                )
                if this._GenINFO[91] == 1:
                    graphics.setFont(getFont(544))
                    for index in range(6):
                        if this._GenINFO[94][index] == 1 and index != 0:
                            graphics.drawString("b", round(670
                              + 141 * floor(index / 3)), round(9
                              + 23 * (index - 3 * floor(index / 3))))
                        elif this._GenINFO[90] < 1 + ceil(index / 2):
                            graphics.drawString("a", round(670
                              + 141 * floor(index / 3)), round(9
                              + 23 * (index - 3 * floor(index / 3))))
            else:
                graphics.drawString("`", round(454 + this._GenINFO[2] - 36), 31)
                graphics.drawString(this._DT
                  + ":" + this._DT2, 454 + this._GenINFO[2], 42)
        if this._GenINFO[10] == 1:
            for index2 in range(floor(this._GenINFO[9])):
                if this._UIinventoryOn10[5][index2] == 1:
                    this._DN2 = CustomLists.RANDOlist[27][floor(this._GenINFO[9] + 3)]
                        * index2 + CustomLists.RANDOlist[27][round(this._GenINFO[9]
                          - 1)]
                    this._DummyList = CustomMaps.DungItems[str(this._GenINFO[11][index2])]
                    this._texto = getFont(336)
                    this._DL1 = []
                    this._DL1.push(210)
                    this._DL1.push(1)
                    this._DL1.push("")
                    this._DL1.push(this._texto)
                    this._DummyList2 = linesofText(str(this._DummyList[0]), this._DL1)
                    graphics.setFont(getFont(336))
                    temp = 0
                    this._DN3 = 0
                    o = len(this._DummyList2)
                    while temp < o:
                        u = temp++
                        if "temp" == str(this._DummyList2[u]).charAt(len(str(this._DummyList2[u])) - 1):
                            this._DN3 = 6
                        graphics.drawString(
                            str(this._DummyList2[u]),
                            round(this._DN2 + (114 + this._DN3)
                              - graphics.font.getTextWidth(str(this._DummyList2[u]))
                              / Engine.SCALE / 2), 210
                              + 25 * u
                        )
                    graphics.setFont(getFont(472))
                    this._texto = getFont(472)
                    this._DL1 = []
                    this._DL1.push(195)
                    this._DL1.push(1)
                    this._DL1.push("")
                    this._DL1.push(this._texto)
                    this._DummyList2 = linesofText(
                        StringTools.replace(
                            str(this._DummyList[4]), "{",
                            str(NotateNumber(this._DummyList[6]
                              + this._DummyList[2] * save.DungUpg[0][floor(this._GenINFO[11][index2])], "Small"))
                        ), this._DL1
                    )
                    this._DN3 = 0
                    temp = len(this._DummyList2)
                    for o in range(temp):
                        if "temp" == str(this._DummyList2[o]).charAt(len(str(this._DummyList2[o])) - 1):
                            this._DN3 = 3
                        graphics.drawString(
                            str(this._DummyList2[o]),
                            round(this._DN2 + (114 + this._DN3)
                              - graphics.font.getTextWidth(str(this._DummyList2[o]))
                              / Engine.SCALE / 2), round(270
                              + 18 * o)
                        )
    if this._GenINFO[3] == 0:
        if this._GenINFO[15] == 0 and this._GenINFO[19] != -1:
            this._DN3 = round(this._GenINFO[19] - 12 * floor(this._GenINFO[19] / 12))
            this._DN2 = this._DN3 - 4 * floor(this._DN3 / 6)
            this._DN2 = 91 + 78 * this._DN2
            if DungUpg_entry < 0:
                graphics.setFont(getFont(496))
                graphics.drawString("(", round(115 + this._DN2), 415)
            else:
                graphics.setFont(getFont(259))
                graphics.drawString("#" + DungUpg_entry
                  + "/" + DungItems_entry, round(13 + this._DN2), 414)
                graphics.drawString("$", round(125 + this._DN2), 426)
                graphics.drawString("^", round(14 + this._DN2), 434)
                graphics.setFont(getFont(472))
                if DungUpg_entry == DungItems_entry:
                    graphics.drawString("MAX_LV", round(37 + this._DN2), 438)
                else:
                    graphics.drawString(
                        str(CommaNotation(DungeonCalc("RngUpgCost", this._GenINFO[19]))), round(37
                          + this._DN2), 438
                    )
                graphics.setFont(getFont(496))
                if save.OptionsListAccount[72 = Dungeon credits] < DungeonCalc("RngUpgCost", this._GenINFO[19])
                    or DungUpg_entry == DungItems_entry:
                    graphics.drawString("^", round(118 + this._DN2), 417)
            this._DummyList = CustomMaps.DungItems[str(this._GenINFO[19])]
            this._texto = getFont(336)
            this._DL1 = []
            this._DL1.push(210)
            this._DL1.push(1)
            this._DL1.push("")
            this._DL1.push(this._texto)
            if DungUpg_entry < 0:
                this._DummyList2 = linesofText("??????", this._DL1)
            else:
                this._DummyList2 = linesofText(str(this._DummyList[0]), this._DL1)
            graphics.setFont(getFont(336))
            this._DN3 = 0
            for m in range(len(this._DummyList2)):
                if "temp" == str(this._DummyList2[m]).charAt(len(str(this._DummyList2[m])) - 1):
                    this._DN3 = 6
                graphics.drawString(
                    str(this._DummyList2[m]),
                    round(this._DN2 + (114 + this._DN3)
                      - graphics.font.getTextWidth(str(this._DummyList2[m]))
                      / Engine.SCALE / 2), 218
                      + 25 * m
                )
            graphics.setFont(getFont(472))
            this._texto = getFont(472)
            this._DL1 = []
            this._DL1.push(195)
            this._DL1.push(1)
            this._DL1.push("")
            this._DL1.push(this._texto)
            if DungUpg_entry < 0:
                if CustomLists.UnlockinRNGitems[floor(this._GenINFO[19])] > 1:
                    this._DummyList2 = linesofText(
                        "Unlock_this_item_by_completing_the_'"
                        + CustomLists.RegAchieves[floor(CustomLists.UnlockinRNGitems[floor(this._GenINFO[19])])][0]
                          + "'_Achievement_from_World_"
                        + ceil((CustomLists.UnlockinRNGitems[floor(this._GenINFO[19])]
                          + 1) / 70), this._DL1
                    )
                else:
                    this._DummyList2 = linesofText("Unlock_this_item_by_completing_the_'How_TF_should_I_know'_Achievement___from_World_4", this._DL1)
            else:
                this._DummyList2 = linesofText(
                    StringTools.replace(str(this._DummyList[4]), "{", str(NotateNumber(this._DummyList[6]
                      + this._DummyList[2] * DungUpg_entry, "Small"))), this._DL1
                )
            this._DN3 = 0
            for m in range(len(this._DummyList2)):
                if "temp" == str(this._DummyList2[m]).charAt(len(str(this._DummyList2[m])) - 1):
                    this._DN3 = 3
                graphics.drawString(
                    str(this._DummyList2[m]),
                    round(this._DN2 + (114 + this._DN3)
                      - graphics.font.getTextWidth(str(this._DummyList2[m]))
                      / Engine.SCALE / 2), round(280
                      + 18 * m)
                )
            graphics.setFont(getFont(472))
            this._texto = getFont(472)
            this._DL1 = []
            this._DL1.push(195)
            this._DL1.push(1)
            this._DL1.push("")
            this._DL1.push(this._texto)
            if DungUpg_entry < 0:
                this._DummyList2 = linesofText("temp", this._DL1)
            else:
                this._DummyList2 = linesofText(
                    StringTools.replace(str(this._DummyList[5]), "{", str(NotateNumber(this._DummyList[6]
                      + this._DummyList[2] * (DungUpg_entry + 1), "Small"))), this._DL1
                )
            this._DN3 = 0
            if DungUpg_entry != DungItems_entry:
                for index3 in range(len(this._DummyList2)):
                    if "temp" == str(this._DummyList2[index3]).charAt(len(str(this._DummyList2[index3])) - 1):
                        this._DN3 = 3
                    graphics.drawString(
                        str(this._DummyList2[index3]),
                        round(this._DN2 + (114 + this._DN3)
                          - graphics.font.getTextWidth(str(this._DummyList2[index3]))
                          / Engine.SCALE / 2), 376
                          + 18 * index3
                    )
        elif this._GenINFO[68] != 0
            and (save.MenuType == 0 or save.MenuType == 6)
            and save.MenuType2 == 0
            and this._GenINFO[15] == -1:
            graphics.setFont(getFont(496))
            this._DN2 = this._UIinventory10[41].get_x()
                / Engine.SCALE - getScreenX()
            this._DN3 = this._UIinventory10[41].get_y()
                / Engine.SCALE - getScreenY()
            graphics.alpha = 100 * this._UIinventory10[41].get_alpha() / 100
            this._DT2 = ""
            for index4 in range(len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56])):
                temp = save.OtherPlayers
                if str(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56][index4][0]) in save.OtherPlayers:
                    this._DT = "R"
                else:
                    this._DT = "S"
                    if "Y" != this._DT2:
                        this._DT2 = "N"
                graphics.drawString(this._DT, round(this._DN2
                  + 53 + (20 * (index4 - 5 * floor(index4 / 5))
                  + 10 * floor(index4 / 5))), round(this._DN3
                  + 125 + 12 * floor(index4
                  / 5)))
            if len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56]) == 0:
                this._DT2 = "N"
            if "N" != this._DT2:
                this._DT = if this._GenINFO[80] == 0 then "V" else "X"
                graphics.drawString(this._DT, round(this._DN2
                  + 180), round(this._DN3 + 117))
            else:
                this._DT = "T"
                graphics.drawString(this._DT, round(this._DN2
                  + 228), round(this._DN3 + 111))
                if len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56]) == 0:
                    this._DT = "W"
                else:
                    this._DT = "U"
                graphics.drawString(this._DT, round(this._DN2
                  + 20), round(this._DN3 + 174))
            graphics.alpha = 1
```

**Uses:** `CommaNotation`, `DungeonCalc`, `NotateNumber`, `_customEvent_DungeonStuffs`, `charAt`, `doOnUpdate`, `drawString`, `getTextWidth`, `getX`, `getY`, `get_alpha`, `get_x`, `get_y`, `linesofText`, `push`, `setFont`, `tween`  
**Reads:** `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyText2`, `DungItems`, `DungUpg`, `MenuType`, `MenuType2`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PopupType`, `TimeAway`, `UserInfo`  

### _event_2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ClassNames[*]`, `DungEquipClassReq[*]`, `DungEquipClassReq[*][0]`, `DungEquipClassReq[*][1]`, `DungFlurboShop[*][1]`, `DungFlurboShop[*][2]`, `DungFlurboShop[*][3]`, `DungFlurboShop[*][4]`, `DungPassiveStats2[*]`, `DungPassiveStats2[*][0]`, `DungPassiveStats2[*][1]`, `DungPassiveStats2[*][2]`, `DungPassiveStats2[*][3]`, `DungPassiveStats2[*][4]`, `DungPassiveStats[*]`, `DungPassiveStats[*][0]`, `DungPassiveStats[*][1]`, `DungPassiveStats[*][2]`, `DungPassiveStats[*][3]`, `DungPassiveStats[*][4]`, `EquipmentTypeReq[0]`, `RANDOlist[30][*]`, `RANDOlist[44][*]`, `TraitDescriptions[*]`

```python
if this.wrapper.enabled and this._GenINFO[3] != -1:
    if this._GenINFO[3] > 0
        and this._GenINFO[30] != -1
        and this._UIinventoryOn10[36] == 1:
        if this._GenINFO[30] == 0 and this._GenINFO[73] == 1:
            graphics.setFont(getFont(496))
            this._DN3 = this._UIinventory10[36].get_x() / Engine.SCALE
            this._DN4 = this._UIinventory10[36].get_y() / Engine.SCALE
            t = save.EquipmentOrder[0]
            i = CustomLists.EquipmentTypeReq[0]
            s = save.ItemDefinitionsGET
            if "Blank" != t[i.indexOf(s[this._GenINFO[32].ActorEvents_44._DropType].typeGen)]:
                t = save.EquipmentOrder[0]
                i = CustomLists.EquipmentTypeReq[0]
                s = save.ItemDefinitionsGET
                if str(t[i.indexOf(s[this._GenINFO[32].ActorEvents_44._DropType].typeGen)]).startswith("Dung"):
                    graphics.drawString('"', round(min(691, this._DN3
                      + 273)), round(this._DN4
                      + 86))
            this._DN2 = this._GenINFO[36]
            if this._DN2 >= 0:
                this._DT = "+" + CommaNotation(this._DN2) + "_DAMAGE"
                if round(this._DN2) == 0:
                    graphics.drawString("z", round(this._DN3
                      + 20), round(this._DN4 + 45))
                else:
                    graphics.drawString("[", round(this._DN3
                      + 20), round(this._DN4 + 45))
                graphics.setFont(getFont(151))
            else:
                this._DT = if this._DN2 < 1000 then floor(this._DN2)
                  + "_DAMAGE" else CommaNotation(this._DN2)
                  + "_DAMAGE"
                graphics.drawString("]", round(this._DN3 + 20), round(this._DN4 + 45))
                graphics.setFont(getFont(74))
            graphics.drawString(
                this._DT,
                round(this._DN3 + 84 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), round(this._DN4
                  + 48)
            )
            s = save.ItemDefinitionsGET
            this._DummyNumber = if "aWeapon" == s[this._GenINFO[32].ActorEvents_44._DropType].typeGen
                then DungeonCalc(
                    "Sellprice_Weapon", this._GenINFO[32].ActorEvents_44._DropType.charAt(len(this._GenINFO[32].ActorEvents_44._DropType)
                      - 1) + 5
                    * max(0, save.Number2Letter.indexOf(this._GenINFO[32].ActorEvents_44._DropType.charAt(len(this._GenINFO[32].ActorEvents_44._DropType)
                      - 2)) - 27)
                )
                else DungeonCalc("Sellprice_Equipment", this._GenINFO[32].ActorEvents_44._DropType.charAt(len(this._GenINFO[32].ActorEvents_44._DropType)
                  - 1))
            this._DT2 = str(CommaNotation(this._DummyNumber))
            graphics.setFont(getFont(472))
            graphics.drawString(
                this._DT2,
                round(this._DN3 + 284 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE), round(this._DN4
                  + 49)
            )
        elif this._GenINFO[30] == 1:
            graphics.setFont(getFont(496))
            this._DN3 = this._UIinventory10[36].get_x() / Engine.SCALE
            this._DN4 = this._UIinventory10[36].get_y() / Engine.SCALE
            if "DungEnhancer0" == this._GenINFO[32].ActorEvents_44._DropType:
                this._DT = ":"
            elif "DungEnhancer1" == this._GenINFO[32].ActorEvents_44._DropType:
                this._DT = "'"
            else:
                this._DT = "/"
            graphics.drawString(this._DT, round(this._DN3 + 17), round(this._DN4 + 37))
            this._texto = getFont(75)
            this._DL1 = []
            this._DL1.push(94)
            this._DL1.push(1)
            this._DL1.push("")
            this._DL1.push(this._texto)
            this._DN2 = this._GenINFO[42][floor(this._GenINFO[39])]
            if "Blank" != save.EquipmentOrder[0][floor(this._DN2)]
                and "Dung" in str(save.EquipmentOrder[0][floor(this._DN2)]):
                this._DM = save.EquipmentMap[0][floor(this._DN2)]
                if "UQ1txt" in this._DM:
                    this._DT = "{" + this._DM.UQ1val
                      + str(this._DM.UQ1txt).toLowerCase()
                else:
                    s = save.ItemDefinitionsGET
                    if "0" == s[str(save.EquipmentOrder[0][floor(this._DN2)])].UQ1txt:
                        this._DT = "No_Enhancement"
                    else:
                        t = str(this._DM.UQ1val)
                        s = save.ItemDefinitionsGET
                        this._DT = "{" + (
                            t
                            + str(s[str(save.EquipmentOrder[0][floor(this._DN2)])].UQ1txt).toLowerCase()
                        )
            else:
                this._DT = "No_" + this._GenINFO[43][floor(this._GenINFO[39])]
                  + "_Equipped"
            this._DummyList2 = linesofText(this._DT, this._DL1)
            graphics.setFont(getFont(75))
            this._DN2 = 0
            for index in range(len(this._DummyList2)):
                if "temp" == str(this._DummyList2[index]).charAt(len(str(this._DummyList2[index])) - 1):
                    this._DN2 = 0
                graphics.drawString(
                    str(this._DummyList2[index]),
                    round(99 + this._DN3 - graphics.font.getTextWidth(str(this._DummyList2[index]))
                      / Engine.SCALE / 2), round(this._DN4
                      + 12 * index + 39 + 6 * (2 - len(this._DummyList2)))
                )
            this._DummyNumber = DungeonCalc("Sellprice_Enhancer", 1)
            this._DT2 = str(CommaNotation(this._DummyNumber))
            graphics.setFont(getFont(472))
            graphics.drawString(
                this._DT2,
                round(this._DN3 + 284 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE), round(this._DN4
                  + 45)
            )
    if this._GenINFO[24] > -1:
        setDrawingLayerToActorLayer(save.OriginPixelActor[5])
        graphics.setFont(getFont(472))
        for index2 in range(7):
            this._DN2 = this._GenINFO[27][0]
            this._DN3 = this._GenINFO[27][1]
            if index2 == 6:
                this._DN2 = round(509 + this._DN2)
                this._DN3 = round(102 + this._DN3)
            else:
                this._DN2 = round(26 + 162
                  * (index2 - 3 * floor(index2 / 3))
                  + this._DN2)
                this._DN3 = round(28 + 74 * floor(index2 / 3) + this._DN3)
            graphics.drawString("*", round(this._DN2 + 11), round(this._DN3 + 113))
            this._DT = str(CommaNotation(DungeonCalc("NpcShopCost", index2)))
            graphics.drawString(
                this._DT,
                round(this._DN2 + (126 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE)), round(this._DN3
                  + 117)
            )
        this._DT = str(CommaNotation(this._GenINFO[106]))
        graphics.drawString(
            this._DT,
            round(this._GenINFO[27][0]
              + (394 - graphics.font.getTextWidth(this._DT)
              / Engine.SCALE)), round(this._GenINFO[27][1]
              + 249)
        )
        graphics.translateToScreen()
    if this._GenINFO[15] == 0 and this._GenINFO[17] == 1:
        for index3 in range(8):
            this._DummyList = CustomLists.DungPassiveStats[index3]
            this._DN2 = 738
            graphics.setFont(getFont(496))
            if index3 == this._GenINFO[21]:
                graphics.drawString("*", 731, round(156 + 33 * index3))
            graphics.setFont(getFont(472))
            this._DT = this._DummyList[0]
              + ":temp+" + round(10 * ArbitraryCode5Inputs(str(this._DummyList[3]), this._DummyList[1], this._DummyList[2], save.DungUpg[1][index3], 0, 0))
              / 10 + StringTools.replace(str(this._DummyList[4]), "temp", "")
            graphics.drawString(this._DT, this._DN2, round(161 + 33 * index3))
            this._DN2 += graphics.font.getTextWidth(this._DT) / Engine.SCALE
            if save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("PassiveStatCost", index3)
                and save.DungUpg[1][floor(this._GenINFO[21])] < 100:
                graphics.setFont(getFont(496))
                graphics.drawString("&", 910, round(153 + 33 * index3))
        if this._GenINFO[21] == -1:
            graphics.setFont(getFont(472))
            this._DT = "Select_a_Stat"
            graphics.drawString(
                this._DT,
                round(835 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 427
            )
        else:
            graphics.setFont(getFont(259))
            graphics.drawString(
                "#"
                + save.DungUpg[1][floor(this._GenINFO[21])] + "/100", 739, 420
            )
            graphics.drawString("^", 740, 439)
            if save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("PassiveStatCost", this._GenINFO[21]):
                graphics.drawString("&", 842, 422)
            else:
                graphics.drawString("=", 842, 422)
            graphics.drawString("$", 850, 431)
            graphics.setFont(getFont(472))
            graphics.drawString(
                str(CommaNotation(DungeonCalc("PassiveStatCost", this._GenINFO[21]))), 763, 443
            )
        if this._GenINFO[87] != -1:
            graphics.setFont(getFont(106))
            graphics.drawString("%^", 285, 53)
            graphics.drawString(
                str(save.Number2Letter[floor(28
                  + CustomLists.RANDOlist[30][floor(4
                  * this._GenINFO[87] + 3)])]), 289, 57
            )
            graphics.setFont(getFont(472))
            graphics.drawString(
                str(CustomLists.TraitDescriptions[floor(this._GenINFO[87])]), 315, 62
            )
    elif this._GenINFO[15] == 1 and this._GenINFO[17] == 0:
        graphics.setFont(getFont(496))
        graphics.drawString("t", 749, 91)
        for i in range(8):
            this._DummyList = CustomLists.DungPassiveStats2[i]
            this._DN2 = 738
            graphics.setFont(getFont(496))
            if i == this._GenINFO[21]:
                graphics.drawString("y", 731, round(156 + 33 * i))
            graphics.setFont(getFont(472))
            this._DT = this._DummyList[0]
              + ":temp+" + round(10 * ArbitraryCode5Inputs(str(this._DummyList[3]), this._DummyList[1], this._DummyList[2], save.DungUpg[5][i], 0, 0))
              / 10 + StringTools.replace(str(this._DummyList[4]), "temp", "")
            graphics.drawString(this._DT, this._DN2, round(161 + 33 * i))
            this._DN2 += graphics.font.getTextWidth(this._DT) / Engine.SCALE
            if save.OptionsListAccount[73] >= DungeonCalc("PassiveStatCost2", i)
                and save.DungUpg[5][i] < 50:
                graphics.setFont(getFont(496))
                graphics.drawString("x", 910, round(153 + 33 * i))
        if this._GenINFO[21] == -1:
            graphics.setFont(getFont(472))
            this._DT = "Select_a_Stat"
            graphics.drawString(
                this._DT,
                round(835 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 427
            )
        else:
            graphics.setFont(getFont(259))
            graphics.drawString(
                "#"
                + save.DungUpg[5][floor(this._GenINFO[21])] + "/50", 739, 420
            )
            graphics.drawString(")", 740, 439)
            if save.OptionsListAccount[73] >= DungeonCalc("PassiveStatCost2", this._GenINFO[21]):
                graphics.drawString("\\", 842, 422)
            else:
                graphics.drawString("(", 842, 422)
            graphics.drawString("$", 850, 431)
            graphics.setFont(getFont(472))
            graphics.drawString(
                str(CommaNotation(DungeonCalc("PassiveStatCost2", this._GenINFO[21]))), 763, 443
            )
        if this._GenINFO[84] == -1:
            graphics.setFont(getFont(472))
            this._DT = "Select_a_Keychain,_Star_Talent_book,_or_Jewelry_Equipment"
            graphics.drawString(
                this._DT,
                round(366 - graphics.font.getTextWidth(this._DT)
                  / Engine.SCALE / 2), 427
            )
        else:
            graphics.setFont(getFont(472))
            this._DT = str(CustomLists.DungFlurboShop[floor(this._GenINFO[84])][3])
            for i in range(len(this._DT.split("|"))):
                graphics.drawString(
                    str(this._DT.split("|")[i]),
                    round(94 - graphics.font.getTextWidth(str(this._DT.split("|")[i]))
                      / Engine.SCALE / 2), round(440
                      - 10 * len(this._DT.split("|"))
                      + 21 * i)
                )
            graphics.setFont(getFont(259))
            this._DummyNumber = 0
            if CustomLists.DungFlurboShop[floor(this._GenINFO[84])][2] == 1:
                if this._GenINFO[84] < 4:
                    this._DummyNumber = 1
                elif this._GenINFO[84] < 9:
                    if save.SkillLevelsMAX[floor(CustomLists.RANDOlist[44][floor(max(0, this._GenINFO[84] - 5))])] >= round(60 + 10 * (this._GenINFO[84] - 4)):
                        this._DummyNumber = 1
                elif save.DungUpg[6][floor(this._GenINFO[84] - 10)] >= 1:
                    this._DummyNumber = 1
            else:
                this._DummyNumber = 1
            if this._DummyNumber == 1:
                this._DN2 = CustomLists.DungFlurboShop[floor(this._GenINFO[84])][1]
                if this._DummyNumber == 1 and save.OptionsListAccount[73] >= this._DN2:
                    this._DT = "\\"
                else:
                    this._DT = "("
                graphics.drawString(this._DT, 619, 422)
                graphics.drawString("-", 624, 431)
                graphics.drawString(")", 517, 439)
                graphics.drawString("COST:", 516, 420)
                graphics.setFont(getFont(472))
                graphics.drawString(
                    str(CommaNotation(this._DN2)), 540, 443
                )
                this._DT = str(CustomLists.DungFlurboShop[floor(this._GenINFO[84])][4])
            elif this._GenINFO[84] < 4:
                this._DT = "Honestly_I_havent_gotten_a_clue_yet._Cow_a_bunga_dude_"
            elif this._GenINFO[84] < 9:
                this._DT = "You_must_get_(and_use)_the_previous_Star_Talent_to_Max_Lv_"
                  + round(60 + 10 * (this._GenINFO[84] - 4))
                  + "+_before_you_can_purchase_this!"
            elif this._GenINFO[84] < 14:
                this._DT = "You_must_purchase_the_previous_Pendant_before_you_can_buy_this_one."
            else:
                this._DT = "You_must_purchase_the_previous_Ring_before_you_can_buy_this_one."
            this._texto = getFont(316)
            this._DL1 = []
            this._DL1.push(315)
            this._DL1.push(1)
            this._DL1.push("")
            this._DL1.push(this._texto)
            this._DummyList2 = linesofText(this._DT, this._DL1)
            graphics.setFont(getFont(316))
            for i in range(len(this._DummyList2)):
                graphics.drawString(str(this._DummyList2[i]), 181, 424 + 16 * i)
    elif this._GenINFO[15] == 0 and this._GenINFO[17] == 2:
        for i in range(3):
            if this._GenINFO[12] >= round(this._GenINFO[23][round(i + 3 * max(i - 1, 0))]):
                if this._GenINFO[22][i] == 0:
                    graphics.setFont(getFont(496))
                    graphics.drawString("&", round(470
                      * i + -231 * floor(i / 2)
                      + 185), 268)
                    graphics.setFont(getFont(109))
                    graphics.drawString("Drop_Rate:", round(206
                      * i + 264 * floor(i / 2)
                      + 77), 269)
                    graphics.setFont(getFont(472))
                    graphics.drawString(
                        "+"
                        + round(5 * save.DungUpg[4][i])
                          + "%", round(206 * i + 264 * floor(i / 2) + 77), 284
                    )
                else:
                    graphics.setFont(getFont(496))
                    graphics.drawString(")", round(206
                      * i + 264 * floor(i / 2)
                      + 63), 266)
                    graphics.drawString("+", round(470
                      * i + -231 * floor(i / 2)
                      + 207), 160)
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        "+"
                        + round(5 * (save.DungUpg[4][i] + 1))
                          + "%_Drop_Rate", round(206 * i + 264 * floor(i / 2) + 77), 266
                    )
                    graphics.setFont(getFont(259))
                    graphics.drawString("^", round(206
                      * i + 264 * floor(i / 2)
                      + 77), 280)
            if i > 0 and this._GenINFO[22][i] == 1:
                if save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("Enhance_DRcost", i):
                    this._DT2 = "&"
                else:
                    this._DT2 = "="
                graphics.setFont(getFont(496))
                graphics.drawString(this._DT2, round(388 + 470 * (i - 1)), 268)
                graphics.setFont(getFont(472))
                graphics.drawString(
                    str(CommaNotation(DungeonCalc("Enhance_DRcost", i))), round(306
                      + 470 * (i - 1)), 284
                )
        if this._GenINFO[22][0] == 1:
            graphics.setFont(getFont(496))
            if save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("Enhance_DRcost", 3):
                this._DT2 = "&"
            else:
                this._DT2 = "="
            graphics.drawString(this._DT2, 185, 221)
            if save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("Enhance_DRcost", 0):
                this._DT2 = "&"
            else:
                this._DT2 = "="
            graphics.drawString(this._DT2, 185, 268)
            if save.DungUpg[4][3] % 2 == 1:
                graphics.drawString("Z", 115, 193)
            graphics.setFont(getFont(259))
            graphics.drawString("^", 77, 232)
            graphics.setFont(getFont(472))
            this._DT2 = str(CommaNotation(DungeonCalc("Enhance_DRcost", 3)))
            graphics.drawString(this._DT2, 100, 236)
            this._DT2 = str(CommaNotation(DungeonCalc("Enhance_DRcost", 0)))
            graphics.drawString(this._DT2, 100, 284)
        for i in range(6):
            if this._GenINFO[22][1] == 1
                and i < 4
                or this._GenINFO[22][2] == 1
                and i >= 4:
                this._DN4 = 10 * floor(i / 4)
                if save.DungUpg[3][i + 4] != -1:
                    this._DN2 = i
                    this._DummyList2 = CustomLists.DungEquipClassReq[floor(save.DungUpg[3][floor(this._DN2
                      + 4)] + 4 * this._DN2)]
                    graphics.setFont(getFont(496))
                    graphics.drawString("-", round(228 + this._DN4 + 115 * i), 157)
                    graphics.drawString(
                        str(save.Number2Letter[round(1 + save.DungUpg[3][i + 4])]),
                        round(
                            309 - graphics.font.getTextWidth(str(save.Number2Letter[round(1
                              + save.DungUpg[3][i + 4])]))
                              / Engine.SCALE / 2 + this._DN4
                              + 115 * i
                        ), 168
                    )
                    this._DT = str(CustomLists.ClassNames[floor(this._DummyList2[0])])
                    this._DT = this._DT.charAt(0).toUpperCase()
                      + this._DT.substring(1, len(this._DT)).toLowerCase()
                    if getFont(75).getTextWidth(this._DT) / Engine.SCALE > 70:
                        this._DT = this._DT.substring(0, 7) + "..."
                    this._DummyList = StringTools.replace(StringTools.replace("Get_a/Lv.#/$", "$", this._DT), "#", str(this._DummyList2[1])).split("/")
                    s = cache.DNSM.FamBonusQTYs
                    if cache.DNSM.FamBonusQTYs[(2 * this._DummyList2[0] + "list")] is set:
                        s = cache.DNSM.FamBonusQTYs
                        this._DN3 = s[(2 * this._DummyList2[0] + "list")][1]
                    else:
                        this._DN3 = 0
                    if save.DungUpg[3][i + 4] < 4:
                        if this._DN3 >= this._DummyList2[1]:
                            graphics.setFont(getFont(496))
                            graphics.drawString("{", round(237
                              + this._DN4 + 115 * this._DN2), 217)
                            graphics.drawString("&", round(247
                              + this._DN4 + 115 * this._DN2), 221)
                            graphics.setFont(getFont(137))
                        else:
                            graphics.setFont(getFont(75))
                    else:
                        this._DummyList = ["Max", "Equip", "Achieved!"]
                        graphics.setFont(getFont(223))
                    graphics.drawString(
                        str(this._DummyList[0]),
                        round(308 + this._DN4 - graphics.font.getTextWidth(str(this._DummyList[0]))
                          / Engine.SCALE / 2 + 115
                          * this._DN2), 219
                    )
                    graphics.drawString(
                        str(this._DummyList[1]),
                        round(308 + this._DN4 - graphics.font.getTextWidth(str(this._DummyList[1]))
                          / Engine.SCALE / 2 + 115
                          * this._DN2), 231
                    )
                    graphics.drawString(
                        str(this._DummyList[2]),
                        round(308 + this._DN4 - graphics.font.getTextWidth(str(this._DummyList[2]))
                          / Engine.SCALE / 2 + 115
                          * this._DN2), 243
                    )
```

**Uses:** `ArbitraryCode5Inputs`, `CommaNotation`, `DungeonCalc`, `charAt`, `drawString`, `getTextWidth`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `split`, `substring`, `toLowerCase`, `toUpperCase`, `translateToScreen`  
**Reads:** `CustomLists`, `DNSM`, `DungUpg`, `EquipmentMap`, `EquipmentOrder`, `ItemDefinitionsGET`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `SkillLevelsMAX`  

### _event_3

**Tables:** `DungEnhanceINFO[0]`, `DungEnhanceINFO[0][*]`, `DungEnhanceINFO[1]`, `DungEnhanceINFO[1][*]`, `DungEnhanceINFO[2]`, `DungEnhanceINFO[2][*]`, `EquipmentTypeReq[0]`

```python
if this.wrapper.enabled and this._GenINFO[3] != -1 and this._GenINFO[3] > 0:
    if this._GenINFO[3] == 3:
        if IsXYmouseWithinBounds(604, 657, 0, 46) == 1:
            save.BlockMovement = 1
            if this._GenINFO[91] == 0:
                this._GenINFO[91] = 1
                this._GenINFO[101] = 1
            else:
                this._GenINFO[91] = 0
        elif this._GenINFO[91] == 1 and IsXYmouseWithinBounds(670, 937, 9, 75) == 1:
            save.BlockMovement = 1
            this._DummyNumber = min(
                5,
                max(
                    0,
                    floor((getMouseY() - 9) / 23) + 3
                    * floor((getMouseX() - 670) / 135)
                )
            )
            if (this._DummyNumber == 0 or this._GenINFO[94][floor(this._DummyNumber)] == 0)
                and this._GenINFO[90] >= 1 + ceil(this._DummyNumber / 2):
                if this._DummyNumber == 0:
                    this._GenINFO[45] = "NPCshop"
                    if randomFloat() < 0.27:
                        this._GenINFO[45] = "RandomGrey"
                    e = randomInt(0, 4)
                    t = save.OtherPlayers
                    s = t[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                    t = save.OtherPlayers
                    i = str(save.UserInfo[0])
                    DropSomething(
                        "DungRNG0", 1, 0, e, 5, s, 0,
                        (t[i].getXCenter() - 16
                          + randomInt(-60, 60)), t[i].ActorEvents_20._PlayerNode
                    )
                this._GenINFO[94][floor(this._DummyNumber)] = 1
                this._GenINFO[90] = round(this._GenINFO[90]
                  - (1 + ceil(this._DummyNumber / 2)))
    this._GenINFO[46] = 0
    if this._GenINFO[24] > -0.5:
        save.BlockMovement = 6
        if IsXYmouseWithinBounds(this._GenINFO[27][0], this._GenINFO[27][0] + 679, this._GenINFO[27][1] - 25, 25 + this._GenINFO[27][1]) == 1:
            this._GenINFO[26] = 1
            this._GenINFO[28][0] = getMouseX()
            this._GenINFO[28][1] = getMouseY()
            this._GenINFO[29][0] = this._GenINFO[27][0]
            this._GenINFO[29][1] = this._GenINFO[27][1]
    if this._GenINFO[30] != -1
        and this._UIinventoryOn10[36] == 1
        and null != this._GenINFO[32]:
        this._GenINFO[41] = 0
        save.BlockMovement = 1
        this._DN3 = this._UIinventory10[36].get_x() / Engine.SCALE
        this._DN4 = this._UIinventory10[36].get_y() / Engine.SCALE
        if this._GenINFO[30] == 0:
            if IsXYmouseWithinBounds(this._DN3 + 14, this._DN3 + 153, this._DN4 + 12, this._DN4 + 69) == 1:
                e = CustomLists.EquipmentTypeReq[0]
                t = save.ItemDefinitionsGET
                this._DN2 = e.indexOf(t[this._GenINFO[32].ActorEvents_44._DropType].typeGen)
                if this._DN2 == 5
                    and "Blank" != save.EquipmentOrder[0][floor(this._DN2)]:
                    this._DN2 = 7
                if "Blank" == save.EquipmentOrder[0][floor(this._DN2)]
                    or "DungWeapon" in str(save.EquipmentOrder[0][floor(this._DN2)])
                    or "DungEquipment" in str(save.EquipmentOrder[0][floor(this._DN2)]):
                    save.EquipmentOrder[0][floor(this._DN2)] = this._GenINFO[32].ActorEvents_44._DropType
                    save.EquipmentQuantity[0][floor(this._DN2)] = 1
                    save.EquipmentMap[0][floor(this._DN2)] = this._GenINFO[32].ActorEvents_44._DroppedMap
                    this._GenINFO[32].ActorEvents_44._CollectedStatus = 1
                    if this._DN2 == 1.337:
                        Player("actor")[0].setAnimation("0")
                elif "Blank" in save.InventoryOrder:
                    save.ItemMap[save.InventoryOrder.indexOf("Blank")] = save.EquipmentMap[0][floor(this._DN2)]
                    save.ItemQuantity[save.InventoryOrder.indexOf("Blank")] = 1
                    save.InventoryOrder[save.InventoryOrder.indexOf("Blank")] = save.EquipmentOrder[0][floor(this._DN2)]
                    save.EquipmentOrder[0][floor(this._DN2)] = this._GenINFO[32].ActorEvents_44._DropType
                    save.EquipmentMap[0][floor(this._DN2)] = this._GenINFO[32].ActorEvents_44._DroppedMap
                    this._GenINFO[32].ActorEvents_44._CollectedStatus = 1
                    if this._DN2 == 1.337:
                        Player("actor")[0].setAnimation("0")
                else:
                    save.PopupType = 142
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
            elif IsXYmouseWithinBounds(this._DN3 + 159, this._DN3 + 300, this._DN4 + 12, this._DN4 + 69) == 1:
                t = save.ItemDefinitionsGET
                if "aWeapon" == t[this._GenINFO[32].ActorEvents_44._DropType].typeGen:
                    save.NONdummies[12] += DungeonCalc("Sellprice_Weapon", this._GenINFO[32].ActorEvents_44._DropType.charAt(len(this._GenINFO[32].ActorEvents_44._DropType)
                      - 1) + 5 * max(0, save.Number2Letter.indexOf(this._GenINFO[32].ActorEvents_44._DropType.charAt(len(this._GenINFO[32].ActorEvents_44._DropType) - 2))
                      - 27))
                else:
                    save.NONdummies[12] += DungeonCalc("Sellprice_Equipment", this._GenINFO[32].ActorEvents_44._DropType.charAt(len(this._GenINFO[32].ActorEvents_44._DropType)
                      - 1))
                this._GenINFO[32].ActorEvents_44._CollectedStatus = 1
        elif this._GenINFO[30] == 1:
            if IsXYmouseWithinBounds(this._DN3 + 14, this._DN3 + 153, this._DN4 + 12, this._DN4 + 69) == 1:
                this._DN2 = this._GenINFO[42][floor(this._GenINFO[39])]
                if "Blank" != save.EquipmentOrder[0][floor(this._DN2)]
                    and "Dung" in str(save.EquipmentOrder[0][floor(this._DN2)]):
                    this._DummyList = if this._DN2 == 1
                        then CustomLists.DungEnhanceINFO[0][randomInt(0, round(len(CustomLists.DungEnhanceINFO[0])
                          - 1))] else if this._DN2 == 3 or this._DN2 == 5 or this._DN2 == 7
                        then CustomLists.DungEnhanceINFO[2][randomInt(0, round(len(CustomLists.DungEnhanceINFO[2])
                          - 1))]
                        else CustomLists.DungEnhanceINFO[1][randomInt(0, round(len(CustomLists.DungEnhanceINFO[1])
                          - 1))]
                    save.EquipmentMap[0][floor(this._DN2)].UQ1txt = this._DummyList[0]
                    if randomFloat() < 0.175:
                        t = save.EquipmentMap[0][floor(this._DN2)]
                        e = this._DummyList[2]
                    else:
                        t = save.EquipmentMap[0][floor(this._DN2)]
                        e = randomInt(floor(this._DummyList[1]), ceil(0.7
                          * this._DummyList[2]))
                    t.UQ1val = e
                    this._GenINFO[32].ActorEvents_44._CollectedStatus = 1
                    save.DummyText = "etcPixelDropLol"
                    save.dummyDamageDealt = 0
                    save.dummyDisplayPopup = StringTools.replace("{"
                      + save.EquipmentMap[0][floor(this._DN2)].UQ1val
                      + save.EquipmentMap[0][floor(this._DN2)].UQ1txt, "%", "[")
                    save.dummyDisplayEXPTYPE = "Null"
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    save.dummyDisplayEXPTYPE = "Null"
                    t = cache.DNSM
                    t.TotStatMAP = new StringMap()
                    this._DN2 = TotalStats("calcEtcBonuses")
            elif IsXYmouseWithinBounds(this._DN3 + 159, this._DN3 + 300, this._DN4 + 12, this._DN4 + 69) == 1:
                save.NONdummies[12] += DungeonCalc("Sellprice_Enhancer", 1)
                if randomFloat() < cache.DNSM.DungeonStats.enhanceSellRNG / 100:
                    this._GenINFO[45] = "EnhancerSoldRNG"
                    t = save.OtherPlayers
                    e = t[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                    t = save.OtherPlayers
                    s = t[str(save.UserInfo[0])].getXCenter()
                      - 16 + randomInt(-140, 140)
                    t = save.OtherPlayers
                    DropSomething(
                        "DungRNG0", 1, 0, 0, 0, e, 0, s,
                        t[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                    )
                this._GenINFO[32].ActorEvents_44._CollectedStatus = 1
            elif IsXYmouseWithinBounds(this._DN3, this._DN3 + 312, this._DN4 + -60, this._DN4) == 1:
                if "DungEnhancer1" == this._GenINFO[32].ActorEvents_44._DropType:
                    if this._GenINFO[72][floor(min(3, max(0, floor((getMouseX() - (this._DN3 + 32)) / 65))))] == 1:
                        this._GenINFO[39] = min(3, max(0, floor((getMouseX() - (this._DN3 + 32))
                          / 65)))
                        this._TRIGGEREDtext = "f"
                        this._customEvent_DungeonStuffs3()
                    this._GenINFO[41] = 1
                elif "DungEnhancer2" == this._GenINFO[32].ActorEvents_44._DropType:
                    if this._GenINFO[72][floor(min(6, max(4, 4 + floor((getMouseX() - (this._DN3 + 65)) / 65))))] == 1:
                        this._GenINFO[39] = min(6, max(4, 4
                          + floor((getMouseX() - (this._DN3 + 65)) / 65)))
                        this._TRIGGEREDtext = "f"
                        this._customEvent_DungeonStuffs3()
                    this._GenINFO[41] = 1
        if this._GenINFO[41] != 1:
            this._GenINFO[30] = -1
            this._GenINFO[32] = null
            this._GenINFO[33] = 1
```

**Uses:** `DropSomething`, `DungeonCalc`, `IsXYmouseWithinBounds`, `Player`, `TotalStats`, `_customEvent_DungeonStuffs3`, `charAt`, `getXCenter`, `get_x`, `get_y`, `indexOf`, `setAnimation`  
**Reads:** `BlockMovement`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyText`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `NONdummies`, `Number2Letter`, `OtherPlayers`, `PopupType`, `UserInfo`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_4

**Tables:** `DungEquipClassReq[*]`, `DungEquipClassReq[*][0]`, `DungEquipClassReq[*][1]`, `DungFlurboShop[*][0]`, `DungFlurboShop[*][1]`, `DungFlurboShop[*][2]`, `RANDOlist[27][*]`, `RANDOlist[30][*]`, `RANDOlist[44][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
DungItems_entry = CustomMaps.DungItems[this._DT][0]
OtherPlayers_entry = save.OtherPlayers[UserInfo_entry]
if this.wrapper.enabled and this._GenINFO[3] != -1:
    if this._GenINFO[3] == 0:
        if this._GenINFO[68] != 0
            or this._GenINFO[15] != -1
            or save.MenuType != 0
            and save.MenuType != 6
            or save.MenuType2 != 0:
            if this._GenINFO[68] == 2:
                if IsXYmouseWithinBounds(this._GenINFO[69][floor(this._GenINFO[70])][4] - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][4] + 275 - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][5] - getScreenY(), this._GenINFO[69][floor(this._GenINFO[70])][5] + 210 - getScreenY()) != 1:
                    this._GenINFO[68] = 1
                    moveImageBy(this._UIinventory10[41], 0, 15, 0.3, Easing.quadOut)
                    fadeImageTo(this._UIinventory10[41], 0, 0.2, Easing.linear)
                    runLater(400, this.actor):
                        if this._UIinventoryOn10[41] == 1:
                            this._UIinventoryOn10[41] = 0
                            removeImage(this._UIinventory10[41])
                        this._GenINFO[68] = 0
                elif IsXYmouseWithinBounds(this._GenINFO[69][floor(this._GenINFO[70])][4] + 170 - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][4] + 256 - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][5] + 104 - getScreenY(), this._GenINFO[69][floor(this._GenINFO[70])][5] + 156 - getScreenY()) == 1:
                    this._DT2 = ""
                    for index in range(len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56])):
                        temp = save.OtherPlayers
                        if not (str(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56][index][0]) in save.OtherPlayers
                            or "Y" == this._DT2):
                            this._DT2 = "N"
                    if len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56]) == 0:
                        this._DT2 = "N"
                    if "N" != this._DT2 and this._GenINFO[80] == 0:
                        if save.CurrentMap == 39:
                            FirebaseStorage.startPartyDungeon(0)
                        elif save.CurrentMap == 70:
                            FirebaseStorage.startPartyDungeon(1)
                        elif save.CurrentMap == 118:
                            FirebaseStorage.startPartyDungeon(2)
                        this._GenINFO[80] = 1
                elif IsXYmouseWithinBounds(this._GenINFO[69][floor(this._GenINFO[70])][4] + 60 - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][4] + 200 - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][5] + 174 - getScreenY(), this._GenINFO[69][floor(this._GenINFO[70])][5] + 210 - getScreenY()) == 1
                    and this._GenINFO[3] != -1
                    and save.MenuType2 != 35
                    and this._GenINFO[3] == 0
                    and this._GenINFO[68] != 0
                    and (save.MenuType == 0 or save.MenuType == 6)
                    and save.MenuType2 == 0
                    and this._GenINFO[15] == -1:
                    this._DN2 = this._UIinventory10[41].get_x()
                        / Engine.SCALE - getScreenX()
                    this._DN3 = this._UIinventory10[41].get_y()
                        / Engine.SCALE - getScreenY()
                    this._DT2 = ""
                    s = len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56])
                    for index2 in range(s):
                        temp = save.OtherPlayers
                        if str(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56][index2][0]) in save.OtherPlayers:
                            this._DT = "R"
                        else:
                            this._DT = "S"
                            if "Y" != this._DT2:
                                this._DT2 = "N"
                    if "N" == this._DT2
                        and len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56]) > 1:
                        this._DL1 = FirebaseStorage.getPartyMembers()
                        i = 0
                        this._DN2 = 0
                        s = this._DL1
                        while i < len(s):
                            m = s[i]
                            i += 1
                            temp = save.OtherPlayers
                            if str(m[0]) not in save.OtherPlayers:
                                FirebaseStorage.kickParty(str(m[0]))
        elif IsXYmouseWithinBounds(this._GenINFO[69][floor(this._GenINFO[70])][0] - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][1] - getScreenX(), this._GenINFO[69][floor(this._GenINFO[70])][2] - getScreenY(), this._GenINFO[69][floor(this._GenINFO[70])][3] - getScreenY()) == 1:
            if this._UIinventoryOn10[41] == 1:
                removeImage(this._UIinventory10[41])
            attachImageToActor(
                this._UIinventory10[41],
                save.OriginPixelActor[2], floor(this._GenINFO[69][floor(this._GenINFO[70])][4]), floor(this._GenINFO[69][floor(this._GenINFO[70])][5]), 1
            )
            this._UIinventory10[41].set_alpha(0)
            fadeImageTo(this._UIinventory10[41], 1, 0.2, Easing.linear)
            moveImageBy(this._UIinventory10[41], 0, -15, 0.3, Easing.quadOut)
            this._UIinventoryOn10[41] = 1
            this._GenINFO[68] = 1
            runLater(400, this.actor):
                this._GenINFO[68] = 2
        if save.MenuType2 != 8
            and save.MenuType2 != 23
            and save.MenuType2 != 6
            and save.MenuType != 4:
            if IsXYmouseWithinBounds(136, 284, 41, 83) == 1:
                save.MenuType = 0
                save.MenuType2 = 0
                this._GenINFO[15] = if this._GenINFO[15] == -1 then 0 else -1
            elif IsXYmouseWithinBounds(136, 284, 0, 41) == 1:
                FirebaseStorage.makeRandom(round(save.TimeAway.GlobalTime / 720))
                if save.FamilyValuesMap.WorldSelected != round(100 * FirebaseStorage.getRandom() + 20):
                    if not isTransitioning():
                        FirebaseStorage.makeRandom(round(save.TimeAway.GlobalTime
                          / 720))
                        temp = save.FamilyValuesMap
                        temp.WorldSelected = round(100
                          * FirebaseStorage.getRandom()
                          + 20)
                        l = 0
                        d = 0
                        b = 0
                        if null == b:
                            b = 0
                        if null == d:
                            d = 0
                        if null == l:
                            l = 0
                        N = createFadeOut(0.25, l << 16 | d << 8 | b)
                        b = 0
                        d = 0
                        l = 0
                        if null == d:
                            d = 0
                        if null == l:
                            l = 0
                        reloadCurrentScene(
                            N,
                            createFadeIn(0.15, l << 16 | d << 8 | b)
                        )
                elif len(FirebaseStorage.getPartyMembers()) == 0:
                    if this._GenINFO[104] == 0:
                        y = keys(save.OtherPlayers)
                        G = len(y)
                        I = 0
                        while I < G:
                            m = y[I++]
                            if m != save.UserInfo[0]:
                                FirebaseStorage.requestPartyInvite(str(m))
                        this._GenINFO[104] = 1
                        setFilterForImage(
                            this._UIinventory10[9][0],
                            createBrightnessFilter(-50)
                        )
                        runLater(15000, this.actor):
                            clearFiltersForImage(this._UIinventory10[9][0])
                            this._GenINFO[104] = 0
                elif this._GenINFO[104] == 0:
                    y = keys(save.OtherPlayers)
                    G = len(y)
                    I = 0
                    while I < G:
                        m = y[I++]
                        if m != save.UserInfo[0]:
                            FirebaseStorage.partySendInvite(str(m))
                    this._GenINFO[104] = 1
                    setFilterForImage(
                        this._UIinventory10[9][0],
                        createBrightnessFilter(-50)
                    )
                    runLater(15000, this.actor):
                        clearFiltersForImage(this._UIinventory10[9][0])
                        this._GenINFO[104] = 0
            elif IsXYmouseWithinBounds(545, 960, 485, 540) == 1
                and this._GenINFO[15] != -1:
                save.MenuType = 0
                save.MenuType2 = 0
                this._GenINFO[15] = -1
        if this._GenINFO[15] != -1:
            if IsXYmouseWithinBounds(17, 356, 88, 126) == 1:
                this._GenINFO[15] = floor((getMouseX() - 17) / 169)
                if this._GenINFO[15] == 1:
                    this._GenINFO[17] = 0
            elif IsXYmouseWithinBounds(408, 915, 88, 126) == 1
                and this._GenINFO[15] == 0:
                this._GenINFO[17] = floor((getMouseX() - 408) / 169)
        if this._GenINFO[15] == 0 and this._GenINFO[17] == 0:
            if this._GenINFO[19] != -1:
                this._DN3 = round(this._GenINFO[19]
                  - 12 * floor(this._GenINFO[19] / 12))
                this._DN2 = this._DN3 - 4 * floor(this._DN3 / 6)
                this._DN2 = 91 + 78 * this._DN2
                if IsXYmouseWithinBounds(117 + this._DN2, 209 + this._DN2, 415, 452) == 1
                    and save.DungUpg[0][floor(this._GenINFO[19])] > -0.5
                    and save.DungUpg[0][floor(this._GenINFO[19])] < round(CustomMaps.DungItems[str(this._GenINFO[19])][7])
                    and save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("RngUpgCost", this._GenINFO[19]):
                    save.OptionsListAccount[72 = Dungeon credits] = round(save.OptionsListAccount[72 = Dungeon credits]
                      - DungeonCalc("RngUpgCost", this._GenINFO[19]))
                    save.DungUpg[0][floor(this._GenINFO[19])] += 1
            if IsXYmouseWithinBounds(15, 940, 144, 454) == 1:
                this._DN2 = round(
                    floor((getMouseX() - 15) / 78) + 12
                    * floor((getMouseY() - 144) / 78)
                )
                if this._GenINFO[19] == this._DN2:
                    this._GenINFO[19] = -1
                    this._TRIGGEREDtext = "b"
                    this._customEvent_DungeonStuffs2()
                elif this._GenINFO[19] != -1:
                    this._DN3 = round(this._GenINFO[19]
                      - 12 * floor(this._GenINFO[19] / 12))
                    this._DN2 = this._DN3 - 4 * floor(this._DN3 / 6)
                    this._DN2 = 91 + 78 * this._DN2
                    if IsXYmouseWithinBounds(this._DN2, 229 + this._DN2, 131, 465) != 1:
                        this._DN2 = round(
                            floor((getMouseX() - 15) / 78) + 12
                            * floor((getMouseY() - 144) / 78)
                        )
                        this._GenINFO[19] = this._DN2
                        this._TRIGGEREDtext = "bc"
                        this._customEvent_DungeonStuffs2()
                else:
                    this._GenINFO[19] = this._DN2
                    this._TRIGGEREDtext = "bc"
                    this._customEvent_DungeonStuffs2()
        if this._GenINFO[15] == 0 and this._GenINFO[17] == 1:
            if IsXYmouseWithinBounds(718, 960, 147, 409) == 1:
                this._DN2 = floor((getMouseY() - 147) / 33)
                this._GenINFO[21] = if this._GenINFO[21] == this._DN2 then -1 else this._DN2
            elif IsXYmouseWithinBounds(838, 937, 424, 457) == 1
                and this._GenINFO[21] != -1
                and save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("PassiveStatCost", this._GenINFO[21])
                and save.DungUpg[1][floor(this._GenINFO[21])] < 100:
                save.OptionsListAccount[72 = Dungeon credits] = round(save.OptionsListAccount[72 = Dungeon credits]
                  - DungeonCalc("PassiveStatCost", this._GenINFO[21]))
                save.DungUpg[1][floor(this._GenINFO[21])] += 1
                if this._UIinventoryOn10[22][floor(this._GenINFO[21])] == 1:
                    AdjustImgInst(
                        "width", this._UIinventory10[22][floor(this._GenINFO[21])], 100
                        * floor(save.DungUpg[1][floor(this._GenINFO[21])] / 100 * 175)
                    )
                this._DummyNumber = DungeonCalc("BonusCalcs", 0)
            this._GenINFO[87] = -1
            for index3 in range(28):
                this._DN2 = index3
                if DistanceEqn(getMouseX(), getMouseY(), CustomLists.RANDOlist[30][4 * index3] + 25, CustomLists.RANDOlist[30][4 * index3 + 1] + 25) < 30:
                    this._DN3 = CustomLists.RANDOlist[30][4 * index3 + 3]
                    if this._GenINFO[12] >= DungeonCalc("TraitLvReq", this._DN3):
                        if save.DungUpg[2][floor(this._DN3)] == index3:
                            save.DungUpg[2][floor(this._DN3)] = -1
                            this._GenINFO[87] = -1
                        else:
                            save.DungUpg[2][floor(this._DN3)] = index3
                            this._GenINFO[87] = index3
                        for index4 in range(10):
                            this._DN4 = min(max(this._DN2
                              + index4 - 5, 0), len(this._UIinventory10[23])
                              - 1)
                            if this._GenINFO[12] >= DungeonCalc("TraitLvReq", CustomLists.RANDOlist[30][floor(4 * this._DN4 + 3)]):
                                if this._UIinventoryOn10[23][floor(this._DN4)] == 1:
                                    removeImage(this._UIinventory10[23][floor(this._DN4)])
                                if this._DN4 in save.DungUpg[2]:
                                    this._UIinventory10[23][floor(this._DN4)] = addImgInst("DungTraitA"
                                      + round(this._DN4)
                                      + ".png")
                                else:
                                    this._UIinventory10[23][floor(this._DN4)] = addImgInst("DungTraitB"
                                      + round(this._DN4)
                                      + ".png")
                                attachImageToActor(
                                    this._UIinventory10[23][floor(this._DN4)], this.actor,
                                    floor(CustomLists.RANDOlist[30][floor(4
                                      * this._DN4)]),
                                    floor(CustomLists.RANDOlist[30][floor(4
                                      * this._DN4 + 1)]), 1
                                )
                                this._UIinventoryOn10[23][floor(this._DN4)] = 1
                    break
        elif this._GenINFO[15] == 0 and this._GenINFO[17] == 2:
            for r in range(3):
                if this._GenINFO[22][r] == 0
                    and IsXYmouseWithinBounds(470 * r + -231 * floor(r / 2) + 175, 470 * r + -231 * floor(r / 2) + 220, 259, 303) == 1:
                    if this._GenINFO[12] >= round(this._GenINFO[23][round(r + 3 * max(r - 1, 0))]):
                        this._GenINFO[22][r] = 1
                        this._TRIGGEREDtext = "ij"
                        this._customEvent_DungeonStuffs()
                    break
                if this._GenINFO[22][r] == 1:
                    if IsXYmouseWithinBounds(203 * r + 267 * floor(r / 2) + 175, 203 * r + 267 * floor(r / 2) + 220, 263, 301) == 1:
                        if save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("Enhance_DRcost", r):
                            save.OptionsListAccount[72 = Dungeon credits] = round(save.OptionsListAccount[72 = Dungeon credits]
                              - DungeonCalc("Enhance_DRcost", r))
                            save.DungUpg[4][r] += 1
                    elif r == 0 and IsXYmouseWithinBounds(172, 221, 206, 255) == 1:
                        if save.OptionsListAccount[72 = Dungeon credits] >= DungeonCalc("Enhance_DRcost", 3)
                            and save.DungUpg[4][3] < DungeonCalc("DungShop_WepMaxLV", 3):
                            save.OptionsListAccount[72 = Dungeon credits] = round(save.OptionsListAccount[72 = Dungeon credits]
                              - DungeonCalc("Enhance_DRcost", 3))
                            save.DungUpg[4][3] += 1
                            save.DungUpg[3][0] = round(save.DungUpg[3][0] + 1)
                            save.DungUpg[3][1] = round(save.DungUpg[3][1] + 1)
                            save.DungUpg[3][2] = round(save.DungUpg[3][2] + 1)
                            save.DungUpg[3][3] = round(save.DungUpg[3][3] + 1)
                            this._TRIGGEREDtext = "ij"
                            this._customEvent_DungeonStuffs()
                    elif IsXYmouseWithinBounds(470 * r + -231 * floor(r / 2) + 175, 470 * r + -231 * floor(r / 2) + 220, 133, 177) == 1:
                        this._GenINFO[22][r] = 0
                        this._TRIGGEREDtext = "ij"
                        this._customEvent_DungeonStuffs()
                        break
            if this._GenINFO[22][1] == 1 or this._GenINFO[22][2] == 1:
                for index5 in range(6):
                    if DistanceEqn(round(261 + 10 * floor(index5 / 4) + 115 * index5), 235, getMouseX(), getMouseY()) < 37
                        and (this._GenINFO[22][1] == 1 and index5 < 4 or this._GenINFO[22][2] == 1 and index5 >= 4)
                        and save.DungUpg[3][index5 + 4] != -1:
                        this._DN2 = index5
                        this._DummyList2 = CustomLists.DungEquipClassReq[floor(save.DungUpg[3][floor(this._DN2
                          + 4)] + 4 * this._DN2)]
                        temp = cache.DNSM.FamBonusQTYs
                        if cache.DNSM.FamBonusQTYs[(2 * this._DummyList2[0] + "list")] is set:
                            f = cache.DNSM.FamBonusQTYs
                            this._DN3 = f[(2 * this._DummyList2[0] + "list")][1]
                        else:
                            this._DN3 = 0
                        if this._DN3 >= this._DummyList2[1]
                            and save.DungUpg[3][index5 + 4] < 4:
                            save.DungUpg[3][index5
                              + 4] = round(save.DungUpg[3][index5 + 4] + 1)
                            this._TRIGGEREDtext = "ij"
                            this._customEvent_DungeonStuffs()
        elif this._GenINFO[15] == 1 and this._GenINFO[17] == 0:
            if IsXYmouseWithinBounds(718, 960, 147, 409) == 1:
                this._DN2 = floor((getMouseY() - 147) / 33)
                this._GenINFO[21] = if this._GenINFO[21] == this._DN2 then -1 else this._DN2
            elif IsXYmouseWithinBounds(749, 924, 80, 130) != 1:
                if IsXYmouseWithinBounds(838, 937, 424, 457) == 1:
                    if this._GenINFO[21] >= 0
                        and save.DungUpg[5][floor(this._GenINFO[21])] < 50
                        and save.OptionsListAccount[73] >= DungeonCalc("PassiveStatCost2", this._GenINFO[21]):
                        save.OptionsListAccount[73] = round(save.OptionsListAccount[73]
                          - DungeonCalc("PassiveStatCost2", this._GenINFO[21]))
                        save.DungUpg[5][floor(this._GenINFO[21])] += 1
                        if this._UIinventoryOn10[47][floor(this._GenINFO[21])] == 1:
                            AdjustImgInst(
                                "width", this._UIinventory10[47][floor(this._GenINFO[21])], 100
                                * floor(save.DungUpg[5][floor(this._GenINFO[21])]
                                  / 50 * 175)
                            )
                        M = cache.DNSM
                        if cache.DNSM.FlurboStats is set:
                            deleteM.FlurboStats
                        this._DummyNumber = DungeonCalc("BonusCalcs", 0)
                elif IsXYmouseWithinBounds(38, 343, 165, 232) == 1
                    or IsXYmouseWithinBounds(373, 703, 165, 233) == 1
                    or IsXYmouseWithinBounds(157, 567, 265, 397) == 1:
                    if IsXYmouseWithinBounds(38, 343, 165, 232) == 1:
                        this._DN2 = min(3, floor((getMouseX() - 38) / 80))
                    elif IsXYmouseWithinBounds(373, 703, 165, 233) == 1:
                        this._DN2 = min(8, 4 + floor((getMouseX() - 373) / 66))
                    elif IsXYmouseWithinBounds(157, 567, 265, 397) == 1:
                        this._DN2 = min(
                            18, 9
                            + floor((getMouseX() - 157) / 84)
                            + 5 * floor((getMouseY() - 265) / 70)
                        )
                    this._GenINFO[84] = if round(this._DN2) == this._GenINFO[84] then -1 else round(this._DN2)
                    this._TRIGGEREDtext = "z"
                    this._customEvent_DungeonStuffsTWO()
                elif IsXYmouseWithinBounds(617, 711, 419, 458) == 1
                    and this._GenINFO[84] >= 0:
                    this._DummyNumber = 0
                    if CustomLists.DungFlurboShop[floor(this._GenINFO[84])][2] == 1:
                        if this._GenINFO[84] < 4:
                            this._DummyNumber = 1
                        elif this._GenINFO[84] < 9:
                            if save.SkillLevelsMAX[floor(CustomLists.RANDOlist[44][floor(max(0, this._GenINFO[84] - 5))])] >= round(60 + 10 * (this._GenINFO[84] - 4)):
                                this._DummyNumber = 1
                        elif this._GenINFO[84] == 9
                            or this._GenINFO[84] == 14
                            or save.DungUpg[6][floor(this._GenINFO[84] - 10)] >= 1:
                            this._DummyNumber = 1
                    else:
                        this._DummyNumber = 1
                    this._DN2 = CustomLists.DungFlurboShop[floor(this._GenINFO[84])][1]
                    save.DummyText2 = "nah"
                    if this._DummyNumber == 1
                        and save.OptionsListAccount[73] >= this._DN2:
                        if "Blank" in save.InventoryOrder:
                            save.OptionsListAccount[73] = round(save.OptionsListAccount[73]
                              - this._DN2)
                            if this._GenINFO[84] < 4:
                                this._GenINFO[85] = if this._GenINFO[84] == 0
                                    then keychainn(0, "FlurboShop") else if this._GenINFO[84] == 1
                                    then keychainn(1, "FlurboShop") else if this._GenINFO[84] == 2
                                    then keychainn(2, "FlurboShop")
                                    else keychainn(0, "FlurboShop")
                                this._DT = str(GiveItem(str(this._GenINFO[85][0]), 1))
                            elif this._GenINFO[84] < 9:
                                if randomInt(1, 1000) == 1:
                                    this._DT = str(GiveItem("TalentBook1", round("3"
                                      + CustomLists.RANDOlist[44][floor(this._GenINFO[84] - 4)]
                                      + "101")))
                                else:
                                    this._DT = str(GiveItem("TalentBook1", round("3"
                                      + CustomLists.RANDOlist[44][floor(this._GenINFO[84] - 4)]
                                      + 4 * randomInt(1, 25))))
                            else:
                                this._DT = str(GiveItem(str(CustomLists.DungFlurboShop[floor(this._GenINFO[84])][0]), 1))
                                save.DungUpg[6][floor(this._GenINFO[84] - 9)] = 1
                                this._TRIGGEREDtext = "kl"
                                this._customEvent_DungeonStuffsTWO()
                            save.DummyPixelType = 10
                            save.DummyNumber = -113
                            createRecycledActor(
                                getActorType(38), 661 + randomInt(-25, 25), 419, 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = -113
                            createRecycledActor(
                                getActorType(38), 661 + randomInt(-25, 25), 419, 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = -113
                            createRecycledActor(
                                getActorType(38), 661 + randomInt(-25, 25), 419, 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = -113
                            createRecycledActor(
                                getActorType(38), 661 + randomInt(-25, 25), 419, 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = -113
                            createRecycledActor(
                                getActorType(38), 661 + randomInt(-25, 25), 419, 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = -113
                            createRecycledActor(
                                getActorType(38), 661 + randomInt(-25, 25), 419, 0
                            )
                        else:
                            save.PopupType = 142
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY() - 15, 0
                            )
    if this._GenINFO[3] > 0:
        runLater(10, this.actor):
            this._GenINFO[33] = 0
        if this._GenINFO[24] > -0.5:
            save.BlockMovement = 1
            this._GenINFO[26] = 0
            if IsXYmouseWithinBounds(this._GenINFO[27][0] + 629, this._GenINFO[27][0] + 686, this._GenINFO[27][1] - 10, this._GenINFO[27][1] + 47) == 1:
                this._GenINFO[24] = -1
            elif IsXYmouseWithinBounds(this._GenINFO[27][0] + 30, this._GenINFO[27][0] + 485, this._GenINFO[27][1] - -32, this._GenINFO[27][1] + 236) == 1:
                this._DN2 = floor((getMouseX() - (this._GenINFO[27][0] + 30)) / 162) + 3
                    * floor((getMouseY() - (this._GenINFO[27][1] + 32)) / 147)
                if save.NONdummies[12] >= DungeonCalc("NpcShopCost", this._DN2)
                    and not (this._DN2 == 1 and save.DungUpg[3][4] == -1 or this._DN2 == 2 and save.DungUpg[3][8] == -1):
                    save.NONdummies[12] -= DungeonCalc("NpcShopCost", this._DN2)
                    save.NONdummies[floor(14
                      + this._DN2)] = round(save.NONdummies[floor(14 + this._DN2)]
                      + 1)
                    if this._DN2 == 0:
                        this._TRIGGEREDtext = "fg0"
                        this._customEvent_DungeonStuffs2()
                    elif this._DN2 == 1:
                        this._TRIGGEREDtext = "fg1"
                        this._customEvent_DungeonStuffs2()
                    elif this._DN2 == 2:
                        this._TRIGGEREDtext = "fg2"
                        this._customEvent_DungeonStuffs2()
                    else:
                        N = "DungEnhancer" + round(this._DN2 - 3)
                        temp = save.OtherPlayers
                        S = temp[UserInfo_entry].ActorEvents_20._PlayerNode
                        temp = save.OtherPlayers
                        v = temp[UserInfo_entry].getXCenter()
                          - 16 + randomInt(-140, 140)
                        temp = save.OtherPlayers
                        DropSomething(N, 1, 0, 0, 0, S, 0, v, temp[UserInfo_entry].ActorEvents_20._PlayerNode)
                    this._TRIGGEREDtext = "g"
                    this._customEvent_DungeonStuffs3()
            elif IsXYmouseWithinBounds(this._GenINFO[27][0] + 513, this._GenINFO[27][0] + 643, this._GenINFO[27][1] - -106, this._GenINFO[27][1] + 236) == 1:
                this._DN2 = 6
                if save.NONdummies[12] >= DungeonCalc("NpcShopCost", this._DN2):
                    save.NONdummies[12] -= DungeonCalc("NpcShopCost", this._DN2)
                    save.NONdummies[floor(14
                      + this._DN2)] = round(save.NONdummies[floor(14 + this._DN2)]
                      + 1)
                    this._GenINFO[45] = "NPCshop"
                    temp = save.OtherPlayers
                    N = temp[UserInfo_entry].ActorEvents_20._PlayerNode
                    temp = save.OtherPlayers
                    S = temp[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                    temp = save.OtherPlayers
                    DropSomething("DungRNG0", 1, 0, 0, 0, N, 0, S, temp[UserInfo_entry].ActorEvents_20._PlayerNode)
                    if DungeonCalc("TraitBonus", 25) == 1 and randomFloat() < 0.4:
                        this._GenINFO[45] = "NPCshop"
                        temp = save.OtherPlayers
                        N = temp[UserInfo_entry].ActorEvents_20._PlayerNode
                        temp = save.OtherPlayers
                        S = temp[UserInfo_entry].getXCenter()
                          - 16 + randomInt(-140, 140)
                        temp = save.OtherPlayers
                        DropSomething("DungRNG0", 1, 0, 0, 0, N, 0, S, temp[UserInfo_entry].ActorEvents_20._PlayerNode)
                    this._TRIGGEREDtext = "g"
                    this._customEvent_DungeonStuffs3()
            elif IsXYmouseWithinBounds(this._GenINFO[27][0] + 254, this._GenINFO[27][0] + 409, this._GenINFO[27][1] - -240, this._GenINFO[27][1] + 275) == 1:
                i = 0
                s = getActorsOfType(getActorType(44))
                while i < len(s):
                    L = s[i]
                    i += 1
                    if null != L
                        and not L.dead
                        and not L.recycled
                        and L.ActorEvents_44._DungItemStatus == 1
                        and L.ActorEvents_44._CollectedStatus == 0
                        and "DungRNG" not in str(L.ActorEvents_44._DropType):
                        temp = save.ItemDefinitionsGET
                        if "aWeapon" == temp[L.ActorEvents_44._DropType].typeGen:
                            save.NONdummies[12] += DungeonCalc("Sellprice_Weapon", L.ActorEvents_44._DropType.charAt(len(L.ActorEvents_44._DropType)
                              - 1) + 5 * max(0, save.Number2Letter.indexOf(L.ActorEvents_44._DropType.charAt(len(L.ActorEvents_44._DropType) - 2))
                              - 27))
                        elif "DungEnhancer" in str(L.ActorEvents_44._DropType):
                            save.NONdummies[12] += DungeonCalc("Sellprice_Enhancer", 1)
                            if randomFloat() < cache.DNSM.DungeonStats.enhanceSellRNG / 100:
                                this._GenINFO[45] = "EnhancerSoldRNG"
                                f = save.OtherPlayers
                                N = f[UserInfo_entry].ActorEvents_20._PlayerNode
                                S = OtherPlayers_entry.getXCenter()
                                  - 16 + randomInt(-140, 140)
                                DropSomething("DungRNG0", 1, 0, 0, 0, N, 0, S, OtherPlayers_entry.ActorEvents_20._PlayerNode)
                        else:
                            save.NONdummies[12] += DungeonCalc("Sellprice_Equipment", L.ActorEvents_44._DropType.charAt(len(L.ActorEvents_44._DropType)
                              - 1))
                        L.ActorEvents_44._CollectedStatus = 1
                this._GenINFO[106] = 0
        if this._GenINFO[10] == 1:
            for index6 in range(floor(this._GenINFO[9])):
                this._DN2 = CustomLists.RANDOlist[27][floor(this._GenINFO[9] + 3)]
                    * index6 + CustomLists.RANDOlist[27][round(this._GenINFO[9] - 1)]
                if IsXYmouseWithinBounds(this._DN2 + 71, this._DN2 + 162, 355, 396) == 1:
                    this._DT = str(this._GenINFO[11][index6])
                    if CustomMaps.DungItems[this._DT][3] == 0
                        and randomFloat() < min(60, cache.DNSM.DungeonStats.greyGenesisU) / 100:
                        this._GenINFO[45] = "RandomGrey"
                        temp = save.OtherPlayers
                        N = temp[UserInfo_entry].ActorEvents_20._PlayerNode
                        f = save.OtherPlayers
                        S = f[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                        DropSomething("DungRNG0", 1, 0, 0, 0, N, 0, S, OtherPlayers_entry.ActorEvents_20._PlayerNode)
                    if "Recycler" == DungItems_entry:
                        this._GenINFO[45] = "NPCshop"
                        v = OtherPlayers_entry.ActorEvents_20._PlayerNode
                        DropSomething(
                            "DungRNG0", 1, 0, 0, 0, v, 0,
                            (P[C].getXCenter() - 16
                              + randomInt(-140, 140)), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                        if randomFloat() < (CustomMaps.DungItems[this._DT][6] + CustomMaps.DungItems[this._DT][2] * save.DungUpg[0][floor(this._DT)]) / 100:
                            this._GenINFO[45] = "NPCshop"
                            DropSomething(
                                "DungRNG0", 1, 0, 0, 0, z[Z].ActorEvents_20._PlayerNode, 0,
                                (X[H].getXCenter() - 16
                                  + randomInt(-140, 140)), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                    elif "Transmogrifier_Box" == DungItems_entry:
                        y = keys(save.DungItems)
                        G = len(y)
                        I = 0
                        while I < G:
                            m = y[I++]
                            if save.DungItems[str(m)] == 1
                                and CustomMaps.DungItems[str(m)][3] == 0:
                                this._GenINFO[45] = "RandomGrey"
                                DropSomething(
                                    "DungRNG0", 1, 0, randomInt(0, 4), 5, $[ee].ActorEvents_20._PlayerNode, 0,
                                    (ie[ne].getXCenter()
                                      - 16 + randomInt(-140, 140)), OtherPlayers_entry.ActorEvents_20._PlayerNode
                                )
                                M = save.DungItems
                                if str(m) in save.DungItems:
                                    deleteM[str(m)]
                    elif "Prepaid_Debit_Card" == DungItems_entry:
                        save.NONdummies[12] *= max(1, CustomMaps.DungItems[this._DT][6]
                          + CustomMaps.DungItems[this._DT][2]
                          * save.DungUpg[0][floor(this._DT)])
                        runLater(200, this.actor) given t:
                            t = 0
                            while t < 3:
                                t += 1
                                for index7 in range(3):
                                    this._DN2 = index7
                                    if not (this._DN2 == 1
                                        and save.DungUpg[3][4] == -1
                                        or this._DN2 == 2
                                        and save.DungUpg[3][8] == -1):
                                        if this._DN2 == 0:
                                            this._TRIGGEREDtext = "fg0"
                                            this._customEvent_DungeonStuffs2()
                                        elif this._DN2 == 1:
                                            this._TRIGGEREDtext = "fg1"
                                            this._customEvent_DungeonStuffs2()
                                        elif this._DN2 == 2:
                                            this._TRIGGEREDtext = "fg2"
                                            this._customEvent_DungeonStuffs2()
                    elif "Coin_Flip" == DungItems_entry:
                        if randomInt(1, 2) == 1
                            and save.DungItems[45] < 1
                            and save.DungItems[45] < 1
                            and save.DungItems[45] < 1:
                            this._GenINFO[45] = "AllOrange"
                            DropSomething(
                                "DungRNG0", 1, 0, 0, 0, oe[me].ActorEvents_20._PlayerNode, 0,
                                (he[ge].getXCenter()
                                  - 16 + randomInt(-140, 140)), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                        else:
                            for index8 in range(3):
                                this._GenINFO[45] = "RandomGrey"
                                DropSomething(
                                    "DungRNG0", 1, 0, 0, 0, pe[Ne].ActorEvents_20._PlayerNode, 0,
                                    (ye[Ae].getXCenter()
                                      - 16 + randomInt(-140, 140)), OtherPlayers_entry.ActorEvents_20._PlayerNode
                                )
                    elif "3_of_a_Kind" == DungItems_entry:
                        Me = 0
                        while Me < len(De):
                            Se = keys(fe)[Me++]
                            if save.DungItems[str(Se)] >= 3:
                                save.DungItems[str(Se)] += 1
                                if randomFloat() < (CustomMaps.DungItems[this._DT][6] + CustomMaps.DungItems[this._DT][2] * save.DungUpg[0][floor(this._DT)]) / 100:
                                    save.DungItems[str(Se)] += 1
                    elif "Super_Soda" == DungItems_entry:
                        save.DungItems[11] += 1
                    elif "Can_of_Varnish" == DungItems_entry:
                        save.DungItems[1] += 1
                    elif "Armadillo" == DungItems_entry:
                        save.DungItems[0] += 2
                    elif "Thorny_Rose" == DungItems_entry:
                        save.PlayerHP -= 6
                    elif "Big_Ol_Belly" == DungItems_entry:
                        for index9 in range(2):
                            if randomInt(1, 3) == 3:
                                this._DT2 = "FoodHealth" + randomInt(1, 3) + "d"
                            else:
                                this._DT2 = "FoodHealth" + randomInt(1, 2) + "d"
                            DropSomething(
                                this._DT2, 1, 0, 3 * index9, 4, Ze[Ye].ActorEvents_20._PlayerNode, 0,
                                (He[Qe].getXCenter()
                                  - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                    elif "Single_Cut" == DungItems_entry:
                        save.TakeDmgTimer = -1
                        this._DT2 = str(DealDmgToPlayer(10, "n", "n"))
                        if GetBuffBonuses(615, 1) != 1
                            and save.PlayerHP > 1
                            and randomFloat() < 0.9:
                            this._GenINFO[45] = "SingleCut"
                            DropSomething(
                                "DungRNG0", 1, 0, 0, 0, je[$e].ActorEvents_20._PlayerNode, 0,
                                (tt[it].getXCenter()
                                  - 16 + randomInt(-140, 140)), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                    save.BlockMovement = 1
                    save.DungItems[this._DT] += 1
                    this._GenINFO[10] = 0
                    this._DummyNumber = DungeonCalc("BonusCalcs", 1)
                    if null != this._GenINFO[44]:
                        this._GenINFO[44].ActorEvents_44._CollectedStatus = 1
                    this._GenINFO[44] = null
                    break
                if IsXYmouseWithinBounds(this._DN2 + 180, this._DN2 + 230, 70, 140) == 1
                    and round(1 + index6) == this._GenINFO[9]:
                    save.BlockMovement = 1
                    this._GenINFO[10] = 0
                    this._GenINFO[44] = null
```

**Uses:** `AdjustImgInst`, `DealDmgToPlayer`, `DistanceEqn`, `DropSomething`, `DungeonCalc`, `GetBuffBonuses`, `GiveItem`, `IsXYmouseWithinBounds`, `_customEvent_DungeonStuffs`, `_customEvent_DungeonStuffs2`, `_customEvent_DungeonStuffs3`, `_customEvent_DungeonStuffsTWO`, `addImgInst`, `charAt`, `getXCenter`, `get_x`, `get_y`, `indexOf`, `keychainn`, `set_alpha`  
**Reads:** `BlockMovement`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyNumber`, `DummyPixelType`, `DummyText2`, `DungItems`, `DungUpg`, `FamilyValuesMap`, `InventoryOrder`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `NONdummies`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlayerHP`, `PopupType`, `SkillLevelsMAX`, `TakeDmgTimer`, `TimeAway`, `UserInfo`  

### _event_PARTYACTIONS

**Inputs:** `e`

**Tables:** `RANDOlist[36]`, `RANDOlist[38]`

```python
if this.wrapper.enabled:
    if this._GenINFO[3] > -1:
        this._DummyList = FirebaseStorage.getPartyEvents()
        if this._GenINFO[78] == 0:
            e = 0
            i = this._DummyList
            while e < len(i):
                s = i[e]
                e += 1
                if "1" == s[0]:
                    r = 0
                    while r < len(save.MapMonstersList):
                        o = r++
                        if Hitscanning(o, s[2], s[3], 10) == 1:
                            save.dummyDamageDealt = min(999999, s[1])
                            save.DummyList = []
                            save.DummyList.push("PartyMemberDmg")
                            save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[o], save.DummyList))
                            r = []
                            s = Engine.engine
                            save.DummyList = r
                            break
                        if round(o + 1) == len(save.MapMonstersList) and s[4] == 0:
                            m = 0
                            g = len(save.MapMonstersList)
                            while m < g:
                                o = m++
                                if "StatusMultiCombat" in save.MapMonstersList[o].ActorEvents_1._StatusList
                                    and "rockS" != save.MapMonstersList[o].ActorEvents_1._MonsterType:
                                    save.dummyDamageDealt = min(999999, s[1])
                                    save.DummyList = []
                                    save.DummyList.push("PartyMemberDmg")
                                    m = Engine.engine
                                    save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[o], save.DummyList))
                                    g = []
                                    o = Engine.engine
                                    save.DummyList = g
                                    break
                elif "2" == s[0]:
                    if str(s[1]) in CustomLists.RANDOlist[38]:
                        save.DummyText2 = "OtherPlayerCastedThisBulletLOL71"
                        save.WeaponType = s[1]
                        r = Engine.engine
                        save.DummyNumber5 = s[4]
                        createRecycledActor(
                            getActorType(7), s[2], s[3], 0
                        )
                elif "3" == s[0]:
                    if "Dungeon1" == s[1]:
                        if str(s[2]) in CustomLists.RANDOlist[36]:
                            temp = this._GenINFO[102]
                            r = str(s[2])
                            temp[r] = this._GenINFO[102][str(s[2])] + 1
                            if "MobSpawn8" == "MobSpawn" + s[2]:
                                this._DungINFO[8] = round(this._DungINFO[8] + -1)
                                this._DungINFO[31] = round(this._DungINFO[31] + -1)
                                this._GenINFO[48] = 1
                            elif this._GenINFO[102][str(s[2])] < this._GenINFO[103][str(s[2])]:
                                save.PixelHelperActor[9].ActorEvents_498._TRIGGEREDtext = "MobSpawn"
                                  + str(s[2])
                                save.PixelHelperActor[9].shout("_customEvent_DungeonStuffs4")
                    elif "Dungeon1fg" == s[1]:
                        temp = this._GenINFO[102]
                        temp.Tree = this._GenINFO[102].Tree + 1
                        if this._GenINFO[102].Tree < this._GenINFO[103].Tree:
                            DungAction("ChopTree", 1, 9999)
                    elif "D2log" == s[1]:
                        save.WeaponType = 32
                        createRecycledActor(
                            getActorType(7), s[2] + 37, s[3] - 25, 1
                        )
                        getLastCreatedActor().growTo(
                            2, 2, 0, Easing.linear
                        )
                    elif "D2rok" == s[1]:
                        CreateMonster("rocky", s[2], s[3])
                        AddStatusToMonster(
                            "StatusMultiCombat",
                            getLastCreatedActor(), 10000
                        )
                    elif "D2fish" == s[1]:
                        save.PopupType = 6
                        r = Engine.engine
                        save.DummyNumber4 = s[2]
                        if save.DummyNumber4 == 1 or save.DummyNumber4 == 2:
                            save.DummyText2 = "Fish2"
                        else:
                            save.DummyText2 = "FishM"
                        createRecycledActor(
                            getActorType(40), s[3], s[4], 0
                        )
                    elif s[2] == 1:
                        this._GenINFO[75].push(str(s[1]))
                    elif s[2] == 2:
                        r = this._GenINFO[76]
                        temp = str(s[1])
                        r[temp] = s[3]
                        if s[3] == 2:
                            save.NONdummies[26] += 38
                              / max(1, len(this._GenINFO[77]) / 1.2)
                        elif s[3] == 1:
                            save.NONdummies[26] += 30
                              / max(1, len(this._GenINFO[77]) / 1.2)
                elif "4" == s[0]:
                    save.NONdummies[36] = str(s[1])
                    this._GenINFO[88] = str(s[4])
                    this._TRIGGEREDtext = str(s[2])
                    this._customEvent_DungeonStuffsZ()
    elif this._GenINFO[107] == 1 or this._GenINFO[110] == 1:
        this._DummyList = FirebaseStorage.getPartyEvents()
        if this._GenINFO[78] == 0:
            e = 0
            i = this._DummyList
            while e < len(i):
                s = i[e]
                e += 1
                if s[0] == 3:
                    if len(str(s[1])) > 3 and len(str(s[1])) < 30:
                        this._DT = str(s[1]).substring(3, len(str(s[1])))
                        temp = save.OtherPlayers
                        if this._DT in save.OtherPlayers:
                            temp = save.PixelHelperActor[8].ActorEvents_481._GenINFO[123]
                            r = this._DT
                            temp[r] = 1 + save.PixelHelperActor[8].ActorEvents_481._GenINFO[123][this._DT]
                elif "1" == s[0]:
                    r = 0
                    while r < len(save.MapMonstersList):
                        o = r++
                        if Hitscanning(o, s[2], s[3], 10) == 1:
                            save.dummyDamageDealt = min(999999999, s[1])
                            save.DummyList = []
                            save.DummyList.push("PartyMemberDmg")
                            save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[o], save.DummyList))
                            g = []
                            s = Engine.engine
                            save.DummyList = g
                            break
                        if round(o + 1) == len(save.MapMonstersList) and s[4] == 0:
                            m = 0
                            while m < len(save.MapMonstersList):
                                o = m++
                                if "StatusMultiCombat" in save.MapMonstersList[o].ActorEvents_1._StatusList
                                    and "rockS" != save.MapMonstersList[o].ActorEvents_1._MonsterType:
                                    save.dummyDamageDealt = min(999999999, s[1])
                                    save.DummyList = []
                                    save.DummyList.push("PartyMemberDmg")
                                    save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[o], save.DummyList))
                                    m = []
                                    o = Engine.engine
                                    save.DummyList = m
                                    break
```

**Uses:** `AddStatusToMonster`, `CreateDmgPixel`, `CreateMonster`, `DungAction`, `Hitscanning`, `_customEvent_DungeonStuffsZ`, `growTo`, `push`, `shout`, `substring`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber4`, `DummyNumber5`, `DummyText2`, `MapMonstersList`, `NONdummies`, `OtherPlayers`, `PixelHelperActor`, `PopupType`, `WeaponType`, `dummyDamageDealt`  

### init

**Tables:** `RANDOlist[29]`, `RANDOlist[29][*]`, `RANDOlist[32]`, `RANDOlist[32][*]`, `RANDOlist[37][*]`, `RANDOlist[44][0]`, `RANDOlist[44][1]`, `RANDOlist[44][2]`, `RANDOlist[44][3]`, `RANDOlist[44][4]`

```python
UserInfo_entry = str(save.UserInfo[0])
this.actor.anchorToScreen()
save.PixelHelperActor[9] = this.actor
createRecycledActor(
    getActorType(510), 0, 0, 0
)
this._CashDisp = save.NONdummies[12]
this._DungINFO = []
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
this._DungINFO.push(0)
if Dungon() == 1:
    this._DungINFO[2] = 15
    this._DungINFO[3] = 5
    this._DungINFO[4] = 1
    this._DungINFO[16] = 1
    this._DungINFO[17] = 2
    this._DungINFO[18] = 3
    this._DungINFO[26] = 3
    this._DungINFO[27] = 3
this._DungINFO[0] = 0
this._GenINFO = []
this._GenINFO.push(save.TimeAway.GlobalTime)
this._GenINFO.push(FirebaseStorage.getServerVarLoad("Dungeon1_time"))
this._GenINFO.push(0)
this._GenINFO.push(Dungon())
if this._GenINFO[3] > 0.5:
    if not (save.NONdummies[35] != 0
        or this._GenINFO[3] == 2
        and save.NONdummies[24] == 0):
        runLater(1000, this.actor) given t:
            this._GenINFO[45] = "noneeeLOL"
            if DungeonCalc("TraitBonus", 3) == 1:
                this._GenINFO[45] = "RandomGrey"
                i = randomInt(0, 3)
                s = save.OtherPlayers
                temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                s = save.OtherPlayers
                DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
                this._GenINFO[45] = "RandomGrey"
                i = randomInt(0, 3)
                s = save.OtherPlayers
                temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                s = save.OtherPlayers
                DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif DungeonCalc("TraitBonus", 4) == 1:
                this._GenINFO[45] = "RandomGreen"
                i = randomInt(0, 3)
                s = save.OtherPlayers
                temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                s = save.OtherPlayers
                DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif DungeonCalc("TraitBonus", 5) == 1 and randomFloat() < 0.5:
                this._GenINFO[45] = "RandomBlue"
                i = randomInt(0, 3)
                s = save.OtherPlayers
                temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                s = save.OtherPlayers
                DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
            if DungeonCalc("TraitBonus", 24) == 1:
                t = 0
                while t < 5:
                    t += 1
                    this._GenINFO[45] = "RandomBlue"
                    i = randomInt(0, 3)
                    s = save.OtherPlayers
                    temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    o = o[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                    s = save.OtherPlayers
                    DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
            if DungeonCalc("TraitBonus", 26) == 1:
                this._GenINFO[45] = "Purple4"
                i = randomInt(0, 3)
                s = save.OtherPlayers
                temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                s = save.OtherPlayers
                DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
            if DungeonCalc("TraitBonus", 22) == 1:
                this._GenINFO[45] = "Purple4"
                i = randomInt(0, 3)
                s = save.OtherPlayers
                temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                s = save.OtherPlayers
                DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif DungeonCalc("TraitBonus", 23) == 1:
                for i in range(6):
                    this._GenINFO[45] = if i < 2 then "RandomGrey" else if i < 4 then "RandomGreen" else "RandomBlue"
                    i = randomInt(0, 3)
                    s = save.OtherPlayers
                    temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    o = o[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                    s = save.OtherPlayers
                    DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
            i = 20 * RunCodeOfTypeXforThingY("CardLv", "frogGG")
            temp = 15 * RunCodeOfTypeXforThingY("CardLv", "frogGR")
            this._DN3 = i + temp
            if randomFloat() < this._DN3 / 100:
                this._GenINFO[45] = "RandomGrey"
                i = randomInt(0, 3)
                s = save.OtherPlayers
                temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                s = save.OtherPlayers
                o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                s = save.OtherPlayers
                DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
                if randomFloat() < (this._DN3 - 100) / 100:
                    this._GenINFO[45] = "RandomGrey"
                    i = randomInt(0, 3)
                    s = save.OtherPlayers
                    temp = s[UserInfo_entry].ActorEvents_20._PlayerNode
                    s = save.OtherPlayers
                    o = s[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                    s = save.OtherPlayers
                    DropSomething("DungRNG0", 1, 0, i, 4, temp, 0, o, s[UserInfo_entry].ActorEvents_20._PlayerNode)
        save.NONdummies[35] = 1
        if save.DungUpg[4][3] > 0:
            runLater(1000, this.actor) given t:
                save.NONdummies[34][0] = round(ceil(save.DungUpg[4][3] / 2) - 1)
                save.NONdummies[34][1] = round(ceil(save.DungUpg[4][3] / 2) - 1)
                save.NONdummies[34][2] = round(ceil(save.DungUpg[4][3] / 2) - 1)
                save.NONdummies[34][3] = round(ceil(save.DungUpg[4][3] / 2) - 1)
                if save.CharacterClass < 6:
                    this._DN2 = 0
                elif save.CharacterClass < 18:
                    this._DN2 = 1
                elif save.CharacterClass < 30:
                    this._DN2 = 2
                else:
                    this._DN2 = 3
                this._DN3 = round((ceil(save.DungUpg[4][3] / 2) - 1))
                t = str(CustomLists.RANDOlist[37][floor(this._DN2)])
                this._DT = t + (save.Number2Letter[27
                  + floor(this._DN3 / 5)] + str(round(this._DN3
                  - 5 * floor(this._DN3 / 5)
                  + 1)))
                save.DummyMap = new StringMap()
                s = this._DT
                t = randomInt(0, 2)
                r = save.OtherPlayers
                i = r[UserInfo_entry].ActorEvents_20._PlayerNode
                r = save.OtherPlayers
                o = r[UserInfo_entry].getXCenter() - 16 + randomInt(-50, 50)
                r = save.OtherPlayers
                DropSomething(s, 1, 0, t, 3, i, 0, o, r[UserInfo_entry].ActorEvents_20._PlayerNode)
else:
    save.DungItems = new StringMap()
    save.NONdummies[35] = 0
if this._GenINFO[3] == 0:
    this._DummyNumber = DungeonCalc("BonusCalcs", -1)
    save.DummyNumberSafe = DungeonCalc("BonusCalcs", 0)
    save.NONdummies[23] = ""
    save.NONdummies[24] = -1
    save.NONdummies[14] = 0
    save.NONdummies[15] = 0
    save.NONdummies[16] = 0
    save.NONdummies[17] = 0
    save.NONdummies[18] = 0
    save.NONdummies[19] = 0
    save.NONdummies[20] = 0
    save.NONdummies[12] = 0
if this._GenINFO[3] >= 1:
    if this._GenINFO[3] != 2:
        save.NONdummies[12] = 0
    save.NONdummies[21] = 0
    for i in range(5):
        if save.DungUpg[0][40 + i] != -1:
            save.NONdummies[21] = 1
            break
    for i in range(3):
        if save.DungUpg[0][45 + i] != -1:
            if save.NONdummies[21] == 0:
                save.NONdummies[21] = 2
            else:
                save.NONdummies[21] = 3
            break
this._GenINFO.push(1)
this._GenINFO.push(1)
this._GenINFO.push([])
this._GenINFO.push(7)
this._GenINFO.push(7)
this._GenINFO.push(2)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DN2 = 1
r = len(CustomLists.RANDOlist[29])
for i in range(r):
    if save.OptionsListAccount[71] < CustomLists.RANDOlist[29][i]:
        this._DN2 = i
        break
this._GenINFO.push(this._DN2)
save.NONdummies[33] = this._DN2
this._GenINFO.push(save.OptionsListAccount[71])
this._GenINFO.push(this._DN2)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(6)
this._DummyList.push(8)
this._DummyList.push(12)
this._DummyList.push(15)
this._DummyList.push(10)
this._DummyList.push(20)
this._DummyList.push(20)
this._GenINFO.push(this._DummyList)
for i in range(6):
    if save.DungUpg[3][i + 4] == -1
        and this._GenINFO[12] >= this._GenINFO[23][round(1 + i)]:
        save.DungUpg[3][i + 4] = 0
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(262)
this._DummyList.push(129)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(262)
this._DummyList.push(129)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(null)
this._GenINFO.push(0)
this._GenINFO.push(save.NONdummies[12])
this._DummyList = []
this._DummyList.push("EquipmentName")
this._DummyList.push(new StringMap())
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(2)
this._DummyList.push(4)
this._DummyList.push(6)
this._DummyList.push(3)
this._DummyList.push(5)
this._DummyList.push(7)
this._DummyList.push(1)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push("Helmet")
this._DummyList.push("Shirt")
this._DummyList.push("Pants")
this._DummyList.push("Shoes")
this._DummyList.push("Pendant")
this._DummyList.push("Slot_1_Ring")
this._DummyList.push("Slot_2_Ring")
this._DummyList.push("Weapon")
this._GenINFO.push(this._DummyList)
this._GenINFO.push(null)
this._GenINFO.push("NPCshop")
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._GenINFO.push(this._DummyList)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DT = ""
this._DT += "."
this._DT += "."
this._DT += "."
this._DT += "."
this._DT += "."
this._DT += "."
this._DT += "."
this._GenINFO.push(this._DT)
this._GenINFO.push(300)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
if not (getValueForScene(save.SceneEvents_n, "_RoomID") != 8
    and getValueForScene(save.SceneEvents_n, "_RoomID") != 9):
    this._GenINFO[56] = 1
this._GenINFO.push(save.NONdummies[26])
this._ProgressPCT = save.NONdummies[26]
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push("LavaNULL2")
this._GenINFO.push(0)
this._GenINFO.push("N")
this._GenINFO.push(-100)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[69].push([])
this._GenINFO[69][0].push(727)
this._GenINFO[69][0].push(859)
this._GenINFO[69][0].push(304)
this._GenINFO[69][0].push(433)
this._GenINFO[69][0].push(653)
this._GenINFO[69][0].push(171)
this._GenINFO[69].push([])
this._GenINFO[69][1].push(692)
this._GenINFO[69][1].push(849)
this._GenINFO[69][1].push(541)
this._GenINFO[69][1].push(673)
this._GenINFO[69][1].push(634)
this._GenINFO[69][1].push(439)
this._GenINFO[69].push([])
this._GenINFO[69][2].push(90)
this._GenINFO[69][2].push(224)
this._GenINFO[69][2].push(266)
this._GenINFO[69][2].push(396)
this._GenINFO[69][2].push(43)
this._GenINFO[69][2].push(123)
this._GenINFO.push(0)
if save.CurrentMap == 70:
    this._GenINFO[70] = 1
elif save.CurrentMap == 118:
    this._GenINFO[70] = 2
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[72].push(0)
this._GenINFO[72].push(0)
this._GenINFO[72].push(0)
this._GenINFO[72].push(0)
this._GenINFO[72].push(0)
this._GenINFO[72].push(0)
this._GenINFO[72].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(new StringMap())
this._GenINFO.push([])
this._GenINFO.push(1)
runLater(1000, this.actor):
    this._GenINFO[78] = 0
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(keychainn(0, "d"))
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push("")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push("Blank")
this._GenINFO.push("Blank")
this._GenINFO.push([])
this._GenINFO[94].push(0)
this._GenINFO[94].push(0)
this._GenINFO[94].push(0)
this._GenINFO[94].push(0)
this._GenINFO[94].push(0)
this._GenINFO[94].push(0)
this._GenINFO.push("Blank")
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[97].push(-1)
this._GenINFO[97].push(-1)
this._GenINFO.push([])
for i in range(30):
    this._GenINFO[98].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(new StringMap())
this._GenINFO[102][1] = 0
this._GenINFO[102][2] = 0
this._GenINFO[102][3] = 0
this._GenINFO[102][4] = 0
this._GenINFO[102][5] = 0
this._GenINFO[102][6] = 0
this._GenINFO[102][7] = 0
this._GenINFO[102].Tree = 0
this._GenINFO.push(new StringMap())
this._GenINFO[103][1] = 50
this._GenINFO[103][2] = 45
this._GenINFO[103][3] = 65
this._GenINFO[103][4] = 35
this._GenINFO[103][5] = 30
this._GenINFO[103][6] = 25
this._GenINFO[103][7] = 2
this._GenINFO[103].Tree = 200
this._GenINFO.push(0)
this._GenINFO.push(4)
this._GenINFO.push(0)
if this._GenINFO[3] > 0.5:
    runPeriodically(1000, this.actor) given t:
        t = 0
        this._DN3 = 0
        i = getActorsOfType(getActorType(44))
        while t < len(i):
            s = i[t]
            t += 1
            if null != s
                and not s.dead
                and not s.recycled
                and s.ActorEvents_44._DungItemStatus == 1
                and s.ActorEvents_44._CollectedStatus == 0
                and "DungRNG" not in str(s.ActorEvents_44._DropType):
                r = save.ItemDefinitionsGET
                if "aWeapon" == r[s.ActorEvents_44._DropType].typeGen:
                    r = this._DN3
                    this._DN3 = r + DungeonCalc(
                        "Sellprice_Weapon", s.ActorEvents_44._DropType.charAt(len(s.ActorEvents_44._DropType)
                          - 1) + 5
                        * max(0, save.Number2Letter.indexOf(s.ActorEvents_44._DropType.charAt(len(s.ActorEvents_44._DropType)
                          - 2)) - 27)
                    )
                elif "DungEnhancer" in str(s.ActorEvents_44._DropType):
                    s = this._DN3
                    this._DN3 = s + DungeonCalc("Sellprice_Enhancer", 1)
                else:
                    r = this._DN3
                    this._DN3 = r + DungeonCalc("Sellprice_Equipment", s.ActorEvents_44._DropType.charAt(len(s.ActorEvents_44._DropType)
                      - 1))
        this._GenINFO[106] = this._DN3
this._GenINFO.push(0)
this._GenINFO.push(len(FirebaseStorage.getPartyMembers()))
this._GenINFO.push(0)
if this._GenINFO[3] > 0.5:
    runPeriodically(4000, this.actor) given t:
        this._DN3 = 0
        t = save.DungItems
        t = keys(t)
        i = len(t)
        n = 0
        while n < i:
            s = t[n++]
            r = this._DN3
            this._DN3 = r + save.DungItems[str(s)]
        this._GenINFO[109] = this._DN3
if save.NONdummies[46] == 0
    and save.CurrentMap < 150
    and "Tutorial" not in getCurrentSceneName()
    and "SewerD" not in getCurrentSceneName()
    and "GrasslandsF" not in getCurrentSceneName()
    and "Colosseum" not in getCurrentSceneName()
    and "zDesertMummy" not in getCurrentSceneName()
    and "boss" not in getCurrentSceneName().toLowerCase()
    and "BOSS" not in getCurrentSceneName()
    and "Town" not in getCurrentSceneName()
    and "Dungeon" not in getCurrentSceneName()
    and "ySnowD3" not in getCurrentSceneName():
    this._GenINFO.push(1)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    runLater(50, this.actor) given t:
        attachImageToActor(
            this._UIinventory10[51],
            save.OriginPixelActor[5], 61, 442, 1
        )
        attachImageToActor(
            this._UIinventory10[52],
            save.OriginPixelActor[5], 172, 444, 1
        )
        this._UIinventory10[51].set_alpha(0)
        this._UIinventory10[52].set_alpha(0)
        AdjustImgInst("width", this._UIinventory10[52], -9900)
        this._UIinventoryOn10[51] = 1
        this._UIinventoryOn10[52] = 1
        runPeriodically(150, this.actor) given t:
            if this._UIinventoryOn10[51] == 1:
                if len(FirebaseStorage.getPartyMembers()) == 0:
                    this._UIinventory10[51].set_alpha(0)
                    this._UIinventory10[52].set_alpha(0)
                    save.PixelHelperActor[8].ActorEvents_481._GenINFO[123] = new StringMap()
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[112] = 0
                else:
                    this._DN2 = 0
                    t = save.PixelHelperActor[8].ActorEvents_481._GenINFO[123]
                    t = keys(t)
                    i = len(t)
                    s = 0
                    while s < i:
                        r = t[s++]
                        temp = this._DN2
                        r = min(
                            save.PixelHelperActor[8].ActorEvents_481._GenINFO[123][UserInfo_entry],
                            min(
                                save.PixelHelperActor[8].ActorEvents_481._GenINFO[123][str(r)],
                                RandomEvent("KillReqForPTYspawn", 0, 0) / 2
                            )
                        )
                        this._DN2 = temp + r
                    GrowImgInstREAL(
                        this._UIinventory10[52], -9900
                        * (1 - min(this._DN2 / RandomEvent("KillReqForPTYspawn", 0, 0), 1)), 100, 0.15, "none"
                    )
                    this._GenINFO[111] = min(this._DN2
                      / RandomEvent("KillReqForPTYspawn", 0, 0), 1)
        runPeriodically(6000, this.actor) given t:
            this._GenINFO[113] = 0
            this._DN3 = 0
            this._DummyList = FirebaseStorage.getPartyMembers()
            for index in range(len(this._DummyList)):
                s = save.OtherPlayers
                if str(this._DummyList[index][0]) in save.OtherPlayers:
                    this._DN3 += 1
            if this._DN3 == len(this._DummyList) and this._DN3 >= 2:
                this._GenINFO[113] = 1
else:
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
    this._GenINFO.push(0)
this._UIinventory10 = []
this._UIinventoryOn10 = []
if Dungon() == 0:
    this._UIinventory10.push(addImgInst("Dung_Layout1.png"))
elif Dungon() == 3:
    this._UIinventory10.push(addImgInst("Dung_Layout1c.png"))
else:
    this._UIinventory10.push(addImgInst("Dung_Layout1b.png"))
this._UIinventoryOn10.push(0)
if this._GenINFO[3] == 1:
    this._UIinventory10.push(addImgInst("Dung_Layout3.png"))
elif this._GenINFO[3] == 2:
    this._UIinventory10.push(addImgInst("Dung_Layout4.png"))
else:
    this._UIinventory10.push(addImgInst("Dung_LayoutC1.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("Dung_Rank" + this._GenINFO[12] + ".png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("Dung_Layout2.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
for i in range(80):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungRNGclose.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("DungBar.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("BarB3.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Dung_LayoutB1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Dung_LayoutB2.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
runLater(100, this.actor) given t:
    if Dungon() == 0:
        runPeriodically(500, this.actor):
            if this._UIinventoryOn10[9][0] == 1:
                removeImage(this._UIinventory10[9][0])
            FirebaseStorage.makeRandom(round(save.TimeAway.GlobalTime / 720))
            FirebaseStorage.makeRandom(round(save.TimeAway.GlobalTime / 720))
            if save.FamilyValuesMap.WorldSelected != round(100 * FirebaseStorage.getRandom() + 20):
                this._UIinventory10[9][0] = addImgInst("Dung_LayoutB1.png")
            elif len(FirebaseStorage.getPartyMembers()) == 0:
                this._UIinventory10[9][0] = addImgInst("Dung_LayoutB5.png")
            else:
                this._UIinventory10[9][0] = addImgInst("Dung_LayoutB4.png")
            attachImageToActor(this._UIinventory10[9][0], this.actor, 142, 4, 1)
            if this._GenINFO[104] == 1:
                setFilterForImage(
                    this._UIinventory10[9][0],
                    createBrightnessFilter(-50)
                )
this._UIinventory10.push(addImgInst("DungShopBG.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
for i in range(48):
    this._DummyList.push(addImgInst("DungShopSq0.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungShopTab1a.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungShopTab2a.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungShopTab3a.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungShopTab4a.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungShopTab5a.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(48):
    this._DummyList.push(addImgInst("DungItemsB" + round(i) + ".png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(48):
    this._DummyList.push(addImgInst("DungItemsLock.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("Dung_ItemBG0.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("Dung_ItemBGb0.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("Dung_ItemBGb0.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("DungStatBG.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
for i in range(9):
    this._DummyList.push(addImgInst("DungStatTr" + round(i) + ".png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(30):
    this._DummyList.push(addImgInst("DungStatLock.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(28):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("DungEquipBG.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungEqALock1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqALock2.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungWeaponWandA1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungWeaponWandA2.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungEqs0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqs5.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqs10.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqs15.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqs20.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqs25.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungEqsLock0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqsLock1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqsLock2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqsLock3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqsLock4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungEqsLock5.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("ClassIcons13.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ClassIcons13.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ClassIcons13.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ClassIcons13.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ClassIcons13.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("ClassIcons13.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(6):
    this._DummyList.push(addImgInst("DungEqs" + round(5 * i) + ".png"))
    AdjustImgInst("width", this._DummyList[i], 50)
    AdjustImgInst("height", this._DummyList[i], 50)
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungWeaponWandA3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungWeaponWandA2.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungWepUpg.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("DungMerchBG.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
s = 0
while s < 8:
    i = s
    s += 1
    if i == 7:
        this._DummyList.push(addImgInst("DungMerchNPC"
          + max(0, round(Dungon() - 1))
          + ".png"))
    else:
        this._DummyList.push(addImgInst("DungMerchBtn" + i + ".png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("DungItemPickup0.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
for i in range(7):
    if this._GenINFO[12] >= round(this._GenINFO[23][1 + i]):
        this._DummyList.push(addImgInst("DungEqsSel" + i + ".png"))
        this._GenINFO[72][i] = 1
    else:
        this._DummyList.push(addImgInst("DungEqsLockd.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
s = 0
while s < 21:
    i = s
    s += 1
    if i < 5:
        this._DummyList.push(addImgInst("DungeonA1.png"))
    elif i < 20:
        this._DummyList.push(addImgInst("0_w.png"))
    elif i < 21:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
s = 0
while s < 5:
    i = s
    s += 1
    if i < 5:
        this._DummyList.push(addImgInst("Dung2Map"
          + max(0, save.Number2Letter.indexOf(str(save.NONdummies[23]).charAt(floor(min(14, min(len(str(save.NONdummies[23])) - 1, i + 5 * floor((max(save.NONdummies[24], 1) - 1) / 5)))))))
          + ".png"))
    elif i < 20:
        this._DummyList.push(addImgInst("0_w.png"))
    elif i < 21:
        this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("PartyInvite.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("DungRoomEnter" + this._GenINFO[70] + ".png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("DungFlurboBG.png"))
this._UIinventoryOn10.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungKeychain0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungKeychain1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungKeychain2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungKeychain3.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("UISkillIcon" + CustomLists.RANDOlist[44][0] + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("UISkillIcon" + CustomLists.RANDOlist[44][1] + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("UISkillIcon" + CustomLists.RANDOlist[44][2] + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("UISkillIcon" + CustomLists.RANDOlist[44][3] + ".png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("UISkillIcon" + CustomLists.RANDOlist[44][4] + ".png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TalentBook1_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TalentBook1_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TalentBook1_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TalentBook1_x1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TalentBook1_x1.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("EquipmentPendant19.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentPendant20.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentPendant21.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentPendant22.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentPendant23.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRings21.png"))
this._DummyList.push(addImgInst("EquipmentRings20.png"))
this._DummyList.push(addImgInst("EquipmentRings19.png"))
this._DummyList.push(addImgInst("EquipmentRings22.png"))
this._DummyList.push(addImgInst("EquipmentRings18.png"))
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("DungStatBar2.png"))
this._DummyList2.push(0)
this._UIinventory10.push(this._DummyList)
this._UIinventoryOn10.push(this._DummyList2)
this._UIinventory10.push(addImgInst("DungFlurboSel.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("Dung_LayoutC2.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("Blank.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("PartyKC.png"))
this._UIinventoryOn10.push(0)
this._UIinventory10.push(addImgInst("PartyKCb.png"))
this._UIinventoryOn10.push(0)
if Dungon() != -1:
    if this._UIinventoryOn10[0] == 0:
        attachImageToActor(this._UIinventory10[0], this.actor, 4, 4, 1)
        this._UIinventoryOn10[0] = 1
        this._DN2 = 70 + round(
            getFont(109).getTextWidth("Rank_" + this._GenINFO[4]) / Engine.SCALE / 2
        ) + 2
        attachImageToActor(this._UIinventory10[2], this.actor, round(this._DN2), 7, 1)
        this._UIinventoryOn10[2] = 1
        attachImageToActor(this._UIinventory10[7], this.actor, 141, 516, 1)
        this._UIinventoryOn10[7] = 1
        attachImageToActor(this._UIinventory10[8], this.actor, 169, 519, 1)
        this._UIinventoryOn10[8] = 1
        this._TRIGGEREDtext = "c"
        this._customEvent_DungeonStuffs()
    if Dungon() == 0:
        this._TRIGGEREDtext = "d"
        this._customEvent_DungeonStuffs2()
        cache.DNSM.blockStackVAL = 0
        cache.DNSM.sneakCRVAL = 0
        i = cache.DNSM
        i.dmgCritSpdUVAL = new StringMap()
    elif Dungon() == 3:
        this._TRIGGEREDtext = "abe"
        this._customEvent_Dungeon3EventsA()
        runPeriodically(100, this.actor) given e:
            e = 0
            t = getActorsOfType(getActorType(356))
            while e < len(t):
                i = t[e]
                e += 1
                if null != i and not i.dead and not i.recycled:
                    n = i.getXCenter()
                    s = i.getYCenter()
                    r = save.OtherPlayers
                    r = r[UserInfo_entry].getXCenter()
                    temp = save.OtherPlayers
                    if DistanceEqn(n, s, r, temp[UserInfo_entry].getYCenter()) < 70:
                        if "Critter6" == i.getAnimation():
                            DungAction("Dungeon3", 1, 7)
                        elif "Critter7" == i.getAnimation():
                            DungAction("Dungeon3", 1, 16)
                        recycleActor(i)
        runPeriodically(8000, this.actor):
            this._TRIGGEREDtext = "c0"
            this._customEvent_Dungeon3EventsA()
            this._TRIGGEREDtext = "c1"
            this._customEvent_Dungeon3EventsA()
            this._TRIGGEREDtext = "c2"
            this._customEvent_Dungeon3EventsA()
            this._TRIGGEREDtext = "c3"
            this._customEvent_Dungeon3EventsA()
            this._TRIGGEREDtext = "c4"
            this._customEvent_Dungeon3EventsA()
        runPeriodically(1000, this.actor) given t:
            this._TRIGGEREDtext = "e"
            this._customEvent_Dungeon3EventsA()
            t = save.OtherPlayers
            if abs(t[UserInfo_entry].getXVelocity()) > 0.5 and this._GenINFO[96] == 6:
                DungAction("Dungeon3", 1, 6)
        runPeriodically(1000, this.actor) given t:
            this._DummyNumber = 2
            t = 0
            i = getActorsOfType(getActorType(1))
            while t < len(i):
                a = i[t]
                t += 1
                if not (null == a or a.dead or a.recycled):
                    if "iceknight" == a.ActorEvents_1._MonsterType
                        and a.ActorEvents_1._MonsterNODE == 0:
                        this._DummyNumber -= 1
            if this._DummyNumber > 0.5:
                t = 0
                i = getActorsOfType(getActorType(1))
                while t < len(i):
                    a = i[t]
                    t += 1
                    if null != a
                        and not a.dead
                        and not a.recycled
                        and a.ActorEvents_1._IsCardDisp != 1
                        and "iceBossZ" == a.ActorEvents_1._MonsterType:
                        for index2 in range(len(a.ActorEvents_1._StatusActive)):
                            this._DummyList = a.ActorEvents_1._StatusActive[round(index2)]
                            if "StatusBlockFull" == this._DummyList[0]:
                                HxOverrides.remove(a.ActorEvents_1._StatusList, this._DummyList[0])
                                removeImage(a.ActorEvents_1._StatusImgInst[a.ActorEvents_1._StatusActive.indexOf(this._DummyList)])
                                a.ActorEvents_1._StatusImgInst.splice(a.ActorEvents_1._StatusActive.indexOf(this._DummyList), 1)
                                HxOverrides.remove(a.ActorEvents_1._StatusActive, this._DummyList)
                                this._DummyList = []
                                break
    if Dungon() > 0:
        runPeriodically(30000, this.actor) given t:
            if cache.DNSM.DungeonStats.cashFloor > 0:
                t = save.OtherPlayers
                if abs(t[UserInfo_entry].getXVelocity()) < 0.5
                    and this._DungINFO[29] != 1
                    and this._GenINFO[49] != 1:
                    s = 25 * (1 + cache.DNSM.DungeonStats.cashFloor / 100)
                    r = randomInt(0, 6)
                    t = save.OtherPlayers
                    temp = t[UserInfo_entry].ActorEvents_20._PlayerNode
                    t = save.OtherPlayers
                    o = t[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                    t = save.OtherPlayers
                    DropSomething("Cash", s, 0, r, 7, temp, 0, o, t[UserInfo_entry].ActorEvents_20._PlayerNode)
        runPeriodically(60000, this.actor) given t:
            if cache.DNSM.DungeonStats.sneakCR > 0
                and this._DungINFO[29] != 1
                and this._GenINFO[49] != 1:
                t = cache.DNSM
                t.sneakCRVAL = cache.DNSM.sneakCRVAL + 1
        if Dungon() == 1:
            runLater(5000, this.actor) given t:
                runPeriodically(120000, this.actor) given t:
                    if this._DungINFO[29] == 0:
                        this._GenINFO[45] = "noneeeLOL"
                        t = save.OtherPlayers
                        s = t[UserInfo_entry].ActorEvents_20._PlayerNode
                        t = save.OtherPlayers
                        r = t[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                        t = save.OtherPlayers
                        DropSomething("DungRNG0", 1, 0, 0, 4, s, 0, r, t[UserInfo_entry].ActorEvents_20._PlayerNode)
                        this._GenINFO[45] = "noneeeLOL"
                        t = save.OtherPlayers
                        s = t[UserInfo_entry].ActorEvents_20._PlayerNode
                        t = save.OtherPlayers
                        r = t[UserInfo_entry].getXCenter() - 16 + randomInt(-140, 140)
                        t = save.OtherPlayers
                        DropSomething("DungRNG0", 1, 0, 3, 4, s, 0, r, t[UserInfo_entry].ActorEvents_20._PlayerNode)
        if this._GenINFO[56] == 0:
            if this._UIinventoryOn10[1] == 0:
                attachImageToActor(this._UIinventory10[1], this.actor, 408, 4, 1)
                this._UIinventoryOn10[1] = 1
            if this._UIinventoryOn10[3] == 0:
                attachImageToActor(this._UIinventory10[3], this.actor, 142, 4, 1)
                this._UIinventoryOn10[3] = 1
            if Dungon() == 2 and this._UIinventoryOn10[39][0] == 0:
                for index3 in range(5):
                    if this._UIinventoryOn10[39][index3] == 0:
                        if save.NONdummies[24] - 5 * max(floor((save.NONdummies[24] - 1) / 5), 0) > index3 + 1:
                            setFilterForImage(
                                this._UIinventory10[39][index3],
                                createBrightnessFilter(-62)
                            )
                        attachImageToActor(this._UIinventory10[39][index3], this.actor, 506
                          + 30 * index3, 12, 1)
                        this._UIinventoryOn10[39][index3] = 1
    if Dungon() == 2:
        this._TRIGGEREDtext = "Map" + getValueForScene(
            save.SceneEvents_n, "_RoomID"
        )
        this._customEvent_Dungeon2Event()
        if getValueForScene(save.SceneEvents_n, "_RoomID") == 0:
            runPeriodically(100, this.actor) given i:
                if this._GenINFO[49] == 0:
                    i = 0
                    s = getActorsOfType(getActorType(1))
                    while i < len(s):
                        r = s[i]
                        i += 1
                        if null != r
                            and not r.dead
                            and not r.recycled
                            and "coconut" == r.ActorEvents_1._MonsterType:
                            NodeX_entry = save.NodeX[floor(r.ActorEvents_1._MonsterNODE)]
                            NodeLength_entry = save.NodeLength[floor(r.ActorEvents_1._MonsterNODE)]
                            if save.MonsterHP[floor(r.ActorEvents_1._MonsterID)] <= 0:
                                if r.ActorEvents_1._MonsterNODE < 3.5:
                                    this._GenINFO[54] = 11
                                else:
                                    this._GenINFO[54] = 5
                                this._GenINFO[1] = 0
                            elif r.ActorEvents_1._MonsterNODE == 0
                                and r.getXVelocity() > 0:
                                r.growTo(-100 * r.ActorEvents_1._SizeMulti
                                  / 100, 100 * r.ActorEvents_1._SizeMulti
                                  / 100, 0.01, Easing.linear)
                                r.setXVelocity(-0.4 * r.ActorEvents_1._MoveSPEED)
                            elif r.getXCenter() > NodeLength_entry - 20
                                and r.getXVelocity() > 0
                                or r.getXCenter() < 20 + NodeX_entry
                                and r.getXVelocity() < 0:
                                if r.ActorEvents_1._MonsterNODE == 5:
                                    save.MonsterHP[floor(r.ActorEvents_1._MonsterID)] = -69.42069
                                    this._GenINFO[54] = -2
                                    this._GenINFO[1] = 0
                                else:
                                    r.ActorEvents_1._MonsterNODE = CustomLists.RANDOlist[32][CustomLists.RANDOlist[32].indexOf(str(r.ActorEvents_1._MonsterNODE))
                                      + 1]
                                    if CustomLists.RANDOlist[32][round(7 + 2 * CustomLists.RANDOlist[32].indexOf(str(r.ActorEvents_1._MonsterNODE)))] == 0:
                                        r.setXCenter(NodeX_entry + 10)
                                    else:
                                        r.setXCenter(NodeLength_entry - 10)
                                    temp = save.NodeY[floor(r.ActorEvents_1._MonsterNODE)]
                                    o = save.MonsterDefinitionsGET
                                    temp -= o[r.ActorEvents_1._MonsterType].HeightOfMonster
                                    o = save.MonsterDefinitionsGET
                                    r.setY(temp + (o[r.ActorEvents_1._MonsterType].HeightOfMonster
                                      - 50) / 2)
                                    if r.getX() > NodeX_entry + (NodeLength_entry - NodeX_entry) / 2:
                                        r.growTo(-100 * r.ActorEvents_1._SizeMulti
                                          / 100, 100 * r.ActorEvents_1._SizeMulti
                                          / 100, 0.01, Easing.linear)
                                        if save.MonsterAlive[floor(r.ActorEvents_1._MonsterID)] == 1:
                                            r.setXVelocity(-0.4
                                              * r.ActorEvents_1._MoveSPEED)
                                    else:
                                        r.growTo(100 * r.ActorEvents_1._SizeMulti
                                          / 100, 100 * r.ActorEvents_1._SizeMulti
                                          / 100, 0.01, Easing.linear)
                                        if save.MonsterAlive[floor(r.ActorEvents_1._MonsterID)] == 1:
                                            r.setXVelocity(0.4
                                              * r.ActorEvents_1._MoveSPEED)
                                    temp = save.OtherPlayers
                                    o = UserInfo_entry
                                    if temp[o].ActorEvents_20._TargetEnemy == r:
                                        temp = save.PlayerMoveMaps[2]
                                        o = save.OtherPlayers
                                        o = o[UserInfo_entry].ActorEvents_20._PlayerID
                                        temp[o] = r.ActorEvents_1._MonsterNODE
        elif getValueForScene(save.SceneEvents_n, "_RoomID") != 2:
            if getValueForScene(save.SceneEvents_n, "_RoomID") == 4:
                FirebaseStorage.makeRandom(round(save.NONdummies[24]))
                runPeriodically(12000, this.actor) given e:
                    e = 0
                    t = getActorsOfType(getActorType(1))
                    while e < len(t):
                        i = t[e]
                        e += 1
                        if null != i
                            and not i.dead
                            and not i.recycled
                            and "rocky" == i.ActorEvents_1._MonsterType:
                            i.ActorEvents_1._MonsterNODE = max(0, min(9, str(ceil(1000 * FirebaseStorage.getRandom())).charAt(0)))
                            i.setXCenter(randomInt(floor(save.NodeX[floor(i.ActorEvents_1._MonsterNODE)]
                              + 30), floor(save.NodeLength[floor(i.ActorEvents_1._MonsterNODE)]
                              - 30)))
                            s = save.NodeY[floor(i.ActorEvents_1._MonsterNODE)]
                            r = save.MonsterDefinitionsGET
                            s -= r[i.ActorEvents_1._MonsterType].HeightOfMonster
                            r = save.MonsterDefinitionsGET
                            i.setY(4 + (s + (r[i.ActorEvents_1._MonsterType].HeightOfMonster
                              - 50) / 2))
                            s = save.OtherPlayers
                            if s[UserInfo_entry].ActorEvents_20._TargetEnemy == i:
                                i = save.PlayerMoveMaps[0]
                                i[UserInfo_entry] = 0
                                i = save.PlayerMoveMaps[1]
                                i[UserInfo_entry] = 0
                                i = save.PlayerMoveMaps[2]
                                s = save.OtherPlayers
                                s = s[UserInfo_entry].ActorEvents_20._PlayerID
                                i[s] = Player("node")[0]
                                i = save.OtherPlayers
                                i[UserInfo_entry].ActorEvents_20._TargetEnemy = null
                                i = save.OtherPlayers
                                i = i[UserInfo_entry]
                                s = save.OtherPlayers
                                s = s[UserInfo_entry]
                                i.ActorEvents_20._MouseClickX = s.getX()
                                i = save.OtherPlayers
                                i[UserInfo_entry].setXVelocity(0)
                                i = save.OtherPlayers
                                i[UserInfo_entry].setAnimation("0")
            elif getValueForScene(save.SceneEvents_n, "_RoomID") == 5:
                runPeriodically(200, this.actor):
                    if this._GenINFO[49] == 0
                        and this._GenINFO[54] == 0
                        and Player("node")[0] == 2:
                        if Player("actor")[0].getX() < 1400:
                            this._GenINFO[54] = 10
                        else:
                            this._GenINFO[54] = 100
            elif getValueForScene(save.SceneEvents_n, "_RoomID") == 26:
                runPeriodically(100, this.actor) given t:
                    if this._GenINFO[49] == 0:
                        t = 0
                        i = getActorsOfType(getActorType(1))
                        while t < len(i):
                            s = i[t]
                            t += 1
                            if not (null == s
                                or s.dead
                                or s.recycled
                                or "shovelR" != s.ActorEvents_1._MonsterType):
                                if save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] <= 0:
                                    if s.getXCenter() < 700:
                                        this._GenINFO[54] = 11
                                    else:
                                        this._GenINFO[54] = 5
                                    this._GenINFO[1] = 0
                                elif s.getXCenter() > save.NodeLength[floor(s.ActorEvents_1._MonsterNODE)] - 20:
                                    save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] = -69.42069
                                    this._GenINFO[54] = -2
                                    this._GenINFO[1] = 0
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_2)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_dungeon2)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_3)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_4)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_5)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Dungeon1)
)
runPeriodically(
    300,
    v(this, this._event_03sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Dungeon2)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_PARTYACTIONS)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_PARTIES)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_6)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_7)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Click)
)
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `DropSomething`, `DungAction`, `DungeonCalc`, `Dungon`, `GrowImgInstREAL`, `Player`, `RandomEvent`, `RunCodeOfTypeXforThingY`, `_customEvent_Dungeon2Event`, `_customEvent_Dungeon3EventsA`, `_customEvent_DungeonStuffs`, `_customEvent_DungeonStuffs2`, `addImgInst`, `addListener`, `anchorToScreen`, `charAt`, `getAnimation`, `getTextWidth`, `getX`, `getXCenter`, `getXVelocity`, `getYCenter`, `growTo`, `indexOf`, `keychainn`, `push`, `setAnimation`, `setXCenter`, `setXVelocity`, `setY`, `set_alpha`, `splice`, `toLowerCase`, `v`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyMap`, `DummyNumberSafe`, `DungItems`, `DungUpg`, `FamilyValuesMap`, `ItemDefinitionsGET`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `NONdummies`, `NodeLength`, `NodeX`, `NodeY`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlayerMoveMaps`, `SceneEvents_n`, `TimeAway`, `UserInfo`  
