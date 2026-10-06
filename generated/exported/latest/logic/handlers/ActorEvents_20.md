# ActorEvents_20

8 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Die](#_event_die)
- [_event_FindNewNode](#_event_findnewnode)
- [_event_JumpingS3NPC](#_event_jumpings3npc)
- [_event_Movement](#_event_movement)
- [_event_Results](#_event_results)
- [_event_StopMoving](#_event_stopmoving)
- [_event_TakeDamage](#_event_takedamage)
- [init](#init)

---

### _event_Die

**Inputs:** `e`

**Tables:** `MapName[*]`

```python
ItemDefinitionsGET_entry = save.ItemDefinitionsGET[str(this._PlayerEquipmentOrder[0][1])]
i = this
if this.wrapper.enabled and "PlayerSelect" != getCurrentSceneName():
    if this._PlayerID == save.UserInfo[0]:
        if save.PlayerHP <= 0 and save.PlayerMoveMaps[0][this._PlayerID] != 7:
            this._Pinfo[0] = 1
            if save.CurrentMap < 20 or save.CurrentMap > 23:
                save.displayData.P0 = 1
                FirebaseStorage.setPlayerStatic(save.displayData)
            if save.MenuType2 != 63 and save.MenuType2 != 87:
                save.MenuType = 0
                save.MenuType2 = 0
            save.TakeDmgTimer = 0
            save.AttackSelected = -1
            this.actor.set_alpha(1)
            this.actor.setXVelocity(0)
            this.actor.setYVelocity(0)
            this.actor.setY(
                save.NodeY[floor(this._PlayerNode)] - 49
            )
            this.actor.setAnimation("Da")
            save.PlayerMoveMaps[0][this._PlayerID] = 7
            clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
            clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
            clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
            clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
            clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
            n = CustomMaps.NoReviveScreens
            s = str(save.CurrentMap)
            if s in CustomMaps.NoReviveScreens:
                runLater(2000, this.actor) given e:
                    runLater(1100, i.actor) given e:
                        save.PlayerHP = PlayerHPmax()
                    e = GameModel.get().scenes
                    e = e[getIDForScene(str(CustomLists.MapName[floor(save.PreviousMap)]))].getID()
                    n = 0
                    t = 0
                    s = 0
                    if null == s:
                        s = 0
                    if null == n:
                        n = 0
                    if null == t:
                        t = 0
                    s = 0
                    n = 0
                    t = 0
                    if null == n:
                        n = 0
                    if null == t:
                        t = 0
                    switchScene(
                        e,
                        createFadeOut(1.2, t << 16 | n << 8 | s),
                        createFadeIn(0.6, t << 16 | n << 8 | s)
                    )
            else:
                if save.RespawnTime <= 0:
                    save.RespawnTime = AutoRespawnTime() + 1
                if save.CurrentMap >= 20 and save.CurrentMap <= 23:
                    runLater(3000, this.actor) given e:
                        t = 0
                        e = 0
                        i = 0
                        if null == i:
                            i = 0
                        if null == t:
                            t = 0
                        if null == e:
                            e = 0
                        n = createFadeOut(2, e << 16 | t << 8 | i)
                        i = 0
                        t = 0
                        e = 0
                        if null == t:
                            t = 0
                        if null == e:
                            e = 0
                        reloadCurrentScene(
                            n,
                            createFadeIn(0.8, e << 16 | t << 8 | i)
                        )
        elif this._Pinfo[0] != 0 or save.displayData.P0 > 899:
            if not ("0" != this.actor.getAnimation()
                and "Za" != this.actor.getAnimation()
                and "1" != this.actor.getAnimation()
                and "3" != this.actor.getAnimation()
                and "4" != this.actor.getAnimation()):
                this._Pinfo[0] = 0
                if save.CurrentMap < 20 or save.CurrentMap > 23:
                    if save.displayData.P0 < 900 or "Za" != this.actor.getAnimation():
                        save.displayData.P0 = 0
                    FirebaseStorage.setPlayerStatic(save.displayData)
    elif this._Pinfo[0] > 899
        and ("0" == this.actor.getAnimation() or "1" == this.actor.getAnimation() and this.actor.getXVelocity() == 0):
        this.actor.setAnimation("Za")
        save.PlayerMoveMaps[0][this._PlayerID] = 1
        save.PlayerMoveMaps[2][this._PlayerID] = this._PlayerNode
        n = save.PlayerMoveMaps[3]
        s = this._PlayerID
        n[s] = []
    elif this._Pinfo[0] == 1 and "Da" != this.actor.getAnimation():
        this.actor.set_alpha(1)
        this.actor.setXVelocity(0)
        this.actor.setYVelocity(0)
        this.actor.setY(
            save.NodeY[floor(this._PlayerNode)] - 49
        )
        this.actor.setAnimation("Da")
        save.PlayerMoveMaps[0][this._PlayerID] = 7
    elif this._Pinfo[0] != 1 and "Da" == this.actor.getAnimation():
        this.actor.growTo(0, 0, 0.25, Easing.linear)
        runLater(270, this.actor):
            i.actor.setAnimation("0")
            i.actor.growTo(round(2 * i._PlayerDirection - 1)
              * round(i._PlayerSize) / 100, round(i._PlayerSize)
              / 100, 0.2, Easing.linear)
            save.PlayerMoveMaps[0][i._PlayerID] = 1
    elif this._Pinfo[0] != 0:
        if this._Pinfo[0] != 1 and this._Pinfo[0] != 2:
            if this.actor.getAnimation() != str(this._Pinfo[0])
                and this.actor.getXVelocity() == 0
                and this.actor.getYVelocity() == 0
                and "3" != this.actor.getAnimation()
                and save.CurrentMap % 50 != 0:
                this.actor.setAnimation(str(this._Pinfo[0]))
        elif this._Pinfo[0] == 2
            and this.actor.getAnimation() != str(this._Pinfo[0])
            and this.actor.getXVelocity() == 0
            and this.actor.getYVelocity() == 0
            and "3" != this.actor.getAnimation()
            and save.CurrentMap % 50 != 0:
            if "SPEAR" == ItemDefinitionsGET_entry.Type:
                this.actor.setAnimation("2a")
            elif "BOW" == ItemDefinitionsGET_entry.Type:
                this.actor.setAnimation("2b")
            elif "WAND" == ItemDefinitionsGET_entry.Type:
                this.actor.setAnimation("2c")
            else:
                this.actor.setAnimation("2_")
```

**Uses:** `AutoRespawnTime`, `PlayerHPmax`, `getAnimation`, `getID`, `getValue`, `getXVelocity`, `getYVelocity`, `growTo`, `setAnimation`, `setXVelocity`, `setY`, `setYVelocity`, `set_alpha`  
**Reads:** `AttackSelected`, `CurrentMap`, `CustomLists`, `CustomMaps`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `NodeY`, `PixelHelperActor`, `PlayerHP`, `PlayerMoveMaps`, `PreviousMap`, `RespawnTime`, `TakeDmgTimer`, `UserInfo`, `displayData`  

### _event_FindNewNode

**Inputs:** `e`

**Tables:** `MapType[0]`

```python
if this.wrapper.enabled
    and this._PlayerID == save.UserInfo[0]
    and "PlayerSelect" != getCurrentSceneName()
    and save.PlayerMoveMaps[0][this._PlayerID] != 2
    and this._NodeChangesPerSec < 4
    and save.CurrentMap not in CustomLists.MapType[0]:
    this._DummyDistanceBEST = 50000000
    if null != this._TargetEnemy
        and "Tree" in this._TargetEnemy.ActorEvents_1._MonsterType:
        this._DummyDistanceBEST = 0
    if this._DummyDistanceBEST != 0:
        for index in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)], save.MonsterWillDie[1..len(save.MapMonstersList)]
            if save.MonsterAlive[index + 1] == 1
                and save.MonsterWillDie[index + 1] == 0:
                if save.MapMonstersList[index].ActorEvents_1._PetStatus == 0:
                    e = save.MonsterDefinitionsGET
                    temp = "Monster" == e[save.MapMonstersList[index].ActorEvents_1._MonsterType].Type
                        and "Nest" not in save.MapMonstersList[index].ActorEvents_1._MonsterType
                else:
                    temp = false
                if temp and save.PlayerAutoMoveTOGGLE == 1:
                    this._DummyDistance = pow(this.actor.getXCenter()
                      - (save.MapMonstersList[index].getX()
                      + save.MapMonstersList[index].ActorEvents_1._Monster0ffsetX), 2)
                      + pow(1.5 * (this.actor.getYCenter()
                      - (save.MapMonstersList[index].getY()
                      + save.MapMonstersList[index].ActorEvents_1._Monster0ffsetY)), 2)
                    if this._DummyDistance < this._DummyDistanceBEST
                        and not (save.CurrentMap == 216 and save.MapMonstersList[index].ActorEvents_1._MonsterNODE == 3 or save.Lv0[0] < 50 and save.CurrentMap == 16 and save.MapMonstersList[index].ActorEvents_1._MonsterNODE == 3):
                        this._DummyDistanceBEST = this._DummyDistance
                        this._TargetEnemy = save.MapMonstersList[index]
        if this._DummyDistanceBEST != 50000000
            and save.PlayerMoveMaps[1][this._PlayerID] == 1:
            e = save.PlayerMoveMaps[2]
            r = this._PlayerID
            e[r] = this._TargetEnemy.ActorEvents_1._MonsterNODE
            if this._TargetEnemyTEMP != this._TargetEnemy
                and (this._TargetEnemyTEMP = this._TargetEnemy, this._NodeChangesPerSec += 1, save.CurrentMap < 20 or save.CurrentMap > 23):
                e = save.OtherPlayers
                temp = e[str(save.UserInfo[0])].getX()
                e = save.OtherPlayers
                NetworkMove(
                    temp,
                    round(e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode),
                    this._TargetEnemy.getX(),
                    round(save.PlayerMoveMaps[2][this._PlayerID])
                )
            if this._PlayerNode == save.PlayerMoveMaps[2][this._PlayerID]
                and save.PlayerMoveMaps[0][this._PlayerID] == 0:
                save.PlayerMoveMaps[0][this._PlayerID] = 1
```

**Uses:** `NetworkMove`, `getX`, `getXCenter`, `getY`, `getYCenter`  
**Reads:** `CurrentMap`, `CustomLists`, `Lv0`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterWillDie`, `OtherPlayers`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `UserInfo`  

### _event_JumpingS3NPC

**Inputs:** `e`

**Tables:** `ColosseumInfo`, `ColosseumInfo[*][0]`, `ColosseumInfo[*][1]`

```python
if this.wrapper.enabled:
    if save.PlayerMoveMaps[0][this._PlayerID] == 3:
        if this.actor.getY() - (save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])] - 49) > 0
            and this.actor.getYVelocity() > 0:
            this.actor.setAnimation("1")
            this.actor.setYVelocity(0)
            this.actor.setXVelocity(0)
            this.actor.setY(
                save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]
                  - 49
            )
            this._PlayerNode = save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
            save.PlayerMoveMaps[0][this._PlayerID] = 1
            save.PlayerMoveMaps[3][this._PlayerID].splice(0, 1)
        else:
            this.actor.setYVelocity(
                this.actor.getYVelocity() + 0.9
                * pow(2 * pow(PlayerSPDname(this._PlayerID) / 13, 0.3), 2)
            )
    elif save.PlayerMoveMaps[0][this._PlayerID] == 4:
        if this.actor.getY() - (save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])] - 49) > 0
            and this.actor.getYVelocity() > 0
            or this.actor.getY() - (save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])] - 49) < 0
            and this.actor.getYVelocity() < 0:
            this.actor.setAnimation("1")
            this.actor.setYVelocity(0)
            this.actor.setXVelocity(0)
            this.actor.setY(
                save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]
                  - 49
            )
            this._PlayerNode = save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
            save.PlayerMoveMaps[0][this._PlayerID] = 1
            save.PlayerMoveMaps[3][this._PlayerID].splice(0, 1)
    elif this.actor.getYVelocity() != 0 and save.CurrentMap != 23:
        this.actor.setAnimation("1")
        this.actor.setYVelocity(0)
        this.actor.setXVelocity(0)
        this.actor.setY(
            save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]
              - 49
        )
        this._PlayerNode = save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
        save.PlayerMoveMaps[0][this._PlayerID] = 1
        save.PlayerMoveMaps[3][this._PlayerID].splice(0, 1)
    if save.PlayerMoveMaps[0][this._PlayerID] == 6:
        if this._PlayerID == save.UserInfo[0]
            and save.NodeX[floor(this._PlayerNode)] != save.NodeLength[floor(this._PlayerNode)]
            and save.PortalSelectedArrow != 2:
            save.PortalSelectedArrow = -1
        this._PlayerNode = save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
        this.actor.setXVelocity(0)
        this.actor.setAnimation("0")
        save.PlayerMoveMaps[1][this._PlayerID] = 2
        save.PlayerMoveMaps[0][this._PlayerID] = 1
        save.PlayerMoveMaps[3][this._PlayerID].splice(0, 1)
        if this._PlayerID == save.UserInfo[0]:
            i = len(CustomLists.ColosseumInfo)
            for s in range(i):
                if save.CurrentMap == CustomLists.ColosseumInfo[s][0]
                    and this._PlayerNode == CustomLists.ColosseumInfo[s][1]:
                    save.MenuType = 0
                    save.MenuType2 = 18
                    save.MenuType2TabSelected = 0
            if save.CurrentMap == 6:
                save.MenuType = 1
                save.MenuType2 = 1
                save.MenuType2TabSelected = 0
            elif save.CurrentMap == 12:
                save.MenuType = 1
                save.MenuType2 = 1
                save.MenuType2TabSelected = 0
            elif save.CurrentMap == 27:
                if this._PlayerNode == 12:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 13:
                    if save.InventorySelected > 3:
                        save.InventorySelected = 0
                    save.MenuType = 0.2
                    save.MenuType2 = 5
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 14:
                    save.MenuType = 0
                    save.MenuType2 = 16
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 39:
                if this._PlayerNode == 4:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 70:
                if this._PlayerNode == 7:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 65:
                if this._PlayerNode == 6:
                    save.MenuType = 0
                    save.MenuType2 = 16
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 113:
                if this._PlayerNode == 12:
                    save.MenuType = 0
                    save.MenuType2 = 16
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 163:
                if this._PlayerNode == 10:
                    save.MenuType = 0
                    save.MenuType2 = 16
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 211:
                if this._PlayerNode == 12:
                    save.MenuType = 0
                    save.MenuType2 = 16
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 264:
                if this._PlayerNode == 9:
                    save.MenuType = 0
                    save.MenuType2 = 78
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 118:
                if this._PlayerNode == 4:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 31:
                if this._PlayerNode == 8:
                    save.MenuType = 0
                    save.MenuType2 = 24
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 22:
                save.MenuType = 0
                save.MenuType2 = 0
                save.MenuType2TabSelected = 0
                this.actor.disableActorDrawing()
                save.PixelHelperActor[10].ActorEvents_112._HiddenStatus = 2
                save.dummyDisplayPopup = "Jump"
                createRecycledActor(
                    getActorType(53), 141, 288, 0
                )
                save.dummyDisplayPopup = "null"
                runLater(6300, this.actor) given e:
                    e = GameModel.get().scenes[23].getID()
                    t = 0
                    i = 0
                    n = 0
                    if null == n:
                        n = 0
                    if null == i:
                        i = 0
                    if null == t:
                        t = 0
                    a = createFadeOut(1, t << 16 | i << 8 | n)
                    n = 0
                    i = 0
                    t = 0
                    if null == i:
                        i = 0
                    if null == t:
                        t = 0
                    switchScene(
                        e, a,
                        createFadeIn(0.2, t << 16 | i << 8 | n)
                    )
            elif save.CurrentMap == 21:
                if this._PlayerNode == 6:
                    save.MenuType = 0.1
                    save.MenuType2 = 2
                    save.MenuType2TabSelected = 0
                    if Script.engine.SceneEvents_21._DummyDistanceBEST == 1:
                        Script.engine.SceneEvents_21._DummyDistanceBEST = 2
            elif save.CurrentMap == 0:
                if this._PlayerNode == 9:
                    save.MenuType = 1
                    save.MenuType2 = 1
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 10:
                    save.MenuType = 0.1
                    save.MenuType2 = 2
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 13:
                    save.MenuType = 1
                    save.MenuType2 = 3
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 18:
                    save.MenuType = 0
                    save.MenuType2 = 23
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 17:
                    save.MenuType = 1
                    save.MenuType2 = 14
                    save.MenuType2TabSelected = 0
                    for index in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1], save.ItemMap[0..floor(save.InventorySlotsOwned) - 1]
                        r = save.ItemDefinitionsGET
                        temp = str(save.InventoryOrder[index])
                        if "aStamp" == r[temp].typeGen:
                            r = Engine.engine
                            temp = save.ItemDefinitionsGET
                            save.DummyNumber4 = temp[str(save.InventoryOrder[index])].ID
                            if save.StampLevelMAX[floor(save.DummyNumber4 / 1000)][floor(save.DummyNumber4 - 1000 * floor(save.DummyNumber4 / 1000))] == 0:
                                save.StampLevelMAX[floor(save.DummyNumber4
                                  / 1000)][floor(save.DummyNumber4
                                  - 1000 * floor(save.DummyNumber4
                                  / 1000))] = StampDetails(save.DummyNumber4)[4]
                                save.InventoryOrder[index] = "Blank"
                                save.ItemQuantity[index] = 0
                                save.ItemMap[index] = new StringMap()
                if this._PlayerNode == 14:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 16:
                    if save.QuestComplete.Scripticus13 == 0:
                        save.QuestStatus.Scripticus13[1] = 1
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 50:
                if this._PlayerNode == 14:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 12:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 7:
                    if save.InventorySelected > 3:
                        save.InventorySelected = 0
                    save.MenuType = 0.2
                    save.MenuType2 = 5
                    save.MenuType2TabSelected = 0
                    UnlockHint(1, 3)
                if this._PlayerNode == 9:
                    save.MenuType = 0
                    save.MenuType2 = 23
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 8:
                    save.MenuType = 1
                    save.MenuType2 = 20
                    save.MenuType2TabSelected = 0
                    UnlockHint(1, 2)
                elif this._PlayerNode == 10:
                    save.MenuType = 0.78
                    save.MenuType2 = 21
                    save.MenuType2TabSelected = 0
                    UnlockHint(1, 5)
                    UnlockHint(1, 6)
            elif save.CurrentMap == 100:
                if this._PlayerNode == 11:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 12:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 13:
                    save.MenuType = 0
                    save.MenuType2 = 23
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 14:
                    save.MenuType = 0
                    save.MenuType2 = 26
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 15:
                    save.MenuType = 0
                    save.MenuType2 = 27
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 16:
                    save.MenuType = 0
                    save.MenuType2 = 28
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 17:
                    save.MenuType = 0
                    save.MenuType2 = 30
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 18:
                    save.MenuType = 0
                    save.MenuType2 = 31
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 19:
                    save.MenuType = 0
                    save.MenuType2 = 33
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 20:
                    save.MenuType = 0
                    save.MenuType2 = 34
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 22:
                    save.MenuType = 0
                    save.MenuType2 = 41
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 23:
                    save.MenuType = 0
                    save.MenuType2 = 42
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 150:
                if this._PlayerNode == 13:
                    UnlockHint(3, 2)
                    save.MenuType = 0
                    save.MenuType2 = 37
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 14:
                    save.MenuType = 0
                    save.MenuType2 = 39
                    save.MenuType2TabSelected = 0
                    UnlockHint(3, 6)
                if this._PlayerNode == 15:
                    UnlockHint(3, 3)
                    save.MenuType = 0
                    save.MenuType2 = 38
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 16:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 18:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 19:
                    save.MenuType = 0
                    save.MenuType2 = 23
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 200:
                if this._PlayerNode == 17:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
                if not (this._PlayerNode != 18 or isTransitioning()):
                    save.MenuType = 0
                    save.MenuType2 = 44
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 19:
                    save.MenuType = 0
                    save.MenuType2 = 45
                    save.MenuType2TabSelected = 0
                if this._PlayerNode == 20:
                    save.MenuType = 0
                    save.MenuType2 = 46
                    save.MenuType2TabSelected = 0
                    this.actor.setAnimation("9")
                    this._PlayerDirection = 1
                    if "Lava_Flame2" == this._PlayerID:
                        this.actor.growTo(4, 4, 0.01, Easing.linear)
                    else:
                        this.actor.growTo(round(this._PlayerSize)
                          / 100, round(this._PlayerSize)
                          / 100, 0.01, Easing.linear)
                    this.actor.setX(425)
                elif this._PlayerNode == 22:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 23:
                    save.MenuType = 0
                    save.MenuType2 = 23
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 250:
                if this._PlayerNode == 18:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 17:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 15:
                    save.MenuType = 0
                    save.MenuType2 = 54
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 16:
                    save.MenuType = 0
                    save.MenuType2 = 55
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 19:
                    save.MenuType = 0
                    save.MenuType2 = 56
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 20:
                    save.MenuType = 0
                    save.MenuType2 = 57
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 300:
                if this._PlayerNode == 16:
                    save.MenuType = 1
                    save.MenuType2 = 6
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 15:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 17:
                    save.MenuType = 0
                    save.MenuType2 = 82
                    save.MenuType2TabSelected = 0
                elif this._PlayerNode == 18:
                    save.MenuType = 0
                    save.MenuType2 = 91
                    save.MenuType2TabSelected = 0
            elif save.CurrentMap == 318:
                if this._PlayerNode == 0:
                    save.MenuType = 0
                    save.MenuType2 = 102
                    save.MenuType2TabSelected = 0
            elif save.NONdummies[58] == 3
                and save.CurrentMap == 72
                and this._PlayerNode == 1
                or save.CurrentMap == 61
                and this._PlayerNode == 2
                or save.CurrentMap == 54
                and this._PlayerNode == 8
                or save.CurrentMap == 55
                and this._PlayerNode == 11:
                save.MenuType = 0
                save.MenuType2 = 19
                save.MenuType2TabSelected = 0
            elif save.CurrentMap == 55 and this._PlayerNode == 12:
                save.MenuType = 1
                save.MenuType2 = 4
                save.MenuType2TabSelected = 0
