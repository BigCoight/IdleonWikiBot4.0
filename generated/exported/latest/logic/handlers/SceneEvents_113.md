# SceneEvents_113

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `IslandPlatformsInfo[*]`, `IslandPlatformsInfo[*][*]`, `IslandPlatformsInfo[*][0]`, `IslandPlatformsInfo[*][4]`, `IslandPlatformsInfo[*][5]`, `IslandPlatformsInfo[*][6]`, `IslandPlatformsInfo[*][7]`

```python
this._RoomID = save.NONdummies[58]
if "FishBig" == save.AFKtarget:
    this._RoomID = 3
    save.NONdummies[58] = 3
elif "Nothing" == save.AFKtarget:
    this._RoomID = 5
    save.NONdummies[58] = 5
if str(save.Number2Letter[floor(this._RoomID)]) not in str(save.OptionsListAccount[169]):
    for index in range(6):
        if str(save.Number2Letter[index]) in str(save.OptionsListAccount[169]):
            this._RoomID = index
            break
this._RL = CustomLists.IslandPlatformsInfo[floor(this._RoomID)]
this._RLs = []
this._RLs.push(str(this._RL[0]).split(","))
for s in range(3):
    this._NumberOfEnemiesTEMP = s
    this._RLs.push([])
    for index2 in range(len(str(this._RL[round(this._NumberOfEnemiesTEMP + 1)]).split(";"))):
        this._PlayerNodeTemp = index2
        this._DL = str(str(this._RL[round(this._NumberOfEnemiesTEMP
          + 1)]).split(";")[index2]).split(",")
        this._RLs[round(this._NumberOfEnemiesTEMP + 1)].push([])
        for index3 in range(len(this._DL)):
            this._RLs[round(this._NumberOfEnemiesTEMP
              + 1)][floor(this._PlayerNodeTemp)].push(this._DL[index3])
this._RLs.push(str(this._RL[4]).split(","))
this._RLs.push(str(this._RL[5]).split(","))
this._RLs.push(str(this._RL[6]).split(","))
this._RLs.push(str(this._RL[7]).split(","))
for s in range(len(this._RLs)):
    this._DummyDistance = s
    if not (s >= 1 and s <= 3) and s != 5:
        for index4 in range(len(this._RLs[floor(this._DummyDistance)])):
for s in range(3):
    this._DummyDistance = s + 1
    for index5 in range(len(this._RLs[floor(this._DummyDistance)])):
        this._DummyDistanceBEST = index5
        for index6 in range(len(this._RLs[floor(this._DummyDistance)][floor(this._DummyDistanceBEST)])):
if this._RoomID == 999:
    getActor(4).setAnimation("Tired_Mole")
else:
    getActor(4).setAnimation("Clown")
runLater(20, null):
    save.DummyNumber5 = 0
    save.DummyText3 = "Raft"
    createRecycledActor(
        getActorType(358), this._RLs[5][2], this._RLs[5][3], 0
    )
if this._RoomID == 0:
    runLater(20, null) given e:
        save.DummyNumber5 = 0
        save.DummyText3 = "Tuna"
        createRecycledActor(
            getActorType(358), 478, 687, 0
        )
        if save.OptionsListAccount[160] >= 1:
            if save.OptionsListAccount[160] < 14:
                e = Engine.engine
                t = 0.25 + save.OptionsListAccount[160]
            else:
                e = Engine.engine
                t = pow(8 * save.OptionsListAccount[160], 0.5)
            save.DummyNumber5 = t
            save.DummyNumber5 = round(
                3
                * save.DummyNumber5
                * floor(
                    1.01 + randomFloat()
                    + min(save.OptionsListAccount[160], 70) / 100
                    + save.OptionsListAccount[163] / 5
                )
            )
            for index7 in range(ceil(min(100, save.DummyNumber5))):
                DropSomething(
                    "Island0", 1, 0, 0, 0, 0, 0.1 + 0.1 * index7,
                    randomInt(
                        floor(save.NodeX[0] + 121),
                        floor(save.NodeLength[0] - 50)
                    ), 0
                )
            save.OptionsListAccount[160] = 0
elif this._RoomID == 1:
    runLater(20, null):
        save.DummyNumber5 = 0
        save.DummyText3 = "RandoRock"
        createRecycledActor(
            getActorType(358), 361, 723, 0
        )
elif this._RoomID == 2:
    runPeriodically(40, null):
        pass
    runLater(220, null) given e:
        if save.OptionsListAccount[171] > 0.5:
            if save.OptionsListAccount[171] < 14:
                i = Engine.engine
                s = 1 + 2 * save.OptionsListAccount[171]
            else:
                i = Engine.engine
                s = pow(16 * save.OptionsListAccount[171], 0.5)
            save.DummyNumber5 = s
            for i in range(ceil(save.DummyNumber5)):
                save.DummyText3 = "nah"
                if i < floor(save.DummyNumber5 / 4):
                    save.DummyNumber = 1
                else:
                    save.DummyNumber = 0
                save.DummyNumber5 = round(save.PixelHelperActor[3].ActorEvents_201._GenINFO[58]
                  - 1)
                i = Engine.engine
                save.DummyText = "Crystal"
                  + floor(randomInt(0, floor(save.DummyNumber5)))
                if save.KillsLeft2Advance[212][0] <= 0:
                    save.DummyText2 = "w5c2"
                elif save.KillsLeft2Advance[206][0] <= 0:
                    save.DummyText2 = "w5b2"
                elif save.DummyNumber5 >= 4:
                    save.DummyText2 = "w5a2"
                elif save.KillsLeft2Advance[157][0] <= 0:
                    save.DummyText2 = "w4b3"
                elif save.DummyNumber5 >= 3:
                    save.DummyText2 = "mushP"
                else:
                    save.DummyText2 = "thermostat"
                i = CustomMaps.MonsterDrops
                i = i[save.DummyText][0]
                s = CustomMaps.MonsterDrops
                i[2] = 2000 * s[save.DummyText2][0][2]
                i = save.MonsterDefinitionsGET
                i = i[save.DummyText]
                s = save.MonsterDefinitionsGET
                s = 50 * s[save.DummyText2].MonsterHPTotal
                i.MonsterHPTotal = s
                i = save.MonsterDefinitionsGET
                i = i[save.DummyText]
                s = save.MonsterDefinitionsGET
                s = 1000 * s[save.DummyText2].ExpGiven
                i.ExpGiven = s
                i = save.MonsterDefinitionsGET
                i = i[save.DummyText]
                s = save.MonsterDefinitionsGET
                s = 0.5 * s[save.DummyText2].Defence
                i.Defence = s
                i = save.MonsterDefinitionsGET
                i = i[save.DummyText].Damages
                s = save.MonsterDefinitionsGET
                i[0] = 0.1 * s[save.DummyText2].Damages[0]
                CreateMonster(
                    save.DummyText,
                    save.DummyNumber,
                    randomInt(
                        floor(save.NodeX[floor(save.DummyNumber)]),
                        floor(save.NodeLength[floor(save.DummyNumber)])
                    ) + 50
                )
                getLastCreatedActor().ActorEvents_1._SizeMulti = randomInt(3, 4)
                if getLastCreatedActor().getXVelocity() < 0:
                    getLastCreatedActor().growTo(
                        round(-100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
                          / 100,
                        round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
                          / 100, 0.01, Easing.linear
                    )
                else:
                    getLastCreatedActor().growTo(
                        round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
                          / 100,
                        round(100 * getLastCreatedActor().ActorEvents_1._SizeMulti)
                          / 100, 0.01, Easing.linear
                    )
            save.OptionsListAccount[171] = 0
elif this._RoomID == 3:
    runLater(100, null):
        save.DummyText = "FishBig"
        save.DummyNumber = 0
        CreateMonster(
            save.DummyText,
            save.DummyNumber, 850
        )
        getLastCreatedActor().setY(
            getLastCreatedActor().getY() + 22
        )
        save.DummyText = "FishBig"
        save.DummyNumber = 0
        CreateMonster(
            save.DummyText,
            save.DummyNumber, 1050
        )
        getLastCreatedActor().setY(
            getLastCreatedActor().getY() + 22
        )
        save.dummyDisplayPopup = "FishTKcustomo"
        createRecycledActor(
            getActorType(53), 943, 650, 0
        )
elif this._RoomID == 4:
    runLater(20, null) given e:
        for index8 in range(13):
            if index8 != 2 and index8 != 3 and index8 != 4:
                save.DummyNumber5 = 3.1415999
                if randomInt(1, 2) == 1:
                    save.DummyText3 = "Fairy"
                else:
                    save.DummyText3 = "Fairy2"
                createRecycledActor(
                    getActorType(358), round(randomInt(425, 455)
                      + 59 * index8), randomInt(600, 672), 0
                )
                save.DummyNumber5 = 0
        save.DummyNumber5 = 0
        save.DummyText3 = "Fairy"
        createRecycledActor(
            getActorType(358), 710, 665, 0
        )
        save.DummyNumber5 = 0
        save.DummyText3 = "Fairy2"
        createRecycledActor(
            getActorType(358), 590, 632, 0
        )
        save.DummyNumber5 = 0
        save.DummyText3 = "DummyTarg"
        createRecycledActor(
            getActorType(358), 980, 665, 0
        )
        save.DummyText = "BossPart"
        save.DummyNumber = 0
        CreateMonster(
            save.DummyText,
            save.DummyNumber, 968
        )
elif this._RoomID == 5:
    runLater(100, null):
        save.DummyNumber5 = 0
        save.DummyText3 = "Riftyo"
        createRecycledActor(
            getActorType(358), 785, 660, 0
        )
save.Platforms[0] = 3
save.Platforms[1] = this._RLs[4][0]
getActor(1).setX(this._RLs[5][0])
getActor(1).setY(this._RLs[5][1])
getActor(2).setY(0)
if this._RoomID == 999:
    getActor(2).setY(0)
save.DummyText = "TrueOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
save.DummyText = "CameraOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
this._LastMap = save.CurrentMap
this._SceneEventsn = "SceneEvents_113"
this._PlayerNodeTemp = 0
save.CurrentMap = 72
save.SceneEvents_n = "SceneEvents_113"
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for s in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[s]
    )
if this._RoomID == 2:
    setValueForScene(
        save.SceneEvents_n, "_DefaultExpType", 0
    )
else:
    setValueForScene(
        save.SceneEvents_n, "_DefaultExpType", 4
    )
this._NumberOfNodes = round(len(this._RLs[0]) / 3)
setValueForScene(
    save.SceneEvents_n, "_NumberOfNodes", this._NumberOfNodes
)
save.ItemGetPixelQueue = []
save.MenuType2TabSelected = 0
save.MenuType2 = 0
setValueForScene(
    save.SceneEvents_n, "_PortalsXY", []
)
this._OffscreenPortals = []
this._PortalOffscreenShown = []
this._dummyList = []
this._dummyList.push(1211)
this._dummyList.push(184)
this._dummyList.push(10)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(1157)
this._dummyList.push(655)
this._dummyList.push(11)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
createRecycledActor(
    getActorType(29), 0, 0, 0
)
setValueForScene(
    save.SceneEvents_n, "_MonsterHPtotal",
    save.PixelHelperActor[0].ActorEvents_29._MonsterHPtotal
)
this._HeightofMonster = save.PixelHelperActor[0].ActorEvents_29._HeightofMonster
save.MapMonstersList = []
save.MonsterHP = []
save.Player = []
save.NodeNeighbors = []
save.MonsterAlive = []
save.MonsterWillDie = []
save.DamagePixels = []
this._IdlePlatforms = []
this._IdlePlatforms.push(999)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
save.NodeNeighbors = this._RLs[1]
save.NodeNeighborType = this._RLs[2]
save.NodeNeighborConnectorX = this._RLs[3]
for s in range(round(len(this._RLs[0]) / 3)): # walks save.NodeX[0..round(len(this._RLs[0]) / 3) - 1], save.NodeLength[0..round(len(this._RLs[0]) / 3) - 1], save.NodeY[0..round(len(this._RLs[0]) / 3) - 1]
    save.NodeX[s] = this._RLs[0][3 * s]
    save.NodeLength[s] = this._RLs[0][1 + 3 * s]
    save.NodeY[s] = this._RLs[0][2 + 3 * s]
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
save.dummyMonsterID = 1
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
save.DummyNumber = 0
if this._RoomID == 3:
    save.AFKtarget = "FishBig"
    save.dummyMonsterTYPE = "FishBig"
    save.dummyMonsterNODE = 0
    createRecycledActor(
        getActorType(1), 550, 815, 0
    )
else:
    save.AFKtarget = "FishMed"
    save.dummyMonsterTYPE = "FishMed"
    save.dummyMonsterNODE = 10
    createRecycledActor(
        getActorType(1), 900, 1200, 0
    )
    save.MapMonstersList.push(getLastCreatedActor())
    if this._RoomID == 5:
        save.AFKtarget = "Nothing"
        runLater(500, null):
            save.AFKtarget = "Nothing"
i = save.MonsterHP
r = save.MonsterDefinitionsGET
i[1] = r[save.dummyMonsterTYPE].MonsterHPTotal
save.MonsterAlive[1] = 0
if save.MonsterRespawnTime[floor(1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] <= 0:
    save.MonsterAlive[1] = 1
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
this._Ycamera = min(max(save.NodeY[floor(this._RLs[4][4])], 270), this._RLs[4][2] - 270)
this._Xcamera = min(max(this._RLs[4][3], 480), this._RLs[4][1] - 480)
Script.engine.moveCamera(
    min(max(this._RLs[4][3], 480), this._RLs[4][1] - 480),
    min(max(save.NodeY[floor(this._RLs[4][4])], 270), this._RLs[4][2] - 270)
)
save.dummyMonsterNODE = this._RLs[4][4]
save.OptionsList[6] = this._RLs[4][3]
save.OptionsList[6] -= 24
r = save.PlayerMoveMaps[2]
s = str(save.UserInfo[0])
r[s] = save.dummyMonsterNODE
save.DummyText = str(save.UserInfo[0])
createRecycledActor(
    getActorType(20),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
setValueForScene(
    save.SceneEvents_n, "_MouseClickX",
    save.OptionsList[6] + 35
)
save.Player.push(getLastCreatedActor())
r = save.OtherPlayers
s = str(save.UserInfo[0])
r[s] = getLastCreatedActor()
createRecycledActor(
    getActorType(31),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
createRecycledActor(
    getActorType(24),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
NetworkMove(
    getLastCreatedActor().getX(),
    round(save.dummyMonsterNODE),
    getLastCreatedActor().getX(),
    round(save.dummyMonsterNODE)
)
getActor(1).sendToBack()
getActor(2).sendToBack()
if this._RoomID == 5:
    if null != Script.engine.getLayerByName("Beach2", false):
        Script.engine.removeLayer(Script.engine.getLayerByName("Beach2"))
    addBackground("des", "A", 0)
this.addListener(
    getRegion(9).whenMousedOver,
    v(this, this._event_FishingTK)
)
```

**Uses:** `ArbitraryCode`, `CreateMonster`, `DropSomething`, `NetworkMove`, `addListener`, `getLayerByName`, `getX`, `getXVelocity`, `getY`, `growTo`, `makeAlwaysSimulate`, `moveCamera`, `push`, `removeLayer`, `sendToBack`, `setAnimation`, `setX`, `setY`, `split`, `v`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DamagePixels`, `DummyNumber`, `DummyNumber5`, `DummyText`, `DummyText2`, `DummyText3`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NONdummies`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyDisplayPopup`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
