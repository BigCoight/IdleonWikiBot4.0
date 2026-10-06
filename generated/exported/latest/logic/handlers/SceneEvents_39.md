# SceneEvents_39

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `BugNestCurrentMap`

```python
this._FadeRockWall = 0
attachImageToActor(
    addImgInst("Invis3.png"),
    getActor(3), 0, 0, 1
)
getActor(3).fadeTo(0, 0, Easing.linear)
getActor(3).setAnimation("etc")
getActor(3).setCurrentFrame(1)
save.Platforms[0] = 3
save.Platforms[1] = 42
getActor(1).setX(0)
getActor(1).setY(0)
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
this._SceneEventsn = "SceneEvents_39"
this._PlayerNodeTemp = 0
save.CurrentMap = 59
save.SceneEvents_n = "SceneEvents_39"
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
s = floor(save.CurrentMap)
for e in range(s): # walks save.MonstersOnScreen[0..s - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[e]
    )
setValueForScene(
    save.SceneEvents_n, "_DefaultExpType", 0
)
this._NumberOfNodes = 12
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
this._dummyList.push(1228)
this._dummyList.push(597)
this._dummyList.push(12)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(10)
this._dummyList.push(203)
this._dummyList.push(13)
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
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(13)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(5)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
this._dummyList.push(14)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
this._dummyList.push(10)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(7)
this._dummyList.push(8)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(8)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(6)
this._dummyList.push(10)
this._dummyList.push(12)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(7)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
i = []
e = Engine.engine
save.NodeNeighborConnectorX = i
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1211)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(397)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1211)
this._dummyList.push(1246)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1246)
this._dummyList.push(1299)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(121)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(397)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1299)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(121)
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 5
save.NodeX[1] = 485
save.NodeX[2] = 1048
save.NodeX[3] = 296
save.NodeX[4] = 845
save.NodeX[5] = 1187
save.NodeX[6] = 1060
save.NodeX[7] = 5
save.NodeX[8] = 586
save.NodeX[9] = 197
save.NodeX[10] = 943
save.NodeX[11] = 1080
save.NodeX[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeX[13] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 22
save.NodeX[14] = 24
save.NodeLength[0] = 297
save.NodeLength[1] = 822
save.NodeLength[2] = 1353
save.NodeLength[3] = 475
save.NodeLength[4] = 1043
save.NodeLength[5] = 1310
save.NodeLength[6] = 1325
save.NodeLength[7] = 194
save.NodeLength[8] = 936
save.NodeLength[9] = 571
save.NodeLength[10] = 1064
save.NodeLength[11] = 1347
save.NodeLength[12] = save.NodeX[12]
save.NodeLength[13] = save.NodeX[13]
save.NodeLength[14] = 194
save.NodeY[0] = 276
save.NodeY[1] = 277
save.NodeY[2] = 278
save.NodeY[3] = 331
save.NodeY[4] = 329
save.NodeY[5] = 377
save.NodeY[6] = 533
save.NodeY[7] = 610
save.NodeY[8] = 615
save.NodeY[9] = 667
save.NodeY[10] = 641
save.NodeY[11] = 668
save.NodeY[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
save.NodeY[13] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1] + 77
save.NodeY[14] = 480
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
for e in range(14): # walks save.MonsterAlive[1..14]
    save.dummyMonsterID = e + 1
    save.MonsterWillDie.push(0)
    save.MonsterAlive.push(1)
    save.DummyNumber = 0
    if e < 3:
        save.dummyMonsterTYPE = "pincermin"
        save.dummyMonsterNODE = 1
    elif e < 6:
        save.dummyMonsterTYPE = "pincermin"
        save.dummyMonsterNODE = 2
    elif e < 9:
        save.dummyMonsterTYPE = "pincermin"
        save.dummyMonsterNODE = 8
    elif e < 13:
        save.dummyMonsterTYPE = "pincermin"
        save.dummyMonsterNODE = 9
    else:
        save.dummyMonsterTYPE = "BugNest3"
        save.dummyMonsterNODE = 6
        createRecycledActor(
            getActorType(1), 1082,
            save.NodeY[floor(save.dummyMonsterNODE)] - 78, 0
        )
        save.MapMonstersList.push(getLastCreatedActor())
    if e < 13:
        s = getActorType(1)
        r = randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        )
        temp = save.NodeY[floor(save.dummyMonsterNODE)]
        o = save.MonsterDefinitionsGET
        o = temp - o[save.dummyMonsterTYPE].HeightOfMonster
        m = save.MonsterDefinitionsGET
        createRecycledActor(
            s, r, o
            + (m[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
        )
        save.MapMonstersList.push(getLastCreatedActor())
    s = save.MonsterHP
    r = save.MonsterDefinitionsGET
    s[e + 1] = r[save.dummyMonsterTYPE].MonsterHPTotal
    save.MonsterAlive[e + 1] = 0
    if save.MonsterRespawnTime[floor(e + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] <= 0:
        if e == 13:
            save.BugInfo[0][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = -10
        save.MonsterAlive[e + 1] = 1
    elif e == 13:
        save.BugInfo[0][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = 0
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if this._LastMap == 58:
    this._Ycamera = getSceneHeight() - 270
    this._Xcamera = getSceneWidth() - 480
    Script.engine.moveCamera(
        getSceneWidth() - 480,
        getSceneHeight() - 270
    )
    save.dummyMonsterNODE = 11
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
elif this._LastMap == 60:
    this._Ycamera = 270
    this._Xcamera = 480
    Script.engine.moveCamera(480, 270)
    save.dummyMonsterNODE = 0
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0]
else:
    this._Ycamera = 4
    this._Xcamera = 921
    Script.engine.moveCamera(915, 310)
    save.dummyMonsterNODE = 4
    save.OptionsList[6] = 915
save.OptionsList[6] -= 24
o = save.PlayerMoveMaps[2]
m = str(save.UserInfo[0])
o[m] = save.dummyMonsterNODE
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
o = save.OtherPlayers
m = str(save.UserInfo[0])
o[m] = getLastCreatedActor()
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
FirebaseStorage.switchLevels(str(ServerName(getCurrentSceneName(), save.FamilyValuesMap.WorldSelected)))
save.dummyActor = []
save.dummyActor.push(-1)
save.dummyActor.push(1)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47),
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0],
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1], 2
)
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getExternalImage("PortalArrow2.png"))))
bringImageBack(this._OffscreenPortals[1])
setOrderForImage(
    this._OffscreenPortals[1],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._OffscreenPortals.push(0)
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getImageForActor(this._OffscreenPortals[0]))))
bringImageBack(this._OffscreenPortals[3])
setOrderForImage(
    this._OffscreenPortals[3],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._PortalOffscreenShown.push(0)
save.dummyActor = []
save.dummyActor.push(0)
save.dummyActor.push(0)
save.dummyActor.push(save.KillsLeft2Advance[floor(save.CurrentMap)][floor(save.dummyActor[0])])
createRecycledActor(
    getActorType(47),
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0],
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1], 2
)
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getExternalImage("PortalArrow2.png"))))
bringImageToBack(this._OffscreenPortals[5])
setOrderForImage(
    this._OffscreenPortals[5],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._OffscreenPortals.push(0)
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getImageForActor(this._OffscreenPortals[4]))))
bringImageToBack(this._OffscreenPortals[7])
setOrderForImage(
    this._OffscreenPortals[7],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._PortalOffscreenShown.push(0)
getActor(1).sendToBack()
getActor(2).sendToBack()
runPeriodically(
    2000,
    v(this, this._event_EveryNsecs), null
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_OffscreenPortals)
)
this.addListener(
    Script.engine.whenDrawing,
    v(this, this._event_TEST)
)
this.addListener(
    getRegion(3).whenMousedOver,
    v(this, this._event_Portal1)
)
this.addListener(
    getRegion(4).whenMousedOver,
    v(this, this._event_Portal0)
)
```

**Uses:** `ArbitraryCode`, `NetworkMove`, `ServerName`, `addImgInst`, `addListener`, `fadeTo`, `getX`, `indexOf`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setAnimation`, `setCurrentFrame`, `setX`, `setY`, `v`  
**Reads:** `BugInfo`, `CurrentMap`, `CustomLists`, `DamagePixels`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