```

**Uses:** `PlayerSPDname`, `StampDetails`, `UnlockHint`, `disableActorDrawing`, `getID`, `getY`, `getYVelocity`, `growTo`, `setAnimation`, `setX`, `setXVelocity`, `setY`, `setYVelocity`, `splice`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber4`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `NONdummies`, `NodeLength`, `NodeNeighbors`, `NodeX`, `NodeY`, `PixelHelperActor`, `PlayerMoveMaps`, `PortalSelectedArrow`, `QuestComplete`, `QuestStatus`, `StampLevelMAX`, `UserInfo`, `dummyDisplayPopup`  

### _event_Movement

**Inputs:** `e`

**Tables:** `MapName[*]`, `MapType[0]`, `SceneTransitions`, `SceneTransitions[*]`, `SceneTransitions[*][*][0]`, `SceneTransitions[*][*][1]`

```python
OtherPlayers_entry = save.OtherPlayers[this._PlayerID]
NodeY_entry = save.NodeY[floor(this._PlayerNode)]
NodeX_entry = save.NodeX[floor(this._PlayerNode)]
if this.wrapper.enabled
    and "PlayerSelect" != getCurrentSceneName()
    and "Da" != this.actor.getAnimation():
    growTo_value = this.actor.growTo(round(-1 * this._PlayerSize)
      / 100, round(this._PlayerSize)
      / 100, 0.01, Easing.linear)
    growTo_value2 = this.actor.growTo(round(this._PlayerSize)
      / 100, round(this._PlayerSize)
      / 100, 0.01, Easing.linear)
    _PlayerID_value = "Lava_Flame2" == this._PlayerID
    if this._PlayerNode != save.PlayerMoveMaps[2][this._PlayerID]:
        if not (save.PlayerMoveMaps[0][this._PlayerID] != 0 and save.PlayerMoveMaps[0][this._PlayerID] != 1 and save.PlayerMoveMaps[0][this._PlayerID] != 5 or save.PlayerMoveMaps[0][this._PlayerID] != 0 and save.PlayerMoveMaps[0][this._PlayerID] != 1 and save.PlayerMoveMaps[0][this._PlayerID] != 2 and save.PlayerMoveMaps[0][this._PlayerID] != 5)
            and save.PlayerMoveMaps[2][this._PlayerID] <= round(len(save.NodeNeighbors) - 1)
            and this._PlayerNode <= round(len(save.NodeNeighbors) - 1)
            and save.PlayerMoveMaps[2][this._PlayerID] >= 0
            and this._PlayerNode >= 0:
            save.PlayerMoveMaps[0][this._PlayerID] = 0
            e = save.PlayerMoveMaps[3]
            i = this._PlayerID
            e[i] = Pathfinder(this._PlayerNode, save.PlayerMoveMaps[2][this._PlayerID])
    else:
        this._NodeChangesPerSec = 0
        if save.CurrentMap in CustomLists.MapType[0]
            or save.PlayerMoveMaps[1][this._PlayerID] == 2
            or this._PlayerID != save.UserInfo[0]:
            if not (save.PlayerMoveMaps[0][this._PlayerID] != 0
                and save.PlayerMoveMaps[0][this._PlayerID] != 1
                and save.PlayerMoveMaps[0][this._PlayerID] != 2
                and save.PlayerMoveMaps[0][this._PlayerID] != 5):
                if save.PlayerMoveMaps[1][this._PlayerID] == 0
                    and save.PlayerAutoMoveTOGGLE == 1:
                    save.PlayerMoveMaps[0][this._PlayerID] = 1
                if this.actor.getXCenter() < min(this._MouseClickX - 15 * min(2, PlayerSPDname(this._PlayerID) / 13), save.NodeLength[floor(this._PlayerNode)] - 15 * min(2, PlayerSPDname(this._PlayerID) / 13)):
                    this._PlayerDirection = 1
                    this.actor.setAnimation("1")
                    if _PlayerID_value:
                        this.actor.growTo(4, 4, 0.01, Easing.linear)
                    else:
                        growTo_value2
                    this.actor.setXVelocity(PlayerSPDname(this._PlayerID))
                elif this.actor.getXCenter() > max(this._MouseClickX + 15 * min(2, PlayerSPDname(this._PlayerID) / 13), NodeX_entry + 15 * min(2, PlayerSPDname(this._PlayerID) / 13)):
                    this._PlayerDirection = 0
                    this.actor.setAnimation("1")
                    if _PlayerID_value:
                        this.actor.growTo(-4, 4, 0.01, Easing.linear)
                    else:
                        growTo_value
                    this.actor.setXVelocity(
                        -1
                        * PlayerSPDname(this._PlayerID)
                    )
                else:
                    this.actor.setXVelocity(0)
                    if "0" != this.actor.getAnimation()
                        and "Za" != this.actor.getAnimation()
                        and "9" != this.actor.getAnimation():
                        if this._PlayerID == save.UserInfo[0]
                            and (save.CurrentMap < 20 or save.CurrentMap > 23):
                            NetworkMove(
                                OtherPlayers_entry.getX(), round(OtherPlayers_entry.ActorEvents_20._PlayerNode), this._MouseClickX, round(OtherPlayers_entry.ActorEvents_20._PlayerNode)
                            )
                        if not (this._Pinfo[0] != 0 and save.CurrentMap % 50 != 0):
                            this.actor.setAnimation("0")
        elif save.PlayerAutoMoveTOGGLE == 1:
            save.PlayerMoveMaps[1][this._PlayerID] = 1
    if (save.PlayerMoveMaps[0][this._PlayerID] == 0 or save.PlayerMoveMaps[0][this._PlayerID] == 5)
        and null != save.PlayerMoveMaps[3][this._PlayerID]
        and save.PlayerMoveMaps[2][this._PlayerID] <= round(len(save.NodeNeighbors) - 1)
        and len(save.PlayerMoveMaps[3][this._PlayerID]) > 0:
        this._ConnectionType = save.NodeNeighborType[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
        if this._ConnectionType == 0:
            this._minX = save.NodeX[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]
              - 25
                * pow(min(2.7, PlayerSPDname(this._PlayerID) / 13), 0.5)
            this._maxX = save.NodeLength[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]
              + 25
                * pow(min(2.7, PlayerSPDname(this._PlayerID) / 13), 0.5)
        elif this._ConnectionType == 2 or this._ConnectionType == 3:
            if this.actor.getXCenter() < save.NodeX[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]:
                this._PlayerDirection = 1
                if _PlayerID_value:
                    this.actor.growTo(4, 4, 0.01, Easing.linear)
                else:
                    growTo_value2
            else:
                this._PlayerDirection = 0
                if _PlayerID_value:
                    this.actor.growTo(-4, 4, 0.01, Easing.linear)
                else:
                    growTo_value
            this._minX = save.NodeX[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]
              - (17 + -30 * (this._PlayerDirection - 1))
                * (PlayerSPDname(this._PlayerID) / 13)
            this._maxX = save.NodeLength[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]
              + (17 + 30 * this._PlayerDirection)
                * (PlayerSPDname(this._PlayerID) / 13)
        elif this._ConnectionType == 1:
            this._minX = save.NodeNeighborConnectorX[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
              - (11 + -30 * (this._PlayerDirection - 1))
            this._maxX = save.NodeNeighborConnectorX[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
              + (11 + 30 * this._PlayerDirection)
        this.actor.setAnimation("1")
        if this.actor.getXCenter() < this._minX:
            this._PlayerDirection = 1
            this.actor.setXVelocity(PlayerSPDname(this._PlayerID))
            if _PlayerID_value:
                this.actor.growTo(4, 4, 0.01, Easing.linear)
            else:
                growTo_value2
        elif this.actor.getXCenter() > this._maxX:
            this._PlayerDirection = 0
            this.actor.setXVelocity(
                -1
                * PlayerSPDname(this._PlayerID)
            )
            if _PlayerID_value:
                this.actor.growTo(-4, 4, 0.01, Easing.linear)
            else:
                growTo_value
        elif this._ConnectionType == 0:
            save.PlayerMoveMaps[0][this._PlayerID] = 3
            this.actor.setAnimation("3")
            if NodeY_entry < save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]:
                this.actor.setYVelocity(
                    PlayerSPDname(this._PlayerID)
                    / pow(PlayerSPDname(this._PlayerID) / 13, 0.7) * -1
                )
            else:
                this.actor.setYVelocity(
                    PlayerSPDname(this._PlayerID)
                    / pow(PlayerSPDname(this._PlayerID) / 13, 0.7) * -5.5
                )
            if this.actor.getXCenter() < save.NodeX[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]:
                this._PlayerDirection = 1
                if _PlayerID_value:
                    this.actor.growTo(4, 4, 0.01, Easing.linear)
                else:
                    growTo_value2
                this.actor.setXVelocity(
                    PlayerSPDname(this._PlayerID)
                    / pow(PlayerSPDname(this._PlayerID) / 13, 0.7)
                )
            elif this.actor.getXCenter() > save.NodeLength[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]:
                this._PlayerDirection = 0
                if _PlayerID_value:
                    this.actor.growTo(-4, 4, 0.01, Easing.linear)
                else:
                    growTo_value
                this.actor.setXVelocity(
                    PlayerSPDname(this._PlayerID)
                    / pow(PlayerSPDname(this._PlayerID) / 13, 0.7) * -1
                )
            else:
                this.actor.setXVelocity(0)
        elif this._ConnectionType == 1:
            save.PlayerMoveMaps[0][this._PlayerID] = 4
            this.actor.setAnimation("4")
            if NodeY_entry < save.NodeY[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]:
                this.actor.setYVelocity(
                    1.2
                    * PlayerSPDname(this._PlayerID)
                )
            else:
                this.actor.setYVelocity(
                    -1.2
                    * PlayerSPDname(this._PlayerID)
                )
            this.actor.setY(NodeY_entry - 49)
            this.actor.setXVelocity(0)
            this.actor.setXCenter(
                save.NodeNeighborConnectorX[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])]
                  - 6 * this._PlayerDirection
            )
        elif this._ConnectionType == 2:
            this.actor.setXVelocity(0)
            this.actor.setAnimation("0")
            if this._PlayerID == save.UserInfo[0]:
                e = save.PlayerMoveMaps[2]
                i = str(save.UserInfo[0])
                save.PlayerDestination = e[i]
                s = 0
                r = len(CustomLists.SceneTransitions)
                while s < r:
                    temp = s++
                    if save.CurrentMap == temp:
                        this._DummyRepeatIndex = temp
                        e = 0
                        r = len(CustomLists.SceneTransitions[floor(this._DummyRepeatIndex)])
                        while e < r:
                            s = e++
                            if save.PlayerDestination == CustomLists.SceneTransitions[floor(this._DummyRepeatIndex)][s][0]:
                                if save.NONdummies[46] != 1:
                                    save.TakeDmgTimer = 15
                                    if not isTransitioning():
                                        if "PREVIOUSMAP" == CustomLists.SceneTransitions[floor(this._DummyRepeatIndex)][s][1]:
                                            e = GameModel.get().scenes
                                            e = e[getIDForScene(str(CustomLists.MapName[floor(save.PreviousMap)]))].getID()
                                            temp = 0
                                            r = 0
                                            s = 0
                                            if null == r:
                                                r = 0
                                            if null == s:
                                                s = 0
                                            s = createFadeOut(this._SceneTransition, s << 16 | r << 8 | temp)
                                            i = 0
                                            temp = 0
                                            r = 0
                                            if null == temp:
                                                temp = 0
                                            if null == r:
                                                r = 0
                                            switchScene(
                                                e, s,
                                                createFadeIn(this._SceneTransition, r << 16 | temp << 8 | i)
                                            )
                                        else:
                                            e = GameModel.get().scenes
                                            e = e[getIDForScene(str(CustomLists.SceneTransitions[floor(this._DummyRepeatIndex)][s][1]))].getID()
                                            temp = 0
                                            r = 0
                                            s = 0
                                            if null == r:
                                                r = 0
                                            if null == s:
                                                s = 0
                                            s = createFadeOut(this._SceneTransition, s << 16 | r << 8 | temp)
                                            i = 0
                                            temp = 0
                                            r = 0
                                            if null == temp:
                                                temp = 0
                                            if null == r:
                                                r = 0
                                            switchScene(
                                                e, s,
                                                createFadeIn(this._SceneTransition, r << 16 | temp << 8 | i)
                                            )
                                break
                        if save.CurrentMap == 0 and save.PlayerDestination == 8:
                            save.TakeDmgTimer = 10
                            if not isTransitioning():
                                e = GameModel.get().scenes[6].getID()
                                temp = 0
                                r = 0
                                s = 0
                                if null == r:
                                    r = 0
                                if null == s:
                                    s = 0
                                s = createFadeOut(this._SceneTransition, s << 16 | r << 8 | temp)
                                i = 0
                                temp = 0
                                r = 0
                                if null == temp:
                                    temp = 0
                                if null == r:
                                    r = 0
                                switchScene(
                                    e, s,
                                    createFadeIn(this._SceneTransition, r << 16 | temp << 8 | i)
                                )
                        break
        elif this._ConnectionType == 3:
            if this.actor.getXCenter() < save.NodeX[floor(save.NodeNeighbors[floor(this._PlayerNode)][floor(save.PlayerMoveMaps[3][this._PlayerID][0])])]:
                this._PlayerDirection = 1
                if _PlayerID_value:
                    this.actor.growTo(4, 4, 0.01, Easing.linear)
                else:
                    growTo_value2
                this.actor.setXVelocity(PlayerSPDname(this._PlayerID))
            else:
                this._PlayerDirection = 0
                if _PlayerID_value:
                    this.actor.growTo(-4, 4, 0.01, Easing.linear)
                else:
                    growTo_value
                this.actor.setXVelocity(
                    -1
                    * PlayerSPDname(this._PlayerID)
                )
            save.PlayerMoveMaps[0][this._PlayerID] = 6
    if this._PlayerID == save.UserInfo[0]
        and save.PlayerMoveMaps[0][this._PlayerID] == 1
        and save.CurrentMap not in CustomLists.MapType[0]:
        this._DummyDistanceBEST = 50000000
        for index in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)], save.MonsterWillDie[1..len(save.MapMonstersList)]
            if save.MonsterAlive[index + 1] == 1
                and save.MonsterWillDie[index + 1] == 0
                and save.MapMonstersList[index].ActorEvents_1._MonsterNODE == this._PlayerNode:
                if save.MapMonstersList[index].ActorEvents_1._PetStatus == 0:
                    e = save.MonsterDefinitionsGET
                    if "Monster" == e[save.MapMonstersList[index].ActorEvents_1._MonsterType].Type:
                        e = save.MonsterDefinitionsGET
                        e = "Tree" != e[save.MapMonstersList[index].ActorEvents_1._MonsterType].Type
                    else:
                        e = false
                else:
                    e = false
                if e:
                    this._DummyDistance = abs(
                        this.actor.getXCenter()
                        - (
                            save.MapMonstersList[index].getX()
                            + save.MapMonstersList[index].ActorEvents_1._Monster0ffsetX
                        )
                    )
                    if this._DummyDistance < this._DummyDistanceBEST:
                        this._DummyDistanceBEST = this._DummyDistance
                        if save.PlayerAutoMoveTOGGLE == 1:
                            this._TargetEnemy = save.MapMonstersList[index]
            save.MapMonstersList
        if this._DummyDistanceBEST == 50000000
            and save.PlayerMoveMaps[2][this._PlayerID] == this._PlayerNode
            and save.PlayerMoveMaps[1][this._PlayerID] != 2:
            if save.PlayerAutoMoveTOGGLE == 1:
                this.actor.setXVelocity(0)
                if this._Pinfo[0] == 0
                    and "0" != this.actor.getAnimation()
                    and "Za" != this.actor.getAnimation()
                    and "9" != this.actor.getAnimation():
                    this.actor.setAnimation("0")
            elif this.actor.getXCenter() < min(this._MouseClickX - 14 * min(1.2, PlayerSpeedBonus()), save.NodeLength[floor(this._PlayerNode)] - 15 * min(1.2, PlayerSpeedBonus())):
                this._PlayerDirection = 1
                this.actor.setAnimation("1")
                if _PlayerID_value:
                    this.actor.growTo(4, 4, 0.01, Easing.linear)
                else:
                    growTo_value2
                this.actor.setXVelocity(PlayerSPDname(this._PlayerID))
            elif this.actor.getXCenter() > max(this._MouseClickX + 15 * min(1.2, PlayerSpeedBonus()), NodeX_entry + 15 * min(1.2, PlayerSpeedBonus())):
                this._PlayerDirection = 0
                this.actor.setAnimation("1")
                if _PlayerID_value:
                    this.actor.growTo(-4, 4, 0.01, Easing.linear)
                else:
                    growTo_value
                this.actor.setXVelocity(
                    -1
                    * PlayerSPDname(this._PlayerID)
                )
            elif null == this._TargetEnemy:
                this.actor.setXVelocity(0)
                if "0" != this.actor.getAnimation():
                    if this._PlayerID == save.UserInfo[0]
                        and (save.CurrentMap < 20 or save.CurrentMap > 23):
                        NetworkMove(
                            OtherPlayers_entry.getX(), round(OtherPlayers_entry.ActorEvents_20._PlayerNode), this._MouseClickX, round(OtherPlayers_entry.ActorEvents_20._PlayerNode)
                        )
                    if this._Pinfo[0] == 0
                        and "Za" != this.actor.getAnimation()
                        and "9" != this.actor.getAnimation():
                        this.actor.setAnimation("0")
            else:
                this.actor.setAnimation("1")
        if this._DummyDistanceBEST != 50000000:
            if save.PlayerAutoMoveTOGGLE == 1 or null != this._TargetEnemy:
                if save.MonsterWillDie[floor(this._TargetEnemy.ActorEvents_1._MonsterID)] == 0
                    and save.MonsterAlive[floor(this._TargetEnemy.ActorEvents_1._MonsterID)] == 1:
                    if this._TargetEnemy.ActorEvents_1._MonsterNODE == this._PlayerNode
                        and save.MonsterAlive[floor(this._TargetEnemy.ActorEvents_1._MonsterID)] == 1:
                        if "1" != this.actor.getAnimation():
                            this.actor.setAnimation("1")
                        if this.actor.getXCenter() > this._TargetEnemy.getX() + this._TargetEnemy.ActorEvents_1._Monster0ffsetX:
                            this._PlayerDirection = 0
                            this.actor.setXVelocity(
                                -1
                                * PlayerSPDname(this._PlayerID)
                            )
                            if _PlayerID_value:
                                this.actor.growTo(-4, 4, 0.01, Easing.linear)
                            else:
                                growTo_value
                        else:
                            this._PlayerDirection = 1
                            this.actor.setXVelocity(PlayerSPDname(this._PlayerID))
                            if _PlayerID_value:
                                this.actor.growTo(4, 4, 0.01, Easing.linear)
                            else:
                                growTo_value2
                else:
                    this.actor.setAnimation("0")
            elif this.actor.getXCenter() < min(this._MouseClickX - 15 * min(1.2, PlayerSpeedBonus()), save.NodeLength[floor(this._PlayerNode)] - 15 * min(1.2, PlayerSpeedBonus())):
                this._PlayerDirection = 1
                this.actor.setAnimation("1")
                if _PlayerID_value:
                    this.actor.growTo(4, 4, 0.01, Easing.linear)
                else:
                    growTo_value2
                this.actor.setXVelocity(PlayerSPDname(this._PlayerID))
            elif this.actor.getXCenter() > max(this._MouseClickX + 15 * min(1.2, PlayerSpeedBonus()), NodeX_entry + 15 * min(1.2, PlayerSpeedBonus())):
                this._PlayerDirection = 0
                this.actor.setAnimation("1")
                if _PlayerID_value:
                    this.actor.growTo(-4, 4, 0.01, Easing.linear)
                else:
                    growTo_value
                this.actor.setXVelocity(
                    -1
                    * PlayerSPDname(this._PlayerID)
                )
            else:
                this.actor.setXVelocity(0)
                if "0" != this.actor.getAnimation()
                    and "Za" != this.actor.getAnimation()
                    and "9" != this.actor.getAnimation():
                    if this._PlayerID == save.UserInfo[0]
                        and (save.CurrentMap < 20 or save.CurrentMap > 23):
                        NetworkMove(
                            OtherPlayers_entry.getX(), round(OtherPlayers_entry.ActorEvents_20._PlayerNode), this._MouseClickX, round(OtherPlayers_entry.ActorEvents_20._PlayerNode)
                        )
                    this.actor.setAnimation("0")
```

