# ActorEvents_131

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Click](#_event_click)
- [_event_Updating](#_event_updating)

---

### _event_Click

**Tables:** `AnvilProductionInfo[*][3]`, `RANDOlist[11][*]`, `WorshipNODESnETC[*][0]`, `WorshipNODESnETC[*][1][*]`

```python
AnvilProductionInfo_entry = CustomLists.AnvilProductionInfo[floor(this._IndexOG)][3]
if this.wrapper.enabled:
    if this._PixelType == 25:
        if getMouseX() > 551 and getMouseX() < 916 and getMouseY() > 474:
            for index in range(len(save.AttackLoadout)):
                save.DummyNumber3 = index
                for index2 in range(len(save.AttackLoadout[floor(save.DummyNumber3)])):
                    if save.AttackLoadout[floor(save.DummyNumber3)][index2] == this._IconSelected:
                        save.AttackLoadout[floor(save.DummyNumber3)][index2] = "Null"
            save.AttackLoadout[floor(save.OptionsList[1])][floor((getMouseX() - 551)
              / 61)] = this._IconSelected
            save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[16] = 1
            save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[1] = -50
            save.OptionsListAccount[130] = 1
        elif getMouseX() < 580 and getMouseY() < 470:
            for index3 in range(len(save.AttackLoadout)):
                save.DummyNumber3 = index3
                for index4 in range(len(save.AttackLoadout[floor(save.DummyNumber3)])):
                    if save.AttackLoadout[floor(save.DummyNumber3)][index4] == this._IconSelected:
                        save.AttackLoadout[floor(save.DummyNumber3)][index4] = "Null"
            save.PixelHelperActor[3].ActorEvents_201._GenINFO[28] = 1
            save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[16] = 1
            save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[1] = -50
        recycleActor(this.actor)
    elif this._PixelType == 4:
        if getMouseY() < 375
            and this._PersonalList1[0] == 1
            and this._PersonalList1[4] != -1:
            save.ShrineInfo[floor(this._PersonalList1[3])][0] = save.CurrentMap
            save.ShrineInfo[floor(this._PersonalList1[3])][1] = this._PersonalList1[4]
            save.ShrineInfo[floor(this._PersonalList1[3])][2] = round(this.actor.getX()
              + getScreenX() - 45)
            if Ninja("EmporiumBonus", 19, 0) == 0:
                save.ShrineInfo[floor(this._PersonalList1[3])][4] = 0
            e = 0
            t = getActorsOfType(getActorType(358))
            while e < len(t):
                i = t[e]
                e += 1
                if not (null == i or i.dead or i.recycled):
                    if "Shrine" == i.getAnimation()
                        and this._PersonalList1[3] == i.ActorEvents_358._PersonalLIST[0]:
                        recycleActor(i)
            save.DummyNumber5 = this._PersonalList1[3]
            save.DummyText3 = "Shrine"
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[31] = -3
            createRecycledActor(
                getActorType(358),
                save.ShrineInfo[floor(this._PersonalList1[3])][2],
                save.NodeY[floor(save.ShrineInfo[floor(this._PersonalList1[3])][1])]
                  - 82, 0
            )
            save.DummyNumber = Shrine(-1 = Primordial Shrine)
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[22] = -1
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[23] = -1
        recycleActor(this.actor)
    elif this._PixelType == 3:
        if IsXYmouseWithinBounds(156, 326, 73, 456) == 1
            and save.PixelHelperActor[8].ActorEvents_481._GenINFO[4] == 1:
            this._PersonalList1[2] = -1
            for index5 in range(4):
                if IsXYmouseWithinBounds(170, 307, 114 + 95 * index5, 158 + 95 * index5) == 1:
                    this._PersonalList1[2] = floor((getMouseX() - 170) / 47)
                      + (96 + 3 * index5)
                    if save.OptionsListAccount[406] == 4:
                        save.OptionsListAccount[406] = 5
            if this._PersonalList1[2] != -1:
                this._PersonalList1[7] = 1
        elif IsXYmouseWithinBounds(185, 746, 73, 447) == 1:
            this._PersonalList1[2] = floor((getMouseX() - 185) / 47) + 12
                * floor((getMouseY() - 73) / 47)
            if save.FlagUnlock[floor(this._PersonalList1[2])] == -11
                and "CogSm" not in str(save.CogOrder[floor(this._PersonalList1[0])]):
                this._PersonalList1[7] = 1
            if save.OptionsListAccount[406] == 2:
                save.OptionsListAccount[406] = 3
            if save.OptionsListAccount[406] == 6:
                save.OptionsListAccount[406] = 7
        elif IsXYmouseWithinBounds(2, 138, 75, 306) == 1:
            this._PersonalList1[2] = floor((getMouseX() - 2) / 47) + 3
                * floor((getMouseY() - 75) / 47)
                  + (108 + 15 * save.PixelHelperActor[8].ActorEvents_481._GenINFO[6])
            if round(this._PersonalList1[2] - 108) < WorkbenchStuff("CogSlots", 0, 0):
                this._PersonalList1[7] = 1
        elif IsXYmouseWithinBounds(158, 777, 65, 455) == 1
            and ResearchStuff("SmallCogSlotsUnlocked", 0, 0) == 1:
            this._PersonalList1[2] = round(228
              + (12 * floor((getMouseX() - 158) / 400)
              + floor((getMouseY() - 65) / 33)))
            if save.FlagUnlock[round(96 + (12 * floor((getMouseX() - 158) / 400) + floor((getMouseY() - 65) / 33)))] == -11:
                this._PersonalList1[7] = 1
        if this._PersonalList1[7] == 1:
            this._PersonalList1[7] = 0
            if this._PersonalList1[0] >= 96
                and this._PersonalList1[0] < 108
                or this._PersonalList1[2] >= 96
                and this._PersonalList1[2] < 108:
                if "Player_" in str(save.CogOrder[floor(this._PersonalList1[0])]):
                    e = save.PlayerDATABASE
                    if e[str(save.CogOrder[floor(this._PersonalList1[0])]).substring(7, len(str(save.CogOrder[floor(this._PersonalList1[0])])))].Lv0[8] > CustomLists.RANDOlist[11][floor((this._PersonalList1[2] - 96) / 3)]:
                        if "Blank" == save.CogOrder[floor(this._PersonalList1[2])]:
                            this._PersonalList1[7] = 1
                        elif "Player_" in str(save.CogOrder[floor(this._PersonalList1[2])]):
                            e = save.PlayerDATABASE
                            if e[str(save.CogOrder[floor(this._PersonalList1[2])]).substring(7, len(str(save.CogOrder[floor(this._PersonalList1[2])])))].Lv0[8] > CustomLists.RANDOlist[11][floor((this._PersonalList1[0] - 96) / 3)]:
                                this._PersonalList1[7] = 1
            elif this._PersonalList1[2] >= 228 and this._PersonalList1[2] < 252:
                if "CogSm" in str(save.CogOrder[floor(this._PersonalList1[0])]):
                    this._PersonalList1[7] = 1
            elif not (this._PersonalList1[0] >= 228
                and this._PersonalList1[0] < 252
                and "CogSm" not in str(save.CogOrder[floor(this._PersonalList1[2])])
                and "Blank" != save.CogOrder[floor(this._PersonalList1[2])]):
                this._PersonalList1[7] = 1
            if "CogSm" in str(save.CogOrder[floor(this._PersonalList1[2])])
                and "CogSm" not in str(save.CogOrder[floor(this._PersonalList1[0])]):
                this._PersonalList1[7] = 0
            if this._PersonalList1[7] == 1:
                if this._PersonalList1[0] == this._PersonalList1[2]:
                    if this._PersonalList1[10] == 0:
                        if this._PersonalList1[0] != save.PixelHelperActor[8].ActorEvents_481._GenINFO[16]:
                            if save.PixelHelperActor[8].ActorEvents_481._GenINFO[20] == 1
                                and "Player_" not in str(save.CogOrder[floor(this._PersonalList1[0])]):
                                if "CogZ" not in str(save.CogOrder[floor(this._PersonalList1[0])])
                                    and "CogY" not in str(save.CogOrder[floor(this._PersonalList1[0])]):
                                    save.CogOrder[floor(this._PersonalList1[0])] = "Blank"
                                    save.CogMap[floor(this._PersonalList1[0])] = new StringMap()
                                    TaskProgress(2, 1, "add", 1)
                                    save.PixelHelperActor[8].ActorEvents_481._GenINFO[16] = -1
                                    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "i"
                                      + (if this._PersonalList1[0] > 107 and this._PersonalList1[0] < 228 then str(round(this._PersonalList1[0]
                                      - 15 * save.PixelHelperActor[8].ActorEvents_481._GenINFO[6])) else str(this._PersonalList1[0]))
                                    save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff")
                                    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "m"
                                    save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff2")
                            else:
                                save.PixelHelperActor[8].ActorEvents_481._GenINFO[11] = this._PersonalList1[0]
                                save.PixelHelperActor[8].ActorEvents_481._GenINFO[16] = this._PersonalList1[0]
                        else:
                            save.PixelHelperActor[8].ActorEvents_481._GenINFO[16] = -1
                elif this._PersonalList1[10] == 1:
                    save.CogOrder[floor(this._PersonalList1[0])] = save.CogOrder[floor(this._PersonalList1[2])]
                    save.CogMap[floor(this._PersonalList1[0])] = save.CogMap[floor(this._PersonalList1[2])]
                    save.CogOrder[floor(this._PersonalList1[2])] = this._PersonalList1[3]
                    save.CogMap[floor(this._PersonalList1[2])] = this._PersonalList1[4]
                    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "i"
                      + (if this._PersonalList1[0] > 107 and this._PersonalList1[0] < 228 then str(round(this._PersonalList1[0]
                      - 15 * save.PixelHelperActor[8].ActorEvents_481._GenINFO[6])) else str(this._PersonalList1[0]))
                    save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff")
                    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "i"
                      + (if this._PersonalList1[2] > 107 and this._PersonalList1[2] < 228 then str(round(this._PersonalList1[2]
                      - 15 * save.PixelHelperActor[8].ActorEvents_481._GenINFO[6])) else str(this._PersonalList1[2]))
                    save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff")
                    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "m"
                    save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff2")
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[14] = -1
        recycleActor(this.actor)
    elif this._PixelType == 1:
        if getMouseY() > 135
            and getMouseY() < 430
            and getMouseX() > 640
            and getMouseX() < 935:
            save.DummyNumber3 = round(
                floor((getMouseX() - 640) / 74)
                + 4 * floor((getMouseY() - 135) / 74)
                + 16 * save.InventorySelected
            )
            if "Blank" == save.InventoryOrder[floor(save.DummyNumber3)]:
                save.InventoryOrder[floor(save.DummyNumber3)] = this._OrderTxt
                save.ItemQuantity[floor(save.DummyNumber3)] = this._QtyNum
                save.AnvilPA[floor(this._IndexOG)][0] -= this._QtyNum
                save.AnvilPA[floor(this._IndexOG)][1] -= this._QtyNum
                  * AnvilProduceStats("ProdExpBonus")
                  * AnvilProductionInfo_entry
                giveEXP(
                    2, this._QtyNum
                    * AnvilProduceStats("ProdExpBonus") * AnvilProductionInfo_entry
                )
            elif save.InventoryOrder[floor(save.DummyNumber3)] == this._OrderTxt:
                save.DummyNumber4 = save.ItemQuantity[floor(save.DummyNumber3)]
                if save.DummyNumber4 + this._QtyNum < MaxCapacity("bCraft"):
                    save.ItemQuantity[floor(save.DummyNumber3)] = min(save.DummyNumber4
                      + this._QtyNum, MaxCapacity("bCraft"))
                    save.AnvilPA[floor(this._IndexOG)][0] = max(0, save.AnvilPA[floor(this._IndexOG)][0]
                      - (save.ItemQuantity[floor(save.DummyNumber3)] - save.DummyNumber4))
                    save.AnvilPA[floor(this._IndexOG)][1] -= (save.ItemQuantity[floor(save.DummyNumber3)]
                      - save.DummyNumber4)
                        * AnvilProduceStats("ProdExpBonus") * AnvilProductionInfo_entry
                    giveEXP(
                        2,
                        (
                            save.ItemQuantity[floor(save.DummyNumber3)]
                            - save.DummyNumber4
                        )
                        * AnvilProduceStats("ProdExpBonus") * AnvilProductionInfo_entry
                    )
            save.PixelHelperActor[3].ActorEvents_201._GenINFO[5] = 1
        recycleActor(this.actor)
    elif this._PixelType == 2:
        if this._PersonalList1[0] == 1 and this._PersonalList1[4][1] != -1:
            if save.QuestComplete.Hoggindaz4 == 0:
                save.QuestStatus.Hoggindaz4[1] += 1
            save.PixelHelperActor[7].ActorEvents_340._GenINFO[51] = round(save.PixelHelperActor[7].ActorEvents_340._GenINFO[51]
              - WorshipStuff("NewTowerCost", this._PersonalList1[3]))
            this._PersonalList1[4][0] = this._PersonalList1[3]
            this._PersonalList1[4][2] = round(this.actor.getX() + getScreenX())
            this._PersonalList1[4][4] = -1
            this._PersonalList1[4][5] = 1
            save.DummyText3 = "Tower"
            t = this._PersonalList1[4][0]
            save.DummyNumber5 = t
            if WorshipStuff("TrialType", save.CurrentMap) == 0:
                if save.DummyNumber5 != 2:
                    save.PixelHelperActor[7].ActorEvents_340._GenINFO[74] = 0
                e = 0
                t = getActorsOfType(getActorType(358))
                while e < len(t):
                    i = t[e]
                    e += 1
                    if not (null == i or i.dead or i.recycled):
                        if "Tower" == i.getAnimation()
                            and i.ActorEvents_358._PersonalLIST[0] == save.DummyNumber5:
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[88] = 0
            elif WorshipStuff("TrialType", save.CurrentMap) == 1:
                e = 0
                t = getActorsOfType(getActorType(358))
                while e < len(t):
                    i = t[e]
                    e += 1
                    if not (null == i or i.dead or i.recycled):
                        if "Tower" == i.getAnimation()
                            and i.ActorEvents_358._PersonalLIST[0] == save.DummyNumber5:
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[74] = 0
            elif WorshipStuff("TrialType", save.CurrentMap) == 2:
                if len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56]) >= 4:
                    save.PixelHelperActor[7].ActorEvents_340._GenINFO[74] = 0
            elif WorshipStuff("TrialType", save.CurrentMap) == 6
                and len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56]) >= 5:
                save.PixelHelperActor[7].ActorEvents_340._GenINFO[74] = 0
            save.DummyNumber4 = len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56])
            save.DummyNumber3 = CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1][CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0].indexOf(this._PersonalList1[4][1])]
            createRecycledActor(
                getActorType(358), this._PersonalList1[4][2] - 29,
                round(save.NodeY[floor(this._PersonalList1[4][1])] - 37), 0
            )
            this._PersonalList1[4][6] = getLastCreatedActor()
            save.DummyText3 = "Wizard"
            save.DummyNumber5 = this._PersonalList1[4][0]
            save.DummyNumber4 = len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56])
            save.DummyNumber3 = CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1][CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0].indexOf(this._PersonalList1[4][1])]
            save.DummyList = []
            save.DummyList.push(getLastCreatedActor())
            createRecycledActor(
                getActorType(358), this._PersonalList1[4][2] - 31,
                round(save.NodeY[floor(this._PersonalList1[4][1])] - 46), 0
            )
            this._PersonalList1[4][7] = getLastCreatedActor()
            this._PersonalList1[4][8] = TowerStats("atkcd", this._PersonalList1[4][0], 1)
            this._PersonalList1[4][9] = ""
            this._PersonalList1[4][10] = new StringMap()
            this._PersonalList1[4][11] = ceil(0.6
              * WorshipStuff("NewTowerCost", this._PersonalList1[3]))
            save.PixelHelperActor[7].ActorEvents_340._GenINFO[56].push(this._PersonalList1[4])
            save.PixelHelperActor[7].ActorEvents_340._TRIGGEREDtext = "z"
            save.PixelHelperActor[7].shout("_customEvent_WorshipStuff")
        recycleActor(this.actor)
```

**Uses:** `AnvilProduceStats`, `IsXYmouseWithinBounds`, `MaxCapacity`, `Ninja`, `ResearchStuff`, `Shrine`, `TaskProgress`, `TowerStats`, `WorkbenchStuff`, `WorshipStuff`, `getAnimation`, `getX`, `giveEXP`, `indexOf`, `push`, `shout`, `substring`  
**Reads:** `AnvilPA`, `AttackLoadout`, `CogMap`, `CogOrder`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText3`, `FlagUnlock`, `InventoryOrder`, `InventorySelected`, `ItemQuantity`, `NodeY`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `QuestComplete`, `QuestStatus`, `ShrineInfo`  

### _event_Updating

**Inputs:** `e`

**Tables:** `WorshipNODESnETC[*][0][*]`, `WorshipNODESnETC[*][0][0]`, `WorshipNODESnETC[*][1]`, `WorshipNODESnETC[*][1][*]`, `WorshipNODESnETC[*][1][0]`

```python
WorshipNODESnETC_entry = len(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1])
if this.wrapper.enabled and (this._PixelType in (9999, 4, 3, 2, 25, 1)):
    if this._PixelType == 3:
        if this._PersonalList1[10] == 0:
            if DistanceEqn(this.actor.getX(), this.actor.getY(), this._PersonalList1[8], this._PersonalList1[9]) > 15:
                if save.OptionsListAccount[34] == 0:
                    this._PersonalList1[1].set_alpha(0.5)
                    if "Player_" in str(save.CogOrder[floor(this._PersonalList1[0])]):
                        this._PersonalList1[5].set_alpha(0.5)
                        this._PersonalList1[6].set_alpha(0.5)
                        attachImageToActor(this._PersonalList1[5], this.actor, -16, -13, 1)
                        attachImageToActor(this._PersonalList1[6], this.actor, -38, -49, 1)
                    else:
                        attachImageToActor(this._PersonalList1[1], this.actor, -29, -23, 1)
                    this._PersonalList1[10] = 1
                else:
                    save.PopupType = 143
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
                    recycleActor(this.actor)
        elif IsXYmouseWithinBounds(185, 746, 73, 447) != 1
            or IsXYmouseWithinBounds(156, 326, 73, 456) == 1
            and save.PixelHelperActor[8].ActorEvents_481._GenINFO[4] == 1:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[14] = -1
        else:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[14] = floor((getMouseX()
              - 185) / 47) + 12
                * floor((getMouseY() - 73) / 47)
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[15] = save.CogMap[floor(this._PersonalList1[0])].h
            if not (save.PixelHelperActor[8].ActorEvents_481._GenINFO[14] >= 0
                and save.PixelHelperActor[8].ActorEvents_481._GenINFO[14] < 96):
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[14] = -1
    this.actor.setX(getMouseX())
    this.actor.setY(getMouseY())
    if this._PixelType == 2:
        save.BlockMovement = 1
        t = 0
        i = floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes"))
        while t < i:
            e = t++
            if getMouseX() > save.NodeX[e] - getScreenX() - 5
                and getMouseX() < save.NodeLength[e] - getScreenX() + 5
                and getMouseY() > save.NodeY[e] - getScreenY() - 80
                and getMouseY() < save.NodeY[e] - getScreenY() + 40:
                this.actor.setX(round(min(save.NodeLength[e]
                  - getScreenX() - 30, max(save.NodeX[e] - getScreenX() + 30, getMouseX()))))
                save.DummyNumber = e
                for s in range(len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56])):
                    if abs(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][s][2] - (this.actor.getX() + getScreenX())) < 61
                        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][s][1] == save.DummyNumber:
                        if this.actor.getX() + getScreenX() > save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][s][2]:
                            this.actor.setX(
                                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][s][2]
                                + (62 - getScreenX())
                            )
                        else:
                            this.actor.setX(
                                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][s][2]
                                  - 62
                                - getScreenX()
                            )
                this.actor.setX(round(min(save.NodeLength[e]
                  - getScreenX() - 30, max(save.NodeX[e] - getScreenX() + 30, this.actor.getX()))))
                this.actor.setY(round(save.NodeY[e] - getScreenY() - 29))
                if this._PersonalList1[5] == 1:
                    this._PersonalList1[4][1] = e
                    save.DummyNumber = 1
                    for index in range(len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56])):
                        if abs(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index][2] - (this.actor.getX() + getScreenX())) < 61
                            and save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index][1] == this._PersonalList1[4][1]:
                            save.DummyNumber = 0
                    if CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0][0] == e:
                        if CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1][0] == 1:
                            if this.actor.getX() > -80 + save.NodeLength[floor(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0][0])]:
                                save.DummyNumber = 0
                        elif this.actor.getX() < 80 + save.NodeX[floor(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0][0])]:
                            save.DummyNumber = 0
                    if CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0][round(WorshipNODESnETC_entry - 1)] == e:
                        if CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1][round(WorshipNODESnETC_entry - 1)] == 0:
                            if this.actor.getX() > -80 + save.NodeLength[floor(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0][round(WorshipNODESnETC_entry - 1)])]:
                                save.DummyNumber = 0
                        elif this.actor.getX() < 80 + save.NodeX[floor(CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0][round(WorshipNODESnETC_entry - 1)])]:
                            save.DummyNumber = 0
                    for index2 in range(len(getValueForScene(save.SceneEvents_n, "_PortalsXY"))):
                        if abs(getValueForScene(save.SceneEvents_n, "_PortalsXY")[index2][0] + 20 - (this.actor.getX() + getScreenX())) < 60
                            and save.NodeNeighbors[floor(getValueForScene(save.SceneEvents_n, "_PortalsXY")[index2][2])][0] == this._PersonalList1[4][1]:
                            save.DummyNumber = 0
                    if save.DummyNumber == 1:
                        this._PersonalList1[0] = 1
                    else:
                        this._PersonalList1[0] = 2
                break
            if e == round(getValueForScene(save.SceneEvents_n, "_NumberOfNodes") - 1):
                this._PersonalList1[0] = 2
        if this._PersonalList1[0] != this._PersonalList1[1]:
            removeImage(this._PersonalList1[2])
            this._PersonalList1[2] = addImgInst("TowerDefPlace"
              + this._PersonalList1[0] + ".png")
            attachImageToActor(this._PersonalList1[2], this.actor, -36, -55, 1)
            this._PersonalList1[1] = this._PersonalList1[0]
    elif this._PixelType == 4:
        save.BlockMovement = 1
        if getMouseY() < 375:
            this._PersonalList1[2].set_alpha(1)
            for index3 in range(floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes"))):
                if getMouseX() > save.NodeX[index3] - getScreenX() - 5
                    and getMouseX() < save.NodeLength[index3] - getScreenX() + 5
                    and getMouseY() > save.NodeY[index3] - getScreenY() - 80
                    and getMouseY() < save.NodeY[index3] - getScreenY() + 40:
                    this.actor.setX(round(min(save.NodeLength[index3]
                      - getScreenX() - 12, max(save.NodeX[index3] - getScreenX() + 30, getMouseX()))))
                    this.actor.setY(round(save.NodeY[index3] - getScreenY() - 46))
                    this._PersonalList1[4] = index3
                    save.DummyNumber = 1
                    for s in range(9): # walks save.ShrineInfo[0..8]
                        if abs(save.ShrineInfo[s][2] - (this.actor.getX() + getScreenX() - 45)) < 64
                            and save.ShrineInfo[s][1] == this._PersonalList1[4]
                            and save.CurrentMap == save.ShrineInfo[s][0]:
                            save.DummyNumber = 0
                    for s in range(len(getValueForScene(save.SceneEvents_n, "_PortalsXY"))):
                        if abs(save.NodeY[floor(getValueForScene(save.SceneEvents_n, "_PortalsXY")[s][2])] - save.NodeY[floor(this._PersonalList1[4])]) < 15
                            and abs(getValueForScene(save.SceneEvents_n, "_PortalsXY")[s][0] + 23 - (this.actor.getX() + getScreenX() - 8)) < 61:
                            save.DummyNumber = 0
                    if save.DummyNumber == 1:
                        this._PersonalList1[0] = 1
                    else:
                        this._PersonalList1[0] = 2
                    if save.NodeY[index3] - getScreenY() > 374:
                        this._PersonalList1[2].set_alpha(0)
                    break
                if index3 == round(getValueForScene(save.SceneEvents_n, "_NumberOfNodes") - 1):
                    this._PersonalList1[0] = 2
            if this._PersonalList1[0] != this._PersonalList1[1]:
                removeImage(this._PersonalList1[2])
                this._PersonalList1[2] = addImgInst("ShrinePlace"
                  + this._PersonalList1[0] + ".png")
                attachImageToActor(this._PersonalList1[2], this.actor, -36, -55, 1)
                this._PersonalList1[1] = this._PersonalList1[0]
        else:
            this._PersonalList1[2].set_alpha(0)
```

**Uses:** `DistanceEqn`, `IsXYmouseWithinBounds`, `WorshipStuff`, `addImgInst`, `getX`, `getY`, `setX`, `setY`, `set_alpha`  
**Reads:** `BlockMovement`, `CogMap`, `CogOrder`, `CurrentMap`, `CustomLists`, `DummyNumber`, `NodeLength`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `SceneEvents_n`, `ShrineInfo`  
