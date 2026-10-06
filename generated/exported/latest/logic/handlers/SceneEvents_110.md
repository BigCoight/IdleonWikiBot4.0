# SceneEvents_110

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `RiftStuff[1]`, `RiftStuff[1][*]`, `RiftStuff[2][*]`, `TaskShopDesc[0][1][11]`

```python
WormholeMob_entry = str(CustomLists.RiftStuff[2 = WormholeMob][floor(RiftStuff("Mob", 0))])
runLater(50, null) given e:
    save.DummyText2 = "convolutedRiftyRifto"
    createRecycledActor(
        getActorType(83), 147, 720, 0
    )
    save.DummyText2 = "lalala"
    save.DummyText3 = "RiftPortal"
    createRecycledActor(
        getActorType(358), 738, 315, 0
    )
    for i in range(floor(len(CustomLists.RiftStuff[1]) / 5)):
        save.DummyText3 = "RiftRock"
        save.DummyNumber3 = i
        createRecycledActor(
            getActorType(358),
            CustomLists.RiftStuff[1][5 * i],
            CustomLists.RiftStuff[1][1 + 5 * i], 0
        )
        save.DummyText3 = "RiftBonus"
        save.DummyNumber3 = i
        createRecycledActor(
            getActorType(358), CustomLists.RiftStuff[1][5 * i]
            + 2, CustomLists.RiftStuff[1][1 + 5 * i] + -50, 0
        )
    if RiftStuff("Task", 0) == 3:
        save.DummyText3 = "RiftBossSpawn"
        CreateMonster(WormholeMob_entry, 2, 1346)
        AddStatusToMonster(
            "StatusSkull0",
            getLastCreatedActor(), 3600000
        )
        save.DummyText3 = "alltheglowingeyes"
        runPeriodically(15000, null) given e:
            for index in range(len(save.MapMonstersList)):
                if save.MapMonstersList[index].ActorEvents_1._SizeMulti == 4.62
                    and save.MonsterHP[floor(save.MapMonstersList[index].ActorEvents_1._MonsterID)] > 0.05:
                    save.MonsterHP[floor(save.MapMonstersList[index].ActorEvents_1._MonsterID)] = save.MapMonstersList[index].ActorEvents_1._MonsterHPtot
ActionBlock("RiftTaskProgress", "reset", 0, 0)
runPeriodically(300000, null):
    ActionBlock("RiftTaskProgress", "reset", 0, 0)
runPeriodically(3600000, null):
    ActionBlock("RiftTaskProgress", "reset", 2, 0)
runLater(20000, null) given e:
    runPeriodically(500, null) given e:
        for index2 in range(len(save.MapMonstersList)):
            if save.MapMonstersList[index2].ActorEvents_1._TempMonster == 0:
                s = save.MonsterDefinitionsGET
                if "a" not in str(s[save.MapMonstersList[index2].ActorEvents_1._MonsterType].SpecialType)
                    and save.MonsterHP[index2] > 0:
                    break
            if index2 == round(len(save.MapMonstersList) - 1):
                ActionBlock("RiftTaskProgress", "name", 4, 0)
save.Platforms[0] = 3
save.Platforms[1] = 143
getActor(1).setX(0)
getActor(1).setY(0)
getActor(2).setX(0)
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
this._SceneEventsn = "SceneEvents_110"
this._PlayerNodeTemp = 0
save.CurrentMap = 166
save.SceneEvents_n = "SceneEvents_110"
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
this._dummyList.push(10)
this._dummyList.push(999)
this._dummyList.push(12)
this._dummyList.push(0)
this._dummyList.push(1)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(10)
this._dummyList.push(999)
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
this._dummyList.push(2)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(5)
this._dummyList.push(7)
this._dummyList.push(8)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
this._dummyList.push(7)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(6)
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(10)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(7)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(8)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(10)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(1)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(1532)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(437)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1532)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(437)
this._dummyList.push(0)
this._dummyList.push(948)
this._dummyList.push(379)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(948)
this._dummyList.push(0)
this._dummyList.push(1236)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(379)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1236)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 1163
save.NodeX[1] = 33
save.NodeX[2] = 1061
save.NodeX[3] = 74
save.NodeX[4] = 1327
save.NodeX[5] = 709
save.NodeX[6] = 1414
save.NodeX[7] = 933
save.NodeX[8] = 329
save.NodeX[9] = 678
save.NodeX[10] = 246
save.NodeX[11] = 64
save.NodeX[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeX[13] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 22
save.NodeLength[0] = 1546
save.NodeLength[1] = 574
save.NodeLength[2] = 1646
save.NodeLength[3] = 963
save.NodeLength[4] = 1447
save.NodeLength[5] = 839
save.NodeLength[6] = 1698
save.NodeLength[7] = 1417
save.NodeLength[8] = 414
save.NodeLength[9] = 1671
save.NodeLength[10] = 331
save.NodeLength[11] = 250
save.NodeLength[12] = save.NodeX[12]
save.NodeLength[13] = save.NodeX[13]
save.NodeY[0] = 269
save.NodeY[1] = 326
save.NodeY[2] = 427
save.NodeY[3] = 488
save.NodeY[4] = 486
save.NodeY[5] = 461
save.NodeY[6] = 540
save.NodeY[7] = 588
save.NodeY[8] = 717
save.NodeY[9] = 757
save.NodeY[10] = 749
save.NodeY[11] = 779
save.NodeY[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
save.NodeY[13] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1] + 77
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
r = MonsterDefinitions.get().riftAll
r.MonsterHPTotal = RiftStuff("mobHP", 0)
r = save.MonsterDefinitionsGET.riftAll
t = RiftStuff("mobRespBase", 0)
    / (
        1
        + (
            Shrine(7 = Undead Shrine)
            + chipBonuses("resp")
            + EtcBonus("47" = % MOB RESPAWN)
            + AchieveStatus(44 = Two-Time Savior)
            + cache.DNSM.StarSigns.MobRespawn
            + CustomLists.TaskShopDesc[0][1][11] * save.Tasks[2][0][1]
        ) / 100
    )
r.RespawnTime = t
for s in range(40): # walks save.MonsterHP[1..40], save.MonsterAlive[1..40]
    save.dummyMonsterID = s + 1
    save.MonsterWillDie.push(0)
    save.MonsterAlive.push(1)
    save.DummyNumber = 0
    if s < 6:
        save.dummyMonsterTYPE = WormholeMob_entry
        save.dummyMonsterNODE = 0
    elif s < 12:
        t = Engine.engine
        save.dummyMonsterTYPE = WormholeMob_entry
        save.dummyMonsterNODE = 2
    elif s < 18:
        t = Engine.engine
        save.dummyMonsterTYPE = WormholeMob_entry
        save.dummyMonsterNODE = 6
    elif s < 25:
        t = Engine.engine
        save.dummyMonsterTYPE = WormholeMob_entry
        save.dummyMonsterNODE = 7
    else:
        t = Engine.engine
        save.dummyMonsterTYPE = WormholeMob_entry
        save.dummyMonsterNODE = 9
    save.DummyText3 = "RiftMonsterz93z"
    t = getActorType(1)
    e = randomInt(
        floor(save.NodeX[floor(save.dummyMonsterNODE)]),
        floor(save.NodeLength[floor(save.dummyMonsterNODE)])
    )
    temp = save.NodeY[floor(save.dummyMonsterNODE)]
    r = save.MonsterDefinitionsGET
    r = temp - r[save.dummyMonsterTYPE].HeightOfMonster
    o = save.MonsterDefinitionsGET
    createRecycledActor(
        t, e, r
        + (o[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
    )
    save.DummyText3 = "lololzz"
    save.MapMonstersList.push(getLastCreatedActor())
    save.MonsterHP[s + 1] = RiftStuff("mobHP", 0)
    save.MonsterAlive[s + 1] = 0
    if save.MonsterRespawnTime[floor(s + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] <= 0:
        save.MonsterAlive[s + 1] = 1
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if this._LastMap == 161:
    this._Ycamera = getSceneHeight() - 270
    this._Xcamera = 480
    Script.engine.moveCamera(
        480,
        getSceneHeight() - 270
    )
    save.dummyMonsterNODE = 11
    save.OptionsList[6] = 192
else:
    this._Ycamera = 530
    this._Xcamera = 407
    Script.engine.moveCamera(530, 407)
    save.dummyMonsterNODE = 3
    save.OptionsList[6] = 530
save.OptionsList[6] -= 24
r = save.PlayerMoveMaps[2]
o = str(save.UserInfo[0])
r[o] = save.dummyMonsterNODE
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
o = str(save.UserInfo[0])
r[o] = getLastCreatedActor()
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
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getExternalImage("PortalArrow4.png"))))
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
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getExternalImage("PortalArrow4.png"))))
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
```

**Uses:** `AchieveStatus`, `ActionBlock`, `AddStatusToMonster`, `ArbitraryCode`, `CreateMonster`, `EtcBonus`, `NetworkMove`, `RiftStuff`, `ServerName`, `Shrine`, `chipBonuses`, `getX`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setX`, `setY`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DummyNumber`, `DummyNumber3`, `DummyText`, `DummyText2`, `DummyText3`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `Tasks`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