**Uses:** `NetworkMove`, `Pathfinder`, `PlayerSPDname`, `PlayerSpeedBonus`, `getAnimation`, `getID`, `getX`, `getXCenter`, `growTo`, `setAnimation`, `setXCenter`, `setXVelocity`, `setY`, `setYVelocity`  
**Reads:** `CurrentMap`, `CustomLists`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterWillDie`, `NONdummies`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OtherPlayers`, `PlayerAutoMoveTOGGLE`, `PlayerDestination`, `PlayerMoveMaps`, `PreviousMap`, `TakeDmgTimer`, `UserInfo`  

### _event_Results

**Inputs:** `e`

**Tables:** `RANDOlist[104]`, `RANDOlist[104][*]`, `TalentIconNames[*]`

```python
RANDOlist_entry = len(CustomLists.RANDOlist[104])
if this.wrapper.enabled
    and "PlayerSelect" != getCurrentSceneName()
    and this._PlayerID == save.UserInfo[0]:
    if "2_" == this.actor.getAnimation():
        if save.PlayerMoveMaps[0][this._PlayerID] == 2:
            if save.ActionTimer > 0.25:
                if randomInt(0, 2) == 1:
                    PlaySound("aPunch1")
                elif randomInt(0, 4) == 1:
                    PlaySound("aPunch2")
                else:
                    PlaySound("aPunch3")
                save.ActionTimer = -0.01
                save.DummyNumber3 = 0
                save.DummyNumber2 = 1
                for r in range(len(save.MapMonstersList)):
                    if null != this._TargetEnemy:
                        save.DummyNumber4 = round(
                            this._TargetEnemy.ActorEvents_1._MonsterID + r
                            - (
                                1
                                + floor((r + this._TargetEnemy.ActorEvents_1._MonsterID
                                  - 1) / len(save.MapMonstersList))
                                * len(save.MapMonstersList)
                            )
                        )
                        if save.MonsterAlive[floor(save.DummyNumber4 + 1)] == 1
                            and save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterNODE == this._PlayerNode:
                            this._DummyDistance = this.actor.getXCenter() - (
                                save.MapMonstersList[floor(save.DummyNumber4)].getX()
                                + save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._Monster0ffsetX
                            )
                            if (this._DummyDistance > -1 and this._PlayerDirection == 0 or this._DummyDistance < 1 and this._PlayerDirection == 1)
                                and abs(this.actor.getXCenter() - (save.MapMonstersList[floor(save.DummyNumber4)].getX() + save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._Monster0ffsetX)) < PlayerReach() + 20
                                and save.DummyNumber3 < save.DummyNumber2:
                                save.DummyNumber5 = 1
                                g = []
                                temp = Engine.engine
                                save.DummyList = g
                                if Dungon() == -1:
                                    if Talent(1, 18 = TWO PUNCH MAN) > 0:
                                        temp = Engine.engine
                                        save.DummyNumber5 += 1
                                        save.DummyList.push(
                                            1
                                            + Talent(1, 18 = TWO PUNCH MAN)
                                              / 100 + "Line0"
                                        )
                                        save.DummyList.push(
                                            Talent(2, 18 = TWO PUNCH MAN)
                                              / 100 + "Line1"
                                        )
                                        if Talent(1, 33 = TRIPLE JAB) > 0:
                                            temp = Engine.engine
                                            save.DummyNumber5 += 1
                                            save.DummyList[0] = 1
                                              + (Talent(1, 18 = TWO PUNCH MAN)
                                              + Talent(2, 33 = TRIPLE JAB))
                                              / 100 + "Line0"
                                            save.DummyList[1] = (Talent(2, 18 = TWO PUNCH MAN)
                                              + Talent(2, 33 = TRIPLE JAB))
                                              / 100 + "Line1"
                                            save.DummyList.push(
                                                Talent(1, 33 = TRIPLE JAB)
                                                  / 100 + "Line2"
                                            )
                                        if Talent(1, 48 = QUAD JAB) > 0:
                                            temp = Engine.engine
                                            save.DummyNumber5 += 1
                                            save.DummyList[0] = 1
                                              + (Talent(1, 18 = TWO PUNCH MAN)
                                              + (Talent(2, 33 = TRIPLE JAB)
                                              + Talent(2, 48 = QUAD JAB)))
                                              / 100 + "Line0"
                                            save.DummyList[1] = (Talent(2, 18 = TWO PUNCH MAN)
                                              + (Talent(2, 33 = TRIPLE JAB)
                                              + Talent(2, 48 = QUAD JAB)))
                                              / 100 + "Line1"
                                            save.DummyList[2] = (Talent(2, 18 = TWO PUNCH MAN)
                                              + (Talent(1, 33 = TRIPLE JAB)
                                              + Talent(2, 48 = QUAD JAB)))
                                              / 100 + "Line2"
                                            save.DummyList.push(
                                                Talent(1, 48 = QUAD JAB) / 100 + "Line3"
                                            )
                                elif randomFloat() < DungeonStat("MultiHitPCT") / 100:
                                    temp = Engine.engine
                                    save.DummyNumber5 += 1
                                save.DummyNumber3 += 1
                                r = Engine.engine
                                temp = str(CreateDmgPixel(save.DummyNumber5, save.MapMonstersList[floor(save.DummyNumber4)], save.DummyList))
                                save.DummyText2 = temp
                                if Summoning("VaultUpgBonus", 15, 0) >= 1
                                    and save.OptionsListAccount[338] < RANDOlist_entry
                                    and save.DummyNumber4 < len(save.MapMonstersList)
                                    and CustomLists.RANDOlist[104][floor(save.OptionsListAccount[338])] == save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterType
                                    and save.dummyDamageDealt >= save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterHPtot
                                    and save.dummyDamageDealt - save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterHPtot + save.MonsterHP[floor(save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterID)] >= -10:
                                    save.OptionsListAccount[338] = round(save.OptionsListAccount[338]
                                      + 1)
                                    if save.MenuType2 == 0:
                                        save.DummyText = "etcPixelDropLol"
                                        save.dummyDamageDealt = 0
                                        save.dummyDisplayPopup = "knockout_achieved"
                                        save.dummyDisplayEXPTYPE = "Null"
                                        createRecycledActor(
                                            getActorType(34), 8, 457, 2
                                        )
                                        save.dummyDisplayEXPTYPE = "Null"
                                        save.DummyText = "etcPixelDropLol"
                                        if save.OptionsListAccount[338] < RANDOlist_entry:
                                            save.dummyDamageDealt = 0
                                            temp = Engine.engine
                                            r = save.MonsterDefinitionsGET
                                            save.dummyDisplayPopup = "next_target;"
                                              + str(r[str(CustomLists.RANDOlist[104][floor(save.OptionsListAccount[338])])].Name).toLowerCase()
                                            save.dummyDisplayEXPTYPE = "Null"
                                            createRecycledActor(
                                                getActorType(34), 8, 457, 2
                                            )
                                            save.dummyDisplayEXPTYPE = "Null"
                                if Summoning("GrimoireWraith", 0, 0) == 1
                                    and Summoning("GrimoireUpgBonus", 13, 0) >= 0.1
                                    and save.OptionsListAccount[334 = Grimoire KO target count] < RANDOlist_entry
                                    and save.DummyNumber4 < len(save.MapMonstersList)
                                    and CustomLists.RANDOlist[104][floor(save.OptionsListAccount[334 = Grimoire KO target count])] == save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterType
                                    and save.dummyDamageDealt >= save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterHPtot
                                    and save.dummyDamageDealt - save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterHPtot + save.MonsterHP[floor(save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterID)] >= -10:
                                    save.OptionsListAccount[334 = Grimoire KO target count] = round(save.OptionsListAccount[334 = Grimoire KO target count]
                                      + 1)
                                    save.DummyText = "etcPixelDropLol"
                                    save.dummyDamageDealt = 0
                                    save.dummyDisplayPopup = "knockout_achieved"
                                    save.dummyDisplayEXPTYPE = "Null"
                                    createRecycledActor(
                                        getActorType(34), 8, 457, 2
                                    )
                                    save.dummyDisplayEXPTYPE = "Null"
                                    save.DummyText = "etcPixelDropLol"
                                    if save.OptionsListAccount[334 = Grimoire KO target count] < RANDOlist_entry:
                                        save.dummyDamageDealt = 0
                                        r = Engine.engine
                                        temp = save.MonsterDefinitionsGET
                                        save.dummyDisplayPopup = "next_target;"
                                          + str(temp[str(CustomLists.RANDOlist[104][floor(save.OptionsListAccount[334 = Grimoire KO target count])])].Name).toLowerCase()
                                        save.dummyDisplayEXPTYPE = "Null"
                                        createRecycledActor(
                                            getActorType(34), 8, 457, 2
                                        )
                                        save.dummyDisplayEXPTYPE = "Null"
                                save.DummyNumber4 = 1
            if save.ActionTimer < -1 * ActionWaitTime("FISTICUFF")
                and save.PlayerMoveMaps[0][this._PlayerID] == 2:
                save.PlayerMoveMaps[0][this._PlayerID] = 1
                save.ActionTimer = 0
    elif "2a" == this.actor.getAnimation():
        if save.PlayerMoveMaps[0][this._PlayerID] == 2:
            if save.ActionTimer > 0.25:
                runLater(1100, this.actor):
                    if GetBuffBonuses(135, 1) > 0:
                        AddBuffType(
                            135,
                            Talent(1, 135 = FIRED UP)
                        )
                if randomFloat() < Talent(1, 169 = IMBUED SHOCKWAVES) / 100:
                    save.WeaponType = 25
                    save.DummyNumber = 2 * this._PlayerDirection - 1
                    save.DummyNumber5 = save.DummyNumber
                    createRecycledActor(
                        getActorType(7), this.actor.getX() + 35
                        + 25 * save.DummyNumber, this.actor.getY() + 25, 0
                    )
                    save.DummyText2 = "none"
                if Talent(1, 197 = SENTINEL AXES) > 0:
                    save.WeaponType = 100
                    temp = Engine.engine
                    save.DummyNumber3 = 2 * this.actor.ActorEvents_20._PlayerDirection
                      - 1
                    createRecycledActor(
                        getActorType(7), this.actor.getX() + 30
                        + 37 * (2 * this.actor.ActorEvents_20._PlayerDirection
                          - 1), this.actor.getY()
                          - 30, 1
                    )
                elif "Tutorial" in getCurrentSceneName():
                    if randomInt(1, 4) == 1:
                        temp = Engine.engine
                        o = str(CastAttackofID1(105))
                    elif randomInt(1, 3) == 1:
                        temp = Engine.engine
                        o = str(CastAttackofID1(120))
                    elif randomInt(1, 5) == 1:
                        temp = Engine.engine
                        o = str(CastAttackofID1(137))
                    else:
                        temp = Engine.engine
                        o = str(CastAttackofID1(121))
                    save.DummyText2 = o
                save.ActionTimer = -0.01
                save.DummyNumber3 = 0
                if Dungon() == -1:
                    if save.CharacterClass > 5
                        and save.CharacterClass < 18
                        or save.CharacterClass == 1:
                        save.DummyNumber2 = 7
                    else:
                        save.DummyNumber2 = 1
                else:
                    save.DummyNumber2 = 2
                for index in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
                    if save.MonsterAlive[index + 1] == 1
                        and save.MapMonstersList[index].ActorEvents_1._MonsterNODE == this._PlayerNode
                        and save.DummyNumber3 < save.DummyNumber2:
                        this._DummyDistance = this.actor.getXCenter() - (
                            save.MapMonstersList[index].getX()
                            + save.MapMonstersList[index].ActorEvents_1._Monster0ffsetX
                        )
                        if (this._DummyDistance > -1 and this._PlayerDirection == 0 or this._DummyDistance < 1 and this._PlayerDirection == 1)
                            and abs(this._DummyDistance) < PlayerReach() + 20:
                            temp = Engine.engine
                            save.DummyNumber3 += 1
                            save.DummyNumber4 = 1
                            ActionBlock("anyBasicAttack", "0", 0, 0)
                            if Dungon() == -1:
                                if randomFloatBetween(0.05, 100) < Talent(1, 93 = DOUBLE STRIKE):
                                    temp = Engine.engine
                                    save.DummyNumber4 += 1
                                if randomFloatBetween(0.05, 100) < Talent(1, 139 = FEROCITY STRIKE):
                                    temp = Engine.engine
                                    save.DummyNumber4 += 1
                            elif randomFloat() < DungeonStat("MultiHitPCT") / 100:
                                temp = Engine.engine
                                save.DummyNumber4 += 1
                            save.DummyList = []
                            temp = Engine.engine
                            save.DummyText2 = str(CreateDmgPixel(round(save.DummyNumber4), save.MapMonstersList[index], save.DummyList))
                if save.DummyNumber3 == 0:
                    PlaySound("aSword1")
            if save.ActionTimer < -1 * ActionWaitTime("SPEAR")
                and save.PlayerMoveMaps[0][this._PlayerID] == 2:
                save.PlayerMoveMaps[0][this._PlayerID] = 1
                save.ActionTimer = 0
    elif "2b" == this.actor.getAnimation():
        if save.PlayerMoveMaps[0][this._PlayerID] == 2:
            this._DummyText = "basic"
            if not (save.AttackSelected != 300 and save.AttackSelected != 9999):
                r = save.AttackMoveGET
                if r[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq == 2
                    and save.AttackQueue == 0:
                    this._DummyText = "attackmove"
            if "attackmove" == this._DummyText:
                save.DummyText2 = str(CastAttackofID1(save.AttackSelected))
                save.PixelHelperActor[1].ActorEvents_116._AttackQty = 0
            if save.ActionTimer > this.actor.currAnimation.getFrameDurations()[0] / 1000 * 7:
                save.ActionTimer = -0.01
                if null != this._TargetEnemy
                    and save.MonsterAlive[floor(this._TargetEnemy.ActorEvents_1._MonsterID)] == 1
                    and this._TargetEnemy.ActorEvents_1._MonsterNODE == this._PlayerNode:
                    if randomFloat() < Talent(1, 287 = FLAX INSTASTRING) / 100:
                        save.dummyActor[0] = this._TargetEnemy
                        save.WeaponType = 8
                        createRecycledActor(
                            getActorType(7), save.dummyActor[0].getX()
                            + save.dummyActor[0].ActorEvents_1._Monster0ffsetX, save.dummyActor[0].getY()
                            + save.dummyActor[0].ActorEvents_1._Monster0ffsetY, 1
                        )
                    if ActionWaitTime("BOW") < 0.5:
                        this.actor.currAnimation.setFrameDuration(
                            0,
                            floor(max(50, 100 - 70 * max(0, 1 - ActionWaitTime("BOW"))))
                        )
                        this.actor.currAnimation.setFrameDuration(
                            1,
                            floor(max(50, 100 - 70 * max(0, 1 - ActionWaitTime("BOW"))))
                        )
                        this.actor.currAnimation.setFrameDuration(
                            2,
                            floor(max(50, 100 - 70 * max(0, 1 - ActionWaitTime("BOW"))))
                        )
                        this.actor.currAnimation.setFrameDuration(
                            3,
                            floor(max(50, 100 - 70 * max(0, 1 - ActionWaitTime("BOW"))))
                        )
                        this.actor.currAnimation.setFrameDuration(
                            4,
                            floor(max(50, 100 - 70 * max(0, 1 - ActionWaitTime("BOW"))))
                        )
                        this.actor.currAnimation.setFrameDuration(
                            5,
                            floor(max(50, 100 - 70 * max(0, 1 - ActionWaitTime("BOW"))))
                        )
                        this.actor.currAnimation.setFrameDuration(
                            6,
                            floor(max(50, 100 - 70 * max(0, 1 - ActionWaitTime("BOW"))))
                        )
                    if Talent(1, 422 = SPIRIT BALLISTA) > 0.1:
                        save.DummyText2 = str(CastAttackofID1(3150))
                    ActionBlock("anyBasicAttack", "0", 0, 0)
                    this._NumberofAttacks = 1
                    if Dungon() == -1:
                        if Windwalker("CompassTempest", 0, 0) == 1:
                            this._NumberofAttacks = floor(this._NumberofAttacks
                              + (Windwalker("TempestMultishotPCT", 0, 0)
                              / 100 + randomFloat()))
                        else:
                            if randomFloatBetween(0, 100) < Talent(1, 274 = HAVE ANOTHER!):
                                this._NumberofAttacks = round(this._NumberofAttacks + 1)
                            if randomFloatBetween(0, 100) < Talent(1, 304 = HAVE ANOTHER... AGAIN!):
                                this._NumberofAttacks = round(this._NumberofAttacks + 1)
                            if randomFloatBetween(0, 100) < Talent(1, 364 = HAVE YET ANOTHA ONE):
                                this._NumberofAttacks = round(this._NumberofAttacks + 1)
                    elif randomFloat() < DungeonStat("MultiHitPCT") / 100:
                        this._NumberofAttacks = round(this._NumberofAttacks + 1)
                    e = 0
                    this._DmgDealtIncoming = 0
                    s = floor(this._NumberofAttacks)
                    while e < s:
                        r = [e++]
                        runLater(50 * r[0], this.actor) with e = r given s:
                            if null != this._TargetEnemy:
                                PlaySound("aBowShot1")
                                if save.PlayerMoveMaps[0][this._PlayerID] == 2:
                                    if this._TargetEnemy.ActorEvents_1._IsWorshipMob != 1:
                                        if randomInt(0, 1000) / 10 < CritChance():
                                            save.dummyCritDmgMulti = CritDamage()
                                        else:
                                            save.dummyCritDmgMulti = 1
                                    save.dummyDamageDealt = DamageDealed("RNG")
                                        * save.dummyCritDmgMulti
                                    if this._TargetEnemy.ActorEvents_1._IsWorshipMob == 1:
                                        save.dummyDamageDealt = 1
                                        if save.DummyText.indexOf("WorshipTowerDMG") == 0:
                                            save.dummyDamageDealt = round(
                                                StringTools.replace(save.DummyText, "WorshipTowerDMG", "")
                                                * save.dummyCritDmgMulti
                                            )
                                    if this._TargetEnemy.ActorEvents_1._IsWorshipMob == 0
                                        and ArbitraryCode("HitChancePCT") < randomInt(1, 100):
                                        UnlockHint(0, 9)
                                        save.dummyDamageDealt = 0
                                    if Windwalker("CompassTempest", 0, 0) == 1:
                                        s = save.MonsterDefinitionsGET
                                        if s[this._TargetEnemy.ActorEvents_1._MonsterType].DeathFrame == -1:
                                            if save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][0] > 0
                                                and Windwalker("CurrentEffect", 0, 0) == Windwalker("TitanWeakness", save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][1], 0):
                                                save.dummyDamageDealt *= (
                                                    1
                                                    + Windwalker(
                                                        "EffectAmount",
                                                        Windwalker("CurrentEffect", 0, 0), 0
                                                    ) / 100
                                                )
                                        elif Windwalker("CurrentEffect", 0, 0) == save.PixelHelperActor[26].ActorEvents_713._GenINFO[15]:
                                            save.dummyDamageDealt *= (
                                                1
                                                + Windwalker(
                                                    "EffectAmount",
                                                    Windwalker("CurrentEffect", 0, 0), 0
                                                ) / 100
                                            )
                                    save.WeaponType = 6
                                    save.dummyActor = []
                                    save.dummyActor.push(this._TargetEnemy)
                                    s = this.actor.getXCenter() - (
                                        save.dummyActor[0].getX()
                                        + save.dummyActor[0].ActorEvents_1._Monster0ffsetX
                                    )
                                    this._DummyDistance = abs(s)
                                    if "StatusBlockFull" in save.dummyActor[0].ActorEvents_1._StatusList:
                                        save.dummyDamageDealt = 10
                                    this._DmgDealtIncoming += save.dummyDamageDealt
                                    if this._DummyDistance < 45:
                                        if "StatusBlockFull" in save.dummyActor[0].ActorEvents_1._StatusList:
                                            save.dummyDamageDealt = 1
                                            if save.CurrentMap == 165:
                                                shoutToScene("_customEvent_HitShieldMob")
                                        s = save.MonsterDefinitionsGET
                                        if "Monster" == s[save.dummyActor[0].ActorEvents_1._MonsterType].Type:
                                            s = save.MonsterDefinitionsGET
                                            if s[save.dummyActor[0].ActorEvents_1._MonsterType].DeathFrame == -1:
                                                if save.CurrentMap == 165:
                                                    shoutToScene("_customEvent_HitShieldMob")
                                                elif save.CurrentMap == 72:
                                                    save.PixelHelperActor[24].ActorEvents_623._GenINFO[11] = 1
                                                    ActionBlock(
                                                        "AddDPSDummyDmg", "no",
                                                        save.dummyDamageDealt, 0
                                                    )
                                                elif Windwalker("CompassTempest", 0, 0) == 1:
                                                    save.PixelHelperActor[26].ActorEvents_713._GenINFO[10][5] -= save.dummyDamageDealt
                                                else:
                                                    save.BossHP -= save.dummyDamageDealt
                                            else:
                                                save.MonsterHP[floor(save.dummyActor[0].ActorEvents_1._MonsterID)] -= save.dummyDamageDealt
                                        if "StatusMultiCombat" in save.dummyActor[0].ActorEvents_1._StatusList:
                                            if Dungon() != -1:
                                                if "rockS" == save.dummyActor[0].ActorEvents_1._MonsterType:
                                                    FirebaseStorage.partyDealDamage(
                                                        round(save.dummyDamageDealt),
                                                        round(save.dummyActor[0].getXCenter()),
                                                        round(save.dummyActor[0].getYCenter()), 1
                                                    )
                                                else:
                                                    FirebaseStorage.partyDealDamage(
                                                        round(save.dummyDamageDealt),
                                                        round(save.dummyActor[0].getXCenter()),
                                                        round(save.dummyActor[0].getYCenter()), 0
                                                    )
                                            else:
                                                FirebaseStorage.partyDealDamage(
                                                    round(min(999999999, save.dummyDamageDealt)),
                                                    round(save.dummyActor[0].getXCenter()),
                                                    round(save.dummyActor[0].getYCenter()), 0
                                                )
                                        save.DummyListDMGpixel = []
                                        save.DummyListDMGpixel.push(0)
                                        save.DummyListDMGpixel.push(0)
                                        createRecycledActor(
                                            getActorType(10), save.dummyActor[0].getX()
                                              + 3 * pow(-1, e[0] + 1)
                                            + save.dummyActor[0].ActorEvents_1._Monster0ffsetX, save.dummyActor[0].getY()
                                              - 19 * e[0] - save.dummyActor[0].ActorEvents_1._Monster0ffsetY
                                              + 25, 0
                                        )
                                    else:
                                        save.DummyNumber = e[0]
                                        save.DummyNumber2 = round(save.ItemDefinitionsGET[str(this._PlayerEquipmentOrder[0][1])].ID
                                          - 1)
                                        createRecycledActor(
                                            getActorType(7),
                                            this.actor.getXCenter()
                                              + 30 * (2 * this._PlayerDirection - 1),
                                            this.actor.getYCenter()
                                              - (25 + -2 * e[0]), 0
                                        )
                                        getLastCreatedActor().setXVelocity(
                                            29 * (2 * this._PlayerDirection - 1)
                                        )
                                        getLastCreatedActor().growTo(
                                            100 * (2 * this._PlayerDirection - 1)
                                              / 100, 1, 0.01, Easing.linear
                                        )
                                        if e[0] == this._NumberofAttacks - 1
                                            and "BossPart" != this._TargetEnemy.ActorEvents_1._MonsterType
                                            and save.MonsterHP[floor(save.dummyActor[0].ActorEvents_1._MonsterID)] - this._DmgDealtIncoming <= 0:
                                            save.MonsterWillDie[floor(save.dummyActor[0].ActorEvents_1._MonsterID)] = 1
            if "attackmove" == this._DummyText and save.AttackSelected >= 0:
                r = save.AttackMoveGET
                o = r[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].castTime
                save.AttackQueue = o
                r = save.AttackCooldowns
                l = str(save.AttackSelected)
                temp = save.AttackMoveGET
                r[l] = temp[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].cooldown
                o = save.PlayerMP
                g = Holes("MPcostboost", 0, 0)
                r = save.AttackMoveGET
                l = str(CustomLists.TalentIconNames[floor(save.AttackSelected)])
                save.PlayerMP = o - g * r[l].manaCost
                save.AttackSelected = -1
            if save.ActionTimer < -1 * ActionWaitTime("BOW")
                and save.PlayerMoveMaps[0][this._PlayerID] == 2:
                save.PlayerMoveMaps[0][this._PlayerID] = 1
                save.ActionTimer = 0
    elif "2c" == this.actor.getAnimation():
        if save.ActionTimer > 0.54:
            save.ActionTimer = -0.01
            save.DummyNumber3 = 0
            save.DummyNumber2 = 1
            for r in range(len(save.MapMonstersList)):
                if null != this._TargetEnemy:
                    save.DummyNumber4 = round(
                        this._TargetEnemy.ActorEvents_1._MonsterID + r
                        - (
                            1
                            + floor((r + this._TargetEnemy.ActorEvents_1._MonsterID - 1)
                              / len(save.MapMonstersList))
                            * len(save.MapMonstersList)
                        )
                    )
                    if save.MonsterAlive[floor(save.DummyNumber4 + 1)] == 1
                        and save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._MonsterNODE == this._PlayerNode:
                        this._DummyDistance = this.actor.getXCenter() - (
                            save.MapMonstersList[floor(save.DummyNumber4)].getX()
                            + save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._Monster0ffsetX
                        )
                        if (this._DummyDistance > -1 and this._PlayerDirection == 0 or this._DummyDistance < 1 and this._PlayerDirection == 1)
                            and abs(this._DummyDistance) < PlayerReach() + 40
                            and (ArcaneType("ArcaneUpgBonus", 20, 0) > 0 or not ("StatusArc0" in save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._StatusList or "StatusArc1" in save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._StatusList or "StatusArc2" in save.MapMonstersList[floor(save.DummyNumber4)].ActorEvents_1._StatusList))
                            and save.DummyNumber3 < save.DummyNumber2:
                            temp = Engine.engine
                            save.DummyNumber3 += 1
                            this._DummyText = "basic"
                            if not (save.AttackSelected != 450
                                and save.AttackSelected != 465
                                and save.AttackSelected != 527
                                and save.AttackSelected != 496
                                and save.AttackSelected != 9999):
                                r = save.AttackMoveGET
                                if r[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq == 2
                                    and save.AttackQueue == 0:
                                    this._DummyText = "attackmove"
                            save.dummyActor[0] = save.MapMonstersList[floor(save.DummyNumber4)]
                            if "attackmove" == this._DummyText:
                                temp = Engine.engine
                                save.DummyText2 = str(CastAttackofID1(save.AttackSelected))
                                save.PixelHelperActor[1].ActorEvents_116._AttackQty = 0
                            else:
                                if randomFloat() < Talent(1, 499 = CHAOTIC FORCE) / 100:
                                    save.DummyText2 = str(CastAttackofID1(499))
                                if Talent(1, 587 = ARCANE SKULLS) > 0.1:
                                    temp = Engine.engine
                                    save.DummyText2 = str(CastAttackofID1(482))
                                ActionBlock("anyBasicAttack", "0", 0, 0)
                                r = []
                                temp = Engine.engine
                                save.DummyList = r
                                this._DummyDistance = 1
                                if randomFloatBetween(0, 100) < Talent(1, 528 = PLAGUE STRICKEN):
                                    this._DummyDistance = round(this._DummyDistance + 1)
                                if randomFloatBetween(0, 100) < Talent(1, 528 = PLAGUE STRICKEN) - 100:
                                    this._DummyDistance = round(this._DummyDistance + 1)
                                if randomFloatBetween(0, 100) < Talent(1, 528 = PLAGUE STRICKEN) - 200:
                                    this._DummyDistance = round(this._DummyDistance + 1)
                                if randomFloatBetween(0, 100) < Talent(1, 528 = PLAGUE STRICKEN) - 300:
                                    this._DummyDistance = round(this._DummyDistance + 1)
                                if Dungon() == -1:
                                    if randomFloatBetween(0.05, 100) < Talent(1, 454 = YOU'RE NEXT):
                                        AddStatusToMonster(
                                            "StatusMark",
                                            save.dummyActor[0], 10
                                        )
                                elif randomFloat() < DungeonStat("MultiHitPCT") / 100:
                                    this._DummyDistance = round(this._DummyDistance + 1)
                                for index2 in range(floor(this._DummyDistance)):
                                    save.WeaponType = 9
                                    save.DummyNumber = index2
                                    createRecycledActor(
                                        getActorType(7),
                                        round(
                                            -7
                                            + save.dummyActor[0].getXCenter()
                                            + randomInt(-3, 3)
                                              * (save.dummyActor[0].getWidth() / 2 / 5)
                                        ),
                                        round(
                                            -7
                                            + save.dummyActor[0].getYCenter()
                                            + randomInt(-3, 3)
                                              * (save.dummyActor[0].getHeight() / 2 / 5)
                                        ), 0
                                    )
                                r = Engine.engine
                                save.DummyText2 = str(CreateDmgPixel(this._DummyDistance, save.dummyActor[0], save.DummyList))
            if "attackmove" == this._DummyText and save.AttackSelected >= 0:
                r = save.AttackMoveGET
                o = r[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].castTime
                save.AttackQueue = o
                r = save.AttackCooldowns
                l = str(save.AttackSelected)
                temp = save.AttackMoveGET
                r[l] = temp[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].cooldown
                o = save.PlayerMP
                g = Holes("MPcostboost", 0, 0)
                r = save.AttackMoveGET
                l = str(CustomLists.TalentIconNames[floor(save.AttackSelected)])
                save.PlayerMP = o - g * r[l].manaCost
                save.AttackSelected = -1
        if save.ActionTimer < -1 * ActionWaitTime("WAND")
            and save.PlayerMoveMaps[0][this._PlayerID] == 2:
            save.PlayerMoveMaps[0][this._PlayerID] = 1
            save.ActionTimer = 0
```

