# SceneEvents_135

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `HolesInfo[2]`, `HolesInfo[2][*]`, `HolesInfo[3]`, `HolesInfo[3][*]`, `HolesInfo[4]`, `HolesInfo[4][*]`

```python
for s in range(len(CustomLists.HolesInfo[2])):
    if s >= 2 * Holes("CosmoUpgCoded", 0, 0):
        CustomLists.HolesInfo[2][s] = "1200"
e = 0
while e < len(CustomLists.HolesInfo[3]):
    s = e
    e += 1
    if s >= 2 * Holes("CosmoUpgCoded", 1, 0):
        CustomLists.HolesInfo[3][s] = "1200"
e = 0
while e < len(CustomLists.HolesInfo[4]):
    s = e
    e += 1
    if s >= 2 * Holes("CosmoUpgCoded", 2, 0):
        CustomLists.HolesInfo[4][s] = "1200"
r = cache.DNSM
if cache.DNSM.HoleozDNb14 is set:
    s = cache.DNSM
    if cache.DNSM.HoleozDNb14 is set:
        deletes.HoleozDNb14
r = cache.DNSM
if cache.DNSM.HoleozDNb45 is set:
    s = cache.DNSM
    if cache.DNSM.HoleozDNb45 is set:
        deletes.HoleozDNb45
runLater(120, null) given e:
    e = 0
    while e < ceil(save.OptionsListAccount[355]):
        e += 1
        save.DummyNumber5 = 1
        save.DummyText3 = "RupieSlug"
        createRecycledActor(
            getActorType(358),
            randomInt(
                floor(
                    save.NodeX[floor(save.DummyNumber5)] + 50
                ),
                floor(
                    save.NodeLength[floor(save.DummyNumber5)] - 100
                )
            ),
            floor(
                save.NodeY[floor(save.DummyNumber5)] - 39
            ), 0
        )
        getLastCreatedActor().moveToTop()
save.Platforms[0] = 0
save.Platforms[1] = 177
getActor(2).setX(0)
getActor(2).setY(279)
getActor(1).setY(-101)
getActor(3).setAnimation("bonfire")
getActor(3).growTo(2, 2, 0.01, Easing.linear)
save.DummyText = "TrueOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
save.DummyText = "CameraOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
save.SceneEvents_n = "SceneEvents_135"
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
this._LastMap = save.CurrentMap
save.CurrentMap = 216
s = Engine.engine
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
i = floor(save.CurrentMap)
for s in range(i): # walks save.MonstersOnScreen[0..i - 1]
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
this._NumberOfNodes = 2
setValueForScene(
    save.SceneEvents_n, "_NumberOfNodes", this._NumberOfNodes
)
save.ItemGetPixelQueue = []
save.MenuType2TabSelected = 0
save.MenuType2 = 0
setValueForScene(
    save.SceneEvents_n, "_PortalsXY", []
)
this._dummyList = []
this._dummyList.push(905)
this._dummyList.push(297)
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
save.MonsterAlive = []
save.MonsterWillDie = []
save.DamagePixels = []
this._IdlePlatforms = []
this._IdlePlatforms.push(999)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
save.NodeNeighbors = []
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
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
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
e = []
save.NodeNeighborConnectorX = e
this._dummyList = []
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
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 325
save.NodeX[1] = 100
save.NodeX[2] = 0
save.NodeX[3] = 0
save.NodeX[4] = 0
save.NodeX[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeLength[0] = 947
save.NodeLength[1] = 860
save.NodeLength[2] = 0
save.NodeLength[3] = 960
save.NodeLength[4] = 0
save.NodeLength[5] = save.NodeX[5]
save.NodeY[0] = 385
save.NodeY[1] = 885
save.NodeY[2] = -100
save.NodeY[3] = 2500
save.NodeY[4] = 0
save.NodeY[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
this._BabaSpawned = 0
s = cache.DNSM.TotStatMAP
if cache.DNSM.TotStatMAP.Drop_Rarity is set:
    deletes.Drop_Rarity
for s in range(30): # walks save.MonsterAlive[1..30]
    save.dummyMonsterID = s + 1
    save.MonsterWillDie.push(0)
    save.MonsterAlive.push(1)
    save.DummyNumber = 0
    save.dummyMonsterNODE = 3
    if s == 0:
        save.dummyMonsterTYPE = "Motherlode"
        i = getActorType(1)
        temp = save.NodeY[floor(save.dummyMonsterNODE)]
        r = save.MonsterDefinitionsGET
        r = temp - r[save.dummyMonsterTYPE].HeightOfMonster
        o = save.MonsterDefinitionsGET
        createRecycledActor(
            i, 446, r
            + (o[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
        )
    elif s == 1:
        save.dummyMonsterTYPE = "Bug14"
        createRecycledActor(
            getActorType(1), 446,
            save.NodeY[floor(save.dummyMonsterNODE)] - 78, 0
        )
    elif s == 2:
        save.dummyMonsterTYPE = "MotherlodeTREE"
        i = getActorType(1)
        r = save.NodeY[floor(save.dummyMonsterNODE)] - 100
        o = save.MonsterDefinitionsGET
        createRecycledActor(
            i, 446, r
            + (o[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
        )
    elif s == 3:
        save.dummyMonsterTYPE = "MotherlodeFISH"
        createRecycledActor(
            getActorType(1), 454,
            save.NodeY[floor(save.dummyMonsterNODE)] - 78, 0
        )
    elif s < 12:
        save.dummyMonsterTYPE = "caveB"
        i = getActorType(1)
        r = randomInt(130, 830)
        o = save.NodeY[floor(save.dummyMonsterNODE)]
        o -= save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster
        createRecycledActor(
            i, r, o
            + (
                save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster - 50
            ) / 2, 0
        )
    elif s < 20:
        save.dummyMonsterTYPE = "caveC"
        i = getActorType(1)
        r = randomInt(130, 830)
        o = save.NodeY[floor(save.dummyMonsterNODE)]
        o -= save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster
        createRecycledActor(
            i, r, o
            + (
                save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster - 50
            ) / 2, 0
        )
    elif s < 28:
        save.dummyMonsterTYPE = "caveD"
        i = getActorType(1)
        r = randomInt(130, 830)
        o = save.NodeY[floor(save.dummyMonsterNODE)]
        o -= save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster
        createRecycledActor(
            i, r, o
            + (
                save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster - 50
            ) / 2, 0
        )
    else:
        save.dummyMonsterTYPE = "mimicA"
        i = getActorType(1)
        r = randomInt(130, 830)
        o = save.NodeY[floor(save.dummyMonsterNODE)]
        o -= save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster
        createRecycledActor(
            i, r, o
            + (
                save.MonsterDefinitionsGET[save.dummyMonsterTYPE].HeightOfMonster - 50
            ) / 2, 0
        )
    save.MapMonstersList.push(getLastCreatedActor())
    i = save.MonsterHP
    r = save.MonsterDefinitionsGET
    i[s + 1] = r[save.dummyMonsterTYPE].MonsterHPTotal
    save.MonsterAlive[s + 1] = 0
    if save.MonsterRespawnTime[floor(s + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] <= 0:
        save.MonsterAlive[s + 1] = 1
s = cache.DNSM.TotStatMAP
if cache.DNSM.TotStatMAP.Drop_Rarity is set:
    deletes.Drop_Rarity
runLater(50, null) given e:
    e = cache.DNSM.TotStatMAP
    if cache.DNSM.TotStatMAP.Drop_Rarity is set:
        deletee.Drop_Rarity
    for index in range(len(save.MapMonstersList)):
        save.MapMonstersList[index].moveToTop()
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if this._LastMap == 999:
    save.dummyMonsterNODE = 0
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
elif save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] != -1:
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = 150
    Script.engine.moveCamera(480, 1070)
    save.PixelHelperActor[25].ActorEvents_670._TRIGGEREDtext = "b"
    save.PixelHelperActor[25].shout("_customEvent_HoleStuffz")
else:
    save.dummyMonsterNODE = 0
    save.OptionsList[6] = 900
    Script.engine.moveCamera(480, 270)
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
getActor(2).sendToBack()
getActor(1).sendToBack()
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal1)
)
this.addListener(
    getRegion(1).whenMousedOver,
    v(this, this._event_EnterHole)
)
this.addListener(
    getRegion(2).whenMousedOver,
    v(this, this._event_ExitHole)
)
```

**Uses:** `ArbitraryCode`, `Holes`, `NetworkMove`, `ServerName`, `addListener`, `getX`, `growTo`, `indexOf`, `makeAlwaysSimulate`, `moveCamera`, `moveToTop`, `push`, `sendToBack`, `setAnimation`, `setX`, `setY`, `shout`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DummyNumber`, `DummyNumber5`, `DummyText`, `DummyText3`, `FamilyValuesMap`, `GetPlayersUsernames`, `Holes`, `ItemGetPixelQueue`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
