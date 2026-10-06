# SceneEvents_136

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `BossDetails[2][*]`

```python
save.BossHP = Thingies("Boss6HP", 0, 0)
t = save.MonsterDefinitionsGET.EfauntArm
t.Defence = save.BossInfo[4][2]
t = save.MonsterDefinitionsGET.BossPart
t.Defence = save.BossInfo[4][2]
for t in range(100):
    runLater(1000 * (0.1 + 0.1 * t), null) given e:
        e = save.MonsterDefinitionsGET.EfauntArm
        e.Defence = save.BossInfo[4][2]
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[4][2]
this._STUFF = []
this._STUFF.push(0)
this._STUFF.push(0)
save.Tasks[1][3][6]
this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(0)
if save.Tasks[1][3][6] > 2.5:
    this._STUFF.push(5)
else:
    this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(null)
this._STUFF.push(0)
this._STUFF.push(0)
runPeriodically(1000, null):
    this._STUFF[10] -= 1
this._STUFF.push(0)
runLater(20, null) given t:
    this._STUFF[1] = addImgInst("Boss6.png")
    if Engine.SCALE == 1:
        attachImageToActor(
            this._STUFF[1],
            save.OriginPixelActor[6], 802, 475, 2
        )
    else:
        attachImageToActor(
            this._STUFF[1],
            save.OriginPixelActor[6], 878, 552, 2
        )
    GrowImgInstREAL(this._STUFF[1], 1, 1, 1, "OriginBotCenter")
    AdjustImgInst("width", this._STUFF[1], 210)
    AdjustImgInst("height", this._STUFF[1], 210)
    GrowImgInstREAL(this._STUFF[1], 214.20000000000002, 205.8, 2.5, "Normal Out")
    runLater(2300, null):
        GrowImgInstREAL(this._STUFF[1], 207.9, 212.10000000000002, 1, "none")
    runPeriodically(3700, null) given t:
        if save.BossHP > 0.5 and this._STUFF[9] == 0:
            GrowImgInstREAL(this._STUFF[1], 214.20000000000002, 205.8, 2.5, "Normal Out")
        runLater(2500, null):
            if save.BossHP > 0.5 and this._STUFF[9] == 0:
                GrowImgInstREAL(this._STUFF[1], 207.9, 212.10000000000002, 1.15, "none")
runLater(3000, null) given t:
    this._customEvent_AttackBoss()
    runPeriodically(17000, null):
        this._customEvent_AttackBoss()
save.KillsLeft2Advance[114][0] = 1
save.Platforms[0] = 2
save.Platforms[1] = 178
getActor(1).setX(0)
getActor(1).setY(0)
getActor(2).setY(-53)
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
this._SceneEventsn = "SceneEvents_136"
this._PlayerNodeTemp = 0
this._FadeRockWall = 0
this._CastBlock = 0
save.CurrentMap = 266
save.SceneEvents_n = "SceneEvents_136"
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
this._NumberOfNodes = 5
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
this._dummyList.push(6)
this._dummyList.push(580)
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(0)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
createRecycledActor(
    getActorType(29), 0, 0, 0
)
setValueForScene(
    save.SceneEvents_n, "_MonsterHPtotal",
    save.PixelHelperActor[0].ActorEvents_29._MonsterHPtotal
)
this._HeightofMonster = save.PixelHelperActor[0].ActorEvents_29._HeightofMonster
this._HProcksUsed = 0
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
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(2)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(5)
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
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(595)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(595)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._CustomNumbList = []
this._CustomNumbList.push(0)
save.NodeX[0] = 260
save.NodeX[1] = 415
save.NodeX[2] = 123
save.NodeX[3] = 241
save.NodeX[4] = 5
save.NodeX[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeLength[0] = 420
save.NodeLength[1] = 719
save.NodeLength[2] = 243
save.NodeLength[3] = 670
save.NodeLength[4] = 722
save.NodeLength[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeY[0] = 428
save.NodeY[1] = 458
save.NodeY[2] = 566
save.NodeY[3] = 597
save.NodeY[4] = 655
save.NodeY[5] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
runLater(40, null):
    CreateMonster("BossPart", 1, 715)
    CreateMonster("BossPart", 4, 750)
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
Script.engine.moveCamera(this._Xcamera, this._Ycamera)
save.dummyMonsterNODE = 4
save.OptionsList[6] = this._Xcamera
save.OptionsList[6] -= 24
t = save.PlayerMoveMaps[2]
s = str(save.UserInfo[0])
t[s] = save.dummyMonsterNODE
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
t = save.OtherPlayers
s = str(save.UserInfo[0])
t[s] = getLastCreatedActor()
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
this._OffscreenPortals.push(addImgInst("PortalArrow1.png"))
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
getActor(1).sendToBack()
getActor(2).sendToBack()
t = cache.DNSM
t.BossDmgValuesZ = CustomLists.BossDetails[2][round(4 + save.BossInfo[2][0])]
this._PossibleAttacks = []
this._PossibleAttacks.push(0)
this._PossibleAttacks.push(1)
this._PossibleAttacks.push(2)
this._PossibleAttacks.push(3)
this._PossibleAttacks.push(4)
this._PossibleAttacks.push(5)
this._PossibleAttacks.push(8)
this._PossibleAttacks.push(9)
this._DeadDialogue = []
this._DeadDialogue.push("You_win..._this_time...")
this._DeadDialogue.push("See_you_tomorrow._And_the_next_day,_and_the_next_day...")
this._DeadDialogue.push("Today_is_yours,_tomorrow_is_mine...")
this._DeadDialogue.push("Down_I_go...")
this._DeadDialogue.push("I'm_down,_but_never_out...")
this._DeadDialogue.push("You_won_the_battle,_but_not_the_war...")
this._DeadDialogue.push("I'll_only_get_stronger_with_each_defeat...")
this._DeadDialogue.push("This_isn't_the_last_time_we_will_meet...")
this._DeadDialogue.push("Enjoy_this_victory._One_day,_I_won't_go_down_so_easily...")
this._DeadDialogue.push("I_knew_I_recognizd_your_power_before...")
this._DeadDialogue.push("When_you_win,_you_learn_nothing...")
this._DeadDialogue.push("Hmmf._If_I_can't_stop_you,_perhaps_the_depths_will_drown_you_out...")
this._DeadDialogue.push("Is_this_all_I_am?_A_barrier_between_you_and_your_lust_for_bonuses...")
this._DeadDialogue.push("This_showdown_is_yours._The_next_one_will_be_mine...")
this._DeadDialogue.push("Well_fought,_I_thought_I_had_you_this_time...")
this._DeadDialogue.push("You'll_quit_eventually,_but_I_never_will...")
this._DeadDialogue.push("One_day_you'll_fight_me_for_the_last_time,_and_we_won't_even_know_it...")
this._DeadDialogue.push("Such_strength,_I'll_keep_that_in_mind_for_next_time...")
this._DeadDialogue.push("How_could_this_be?_The_Emperor..._falling_to_a_mere_peon...?")
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal1)
)
runPeriodically(
    250,
    v(this, this._event_EveryNsecs), null
)
```

**Uses:** `AdjustImgInst`, `ArbitraryCode`, `CreateMonster`, `GrowImgInstREAL`, `NetworkMove`, `ServerName`, `Thingies`, `_customEvent_AttackBoss`, `addImgInst`, `addListener`, `getX`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setX`, `setY`, `v`  
**Reads:** `BossHP`, `BossInfo`, `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DummyNumber`, `DummyText`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `Tasks`, `UserInfo`, `dummyActor`, `dummyMonsterNODE`  