**Uses:** `ActionBlock`, `ActionWaitTime`, `AddBuffType`, `AddStatusToMonster`, `ArbitraryCode`, `ArcaneType`, `CastAttackofID1`, `CreateDmgPixel`, `CritChance`, `CritDamage`, `DamageDealed`, `DungeonStat`, `Dungon`, `GetBuffBonuses`, `Holes`, `PlaySound`, `PlayerReach`, `Summoning`, `Talent`, `UnlockHint`, `Windwalker`, `getAnimation`, `getFrameDurations`, `getHeight`, `getWidth`, `getX`, `getXCenter`, `getY`, `getYCenter`, `growTo`, `indexOf`, `push`, `setFrameDuration`, `setXVelocity`, `toLowerCase`  
**Reads:** `ActionTimer`, `AttackCooldowns`, `AttackMoveGET`, `AttackQueue`, `AttackSelected`, `BossHP`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyListDMGpixel`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText`, `DummyText2`, `ItemDefinitionsGET`, `MapMonstersList`, `MenuType2`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterWillDie`, `OptionsListAccount`, `PixelHelperActor`, `PlayerMP`, `PlayerMoveMaps`, `UserInfo`, `WeaponType`, `dummyActor`, `dummyCritDmgMulti`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_StopMoving

**Inputs:** `e`

**Tables:** `MapType[0]`

```python
if this.wrapper.enabled
    and "PlayerSelect" != getCurrentSceneName()
    and save.CurrentMap not in CustomLists.MapType[0]:
    for index in range(len(save.MapMonstersList)):
        if save.MonsterAlive[index + 1] == 1:
            s = save.MonsterDefinitionsGET
            s = "Tree" != s[save.MapMonstersList[index].ActorEvents_1._MonsterType].Type
        else:
            s = false
        if s:
            break
        if index + 1 == len(save.MapMonstersList)
            and save.PlayerAutoMoveTOGGLE == 1
            and this._PlayerID == save.UserInfo[0]
            and null == this._TargetEnemy
            and save.PlayerMoveMaps[0][this._PlayerID] == 1
            and save.PlayerMoveMaps[2][this._PlayerID] == this._PlayerNode
            and save.PlayerMoveMaps[1][this._PlayerID] != 2:
            this.actor.setXVelocity(0)
            if "0" != this.actor.getAnimation()
                and "Za" != this.actor.getAnimation()
                and "9" != this.actor.getAnimation():
                if this._PlayerID == save.UserInfo[0]
                    and (save.CurrentMap < 20 or save.CurrentMap > 23):
                    NetworkMove(
                        save.OtherPlayers[this._PlayerID].getX(),
                        round(save.OtherPlayers[this._PlayerID].ActorEvents_20._PlayerNode), this._MouseClickX,
                        round(save.OtherPlayers[this._PlayerID].ActorEvents_20._PlayerNode)
                    )
                this.actor.setAnimation("0")
    if not (this._PlayerID != save.UserInfo[0]
        or null != this._TargetEnemy
        or "5" != this.actor.getAnimation()
        and "6" != this.actor.getAnimation()
        and "7" != this.actor.getAnimation()
        and "8" != this.actor.getAnimation()
        and "Filler" != this.actor.getAnimation()):
        this.actor.setXVelocity(0)
        this.actor.setAnimation("0")
