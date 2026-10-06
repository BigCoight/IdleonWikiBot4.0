# SceneEvents_3

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `RandostuffLANG[*][35]`

```python
this._ShowNewCharPopup = 0
save.Platforms[0] = 0
save.Platforms[1] = 13
getActor(14).setX(-1)
getActor(14).setY(0)
save.DummyText = "TrueOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
save.DummyText = "CameraOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
runLater(1000, null):
    if save.OptionsListAccount[520] == 0:
        save.OptionsListAccount[520] = 3
runLater(2000, null) given e:
    if not (save.Lv0[0] >= 34 and save.NPCdialogue.Grasslands_Gary < 10)
        and len(save.GetPlayersUsernames) > 1.5:
        if save.Lv0[0] < 25:
            if save.UserInfo[0] == save.GetPlayersUsernames[0]:
                e = save.PlayerDATABASE
                e = "Nothing" == e[str(save.GetPlayersUsernames[1])].AFKtarget
            else:
                e = false
        else:
            e = false
        if e:
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 20
            if Language() >= 0:
                t = str(DialogueETC("Lava_Flame2", StringTools.replace(str(CustomLists.RandostuffLANG[floor(Language())][35]), "[", str(save.GetPlayersUsernames[1])), 390, 120))
            else:
                t = str(DialogueETC("Lava_Flame2", "Oh_No!!_Your_2nd_player_"
                  + save.GetPlayersUsernames[1]
                  + "_is_doing_NOTHING!_Swap_to_them_and_go_somewhere_so_they_farm_resources_for_you!", 390, 120))
            save.DummyText2 = t
        elif save.UserInfo[0] == save.GetPlayersUsernames[1]
            and save.Lv0[0] < 3
            and save.Lv0[1] < 3
            and save.Lv0[3] < 3:
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 10
            save.DummyText2 = str(DialogueETC("Lava_Flame2", "Use_this_2nd_player_to_gather_resources_or_money!_You_need_to_leave_town_to_do_this...", 390, 106))
            runLater(4000, null) given e:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 8
                save.DummyText2 = str(DialogueETC("Lava_Flame2", "Go_here_to_start_mining_ore,_used_to_make_weapons!", 15, 227))
                runLater(3000, null) given e:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 5
                    save.DummyText2 = str(DialogueETC("Lava_Flame2", "..._or_go_here_to_fight_mushrooms_to_get_coins_for_the_Vault!", 714, 346))
                    runLater(5500, null) given e:
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 4
                        save.DummyText2 = str(DialogueETC("Lava_Flame2", "But_DONT_go_down_the_sewers_right_here...", 569, 347))
runLater(3000, null) given e:
    if Windwalker("TotalTitansKilled", 0, 0) >= Windwalker("TitanKillReqTown", save.CurrentMap, 0)
        and Windwalker("CompassTempest", 0, 0) == 1
        and save.OptionsListAccount[387] == 1
        and not (save.KillsLeft2Advance[floor(save.CurrentMap)][0] < 1):
        save.DummyText3 = "KillDialogueEarly"
        save.DummyNumber = 15
        save.DummyText2 = str(DialogueETC("Lava_Flame2", "You_need_to_defeat_the_World_1_boss_Amarok_in_normal_mode_and_complete_the_Crow's_Quest_to_unlock_World_2,_it_was_part_of_the_rules.", 525, 20))
getLastCreatedActor().makeAlwaysSimulate()
getActor(13).setY(-150)
this._LastMap = save.CurrentMap
getActor(2).setAnimation("Furnace")
eventStatus()
getActor(2).growTo(2, 2, 0.01, Easing.linear)
if save.GemItemsPurchased[103] == 1:
    getActor(3).setAnimation("AnvilG")
    getActor(3).setX(131)
else:
    getActor(3).setAnimation("Anvil")
getActor(3).growTo(2, 2, 0.01, Easing.linear)
getActor(4).setAnimation("ShopSmoke")
getActor(4).growTo(2, 2, 0.01, Easing.linear)
getActor(5).setAnimation("GrassShopKeep")
getActor(5).growTo(2, 2, 0.01, Easing.linear)
getActor(7).growTo(2, 2, 0.01, Easing.linear)
getActor(7).setAnimation("StatueMan")
this._HideMarble = 0
getActor(11).setAnimation("Chest")
getActor(11).growTo(2, 2, 0.01, Easing.linear)
getActor(12).setAnimation("Scripticus")
getActor(15).setAnimation("Grasslands_Gary")
getActor(16).setAnimation("Mr_Pigibank")
getActor(17).setAnimation("Builder_Bird")
getActor(19).setAnimation("Clown")
getActor(18).setAnimation("Bort")
save.NPCdialogue.Bort = 9999
getActor(20).setAnimation("Event_cardo")
if "On" != str(eventStatus()):
    recycleActor(getActor(20))
if save.OptionsListAccount[247] == 0:
    getActor(11).disableActorDrawing()
if save.OptionsListAccount[249] == 0:
    getActor(2).disableActorDrawing()
if save.NPCdialogue.Town_Marble < 3:
    this._HideMarble = 1
    getActor(7).disableActorDrawing()
    getActor(8).setAnimation("Town_Marble")
else:
    recycleActor(getActor(8))
save.DummyNumber5 = 0
save.DummyText3 = "Smile"
createRecycledActor(
    getActorType(672), 188, 71, 1
)
while 0 < 25:
    save.DummyText3 = str(["LeafB0", "LeafB1"][randomInt(0, 1)])
    save.DummyNumber = 0
    if randomFloat() < 0.18:
        createRecycledActor(
            getActorType(672), randomInt(649, 900), 205, 0
        )
    elif randomFloat() < 0.22:
        createRecycledActor(
            getActorType(672), randomInt(9, 308), 290, 0
        )
    elif randomFloat() < 0.5:
        createRecycledActor(
            getActorType(672), randomInt(16, 905), 402, 0
        )
    elif randomFloat() < 0.22:
        createRecycledActor(
            getActorType(672), randomInt(757, 903), randomInt(26, 56), 0
        )
    else:
        createRecycledActor(
            getActorType(672), randomInt(113, 642), 101, 0
        )
save.CurrentMap = 0
this._SceneEventsn = "SceneEvents_3"
save.SceneEvents_n = "SceneEvents_3"
i = ArbitraryCode("LevelReqPortals")
save.DummyNumber = i
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for i in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[i]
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
save.DoOnce
setValueForScene(
    save.SceneEvents_n, "_PortalsXY", []
)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(234)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(800)
this._dummyList.push(131)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(906)
this._dummyList.push(344)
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
this._IdlePlatforms.push(11)
this._IdlePlatforms.push(12)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(3)
this._dummyList.push(13)
this._dummyList.push(17)
this._dummyList.push(18)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(3)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
this._dummyList.push(4)
this._dummyList.push(5)
this._dummyList.push(15)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(7)
this._dummyList.push(8)
this._dummyList.push(9)
this._dummyList.push(10)
this._dummyList.push(14)
this._dummyList.push(16)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(12)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(1)
this._dummyList.push(3)
this._dummyList.push(3)
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(1)
this._dummyList.push(2)
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(2)
this._dummyList.push(2)
this._dummyList.push(3)
this._dummyList.push(3)
this._dummyList.push(3)
this._dummyList.push(3)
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
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(675)
this._dummyList.push(141)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(675)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(141)
this._dummyList.push(0)
this._dummyList.push(229)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(229)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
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
this._dummyList = []
this._dummyList.push(0)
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
save.NodeX[0] = 93
save.NodeX[1] = 626
save.NodeX[2] = 375
save.NodeX[3] = 7
save.NodeX[4] = 7
save.NodeX[5] = 37
save.NodeX[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 22
save.NodeX[7] = 930
save.NodeX[8] = 696
save.NodeX[9] = 53
save.NodeX[10] = 196
save.NodeX[11] = 399
save.NodeX[12] = 465
save.NodeX[13] = 182
save.NodeX[14] = 434
save.NodeX[15] = 297
save.NodeX[16] = 363
save.NodeX[17] = 413
save.NodeX[18] = 540
save.NodeLength[0] = 715
save.NodeLength[1] = 954
save.NodeLength[2] = 628
save.NodeLength[3] = 376
save.NodeLength[4] = 954
save.NodeLength[5] = 37
save.NodeLength[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 22
save.NodeLength[7] = 930
save.NodeLength[8] = 696
save.NodeLength[9] = 53
save.NodeLength[10] = 196
save.NodeLength[11] = 604
save.NodeLength[12] = 549
save.NodeLength[13] = 182
save.NodeLength[14] = 434
save.NodeLength[15] = 297
save.NodeLength[16] = 363
save.NodeLength[17] = 413
save.NodeLength[18] = 540
save.NodeY[0] = 122
save.NodeY[1] = 226
save.NodeY[2] = 253
save.NodeY[3] = 312
save.NodeY[4] = 421
save.NodeY[5] = 312
save.NodeY[6] = 226
save.NodeY[7] = 421
save.NodeY[8] = 421
save.NodeY[9] = 421
save.NodeY[10] = 421
save.NodeY[11] = 309
save.NodeY[12] = 336
save.NodeY[13] = 122
save.NodeY[14] = 421
save.NodeY[15] = 312
save.NodeY[16] = 421
save.NodeY[17] = 122
save.NodeY[18] = 122
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
if save.OptionsList[17] == 1:
    save.QuestComplete.Secretkeeper1 = 1
if save.QuestComplete.Scripticus8 == 0 and save.CharacterClass > 1:
    save.QuestStatus.Scripticus8[1] = 1
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if len(save.QuestStatus.Scripticus4) < 3:
    save.QuestStatus.Scripticus4.push(0)
    save.QuestStatus.Scripticus4.push(0)
if this._LastMap == 6:
    save.dummyMonsterNODE = 3
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
elif this._LastMap == 1:
    save.dummyMonsterNODE = 4
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[2][0]
elif this._LastMap == 50:
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0]
elif this._LastMap == 8:
    save.dummyMonsterNODE = 4
    save.OptionsList[6] = 670
else:
    save.dummyMonsterNODE = 4
    save.OptionsList[6] = randomInt(250, 670)
save.OptionsList[6] -= 24
e = save.PlayerMoveMaps[2]
s = str(save.UserInfo[0])
e[s] = save.dummyMonsterNODE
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
e = save.OtherPlayers
s = str(save.UserInfo[0])
e[s] = getLastCreatedActor()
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
    getActorType(47), 3, 234, 2
)
save.dummyActor = []
save.dummyActor.push(0)
save.dummyActor.push(1)
save.dummyActor.push(save.KillsLeft2Advance[floor(save.CurrentMap)][floor(save.dummyActor[0])])
createRecycledActor(
    getActorType(47), 800, 131, 1
)
getLastCreatedActor().moveToBottom()
i = []
save.dummyActor = i
save.dummyActor.push(1)
save.dummyActor.push(1)
save.dummyActor.push(save.KillsLeft2Advance[floor(save.CurrentMap)][floor(save.dummyActor[0])])
createRecycledActor(
    getActorType(47), 906, 344, 2
)
getActor(14).sendToBack()
getActor(13).sendToBack()
e = save.PlayerDATABASE
if e[str(save.GetPlayersUsernames[0])].Lv0[0] > 16:
    save.DummyNumber5 = 0
    save.DummyText3 = "Doggy"
    createRecycledActor(
        getActorType(358), 258, 80, 0
    )
if "On" == str(eventStatus()) and save.CurrentMap == 0:
    save.dummyMonsterNODE = 2
    save.dummyMonsterTYPE = "Critter11"
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    save.dummyMonsterNODE = 2
    save.dummyMonsterTYPE = "Critter11"
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    for index in range(4):
        save.dummyMonsterNODE = 0
        save.dummyMonsterTYPE = "Critter11"
        createRecycledActor(
            getActorType(356),
            randomInt(
                floor(save.NodeX[floor(save.dummyMonsterNODE)]),
                floor(save.NodeLength[floor(save.dummyMonsterNODE)])
            ),
            save.NodeY[floor(save.dummyMonsterNODE)], 0
        )
    save.dummyMonsterNODE = 1
    save.dummyMonsterTYPE = "Critter11"
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    save.dummyMonsterNODE = 1
    save.dummyMonsterTYPE = "Critter11"
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    save.dummyMonsterNODE = 3
    save.dummyMonsterTYPE = "Critter11"
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    save.dummyMonsterNODE = 3
    save.dummyMonsterTYPE = "Critter11"
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
runPeriodically(
    100,
    v(this, this._event_01sec), null
)
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal1)
)
this.addListener(
    getRegion(3).whenMousedOver,
    v(this, this._event_DesertPortal)
)
this.addListener(
    getRegion(2).whenMousedOver,
    v(this, this._event_Portal12)
)
this.addListener(
    getRegion(5).whenMousedOver,
    v(this, this._event_Forge)
)
this.addListener(
    getRegion(6).whenMousedOver,
    v(this, this._event_Anvil)
)
this.addListener(
    getRegion(7).whenMousedOver,
    v(this, this._event_Statue)
)
this.addListener(
    getRegion(8).whenMousedOver,
    v(this, this._event_Shop)
)
this.addListener(
    getRegion(9).whenMousedOver,
    v(this, this._event_EventShop)
)
this.addListener(
    getRegion(10).whenMousedOver,
    v(this, this._event_Chest)
)
this.addListener(
    getRegion(11).whenMousedOver,
    v(this, this._event_Stamps)
)
this.addListener(
    getRegion(12).whenMousedOver,
    v(this, this._event_Tasks)
)
this.addListener(
    getRegion(4).whenMousedOver,
    v(this, this._event_Portalsewer)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_CreateNewChar)
)
this.addListener(
    getRegion(13).whenMousedOver,
    v(this, this._event_arcade)
)
```

**Uses:** `ArbitraryCode`, `DialogueETC`, `Language`, `NetworkMove`, `ServerName`, `Windwalker`, `addListener`, `disableActorDrawing`, `eventStatus`, `getX`, `growTo`, `makeAlwaysSimulate`, `moveToBottom`, `push`, `sendToBack`, `setAnimation`, `setX`, `setY`, `v`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `DamagePixels`, `DoOnce`, `DummyNumber`, `DummyNumber5`, `DummyText`, `DummyText2`, `DummyText3`, `FamilyValuesMap`, `GemItemsPurchased`, `GetPlayersUsernames`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `Lv0`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `NPCdialogue`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerDATABASE`, `PlayerMoveMaps`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
