# ActorEvents_29

28 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_ANVIL](#_event_anvil)
- [_event_EXPdifferentials](#_event_expdifferentials)
- [_event_EquipmentTabs](#_event_equipmenttabs)
- [_event_FORGE](#_event_forge)
- [_event_FORGE2](#_event_forge2)
- [_event_INVENTORY](#_event_inventory)
- [_event_InventTabsHOLD](#_event_inventtabshold)
- [_event_ItemCraftcode](#_event_itemcraftcode)
- [_event_KillReqPortals](#_event_killreqportals)
- [_event_LASTUPDATEitembox](#_event_lastupdateitembox)
- [_event_LevelUps](#_event_levelups)
- [_event_OBOLS](#_event_obols)
- [_event_ObolUpgrades](#_event_obolupgrades)
- [_event_PlayerInfo](#_event_playerinfo)
- [_event_STATUES](#_event_statues)
- [_event_SelectItemForgeUPG](#_event_selectitemforgeupg)
- [_event_SelectItemInvent](#_event_selectiteminvent)
- [_event_Shop](#_event_shop)
- [_event_ShopObol](#_event_shopobol)
- [_event_SkillsInfo](#_event_skillsinfo)
- [_event_SkillsInfo2](#_event_skillsinfo2)
- [_event_StatuesObolCalc](#_event_statuesobolcalc)
- [_event_StatuesTabs](#_event_statuestabs)
- [_event_TALENTS](#_event_talents)
- [_event_Talents](#_event_talents)
- [_event_TalentslTabsAtks](#_event_talentsltabsatks)
- [_event_addobol](#_event_addobol)
- [init](#init)

---

### _event_ANVIL

**Inputs:** `e`

**Tables:** `ItemToCraftEXP[*][*][0]`, `ItemToCraftNAME`, `ItemToCraftNAME[*]`

```python
ItemToCraftEXP_entry = CustomLists.ItemToCraftEXP[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][0]
if this.wrapper.enabled:
    if save.MenuType2 == 2 and this._UIAnvilOn[26] == 0:
        save.PixelHelperActor[25].ActorEvents_670._GenINFO[173] = 1
        runLater(100, this.actor):
            save.PixelHelperActor[25].ActorEvents_670._GenINFO[173] = 0
        this._TriggerCraft = 0
        this._ScrollCircleINFO[50][0] = 0
        if "Tutorial" not in getCurrentSceneName():
            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
        runLater(1000 * (0.05 + round(100 * pow(0, 1.3)) / 100 * 0.4), this.actor):
            PlaySound("bAnvil" + randomInt(1, 3))
        runLater(1000 * (0.05 + round(100 * pow(1, 1.3)) / 100 * 0.4), this.actor):
            PlaySound("bAnvil" + randomInt(1, 3))
        runLater(1000 * (0.05 + round(100 * pow(2, 1.3)) / 100 * 0.4), this.actor):
            PlaySound("bAnvil" + randomInt(1, 3))
        UnlockHint(0, 12)
        save.ExpType = 2
        for t in range(5):
            if t + 1 == 1:
                setFilterForImage(
                    this.actor.getValue("ActorEvents_29", "_UIbutton" + (t + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton"
                  + (t + 1)))
        attachImageToActor(this._UIinventory[360], this.actor, 272, 432, 1)
        this._UIinventoryOn[360] = 1
        this._MenuType2TabPage = this._AnvilTabSelected
        this._MenuType2TabSelectedTEMP = save.MenuType2TabSelected
        attachImageToActor(this._UIAnvil[26], this.actor, 272, 71, 1)
        this._UIAnvilOn[26] = 1
        attachImageToActor(this._UIAnvil[27], this.actor, 280, 80, 1)
        this._UIAnvilOn[27] = 1
        attachImageToActor(this._UIAnvil[28], this.actor, 479, 80, 1)
        this._UIAnvilOn[28] = 1
        if save.MenuType2TabSelected == 0:
            clearFiltersForImage(this._UIAnvil[27])
        else:
            setFilterForImage(
                this._UIAnvil[27],
                createBrightnessFilter(-30)
            )
        if save.MenuType2TabSelected == 1:
            clearFiltersForImage(this._UIAnvil[28])
        else:
            setFilterForImage(
                this._UIAnvil[28],
                createBrightnessFilter(-30)
            )
        attachImageToActor(this._UIAnvil[31], this.actor, 299, 149, 1)
        this._UIAnvilOn[31] = 1
        for t in range(4):
            if len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) > t:
                attachImageToActor(this._UIAnvil[32
                  + t], this.actor, 315 + 131
                  * (t - 2 * floor(t / 2)), 241
                  + 102 * floor(t / 2), 1)
                this._UIAnvilOn[32 + t] = 1
        attachImageToActor(this._UIAnvil[36], this.actor, 463, 187, 1)
        this._UIAnvilOn[36] = 1
        attachImageToActor(this._UIAnvil[0], this.actor, 572, 71, 1)
        this._UIAnvilOn[0] = 1
        if this._AnvilItemTabsUnlocked < 6:
            e = 0
            while e < 5:
                t = e
                e += 1
                if t < this._AnvilItemTabsUnlocked:
                    attachImageToActor(this._UIAnvil[3
                      + t], this.actor, 580 + 56
                      * t, 80, 1)
                    this._UIAnvilOn[3 + t] = 1
                    if this._MenuType2TabPage == t:
                        clearFiltersForImage(this._UIAnvil[3 + t])
                    else:
                        setFilterForImage(
                            this._UIAnvil[3 + t],
                            createBrightnessFilter(-30)
                        )
        else:
            this._dummynumber = floor(this._MenuType2TabPage / 5)
            if this._AnvilItemTabsUnlocked - 5 * (this._dummynumber + 1) > 0:
                attachImageToActor(this._UIAnvil[1], this.actor, 903, 83, 1)
                this._UIAnvilOn[1] = 1
            if this._dummynumber != 0:
                attachImageToActor(this._UIAnvil[2], this.actor, 582, 83, 1)
                this._UIAnvilOn[2] = 1
            e = 0
            while e < 5:
                t = e
                e += 1
                if t + 5 * this._dummynumber < this._AnvilItemTabsUnlocked:
                    attachImageToActor(this._UIAnvil[3
                      + t], this.actor, 623 + 56
                      * t, 80, 1)
                    this._UIAnvilOn[3 + t] = 1
                    if this._MenuType2TabPage - 5 * floor(this._MenuType2TabPage / 5) == t:
                        clearFiltersForImage(this._UIAnvil[3 + t])
                    else:
                        setFilterForImage(
                            this._UIAnvil[3 + t],
                            createBrightnessFilter(-30)
                        )
        for t in range(16):
            GrowImgInstREAL(this._UIAnvil[8 + t], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIAnvil[8
              + t], this.actor, 602 + 74
              * (t - 4 * floor(t / 4)), 141
              + 72 * floor(t / 4), 1)
            this._UIAnvilOn[8 + t] = 1
        attachImageToActor(this._UIAnvil[24], this.actor, 911, 134, 1)
        setYForImage(this._UIAnvil[24], round(this._ScrollCircleY))
        this._UIAnvilOn[24] = 1
        attachImageToActor(this._UIAnvil[25], this.actor, 625, 432, 1)
        this._UIAnvilOn[25] = 1
        this._dummynumber3 = 0
        for t in range(4):
            this._DummyRepeatIndex = t
            if this._UIAnvilOn[floor(45 + this._DummyRepeatIndex)] == 1:
                i = 0
                s = this._UIAnvil[floor(45 + this._DummyRepeatIndex)]
                while i < len(s):
                    r = s[i]
                    i += 1
                    removeImage(r)
                this._UIAnvilOn[floor(45 + this._DummyRepeatIndex)] = 0
            if len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) > this._DummyRepeatIndex:
                this._DummyText = str(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex)])
                if this._DummyText in this._ItemsOwnedMap:
                    this._DummyText = str(this._ItemsOwnedMap[this._DummyText])
                else:
                    this._DummyText = "0"
                this._dummytext = str(this._ItemToCraftCostsAMOUNTS[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex)])
                this._DummyText += "]" + this._dummytext
                if this._DummyText < this._dummytext:
                    setFilterForImage(
                        this._UIAnvil[36],
                        createSaturationFilter(0)
                    )
                    this._CanMakeItem = 0
                    this._dummynumber3 = 1
                elif t + 1 == len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])
                    and this._ItemToCraftID[2] != 0
                    and this._dummynumber3 == 0:
                    if save.Lv0[2] >= ItemToCraftEXP_entry:
                        clearFiltersForImage(this._UIAnvil[36])
                        this._CanMakeItem = 1
                    else:
                        setFilterForImage(
                            this._UIAnvil[36],
                            createSaturationFilter(0)
                        )
            else:
                this._DummyText = "temp"
            if not (Language() >= 2):
                this._DummyList = []
                for index in range(len(this._DummyText)):
                    if this._DummyText < this._dummytext:
                        this._DummyList.push(addImgInst(this._DummyText.charAt(index)
                          + "_r.png"))
                    else:
                        this._DummyList.push(addImgInst(this._DummyText.charAt(index)
                          + "_w.png"))
                this._UIAnvil[floor(45 + this._DummyRepeatIndex)] = this._DummyList
            this._AnvilImgInstNames[floor(8 + this._DummyRepeatIndex)] = this._DummyText
        for t in range(12):
            if not (Language() >= 2) and this._ItemToCraftID[2] != 0:
                this._DummyRepeatIndex = t
                this._dummynumber3 = 0
                for index2 in range(len(this._UIAnvil[floor(this._DummyRepeatIndex + 37)])):
                    if this._DummyRepeatIndex < 4:
                        attachImageToActor(this._UIAnvil[floor(this._DummyRepeatIndex
                          + 37)][index2], this.actor, floor(9
                          * index2 - this._dummynumber3
                          + 374), floor(14 * this._DummyRepeatIndex
                          + 3 * floor((this._DummyRepeatIndex + 9) / 10)
                          + 11 * floor((this._DummyRepeatIndex + 8) / 10)
                          + 151), 1)
                        this._UIAnvilOn[floor(this._DummyRepeatIndex + 37)] = 1
                    elif this._DummyRepeatIndex < 8:
                        if len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) > this._DummyRepeatIndex - 4:
                            attachImageToActor(this._UIAnvil[floor(this._DummyRepeatIndex
                              + 37)][index2], this.actor, round(9
                              * index2 - this._dummynumber3
                              + 351 + 131 * (this._DummyRepeatIndex
                              - 4 - 2 * floor((this._DummyRepeatIndex - 4) / 2))
                              - 4.5 * len(str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]))), 313
                              + 102 * floor((this._DummyRepeatIndex
                              - 4) / 2), 1)
                            this._UIAnvilOn[floor(this._DummyRepeatIndex + 37)] = 1
                    elif len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) > this._DummyRepeatIndex - 8:
                        attachImageToActor(this._UIAnvil[floor(this._DummyRepeatIndex
                          + 37)][index2], this.actor, round(9
                          * index2 - this._dummynumber3
                          + 351 + 131 * (this._DummyRepeatIndex
                          - 8 - 2 * floor((this._DummyRepeatIndex - 8) / 2))
                          - 4.5 * len(str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]))), 327
                          + 102 * floor((this._DummyRepeatIndex
                          - 8) / 2), 1)
                        this._UIAnvilOn[floor(this._DummyRepeatIndex + 37)] = 1
                    if "index2" == str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]).charAt(index2)
                        or ";" == str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]).charAt(index2):
                        this._dummynumber3 += 2
    if save.MenuType2 == 2 and this._UIAnvilOn[26] == 1:
        if this._MenuType2TabSelectedTEMP != save.MenuType2TabSelected:
            this._MenuType2TabSelectedTEMP = save.MenuType2TabSelected
        if this._MenuType2TabPageTEMP != this._MenuType2TabPage:
            if floor(this._MenuType2TabPageTEMP / 5) != floor(this._MenuType2TabPage / 5):
                for index3 in range(5):
                    if this._UIAnvilOn[3 + index3] == 1:
                        removeImage(this._UIAnvil[3 + index3])
                        this._UIAnvilOn[3 + index3] = 0
                    this._UIAnvil[3 + index3] = addImgInst("UIAnvilItemTabs"
                      + (index3 + 1 + 5 * floor(this._MenuType2TabPage / 5))
                      + ".png")
                if this._UIAnvilOn[1] == 1:
                    removeImage(this._UIAnvil[1])
                    this._UIAnvilOn[1] = 0
                if this._UIAnvilOn[2] == 1:
                    removeImage(this._UIAnvil[2])
                    this._UIAnvilOn[2] = 0
                if this._AnvilItemTabsUnlocked - 5 * (floor(this._MenuType2TabPage / 5) + 1) > 0:
                    attachImageToActor(this._UIAnvil[1], this.actor, 903, 83, 1)
                    this._UIAnvilOn[1] = 1
                if floor(this._MenuType2TabPage / 5) != 0:
                    attachImageToActor(this._UIAnvil[2], this.actor, 582, 83, 1)
                    this._UIAnvilOn[2] = 1
            for t in range(5):
                if this._AnvilItemTabsUnlocked < 6:
                    i = 0
                    while i < 5:
                        temp = i
                        i += 1
                        if temp < this._AnvilItemTabsUnlocked:
                            attachImageToActor(this._UIAnvil[3
                              + temp], this.actor, 580
                              + 56 * temp, 80, 1)
                            this._UIAnvilOn[3 + temp] = 1
                            if this._MenuType2TabPage == temp:
                                clearFiltersForImage(this._UIAnvil[3 + temp])
                            else:
                                setFilterForImage(
                                    this._UIAnvil[3 + temp],
                                    createBrightnessFilter(-30)
                                )
                else:
                    this._dummynumber = floor(this._MenuType2TabPage / 5)
                    s = 0
                    while s < 5:
                        r = s
                        s += 1
                        if r + 5 * this._dummynumber < this._AnvilItemTabsUnlocked:
                            attachImageToActor(this._UIAnvil[3
                              + r], this.actor, 623
                              + 56 * r, 80, 1)
                            this._UIAnvilOn[3 + r] = 1
                            if this._MenuType2TabPage - 5 * floor(this._MenuType2TabPage / 5) == r:
                                clearFiltersForImage(this._UIAnvil[3 + r])
                            else:
                                setFilterForImage(
                                    this._UIAnvil[3 + r],
                                    createBrightnessFilter(-30)
                                )
            for t in range(16):
                if this._UIAnvilOn[8 + t] == 1:
                    removeImage(this._UIAnvil[8 + t])
                    this._UIAnvilOn[8 + t] = 0
                if save.AnvilCraftStatus[floor(this._MenuType2TabPage)][floor(t + 4 * this._ScrollCircleTAB)] >= 0:
                    this._UIAnvil[8 + t] = addImgInst(this._ItemToCraftNAME[floor(this._MenuType2TabPage)][t]
                      + ".png")
                elif save.AnvilCraftStatus[floor(this._MenuType2TabPage)][floor(t + 4 * this._ScrollCircleTAB)] == -1:
                    this._UIAnvil[8 + t] = addImgInst("Qmark.png")
                else:
                    this._UIAnvil[8 + t] = addImgInst("Blank.png")
                GrowImgInstREAL(this._UIAnvil[8 + t], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIAnvil[8
                  + t], this.actor, 602 + 74
                  * (t - 4 * floor(t / 4)), 141
                  + 72 * floor(t / 4), 1)
                this._UIAnvilOn[8 + t] = 1
            if this._UIAnvilOn[24] == 1:
                removeImage(this._UIAnvil[24])
                this._UIAnvilOn[24] = 0
            this._UIAnvil[24] = addImgInst("UIAnvilScrollCircle"
              + (this._MenuType2TabPage + 1)
              + ".png")
            attachImageToActor(this._UIAnvil[24], this.actor, 911, floor(this._ScrollCircleY), 1)
            this._UIAnvilOn[24] = 1
            if this._UIAnvilOn[25] == 1:
                removeImage(this._UIAnvil[25])
                this._UIAnvilOn[25] = 0
            this._UIAnvil[25] = addImgInst("UIAnvilTitleCards"
              + (this._MenuType2TabPage + 1)
              + ".png")
            attachImageToActor(this._UIAnvil[25], this.actor, 625, 432, 1)
            this._UIAnvilOn[25] = 1
            this._MenuType2TabPageTEMP = this._MenuType2TabPage
        if this._ScrollCircleTAB != this._ScrollCircleTabTEMP:
            for index4 in range(16):
                if this._UIAnvilOn[8 + index4] == 1:
                    removeImage(this._UIAnvil[8 + index4])
                    this._UIAnvilOn[8 + index4] = 0
                if index4 + 4 * this._ScrollCircleTAB < len(this._ItemToCraftNAME[floor(this._MenuType2TabPage)]):
                    if save.AnvilCraftStatus[floor(this._MenuType2TabPage)][floor(index4 + 4 * this._ScrollCircleTAB)] >= 0:
                        this._UIAnvil[8 + index4] = addImgInst(this._ItemToCraftNAME[floor(this._MenuType2TabPage)][floor(index4
                          + 4 * this._ScrollCircleTAB)]
                          + ".png")
                    elif save.AnvilCraftStatus[floor(this._MenuType2TabPage)][floor(index4 + 4 * this._ScrollCircleTAB)] == -1:
                        this._UIAnvil[8 + index4] = addImgInst("Qmark.png")
                    else:
                        this._UIAnvil[8 + index4] = addImgInst("Blank.png")
                    GrowImgInstREAL(this._UIAnvil[8
                      + index4], 1, 1, 1, "OriginCentered")
                    attachImageToActor(this._UIAnvil[8
                      + index4], this.actor, 602
                      + 74 * (index4 - 4 * floor(index4 / 4)), 141
                      + 72 * floor(index4 / 4), 1)
                    this._UIAnvilOn[8 + index4] = 1
                else:
                    this._UIAnvil[8 + index4] = addImgInst("Blank.png")
            this._ScrollCircleTabTEMP = this._ScrollCircleTAB
        if this._ItemToCraftID[2] != this._ItemToCraftID[3] or this._CanMakeItem == 2:
            this._CanMakeItem = 0
            if this._ItemToCraftID[2] != this._ItemToCraftID[3]:
                if this._UIAnvilOn[31] == 1:
                    removeImage(this._UIAnvil[31])
                    this._UIAnvilOn[31] = 0
                if this._ItemToCraftID[2] != 0:
                    this._UIAnvil[31] = addImgInst(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]
                      + ".png")
                    GrowImgInstREAL(this._UIAnvil[31], 0, 0, 0, "OriginCentered")
                    attachImageToActor(this._UIAnvil[31], this.actor, 299, 149, 1)
                    this._UIAnvilOn[31] = 1
                if this._UIAnvilOn[32] == 1:
                    removeImage(this._UIAnvil[32])
                    this._UIAnvilOn[32] = 0
                if this._UIAnvilOn[33] == 1:
                    removeImage(this._UIAnvil[33])
                    this._UIAnvilOn[33] = 0
                if this._UIAnvilOn[34] == 1:
                    removeImage(this._UIAnvil[34])
                    this._UIAnvilOn[34] = 0
                if this._UIAnvilOn[35] == 1:
                    removeImage(this._UIAnvil[35])
                    this._UIAnvilOn[35] = 0
                if this._ItemToCraftID[2] != 0:
                    for index5 in range(len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])):
                        this._UIAnvil[32 + index5] = addImgInst(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][index5]
                          + ".png")
                        attachImageToActor(this._UIAnvil[32
                          + index5], this.actor, 315
                          + 131 * (index5 - 2 * floor(index5 / 2)), 241
                          + 102 * floor(index5 / 2), 1)
                        this._UIAnvilOn[32 + index5] = 1
            this._DummyNumber = len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])
            if this._UIinventoryOn[361] == 1:
                removeImage(this._UIinventory[361])
                this._UIinventoryOn[361] = 0
            if this._UIinventoryOn[362] == 1:
                removeImage(this._UIinventory[362])
                this._UIinventoryOn[362] = 0
            if this._UIinventoryOn[363] == 1:
                removeImage(this._UIinventory[363])
                this._UIinventoryOn[363] = 0
            if this._UIinventoryOn[364] == 1:
                removeImage(this._UIinventory[364])
                this._UIinventoryOn[364] = 0
            for t in range(floor(this._DummyNumber)):
                this._DummyRepeatIndex = t
                this._ScrollCircleINFO[75][t][0] = -1
                for index6 in range(len(CustomLists.ItemToCraftNAME)):
                    if str(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex)]) in CustomLists.ItemToCraftNAME[index6]:
                        this._ScrollCircleINFO[75][floor(this._DummyRepeatIndex)][0] = index6
                        this._ScrollCircleINFO[75][floor(this._DummyRepeatIndex)][1] = CustomLists.ItemToCraftNAME[index6].indexOf(str(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex)]))
                        break
                if this._ScrollCircleINFO[75][floor(this._DummyRepeatIndex)][0] != -1:
                    attachImageToActor(this._UIinventory[361
                      + t], this.actor, 302 + 131
                      * (t - 2 * floor(t / 2)), 245
                      + 102 * floor(t / 2), 1)
                    this._UIinventoryOn[361 + t] = 1
            i = floor(this._DummyNumber)
            for t in range(i):
                this._DummyText = str(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][t])
                if this._DummyText in this._ItemsOwnedMap:
                    this._DummyText = str(this._ItemsOwnedMap[this._DummyText])
                else:
                    this._DummyText = "0"
                this._dummytext = str(round(this._ScrollCircleINFO[69])
                  * this._ItemToCraftCostsAMOUNTS[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][t])
                if this._DummyText < this._dummytext:
                    setFilterForImage(
                        this._UIAnvil[36],
                        createSaturationFilter(0)
                    )
                    this._CanMakeItem = 0
                    break
                if t + 1 == this._DummyNumber and this._ItemToCraftID[2] != 0:
                    if save.Lv0[2] >= ItemToCraftEXP_entry:
                        clearFiltersForImage(this._UIAnvil[36])
                        if this._UIAnvilOn[36] == 1:
                            removeImage(this._UIAnvil[36])
                        if str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) in "FoodMining1 FoodChoppin1 Peanut PeanutG FoodFish1 FoodCatch1 FoodTrapping1 FoodWorship1".split(" "):
                            this._UIAnvil[36] = addImgInst("UIAnvilCraftButtonS.png")
                        else:
                            this._UIAnvil[36] = addImgInst("UIAnvilCraftButton.png")
                        attachImageToActor(this._UIAnvil[36], this.actor, 463, 187, 1)
                        this._CanMakeItem = 1
                        this._UIAnvilOn[36] = 1
                    else:
                        setFilterForImage(
                            this._UIAnvil[36],
                            createSaturationFilter(0)
                        )
            for t in range(12):
                this._DummyRepeatIndex = t
                if this._DummyRepeatIndex == 0:
                    s = save.ItemDefinitionsGET
                    if "|" not in str(s[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].displayName):
                        s = save.ItemDefinitionsGET
                        this._DummyText = str(s[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].displayName)
                    else:
                        s = save.ItemDefinitionsGET
                        this._DummyText = str(str(s[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].displayName).split("|")[0])
                elif this._DummyRepeatIndex == 1:
                    s = save.ItemDefinitionsGET
                    if "|" not in str(s[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].displayName):
                        this._DummyText = "temp"
                    else:
                        s = save.ItemDefinitionsGET
                        this._DummyText = str(str(s[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].displayName).split("|")[1])
                elif this._DummyRepeatIndex == 2:
                    this._DummyText = "LV_REQ_TO"
                elif this._DummyRepeatIndex == 3:
                    this._DummyText = "CRAFT;temp" + ItemToCraftEXP_entry
                elif this._DummyRepeatIndex < 8:
                    if len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) > this._DummyRepeatIndex - 4:
                        s = save.ItemDefinitionsGET
                        this._DummyText = str(s[str(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex
                          - 4)])].displayName)
                        this._DummyText = StringTools.replace(this._DummyText, "|", "temp")
                        if len(this._DummyText) > 13:
                            this._DummyText = StringTools.replace(this._DummyText, this._DummyText.substring(12, len(this._DummyText)
                              + 1), ".")
                    else:
                        this._DummyText = "temp"
                elif this._DummyRepeatIndex < 12:
                    if len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) > this._DummyRepeatIndex - 8:
                        this._DummyText = str(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex
                          - 8)])
                        if this._DummyText in this._ItemsOwnedMap:
                            this._DummyText = str(this._ItemsOwnedMap[this._DummyText])
                        else:
                            this._DummyText = "0"
                        this._dummytext = str(this._ItemToCraftCostsAMOUNTS[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex
                          - 8)])
                        this._DummyText += "]" + this._dummytext
                    else:
                        this._DummyText = "temp"
                if this._ItemToCraftID[2] != this._ItemToCraftID[3]
                    and this._DummyRepeatIndex < 8
                    or this._DummyRepeatIndex > 7:
                    if not (Language() >= 2):
                        if this._UIAnvilOn[floor(37 + this._DummyRepeatIndex)] == 1:
                            i = 0
                            s = this._UIAnvil[floor(37 + this._DummyRepeatIndex)]
                            while i < len(s):
                                r = s[i]
                                i += 1
                                removeImage(r)
                            this._UIAnvilOn[floor(37 + this._DummyRepeatIndex)] = 0
                        this._DummyList = []
                        this._DummyText = this._DummyText.toUpperCase()
                        for index7 in range(len(this._DummyText)):
                            if (this._DummyRepeatIndex == 2 or this._DummyRepeatIndex == 3)
                                and save.Lv0[2] < ItemToCraftEXP_entry
                                or this._DummyRepeatIndex >= 8
                                and this._DummyText < this._dummytext:
                                this._DummyList.push(addImgInst(this._DummyText.charAt(index7)
                                  + "_r.png"))
                            elif "." == this._DummyText.charAt(index7):
                                this._DummyList.push(addImgInst("period_w.png"))
                            else:
                                t = CustomMaps.SpecLetters
                                if this._DummyText.charAt(index7) in CustomMaps.SpecLetters:
                                    this._DummyList.push(addImgInst(CustomMaps.SpecLetters[this._DummyText.charAt(index7)]
                                      + ".png"))
                                else:
                                    this._DummyList.push(addImgInst(this._DummyText.charAt(index7)
                                      + "_w.png"))
                    this._UIAnvil[floor(37 + this._DummyRepeatIndex)] = this._DummyList
                    this._AnvilImgInstNames[floor(this._DummyRepeatIndex)] = this._DummyText
            if this._ItemToCraftID[2] != 0:
                for index8 in range(12):
                    if not (Language() >= 2):
                        this._DummyRepeatIndex = index8
                        if this._ItemToCraftID[2] != this._ItemToCraftID[3]
                            and this._DummyRepeatIndex < 8
                            or this._DummyRepeatIndex > 7:
                            this._dummynumber3 = 0
                            for index9 in range(len(this._UIAnvil[floor(37 + this._DummyRepeatIndex)])):
                                if this._DummyRepeatIndex < 4:
                                    attachImageToActor(this._UIAnvil[floor(this._DummyRepeatIndex
                                      + 37)][index9], this.actor, floor(9
                                      * index9 - this._dummynumber3
                                      + 374), floor(14 * this._DummyRepeatIndex
                                      + 3 * floor((this._DummyRepeatIndex + 9) / 10)
                                      + 11 * floor((this._DummyRepeatIndex + 8) / 10)
                                      + 151), 1)
                                elif this._DummyRepeatIndex < 8:
                                    attachImageToActor(this._UIAnvil[floor(this._DummyRepeatIndex
                                      + 37)][index9], this.actor, round(9
                                      * index9 - this._dummynumber3
                                      + 351 + 131 * (this._DummyRepeatIndex
                                      - 4 - 2 * floor((this._DummyRepeatIndex - 4) / 2))
                                      - 4.5 * len(str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]))), 313
                                      + 102 * floor((this._DummyRepeatIndex
                                      - 4) / 2), 1)
                                else:
                                    attachImageToActor(this._UIAnvil[floor(this._DummyRepeatIndex
                                      + 37)][index9], this.actor, round(9
                                      * index9 - this._dummynumber3
                                      + 351 + 131 * (this._DummyRepeatIndex
                                      - 8 - 2 * floor((this._DummyRepeatIndex - 8) / 2))
                                      - 4.5 * len(str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]))), 327
                                      + 102 * floor((this._DummyRepeatIndex
                                      - 8) / 2), 1)
                                this._UIAnvilOn[floor(37 + this._DummyRepeatIndex)] = 1
                                if "index9" == str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]).charAt(index9)
                                    or ";" == str(this._AnvilImgInstNames[floor(this._DummyRepeatIndex)]).charAt(index9):
                                    this._dummynumber3 += 2
            else:
                this._UIAnvil[31] = addImgInst("Blank.png")
                this._UIAnvil[32] = addImgInst("Blank.png")
                this._UIAnvil[33] = addImgInst("Blank.png")
                this._UIAnvil[34] = addImgInst("Blank.png")
                this._UIAnvil[35] = addImgInst("Blank.png")
                for index10 in range(12):
                    this._DummyList = []
                    this._DummyList.push(addImgInst("Blank.png"))
                    this._UIAnvil[37 + index10] = this._DummyList
            this._ItemToCraftID[3] = this._ItemToCraftID[2]
    if (save.MenuType2 == 0 or save.MenuType2 == 17) and this._UIAnvilOn[26] == 1:
        this._TriggerCraft = 0
        this._ScrollCircleINFO[50][0] = 0
        if save.MenuType2 != 17:
            save.ExpType = getValueForScene(
                save.SceneEvents_n, "_DefaultExpType"
            )
        e = 0
        while e < 49:
            t = e
            e += 1
            if t >= 37 and t <= 48:
                if this._UIAnvilOn[t] == 1:
                    i = 0
                    s = this._UIAnvil[t]
                    while i < len(s):
                        r = s[i]
                        i += 1
                        removeImage(r)
                    this._UIAnvilOn[t] = 0
            elif t >= 3333 and t <= 3333:
                removeImage(this._UIAnvil[t])
            elif this._UIAnvilOn[t] == 1:
                removeImage(this._UIAnvil[t])
                this._UIAnvilOn[t] = 0
        if this._UIinventoryOn[360] == 1:
            removeImage(this._UIinventory[360])
            this._UIinventoryOn[360] = 0
        if this._UIinventoryOn[361] == 1:
            removeImage(this._UIinventory[361])
            this._UIinventoryOn[361] = 0
        if this._UIinventoryOn[362] == 1:
            removeImage(this._UIinventory[362])
            this._UIinventoryOn[362] = 0
        if this._UIinventoryOn[363] == 1:
            removeImage(this._UIinventory[363])
            this._UIinventoryOn[363] = 0
        if this._UIinventoryOn[364] == 1:
            removeImage(this._UIinventory[364])
            this._UIinventoryOn[364] = 0
        for t in range(5):
            if save.MenuType == t + 1:
                setFilterForImage(
                    this.actor.getValue("ActorEvents_29", "_UIbutton" + (t + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton"
                  + (t + 1)))
        if save.MenuType2 == 0:
            save.OptionsListAccount[34] = 0
```

**Uses:** `GrowImgInstREAL`, `Language`, `PlaySound`, `UnlockHint`, `addImgInst`, `charAt`, `getValue`, `indexOf`, `push`, `shout`, `split`, `substring`, `toUpperCase`  
**Reads:** `AnvilCraftStatus`, `CustomLists`, `CustomMaps`, `ExpType`, `ItemDefinitionsGET`, `Lv0`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `OptionsListAccount`, `PixelHelperActor`, `SceneEvents_n`  

### _event_EXPdifferentials

**Inputs:** `e`

**Tables:** `ExpBarHues[*]`, `RANDOlist[51][*]`

```python
if this.wrapper.enabled:
    if this._ExpTypeTEMP != save.ExpType:
        clearFiltersForImage(this._ExpBar)
        removeImage(this._ClassIcon)
        if save.ExpType == 0:
            this._ClassIcon = addImgInst("ClassIcons" + this._UserInputto + ".png")
            attachImageToActor(this._ClassIcon, this.actor, 9, 497, 1)
            removeImage(this._ExpBar)
            this._ExpBar = addImgInst("BarY2.png")
        else:
            this._ClassIcon = addImgInst(
                "ClassIcons"
                + (41 + save.ExpType) + ".png"
            )
            attachImageToActor(this._ClassIcon, this.actor, 9, 497, 1)
            removeImage(this._ExpBar)
            if "temp" != str(CustomLists.RANDOlist[51][floor(save.ExpType)]):
                this._ExpBar = addImgInst(str(CustomLists.RANDOlist[51][floor(save.ExpType)]))
            else:
                this._ExpBar = addImgInst("BarY2.png")
                setFilterForImage(
                    this._ExpBar,
                    createHueFilter(CustomLists.ExpBarHues[floor(save.ExpType)])
                )
        AdjustImgInst(
            "width", this._ExpBar, 100
            * round(
                218
                * min(
                    save.Exp0[floor(this._ExpTypeTEMP)]
                    / save.ExpReq0[floor(this._ExpTypeTEMP)], 1
                )
            )
        )
        attachImageToActor(this._ExpBar, this.actor, 169, 519, 1)
        this._ExpTypeTEMP = save.ExpType
    if save.ExpType == 0 and this._UserInputto != save.CharacterClass:
        this._UserInputto = str(save.CharacterClass)
        removeImage(this._ClassIcon)
        this._ClassIcon = addImgInst("ClassIcons" + this._UserInputto + ".png")
        attachImageToActor(this._ClassIcon, this.actor, 9, 497, 1)
```

**Uses:** `AdjustImgInst`, `addImgInst`  
**Reads:** `CharacterClass`, `CustomLists`, `Exp0`, `ExpReq0`, `ExpType`  

### _event_EquipmentTabs

**Tables:** `RANDOlist[26]`, `RANDOlist[26][*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 2 and IsXYmouseWithinBounds(517, 586, 249, 304) == 1:
        save.MenuType2TabSelected = 0
        this._ScrollCircleINFO[76] = if this._ScrollCircleINFO[76] == 1 then 2 else 1
        PlaySound("aFlag")
    if save.MenuType == 1
        and save.MenuType2 == 0
        and getMouseY() > 70
        and getMouseY() < 128
        and getMouseX() > 430
        and getMouseX() < 605:
        this._dummynumber = floor((getMouseX() - 430) / 60)
        if this._MenuType2TabPage != this._dummynumber:
            PlaySound("aTabSel")
        this._MenuType2TabPage = this._dummynumber
        if this._dummynumber == 0:
            clearFiltersForImage(this._UIinventory[127])
        else:
            setFilterForImage(
                this._UIinventory[127],
                createBrightnessFilter(-30)
            )
        if this._dummynumber == 1:
            clearFiltersForImage(this._UIinventory[128])
        else:
            setFilterForImage(
                this._UIinventory[128],
                createBrightnessFilter(-30)
            )
        if this._dummynumber == 2:
            clearFiltersForImage(this._UIinventory[129])
        else:
            setFilterForImage(
                this._UIinventory[129],
                createBrightnessFilter(-30)
            )
    if (save.MenuType == 1 and save.MenuType2 == 0 and this._UIinventoryOn[150] == 1 or this._ScrollCircleINFO[76] == 1)
        and Dungon() == -1
        and getMouseX() > 183
        and getMouseX() < 417
        and getMouseY() > 30
        and getMouseY() < 67:
        this._dummynumber = floor((getMouseX() - 183) / 78)
        if this._dummynumber == 2:
            this._dummynumber = 50
        save.MenuType2TabSelected = this._dummynumber
    if (save.MenuType == 1 and save.MenuType2 == 0 and this._UIinventoryOn[150] == 1 or this._ScrollCircleINFO[76] == 1)
        and getMouseX() > 192
        and getMouseX() < 401
        and getMouseY() > 166
        and getMouseY() < 433:
        if save.MenuType2TabSelected > 0 and save.MenuType2TabSelected < 50:
            this._dummynumber = 3
                * floor((getMouseX() - 192) / 58) + floor((getMouseY() - 166) / 47) + 9
                * floor((getMouseY() - 166) / 141)
            if save.MenuType2TabSelected == 1:
                this._dummynumber += 2
                if save.Lv0[round(this._dummynumber - 1)] > 0:
                    if save.MenuType2TabSelected == 1:
                        if this._dummynumber == 6 and GetBuffBonuses(490, 1) > 0:
                            save.MenuType2TabSelected = 1
                        else:
                            save.MenuType2TabSelected = this._dummynumber
                    elif save.MenuType2TabSelected > 1
                        and save.MenuType2TabSelected < 26:
                        save.MenuType2TabSelected = 1
            else:
                save.MenuType2TabSelected = 1
        elif save.MenuType2TabSelected >= 50:
            this._dummynumber = floor((getMouseX() - 190) / 73) + 3
                * floor((getMouseY() - 166) / 64)
            if save.MenuType2TabSelected == 50:
                if this._dummynumber < 5:
                    save.MenuType2TabSelected = this._dummynumber + 51
            elif save.MenuType2TabSelected == 55:
                if IsXYmouseWithinBounds(382, 416, 160, 185) == 1:
                    save.MenuType2TabSelected = 50
                elif IsXYmouseWithinBounds(200, 405, 194, 442) == 1:
                    this._dummynumber = floor((getMouseX() - 200) / 36) + 6
                        * floor((getMouseY() - 194) / 44)
                    if this._dummynumber < len(CustomLists.RANDOlist[26])
                        and save.CurrenciesOwned.NPC[floor(this._dummynumber)] >= 1:
                        if "Blank" in save.InventoryOrder:
                            save.ItemQuantity[save.InventoryOrder.indexOf("Blank")] = 1
                            save.InventoryOrder[save.InventoryOrder.indexOf("Blank")] = CustomLists.RANDOlist[26][floor(this._dummynumber)]
                            save.CurrenciesOwned.NPC[floor(this._dummynumber)] = max(round(save.CurrenciesOwned.NPC[floor(this._dummynumber)]
                              - 1), 0.01)
                        else:
                            save.PopupType = 142
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY(), 0
                            )
            else:
                save.MenuType2TabSelected = 50
```

**Uses:** `Dungon`, `GetBuffBonuses`, `IsXYmouseWithinBounds`, `PlaySound`, `indexOf`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `InventoryOrder`, `ItemQuantity`, `Lv0`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `PopupType`  

### _event_FORGE

**Inputs:** `e`

**Tables:** `RANDOlist[42][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 1 and this._UISmithingOn[0] == 0:
        PlaySound("bForge")
        for t in range(16):
            if t < len(save.ForgeItemQuantity)
                and 3 * save.ForgeItemQuantity[3 * t] - round(save.ForgeItemQuantity[3 * t]) != 0:
                save.ForgeItemQuantity[3 * t] = min(save.ForgeItemQuantity[3
                  * t], 999999999)
                save.ForgeItemQuantity[3 * t] = round(save.ForgeItemQuantity[3 * t])
            if "Blank" == save.ForgeItemOrder[3 * t]:
                save.ForgeItemQuantity[3 * t] = 0
        if this._MenuType2TabPage > 1:
            this._MenuType2TabPage = 0
        if not (ceil(save.FurnaceLevels[0] / 4) - 1 >= save.MenuType2TabSelected
            or save.MenuType2TabSelected == 4):
            save.MenuType2TabSelected = 0
        save.ExpType = 2
        this._MenuType2TabSelectedTEMP = save.MenuType2TabSelected
        attachImageToActor(this._UISmithing[0], this.actor, 321, 71, 1)
        this._UISmithingOn[0] = 1
        attachImageToActor(
            this._UISmithing[9 + ceil((save.MenuType2TabSelected + 1)
              / 4)], this.actor, 321, 130, 1
        )
        this._UISmithingOn[9 + ceil((save.MenuType2TabSelected + 1) / 4)] = 1
        for t in range(5):
            if save.MenuType == t + 1:
                setFilterForImage(
                    this.actor.getValue("ActorEvents_29", "_UIbutton" + (t + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton"
                  + (t + 1)))
        for t in range(5):
            if ceil(save.FurnaceLevels[0] / 4) > t or t == 4:
                attachImageToActor(this._UISmithing[1
                  + t], this.actor, 327 + 54
                  * t, 80, 1)
                this._UISmithingOn[1 + t] = 1
                if save.MenuType2TabSelected == t:
                    clearFiltersForImage(this._UISmithing[t + 1])
                else:
                    setFilterForImage(
                        this._UISmithing[t + 1],
                        createBrightnessFilter(-30)
                    )
        if save.MenuType2TabSelected < 4:
            for index in range(4):
                if save.FurnaceLevels[0] - 4 * save.MenuType2TabSelected > index:
                    if save.GemItemsPurchased[104] - 4 * save.MenuType2TabSelected > index:
                        this._UISmithing[6 + index] = addImgInst("UISmithingSLOTS4.png")
                    else:
                        this._UISmithing[6 + index] = addImgInst("UISmithingSLOTS1.png")
                else:
                    this._UISmithing[6 + index] = addImgInst("UISmithingSLOTS2.png")
                attachImageToActor(this._UISmithing[6
                  + index], this.actor, 337, 138
                  + 74 * index, 1)
                this._UISmithingOn[6 + index] = 1
                this._UISmithing[12 + index] = addImgInst("UISmithingBarFill"
                  + (save.MenuType2TabSelected + 1)
                  + ".png")
                attachImageToActor(this._UISmithing[12
                  + index], this.actor, 574, 204
                  + 74 * index, 1)
                GrowImgInstREAL(
                    this._UISmithing[12 + index], 100,
                    round(
                        -6400
                        * min(
                            save.ForgeIntervalProgress[floor(index
                              + 4 * save.MenuType2TabSelected)]
                            / ForgeInterval(
                                index + 4
                                * save.MenuType2TabSelected
                            ), 1
                        )
                    ), 0.25, "None"
                )
                if save.ForgeIntervalProgress[floor(index + 4 * save.MenuType2TabSelected)] == 0:
                    GrowImgInstREAL(this._UISmithing[12 + index], 100, 0, 0.01, "None")
                this._ForgeIntervalProgressTEMP[index] = save.ForgeIntervalProgress[floor(index
                  + 4 * save.MenuType2TabSelected)]
                this._UISmithingOn[12 + index] = 1
        else:
            attachImageToActor(this._UISmithing[53], this.actor, 526, 168, 1)
            this._UISmithingOn[53] = 1
            if save.Money >= ForgeUpdateCosts(3 * this._MenuType2TabPage):
                clearFiltersForImage(this._UISmithing[53])
            else:
                setFilterForImage(
                    this._UISmithing[53],
                    createSaturationFilter(0)
                )
            attachImageToActor(this._UISmithing[54], this.actor, 526, 250, 1)
            this._UISmithingOn[54] = 1
            if save.Money >= ForgeUpdateCosts(1 + 3 * this._MenuType2TabPage):
                clearFiltersForImage(this._UISmithing[54])
            else:
                setFilterForImage(
                    this._UISmithing[54],
                    createSaturationFilter(0)
                )
            attachImageToActor(this._UISmithing[55], this.actor, 526, 332, 1)
            this._UISmithingOn[55] = 1
            if save.Money >= ForgeUpdateCosts(2 + 3 * this._MenuType2TabPage):
                clearFiltersForImage(this._UISmithing[55])
            else:
                setFilterForImage(
                    this._UISmithing[55],
                    createSaturationFilter(0)
                )
        for t in range(12):
            if save.MenuType2TabSelected < 4:
                if "Blank" != str(save.ForgeItemOrder[floor(t + 12 * save.MenuType2TabSelected)]):
                    attachImageToActor(this._UISmithing[t
                      + 17], this.actor, 339 + 74
                      * (t - 3 * floor(t / 3))
                      + 15 * (floor((t + 1) / 3) - floor(t / 3)), 140
                      + 74 * floor(t / 3), 1)
                    this._UISmithingOn[t + 17] = 1
                if (t + 1) % 3 == 0:
                    if "Blank" == str(save.ForgeItemOrder[floor(t + 12 * save.MenuType2TabSelected)])
                        and "Blank" == str(save.ForgeItemOrder[floor(t - 2 + 12 * save.MenuType2TabSelected)]):
                        this._UISmithing[29 + t] = addImgInst("LockedInvSpaceG.png")
                    else:
                        this._UISmithing[29 + t] = addImgInst(save.ForgeItemOrder[floor(t
                          + 12 * save.MenuType2TabSelected)]
                          + ".png")
                attachImageToActor(this._UISmithing[t
                  + 29], this.actor, 335 + 74
                  * (t - 3 * floor(t / 3)) + 15
                  * (floor((t + 1) / 3) - floor(t / 3)), 136
                  + 74 * floor(t / 3), 1)
                this._UISmithingOn[29 + t] = 1
                this._DummyRepeatIndex = t
                save.ForgeItemQuantity[floor(t
                  + 12 * save.MenuType2TabSelected)] = round(save.ForgeItemQuantity[floor(t
                  + 12 * save.MenuType2TabSelected)])
                this._ListofNumbersQuantity[t
                  + 16] = save.ForgeItemQuantity[floor(t
                  + 12 * save.MenuType2TabSelected)]
                this._dummytext = str(save.ForgeItemQuantity[floor(t
                  + 12 * save.MenuType2TabSelected)])
                if save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] > 9999999:
                    this._dummytext = floor(
                        save.ForgeItemQuantity[floor(t
                          + 12 * save.MenuType2TabSelected)]
                          / 1000000
                    ) + "M"
                this._DummyList = []
                for r in range(len(this._dummytext)):
                    if save.ForgeItemQuantity[floor(this._DummyRepeatIndex + 12 * save.MenuType2TabSelected)] > 9999999:
                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                          - 1 - r) + "_g.png"))
                    else:
                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                          - 1 - r) + "_w.png"))
                this._UISmithing[floor(41 + this._DummyRepeatIndex)] = this._DummyList
                if save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] > 0:
                    for index2 in range(len(this._UISmithing[floor(this._DummyRepeatIndex + 41)])):
                        attachImageToActor(this._UISmithing[floor(this._DummyRepeatIndex
                          + 41)][index2], this.actor, floor(392
                          - 8 * index2 + 15 * (floor((this._DummyRepeatIndex + 1) / 3)
                          - floor(this._DummyRepeatIndex / 3))
                          + 74 * (this._DummyRepeatIndex
                          - 3 * floor(this._DummyRepeatIndex / 3))), 191
                          + 74 * floor(this._DummyRepeatIndex
                          / 3), 1)
                    this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] = 1
            else:
                this._UISmithing[t + 29] = addImgInst("Blank.png")
                attachImageToActor(this._UISmithing[t
                  + 29], this.actor, 335 + 74
                  * (t - 3 * floor(t / 3)) + 15
                  * (floor((t + 1) / 3) - floor(t / 3)), 136
                  + 74 * floor(t / 3), 1)
                this._UISmithingOn[29 + t] = 1
        this._CancelClick = 1
    if save.MenuType2 == 1 and this._UISmithingOn[0] == 1:
        if this._MenuType2TabSelectedTEMP != save.MenuType2TabSelected
            or this._MouseReleased == 1
            and this._CancelClick != 1:
            for t in range(5):
                if ceil(save.FurnaceLevels[0] / 4) > t
                    and this._UISmithingOn[1 + t] == 0:
                    attachImageToActor(this._UISmithing[1
                      + t], this.actor, 327 + 54
                      * t, 80, 1)
                    this._UISmithingOn[1 + t] = 1
                    if save.MenuType2TabSelected == t:
                        clearFiltersForImage(this._UISmithing[t + 1])
                    else:
                        setFilterForImage(
                            this._UISmithing[t + 1],
                            createBrightnessFilter(-30)
                        )
            if this._MenuType2TabSelectedTEMP != save.MenuType2TabSelected:
                if this._UISmithingOn[9 + ceil((this._MenuType2TabSelectedTEMP + 1) / 4)] == 1:
                    removeImage(this._UISmithing[9
                      + ceil((this._MenuType2TabSelectedTEMP + 1) / 4)])
                    this._UISmithingOn[9 + ceil((this._MenuType2TabSelectedTEMP + 1)
                      / 4)] = 0
                if this._UISmithingOn[9 + ceil((save.MenuType2TabSelected + 1) / 4)] == 0:
                    attachImageToActor(
                        this._UISmithing[9 + ceil((save.MenuType2TabSelected + 1)
                          / 4)], this.actor, 321, 130, 1
                    )
                    this._UISmithingOn[9 + ceil((save.MenuType2TabSelected + 1)
                      / 4)] = 1
            for t in range(3):
                if this._UISmithingOn[53 + t] == 1:
                    removeImage(this._UISmithing[53 + t])
                    this._UISmithingOn[53 + t] = 0
                if save.MenuType2TabSelected == 4:
                    if this._UISmithingOn[53 + t] == 0:
                        attachImageToActor(this._UISmithing[53
                          + t], this.actor, 526, 168
                          + 82 * t, 1)
                        this._UISmithingOn[53 + t] = 1
                    if save.Money >= ForgeUpdateCosts(t + 3 * this._MenuType2TabPage)
                        and not (round(save.FurnaceLevels[floor(t + 3 * this._MenuType2TabPage)]) >= CustomLists.RANDOlist[42][floor(t + 3 * this._MenuType2TabPage)]):
                        clearFiltersForImage(this._UISmithing[53 + t])
                    else:
                        setFilterForImage(
                            this._UISmithing[53 + t],
                            createSaturationFilter(0)
                        )
            for t in range(4):
                if this._UISmithingOn[6 + t] == 1:
                    removeImage(this._UISmithing[t + 6])
                    this._UISmithingOn[6 + t] = 0
                if this._MenuType2TabSelectedTEMP != save.MenuType2TabSelected
                    and this._UISmithingOn[12 + t] == 1:
                    removeImage(this._UISmithing[t + 12])
                    this._UISmithingOn[12 + t] = 0
            if save.MenuType2TabSelected < 4:
                for index3 in range(4):
                    if save.FurnaceLevels[0] - 4 * save.MenuType2TabSelected > index3:
                        if save.GemItemsPurchased[104] - 4 * save.MenuType2TabSelected > index3:
                            this._UISmithing[6 + index3] = addImgInst("UISmithingSLOTS4.png")
                        else:
                            this._UISmithing[6 + index3] = addImgInst("UISmithingSLOTS1.png")
                    else:
                        this._UISmithing[6 + index3] = addImgInst("UISmithingSLOTS2.png")
                    attachImageToActor(this._UISmithing[6
                      + index3], this.actor, 337, 138
                      + 74 * index3, 1)
                    this._UISmithingOn[6 + index3] = 1
                    if this._MenuType2TabSelectedTEMP != save.MenuType2TabSelected:
                        this._UISmithing[12 + index3] = addImgInst("UISmithingBarFill"
                          + (save.MenuType2TabSelected + 1)
                          + ".png")
                        attachImageToActor(this._UISmithing[12
                          + index3], this.actor, 574, 204
                          + 74 * index3, 1)
                        GrowImgInstREAL(
                            this._UISmithing[12 + index3], 100,
                            round(
                                -6400
                                * min(
                                    save.ForgeIntervalProgress[floor(index3
                                      + 4 * save.MenuType2TabSelected)]
                                    / ForgeInterval(
                                        index3 + 4
                                        * save.MenuType2TabSelected
                                    ), 1
                                )
                            ), 0.25, "None"
                        )
                        if save.ForgeIntervalProgress[floor(index3 + 4 * save.MenuType2TabSelected)] == 0:
                            GrowImgInstREAL(this._UISmithing[12
                              + index3], 100, 0, 0.01, "None")
                        this._ForgeIntervalProgressTEMP[index3] = save.ForgeIntervalProgress[floor(index3
                          + 4 * save.MenuType2TabSelected)]
                        this._UISmithingOn[12 + index3] = 1
                this._ShowItems = 1
            else:
                e = 0
                while e < 53:
                    t = e
                    e += 1
                    if t > 5 and t != 10 and t != 11:
                        if t >= 41 and t <= 52:
                            if this._UISmithingOn[t] == 1:
                                this._DummyRepeatIndex = t
                                i = 0
                                s = this._UISmithing[t]
                                while i < len(s):
                                    r = s[i]
                                    i += 1
                                    removeImage(r)
                                this._UISmithingOn[t] = 0
                                this._ListofNumbersQuantity[t - 41 + 16] = -23
                        elif t >= 29 and t <= 40:
                            removeImage(this._UISmithing[t + 29])
                            this._UISmithing[t + 29] = addImgInst("Blank.png")
                            attachImageToActor(this._UISmithing[t
                              + 29], this.actor, 335
                              + 74 * (t - 3 * floor(t / 3))
                              + 15 * (floor((t + 1) / 3) - floor(t / 3)), 136
                              + 74 * floor(t / 3), 1)
                        elif this._UISmithingOn[t] == 1:
                            removeImage(this._UISmithing[t])
                            this._UISmithingOn[t] = 0
            this._MenuType2TabSelectedTEMP = save.MenuType2TabSelected
        if save.MenuType2TabSelected < 4:
            for t in range(12):
                if str(save.ForgeItemOrder[floor(t + 12 * save.MenuType2TabSelected)]) != str(this._InventoryOrderImgInst[t + 16])
                    or this._ShowItems == 1:
                    if this._UISmithingOn[t + 17] == 0
                        and "Blank" != str(save.ForgeItemOrder[floor(t + 12 * save.MenuType2TabSelected)]):
                        attachImageToActor(this._UISmithing[t
                          + 17], this.actor, 339
                          + 74 * (t - 3 * floor(t / 3))
                          + 15 * (floor((t + 1) / 3) - floor(t / 3)), 140
                          + 74 * floor(t / 3), 1)
                        this._UISmithingOn[t + 17] = 1
                    elif this._UISmithingOn[t + 17] == 1
                        and "Blank" == str(save.ForgeItemOrder[floor(t + 12 * save.MenuType2TabSelected)]):
                        removeImage(this._UISmithing[t + 17])
                        this._UISmithingOn[t + 17] = 0
                    elif this._UISmithingOn[t + 17] == 1
                        and "Blank" != str(save.ForgeItemOrder[floor(t + 12 * save.MenuType2TabSelected)]):
                        removeImage(this._UISmithing[t + 17])
                        attachImageToActor(this._UISmithing[t
                          + 17], this.actor, 339
                          + 74 * (t - 3 * floor(t / 3))
                          + 15 * (floor((t + 1) / 3) - floor(t / 3)), 140
                          + 74 * floor(t / 3), 1)
                    this._DummyRepeatIndex = t
                    removeImage(this._UISmithing[t + 29])
                    this._UISmithingOn[29 + t] = 0
                    this._UISmithing[t + 29] = addImgInst(save.ForgeItemOrder[floor(t
                      + 12 * save.MenuType2TabSelected)]
                      + ".png")
                    this._dummynumber3 = 3 * ceil((t + 1) / 3) - 1
                    if (this._dummynumber3 + 1) % 3 == 0:
                        if this._UISmithingOn[floor(this._dummynumber3 + 29)] == 1:
                            removeImage(this._UISmithing[floor(this._dummynumber3
                              + 29)])
                        if "Blank" == str(save.ForgeItemOrder[floor(this._dummynumber3 + 12 * save.MenuType2TabSelected)])
                            and "Blank" == str(save.ForgeItemOrder[floor(this._dummynumber3 - 2 + 12 * save.MenuType2TabSelected)]):
                            this._UISmithing[floor(29
                              + this._dummynumber3)] = addImgInst("LockedInvSpaceG.png")
                        else:
                            this._UISmithing[floor(29
                              + this._dummynumber3)] = addImgInst(save.ForgeItemOrder[floor(this._dummynumber3
                              + 12 * save.MenuType2TabSelected)]
                              + ".png")
                        attachImageToActor(this._UISmithing[floor(this._dummynumber3
                          + 29)], this.actor, 498, 136
                          + 74 * floor(this._dummynumber3
                          / 3), 1)
                        this._UISmithingOn[floor(this._dummynumber3 + 29)] = 1
                    if this._UISmithingOn[t + 29] == 0:
                        attachImageToActor(this._UISmithing[t
                          + 29], this.actor, 335
                          + 74 * (t - 3 * floor(t / 3))
                          + 15 * (floor((t + 1) / 3) - floor(t / 3)), 136
                          + 74 * floor(t / 3), 1)
                    this._UISmithingOn[29 + t] = 1
                    this._InventoryOrderImgInst[t
                      + 16] = str(save.ForgeItemOrder[floor(t
                      + 12 * save.MenuType2TabSelected)])
                    if this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] == 1
                        and save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] == this._ListofNumbersQuantity[t + 16]:
                        this._dummytext = str(save.ForgeItemQuantity[floor(t
                          + 12 * save.MenuType2TabSelected)])
                        if save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] > 9999999:
                            this._dummytext = floor(
                                save.ForgeItemQuantity[floor(t
                                  + 12 * save.MenuType2TabSelected)]
                                  / 1000000
                            ) + "M"
                        i = 0
                        s = this._UISmithing[floor(this._DummyRepeatIndex + 41)]
                        while i < len(s):
                            r = s[i]
                            i += 1
                            removeImage(r)
                        this._DummyList = []
                        for r in range(len(this._dummytext)):
                            if save.ForgeItemQuantity[floor(this._DummyRepeatIndex + 12 * save.MenuType2TabSelected)] > 9999999:
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - r) + "_g.png"))
                            else:
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - r) + "_w.png"))
                        this._UISmithing[floor(41
                          + this._DummyRepeatIndex)] = this._DummyList
                        for r in range(len(this._UISmithing[floor(this._DummyRepeatIndex + 41)])):
                            attachImageToActor(this._UISmithing[floor(this._DummyRepeatIndex
                              + 41)][r], this.actor, floor(392
                              - 8 * r + 15 * (floor((this._DummyRepeatIndex + 1) / 3)
                              - floor(this._DummyRepeatIndex / 3))
                              + 74 * (this._DummyRepeatIndex
                              - 3 * floor(this._DummyRepeatIndex / 3))), 191
                              + 74 * floor(this._DummyRepeatIndex
                              / 3), 1)
                if t == 11:
                    this._ShowItems = 0
            for t in range(12):
                this._DummyRepeatIndex = t
                if save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] != this._ListofNumbersQuantity[t + 16]:
                    if this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] == 0
                        and save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] > 0:
                        this._dummytext = str(save.ForgeItemQuantity[floor(t
                          + 12 * save.MenuType2TabSelected)])
                        if save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] > 9999999:
                            this._dummytext = floor(
                                save.ForgeItemQuantity[floor(t
                                  + 12 * save.MenuType2TabSelected)]
                                  / 1000000
                            ) + "M"
                        this._DummyList = []
                        for r in range(len(this._dummytext)):
                            if save.ForgeItemQuantity[floor(this._DummyRepeatIndex + 12 * save.MenuType2TabSelected)] > 9999999:
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - r) + "_g.png"))
                            else:
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - r) + "_w.png"))
                        this._UISmithing[floor(41
                          + this._DummyRepeatIndex)] = this._DummyList
                        for r in range(len(this._UISmithing[floor(this._DummyRepeatIndex + 41)])):
                            attachImageToActor(this._UISmithing[floor(this._DummyRepeatIndex
                              + 41)][r], this.actor, floor(392
                              - 8 * r + 15 * (floor((this._DummyRepeatIndex + 1) / 3)
                              - floor(this._DummyRepeatIndex / 3))
                              + 74 * (this._DummyRepeatIndex
                              - 3 * floor(this._DummyRepeatIndex / 3))), 191
                              + 74 * floor(this._DummyRepeatIndex
                              / 3), 1)
                        this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] = 1
                    elif this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] == 1
                        and save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] > 0:
                        this._dummytext = str(save.ForgeItemQuantity[floor(t
                          + 12 * save.MenuType2TabSelected)])
                        if save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] > 9999999:
                            this._dummytext = floor(
                                save.ForgeItemQuantity[floor(t
                                  + 12 * save.MenuType2TabSelected)]
                                  / 1000000
                            ) + "M"
                        i = 0
                        s = this._UISmithing[floor(this._DummyRepeatIndex + 41)]
                        while i < len(s):
                            r = s[i]
                            i += 1
                            removeImage(r)
                        this._DummyList = []
                        for s in range(len(this._dummytext)):
                            if save.ForgeItemQuantity[floor(this._DummyRepeatIndex + 12 * save.MenuType2TabSelected)] > 9999999:
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - s) + "_g.png"))
                            else:
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - s) + "_w.png"))
                        this._UISmithing[floor(41
                          + this._DummyRepeatIndex)] = this._DummyList
                        for s in range(len(this._UISmithing[floor(this._DummyRepeatIndex + 41)])):
                            attachImageToActor(this._UISmithing[floor(this._DummyRepeatIndex
                              + 41)][s], this.actor, floor(392
                              - 8 * s + 15 * (floor((this._DummyRepeatIndex + 1) / 3)
                              - floor(this._DummyRepeatIndex / 3))
                              + 74 * (this._DummyRepeatIndex
                              - 3 * floor(this._DummyRepeatIndex / 3))), 191
                              + 74 * floor(this._DummyRepeatIndex
                              / 3), 1)
                        this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] = 1
                    elif this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] == 1
                        and save.ForgeItemQuantity[floor(t + 12 * save.MenuType2TabSelected)] == 0:
                        r = 0
                        i = this._UISmithing[floor(this._DummyRepeatIndex + 41)]
                        while r < len(i):
                            s = i[r]
                            r += 1
                            removeImage(s)
                        this._UISmithingOn[floor(41 + this._DummyRepeatIndex)] = 0
                    this._ListofNumbersQuantity[floor(this._DummyRepeatIndex
                      + 16)] = save.ForgeItemQuantity[floor(t
                      + 12 * save.MenuType2TabSelected)]
            for t in range(4):
                if this._ForgeIntervalProgressTEMP[t] != save.ForgeIntervalProgress[floor(t + 4 * save.MenuType2TabSelected)]:
                    this._ForgeIntervalProgressTEMP[t] = save.ForgeIntervalProgress[floor(t
                      + 4 * save.MenuType2TabSelected)]
                    GrowImgInstREAL(
                        this._UISmithing[12 + t], 100,
                        round(
                            -6400
                            * min(
                                save.ForgeIntervalProgress[floor(t
                                  + 4 * save.MenuType2TabSelected)]
                                / ForgeInterval(
                                    t + 4
                                    * save.MenuType2TabSelected
                                ), 1
                            )
                        ), 0.25, "None"
                    )
                    if save.ForgeIntervalProgress[floor(t + 4 * save.MenuType2TabSelected)] == 0:
                        this._UISmithing[12 + t].set_scaleY(0)
        this._CancelClick = 0
    if save.MenuType2 == 0 and this._UISmithingOn[0] == 1:
        t = getValueForScene(
            save.SceneEvents_n, "_DefaultExpType"
        )
        save.ExpType = t
        e = 0
        while e < 56:
            t = e
            e += 1
            if t >= 41 and t <= 52:
                if this._UISmithingOn[t] == 1:
                    this._DummyRepeatIndex = t
                    i = 0
                    s = this._UISmithing[t]
                    while i < len(s):
                        r = s[i]
                        i += 1
                        removeImage(r)
                    this._UISmithingOn[t] = 0
            elif t >= 29 and t <= 40:
                removeImage(this._UISmithing[t])
            elif this._UISmithingOn[t] == 1:
                removeImage(this._UISmithing[t])
                this._UISmithingOn[t] = 0
        for t in range(5):
            if save.MenuType == t + 1:
                setFilterForImage(
                    this.actor.getValue("ActorEvents_29", "_UIbutton" + (t + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton"
                  + (t + 1)))
```

**Uses:** `ForgeInterval`, `ForgeUpdateCosts`, `GrowImgInstREAL`, `PlaySound`, `addImgInst`, `charAt`, `getValue`, `push`, `set_scaleY`  
**Reads:** `CustomLists`, `ExpType`, `ForgeIntervalProgress`, `ForgeItemOrder`, `ForgeItemQuantity`, `FurnaceLevels`, `GemItemsPurchased`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `Money`, `SceneEvents_n`  

### _event_FORGE2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `RANDOlist[42][*]`

```python
if this.wrapper.enabled:
    _SintimeElapsed_value = Math.cos(0.01745329251994278 * this._SintimeElapsed)
    if Language() >= 2
        and save.MenuType2 == 2
        and this._UIAnvilOn[26] == 1
        and this._ItemToCraftID[2] != 0:
        graphics.setFont(LANGUAGEfont())
        t = 0
        while t < 12:
            i = t
            t += 1
            if i == 0:
                if len(str(this._AnvilImgInstNames[i])) > 12:
                    graphics.drawString(str(this._AnvilImgInstNames[i]).substring(0, 12), 374, 151)
                    graphics.drawString(str(this._AnvilImgInstNames[i]).substring(12, len(str(this._AnvilImgInstNames[i]))), 374, 167)
                else:
                    graphics.drawString(str(this._AnvilImgInstNames[i]), 374, 151)
            elif i >= 2:
                if i < 4:
                    if Language() == 2:
                        this._AnvilImgInstNames[2] = "제작에_필요한"
                    elif Language() == 3:
                        this._AnvilImgInstNames[2] = "製作に必要な"
                    else:
                        this._AnvilImgInstNames[2] = "制作所需等级"
                    this._AnvilImgInstNames[3] = StringTools.replace(str(this._AnvilImgInstNames[3]), "CRAFT;", "LV:")
                    graphics.drawString(str(this._AnvilImgInstNames[i]), 371, 193
                      + 16 * (i - 2))
                elif i < 8:
                    this._DummyRepeatIndex = i - 4
                    this._dummyText2 = str(this._AnvilImgInstNames[i])
                    if len(this._dummyText2) > 9:
                        this._dummyText2 = this._dummyText2.substring(0, 8) + "…"
                    graphics.drawString(
                        this._dummyText2,
                        round(131 * (this._DummyRepeatIndex
                          - 2 * floor(this._DummyRepeatIndex / 2))
                          + (351 - graphics.font.getTextWidth(this._dummyText2)
                          / Engine.SCALE / 2)), round(102
                          * floor(this._DummyRepeatIndex
                          / 2) + 313)
                    )
                elif i < 12:
                    this._DummyRepeatIndex = i - 8
                    this._dummyText2 = StringTools.replace(str(this._AnvilImgInstNames[i]), "]", "/")
                    graphics.drawString(
                        this._dummyText2,
                        round(131 * (this._DummyRepeatIndex
                          - 2 * floor(this._DummyRepeatIndex / 2))
                          + (351 - graphics.font.getTextWidth(this._dummyText2)
                          / Engine.SCALE / 2)), round(102
                          * floor(this._DummyRepeatIndex
                          / 2) + 327)
                    )
    if save.MenuType2 == 2
        and this._UIAnvilOn[26] == 1
        and save.OptionsListAccount[21] == 0
        and (this._SineTimes[0] >= 0 and _SintimeElapsed_value <= 0 or _SintimeElapsed_value >= 0 and this._SineTimes[0] <= 0)
        and (save.CurrentMap < 20 or save.CurrentMap > 23)
        and "Tutorial" not in getCurrentSceneName():
        graphics.setFont(getFont(295))
        graphics.drawString("}", 479, 80)
    if save.MenuType2 == 1:
        if this._UISmithingOn[0] == 1
            and save.MenuType2TabSelected == 0
            and save.QuestComplete.Glumlee3 == 0:
            graphics.setFont(getFont(496))
            graphics.drawString(
                "\\", 549, 21 + 6
                * SinTime(1.7)
            )
        if this._UISmithingOn[0] == 1 and save.MenuType2TabSelected == 4:
            graphics.setFont(getFont(33))
            graphics.drawString("PAGE_@" + (this._MenuType2TabPage + 1), 438, 134)
            for i in range(3):
                graphics.drawString(
                    "Lv._"
                    + round(save.FurnaceLevels[floor(i
                      + 3 * this._MenuType2TabPage)]), round(554
                      - graphics.font.getTextWidth("Lv._"
                      + round(save.FurnaceLevels[floor(i + 3 * this._MenuType2TabPage)]))
                      / Engine.SCALE / 2), 155
                      + 82 * i
                )
            if this._MenuType2TabPage == 0:
                if save.QuestComplete.Glumlee3 == 0
                    and (this._SineTimes[0] >= 0 and _SintimeElapsed_value <= 0 or _SintimeElapsed_value >= 0 and this._SineTimes[0] <= 0):
                    graphics.setFont(getFont(309))
                graphics.drawString("烬", 505, 131)
                graphics.setFont(getFont(33))
            else:
                graphics.drawString("热", 398, 131)
            for i in range(3):
                this._DummyRepeatIndex = i
                graphics.drawString(str(str(this._FurnaceUpgradeText[floor(i + 3 * this._MenuType2TabPage)]).split("|")[0]), 342, 155
                  + 82 * i)
                graphics.drawString(str(str(this._FurnaceUpgradeText[floor(i + 3 * this._MenuType2TabPage)]).split("|")[1]), 352, 172
                  + 82 * i)
                graphics.drawString(str(str(this._FurnaceUpgradeText[floor(i + 3 * this._MenuType2TabPage)]).split("|")[2]), 352, 186
                  + 82 * i)
                if this._MenuType2TabPage == 0:
                    graphics.drawString(
                        "+"
                        + NotateNumber(
                            10
                            * save.FurnaceLevels[1] + 20, "Big"
                        ), 454, 268
                    )
                if round(save.FurnaceLevels[floor(i + 3 * this._MenuType2TabPage)]) >= CustomLists.RANDOlist[42][floor(i + 3 * this._MenuType2TabPage)]:
                    graphics.drawString("-MAX_LEVEL-", 384, 208 + 82 * i)
                else:
                    graphics.drawString("COST;", 343, 208 + 82 * i)
                    this._dummynumber = ForgeUpdateCosts(i + 3 * this._MenuType2TabPage)
                    this._dummynumber2 = 0
                    for index in range(5):
                        if not (this._dummynumber >= pow(100, index)):
                            break
                        this._dummynumber2 += 1
                    for index2 in range(floor(this._dummynumber2)):
                        graphics.drawString(str(this._CoinStrings[index2]), 390
                          + (30 - 4 * floor(this._dummynumber2 / 5))
                          * (this._dummynumber2 - (index2 + 1)), 202
                          + 82 * this._DummyRepeatIndex)
                        if len(str(this._dummynumber)) - (2 + 2 * index2) >= 0
                            and "0" != str(this._dummynumber).charAt(len(str(this._dummynumber)) - (2 + 2 * index2)):
                            this._dummytext = str(this._dummynumber).charAt(len(str(this._dummynumber))
                              - (2 + 2 * index2)) + str(this._dummynumber).charAt(len(str(this._dummynumber))
                              - (1 + 2 * index2))
                        else:
                            this._dummytext = "@@"
                              + str(this._dummynumber).charAt(len(str(this._dummynumber))
                              - (1 + 2 * index2))
                        graphics.drawString(this._dummytext, 400
                          + (30 - 4 * floor(this._dummynumber2 / 5))
                          * (this._dummynumber2 - (index2 + 1)), 214
                          + 82 * this._DummyRepeatIndex)
            if this._MenuType2TabPage == 0:
                graphics.drawString(
                    "AVAILABLE_SLOTS;temp"
                    + round(ForgeStats(0)),
                    round(
                        461
                        - graphics.font.getTextWidth(
                            "AVAILABLE_SLOTS;temp"
                            + round(ForgeStats(0))
                        ) / Engine.SCALE / 2
                    ), 400
                )
                graphics.drawString(
                    "MAX_ORE_CAPACITY;temp"
                    + round(ForgeStats(1)),
                    round(
                        461
                        - graphics.font.getTextWidth(
                            "MAX_ORE_CAPACITY;temp"
                            + round(ForgeStats(1))
                        ) / Engine.SCALE / 2
                    ), 420
                )
                graphics.drawString(
                    "FORGE_SPEED;temp"
                    + round(ForgeStats(2))
                    + "%", round(
                        461
                        - graphics.font.getTextWidth(
                            "FORGE_SPEED;temp"
                            + round(ForgeStats(2)) + "%"
                        ) / Engine.SCALE / 2
                    ), 440
                )
            else:
                graphics.drawString(
                    "FORGE_EXP_GAIN;temp+"
                    + round(ForgeStats(3))
                    + "%", round(
                        461
                        - graphics.font.getTextWidth(
                            "FORGE_EXP_GAIN;temp+"
                            + round(ForgeStats(3)) + "%"
                        ) / Engine.SCALE / 2
                    ), 400
                )
                graphics.drawString(
                    "CHANCE_FOR_MULTI_BARS;"
                    + round(ForgeStats(4))
                    + "%", round(
                        461
                        - graphics.font.getTextWidth(
                            "CHANCE_FOR_MULTI_BARS;"
                            + round(ForgeStats(4)) + "%"
                        ) / Engine.SCALE / 2
                    ), 420
                )
                graphics.drawString(
                    "CARD_DROP_CHANCE;temp+"
                    + round(ForgeStats(5))
                    + "%", round(
                        461
                        - graphics.font.getTextWidth(
                            "CARD_DROP_CHANCE;temp+"
                            + round(ForgeStats(5)) + "%"
                        ) / Engine.SCALE / 2
                    ), 440
                )
```

**Uses:** `ForgeStats`, `ForgeUpdateCosts`, `LANGUAGEfont`, `Language`, `NotateNumber`, `SinTime`, `charAt`, `drawString`, `getTextWidth`, `setFont`, `split`, `substring`  
**Reads:** `CurrentMap`, `CustomLists`, `FurnaceLevels`, `MenuType2`, `MenuType2TabSelected`, `OptionsListAccount`, `QuestComplete`  

### _event_INVENTORY

**Inputs:** `e`

**Tables:** `RANDOlist[103]`

```python
if this.wrapper.enabled:
    MenuType_value = save.MenuType != 1
        and save.MenuType != 0.2
    if MenuType_value or this._UIinventoryOn[0] != 0:
        if MenuType_value or this._UIinventoryOn[0] != 1:
            if MenuType_value and this._UIinventoryOn[0] == 1:
                removeImage(this._UIinventory[0])
                this._UIinventoryOn[0] = 0
                for i in range(5):
                    if save.MenuType == 0.2:
                        if i < 4 and this._UIinventoryOn[1 + i] == 1:
                            removeImage(this._UIinventory[i + 1])
                            this._UIinventoryOn[i + 1] = 0
                    elif this._UIinventoryOn[1 + i] == 1:
                        removeImage(this._UIinventory[i + 1])
                        this._UIinventoryOn[i + 1] = 0
                this._MoneyOwned = save.Money
                e = 0
                t = floor(totalcointypes(3))
                while e < t:
                    e += 1
                    if this._MoneyOwned > 10000000000:
                        this._MoneyOwned /= 10000000000
                this._DummyNumber4 = str(this._MoneyOwned).indexOf(".")
                if this._DummyNumber4 < 0:
                    this._DummyNumber4 = 10
                this._dummyText2 = str(this._MoneyOwned).substring(0, floor(min(min(10, this._DummyNumber4), len(str(this._MoneyOwned)))))
                for i in range(5):
                    this._DummyRepeatIndex = i
                    if this._UIinventoryOn[7 + i] == 1:
                        if len(str(this._dummyText2)) - (2 + 2 * i) >= 0
                            and "0" != str(this._dummyText2).charAt(len(str(this._dummyText2)) - (2 + 2 * i)):
                            this._dummytext = str(this._dummyText2).charAt(len(str(this._dummyText2))
                              - (2 + 2 * i)) + str(this._dummyText2).charAt(len(str(this._dummyText2))
                              - (1 + 2 * i))
                        else:
                            this._dummytext = str(this._dummyText2).charAt(len(str(this._dummyText2))
                              - (1 + 2 * i))
                        for index in range(len(this._dummytext)):
                            this._MoneyNumbersON[floor(index
                              + 2 * this._DummyRepeatIndex)] = 0
                            removeImage(this._MoneyNumbers[floor(index
                              + 2 * this._DummyRepeatIndex)])
                if this._UIinventoryOn[7] == 1:
                    removeImage(this._UIinventory[7])
                    this._UIinventoryOn[7] = 0
                if this._UIinventoryOn[8] == 1:
                    removeImage(this._UIinventory[8])
                    this._UIinventoryOn[8] = 0
                if this._UIinventoryOn[9] == 1:
                    removeImage(this._UIinventory[9])
                    this._UIinventoryOn[9] = 0
                if this._UIinventoryOn[10] == 1:
                    removeImage(this._UIinventory[10])
                    this._UIinventoryOn[10] = 0
                if this._UIinventoryOn[11] == 1:
                    removeImage(this._UIinventory[11])
                    this._UIinventoryOn[11] = 0
                for i in range(16):
                    if this._UIinventoryOn[i + 12] == 1:
                        removeImage(this._UIinventory[i + 12])
                for i in range(16):
                    if this._UIinventoryOn[i + 28] == 1:
                        removeImage(this._UIinventory[i + 28])
                        this._UIinventoryOn[i + 28] = 0
                for i in range(16):
                    if this._UIinventoryOn[44 + i] == 1:
                        this._DummyRepeatIndex = i
                        t = 0
                        r = this._UIinventory[floor(this._DummyRepeatIndex + 44)]
                        while t < len(r):
                            s = r[t]
                            t += 1
                            removeImage(s)
                        this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] = 0
                if this._UIinventoryOn[270] == 1:
                    removeImage(this._UIinventory[270])
                    this._UIinventoryOn[270] = 0
                if this._UIinventoryOn[271] == 1:
                    removeImage(this._UIinventory[271])
                    this._UIinventoryOn[271] = 0
                for i in range(10):
                    if this._UIinventoryOn[i + 371] == 1:
                        removeImage(this._UIinventory[i + 371])
                        this._UIinventoryOn[i + 371] = 0
        else:
            if save.MenuType == 0.2
                and this._ScrollCircleINFO[67] != save.MenuType
                and this._UIinventoryOn[1] == 1:
                this._ScrollCircleINFO[67] = save.MenuType
                for i in range(16):
                    if this._UIinventoryOn[44 + i] == 1:
                        this._DummyRepeatIndex = i
                        t = 0
                        r = this._UIinventory[floor(this._DummyRepeatIndex + 44)]
                        while t < len(r):
                            s = r[t]
                            t += 1
                            removeImage(s)
                        this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] = 0
                if this._UIinventoryOn[1] == 1:
                    removeImage(this._UIinventory[1])
                    this._UIinventoryOn[1] = 0
                if this._UIinventoryOn[2] == 1:
                    removeImage(this._UIinventory[2])
                    this._UIinventoryOn[2] = 0
                if this._UIinventoryOn[3] == 1:
                    removeImage(this._UIinventory[3])
                    this._UIinventoryOn[3] = 0
                if this._UIinventoryOn[4] == 1:
                    removeImage(this._UIinventory[4])
                    this._UIinventoryOn[4] = 0
                if this._UIinventoryOn[5] == 1:
                    removeImage(this._UIinventory[5])
                    this._UIinventoryOn[5] = 0
                for i in range(4):
                    this._UIinventory[i + 1] = addImgInst("UIObolInvent"
                      + (i + 1) + ".png")
                    attachImageToActor(this._UIinventory[i
                      + 1], this.actor, 631 + 79
                      * i, 80, 1)
                    this._UIinventoryOn[i + 1] = 1
                    if save.InventorySelected == i:
                        clearFiltersForImage(this._UIinventory[i + 1])
                    else:
                        setFilterForImage(
                            this._UIinventory[i + 1],
                            createBrightnessFilter(-30)
                        )
            if save.MenuType != 0.2:
                this._ScrollCircleINFO[67] = save.MenuType
            save.MenuType2
            if this._ScrollCircleINFO[77] != save.Money:
                this._ScrollCircleINFO[77] = save.Money
                this._MoneyOwned = save.Money
                this._DummyNumber4 = 0
                if this._MoneyOwned > 10000000000:
                    this._MoneyOwned /= 10000000000
                    this._DummyNumber4 = 1
                    e = 0
                    while e < round(totalcointypes(3) - 1):
                        e += 1
                        if this._MoneyOwned > 10000000000:
                            this._MoneyOwned /= 10000000000
                            this._DummyNumber4 += 1
                    for index2 in range(5):
                        if this._UIinventoryOn[index2 + 7] == 1:
                            removeImage(this._UIinventory[index2 + 7])
                            this._UIinventoryOn[index2 + 7] = 0
                        if this._UIinventoryOn[index2 + 7] == 0:
                            this._UIinventory[index2
                              + 7] = addImgInst("Coins"
                              + (index2 + (1 + 5 * this._DummyNumber4))
                              + ".png")
                    this._DummyNumber4 = 1
                else:
                    for index3 in range(5):
                        if this._UIinventoryOn[index3 + 7] == 1:
                            removeImage(this._UIinventory[index3 + 7])
                            this._UIinventoryOn[index3 + 7] = 0
                        if this._UIinventoryOn[index3 + 7] == 0:
                            this._UIinventory[index3
                              + 7] = addImgInst("Coins" + (index3 + 1) + ".png")
                for i in range(5):
                    if this._MoneyOwned >= pow(100, i) or i == 0:
                        if this._UIinventoryOn[7 + i] == 0:
                            attachImageToActor(this._UIinventory[i
                              + 7], this.actor, 907
                              - 30 * i, round(432 - 3 * this._DummyNumber4), 1)
                            this._UIinventoryOn[7 + i] = 1
                    elif this._UIinventoryOn[7 + i] == 1:
                        removeImage(this._UIinventory[i + 7])
                        this._UIinventoryOn[7 + i] = 0
                        this._DummyRepeatIndex = i
                        if this._MoneyNumbersON[floor(2 * this._DummyRepeatIndex)] == 1:
                            this._MoneyNumbersON[floor(2 * this._DummyRepeatIndex)] = 0
                            removeImage(this._MoneyNumbers[floor(2
                              * this._DummyRepeatIndex)])
                        if this._MoneyNumbersON[floor(1 + 2 * this._DummyRepeatIndex)] == 1:
                            this._MoneyNumbersON[floor(1
                              + 2 * this._DummyRepeatIndex)] = 0
                            removeImage(this._MoneyNumbers[floor(1
                              + 2 * this._DummyRepeatIndex)])
            for i in range(16):
                if save.MenuType == 0.2:
                    this._dummyText2 = str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(i
                      + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)])])
                else:
                    this._dummyText2 = str(save.InventoryOrder[floor(i
                      + 16 * save.InventorySelected)])
                if this._UIinventoryOn[i + 28] == 0 and "Blank" != this._dummyText2:
                    attachImageToActor(this._UIinventory[i
                      + 28], this.actor, 645 + 74
                      * (i - 4 * floor(i / 4)), 140
                      + 74 * floor(i / 4), 1)
                    this._UIinventoryOn[i + 28] = 1
                elif this._UIinventoryOn[i + 28] == 1 and "Blank" == this._dummyText2:
                    removeImage(this._UIinventory[i + 28])
                    this._UIinventoryOn[i + 28] = 0
            for i in range(16):
                this._DummyRepeatIndex = i
                if save.MenuType == 0.2:
                    if "LockedInvSpace" == str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(i + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)])]):
                        this._dummyText2 = "LockedInvSpaceG"
                    else:
                        this._dummyText2 = str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(i
                          + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)])])
                else:
                    this._dummyText2 = str(save.InventoryOrder[floor(i
                      + 16 * save.InventorySelected)])
                if this._dummyText2 != str(this._InventoryOrderImgInst[i]):
                    removeImage(this._UIinventory[i + 12])
                    this._UIinventory[i + 12] = addImgInst(this._dummyText2 + ".png")
                    attachImageToActor(this._UIinventory[i
                      + 12], this.actor, 641 + 74
                      * (i - 4 * floor(i / 4)), 136
                      + 74 * floor(i / 4), 1)
                    this._UIinventoryOn[i + 12] = 1
                    this._InventoryOrderImgInst[i] = this._dummyText2
                    if save.MenuType != 0.2
                        and this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] == 1
                        and save.ItemQuantity[floor(i + 16 * save.InventorySelected)] == this._ListofNumbersQuantity[i]:
                        t = 0
                        r = this._UIinventory[floor(this._DummyRepeatIndex + 44)]
                        while t < len(r):
                            s = r[t]
                            t += 1
                            removeImage(s)
                        if save.ItemQuantity[floor(i + 16 * save.InventorySelected)] >= 10000000:
                            this._dummytext = floor(
                                save.ItemQuantity[floor(i
                                  + 16 * save.InventorySelected)]
                                  / 1000000
                            ) + "M"
                            this._DummyList = []
                            for index4 in range(len(this._dummytext)):
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - index4) + "_g.png"))
                        else:
                            this._dummytext = str(save.ItemQuantity[floor(i
                              + 16 * save.InventorySelected)])
                            this._DummyList = []
                            for index5 in range(len(this._dummytext)):
                                this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                  - 1 - index5) + "_w.png"))
                        this._UIinventory[floor(44
                          + this._DummyRepeatIndex)] = this._DummyList
                        for s in range(len(this._UIinventory[floor(this._DummyRepeatIndex + 44)])):
                            attachImageToActor(this._UIinventory[floor(this._DummyRepeatIndex
                              + 44)][s], this.actor, floor(698
                              - 8 * s + 74 * (this._DummyRepeatIndex
                              - 4 * floor(this._DummyRepeatIndex / 4))), 191
                              + 74 * floor(this._DummyRepeatIndex
                              / 4), 1)
            if this._MoneyOwned2 != save.Money:
                this._MoneyOwned2 = save.Money
                this._MoneyOwned = save.Money
                e = 0
                while e < floor(totalcointypes(3)):
                    e += 1
                    if this._MoneyOwned > 10000000000:
                        this._MoneyOwned /= 10000000000
                this._DummyNumber4 = str(this._MoneyOwned).indexOf(".")
                if this._DummyNumber4 < 0:
                    this._DummyNumber4 = 10
                this._dummyText2 = str(this._MoneyOwned).substring(0, floor(min(min(10, this._DummyNumber4), len(str(this._MoneyOwned)))))
                for i in range(len(this._MoneyNumbers)):
                    if this._MoneyNumbersON[i] == 1:
                        removeImage(this._MoneyNumbers[i])
                        this._MoneyNumbersON[i] = 0
                for i in range(5):
                    this._DummyRepeatIndex = i
                    if this._UIinventoryOn[floor(7 + this._DummyRepeatIndex)] == 1:
                        if len(str(this._dummyText2)) - (2 + 2 * i) >= 0
                            and "0" != str(this._dummyText2).charAt(len(str(this._dummyText2)) - (2 + 2 * i)):
                            this._dummytext = str(this._dummyText2).charAt(len(str(this._dummyText2))
                              - (2 + 2 * i)) + str(this._dummyText2).charAt(len(str(this._dummyText2))
                              - (1 + 2 * i))
                        else:
                            this._dummytext = str(this._dummyText2).charAt(len(str(this._dummyText2))
                              - (1 + 2 * i))
                        for index6 in range(len(this._dummytext)):
                            if len(this._dummytext) == 1
                                and this._MoneyNumbersON[floor(1 + 2 * this._DummyRepeatIndex)] == 1:
                                removeImage(this._MoneyNumbers[floor(1
                                  + 2 * this._DummyRepeatIndex)])
                                this._MoneyNumbersON[floor(1
                                  + 2 * this._DummyRepeatIndex)] = 0
                            if this._MoneyNumbersON[floor(index6 + 2 * this._DummyRepeatIndex)] == 1:
                                removeImage(this._MoneyNumbers[floor(index6
                                  + 2 * this._DummyRepeatIndex)])
                            this._MoneyNumbers[floor(index6
                              + 2 * this._DummyRepeatIndex)] = addImgInst(this._dummytext.charAt(len(this._dummytext)
                              - 1 - index6) + "_w.png")
                            attachImageToActor(this._MoneyNumbers[floor(index6
                              + 2 * this._DummyRepeatIndex)], this.actor, floor(925
                              - (8 * index6 + 30 * this._DummyRepeatIndex)), 444, 1)
                            this._MoneyNumbersON[floor(index6
                              + 2 * this._DummyRepeatIndex)] = 1
            if save.MenuType != 0.2:
                for i in range(16):
                    this._DummyRepeatIndex = i
                    if "Blank" != save.InventoryOrder[floor(i + 16 * save.InventorySelected)]:
                        if save.ItemQuantity[floor(i + 16 * save.InventorySelected)] != this._ListofNumbersQuantity[i]:
                            s = save.ItemDefinitionsGET
                            s = "a" != str(s[str(save.InventoryOrder[floor(i
                              + 16 * save.InventorySelected)])].typeGen).charAt(0)
                        else:
                            s = false
                        if s:
                            s = true
                        else:
                            if this._ListofNumbersQuantity[i] == 0.5:
                                s = save.ItemDefinitionsGET
                                s = "a" != str(s[str(save.InventoryOrder[floor(i
                                  + 16 * save.InventorySelected)])].typeGen).charAt(0)
                            else:
                                s = false
                            if s:
                                s = true
                            elif this._ListofNumbersQuantity[i] != 0.5:
                                s = save.ItemDefinitionsGET
                                s = "a" == str(s[str(save.InventoryOrder[floor(i
                                  + 16 * save.InventorySelected)])].typeGen).charAt(0)
                            else:
                                s = false
                        if s:
                            if this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] == 0
                                and save.ItemQuantity[floor(i + 16 * save.InventorySelected)] > 0:
                                if save.ItemQuantity[floor(i + 16 * save.InventorySelected)] >= 10000000:
                                    this._dummytext = floor(
                                        save.ItemQuantity[floor(i
                                          + 16 * save.InventorySelected)]
                                          / 1000000
                                    ) + "M"
                                    this._DummyList = []
                                    for index7 in range(len(this._dummytext)):
                                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                          - 1 - index7) + "_g.png"))
                                else:
                                    this._dummytext = str(save.ItemQuantity[floor(i
                                      + 16 * save.InventorySelected)])
                                    this._DummyList = []
                                    for index8 in range(len(this._dummytext)):
                                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                          - 1 - index8) + "_w.png"))
                                this._UIinventory[floor(44
                                  + this._DummyRepeatIndex)] = this._DummyList
                                s = save.ItemDefinitionsGET
                                if "a" != str(s[str(save.InventoryOrder[floor(i + 16 * save.InventorySelected)])].typeGen).charAt(0):
                                    for index9 in range(len(this._UIinventory[floor(this._DummyRepeatIndex + 44)])):
                                        attachImageToActor(this._UIinventory[floor(this._DummyRepeatIndex
                                          + 44)][index9], this.actor, floor(698
                                          - 8 * index9 + 74
                                          * (this._DummyRepeatIndex
                                          - 4 * floor(this._DummyRepeatIndex / 4))), 191
                                          + 74 * floor(this._DummyRepeatIndex
                                          / 4), 1)
                                    this._UIinventoryOn[floor(44
                                      + this._DummyRepeatIndex)] = 1
                                    this._ListofNumbersQuantity[floor(this._DummyRepeatIndex)] = save.ItemQuantity[floor(i
                                      + 16 * save.InventorySelected)]
                                else:
                                    this._ListofNumbersQuantity[floor(this._DummyRepeatIndex)] = 0.5
                            elif this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] == 1
                                and save.ItemQuantity[floor(i + 16 * save.InventorySelected)] > 0:
                                t = 0
                                r = this._UIinventory[floor(this._DummyRepeatIndex
                                  + 44)]
                                while t < len(r):
                                    s = r[t]
                                    t += 1
                                    removeImage(s)
                                this._UIinventoryOn[floor(44
                                  + this._DummyRepeatIndex)] = 0
                                if save.ItemQuantity[floor(i + 16 * save.InventorySelected)] >= 10000000:
                                    this._dummytext = floor(
                                        save.ItemQuantity[floor(i
                                          + 16 * save.InventorySelected)]
                                          / 1000000
                                    ) + "M"
                                    this._DummyList = []
                                    for index10 in range(len(this._dummytext)):
                                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                          - 1 - index10) + "_g.png"))
                                else:
                                    this._dummytext = str(save.ItemQuantity[floor(i
                                      + 16 * save.InventorySelected)])
                                    this._DummyList = []
                                    for index11 in range(len(this._dummytext)):
                                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                                          - 1 - index11) + "_w.png"))
                                this._UIinventory[floor(44
                                  + this._DummyRepeatIndex)] = this._DummyList
                                s = save.ItemDefinitionsGET
                                if "a" != str(s[str(save.InventoryOrder[floor(this._DummyRepeatIndex + 16 * save.InventorySelected)])].typeGen).charAt(0):
                                    for index12 in range(len(this._UIinventory[floor(this._DummyRepeatIndex + 44)])):
                                        attachImageToActor(this._UIinventory[floor(this._DummyRepeatIndex
                                          + 44)][index12], this.actor, floor(698
                                          - 8 * index12 + 74
                                          * (this._DummyRepeatIndex
                                          - 4 * floor(this._DummyRepeatIndex / 4))), 191
                                          + 74 * floor(this._DummyRepeatIndex
                                          / 4), 1)
                                    this._UIinventoryOn[floor(44
                                      + this._DummyRepeatIndex)] = 1
                                    this._ListofNumbersQuantity[floor(this._DummyRepeatIndex)] = save.ItemQuantity[floor(i
                                      + 16 * save.InventorySelected)]
                                else:
                                    this._ListofNumbersQuantity[floor(this._DummyRepeatIndex)] = 0.5
                            elif this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] != 1
                                or save.ItemQuantity[floor(i + 16 * save.InventorySelected)] != 0:
                                s = save.ItemDefinitionsGET
                                s = "a" == str(s[str(save.InventoryOrder[floor(i
                                  + 16 * save.InventorySelected)])].typeGen).charAt(0)
                            else:
                                s = true
                            if s
                                and this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] == 1:
                                this._ListofNumbersQuantity[floor(this._DummyRepeatIndex)] = save.ItemQuantity[floor(i
                                  + 16 * save.InventorySelected)]
                                i = 0
                                s = this._UIinventory[floor(this._DummyRepeatIndex
                                  + 44)]
                                while i < len(s):
                                    t = s[i]
                                    i += 1
                                    removeImage(t)
                                this._UIinventoryOn[floor(44
                                  + this._DummyRepeatIndex)] = 0
                    elif this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] == 1:
                        i = 0
                        this._ListofNumbersQuantity[floor(this._DummyRepeatIndex)] = 0
                        s = this._UIinventory[floor(this._DummyRepeatIndex + 44)]
                        while i < len(s):
                            t = s[i]
                            i += 1
                            removeImage(t)
                        this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] = 0
    else:
        if save.MenuType == 0.2:
            this._UIinventory[0] = addImgInst("UIinventoryOb.png")
            attachImageToActor(this._UIinventory[0], this.actor, 626, 71, 1)
        else:
            this._UIinventory[0] = addImgInst("UIinventory.png")
            attachImageToActor(this._UIinventory[0], this.actor, 625, 66, 1)
            for index13 in range(floor(min(save.InventorySlotsOwned, len(save.InventoryOrder)))):
                if save.InventoryOrder[index13] not in save.Cards[1]:
                    if not str(save.InventoryOrder[index13]).startswith("Cards")
                        and "Replica" not in str(save.InventoryOrder[index13]):
                        if save.InventoryOrder[index13] not in CustomLists.RANDOlist[103]:
                            save.Cards[1].push(save.InventoryOrder[index13])
        this._UIinventoryOn[0] = 1
        save.MenuType2
        this._MoneyOwned = save.Money
        this._DummyNumber4 = 0
        if this._MoneyOwned > 10000000000:
            this._MoneyOwned /= 10000000000
            this._DummyNumber4 = 1
            e = 0
            while e < round(totalcointypes(3) - 1):
                e += 1
                if this._MoneyOwned > 10000000000:
                    this._MoneyOwned /= 10000000000
                    this._DummyNumber4 = round(this._DummyNumber4 + 1)
            for index14 in range(5):
                if this._UIinventoryOn[index14 + 7] == 0:
                    this._UIinventory[index14
                      + 7] = addImgInst("Coins"
                      + (index14 + (1 + 5 * this._DummyNumber4))
                      + ".png")
            this._DummyNumber4 = 1
        for i in range(5):
            if this._MoneyOwned >= pow(100, i) or i == 0:
                attachImageToActor(this._UIinventory[i
                  + 7], this.actor, 907 - 30
                  * i, round(432 - 3 * this._DummyNumber4), 1)
                this._UIinventoryOn[7 + i] = 1
        if save.MenuType == 0.2:
            attachImageToActor(this._UIinventory[270], this.actor, 940, 122, 1)
            this._UIinventoryOn[270] = 1
            attachImageToActor(
                this._UIinventory[271], this.actor, 934,
                floor(this._ScrollCircleINFO[floor(20 + save.InventorySelected)]), 1
            )
            this._UIinventoryOn[271] = 1
        if save.MenuType == 0.2:
            for index15 in range(4):
                this._UIinventory[index15
                  + 1] = addImgInst("UIObolInvent" + (index15 + 1) + ".png")
                attachImageToActor(this._UIinventory[index15
                  + 1], this.actor, 631 + 79
                  * index15, 80, 1)
                this._UIinventoryOn[index15 + 1] = 1
                if save.InventorySelected == index15:
                    clearFiltersForImage(this._UIinventory[index15 + 1])
                else:
                    setFilterForImage(
                        this._UIinventory[index15 + 1],
                        createBrightnessFilter(-30)
                    )
        else:
            if save.InventorySelected >= ceil(save.InventorySlotsOwned / 16):
                save.InventorySelected = round(ceil(save.InventorySlotsOwned / 16) - 1)
            for i in range(5):
                this._UIinventory[i + 1] = addImgInst("UIinventoryTabs"
                  + (i + 1) + ".png")
                if ceil(save.InventorySlotsOwned / 16) > i:
                    attachImageToActor(this._UIinventory[i
                      + 1], this.actor, 632 + 63
                      * i, 80, 1)
                    this._UIinventoryOn[i + 1] = 1
                    if save.InventorySelected == i:
                        clearFiltersForImage(this._UIinventory[i + 1])
                    else:
                        setFilterForImage(
                            this._UIinventory[i + 1],
                            createBrightnessFilter(-30)
                        )
            this._UIinventory[371] = addImgInst("UIinventoryExp"
              + max(0, floor((save.InventorySlotsOwned - 81) / 16))
              + ".png")
            for i in range(10):
                this._UIinventory[round(372
                  + i)] = addImgInst("UIinventoryExpN"
                  + max(0, floor((save.InventorySlotsOwned - 81) / 16))
                  + ".png")
            if save.InventorySlotsOwned >= 81:
                attachImageToActor(this._UIinventory[371], this.actor, 632, 79, 1)
                this._UIinventoryOn[371] = 1
                for index16 in range((6 + floor((save.InventorySlotsOwned - 81) / 16))):
                    attachImageToActor(
                        this._UIinventory[index16 + 372], this.actor,
                        floor(632 + index16 * Thingies("XdivideforInventoryTabs", 0, 0)), 80, 1
                    )
                    this._UIinventoryOn[index16 + 372] = 1
                this._TriggeredText = "a"
                this._customEvent_StuffWhatever()
        for i in range(16):
            if save.MenuType == 0.2:
                this._dummyText2 = str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(i
                  + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)])])
            else:
                this._dummyText2 = str(save.InventoryOrder[floor(i
                  + 16 * save.InventorySelected)])
            if "Blank" != this._dummyText2:
                attachImageToActor(this._UIinventory[i
                  + 28], this.actor, 645 + 74
                  * (i - 4 * floor(i / 4)), 140
                  + 74 * floor(i / 4), 1)
                this._UIinventoryOn[i + 28] = 1
        for i in range(16):
            if save.MenuType == 0.2:
                if "LockedInvSpace" == str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(i + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)])]):
                    this._UIinventory[i + 12] = addImgInst("LockedInvSpaceG.png")
                else:
                    this._UIinventory[i + 12] = addImgInst(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(i
                      + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)])]
                      + ".png")
            else:
                if this._ScrollCircleINFO[55] != save.InventorySlotsOwned:
                    this._ScrollCircleINFO[55] = save.InventorySlotsOwned
                    for index17 in range(112): # walks save.InventoryOrder[0..111]
                        if save.InventorySlotsOwned > index17:
                            if "LockedInvSpace" == save.InventoryOrder[index17]:
                                save.InventoryOrder[index17] = "Blank"
                        else:
                            save.InventoryOrder[index17] = "LockedInvSpace"
                this._UIinventory[i + 12] = addImgInst(save.InventoryOrder[floor(i
                  + 16 * save.InventorySelected)]
                  + ".png")
            attachImageToActor(this._UIinventory[i
              + 12], this.actor, 641 + 74
              * (i - 4 * floor(i / 4)), 136
              + 74 * floor(i / 4), 1)
            this._UIinventoryOn[i + 12] = 1
        this._MoneyOwned = save.Money
        e = 0
        while e < floor(totalcointypes(3)):
            e += 1
            if this._MoneyOwned > 10000000000:
                this._MoneyOwned /= 10000000000
        this._DummyNumber4 = str(this._MoneyOwned).indexOf(".")
        if this._DummyNumber4 < 0:
            this._DummyNumber4 = 10
        this._dummyText2 = str(this._MoneyOwned).substring(0, floor(min(min(10, this._DummyNumber4), len(str(this._MoneyOwned)))))
        for i in range(5):
            this._DummyRepeatIndex = i
            if this._UIinventoryOn[7 + i] == 1:
                if len(str(this._dummyText2)) - (2 + 2 * i) >= 0
                    and "0" != str(this._dummyText2).charAt(len(str(this._dummyText2)) - (2 + 2 * i)):
                    this._dummytext = str(this._dummyText2).charAt(len(str(this._dummyText2))
                      - (2 + 2 * i)) + str(this._dummyText2).charAt(len(str(this._dummyText2))
                      - (1 + 2 * i))
                else:
                    this._dummytext = str(this._dummyText2).charAt(len(str(this._dummyText2))
                      - (1 + 2 * i))
                for index18 in range(len(this._dummytext)):
                    this._MoneyNumbers[floor(index18
                      + 2 * this._DummyRepeatIndex)] = addImgInst(this._dummytext.charAt(len(this._dummytext)
                      - 1 - index18) + "_w.png")
                    this._MoneyNumbersON[floor(index18
                      + 2 * this._DummyRepeatIndex)] = 1
                    attachImageToActor(this._MoneyNumbers[floor(index18
                      + 2 * this._DummyRepeatIndex)], this.actor, floor(925
                      - (8 * index18 + 30 * this._DummyRepeatIndex)), 444, 1)
        if save.MenuType != 0.2:
            for index19 in range(16):
                this._DummyRepeatIndex = index19
                this._ListofNumbersQuantity[index19] = save.ItemQuantity[floor(index19
                  + 16 * save.InventorySelected)]
                if save.ItemQuantity[floor(index19 + 16 * save.InventorySelected)] >= 10000000:
                    this._dummytext = floor(
                        save.ItemQuantity[floor(index19 + 16 * save.InventorySelected)]
                          / 1000000
                    ) + "M"
                    this._DummyList = []
                    for index20 in range(len(this._dummytext)):
                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                          - 1 - index20) + "_g.png"))
                else:
                    this._dummytext = str(save.ItemQuantity[floor(index19
                      + 16 * save.InventorySelected)])
                    this._DummyList = []
                    for index21 in range(len(this._dummytext)):
                        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
                          - 1 - index21) + "_w.png"))
                this._UIinventory[floor(44 + this._DummyRepeatIndex)] = this._DummyList
                if save.ItemQuantity[floor(index19 + 16 * save.InventorySelected)] > 0:
                    s = save.ItemDefinitionsGET
                    if "a" != str(s[str(save.InventoryOrder[floor(index19 + 16 * save.InventorySelected)])].typeGen).charAt(0):
                        for index22 in range(len(this._UIinventory[floor(44 + this._DummyRepeatIndex)])):
                            attachImageToActor(this._UIinventory[floor(44
                              + this._DummyRepeatIndex)][index22], this.actor, floor(698
                              - 8 * index22 + 74 * (this._DummyRepeatIndex
                              - 4 * floor(this._DummyRepeatIndex / 4))), 191
                              + 74 * floor(this._DummyRepeatIndex
                              / 4), 1)
                        this._UIinventoryOn[floor(44 + this._DummyRepeatIndex)] = 1
    if (save.MenuType == 1 or save.MenuType == 0.2)
        and this._UIinventoryOn[0] == 1
        and save.InventorySlotsOwned != this._ScrollCircleINFO[58]:
        this._ScrollCircleINFO[58] = save.InventorySlotsOwned
        for i in range(5):
            if save.MenuType == 0.2:
                if i < 4 and this._UIinventoryOn[1 + i] == 1:
                    removeImage(this._UIinventory[i + 1])
                    this._UIinventoryOn[i + 1] = 0
            elif this._UIinventoryOn[1 + i] == 1:
                removeImage(this._UIinventory[i + 1])
                this._UIinventoryOn[i + 1] = 0
        for i in range(16):
            if not (this._UIinventoryOn[i + 12] != 1
                or "Blank" != str(save.InventoryOrder[floor(i + 16 * save.InventorySelected)])
                and "LockedInvSpace" != str(save.InventoryOrder[floor(i + 16 * save.InventorySelected)])):
                removeImage(this._UIinventory[i + 12])
        for i in range(5):
            this._UIinventory[i + 1] = addImgInst("UIinventoryTabs" + (i + 1) + ".png")
            if ceil(save.InventorySlotsOwned / 16) > i:
                attachImageToActor(this._UIinventory[i
                  + 1], this.actor, 632 + 63
                  * i, 80, 1)
                this._UIinventoryOn[i + 1] = 1
                if save.InventorySelected == i:
                    clearFiltersForImage(this._UIinventory[i + 1])
                else:
                    setFilterForImage(
                        this._UIinventory[i + 1],
                        createBrightnessFilter(-30)
                    )
        for i in range(16):
            this._ScrollCircleINFO[55] = save.InventorySlotsOwned
            for index23 in range(112): # walks save.InventoryOrder[0..111]
                if save.InventorySlotsOwned > index23:
                    if "LockedInvSpace" == save.InventoryOrder[index23]:
                        save.InventoryOrder[index23] = "Blank"
                else:
                    save.InventoryOrder[index23] = "LockedInvSpace"
            if not ("Blank" != str(save.InventoryOrder[floor(i + 16 * save.InventorySelected)])
                and "LockedInvSpace" != str(save.InventoryOrder[floor(i + 16 * save.InventorySelected)])):
                attachImageToActor(this._UIinventory[i
                  + 12], this.actor, 641 + 74
                  * (i - 4 * floor(i / 4)), 136
                  + 74 * floor(i / 4), 1)
                this._UIinventoryOn[i + 12] = 1
        if save.InventorySlotsOwned > 80:
            if this._UIinventoryOn[1] == 1:
                this._UIinventory[1].set_alpha(0)
            if this._UIinventoryOn[2] == 1:
                this._UIinventory[2].set_alpha(0)
            if this._UIinventoryOn[3] == 1:
                this._UIinventory[3].set_alpha(0)
            if this._UIinventoryOn[4] == 1:
                this._UIinventory[4].set_alpha(0)
            if this._UIinventoryOn[5] == 1:
                this._UIinventory[5].set_alpha(0)
```

**Uses:** `Thingies`, `_customEvent_StuffWhatever`, `addImgInst`, `charAt`, `indexOf`, `push`, `set_alpha`, `substring`, `totalcointypes`  
**Reads:** `Cards`, `CustomLists`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemQuantity`, `MenuType`, `MenuType2`, `Money`, `ObolInventoryOrder`  

### _event_InventTabsHOLD

**Inputs:** `e`

**Tables:** `ObolXYcoords[*][*][0]`, `ObolXYcoords[*][*][1]`

```python
if this.wrapper.enabled:
    if isMouseDown():
        if save.MenuType == 1
            and getMouseY() > 70
            and getMouseY() < 128
            and getMouseX() > 632:
            this._dummynumber = floor(
                (getMouseX() - 632)
                / Thingies("XdivideforInventoryTabs", 0, 0)
            )
            if (save.CurrentMap != 50 or save.CauldronInfo[4][0] != 0)
                and save.MenuType == 1
                and ceil(save.InventorySlotsOwned / 16) - 1 >= this._dummynumber:
                if save.InventorySelected != this._dummynumber:
                    PlaySound("aTabSel")
                save.InventorySelected = this._dummynumber
                if save.InventorySelected == 0:
                    clearFiltersForImage(this._UIinventory[1])
                else:
                    setFilterForImage(
                        this._UIinventory[1],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 1:
                    clearFiltersForImage(this._UIinventory[2])
                else:
                    setFilterForImage(
                        this._UIinventory[2],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 2:
                    clearFiltersForImage(this._UIinventory[3])
                else:
                    setFilterForImage(
                        this._UIinventory[3],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 3:
                    clearFiltersForImage(this._UIinventory[4])
                else:
                    setFilterForImage(
                        this._UIinventory[4],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 4:
                    clearFiltersForImage(this._UIinventory[5])
                else:
                    setFilterForImage(
                        this._UIinventory[5],
                        createBrightnessFilter(-30)
                    )
                this._TriggeredText = "a"
                this._customEvent_StuffWhatever()
        if save.MenuType == 1 and save.MenuType2 == 0:
            if getMouseY() > 70
                and getMouseY() < 128
                and getMouseX() > 430
                and getMouseX() < 605:
                this._dummynumber = floor((getMouseX() - 430) / 60)
                if this._MenuType2TabPage != this._dummynumber:
                    PlaySound("aTabSel")
                this._MenuType2TabPage = this._dummynumber
                if this._dummynumber == 0:
                    clearFiltersForImage(this._UIinventory[127])
                else:
                    setFilterForImage(
                        this._UIinventory[127],
                        createBrightnessFilter(-30)
                    )
                if this._dummynumber == 1:
                    clearFiltersForImage(this._UIinventory[128])
                else:
                    setFilterForImage(
                        this._UIinventory[128],
                        createBrightnessFilter(-30)
                    )
                if this._dummynumber == 2:
                    clearFiltersForImage(this._UIinventory[129])
                else:
                    setFilterForImage(
                        this._UIinventory[129],
                        createBrightnessFilter(-30)
                    )
                if this._dummynumber == 1:
                    UnlockHint(0, 7)
        elif save.MenuType == 0.2
            and getMouseX() > 257
            and getMouseX() < 525
            and getMouseY() > 74
            and getMouseY() < 123
            and save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 0:
            if getMouseX() < 326:
                this._dummynumber = 0
            elif getMouseX() < 410:
                this._dummynumber = 1
            else:
                this._dummynumber = 2
            if save.MenuType2TabSelected != this._dummynumber:
                save.MenuType2TabSelected = this._dummynumber
                removeImage(this._UIinventory[220])
                this._UIinventory[220] = addImgInst("UIObolBase"
                  + round(save.MenuType2TabSelected + 1)
                  + ".png")
                attachImageToActor(this._UIinventory[220], this.actor, 252, 71, 1)
                this._UIinventoryOn[220] = 1
                for t in range(4):
                    removeImage(this._UIinventory[221 + t])
                    this._DummyNumber = if t == 0 then 258 else if t == 1 then 328 else if t == 2 then 431 else 541
                    attachImageToActor(this._UIinventory[221
                      + t], this.actor, floor(this._DummyNumber), 80, 1)
                    this._UIinventoryOn[221 + t] = 1
                    if save.MenuType2TabSelected == t:
                        clearFiltersForImage(this._UIinventory[221 + t])
                    else:
                        setFilterForImage(
                            this._UIinventory[221 + t],
                            createBrightnessFilter(-30)
                        )
                for t in range(45):
                    if this._UIinventoryOn[225 + t] == 1:
                        removeImage(this._UIinventory[225 + t])
                        this._UIinventoryOn[225 + t] = 0
                    if this._UIinventoryOn[287 + t] == 1:
                        i = 0
                        s = this._UIinventory[287 + t]
                        while i < len(s):
                            r = s[i]
                            i += 1
                            removeImage(r)
                        this._UIinventoryOn[287 + t] = 0
                if this._UIinventoryOn[272] == 1:
                    removeImage(this._UIinventory[272])
                    this._UIinventoryOn[272] = 0
                if this._UIinventoryOn[273] == 1:
                    removeImage(this._UIinventory[273])
                    this._UIinventoryOn[273] = 0
                if this._UIinventoryOn[274] == 1:
                    removeImage(this._UIinventory[274])
                    this._UIinventoryOn[274] = 0
                if save.MenuType2TabSelected < 3:
                    for index in range(len(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)])):
                        this._UIinventory[floor(225
                          + 21 * save.MenuType2TabSelected
                          + (index + 5 * floor(save.MenuType2TabSelected
                          / 2)))] = addImgInst(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][index]
                          + ".png")
                        attachImageToActor(
                            this._UIinventory[floor(225
                              + 21 * save.MenuType2TabSelected
                              + (index + 5 * floor(save.MenuType2TabSelected
                              / 2)))], this.actor,
                            floor(
                                -4
                                + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][0]
                            ),
                            floor(
                                -4
                                + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][1]
                            ), 1
                        )
                        this._UIinventoryOn[floor(225
                          + 21 * save.MenuType2TabSelected
                          + (index + 5 * floor(save.MenuType2TabSelected / 2)))] = 1
                        this._InventoryOrderImgInst[floor(41
                          + 21 * save.MenuType2TabSelected
                          + (index + 3 * floor(save.MenuType2TabSelected
                          / 2)))] = save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][index]
                        if save.MenuType2TabSelected < 2:
                            this._DummyRepeatIndex2 = index
                            if "ObolLocked" == str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][index]).substring(0, 10)
                                and this._UIinventoryOn[floor(287 + 21 * save.MenuType2TabSelected + index)] == 0:
                                for index2 in range(len(this._UIinventory[floor(287 + 21 * save.MenuType2TabSelected + this._DummyRepeatIndex2)])):
                                    attachImageToActor(
                                        this._UIinventory[floor(287
                                          + 21 * save.MenuType2TabSelected
                                          + this._DummyRepeatIndex2)][index2], this.actor,
                                        floor(
                                            9 * index2 - 4
                                            + (32 - round(4.5
                                              * (len(this._UIinventory[floor(287 + 21 * save.MenuType2TabSelected + this._DummyRepeatIndex2)])
                                              - 1)))
                                            + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][floor(this._DummyRepeatIndex2)][0]
                                        ),
                                        floor(
                                            32
                                            + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][floor(this._DummyRepeatIndex2)][1]
                                        ), 1
                                    )
                                this._UIinventoryOn[floor(287
                                  + 21 * save.MenuType2TabSelected
                                  + index)] = 1
    save.DropDisplayCD = 0
```

**Uses:** `PlaySound`, `Thingies`, `UnlockHint`, `_customEvent_StuffWhatever`, `addImgInst`, `substring`  
**Reads:** `CauldronInfo`, `CurrentMap`, `CustomLists`, `DropDisplayCD`, `InventorySelected`, `InventorySlotsOwned`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `ObolEquippedOrder`, `PixelHelperActor`  

### _event_ItemCraftcode

**Inputs:** `e`

**Tables:** `ItemToCraftEXP[*][*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 2
        and this._UIAnvilOn[26] == 1
        and save.MenuType2TabSelected == 0
        and this._ItemToCraftID[2] != 0
        and (this._TriggerCraft == 1 or this._TriggerCraft == 2):
        this._ScrollCircleINFO[71] = round(this._ScrollCircleINFO[69])
        this._ScrollCircleINFO[69] = round(this._ScrollCircleINFO[69])
        this._CanMakeItem = 2
        this._TriggerCraft = 0
        if this._ItemsOwnedMap.Blank == 0:
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = "FULL_INVENTORY"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
        else:
            runLater(400, this.actor):
                PlaySound("bAnvil" + randomInt(1, 3))
            t = this._ScrollCircleINFO[66]
            i = str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])
            if i not in t:
                t = this._ScrollCircleINFO[66]
                t[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])] = 1
                TaskProgress(0, 4, "total", len(this._ScrollCircleINFO[66]))
            if save.Tasks[5][0] == 24
                and "EquipmentHats1" == this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]:
                TaskProgress(0, 8, "add", 1)
            if save.Tasks[5][0] == 25
                and "EquipmentShoes9" == this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]:
                TaskProgress(0, 8, "add", 1)
            if save.Tasks[5][0] == 26
                and "EquipmentPants1" == this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]:
                TaskProgress(0, 8, "add", 1)
            if save.Tasks[5][0] == 27
                and "EquipmentShirts1" == this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]:
                TaskProgress(0, 8, "add", 1)
            elif "PeanutG" == this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]:
                Reg_ach_add_status(37, 1)
            if this._ItemToCraftID[0] == 0 and "Tutorial" not in getCurrentSceneName():
                if this._ItemToCraftID[1] == 0:
                    save.AnvilCraftStatus[0][1] = max(0, save.AnvilCraftStatus[0][1])
                    save.AnvilCraftStatus[0][2] = max(0, save.AnvilCraftStatus[0][2])
                    save.AnvilCraftStatus[0][3] = max(0, save.AnvilCraftStatus[0][3])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 5:
                    save.AnvilCraftStatus[0][6] = max(0, save.AnvilCraftStatus[0][6])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 6:
                    save.AnvilCraftStatus[0][7] = max(0, save.AnvilCraftStatus[0][7])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 8:
                    save.AnvilCraftStatus[0][9] = max(0, save.AnvilCraftStatus[0][9])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 10:
                    save.AnvilCraftStatus[0][11] = max(0, save.AnvilCraftStatus[0][11])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 12:
                    save.AnvilCraftStatus[0][13] = max(0, save.AnvilCraftStatus[0][13])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 14:
                    save.AnvilCraftStatus[0][15] = max(0, save.AnvilCraftStatus[0][15])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 16:
                    save.AnvilCraftStatus[0][17] = max(0, save.AnvilCraftStatus[0][17])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 17:
                    save.AnvilCraftStatus[0][18] = max(0, save.AnvilCraftStatus[0][18])
                    this._ScrollCircleTabTEMP = -1
                if this._ItemToCraftID[1] == 18:
                    save.AnvilCraftStatus[0][19] = max(0, save.AnvilCraftStatus[0][19])
                    this._ScrollCircleTabTEMP = -1
            giveEXP(
                2,
                SkillStats("SmithingEXPmulti")
                * CustomLists.ItemToCraftEXP[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][1]
            )
            for r in range(len(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])):
                this._DummyRepeatIndex = r
                this._DummyText = str(this._ItemToCraftCostsNAMES[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex)])
                this._DummyNumber = round(round(this._ScrollCircleINFO[69])
                  * this._ItemToCraftCostsAMOUNTS[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])][floor(this._DummyRepeatIndex)])
                if save.PixelHelperActor[3].ActorEvents_201._GenINFO[60] != 1:
                    for index in range(floor(save.InventorySlotsOwned)):
                        if not (this._DummyNumber > 0):
                            break
                        if save.InventoryOrder[index] == this._DummyText:
                            this._dummynumber2 = this._DummyNumber
                            this._DummyNumber -= min(save.ItemQuantity[index], this._dummynumber2)
                            t = this._ItemsOwnedMap
                            i = this._DummyText
                            t[i] = this._ItemsOwnedMap[this._DummyText]
                              - min(save.ItemQuantity[index], this._dummynumber2)
                            save.ItemQuantity[index] = round(save.ItemQuantity[index]
                              - min(save.ItemQuantity[index], this._dummynumber2))
                            if save.ItemQuantity[index] <= 0:
                                save.ItemQuantity[index] = 0
                                save.InventoryOrder[index] = "Blank"
            save.PixelHelperActor[3].ActorEvents_201._GenINFO[60] = 0
            if save.AnvilCraftStatus[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])] == 0:
                save.AnvilCraftStatus[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])] = 1
            if this._UIAnvilOn[31] == 1:
                AdjustImgInst("width", this._UIAnvil[31], 40)
                AdjustImgInst("height", this._UIAnvil[31], 40)
                GrowImgInstREAL(this._UIAnvil[31], 100, 100, 1.5, "Bounce Out")
            if "Bullet" == str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])
                and save.QuestComplete.Carpetiem2 == 0:
                save.QuestStatus.Carpetiem2[0] += round(this._ScrollCircleINFO[69])
            if str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]) not in save.Cards[1]:
                save.Cards[1].push(str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]))
            this._DummyNumber = save.InventorySlotsOwned
            for r in range(floor(this._DummyNumber)):
                temp = this._ScrollCircleINFO[71]
                t = save.ItemDefinitionsGET
                i = str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])
                this._dummynumber2 = min(
                    temp,
                    MaxCapacity(str(t[i].typeGen))
                    - save.ItemQuantity[r]
                )
                if save.InventoryOrder[r] == str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])]):
                    t = save.ItemQuantity[r]
                    i = save.ItemDefinitionsGET
                    t = t < MaxCapacity(str(i[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].typeGen))
                else:
                    t = false
                if t:
                    this._ScrollCircleINFO[71] = round(this._ScrollCircleINFO[71]
                      - this._dummynumber2)
                    save.ItemQuantity[r] += round(this._dummynumber2)
                    save.dummyDamageDealt = round(this._dummynumber2)
                    i = save.ItemDefinitionsGET
                    save.dummyDisplayPopup = str(i[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].displayName)
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    temp = 0
                    while temp < 5:
                        o = temp
                        temp += 1
                        if (o < 1 or save.PixelHelperActor[3].ActorEvents_201._GenINFO[65] == 0)
                            and (o < 1 or this._ScrollCircleINFO[50][2] > 0.25 and o < 4 or this._ScrollCircleINFO[50][2] > 0.05 and o < 2)
                            and (getMouseY() > 160 and this._ScrollCircleINFO[50][2] > 0.1 or getMouseY() < 160 and save.PixelHelperActor[3].ActorEvents_201._GenINFO[66] > 3 or randomInt(1, 10) == 1):
                            save.DummyPixelType = 10
                            t = Engine.engine
                            save.DummyNumber = 60 + randomInt(-13, 13)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-40, 40),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                    if not (this._ScrollCircleINFO[71] > 0):
                        break
                elif r + 1 == this._DummyNumber:
                    r = 0
                    i = floor(this._DummyNumber)
                    while r < i:
                        t = r++
                        if "Blank" == save.InventoryOrder[t]:
                            save.InventoryOrder[t] = str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])
                            i = save.ItemDefinitionsGET
                            if "a" == str(i[str(save.InventoryOrder[t])].typeGen).charAt(0):
                                save.ItemMap[t].Upgrade_Slots_Left = 0
                                i = save.ItemDefinitionsGET
                                if i[str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])].Upgrade_Slots_Left != 0
                                    and cache.DNSM.BoxRewards.OneSlot > 100 * randomFloat()
                                    and cache.DNSM.BoxRewards.OneSlot > 0.4:
                                    save.ItemMap[t].Upgrade_Slots_Left = 1
                                save.ItemMap[t].Weapon_Power = 0
                                save.ItemMap[t].Speed = 0
                                save.ItemMap[t].Reach = 0
                                save.ItemMap[t].Power = 0
                                save.ItemMap[t].Defence = 0
                                save.ItemMap[t].STR = 0
                                save.ItemMap[t].AGI = 0
                                save.ItemMap[t].WIS = 0
                                save.ItemMap[t].LUK = 0
                                save.ItemMap[t].UQ1val = 0
                                save.ItemMap[t].UQ2val = 0
                                i = save.ItemDefinitionsGET
                                if "0" != i[str(save.InventoryOrder[t])].UQ1txt:
                                    save.ItemMap[t].UQ1txt = 0
                                i = save.ItemDefinitionsGET
                                if "0" != i[str(save.InventoryOrder[t])].UQ2txt:
                                    save.ItemMap[t].UQ2txt = 0
                                if save.ItemMap[t].Premiumified == 1:
                                    save.ItemMap[t].Premiumified = 0
                            save.ItemQuantity[t] = round(this._ScrollCircleINFO[71])
                            save.dummyDamageDealt = round(this._ScrollCircleINFO[71])
                            r = save.ItemDefinitionsGET
                            temp = str(this._ItemToCraftNAME[floor(this._ItemToCraftID[0])][floor(this._ItemToCraftID[1])])
                            save.dummyDisplayPopup = str(r[temp].displayName)
                            i = save.ItemDefinitionsGET
                            r = str(save.InventoryOrder[t])
                            if "a" == str(i[r].typeGen).charAt(0)
                                and SkillStats("SmithingSpecCraftPCT") / 100 > randomFloat():
                                save.DummyNumber4 = randomInt(1, 4)
                                if save.DummyNumber4 == 1:
                                    save.DummyText3 = "STR"
                                elif save.DummyNumber4 == 2:
                                    save.DummyText3 = "AGI"
                                elif save.DummyNumber4 == 3:
                                    save.DummyText3 = "WIS"
                                else:
                                    save.DummyText3 = "LUK"
                                i = save.ItemMap[t]
                                r = save.DummyText3
                                temp = save.ItemMap[t]
                                temp = round(
                                    temp[save.DummyText3]
                                    + randomInt(
                                        floor(1 + 6 * GetBribeBonus("28" = Godlier Creation)),
                                        floor(4 + 8 * GetBribeBonus("28" = Godlier Creation))
                                    )
                                )
                                i[r] = temp
                                i = 0
                                while i < 6:
                                    r = i
                                    i += 1
                                    if r < 1
                                        or this._ScrollCircleINFO[50][2] > 0.2
                                        and r < 4
                                        or this._ScrollCircleINFO[50][2] > 0.05
                                        and r < 2:
                                        save.DummyPixelType = 10
                                        r = Engine.engine
                                        save.DummyNumber = randomInt(-13, 13)
                                        createRecycledActor(
                                            getActorType(38),
                                            getMouseX() - randomInt(-40, 40),
                                            getMouseY() - randomInt(-25, 5), 0
                                        )
                            elif save.PixelHelperActor[3].ActorEvents_201._GenINFO[65] == 0:
                                i = 0
                                while i < 6:
                                    r = i
                                    i += 1
                                    if (r < 1 or this._ScrollCircleINFO[50][2] > 0.2 and r < 4 or this._ScrollCircleINFO[50][2] > 0.05 and r < 2)
                                        and (getMouseY() > 160 and this._ScrollCircleINFO[50][2] > 0.1 or getMouseY() < 160 and save.PixelHelperActor[3].ActorEvents_201._GenINFO[66] > 3 or randomInt(1, 10) == 1):
                                        save.DummyPixelType = 10
                                        r = Engine.engine
                                        save.DummyNumber = 60 + randomInt(-13, 13)
                                        createRecycledActor(
                                            getActorType(38),
                                            getMouseX() - randomInt(-40, 40),
                                            getMouseY() - randomInt(-25, 5), 0
                                        )
                            createRecycledActor(
                                getActorType(34), 8, 457, 2
                            )
                            i = save.ItemDefinitionsGET
                            if "a" == str(i[str(save.InventoryOrder[t])].typeGen).charAt(0):
                                if save.PixelHelperActor[3].ActorEvents_201._GenINFO[78] == 1:
                                    save.PixelHelperActor[3].ActorEvents_201._GenINFO[79] = -1
                                    for index2 in range(len(save.ChestOrder)):
                                        if "Blank" == save.ChestOrder[index2]:
                                            save.PixelHelperActor[3].ActorEvents_201._GenINFO[79] = index2
                                            break
                                    if save.PixelHelperActor[3].ActorEvents_201._GenINFO[79] >= 0:
                                        save.ChestOrder[floor(save.PixelHelperActor[3].ActorEvents_201._GenINFO[79])] = save.InventoryOrder[t]
                                        save.ChestQuantity[floor(save.PixelHelperActor[3].ActorEvents_201._GenINFO[79])] = save.ItemQuantity[t]
                                        save.ChestMap[floor(save.PixelHelperActor[3].ActorEvents_201._GenINFO[79])] = FirebaseStorage.deepCopyMap(save.ItemMap[t])
                                        save.InventoryOrder[t] = "Blank"
                                        save.ItemQuantity[t] = 0
                                        save.ItemMap[t] = new StringMap()
                                        save.PopupType = 171
                                        save.DummyNumber = 0
                                        createRecycledActor(
                                            getActorType(40),
                                            getMouseX(),
                                            getMouseY() - 25, 0
                                        )
                                save.PixelHelperActor[3].ActorEvents_201._GenINFO[78] = 0
                            if t == round(this._DummyNumber - 1):
                                this._ItemsOwnedMap.Blank = 0
                            break
            if "TutorialB" == getCurrentSceneName():
                save.MenuType = 0
                save.MenuType2 = 0
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
    if save.NONdummies[0] != this._UIinventory[359]:
        this._customEvent_scroll1()
```

**Uses:** `AdjustImgInst`, `GetBribeBonus`, `GrowImgInstREAL`, `MaxCapacity`, `PlaySound`, `Reg_ach_add_status`, `SkillStats`, `TaskProgress`, `_customEvent_scroll1`, `charAt`, `getValue`, `giveEXP`, `push`  
**Reads:** `AnvilCraftStatus`, `Cards`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyNumber4`, `DummyPixelType`, `DummyText3`, `InventoryOrder`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `NONdummies`, `PixelHelperActor`, `PopupType`, `QuestComplete`, `QuestStatus`, `Tasks`, `dummyDamageDealt`, `dummyDisplayPopup`  

### _event_KillReqPortals

**Inputs:** `e`

**Tables:** `SkillLvReqSymbol[*]`

```python
if this.wrapper.enabled:
    if save.PlayerAutoMoveTOGGLE != this._UIinventoryOn[332]:
        if Language() >= 0:
            this._UIinventory[332] = addImgInst("UIbuttons"
              + save.Number2Letter[floor(Language())]
              + (7 - save.PlayerAutoMoveTOGGLE)
              + ".png")
        else:
            this._UIinventory[332] = addImgInst("UIbuttons"
              + (7 - save.PlayerAutoMoveTOGGLE)
              + ".png")
        attachImageToActor(this._UIinventory[332], this.actor, 413, 480, 1)
        this._UIinventoryOn[332] = save.PlayerAutoMoveTOGGLE
    if "TutorialC" != getCurrentSceneName() and "TutorialD" != getCurrentSceneName():
        for i in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
            this._DummyRepeatIndex = i
            if Windwalker("CompassTempest", 0, 0) == 1:
                if this._TempKill2Advance[i] == 1
                    and Windwalker("CanWeEnterPortal", save.CurrentMap, i) == 1:
                    s = 0
                    r = this._ImgInstList[i]
                    while s < len(r):
                        temp = r[s]
                        s += 1
                        removeImage(temp)
                    this._TempKill2Advance[i] = 0
            else:
                if save.KillsLeft2Advance[floor(save.CurrentMap)][i] > 2000000000:
                    this._DummyNumber4 = 2000000000
                elif save.KillsLeft2Advance[floor(save.CurrentMap)][i] < -10000:
                    this._DummyNumber4 = -10000
                else:
                    this._DummyNumber4 = ceil(save.KillsLeft2Advance[floor(save.CurrentMap)][i])
                if this._TempKill2Advance[i] != this._DummyNumber4:
                    if this._TempKill2Advance[i] > 0:
                        s = 0
                        r = this._ImgInstList[i]
                        while s < len(r):
                            temp = r[s]
                            s += 1
                            removeImage(temp)
                        if this._DummyNumber4 <= 0
                            and len(getValueForScene(save.SceneEvents_n, "_PortalsXY")) != 1
                            and "Tutorial" not in getCurrentSceneName():
                            save.DummyText = "DungPort"
                            createRecycledActor(
                                getActorType(209), 0, 0, 0
                            )
                            if FirebaseStorage.isElectron() == 1:
                                this._DummyText = "1,2,14,16,19,24,26"
                                if str(save.CurrentMap) in this._DummyText.split(","):
                                    FirebaseStorage.areaCheck(
                                        "Kill"
                                        + max(0, this._DummyText.split(",").indexOf(str(save.CurrentMap)))
                                    )
                    this._TempKill2Advance[i] = this._DummyNumber4
                    if this._DummyNumber4 > 0:
                        this._DummyList2 = []
                        if not (save.ExpType != 1 and save.ExpType != 1):
                            this._DummyList2.push(addImgInst("L_w.png"))
                            this._DummyList2.push(addImgInst("Vd_w.png"))
                        r = len(str(this._DummyNumber4))
                        for index in range(r):
                            if save.ExpType == 0 and this._DummyNumber4 < 1000:
                                this._DummyList2.push(addImgInst(str(this._DummyNumber4).charAt(index)
                                  + "_wB.png"))
                            else:
                                this._DummyList2.push(addImgInst(str(this._DummyNumber4).charAt(index)
                                  + "_w.png"))
                        if save.ExpType == 0 and this._DummyNumber4 < 1000:
                            this._DummyList2.push(addImgInst("KillsSkullB.png"))
                        else:
                            this._DummyList2.push(addImgInst(str(CustomLists.SkillLvReqSymbol[floor(save.ExpType)])))
                        this._dummynumber2 = round(
                            1
                            + (
                                addImgInst(str(CustomLists.SkillLvReqSymbol[floor(save.ExpType)])).get_height()
                                  / Engine.SCALE - 14
                            ) / 2
                        )
                        this._ImgInstList[i] = this._DummyList2
                        i = 0
                        while i < len(this._ImgInstList[floor(this._DummyRepeatIndex)]):
                            r = i
                            i += 1
                            if r > 1 and (save.ExpType == 1 or save.ExpType == 1):
                                this._dummynumber3 = 3
                            else:
                                this._dummynumber3 = 0
                            if r < len(this._ImgInstList[floor(this._DummyRepeatIndex)]) - 1:
                                if save.ExpType == 0 and this._DummyNumber4 < 1000:
                                    attachImageToActor(
                                        this._ImgInstList[floor(this._DummyRepeatIndex)][r],
                                        save.OriginPixelActor[0],
                                        floor(
                                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                              + 1)][0] + this._dummynumber3
                                              + 3 + 16 * r - 8
                                              * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                              - 2)
                                        ),
                                        floor(
                                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                              + 1)][1] - 17
                                        ), 2
                                    )
                                else:
                                    attachImageToActor(
                                        this._ImgInstList[floor(this._DummyRepeatIndex)][r],
                                        save.OriginPixelActor[0],
                                        floor(
                                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                              + 1)][0] + this._dummynumber3
                                              + 11 + 8 * r - 4
                                              * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                              - 2)
                                        ),
                                        round(
                                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                              + 1)][1] - 3
                                        ), 2
                                    )
                            elif save.ExpType == 0 and this._DummyNumber4 < 1000:
                                attachImageToActor(
                                    this._ImgInstList[floor(this._DummyRepeatIndex)][r],
                                    save.OriginPixelActor[0],
                                    floor(
                                        getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                          + 1)][0] + this._dummynumber3
                                          + 7 + 16 * r - 8 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                          - 2)
                                    ),
                                    floor(
                                        getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                          + 1)][1] - (this._dummynumber2
                                          + 17)
                                    ), 2
                                )
                            else:
                                attachImageToActor(
                                    this._ImgInstList[floor(this._DummyRepeatIndex)][r],
                                    save.OriginPixelActor[0],
                                    floor(
                                        getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                          + 1)][0] + this._dummynumber3
                                          + 13 + 8 * r - 4 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                          - 2)
                                    ),
                                    round(
                                        getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                          + 1)][1] - (this._dummynumber2
                                          + 3)
                                    ), 2
                                )
                    elif save.QuestComplete.Scripticus10 == 0:
                        this._dummynumber3 = 2
                        if save.KillsLeft2Advance[14][0] < 1:
                            this._dummynumber3 = 3
                        if save.KillsLeft2Advance[16][0] < 1:
                            this._dummynumber3 = 4
                        if save.KillsLeft2Advance[19][0] < 1:
                            this._dummynumber3 = 5
                        if save.KillsLeft2Advance[24][0] < 1:
                            this._dummynumber3 = 6
                        if save.KillsLeft2Advance[26][0] < 1:
                            this._dummynumber3 = 7
                        save.QuestStatus.Scripticus10[1] = this._dummynumber3
                if this._DummyNumber4 > 0.5
                    and len(getValueForScene(save.SceneEvents_n, "_PortalsXY")) != 1:
                    for index2 in range(len(this._ImgInstList[floor(this._DummyRepeatIndex)])):
                        if save.ExpType == 0 and this._DummyNumber4 < 1000:
                            setYForImage(
                                this._ImgInstList[floor(this._DummyRepeatIndex)][index2],
                                round(
                                    getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                      + 1)][1] - 20 + 4
                                    * Trigg("sin", -0.1 * index2, 1.7)
                                )
                            )
```

**Uses:** `Language`, `Trigg`, `Windwalker`, `addImgInst`, `charAt`, `get_height`, `indexOf`, `push`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyText`, `ExpType`, `KillsLeft2Advance`, `Number2Letter`, `OriginPixelActor`, `PlayerAutoMoveTOGGLE`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`  

### _event_LASTUPDATEitembox

**Inputs:** `e`

**Tables:** `CarryCapItemNames`, `CarryCapItemNames[*][*]`, `ItemToCraftNAME[*][*]`, `StampDescriptions`, `StampDescriptions[*]`

```python
EquipmentSets_entry = CustomMaps.EquipmentSets[this._dummyText2][3][0]
if this.wrapper.enabled:
    this._MouseReleased = 0
    if not (not isMouseDown() or this._ScreenCircleEngaged != 1 or getMouseX() > 807):
        this._ScreenCircleEngaged = 0
    if this._ScreenCircleEngaged == 1:
        this._ScrollCircleY = min(407, max(getMouseY() - 13, 134))
        setYForImage(this._UIAnvil[24], round(this._ScrollCircleY))
        this._ScrollCircleTAB = floor((this._ScrollCircleY - 134)
          / (274 / (1 + ceil((len(this._ItemToCraftNAME[floor(this._MenuType2TabPage)]) - 16) / 4))))
    elif this._ScreenCircleEngaged == 2:
        this._ScrollCircleINFO[0] = min(353, max(getMouseY() - 13, 134))
        setYForImage(this._UIinventory[174], round(this._ScrollCircleINFO[0]))
        this._ScrollCircleINFO[1] = floor((this._ScrollCircleINFO[0] - 134)
          / (220 / (1 + ceil(round(len(this._StatueNames) / 2) - 4))))
    elif this._ScreenCircleEngaged == 3:
        this._ScrollCircleINFO[7] = min(413, max(getMouseY() - 13, 154))
        setYForImage(this._UIinventory[194], round(this._ScrollCircleINFO[7]))
        this._ScrollCircleINFO[8] = floor((this._ScrollCircleINFO[7] - 154)
          / (260 / (1 + ceil(round(len(this._ShopNames)) - 4))))
    elif not (this._ScreenCircleEngaged != 4 and this._ScreenCircleEngaged != 4.1):
        this._ScrollCircleINFO[floor(20
          + save.InventorySelected)] = min(407, max(getMouseY() - 13, 134))
        setYForImage(
            this._UIinventory[271],
            round(this._ScrollCircleINFO[floor(20 + save.InventorySelected)])
        )
        this._ScrollCircleINFO[floor(24
          + save.InventorySelected)] = floor((this._ScrollCircleINFO[floor(20
          + save.InventorySelected)] - 134)
          / (274 / (1 + max(ceil(save.ObolInventorySlotsOwned[floor(save.InventorySelected)] - 3), 0))))
    if save.ShowItemDescriptionBox == 1:
        save.ShowItemDescriptionBox = 2
        this._DummyList = []
        for s in range(len(this._ItemStatsDisplayOrder)):
            this._DummyText = str(this._ItemStatsDisplayOrder[s])
            if s > 0:
                r = save.ItemMapToDisplayStats
                if this._DummyText in save.ItemMapToDisplayStats:
                    if s >= 9:
                        if s > 10:
                            temp = save.ItemDefinitionsGET
                            u = "a" == str(temp[save.ItemToDisplayStats].typeGen).charAt(0)
                        else:
                            u = false
                    else:
                        u = true
                else:
                    u = false
            else:
                u = false
            if u:
                s = this._DummyList
                r = save.ItemDefinitionsGET
                s.push(
                    r[save.ItemToDisplayStats][this._DummyText]
                    + save.ItemMapToDisplayStats[this._DummyText]
                )
            else:
                if s >= 9:
                    if s > 10:
                        r = save.ItemDefinitionsGET
                        g = "a" == str(r[save.ItemToDisplayStats].typeGen).charAt(0)
                    else:
                        g = false
                else:
                    g = true
                if g:
                    temp = this._DummyList
                    r = save.ItemDefinitionsGET
                    temp.push(r[save.ItemToDisplayStats][this._DummyText])
                else:
                    r = save.ItemMapToDisplayStats
                    if this._DummyText in save.ItemMapToDisplayStats:
                        r = true
                    else:
                        r = save.ItemDefinitionsGET
                        r = "0" != r[save.ItemToDisplayStats][this._DummyText]
                    if r:
                        r = save.ItemMapToDisplayStats
                        u = StringTools.replace(this._DummyText, "txt", "val")
                        if u in save.ItemMapToDisplayStats:
                            this._DummyList2 = []
                            r = save.ItemMapToDisplayStats
                            if this._DummyText in save.ItemMapToDisplayStats:
                                if "0" == str(save.ItemMapToDisplayStats[this._DummyText]):
                                    r = this._DummyList2
                                    u = save.ItemDefinitionsGET
                                    r.push(u[save.ItemToDisplayStats][this._DummyText])
                                else:
                                    this._DummyList2.push(save.ItemMapToDisplayStats[this._DummyText])
                            else:
                                r = this._DummyList2
                                u = save.ItemDefinitionsGET
                                r.push(u[save.ItemToDisplayStats][this._DummyText])
                            r = this._DummyList2
                            u = save.ItemDefinitionsGET
                            u = u[save.ItemToDisplayStats]
                            u = u[StringTools.replace(this._DummyText, "txt", "val")]
                            o = save.ItemMapToDisplayStats
                            r.push(u + o[StringTools.replace(this._DummyText, "txt", "val")])
                        else:
                            this._DummyList2 = []
                            r = save.ItemMapToDisplayStats
                            if this._DummyText in save.ItemMapToDisplayStats:
                                if "0" == str(save.ItemMapToDisplayStats[this._DummyText]):
                                    r = this._DummyList2
                                    u = save.ItemDefinitionsGET
                                    r.push(u[save.ItemToDisplayStats][this._DummyText])
                                else:
                                    this._DummyList2.push(save.ItemMapToDisplayStats[this._DummyText])
                            else:
                                r = this._DummyList2
                                u = save.ItemDefinitionsGET
                                r.push(u[save.ItemToDisplayStats][this._DummyText])
                            r = this._DummyList2
                            u = save.ItemDefinitionsGET
                            u = u[save.ItemToDisplayStats]
                            r.push(u[StringTools.replace(this._DummyText, "txt", "val")])
                    else:
                        this._DummyList2 = []
                        this._DummyList2.push("NULL")
                        this._DummyList2.push(0)
                    this._DummyList.push(this._DummyList2)
        save.dummyActor = this._DummyList
        save.DummyPixelType = 5
        e = 0
        save.DummyNumber = 0
        i = len(save.dummyActor)
        while e < i:
            s = e
            e += 1
            if s == 0:
                save.DummyNumber += 1
            else:
                if s >= 9:
                    if s > 10:
                        r = save.ItemDefinitionsGET
                        u = "a" == str(r[save.ItemToDisplayStats].typeGen).charAt(0)
                    else:
                        u = false
                else:
                    u = true
                if u:
                    if save.dummyActor[s] > 0:
                        s = true
                    elif s == 11:
                        temp = save.ItemDefinitionsGET
                        s = temp[save.ItemToDisplayStats].Upgrade_Slots_Left > 0
                    else:
                        s = false
                    if s:
                        r = Engine.engine
                        save.DummyNumber += 1
                elif save.dummyActor[s][1] > 0:
                    r = Engine.engine
                    save.DummyNumber += 1
        r = save.ItemDefinitionsGET
        if "aTrap" == r[save.ItemToDisplayStats].typeGen:
            this._dummynumber2 = 0
            for s in range(len(save.PlacedTraps)):
                if save.PlacedTraps[s][0] != -1:
                    this._dummynumber2 += 1
            u = save.dummyActor
            s = "Total_Traps_Placed;" + this._dummynumber2
            r = save.ItemDefinitionsGET
            g = r[save.ItemToDisplayStats].ID + TrappingStuffs("NumOfTrapsPlaceable", 0)
            r = save.ItemDefinitionsGET
            u.push("ZqXnone" + s + "]" + (g - r[str(save.EquipmentOrder[1][4])].ID))
            save.DummyNumber += 1
        else:
            r = save.ItemDefinitionsGET
            if "aDNAgun" == r[save.ItemToDisplayStats].typeGen:
                save.dummyActor.push("ZqXnoneEnables_Splicing_up_to_")
                save.DummyNumber += 1
                u = save.dummyActor
                r = save.ItemDefinitionsGET
                u.push("ZqXnoneWorld_" + r[save.ItemToDisplayStats].ID
                  + "_when_afk_fighting")
                save.DummyNumber += 1
            else:
                r = save.ItemDefinitionsGET
                if "aSkull" == r[save.ItemToDisplayStats].typeGen:
                    u = save.dummyActor
                    r = save.ItemDefinitionsGET
                    u.push("ZqXnoneMax_Charge;"
                      + r[save.ItemToDisplayStats].lvReqToCraft
                      + "%")
                    save.DummyNumber += 1
        r = save.ItemDefinitionsGET
        if "d" != str(r[save.ItemToDisplayStats].typeGen).charAt(0):
            r = save.ItemDefinitionsGET
            if "c" != str(r[save.ItemToDisplayStats].typeGen).charAt(0):
                r = save.ItemDefinitionsGET
                if "bOre" != r[save.ItemToDisplayStats].typeGen:
                    r = save.ItemDefinitionsGET
                    if "aStamp" != r[save.ItemToDisplayStats].typeGen:
                        r = save.ItemDefinitionsGET
                        u = "bCraft" == r[save.ItemToDisplayStats].typeGen
                    else:
                        u = true
                else:
                    u = true
            else:
                u = true
        else:
            u = true
        if u:
            r = save.ItemDefinitionsGET
            if "Filler" == r[save.ItemToDisplayStats].desc_line2:
                this._dummytext = ""
                for s in range(8):
                    r = save.ItemDefinitionsGET
                    if "Filler" != r[save.ItemToDisplayStats]["desc_line" + (s + 1)]:
                        u = this._dummytext
                        temp = save.ItemDefinitionsGET
                        this._dummytext = u + (temp[save.ItemToDisplayStats]["desc_line"
                          + (s + 1)] + "temp")
                save.DummyList3 = []
                this._DummyList2 = this._dummytext.split("temp")
                this._DummyList2.push("")
                this._dummyText2 = ""
                for s in range(round(len(this._DummyList2) - 1)):
                    if getFont(75).getTextWidth(str(this._dummyText2) + this._DummyList2[s]) / Engine.SCALE < 213:
                        this._dummyText2 = str(this._dummyText2)
                          + this._DummyList2[s] + "temp"
                    else:
                        save.DummyList3.push(this._dummyText2)
                        this._dummyText2 = this._DummyList2[s] + "temp"
                    if s == round(len(this._DummyList2) - 2):
                        save.DummyList3.push(this._dummyText2)
                e = 0
                while e < 8:
                    s = e
                    e += 1
                    if s < len(save.DummyList3):
                        this._DummyList2 = []
                        this._DummyList2.push("DESC")
                        this._DummyList2.push(save.DummyList3[s])
                        save.dummyActor.push(this._DummyList2)
                        save.DummyNumber += 1
            else:
                for index in range(8):
                    r = save.ItemDefinitionsGET
                    if "Filler" != r[save.ItemToDisplayStats]["desc_line" + (index + 1)]:
                        this._DummyList = []
                        this._DummyList2 = []
                        this._DummyList2.push("DESC")
                        u = this._DummyList2
                        temp = save.ItemDefinitionsGET
                        u.push(temp[save.ItemToDisplayStats]["desc_line" + (index + 1)])
                        save.dummyActor.push(this._DummyList2)
                        u = Engine.engine
                        save.DummyNumber += 1
            r = save.ItemDefinitionsGET
            if "GOLDEN_FOOD" == r[save.ItemToDisplayStats].Type:
                this._DummyList2 = []
                this._DummyList2.push("DESC")
                u = cache.DNSM.GfoodBonusMULTI
                r = save.ItemDefinitionsGET
                this._dummynumber3 = u * r[save.ItemToDisplayStats].Amount
                  * 0.05 * getLOG(1 + this._ScrollCircleINFO[59])
                  * (1 + getLOG(1 + this._ScrollCircleINFO[59]) / 2.14)
                if this._dummynumber3 < 1000:
                    u = this._DummyList2
                    r = save.ItemDefinitionsGET
                    u.push(StringTools.replace(str(r[save.ItemToDisplayStats].desc_line2), "[", str(NotateNumber(this._dummynumber3, "Small"))))
                else:
                    u = this._DummyList2
                    r = save.ItemDefinitionsGET
                    u.push(StringTools.replace(str(r[save.ItemToDisplayStats].desc_line2), "[", str(NotateNumber(this._dummynumber3, "Big"))))
                save.dummyActor[13] = this._DummyList2
        r = save.ItemDefinitionsGET
        o = save.ItemToDisplayStats
        if "aStamp" == r[o].typeGen:
            save.dummyActor = []
            save.dummyActor.push("Bring_this_stamp_to_Mr_Pigibank")
            save.dummyActor.push("to_add_it_to_the_Collection_of")
            save.dummyActor.push("upgradeable_Stamps!")
            u = save.dummyActor
            r = this._TotalFramesPerSpriteForAnimationABC
            temp = save.ItemDefinitionsGET
            o = save.ItemToDisplayStats
            s = "___*" + r[str(floor(temp[o].ID / 1000))] + "_Stamp_No._"
            r = save.ItemDefinitionsGET
            g = r[save.ItemToDisplayStats].ID
            r = save.ItemDefinitionsGET
            temp = str(round(g - 1000 * floor(r[save.ItemToDisplayStats].ID / 1000)
              + 1))
            g = CustomLists.StampDescriptions
            r = save.ItemDefinitionsGET
            u.push(s + (temp + "_of_")
              + len(g[floor(r[save.ItemToDisplayStats].ID / 1000)]))
            save.DummyNumber = 4
            r = save.ItemDefinitionsGET
            o = save.ItemToDisplayStats
            save.DummyNumber4 = r[o].ID
            if save.StampLevelMAX[floor(save.DummyNumber4 / 1000)][floor(save.DummyNumber4 - 1000 * floor(save.DummyNumber4 / 1000))] > 0:
                save.dummyActor.push("ZqXdThis_stamp_has_already")
                save.dummyActor.push("ZqXdbeen_turned_in")
                save.DummyNumber += 2
        r = save.ItemDefinitionsGET
        o = save.ItemToDisplayStats
        if "aRecipe" == r[o].typeGen:
            save.dummyActor = []
            save.dummyActor.push("Hold_down_on_this_recipe_to_add")
            save.dummyActor.push("the_following_item_to_your_anvil;")
            r = save.ItemDefinitionsGET
            this._DummyText = StringTools.replace(
                str(r[str(CustomLists.ItemToCraftNAME[floor(save.ItemMapToDisplayStats.Speed)][floor(save.ItemMapToDisplayStats.Reach)])].displayName), "|", "temp"
            ).toLowerCase()
            e = 0
            while e < len(this._DummyText):
                s = e
                e += 1
                if s == 0:
                    this._DummyText = this._DummyText.charAt(0).toUpperCase()
                      + this._DummyText.substring(1, len(this._DummyText) + 1)
                elif "temp" == this._DummyText.charAt(s - 1):
                    this._DummyText = this._DummyText.substring(0, s)
                      + this._DummyText.charAt(s).toUpperCase()
                      + this._DummyText.substring(s + 1, len(this._DummyText) + 1)
            if len(this._DummyText) > 26:
                this._DummyText = this._DummyText.substring(0, 27) + "..."
            save.dummyActor.push("___*" + this._DummyText)
            save.DummyNumber = 3
        else:
            r = save.ItemDefinitionsGET
            o = save.ItemToDisplayStats
            if "aInventoryBag" == r[o].typeGen:
                save.dummyActor = []
                save.dummyActor.push("Hold_down_to_permanently_add")
                u = save.dummyActor
                r = save.ItemDefinitionsGET
                u.push("{" + r[save.ItemToDisplayStats].lvReqToCraft
                  + "_Slots_to_your_Inventory.")
                save.dummyActor.push("Can_only_be_used_once.")
                save.DummyNumber = 3
                r = save.InvBagsUsed
                temp = save.ItemDefinitionsGET
                if str(temp[save.ItemToDisplayStats].ID) in save.InvBagsUsed:
                    save.dummyActor.push("ZqXdThis_Bag_has_already_been")
                    save.dummyActor.push("ZqXdused_on_this_character")
                    save.DummyNumber += 2
            else:
                r = save.ItemDefinitionsGET
                o = save.ItemToDisplayStats
                if "aStorageChest" == r[o].typeGen:
                    save.dummyActor = []
                    save.dummyActor.push("Hold_down_to_permanently_add")
                    u = save.dummyActor
                    r = save.ItemDefinitionsGET
                    u.push("{" + r[save.ItemToDisplayStats].lvReqToCraft
                      + "_Slots_to_your_Storage_Chest.")
                    save.dummyActor.push("Can_only_be_used_once.")
                    save.DummyNumber = 3
                    r = save.InvStorageUsed
                    temp = save.ItemDefinitionsGET
                    if str(temp[save.ItemToDisplayStats].ID) in save.InvStorageUsed:
                        save.dummyActor.push("ZqXdYou_have_already_used")
                        save.dummyActor.push("ZqXdthis_chest")
                        save.DummyNumber += 2
                else:
                    r = save.ItemDefinitionsGET
                    o = save.ItemToDisplayStats
                    if "dStone" == r[o].typeGen:
                        save.dummyActor = []
                        u = save.dummyActor
                        r = save.ItemDefinitionsGET
                        u.push(r[save.ItemToDisplayStats].desc_line1)
                        if "Tempest" in save.ItemToDisplayStats:
                            u = save.dummyActor
                            r = save.ItemDefinitionsGET
                            s = str(r[save.ItemToDisplayStats].desc_line2)
                            r = save.ItemDefinitionsGET
                            u.push(StringTools.replace(s, "*", str(NotateNumber(min(r[save.ItemToDisplayStats].Amount + Windwalker("StoneChancePCT", 1, 0), 100), "Small"))))
                        else:
                            u = save.dummyActor
                            r = save.ItemDefinitionsGET
                            s = str(r[save.ItemToDisplayStats].desc_line2)
                            r = save.ItemDefinitionsGET
                            u.push(StringTools.replace(s, "*", str(NotateNumber(min(r[save.ItemToDisplayStats].Amount + Windwalker("StoneChancePCT", 0, 0), 100), "Small"))))
                        r = save.ItemDefinitionsGET
                        this._DummyList3 = str(r[save.ItemToDisplayStats].Effect).split(".")
                        save.DummyNumber = 2
                        for s in range(len(this._DummyList3)):
                            this._DummyList2 = str(this._DummyList3[s]).split(",")
                            if "Mystery_Stat" == this._DummyList2[0]:
                                this._DummyText = "-"
                                  + this._DummyList2[1]
                                  + "@~temp{" + this._DummyList2[1]
                                  + "temp" + this._DummyList2[0]
                                save.dummyActor.push("___" + this._DummyText)
                                u = Engine.engine
                                save.DummyNumber += 1
                            elif "Misc_Bonus" == this._DummyList2[0]:
                                this._DummyText = "{"
                                  + this._DummyList2[1]
                                  + "%temp" + this._DummyList2[0]
                                save.dummyActor.push("___" + this._DummyText)
                                r = Engine.engine
                                save.DummyNumber += 1
                            else:
                                r = save.ItemDefinitionsGET
                                this._DummyText = if r[save.ItemToDisplayStats].ID == 2 and "Weapon_Power" == this._DummyList2[0] then "{"
                                  + this._DummyList2[1]
                                  + "_Tool_Skill_Power" else "{"
                                  + this._DummyList2[1]
                                  + "temp" + this._DummyList2[0]
                                save.dummyActor.push("___" + this._DummyText)
                                r = Engine.engine
                                save.DummyNumber += 1
                        r = save.ItemDefinitionsGET
                        o = save.ItemToDisplayStats
                        if r[o].Cooldown == 0:
                            r = save.ItemDefinitionsGET
                            u = str(r[save.ItemToDisplayStats].desc_line3)
                            r = save.ItemDefinitionsGET
                            this._DummyText = StringTools.replace(u, "#", str(r[save.ItemToDisplayStats].Trigger))
                            r = save.ItemDefinitionsGET
                            if r[save.ItemToDisplayStats].Trigger == 1:
                                this._DummyText = StringTools.replace(this._DummyText, "slots", "slot")
                            save.dummyActor.push(this._DummyText)
                            o = save.DummyNumber + 1
                        else:
                            r = save.ItemDefinitionsGET
                            u = str(r[save.ItemToDisplayStats].desc_line4)
                            r = save.ItemDefinitionsGET
                            this._DummyText = StringTools.replace(u, "#", str(r[save.ItemToDisplayStats].Trigger))
                            r = save.ItemDefinitionsGET
                            if r[save.ItemToDisplayStats].Trigger == 1:
                                this._DummyText = StringTools.replace(this._DummyText, "slots", "slot")
                            save.dummyActor.push(this._DummyText)
                            u = save.dummyActor
                            r = save.ItemDefinitionsGET
                            u.push(r[save.ItemToDisplayStats].desc_line5)
                            o = save.DummyNumber + 2
                        save.DummyNumber = o
                    else:
                        r = save.ItemDefinitionsGET
                        o = save.ItemToDisplayStats
                        if "aCarryBag" == r[o].typeGen:
                            save.dummyActor = []
                            save.dummyActor.push("Hold_down_on_this_bag_to_increase")
                            save.dummyActor.push("the_Carry_Capacity_of_the_following")
                            u = save.dummyActor
                            r = save.ItemDefinitionsGET
                            u.push("items_to_" + r[save.ItemToDisplayStats].lvReqToEquip
                              + ";")
                            save.DummyNumber = 3
                            i = CustomLists.CarryCapItemNames
                            r = save.ItemDefinitionsGET
                            i = len(i[floor(r[save.ItemToDisplayStats].Weapon_Power)])
                            for index2 in range(i):
                                u = CustomLists.CarryCapItemNames
                                r = save.ItemDefinitionsGET
                                this._DummyText = str(u[floor(r[save.ItemToDisplayStats].Weapon_Power)][index2])
                                save.dummyActor.push("___*" + this._DummyText)
                                u = Engine.engine
                                save.DummyNumber += 1
                            r = save.ItemDefinitionsGET
                            u = r[save.ItemToDisplayStats].lvReqToEquip
                            r = save.MaxCarryCap
                            temp = save.ItemDefinitionsGET
                            if u <= r[str(temp[save.ItemToDisplayStats].Class)]:
                                save.dummyActor.push("ZqXdThis_cap_bag_has_already")
                                save.dummyActor.push("ZqXdbeen_used_on_this_player")
                                save.DummyNumber += 2
                        else:
                            r = save.ItemDefinitionsGET
                            o = save.ItemToDisplayStats
                            if "aTalentBook" == r[o].typeGen:
                                save.dummyActor = []
                                if save.SkillLevelsMAX[floor(save.ItemMapToDisplayStats.Speed)] == -1:
                                    save.dummyActor.push("Hold_down_on_this_book_to_unlock")
                                    save.dummyActor.push("the_following_Talent_and_set_its")
                                    save.dummyActor.push(
                                        "max_level_to_"
                                        + save.ItemMapToDisplayStats.Reach + ";"
                                    )
                                else:
                                    save.dummyActor.push("Hold_down_on_this_book_to_increase")
                                    save.dummyActor.push("the_max_level_of_the_following")
                                    save.dummyActor.push(
                                        "Talent_to_"
                                        + save.ItemMapToDisplayStats.Reach + ";"
                                    )
                                save.DummyNumber = 3
                                save.dummyActor.push(
                                    "___*"
                                    + this._SkillIconNames[floor(save.ItemMapToDisplayStats.Speed)]
                                )
                                o = save.DummyNumber + 1
                                save.DummyNumber = o
                                if "TalentBook1" == save.ItemToDisplayStats:
                                    save.dummyActor.push("temp")
                                    save.dummyActor.push("Special_Talents_are_shared")
                                    save.dummyActor.push("by_all_of_your_characters!")
                                    o = save.DummyNumber + 3
                                else:
                                    o = save.DummyNumber + 1
                                save.DummyNumber = o
                            else:
                                ItemMapToDisplayStats_value = "YesOtherPlayersItem" not in save.ItemMapToDisplayStats
                                r = save.ItemDefinitionsGET
                                if "aTrophy" == r[save.ItemToDisplayStats].typeGen
                                    and "Replica" not in save.ItemToDisplayStats
                                    and Gallery("GalleryBonusSystemON", 0, 0) == 1:
                                    r = save.ItemMapToDisplayStats
                                    if ItemMapToDisplayStats_value:
                                        save.dummyActor = []
                                        save.DummyNumber = 3
                                        save.dummyActor.push("Trophy")
                                        save.dummyActor.push("ZqXd!_Trophies_now_give_their")
                                        save.dummyActor.push("ZqXdbonuses_in_The_Gallery")
                                else:
                                    r = save.ItemDefinitionsGET
                                    if "aNametag" == r[save.ItemToDisplayStats].typeGen
                                        and "Replica" not in save.ItemToDisplayStats
                                        and Gallery("GalleryBonusSystemON", 0, 0) == 1:
                                        r = save.ItemMapToDisplayStats
                                        if ItemMapToDisplayStats_value:
                                            save.dummyActor = []
                                            save.DummyNumber = 5
                                            save.dummyActor.push("Nametag")
                                            save.dummyActor.push("ZqXd!_Nametags_now_give_their")
                                            save.dummyActor.push("ZqXdbonuses_in_The_Gallery")
                                            save.dummyActor.push("ZqXg泊法Give_this_to_Codfrey")
                                            save.dummyActor.push("ZqXgto_add_it_to_your_Gallery")
                                    else:
                                        r = save.ItemDefinitionsGET
                                        if "REPLICA_TROPHY" == r[save.ItemToDisplayStats].Type:
                                            r = save.ItemMapToDisplayStats
                                            if ItemMapToDisplayStats_value:
                                                save.dummyActor = []
                                                save.DummyNumber = 3
                                                save.dummyActor.push("Replica_Trophy")
                                                save.dummyActor.push("ZqXnormHold_down_on_this_to_cycle_to")
                                                save.dummyActor.push("ZqXnormthe_next_Trophy_in_your_gallery!")
                                        else:
                                            r = save.ItemDefinitionsGET
                                            if "REPLICA_NAMETAG" == r[save.ItemToDisplayStats].Type:
                                                r = save.ItemMapToDisplayStats
                                                if ItemMapToDisplayStats_value:
                                                    save.dummyActor = []
                                                    save.DummyNumber = 3
                                                    save.dummyActor.push("Replica_Nametag")
                                                    save.dummyActor.push("ZqXnormHold_down_on_this_to_cycle_to")
                                                    save.dummyActor.push("ZqXnormthe_next_Nametag_in_your_gallery!")
                                            else:
                                                r = save.ItemDefinitionsGET
                                                if "PET_TOKEN" == r[save.ItemToDisplayStats].Type:
                                                    r = save.ItemMapToDisplayStats
                                                    if ItemMapToDisplayStats_value:
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push(
                                                            "ZqXzYOU_HAVE_"
                                                            + Stuff2("PetBonusTokensLeft", 0, 0)
                                                              + "_LEFT_TO_USE"
                                                        )
                                                else:
                                                    r = save.ItemDefinitionsGET
                                                    if "PREMIUM_HELMET" == r[save.ItemToDisplayStats].Type:
                                                        r = save.ItemDefinitionsGET
                                                        u = "aHelmetMTX" == r[save.ItemToDisplayStats].typeGen
                                                    else:
                                                        u = false
                                                    if u
                                                        and Gallery("PremHatBonusesSystemON", 0, 0) == 1:
                                                        save.dummyActor = []
                                                        save.DummyNumber = 6
                                                        r = save.ItemDefinitionsGET
                                                        if r[save.ItemToDisplayStats].lvReqToCraft == 69420:
                                                            save.dummyActor.push("Premium_Helmet")
                                                            save.dummyActor.push("ZqXnormFor_one_reason_or_another,_this_hat")
                                                            save.dummyActor.push("ZqXnormcannot_be_added_to_the_Hat_Rack.")
                                                        else:
                                                            save.dummyActor.push("Premium_Helmet")
                                                            save.dummyActor.push("ZqXnormPremium_hats_are_now_cosmetic!")
                                                            save.dummyActor.push("ZqXnormTheir_bonuses_are_given_permanently")
                                                            save.dummyActor.push("ZqXnormthrough_the_Hat_Rack_in_World_3!")
                                                            save.dummyActor.push("ZqXnorm_")
                                                            save.dummyActor.push("ZqXnormEquip_whatever_hat_you_like_most!")
                                                    elif "Quest114" == save.ItemToDisplayStats:
                                                        if save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] < 0:
                                                            save.dummyActor.push("ZqXnormSince_you're_in_the_Top_95%")
                                                        else:
                                                            save.dummyActor.push(
                                                                "ZqXnormSince_you're_in_the_Top_"
                                                                + "50% 25% 10% 5% 1% 0.5% 0.1% 60% 70% 80% 90% 95%".split(" ")[floor(save.PixelHelperActor[4].ActorEvents_229._GenInfo[86])]
                                                                  + "_Tome,"
                                                            )
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push(
                                                            "ZqXnormyou_have_a_1_in_"
                                                            + round(1 / Thingies("TomeWish_chance", 0, 0))
                                                              + "_chance_to_win!"
                                                        )
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push("ZqXnormTo_make_things_fair,_your_")
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push(
                                                            "ZqXnorm"
                                                            + round(1 / Thingies("TomeWish_chance", 0, 0))
                                                              + "th_wish_is_guaranteed_to_work!"
                                                        )
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push("ZqXnorm_")
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push("ZqXnormThis_candle_will_continue_working")
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push("ZqXnormafter_the_Giftmas_Event_ends!")
                                                        save.DummyNumber += 1
                                                    elif "Quest105" == save.ItemToDisplayStats:
                                                        this._dummytext = save.OptionsListAccount[473]
                                                          + "_Deliveries_Completed"
                                                        save.DummyNumber += 1
                                                        save.dummyActor.push("ZqXg"
                                                          + this._dummytext)
        r = CustomMaps.ItemEquipDesc
        if save.ItemToDisplayStats in CustomMaps.ItemEquipDesc
            and not ("Timecandy1" == save.ItemToDisplayStats and save.Lv0[0] > 1):
            r = CustomMaps.ItemEquipDesc
            this._dummytext = str(r[save.ItemToDisplayStats])
            this._DummyList = []
            this._DummyList2 = this._dummytext.split("temp")
            this._DummyList2.push("")
            this._dummyText2 = ""
            for index3 in range(round(len(this._DummyList2) - 1)):
                if getFont(108).getTextWidth(str(this._dummyText2) + this._DummyList2[index3]) / Engine.SCALE < 218:
                    this._dummyText2 = str(this._dummyText2)
                      + this._DummyList2[index3]
                      + "temp"
                else:
                    this._DummyList.push(this._dummyText2)
                    this._dummyText2 = this._DummyList2[index3] + "temp"
                if index3 == round(len(this._DummyList2) - 2):
                    this._DummyList.push(this._dummyText2)
            e = 0
            i = this._DummyList
            while e < len(i):
                r = i[e]
                e += 1
                save.DummyNumber += 1
                save.dummyActor.push("ZqXc" + r)
        this._DummyNumber = 0
        e = CustomMaps.EquipmentSets
        e = keys(e)
        i = len(e)
        u = 0
        while u < i:
            r = e[u++]
            if save.ItemToDisplayStats in CustomMaps.EquipmentSets[str(r)][0]
                or save.ItemToDisplayStats in CustomMaps.EquipmentSets[str(r)][1]
                or save.ItemToDisplayStats in CustomMaps.EquipmentSets[str(r)][2]:
                this._DummyNumber = 1
                this._dummyText2 = str(r)
        if this._DummyNumber == 1:
            this._DummyNumber = GetSetBonus(this._dummyText2, "Bonus", 0, -1)
            if GetSetBonus(this._dummyText2, "Bonus", 0, 0) >= 0.5:
                this._dummytext = this._dummyText2 + "temp(COMPLETE)"
                save.DummyNumber += 1
                save.dummyActor.push("ZqXg" + this._dummytext)
                this._DummyText = StringTools.replace(
                    str(CustomMaps.EquipmentSets[this._dummyText2][3][4]), "{",
                    str(CustomMaps.EquipmentSets[this._dummyText2][3][2])
                )
                this._DummyText = StringTools.replace(
                    this._DummyText, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + CustomMaps.EquipmentSets[this._dummyText2][3][2]
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                for index4 in range(len(this._DummyText.split("|"))):
                    this._dummytext = str(this._DummyText.split("|")[index4])
                    if index4 == 0:
                        this._dummytext = str(this._dummytext)
                    u = Engine.engine
                    save.DummyNumber += 1
                    save.dummyActor.push("ZqXz" + this._dummytext)
            else:
                this._dummytext = this._dummyText2
                  + "temp(" + GetSetBonus(this._dummyText2, "PartsOn", 0, 0)
                  + "]" + GetSetBonus(this._dummyText2, "PartsReq", 0, 0)
                  + ")"
                save.DummyNumber += 1
                save.dummyActor.push("ZqXg" + this._dummytext)
                for s in range(len(CustomMaps.EquipmentSets[this._dummyText2][0])):
                    r = save.ItemDefinitionsGET
                    temp = CustomMaps.EquipmentSets
                    this._dummytext = "*" + StringTools.replace(str(r[str(temp[this._dummyText2][0][s])].displayName), "|", "temp")
                    u = Engine.engine
                    save.DummyNumber += 1
                    if CustomMaps.EquipmentSets[this._dummyText2][0][s] in save.EquipmentOrder[0]:
                        save.dummyActor.push("ZqXnorm" + this._dummytext)
                    else:
                        save.dummyActor.push("ZqXnurm" + this._dummytext)
                if CustomMaps.EquipmentSets[this._dummyText2][3][1] > 0:
                    this._dummytext = "*Weapon"
                    save.DummyNumber += 1
                    for index5 in range(len(CustomMaps.EquipmentSets[this._dummyText2][2])):
                        if CustomMaps.EquipmentSets[this._dummyText2][2][index5] in save.EquipmentOrder[0]:
                            save.dummyActor.push("ZqXnorm" + this._dummytext)
                            break
                        if index5 == round(len(CustomMaps.EquipmentSets[this._dummyText2][2]) - 1):
                            save.dummyActor.push("ZqXnurm" + this._dummytext)
                if EquipmentSets_entry > 0:
                    if EquipmentSets_entry == 1:
                        this._dummytext = "*" + EquipmentSets_entry + "_Tool"
                    else:
                        this._dummytext = "*" + EquipmentSets_entry + "_Tools"
                    save.DummyNumber += 1
                    this._DummyNumber = 0
                    for index6 in range(len(CustomMaps.EquipmentSets[this._dummyText2][1])):
                        if CustomMaps.EquipmentSets[this._dummyText2][1][index6] in save.EquipmentOrder[1]:
                            this._DummyNumber = round(this._DummyNumber + 1)
                    if this._DummyNumber >= EquipmentSets_entry:
                        save.dummyActor.push("ZqXnorm" + this._dummytext)
                    else:
                        save.dummyActor.push("ZqXnurm" + this._dummytext)
                this._DummyText = StringTools.replace(
                    str(CustomMaps.EquipmentSets[this._dummyText2][3][3]), "{",
                    str(CustomMaps.EquipmentSets[this._dummyText2][3][2])
                )
                this._DummyText = StringTools.replace(
                    this._DummyText, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + CustomMaps.EquipmentSets[this._dummyText2][3][2]
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                for s in range(len(this._DummyText.split("|"))):
                    this._dummytext = str(this._DummyText.split("|")[s])
                    if s == 0:
                        this._dummytext = "SET_BONUS:" + this._dummytext
                    save.DummyNumber += 1
                    save.dummyActor.push("ZqXz" + this._dummytext)
        if save.ItemMapToDisplayStats.Premiumified == 1:
            save.dummyActor = []
            save.DummyNumber = 4
            save.dummyActor.push("ZqXcThis_hat_is_now_Premium!")
            save.dummyActor.push("ZqXnormNo,_it_cannot_be_deposited_at_the")
            save.dummyActor.push("ZqXnormHat_Rack,_since_it's_not_a_natural")
            save.dummyActor.push("ZqXnormPremium_Hat!")
        this._dummynumber3 = max(5, min(getMouseX() - 207, 696))
        if save.MenuType == 1 and save.MenuType2 == 0 and this._UIinventoryOn[150] == 1:
            this._dummynumber3 = max(420, this._dummynumber3)
        elif save.MenuType2 == 1
            and this._UISmithingOn[0] == 1
            and save.MenuType2TabSelected == 4:
            this._dummynumber3 = max(605, this._dummynumber3)
        elif save.MenuType2 == 14:
            this._dummynumber3 = max(600, this._dummynumber3)
        elif save.MenuType2 == 3 and this._UIinventoryOn[171] == 1:
            this._dummynumber3 = max(612, this._dummynumber3)
        elif save.MenuType2 == 4 and this._UIinventoryOn[187] == 1:
            if "Inventory" == save.ItemMapToDisplayStats.SuperFunItemDisplayType:
                this._dummynumber3 = max(612, this._dummynumber3)
            else:
                this._dummynumber3 = min(132, this._dummynumber3)
        elif save.MenuType == 0.2 and save.MenuType2TabSelected == 3:
            this._dummynumber3 = max(612, this._dummynumber3)
        elif save.MenuType == 1 and save.MenuType2 == 17:
            this._dummynumber3 = max(570, this._dummynumber3)
        elif save.MenuType2 == 20:
            this._dummynumber3 = max(618, this._dummynumber3)
        if "ObolUpgradeReroll" == save.ItemMapToDisplayStats.SuperFunItemDisplayType:
            createRecycledActor(
                getActorType(38), 9, 122, 0
            )
        elif "QuestRewardInfo" == save.ItemMapToDisplayStats.SuperFunItemDisplayType:
            createRecycledActor(
                getActorType(38), 153, 122, 0
            )
        elif "TaskUnlock" == save.ItemMapToDisplayStats.SuperFunItemDisplayType:
            createRecycledActor(
                getActorType(38), 496, 96, 0
            )
        elif "DungeonEquip" in str(save.ItemMapToDisplayStats.SuperFunItemDisplayType):
            if null != save.PixelHelperActor[9].ActorEvents_498._GenINFO[32]:
                if "DungeonEquipNEW" == save.ItemMapToDisplayStats.SuperFunItemDisplayType:
                    this._dummynumber3 = max(
                        40,
                        min(
                            getSceneWidth() - 510, -80
                            + save.PixelHelperActor[9].ActorEvents_498._GenINFO[32].getX()
                        )
                    )
                    if save.PixelHelperActor[9].ActorEvents_498._UIinventoryOn10[36] == 1:
                        setYForImage(
                            save.PixelHelperActor[9].ActorEvents_498._UIinventory10[36],
                            round(387 - (108 + 18 * save.DummyNumber) - 9 - 82)
                        )
                        save.PixelHelperActor[9].ActorEvents_498._UIinventory10[36].set_alpha(1)
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[73] = 1
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[38] = 387
                      - (108 + 18 * save.DummyNumber)
                    createRecycledActor(
                        getActorType(38), this._dummynumber3
                        - getScreenX(), 387
                        - (108 + 18 * save.DummyNumber), 0
                    )
                else:
                    this._dummynumber3 = max(
                        281,
                        min(
                            getSceneWidth() - 270, 164
                            + save.PixelHelperActor[9].ActorEvents_498._GenINFO[32].getX()
                        )
                    )
                    createRecycledActor(
                        getActorType(38), this._dummynumber3
                        - getScreenX(),
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[38], 0
                    )
        elif save.MenuType2 == 4 and this._UIinventoryOn[187] == 1:
            createRecycledActor(
                getActorType(38), this._dummynumber3,
                max(
                    5,
                    min(
                        getMouseY() - 48, 439
                        - (108 + 18 * save.DummyNumber)
                    )
                ), 0
            )
        elif save.MenuType2 == 6:
            createRecycledActor(
                getActorType(38), this._dummynumber3,
                max(
                    5,
                    min(
                        getMouseY() - 48, 430
                        - (108 + 18 * save.DummyNumber)
                    )
                ), 0
            )
        else:
            createRecycledActor(
                getActorType(38), this._dummynumber3,
                max(
                    5,
                    min(
                        getMouseY() - 48, 469
                        - (108 + 18 * save.DummyNumber)
                    )
                ), 0
            )
    if this._PixelQueueSEND == 1 and len(save.ItemGetPixelQueue) != 0:
        e = 0
        while e < len(save.ItemGetPixelQueue):
            s = e
            e += 1
            if s > 0
                and save.ItemGetPixelQueue[s].ActorEvents_34._DisplayText == save.ItemGetPixelQueue[0].ActorEvents_34._DisplayText:
                save.ItemGetPixelQueue[0].ActorEvents_34._NumberDisplayed += save.ItemGetPixelQueue[s].ActorEvents_34._NumberDisplayed
                save.ItemGetPixelQueue[s].ActorEvents_34._Deployment = -1
        save.ItemGetPixelQueue[0].ActorEvents_34._Deployment = 1
        save.ItemGetPixelQueue.splice(
            0, 1
        )
        this._PixelQueueSEND = 0
        runLater(1000, this.actor):
            this._PixelQueueSEND = 1
```

**Uses:** `Gallery`, `GetSetBonus`, `NotateNumber`, `Stuff2`, `Thingies`, `TrappingStuffs`, `Windwalker`, `charAt`, `getLOG`, `getTextWidth`, `getX`, `push`, `set_alpha`, `splice`, `split`, `substring`, `toLowerCase`, `toUpperCase`  
**Reads:** `CustomLists`, `CustomMaps`, `DNSM`, `DummyList3`, `DummyNumber`, `DummyNumber4`, `DummyPixelType`, `EquipmentOrder`, `InvBagsUsed`, `InvStorageUsed`, `InventorySelected`, `ItemDefinitionsGET`, `ItemGetPixelQueue`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `Lv0`, `MaxCarryCap`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `ObolInventorySlotsOwned`, `OptionsListAccount`, `PixelHelperActor`, `PlacedTraps`, `ShowItemDescriptionBox`, `SkillLevelsMAX`, `StampLevelMAX`, `dummyActor`  

### _event_LevelUps

**Inputs:** `e`

**Tables:** `TalentOrder[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled:
    for i in range(21):
        if save.Exp0[i] >= save.ExpReq0[i]:
            if i == 0:
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[49] = 1
            if save.Lv0[0] == 2:
                UnlockHint(0, 1)
            if save.Lv0[0] > 5
                and save.Lv0[0] < 12
                and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == 0:
                save.OptionsListAccount[2] = 1
            LevelUp(i)
            this._DummyNumber = i
            save.Exp0[floor(this._DummyNumber)] -= save.ExpReq0[floor(this._DummyNumber)]
            save.Lv0[floor(this._DummyNumber)] += 1
            IncreaseExpREQ(this._DummyNumber)
            if not (i != 2 and i != 6 and i != 7):
                save.Exp0[floor(this._DummyNumber)] += save.ExpReq0[floor(this._DummyNumber)]
                    * (
                        min(
                            Talent(1, 282 = YEA I ALREADY KNOW)
                            * (TotalStats("AGI") / 250),
                            Talent(2, 282 = YEA I ALREADY KNOW)
                        ) / 100
                    )
            r = str(ArbitraryCode("LevelReqPortals"))
            save.DummyText2 = r
            save.PopupType = 0
            save.DummyNumber = i
            if i == 0:
                s = Engine.engine
                save.DummyText2 = "ClassIcons" + save.CharacterClass + ".png"
            else:
                save.DummyText2 = "ClassIcons" + round(41 + i) + ".png"
            if this._ScrollCircleINFO[78] == 1:
                s = getActorType(40)
                r = save.OtherPlayers
                r = r[UserInfo_entry].getX() + 4
                temp = save.OtherPlayers
                createRecycledActor(
                    s, r,
                    temp[UserInfo_entry].getY() - 66, 0
                )
                save.PopupType = 1
                save.DummyNumber = i
                s = getActorType(40)
                r = save.OtherPlayers
                r = r[UserInfo_entry].getX() + 10
                temp = save.OtherPlayers
                createRecycledActor(
                    s, r,
                    temp[UserInfo_entry].getY() - 27, 2
                )
                this._ScrollCircleINFO[78] = 0
                runLater(2000, this.actor):
                    this._ScrollCircleINFO[78] = 1
            this._SpentPoints = []
            this._DummyList = ReturnClasses(this._UserInputto)
            for r in range(6):
                this._DummyRepeatIndex = r
                if r < 5:
                    if len(this._DummyList) > r:
                        this._dummynumber = 0
                        for index in range(15):
                            this._dummynumber += save.SkillLevels[floor(CustomLists.TalentOrder[floor(index
                              + 15 * (this._DummyList[floor(this._DummyRepeatIndex)] - 1))])]
                        this._SpentPoints.push(this._dummynumber)
                    else:
                        this._SpentPoints.push(0)
                else:
                    this._dummynumber = 0
                    for index2 in range(65): # walks save.SkillLevels[615..679]
                        this._dummynumber += save.SkillLevels[index2 + 615]
                    this._SpentPoints.push(this._dummynumber)
            this._AvailablePoints = TotalTalentPoints(this._SpentPoints)
            if save.MenuType == 2 and this._SkillIconSelected > -1:
                clearFiltersForImage(this._UIinventory[97])
            this._DummyNumber4 = randomFloat()
            if this._DummyNumber4 < cache.DNSM.AlchBubbles.LevelUpACTIVE / 100:
                this._DummyNumber4 = randomFloat()
                if save.Lv0[0] > 30 and this._DummyNumber4 < 0.0003:
                    this._DummyText = "EquipmentHats21"
                elif save.Lv0[i] < 20
                    and this._DummyNumber4 < 0.35
                    or this._DummyNumber4 < 0.32:
                    this._DummyText = "PremiumGem"
                elif this._DummyNumber4 < 0.36:
                    this._DummyText = "ExpBalloon1"
                elif this._DummyNumber4 < 0.4037:
                    if save.OptionsList[32] < 100:
                        this._DummyText = if this._DummyNumber4 < 0.39 then "Timecandy1" else if this._DummyNumber4 < 0.4 then "Timecandy2" else if this._DummyNumber4 < 0.403 then "Timecandy3" else if this._DummyNumber4 < 0.4035 then "Timecandy4" else "Timecandy5"
                    else:
                        this._DummyText = "PremiumGem"
                elif this._DummyNumber4 < 0.411 and i == 4:
                    this._DummyText = "Line6"
                elif this._DummyNumber4 < 0.6:
                    this._DummyText = "EquipmentStatues" + randomInt(1, 8)
                elif this._DummyNumber4 < 0.605 and save.StampLevel[0][22] == 0:
                    this._DummyText = "StampA23"
                elif this._DummyNumber4 < 0.615 and save.OptionsList[32] < 100:
                    this._DummyText = "StoneZ1"
                elif this._DummyNumber4 < 0.75:
                    this._DummyText = "FoodPotYe" + min(ceil(save.Lv0[0] / 33), 3)
                elif this._DummyNumber4 < 0.753 and save.StampLevel[2][8] == 0:
                    this._DummyText = "StampC9"
                else:
                    this._DummyText = "Quest25"
                this._DummyNumber4 = 1
                i = this._DummyText
                s = round(this._DummyNumber4)
                r = save.OtherPlayers
                r = r[UserInfo_entry].ActorEvents_20._PlayerNode
                temp = save.OtherPlayers
                temp = temp[UserInfo_entry].getXCenter() - 16
                DropSomething(
                    i, s, 0, 0, 0, r, 0, temp,
                    save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode
                )
                save.OptionsList[32] += 1
                if save.QuestComplete.Goldric4 == 0:
                    i = save.OtherPlayers
                    i = i[UserInfo_entry].ActorEvents_20._PlayerNode
                    s = save.OtherPlayers
                    s = s[UserInfo_entry].getXCenter() - 36
                    r = save.OtherPlayers
                    DropSomething("Quest26", 1, 0, 0, 0, i, 0, s, r[UserInfo_entry].ActorEvents_20._PlayerNode)
```

**Uses:** `ArbitraryCode`, `DropSomething`, `IncreaseExpREQ`, `LevelUp`, `ReturnClasses`, `Talent`, `TotalStats`, `TotalTalentPoints`, `UnlockHint`, `getX`, `getXCenter`, `getY`, `indexOf`, `push`  
**Reads:** `CharacterClass`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyText2`, `Exp0`, `ExpReq0`, `GetPlayersUsernames`, `Lv0`, `MenuType`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PopupType`, `QuestComplete`, `SkillLevels`, `StampLevel`, `UserInfo`  

### _event_OBOLS

**Inputs:** `e`

**Tables:** `ObolRarities[*]`, `ObolXYcoords[*][*][0]`, `ObolXYcoords[*][*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0.2 and this._UIinventoryOn[220] == 0:
        PlaySound("aObol")
        for t in range(5):
            if t + 1 == 1:
                setFilterForImage(
                    this.actor.getValue("ActorEvents_29", "_UIbutton" + (t + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton"
                  + (t + 1)))
        if save.GemItemsPurchased[57] < 12:
            attachImageToActor(this._UIinventory[365], this.actor, 626, 428, 1)
            this._UIinventoryOn[365] = 1
        this._UIinventory[220] = addImgInst("UIObolBase"
          + round(save.MenuType2TabSelected + 1)
          + ".png")
        attachImageToActor(this._UIinventory[220], this.actor, 252, 71, 1)
        this._UIinventoryOn[220] = 1
        for t in range(4):
            this._DummyNumber = if t == 0 then 258 else if t == 1 then 328 else if t == 2 then 431 else 541
            attachImageToActor(this._UIinventory[221
              + t], this.actor, floor(this._DummyNumber), 80, 1)
            this._UIinventoryOn[221 + t] = 1
            if save.MenuType2TabSelected == t:
                clearFiltersForImage(this._UIinventory[221 + t])
            else:
                setFilterForImage(
                    this._UIinventory[221 + t],
                    createBrightnessFilter(-30)
                )
        if save.MenuType2TabSelected < 3:
            for index in range(len(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)])):
                attachImageToActor(
                    this._UIinventory[floor(225
                      + index + (21 * save.MenuType2TabSelected
                      + 5 * floor(save.MenuType2TabSelected / 2)))], this.actor,
                    floor(
                        -4
                        + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][0]
                    ),
                    floor(
                        -4
                        + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][1]
                    ), 1
                )
                this._UIinventoryOn[floor(225
                  + index + (21 * save.MenuType2TabSelected
                  + 5 * floor(save.MenuType2TabSelected / 2)))] = 1
                if save.MenuType2TabSelected < 2:
                    this._DummyRepeatIndex2 = index
                    if "ObolLocked" == str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][index]).substring(0, 10)
                        and this._UIinventoryOn[floor(287 + 21 * save.MenuType2TabSelected + index)] == 0:
                        for index2 in range(len(this._UIinventory[floor(287 + 21 * save.MenuType2TabSelected + this._DummyRepeatIndex2)])):
                            attachImageToActor(
                                this._UIinventory[floor(287
                                  + 21 * save.MenuType2TabSelected
                                  + this._DummyRepeatIndex2)][index2], this.actor,
                                floor(
                                    9 * index2 - 4
                                    + (32 - round(4.5 * (len(this._UIinventory[floor(287 + 21 * save.MenuType2TabSelected + this._DummyRepeatIndex2)])
                                      - 1)))
                                    + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][floor(this._DummyRepeatIndex2)][0]
                                ),
                                floor(
                                    34
                                    + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][floor(this._DummyRepeatIndex2)][1]
                                ), 1
                            )
                        this._UIinventoryOn[floor(287
                          + 21 * save.MenuType2TabSelected
                          + index)] = 1
    elif save.MenuType == 0.2 and this._UIinventoryOn[220] == 1:
        if save.MenuType2TabSelected < 3:
            if this._ScrollCircleINFO[32] != save.MenuType2TabSelected:
                this._ScrollCircleINFO[32] = save.MenuType2TabSelected
            i = len(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)])
            for t in range(i):
                ObolEquippedOrder_entry = save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][t]
                if ObolEquippedOrder_entry != this._InventoryOrderImgInst[floor(21 * save.MenuType2TabSelected + 3 * floor(save.MenuType2TabSelected / 2) + 41 + t)]:
                    this._ScrollCircleINFO[46] = 1
                    if this._UIinventoryOn[floor(225 + 21 * save.MenuType2TabSelected + (t + 5 * floor(save.MenuType2TabSelected / 2)))] == 1:
                        removeImage(this._UIinventory[floor(225
                          + 21 * save.MenuType2TabSelected
                          + (t + 5 * floor(save.MenuType2TabSelected / 2)))])
                    this._UIinventory[floor(225
                      + 21 * save.MenuType2TabSelected
                      + (t + 5 * floor(save.MenuType2TabSelected
                      / 2)))] = addImgInst(ObolEquippedOrder_entry
                      + ".png")
                    attachImageToActor(
                        this._UIinventory[floor(225
                          + 21 * save.MenuType2TabSelected
                          + (t + 5 * floor(save.MenuType2TabSelected
                          / 2)))], this.actor,
                        floor(
                            -4
                            + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][t][0]
                        ),
                        floor(
                            -4
                            + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][t][1]
                        ), 1
                    )
                    this._UIinventoryOn[floor(225
                      + 21 * save.MenuType2TabSelected
                      + (t + 5 * floor(save.MenuType2TabSelected / 2)))] = 1
                    this._InventoryOrderImgInst[floor(41
                      + 21 * save.MenuType2TabSelected
                      + (t + 3 * floor(save.MenuType2TabSelected
                      / 2)))] = ObolEquippedOrder_entry
            if save.MenuType2TabSelected == 2
                and (this._UIinventoryOn[275] == 0 or this._InventoryOrderImgInst[89] != save.CurrenciesOwned.ObolFragments or this._ScrollCircleINFO[36][0] != this._ScrollCircleINFO[36][1] or this._ScrollCircleINFO[36][4] != this._ScrollCircleINFO[36][5]):
                clearFiltersForImage(this._UIinventory[276])
                clearFiltersForImage(this._UIinventory[277])
                if save.Money >= this._ScrollCircleINFO[36][0]
                    and save.CurrenciesOwned.ObolFragments >= this._ScrollCircleINFO[36][2]
                    and "Blank" != save.ObolEquippedOrder[2][0]:
                    this._ScrollCircleINFO[41] = 1
                else:
                    this._ScrollCircleINFO[41] = 0
                    setFilterForImage(
                        this._UIinventory[276],
                        createSaturationFilter(0)
                    )
                if save.ObolEquippedOrder[2][1] == save.ObolEquippedOrder[2][2]
                    and save.Money >= this._ScrollCircleINFO[36][4]
                    and save.CurrenciesOwned.ObolFragments >= this._ScrollCircleINFO[36][6]
                    and "Blank" != save.ObolEquippedOrder[2][1]
                    and "Blank" != save.ObolEquippedOrder[2][2]:
                    this._DummyText = str(save.ObolEquippedOrder[2][1])
                    if StringTools.replace(this._DummyText, str(CustomLists.ObolRarities[floor(save.ItemDefinitionsGET[this._DummyText].ID)]), str(CustomLists.ObolRarities[floor(save.ItemDefinitionsGET[this._DummyText].ID + 1)])) != this._DummyText:
                        e = StringTools.replace(
                            this._DummyText,
                            str(CustomLists.ObolRarities[floor(save.ItemDefinitionsGET[this._DummyText].ID)]),
                            str(CustomLists.ObolRarities[floor(save.ItemDefinitionsGET[this._DummyText].ID
                              + 1)])
                        ) in save.ItemDefinitionsGET
                    else:
                        e = false
                    if e:
                        this._ScrollCircleINFO[42] = 1
                    else:
                        this._ScrollCircleINFO[42] = 0
                        setFilterForImage(
                            this._UIinventory[277],
                            createSaturationFilter(0)
                        )
                else:
                    this._ScrollCircleINFO[42] = 0
                    setFilterForImage(
                        this._UIinventory[277],
                        createSaturationFilter(0)
                    )
                for t in range(8):
                    if this._UIinventoryOn[279 + t] == 1:
                        if t > 3:
                            i = 0
                            s = this._UIinventory[279 + t]
                            while i < len(s):
                                r = s[i]
                                i += 1
                                if this._ScrollCircleINFO[t - 4 + 37][this._UIinventory[279 + t].indexOf(r)] == 1:
                                    removeImage(r)
                                    this._ScrollCircleINFO[t
                                      - 4 + 37][this._UIinventory[279
                                      + t].indexOf(r)] = 0
                        else:
                            r = 0
                            s = this._UIinventory[279 + t]
                            while r < len(s):
                                i = s[r]
                                r += 1
                                removeImage(i)
                        this._UIinventoryOn[279 + t] = 0
                for t in range(2):
                    this._DummyRepeatIndex = t
                    this._DummyList = []
                    for index3 in range(5):
                        if this._ScrollCircleINFO[36][floor(this._DummyRepeatIndex + 3 * this._DummyRepeatIndex)] >= pow(100, index3)
                            or index3 == 0:
                            this._DummyList.push(addImgInst("Coins"
                              + (index3 + 1) + ".png"))
                    this._UIinventory[279 + 2 * t] = this._DummyList
                    for i in range(len(this._UIinventory[floor(279 + 2 * this._DummyRepeatIndex)])):
                        attachImageToActor(this._UIinventory[floor(279
                          + 2 * this._DummyRepeatIndex)][i], this.actor, floor(337
                          + 15 * (len(this._UIinventory[floor(279 + 2 * this._DummyRepeatIndex)])
                          - 1) - 30 * i + 167 * this._DummyRepeatIndex), 296, 1)
                        this._UIinventoryOn[floor(279 + 2 * this._DummyRepeatIndex)] = 1
                    attachImageToActor(this._UIinventory[280
                      + 2 * t][0], this.actor, floor(334
                      + 167 * this._DummyRepeatIndex), 324, 1)
                    this._UIinventoryOn[280 + 2 * t] = 1
                    for i in range(len(this._UIinventory[floor(279 + 2 * this._DummyRepeatIndex)])):
                        this._DummyRepeatIndex2 = i
                        this._dummynumber3 = this._ScrollCircleINFO[36][floor(this._DummyRepeatIndex
                          + 3 * this._DummyRepeatIndex)]
                        if len(str(this._dummynumber3)) - (2 + 2 * i) >= 0
                            and "0" != str(this._dummynumber3).charAt(len(str(this._dummynumber3)) - (2 + 2 * i)):
                            this._dummytext = str(this._dummynumber3).charAt(len(str(this._dummynumber3))
                              - (2 + 2 * i)) + str(this._dummynumber3).charAt(len(str(this._dummynumber3))
                              - (1 + 2 * i))
                        else:
                            this._dummytext = str(this._dummynumber3).charAt(len(str(this._dummynumber3))
                              - (1 + 2 * i))
                        for index4 in range(len(this._dummytext)):
                            this._UIinventory[floor(283
                              + 2 * this._DummyRepeatIndex)][floor(index4
                              + 2 * this._DummyRepeatIndex2)] = addImgInst(this._dummytext.charAt(len(this._dummytext)
                              - 1 - index4) + "_w.png")
                            this._ScrollCircleINFO[floor(37
                              + 2 * this._DummyRepeatIndex)][floor(index4
                              + 2 * this._DummyRepeatIndex2)] = 1
                            attachImageToActor(
                                this._UIinventory[floor(283
                                  + 2 * this._DummyRepeatIndex)][floor(index4
                                  + 2 * this._DummyRepeatIndex2)], this.actor,
                                floor(this._UIinventory[floor(279
                                  + 2 * this._DummyRepeatIndex)][floor(this._DummyRepeatIndex2)].get_x()
                                  / Engine.SCALE - 8 * index4
                                  + 18), 308, 1
                            )
                            this._UIinventoryOn[floor(283
                              + 2 * this._DummyRepeatIndex)] = 1
                    this._DummyList = []
                    this._dummytext = str(this._ScrollCircleINFO[36][floor(this._DummyRepeatIndex
                      + 2 + 3 * this._DummyRepeatIndex)])
                    for i in range(len(this._dummytext)):
                        this._DummyList.push(addImgInst(this._dummytext.charAt(i)
                          + "_w.png"))
                        this._ScrollCircleINFO[floor(38
                          + 2 * this._DummyRepeatIndex)][i] = 1
                    this._UIinventory[floor(284
                      + 2 * this._DummyRepeatIndex)] = this._DummyList
                    setXForImage(this._UIinventory[floor(280
                      + 2 * this._DummyRepeatIndex)][0], 334
                      + 167 * this._DummyRepeatIndex
                      - 4 * (len(this._UIinventory[floor(284 + 2 * this._DummyRepeatIndex)])
                      - 1))
                    for i in range(len(this._UIinventory[floor(284 + 2 * this._DummyRepeatIndex)])):
                        attachImageToActor(
                            this._UIinventory[floor(284
                              + 2 * this._DummyRepeatIndex)][i], this.actor,
                            floor(this._UIinventory[floor(280
                              + 2 * this._DummyRepeatIndex)][0].get_x()
                              / Engine.SCALE + 23 + 8
                              * i), 338, 1
                        )
                        this._UIinventoryOn[floor(284 + 2 * this._DummyRepeatIndex)] = 1
                    this._ScrollCircleINFO[36][t
                      + 1 + 3 * t] = this._ScrollCircleINFO[36][t
                      + 3 * t]
            if save.MenuType2TabSelected == 2 and this._UIinventoryOn[275] == 0:
                for index5 in range(len(this._UIinventory[275])):
                    attachImageToActor(this._UIinventory[275][index5], this.actor, 290
                      + 8 * index5, 444, 1)
                this._UIinventoryOn[275] = 1
                if this._UIinventory[276] == 1:
                    removeImage(this._UIinventory[276])
                attachImageToActor(this._UIinventory[276], this.actor, 306, 237, 1)
                this._UIinventoryOn[276] = 1
                if this._UIinventory[277] == 1:
                    removeImage(this._UIinventory[277])
                attachImageToActor(this._UIinventory[277], this.actor, 473, 237, 1)
                this._UIinventoryOn[277] = 1
                if this._UIinventoryOn[278] == 1:
                    removeImage(this._UIinventory[278])
                if this._ScrollCircleINFO[33] == 1:
                    this._UIinventory[278] = addImgInst("UIObolDust2.png")
                    attachImageToActor(this._UIinventory[278], this.actor, 321, 371, 1)
                else:
                    this._UIinventory[278] = addImgInst("UIObolDust1.png")
                    attachImageToActor(this._UIinventory[278], this.actor, 350, 371, 1)
                this._UIinventoryOn[278] = 1
                this._ScrollCircleINFO[34] = this._ScrollCircleINFO[33]
            if save.MenuType2TabSelected == 2
                and this._ScrollCircleINFO[33] != this._ScrollCircleINFO[34]:
                if this._UIinventoryOn[278] == 1:
                    removeImage(this._UIinventory[278])
                if this._ScrollCircleINFO[33] == 1:
                    this._UIinventory[278] = addImgInst("UIObolDust2.png")
                    attachImageToActor(this._UIinventory[278], this.actor, 321, 371, 1)
                else:
                    this._UIinventory[278] = addImgInst("UIObolDust1.png")
                    attachImageToActor(this._UIinventory[278], this.actor, 350, 371, 1)
                this._UIinventoryOn[278] = 1
                this._ScrollCircleINFO[34] = this._ScrollCircleINFO[33]
            if this._InventoryOrderImgInst[89] != save.CurrenciesOwned.ObolFragments
                and save.MenuType2TabSelected == 2:
                e = 0
                i = this._UIinventory[275]
                while e < len(i):
                    r = i[e]
                    e += 1
                    removeImage(r)
                this._DummyList = []
                this._dummytext = str(floor(save.CurrenciesOwned.ObolFragments))
                for t in range(len(this._dummytext)):
                    this._DummyList.push(addImgInst(this._dummytext.charAt(t)
                      + "_w.png"))
                this._UIinventory[275] = this._DummyList
                for t in range(len(this._UIinventory[275])):
                    attachImageToActor(this._UIinventory[275][t], this.actor, 290
                      + 8 * t, 444, 1)
                this._UIinventoryOn[275] = 1
                this._InventoryOrderImgInst[89] = save.CurrenciesOwned.ObolFragments
        if save.MenuType2TabSelected != 2 and this._UIinventoryOn[275] == 1:
            e = 0
            i = this._UIinventory[275]
            while e < len(i):
                r = i[e]
                e += 1
                removeImage(r)
            this._UIinventoryOn[275] = 0
            removeImage(this._UIinventory[276])
            this._UIinventoryOn[276] = 0
            removeImage(this._UIinventory[277])
            this._UIinventoryOn[277] = 0
            if this._UIinventoryOn[278] == 1:
                removeImage(this._UIinventory[278])
            this._UIinventoryOn[278] = 0
            for index6 in range(8):
                if this._UIinventoryOn[279 + index6] == 1:
                    if index6 > 3:
                        i = 0
                        s = this._UIinventory[279 + index6]
                        while i < len(s):
                            r = s[i]
                            i += 1
                            if this._ScrollCircleINFO[index6 - 4 + 37][this._UIinventory[279 + index6].indexOf(r)] == 1:
                                removeImage(r)
                                this._ScrollCircleINFO[index6
                                  - 4 + 37][this._UIinventory[279
                                  + index6].indexOf(r)] = 0
                    else:
                        r = 0
                        s = this._UIinventory[279 + index6]
                        while r < len(s):
                            i = s[r]
                            r += 1
                            removeImage(i)
                    this._UIinventoryOn[279 + index6] = 0
    elif save.MenuType != 0.2 and this._UIinventoryOn[220] == 1:
        this._ScrollCircleINFO[46] = 1
        if this._UIinventoryOn[365] == 1:
            removeImage(this._UIinventory[365])
            this._UIinventoryOn[365] = 0
        for index7 in range(112):
            if this._UIinventoryOn[220 + index7] == 1:
                if 220 + index7 == 275
                    or 220 + index7 >= 279
                    and 220 + index7 <= 282
                    or 220 + index7 >= 287
                    and 220 + index7 <= 331:
                    i = 0
                    s = this._UIinventory[220 + index7]
                    while i < len(s):
                        r = s[i]
                        i += 1
                        removeImage(r)
                    this._UIinventoryOn[220 + index7] = 0
                elif 220 + index7 >= 283 and 220 + index7 <= 286:
                    if this._UIinventoryOn[220 + index7] == 1:
                        r = 0
                        s = this._UIinventory[220 + index7]
                        while r < len(s):
                            i = s[r]
                            r += 1
                            if this._ScrollCircleINFO[index7 - 63 + 37][this._UIinventory[220 + index7].indexOf(i)] == 1:
                                removeImage(i)
                                this._ScrollCircleINFO[index7
                                  - 63 + 37][this._UIinventory[220
                                  + index7].indexOf(i)] = 0
                        this._UIinventoryOn[220 + index7] = 0
                else:
                    removeImage(this._UIinventory[220 + index7])
                    this._UIinventoryOn[220 + index7] = 0
        save.OptionsListAccount[34] = 0
        save.DummyNumber3 = TotalStats("calcEtcBonuses")
```

**Uses:** `PlaySound`, `TotalStats`, `addImgInst`, `charAt`, `getValue`, `get_x`, `indexOf`, `push`, `substring`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber3`, `GemItemsPurchased`, `ItemDefinitionsGET`, `MenuType`, `MenuType2TabSelected`, `Money`, `ObolEquippedOrder`, `OptionsListAccount`  

### _event_ObolUpgrades

**Tables:** `ObolRarities[*]`

```python
ItemDefinitionsGET_entry = save.ItemDefinitionsGET[this._DummyText]
ObolRarities_entry2 = str(CustomLists.ObolRarities[floor(ItemDefinitionsGET_entry.ID)])
ObolRarities_entry = str(CustomLists.ObolRarities[floor(ItemDefinitionsGET_entry.ID
  + 1)])
if this.wrapper.enabled
    and save.MenuType == 0.2
    and save.MenuType2TabSelected == 2
    and save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 0:
    if getMouseY() > 237 and getMouseY() < 298:
        t = 0
        while t < 2:
            i = t++
            if getMouseX() > 292 + 168 * i
                and getMouseX() < 401 + 135 * i
                and this._ScrollCircleINFO[41 + i] == 1:
                setFilterForImage(
                    this._UIinventory[276],
                    createSaturationFilter(0)
                )
                setFilterForImage(
                    this._UIinventory[277],
                    createSaturationFilter(0)
                )
                this._ScrollCircleINFO[41 + i] = 0
                if i == 0:
                    save.ShowItemDescriptionBox = 1
                    save.ItemToDisplayStats = str(save.ObolEquippedOrder[2][0])
                    save.ItemMapToDisplayStats = save.ObolEquippedMap[2][0]
                    this._ScrollCircleINFO[59] = 1
                    save.ItemMapToDisplayStats.SuperFunItemDisplayType = "ObolUpgradeReroll"
                    save.Money -= this._ScrollCircleINFO[36][0]
                    i = save.CurrenciesOwned
                    i.ObolFragments = round(save.CurrenciesOwned.ObolFragments
                      - this._ScrollCircleINFO[36][2])
                    setOriginForImage(
                        this._UIinventory[272],
                        this._UIinventory[272].get_width()
                          / Engine.SCALE / (2 * Engine.SCALE),
                        this._UIinventory[272].get_height()
                          / Engine.SCALE / (2 * Engine.SCALE)
                    )
                    setXForImage(this._UIinventory[272], 328)
                    setYForImage(this._UIinventory[272], 181)
                    GrowImgInstREAL(this._UIinventory[272], 1, 1, 1, "RepositionImgInst_Centered")
                    GrowImgInstREAL(this._UIinventory[272], 200, 200, 0.32, "Strong In")
                    runLater(320, this.actor):
                        GrowImgInstREAL(this._UIinventory[272], 180, 180, 0.1, "Strong In")
                    runLater(420, this.actor):
                        GrowImgInstREAL(this._UIinventory[272], 100, 100, 0.1, "Normal In")
                    runLater(520, this.actor) given t:
                        i = save.ObolEquippedOrder[2][0]
                        this._DummyText = str(i)
                        save.ObolEquippedMap[2][0] = new StringMap()
                        t = 0
                        while t < 2:
                            t += 1
                            i = save.ObolEquippedOrder[2][0]
                            this._DummyText = str(i)
                            if randomInt(0, 10) == 1
                                and "CIRCLE_OBOL" != ItemDefinitionsGET_entry.Type
                                and "SQUARE_OBOL" != ItemDefinitionsGET_entry.Type:
                                n = save.ObolEquippedMap[2][0]
                                n.Weapon_Power = randomInt(-1, 1)
                            elif randomInt(0, 4) == 1:
                                i = save.ObolEquippedMap[2][0]
                                i.STR = randomInt(-1, floor(1
                                  + ItemDefinitionsGET_entry.ID))
                            elif randomInt(0, 3) == 1:
                                i = save.ObolEquippedMap[2][0]
                                i.AGI = randomInt(-1, floor(1
                                  + ItemDefinitionsGET_entry.ID))
                            elif randomInt(0, 2) == 1:
                                i = save.ObolEquippedMap[2][0]
                                i.WIS = randomInt(-1, floor(1
                                  + ItemDefinitionsGET_entry.ID))
                            elif randomInt(0, 2) == 1:
                                i = save.ObolEquippedMap[2][0]
                                i.LUK = randomInt(-1, floor(1
                                  + ItemDefinitionsGET_entry.ID))
                            elif randomInt(1, 2) == 1
                                and "0" != ItemDefinitionsGET_entry.UQ2txt:
                                i = save.ObolEquippedMap[2][0]
                                i.UQ2txt = ItemDefinitionsGET_entry.UQ2txt
                                i = save.ObolEquippedMap[2][0]
                                i.UQ2val = randomInt(-1, 1)
                            elif "0" != ItemDefinitionsGET_entry.UQ1txt:
                                i = save.ObolEquippedMap[2][0]
                                i.UQ1txt = ItemDefinitionsGET_entry.UQ1txt
                                i = save.ObolEquippedMap[2][0]
                                i.UQ1val = randomInt(-1, 1)
                        if this._ActorsToBeKilled[0][0] == 1:
                            recycleActor(this._ActorsToBeKilled[0][1])
                            this._ActorsToBeKilled[0][0] = 0
                        save.ShowItemDescriptionBox = 1
                        save.ItemToDisplayStats = str(save.ObolEquippedOrder[2][0])
                        save.ItemMapToDisplayStats = save.ObolEquippedMap[2][0]
                        save.ItemMapToDisplayStats.SuperFunItemDisplayType = "ObolUpgradeReroll"
                        SaveGamee()
                    runLater(530, this.actor) given t:
                        setOriginForImage(
                            this._UIinventory[272],
                            this._UIinventory[272].get_width()
                              / Engine.SCALE / (2 * Engine.SCALE),
                            this._UIinventory[272].get_height()
                              / Engine.SCALE / (2 * Engine.SCALE)
                        )
                        setXForImage(this._UIinventory[272], 328)
                        setYForImage(this._UIinventory[272], 181)
                        GrowImgInstREAL(this._UIinventory[272], 1, 1, 1, "RepositionImgInst_Centered")
                        GrowImgInstREAL(this._UIinventory[272], 80, 80, 0.06, "Strong Out")
                        t = 0
                        while t < 10:
                            i = [t++]
                            runLater(10 * i[0], this.actor) with e = i given t:
                                save.DummyPixelType = 10
                                t = save.ItemDefinitionsGET
                                i = str(save.ObolEquippedOrder[2][0])
                                if "BRONZE" in str(t[i].displayName):
                                    i = -30 + randomInt(-20, 20)
                                else:
                                    t = save.ItemDefinitionsGET
                                    i = str(save.ObolEquippedOrder[2][0])
                                    if "SILVER" in str(t[i].displayName):
                                        save.DummyPixelType = 9
                                        i = 160 + randomInt(-15, 15)
                                    else:
                                        t = save.ItemDefinitionsGET
                                        i = str(save.ObolEquippedOrder[2][0])
                                        if "GOLDEN" in str(t[i].displayName):
                                            i = randomInt(-25, 10)
                                        else:
                                            t = save.ItemDefinitionsGET
                                            i = str(save.ObolEquippedOrder[2][0])
                                            if "PLATINUM" in str(t[i].displayName):
                                                i = 166 + randomInt(-20, 20)
                                            else:
                                                i = 235 + randomInt(-20, 20)
                                save.DummyNumber = i
                                if e[0] < 8:
                                    createRecycledActor(
                                        getActorType(38), 346
                                          - randomInt(25, 30)
                                          * pow(-1, randomInt(1, 2)), 198
                                          - randomInt(-30, 30), 0
                                    )
                                else:
                                    createRecycledActor(
                                        getActorType(38), 346
                                          - randomInt(-30, 30), 223, 0
                                    )
                    runLater(590, this.actor) given t:
                        GrowImgInstREAL(this._UIinventory[272], 100, 100, 0.06, "Strong Out")
                        for i in range(2):
                            save.DummyNumber = i
                            i = 0
                            while i < floor(save.DummyNumber + 1):
                                if i++ == 0:
                                    this._ScrollCircleINFO[36][floor(4
                                      * save.DummyNumber)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][floor(save.DummyNumber)]))
                                    this._ScrollCircleINFO[36][floor(4
                                      * save.DummyNumber
                                      + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][floor(save.DummyNumber)]))
                                else:
                                    this._ScrollCircleINFO[36][floor(4
                                      * save.DummyNumber)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][2]))
                                      + this._ScrollCircleINFO[36][floor(4
                                      * save.DummyNumber)]
                                    this._ScrollCircleINFO[36][floor(4
                                      * save.DummyNumber
                                      + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][2]))
                                      + this._ScrollCircleINFO[36][floor(4
                                      * save.DummyNumber
                                      + 2)]
                        this._InventoryOrderImgInst[89] = -1.87
                        if save.Money >= this._ScrollCircleINFO[36][0]
                            and save.CurrenciesOwned.ObolFragments >= this._ScrollCircleINFO[36][2]
                            and "Blank" != save.ObolEquippedOrder[2][0]:
                            this._ScrollCircleINFO[41] = 1
                            clearFiltersForImage(this._UIinventory[276])
                        else:
                            this._ScrollCircleINFO[41] = 0
                            setFilterForImage(
                                this._UIinventory[276],
                                createSaturationFilter(0)
                            )
                else:
                    for s in range(2):
                        save.DummyNumber = s
                        s = 0
                        while s < floor(save.DummyNumber + 1):
                            if s++ == 0:
                                this._ScrollCircleINFO[36][floor(4
                                  * save.DummyNumber)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][floor(save.DummyNumber)]))
                                this._ScrollCircleINFO[36][floor(4
                                  * save.DummyNumber + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][floor(save.DummyNumber)]))
                            else:
                                this._ScrollCircleINFO[36][floor(4
                                  * save.DummyNumber)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][2]))
                                  + this._ScrollCircleINFO[36][floor(4
                                  * save.DummyNumber)]
                                this._ScrollCircleINFO[36][floor(4
                                  * save.DummyNumber + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][2]))
                                  + this._ScrollCircleINFO[36][floor(4
                                  * save.DummyNumber + 2)]
                    if save.ObolEquippedOrder[2][1] == save.ObolEquippedOrder[2][2]
                        and save.Money >= this._ScrollCircleINFO[36][4]
                        and save.CurrenciesOwned.ObolFragments >= this._ScrollCircleINFO[36][6]
                        and "Blank" != save.ObolEquippedOrder[2][1]
                        and "Blank" != save.ObolEquippedOrder[2][2]:
                        this._DummyText = str(save.ObolEquippedOrder[2][1])
                        if StringTools.replace(this._DummyText, ObolRarities_entry2, ObolRarities_entry) != this._DummyText:
                            i = StringTools.replace(this._DummyText, ObolRarities_entry2, ObolRarities_entry) in save.ItemDefinitionsGET
                        else:
                            i = false
                        if i:
                            save.Money -= this._ScrollCircleINFO[36][4]
                            i = save.CurrenciesOwned
                            i.ObolFragments = round(save.CurrenciesOwned.ObolFragments
                              - this._ScrollCircleINFO[36][6])
                            clearFiltersForImage(this._UIinventory[277])
                            if randomInt(1, round(4 + ItemDefinitionsGET_entry.ID)) == 1:
                                save.ObolEquippedOrder[2][1] = StringTools.replace(this._DummyText, ObolRarities_entry2, ObolRarities_entry)
                                save.ObolEquippedMap[2][0] = new StringMap()
                                save.ObolEquippedOrder[2][2] = "Blank"
                                save.ObolEquippedMap[2][2] = new StringMap()
                                this._ScrollCircleINFO[42] = 0
                                setFilterForImage(
                                    this._UIinventory[277],
                                    createSaturationFilter(0)
                                )
                                save.PopupType = 112
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX(),
                                    getMouseY(), 0
                                )
                            else:
                                save.PopupType = 113
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX() - 38,
                                    getMouseY() - 50, 0
                                )
                                save.PopupType = 113
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX() - -38,
                                    getMouseY() - 50, 0
                                )
                                if randomInt(1 + floor(ItemDefinitionsGET_entry.ID / 2), round(10 + 10 * ItemDefinitionsGET_entry.ID)) == 1:
                                    save.ObolEquippedOrder[2][2] = "Blank"
                                    save.ObolEquippedMap[2][2] = new StringMap()
                            if not (save.Money >= this._ScrollCircleINFO[36][4]
                                and save.CurrenciesOwned.ObolFragments >= this._ScrollCircleINFO[36][6]
                                and "Blank" != save.ObolEquippedOrder[2][1]
                                and "Blank" != save.ObolEquippedOrder[2][2]):
                                this._ScrollCircleINFO[42] = 0
                                setFilterForImage(
                                    this._UIinventory[277],
                                    createSaturationFilter(0)
                                )
                            SaveGamee()
                        else:
                            this._ScrollCircleINFO[42] = 0
                            setFilterForImage(
                                this._UIinventory[277],
                                createSaturationFilter(0)
                            )
                    else:
                        this._ScrollCircleINFO[42] = 0
                        setFilterForImage(
                            this._UIinventory[277],
                            createSaturationFilter(0)
                        )
    runLater(100, this.actor) given t:
        if save.MenuType == 0.2:
            for i in range(2):
                save.DummyNumber = i
                i = 0
                while i < floor(save.DummyNumber + 1):
                    if i++ == 0:
                        this._ScrollCircleINFO[36][floor(4
                          * save.DummyNumber)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][floor(save.DummyNumber)]))
                        this._ScrollCircleINFO[36][floor(4
                          * save.DummyNumber + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][floor(save.DummyNumber)]))
                    else:
                        this._ScrollCircleINFO[36][floor(4
                          * save.DummyNumber)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][2]))
                          + this._ScrollCircleINFO[36][floor(4
                          * save.DummyNumber)]
                        this._ScrollCircleINFO[36][floor(4
                          * save.DummyNumber + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][2]))
                          + this._ScrollCircleINFO[36][floor(4
                          * save.DummyNumber + 2)]
            if save.Money >= this._ScrollCircleINFO[36][0]
                and save.CurrenciesOwned.ObolFragments >= this._ScrollCircleINFO[36][2]
                and "Blank" != save.ObolEquippedOrder[2][0]:
                this._ScrollCircleINFO[41] = 1
            else:
                this._ScrollCircleINFO[41] = 0
                setFilterForImage(
                    this._UIinventory[276],
                    createSaturationFilter(0)
                )
```

**Uses:** `GrowImgInstREAL`, `RunCodeOfTypeXforThingY`, `SaveGamee`, `get_height`, `get_width`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `DummyPixelType`, `ItemDefinitionsGET`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `MenuType`, `MenuType2TabSelected`, `Money`, `ObolEquippedMap`, `ObolEquippedOrder`, `PixelHelperActor`, `PopupType`, `ShowItemDescriptionBox`  

### _event_PlayerInfo

**Inputs:** `graphics`, `t`, `i`

**Tables:** `PlayerInfoStatsLANG[*][*]`

```python
if this.wrapper.enabled
    and (save.MenuType == 1 and save.MenuType2 == 0 or this._ScrollCircleINFO[76] == 1)
    and this._UIinventoryOn[150] == 1:
    if not (this._ScrollCircleINFO[76] != 0 and save.MenuType != 1):
        if this._ScrollCircleINFO[57] == 1:
            removeImage(this._ScrollCircleINFO[56])
            this._ScrollCircleINFO[57] = 0
        graphics.setFont(getFont(33))
        if this._MenuType2TabPage == 0:
            if save.OptionsList[19] == 0:
                this._ScrollCircleINFO[56] = addImgInst("UIename1.png")
                this._ScrollCircleINFO[57] = 1
            elif save.OptionsList[19] == 1:
                this._ScrollCircleINFO[56] = addImgInst("UIename2.png")
                this._ScrollCircleINFO[57] = 1
        elif this._MenuType2TabPage == 1:
            this._ScrollCircleINFO[56] = addImgInst("UIename3.png")
            this._ScrollCircleINFO[57] = 1
        elif this._MenuType2TabPage == 2:
            this._ScrollCircleINFO[56] = addImgInst("UIename4.png")
            this._ScrollCircleINFO[57] = 1
        if this._ScrollCircleINFO[57] == 1:
            attachImageToActor(this._ScrollCircleINFO[56], this.actor, 445, 428, 1)
    this._DummyXY[0] = 180
    this._DummyXY[1] = 100
    graphics.setFont(getFont(101))
    if this._ScrollCircleINFO[65] == 0:
        this._ScrollCircleINFO[63] = -12.3
    if save.MenuType2TabSelected != this._ScrollCircleINFO[63]:
        this._ScrollCircleINFO[63] = save.MenuType2TabSelected
        if this._ScrollCircleINFO[65] == 1:
            removeImage(this._ScrollCircleINFO[64][0])
            removeImage(this._ScrollCircleINFO[64][1])
            removeImage(this._ScrollCircleINFO[64][2])
            removeImage(this._ScrollCircleINFO[64][3])
            removeImage(this._ScrollCircleINFO[64][4])
            removeImage(this._ScrollCircleINFO[64][5])
        this._ScrollCircleINFO[64][0] = addImgInst("SkillInfo2.png")
        this._ScrollCircleINFO[64][1] = addImgInst("SkillInfo2.png")
        this._ScrollCircleINFO[64][2] = addImgInst("SkillInfo2.png")
        if save.MenuType2TabSelected == 0:
            this._ScrollCircleINFO[64][0] = addImgInst("SkillInfo1.png")
        elif save.MenuType2TabSelected > 0 and save.MenuType2TabSelected < 26:
            this._ScrollCircleINFO[64][1] = addImgInst("SkillInfo1.png")
        else:
            this._ScrollCircleINFO[64][2] = addImgInst("SkillInfo1.png")
        if Dungon() != -1:
            this._ScrollCircleINFO[64][0] = addImgInst("Blank.png")
            this._ScrollCircleINFO[64][1] = addImgInst("Blank.png")
            this._ScrollCircleINFO[64][2] = addImgInst("Blank.png")
        attachImageToActor(this._ScrollCircleINFO[64][0], this.actor, 183, 30, 1)
        attachImageToActor(this._ScrollCircleINFO[64][3], this.actor, 183, 30, 1)
        attachImageToActor(this._ScrollCircleINFO[64][1], this.actor, 261, 30, 1)
        attachImageToActor(this._ScrollCircleINFO[64][4], this.actor, 261, 30, 1)
        attachImageToActor(this._ScrollCircleINFO[64][2], this.actor, 339, 30, 1)
        attachImageToActor(this._ScrollCircleINFO[64][5], this.actor, 339, 30, 1)
        this._ScrollCircleINFO[65] = 1
    graphics.setFont(getFont(472))
    graphics.drawString(
        str(save.UserInfo[0]), 91 + this._DummyXY[0], -17 + this._DummyXY[1]
    )
    graphics.setFont(getFont(33))
    graphics.drawString(
        "歯"
        + round(save.Lv0[0]), 91 + this._DummyXY[0], -3 + this._DummyXY[1]
    )
    for n in range(len(str(this._ClassNames[floor(save.CharacterClass)]).split("temp"))):
        if len(str(this._ClassNames[floor(save.CharacterClass)]).split("temp")) == 1:
            graphics.drawString(
                str(str(this._ClassNames[floor(save.CharacterClass)]).split("temp")[n]),
                round(174 + this._DummyXY[0]
                  - graphics.font.getTextWidth(str(str(this._ClassNames[floor(save.CharacterClass)]).split("temp")[n]))
                  / Engine.SCALE / 2), 25 + this._DummyXY[1]
            )
        else:
            graphics.drawString(
                str(str(this._ClassNames[floor(save.CharacterClass)]).split("temp")[n]), round(174
                  + this._DummyXY[0] - graphics.font.getTextWidth(str(str(this._ClassNames[floor(save.CharacterClass)]).split("temp")[n]))
                  / Engine.SCALE / 2), 19 + this._DummyXY[1]
                  + 13 * n
            )
    if save.MenuType2TabSelected == 0:
        graphics.setFont(getFont(75))
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
        this._DummyNumber4 = 0
        for n in range(16):
            if not (Summoning("GrimoireWraith", 0, 0) == 0
                and "Extra_Bones:" == this._PlayerInfoStats[n]
                or Summoning("GrimoireWraith", 0, 0) == 1
                and n >= 3
                and n <= 6
                or (n == 0 or n == 1)
                and save.Lv0[0] < 25
                or (n == 7 or n == 8)
                and save.Lv0[0] < 20
                or (n == 11 or n == 12 or n == 13)
                and save.Lv0[0] < 15
                or Dungon() >= 0
                and n > 7):
                if Language() >= 0 and "temp" != this._PlayerInfoStats[n]:
                    graphics.drawString(
                        str(CustomLists.PlayerInfoStatsLANG[floor(Language())][n]), 13
                          + this._DummyXY[0], 72
                          + this._DummyNumber4 + this._DummyXY[1]
                    )
                else:
                    graphics.drawString(str(this._PlayerInfoStats[n]), 13
                      + this._DummyXY[0], 72 + this._DummyNumber4
                      + this._DummyXY[1])
                this._DummyNumber4 += 18
        this._PlayerInfoNumbers = []
        if PlayerHPmax() > 100000000:
            this._PlayerInfoNumbers.push(round(PlayerHPmax() / 1000000) + "M")
        else:
            this._PlayerInfoNumbers.push(str(round(PlayerHPmax())))
        this._PlayerInfoNumbers.push(str(round(PlayerMPmax())))
        if DamageDealed("Max") < 9999999:
            this._PlayerInfoNumbers.push(
                ceil(DamageDealed("Min")) + "~"
                + ceil(DamageDealed("Max"))
            )
        elif DamageDealed("Max") < 999999999:
            this._PlayerInfoNumbers.push(ceil(DamageDealed("Min") / 1000)
              / 1000 + "[~" + ceil(DamageDealed("Max") / 1000)
              / 1000 + "[")
        elif DamageDealed("Max") < 99999999999:
            this._PlayerInfoNumbers.push(ceil(DamageDealed("Min") / 100000)
              / 10 + "[~" + ceil(DamageDealed("Max") / 100000)
              / 10 + "[")
        elif DamageDealed("Max") < 9999999999999:
            this._PlayerInfoNumbers.push(ceil(DamageDealed("Min") / 1000000)
              + "[~" + ceil(DamageDealed("Max") / 1000000)
              + "[")
        elif DamageDealed("Max") < 999999999999999:
            this._PlayerInfoNumbers.push(
                ceil(DamageDealed("Min") / 1000000000) / 1000 + "!~"
                + ceil(DamageDealed("Max") / 1000000000) / 1000 + "!"
            )
        elif DamageDealed("Max") < 100000000000000000:
            this._PlayerInfoNumbers.push(
                ceil(DamageDealed("Min") / 100000000000) / 10 + "!~"
                + ceil(DamageDealed("Max") / 100000000000) / 10 + "!"
            )
        elif DamageDealed("Max") < 10000000000000000000:
            this._PlayerInfoNumbers.push(
                ceil(DamageDealed("Min") / 1000000000000) + "!~"
                + ceil(DamageDealed("Max") / 1000000000000) + "!"
            )
        elif DamageDealed("Max") < 1000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000) / 1000 + "~"
                + ceil(DamageDealed("Max") / 1000000000000000) / 1000
            )
        elif DamageDealed("Max") < 100000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 100000000000000000) / 10 + "~"
                + ceil(DamageDealed("Max") / 100000000000000000) / 10
            )
        elif DamageDealed("Max") < 10000000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000000) + "~"
                + ceil(DamageDealed("Max") / 1000000000000000000)
            )
        elif DamageDealed("Max") < 1000000000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000000 / 1000) / 1000 + "棘~"
                + ceil(DamageDealed("Max") / 1000000000000000000 / 1000) / 1000 + "棘"
            )
        elif DamageDealed("Max") < 10000000000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000000 / 100000) / 10 + "棘~"
                + ceil(DamageDealed("Max") / 1000000000000000000 / 100000) / 10 + "棘"
            )
        elif DamageDealed("Max") < 1000000000000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000000 / 1000000) + "棘~"
                + ceil(DamageDealed("Max") / 1000000000000000000 / 1000000) + "棘"
            )
        elif DamageDealed("Max") < 1000000000000000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000000 / 1000000000)
                  / 1000 + "賃~"
                + ceil(DamageDealed("Max") / 1000000000000000000 / 1000000000)
                  / 1000 + "賃"
            )
        elif DamageDealed("Max") < 10000000000000000000000000000000000:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000000 / 100000000000)
                  / 10 + "賃~"
                + ceil(DamageDealed("Max") / 1000000000000000000 / 100000000000)
                  / 10 + "賃"
            )
        else:
            this._PlayerInfoNumbers.push(
                "|"
                + ceil(DamageDealed("Min") / 1000000000000000000 / 1000000000000) + "賃~"
                + ceil(DamageDealed("Max") / 1000000000000000000 / 1000000000000) + "賃"
            )
        if Dungon() == -1:
            if TotalStats("STR") < 1000000000:
                this._PlayerInfoNumbers.push(str(CommaNotation(TotalStats("STR"))))
            else:
                this._PlayerInfoNumbers.push(str(NotateNumber(TotalStats("STR"), "Big")))
            if TotalStats("AGI") < 1000000000:
                this._PlayerInfoNumbers.push(str(CommaNotation(TotalStats("AGI"))))
            else:
                this._PlayerInfoNumbers.push(str(NotateNumber(TotalStats("AGI"), "Big")))
            if TotalStats("WIS") < 1000000000:
                this._PlayerInfoNumbers.push(str(CommaNotation(TotalStats("WIS"))))
            else:
                this._PlayerInfoNumbers.push(str(NotateNumber(TotalStats("WIS"), "Big")))
            if TotalStats("LUK") < 1000000000:
                this._PlayerInfoNumbers.push(str(CommaNotation(TotalStats("LUK"))))
            else:
                this._PlayerInfoNumbers.push(str(NotateNumber(TotalStats("LUK"), "Big")))
        this._PlayerInfoNumbers.push(round(10 * CritChance()) / 10 + "%")
        if 10 * CritDamage() % 10 == 0:
            this._PlayerInfoNumbers.push(round(CritDamage()) + ".00#")
        elif 100 * CritDamage() % 10 == 0:
            this._PlayerInfoNumbers.push(round(10 * CritDamage()) / 10 + "0#")
        else:
            this._PlayerInfoNumbers.push(round(100 * CritDamage()) / 100 + "#")
        if Dungon() == -1:
            this._PlayerInfoNumbers.push(str(NotateNumber(PlayerAccTot(), "Big")))
        this._DummyText = str(round(TotalStats("Defence")))
        if Dungon() != -1:
            this._DummyText = 10 * round(TotalStats("Defence")) / 10 + "%"
        this._PlayerInfoNumbers.push(this._DummyText)
        this._PlayerInfoNumbers.push(round(100 * PlayerSpeedBonus()) + "%")
        this._dummynumber3 = TotalStats("Drop_Rarity")
        if 10 * this._dummynumber3 % 10 == 0:
            this._PlayerInfoNumbers.push(round(this._dummynumber3) + ".00#")
        elif 100 * this._dummynumber3 % 10 == 0:
            this._PlayerInfoNumbers.push(round(10 * this._dummynumber3) / 10 + "0#")
        else:
            this._PlayerInfoNumbers.push(round(100 * this._dummynumber3) / 100 + "#")
        if Dungon() == -1:
            this._dummynumber3 = ExpMulti(0)
            this._DummyText = ""
            this._dummyText2 = "#"
            if this._dummynumber3 >= 1000000000000000:
                this._DummyText = ""
                this._dummyText2 = "!["
                this._PlayerInfoNumbers.push(str(floor(this._dummynumber3
                  / 1000000000000)) + (this._DummyText
                  + this._dummyText2))
            elif this._dummynumber3 >= 100000000000000:
                this._DummyText = ""
                this._dummyText2 = "!["
                this._PlayerInfoNumbers.push(str(floor(this._dummynumber3
                  / 100000000000) / 10) + (this._DummyText
                  + this._dummyText2))
            elif this._dummynumber3 >= 10000000000000:
                this._DummyText = ""
                this._dummyText2 = "!["
                this._PlayerInfoNumbers.push(str(floor(this._dummynumber3 / 10000000000)
                  / 100) + (this._DummyText
                  + this._dummyText2))
            elif this._dummynumber3 >= 1000000000:
                this._DummyText = ""
                this._dummyText2 = "[{"
                this._PlayerInfoNumbers.push(str(floor(this._dummynumber3 / 1000000))
                  + (this._DummyText + this._dummyText2))
            elif this._dummynumber3 >= 100000000:
                this._DummyText = ""
                this._dummyText2 = "[{"
                this._PlayerInfoNumbers.push(str(floor(this._dummynumber3 / 100000)
                  / 10) + (this._DummyText + this._dummyText2))
            elif this._dummynumber3 >= 10000000:
                this._DummyText = ""
                this._dummyText2 = "[{"
                this._PlayerInfoNumbers.push(str(floor(this._dummynumber3 / 10000)
                  / 100) + (this._DummyText
                  + this._dummyText2))
            elif this._dummynumber3 >= 1000:
                this._DummyText = ""
                this._dummyText2 = "{"
                this._PlayerInfoNumbers.push(str(floor(this._dummynumber3))
                  + (this._DummyText + this._dummyText2))
            elif 10 * this._dummynumber3 % 10 == 0:
                this._PlayerInfoNumbers.push(round(this._dummynumber3)
                  + ".00" + (this._DummyText + this._dummyText2))
            elif 100 * this._dummynumber3 % 10 == 0:
                this._PlayerInfoNumbers.push(round(10 * this._dummynumber3)
                  / 10 + "0" + (this._DummyText + this._dummyText2))
            else:
                this._PlayerInfoNumbers.push(str(round(100 * this._dummynumber3) / 100)
                  + (this._DummyText + this._dummyText2))
            if "Extra_Bones:" == this._PlayerInfoStats[14]:
                this._dummynumber3 = Summoning("GrimoireBonesDropDEC", 0, 0)
                if 10 * this._dummynumber3 % 10 == 0:
                    this._PlayerInfoNumbers.push(round(this._dummynumber3) + ".00#")
                elif 100 * this._dummynumber3 % 10 == 0:
                    this._PlayerInfoNumbers.push(round(10 * this._dummynumber3)
                      / 10 + "0#")
                else:
                    this._PlayerInfoNumbers.push(round(100 * this._dummynumber3)
                      / 100 + "#")
            else:
                this._PlayerInfoNumbers.push("temp")
            if "Giant_Mob_Odds:" == this._PlayerInfoStats[15]:
                if ArbitraryCode("GiantMob") == 0:
                    this._PlayerInfoNumbers.push("1_IN_INFINITY")
                else:
                    this._PlayerInfoNumbers.push(
                        "1_IN_"
                        + NotateNumber(
                            1
                            / ArbitraryCode("GiantMob"), "Big"
                        )
                    )
            else:
                this._PlayerInfoNumbers.push("temp")
        else:
            this._PlayerInfoNumbers.push("temp")
            this._PlayerInfoNumbers.push("temp")
            this._PlayerInfoNumbers.push("temp")
            this._PlayerInfoNumbers.push("temp")
            this._PlayerInfoNumbers.push("temp")
            this._PlayerInfoNumbers.push("temp")
            this._PlayerInfoNumbers.push("temp")
            this._PlayerInfoNumbers.push("temp")
        graphics.setFont(getFont(33))
        this._DummyNumber4 = 0
        for n in range(16):
            if not (Summoning("GrimoireWraith", 0, 0) == 0
                and "Extra_Bones:" == this._PlayerInfoStats[n]
                or Summoning("GrimoireWraith", 0, 0) == 1
                and n >= 3
                and n <= 6
                or (n == 0 or n == 1)
                and save.Lv0[0] < 25
                or (n == 7 or n == 8)
                and save.Lv0[0] < 20
                or (n == 11 or n == 12 or n == 13)
                and save.Lv0[0] < 15
                or Dungon() >= 0
                and n > 7):
                if n != 2 or DamageDealed("Max") < 9999999:
                    if n == 13 and ExpMulti(0) >= 1000:
                        if ExpMulti(0) >= 10000000000000:
                            graphics.setFont(getFont(244))
                        else:
                            graphics.setFont(getFont(251))
                    else:
                        graphics.setFont(getFont(33))
                elif DamageDealed("Max") < 9999999999999:
                    graphics.setFont(getFont(251))
                elif DamageDealed("Max") < 10000000000000000000:
                    graphics.setFont(getFont(244))
                else:
                    graphics.setFont(getFont(108))
                if Language() >= 0:
                    if Language() >= 2:
                        graphics.drawString(
                            str(this._PlayerInfoNumbers[n]), round(15
                              + LANGUAGEfont().getTextWidth(str(CustomLists.PlayerInfoStatsLANG[floor(Language())][n]))
                              / Engine.SCALE + this._DummyXY[0]), 73
                              + this._DummyXY[1] + this._DummyNumber4
                        )
                    else:
                        graphics.drawString(
                            str(this._PlayerInfoNumbers[n]), round(13
                              + getFont(75).getTextWidth(str(CustomLists.PlayerInfoStatsLANG[floor(Language())][n]))
                              / Engine.SCALE + this._DummyXY[0]), 71
                              + this._DummyXY[1] + this._DummyNumber4
                        )
                else:
                    graphics.drawString(
                        str(this._PlayerInfoNumbers[n]), round(13
                          + getFont(75).getTextWidth(str(this._PlayerInfoStats[n]))
                          / Engine.SCALE + this._DummyXY[0]), 71
                          + this._DummyXY[1] + this._DummyNumber4
                    )
                this._DummyNumber4 += 18
```

**Uses:** `ArbitraryCode`, `CommaNotation`, `CritChance`, `CritDamage`, `DamageDealed`, `Dungon`, `ExpMulti`, `LANGUAGEfont`, `Language`, `NotateNumber`, `PlayerAccTot`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeedBonus`, `Summoning`, `TotalStats`, `addImgInst`, `drawString`, `getTextWidth`, `push`, `setFont`, `split`  
**Reads:** `CharacterClass`, `CustomLists`, `Lv0`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `OptionsList`, `UserInfo`  

### _event_STATUES

**Inputs:** `e`

**Tables:** `StatueInfo[*][4]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 3 and this._UIinventoryOn[171] == 0:
        attachImageToActor(this._UIinventory[171], this.actor, 321, 71, 1)
        this._UIinventoryOn[171] = 1
        for t in range(5):
            if save.MenuType == t + 1:
                setFilterForImage(
                    this.actor.getValue("ActorEvents_29", "_UIbutton" + (t + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton"
                  + (t + 1)))
        save.MenuType2TabSelected = 0
        attachImageToActor(this._UIinventory[172], this.actor, 329, 80, 1)
        this._UIinventoryOn[172] = 1
        if save.MenuType2TabSelected == 0:
            clearFiltersForImage(this._UIinventory[172])
        else:
            setFilterForImage(
                this._UIinventory[172],
                createBrightnessFilter(-30)
            )
        attachImageToActor(this._UIinventory[173], this.actor, 528, 80, 1)
        this._UIinventoryOn[173] = 1
        if save.MenuType2TabSelected == 1:
            clearFiltersForImage(this._UIinventory[173])
        else:
            setFilterForImage(
                this._UIinventory[173],
                createBrightnessFilter(-30)
            )
        if save.MenuType2TabSelected < 1:
            attachImageToActor(this._UIinventory[174], this.actor, 566, floor(this._ScrollCircleINFO[0]), 1)
            this._UIinventoryOn[174] = 1
            for index in range(4):
                if save.StatueLevels[floor(index + this._ScrollCircleINFO[1])][0] != 0:
                    attachImageToActor(this._UIinventory[175
                      + index], this.actor, 348, 142
                      + 59 * index, 1)
                    this._UIinventoryOn[175 + index] = 1
                    attachImageToActor(this._UIinventory[179
                      + index], this.actor, 393, 177
                      + 59 * index, 1)
                    this._UIinventoryOn[179 + index] = 1
                    setFilterForImage(
                        this._UIinventory[183 + index],
                        createHueFilter(this._StatueBarHue[floor(index
                          + this._ScrollCircleINFO[1])])
                    )
                    attachImageToActor(this._UIinventory[183
                      + index], this.actor, 398, 179
                      + 59 * index, 1)
                    this._UIinventoryOn[183 + index] = 1
        if RoyalG("SF_unlocked", 0, 0) == 1:
            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
            this._UIinventory[383] = addImgInst("StatueFlairBG.png")
            attachImageToActor(this._UIinventory[383], this.actor, 10, 91, 1)
            this._UIinventoryOn[383] = 1
            for index2 in range(4):
                this._UIinventory[round(384
                  + index2)] = addImgInst("RGshard"
                  + CustomLists.StatueInfo[floor(index2 + this._ScrollCircleINFO[1])][4]
                  + ".png")
                GrowImgInstREAL(this._UIinventory[round(384
                  + index2)], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory[round(384
                  + index2)], this.actor, 16, 128
                  + 63 * index2, 1)
                this._UIinventoryOn[round(384 + index2)] = 1
                AdjustImgInst("width", this._UIinventory[round(384 + index2)], 0)
                AdjustImgInst("height", this._UIinventory[round(384 + index2)], 0)
                GrowImgInstREAL(this._UIinventory[round(384
                  + index2)], 78, 78, 0.5, "Back Out")
    elif save.MenuType2 == 3 and this._UIinventoryOn[171] == 1:
        if this._MenuType2TabSelectedTEMP != save.MenuType2TabSelected:
            this._MenuType2TabSelectedTEMP = save.MenuType2TabSelected
        if save.MenuType2TabSelected < 1:
            if RoyalG("SF_unlocked", 0, 0) == 1:
                if this._UIinventoryOn[384] == 1:
                    this._UIinventory[384].set_rotation(20 * Trigg("sin", -0, 1.1))
                if this._UIinventoryOn[385] == 1:
                    this._UIinventory[385].set_rotation(20
                      * Trigg("sin", -0.03, 1.1300000000000001))
                if this._UIinventoryOn[386] == 1:
                    this._UIinventory[386].set_rotation(20
                      * Trigg("sin", -0.06, 1.1600000000000001))
                if this._UIinventoryOn[387] == 1:
                    this._UIinventory[387].set_rotation(20
                      * Trigg("sin", -0.09, 1.1900000000000002))
            if this._ScrollCircleINFO[1] != this._ScrollCircleINFO[2]:
                if RoyalG("SF_unlocked", 0, 0) == 1:
                    for index3 in range(4):
                        if this._UIinventoryOn[384 + index3] == 1:
                            removeImage(this._UIinventory[384 + index3])
                            this._UIinventoryOn[384 + index3] = 0
                        if save.StatueLevels[floor(index3 + this._ScrollCircleINFO[1])][0] != 0:
                            this._UIinventory[round(384
                              + index3)] = addImgInst("RGshard"
                              + CustomLists.StatueInfo[floor(index3
                              + this._ScrollCircleINFO[1])][4]
                              + ".png")
                        else:
                            this._UIinventory[round(384
                              + index3)] = addImgInst("Blank.png")
                        GrowImgInstREAL(this._UIinventory[round(384
                          + index3)], 0, 0, 0, "OriginCentered")
                        attachImageToActor(this._UIinventory[round(384
                          + index3)], this.actor, 16, 128
                          + 63 * index3, 1)
                        this._UIinventoryOn[round(384 + index3)] = 1
                        AdjustImgInst("width", this._UIinventory[round(384
                          + index3)], 0)
                        AdjustImgInst("height", this._UIinventory[round(384
                          + index3)], 0)
                        GrowImgInstREAL(this._UIinventory[round(384
                          + index3)], 78, 78, 0.5, "Back Out")
                for t in range(4):
                    if this._ScrollCircleINFO[2] != -1:
                        if this._UIinventoryOn[175 + t] == 1:
                            removeImage(this._UIinventory[175 + t])
                            removeImage(this._UIinventory[179 + t])
                            removeImage(this._UIinventory[183 + t])
                            this._UIinventoryOn[175 + t] = 0
                            this._UIinventoryOn[179 + t] = 0
                            this._UIinventoryOn[183 + t] = 0
                        if save.StatueLevels[floor(t + this._ScrollCircleINFO[1])][0] != 0:
                            if save.StatueG[floor(t + this._ScrollCircleINFO[1])] == 3:
                                this._UIinventory[175
                                  + t] = addImgInst("StatueZ"
                                  + (t + this._ScrollCircleINFO[1] + 1)
                                  + ".png")
                            elif save.StatueG[floor(t + this._ScrollCircleINFO[1])] == 2:
                                this._UIinventory[175
                                  + t] = addImgInst("StatueO"
                                  + (t + this._ScrollCircleINFO[1] + 1)
                                  + ".png")
                            else:
                                this._UIinventory[175
                                  + t] = addImgInst("Statue"
                                  + (t + this._ScrollCircleINFO[1] + 1)
                                  + ".png")
                            attachImageToActor(this._UIinventory[175
                              + t], this.actor, 348, 142
                              + 59 * t, 1)
                            this._UIinventoryOn[175 + t] = 1
                            this._UIinventory[179 + t] = addImgInst("UIStatuesBar.png")
                            attachImageToActor(this._UIinventory[179
                              + t], this.actor, 393, 177
                              + 59 * t, 1)
                            this._UIinventoryOn[179 + t] = 1
                            if t + this._ScrollCircleINFO[1] in this._StatueOddColours[0]:
                                this._UIinventory[183 + t] = addImgInst("BarY.png")
                            else:
                                this._UIinventory[183 + t] = addImgInst("BarR.png")
                            setFilterForImage(
                                this._UIinventory[183 + t],
                                createHueFilter(this._StatueBarHue[floor(t
                                  + this._ScrollCircleINFO[1])])
                            )
                            attachImageToActor(this._UIinventory[183
                              + t], this.actor, 398, 179
                              + 59 * t, 1)
                            AdjustImgInst(
                                "width", this._UIinventory[183 + t], 100
                                * round(
                                    145
                                    * min(
                                        save.StatueLevels[floor(t
                                          + this._ScrollCircleINFO[1])][1]
                                        / ArbitraryCode("StatueExpReq"
                                          + (t + this._ScrollCircleINFO[1])), 1
                                    )
                                )
                            )
                            this._UIinventoryOn[183 + t] = 1
                    elif save.StatueLevels[floor(t + this._ScrollCircleINFO[1])][0] != 0:
                        if this._UIinventoryOn[175 + t] == 0:
                            this._UIinventory[175
                              + t] = addImgInst("Statue"
                              + (t + this._ScrollCircleINFO[1] + 1)
                              + ".png")
                            attachImageToActor(this._UIinventory[175
                              + t], this.actor, 348, 142
                              + 59 * t, 1)
                            this._UIinventoryOn[175 + t] = 1
                        if this._UIinventoryOn[179 + t] == 0:
                            this._UIinventory[179 + t] = addImgInst("UIStatuesBar.png")
                            attachImageToActor(this._UIinventory[179
                              + t], this.actor, 393, 177
                              + 59 * t, 1)
                            this._UIinventoryOn[179 + t] = 1
                        if this._UIinventoryOn[183 + t] == 0:
                            if t + this._ScrollCircleINFO[1] in this._StatueOddColours[0]:
                                this._UIinventory[183 + t] = addImgInst("BarY.png")
                            else:
                                this._UIinventory[183 + t] = addImgInst("BarR.png")
                            setFilterForImage(
                                this._UIinventory[183 + t],
                                createHueFilter(this._StatueBarHue[floor(t
                                  + this._ScrollCircleINFO[1])])
                            )
                            attachImageToActor(this._UIinventory[183
                              + t], this.actor, 398, 179
                              + 59 * t, 1)
                            this._UIinventoryOn[183 + t] = 1
                this._ScrollCircleINFO[2] = this._ScrollCircleINFO[1]
    elif save.MenuType2 == 0 and this._UIinventoryOn[171] == 1:
        for index4 in range(16):
            if this._UIinventoryOn[171 + index4] == 1:
                removeImage(this._UIinventory[171 + index4])
                this._UIinventoryOn[171 + index4] = 0
        if this._UIinventoryOn[383] == 1:
            removeImage(this._UIinventory[383])
            this._UIinventoryOn[383] = 0
        if this._UIinventoryOn[384] == 1:
            removeImage(this._UIinventory[384])
            this._UIinventoryOn[384] = 0
        if this._UIinventoryOn[385] == 1:
            removeImage(this._UIinventory[385])
            this._UIinventoryOn[385] = 0
        if this._UIinventoryOn[386] == 1:
            removeImage(this._UIinventory[386])
            this._UIinventoryOn[386] = 0
        if this._UIinventoryOn[387] == 1:
            removeImage(this._UIinventory[387])
            this._UIinventoryOn[387] = 0
```

**Uses:** `AdjustImgInst`, `ArbitraryCode`, `GrowImgInstREAL`, `RoyalG`, `Trigg`, `addImgInst`, `getValue`, `set_rotation`, `shout`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `PixelHelperActor`, `StatueG`, `StatueLevels`  

### _event_SelectItemForgeUPG

**Tables:** `RANDOlist[42][*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 1:
        if getMouseY() > 137
            and getMouseY() < 428
            and getMouseX() > 336
            and getMouseX() < 568
            and save.MenuType2 == 1
            and save.MenuType2TabSelected < 4:
            this._dummynumber = round(
                min(floor((getMouseX() - 336) / 74), 2)
                + 3 * floor((getMouseY() - 135) / 74)
                + 12 * save.MenuType2TabSelected
            )
            if "Blank" != str(save.ForgeItemOrder[floor(this._dummynumber)]):
                save.DummyPixelType = 3
                save.DummyNumber = this._dummynumber
                createRecycledActor(
                    getActorType(38),
                    getMouseX(),
                    getMouseY(), 0
                )
        if save.MenuType2 == 1
            and save.MenuType2TabSelected == 4
            and getMouseX() > 520
            and getMouseX() < 580:
            this._dummynumber = -1
            if getMouseY() > 160 and getMouseY() < 224:
                this._dummynumber = round(3 * this._MenuType2TabPage)
            elif getMouseY() > 242 and getMouseY() < 306:
                this._dummynumber = round(1 + 3 * this._MenuType2TabPage)
            elif getMouseY() > 326 and getMouseY() < 388:
                this._dummynumber = round(2 + 3 * this._MenuType2TabPage)
            if this._dummynumber >= 0
                and this._dummynumber < 10
                and not (round(save.FurnaceLevels[floor(this._dummynumber)]) >= CustomLists.RANDOlist[42][floor(this._dummynumber)])
                and save.Money >= ForgeUpdateCosts(this._dummynumber):
                PlaySound("bling1")
                save.Money -= ForgeUpdateCosts(this._dummynumber)
                save.FurnaceLevels[floor(this._dummynumber)] += 1
    if getMouseY() > 473
        and this._ScreenCircleEngaged == 0
        and (save.CurrentMap < 20 or save.CurrentMap > 23)
        and save.OptionsList[18] == 0
        and getMouseX() > 476
        and getMouseX() < 551
        and not (save.MenuType2 == 44 and save.OptionsListAccount[124] > 100)
        and "yes" == str(RunCodeOfType("AllowUI")):
        if save.PlayerMoveMaps[0][str(save.UserInfo[0])] != 7
            and save.MenuType != 7
            and save.CharacterClass != 1:
            if save.MenuType != 0:
                save.MenuType
            save.AttackSelected = -1
            save.MenuType2 = 0
            if save.MenuType2 != 7:
                if save.MenuType != 6:
                    save.MenuType = 6
                    setFilterForImage(
                        this._UIinventory[334],
                        createBrightnessFilter(20)
                    )
                    clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton1"))
                    clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton2"))
                    clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton3"))
                    clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton4"))
                    clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton5"))
                else:
                    save.MenuType = 0
                    clearFiltersForImage(this._UIinventory[334])
```

**Uses:** `ForgeUpdateCosts`, `PlaySound`, `RunCodeOfType`, `getValue`  
**Reads:** `AttackSelected`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyPixelType`, `ForgeItemOrder`, `FurnaceLevels`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `Money`, `OptionsList`, `OptionsListAccount`, `PlayerMoveMaps`, `UserInfo`  

### _event_SelectItemInvent

**Tables:** `ObolShapes`, `ObolXYcoords[*]`, `ObolXYcoords[*][*][0]`, `ObolXYcoords[*][*][1]`

```python
ObolEquippedOrder_entry = str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)])
if this.wrapper.enabled:
    if save.MenuType == 1:
        if getMouseY() > 135
            and getMouseY() < 430
            and getMouseX() > 640
            and getMouseX() < 935:
            this._dummynumber = floor((getMouseX() - 640) / 74) + 4
                * floor((getMouseY() - 135) / 74)
            if "Blank" != str(save.InventoryOrder[floor(this._dummynumber + 16 * save.InventorySelected)])
                and "LockedInvSpace" != str(save.InventoryOrder[floor(this._dummynumber + 16 * save.InventorySelected)]):
                save.DummyPixelType = 2
                save.DummyNumber = this._dummynumber
                if save.PixelHelperActor[8].ActorEvents_481._GenINFO[46] != 1:
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
    elif save.MenuType == 0.2:
        if getMouseY() > 135
            and getMouseY() < 430
            and getMouseX() > 640
            and getMouseX() < 935:
            this._dummynumber = floor((getMouseX() - 640) / 74) + 4
                * floor((getMouseY() - 135) / 74)
            if this._dummynumber + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)] < 4 * save.ObolInventorySlotsOwned[floor(save.InventorySelected)]
                and "Blank" != str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._dummynumber + 4 * this._ScrollCircleINFO[floor(24 + save.InventorySelected)])]):
                save.DummyPixelType = 2.21
                save.DummyNumber = this._dummynumber
                createRecycledActor(
                    getActorType(38),
                    getMouseX(),
                    getMouseY(), 0
                )
        if getMouseX() > 260
            and getMouseX() < 599
            and getMouseY() > 128
            and getMouseY() < 457
            and save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 0:
            this._DummyNumber = -1
            t = len(CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)])
            for i in range(t):
                if getMouseX() > CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][i][0]
                    and getMouseX() < CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][i][0] + 65
                    and getMouseY() > CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][i][1]
                    and getMouseY() < CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][i][1] + 65
                    and "Blank" != save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][i]:
                    this._DummyNumber = i
                    break
            if this._DummyNumber != -1
                and "ObolLocked" != ObolEquippedOrder_entry.substring(0, 10):
                if save.OptionsListAccount[34] == 0:
                    t = CustomLists.ObolShapes
                    i = save.ItemDefinitionsGET
                    save.InventorySelected = t.indexOf(str(i[ObolEquippedOrder_entry].typeGen).substring(5, len(str(i[ObolEquippedOrder_entry].typeGen))
                      + 1))
                    if save.InventorySelected == 0:
                        clearFiltersForImage(this._UIinventory[1])
                    else:
                        setFilterForImage(
                            this._UIinventory[1],
                            createBrightnessFilter(-30)
                        )
                    if save.InventorySelected == 1:
                        clearFiltersForImage(this._UIinventory[2])
                    else:
                        setFilterForImage(
                            this._UIinventory[2],
                            createBrightnessFilter(-30)
                        )
                    if save.InventorySelected == 2:
                        clearFiltersForImage(this._UIinventory[3])
                    else:
                        setFilterForImage(
                            this._UIinventory[3],
                            createBrightnessFilter(-30)
                        )
                    if save.InventorySelected == 3:
                        clearFiltersForImage(this._UIinventory[4])
                    else:
                        setFilterForImage(
                            this._UIinventory[4],
                            createBrightnessFilter(-30)
                        )
                    save.DummyPixelType = 2.23
                    save.DummyNumber = this._DummyNumber
                    save.DummyNumber2 = save.MenuType2TabSelected
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
                else:
                    save.PopupType = 143
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
```

**Uses:** `indexOf`, `substring`  
**Reads:** `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyPixelType`, `InventoryOrder`, `InventorySelected`, `ItemDefinitionsGET`, `MenuType`, `MenuType2TabSelected`, `ObolEquippedOrder`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`  

### _event_Shop

**Inputs:** `e`

**Tables:** `ShopLocations`, `ShopNames`, `ShopNames[*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 4 and this._UIinventoryOn[187] == 0:
        PlaySound("aShop")
        this._ScrollCircleINFO[8] = min(this._ScrollCircleINFO[8], ceil(round(len(this._ShopNames))
          - 4))
        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[11] = 0
        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[12] = "Blank"
        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[13] = 0
        attachImageToActor(this._UIinventory[187], this.actor, 271, 71, 1)
        this._UIinventoryOn[187] = 1
        for index in range(5):
            if save.MenuType == index + 1:
                setFilterForImage(
                    this.actor.getValue("ActorEvents_29", "_UIbutton" + (index + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(this.actor.getValue("ActorEvents_29", "_UIbutton"
                  + (index + 1)))
        attachImageToActor(this._UIinventory[188], this.actor, 282, 78, 1)
        this._UIinventoryOn[188] = 1
        attachImageToActor(this._UIinventory[189], this.actor, 446, 84, 1)
        this._UIinventoryOn[189] = 1
        attachImageToActor(this._UIinventory[194], this.actor, 565, floor(this._ScrollCircleINFO[7]), 1)
        this._UIinventoryOn[194] = 1
        attachImageToActor(this._UIinventory[190], this.actor, 292, 152, 1)
        this._UIinventoryOn[190] = 1
        attachImageToActor(this._UIinventory[191], this.actor, 292, 224, 1)
        this._UIinventoryOn[191] = 1
        attachImageToActor(this._UIinventory[192], this.actor, 292, 296, 1)
        this._UIinventoryOn[192] = 1
        attachImageToActor(this._UIinventory[193], this.actor, 292, 368, 1)
        this._UIinventoryOn[193] = 1
    elif save.MenuType2 == 4 and this._UIinventoryOn[187] == 1:
        if this._ScrollCircleINFO[8] != this._ScrollCircleINFO[9]:
            for index2 in range(4):
                if this._UIinventoryOn[190 + index2] == 1:
                    removeImage(this._UIinventory[190 + index2])
                    this._UIinventoryOn[190 + index2] = 0
                this._UIinventory[190 + index2] = addImgInst(this._ShopNames[floor(index2
                  + this._ScrollCircleINFO[8])]
                  + ".png")
                attachImageToActor(this._UIinventory[190
                  + index2], this.actor, 292, 152
                  + 72 * index2, 1)
                this._UIinventoryOn[190 + index2] = 1
            this._ScrollCircleINFO[9] = this._ScrollCircleINFO[8]
        if this._ScrollCircleINFO[11] != this._ScrollCircleINFO[14]:
            if this._ScrollCircleINFO[11] == 1 or this._ScrollCircleINFO[14] == 1:
                if this._UIinventoryOn[189] == 1:
                    removeImage(this._UIinventory[189])
                    this._UIinventoryOn[189] = 0
                if this._ScrollCircleINFO[11] == 1:
                    this._UIinventory[189] = addImgInst("ShopSellDesc2.png")
                elif Language() >= 0:
                    this._UIinventory[189] = addImgInst("ShopSellDesc1"
                      + save.Number2Letter[floor(Language())]
                      + ".png")
                else:
                    this._UIinventory[189] = addImgInst("ShopSellDesc1.png")
                attachImageToActor(this._UIinventory[189], this.actor, 446, 84, 1)
                this._UIinventoryOn[189] = 1
            else:
                if this._UIinventoryOn[188] == 1:
                    removeImage(this._UIinventory[188])
                    this._UIinventoryOn[188] = 0
                if this._ScrollCircleINFO[11] == 2:
                    if Language() >= 0:
                        this._UIinventory[188] = addImgInst("ShopBuyDesc"
                          + save.Number2Letter[floor(Language())]
                          + "2.png")
                    else:
                        this._UIinventory[188] = addImgInst("ShopBuyDesc2.png")
                elif this._ScrollCircleINFO[11] == 3:
                    this._UIinventory[188] = addImgInst("ShopBuyDesc3.png")
                elif this._ScrollCircleINFO[11] == 4:
                    this._UIinventory[188] = addImgInst("ShopBuyDesc4.png")
                elif this._ScrollCircleINFO[11] == 5:
                    this._UIinventory[188] = addImgInst("ShopBuyDesc5.png")
                elif Language() >= 0:
                    this._UIinventory[188] = addImgInst("ShopBuyDesc"
                      + save.Number2Letter[floor(Language())]
                      + "1.png")
                else:
                    this._UIinventory[188] = addImgInst("ShopBuyDesc1.png")
                attachImageToActor(this._UIinventory[188], this.actor, 282, 78, 1)
                this._UIinventoryOn[188] = 1
            this._ScrollCircleINFO[14] = this._ScrollCircleINFO[11]
    elif save.MenuType2 == 0 and this._UIinventoryOn[187] == 1:
        e = 0
        t = getActorsOfType(getActorType(38))
        while e < len(t):
            i = t[e]
            e += 1
            if not (null == i or i.dead or i.recycled):
                recycleActor(i)
        if this._UIinventoryOn[187] == 1:
            removeImage(this._UIinventory[187])
            this._UIinventoryOn[187] = 0
        if this._UIinventoryOn[188] == 1:
            removeImage(this._UIinventory[188])
            this._UIinventoryOn[188] = 0
        if this._UIinventoryOn[189] == 1:
            removeImage(this._UIinventory[189])
            this._UIinventoryOn[189] = 0
        if this._UIinventoryOn[190] == 1:
            removeImage(this._UIinventory[190])
            this._UIinventoryOn[190] = 0
        if this._UIinventoryOn[191] == 1:
            removeImage(this._UIinventory[191])
            this._UIinventoryOn[191] = 0
        if this._UIinventoryOn[192] == 1:
            removeImage(this._UIinventory[192])
            this._UIinventoryOn[192] = 0
        if this._UIinventoryOn[193] == 1:
            removeImage(this._UIinventory[193])
            this._UIinventoryOn[193] = 0
        if this._UIinventoryOn[194] == 1:
            removeImage(this._UIinventory[194])
            this._UIinventoryOn[194] = 0
        if save.CurrentMap == 0:
            save.MenuType2TabSelected = 0
        elif save.CurrentMap in CustomLists.ShopLocations:
            save.MenuType2TabSelected = CustomLists.ShopLocations.indexOf(save.CurrentMap)
        else:
            save.MenuType2TabSelected = 0
        e = CustomLists.ShopNames
        save.PixelHelperActor[0].ActorEvents_29._ShopNames = e[floor(save.MenuType2TabSelected)]
        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[19] = save.MenuType2TabSelected
```

**Uses:** `Language`, `PlaySound`, `addImgInst`, `getValue`, `indexOf`  
**Reads:** `CurrentMap`, `CustomLists`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `Number2Letter`, `PixelHelperActor`  

### _event_ShopObol

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ObolRarities[*]`

```python
ObolRarities_entry2 = str(CustomLists.ObolRarities[floor(save.ItemDefinitionsGET[this._DummyText].ID)])
ObolRarities_entry = str(CustomLists.ObolRarities[floor(save.ItemDefinitionsGET[this._DummyText].ID
  + 1)])
if this.wrapper.enabled:
    if save.MenuType == 1 and save.MenuType2 == 4 and this._UIinventoryOn[187] == 1:
        graphics.setFont(getFont(33))
        for i in range(4):
            this._DummyRepeatIndex = i
            this._dummynumber2 = this._ScrollCircleINFO[10][floor(i
              + this._ScrollCircleINFO[8])]
            s = save.ItemDefinitionsGET
            if "a" != str(s[str(this._ShopNames[floor(i + this._ScrollCircleINFO[8])])].typeGen).charAt(0):
                this._DummyXY = []
                this._DummyXY.push(495)
            else:
                this._DummyXY = []
                this._DummyXY.push(464)
            graphics.drawString("QUANTITY;", 372, 160 + 72 * i)
            if this._dummynumber2 < 1000:
                graphics.drawString(
                    str(this._dummynumber2),
                    round(this._DummyXY[0] - graphics.font.getTextWidth(str(this._dummynumber2))
                      / Engine.SCALE / 2), 160
                      + 72 * i
                )
            elif this._dummynumber2 < 10000:
                graphics.drawString(
                    floor(this._dummynumber2 / 100) / 10
                    + "K", round(this._DummyXY[0]
                      - graphics.font.getTextWidth(floor(this._dummynumber2 / 100)
                      / 10 + "K") / Engine.SCALE
                      / 2), 160 + 72 * i
                )
            else:
                graphics.drawString(
                    floor(this._dummynumber2 / 1000)
                    + "K", round(this._DummyXY[0]
                      - graphics.font.getTextWidth(floor(this._dummynumber2 / 1000)
                      + "K") / Engine.SCALE / 2), 160
                      + 72 * i
                )
            s = save.ItemDefinitionsGET
            r = str(this._ShopNames[floor(i + this._ScrollCircleINFO[8])])
            if "a" != str(s[r].typeGen).charAt(0):
                if this._ScrollCircleINFO[10][floor(i + this._ScrollCircleINFO[8])] > 1:
                    graphics.drawString("}", 458, 157 + 72 * i)
                else:
                    graphics.drawString("|", 458, 157 + 72 * i)
                if save.Money >= RunCodeOfTypeXforThingY("BuyPrice", str(this._ShopNames[floor(i + this._ScrollCircleINFO[8])])) * (1 + this._ScrollCircleINFO[10][floor(i + this._ScrollCircleINFO[8])]):
                    s = this._ScrollCircleINFO[10][floor(i + this._ScrollCircleINFO[8])]
                    s = s < this._ItemsOwnedMap.Blank
                        * MaxCapacity(str(save.ItemDefinitionsGET[str(this._ShopNames[floor(i + this._ScrollCircleINFO[8])])].typeGen))
                else:
                    s = false
                if s
                    and this._ScrollCircleINFO[10][floor(i + this._ScrollCircleINFO[8])] < save.ShopStock[floor(this._ScrollCircleINFO[19])][floor(i + this._ScrollCircleINFO[8])]:
                    graphics.drawString("{", 515, 157 + 72 * i)
                else:
                    graphics.drawString('"', 515, 157 + 72 * i)
            this._DummyNumber = save.ShopStock[floor(this._ScrollCircleINFO[19])][floor(i
              + this._ScrollCircleINFO[8])]
            if this._DummyNumber > 0:
                graphics.drawString("STOCK;@" + this._DummyNumber, 372, 179 + 72 * i)
            else:
                graphics.setFont(getFont(74))
                graphics.drawString("OUT_OF_STOCK", 372, 179 + 72 * i)
                graphics.setFont(getFont(33))
            graphics.drawString("COST", 372, 201 + 72 * i)
            this._dummynumber = RunCodeOfTypeXforThingY("BuyPrice", str(this._ShopNames[floor(i
              + this._ScrollCircleINFO[8])]))
              * this._dummynumber2
            save.DummyList = organizeCoinTXT(this._dummynumber)
            for r in range(len(save.DummyList[0])):
                graphics.drawString(
                    str(save.DummyList[0][r]), 419
                    + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                    * (len(save.DummyList[0])
                      - (r + 1)), round(190 + 72
                      * this._DummyRepeatIndex)
                )
                graphics.drawString(
                    str(save.DummyList[1][r]), 429
                    + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                    * (len(save.DummyList[0])
                      - (r + 1)), round(207 + 72
                      * this._DummyRepeatIndex)
                )
        if this._ScrollCircleINFO[11] == 1:
            this._DummyRepeatIndex = 0
            this._dummynumber2 = this._ScrollCircleINFO[13]
            this._dummynumber = RunCodeOfTypeXforThingY("SellPrice", str(this._ScrollCircleINFO[12]))
              * this._dummynumber2
            save.DummyList = organizeCoinTXT(this._dummynumber)
            this._dummynumber2 = len(save.DummyList[0])
            for index in range(len(save.DummyList[0])):
                graphics.drawString(
                    str(save.DummyList[0][index]), round(520
                      - (30 - 4 * floor(this._dummynumber2 / 5))
                      * this._dummynumber2 / 2
                      + (30 - 4 * floor(this._dummynumber2 / 5))
                      * (this._dummynumber2 - (index + 1))), 99
                )
                graphics.drawString(
                    str(save.DummyList[1][index]), round(530
                      - (30 - 4 * floor(this._dummynumber2 / 5))
                      * this._dummynumber2 / 2
                      + (30 - 4 * floor(this._dummynumber2 / 5))
                      * (this._dummynumber2 - (index + 1))), 116
                )
    if save.MenuType == 0.2
        and save.MenuType2TabSelected == 2
        and this._ScrollCircleINFO[33] == 1:
        if save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 0:
            this._dummynumber2 = getFont(106).getTextWidth("1")
                / Engine.SCALE + getFont(33).getTextWidth(str(floor(save.ItemDefinitionsGET[str(this._ScrollCircleINFO[35])].sellPrice
                  * (1 + 20 * AchieveStatus(99 = Golden Obolden!) / 100))))
                  / Engine.SCALE
            graphics.setFont(getFont(106))
            graphics.drawString("1", round(454 - this._dummynumber2 / 2), 388)
            graphics.setFont(getFont(33))
            graphics.drawString(
                str(floor(save.ItemDefinitionsGET[str(this._ScrollCircleINFO[35])].sellPrice
                  * (1 + AchieveStatus(99 = Golden Obolden!) / 100))), round(476
                  - this._dummynumber2 / 2), 402
            )
    elif save.MenuType == 0.2
        and save.MenuType2TabSelected == 3
        and save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 0:
        this._DummyNumber = 0
        for index2 in range(len(this._ScrollCircleINFO[43])):
            this._DummyList3 = this._ScrollCircleINFO[43][index2]
            if this._DummyList3[3] != 0:
                if this._DummyNumber >= 0:
                    this._dummynumber3 = 0
                    this._dummyText2 = ""
                    if "%temp" in str(this._DummyList3[0]):
                        this._dummyText2 = "%"
                        this._dummynumber3 = 2
                    elif "temp" == str(this._DummyList3[0]).charAt(0):
                        this._dummynumber3 = 1
                    graphics.setFont(getFont(109))
                    graphics.drawString("*"
                      + str(this._DummyList3[0]).substring(floor(this._dummynumber3), len(str(this._DummyList3[0])))
                      + ":", 268, 186 + 19 * this._DummyNumber)
                    this._dummynumber3 += graphics.font.getTextWidth("*"
                      + str(this._DummyList3[0]).substring(floor(this._dummynumber3), len(str(this._DummyList3[0])))
                      + ":") / Engine.SCALE
                    graphics.setFont(getFont(33))
                    graphics.drawString("+"
                      + this._DummyList3[3] + this._dummyText2, 268
                      + this._dummynumber3, 185
                      + 19 * this._DummyNumber)
                    this._dummynumber3 += graphics.font.getTextWidth("+"
                      + this._DummyList3[3] + this._dummyText2)
                      / Engine.SCALE
                    graphics.setFont(getFont(107))
                    graphics.drawString("(+"
                      + this._DummyList3[1] + this._dummyText2
                      + ",", 268 + (8 + this._dummynumber3), 185
                      + 19 * this._DummyNumber)
                    this._dummynumber3 += graphics.font.getTextWidth("(+"
                      + this._DummyList3[1] + this._dummyText2
                      + ",") / Engine.SCALE
                    graphics.setFont(getFont(108))
                    graphics.drawString("+"
                      + this._DummyList3[2] + this._dummyText2
                      + ")", 268 + (8 + this._dummynumber3), 185
                      + 19 * this._DummyNumber)
                this._DummyNumber += 1
    if save.MenuType == 0.2
        and save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 0
        and save.MenuType2TabSelected == 2:
        this._DummyText = str(save.ObolEquippedOrder[2][1])
        if StringTools.replace(this._DummyText, ObolRarities_entry2, ObolRarities_entry) != this._DummyText:
            s = StringTools.replace(this._DummyText, ObolRarities_entry2, ObolRarities_entry) not in save.ItemDefinitionsGET
        else:
            s = true
        if s
            and "Blank" != save.ObolEquippedOrder[2][1]
            and "Blank" != save.ObolEquippedOrder[2][2]:
            graphics.setFont(getFont(474))
            graphics.drawString("=", 252, 17)
            graphics.setFont(getFont(74))
            graphics.drawString(
                "$_THIS_OBOL_TYPE_CANNOT_BE_UPGRADED",
                round(430 - graphics.font.getTextWidth("$_THIS_OBOL_TYPE_CANNOT_BE_UPGRADED")
                  / Engine.SCALE / 2), 42
            )
        elif save.ObolEquippedOrder[2][1] != save.ObolEquippedOrder[2][2]
            and "Blank" != save.ObolEquippedOrder[2][1]
            and "Blank" != save.ObolEquippedOrder[2][2]:
            graphics.setFont(getFont(474))
            graphics.drawString("=", 252, 17)
            graphics.setFont(getFont(74))
            graphics.drawString(
                "$_OBOLS_DO_NOT_MATCH",
                round(430 - graphics.font.getTextWidth("$_OBOLS_DO_NOT_MATCH")
                  / Engine.SCALE / 2), 35
            )
            graphics.drawString(
                "*OBOLS_MUST_BE_IDENTICAL_TO_COMBINE",
                round(430 - graphics.font.getTextWidth("*OBOLS_MUST_BE_IDENTICAL_TO_COMBINE")
                  / Engine.SCALE / 2), 49
            )
        else:
            if "Blank" != save.ObolEquippedOrder[2][2]
                and "Blank" != save.ObolEquippedOrder[2][1]:
                s = StringTools.replace(this._DummyText, ObolRarities_entry2, ObolRarities_entry) in save.ItemDefinitionsGET
                    and save.ObolEquippedOrder[2][1] == save.ObolEquippedOrder[2][2]
            else:
                s = false
            if s:
                graphics.setFont(getFont(75))
                graphics.drawString('"', 558, 251)
                if isMouseDown() and IsXYmouseWithinBounds(558, 603, 237, 275) == 1:
                    save.PixelHelperActor[8].ActorEvents_481._GenINFO[82] = 0
                    graphics.setFont(getFont(33))
                    s = save.ItemDefinitionsGET
                    this._dummytext = "COMBINED_OBOL_SHAPE;temp"
                      + StringTools.replace(str(s[StringTools.replace(this._DummyText, ObolRarities_entry2, ObolRarities_entry)].Type), "_OBOL", "")
                    graphics.drawString(
                        this._dummytext, 595
                        - graphics.font.getTextWidth(this._dummytext)
                          / Engine.SCALE, 439
                    )
                graphics.setFont(getFont(474))
                graphics.drawString("=", 252, 17)
                graphics.setFont(getFont(151))
                this._DummyText = str(save.ObolEquippedOrder[2][1])
                this._DummyText = "$_OBOL_COMBINE_SUCCESS_CHANCE_~temp"
                  + round(1 / round(4 + save.ItemDefinitionsGET[this._DummyText].ID)
                  * 100) + "%"
                graphics.drawString(
                    this._DummyText,
                    round(430 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 35
                )
                graphics.setFont(getFont(322))
                this._DummyText = str(save.ObolEquippedOrder[2][1])
                if save.ItemDefinitionsGET[this._DummyText].ID < 2:
                    this._DummyText = "CHANCE_TO_LOSE_AN_OBOL_~temp"
                      + round(1 / round(10 + 10
                      * save.ItemDefinitionsGET[this._DummyText].ID)
                      * 100) + "%"
                else:
                    this._DummyText = "CHANCE_TO_LOSE_AN_OBOL_~_0%"
                graphics.drawString(
                    this._DummyText,
                    round(430 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 50
                )
```

**Uses:** `AchieveStatus`, `IsXYmouseWithinBounds`, `MaxCapacity`, `RunCodeOfTypeXforThingY`, `charAt`, `drawString`, `getTextWidth`, `organizeCoinTXT`, `push`, `setFont`, `substring`  
**Reads:** `CustomLists`, `DummyList`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `Money`, `ObolEquippedOrder`, `PixelHelperActor`, `ShopStock`  

### _event_SkillsInfo

**Inputs:** `e`

**Tables:** `ExpBarHues[*]`, `RANDOlist[51][*]`

```python
if this.wrapper.enabled:
    if (save.MenuType == 1 and save.MenuType2 == 0 or this._ScrollCircleINFO[76] == 1)
        and this._UIinventoryOn[195] == 0
        and save.MenuType2TabSelected > 0
        and save.MenuType2TabSelected < 50:
        for index in range(24): # walks save.Lv0[1..24]
            if save.Lv0[index + 1] > 0:
                this._UIinventory[195 + index] = addImgInst("ClassIcons"
                  + (42 + index) + ".png")
            elif save.Lv0[index + 1] == 0:
                this._UIinventory[195 + index] = addImgInst("ClassIconsNA1.png")
            else:
                this._UIinventory[195 + index] = addImgInst("ClassIconsNA2.png")
            attachImageToActor(this._UIinventory[195
              + index], this.actor, 192 + 58
              * (floor(index / 3) - 4 * floor(index / 12)), 166
              + 47 * (index - 3 * floor(index / 3) + 3 * floor(index / 12)), 1)
            this._UIinventoryOn[195 + index] = 1
    elif (save.MenuType == 1 and save.MenuType2 == 0 or this._ScrollCircleINFO[76] == 1)
        and this._UIinventoryOn[195] == 1
        and save.MenuType2TabSelected > 0
        and save.MenuType2TabSelected < 50:
        if this._MenuType2TabSelectedTEMP != save.MenuType2TabSelected:
            if save.MenuType2TabSelected != 1:
                for index2 in range(24):
                    if this._UIinventoryOn[195 + index2] == 1:
                        removeImage(this._UIinventory[195 + index2])
                        this._UIinventoryOn[195 + index2] = 0
                    if index2 == 0:
                        if save.Lv0[floor(save.MenuType2TabSelected - 2 + 1)] > 0:
                            this._UIinventory[195
                              + index2] = addImgInst("ClassIcons"
                              + (save.MenuType2TabSelected - 2 + 42)
                              + ".png")
                        elif save.Lv0[floor(save.MenuType2TabSelected - 2 + 1)] == 0:
                            this._UIinventory[195
                              + index2] = addImgInst("ClassIconsNA1.png")
                        else:
                            this._UIinventory[195
                              + index2] = addImgInst("ClassIconsNA2.png")
                        attachImageToActor(this._UIinventory[195
                          + index2], this.actor, 192
                          + 58 * (floor(index2 / 3)
                          - 4 * floor(index2 / 12)), 166
                          + 47 * (index2 - 3 * floor(index2 / 3)
                          + 3 * floor(index2 / 12)), 1)
                        this._UIinventoryOn[195 + index2] = 1
                if "temp" != str(CustomLists.RANDOlist[51][floor(save.MenuType2TabSelected - 1)]):
                    this._UIinventory[219] = addImgInst(str(CustomLists.RANDOlist[51][floor(save.MenuType2TabSelected
                      - 1)]))
                else:
                    this._UIinventory[219] = addImgInst("BarY2.png")
                    setFilterForImage(
                        this._UIinventory[219],
                        createHueFilter(CustomLists.ExpBarHues[floor(save.MenuType2TabSelected
                          - 1)])
                    )
                GrowImgInstREAL(
                    this._UIinventory[219], 100
                    * round(
                        180
                        * min(
                            save.Exp0[floor(save.MenuType2TabSelected - 1)]
                            / save.ExpReq0[floor(save.MenuType2TabSelected - 1)], 1
                        )
                    ), 100, 0.2, "None"
                )
                attachImageToActor(this._UIinventory[219], this.actor, 224, 205, 1)
                this._UIinventoryOn[219] = 1
            else:
                if this._UIinventoryOn[219] == 1:
                    removeImage(this._UIinventory[219])
                    this._UIinventoryOn[219] = 0
                for index3 in range(24): # walks save.Lv0[1..24]
                    if this._UIinventoryOn[195 + index3] == 1:
                        removeImage(this._UIinventory[195 + index3])
                        this._UIinventoryOn[195 + index3] = 0
                    if save.Lv0[index3 + 1] > 0:
                        this._UIinventory[195 + index3] = addImgInst("ClassIcons"
                          + (42 + index3) + ".png")
                    elif save.Lv0[index3 + 1] == 0:
                        this._UIinventory[195 + index3] = addImgInst("ClassIconsNA1.png")
                    else:
                        this._UIinventory[195 + index3] = addImgInst("ClassIconsNA2.png")
                    attachImageToActor(this._UIinventory[195
                      + index3], this.actor, 192
                      + 58 * (floor(index3 / 3)
                      - 4 * floor(index3 / 12)), 166
                      + 47 * (index3 - 3 * floor(index3 / 3)
                      + 3 * floor(index3 / 12)), 1)
                    this._UIinventoryOn[195 + index3] = 1
            this._MenuType2TabSelectedTEMP = save.MenuType2TabSelected
    elif (save.MenuType2 != 0 or save.MenuType != 1)
        and this._ScrollCircleINFO[76] != 1
        and this._UIinventoryOn[195] == 1
        or this._UIinventoryOn[195] == 1
        and not (save.MenuType2TabSelected > 0 and save.MenuType2TabSelected < 26):
        for index4 in range(25):
            if this._UIinventoryOn[195 + index4] == 1:
                removeImage(this._UIinventory[195 + index4])
                this._UIinventoryOn[195 + index4] = 0
```

**Uses:** `GrowImgInstREAL`, `addImgInst`  
**Reads:** `CustomLists`, `Exp0`, `ExpReq0`, `Lv0`, `MenuType`, `MenuType2`, `MenuType2TabSelected`  

### _event_SkillsInfo2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `SkillDescriptions[*]`, `SkillDescriptions[*][*]`, `SkillNames[*]`

```python
Exp0_entry = save.Exp0[floor(save.MenuType2TabSelected - 1)]
ExpReq0_entry = save.ExpReq0[floor(save.MenuType2TabSelected - 1)]
if this.wrapper.enabled
    and (save.MenuType == 1 and save.MenuType2 == 0 or this._ScrollCircleINFO[76] == 1)
    and this._UIinventoryOn[195] == 1
    and save.MenuType2TabSelected > 0:
    if save.MenuType2TabSelected == 1:
        graphics.setFont(getFont(33))
        for index in range(24): # walks save.Lv0[1..24]
            if save.Lv0[index + 1] >= 0:
                graphics.drawString(
                    "Lv@"
                    + save.Lv0[index + 1], round(210
                      - graphics.font.getTextWidth("Lv@" + save.Lv0[index + 1])
                      / Engine.SCALE / 2 + 58
                      * (floor(index / 3) - 4 * floor(index / 12))), 198
                      + 47 * (index - 3 * floor(index / 3)
                      + 3 * floor(index / 12))
                )
        graphics.setFont(getFont(101))
        graphics.drawString(")", 238, 451)
        graphics.setFont(getFont(33))
    elif save.MenuType2TabSelected > 1 and save.MenuType2TabSelected < 26:
        graphics.setFont(getFont(101))
        graphics.drawString("(", 375, 168)
        graphics.drawString(">", 222, 204)
        graphics.drawString(">", 404, 204)
        graphics.setFont(getFont(75))
        graphics.drawString("Exp", 192, 207)
        graphics.setFont(getFont(80))
        AdjustImgInst("width", this._UIinventory[219], 100
          * round(180 * min(Exp0_entry / ExpReq0_entry, 1)))
        graphics.drawString(
            NotateNumber(Exp0_entry, "Big")
            + ("/" + NotateNumber(ExpReq0_entry, "Big")),
            round(
                314
                - graphics.font.getTextWidth(
                    NotateNumber(Exp0_entry, "Big") + "/"
                    + NotateNumber(ExpReq0_entry, "Big")
                ) / Engine.SCALE / 2
            ), 207
        )
        graphics.setFont(getFont(33))
        graphics.drawString(
            str(CustomLists.SkillNames[floor(save.MenuType2TabSelected - 2)]), 235, 168
        )
        graphics.drawString(
            "Lv.@"
            + save.Lv0[floor(save.MenuType2TabSelected - 1)], 235, 182
        )
        graphics.setFont(getFont(75))
        for index2 in range(len(CustomLists.SkillDescriptions[floor(save.MenuType2TabSelected - 2)])):
            graphics.drawString(
                str(CustomLists.SkillDescriptions[floor(save.MenuType2TabSelected
                  - 2)][index2]), 196, 235 + 18
                  * index2
            )
```

**Uses:** `AdjustImgInst`, `NotateNumber`, `drawString`, `getTextWidth`, `setFont`  
**Reads:** `CustomLists`, `Exp0`, `ExpReq0`, `Lv0`, `MenuType`, `MenuType2`, `MenuType2TabSelected`  

### _event_StatuesObolCalc

**Inputs:** `graphics`, `t`, `i`

**Tables:** `StatueInfo[*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 3
        and this._UIinventoryOn[171] == 1
        and save.MenuType2TabSelected < 1
        and save.PixelHelperActor[6].ActorEvents_312._GenINFO[117] == 0:
        if RoyalG("SF_unlocked", 0, 0) == 1:
            for index in range(4):
                graphics.setFont(fontorealz("StatueFlairs", round(save.RoyalG[22][floor(index + this._ScrollCircleINFO[1])])))
                this._DummyText = str("NO_FLAIR COMMON_FLAIR GRAND_FLAIR SUPERIOR_FLAIR ELEGANT_FLAIR ILLUSTRIOUS_FLAIR MESMERIZING_FLAIR".split(" ")[floor(save.RoyalG[22][floor(index
                  + this._ScrollCircleINFO[1])])])
                graphics.drawString(
                    this._DummyText,
                    round(207 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 137
                      + 63 * index
                )
                graphics.drawString(
                    "吃",
                    round(187 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 - 6), 134
                      + 63 * index
                )
                graphics.drawString(
                    "吃",
                    round(graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + 213), 134
                      + 63 * index
                )
                graphics.setFont(getFont(109))
                if save.RoyalG[22][floor(index + this._ScrollCircleINFO[1])] == 0:
                    this._DummyText = "No_flair_means_no_bonus..."
                else:
                    this._DummyText = "*" + StringTools.replace(str(NotateNumber(1
                      + RoyalG("SF_bonus", round(index + this._ScrollCircleINFO[1]), 0)
                      / 100, "MultiplierInfo")), "#", "")
                      + "x_" + CustomLists.StatueInfo[floor(index
                      + this._ScrollCircleINFO[1])][0]
                      + "_Statue_EXP"
                graphics.drawString(
                    this._DummyText,
                    round(207 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 157
                      + 63 * index
                )
                if save.RoyalG[22][floor(index + this._ScrollCircleINFO[1])] < RoyalG("SF_maxLV", 0, 0):
                    this._dummynumber2 = RoyalG("SF_weOwn", index
                      + this._ScrollCircleINFO[1], 0)
                    this._dummynumber3 = RoyalG("SF_costo", index
                      + this._ScrollCircleINFO[1], 0)
                    graphics.setFont(getFont(784))
                    graphics.drawString(":", 97, 172 + 63 * index)
                    if isMouseDown()
                        and IsXYmouseWithinBounds(220, 320, 162 + 63 * index, 197 + 63 * index) == 1
                        or this._dummynumber2 < this._dummynumber3:
                        this._DummyText = ">"
                    else:
                        this._DummyText = "`"
                    graphics.drawString(this._DummyText, 236, 170 + 63 * index)
                    graphics.setFont(getFont(137))
                    if this._dummynumber2 < this._dummynumber3:
                        graphics.setFont(getFont(315))
                    this._DummyText = if this._dummynumber3 < 100000
                        then "Cost:" + CommaNotation(this._dummynumber2)
                          + "/" + CommaNotation(this._dummynumber3)
                        else "Cost:" + NotateNumber(this._dummynumber2, "Big")
                          + "/" + NotateNumber(this._dummynumber3, "Big")
                    graphics.drawString(
                        this._DummyText,
                        round(167 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 176
                          + 63 * index
                    )
        for i in range(4):
            RoyalG_entry = round(save.RoyalG[22][floor(i + this._ScrollCircleINFO[1])])
            StatueLevels_entry = round(save.StatueLevels[floor(i
              + this._ScrollCircleINFO[1])][0])
            if save.StatueLevels[floor(i + this._ScrollCircleINFO[1])][0] != 0:
                if save.RoyalG[22][floor(i + this._ScrollCircleINFO[1])] >= 1:
                    graphics.setFont(fontorealz("StatueFlairs", RoyalG_entry))
                    this._DummyText = str(this._StatueNames[floor(2
                      * (i + this._ScrollCircleINFO[1]))])
                    if graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 77:
                        fontorealz("StatueFlairs", RoyalG_entry).set_letterSpacing(-1)
                    if graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 77:
                        fontorealz("StatueFlairs", RoyalG_entry).set_letterSpacing(-2)
                    graphics.drawString(this._DummyText, 397, 144 + 59 * i)
                    fontorealz("StatueFlairs", RoyalG_entry).set_letterSpacing(0)
                    graphics.drawString("吃", 534, 141 + 59 * i)
                    graphics.drawString(
                        "LV."
                        + StatueLevels_entry, round(
                            533
                            - getFont(95).getTextWidth("LV." + StatueLevels_entry)
                              / Engine.SCALE
                        ), 144 + 59 * i
                    )
                else:
                    graphics.setFont(getFont(95))
                    this._DummyText = str(this._StatueNames[floor(2
                      * (i + this._ScrollCircleINFO[1]))])
                    if graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 77:
                        getFont(95).set_letterSpacing(-1)
                    graphics.drawString(this._DummyText, 398, 142 + 59 * i)
                    graphics.drawString(
                        "(LV." + StatueLevels_entry
                        + ")", 545 - getFont(95).getTextWidth("(LV."
                          + StatueLevels_entry + ")")
                          / Engine.SCALE, 142 + 59
                          * i
                    )
                    getFont(95).set_letterSpacing(0)
                graphics.setFont(getFont(33))
                if ArbitraryCode("StatueBonusGiven" + (i + this._ScrollCircleINFO[1])) >= 1000000:
                    this._DummyText = "+" + NotateNumber(ArbitraryCode("StatueBonusGiven"
                      + (i + this._ScrollCircleINFO[1])), "Big")
                      + this._StatueNames[floor(2
                      * (i + this._ScrollCircleINFO[1])
                      + 1)]
                elif ArbitraryCode("StatueBonusGiven" + (i + this._ScrollCircleINFO[1])) >= 100000:
                    this._DummyText = "+" + floor(0.001
                      * ArbitraryCode("StatueBonusGiven"
                      + (i + this._ScrollCircleINFO[1])))
                      + "K" + this._StatueNames[floor(2
                      * (i + this._ScrollCircleINFO[1])
                      + 1)]
                elif ArbitraryCode("StatueBonusGiven" + (i + this._ScrollCircleINFO[1])) >= 10000:
                    this._DummyText = "+" + floor(0.01
                      * ArbitraryCode("StatueBonusGiven"
                      + (i + this._ScrollCircleINFO[1])))
                      / 10 + "K" + this._StatueNames[floor(2
                      * (i + this._ScrollCircleINFO[1])
                      + 1)]
                elif ArbitraryCode("StatueBonusGiven" + (i + this._ScrollCircleINFO[1])) >= 100:
                    this._DummyText = "+" + floor(ArbitraryCode("StatueBonusGiven"
                      + (i + this._ScrollCircleINFO[1])))
                      + this._StatueNames[floor(2
                      * (i + this._ScrollCircleINFO[1])
                      + 1)]
                else:
                    this._DummyText = "+" + floor(10
                      * ArbitraryCode("StatueBonusGiven"
                      + (i + this._ScrollCircleINFO[1])))
                      / 10 + this._StatueNames[floor(2
                      * (i + this._ScrollCircleINFO[1])
                      + 1)]
                if graphics.font.getTextWidth(this._DummyText) / Engine.SCALE > 155:
                    getFont(33).set_letterSpacing(-1)
                graphics.drawString(this._DummyText, 398, 161 + 59 * i)
                getFont(33).set_letterSpacing(0)
                this._DummyText = NotateNumber(save.StatueLevels[floor(i
                  + this._ScrollCircleINFO[1])][1], "Big")
                  + "/" + NotateNumber(ArbitraryCode("StatueExpReq"
                  + (i + this._ScrollCircleINFO[1])), "Big")
                graphics.setFont(getFont(80))
                graphics.drawString(
                    this._DummyText,
                    round(470 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 180
                      + 59 * i
                )
            else:
                graphics.setFont(getFont(95))
                graphics.drawString("???", 398, 142 + 59 * i)
    if this._ScrollCircleINFO[46] == 1:
        this._ScrollCircleINFO[46] = 0
        this._DummyList = []
        this._DummyList3 = []
        this._DummyList2 = []
        this._DummyList2.push("Weapon_Power")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Mining_Power")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Choppin_Power")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Fishing_Power")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Catching_Power")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Trapping_Power")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Worship_Power")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("FILLERlol")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("STR")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("AGI")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("WIS")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("LUK")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Defence")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        this._DummyList2 = []
        this._DummyList2.push("Reach")
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList3.push(this._DummyList2[0])
        this._DummyList.push(this._DummyList2)
        for index2 in range(2):
            this._DummyRepeatIndex = index2
            graphics = 0
            while graphics < len(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)]):
                s = e++
                if "ObolLocked" != str(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][s]).substring(0, 10)
                    and "Blank" != save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][s]:
                    this._DummyRepeatIndex2 = s
                    save.DummyText = str(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][s])
                    temp = save.ObolEquippedMap
                    save.DummyMap = temp[floor(this._DummyRepeatIndex)][s]
                    for r in range(9):
                        this._DummyList2 = []
                        this._DummyText = str(this._ItemStatsDisplayOrder[r + 2])
                        temp = save.DummyMap
                        if this._DummyText in save.DummyMap and r < 7:
                            this._DummyList2.push(this._DummyText)
                            temp = this._DummyList2
                            o = save.ItemDefinitionsGET
                            temp.push(
                                o[save.DummyText][this._DummyText]
                                + save.DummyMap[this._DummyText]
                            )
                        elif r < 7:
                            this._DummyList2.push(this._DummyText)
                            temp = this._DummyList2
                            o = save.ItemDefinitionsGET
                            temp.push(o[save.DummyText][this._DummyText])
                        else:
                            temp = save.ItemDefinitionsGET
                            o = save.DummyText
                            if "0" != temp[o][this._DummyText]:
                                temp = save.DummyMap
                                o = StringTools.replace(this._DummyText, "txt", "val")
                                if o in save.DummyMap:
                                    temp = this._DummyList2
                                    o = save.ItemDefinitionsGET
                                    temp.push(o[save.DummyText][this._DummyText])
                                    temp = this._DummyList2
                                    o = save.ItemDefinitionsGET
                                    o = o[save.DummyText]
                                    o = o[StringTools.replace(this._DummyText, "txt", "val")]
                                    temp.push(o + save.DummyMap[StringTools.replace(this._DummyText, "txt", "val")])
                                else:
                                    temp = this._DummyList2
                                    o = save.ItemDefinitionsGET
                                    temp.push(o[save.DummyText][this._DummyText])
                                    temp = this._DummyList2
                                    o = save.ItemDefinitionsGET
                                    o = o[save.DummyText]
                                    temp.push(o[StringTools.replace(this._DummyText, "txt", "val")])
                            else:
                                this._DummyList2.push("NULL")
                                this._DummyList2.push(0)
                        if r == 0:
                            if "Mining" not in save.DummyText:
                                temp = save.ItemDefinitionsGET
                                temp = "PICKAXE" == temp[save.DummyText].Type
                            else:
                                temp = true
                        else:
                            temp = false
                        if temp:
                            this._DummyList2[0] = "Mining_Power"
                        else:
                            if r == 0:
                                if "Choppin" not in save.DummyText:
                                    temp = save.ItemDefinitionsGET
                                    temp = "HATCHET" == temp[save.DummyText].Type
                                else:
                                    temp = true
                            else:
                                temp = false
                            if temp:
                                this._DummyList2[0] = "Choppin_Power"
                            else:
                                if r == 0:
                                    if "Fishing" not in save.DummyText:
                                        temp = save.ItemDefinitionsGET
                                        temp = "HATCHET" == temp[save.DummyText].Type
                                    else:
                                        temp = true
                                else:
                                    temp = false
                                if temp:
                                    this._DummyList2[0] = "Fishing_Power"
                                else:
                                    if r == 0:
                                        if "Catching" not in save.DummyText:
                                            temp = save.ItemDefinitionsGET
                                            temp = "HATCHET" == temp[save.DummyText].Type
                                        else:
                                            temp = true
                                    else:
                                        temp = false
                                    if temp:
                                        this._DummyList2[0] = "Catching_Power"
                                    else:
                                        if r == 0:
                                            if "Trapping" not in save.DummyText:
                                                temp = save.ItemDefinitionsGET
                                                temp = "HATCHET" == temp[save.DummyText].Type
                                            else:
                                                temp = true
                                        else:
                                            temp = false
                                        if temp:
                                            this._DummyList2[0] = "Trapping_Power"
                                        else:
                                            if r == 0:
                                                if "Worship" not in save.DummyText:
                                                    r = save.ItemDefinitionsGET
                                                    r = "HATCHET" == r[save.DummyText].Type
                                                else:
                                                    r = true
                                            else:
                                                r = false
                                            if r:
                                                this._DummyList2[0] = "Worship_Power"
                        if this._DummyList2[1] > 0:
                            if this._DummyList2[0] in this._DummyList3:
                                this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][floor(this._DummyRepeatIndex
                                  + 1)] += this._DummyList2[1]
                            else:
                                this._DummyList3.push(this._DummyList2[0])
                                this._DummyList2.push(this._DummyList2[1])
                                this._DummyList2[floor(2 - this._DummyRepeatIndex)] = 0
                                this._DummyList2[3] = 0
                                this._DummyList.push(this._DummyList2)
                            this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][3] = this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][1]
                              + this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][2]
        this._ScrollCircleINFO[43] = this._DummyList
```

**Uses:** `ArbitraryCode`, `CommaNotation`, `IsXYmouseWithinBounds`, `NotateNumber`, `RoyalG`, `drawString`, `fontorealz`, `getTextWidth`, `indexOf`, `push`, `setFont`, `set_letterSpacing`, `split`, `substring`  
**Reads:** `CustomLists`, `DummyMap`, `DummyText`, `ItemDefinitionsGET`, `MenuType2`, `MenuType2TabSelected`, `ObolEquippedMap`, `ObolEquippedOrder`, `PixelHelperActor`, `RoyalG`, `StatueLevels`  

### _event_StatuesTabs

**Tables:** `StatueInfo[*][4]`

```python
if this.wrapper.enabled and save.MenuType == 1 and save.MenuType2 == 3:
    if getMouseY() > 70
        and getMouseY() < 128
        and getMouseX() > 430
        and getMouseX() < 605:
        this._dummynumber = floor((getMouseX() - 430) / 60)
        this._MenuType2TabPage = this._dummynumber
        if this._dummynumber == 0:
            clearFiltersForImage(this._UIinventory[127])
        else:
            setFilterForImage(
                this._UIinventory[127],
                createBrightnessFilter(-30)
            )
        if this._dummynumber == 1:
            clearFiltersForImage(this._UIinventory[128])
        else:
            setFilterForImage(
                this._UIinventory[128],
                createBrightnessFilter(-30)
            )
        if this._dummynumber == 2:
            clearFiltersForImage(this._UIinventory[129])
        else:
            setFilterForImage(
                this._UIinventory[129],
                createBrightnessFilter(-30)
            )
    for index in range(4):
        if IsXYmouseWithinBounds(220, 320, 162 + 63 * index, 197 + 63 * index) == 1
            and save.RoyalG[22][floor(index + this._ScrollCircleINFO[1])] < RoyalG("SF_maxLV", 0, 0):
            this._dummynumber2 = RoyalG("SF_weOwn", index
              + this._ScrollCircleINFO[1], 0)
            this._dummynumber3 = RoyalG("SF_costo", index
              + this._ScrollCircleINFO[1], 0)
            if this._dummynumber2 >= this._dummynumber3:
                removeitems(
                    "RGshard"
                    + CustomLists.StatueInfo[floor(index
                      + this._ScrollCircleINFO[1])][4], this._dummynumber3, "InventoryStorage"
                )
                save.RoyalG[22][floor(index
                  + this._ScrollCircleINFO[1])] = round(save.RoyalG[22][floor(index
                  + this._ScrollCircleINFO[1])]
                  + 1)
                save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
```

**Uses:** `IsXYmouseWithinBounds`, `RoyalG`, `removeitems`, `shout`  
**Reads:** `CustomLists`, `MenuType`, `MenuType2`, `PixelHelperActor`, `RoyalG`  

### _event_TALENTS

**Inputs:** `e`

**Tables:** `TalentDescriptions[*][3][0]`, `TalentOrder[*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 2 and this._UIinventoryOn[60] == 0:
        this._ScrollCircleINFO[76] = 1
        attachImageToActor(this._UIinventory[366], this.actor, 518, 249, 1)
        this._UIinventoryOn[366] = 1
        attachImageToActor(this._UIinventory[382], this.actor, 518, 189, 1)
        this._UIinventoryOn[382] = 1
        if Thingies("SuperTalentPTS_unlockedstatus", 0, 0) == 0:
            this._UIinventory[382].set_alpha(0)
        else:
            this._UIinventory[382].set_alpha(1)
        attachImageToActor(this._UIinventory[60], this.actor, 579, 21, 1)
        this._UIinventoryOn[60] = 1
        this._UISmithing[56] = addImgInst("UItalAz2.png")
        attachImageToActor(this._UISmithing[56], this.actor, 518, 381, 1)
        this._UISmithingOn[56] = 1
        this._DummyList = ReturnClasses(this._UserInputto)
        if this._TabIndex0to5 == 5:
            this._dummytext = "SPECIALS_" + abs(save.SkillTabSelected - 1)
            this._UIinventory[125] = addImgInst("ClassIcons0.png")
            this._UIinventory[126] = addImgInst("ClassIcons0.png")
        else:
            this._dummytext = str(this._ClassNames[floor(ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)])])
            this._UIinventory[125] = addImgInst("ClassIcons"
              + this._DummyList[floor(this._TabIndex0to5)]
              + ".png")
            this._UIinventory[126] = addImgInst("ClassIcons"
              + this._DummyList[floor(this._TabIndex0to5)]
              + ".png")
        this._DummyNumber = round(760 - 8 * len(str(this._dummytext)) / 2)
        attachImageToActor(this._UIinventory[125], this.actor, floor(this._DummyNumber
          - 36), 363, 1)
        this._UIinventoryOn[125] = 1
        this._DummyNumber = round(813 + 8 * len(str(this._dummytext)) / 2)
        AdjustImgInst("width", this._UIinventory[126], -100)
        attachImageToActor(this._UIinventory[126], this.actor, floor(this._DummyNumber), 363, 1)
        this._UIinventoryOn[126] = 1
        for t in range(6):
            attachImageToActor(this._UIinventory[61
              + t], this.actor, 594 + 60
              * t, 80, 1)
            this._UIinventoryOn[61 + t] = 1
            if t < len(this._DummyList) or t == 5:
                if save.SkillTabSelected not in this._DummyList
                    and save.SkillTabSelected > 0:
                    save.SkillTabSelected = this._DummyList[0]
                if this._DummyList[t] == save.SkillTabSelected
                    or save.SkillTabSelected <= 0
                    and t == 5:
                    clearFiltersForImage(this._UIinventory[t + 61])
                else:
                    setFilterForImage(
                        this._UIinventory[t + 61],
                        createBrightnessFilter(-30)
                    )
        for t in range(15):
            if this._UIinventoryOn[67 + t] == 0:
                if save.SkillTabSelected <= 0:
                    if t < 14 and t != 10:
                        if save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(t - floor(t / 10) + 615 + 13 * (0 - save.SkillTabSelected))])] != -1:
                            this._UIinventory[67 + t] = addImgInst("UISkillIcon"
                              + CustomLists.TalentOrder[floor(t
                              - floor(t / 10) + 615
                              + 13 * (0 - save.SkillTabSelected))]
                              + ".png")
                        else:
                            this._UIinventory[67 + t] = addImgInst("UISkillIconLocke.png")
                    else:
                        this._UIinventory[67 + t] = if t == 10
                            then addImgInst("UISkillIconLEFT.png")
                            else addImgInst("UISkillIconRIGHT.png")
                elif save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(t + 15 * (save.SkillTabSelected - 1))])] != -1:
                    this._UIinventory[67 + t] = addImgInst("UISkillIcon"
                      + CustomLists.TalentOrder[floor(t
                      + 15 * (save.SkillTabSelected - 1))]
                      + ".png")
                else:
                    this._UIinventory[67 + t] = addImgInst("UISkillIconLocke.png")
                clearFiltersForImage(this._UIinventory[t + 67])
                attachImageToActor(this._UIinventory[67
                  + t], this.actor, 614 + 63
                  * (t - 5 * floor(t / 5)), 147
                  + 72 * floor(t / 5), 1)
                this._UIinventoryOn[67 + t] = 1
        this._AvailablePoints = []
        this._AvailablePoints = TotalTalentPoints(this._SpentPoints)
    elif save.MenuType == 2 and this._UIinventoryOn[60] == 1:
        if this._ScrollCircleINFO[83] > 0
            and this._ScrollCircleINFO[84] >= 0
            and save.SkillLevels[floor(this._ScrollCircleINFO[84])] >= 1:
            this._ScrollCircleINFO[83] -= 1
            if this._ScrollCircleINFO[83] <= 0
                and Summoning("VaultUpgBonus", 51, 0) >= 1:
                if Windwalker("CompassTempest", 0, 0) == 0:
                    if ArcaneType("TesseractArcanist", 0, 0) == 0:
                        if save.OptionsListAccount[348] < Summoning("VaultUpgBonus", 51, 0):
                            save.OptionsListAccount[348] = round(save.OptionsListAccount[348]
                              + 1)
                            this._AvailablePoints[floor(this._TabIndex0to5)] += save.SkillLevels[floor(this._ScrollCircleINFO[84])]
                            this._SpentPoints[floor(this._TabIndex0to5)] -= save.SkillLevels[floor(this._ScrollCircleINFO[84])]
                            save.SkillLevels[floor(this._ScrollCircleINFO[84])] = 0
                            if this._ScrollCircleINFO[84] in save.Spelunk[round(20 + (save.GetPlayersUsernames.indexOf(save.UserInfo[0]) + 12 * save.PlayerStuff[1]))]:
                                save.Spelunk[round(20
                                  + (save.GetPlayersUsernames.indexOf(save.UserInfo[0])
                                  + 12 * save.PlayerStuff[1]))][save.Spelunk[round(20
                                  + (save.GetPlayersUsernames.indexOf(save.UserInfo[0])
                                  + 12 * save.PlayerStuff[1]))].indexOf(this._ScrollCircleINFO[84])] = -1
                            for index in range(len(save.AttackLoadout)):
                                save.DummyNumber = index
                                for index2 in range(6):
                                    if str(this._ScrollCircleINFO[84]) == str(save.AttackLoadout[floor(save.DummyNumber)][index2]):
                                        save.AttackLoadout[floor(save.DummyNumber)][index2] = "Null"
                        else:
                            save.DummyText3 = "KillDialogueEarly"
                            save.DummyNumber = 7
                            save.DummyText = str(DialogueETC("Lava_Flame2", "That's_all_the_talent_resetting_you_can_do_today!", getScreenX()
                              + randomInt(20, 100), getScreenY()
                              + randomInt(50, 100)))
                    else:
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 7
                        save.DummyText = str(DialogueETC("Lava_Flame2", "No_resetting_while_in_Arcanist_Form!", getScreenX()
                          + randomInt(20, 100), getScreenY()
                          + randomInt(50, 100)))
                else:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    save.DummyText = str(DialogueETC("Lava_Flame2", "No_resetting_while_in_Tempest_Form!", getScreenX()
                      + randomInt(20, 100), getScreenY()
                      + randomInt(50, 100)))
        if this._ScrollCircleINFO[79] != -1:
            this._ScrollCircleINFO[80] -= 0.035
            setYForImage(
                this._UIinventory[floor(67 + this._ScrollCircleINFO[79])],
                round(147 + 72 * floor(this._ScrollCircleINFO[79] / 5)
                  - 6 * Math.sin(3.1415926535897003 * this._ScrollCircleINFO[80]))
            )
            if this._ScrollCircleINFO[80] <= 0:
                this._ScrollCircleINFO[79] = -1
            this._DummyNumber = len(this._ScrollCircleINFO[81])
            for index3 in range(floor(this._DummyNumber)):
                this._dummynumber2 = this._DummyNumber - (index3 + 1)
                this._ScrollCircleINFO[81][floor(this._dummynumber2)][1] += 0.036
                if this._ScrollCircleINFO[81][floor(this._dummynumber2)][1] >= 1:
                    this._ScrollCircleINFO[81].splice(floor(this._dummynumber2), 1)
        if this._UserInputto != this._ListofNumbersQuantity[17]:
            this._ListofNumbersQuantity[17] = this._UserInputto
            this._DummyList = ReturnClasses(this._UserInputto)
            for t in range(5):
                if this._UIinventoryOn[61 + t] == 1:
                    removeImage(this._UIinventory[61 + t])
                this._UIinventory[61 + t] = if t < len(this._DummyList)
                    then addImgInst("UISkillTabs" + this._DummyList[t] + ".png")
                    else addImgInst("Blank.png")
                attachImageToActor(this._UIinventory[61
                  + t], this.actor, 594 + 60
                  * t, 80, 1)
                this._UIinventoryOn[61 + t] = 1
            e = 0
            while e < 6:
                t = e
                e += 1
                if t < len(this._DummyList) or t == 5:
                    if save.SkillTabSelected not in this._DummyList
                        and save.SkillTabSelected > 0:
                        save.SkillTabSelected = this._DummyList[0]
                    if this._DummyList[t] == save.SkillTabSelected
                        or save.SkillTabSelected <= 0
                        and t == 5:
                        clearFiltersForImage(this._UIinventory[t + 61])
                    else:
                        setFilterForImage(
                            this._UIinventory[t + 61],
                            createBrightnessFilter(-30)
                        )
        if this._SkillTabSelectedd != save.SkillTabSelected:
            this._ScrollCircleINFO[79] = -1
            this._SpentPoints = []
            for t in range(6):
                this._DummyRepeatIndex = t
                if t < 5:
                    if len(this._DummyList) > t:
                        this._dummynumber = 0
                        for index4 in range(15):
                            this._dummynumber += save.SkillLevels[floor(CustomLists.TalentOrder[floor(index4
                              + 15 * (this._DummyList[floor(this._DummyRepeatIndex)] - 1))])]
                        this._SpentPoints.push(max(0, this._dummynumber))
                    else:
                        this._SpentPoints.push(0)
                else:
                    this._dummynumber = 0
                    for index5 in range(65): # walks save.SkillLevels[615..679]
                        this._dummynumber += save.SkillLevels[index5 + 615]
                    this._SpentPoints.push(this._dummynumber)
            this._AvailablePoints = []
            this._AvailablePoints = TotalTalentPoints(this._SpentPoints)
            this._SkillTabSelectedd = save.SkillTabSelected
            for t in range(15):
                if this._UIinventoryOn[67 + t] == 1:
                    removeImage(this._UIinventory[67 + t])
                if save.SkillTabSelected <= 0:
                    UnlockHint(0, 16)
                    if t < 14 and t != 10:
                        if save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(t - floor(t / 10) + 615 + 13 * (0 - save.SkillTabSelected))])] != -1:
                            this._UIinventory[67 + t] = addImgInst("UISkillIcon"
                              + CustomLists.TalentOrder[floor(t
                              - floor(t / 10) + 615
                              + 13 * (0 - save.SkillTabSelected))]
                              + ".png")
                        else:
                            this._UIinventory[67 + t] = addImgInst("UISkillIconLocke.png")
                    else:
                        this._UIinventory[67 + t] = if t == 10
                            then addImgInst("UISkillIconLEFT.png")
                            else addImgInst("UISkillIconRIGHT.png")
                elif save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(t + 15 * (save.SkillTabSelected - 1))])] != -1:
                    this._UIinventory[67 + t] = addImgInst("UISkillIcon"
                      + CustomLists.TalentOrder[floor(t
                      + 15 * (save.SkillTabSelected - 1))]
                      + ".png")
                else:
                    this._UIinventory[67 + t] = addImgInst("UISkillIconLocke.png")
                attachImageToActor(this._UIinventory[67
                  + t], this.actor, 614 + 63
                  * (t - 5 * floor(t / 5)), 147
                  + 72 * floor(t / 5), 1)
                this._UIinventoryOn[67 + t] = 1
                setOrderForImage(
                    this._UIinventory[67 + t],
                    getOrderForImage(this._UIinventory[82 + t]) - 1
                )
            if save.MenuType2 == 7:
                for index6 in range(15):
                    clearFiltersForImage(this._UIinventory[index6 + 67])
                    if save.SkillTabSelected <= 0:
                        this._DummyNumber = CustomLists.TalentOrder[floor(index6
                          - floor(index6 / 10) + 615
                          + 13 * (0 - save.SkillTabSelected))]
                    else:
                        this._DummyNumber = CustomLists.TalentOrder[floor(index6
                          + 15 * (save.SkillTabSelected - 1))]
                    if not (save.SkillTabSelected <= 0)
                        or index6 - floor(index6 / 10) < 13:
                        if save.SkillLevelsMAX[floor(this._DummyNumber)] == -1
                            or CustomLists.TalentDescriptions[floor(this._DummyNumber)][3][0] == 0:
                            setFilterForImage(
                                this._UIinventory[index6 + 67],
                                createBrightnessFilter(-29)
                            )
                        else:
                            setFilterForImage(
                                this._UIinventory[index6 + 67],
                                createBrightnessFilter(10)
                            )
                if save.SkillTabSelected <= 0:
                    clearFiltersForImage(this._UIinventory[77])
                    clearFiltersForImage(this._UIinventory[81])
            if this._UIinventoryOn[125] == 1:
                removeImage(this._UIinventory[125])
                this._UIinventoryOn[125] = 0
                removeImage(this._UIinventory[126])
                this._UIinventoryOn[126] = 0
            this._DummyList = ReturnClasses(this._UserInputto)
            if this._TabIndex0to5 == 5:
                this._dummytext = "SPECIALS_" + abs(save.SkillTabSelected - 1)
                this._UIinventory[125] = addImgInst("ClassIcons0.png")
                this._UIinventory[126] = addImgInst("ClassIcons0.png")
            else:
                this._dummytext = str(this._ClassNames[floor(ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)])])
                this._UIinventory[125] = addImgInst("ClassIcons"
                  + this._DummyList[floor(this._TabIndex0to5)]
                  + ".png")
                this._UIinventory[126] = addImgInst("ClassIcons"
                  + this._DummyList[floor(this._TabIndex0to5)]
                  + ".png")
            this._DummyNumber = round(760 - 8 * len(str(this._dummytext)) / 2)
            attachImageToActor(this._UIinventory[125], this.actor, floor(this._DummyNumber
              - 36), 363, 1)
            this._UIinventoryOn[125] = 1
            this._DummyNumber = round(813 + 8 * len(str(this._dummytext)) / 2)
            AdjustImgInst("width", this._UIinventory[126], -100)
            attachImageToActor(this._UIinventory[126], this.actor, floor(this._DummyNumber), 363, 1)
            this._UIinventoryOn[126] = 1
        if save.MenuType2 != 7
            and this._SkillIconSelected != -1
            and "1" == CustomLists.TalentDescriptions[floor(CustomLists.TalentOrder[floor(this._SkillIconSelected)])][3][0]:
            this._DummyNumber = 0
            if save.SkillLevels[floor(this._SkillIconSelected)] >= 1:
                this._DummyNumber = 1
                for index7 in range(len(save.AttackLoadout)):
                    this._dummynumber2 = index7
                    if this._SkillIconSelected in save.AttackLoadout[floor(this._dummynumber2)]:
                        this._DummyNumber = 0
            this._ScrollCircleINFO[85] -= 1
            if this._DummyNumber == 1 and this._ScrollCircleINFO[85] < 0:
                this._ScrollCircleINFO[85] = 70
                save.DummyPixelType = 0
                save.DummyNumber = 270
                save.DummyNumber2 = 0
                save.DummyText = "Randomsize"
                save.DummyText2 = "Pflg"
                save.DummyText3 = "VVslow"
                createRecycledActor(
                    getActorType(119), 516
                    + getScreenX(), 379
                    + getScreenY(), 0
                )
                save.DummyText3 = "none"
                PlaySound("aDing2")
        if this._SkillIconSelected != this._SkillIconSelectedFILLER:
            this._SkillIconSelectedFILLER = this._SkillIconSelected
            if this._SkillIconSelected != -1:
                if this._UIinventoryOn[125] == 1:
                    removeImage(this._UIinventory[125])
                    this._UIinventoryOn[125] = 0
                    removeImage(this._UIinventory[126])
                    this._UIinventoryOn[126] = 0
            else:
                if this._UIinventoryOn[125] == 1:
                    removeImage(this._UIinventory[125])
                    this._UIinventoryOn[125] = 0
                    removeImage(this._UIinventory[126])
                    this._UIinventoryOn[126] = 0
                this._DummyList = ReturnClasses(this._UserInputto)
                if this._TabIndex0to5 == 5:
                    this._dummytext = "SPECIALS_" + abs(save.SkillTabSelected - 1)
                    this._UIinventory[125] = addImgInst("ClassIcons0.png")
                    this._UIinventory[126] = addImgInst("ClassIcons0.png")
                else:
                    this._dummytext = str(this._ClassNames[floor(ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)])])
                    this._UIinventory[125] = addImgInst("ClassIcons"
                      + this._DummyList[floor(this._TabIndex0to5)]
                      + ".png")
                    this._UIinventory[126] = addImgInst("ClassIcons"
                      + this._DummyList[floor(this._TabIndex0to5)]
                      + ".png")
                this._DummyNumber = round(760 - 8 * len(str(this._dummytext)) / 2)
                attachImageToActor(this._UIinventory[125], this.actor, floor(this._DummyNumber
                  - 36), 363, 1)
                this._UIinventoryOn[125] = 1
                this._DummyNumber = round(813 + 8 * len(str(this._dummytext)) / 2)
                AdjustImgInst("width", this._UIinventory[126], -100)
                attachImageToActor(this._UIinventory[126], this.actor, floor(this._DummyNumber), 363, 1)
                this._UIinventoryOn[126] = 1
            if this._AvailablePoints[floor(this._TabIndex0to5)] > 0.5
                and save.SkillLevels[floor(this._SkillIconSelected)] < save.SkillLevelsMAX[floor(this._SkillIconSelected)]:
                clearFiltersForImage(this._UIinventory[97])
            else:
                setFilterForImage(
                    this._UIinventory[97],
                    createSaturationFilter(0)
                )
            if this._UIinventoryOn[98] == 1:
                removeImage(this._UIinventory[98])
                this._UIinventoryOn[98] = 0
            if this._UIinventoryOn[97] == 1:
                removeImage(this._UIinventory[97])
                this._UIinventoryOn[97] = 0
            if this._SkillIconSelected != -1:
                this._UIinventory[98] = addImgInst("UISkillIcon"
                  + this._SkillIconSelected
                  + ".png")
                attachImageToActor(this._UIinventory[98], this.actor, 605, 375, 1)
                this._UIinventoryOn[98] = 1
                attachImageToActor(this._UIinventory[97], this.actor, 876, 370, 1)
                this._UIinventoryOn[97] = 1
    elif save.MenuType != 2 and this._UIinventoryOn[60] == 1:
        this._ScrollCircleINFO[76] = 0
        removeImage(this._UIinventory[60])
        this._UIinventoryOn[60] = 0
        if this._UIinventoryOn[366] == 1:
            removeImage(this._UIinventory[366])
            this._UIinventoryOn[366] = 0
        if this._UIinventoryOn[382] == 1:
            removeImage(this._UIinventory[382])
            this._UIinventoryOn[382] = 0
        if this._UIinventoryOn[61] == 1:
            removeImage(this._UIinventory[61])
            this._UIinventoryOn[61] = 0
        if this._UIinventoryOn[62] == 1:
            removeImage(this._UIinventory[62])
            this._UIinventoryOn[62] = 0
        if this._UIinventoryOn[63] == 1:
            removeImage(this._UIinventory[63])
            this._UIinventoryOn[63] = 0
        if this._UIinventoryOn[64] == 1:
            removeImage(this._UIinventory[64])
            this._UIinventoryOn[64] = 0
        if this._UIinventoryOn[65] == 1:
            removeImage(this._UIinventory[65])
            this._UIinventoryOn[65] = 0
        if this._UIinventoryOn[66] == 1:
            removeImage(this._UIinventory[66])
            this._UIinventoryOn[66] = 0
        for t in range(15):
            if this._UIinventoryOn[110 + t] == 1:
                s = 0
                i = this._UIinventory[110 + t]
                while s < len(i):
                    r = i[s]
                    s += 1
                    removeImage(r)
                this._UIinventoryOn[110 + t] = 0
        for t in range(15):
            if this._UIinventoryOn[67 + t] == 1:
                removeImage(this._UIinventory[t + 67])
                this._UIinventoryOn[67 + t] = 0
        if this._UIinventoryOn[98] == 1:
            removeImage(this._UIinventory[98])
            this._UIinventoryOn[98] = 0
        if this._UIinventoryOn[97] == 1:
            removeImage(this._UIinventory[97])
            this._UIinventoryOn[97] = 0
        if this._UIinventoryOn[125] == 1:
            removeImage(this._UIinventory[125])
            this._UIinventoryOn[125] = 0
            removeImage(this._UIinventory[126])
            this._UIinventoryOn[126] = 0
        if this._UISmithingOn[56] == 1:
            removeImage(this._UISmithing[56])
            this._UISmithingOn[56] = 0
        this._SkillIconSelectedFILLER = -1
        this._SkillIconSelected = -1
```

**Uses:** `AdjustImgInst`, `ArcaneType`, `DialogueETC`, `PlaySound`, `ReturnClasses`, `Summoning`, `Thingies`, `TotalTalentPoints`, `UnlockHint`, `Windwalker`, `addImgInst`, `indexOf`, `push`, `set_alpha`, `splice`  
**Reads:** `AttackLoadout`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PlayerStuff`, `SkillLevels`, `SkillLevelsMAX`, `SkillTabSelected`, `Spelunk`, `UserInfo`  

### _event_Talents

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ClassFamilyBonuses[*]`, `ClassFamilyBonuses[*][0]`, `ClassFamilyBonuses[*][1]`, `ClassFamilyBonuses[*][2]`, `ClassFamilyBonuses[*][3]`, `ClassFamilyBonuses[*][4]`, `ClassFamilyBonuses[*][5]`, `ClassFamilyBonuses[*][6]`, `TalentDescriptions[*][3][0]`, `TalentOrder[*]`

```python
SkillLevels_entry = save.SkillLevels[floor(this._SkillIconSelected)]
SkillLevelsMAX_entry = save.SkillLevelsMAX[floor(this._SkillIconSelected)]
Spelunk_entry = save.Spelunk[round(20
  + (save.GetPlayersUsernames.indexOf(save.UserInfo[0]) + 12 * save.PlayerStuff[1]))]
if this.wrapper.enabled:
    graphics.setFont(getFont(33))
    if save.MenuType == 2:
        if save.OptionsListAccount[6] == 1:
            graphics.setFont(getFont(106))
            graphics.drawString("=", 518, 309)
            graphics.setFont(getFont(33))
            if save.OptionsListAccount[5] > 500:
                this._dummytext = "#MAX"
            else:
                this._dummytext = "#" + round(save.OptionsListAccount[5])
            graphics.drawString(
                this._dummytext,
                round(546 - graphics.font.getTextWidth(str(this._dummytext))
                  / Engine.SCALE / 2), 355
            )
        if this._SkillIconSelected == -1:
            this._DummyXY = []
            this._DummyXY.push(768)
            this._DummyXY.push(376)
            if save.SkillTabSelected <= 0:
                this._dummytext = "SPECIALS_" + abs(save.SkillTabSelected - 1)
            else:
                this._dummytext = str(this._ClassNames[floor(ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)])])
            graphics.setFont(getFont(33))
            graphics.drawString(
                this._dummytext,
                round(this._DummyXY[0] - graphics.font.getTextWidth(str(this._dummytext))
                  / Engine.SCALE / 2), this._DummyXY[1]
            )
            if save.MenuType2 != 7:
                this._DummyXY = []
                this._DummyXY.push(768)
                this._DummyXY.push(402)
                this._dummytext = "Available_Points;temp"
                  + round(max(this._AvailablePoints[floor(this._TabIndex0to5)], 0))
                graphics.setFont(getFont(75))
                graphics.drawString(
                    this._dummytext,
                    round(this._DummyXY[0] - graphics.font.getTextWidth(str(this._dummytext))
                      / Engine.SCALE / 2), this._DummyXY[1]
                )
                graphics.setFont(getFont(33))
                if save.SkillTabSelected > 0:
                    this._DummyXY = []
                    this._DummyXY.push(768)
                    this._DummyXY.push(420)
                    this._DummyList3 = CustomLists.ClassFamilyBonuses[floor(ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)])]
                    this._dummytext = "FAMILY_BONUS;temp" + this._DummyList3[0]
                    this._dummynumber = FamilyBonsuesREAL(
                        ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)], 0,
                        save.Lv0[0]
                    )
                    if "24" != str(round(2 * ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)]))
                        and "44" != str(round(2 * ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)])):
                        t = this._dummynumber * (1
                          + Talent(1, 144 = THE FAMILY GUY)
                          / 100)
                        i = cache.DNSM.FamBonusQTYs
                        t = t < i[str(round(2 * ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)]))]
                    else:
                        t = false
                    if t:
                        graphics.setFont(getFont(74))
                        this._dummytext += "@!"
                    this._dummytext = StringTools.replace(str(this._dummytext), "{", str(FormatBonuses(this._dummynumber, str(this._DummyList3[3]), this._DummyList3[1], this._DummyList3[2])))
                    if "}" in this._dummytext:
                        this._dummynumber = FamilyBonsuesREAL(
                            ReturnClasses(this._UserInputto)[floor(this._TabIndex0to5)], 1,
                            save.Lv0[0]
                        )
                        this._dummytext = StringTools.replace(str(this._dummytext), "}", str(FormatBonuses(this._dummynumber, str(this._DummyList3[6]), this._DummyList3[4], this._DummyList3[5])))
                    if "NO_FAMILY_BONUS" not in this._dummytext:
                        if "|" in this._dummytext:
                            graphics.drawString(
                                str(this._dummytext.split("|")[0]),
                                round(this._DummyXY[0]
                                  - graphics.font.getTextWidth(str(this._dummytext.split("|")[0]))
                                  / Engine.SCALE / 2), this._DummyXY[1]
                                  + 6
                            )
                            graphics.drawString(
                                str(this._dummytext.split("|")[1]),
                                round(this._DummyXY[0]
                                  - graphics.font.getTextWidth(str(this._dummytext.split("|")[1]))
                                  / Engine.SCALE / 2), this._DummyXY[1]
                                  + 22
                            )
                            this._DummyNumber4 = max(
                                graphics.font.getTextWidth(str(this._dummytext.split("|")[0]))
                                  / Engine.SCALE / 2,
                                graphics.font.getTextWidth(str(this._dummytext.split("|")[1]))
                                  / Engine.SCALE / 2
                            )
                            graphics.setFont(getFont(484))
                            graphics.drawString("1", round(this._DummyXY[0]
                              - this._DummyNumber4 - 36), this._DummyXY[1]
                              + 7)
                            graphics.drawString("0", round(7
                              + this._DummyXY[0] + this._DummyNumber4), this._DummyXY[1]
                              + 7)
                        else:
                            graphics.drawString(
                                this._dummytext,
                                round(this._DummyXY[0]
                                  - graphics.font.getTextWidth(str(this._dummytext))
                                  / Engine.SCALE / 2), this._DummyXY[1]
                                  + 12
                            )
                            this._DummyNumber4 = graphics.font.getTextWidth(str(this._dummytext))
                              / Engine.SCALE
                            graphics.setFont(getFont(484))
                            graphics.drawString("1", round(this._DummyXY[0]
                              - this._DummyNumber4 / 2)
                              - 36, this._DummyXY[1]
                              + 5)
                            graphics.drawString("0", round(7
                              + this._DummyXY[0] + this._DummyNumber4
                              / 2), this._DummyXY[1]
                              + 5)
                    elif save.Lv0[0] >= 30:
                        graphics.setFont(getFont(496))
                        graphics.drawString("!", 693, 415)
                        if save.PlayerStuff[1] != 0:
                            graphics.drawString("0", 705, 415)
                        if save.PlayerStuff[1] != 1:
                            graphics.drawString("1", 795, 415)
                        if save.PixelHelperActor[6].ActorEvents_312._GenINFO[119] > 0:
                            graphics.setFont(getFont(315))
                            graphics.drawString(
                                "Must_be_in_Town", 893
                                - graphics.font.getTextWidth("Must_be_in_Town")
                                  / Engine.SCALE / 2, 412
                            )
                            graphics.drawString(
                                "to_change_Preset", 893
                                - graphics.font.getTextWidth("to_change_Preset")
                                  / Engine.SCALE / 2, 427
                            )
                        if save.Lv0[0] > 29
                            and save.OptionsListAccount[129] == 0
                            and save.OptionsListAccount[130] == 1:
                            graphics.setFont(getFont(544))
                            graphics.drawString("}", 364, 361)
                            if save.PixelHelperActor[6].ActorEvents_312._GenINFO[119] <= 0:
                                graphics.drawString("[", 844, 415)
                    if save.CharacterClass != 1
                        and save.OptionsListAccount[130] == 0
                        and save.SkillTabSelected > 1
                        and save.SkillTabSelected != 6
                        and save.SkillTabSelected != 18
                        and save.SkillTabSelected != 30:
                        graphics.setFont(getFont(496))
                        graphics.drawString("7", 246, 308)
                        graphics.drawString("8", 580, 398)
                graphics.setFont(getFont(33))
            else:
                graphics.setFont(getFont(109))
                this._dummytext = "Drag_Attack_Talents_Into_Slots_To_Equip"
                graphics.drawString(
                    this._dummytext,
                    round(768 - graphics.font.getTextWidth(str(this._dummytext))
                      / Engine.SCALE / 2), 412
                )
                graphics.setFont(getFont(473))
                this._dummytext = "Talent_must_be_at_least_Lv_1"
                graphics.drawString(
                    this._dummytext,
                    round(768 - graphics.font.getTextWidth(str(this._dummytext))
                      / Engine.SCALE / 2), 430
                )
        graphics.setFont(getFont(651))
        for s in range(len(this._ScrollCircleINFO[81])):
            this._DummyList = this._ScrollCircleINFO[81][s]
            if this._DummyList[1] > 0.6:
                graphics.alpha = 100 * max(0, 1 - 2.5 * (this._DummyList[1] - 0.6))
                  / 100
            else:
                graphics.alpha = 1
            graphics.drawString(
                str(this._DummyList[0]),
                round(Math.cos(0.01745329251994278
                  * this._DummyList[2]) * pow(this._DummyList[1], 0.7)
                  * this._DummyList[4] + (this._DummyList[3]
                  + 636 + 63 * (this._ScrollCircleINFO[79]
                  - 5 * floor(this._ScrollCircleINFO[79] / 5)))),
                round(Math.sin(0.01745329251994278 * this._DummyList[2])
                  * pow(this._DummyList[1], 0.7)
                  * this._DummyList[4] + 196
                  + 72 * floor(this._ScrollCircleINFO[79] / 5))
            )
        graphics.alpha = 1
        if save.SkillTabSelected <= 0:
            t = 0
            while t < 15:
                s = t
                t += 1
                if s < 13:
                    TalentOrder_entry = floor(CustomLists.TalentOrder[floor(s
                      + 615 + 13 * (0 - save.SkillTabSelected))])
                    if CustomLists.TalentOrder[floor(s + 615 + 13 * (0 - save.SkillTabSelected))] in Spelunk_entry:
                        graphics.setFont(getFont(652))
                        if CustomLists.TalentDescriptions[TalentOrder_entry][3][0] == 1:
                            this._dummytext = "낙"
                        else:
                            this._dummytext = "나"
                        graphics.drawString(
                            this._dummytext,
                            round(this._UIinventory[round(67
                              + (s + floor(s / 10)))].get_x()
                              / Engine.SCALE - 1),
                            round(this._UIinventory[round(67
                              + (s + floor(s / 10)))].get_y()
                              / Engine.SCALE - 2)
                        )
                    this._dummynumber3 = save.SkillLevels[TalentOrder_entry]
                    this._dummytext = "LV@" + this._dummynumber3
                    if save.SkillLevelsMAX[TalentOrder_entry] == -1:
                        this._dummytext = "???"
                    if this._dummynumber3 > 10
                        and save.SkillLevels[TalentOrder_entry] >= save.SkillLevelsMAX[TalentOrder_entry]:
                        graphics.setFont(getFont(652))
                    elif this._dummynumber3 < 10:
                        graphics.setFont(getFont(95))
                    elif this._dummynumber3 < 50:
                        graphics.setFont(getFont(650))
                    else:
                        graphics.setFont(getFont(651))
                    graphics.drawString("~", 607
                      + 63 * (s + floor(s / 10) - 5 * floor(s / 5)), 190
                      + 72 * floor(s / 5))
                    graphics.drawString(
                        this._dummytext,
                        round(642 - graphics.font.getTextWidth(this._dummytext)
                          / Engine.SCALE / 2 + 63
                          * (s + floor(s / 10) - 5 * floor(s / 5))), 196
                          + 72 * floor(s / 5)
                    )
        else:
            for index in range(15):
                TalentOrder_entry = floor(CustomLists.TalentOrder[floor(index
                  + 15 * (save.SkillTabSelected - 1))])
                if CustomLists.TalentOrder[floor(index + 15 * (save.SkillTabSelected - 1))] in Spelunk_entry:
                    graphics.setFont(getFont(652))
                    if CustomLists.TalentDescriptions[TalentOrder_entry][3][0] == 1:
                        this._dummytext = "낙"
                    else:
                        this._dummytext = "나"
                    graphics.drawString(
                        this._dummytext,
                        round(this._UIinventory[67 + index].get_x() / Engine.SCALE - 1),
                        round(this._UIinventory[67 + index].get_y() / Engine.SCALE - 1)
                    )
                this._dummynumber3 = RunCodeOfTypeXforThingY("AllTalentLV", str(CustomLists.TalentOrder[floor(index
                  + 15 * (save.SkillTabSelected - 1))]))
                  + save.SkillLevels[TalentOrder_entry]
                this._dummytext = "LV@" + this._dummynumber3
                if save.SkillLevelsMAX[TalentOrder_entry] == -1:
                    this._dummytext = "???"
                if this._dummynumber3 > 10
                    and save.SkillLevels[TalentOrder_entry] >= save.SkillLevelsMAX[TalentOrder_entry]:
                    graphics.setFont(getFont(652))
                elif this._dummynumber3 < 10:
                    graphics.setFont(getFont(95))
                elif this._dummynumber3 < 50:
                    graphics.setFont(getFont(650))
                else:
                    graphics.setFont(getFont(651))
                graphics.drawString("~", 607
                  + 63 * (index - 5 * floor(index / 5)), 190
                  + 72 * floor(index / 5))
                graphics.drawString(
                    this._dummytext,
                    round(642 - graphics.font.getTextWidth(this._dummytext)
                      / Engine.SCALE / 2 + 63
                      * (index - 5 * floor(index / 5))), 196
                      + 72 * floor(index / 5)
                )
        if this._SkillIconSelected > -1:
            graphics.setFont(getFont(109))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            this._dummytext = str(this._SkillIconDescription[floor(this._SkillIconSelected)][0][0])
            this._dummynumber = ArbitraryCode5Inputs(
                str(this._SkillIconDescription[floor(this._SkillIconSelected)][1][2]), this._SkillIconDescription[floor(this._SkillIconSelected)][1][0], this._SkillIconDescription[floor(this._SkillIconSelected)][1][1],
                RunCodeOfTypeXforThingY("AllTalentLV", str(this._SkillIconSelected))
                  + SkillLevels_entry, 0, 0
            )
            if this._dummynumber < 10
                and "decay" in str(this._SkillIconDescription[floor(this._SkillIconSelected)][1][2]):
                this._dummynumber = round(100 * this._dummynumber) / 100
            elif this._dummynumber < 1
                or "add" == this._SkillIconDescription[floor(this._SkillIconSelected)][1][2]
                and this._SkillIconDescription[floor(this._SkillIconSelected)][1][1] < 1
                and this._dummynumber < 100
                or this._dummynumber < 25
                and "decay" == this._SkillIconDescription[floor(this._SkillIconSelected)][1][2]:
                this._dummynumber = round(10 * this._dummynumber) / 10
            else:
                this._dummynumber = round(this._dummynumber)
            this._dummytext = StringTools.replace(str(this._dummytext), "{", str(this._dummynumber))
            this._dummynumber = ArbitraryCode5Inputs(
                str(this._SkillIconDescription[floor(this._SkillIconSelected)][1][5]), this._SkillIconDescription[floor(this._SkillIconSelected)][1][3], this._SkillIconDescription[floor(this._SkillIconSelected)][1][4],
                RunCodeOfTypeXforThingY("AllTalentLV", str(this._SkillIconSelected))
                  + SkillLevels_entry, 0, 0
            )
            if this._dummynumber < 10
                and "decay" in str(this._SkillIconDescription[floor(this._SkillIconSelected)][1][5]):
                this._dummynumber = round(100 * this._dummynumber) / 100
            elif this._dummynumber < 1
                or "add" == this._SkillIconDescription[floor(this._SkillIconSelected)][1][5]
                and this._SkillIconDescription[floor(this._SkillIconSelected)][1][4] < 1
                and this._dummynumber < 100
                or this._dummynumber < 25
                and "decay" == this._SkillIconDescription[floor(this._SkillIconSelected)][1][5]:
                this._dummynumber = round(10 * this._dummynumber) / 10
            else:
                this._dummynumber = round(this._dummynumber)
            this._dummytext = StringTools.replace(str(this._dummytext), "}", str(this._dummynumber))
            this._dummytext = StringTools.replace(str(this._dummytext), "|", "temp")
            this._DummyList = []
            this._DummyList2 = this._dummytext.split("temp")
            if not ("temp" not in this._dummytext and Language() >= 2):
                this._DummyList2.push("")
            this._dummyText2 = ""
            for s in range(round(len(this._DummyList2) - 1)):
                if graphics.font.getTextWidth(str(this._dummyText2) + this._DummyList2[s]) / Engine.SCALE < 200:
                    this._dummyText2 = str(this._dummyText2)
                      + this._DummyList2[s] + "temp"
                else:
                    this._DummyList.push(this._dummyText2)
                    this._dummyText2 = this._DummyList2[s] + "temp"
                if s == round(len(this._DummyList2) - 2):
                    this._DummyList.push(this._dummyText2)
            if Language() >= 2 and len(this._DummyList2) == 1:
                for index2 in range(len(str(this._DummyList2[0]))):
                    if graphics.font.getTextWidth(this._dummyText2 + str(this._DummyList2[0]).charAt(index2)) / Engine.SCALE < 200:
                        this._dummyText2 += str(this._DummyList2[0]).charAt(index2)
                    else:
                        this._DummyList.push(this._dummyText2)
                        this._dummyText2 = str(str(this._DummyList2[0]).charAt(index2))
                    if index2 == round(len(str(this._DummyList2[0])) - 1):
                        this._DummyList.push(this._dummyText2)
            for s in range(len(this._DummyList)):
                if len(this._DummyList) < 4:
                    graphics.drawString(str(this._DummyList[s]), 672, 381 + 14 * s)
                else:
                    graphics.drawString(str(this._DummyList[s]), 671, 379 + 13 * s)
            this._dummytext = str(this._SkillIconNames[floor(this._SkillIconSelected)])
            this._DummyXY = []
            this._DummyXY.push(667)
            this._DummyXY.push(364)
            graphics.setFont(getFont(33))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            graphics.drawString(this._dummytext, this._DummyXY[0], this._DummyXY[1])
            graphics.setFont(getFont(33))
            if RunCodeOfTypeXforThingY("AllTalentLV", str(this._SkillIconSelected)) + SkillLevels_entry >= 100
                and SkillLevelsMAX_entry >= 100:
                this._dummytext = RunCodeOfTypeXforThingY("AllTalentLV", str(this._SkillIconSelected))
                  + SkillLevels_entry + "]"
                  + SkillLevelsMAX_entry
            else:
                this._dummytext = "LV@" + (RunCodeOfTypeXforThingY("AllTalentLV", str(this._SkillIconSelected))
                  + SkillLevels_entry) + "]"
                  + SkillLevelsMAX_entry
            this._DummyXY = []
            this._DummyXY.push(633)
            this._DummyXY.push(434)
            graphics.drawString(
                this._dummytext,
                round(this._DummyXY[0] - graphics.font.getTextWidth(str(this._dummytext))
                  / Engine.SCALE / 2), this._DummyXY[1]
            )
            if SkillLevels_entry < SkillLevelsMAX_entry:
                this._dummytext = "NEXT@LV"
            else:
                this._dummytext = "temp"
            this._DummyXY = []
            this._DummyXY.push(673)
            this._DummyXY.push(427)
            if len(this._DummyList) > 3:
                this._DummyXY[1] += 5
            graphics.setFont(getFont(33))
            graphics.drawString(this._dummytext, this._DummyXY[0], this._DummyXY[1])
            if SkillLevels_entry < SkillLevelsMAX_entry:
                this._dummytext = str(this._SkillIconDescription[floor(this._SkillIconSelected)][2][0])
                this._dummynumber = ArbitraryCode5Inputs(this._SkillIconDescription[floor(this._SkillIconSelected)][1][2]
                  + "Lower", this._SkillIconDescription[floor(this._SkillIconSelected)][1][0], this._SkillIconDescription[floor(this._SkillIconSelected)][1][1], SkillLevels_entry, 0, 0)
                if this._dummynumber < 0.01:
                    this._dummynumber = round(1000 * this._dummynumber) / 1000
                elif this._dummynumber < 1
                    and "decay" in str(this._SkillIconDescription[floor(this._SkillIconSelected)][1][2]):
                    this._dummynumber = round(100 * this._dummynumber) / 100
                elif this._dummynumber < 10
                    or "add" == this._SkillIconDescription[floor(this._SkillIconSelected)][1][2]
                    and this._SkillIconDescription[floor(this._SkillIconSelected)][1][1] < 1
                    and this._SkillIconDescription[floor(this._SkillIconSelected)][1][1] > 0
                    and this._dummynumber < 100:
                    this._dummynumber = round(10 * this._dummynumber) / 10
                else:
                    this._dummynumber = round(this._dummynumber)
                this._dummytext = StringTools.replace(str(this._dummytext), "{", str(this._dummynumber))
                this._dummynumber = ArbitraryCode5Inputs(this._SkillIconDescription[floor(this._SkillIconSelected)][1][5]
                  + "Lower", this._SkillIconDescription[floor(this._SkillIconSelected)][1][3], this._SkillIconDescription[floor(this._SkillIconSelected)][1][4], SkillLevels_entry, 0, 0)
                if this._dummynumber < 1
                    and "decay" in str(this._SkillIconDescription[floor(this._SkillIconSelected)][1][5]):
                    this._dummynumber = round(100 * this._dummynumber) / 100
                elif this._dummynumber < 10
                    or "add" == this._SkillIconDescription[floor(this._SkillIconSelected)][1][5]
                    and this._SkillIconDescription[floor(this._SkillIconSelected)][1][4] < 1
                    and this._dummynumber < 100:
                    this._dummynumber = round(10 * this._dummynumber) / 10
                else:
                    this._dummynumber = round(this._dummynumber)
                this._dummytext = StringTools.replace(str(this._dummytext), "}", str(this._dummynumber))
            else:
                this._dummytext = "temp"
            this._DummyXY = []
            this._DummyXY.push(672)
            this._DummyXY.push(443)
            if len(this._DummyList) > 3:
                this._DummyXY[1] += 5
            graphics.setFont(getFont(109))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            graphics.drawString(this._dummytext, this._DummyXY[0], this._DummyXY[1])
            if this._ScrollCircleINFO[86] == 1:
                if Thingies("SuperTalentPTS_lefttospend", 0, 0) >= 1
                    and this._SkillIconSelected not in Spelunk_entry:
                    this._dummytext = "낌"
                else:
                    this._dummytext = "낄"
                if RunCodeOfTypeXforThingY("TalentBannedforAllLV", str(this._SkillIconSelected)) == 1
                    or this._SkillIconSelected >= 225
                    and this._SkillIconSelected <= 239
                    and RunCodeOfTypeXforThingY("IsRGsuperAllowed", "a") == 0:
                    this._dummytext = "낀"
                graphics.setFont(getFont(652))
                graphics.drawString(this._dummytext, 873, 367)
                getFont(652).set_letterSpacing(-1)
                graphics.drawString("SUPER_PTS", 868, 428)
                this._dummytext = "LEFT;@"
                  + max(0, Thingies("SuperTalentPTS_lefttospend", 0, 0))
                graphics.drawString(
                    this._dummytext,
                    round(904 - graphics.font.getTextWidth(this._dummytext)
                      / Engine.SCALE / 2), 441
                )
                getFont(652).set_letterSpacing(0)
            else:
                this._dummytext = "POINTS"
                this._DummyXY = []
                this._DummyXY.push(877)
                this._DummyXY.push(430)
                graphics.setFont(getFont(33))
                graphics.drawString(this._dummytext, this._DummyXY[0], this._DummyXY[1])
                this._dummytext = "LEFT;@"
                  + min(max(0, this._AvailablePoints[floor(this._TabIndex0to5)]), 999)
                this._DummyXY = []
                this._DummyXY.push(904)
                this._DummyXY.push(443)
                graphics.drawString(
                    this._dummytext,
                    round(this._DummyXY[0] - graphics.font.getTextWidth(this._dummytext)
                      / Engine.SCALE / 2), this._DummyXY[1]
                )
                if this._AvailablePoints[floor(this._TabIndex0to5)] > 999:
                    graphics.drawString(":", 940, 439)
```

**Uses:** `ArbitraryCode5Inputs`, `FamilyBonsuesREAL`, `FormatBonuses`, `LANGUAGEfont`, `Language`, `ReturnClasses`, `RunCodeOfTypeXforThingY`, `Talent`, `Thingies`, `charAt`, `drawString`, `getTextWidth`, `get_x`, `get_y`, `indexOf`, `push`, `setFont`, `set_letterSpacing`, `split`  
**Reads:** `CharacterClass`, `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Lv0`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `PlayerStuff`, `SkillLevels`, `SkillLevelsMAX`, `SkillTabSelected`, `Spelunk`, `UserInfo`  

### _event_TalentslTabsAtks

**Tables:** `TalentDescriptions[*][3][0]`, `TalentOrder`, `TalentOrder[*]`

```python
SkillLevelsMAX_entry = save.SkillLevelsMAX[floor(this._SkillIconSelected)]
if this.wrapper.enabled and save.MenuType == 2:
    if getMouseY() > 76 and getMouseY() < 126 and getMouseX() > 591:
        this._SkillIconSelected = -1
        this._dummynumber = floor((getMouseX() - 592) / 60)
        this._DummyList = ReturnClasses(this._UserInputto)
        if this._dummynumber < len(this._DummyList) or this._dummynumber == 5:
            this._TabIndex0to5 = this._dummynumber
            t = this._DummyList[floor(this._dummynumber)]
            save.SkillTabSelected = t
            if this._dummynumber == 5:
                save.SkillTabSelected = 0
            e = 0
            while e < 6:
                t = e
                e += 1
                if t < len(this._DummyList) or t == 5:
                    if this._dummynumber == t:
                        clearFiltersForImage(this._UIinventory[t + 61])
                    else:
                        setFilterForImage(
                            this._UIinventory[t + 61],
                            createBrightnessFilter(-30)
                        )
            this._UISmithing[56].set_alpha(1)
            PlaySound("aTabSel")
    if getMouseX() > 512 and getMouseX() < 616:
        if getMouseY() > 370 and getMouseY() < 470:
            if save.MenuType2 != 7:
                this._SkillIconSelected = -1
                save.MenuType2 = 7
                for index in range(15):
                    clearFiltersForImage(this._UIinventory[index + 67])
                    if save.SkillTabSelected <= 0:
                        this._DummyNumber = CustomLists.TalentOrder[floor(index
                          - floor(index / 10) + 615
                          + 13 * (0 - save.SkillTabSelected))]
                    else:
                        this._DummyNumber = CustomLists.TalentOrder[floor(index
                          + 15 * (save.SkillTabSelected - 1))]
                    if index < 14 and index != 10 or save.SkillTabSelected > 0:
                        if save.SkillLevelsMAX[floor(this._DummyNumber)] == -1
                            or CustomLists.TalentDescriptions[floor(this._DummyNumber)][3][0] == 0:
                            setFilterForImage(
                                this._UIinventory[index + 67],
                                createBrightnessFilter(-43)
                            )
                        else:
                            setFilterForImage(
                                this._UIinventory[index + 67],
                                createBrightnessFilter(10)
                            )
                if save.SkillTabSelected <= 0:
                    clearFiltersForImage(this._UIinventory[77])
                    clearFiltersForImage(this._UIinventory[81])
            else:
                save.MenuType2 = 0
                clearFiltersForImage(this._UIinventory[67])
                clearFiltersForImage(this._UIinventory[68])
                clearFiltersForImage(this._UIinventory[69])
                clearFiltersForImage(this._UIinventory[70])
                clearFiltersForImage(this._UIinventory[71])
                clearFiltersForImage(this._UIinventory[72])
                clearFiltersForImage(this._UIinventory[73])
                clearFiltersForImage(this._UIinventory[74])
                clearFiltersForImage(this._UIinventory[75])
                clearFiltersForImage(this._UIinventory[76])
                clearFiltersForImage(this._UIinventory[77])
                clearFiltersForImage(this._UIinventory[78])
                clearFiltersForImage(this._UIinventory[79])
                clearFiltersForImage(this._UIinventory[80])
                clearFiltersForImage(this._UIinventory[81])
            if this._UISmithingOn[56] == 1:
                removeImage(this._UISmithing[56])
            if save.MenuType2 == 7:
                this._UISmithing[56] = addImgInst("UItalAz1.png")
            else:
                this._UISmithing[56] = addImgInst("UItalAz2.png")
            attachImageToActor(this._UISmithing[56], this.actor, 518, 381, 1)
            this._UISmithingOn[56] = 1
            PlaySound("aFlag")
        elif save.OptionsListAccount[6] == 1
            and getMouseY() > 310
            and getMouseY() < 378:
            if getMouseX() > 512 and getMouseX() < 586:
                if save.OptionsListAccount[5] == 1:
                    save.OptionsListAccount[5] = 5
                elif save.OptionsListAccount[5] == 5:
                    save.OptionsListAccount[5] = 10
                elif save.OptionsListAccount[5] == 10:
                    save.OptionsListAccount[5] = 25
                elif save.OptionsListAccount[5] == 25:
                    save.OptionsListAccount[5] = 900
                else:
                    save.OptionsListAccount[5] = 1
                this._SkillIconSelectedFILLER = -1
                PlaySound("aFlag")
        elif getMouseY() > 187
            and getMouseY() < 247
            and Thingies("SuperTalentPTS_unlockedstatus", 0, 0) == 1:
            if this._ScrollCircleINFO[86] == 1:
                this._ScrollCircleINFO[86] = 0
                clearFiltersForImage(this._UIinventory[382])
            else:
                this._ScrollCircleINFO[86] = 1
                setFilterForImage(
                    this._UIinventory[382],
                    createBrightnessFilter(25)
                )
            PlaySound("aFlag")
    if save.MenuType == 2
        and save.SkillTabSelected < 1
        and getMouseY() > 296
        and getMouseY() < 344:
        if getMouseX() > 617 and getMouseX() < 665:
            this._SkillIconSelected = -1
            if save.SkillTabSelected == 0:
                save.SkillTabSelected = -4
            else:
                save.SkillTabSelected += 1
        elif getMouseX() > 873 and getMouseX() < 921:
            this._SkillIconSelected = -1
            if save.SkillTabSelected == -4:
                save.SkillTabSelected = 0
            else:
                save.SkillTabSelected -= 1
    if getMouseY() > 143
        and getMouseY() < 358
        and getMouseX() > 611
        and getMouseX() < 925:
        this._dummynumber = floor((getMouseX() - 611) / 63) + 5
            * floor((getMouseY() - 143) / 72)
        if save.SkillTabSelected <= 0:
            this._dummynumber3 = CustomLists.TalentOrder[floor(this._dummynumber
              - floor(this._dummynumber / 10)
              + 615 + 13 * (0 - save.SkillTabSelected))]
            if this._dummynumber != 10
                and this._dummynumber != 14
                and save.SkillLevelsMAX[floor(this._dummynumber3)] != -1:
                if save.MenuType2 != 7:
                    this._SkillIconSelected = if this._SkillIconSelected != this._dummynumber3 then this._dummynumber3 else -1
                    this._ScrollCircleINFO[83] = 100
                    this._ScrollCircleINFO[84] = this._dummynumber3
                    PlaySound("clicky")
                elif CustomLists.TalentDescriptions[floor(this._dummynumber3)][3][0] == 1
                    and save.SkillLevels[floor(this._dummynumber3)] != 0:
                    save.DummyPixelType = 25
                    save.DummyNumber4 = this._dummynumber3
                    createRecycledActor(
                        getActorType(131),
                        getMouseX(),
                        getMouseY(), 0
                    )
        else:
            this._dummynumber3 = CustomLists.TalentOrder[floor(this._dummynumber
              + 15 * (save.SkillTabSelected - 1))]
            if save.SkillLevelsMAX[floor(this._dummynumber3)] != -1:
                if save.MenuType2 != 7:
                    this._SkillIconSelected = if this._SkillIconSelected != this._dummynumber3 then this._dummynumber3 else -1
                    this._ScrollCircleINFO[83] = 100
                    this._ScrollCircleINFO[84] = this._dummynumber3
                    PlaySound("clicky")
                elif CustomLists.TalentDescriptions[floor(this._dummynumber3)][3][0] == 1
                    and save.SkillLevels[floor(this._dummynumber3)] != 0:
                    save.DummyPixelType = 25
                    save.DummyNumber4 = this._dummynumber3
                    createRecycledActor(
                        getActorType(131),
                        getMouseX(),
                        getMouseY(), 0
                    )
    if getMouseY() > 476 and getMouseX() > 552 and getMouseX() < 916:
        save.DummyNumber3 = floor((getMouseX() - 552) / 61)
        if save.MenuType2 == 7
            and "Null" != save.AttackLoadout[floor(save.OptionsList[1])][floor(save.DummyNumber3)]:
            save.DummyNumber4 = save.AttackLoadout[floor(save.OptionsList[1])][floor(save.DummyNumber3)]
            save.DummyPixelType = 25
            createRecycledActor(
                getActorType(131),
                getMouseX(),
                getMouseY(), 0
            )
    if getMouseY() > 368
        and getMouseY() < 426
        and getMouseX() > 874
        and getMouseX() < 933
        and this._SkillIconSelected != -1:
        this._DummyNumber4 = -1
        if this._ScrollCircleINFO[86] == 1:
            if Thingies("SuperTalentPTS_lefttospend", 0, 0) >= 1
                and RunCodeOfTypeXforThingY("TalentBannedforAllLV", str(this._SkillIconSelected)) == 0
                and not (this._SkillIconSelected >= 225 and this._SkillIconSelected <= 239 and RunCodeOfTypeXforThingY("IsRGsuperAllowed", "a") == 0):
                for index2 in range(20):
                    if save.Spelunk[round(20 + (save.GetPlayersUsernames.indexOf(save.UserInfo[0]) + 12 * save.PlayerStuff[1]))][index2] == -1
                        and this._SkillIconSelected not in save.Spelunk[round(20 + (save.GetPlayersUsernames.indexOf(save.UserInfo[0]) + 12 * save.PlayerStuff[1]))]:
                        save.Spelunk[round(20 + (save.GetPlayersUsernames.indexOf(save.UserInfo[0])
                          + 12 * save.PlayerStuff[1]))][index2] = this._SkillIconSelected
                        PlaySound("aShimmer")
                        break
        elif this._AvailablePoints[floor(this._TabIndex0to5)] > round(save.OptionsListAccount[5] - 1):
            if save.SkillLevels[floor(this._SkillIconSelected)] < SkillLevelsMAX_entry - round(save.OptionsListAccount[5] - 1):
                this._AvailablePoints[floor(this._TabIndex0to5)] -= round(save.OptionsListAccount[5])
                this._SpentPoints[floor(this._TabIndex0to5)] += round(save.OptionsListAccount[5])
                save.SkillLevels[floor(this._SkillIconSelected)] += round(save.OptionsListAccount[5])
                this._DummyNumber4 = 2
                PlaySound("bling1")
            elif save.SkillLevels[floor(this._SkillIconSelected)] < SkillLevelsMAX_entry:
                this._DummyNumber = round(min(save.OptionsListAccount[5], SkillLevelsMAX_entry
                  - save.SkillLevels[floor(this._SkillIconSelected)]))
                this._AvailablePoints[floor(this._TabIndex0to5)] -= this._DummyNumber
                this._SpentPoints[floor(this._TabIndex0to5)] += this._DummyNumber
                save.SkillLevels[floor(this._SkillIconSelected)] += this._DummyNumber
                this._DummyNumber4 = 2
                PlaySound("bling1")
            if this._AvailablePoints[floor(this._TabIndex0to5)] > 0.5
                and save.SkillLevels[floor(this._SkillIconSelected)] < SkillLevelsMAX_entry:
                clearFiltersForImage(this._UIinventory[97])
            else:
                setFilterForImage(
                    this._UIinventory[97],
                    createSaturationFilter(0)
                )
        elif save.SkillLevels[floor(this._SkillIconSelected)] < SkillLevelsMAX_entry
            and this._AvailablePoints[floor(this._TabIndex0to5)] > 0:
            this._dummynumber3 = min(this._AvailablePoints[floor(this._TabIndex0to5)], SkillLevelsMAX_entry
              - save.SkillLevels[floor(this._SkillIconSelected)])
            this._AvailablePoints[floor(this._TabIndex0to5)] -= round(this._dummynumber3)
            this._SpentPoints[floor(this._TabIndex0to5)] += round(this._dummynumber3)
            save.SkillLevels[floor(this._SkillIconSelected)] += round(this._dummynumber3)
            this._DummyNumber4 = 2
            PlaySound("bling1")
            if this._AvailablePoints[floor(this._TabIndex0to5)] > 0.5
                and save.SkillLevels[floor(this._SkillIconSelected)] < SkillLevelsMAX_entry:
                clearFiltersForImage(this._UIinventory[97])
            else:
                setFilterForImage(
                    this._UIinventory[97],
                    createSaturationFilter(0)
                )
        if this._DummyNumber4 == 2:
            AdjustImgInst("width", this._UIinventory[97], 120)
            AdjustImgInst("height", this._UIinventory[97], 84)
            GrowImgInstREAL(this._UIinventory[97], 100, 100, 0.2, "none")
            this._ScrollCircleINFO[79] = CustomLists.TalentOrder.indexOf(this._SkillIconSelected)
              - 15
                * floor(CustomLists.TalentOrder.indexOf(this._SkillIconSelected) / 15)
            if this._SkillIconSelected >= 615:
                this._ScrollCircleINFO[79] = CustomLists.TalentOrder.indexOf(this._SkillIconSelected)
                  - 615 - 13
                    * floor((CustomLists.TalentOrder.indexOf(this._SkillIconSelected)
                      - 615) / 13)
            if this._SkillIconSelected >= 615:
                this._ScrollCircleINFO[79] += floor(this._ScrollCircleINFO[79] / 10)
            this._ScrollCircleINFO[80] = 1
            e = 0
            while e < 6:
                e += 1
                if len(this._ScrollCircleINFO[81]) < 30:
                    this._DummyList = []
                    if randomFloat() < 0.15:
                        this._DummyList.push("[")
                    elif randomFloat() < 0.3:
                        this._DummyList.push("^")
                    elif randomFloat() < 0.4:
                        this._DummyList.push("|")
                    else:
                        this._DummyList.push("&")
                    this._DummyList.push(0)
                    this._DummyList.push(randomInt(210, 330))
                    this._DummyList.push((this._DummyList[2] - 270) / 60 * 16)
                    this._DummyList.push(randomInt(22, 29))
                    this._ScrollCircleINFO[81].push(this._DummyList)
                    this._DummyList = []
    if this._AvailablePoints[floor(this._TabIndex0to5)] < save.OptionsListAccount[5]
        and this._AvailablePoints[floor(this._TabIndex0to5)] > 0
        and save.SkillLevels[floor(this._SkillIconSelected)] < SkillLevelsMAX_entry:
        clearFiltersForImage(this._UIinventory[97])
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `PlaySound`, `ReturnClasses`, `RunCodeOfTypeXforThingY`, `Thingies`, `addImgInst`, `indexOf`, `push`, `set_alpha`  
**Reads:** `AttackLoadout`, `CustomLists`, `DummyNumber3`, `DummyNumber4`, `DummyPixelType`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `OptionsList`, `OptionsListAccount`, `PlayerStuff`, `SkillLevels`, `SkillLevelsMAX`, `SkillTabSelected`, `Spelunk`, `UserInfo`  

### _event_addobol

**Tables:** `ObolXYcoords[*][*][0]`, `ObolXYcoords[*][*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType == 1:
        if getMouseY() > 70 and getMouseY() < 128 and getMouseX() > 632:
            this._dummynumber = floor(
                (getMouseX() - 632)
                / Thingies("XdivideforInventoryTabs", 0, 0)
            )
            if ceil(save.InventorySlotsOwned / 16) - 1 >= this._dummynumber:
                if save.InventorySelected != this._dummynumber:
                    PlaySound("aTabSel")
                save.InventorySelected = this._dummynumber
                if save.InventorySelected == 0:
                    clearFiltersForImage(this._UIinventory[1])
                else:
                    setFilterForImage(
                        this._UIinventory[1],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 1:
                    clearFiltersForImage(this._UIinventory[2])
                else:
                    setFilterForImage(
                        this._UIinventory[2],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 2:
                    clearFiltersForImage(this._UIinventory[3])
                else:
                    setFilterForImage(
                        this._UIinventory[3],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 3:
                    clearFiltersForImage(this._UIinventory[4])
                else:
                    setFilterForImage(
                        this._UIinventory[4],
                        createBrightnessFilter(-30)
                    )
                if save.InventorySelected == 4:
                    clearFiltersForImage(this._UIinventory[5])
                else:
                    setFilterForImage(
                        this._UIinventory[5],
                        createBrightnessFilter(-30)
                    )
                this._TriggeredText = "a"
                this._customEvent_StuffWhatever()
    elif save.MenuType == 0.2:
        if IsXYmouseWithinBounds(632, 775, 428, 463) == 1
            and save.GemItemsPurchased[57] < 12:
            GemShop(2, 0, 4)
        if getMouseY() > 70
            and getMouseY() < 128
            and getMouseX() > 627
            and getMouseX() < 924:
            this._dummynumber = floor((getMouseX() - 627) / 79)
            if save.InventorySelected != this._dummynumber:
                PlaySound("aTabSel")
            save.InventorySelected = this._dummynumber
            setYForImage(
                this._UIinventory[271],
                round(this._ScrollCircleINFO[floor(20 + save.InventorySelected)])
            )
            if save.InventorySelected == 0:
                clearFiltersForImage(this._UIinventory[1])
            else:
                setFilterForImage(
                    this._UIinventory[1],
                    createBrightnessFilter(-30)
                )
            if save.InventorySelected == 1:
                clearFiltersForImage(this._UIinventory[2])
            else:
                setFilterForImage(
                    this._UIinventory[2],
                    createBrightnessFilter(-30)
                )
            if save.InventorySelected == 2:
                clearFiltersForImage(this._UIinventory[3])
            else:
                setFilterForImage(
                    this._UIinventory[3],
                    createBrightnessFilter(-30)
                )
            if save.InventorySelected == 3:
                clearFiltersForImage(this._UIinventory[4])
            else:
                setFilterForImage(
                    this._UIinventory[4],
                    createBrightnessFilter(-30)
                )
        if getMouseX() > 257
            and getMouseX() < 602
            and save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 0
            and getMouseY() > 74
            and getMouseY() < 123:
            if getMouseX() < 326:
                this._dummynumber = 0
            elif getMouseX() < 410:
                this._dummynumber = 1
            elif getMouseX() < 519:
                this._dummynumber = 2
            else:
                this._dummynumber = 3
            if save.MenuType2TabSelected != this._dummynumber:
                PlaySound("aTabSel")
                save.MenuType2TabSelected = this._dummynumber
                removeImage(this._UIinventory[220])
                this._UIinventory[220] = addImgInst("UIObolBase"
                  + round(save.MenuType2TabSelected + 1)
                  + ".png")
                attachImageToActor(this._UIinventory[220], this.actor, 252, 71, 1)
                this._UIinventoryOn[220] = 1
                for t in range(4):
                    removeImage(this._UIinventory[221 + t])
                    this._DummyNumber = if t == 0 then 258 else if t == 1 then 328 else if t == 2 then 431 else 541
                    attachImageToActor(this._UIinventory[221
                      + t], this.actor, floor(this._DummyNumber), 80, 1)
                    this._UIinventoryOn[221 + t] = 1
                    if save.MenuType2TabSelected == t:
                        clearFiltersForImage(this._UIinventory[221 + t])
                    else:
                        setFilterForImage(
                            this._UIinventory[221 + t],
                            createBrightnessFilter(-30)
                        )
                for t in range(45):
                    if this._UIinventoryOn[225 + t] == 1:
                        removeImage(this._UIinventory[225 + t])
                        this._UIinventoryOn[225 + t] = 0
                    if this._UIinventoryOn[287 + t] == 1:
                        i = 0
                        s = this._UIinventory[287 + t]
                        while i < len(s):
                            r = s[i]
                            i += 1
                            removeImage(r)
                        this._UIinventoryOn[287 + t] = 0
                if this._UIinventoryOn[272] == 1:
                    removeImage(this._UIinventory[272])
                    this._UIinventoryOn[272] = 0
                if this._UIinventoryOn[273] == 1:
                    removeImage(this._UIinventory[273])
                    this._UIinventoryOn[273] = 0
                if this._UIinventoryOn[274] == 1:
                    removeImage(this._UIinventory[274])
                    this._UIinventoryOn[274] = 0
                if save.MenuType2TabSelected < 3:
                    for index in range(len(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)])):
                        this._UIinventory[floor(225
                          + 21 * save.MenuType2TabSelected
                          + (index + 5 * floor(save.MenuType2TabSelected
                          / 2)))] = addImgInst(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][index]
                          + ".png")
                        attachImageToActor(
                            this._UIinventory[floor(225
                              + 21 * save.MenuType2TabSelected
                              + (index + 5 * floor(save.MenuType2TabSelected
                              / 2)))], this.actor,
                            floor(
                                -4
                                + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][0]
                            ),
                            floor(
                                -4
                                + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][1]
                            ), 1
                        )
                        this._UIinventoryOn[floor(225
                          + 21 * save.MenuType2TabSelected
                          + (index + 5 * floor(save.MenuType2TabSelected / 2)))] = 1
                        this._InventoryOrderImgInst[floor(41
                          + 21 * save.MenuType2TabSelected
                          + (index + 3 * floor(save.MenuType2TabSelected
                          / 2)))] = save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][index]
                        if save.MenuType2TabSelected < 2:
                            this._DummyRepeatIndex2 = index
                            if "ObolLocked" == str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][index]).substring(0, 10)
                                and this._UIinventoryOn[floor(287 + 21 * save.MenuType2TabSelected + index)] == 0:
                                for index2 in range(len(this._UIinventory[floor(287 + 21 * save.MenuType2TabSelected + this._DummyRepeatIndex2)])):
                                    attachImageToActor(
                                        this._UIinventory[floor(287
                                          + 21 * save.MenuType2TabSelected
                                          + this._DummyRepeatIndex2)][index2], this.actor,
                                        floor(
                                            9 * index2 - 4
                                            + (32 - round(4.5
                                              * (len(this._UIinventory[floor(287 + 21 * save.MenuType2TabSelected + this._DummyRepeatIndex2)])
                                              - 1)))
                                            + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][floor(this._DummyRepeatIndex2)][0]
                                        ),
                                        floor(
                                            34
                                            + CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][floor(this._DummyRepeatIndex2)][1]
                                        ), 1
                                    )
                                this._UIinventoryOn[floor(287
                                  + 21 * save.MenuType2TabSelected
                                  + index)] = 1
                else:
                    this._DummyList = []
                    this._DummyList3 = []
                    this._DummyList2 = []
                    this._DummyList2.push("Weapon_Power")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("Mining_Power")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("Choppin_Power")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("FILLERlol")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("STR")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("AGI")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("WIS")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("LUK")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("Defence")
                    this._DummyList.push(this._DummyList2)
                    this._DummyList2 = []
                    this._DummyList2.push("Reach")
                    this._DummyList.push(this._DummyList2)
                    for t in range(len(this._DummyList)):
                        this._DummyList[t].push(0)
                        this._DummyList[t].push(0)
                        this._DummyList[t].push(0)
                        this._DummyList3.push(this._DummyList[t][0])
                    for t in range(2):
                        this._DummyRepeatIndex = t
                        for temp in range(len(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)])):
                            if "ObolLocked" != str(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][temp]).substring(0, 10)
                                and "Blank" != save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][temp]:
                                this._DummyRepeatIndex2 = temp
                                save.ItemToDisplayStats = str(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][temp])
                                t = save.ObolEquippedMap
                                save.ItemMapToDisplayStats = t[floor(this._DummyRepeatIndex)][temp]
                                this._ScrollCircleINFO[59] = 1
                                for temp in range(9):
                                    this._DummyList2 = []
                                    this._DummyText = str(this._ItemStatsDisplayOrder[temp
                                      + 2])
                                    t = save.ItemMapToDisplayStats
                                    if this._DummyText in save.ItemMapToDisplayStats
                                        and temp < 7:
                                        this._DummyList2.push(this._DummyText)
                                        t = this._DummyList2
                                        o = save.ItemDefinitionsGET
                                        t.push(
                                            o[save.ItemToDisplayStats][this._DummyText]
                                            + save.ItemMapToDisplayStats[this._DummyText]
                                        )
                                    elif temp < 7:
                                        this._DummyList2.push(this._DummyText)
                                        t = this._DummyList2
                                        o = save.ItemDefinitionsGET
                                        t.push(o[save.ItemToDisplayStats][this._DummyText])
                                    else:
                                        t = save.ItemDefinitionsGET
                                        o = save.ItemToDisplayStats
                                        if "0" != t[o][this._DummyText]:
                                            t = save.ItemMapToDisplayStats
                                            o = StringTools.replace(this._DummyText, "txt", "val")
                                            if o in save.ItemMapToDisplayStats:
                                                t = this._DummyList2
                                                o = save.ItemDefinitionsGET
                                                t.push(o[save.ItemToDisplayStats][this._DummyText])
                                                t = this._DummyList2
                                                o = save.ItemDefinitionsGET
                                                o = o[save.ItemToDisplayStats]
                                                o = o[StringTools.replace(this._DummyText, "txt", "val")]
                                                t.push(o + save.ItemMapToDisplayStats[StringTools.replace(this._DummyText, "txt", "val")])
                                            else:
                                                t = this._DummyList2
                                                o = save.ItemDefinitionsGET
                                                t.push(o[save.ItemToDisplayStats][this._DummyText])
                                                t = this._DummyList2
                                                o = save.ItemDefinitionsGET
                                                o = o[save.ItemToDisplayStats]
                                                t.push(o[StringTools.replace(this._DummyText, "txt", "val")])
                                        else:
                                            this._DummyList2.push("NULL")
                                            this._DummyList2.push(0)
                                    if temp == 0:
                                        if "Mining" not in save.ItemToDisplayStats:
                                            t = save.ItemDefinitionsGET
                                            t = "PICKAXE" == t[save.ItemToDisplayStats].Type
                                        else:
                                            t = true
                                    else:
                                        t = false
                                    if t:
                                        this._DummyList2[0] = "Mining_Power"
                                    else:
                                        if temp == 0:
                                            if "Choppin" not in save.ItemToDisplayStats:
                                                t = save.ItemDefinitionsGET
                                                t = "HATCHET" == t[save.ItemToDisplayStats].Type
                                            else:
                                                t = true
                                        else:
                                            t = false
                                        if t:
                                            this._DummyList2[0] = "Choppin_Power"
                                        else:
                                            if temp == 0:
                                                if "Fishing" not in save.ItemToDisplayStats:
                                                    t = save.ItemDefinitionsGET
                                                    t = "HATCHET" == t[save.ItemToDisplayStats].Type
                                                else:
                                                    t = true
                                            else:
                                                t = false
                                            if t:
                                                this._DummyList2[0] = "Fishing_Power"
                                            else:
                                                if temp == 0:
                                                    if "Catching" not in save.ItemToDisplayStats:
                                                        t = save.ItemDefinitionsGET
                                                        t = "HATCHET" == t[save.ItemToDisplayStats].Type
                                                    else:
                                                        t = true
                                                else:
                                                    t = false
                                                if t:
                                                    this._DummyList2[0] = "Catching_Power"
                                                else:
                                                    if temp == 0:
                                                        if "Trapping" not in save.ItemToDisplayStats:
                                                            t = save.ItemDefinitionsGET
                                                            t = "HATCHET" == t[save.ItemToDisplayStats].Type
                                                        else:
                                                            t = true
                                                    else:
                                                        t = false
                                                    if t:
                                                        this._DummyList2[0] = "Trapping_Power"
                                                    else:
                                                        if temp == 0:
                                                            if "Worship" not in save.ItemToDisplayStats:
                                                                temp = save.ItemDefinitionsGET
                                                                temp = "HATCHET" == temp[save.ItemToDisplayStats].Type
                                                            else:
                                                                temp = true
                                                        else:
                                                            temp = false
                                                        if temp:
                                                            this._DummyList2[0] = "Worship_Power"
                                    if this._DummyList2[1] > 0:
                                        if this._DummyList2[0] in this._DummyList3:
                                            this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][floor(this._DummyRepeatIndex
                                              + 1)] += this._DummyList2[1]
                                        else:
                                            this._DummyList3.push(this._DummyList2[0])
                                            this._DummyList2.push(this._DummyList2[1])
                                            this._DummyList2[floor(2
                                              - this._DummyRepeatIndex)] = 0
                                            this._DummyList2[3] = 0
                                            this._DummyList.push(this._DummyList2)
                                        this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][3] = this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][1]
                                          + this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][2]
                    this._ScrollCircleINFO[43] = this._DummyList
                    this._ScrollCircleINFO[45] = 1
```

**Uses:** `GemShop`, `IsXYmouseWithinBounds`, `PlaySound`, `Thingies`, `_customEvent_StuffWhatever`, `addImgInst`, `indexOf`, `push`, `substring`  
**Reads:** `CustomLists`, `GemItemsPurchased`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `MenuType`, `MenuType2TabSelected`, `ObolEquippedMap`, `ObolEquippedOrder`, `PixelHelperActor`  

### init

**Tables:** `AnimationOffsets[0]`, `AnimationOffsets[1]`, `AnimationOffsets[2]`, `AnimationOffsets[3]`, `AnimationOffsets[4]`, `AnimationOffsets[5]`, `AnimationOffsets[6]`, `AnimationOffsets[7]`, `AnimationOffsets[8]`, `AnimationOffsets[9]`, `ClassAccountBonus[*][0]`, `ClassNames`, `CoinStrings`, `ItemToCraftNAME`, `ItemToCraftNAME[*]`, `ItemToCraftNAME[*][*]`, `MapType[0]`, `MapType[1]`, `ObolXYcoords[0][*][2]`, `ObolXYcoords[0][*][3]`, `ObolXYcoords[1][*][2]`, `ObolXYcoords[1][*][3]`, `ShopLocations`, `ShopNames[*]`, `ShopNames[*][0]`, `ShopNames[*][1]`, `ShopNames[*][2]`, `ShopNames[*][3]`, `SkillLvReqSymbol[*]`, `StatueInfo`, `StatueInfo[*][0]`, `StatueInfo[*][1]`, `StatueInfo[*][2]`, `TalentDescLANG[*]`, `TalentDescriptions`, `TalentIconNames`, `TalentNamesLANG[*]`, `TalentOrder[*]`

```python
Number2Letter_entry = save.Number2Letter[floor(Language())]
this.actor.anchorToScreen()
t = cache.DNSM
t.TotStatMAP = new StringMap()
t = cache.DNSM
t.TotStatSkMAP = new StringMap()
if len(save.ForgeItemOrder) != 0 and "Oil" in str(save.ForgeItemOrder[2]):
    save.ForgeItemOrder[0] = "Blank"
    save.ForgeItemQuantity[0] = 0
    save.ForgeItemOrder[2] = "Blank"
    save.ForgeItemQuantity[2] = 0
runLater(100, this.actor):
    this.actor.setX(0)
    this.actor.setY(0)
save.DummyNumber = TalentCalc(0 = HEALTH BOOSTER)
getFont(95).set_letterSpacing(0)
this._MoneyOwned2 = -1
save.DummyPixelType = 0
save.PixelHelperActor[0] = this.actor
createRecycledActor(
    getActorType(38), 0, 0, 0
)
this._SintimeElapsed = 0
i = getValueForScene(
    save.SceneEvents_n, "_DefaultExpType"
)
save.ExpType = i
createRecycledActor(
    getActorType(116), 0, 0, 0
)
if save.SkillTabSelected <= 0:
    this._TabIndex0to5 = 5
elif save.SkillTabSelected in ReturnClasses(str(save.CharacterClass)):
    this._TabIndex0to5 = ReturnClasses(str(save.CharacterClass)).indexOf(save.SkillTabSelected)
else:
    this._TabIndex0to5 = 0
this._UserInputto = str(save.CharacterClass)
this._MoneyNumbers = []
this._dummytext = ""
this._PlayerInfoFrame0 = []
this._PlayerInfoFrame0.push(0)
this._PlayerInfoFrame0.push(0)
this._DummyXY = []
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._MoneyNumbers.push(addImgInst("Blank.png"))
this._ItemToCraftID = []
this._ItemToCraftID.push(0)
this._ItemToCraftID.push(0)
this._ItemToCraftID.push(0)
this._ItemToCraftID.push(0)
this._ClassIcons = []
this._ClassIcons.push(addImgInst("Blank.png"))
this._ScreenCircleEngaged = 0
this._DummyNumber = 0
this._CanMakeItem = 0
this._AnvilItemTabsUnlocked = save.CurrenciesOwned.AnvilTabsOwned
this._ScrollCircleTAB = 0
this._ExpTypeTEMP = 0
this._ScrollCircleINFO = []
this._ScrollCircleINFO.push(134)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(154)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._DummyList = []
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._DummyList.push(1)
this._ScrollCircleINFO.push(this._DummyList)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push("Blank")
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(-1)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0.5)
this._ScrollCircleINFO.push(1)
if save.CurrentMap == 0:
    save.MenuType2TabSelected = 0
elif save.CurrentMap in CustomLists.ShopLocations:
    save.MenuType2TabSelected = CustomLists.ShopLocations.indexOf(save.CurrentMap)
else:
    save.MenuType2TabSelected = 0
this._ShopNames = CustomLists.ShopNames[floor(save.MenuType2TabSelected)]
this._ScrollCircleINFO.push(save.MenuType2TabSelected)
this._ScrollCircleINFO.push(134)
this._ScrollCircleINFO.push(134)
this._ScrollCircleINFO.push(134)
this._ScrollCircleINFO.push(134)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push("Blank")
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._ScrollCircleINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._ScrollCircleINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._ScrollCircleINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._ScrollCircleINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._ScrollCircleINFO.push(this._DummyList)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push([])
this._ScrollCircleINFO.push([])
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(save.OptionsList[1])
this._DummyList2 = []
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._ScrollCircleINFO.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0.5)
this._ScrollCircleINFO.push(this._DummyList2)
this._ScrollCircleINFO.push(addImgInst("emptymana.png"))
setOriginForImage(this._ScrollCircleINFO[51], 0, 0)
this._ScrollCircleINFO[51].set_scaleX(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(addImgInst("UIename1.png"))
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(save.InventorySlotsOwned)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push([])
this._ScrollCircleINFO.push("Blank")
this._ScrollCircleINFO.push(new StringMap())
this._ScrollCircleINFO.push(0)
this._DummyList2 = []
if Dungon() != -1:
    this._DummyList2.push(addImgInst("Blank.png"))
    this._DummyList2.push(addImgInst("Blank.png"))
    this._DummyList2.push(addImgInst("Blank.png"))
    this._DummyList2.push(addImgInst("Blank.png"))
    this._DummyList2.push(addImgInst("Blank.png"))
    this._DummyList2.push(addImgInst("Blank.png"))
else:
    this._DummyList2.push(addImgInst("SkillInfo2.png"))
    this._DummyList2.push(addImgInst("SkillInfo2.png"))
    this._DummyList2.push(addImgInst("SkillInfo2.png"))
    this._DummyList2.push(addImgInst("SkillInfo3.png"))
    this._DummyList2.push(addImgInst("SkillInfo4.png"))
    this._DummyList2.push(addImgInst("SkillInfo5.png"))
this._ScrollCircleINFO.push(this._DummyList2)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(new StringMap())
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(1)
runLater(530, this.actor):
    this._ScrollCircleINFO[68] = 0
this._ScrollCircleINFO.push(1)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push([])
this._ScrollCircleINFO.push([])
this._DummyList = []
this._DummyList2 = []
this._DummyList2.push(-1)
this._DummyList2.push(-1)
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push(-1)
this._DummyList2.push(-1)
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push(-1)
this._DummyList2.push(-1)
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push(-1)
this._DummyList2.push(-1)
this._DummyList.push(this._DummyList2)
this._ScrollCircleINFO.push(this._DummyList)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(-1)
this._ScrollCircleINFO.push(1)
this._ScrollCircleINFO.push(-1)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push([])
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(100)
this._ScrollCircleINFO.push(-1)
this._ScrollCircleINFO.push(0)
this._ScrollCircleINFO.push(0)
this._ActorsToBeKilled = []
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._ActorsToBeKilled.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._ActorsToBeKilled.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._ActorsToBeKilled.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._ActorsToBeKilled.push(this._DummyList)
this._PixelQueueSEND = 1
this._MenuType2TabPage = 0
this._dummynumber3 = 0
this._AnvilImgInstNames = []
this._MenuType2TabPageTEMP = 0
this._ScrollCircleY = 134
this._DummyList = ReturnClasses(this._UserInputto)
this._ClassIcon = addImgInst("ClassIcons" + this._UserInputto + ".png")
this._CancelClick = 0
this._TriggerCraft = 0
this._ShowItems = 0
this._SpentPoints = []
for r in range(6):
    this._DummyRepeatIndex = r
    if r < 5:
        if len(this._DummyList) > r:
            this._dummynumber = 0
            for index in range(15):
                this._dummynumber += save.SkillLevels[floor(CustomLists.TalentOrder[floor(index
                  + 15 * (this._DummyList[floor(this._DummyRepeatIndex)] - 1))])]
            this._SpentPoints.push(max(0, this._dummynumber))
        else:
            this._SpentPoints.push(0)
    else:
        this._dummynumber = 0
        for index2 in range(65): # walks save.SkillLevels[615..679]
            this._dummynumber += save.SkillLevels[index2 + 615]
        this._SpentPoints.push(this._dummynumber)
this._AvailablePoints = []
this._AvailablePoints = TotalTalentPoints(this._SpentPoints)
this._ScrollCircleINFO[60] = this._AvailablePoints
this._MoneyNumbersON = []
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._MoneyNumbers.push(0)
this._MoneyNumbersON.push(0)
this._ListofListsQuantity = []
this._ListofNumbersQuantity = []
this._DummyList = []
this._SineTimes = []
this._SineTimes.push(0)
this._SineTimes.push(0)
this._SineTimes.push(0)
this._SineTimes.push(0)
this._ButtonBrightness = []
this._ButtonBrightness.push(0)
this._ButtonBrightness.push(0)
this._ButtonBrightness.push(0)
this._ButtonBrightness.push(0)
this._ButtonBrightness.push(0)
this.actor.moveToLayer(Script.engine.getLayerByName("Fronte"))
runLater(50, this.actor):
    this.actor.moveToTop()
    save.PixelHelperActor[1].moveToTop()
    save.PixelHelperActor[3].moveToTop()
    save.PixelHelperActor[6].moveToLayer(Script.engine.getLayerByName("Fronte"))
    save.PixelHelperActor[6].moveToTop()
    save.PixelHelperActor[7].moveToLayer(Script.engine.getLayerByName("Fronte"))
    save.PixelHelperActor[7].moveToTop()
    save.PixelHelperActor[8].moveToLayer(Script.engine.getLayerByName("Fronte"))
    save.PixelHelperActor[8].moveToTop()
    save.PixelHelperActor[9].moveToLayer(Script.engine.getLayerByName("Fronte"))
    save.PixelHelperActor[9].moveToTop()
    save.PixelHelperActor[21].moveToLayer(Script.engine.getLayerByName("Fronte"))
    save.PixelHelperActor[21].moveToTop()
    save.PixelHelperActor[22].moveToLayer(Script.engine.getLayerByName("Fronte"))
    save.PixelHelperActor[22].moveToTop()
t = save.WeeklyBoss
n = indexOf_value
if null != t[n]:
    t = save.WeeklyBoss
    if t[indexOf_value] == 0:
        this._UImain = addImgInst("UImain.png")
    else:
        u = save.Number2Letter
        t = save.WeeklyBoss
        this._UImain = addImgInst("UImain_" + u[floor(t[indexOf_value])] + ".png")
elif getCurrentSceneName().indexOf("Tutorial") == 0:
    this._UImain = addImgInst("UImain_a.png")
else:
    this._UImain = addImgInst("UImain.png")
attachImageToActor(this._UImain, this.actor, 0, 474, 1)
this._HpBar = addImgInst("BarR2.png")
AdjustImgInst("width", this._HpBar, 5000)
this._DummyNumber = PlayerHPmax()
AdjustImgInst(
    "width", this._HpBar, 100
    * round(
        218
        * min(
            save.PlayerHP
            / PlayerHPmax(), 1
        )
    )
)
attachImageToActor(this._HpBar, this.actor, 169, 481, 1)
this._MpBar = addImgInst("BarB2.png")
AdjustImgInst(
    "width", this._MpBar, 100
    * round(
        218
        * min(
            save.PlayerMP
            / PlayerMPmax(), 1
        )
    )
)
attachImageToActor(this._ScrollCircleINFO[51], this.actor, 169, 500, 1)
attachImageToActor(this._MpBar, this.actor, 169, 500, 1)
this._ExpBar = addImgInst("BarY2.png")
AdjustImgInst(
    "width", this._ExpBar, 100
    * round(
        218
        * min(
            save.Exp0[floor(save.ExpType)]
            / save.ExpReq0[floor(save.ExpType)], 1
        )
    )
)
attachImageToActor(this._ExpBar, this.actor, 169, 519, 1)
for r in range(5):
    this.actor.setValue(
        "ActorEvents_29", "_UIbutton" + (r + 1),
        addImgInst("UIbuttons" + (r + 1) + ".png")
    )
    if Language() >= 0:
        if "UIbuttonsa1" == "UIbuttons" + Number2Letter_entry + (r + 1):
            this.actor.setValue(
                "ActorEvents_29", "_UIbutton" + (r + 1),
                addImgInst("UIbuttons" + (r + 1) + ".png")
            )
        else:
            this.actor.setValue(
                "ActorEvents_29", "_UIbutton" + (r + 1),
                addImgInst("UIbuttons" + Number2Letter_entry + (r + 1) + ".png")
            )
    attachImageToActor(
        this.actor.getValue("ActorEvents_29", "_UIbutton"
          + (r + 1)), this.actor, round(65
          * r + 76 * floor(r / 4) + 554), 480, 1
    )
this._UIinventory = []
this._UIinventoryOn = []
this._UIinventory.push(addImgInst("UIinventory.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryTabs1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryTabs2.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryTabs3.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryTabs4.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryTabs5.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryEquips.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Coins1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Coins2.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Coins3.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Coins4.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Coins5.png"))
this._UIinventoryOn.push(0)
this._InventoryOrderImgInst = []
for r in range(16):
    this._UIinventory.push(addImgInst(save.InventoryOrder[floor(r
      + 16 * save.InventorySelected)]
      + ".png"))
    this._UIinventoryOn.push(0)
    this._InventoryOrderImgInst.push(str(save.InventoryOrder[floor(r
      + 16 * save.InventorySelected)]))
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
for r in range(16):
    this._DummyRepeatIndex = r
    if save.ItemQuantity[floor(r + 16 * save.InventorySelected)] < 0:
        save.ItemQuantity[floor(r + 16 * save.InventorySelected)] = 1
    save.ItemQuantity[floor(r + 16
      * save.InventorySelected)] = round(save.ItemQuantity[floor(r
      + 16 * save.InventorySelected)])
    this._ListofNumbersQuantity[r] = save.ItemQuantity[floor(r
      + 16 * save.InventorySelected)]
    this._dummytext = str(save.ItemQuantity[floor(r + 16 * save.InventorySelected)])
    this._DummyList = []
    for index3 in range(len(this._dummytext)):
        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
          - 1 - index3) + "_w.png"))
    this._UIinventory.push(this._DummyList)
    this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIskills.png"))
this._UIinventoryOn.push(0)
this._DummyList = ReturnClasses(this._UserInputto)
this._ListofNumbersQuantity[17] = this._UserInputto
s = 0
indexOf_value = "set" + save.GetPlayersUsernames.indexOf(save.UserInfo[0])
while s < 5:
    r = s
    s += 1
    if r < len(this._DummyList):
        this._UIinventory.push(addImgInst("UISkillTabs" + this._DummyList[r] + ".png"))
    else:
        this._UIinventory.push(addImgInst("Blank.png"))
    this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UISkillTabs0.png"))
this._UIinventoryOn.push(0)
this._SkillTabSelectedd = save.SkillTabSelected
for r in range(15):
    if save.SkillTabSelected <= 0:
        if r < 14 and r != 10:
            if save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(r - floor(r / 10) + 615 + 13 * (0 - save.SkillTabSelected))])] != -1:
                this._UIinventory.push(addImgInst("UISkillIcon"
                  + CustomLists.TalentOrder[floor(r
                  - floor(r / 10) + 615 + 13
                  * (0 - save.SkillTabSelected))]
                  + ".png"))
            else:
                this._UIinventory.push(addImgInst("UISkillIconLocke.png"))
        elif r == 10:
            this._UIinventory.push(addImgInst("UISkillIconLEFT.png"))
        else:
            this._UIinventory.push(addImgInst("UISkillIconRIGHT.png"))
    elif save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(r + 15 * (save.SkillTabSelected - 1))])] != -1:
        this._UIinventory.push(addImgInst("UISkillIcon"
          + CustomLists.TalentOrder[floor(r + 15 * (save.SkillTabSelected - 1))]
          + ".png"))
    else:
        this._UIinventory.push(addImgInst("UISkillIconLocke.png"))
    this._UIinventoryOn.push(0)
for r in range(15):
    this._UIinventory.push(addImgInst("UISkillLv.png"))
    this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UISkillUpgrade.png"))
GrowImgInstREAL(this._UIinventory[97], 1, 1, 1, "OriginCentered")
this._UIinventoryOn.push(0)
this._SkillIconSelectedFILLER = -1
this._SkillIconSelected = -1
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._CoinStrings = CustomLists.CoinStrings
attachImageToActor(this._ClassIcon, this.actor, 9, 497, 1)
this._ItemsOwnedMap = new StringMap()
this._ItemsOwnedMap.Blank = 0
for r in range(len(save.InventoryOrder)): # walks save.ItemQuantity[0..len(save.InventoryOrder) - 1]
    if "Blank" != save.InventoryOrder[r]:
        this._dummytext = str(save.InventoryOrder[r])
        this._DummyNumber = save.ItemQuantity[r]
        if this._dummytext in this._ItemsOwnedMap:
            t = this._ItemsOwnedMap
            n = this._dummytext
            t[n] = this._ItemsOwnedMap[this._dummytext] + this._DummyNumber
        else:
            this._ItemsOwnedMap[this._dummytext] = this._DummyNumber
    elif r < save.InventorySlotsOwned:
        this._dummytext = "Blank"
        t = this._ItemsOwnedMap
        n = this._dummytext
        t[n] = this._ItemsOwnedMap[this._dummytext] + 1
this._ItemStatsDisplayOrder = []
this._ItemStatsDisplayOrder.push("Type")
this._ItemStatsDisplayOrder.push("Speed")
this._ItemStatsDisplayOrder.push("Weapon_Power")
this._ItemStatsDisplayOrder.push("STR")
this._ItemStatsDisplayOrder.push("AGI")
this._ItemStatsDisplayOrder.push("WIS")
this._ItemStatsDisplayOrder.push("LUK")
this._ItemStatsDisplayOrder.push("Reach")
this._ItemStatsDisplayOrder.push("Defence")
this._ItemStatsDisplayOrder.push("UQ1txt")
this._ItemStatsDisplayOrder.push("UQ2txt")
this._ItemStatsDisplayOrder.push("Upgrade_Slots_Left")
this._ItemToCraftNAME = []
for r in range(len(CustomLists.ItemToCraftNAME)):
    this._DummyRepeatIndex = r
    this._DummyList = []
    for index4 in range(len(CustomLists.ItemToCraftNAME[floor(this._DummyRepeatIndex)])):
        this._DummyList.push(CustomLists.ItemToCraftNAME[floor(this._DummyRepeatIndex)][index4])
    this._ItemToCraftNAME.push(this._DummyList)
this._DummyList3 = CustomLists.ItemToCraftCostTYPE()
this._ItemToCraftCostsNAMES = []
for r in range(len(this._DummyList3)):
    this._DummyRepeatIndex = r
    this._DummyList2 = []
    for index5 in range(len(this._DummyList3[floor(this._DummyRepeatIndex)])):
        this._DummyRepeatIndex2 = index5
        this._DummyList = []
        for index6 in range(len(this._DummyList3[floor(this._DummyRepeatIndex)][floor(this._DummyRepeatIndex2)])):
            this._DummyList.push(this._DummyList3[floor(this._DummyRepeatIndex)][floor(this._DummyRepeatIndex2)][index6][0])
        this._DummyList2.push(this._DummyList)
    this._ItemToCraftCostsNAMES.push(this._DummyList2)
this._ItemToCraftCostsAMOUNTS = []
temp = len(this._DummyList3)
for r in range(temp):
    this._DummyRepeatIndex = r
    this._DummyList2 = []
    for index7 in range(len(this._DummyList3[floor(this._DummyRepeatIndex)])):
        this._DummyRepeatIndex2 = index7
        this._DummyList = []
        for index8 in range(len(this._DummyList3[floor(this._DummyRepeatIndex)][floor(this._DummyRepeatIndex2)])):
            this._DummyList.push(this._DummyList3[floor(this._DummyRepeatIndex)][floor(this._DummyRepeatIndex2)][index8][1])
        this._DummyList2.push(this._DummyList)
    this._ItemToCraftCostsAMOUNTS.push(this._DummyList2)
this._UISmithing = []
this._UISmithingOn = []
this._UISmithing.push(addImgInst("UISmithingTOP.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingTabs1.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingTabs2.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingTabs3.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingTabs4.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingTabs5.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingSLOTS1.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingSLOTS1.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingSLOTS1.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingSLOTS1.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingBODY1.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingBODY2.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UISmithingBarFill1.png"))
this._UISmithingOn.push(0)
GrowImgInstREAL(this._UISmithing[12], 100, 0, 0.01, "none")
this._UISmithing.push(addImgInst("UISmithingBarFill1.png"))
this._UISmithingOn.push(0)
GrowImgInstREAL(this._UISmithing[13], 100, 0, 0.01, "none")
this._UISmithing.push(addImgInst("UISmithingBarFill1.png"))
this._UISmithingOn.push(0)
GrowImgInstREAL(this._UISmithing[14], 100, 0, 0.01, "none")
this._UISmithing.push(addImgInst("UISmithingBarFill1.png"))
this._UISmithingOn.push(0)
GrowImgInstREAL(this._UISmithing[15], 100, 0, 0.01, "none")
this._UISmithing.push(addImgInst("UIButtonUpgrade.png"))
this._UISmithingOn.push(0)
this._FurnaceUpgradeText = []
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("Shadow.png"))
this._UISmithingOn.push(0)
save.MenuType2TabSelected = 0
for r in range(12): # walks save.ForgeItemOrder[0..11]
    this._UISmithing.push(addImgInst(save.ForgeItemOrder[r] + ".png"))
    this._UISmithingOn.push(0)
    this._InventoryOrderImgInst.push(str(save.ForgeItemOrder[r]))
for r in range(12): # walks save.ForgeItemQuantity[0..11]
    this._DummyRepeatIndex = r
    if save.ForgeItemQuantity[r] > 999999999:
        save.ForgeItemQuantity[r] = 999999999
    if save.ForgeItemQuantity[r] < 0:
        save.ForgeItemQuantity[r] = 0
    save.ForgeItemQuantity[r] = round(save.ForgeItemQuantity[r])
    this._ListofNumbersQuantity[r + 16] = round(save.ForgeItemQuantity[r])
    this._dummytext = str(save.ForgeItemQuantity[r])
    this._DummyList = []
    for index9 in range(len(this._dummytext)):
        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
          - 1 - index9) + "_w.png"))
    this._UISmithing.push(this._DummyList)
    this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UIButtonUpgrade.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UIButtonUpgrade.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UIButtonUpgrade.png"))
this._UISmithingOn.push(0)
this._UISmithing.push(addImgInst("UItalAz2.png"))
this._UISmithingOn.push(0)
this._ForgeIntervalProgressTEMP = []
this._ForgeIntervalProgressTEMP.push(0)
this._ForgeIntervalProgressTEMP.push(0)
this._ForgeIntervalProgressTEMP.push(0)
this._ForgeIntervalProgressTEMP.push(0)
this._FurnaceUpgradeText.push("NEW_FORGE_SLOT|OPENS_ANOTHER_SLOT|TO_SMELT_ORES_IN")
this._FurnaceUpgradeText.push("ORE_CAPACITY_BOOST|INCREASES_MAX_ORES|PER_SLOT_BY_")
this._FurnaceUpgradeText.push("FORGE_SPEED|ORES_ARE_TURNED_TO|BARS_+5%_FASTER")
this._FurnaceUpgradeText.push("FORGE_EXP_GAIN|+1%_EXP_GAIN_FROM|ANVIL_PRODUCTION")
this._FurnaceUpgradeText.push("BAR_BONANZA|+1%_CHANCE_TO_MAKE|AN_EXTRA_BAR")
this._FurnaceUpgradeText.push("PUFF_PUFF_GO|+1%_FOR_A_CARD|DROP_WHEN_FORGING")
this._UIAnvil = []
this._UIAnvilOn = []
this._UIAnvil.push(addImgInst("UIAnvilBodyItems.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilArrowsG1.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilArrowsG2.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilItemTabs1.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilItemTabs2.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilItemTabs3.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilItemTabs4.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilItemTabs5.png"))
this._UIAnvilOn.push(0)
for r in range(16):
    if save.AnvilCraftStatus[0][r] >= 0:
        this._UIAnvil.push(addImgInst(this._ItemToCraftNAME[0][r] + ".png"))
    elif save.AnvilCraftStatus[0][r] == -1:
        this._UIAnvil.push(addImgInst("Qmark.png"))
    else:
        this._UIAnvil.push(addImgInst("Blank.png"))
    this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilScrollCircle1.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilTitleCards1.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilBodyCraft1.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilBodyCraftTabs1.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilBodyCraftTabs2.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilBodyCraftTabs2.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilBodyCraftTabs2.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("Blank.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("Blank.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("Blank.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("Blank.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("Blank.png"))
this._UIAnvilOn.push(0)
this._UIAnvil.push(addImgInst("UIAnvilCraftButton.png"))
this._UIAnvilOn.push(0)
setFilterForImage(
    this._UIAnvil[36],
    createSaturationFilter(0)
)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._DummyList = []
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIAnvil.push(this._DummyList)
this._AnvilImgInstNames.push("temp")
this._UIAnvilOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryEquipTabs1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryEquipTabs2.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIinventoryEquipTabs3.png"))
this._UIinventoryOn.push(0)
for r in range(8):
    if "Blank" == str(save.EquipmentOrder[floor(this._MenuType2TabPage)][r]):
        this._UIinventory.push(addImgInst("EquipmentTransparent"
          + min(r + 1 + 8 * this._MenuType2TabPage, 17)
          + ".png"))
        this._InventoryOrderImgInst.push("EquipmentTransparent"
          + min(r + 1 + 8 * this._MenuType2TabPage, 17)
          + ".png")
    else:
        this._UIinventory.push(addImgInst(save.EquipmentOrder[floor(this._MenuType2TabPage)][r]
          + ".png"))
        this._InventoryOrderImgInst.push(str(save.EquipmentOrder[floor(this._MenuType2TabPage)][r]))
    this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Shadow.png"))
this._UIinventoryOn.push(0)
this._InventoryOrderImgInst.push(0)
this._InventoryOrderImgInst.push(save.EquipmentOrder[0][0])
this._InventoryOrderImgInst.push(save.EquipmentOrder[0][1])
this._InventoryOrderImgInst.push(0)
this._InventoryOrderImgInst.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
runLater(10, this.actor):
    this._UIinventory[146] = save.PlayerImgInst[0]
    this._UIinventoryOn.push(0)
    this._UIinventory[147] = save.PlayerImgInst[1]
    this._UIinventoryOn.push(0)
    this._UIinventory[148] = save.PlayerImgInst[2]
    this._UIinventoryOn.push(0)
    this._UIinventory[149] = save.PlayerImgInst[3]
    this._UIinventoryOn.push(0)
    this._UIinventory[150] = save.PlayerImgInst[4]
    this._UIinventoryOn.push(0)
    this._UIinventory[151] = save.PlayerImgInst[5]
    this._UIinventoryOn.push(0)
    this._UIinventory[152] = save.PlayerImgInst[6]
    this._UIinventoryOn.push(0)
    this._UIinventory[153] = save.PlayerImgInst[7]
    this._UIinventoryOn.push(0)
    AdjustImgInst("width", this._UIinventory[146], 100)
    AdjustImgInst("height", this._UIinventory[146], 100)
    AdjustImgInst("width", this._UIinventory[147], 100)
    AdjustImgInst("height", this._UIinventory[147], 100)
    AdjustImgInst("width", this._UIinventory[148], 100)
    AdjustImgInst("height", this._UIinventory[148], 100)
    AdjustImgInst("width", this._UIinventory[149], 100)
    AdjustImgInst("height", this._UIinventory[149], 100)
    AdjustImgInst("width", this._UIinventory[150], 100)
    AdjustImgInst("height", this._UIinventory[150], 100)
    AdjustImgInst("width", this._UIinventory[151], 100)
    AdjustImgInst("height", this._UIinventory[151], 100)
    AdjustImgInst("width", this._UIinventory[152], 100)
    AdjustImgInst("height", this._UIinventory[152], 100)
    AdjustImgInst("width", this._UIinventory[153], 100)
    AdjustImgInst("height", this._UIinventory[153], 100)
this._UIinventory.push(addImgInst("ItemDescriptionBoxTOP.png"))
this._UIinventoryOn.push(0)
for r in range(15):
    this._UIinventory.push(addImgInst("ItemDescriptionBoxMID.png"))
    this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("ItemDescriptionBoxBOT.png"))
this._UIinventoryOn.push(0)
if Language() < 0:
    this._SkillIconNames = CustomLists.TalentIconNames
    this._SkillIconDescription = CustomLists.TalentDescriptions
else:
    this._SkillIconNames = CustomLists.TalentNamesLANG[floor(Language())]
    this._SkillIconDescription = CustomLists.TalentDescLANG[floor(Language())]
this._DummyList = []
this._DummyList3 = []
this._DummyList2 = []
this._DummyList2.push("Weapon_Power")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("Mining_Power")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("Choppin_Power")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("FILLERlol")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("STR")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("AGI")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("WIS")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("LUK")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("Defence")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
this._DummyList2 = []
this._DummyList2.push("Reach")
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList2.push(0)
this._DummyList3.push(this._DummyList2[0])
this._DummyList.push(this._DummyList2)
for r in range(2):
    this._DummyRepeatIndex = r
    for o in range(len(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)])):
        if "ObolLocked" != str(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][o]).substring(0, 10)
            and "Blank" != save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][o]:
            this._DummyRepeatIndex2 = o
            save.ItemToDisplayStats = str(save.ObolEquippedOrder[floor(this._DummyRepeatIndex)][o])
            n = Engine.engine
            save.ItemMapToDisplayStats = save.ObolEquippedMap[floor(this._DummyRepeatIndex)][o]
            for o in range(9):
                this._DummyList2 = []
                this._DummyText = str(this._ItemStatsDisplayOrder[o + 2])
                t = save.ItemMapToDisplayStats
                if this._DummyText in save.ItemMapToDisplayStats and o < 7:
                    this._DummyList2.push(this._DummyText)
                    u = this._DummyList2
                    t = save.ItemDefinitionsGET
                    u.push(
                        t[save.ItemToDisplayStats][this._DummyText]
                        + save.ItemMapToDisplayStats[this._DummyText]
                    )
                elif o < 7:
                    this._DummyList2.push(this._DummyText)
                    t = this._DummyList2
                    u = save.ItemDefinitionsGET
                    t.push(u[save.ItemToDisplayStats][this._DummyText])
                else:
                    n = save.ItemDefinitionsGET
                    t = save.ItemToDisplayStats
                    if "0" != n[t][this._DummyText]:
                        n = save.ItemMapToDisplayStats
                        t = StringTools.replace(this._DummyText, "txt", "val")
                        if t in save.ItemMapToDisplayStats:
                            n = this._DummyList2
                            t = save.ItemDefinitionsGET
                            n.push(t[save.ItemToDisplayStats][this._DummyText])
                            n = this._DummyList2
                            t = save.ItemDefinitionsGET
                            t = t[save.ItemToDisplayStats]
                            t = t[StringTools.replace(this._DummyText, "txt", "val")]
                            n.push(t + save.ItemMapToDisplayStats[StringTools.replace(this._DummyText, "txt", "val")])
                        else:
                            n = this._DummyList2
                            t = save.ItemDefinitionsGET
                            n.push(t[save.ItemToDisplayStats][this._DummyText])
                            n = this._DummyList2
                            t = save.ItemDefinitionsGET
                            t = t[save.ItemToDisplayStats]
                            n.push(t[StringTools.replace(this._DummyText, "txt", "val")])
                    else:
                        this._DummyList2.push("NULL")
                        this._DummyList2.push(0)
                if o == 0:
                    if "Mining" not in save.ItemToDisplayStats:
                        n = save.ItemDefinitionsGET
                        n = "PICKAXE" == n[save.ItemToDisplayStats].Type
                    else:
                        n = true
                else:
                    n = false
                if n:
                    this._DummyList2[0] = "Mining_Power"
                else:
                    if o == 0:
                        if "Choppin" not in save.ItemToDisplayStats:
                            n = save.ItemDefinitionsGET
                            n = "HATCHET" == n[save.ItemToDisplayStats].Type
                        else:
                            n = true
                    else:
                        n = false
                    if n:
                        this._DummyList2[0] = "Choppin_Power"
                    else:
                        if o == 0:
                            if "Fishing" not in save.ItemToDisplayStats:
                                n = save.ItemDefinitionsGET
                                n = "HATCHET" == n[save.ItemToDisplayStats].Type
                            else:
                                n = true
                        else:
                            n = false
                        if n:
                            this._DummyList2[0] = "Fishing_Power"
                        else:
                            if o == 0:
                                if "Catching" not in save.ItemToDisplayStats:
                                    n = save.ItemDefinitionsGET
                                    n = "HATCHET" == n[save.ItemToDisplayStats].Type
                                else:
                                    n = true
                            else:
                                n = false
                            if n:
                                this._DummyList2[0] = "Catching_Power"
                            else:
                                if o == 0:
                                    if "Trapping" not in save.ItemToDisplayStats:
                                        n = save.ItemDefinitionsGET
                                        n = "HATCHET" == n[save.ItemToDisplayStats].Type
                                    else:
                                        n = true
                                else:
                                    n = false
                                if n:
                                    this._DummyList2[0] = "Trapping_Power"
                                else:
                                    if o == 0:
                                        if "Worship" not in save.ItemToDisplayStats:
                                            o = save.ItemDefinitionsGET
                                            o = "HATCHET" == o[save.ItemToDisplayStats].Type
                                        else:
                                            o = true
                                    else:
                                        o = false
                                    if o:
                                        this._DummyList2[0] = "Worship_Power"
                if this._DummyList2[1] > 0:
                    if this._DummyList2[0] in this._DummyList3:
                        this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][floor(this._DummyRepeatIndex
                          + 1)] += this._DummyList2[1]
                    else:
                        this._DummyList3.push(this._DummyList2[0])
                        this._DummyList2.push(this._DummyList2[1])
                        this._DummyList2[floor(2 - this._DummyRepeatIndex)] = 0
                        this._DummyList2[3] = 0
                        this._DummyList.push(this._DummyList2)
                    this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][3] = this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][1]
                      + this._DummyList[this._DummyList3.indexOf(this._DummyList2[0])][2]
this._ScrollCircleINFO[43] = this._DummyList
this._ClassNames = CustomLists.ClassNames
this._ClassAccountBonuses = []
for r in range(41):
    this._ClassAccountBonuses.push(CustomLists.ClassAccountBonus[r][0])
this._ImgInstList = []
this._TempKill2Advance = []
temp = len(save.KillsLeft2Advance[floor(save.CurrentMap)])
for r in range(temp):
    if Windwalker("CompassTempest", 0, 0) == 1:
        if r < len(getValueForScene(save.SceneEvents_n, "_PortalsXY")) - 1:
            if Windwalker("CanWeEnterPortal", save.CurrentMap, r) == 0:
                this._DummyList2 = []
                this._DummyRepeatIndex = r
                this._TempKill2Advance.push(1)
                if save.CurrentMap % 50 == 0:
                    this._DummyText = str(round(max(0, Windwalker("TitanKillReqTown", save.CurrentMap, 0)
                      - Windwalker("TotalTitansKilled", 0, 0))))
                    for index10 in range(len(this._DummyText)):
                        this._DummyList2.push(addImgInst(str(this._DummyText).charAt(index10)
                          + "_wB.png"))
                    this._DummyList2.push(addImgInst("KillsSkullB.png"))
                    this._dummynumber2 = 1
                    this._DummyNumber = -15
                    this._dummynumber3 = 16
                else:
                    this._DummyNumber4 = Windwalker(
                        "PortalCostQTY",
                        save.CurrentMap, r
                    )
                    for index11 in range(len(str(this._DummyNumber4))):
                        this._DummyList2.push(addImgInst(str(this._DummyNumber4).charAt(index11)
                          + "_w.png"))
                    this._DummyList2.push(addImgInst("Dust"
                      + Windwalker("PortalCostType", save.CurrentMap, r)
                      + "_x1.png"))
                    this._DummyNumber = -7
                    this._dummynumber2 = 19
                    this._dummynumber3 = 0
                this._ImgInstList.push(this._DummyList2)
                for o in range(len(this._ImgInstList[floor(this._DummyRepeatIndex)])):
                    if len(getValueForScene(save.SceneEvents_n, "_PortalsXY")) != 1:
                        if o < len(this._ImgInstList[floor(this._DummyRepeatIndex)]) - 1:
                            attachImageToActor(
                                this._ImgInstList[floor(this._DummyRepeatIndex)][o],
                                save.OriginPixelActor[0],
                                floor(
                                    max(40, getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                      + 1)][0]) + this._DummyNumber
                                      + 11 + 8 * o - 4 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                      - 2)
                                ),
                                floor(
                                    getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                      + 1)][1] + this._DummyNumber
                                ), 1
                            )
                        else:
                            attachImageToActor(
                                this._ImgInstList[floor(this._DummyRepeatIndex)][o],
                                save.OriginPixelActor[0],
                                floor(
                                    max(40, getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                      + 1)][0]) + (this._DummyNumber
                                      + this._dummynumber3)
                                      + 9 + 8 * o - 4 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                      - 2)
                                ),
                                floor(
                                    getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                      + 1)][1] - this._dummynumber2
                                      + this._DummyNumber
                                ), 1
                            )
            else:
                this._DummyList2 = []
                this._DummyList2.push(addImgInst("Blank.png"))
                this._ImgInstList.push(this._DummyList2)
    elif save.KillsLeft2Advance[floor(save.CurrentMap)][r] > 2000000000:
        this._DummyNumber4 = 2000000000
    elif save.KillsLeft2Advance[floor(save.CurrentMap)][r] < -10000:
        this._DummyNumber4 = -10000
    else:
        this._DummyNumber4 = ceil(save.KillsLeft2Advance[floor(save.CurrentMap)][r])
    this._TempKill2Advance.push(this._DummyNumber4)
    this._DummyRepeatIndex = r
    if this._DummyNumber4 > 0:
        this._DummyList2 = []
        if save.ExpType != 0:
            this._DummyList2.push(addImgInst("L_w.png"))
            this._DummyList2.push(addImgInst("Vd_w.png"))
        for o in range(len(str(this._DummyNumber4))):
            if save.ExpType == 0 and this._DummyNumber4 < 1000:
                this._DummyList2.push(addImgInst(str(this._DummyNumber4).charAt(o)
                  + "_wB.png"))
            else:
                this._DummyList2.push(addImgInst(str(this._DummyNumber4).charAt(o)
                  + "_w.png"))
        if save.ExpType == 0 and this._DummyNumber4 < 1000:
            this._DummyList2.push(addImgInst("KillsSkullB.png"))
        else:
            this._DummyList2.push(addImgInst(str(CustomLists.SkillLvReqSymbol[floor(save.ExpType)])))
        this._dummynumber2 = round(
            1
            + (
                addImgInst(str(CustomLists.SkillLvReqSymbol[floor(save.ExpType)])).get_height()
                  / Engine.SCALE - 14
            ) / 2
        )
        this._DummyNumber = 0
        if "Town" in getCurrentSceneName():
            if "GrasslandaTown" == getCurrentSceneName():
                this._DummyList2[round(len(this._DummyList2)
                  - 1)] = addImgInst("Orangegem2.png")
                this._DummyNumber = -7
            elif "zDesertaTown" == getCurrentSceneName():
                this._DummyList2[round(len(this._DummyList2)
                  - 1)] = addImgInst("Bluegem1.png")
                this._DummyNumber = -8
            elif "ySnowaTown" == getCurrentSceneName():
                this._DummyList2[round(len(this._DummyList2)
                  - 1)] = addImgInst("cryspurp.png")
                this._DummyNumber = -9
            elif "xSpaceaaTown" == getCurrentSceneName():
                this._DummyList2[round(len(this._DummyList2)
                  - 1)] = addImgInst("crysfire.png")
                this._DummyNumber = -11
            elif "wLavaaTown" == getCurrentSceneName():
                this._DummyList2[round(len(this._DummyList2)
                  - 1)] = addImgInst("CrysW.png")
                this._DummyNumber = -9
            elif "vSpiritaTown" == getCurrentSceneName():
                this._DummyList2[round(len(this._DummyList2)
                  - 1)] = addImgInst("Crystal6p.png")
                this._DummyNumber = -9
        this._ImgInstList.push(this._DummyList2)
        r = 0
        while r < len(this._ImgInstList[floor(this._DummyRepeatIndex)]):
            o = r
            r += 1
            if o > 1 and save.ExpType != 0:
                this._dummynumber3 = 3
            else:
                this._dummynumber3 = 0
            if len(getValueForScene(save.SceneEvents_n, "_PortalsXY")) != 1:
                if o < len(this._ImgInstList[floor(this._DummyRepeatIndex)]) - 1:
                    if save.ExpType == 0 and this._DummyNumber4 < 1000:
                        attachImageToActor(
                            this._ImgInstList[floor(this._DummyRepeatIndex)][o],
                            save.OriginPixelActor[0],
                            floor(
                                getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                  + 1)][0] + this._dummynumber3
                                  + 3 + 16 * o - 8 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                  - 2)
                            ),
                            floor(
                                getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                  + 1)][1] - 17
                            ), 2
                        )
                    else:
                        attachImageToActor(
                            this._ImgInstList[floor(this._DummyRepeatIndex)][o],
                            save.OriginPixelActor[0],
                            floor(
                                getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                  + 1)][0] + this._dummynumber3
                                  + 11 + 8 * o - 4 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                                  - 2)
                            ),
                            floor(
                                getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                                  + 1)][1] + this._DummyNumber
                            ), 1
                        )
                elif save.ExpType == 0 and this._DummyNumber4 < 1000:
                    attachImageToActor(
                        this._ImgInstList[floor(this._DummyRepeatIndex)][o],
                        save.OriginPixelActor[0],
                        floor(
                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                              + 1)][0] + this._dummynumber3
                              + 7 + 16 * o - 8 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                              - 2)
                        ),
                        floor(
                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                              + 1)][1] - (this._dummynumber2
                              + 17)
                        ), 2
                    )
                else:
                    attachImageToActor(
                        this._ImgInstList[floor(this._DummyRepeatIndex)][o],
                        save.OriginPixelActor[0],
                        floor(
                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                              + 1)][0] + this._dummynumber3
                              + 13 + 8 * o - 4 * (len(this._ImgInstList[floor(this._DummyRepeatIndex)])
                              - 2)
                        ),
                        floor(
                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[floor(this._DummyRepeatIndex
                              + 1)][1] - this._dummynumber2
                              + this._DummyNumber
                        ), 1
                    )
    else:
        this._DummyList2 = []
        this._DummyList2.push(addImgInst("Blank.png"))
        this._ImgInstList.push(this._DummyList2)
this._PlayerInfoStats = []
this._PlayerInfoStats.push("Max_HP:")
this._PlayerInfoStats.push("Max_MP:")
this._PlayerInfoStats.push("Damage:")
if Dungon() == -1:
    this._PlayerInfoStats.push("STR:")
    this._PlayerInfoStats.push("AGI:")
    this._PlayerInfoStats.push("WIS:")
    this._PlayerInfoStats.push("LUK:")
this._PlayerInfoStats.push("Crit_Chance:")
this._PlayerInfoStats.push("Crit_Damage:")
if Dungon() == -1:
    this._PlayerInfoStats.push("Accuracy:")
    this._PlayerInfoStats.push("Defence:")
else:
    this._PlayerInfoStats.push("Block_Chance:")
this._PlayerInfoStats.push("Movement_Speed:")
this._PlayerInfoStats.push("Drop_Rate:")
if Dungon() == -1:
    this._PlayerInfoStats.push("Class_EXP:")
    if save.CharacterClass == 14:
        this._PlayerInfoStats.push("Extra_Bones:")
    else:
        this._PlayerInfoStats.push("temp")
    if "Tutorial" not in getCurrentSceneName() and prayersReal(5, 0) > 0:
        this._PlayerInfoStats.push("Giant_Mob_Odds:")
    else:
        this._PlayerInfoStats.push("temp")
else:
    this._PlayerInfoStats.push("temp")
    this._PlayerInfoStats.push("temp")
    this._PlayerInfoStats.push("temp")
    this._PlayerInfoStats.push("temp")
    this._PlayerInfoStats.push("temp")
    this._PlayerInfoStats.push("temp")
    this._PlayerInfoStats.push("temp")
    this._PlayerInfoStats.push("temp")
this._NumberOfWeaponsMAP = new StringMap()
this._NumberOfWeaponsMAP["FILLER?"] = 0
this._NumberOfWeaponsMAP.FISTICUFF = 0
t = this._NumberOfWeaponsMAP
t.SPEAR = 2 + this._NumberOfWeaponsMAP.FISTICUFF
t = this._NumberOfWeaponsMAP
t.BOW = 4 + this._NumberOfWeaponsMAP.SPEAR
t = this._NumberOfWeaponsMAP
t.WAND = 2 + this._NumberOfWeaponsMAP.BOW
t = this._NumberOfWeaponsMAP
t.CLASS4 = 1 + this._NumberOfWeaponsMAP.WAND
this._StatueNames = []
this._StatueBarHue = []
for r in range(len(CustomLists.StatueInfo)):
    this._StatueNames.push(CustomLists.StatueInfo[r][0])
    this._StatueNames.push(CustomLists.StatueInfo[r][1])
    this._StatueBarHue.push(CustomLists.StatueInfo[r][2])
this._StatueOddColours = []
this._DummyList = []
this._DummyList.push(5)
this._DummyList.push(1)
this._DummyList.push(8)
this._DummyList.push(10)
this._DummyList.push(13)
this._DummyList.push(16)
this._DummyList.push(18)
this._StatueOddColours.push(this._DummyList)
this._DummyList = []
this._DummyList.push(-1)
this._StatueOddColours.push(this._DummyList)
if save.CurrentMap == 21:
    this._ItemToCraftID[2] = 1000
    this._ItemToCraftNAME[0][0] = "EquipmentWeapons2"
    this._ItemToCraftCostsNAMES[0][0][0] = "AlienTreetutorial"
    this._ItemToCraftCostsNAMES[0][0][1] = "Starlight"
    this._UIAnvil[8] = addImgInst("EquipmentWeapons2.png")
    this._ItemToCraftCostsAMOUNTS[0][0][0] = 4
    this._ItemToCraftCostsAMOUNTS[0][0][1] = 4
    this._UIAnvil[3] = addImgInst("UIAnvilItemTabs5.png")
    this._UIAnvil[24] = addImgInst("UIAnvilScrollCircle5.png")
    this._UIAnvil[25] = addImgInst("UIAnvilTitleCards5.png")
    this._ItemToCraftNAME[0][18] = "Secretstone"
    this._ItemToCraftCostsNAMES[0][18][0] = "EquipmentWeapons2"
    this._ItemToCraftCostsNAMES[0][18][1] = "Starlight"
    this._ItemToCraftCostsNAMES[0][18][2] = "AlienTreetutorial"
    this._ItemToCraftCostsAMOUNTS[0][18][0] = 2
    this._ItemToCraftCostsAMOUNTS[0][18][1] = 5
    this._ItemToCraftCostsAMOUNTS[0][18][2] = 5
this._TotalFramesPerSpriteForAnimationABC = new StringMap()
this._TotalFramesPerSpriteForAnimationABC[0] = "Combat"
this._TotalFramesPerSpriteForAnimationABC[1] = "Skills"
this._TotalFramesPerSpriteForAnimationABC[2] = "Misc"
this._TotalFramesPerSpriteForAnimationABC[3] = 13
this._NonEnemyMaps = CustomLists.MapType[0]
if save.CurrentMap in this._NonEnemyMaps
    or save.CurrentMap == 42
    or save.CurrentMap == 73
    or save.CurrentMap == 216:
    save.PlayerAutoMoveTOGGLE = 0
this._FightingMaps = CustomLists.MapType[1]
this._Climbing = []
this._Jumping = CustomLists.AnimationOffsets[0]
this._Running = CustomLists.AnimationOffsets[1]
this._Swording = CustomLists.AnimationOffsets[2]
this._Bowman = CustomLists.AnimationOffsets[3]
this._Idle = CustomLists.AnimationOffsets[4]
this._Mining = CustomLists.AnimationOffsets[5]
this._Choppin = CustomLists.AnimationOffsets[6]
this._Punching = CustomLists.AnimationOffsets[7]
this._DieA = CustomLists.AnimationOffsets[8]
this._Wanding = CustomLists.AnimationOffsets[9]
runLater(1000, this.actor):
    pass
if save.CurrentMap == 0:
    runPeriodically(2000, this.actor):
        if save.QuestComplete.Scripticus10 == 0:
            this._dummynumber3 = 2
            if save.KillsLeft2Advance[14][0] < 1:
                this._dummynumber3 = 3
            if save.KillsLeft2Advance[16][0] < 1:
                this._dummynumber3 = 4
            if save.KillsLeft2Advance[19][0] < 1:
                this._dummynumber3 = 5
            if save.KillsLeft2Advance[24][0] < 1:
                this._dummynumber3 = 6
            if save.KillsLeft2Advance[26][0] < 1:
                this._dummynumber3 = 7
            save.QuestStatus.Scripticus10[1] = this._dummynumber3
this._UIinventory.push(addImgInst("UIStatuesBody.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIStatuesTabs1.png"))
this._UIinventoryOn.push(0)
if round(save.OptionsListAccount[69]) == 0:
    this._UIinventory.push(addImgInst("Blank.png"))
else:
    this._UIinventory.push(addImgInst("UIStatuesTabs2.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIStatuesCircle.png"))
this._UIinventoryOn.push(0)
for r in range(4): # walks save.StatueG[0..3]
    if save.StatueLevels[floor(r + this._ScrollCircleINFO[1])][0] != 0:
        if save.StatueG[r] >= 3:
            this._UIinventory.push(addImgInst("StatueZ" + (r + 1) + ".png"))
        elif save.StatueG[r] >= 2:
            this._UIinventory.push(addImgInst("StatueO" + (r + 1) + ".png"))
        else:
            this._UIinventory.push(addImgInst("Statue" + (r + 1) + ".png"))
    else:
        this._UIinventory.push(addImgInst("Blank.png"))
    this._UIinventoryOn.push(0)
for r in range(4):
    if save.StatueLevels[floor(r + this._ScrollCircleINFO[1])][0] != 0:
        this._UIinventory.push(addImgInst("UIStatuesBar.png"))
    else:
        this._UIinventory.push(addImgInst("Blank.png"))
    this._UIinventoryOn.push(0)
for r in range(4):
    if save.StatueLevels[floor(r + this._ScrollCircleINFO[1])][0] != 0:
        if r + this._ScrollCircleINFO[1] in this._StatueOddColours[0]:
            this._UIinventory.push(addImgInst("BarY.png"))
        else:
            this._UIinventory.push(addImgInst("BarR.png"))
    else:
        this._UIinventory.push(addImgInst("Blank.png"))
    this._UIinventoryOn.push(0)
    GrowImgInstREAL(this._UIinventory[183 + r], 0, 100, 0.05, "none")
this._UIinventory.push(addImgInst("ShopBody.png"))
this._UIinventoryOn.push(0)
if Language() >= 0:
    this._UIinventory.push(addImgInst("ShopBuyDesc" + Number2Letter_entry + "1.png"))
else:
    this._UIinventory.push(addImgInst("ShopBuyDesc1.png"))
this._UIinventoryOn.push(0)
if Language() >= 0:
    this._UIinventory.push(addImgInst("ShopSellDesc1" + Number2Letter_entry + ".png"))
else:
    this._UIinventory.push(addImgInst("ShopSellDesc1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst(this._ShopNames[0] + ".png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst(this._ShopNames[1] + ".png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst(this._ShopNames[2] + ".png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst(this._ShopNames[3] + ".png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("ShopScrollWheelY.png"))
this._UIinventoryOn.push(0)
for r in range(24):
    this._UIinventory.push(addImgInst("ClassIcons" + (42 + r) + ".png"))
    this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("BarY.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIObolBase1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIObolTabs1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIObolTabs2.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIObolTabs3.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIObolTabs4.png"))
this._UIinventoryOn.push(0)
for r in range(21):
    if save.Lv0[0] < CustomLists.ObolXYcoords[0][r][3]
        and (save.ObolEquippedOrder[0][r] == "ObolLocked" + (CustomLists.ObolXYcoords[0][r][2] + 1) or "Blank" == save.ObolEquippedOrder[0][r]):
        save.ObolEquippedOrder[0][r] = "ObolLocked"
          + (CustomLists.ObolXYcoords[0][r][2] + 1)
    elif save.ObolEquippedOrder[0][r] == "ObolLocked" + (CustomLists.ObolXYcoords[0][r][2] + 1):
        save.ObolEquippedOrder[0][r] = "Blank"
    this._UIinventory.push(addImgInst(save.ObolEquippedOrder[0][r] + ".png"))
    this._UIinventoryOn.push(0)
    this._InventoryOrderImgInst.push(save.ObolEquippedOrder[0][r])
for r in range(24):
    if save.LvTotal0[0] < CustomLists.ObolXYcoords[1][r][3]:
        save.ObolEquippedOrder[1][r] = "ObolLocked"
          + (CustomLists.ObolXYcoords[1][r][2] + 1)
    elif save.ObolEquippedOrder[1][r] == "ObolLocked" + (CustomLists.ObolXYcoords[1][r][2] + 1):
        save.ObolEquippedOrder[1][r] = "Blank"
    this._UIinventory.push(addImgInst(save.ObolEquippedOrder[1][r] + ".png"))
    this._UIinventoryOn.push(0)
    this._InventoryOrderImgInst.push(save.ObolEquippedOrder[1][r])
this._UIinventory.push(addImgInst("UIObolBarThing.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIAnvilScrollCircle1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst(save.ObolEquippedOrder[2][0] + ".png"))
this._UIinventoryOn.push(0)
this._InventoryOrderImgInst.push(save.ObolEquippedOrder[2][0])
this._UIinventory.push(addImgInst(save.ObolEquippedOrder[2][1] + ".png"))
this._UIinventoryOn.push(0)
this._InventoryOrderImgInst.push(save.ObolEquippedOrder[2][1])
this._UIinventory.push(addImgInst(save.ObolEquippedOrder[2][2] + ".png"))
this._UIinventoryOn.push(0)
this._InventoryOrderImgInst.push(save.ObolEquippedOrder[2][2])
this._DummyList = []
this._dummytext = str(round(save.CurrenciesOwned.ObolFragments))
for r in range(len(this._dummytext)):
    this._DummyList.push(addImgInst(this._dummytext.charAt(r) + "_w.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._InventoryOrderImgInst.push(save.CurrenciesOwned.ObolFragments)
this._UIinventory.push(addImgInst("UIObolButtons1.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIObolButtons2.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIObolDust1.png"))
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Coins1.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("ObolFragment.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Coins1.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("ObolFragment.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._DummyList.push(addImgInst("__w.png"))
this._UIinventory.push(this._DummyList)
this._UIinventoryOn.push(0)
for r in range(21):
    this._DummyText = str(CustomLists.ObolXYcoords[0][r][3])
    this._DummyList = []
    for index12 in range(len(this._DummyText)):
        this._DummyList.push(addImgInst(this._DummyText.charAt(index12) + "_w.png"))
    this._UIinventory.push(this._DummyList)
    this._UIinventoryOn.push(0)
for r in range(24):
    this._DummyText = str(CustomLists.ObolXYcoords[1][r][3])
    this._DummyList = []
    for index13 in range(len(this._DummyText)):
        this._DummyList.push(addImgInst(this._DummyText.charAt(index13) + "_w.png"))
    this._UIinventory.push(this._DummyList)
    this._UIinventoryOn.push(0)
if Language() >= 0:
    this._UIinventory.push(addImgInst("UIbuttons" + Number2Letter_entry + "6.png"))
else:
    this._UIinventory.push(addImgInst("UIbuttons6.png"))
if save.PlayerAutoMoveTOGGLE == 0:
    if Language() >= 0:
        this._UIinventory[332] = addImgInst("UIbuttons" + Number2Letter_entry + "7.png")
    else:
        this._UIinventory[332] = addImgInst("UIbuttons7.png")
attachImageToActor(this._UIinventory[332], this.actor, 413, 480, 1)
this._UIinventoryOn.push(save.PlayerAutoMoveTOGGLE)
if "Tutorial" not in getCurrentSceneName():
    if len(save.GetPlayersUsernames) == 1:
        this._UIinventory.push(addImgInst("UIbuttons8z.png"))
    else:
        t = save.PlayerDATABASE
        if t[str(save.GetPlayersUsernames[0])].Lv0[0] > 199:
            if Language() >= 0:
                this._UIinventory.push(addImgInst("UIbuttons"
                  + Number2Letter_entry + "8c.png"))
            else:
                this._UIinventory.push(addImgInst("UIbuttons8c.png"))
        else:
            t = save.PlayerDATABASE
            if t[str(save.GetPlayersUsernames[0])].Lv0[0] > 99:
                if Language() >= 0:
                    this._UIinventory.push(addImgInst("UIbuttons"
                      + Number2Letter_entry + "8b.png"))
                else:
                    this._UIinventory.push(addImgInst("UIbuttons8b.png"))
            elif Language() >= 0:
                this._UIinventory.push(addImgInst("UIbuttons"
                  + Number2Letter_entry + "8.png"))
            else:
                this._UIinventory.push(addImgInst("UIbuttons8.png"))
elif Language() >= 0:
    this._UIinventory.push(addImgInst("UIbuttons" + Number2Letter_entry + "8.png"))
else:
    this._UIinventory.push(addImgInst("UIbuttons8.png"))
attachImageToActor(this._UIinventory[333], this.actor, 825, 480, 1)
this._UIinventoryOn.push(1)
if Language() >= 0:
    this._UIinventory.push(addImgInst("UIbuttons" + Number2Letter_entry + "A1.png"))
else:
    this._UIinventory.push(addImgInst("UIbuttonsA1.png"))
attachImageToActor(this._UIinventory[334], this.actor, 477, 480, 1)
this._UIinventoryOn.push(0)
for r in range(8):
    this._DummyRepeatIndex = r
    this._ListofNumbersQuantity[r + 28] = -1
    this._dummytext = str(save.EquipmentQuantity[2][r])
    this._DummyList = []
    for index14 in range(len(this._dummytext)):
        this._DummyList.push(addImgInst(this._dummytext.charAt(len(this._dummytext)
          - 1 - index14) + "_w.png"))
    this._UIinventory.push(this._DummyList)
    this._UIinventoryOn.push(0)
for r in range(8): # walks save.FoodCooldowns[0..7]
    this._DummyRepeatIndex = r
    this._ListofNumbersQuantity[r + 28] = -1
    this._dummytext = str(save.FoodCooldowns[r])
    this._DummyList = []
    for index15 in range(len(this._dummytext)):
        this._DummyList.push(addImgInst(this._dummytext.charAt(index15) + "_w.png"))
    this._UIinventory.push(this._DummyList)
    this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("FoodCd.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(save.NONdummies[0])
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIreturn.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIanvlook.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIanvlook.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIanvlook.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("UIanvlook.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("ObolBuy.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("TalentFlag.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("TalentFlagB.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this._UIinventory.push(addImgInst("Blank.png"))
this._UIinventoryOn.push(0)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_KillReqPortals)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_EXPdifferentials)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_MenuButtons1st)
)
runPeriodically(
    100,
    v(this, this._event_SineTimes), this.actor
)
runPeriodically(
    1000,
    v(this, this._event_1second), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_INVENTORY)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_EQUIPMENT)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_PLAYERINFO)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_PlayerInfo)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_SkillsInfo)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_SkillsInfo2)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_addobol)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_SelectItemInvent)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_EquipmentTabs)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_SelectItemEquip)
)
runPeriodically(
    200,
    v(this, this._event_InventTabsHOLD), this.actor
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_ObolUpgrades)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_OBOLS)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Shop)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_ShopItemsQTY)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_ShopQTYrelease)
)
runPeriodically(
    25,
    v(this, this._event_ShopQTYincrease), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_ShopObol)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_StatueBars)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_STATUES)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_StatuesObolCalc)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_StatuesTabs)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_StatueBarsCopy)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_TALENTS)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Talents)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_All)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_TalentslTabsAtks)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_FORGE)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_FORGE2)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_FORGEtabs)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_SelectItemForgeUPG)
)
runPeriodically(
    300,
    v(this, this._event_ForgeTabsHOLD), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_ANVIL)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_CraftAnvilItem)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_ItemCraftcode)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_SelectTabsItem)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_AnvilItemDescBox)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_ScrollingCircle)
)
runPeriodically(
    150,
    v(this, this._event_LevelUps), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_LASTUPDATEitembox)
)
```

**Uses:** `AdjustImgInst`, `Dungon`, `GrowImgInstREAL`, `Language`, `PlayerHPmax`, `PlayerMPmax`, `ReturnClasses`, `TalentCalc`, `TotalTalentPoints`, `Windwalker`, `addImgInst`, `addListener`, `anchorToScreen`, `charAt`, `getLayerByName`, `getValue`, `get_height`, `indexOf`, `moveToLayer`, `moveToTop`, `prayersReal`, `push`, `setValue`, `setX`, `setY`, `set_letterSpacing`, `set_scaleX`, `substring`, `v`  
**Reads:** `AnvilCraftStatus`, `CharacterClass`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyPixelType`, `EquipmentOrder`, `EquipmentQuantity`, `Exp0`, `ExpReq0`, `ExpType`, `FoodCooldowns`, `ForgeItemOrder`, `ForgeItemQuantity`, `GetPlayersUsernames`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMapToDisplayStats`, `ItemQuantity`, `ItemToDisplayStats`, `KillsLeft2Advance`, `Lv0`, `LvTotal0`, `MenuType2TabSelected`, `NONdummies`, `Number2Letter`, `ObolEquippedMap`, `ObolEquippedOrder`, `OptionsList`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerDATABASE`, `PlayerHP`, `PlayerImgInst`, `PlayerMP`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`, `SkillLevels`, `SkillLevelsMAX`, `SkillTabSelected`, `StatueG`, `StatueLevels`, `UserInfo`, `WeeklyBoss`  