```

**Uses:** `NetworkMove`, `getAnimation`, `getX`, `setAnimation`, `setXVelocity`  
**Reads:** `CurrentMap`, `CustomLists`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `OtherPlayers`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `UserInfo`  

### _event_TakeDamage

**Inputs:** `e`

**Tables:** `NonAFKmonsters`

```python
if this.wrapper.enabled and "PlayerSelect" != getCurrentSceneName():
    if this._PlayerID == save.UserInfo[0]
        and save.PlayerMoveMaps[0][this._PlayerID] != 7
        and save.TakeDmgTimer < 0.01:
        t = 0
        i = len(save.MapMonstersList)
        while t < i:
            e = t++
            if this._PlayerNode == save.MapMonstersList[e].ActorEvents_1._MonsterNODE:
                if save.MapMonstersList[e].ActorEvents_1._PetStatus == 0:
                    s = save.MonsterDefinitionsGET
                    s = "Monster" == s[save.MapMonstersList[e].ActorEvents_1._MonsterType].Type
                else:
                    s = false
                if s
                    and save.MonsterAlive[e + 1] == 1
                    and save.MonsterWillDie[e + 1] == 0
                    and abs(save.MapMonstersList[e].getXCenter() - this.actor.getXCenter()) < 25
                    and "4" != this.actor.getAnimation():
                    if save.CurrentMap == 266:
                        shoutToScene("_customEvent_Boss_HIT")
                    cache.DNSM.HurtPlayerDN = 1
                    if "StatusBuffDmg" in save.MapMonstersList[e].ActorEvents_1._StatusList:
                        if save.CurrentMap == 216:
                            i = cache.DNSM
                            i.HurtPlayerDN = 10 * cache.DNSM.HurtPlayerDN
                        else:
                            t = cache.DNSM
                            t.HurtPlayerDN = 2 * cache.DNSM.HurtPlayerDN
                    if Dungon() != -1:
                        if cache.DNSM.DungeonStats.retaliate > 0.5:
                            save.DummyText = "DmgOwieOwieOffOuch4530983"
                        i = Engine.engine
                        save.DummyList = []
                        save.DummyList.push(save.MapMonstersList[e])
                        t = CustomMaps.DungMobs
                        this._DummyText = str(DealDmgToPlayer(t[save.MapMonstersList[e].ActorEvents_1._MonsterType][1], "none", "none"))
                    else:
                        t = save.MonsterDefinitionsGET
                        this._DummyText = str(DealDmgToPlayer(t[save.MapMonstersList[e].ActorEvents_1._MonsterType].Damages[0], "none", "none"))
                    break
    if not ("Tutorial" in getCurrentSceneName()
        or this._PlayerID != save.UserInfo[0]
        or null == this._TargetEnemy
        or "0" == this.actor.getAnimation()
        or "1" == this.actor.getAnimation()
        or "3" == this.actor.getAnimation()
        or "4" == this.actor.getAnimation()
        or this._TargetEnemy.ActorEvents_1._MonsterType in CustomLists.NonAFKmonsters
        or (s = save.MonsterDefinitionsGET, r = this._TargetEnemy.ActorEvents_1._MonsterType, "Bug" != s[r].Type and this._TargetEnemy.ActorEvents_1._TempMonster != 0)):
        save.AFKtarget = this._TargetEnemy.ActorEvents_1._MonsterType
        s = save.PlayerDATABASE
        i = s[str(save.UserInfo[0])]
        i.AFKtarget = save.AFKtarget
