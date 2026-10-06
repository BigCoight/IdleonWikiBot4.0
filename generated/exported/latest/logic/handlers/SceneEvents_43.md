# SceneEvents_43

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `BugNestCurrentMap`

```python
getActor(5).setAnimation("fire")
getActor(5).setFilter([createHueFilter(30)])
getActor(6).setAnimation("Worship")
getActor(6).setCurrentFrame(21)
getActor(4).setAnimation("Loominadi")
save.Platforms[0] = 0
save.Platforms[1] = 45
getActor(1).setX(0)
getActor(1).setY(0)
getActor(3).setY(-100)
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
save.CurrentMap = 63
save.SceneEvents_n = "SceneEvents_43"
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
this._NumberOfNodes = 9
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
this._dummyList.push(19)
this._dummyList.push(105)
this._dummyList.push(9)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(1523)
this._dummyList.push(328)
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
save.DamagePixels = []
this._IdlePlatforms = []
this._IdlePlatforms.push(999)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(7)
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(5)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
this._dummyList.push(8)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(10)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(8)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(5)
this._dummyList.push(7)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
i = []
e = Engine.engine
save.NodeNeighborConnectorX = i
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(549)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1740)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(1072)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1072)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(92)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1740)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(549)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(92)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 657
save.NodeX[1] = 5
save.NodeX[2] = 1424
save.NodeX[3] = 1042
save.NodeX[4] = 784
save.NodeX[5] = 44
save.NodeX[6] = 1508
save.NodeX[7] = 500
save.NodeX[8] = 50
save.NodeX[9] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeX[10] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 22
save.NodeX[11] = 1101
save.NodeLength[0] = 1045
save.NodeLength[1] = 649
save.NodeLength[2] = 1789
save.NodeLength[3] = 1409
save.NodeLength[4] = 1085
save.NodeLength[5] = 766
save.NodeLength[6] = 1789
save.NodeLength[7] = 600
save.NodeLength[8] = 120
save.NodeLength[9] = save.NodeX[9]
save.NodeLength[10] = save.NodeX[10]
save.NodeLength[11] = 1443
save.NodeY[0] = 126
save.NodeY[1] = 183
save.NodeY[2] = 206
save.NodeY[3] = 259
save.NodeY[4] = 387
save.NodeY[5] = 441
save.NodeY[6] = 404
save.NodeY[7] = -443
save.NodeY[8] = 952
save.NodeY[9] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
save.NodeY[10] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1] + 77
save.NodeY[11] = 440
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
for e in range(15): # walks save.MonsterAlive[1..15]
    save.dummyMonsterID = e + 1
    save.MonsterWillDie.push(0)
    save.MonsterAlive.push(1)
    save.DummyNumber = 0
    if e < 8:
        save.dummyMonsterTYPE = "moonman"
        save.dummyMonsterNODE = 5
    elif e < 11:
        save.dummyMonsterTYPE = "moonman"
        save.dummyMonsterNODE = 4
    elif e < 14:
        save.dummyMonsterTYPE = "moonman"
        save.dummyMonsterNODE = 3
    else:
        save.dummyMonsterTYPE = "BugNest4"
        save.dummyMonsterNODE = 2
        createRecycledActor(
            getActorType(1), 1470,
            save.NodeY[floor(save.dummyMonsterNODE)] - 78, 0
        )
        save.MapMonstersList.push(getLastCreatedActor())
    if e < 14:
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
        if e == 14:
            save.BugInfo[0][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = -10
        save.MonsterAlive[e + 1] = 1
    elif e == 14:
        save.BugInfo[0][CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)] = 0
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if this._LastMap == 62:
    this._Ycamera = 480
    Script.engine.moveCamera(480, 270)
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
elif this._LastMap == 64:
    this._Ycamera = getSceneWidth() - 480
    Script.engine.moveCamera(
        getSceneWidth() - 480, 270
    )
    save.dummyMonsterNODE = 6
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0]
else:
    this._Ycamera = getSceneWidth() - 480
    Script.engine.moveCamera(
        getSceneWidth() - 480, 270
    )
    save.dummyMonsterNODE = 2
    save.OptionsList[6] = 1610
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
save.dummyActor.push(0)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47),
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0],
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1], 2
)
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
this._OffscreenPortals.push(addImgInst("PortalArrow2.png"))
bringImageBack(this._OffscreenPortals[1])
setOrderForImage(
    this._OffscreenPortals[1],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
spinImageTo(this._OffscreenPortals[1], 270, 0.01, Easing.linear)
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
this._OffscreenPortals.push(addImgInst("PortalArrow2.png"))
bringImageToBack(this._OffscreenPortals[5])
setOrderForImage(
    this._OffscreenPortals[5],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
spinImageTo(this._OffscreenPortals[5], 270, 0.01, Easing.linear)
this._OffscreenPortals.push(0)
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getImageForActor(this._OffscreenPortals[4]))))
bringImageToBack(this._OffscreenPortals[7])
setOrderForImage(
    this._OffscreenPortals[7],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._PortalOffscreenShown.push(0)
getActor(1).sendToBack()
getActor(3).sendToBack()
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_OffscreenPortals)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_ropes)
)
this.addListener(
    getRegion(3).whenMousedOver,
    v(this, this._event_Portal1)
)
this.addListener(
    getRegion(4).whenMousedOver,
    v(this, this._event_Portal0)
)
this.addListener(
    getRegion(5).whenMousedOver,
    v(this, this._event_OnRegion)
)
```

**Uses:** `ArbitraryCode`, `NetworkMove`, `ServerName`, `addImgInst`, `addListener`, `getX`, `indexOf`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setAnimation`, `setCurrentFrame`, `setFilter`, `setX`, `setY`, `v`  
**Reads:** `BugInfo`, `CurrentMap`, `CustomLists`, `DamagePixels`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
