# SceneEvents_74

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `DungPlatforms[*]`, `DungPlatforms[*][*]`, `DungPlatforms[*][0]`, `DungPlatforms[*][4]`, `DungPlatforms[*][5]`, `DungPlatforms[*][6]`, `DungPlatforms[*][7]`

```python
DungPlatforms_entry = str(CustomLists.DungPlatforms[floor(this._RoomID)][4])
runLater(1000, null):
    if "On" == str(eventStatus())
        and save.QuestComplete.Falloween_Pumpkin2 == 0
        and len(save.PixelHelperActor[21].ActorEvents_510._GenINFO[56]) >= 4:
        save.QuestStatus.Falloween_Pumpkin2[0] = 1
        save.QuestStatus.Falloween_Pumpkin2[1] = 1
getActor(3).setAnimation("Gangster_Gus")
if save.NONdummies[24] == -1:
    this._RoomID = 8
elif save.NONdummies[24] == 4.9
    or save.NONdummies[24] == 9.9
    or save.NONdummies[24] == 14.9:
    this._RoomID = 9
else:
    this._RoomID = save.Number2Letter.indexOf(str(save.NONdummies[23]).charAt(floor(save.NONdummies[24])))
save.NONdummies[24] += 1
if save.NONdummies[24] == 5:
    save.NONdummies[24] = 4.9
elif save.NONdummies[24] == 10:
    save.NONdummies[24] = 9.9
elif save.NONdummies[24] == 15:
    save.NONdummies[24] = 14.9
elif save.NONdummies[24] == 5.9:
    save.NONdummies[24] = 5
elif save.NONdummies[24] == 10.9 or save.NONdummies[24] == 14.9:
    save.NONdummies[24] = 10
this._RL = CustomLists.DungPlatforms[floor(this._RoomID)]
this._RLs = []
this._RLs.push(str(this._RL[0]).split(","))
for t in range(3):
    this._NumberOfEnemiesTEMP = t
    this._RLs.push([])
    for index in range(len(str(this._RL[round(this._NumberOfEnemiesTEMP + 1)]).split(";"))):
        this._PlayerNodeTemp = index
        this._DL = str(str(this._RL[round(this._NumberOfEnemiesTEMP
          + 1)]).split(";")[index]).split(",")
        this._RLs[round(this._NumberOfEnemiesTEMP + 1)].push([])
        for index2 in range(len(this._DL)):
            this._RLs[round(this._NumberOfEnemiesTEMP
              + 1)][floor(this._PlayerNodeTemp)].push(this._DL[index2])
this._RLs.push(str(this._RL[4]).split(","))
this._RLs.push(this._RL[5])
this._RLs.push(str(this._RL[6]).split(","))
this._RLs.push(str(this._RL[7]).split(","))
for t in range(len(this._RLs)):
    this._DummyDistance = t
    if not (t >= 1 and t <= 3) and t != 5:
        for index3 in range(len(this._RLs[floor(this._DummyDistance)])):
for t in range(3):
    this._DummyDistance = t + 1
    for index4 in range(len(this._RLs[floor(this._DummyDistance)])):
        this._DummyDistanceBEST = index4
        for index5 in range(len(this._RLs[floor(this._DummyDistance)][floor(this._DummyDistanceBEST)])):
save.Platforms[0] = 3
save.Platforms[1] = this._RLs[4][0]
getActor(1).setX(0)
getActor(1).setY(0)
getActor(2).setY(0)
if this._RoomID == 6:
    getActor(2).setY(-180)
elif this._RoomID == 10:
    getActor(2).setY(-200)
elif this._RoomID == 16:
    getActor(2).setY(-100)
elif this._RoomID == 23:
    getActor(1).setY(250)
elif this._RoomID == 19:
    getActor(2).setY(-200)
elif this._RoomID == 26:
    getActor(2).setY(-140)
elif this._RoomID == 27:
    getActor(1).setY(290)
elif this._RoomID == 30:
    getActor(1).setY(160)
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
this._SceneEventsn = "SceneEvents_74"
this._PlayerNodeTemp = 0
save.CurrentMap = 71
save.SceneEvents_n = "SceneEvents_74"
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for t in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[t]
    )
setValueForScene(
    save.SceneEvents_n, "_DefaultExpType", 0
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
this._dummyList.push(1139)
this._dummyList.push(530)
this._dummyList.push(9)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(81)
this._dummyList.push(105)
this._dummyList.push(10)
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
i = []
r = Engine.engine
save.DamagePixels = i
this._IdlePlatforms = []
this._IdlePlatforms.push(999)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
save.NodeNeighbors = this._RLs[1]
save.NodeNeighborType = this._RLs[2]
save.NodeNeighborConnectorX = this._RLs[3]
i = round(len(this._RLs[0]) / 3)
for t in range(i): # walks save.NodeX[0..i - 1], save.NodeLength[0..i - 1], save.NodeY[0..i - 1]
    save.NodeX[t] = this._RLs[0][3 * t]
    save.NodeLength[t] = this._RLs[0][1 + 3 * t]
    save.NodeY[t] = this._RLs[0][2 + 3 * t]
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
if this._RLs[7][3] != -1:
    for index6 in range(1): # walks save.MonsterAlive[1..1], save.MonsterHP[1..1]
        save.MonsterAlive[index6 + 1] = 1
        save.MonsterRespawnTime[floor(index6
          + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] = -10
        save.dummyMonsterID = index6 + 1
        save.MonsterWillDie.push(0)
        save.MonsterAlive.push(1)
        save.DummyNumber = 0
        save.dummyMonsterTYPE = "rockS"
        save.dummyMonsterNODE = this._RLs[7][4]
        i = getActorType(1)
        r = this._RLs[7][3]
        o = save.NodeY[floor(save.dummyMonsterNODE)]
        s = save.MonsterDefinitionsGET
        s = o - s[save.dummyMonsterTYPE].HeightOfMonster
        temp = save.MonsterDefinitionsGET
        createRecycledActor(
            i, r, s
            + (temp[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
        )
        getLastCreatedActor().ActorEvents_1._MonsterHPtot = 100
        save.MapMonstersList.push(getLastCreatedActor())
        AddStatusToMonster(
            "StatusMultiCombat",
            getLastCreatedActor(), 10000
        )
        save.MonsterHP[index6 + 1] = 100
        save.MonsterAlive[index6 + 1] = 1
        save.MonsterRespawnTime[floor(index6
          + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] = -10
        if save.MonsterRespawnTime[floor(index6 + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] <= 0:
            save.MonsterAlive[index6 + 1] = 1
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
s = save.PlayerMoveMaps[2]
temp = str(save.UserInfo[0])
s[temp] = save.dummyMonsterNODE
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
s = save.OtherPlayers
temp = str(save.UserInfo[0])
s[temp] = getLastCreatedActor()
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
FirebaseStorage.switchLevels(
    str(getCurrentSceneName())
    + save.NONdummies[36] + "temp"
    + round(save.FamilyValuesMap.WorldSelected)
    + str(save.NONdummies[23]).charAt(floor(save.NONdummies[24]))
)
save.dummyActor = []
save.dummyActor.push(-1)
save.dummyActor.push(1)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47), this._RLs[7][1],
    save.NodeY[floor(this._RLs[7][0])] - 79, 2
)
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
getLastCreatedActor().disableActorDrawing()
getActor(1).sendToBack()
getActor(2).sendToBack()
if null != Script.engine.getLayerByName("A", false):
    Script.engine.removeLayer(Script.engine.getLayerByName("A"))
if null != Script.engine.getLayerByName("B", false):
    Script.engine.removeLayer(Script.engine.getLayerByName("B"))
if "9" == DungPlatforms_entry.split(",")[5]
    or "14" == DungPlatforms_entry.split(",")[5]:
    addBackground("test2", "A", 0)
    addBackground("test2 Copy", "B", 0)
elif "11" == DungPlatforms_entry.split(",")[5]:
    addBackground("des", "A", 0)
elif "13" == DungPlatforms_entry.split(",")[5]:
    addBackground("Beach", "A", 0)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_cameraFLEXIBLE)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    getActor(3).whenMousedOver,
    v(this, this._event_OnActor)
)
```

**Uses:** `AddStatusToMonster`, `ArbitraryCode`, `NetworkMove`, `addListener`, `charAt`, `disableActorDrawing`, `eventStatus`, `getLayerByName`, `getX`, `indexOf`, `makeAlwaysSimulate`, `moveCamera`, `push`, `removeLayer`, `sendToBack`, `setAnimation`, `setX`, `setY`, `split`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `DamagePixels`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NONdummies`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `Number2Letter`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