```

**Uses:** `DealDmgToPlayer`, `Dungon`, `getAnimation`, `getXCenter`, `push`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyList`, `DummyNumbersStatManager`, `DummyText`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterWillDie`, `PlayerDATABASE`, `PlayerMoveMaps`, `TakeDmgTimer`, `UserInfo`  

### init

**Tables:** `MapType[0]`, `RANDOlist[64]`

```python
this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
this.actor.clearFilters()
this._PlayerSize = 200
if save.DummyText in "Manny001 Crygazm Av1va TEI0H salsissimum Adamhg Intimacy AoDCthulhu Aeyns StellVick ARKHE Opferly Idle_Enjoy3r Errkal".split(" "):
    this._PlayerSize = 300
elif "Tutorial" not in getCurrentSceneName()
    and FirebaseStorage.getServerVarLoad("AncientArtiPCT") == 3:
    this._PlayerSize = 100
this._PlayerID = save.DummyText
_PlayerID_value = "Lava_Flame2" == this._PlayerID
_PlayerID_value2 = this._PlayerID == save.UserInfo[0]
this._ChatTextLAST = ""
this._ChatText = ""
this._PlayerNode = save.dummyMonsterNODE
this._TargetEnemy = null
this._PetActor = null
this._CapeActor = null
this._WeaponActor = null
this._HelmetActor = null
this._Pinfo = []
this._FUCK = []
this._2ndInfo = []
this._2ndInfo.push(0)
this._Pinfo.push(save.displayData.P0)
save.displayData
this._Pinfo.push(save.displayData.SAWLFstats)
this._Pinfo.push(save.displayData.GN)
this._Pinfo.push(save.displayData.Gi)
this._Pinfo.push(0)
this._Pinfo.push(0)
if _PlayerID_value2:
    save.TakeDmgTimer = 0
    this._DummyList2 = []
    this._DummyList2.push(save.EquipmentOrder[0].slice())
    this._DummyList2.push(save.EquipmentOrder[1].slice())
    this._DummyList2.push(save.EquipmentOrder[2].slice())
    this._PlayerEquipmentOrder = this._DummyList2
    this._MouseClickX = this.actor.getXCenter()
    this._PlayerClass = save.CharacterClass
    this.actor.setAnimation("0")
    this.actor.setCurrentFrame(0)
    save.PlayerImgInst[12] = imginstACTOR(getImageForActor(this.actor))
    this.actor.setCurrentFrame(1)
    save.PlayerImgInst[13] = imginstACTOR(getImageForActor(this.actor))
    this.actor.setCurrentFrame(2)
    save.PlayerImgInst[14] = imginstACTOR(getImageForActor(this.actor))
    this.actor.setCurrentFrame(3)
    save.PlayerImgInst[15] = imginstACTOR(getImageForActor(this.actor))
    this.actor.setAnimation("1")
    this._PetString = ""
else:
    this._PetString = ""
    if save.CurrentMap != 41
        and "Tutorial" not in getCurrentSceneName()
        and "Player" not in getCurrentSceneName()
        and "" != save.DummyList[2].displayData.P
        and null != save.DummyList[2].displayData.P
        and "null" != str(save.DummyList[2].displayData.P):
        this._PetString = str(save.DummyList[2].displayData.P)
    if "PlayerSelect" != getCurrentSceneName():
        save.DummyList[2].displayData.PlayerEquipmentOrder[2] = []
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        save.DummyList[2].displayData.PlayerEquipmentOrder[2].push("Blank")
        for index in range(2):
            this._DummyRepeatIndex = index
            for index2 in range(len(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(this._DummyRepeatIndex)])):
                if str(save.DummyList[2].displayData.PlayerEquipmentOrder[floor(this._DummyRepeatIndex)][index2]) in save.ItemDefinitionsGET:
                    if "Lava_Flame2" != this._PlayerID
                        and save.DummyList[2].displayData.PlayerEquipmentOrder[floor(this._DummyRepeatIndex)][index2] in CustomLists.RANDOlist[64 = ChangeExistingPlayer]:
                        save.DummyList[2].displayData.PlayerEquipmentOrder[floor(this._DummyRepeatIndex)][index2] = "Blank"
                else:
                    save.DummyList[2].displayData.PlayerEquipmentOrder[floor(this._DummyRepeatIndex)][index2] = "Blank"
        this._PlayerEquipmentOrder = save.DummyList[2].displayData.PlayerEquipmentOrder
        this.actor.moveToBottom()
        if null != save.DummyList[2].displayData.PlayerClass:
            this._PlayerClass = save.DummyList[2].displayData.PlayerClass
        else:
            this._PlayerClass = 1
        if null != save.DummyList[2].displayData.P0:
            this._Pinfo[0] = save.DummyList[2].displayData.P0
        if this._Pinfo[0] != 0:
            if this._Pinfo[0] == 1:
                this.actor.setXVelocity(0)
                this.actor.setYVelocity(0)
                this.actor.setAnimation("Da")
                this.actor.setCurrentFrame(
                    this.actor.getNumFrames() - 1
                )
                save.PlayerMoveMaps[0][this._PlayerID] = 7
            else:
                this.actor.setAnimation(str(this._Pinfo[0]))
        if this.actor.getXCenter() < save.NodeX[floor(this._PlayerNode)] + 10:
            this.actor.setXCenter(
                save.NodeX[floor(this._PlayerNode)] + 10
            )
        elif this.actor.getXCenter() > save.NodeLength[floor(this._PlayerNode)] - 10:
            this.actor.setXCenter(
                save.NodeLength[floor(this._PlayerNode)] - 10
            )
        if null != save.DummyList[2].displayData.SAWLFstats:
            this._Pinfo[1] = save.DummyList[2].displayData.SAWLFstats
        this._Pinfo[2] = ""
        this._Pinfo[3] = 0
        if null != save.DummyList[2].displayData.GN:
            this._Pinfo[2] = save.DummyList[2].displayData.GN
        if null != save.DummyList[2].displayData.Gi:
            this._Pinfo[3] = save.DummyList[2].displayData.Gi
    else:
        this.actor.setCurrentFrame(randomInt(0, 3))
        this._PlayerEquipmentOrder = save.PlayerDATABASE[this._PlayerID].EquipmentOrder
        this._MouseClickX = 960
        this._PlayerClass = save.PlayerDATABASE[this._PlayerID].CharacterClass
if this._PlayerClass > 1:
    if this._PlayerClass < 5:
        if this._PlayerClass == 3:
            this.actor.setFilter([createHueFilter(215)])
            s = 0
            r = 239
            this.actor.setFilter([createTintFilter(255 << 16 | r << 8 | s, 0.07)])
        elif this._PlayerClass == 4:
            this.actor.setFilter([createSaturationFilter(0)])
        else:
            this.actor.setFilter([createHueFilter(10)])
    elif this._PlayerClass < 6:
        this.actor.setFilter([createHueFilter(136)])
        s = 255
        r = 0
        this.actor.setFilter([createTintFilter(255 << 16 | r << 8 | s, 0.07)])
    elif this._PlayerClass < 18:
        this.actor.setFilter([createHueFilter(182)])
    elif this._PlayerClass < 30:
        this.actor.setFilter([createHueFilter(300)])
    elif this._PlayerClass < 250:
        this.actor.setFilter([createHueFilter(90)])
if _PlayerID_value:
    this.actor.clearFilters()
    this.actor.setFilter([createHueFilter(182)])
    s = 51
    r = 0
    this.actor.setFilter([createTintFilter(255 << 16 | r << 8 | s, 0.07)])
this.actor.makeAlwaysSimulate()
this._PlayerDirection = 1
this._AttackIndex2 = 0
this._AttackIndex = 0
if _PlayerID_value:
    this.actor.growTo(4, 4, 0.01, Easing.linear)
elif "PlayerSelect" == getCurrentSceneName():
    this.actor.growTo(round(this._PlayerSize)
      / 100, round(this._PlayerSize)
      / 100, 0.5, Easing.quadOut)
else:
    this.actor.growTo(round(this._PlayerSize)
      / 100, round(this._PlayerSize)
      / 100, 0.01, Easing.linear)
this._TargetEnemyTEMP = this.actor
this._NodeChangesPerSec = 0
this._SceneTransition = 0.2
if _PlayerID_value2:
    if save.CurrentMap in CustomLists.MapType[0]:
        if this.actor.getXCenter() - getScreenX() > 480:
            this._PlayerDirection = 0
            if _PlayerID_value:
                this.actor.growTo(-4, 4, 0.01, Easing.linear)
            else:
                this.actor.growTo(round(-1 * this._PlayerSize)
                  / 100, round(this._PlayerSize)
                  / 100, 0.01, Easing.linear)
        else:
            this._PlayerDirection = 1
            if _PlayerID_value:
                this.actor.growTo(4, 4, 0.01, Easing.linear)
            else:
                this.actor.growTo(round(this._PlayerSize)
                  / 100, round(this._PlayerSize)
                  / 100, 0.01, Easing.linear)
    elif save.PlayerMoveMaps[0][this._PlayerID] == 1:
        this._DummyDistanceBEST = 50000000
        for index3 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
            if save.MonsterAlive[index3 + 1] == 1
                and save.MapMonstersList[index3].ActorEvents_1._MonsterNODE == this._PlayerNode
                and save.PlayerAutoMoveTOGGLE == 1:
                this._DummyDistance = abs(
                    this.actor.getXCenter()
                    - (
                        save.MapMonstersList[index3].getX()
                        + save.MapMonstersList[index3].ActorEvents_1._Monster0ffsetX
                    )
                )
                if this._DummyDistance < this._DummyDistanceBEST:
                    this._DummyDistanceBEST = this._DummyDistance
                    this._TargetEnemy = save.MapMonstersList[index3]
        if this._DummyDistanceBEST != 50000000:
            if this.actor.getXCenter() > this._TargetEnemy.getX() + this._TargetEnemy.ActorEvents_1._Monster0ffsetX:
                this._PlayerDirection = 0
                this.actor.setXVelocity(
                    -1
                    * PlayerSpeed()
                )
                if _PlayerID_value:
                    this.actor.growTo(-4, 4, 0.01, Easing.linear)
                else:
                    this.actor.growTo(round(-1 * this._PlayerSize)
                      / 100, round(this._PlayerSize)
                      / 100, 0.01, Easing.linear)
            else:
                this._PlayerDirection = 1
                this.actor.setXVelocity(PlayerSpeed())
                if _PlayerID_value:
                    this.actor.growTo(4, 4, 0.01, Easing.linear)
                else:
                    this.actor.growTo(round(this._PlayerSize)
                      / 100, round(this._PlayerSize)
                      / 100, 0.01, Easing.linear)
if save.CurrentMap == -1:
    this._PlayerDirection = 1
    if _PlayerID_value:
        this.actor.growTo(4, 4, 0.01, Easing.linear)
    else:
        this.actor.growTo(round(this._PlayerSize)
          / 100, round(this._PlayerSize)
          / 100, 0.01, Easing.linear)
if _PlayerID_value2:
    this.actor.setAnimation("0")
    this.actor.setCurrentFrame(0)
    save.PlayerImgInst[0] = new BitmapWrapper(new Bitmap(getImageForActor(this.actor)))
    this.actor.setCurrentFrame(1)
    save.PlayerImgInst[1] = new BitmapWrapper(new Bitmap(getImageForActor(this.actor)))
    this.actor.setCurrentFrame(2)
    save.PlayerImgInst[2] = imginstACTOR(getImageForActor(this.actor))
    this.actor.setCurrentFrame(3)
    save.PlayerImgInst[3] = imginstACTOR(getImageForActor(this.actor))
    this.actor.setAnimation("1")
if _PlayerID_value2:
    this._JumpingFrames = []
    this._JumpingFrames.push(40)
    this._JumpingFrames.push(120)
    this._JumpingFrames.push(90)
    this._JumpingFrames.push(120)
    this._JumpingFrames.push(100)
    this._JumpingFrames.push(1000)
    this._RunningFrames = []
    this._RunningFrames.push(100)
    this._RunningFrames.push(100)
    this._RunningFrames.push(100)
    this._RunningFrames.push(100)
    this._RunningFrames.push(100)
    this._RunningFrames.push(100)
    this._SwordFrames = []
    this._SwordFrames.push(50)
    this._SwordFrames.push(100)
    this._SwordFrames.push(50)
    this._SwordFrames.push(100)
    this._SwordFrames.push(50)
    this._SwordFrames.push(50)
    this._SwordFrames.push(50)
if save.CurrentMap < 20 or save.CurrentMap > 23:
    runLater(10, this.actor):
        save.DummyText = this._PlayerID
        if this._PlayerDirection == 0:
            createRecycledActor(
                getActorType(91),
                this.actor.getX() - 5,
                this.actor.getY(), 1
            )
        else:
            createRecycledActor(
                getActorType(91),
                this.actor.getX() + 2,
                this.actor.getY(), 1
            )
if save.PlayerAutoMoveTOGGLE == 0:
    this.actor.setAnimation("0")
    this.actor.setXVelocity(0)
if this._PlayerID != save.UserInfo[0] and save.CurrentMap not in CustomLists.MapType[0]:
    this._DummyDistanceBEST = 50000000
    for index4 in range(len(save.MapMonstersList)):
        this._DummyDistance = pow(this.actor.getXCenter()
          - (save.MapMonstersList[index4].getX()
          + save.MapMonstersList[index4].ActorEvents_1._Monster0ffsetX), 2)
          + pow(1.5 * (this.actor.getYCenter()
          - (save.MapMonstersList[index4].getY()
          + save.MapMonstersList[index4].ActorEvents_1._Monster0ffsetY)), 2)
        if this._DummyDistance < this._DummyDistanceBEST:
            this._DummyDistanceBEST = this._DummyDistance
            this._dummydistance2 = index4
    if this._DummyDistanceBEST != 50000000:
        if save.MapMonstersList[floor(this._dummydistance2)].getXCenter() < this.actor.getXCenter():
            this._PlayerDirection = 0
            if _PlayerID_value:
                this.actor.growTo(-4, 4, 0.01, Easing.linear)
            else:
                this.actor.growTo(round(-1 * this._PlayerSize)
                  / 100, round(this._PlayerSize)
                  / 100, 0.01, Easing.linear)
        else:
            this._PlayerDirection = 1
            if _PlayerID_value:
                this.actor.growTo(4, 4, 0.01, Easing.linear)
            else:
                this.actor.growTo(round(this._PlayerSize)
                  / 100, round(this._PlayerSize)
                  / 100, 0.01, Easing.linear)
runPeriodically(
    10000,
    v(this, this._event_NodeChangeSec), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_IdleAnimationLoop)
)
runPeriodically(
    150,
    v(this, this._event_FindNewNode), this.actor
)
runPeriodically(
    50,
    v(this, this._event_Movement), this.actor
)
runPeriodically(
    50,
    v(this, this._event_ActionsAttacks), this.actor
)
runPeriodically(
    50,
    v(this, this._event_Results), this.actor
)
runPeriodically(
    50,
    v(this, this._event_ActionsCollecting), this.actor
)
runPeriodically(
    50,
    v(this, this._event_Results2), this.actor
)
runPeriodically(
    150,
    v(this, this._event_StopMoving), this.actor
)
runPeriodically(
    150,
    v(this, this._event_TakeDamage), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Die)
)
runPeriodically(
    120,
    v(this, this._event_DamageFlicker), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_JumpingS3NPC)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Minigamestuffs)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_displayData)
)
runPeriodically(
    150,
    v(this, this._event_OffScreen), this.actor
)
```

**Uses:** `PlayerSpeed`, `addListener`, `clearFilters`, `getLayerByName`, `getNumFrames`, `getX`, `getXCenter`, `getY`, `getYCenter`, `growTo`, `imginstACTOR`, `makeAlwaysSimulate`, `moveToBottom`, `moveToLayer`, `push`, `setAnimation`, `setCurrentFrame`, `setFilter`, `setXCenter`, `setXVelocity`, `setYVelocity`, `slice`, `split`, `v`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyText`, `EquipmentOrder`, `ItemDefinitionsGET`, `MapMonstersList`, `MonsterAlive`, `NodeLength`, `NodeX`, `PlayerAutoMoveTOGGLE`, `PlayerDATABASE`, `PlayerImgInst`, `PlayerMoveMaps`, `TakeDmgTimer`, `UserInfo`, `displayData`, `dummyMonsterNODE`  
