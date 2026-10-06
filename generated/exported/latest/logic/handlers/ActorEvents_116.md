# ActorEvents_116

18 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_scroll](#_customevent_scroll)
- [_event_AttackLoadout](#_event_attackloadout)
- [_event_Attacks](#_event_attacks)
- [_event_AttacksPage](#_event_attackspage)
- [_event_BankingPCAtks](#_event_bankingpcatks)
- [_event_Chest](#_event_chest)
- [_event_MenuDrawing](#_event_menudrawing)
- [_event_MenuDrawing2](#_event_menudrawing2)
- [_event_Menutype](#_event_menutype)
- [_event_PopupButtons](#_event_popupbuttons)
- [_event_QuestLISTS](#_event_questlists)
- [_event_Quests](#_event_quests)
- [_event_Quests2](#_event_quests2)
- [_event_Quests3](#_event_quests3)
- [_event_STAMPS](#_event_stamps)
- [_event_STAMPS2](#_event_stamps2)
- [_event_STAMPS3](#_event_stamps3)
- [_event_SkillsInfo](#_event_skillsinfo)

---

### _customEvent_scroll

**Tables:** `StampDescriptions[*]`

```python
if save.MenuType == 3 and getMouseY() > 66 and getMouseY() < 122:
    if getMouseX() > 402
        and getMouseX() < 941
        and save.PixelHelperActor[3].ActorEvents_201._GenINFO[12] == 0
        and this._GeneralINFO[13][0] == 0
        and this._GeneralINFO[70][0] == 0
        and save.PixelHelperActor[6].ActorEvents_312._GenINFO[39] != 0
        and save.PixelHelperActor[6].ActorEvents_312._GenINFO[68] == 0:
        save.OptionsList[12] = max(0, min(6, round(save.OptionsList[12]
          + (this._GeneralINFO[79] - save.NONdummies[0]))))
        if save.OptionsList[12] == 0:
            this._GeneralINFO[13][7] = "a3aa"
elif save.MenuType == 3
    and save.OptionsList[12] == 0
    and this._UIinventoryOn2[107] == 1:
    if IsXYmouseWithinBounds(400, 651, 131, 456) == 1:
        this._GeneralINFO[13][1] = min(430, max(this._GeneralINFO[13][1]
          + 20 * (this._GeneralINFO[79] - save.NONdummies[0]), 134))
        setYForImage(this._UIinventory2[111], round(this._GeneralINFO[13][1]))
        save.OptionsList[13][3] = floor((this._GeneralINFO[13][1] - 134)
          / 296 * max(this._GeneralINFO[13][2] - 134, 0))
elif save.MenuType == 3
    and save.OptionsList[12] == 5
    and this._UIinventoryOn2[107] == 1:
    if IsXYmouseWithinBounds(400, 651, 131, 456) == 1:
        this._GeneralINFO[70][1] = min(430, max(this._GeneralINFO[70][1]
          + 20 * (this._GeneralINFO[79] - save.NONdummies[0]), 134))
        setYForImage(this._UIinventory2[111], round(this._GeneralINFO[70][1]))
        save.NonCloudsave[0][3] = floor((this._GeneralINFO[70][1] - 134)
          / 296 * max(this._GeneralINFO[70][2] - 134, 0))
elif save.MenuType2 == 6 and IsXYmouseWithinBounds(145, 580, 77, 459) == 1:
    if ceil(save.ChestSlotsOwned / 24) > round(save.OptionsList[3] + (this._GeneralINFO[79] - save.NONdummies[0]))
        and save.OptionsList[3] + (this._GeneralINFO[79] - save.NONdummies[0]) > -0.5
        and this._GeneralINFO[28] == 0:
        save.OptionsList[3] += (this._GeneralINFO[79] - save.NONdummies[0])
        for index in range(27):
            if index < 7:
                if save.OptionsList[3] == index:
                    clearFiltersForImage(this._UIinventory2[index + 10])
                else:
                    setFilterForImage(
                        this._UIinventory2[index + 10],
                        createBrightnessFilter(-30)
                    )
            elif index < 14:
                if this._UIinventoryOn2[index + 278] == 1:
                    if save.OptionsList[3] == index:
                        clearFiltersForImage(this._UIinventory2[index + 278])
                    else:
                        setFilterForImage(
                            this._UIinventory2[index + 278],
                            createBrightnessFilter(-30)
                        )
            elif this._UIinventoryOn2[round(index + (282 + 98 * floor((index - 14 + 90) / 100)))] == 1:
                if save.OptionsList[3] == index:
                    clearFiltersForImage(this._UIinventory2[round(index
                      + (282 + 98 * floor((index - 14 + 90) / 100)))])
                else:
                    setFilterForImage(
                        this._UIinventory2[round(index
                          + (282 + 98 * floor((index - 14 + 90) / 100)))],
                        createBrightnessFilter(-30)
                    )
elif save.MenuType == 1
    and save.MenuType2 == 14
    and this._UIinventoryOn2[249] == 1
    and this._GeneralINFO[36] < 3
    and IsXYmouseWithinBounds(234, 596, 79, 451) == 1:
    this._GeneralINFO[41] = min(333, max(this._GeneralINFO[41]
      + (this._GeneralINFO[79] - save.NONdummies[0])
      * (199 / ceil((len(CustomLists.StampDescriptions[floor(this._GeneralINFO[36])]) - 12) / 4)), 135))
    setYForImage(this._UIinventory2[256], this._GeneralINFO[41])
    this._GeneralINFO[42] = floor((this._GeneralINFO[41] - 135)
      / (199 / (1 + ceil((len(CustomLists.StampDescriptions[floor(this._GeneralINFO[36])]) - 12) / 4))))
elif save.MenuType == 1
    and save.MenuType2 == 14
    and this._UIinventoryOn2[249] == 1
    and this._GeneralINFO[36] == 3
    and IsXYmouseWithinBounds(234, 596, 79, 451) == 1:
    this._GeneralINFO[55] = min(387, max(this._GeneralINFO[55]
      + (this._GeneralINFO[79] - save.NONdummies[0])
      * (253 / ceil(max(len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]) - 3, 0))), 135))
    setYForImage(this._UIinventory2[271][3][0], this._GeneralINFO[55])
    this._GeneralINFO[56] = floor((this._GeneralINFO[55] - 135)
      / (253 / (1 + ceil(max(len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]) - 3, 0)))))
this._GeneralINFO[79] = save.NONdummies[0]
```

**Uses:** `IsXYmouseWithinBounds`  
**Reads:** `ChestSlotsOwned`, `CustomLists`, `MenuType`, `MenuType2`, `NONdummies`, `NonCloudsave`, `OptionsList`, `PixelHelperActor`  

### _event_AttackLoadout

**Inputs:** `e`

**Tables:** `RANDOlist[43]`

```python
OptionsList_entry = floor(save.OptionsList[1])
AttackCooldowns_entry = save.AttackCooldowns[this._dummyText2]
if this.wrapper.enabled:
    MenuType_value = save.MenuType != 6
        and save.MenuType2 != 7
    if MenuType_value or this._UIinventoryOn2[6] != 0:
        if MenuType_value or this._UIinventoryOn2[6] != 1:
            if MenuType_value and this._UIinventoryOn2[6] == 1:
                clearFiltersForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[334])
                save.PixelHelperActor[0].ActorEvents_29._UIinventory[333].set_alpha(1)
                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1").set_alpha(1)
                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2").set_alpha(1)
                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3").set_alpha(1)
                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4").set_alpha(1)
                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5").set_alpha(1)
                if this._UIinventoryOn2[0] == 1:
                    removeImage(this._UIinventory2[0])
                    this._UIinventoryOn2[0] = 0
                if this._UIinventoryOn2[1] == 1:
                    removeImage(this._UIinventory2[1])
                    this._UIinventoryOn2[1] = 0
                if this._UIinventoryOn2[2] == 1:
                    removeImage(this._UIinventory2[2])
                    this._UIinventoryOn2[2] = 0
                if this._UIinventoryOn2[3] == 1:
                    removeImage(this._UIinventory2[3])
                    this._UIinventoryOn2[3] = 0
                if this._UIinventoryOn2[4] == 1:
                    removeImage(this._UIinventory2[4])
                    this._UIinventoryOn2[4] = 0
                if this._UIinventoryOn2[5] == 1:
                    removeImage(this._UIinventory2[5])
                    this._UIinventoryOn2[5] = 0
                if this._UIinventoryOn2[6] == 1:
                    removeImage(this._UIinventory2[6])
                    this._UIinventoryOn2[6] = 0
                if this._UIinventoryOn2[7] == 1:
                    removeImage(this._UIinventory2[7])
                    this._UIinventoryOn2[7] = 0
                if this._UIinventoryOn2[8] == 1:
                    removeImage(this._UIinventory2[8])
                    this._UIinventoryOn2[8] = 0
                if this._UIinventoryOn2[207] == 1:
                    removeImage(this._UIinventory2[207])
                    this._UIinventoryOn2[207] = 0
                if this._UIinventoryOn2[208] == 1:
                    removeImage(this._UIinventory2[208])
                    this._UIinventoryOn2[208] = 0
                if this._UIinventoryOn2[209] == 1:
                    removeImage(this._UIinventory2[209])
                    this._UIinventoryOn2[209] = 0
                if this._UIinventoryOn2[210] == 1:
                    removeImage(this._UIinventory2[210])
                    this._UIinventoryOn2[210] = 0
                if this._UIinventoryOn2[211] == 1:
                    removeImage(this._UIinventory2[211])
                    this._UIinventoryOn2[211] = 0
                if this._UIinventoryOn2[212] == 1:
                    removeImage(this._UIinventory2[212])
                    this._UIinventoryOn2[212] = 0
                if this._UIinventoryOn2[201] == 1:
                    e = 0
                    t = this._UIinventory2[201]
                    while e < len(t):
                        i = t[e]
                        e += 1
                        removeImage(i)
                    this._UIinventoryOn2[201] = 0
                if this._UIinventoryOn2[202] == 1:
                    e = 0
                    t = this._UIinventory2[202]
                    while e < len(t):
                        i = t[e]
                        e += 1
                        removeImage(i)
                    this._UIinventoryOn2[202] = 0
                if this._UIinventoryOn2[203] == 1:
                    e = 0
                    t = this._UIinventory2[203]
                    while e < len(t):
                        i = t[e]
                        e += 1
                        removeImage(i)
                    this._UIinventoryOn2[203] = 0
                if this._UIinventoryOn2[204] == 1:
                    e = 0
                    t = this._UIinventory2[204]
                    while e < len(t):
                        i = t[e]
                        e += 1
                        removeImage(i)
                    this._UIinventoryOn2[204] = 0
                if this._UIinventoryOn2[205] == 1:
                    e = 0
                    t = this._UIinventory2[205]
                    while e < len(t):
                        i = t[e]
                        e += 1
                        removeImage(i)
                    this._UIinventoryOn2[205] = 0
                if this._UIinventoryOn2[206] == 1:
                    e = 0
                    t = this._UIinventory2[206]
                    while e < len(t):
                        i = t[e]
                        e += 1
                        removeImage(i)
                    this._UIinventoryOn2[206] = 0
        else:
            if save.AttackSelected != this._GeneralINFO[0]:
                if this._UIinventoryOn2[7] == 1:
                    removeImage(this._UIinventory2[7])
                    this._UIinventoryOn2[7] = 0
                if save.AttackSelected != -1:
                    if save.AttackSelected not in save.AttackLoadout[OptionsList_entry]:
                        this._UIinventory2[7].set_alpha(0)
                    attachImageToActor(
                        this._UIinventory2[7], this.actor, 552 + 61
                        * save.AttackLoadout[OptionsList_entry].indexOf(save.AttackSelected), 478, 1
                    )
                    this._UIinventoryOn2[7] = 1
                this._GeneralINFO[0] = save.AttackSelected
            if save.OptionsList[1] != this._GeneralINFO[1]:
                if this._UIinventoryOn2[207] == 1:
                    removeImage(this._UIinventory2[207])
                    this._UIinventoryOn2[207] = 0
                if this._UIinventoryOn2[208] == 1:
                    removeImage(this._UIinventory2[208])
                    this._UIinventoryOn2[208] = 0
                if this._UIinventoryOn2[209] == 1:
                    removeImage(this._UIinventory2[209])
                    this._UIinventoryOn2[209] = 0
                if this._UIinventoryOn2[210] == 1:
                    removeImage(this._UIinventory2[210])
                    this._UIinventoryOn2[210] = 0
                if this._UIinventoryOn2[211] == 1:
                    removeImage(this._UIinventory2[211])
                    this._UIinventoryOn2[211] = 0
                if this._UIinventoryOn2[212] == 1:
                    removeImage(this._UIinventory2[212])
                    this._UIinventoryOn2[212] = 0
                for index in range(6):
                    if this._UIinventoryOn2[index] == 1:
                        removeImage(this._UIinventory2[index])
                        this._UIinventoryOn2[index] = 0
                    this._UIinventory2[index] = addImgInst("UISkillIcon"
                      + save.AttackLoadout[OptionsList_entry][index]
                      + ".png")
                    attachImageToActor(this._UIinventory2[index], this.actor, 554
                      + 61 * index, 479, 1)
                    this._UIinventoryOn2[index] = 1
                this._DummyList = []
                this._DummyList.push(save.AttackLoadout[OptionsList_entry][0])
                this._DummyList.push(save.AttackLoadout[OptionsList_entry][1])
                this._DummyList.push(save.AttackLoadout[OptionsList_entry][2])
                this._DummyList.push(save.AttackLoadout[OptionsList_entry][3])
                this._DummyList.push(save.AttackLoadout[OptionsList_entry][4])
                this._DummyList.push(save.AttackLoadout[OptionsList_entry][5])
                this._GeneralINFO[15] = this._DummyList
                this._GeneralINFO[16] = 1
                this._GeneralINFO[1] = save.OptionsList[1]
            for s in range(6):
                if save.AttackLoadout[OptionsList_entry][s] != this._GeneralINFO[15][s]:
                    if this._UIinventoryOn2[s] == 1:
                        removeImage(this._UIinventory2[s])
                        this._UIinventoryOn2[s] = 0
                    this._UIinventory2[s] = addImgInst("UISkillIcon"
                      + save.AttackLoadout[OptionsList_entry][s]
                      + ".png")
                    attachImageToActor(this._UIinventory2[s], this.actor, 554
                      + 61 * s, 479, 1)
                    this._UIinventoryOn2[s] = 1
                    this._GeneralINFO[15][s] = save.AttackLoadout[OptionsList_entry][s]
    else:
        UnlockHint(0, 10)
        attachImageToActor(this._UIinventory2[6], this.actor, 812, 477, 1)
        this._UIinventoryOn2[6] = 1
        for index2 in range(6):
            if index2 != 5:
                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton"
                  + (index2 + 1)).set_alpha(0)
            attachImageToActor(this._UIinventory2[index2], this.actor, 554
              + 61 * index2, 479, 1)
            this._UIinventoryOn2[index2] = 1
        save.PixelHelperActor[0].ActorEvents_29._UIinventory[333].set_alpha(0)
        attachImageToActor(this._UIinventory2[8], this.actor, 923, 480, 1)
        this._UIinventoryOn2[8] = 1
        this._GeneralINFO[16] = 1
    if (save.MenuType == 6 or save.MenuType2 == 7) and this._UIinventoryOn2[6] == 1:
        for index3 in range(6):
            this._dummyText2 = str(save.AttackLoadout[OptionsList_entry][index3])
            if this._AtkCooldownTEMP[this._dummyText2] != AttackCooldowns_entry
                and "Null" != this._dummyText2:
                this._GeneralINFO[16] = 2
                t = this._AtkCooldownTEMP
                i = this._dummyText2
                t[i] = AttackCooldowns_entry
            if this._GeneralINFO[16] == 1 or this._GeneralINFO[16] == 2:
                this._GeneralINFO[1] = save.OptionsList[1]
                if "Null" != this._dummyText2:
                    if this._UIinventoryOn2[201 + index3] == 1:
                        t = 0
                        r = this._UIinventory2[201 + index3]
                        while t < len(r):
                            i = r[t]
                            t += 1
                            removeImage(i)
                        this._UIinventoryOn2[201 + index3] = 0
                    if not (AttackCooldowns_entry != 0
                        and this._GeneralINFO[16] != 1
                        or this._UIinventoryOn2[207 + index3] != 1):
                        removeImage(this._UIinventory2[207 + index3])
                        this._UIinventoryOn2[207 + index3] = 0
                    save.DummyNumber3 = index3
                    if Dungon() >= 0
                        and this._dummyText2 not in CustomLists.RANDOlist[43]:
                        if this._UIinventoryOn2[207 + index3] == 0:
                            this._UIinventory2[207
                              + index3] = addImgInst("AtkCdBgNO.png")
                            attachImageToActor(
                                this._UIinventory2[207 + index3], this.actor,
                                floor(554 + 61 * save.DummyNumber3), 479, 1
                            )
                            this._UIinventoryOn2[207 + index3] = 1
                    elif AttackCooldowns_entry != 0:
                        if this._UIinventoryOn2[207 + index3] == 0:
                            this._UIinventory2[207 + index3] = addImgInst("AtkCdBG.png")
                            attachImageToActor(
                                this._UIinventory2[207 + index3], this.actor,
                                floor(554 + 61 * save.DummyNumber3), 479, 1
                            )
                            this._UIinventoryOn2[207 + index3] = 1
                        if this._dummyText2 != str(save.AttackSelected):
                            if AttackCooldowns_entry > 99999:
                                save.DummyText = "99K"
                            elif AttackCooldowns_entry > 999:
                                save.DummyText = ceil(AttackCooldowns_entry / 1000)
                                  + "K"
                            else:
                                t = Engine.engine
                                save.DummyText = str(AttackCooldowns_entry)
                            save.DummyList2 = []
                            for r in range(len(save.DummyText)):
                                save.DummyList2.push(addImgInst(save.DummyText.charAt(r)
                                  + "_wB.png"))
                            this._UIinventory2[201 + index3] = save.DummyList2
                            t = 0
                            while t < len(this._UIinventory2[floor(201 + save.DummyNumber3)]):
                                r = t
                                t += 1
                                if r != 0:
                                    attachImageToActor(
                                        this._UIinventory2[floor(save.DummyNumber3
                                          + 201)][r], this.actor,
                                        round(
                                            582
                                            + 61 * save.DummyNumber3
                                              - getFont(33).getTextWidth(save.DummyText)
                                              / Engine.SCALE
                                            + getFont(33).getTextWidth(save.DummyText.substring(0, r))
                                              / Engine.SCALE * 2
                                        ), 496, 1
                                    )
                                else:
                                    attachImageToActor(
                                        this._UIinventory2[floor(save.DummyNumber3
                                          + 201)][r], this.actor,
                                        round(
                                            582 + 61
                                            * save.DummyNumber3
                                            - getFont(33).getTextWidth(save.DummyText)
                                              / Engine.SCALE
                                        ), 496, 1
                                    )
                                AdjustImgInst(
                                    "width",
                                    this._UIinventory2[floor(save.DummyNumber3
                                      + 201)][r], 100
                                )
                                AdjustImgInst(
                                    "height",
                                    this._UIinventory2[floor(save.DummyNumber3
                                      + 201)][r], 100
                                )
                            this._UIinventoryOn2[201 + index3] = 1
                else:
                    if this._UIinventoryOn2[201 + index3] == 1:
                        t = 0
                        i = this._UIinventory2[201 + index3]
                        while t < len(i):
                            r = i[t]
                            t += 1
                            removeImage(r)
                        this._UIinventoryOn2[201 + index3] = 0
                    if this._UIinventoryOn2[207 + index3] == 1:
                        removeImage(this._UIinventory2[207 + index3])
                        this._UIinventoryOn2[207 + index3] = 0
            if index3 == 5:
                this._GeneralINFO[16] = 0
```

**Uses:** `AdjustImgInst`, `Dungon`, `UnlockHint`, `addImgInst`, `charAt`, `getTextWidth`, `getValue`, `indexOf`, `push`, `set_alpha`, `substring`  
**Reads:** `AttackCooldowns`, `AttackLoadout`, `AttackSelected`, `CustomLists`, `DummyList2`, `DummyNumber3`, `DummyText`, `MenuType`, `MenuType2`, `OptionsList`, `PixelHelperActor`  

### _event_Attacks

**Tables:** `RANDOlist[43]`, `TalentIconNames[*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 3
        and save.OptionsList[12] == 0
        and this._UIinventoryOn2[107] == 1:
        if not (getMouseX() < 593 + this._GeneralINFO[13][4]
            and getMouseY() > this._GeneralINFO[13][3]
            and getMouseY() < this._GeneralINFO[13][3] + 48):
            if getMouseY() > 125
                and getMouseY() < 472
                and getMouseX() > 615
                and getMouseX() < 670:
                this._GeneralINFO[13][0] = 1
    elif save.MenuType == 3
        and save.OptionsList[12] == 5
        and this._UIinventoryOn2[107] == 1:
        if not (getMouseX() < 593 + this._GeneralINFO[70][4]
            and getMouseY() > this._GeneralINFO[70][3]
            and getMouseY() < this._GeneralINFO[70][3] + 48):
            if getMouseY() > 125
                and getMouseY() < 472
                and getMouseX() > 615
                and getMouseX() < 670:
                this._GeneralINFO[70][0] = 1
    if not (save.MenuType != 6 and save.MenuType2 != 7 or this._UIinventoryOn2[6] != 1):
        if getMouseX() > 915 and getMouseY() > 465:
            save.AttackSelected = -1
            if getMouseY() < 506:
                if save.OptionsList[1] < round(save.OptionsListAccount[0] - 1):
                    save.OptionsList[1] += 1
                else:
                    save.OptionsList[1] = 0
            elif save.OptionsList[1] > 0:
                save.OptionsList[1] -= 1
            else:
                save.OptionsList[1] = save.OptionsListAccount[0] - 1
        if save.MenuType2 != 7
            and getMouseX() > 552
            and getMouseX() < 916
            and getMouseY() > 476:
            runLater(10, this.actor) given t:
                t = (getMouseX() - 552) / 61
                this._dummynumber = floor(t)
                if save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)] == save.AttackSelected:
                    i = save.AttackMoveGET
                    if i[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq != 1:
                        save.AttackSelected = -1
                elif "Null" != save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)]:
                    i = save.PlayerMoveMaps[0]
                    if i[str(save.UserInfo[0])] != 7:
                        i = save.AttackCooldowns
                        if not (i[str(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)])] != 0
                            or Dungon() != -1
                            and str(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)]) not in CustomLists.RANDOlist[43]):
                            t = save.PlayerMP
                            i = save.AttackMoveGET
                            if t >= i[str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)])])].manaCost:
                                save.AttackSelected = save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)]
                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[54] = 0
                            else:
                                save.PopupType = 111
                                save.DummyNumber = 0
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX() - 70,
                                    getMouseY() - 50, 0
                                )
                                t = save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO
                                i = save.AttackMoveGET
                                t[52] = i[str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)])])].manaCost
                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[54] = 3
    if save.MenuType == 1
        and save.MenuType2 == 14
        and this._UIinventoryOn2[249] == 1
        and this._GeneralINFO[36] < 3
        and getMouseY() > 130
        and getMouseY() < 364
        and getMouseX() > 549
        and getMouseX() < 615:
        this._GeneralINFO[45] = 1
    if save.MenuType == 1
        and save.MenuType2 == 14
        and this._UIinventoryOn2[249] == 1
        and this._GeneralINFO[36] == 3
        and getMouseY() > 130
        and getMouseY() < 412
        and getMouseX() > 549
        and getMouseX() < 615:
        this._GeneralINFO[59] = 1
    if this._GeneralINFO[4] == 0.5
        and getMouseY() + getScreenY() > this._GeneralINFO[6][1] - 45
        and getMouseY() + getScreenY() < this._GeneralINFO[6][1] + -1
        and getMouseX() + getScreenX() > this._GeneralINFO[6][0] - 56
        and getMouseX() + getScreenX() < this._GeneralINFO[6][0] + 68 - 56
        and save.OptionsListAccount[33] > 0
        and (save.MenuType == 0 or save.MenuType == 6 and save.PixelHelperActor[1].ActorEvents_116._AttackQty == 0)
        and save.MenuType2 == 0:
        save.BlockMovement = 10000
```

**Uses:** `Dungon`  
**Reads:** `AttackCooldowns`, `AttackLoadout`, `AttackMoveGET`, `AttackSelected`, `BlockMovement`, `CustomLists`, `DummyNumber`, `MenuType`, `MenuType2`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlayerMP`, `PlayerMoveMaps`, `PopupType`, `UserInfo`  

### _event_AttacksPage

**Inputs:** `graphics`, `t`, `i`

**Tables:** `TalentIconNames[*]`

```python
if this.wrapper.enabled:
    if not (save.MenuType != 6 and save.MenuType2 != 7 or this._UIinventoryOn2[6] != 1):
        graphics.setFont(getFont(33))
        graphics.drawString(
            str(round(save.OptionsList[1] + 1)),
            round(
                934
                - graphics.font.getTextWidth(str(save.OptionsList[1]))
                  / Engine.SCALE / 2
            ), 501
        )
    if (save.MenuType == 6 or save.MenuType2 == 7) and this._UIinventoryOn2[6] == 1:
        for index in range(6):
            if save.AttackSelected == save.AttackLoadout[floor(save.OptionsList[1])][index]:
                n = save.AttackMoveGET
                if n[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq == 1
                    and this._AttackQty > 0:
                    graphics.setFont(getFont(152))
                    graphics.drawString(
                        str(round(this._AttackQty)),
                        round(582 + 61 * index
                          - graphics.font.getTextWidth(str(round(this._AttackQty)))
                          / Engine.SCALE / 2), 496
                    )
    if save.MenuType2 == 6
        and save.MenuType == 1
        and this._UIinventoryOn2[9] == 1
        and save.ShowItemDescriptionBox == 0
        and this._GeneralINFO[28] == 0:
        graphics.setFont(getFont(706))
        getFont(706).set_letterSpacing(-1)
        if save.OptionsListAccount[343] == 1:
            t = 0
            while t < 96:
                if (i = t++) + 24 * save.OptionsList[3] < len(save.ChestQuantity):
                    ChestOrder_value = save.ChestOrder[floor(i
                      + 24 * save.OptionsList[3])]
                    if "Blank" != ChestOrder_value
                        and "LockedInvSpace" != ChestOrder_value:
                        n = save.ItemDefinitionsGET
                        n = "a" != str(n[str(ChestOrder_value)].typeGen).charAt(0)
                    else:
                        n = false
                    if n:
                        this._DummyRepeatIndex = i
                        this._DummyNumber4 = round(save.ChestQuantity[floor(i
                          + 24 * save.OptionsList[3])])
                        this._DummyText = if this._DummyNumber4 < 1000 then str(round(this._DummyNumber4)) else if this._DummyNumber4 < 10000 then floor(this._DummyNumber4
                          / 10) / 100 + "K" else if this._DummyNumber4 < 100000 then floor(this._DummyNumber4
                          / 100) / 10 + "K" else if this._DummyNumber4 < 1000000 then floor(this._DummyNumber4
                          / 1000) + "K" else floor(this._DummyNumber4
                          / 1000000) + "M"
                        if this._DummyNumber4 >= 10000000:
                            for index2 in range(len(this._DummyText)):
                                if "." != this._DummyText.charAt(index2)
                                    and "M" != this._DummyText.charAt(index2)
                                    and this._DummyText.indexOf(this._DummyText.charAt(index2)) == index2:
                                    this._DummyText = StringTools.replace(this._DummyText, this._DummyText.charAt(index2), str(save.Number2Letter[floor(this._DummyText.charAt(index2)
                                      + 1)]))
                            this._DummyText = StringTools.replace(this._DummyText, "M", "^")
                        graphics.drawString(
                            this._DummyText,
                            round(188 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE + 37 * (i - 12 * floor(i / 12))), round(137
                              + 37 * floor(i / 12))
                        )
        getFont(706).set_letterSpacing(0)
```

**Uses:** `charAt`, `drawString`, `getTextWidth`, `indexOf`, `setFont`, `set_letterSpacing`  
**Reads:** `AttackLoadout`, `AttackMoveGET`, `AttackSelected`, `ChestOrder`, `ChestQuantity`, `CustomLists`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `ShowItemDescriptionBox`  

### _event_BankingPCAtks

**Inputs:** `e`

**Tables:** `Num`, `RANDOlist[43]`, `TalentIconNames[*]`

```python
if this.wrapper.enabled:
    if e.keyCode == 32:
        this._customEvent_MinigameTap()
    if e.keyCode == 13
        and save.MenuType2 == 6
        and this._GeneralINFO[81] == 1
        and save.MenuType2 == 6
        and this._GeneralINFO[28] == 3
        and this._UIinventoryOn2[232] == 1:
        save.DummyText2 = "SplitStackCustom3we2pENTER"
        save.DummyPixelType = 2.31
        save.DummyNumber = this._GeneralINFO[76]
        save.DummyNumber2 = max(this._GeneralINFO[23], 1)
        s = this._GeneralINFO[23]
        r = save.ItemDefinitionsGET
        if s > MaxCapacity(str(r[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen)):
            for i in range(86):
                if this._GeneralINFO[23] > 0:
                    save.DummyText2 = "SplitStackCustom3we2pENTER"
                    save.DummyPixelType = 2.31
                    save.DummyNumber = this._GeneralINFO[76]
                    i = Engine.engine
                    save.DummyNumber2 = max(this._GeneralINFO[23], 1)
                    s = save.DummyNumber2
                    r = save.ItemDefinitionsGET
                    if s > MaxCapacity(str(r[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen)):
                        i = Engine.engine
                        s = save.ItemDefinitionsGET
                        s = MaxCapacity(str(s[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen))
                        save.DummyNumber2 = s
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
                    i = this._GeneralINFO
                    s = this._GeneralINFO[23]
                    r = save.ItemDefinitionsGET
                    i[23] = s - MaxCapacity(str(r[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen))
                    save.DummyPixelType = 0
                    save.DummyNumber = this._dummynumber
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
        else:
            createRecycledActor(
                getActorType(38),
                getMouseX(),
                getMouseY(), 0
            )
        runLater(30, this.actor):
            this._GeneralINFO[28] = 0
            this._GeneralINFO[23] = 0
        save.DummyPixelType = 0
        save.DummyNumber = this._dummynumber
        createRecycledActor(
            getActorType(38),
            getMouseX(),
            getMouseY(), 0
        )
    if (this._GeneralINFO[28] == 1 or this._GeneralINFO[28] == 2 or this._GeneralINFO[28] == 3)
        and this._GeneralINFO[24] == 1:
        if charFromCharCode(e.charCode) in CustomLists.Num:
            if "1" == this._GeneralINFO[23]:
                if "1" == charFromCharCode(e.charCode):
                    if this._GeneralINFO[80] == 1:
                        this._GeneralINFO[23] = "11"
                    else:
                        this._GeneralINFO[80] = 1
                elif "0" == charFromCharCode(e.charCode):
                    this._GeneralINFO[23] = "10"
                else:
                    this._GeneralINFO[23] = if this._GeneralINFO[80] == 0
                        then str(charFromCharCode(e.charCode))
                        else str(this._GeneralINFO[23]) + charFromCharCode(e.charCode)
            else:
                this._GeneralINFO[23] = str(this._GeneralINFO[23])
                  + charFromCharCode(e.charCode)
        if e.keyCode == 8:
            this._GeneralINFO[23] = str(this._GeneralINFO[23]).substring(0, len(str(this._GeneralINFO[23]))
              - 1)
            if "1" == this._GeneralINFO[23]:
                this._GeneralINFO[80] = 0
        if "" == this._GeneralINFO[23]:
            this._GeneralINFO[23] = "0"
        if this._GeneralINFO[28] == 1:
            if this._GeneralINFO[23] > save.Money:
                this._GeneralINFO[23] = save.Money
        elif this._GeneralINFO[28] == 2:
            if this._GeneralINFO[23] > save.MoneyBANK:
                this._GeneralINFO[23] = save.MoneyBANK
        else:
            this._GeneralINFO[95] = 0
            for i in range(len(save.InventoryOrder)):
                if "Blank" == save.InventoryOrder[i]:
                    this._GeneralINFO[95] += 1
            s = this._GeneralINFO[23]
            i = this._GeneralINFO[95]
            r = save.ItemDefinitionsGET
            if s > i * MaxCapacity(str(r[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen)):
                s = this._GeneralINFO
                i = this._GeneralINFO[95]
                r = save.ItemDefinitionsGET
                s[23] = i
                    * MaxCapacity(str(r[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen))
            if this._GeneralINFO[23] > save.ChestQuantity[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])]:
                this._GeneralINFO[23] = save.ChestQuantity[floor(this._GeneralINFO[76]
                  + 24 * save.OptionsList[3])]
            this._GeneralINFO[23] = max(this._GeneralINFO[23], 1)
    if "Tutorial" not in getCurrentSceneName()
        and save.PixelHelperActor[6].ActorEvents_312._GenINFO[81][0] == 0
        and save.PixelHelperActor[20].ActorEvents_93._TextMode == 0
        and save.OptionsList[18] == 0:
        if "7" == charFromCharCode(e.charCode):
            if save.OptionsList[1] < round(save.OptionsListAccount[0] - 1):
                save.OptionsList[1] += 1
            else:
                save.OptionsList[1] = 0
        elif "8" == charFromCharCode(e.charCode):
            if save.OptionsList[1] > 0:
                save.OptionsList[1] -= 1
            else:
                save.OptionsList[1] = save.OptionsListAccount[0] - 1
        elif not (save.MenuType2 != 0
            or save.MenuType != 0
            and save.MenuType != 6
            or "yes" != str(RunCodeOfType("AllowUI"))
            or "1" != charFromCharCode(e.charCode)
            and "2" != charFromCharCode(e.charCode)
            and "3" != charFromCharCode(e.charCode)
            and "4" != charFromCharCode(e.charCode)
            and "5" != charFromCharCode(e.charCode)
            and "6" != charFromCharCode(e.charCode)):
            this._GeneralINFO[85] = round(charFromCharCode(e.charCode) - 1)
            runLater(10, this.actor) given e:
                e = this._GeneralINFO[85]
                this._dummynumber = floor(e)
                if save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)] == save.AttackSelected:
                    i = save.AttackMoveGET
                    if i[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq != 1:
                        save.AttackSelected = -1
                elif "Null" != save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)]
                    and save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)] != 635
                    and save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)] != 639
                    and save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)] != 626
                    and save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)] != 634:
                    i = save.PlayerMoveMaps[0]
                    if i[str(save.UserInfo[0])] != 7:
                        i = save.AttackCooldowns
                        if not (i[str(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)])] != 0
                            or Dungon() != -1
                            and str(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)]) not in CustomLists.RANDOlist[43]):
                            e = save.PlayerMP
                            i = save.AttackMoveGET
                            if e >= i[str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)])])].manaCost:
                                save.AttackSelected = save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)]
                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[54] = 0
                            else:
                                save.PopupType = 111
                                save.DummyNumber = 0
                                createRecycledActor(
                                    getActorType(40), 552
                                      + 61 * this._dummynumber, 458, 0
                                )
                                e = save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO
                                i = save.AttackMoveGET
                                e[52] = i[str(CustomLists.TalentIconNames[floor(save.AttackLoadout[floor(save.OptionsList[1])][floor(this._dummynumber)])])].manaCost
                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[54] = 3
```

**Uses:** `Dungon`, `MaxCapacity`, `RunCodeOfType`, `_customEvent_MinigameTap`, `substring`  
**Reads:** `AttackCooldowns`, `AttackLoadout`, `AttackMoveGET`, `AttackSelected`, `ChestOrder`, `ChestQuantity`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyPixelType`, `DummyText2`, `InventoryOrder`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `Money`, `MoneyBANK`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlayerMP`, `PlayerMoveMaps`, `PopupType`, `UserInfo`  

### _event_Chest

**Tables:** `SlabItemSort`

```python
if this.wrapper.enabled:
    if "TutorialA" == getCurrentSceneName():
        if getMouseX() > 0
            and getMouseX() < 142
            and getMouseY() > 0
            and getMouseY() < 82:
            this._GeneralINFO[83] = min(floor(getMouseY() / 28), 2)
    elif save.MenuType == 5
        and this._UIinventoryOn2[132] == 1
        and getMouseX() > 815
        and getMouseY() > 191
        and getMouseY() < 273:
        this._GeneralINFO[83] = min(floor((getMouseY() - 191) / 28), 2)
    if this._GeneralINFO[81] == 1 and save.MenuType2 == 6:
        this._GeneralINFO[81] = 0
        if this._GeneralINFO[28] == 0:
            this._GeneralINFO[103] = 1
        if getMouseX() > 155 and getMouseX() < 594 and this._GeneralINFO[28] == 0:
            if getMouseY() > 77 and getMouseY() < 124:
                this._dummynumber = floor((getMouseX() - 148) / 65)
                if ceil(save.ChestSlotsOwned / 24) > this._dummynumber:
                    save.OptionsList[3] = this._dummynumber
            elif getMouseY() > 38 and getMouseY() < 78:
                this._dummynumber = floor((getMouseX() - 148) / 65 + 7)
                if ceil(save.ChestSlotsOwned / 24) > this._dummynumber:
                    save.OptionsList[3] = this._dummynumber
            elif getMouseY() > 0 and getMouseY() < 39:
                this._dummynumber = floor((getMouseX() - 148) / 35 + 14)
                if ceil(save.ChestSlotsOwned / 24) > this._dummynumber:
                    save.OptionsList[3] = this._dummynumber
            elif getMouseY() > 137 and getMouseY() < 427:
                if save.OptionsListAccount[343] == 1:
                    this._dummynumber = round(
                        floor((getMouseX() - 154) / 37) + 12
                        * floor((getMouseY() - 135) / 37)
                    )
                else:
                    this._dummynumber = round(
                        floor((getMouseX() - 154) / 74) + 6
                        * floor((getMouseY() - 135) / 74)
                    )
                if this._dummynumber + 24 * save.OptionsList[3] < len(save.ChestOrder)
                    and "LockedInvSpace" != str(save.ChestOrder[floor(this._dummynumber + 24 * save.OptionsList[3])])
                    and "Blank" != str(save.ChestOrder[floor(this._dummynumber + 24 * save.OptionsList[3])]):
                    save.DummyPixelType = 2.31
                    save.DummyNumber = this._dummynumber
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
            for index in range(27):
                if index < 7:
                    if save.OptionsList[3] == index:
                        clearFiltersForImage(this._UIinventory2[index + 10])
                    else:
                        setFilterForImage(
                            this._UIinventory2[index + 10],
                            createBrightnessFilter(-30)
                        )
                elif index < 14:
                    if this._UIinventoryOn2[index + 278] == 1:
                        if save.OptionsList[3] == index:
                            clearFiltersForImage(this._UIinventory2[index + 278])
                        else:
                            setFilterForImage(
                                this._UIinventory2[index + 278],
                                createBrightnessFilter(-30)
                            )
                elif this._UIinventoryOn2[round(index + (282 + 98 * floor((index - 14 + 90) / 100)))] == 1:
                    if save.OptionsList[3] == index:
                        clearFiltersForImage(this._UIinventory2[round(index
                          + (282 + 98 * floor((index - 14 + 90) / 100)))])
                    else:
                        setFilterForImage(
                            this._UIinventory2[round(index
                              + (282 + 98 * floor((index - 14 + 90) / 100)))],
                            createBrightnessFilter(-30)
                        )
        if IsXYmouseWithinBounds(508, 590, 193, 239) == 1
            and save.MenuType2 == 6
            and this._UIinventoryOn2[232] == 1:
            if save.MenuType2 == 6 and this._GeneralINFO[28] == 3:
                this._GeneralINFO[96] = this._GeneralINFO[23]
                save.DummyText2 = "SplitStackCustom3we2p"
                save.DummyPixelType = 2.31
                save.DummyNumber = this._GeneralINFO[76]
                save.DummyNumber2 = max(this._GeneralINFO[23], 1)
                s = this._GeneralINFO[23]
                i = save.ItemDefinitionsGET
                n = str(save.ChestOrder[floor(this._GeneralINFO[76]
                  + 24 * save.OptionsList[3])])
                if s > MaxCapacity(str(i[n].typeGen)):
                    e = 0
                    while e < 86:
                        e += 1
                        if this._GeneralINFO[23] > 0:
                            save.DummyText2 = "SplitStackCustom3we2p"
                            save.DummyPixelType = 2.31
                            save.DummyNumber = this._GeneralINFO[76]
                            save.DummyNumber2 = max(this._GeneralINFO[23], 1)
                            s = save.DummyNumber2
                            i = save.ItemDefinitionsGET
                            if s > MaxCapacity(str(i[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen)):
                                s = Engine.engine
                                i = save.ItemDefinitionsGET
                                i = MaxCapacity(str(i[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen))
                                save.DummyNumber2 = i
                            createRecycledActor(
                                getActorType(38),
                                getMouseX(),
                                getMouseY(), 0
                            )
                            s = this._GeneralINFO
                            i = this._GeneralINFO[23]
                            n = save.ItemDefinitionsGET
                            s[23] = i - MaxCapacity(str(n[str(save.ChestOrder[floor(this._GeneralINFO[76] + 24 * save.OptionsList[3])])].typeGen))
                else:
                    createRecycledActor(
                        getActorType(38),
                        getMouseX(),
                        getMouseY(), 0
                    )
                this._GeneralINFO[23] = this._GeneralINFO[96]
        elif getMouseX() > 30 and getMouseX() < 130:
            if this._GeneralINFO[28] == 0:
                if save.OptionsListAccount[2] == 1:
                    if getMouseY() > 21 and getMouseY() < 84 and save.Lv0[0] >= 40:
                        if save.OptionsListAccount[343] == 0:
                            save.OptionsListAccount[343] = 1
                        else:
                            save.OptionsListAccount[343] = 0
                        if this._UIinventoryOn2[306] == 1:
                            removeImage(this._UIinventory2[306])
                        this._UIinventory2[306] = addImgInst("ChestB"
                          + round(save.OptionsListAccount[343] + 10)
                          + ".png")
                        attachImageToActor(this._UIinventory2[306], this.actor, 31, 8, 1)
                        setOrderForImage(
                            this._UIinventory2[306],
                            getOrderForImage(this._UIinventory2[278]) + 1
                        )
                        this._UIinventoryOn2[306] = 1
                    elif getMouseY() > 90 and getMouseY() < 152:
                        if save.OptionsListAccount[1] == 0:
                            save.OptionsListAccount[1] = 1
                        else:
                            save.OptionsListAccount[1] = 0
                            save.OptionsListAccount[18] = 0
                    elif getMouseY() > 158 and getMouseY() < 220:
                        for i in range(floor(save.InventorySlotsOwned)):
                            this._dummynumber = i
                            if "LockedInvSpace" != str(save.InventoryOrder[floor(this._dummynumber)])
                                and "Blank" != str(save.InventoryOrder[floor(this._dummynumber)]):
                                if save.OptionsListAccount[34] == 0:
                                    save.DummyPixelType = 2.01
                                    i = Engine.engine
                                    save.DummyNumber = round(this._dummynumber
                                      - 16 * save.InventorySelected)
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
                    elif getMouseY() > 226 and getMouseY() < 288:
                        if save.OptionsListAccount[18] == 0:
                            save.OptionsListAccount[18] = 1
                            save.OptionsListAccount[1] = 1
                        else:
                            save.OptionsListAccount[18] = 0
                    elif getMouseY() > 294 and getMouseY() < 356:
                        if this._GeneralINFO[88] == 0:
                            this._GeneralINFO[88] = 1
                        else:
                            save.DummyList = []
                            save.DummyList = FirebaseStorage.sortInventoryLists(
                                save.ChestOrder,
                                save.ChestQuantity,
                                save.ChestMap,
                                CustomLists.SlabItemSort
                            )
                            if len(save.DummyList) > 2
                                and len(save.DummyList[0]) > 10
                                and len(save.ChestOrder) == len(save.DummyList[0])
                                and len(save.DummyList[0]) == len(save.DummyList[1])
                                and len(save.DummyList[0]) == len(save.DummyList[2]):
                                save.ChestOrder = save.DummyList[0]
                                save.ChestQuantity = save.DummyList[1]
                                save.ChestMap = save.DummyList[2]
                            save.DummyList = []
                            this._GeneralINFO[88] = 0
                    elif getMouseY() > 362 and getMouseY() < 424:
                        GemShop(1, 1, 1)
                    else:
                        this._GeneralINFO[88] = 0
                if getMouseY() > 427 and getMouseY() < 452:
                    save.OptionsListAccount[2] = 0
        else:
            this._GeneralINFO[88] = 0
        if IsXYmouseWithinBounds(144, 230, 432, 470) == 1:
            if save.OptionsListAccount[2] == 1:
                save.OptionsListAccount[2] = 0
            else:
                save.OptionsListAccount[2] = 1
        if this._GeneralINFO[88] != this._GeneralINFO[89]:
            this._GeneralINFO[89] = this._GeneralINFO[88]
            if this._UIinventoryOn2[276] == 1:
                removeImage(this._UIinventory2[276])
            this._UIinventory2[276] = addImgInst("ChestB"
              + round(this._GeneralINFO[88] + 8)
              + ".png")
            attachImageToActor(this._UIinventory2[276], this.actor, 44, 294, 1)
            setOrderForImage(
                this._UIinventory2[276],
                getOrderForImage(this._UIinventory2[278]) + 1
            )
            this._UIinventoryOn2[276] = 1
        if save.OptionsListAccount[2] != this._GeneralINFO[67]:
            this._GeneralINFO[67] = save.OptionsListAccount[2]
            moveImageTo(
                this._UIinventory2[278],
                round(31 + 115 * (1 - save.OptionsListAccount[2])), 77, 0.45, Easing.quadOut
            )
            moveImageTo(
                this._UIinventory2[273],
                round(44 + 115 * (1 - save.OptionsListAccount[2])), 90, 0.45, Easing.quadOut
            )
            moveImageTo(
                this._UIinventory2[274],
                round(44 + 115 * (1 - save.OptionsListAccount[2])), 158, 0.45, Easing.quadOut
            )
            moveImageTo(
                this._UIinventory2[275],
                round(44 + 115 * (1 - save.OptionsListAccount[2])), 226, 0.45, Easing.quadOut
            )
            moveImageTo(
                this._UIinventory2[276],
                round(44 + 115 * (1 - save.OptionsListAccount[2])), 294, 0.45, Easing.quadOut
            )
            moveImageTo(
                this._UIinventory2[277],
                round(44 + 115 * (1 - save.OptionsListAccount[2])), 362, 0.45, Easing.quadOut
            )
            if this._UIinventoryOn2[306] == 1:
                moveImageTo(
                    this._UIinventory2[306],
                    round(31 + 115 * (1 - save.OptionsListAccount[2])),
                    round(8 + 69 * (1 - save.OptionsListAccount[2])), 0.45, Easing.quadOut
                )
        if this._UIinventoryOn2[414] == 1
            and IsXYmouseWithinBounds(272, 485, 428, 461) == 1:
            save.MTXpreSelect[3] = "bon_a"
            GemShop(3, -1, -1)
    this._customEvent_MinigameTap()
```

**Uses:** `GemShop`, `IsXYmouseWithinBounds`, `MaxCapacity`, `_customEvent_MinigameTap`, `addImgInst`  
**Reads:** `ChestMap`, `ChestOrder`, `ChestQuantity`, `ChestSlotsOwned`, `CustomLists`, `DummyList`, `DummyNumber`, `DummyNumber2`, `DummyPixelType`, `DummyText2`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `Lv0`, `MTXpreSelect`, `MenuType`, `MenuType2`, `OptionsList`, `OptionsListAccount`, `PopupType`  

### _event_MenuDrawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `MapAFKtarget[*]`, `NinjaInfo[40]`, `RANDOlist[61][*]`, `RANDOlist[61][0]`, `RANDOlist[61][1]`, `WorldServerNames[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled:
    if save.MenuType2 == 6 and this._GeneralINFO[90] > 0:
        graphics.setFont(getFont(318))
        graphics.drawString(">", 241, 429)
        graphics.setFont(getFont(33))
        graphics.drawString(str(this._GeneralINFO[90]), 267, 447)
    if not (save.MenuType != 0
        and save.MenuType != 6
        or save.MenuType2 != 0
        or this._GeneralINFO[97] != 1):
        graphics.setFont(getFont(106))
        graphics.drawString(
            "€", 885, 419 + 6
            * Trigg("sin", 1, 4.5)
        )
    if save.MenuType == 5:
        if save.MenuType2 == 0
            and save.OptionsListAccount[78] != FirebaseStorage.getServerVarLoad("NewStuffButton"):
            graphics.setFont(getFont(106))
            graphics.drawString(
                ",", 716 + 6
                * Trigg("sin", 1, 4.5), 441
            )
        if save.MenuType2 == 13 and this._UIinventoryOn2[293] == 1:
            graphics.setFont(getFont(295))
            graphics.drawString("[", -100, round(45 + 10 * Trigg("sin", 1, 1.5)))
            graphics.setFont(getFont(336))
            this._DummyText = str(CustomLists.RANDOlist[61][0])
            graphics.drawString(
                this._DummyText,
                round(303 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 36
            )
            graphics.setFont(getFont(109))
            this._fonto = getFont(109)
            this._DummyList = []
            this._DummyList.push(557)
            this._DummyList.push(15)
            this._DummyList.push("")
            this._DummyList.push(this._fonto)
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
                this._fonto = LANGUAGEfont()
                this._DummyList[3] = this._fonto
                this._DummyList3 = linesofText(
                    StringTools.replace(
                        str(CustomLists.RANDOlist[61][floor(2
                          + Language())]), " ", "temp"
                    ), this._DummyList
                )
            elif Language() >= 0:
                this._DummyList3 = linesofText(
                    StringTools.replace(
                        str(CustomLists.RANDOlist[61][floor(2
                          + Language())]), " ", "temp"
                    ), this._DummyList
                )
            else:
                this._DummyList3 = linesofText(
                    StringTools.replace(str(CustomLists.RANDOlist[61][1]), " ", "temp"), this._DummyList
                )
            this._dummynumber3 = 0
            graphics.drawString("逃", 531, 434)
            graphics.drawString("送", 568, 434)
            for index in range(len(this._DummyList3)):
                if "*" == str(this._DummyList3[index]).charAt(0):
                    this._dummynumber3 += 8
                if round(74 + 15 * index + this._dummynumber3 - 360 * this._GeneralINFO[113]) > 67
                    and round(74 + 15 * index + this._dummynumber3 - 360 * this._GeneralINFO[113]) < 427:
                    graphics.drawString(str(this._DummyList3[index]), 18, round(74
                      + 15 * index + this._dummynumber3
                      - 360 * this._GeneralINFO[113]))
                if round(74 + 15 * index + this._dummynumber3 - 360 * this._GeneralINFO[113]) <= 67:
                    graphics.drawString("适", 531, 434)
                    if this._GeneralINFO[114] == 0
                        and IsXYmouseWithinBounds(518, 559, 420, 470) == 1
                        and isMouseDown():
                        this._GeneralINFO[114] = 1
                        runLater(10, this.actor):
                            this._GeneralINFO[113] = max(0, round(this._GeneralINFO[113]
                              - 1))
                if round(74 + 15 * index + this._dummynumber3 - 360 * this._GeneralINFO[113]) >= 427:
                    graphics.drawString("选", 568, 434)
                    if this._GeneralINFO[114] == 0
                        and IsXYmouseWithinBounds(560, 600, 420, 470) == 1
                        and isMouseDown():
                        this._GeneralINFO[114] = 1
                        runLater(10, this.actor):
                            this._GeneralINFO[113] = max(0, round(this._GeneralINFO[113]
                              - -1))
        if save.MenuType2 == 8 and this._UIinventoryOn2[133] == 1:
            graphics.setFont(getFont(33))
            graphics.drawString(
                str(CustomLists.WorldServerNames[floor(this._GeneralINFO[18])]),
                round(
                    504
                    - graphics.font.getTextWidth(str(CustomLists.WorldServerNames[floor(this._GeneralINFO[18])]))
                      / Engine.SCALE / 2
                ), 108
            )
            graphics.drawString("SERVERS", 473, 122)
            graphics.drawString(
                CustomLists.WorldServerNames[floor(this._GeneralINFO[22] / 20)]
                  + "_SERVER_"
                + round(this._GeneralINFO[22]
                  - 20 * floor(this._GeneralINFO[22]
                  / 20) + 1), round(504 - graphics.font.getTextWidth(CustomLists.WorldServerNames[floor(this._GeneralINFO[22]
                  / 20)] + "_SERVER_" + round(this._GeneralINFO[22]
                  - 20 * floor(this._GeneralINFO[22] / 20)
                  + 1)) / Engine.SCALE / 2), 430
            )
            for index2 in range(20):
                graphics.drawString(
                    str(round(index2 + 1)),
                    round(304 + 113 * (index2 - 5 * floor(index2 / 5))
                      - graphics.font.getTextWidth(str(round(index2 + 1)))
                      / Engine.SCALE / 2), 155
                      + 68 * floor(index2 / 5)
                )
            graphics.setFont(getFont(109))
            graphics.drawString(
                "Current_Server;",
                round(504 - graphics.font.getTextWidth("Current_Server;")
                  / Engine.SCALE / 2), 416
            )
            graphics.setFont(getFont(484))
            if this._GeneralINFO[17] == 0:
                graphics.drawString("y", 750, 53)
            elif this._GeneralINFO[17] == 1:
                graphics.drawString("z", 222, 53)
                graphics.drawString("y", 750, 53)
            else:
                graphics.drawString("z", 222, 53)
            temp = save.PlayerDATABASE
            if temp[str(save.GetPlayersUsernames[0])].Lv0[0] > 12:
                graphics.drawString("3", 705, 412)
                if floor((save.OptionsListAccount[61] - 1) / 20) == this._GeneralINFO[18]:
                    this._dummynumber3 = save.OptionsListAccount[61] - 1 - 20
                        * floor((save.OptionsListAccount[61] - 1) / 20)
                    graphics.drawString("2", round(225
                      + 113 * (this._dummynumber3
                      - 5 * floor(this._dummynumber3 / 5))), round(138
                      + 68 * floor(this._dummynumber3
                      / 5)))
        if save.MenuType == 5
            and save.MenuType2 == 9
            and this._UIinventoryOn2[134] == 1:
            graphics.setFont(getFont(106))
            graphics.drawString("5", 226, 58)
            for index3 in range(6):
                GetPlayersUsernames_entry = str(save.GetPlayersUsernames[floor(index3
                  + 6 * save.OptionsList[14])])
                this._Xdraw = 186 * (index3 - 3 * floor(index3 / 3))
                this._Ydraw = 136 * floor(index3 / 3)
                if len(save.GetPlayersUsernames) - 6 * save.OptionsList[14] > index3:
                    graphics.setFont(getFont(472))
                    this._dummytext = GetPlayersUsernames_entry
                    graphics.drawString(
                        this._dummytext,
                        round(
                            335
                            - getFont(472).getTextWidth(this._dummytext)
                              / Engine.SCALE / 2 + this._Xdraw
                        ), 115 + this._Ydraw
                    )
                    graphics.setFont(getFont(33))
                    temp = save.PlayerDATABASE
                    this._dummytext = "歯" + round(temp[GetPlayersUsernames_entry].Lv0[0])
                    graphics.drawString(
                        this._dummytext,
                        round(335 - graphics.font.getTextWidth(this._dummytext)
                          / Engine.SCALE / 2 + this._Xdraw), 133
                          + this._Ydraw
                    )
                    graphics.setFont(getFont(33))
                    r = save.MonsterDefinitionsGET
                    temp = save.PlayerDATABASE
                    this._dummytext = str(r[str(temp[GetPlayersUsernames_entry].AFKtarget)].AFKtype)
                    graphics.drawString(this._dummytext, 240
                      + this._Xdraw, 175 + this._Ydraw)
                    r = save.MonsterDefinitionsGET
                    temp = save.PlayerDATABASE
                    o = GetPlayersUsernames_entry
                    this._dummytext = str(r[str(temp[o].AFKtarget)].Name)
                    if Language() >= 2:
                        graphics.setFont(LANGUAGEfont())
                    else:
                        r = save.MonsterDefinitionsGET
                        temp = save.PlayerDATABASE
                        if "FIGHTING" == r[str(temp[GetPlayersUsernames_entry].AFKtarget)].AFKtype:
                            this._dummytext += "s"
                    temp = len(this._dummytext)
                    for o in range(temp):
                        if getFont(109).getTextWidth(this._dummytext.substring(0, o)) / Engine.SCALE > 87:
                            this._dummytext = this._dummytext.substring(0, o - 2)
                              + "..."
                            break
                    graphics.setFont(getFont(109))
                    if Language() >= 2:
                        graphics.setFont(LANGUAGEfont())
                    graphics.drawString(this._dummytext, 273
                      + this._Xdraw, 197 + this._Ydraw)
                    graphics.setFont(getFont(109))
                    if save.OptionsListAccount[17] == 1:
                        graphics.setFont(getFont(106))
                        graphics.drawString("+", 239 + this._Xdraw, 148 + this._Ydraw)
                        graphics.setFont(getFont(109))
                        if save.UserInfo[0] == save.GetPlayersUsernames[floor(index3 + 6 * save.OptionsList[14])]:
                            this._DummyText = "Currently_Playing!"
                        else:
                            r = save.TimeAway.GlobalTime
                            temp = save.PlayerDATABASE
                            this._DummyText = str(TimerDisplay(r
                              - temp[GetPlayersUsernames_entry].PlayerAwayTime))
                        graphics.drawString(
                            this._DummyText,
                            round(327 + this._Xdraw
                              - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2), 157
                              + this._Ydraw
                        )
                        this._dummytext = "index3"
                    else:
                        this._dummytext = "h"
                    if index3 == 0:
                        graphics.setFont(getFont(106))
                        graphics.drawString(this._dummytext, 752
                          + this._Xdraw, 57 + this._Ydraw)
            r = this._UIinventoryOn2[142] == 1
                and save.UserInfo[0] == save.GetPlayersUsernames[floor(this._GeneralINFO[33])]
        if save.MenuType == 5
            and save.MenuType2 == 10
            and this._UIinventoryOn2[143] == 1:
            if len(save.MapBon[floor(save.CurrentMap)]) >= 3:
                temp = save.MonsterDefinitionsGET
                if str(CustomLists.MapAFKtarget[floor(save.CurrentMap)]) in save.MonsterDefinitionsGET
                    and "Nothing" != CustomLists.MapAFKtarget[floor(save.CurrentMap)]
                    and "Z" != CustomLists.MapAFKtarget[floor(save.CurrentMap)]
                    and getCurrentSceneName() not in CustomLists.NinjaInfo[40]:
                    if getbonus2(1, 585, -1) >= 1:
                        temp = save.MonsterDefinitionsGET
                        r = "FIGHTING" == temp[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].AFKtype
                    else:
                        r = false
                    if r:
                        graphics.setFont(getFont(101))
                        graphics.drawString("J", 343, 79)
                        getFont(108).set_letterSpacing(-1)
                        getFont(652).set_letterSpacing(-1)
                        getFont(244).set_letterSpacing(-1)
                        for index4 in range(3):
                            this._dummynumber3 = 0
                            if index4 == 0:
                                graphics.setFont(getFont(244))
                            elif index4 == 1:
                                graphics.setFont(getFont(652))
                                this._dummynumber3 = -2
                            else:
                                graphics.setFont(getFont(108))
                            this._dummynumber2 = ArcaneType("ArcaneMapMulti_bon", index4, 99)
                            this._DummyText = str(floor(1000
                              * (1 + this._dummynumber2 / 100))
                              / 1000)
                            if len(this._DummyText) < 2:
                                this._DummyText += "."
                            while len(this._DummyText) < 5:
                                this._DummyText += "0"
                            this._DummyText += "千"
                            if index4 == 0:
                                graphics.drawString(
                                    this._DummyText,
                                    round(358 + 54 * index4
                                      - graphics.font.getTextWidth(this._DummyText)
                                      / Engine.SCALE / 2), round(66
                                      + this._dummynumber3)
                                )
                            graphics.drawString(
                                this._DummyText,
                                round(358 + 54 * index4
                                  - graphics.font.getTextWidth(this._DummyText)
                                  / Engine.SCALE / 2), round(65
                                  + this._dummynumber3)
                            )
                        getFont(108).set_letterSpacing(0)
                        getFont(652).set_letterSpacing(0)
                        getFont(244).set_letterSpacing(0)
            r = []
            this._DummyList2 = []
            temp = save.MonsterDefinitionsGET
            r.push(str(temp[save.AFKtarget].AFKtype))
            r = this._DummyList2
            temp = save.MonsterDefinitionsGET
            r.push(str(temp[save.AFKtarget].Name))
            temp = save.MonsterDefinitionsGET
            if "FIGHTING" == temp[save.AFKtarget].AFKtype and Language() < 2:
                this._DummyList2[1] += "s"
            graphics.setFont(getFont(33))
            graphics.drawString(
                str(this._DummyList2[0]),
                round(562 - graphics.font.getTextWidth(str(this._DummyList2[0]))
                  / Engine.SCALE / 2), 119
            )
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            graphics.drawString(
                str(this._DummyList2[1]),
                round(562 - graphics.font.getTextWidth(str(this._DummyList2[1]))
                  / Engine.SCALE / 2), 133
            )
            graphics.setFont(getFont(33))
            this._DummyList2 = []
            temp = save.MonsterDefinitionsGET
            if "FIGHTING" != temp[save.AFKtarget].AFKtype:
                temp = save.MonsterDefinitionsGET
                if "Nothing" != temp[save.AFKtarget].AFKtype:
                    temp = save.MonsterDefinitionsGET
                    r = "Paying_Respect" == temp[save.AFKtarget].AFKtype
                else:
                    r = true
            else:
                r = true
            if r:
                temp = save.MonsterDefinitionsGET
                if "FIGHTING" == temp[save.AFKtarget].AFKtype:
                    if this._AFKnumberCalcs[0] == 1:
                        this._AFKnumberCalcs[0] = 0
                        this._AFKnumberCalcs[1] = HourlyKillRate("Fighting")
                        this._AFKnumberCalcs[2] = HourlyKillRate("SurvivabilityPCT")
                        this._AFKnumberCalcs[3] = AFKgainrates("Fighting")
                    if this._AFKnumberCalcs[1] * this._AFKnumberCalcs[3] * (this._AFKnumberCalcs[2] / 100) * ArbitraryCode("KillPerKill") < 1000000000:
                        this._DummyList2.push(
                            StringTools.replace(
                                str(CommaNotation(round(this._AFKnumberCalcs[1]
                                  * this._AFKnumberCalcs[3]
                                  * (this._AFKnumberCalcs[2] / 100)
                                  * ArbitraryCode("KillPerKill")))), ",", "!"
                            ) + ",*"
                        )
                    else:
                        this._DummyList2.push(
                            StringTools.replace(
                                str(NotateNumber(this._AFKnumberCalcs[1]
                                  * this._AFKnumberCalcs[3]
                                  * (this._AFKnumberCalcs[2] / 100)
                                  * ArbitraryCode("KillPerKill"), "Big")), ",", "!"
                            ) + ",*"
                        )
                    r = this._AFKnumberCalcs[1]
                      * this._AFKnumberCalcs[3]
                      * (this._AFKnumberCalcs[2] / 100)
                    temp = CustomMaps.MonsterDrops
                    t = temp[save.AFKtarget][0][1]
                    temp = CustomMaps.MonsterDrops
                    if r * t * temp[save.AFKtarget][0][2] * ArbitraryCode("MonsterCash") > 2000000000:
                        r = this._DummyList2
                        t = this._AFKnumberCalcs[1]
                          * this._AFKnumberCalcs[3]
                          * (this._AFKnumberCalcs[2] / 100)
                        temp = CustomMaps.MonsterDrops
                        i = temp[save.AFKtarget][0][1]
                        temp = CustomMaps.MonsterDrops
                        r.push(
                            t * i
                            * temp[save.AFKtarget][0][2]
                            * ArbitraryCode("MonsterCash") + ",money"
                        )
                    else:
                        r = this._DummyList2
                        t = this._AFKnumberCalcs[1]
                          * this._AFKnumberCalcs[3]
                          * (this._AFKnumberCalcs[2] / 100)
                        temp = CustomMaps.MonsterDrops
                        i = temp[save.AFKtarget][0][1]
                        temp = CustomMaps.MonsterDrops
                        r.push(
                            round(
                                t * i
                                * temp[save.AFKtarget][0][2]
                                * ArbitraryCode("MonsterCash")
                            ) + ",money"
                        )
                    r = this._AFKnumberCalcs[1]
                      * this._AFKnumberCalcs[3]
                      * (this._AFKnumberCalcs[2] / 100)
                    temp = save.MonsterDefinitionsGET
                    t = temp[save.AFKtarget].ExpGiven
                    temp = save.MonsterDefinitionsGET
                    if r * t * ExpMulti(temp[save.AFKtarget].ExpType) < 1000000000:
                        r = this._DummyList2
                        t = this._AFKnumberCalcs[1]
                          * this._AFKnumberCalcs[3]
                          * (this._AFKnumberCalcs[2] / 100)
                        temp = save.MonsterDefinitionsGET
                        i = temp[save.AFKtarget].ExpGiven
                        temp = save.MonsterDefinitionsGET
                        r.push(str(StringTools.replace(str(CommaNotation(round(t * i * ExpMulti(temp[save.AFKtarget].ExpType)))), ",", "!")))
                    else:
                        r = this._DummyList2
                        t = this._AFKnumberCalcs[1]
                          * this._AFKnumberCalcs[3]
                          * (this._AFKnumberCalcs[2] / 100)
                        temp = save.MonsterDefinitionsGET
                        i = temp[save.AFKtarget].ExpGiven
                        temp = save.MonsterDefinitionsGET
                        r.push(
                            StringTools.replace(
                                str(NotateNumber(t * i
                                  * ExpMulti(temp[save.AFKtarget].ExpType), "Big")), ",", "!"
                            ) + "temp"
                        )
                    this._DummyList2.push(this._AFKnumberCalcs[2] + "%")
                    this._DummyList2.push(floor(100 * this._AFKnumberCalcs[3]) + "%")
                    if not (Summoning("GrimoireWraith", 0, 0) != 1
                        and Windwalker("CompassTempest", 0, 0) != 1):
                        this._DummyList2 = []
                        this._DummyList2.push(0)
                        this._DummyList2.push(1)
                        this._DummyList2.push(2)
                        this._DummyList2.push(3)
                        this._DummyList2.push(4)
                    temp = save.MonsterDefinitionsGET
                    if temp[save.AFKtarget].MonsterHPTotal > 1000000:
                        temp = save.MonsterDefinitionsGET
                        if temp[save.AFKtarget].MonsterHPTotal > 10000000000000000000000000:
                            r = this._DummyList2
                            temp = save.MonsterDefinitionsGET
                            r.push(
                                StringTools.replace(
                                    str(NotateNumber(temp[save.AFKtarget].MonsterHPTotal
                                      / 1000000000000000000, "Big")), ",", "!"
                                ) + ",염"
                            )
                        else:
                            temp = save.MonsterDefinitionsGET
                            if temp[save.AFKtarget].MonsterHPTotal > 10000000000000000000:
                                r = this._DummyList2
                                temp = save.MonsterDefinitionsGET
                                r.push(
                                    StringTools.replace(
                                        str(CommaNotation(temp[save.AFKtarget].MonsterHPTotal
                                          / 1000000000000000000)), ",", "!"
                                    ) + ",염"
                                )
                            else:
                                r = this._DummyList2
                                temp = save.MonsterDefinitionsGET
                                r.push(
                                    StringTools.replace(
                                        str(NotateNumber(temp[save.AFKtarget].MonsterHPTotal, "Big")), ",", "!"
                                    ) + ",#"
                                )
                    else:
                        r = this._DummyList2
                        temp = save.MonsterDefinitionsGET
                        r.push(
                            StringTools.replace(
                                str(CommaNotation(temp[save.AFKtarget].MonsterHPTotal)), ",", "!"
                            ) + ",#"
                        )
                else:
                    this._DummyList2.push("0,*")
                    this._DummyList2.push("0,money")
                    this._DummyList2.push("0")
                    this._DummyList2.push("0%")
                    this._DummyList2.push("0%")
                    this._DummyList2.push(420)
                this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                if this._dummynumber3 * this._AFKnumberCalcs[1] * this._AFKnumberCalcs[3] * (this._AFKnumberCalcs[2] / 100) != 0:
                    this._DummyList2.push("1_in_"
                      + NotateNumber(max(1, 1
                      / (this._dummynumber3 * this._AFKnumberCalcs[1] * this._AFKnumberCalcs[3] * (this._AFKnumberCalcs[2] / 100))), "Big")
                      + "hr")
                else:
                    this._DummyList2.push("0%")
                temp = save.MonsterDefinitionsGET
                if "FIGHTING" == temp[save.AFKtarget].AFKtype:
                    this._DummyList2.push(floor(ArbitraryCode("HitChancePCT")) + "%")
                else:
                    this._DummyList2.push("56%,temp")
                this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                temp = save.MonsterDefinitionsGET
                if "FIGHTING" == temp[save.AFKtarget].AFKtype:
                    r = this._DummyList2
                    temp = save.MonsterDefinitionsGET
                    r.push(temp[save.AFKtarget].Defence / 2)
                    r = this._DummyList2
                    temp = save.MonsterDefinitionsGET
                    r.push(1.5 * temp[save.AFKtarget].Defence)
                else:
                    this._DummyList2.push(5)
                    this._DummyList2.push(24)
                temp = save.MonsterDefinitionsGET
                if "FIGHTING" == temp[save.AFKtarget].AFKtype:
                    this._DummyNumber6 = PlayerAccTot()
                    if this._DummyNumber6 < 10000000:
                        this._DummyList2.push(floor(this._DummyNumber6))
                    else:
                        this._DummyList2.push(this._DummyNumber6)
                else:
                    this._DummyList2.push(12)
            else:
                temp = save.MonsterDefinitionsGET
                if "MINING" == temp[save.AFKtarget].AFKtype:
                    if HourlyKillRate("Mining") * AFKgainrates("Mining") * (1 + SkillStats("MiningMultiOre") / 100) * SkillStats("MiningOreValue") > 1000000000000:
                        this._DummyList2.push(
                            StringTools.replace(
                                str(NotateNumber(HourlyKillRate("Mining")
                                  * AFKgainrates("Mining")
                                  * (1 + SkillStats("MiningMultiOre") / 100)
                                  * SkillStats("MiningOreValue")
                                  / 1000000, "Big")), ",", "!"
                            ) + "禧,{"
                        )
                    elif HourlyKillRate("Mining") * AFKgainrates("Mining") * (1 + SkillStats("MiningMultiOre") / 100) * SkillStats("MiningOreValue") > 100000000:
                        this._DummyList2.push(
                            StringTools.replace(
                                str(CommaNotation(floor(HourlyKillRate("Mining")
                                  * AFKgainrates("Mining")
                                  * (1 + SkillStats("MiningMultiOre") / 100)
                                  * SkillStats("MiningOreValue")
                                  / 1000000))), ",", "!"
                            ) + "禧,{"
                        )
                    else:
                        this._DummyList2.push(
                            StringTools.replace(
                                str(CommaNotation(floor(HourlyKillRate("Mining")
                                  * AFKgainrates("Mining")
                                  * (1 + SkillStats("MiningMultiOre") / 100)
                                  * SkillStats("MiningOreValue")))), ",", "!"
                            ) + ",{"
                        )
                    this._DummyList2.push(
                        round(
                            HourlyKillRate("Mining")
                            * AFKgainrates("Mining") * 0
                        ) + ",money"
                    )
                    r = this._DummyList2
                    t = HourlyKillRate("Mining")
                        * AFKgainrates("Mining")
                    temp = save.MonsterDefinitionsGET
                    i = t * temp[save.AFKtarget].ExpGiven
                    temp = save.MonsterDefinitionsGET
                    r.push(str(NotateNumber(i
                      * ExpMulti(temp[save.AFKtarget].ExpType), "Big")))
                    this._DummyList2.push("100%")
                    this._DummyList2.push(floor(100 * AFKgainrates("Mining")) + "%")
                    this._DummyList2.push(SkillStats("MiningOreValue"))
                    this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                    if this._dummynumber3 * HourlyKillRate("Mining") * AFKgainrates("Mining") != 0:
                        this._DummyList2.push(
                            "1_in_"
                            + NotateNumber(
                                max(
                                    1, 1
                                    / (
                                        this._dummynumber3
                                        * HourlyKillRate("Mining")
                                        * AFKgainrates("Mining")
                                    )
                                ), "Big"
                            ) + "hr"
                        )
                    else:
                        this._DummyList2.push("0%")
                    this._DummyList2.push(floor(100
                      * RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining"))
                      + "%")
                    this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                    r = this._DummyList2
                    temp = save.MonsterDefinitionsGET
                    r.push(temp[save.AFKtarget].Defence / 4)
                    r = this._DummyList2
                    temp = save.MonsterDefinitionsGET
                    r.push(temp[save.AFKtarget].Defence / 0.1)
                    this._DummyList2.push(SkillStats("MiningEfficiency"))
                else:
                    temp = save.MonsterDefinitionsGET
                    if "SMITHING" != temp[save.AFKtarget].AFKtype:
                        temp = save.MonsterDefinitionsGET
                        if "CHOPPIN" == temp[save.AFKtarget].AFKtype:
                            if HourlyKillRate("Choppin") * AFKgainrates("Choppin") * (1 + SkillStats("ChoppinMultiOre") / 100) * SkillStats("ChoppinOreValue") > 1000000000000:
                                this._DummyList2.push(
                                    StringTools.replace(
                                        str(NotateNumber(HourlyKillRate("Choppin")
                                          * AFKgainrates("Choppin")
                                          * (1 + SkillStats("ChoppinMultiOre") / 100)
                                          * SkillStats("ChoppinOreValue")
                                          / 1000000, "Big")), ",", "!"
                                    ) + "禧,}"
                                )
                            elif HourlyKillRate("Choppin") * AFKgainrates("Choppin") * (1 + SkillStats("ChoppinMultiOre") / 100) * SkillStats("ChoppinOreValue") > 100000000:
                                this._DummyList2.push(
                                    StringTools.replace(
                                        str(CommaNotation(floor(HourlyKillRate("Choppin")
                                          * AFKgainrates("Choppin")
                                          * (1 + SkillStats("ChoppinMultiOre") / 100)
                                          * SkillStats("ChoppinOreValue")
                                          / 1000000))), ",", "!"
                                    ) + "禧,}"
                                )
                            else:
                                this._DummyList2.push(
                                    StringTools.replace(
                                        str(CommaNotation(floor(HourlyKillRate("Choppin")
                                          * AFKgainrates("Choppin")
                                          * (1 + SkillStats("ChoppinMultiOre") / 100)
                                          * SkillStats("ChoppinOreValue")))), ",", "!"
                                    ) + ",}"
                                )
                            this._DummyList2.push(
                                round(
                                    0
                                    * HourlyKillRate("Choppin")
                                    * AFKgainrates("Choppin")
                                ) + ",money"
                            )
                            r = this._DummyList2
                            t = HourlyKillRate("Choppin")
                                * AFKgainrates("Choppin")
                            temp = save.MonsterDefinitionsGET
                            i = t * temp[save.AFKtarget].ExpGiven
                            temp = save.MonsterDefinitionsGET
                            r.push(str(NotateNumber(i
                              * ExpMulti(temp[save.AFKtarget].ExpType), "Big")))
                            this._DummyList2.push("100%")
                            this._DummyList2.push(floor(100 * AFKgainrates("Choppin"))
                              + "%")
                            this._DummyList2.push(SkillStats("ChoppinOreValue"))
                            this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                            if this._dummynumber3 != 0:
                                this._DummyList2.push(
                                    "1_in_"
                                    + NotateNumber(
                                        max(
                                            1, 1
                                            / (
                                                this._dummynumber3
                                                * HourlyKillRate("Choppin")
                                                * AFKgainrates("Choppin")
                                            )
                                        ), "Big"
                                    ) + "hr"
                                )
                            else:
                                this._DummyList2.push("1_in_inf")
                            this._DummyList2.push(floor(100
                              * RunCodeOfTypeXforThingY("ChanceToHarvest", "Choppin"))
                              + "%")
                            this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                            r = this._DummyList2
                            temp = save.MonsterDefinitionsGET
                            r.push(temp[save.AFKtarget].Defence / 4)
                            r = this._DummyList2
                            temp = save.MonsterDefinitionsGET
                            r.push(temp[save.AFKtarget].Defence / 0.1)
                            this._DummyList2.push(SkillStats("ChoppinEfficiency"))
                        else:
                            temp = save.MonsterDefinitionsGET
                            if "FISHING" == temp[save.AFKtarget].AFKtype:
                                if HourlyKillRate("Fishing") * AFKgainrates("Fishing") * (1 + SkillStats("FishingMultiOre") / 100) > 100000000:
                                    this._DummyList2.push(
                                        StringTools.replace(
                                            str(CommaNotation(floor(HourlyKillRate("Fishing")
                                              * AFKgainrates("Fishing")
                                              * (1 + SkillStats("FishingMultiOre") / 100)
                                              / 1000000))), ",", "!"
                                        ) + "禧,&"
                                    )
                                else:
                                    this._DummyList2.push(
                                        StringTools.replace(
                                            str(CommaNotation(floor(HourlyKillRate("Fishing")
                                              * AFKgainrates("Fishing")
                                              * (1 + SkillStats("FishingMultiOre") / 100)))), ",", "!"
                                        ) + ",&"
                                    )
                                this._DummyList2.push(
                                    round(
                                        0
                                        * HourlyKillRate("Fishing")
                                        * AFKgainrates("Fishing")
                                    ) + ",money"
                                )
                                r = this._DummyList2
                                t = HourlyKillRate("Fishing")
                                    * AFKgainrates("Fishing")
                                temp = save.MonsterDefinitionsGET
                                i = t * temp[save.AFKtarget].ExpGiven
                                temp = save.MonsterDefinitionsGET
                                r.push(str(NotateNumber(i
                                  * ExpMulti(temp[save.AFKtarget].ExpType), "Big")))
                                this._DummyList2.push(HourlyKillRate("SurvivabilityPCT")
                                  + "%")
                                this._DummyList2.push(floor(100
                                  * AFKgainrates("Fishing"))
                                  + "%")
                                this._DummyList2.push(floor(100
                                  * SkillStats("FishingOreValue"))
                                  / 100)
                                this._DummyList2.push(
                                    "1_in_"
                                    + NotateNumber(
                                        max(
                                            1, 1
                                            / (
                                                0.0015
                                                * ArbitraryCode("CardChanceMulti")
                                                * HourlyKillRate("Fishing")
                                                * AFKgainrates("Fishing")
                                            )
                                        ), "Big"
                                    ) + "hr"
                                )
                                this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                                this._DummyList2.push(floor(100
                                  * RunCodeOfTypeXforThingY("ChanceToHarvest", "Fishing"))
                                  + "%")
                                this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                                this._DummyList2.push(FishingToolkit("EffReq1"))
                                this._DummyList2.push(FishingToolkit("EffReq3"))
                                this._DummyList2.push(SkillStats("FishingEfficiency"))
                                this._DummyList2.push(FishingToolkit("EffReq2"))
                            else:
                                temp = save.MonsterDefinitionsGET
                                if "CATCHING" == temp[save.AFKtarget].AFKtype:
                                    if HourlyKillRate("Catching") * AFKgainrates("Catching") * (1 + SkillStats("CatchingMultiOre") / 100) * SkillStats("CatchingOreValue") > 100000000:
                                        this._DummyList2.push(StringTools.replace(str(CommaNotation(floor(HourlyKillRate("Catching") * AFKgainrates("Catching") * (1 + SkillStats("CatchingMultiOre") / 100) * SkillStats("CatchingOreValue") / 1000000))), ",", "!")
                                          + "禧,[")
                                    else:
                                        this._DummyList2.push(StringTools.replace(str(CommaNotation(floor(HourlyKillRate("Catching") * AFKgainrates("Catching") * (1 + SkillStats("CatchingMultiOre") / 100) * SkillStats("CatchingOreValue")))), ",", "!")
                                          + ",[")
                                    this._DummyList2.push(
                                        round(
                                            0
                                            * HourlyKillRate("Catching")
                                            * AFKgainrates("Catching")
                                        ) + ",money"
                                    )
                                    r = this._DummyList2
                                    t = HourlyKillRate("Catching")
                                        * AFKgainrates("Catching")
                                    temp = save.MonsterDefinitionsGET
                                    i = t * temp[save.AFKtarget].ExpGiven
                                    temp = save.MonsterDefinitionsGET
                                    r.push(str(NotateNumber(i
                                      * ExpMulti(temp[save.AFKtarget].ExpType), "Big")))
                                    this._DummyList2.push(HourlyKillRate("SurvivabilityPCT")
                                      + "%")
                                    this._DummyList2.push(floor(100
                                      * AFKgainrates("Catching"))
                                      + "%")
                                    this._DummyList2.push(floor(100
                                      * SkillStats("CatchingOreValue"))
                                      / 100)
                                    this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                                    if this._dummynumber3 != 0:
                                        this._DummyList2.push(
                                            "1_in_"
                                            + NotateNumber(
                                                max(
                                                    1, 1
                                                    / (
                                                        this._dummynumber3
                                                        * HourlyKillRate("Catching")
                                                        * AFKgainrates("Catching")
                                                    )
                                                ), "Big"
                                            ) + "hr"
                                        )
                                    else:
                                        this._DummyList2.push("1_in_inf")
                                    this._DummyList2.push(floor(100
                                      * RunCodeOfTypeXforThingY("ChanceToHarvest", "Catching"))
                                      + "%")
                                    this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                                    r = this._DummyList2
                                    temp = save.MonsterDefinitionsGET
                                    r.push(temp[save.AFKtarget].Defence / 4)
                                    r = this._DummyList2
                                    temp = save.MonsterDefinitionsGET
                                    r.push(temp[save.AFKtarget].Defence / 0.1)
                                    this._DummyList2.push(SkillStats("CatchingEfficiency"))
                                else:
                                    temp = save.MonsterDefinitionsGET
                                    if "COOKING" == temp[save.AFKtarget].AFKtype:
                                        this._DummyList2.push(
                                            StringTools.replace(
                                                str(CommaNotation(SkillStats("CookingBaseLadlePerDay")
                                                  * AFKgainrates("Cooking"))), ",", "!"
                                            ) + ",^"
                                        )
                                        this._DummyList2.push(round(0
                                          * 100 * AFKgainrates("Cooking"))
                                          + ",money")
                                        r = this._DummyList2
                                        t = AFKgainrates("Cooking")
                                        temp = save.MonsterDefinitionsGET
                                        i = t * temp[save.AFKtarget].ExpGiven
                                        temp = save.MonsterDefinitionsGET
                                        r.push(str(NotateNumber(i
                                          * ExpMulti(temp[save.AFKtarget].ExpType), "Big")))
                                        this._DummyList2.push(HourlyKillRate("SurvivabilityPCT")
                                          + "%")
                                        this._DummyList2.push(floor(100
                                          * AFKgainrates("Cooking"))
                                          + "%")
                                        r = this._DummyList2
                                        t = SkillStats("CookingEfficiency")
                                        temp = save.MonsterDefinitionsGET
                                        r.push(floor(max(pow(t / (10 * temp[save.AFKtarget].Defence), 0.25 + ArbitraryCode("CookingProwess")), 1)))
                                        this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                                        if this._dummynumber3 != 0:
                                            this._DummyList2.push(
                                                "1_in_"
                                                + NotateNumber(
                                                    max(1, 1 / (100
                                                      * this._dummynumber3
                                                      * AFKgainrates("Cooking"))), "Big"
                                                )
                                            )
                                        else:
                                            this._DummyList2.push("1_in_inf")
                                        this._DummyList2.push(floor(100
                                          * RunCodeOfTypeXforThingY("ChanceToHarvest", "Cooking"))
                                          + "%")
                                        this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                                        r = this._DummyList2
                                        temp = save.MonsterDefinitionsGET
                                        r.push(temp[save.AFKtarget].Defence / 4)
                                        r = this._DummyList2
                                        temp = save.MonsterDefinitionsGET
                                        r.push(temp[save.AFKtarget].Defence / 0.1)
                                        this._DummyList2.push(SkillStats("CookingEfficiency"))
                                    else:
                                        temp = save.MonsterDefinitionsGET
                                        if "LABORATORY" == temp[save.AFKtarget].AFKtype:
                                            this._DummyList2.push(StringTools.replace(str(CommaNotation(0)), ",", "!")
                                              + "temp")
                                            this._DummyList2.push(round(0
                                              * 100 * AFKgainrates("Laboratory"))
                                              + ",money")
                                            r = this._DummyList2
                                            t = AFKgainrates("Laboratory")
                                            temp = save.MonsterDefinitionsGET
                                            i = t
                                                * temp[save.AFKtarget].ExpGiven
                                                * RunCodeOfTypeXforThingY("ChanceToHarvest", "Laboratory")
                                            temp = save.MonsterDefinitionsGET
                                            r.push(str(NotateNumber(i
                                              * ExpMulti(temp[save.AFKtarget].ExpType), "Big")))
                                            this._DummyList2.push(HourlyKillRate("SurvivabilityPCT")
                                              + "%")
                                            this._DummyList2.push(floor(100
                                              * AFKgainrates("Laboratory"))
                                              + "%")
                                            r = this._DummyList2
                                            t = SkillStats("LaboratoryEfficiency")
                                            temp = save.MonsterDefinitionsGET
                                            r.push(floor(max(pow(t / (10 * temp[save.AFKtarget].Defence), 0.25 + ArbitraryCode("LaboratoryProwess")), 1)))
                                            this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                                            if this._dummynumber3 != 0:
                                                this._DummyList2.push(
                                                    "1_in_"
                                                    + NotateNumber(
                                                        max(1, 1 / (100
                                                          * this._dummynumber3
                                                          * AFKgainrates("Laboratory"))), "Big"
                                                    )
                                                )
                                            else:
                                                this._DummyList2.push("1_in_inf")
                                            this._DummyList2.push(floor(100
                                              * RunCodeOfTypeXforThingY("ChanceToHarvest", "Laboratory"))
                                              + "%")
                                            this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                                            r = this._DummyList2
                                            temp = save.MonsterDefinitionsGET
                                            r.push(temp[save.AFKtarget].Defence / 4)
                                            r = this._DummyList2
                                            temp = save.MonsterDefinitionsGET
                                            r.push(temp[save.AFKtarget].Defence / 0.1)
                                            this._DummyList2.push(SkillStats("LaboratoryEfficiency"))
                                        else:
                                            temp = save.MonsterDefinitionsGET
                                            if "DIVINITY" == temp[save.AFKtarget].AFKtype:
                                                this._DummyList2.push(StringTools.replace(str(CommaNotation(0)), ",", "!")
                                                  + "temp")
                                                this._DummyList2.push(round(0
                                                  * 100 * AFKgainrates("Divinity"))
                                                  + ",money")
                                                this._DummyList2.push(str(NotateNumber(AFKgainrates("Divinity")
                                                  * Divinity("DivPerHr_EXP", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0), "Big")))
                                                this._DummyList2.push(HourlyKillRate("SurvivabilityPCT")
                                                  + "%")
                                                this._DummyList2.push(floor(100
                                                  * AFKgainrates("Divinity"))
                                                  + "%")
                                                r = this._DummyList2
                                                t = SkillStats("DivinityEfficiency")
                                                temp = save.MonsterDefinitionsGET
                                                r.push(floor(max(pow(t / (10 * temp[save.AFKtarget].Defence), 0.25 + ArbitraryCode("DivinityProwess")), 1)))
                                                this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                                                if this._dummynumber3 != 0:
                                                    this._DummyList2.push(
                                                        "1_in_"
                                                        + NotateNumber(
                                                            max(1, 1 / (100
                                                              * this._dummynumber3
                                                              * AFKgainrates("Divinity"))), "Big"
                                                        )
                                                    )
                                                else:
                                                    this._DummyList2.push("1_in_inf")
                                                this._DummyList2.push(floor(100
                                                  * RunCodeOfTypeXforThingY("ChanceToHarvest", "Divinity"))
                                                  + "%")
                                                this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                                                r = this._DummyList2
                                                temp = save.MonsterDefinitionsGET
                                                r.push(temp[save.AFKtarget].Defence / 4)
                                                r = this._DummyList2
                                                temp = save.MonsterDefinitionsGET
                                                r.push(temp[save.AFKtarget].Defence
                                                  / 0.1)
                                                this._DummyList2.push(SkillStats("DivinityEfficiency"))
                                            else:
                                                temp = save.MonsterDefinitionsGET
                                                if "SPELUNKING" == temp[save.AFKtarget].AFKtype:
                                                    if HourlyKillRate("Spelunking") * AFKgainrates("Spelunking") * (1 + Spelunk("SpelunkingMultiOre", 0, 0) / 100) * Spelunk("SpelunkingOreValue", 0, 0) > 100000000:
                                                        this._DummyList2.push(
                                                            StringTools.replace(
                                                                str(CommaNotation(floor(HourlyKillRate("Spelunking")
                                                                  * AFKgainrates("Spelunking")
                                                                  * (1 + Spelunk("SpelunkingMultiOre", 0, 0) / 100)
                                                                  * Spelunk("SpelunkingOreValue", 0, 0)
                                                                  / 1000000))), ",", "!"
                                                            ) + "禧,袍"
                                                        )
                                                    else:
                                                        this._DummyList2.push(
                                                            StringTools.replace(
                                                                str(CommaNotation(floor(HourlyKillRate("Spelunking")
                                                                  * AFKgainrates("Spelunking")
                                                                  * (1 + Spelunk("SpelunkingMultiOre", 0, 0) / 100)
                                                                  * Spelunk("SpelunkingOreValue", 0, 0)))), ",", "!"
                                                            ) + ",袍"
                                                        )
                                                    this._DummyList2.push("0,money")
                                                    r = this._DummyList2
                                                    t = HourlyKillRate("Spelunking")
                                                        * AFKgainrates("Spelunking")
                                                    temp = save.MonsterDefinitionsGET
                                                    i = t * temp[save.AFKtarget].ExpGiven
                                                    temp = save.MonsterDefinitionsGET
                                                    r.push(str(NotateNumber(i
                                                      * ExpMulti(temp[save.AFKtarget].ExpType), "Big")))
                                                    this._DummyList2.push(HourlyKillRate("SurvivabilityPCT")
                                                      + "%")
                                                    this._DummyList2.push(floor(100
                                                      * AFKgainrates("Spelunking"))
                                                      + "%")
                                                    this._DummyList2.push(floor(100
                                                      * Spelunk("SpelunkingOreValue", 0, 0))
                                                      / 100)
                                                    this._dummynumber3 = ArbitraryCode("CardChanceDaily")
                                                    if this._dummynumber3 != 0:
                                                        this._DummyList2.push(
                                                            "1_in_"
                                                            + NotateNumber(
                                                                max(
                                                                    1, 1
                                                                    / (
                                                                        this._dummynumber3
                                                                        * HourlyKillRate("Catching")
                                                                        * AFKgainrates("Catching")
                                                                    )
                                                                ), "Big"
                                                            ) + "hr"
                                                        )
                                                    else:
                                                        this._DummyList2.push("1_in_inf")
                                                    this._DummyList2.push(floor(100
                                                      * RunCodeOfTypeXforThingY("ChanceToHarvest", "Spelunking"))
                                                      + "%")
                                                    this._DummyList2.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[70])
                                                    r = this._DummyList2
                                                    temp = save.MonsterDefinitionsGET
                                                    r.push(temp[save.AFKtarget].Defence
                                                      / 4)
                                                    r = this._DummyList2
                                                    temp = save.MonsterDefinitionsGET
                                                    r.push(temp[save.AFKtarget].Defence
                                                      / 0.1)
                                                    this._DummyList2.push(Spelunk("SpelunkingEfficiency", 0, 0))
    if not (this._GeneralINFO[4] != 0.5
        or this._UIinventoryOn2[89] != 1
        or save.MenuType != 0
        and save.MenuType != 6
        or save.MenuType2 != 0
        and save.MenuType2 != 69):
        graphics.setFont(getFont(80))
        this._dummytext = str(save.OptionsListAccount[33])
        graphics.drawString(
            this._dummytext,
            round(
                this._GeneralINFO[6][0] - 56
                + (63 - graphics.font.getTextWidth(this._dummytext) / Engine.SCALE / 2)
                - getScreenX()
            ),
            round(this._GeneralINFO[6][1] - (43 + getScreenY()))
        )
        if prayersReal(10, 1) - 1 > 5:
            graphics.setFont(getFont(108))
            graphics.drawString('"', round(this._GeneralINFO[6][0]
              - 132 + (63 - graphics.font.getTextWidth(this._dummytext)
              / Engine.SCALE / 2) - getScreenX()), round(this._GeneralINFO[6][1]
              - (66 + getScreenY())))
            graphics.drawString(
                "USING_"
                + round(prayersReal(10, 1))
                + "X", round(this._GeneralINFO[6][0]
                  - 107 + (63 - graphics.font.getTextWidth(this._dummytext)
                  / Engine.SCALE / 2) - getScreenX()), round(this._GeneralINFO[6][1]
                  - (60 + getScreenY()))
            )
    if this._GeneralINFO[8] == 2
        and (save.MenuType2 < 8 or save.MenuType2 > 13)
        and save.MenuType2 != 63
        and save.MenuType2 != 87:
        graphics.setFont(getFont(109))
        if save.CharacterClass < 0:
            r = "Beginners_get_free"
            this._dummytext = "Beginners_get_free"
            t = getSceneWidth() - 80
            temp = save.OtherPlayers
            i = round(
                max(80, min(t, temp[UserInfo_entry].getXCenter())) - 76 + 80
                - graphics.font.getTextWidth(this._dummytext) / Engine.SCALE / 2
                - getScreenX()
            )
            temp = save.OtherPlayers
            graphics.drawString(
                r, i,
                max(temp[UserInfo_entry].getY(), 55) - 81
                - getScreenY()
            )
            r = "Insta-Respawns!"
            this._dummytext = "Insta-Respawns!"
            t = getSceneWidth() - 80
            temp = save.OtherPlayers
            i = round(
                max(80, min(t, temp[UserInfo_entry].getXCenter())) - 76 + 80
                - graphics.font.getTextWidth(this._dummytext) / Engine.SCALE / 2
                - getScreenX()
            )
            temp = save.OtherPlayers
            graphics.drawString(
                r, i,
                max(temp[UserInfo_entry].getY(), 55) - 67
                - getScreenY()
            )
            graphics.setFont(getFont(80))
            r = getSceneWidth() - 80
            temp = save.OtherPlayers
            t = round(
                max(80, min(r, temp[UserInfo_entry].getXCenter())) - 76 + 154
                - getScreenX()
            )
            temp = save.OtherPlayers
            graphics.drawString(
                ">", t,
                max(temp[UserInfo_entry].getY(), 55) - 48
                - getScreenY()
            )
        else:
            RespawnTime_value = round(
                save.RespawnTime - 60
                * floor(save.RespawnTime / 60)
            )
            this._dummytext = "Auto-Respawn_in;"
            if RespawnTime_value > 9:
                this._dummytext += floor(save.RespawnTime / 60)
                  + (";" + RespawnTime_value)
            else:
                this._dummytext += floor(save.RespawnTime / 60)
                  + (";0" + RespawnTime_value)
            r = this._dummytext
            t = getSceneWidth() - 80
            temp = save.OtherPlayers
            i = round(
                max(80, min(t, temp[UserInfo_entry].getXCenter())) - 76 + 80
                - graphics.font.getTextWidth(this._dummytext) / Engine.SCALE / 2
                - getScreenX()
            )
            temp = save.OtherPlayers
            graphics.drawString(
                r, i,
                max(temp[UserInfo_entry].getY(), 55) - 67
                - getScreenY()
            )
            graphics.setFont(getFont(80))
            r = str(save.PersonalValuesMap.InstaRevives)
            this._dummytext = str(save.PersonalValuesMap.InstaRevives)
            t = getSceneWidth() - 80
            temp = save.OtherPlayers
            i = round(
                max(80, min(t, temp[UserInfo_entry].getXCenter())) - 76 + 161
                - graphics.font.getTextWidth(this._dummytext) / Engine.SCALE / 2
                - getScreenX()
            )
            temp = save.OtherPlayers
            graphics.drawString(
                r, i,
                max(temp[UserInfo_entry].getY(), 55) - 48
                - getScreenY()
            )
```

**Uses:** `AFKgainrates`, `ArbitraryCode`, `ArcaneType`, `CommaNotation`, `Divinity`, `ExpMulti`, `FishingToolkit`, `HourlyKillRate`, `IsXYmouseWithinBounds`, `LANGUAGEfont`, `Language`, `NotateNumber`, `PlayerAccTot`, `RunCodeOfTypeXforThingY`, `SkillStats`, `Spelunk`, `Summoning`, `TimerDisplay`, `Trigg`, `Windwalker`, `charAt`, `drawString`, `getTextWidth`, `getXCenter`, `getY`, `getbonus2`, `indexOf`, `linesofText`, `prayersReal`, `push`, `setFont`, `set_letterSpacing`, `substring`  
**Reads:** `AFKtarget`, `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `GetPlayersUsernames`, `MapBon`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PersonalValuesMap`, `PixelHelperActor`, `PlayerDATABASE`, `RespawnTime`, `TimeAway`, `UserInfo`  

### _event_MenuDrawing2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CoinStrings[*]`, `CoinStrings[0]`, `FishItemXYcoords[0][*]`, `RANDOlist[110]`, `RANDOlist[110][*]`, `RANDOlist[111]`, `RANDOlist[111][*]`

```python
MonsterDefinitionsGET_entry = save.MonsterDefinitionsGET[save.AFKtarget]
MonsterDrops_entry = CustomMaps.MonsterDrops[save.AFKtarget][0][2]
if this.wrapper.enabled:
    if save.MenuType == 5
        and save.MenuType2 == 13
        and this._UIinventoryOn2[293] == 1
        and "On" == str(eventStatus()):
        graphics.setFont(getFont(309))
        graphics.drawString(
            round(save.OptionsListAccount[29]) + "/50", 713, 413
        )
        graphics.setFont(getFont(109))
        graphics.drawString(
            str(RunCodeOfType("Event_EndedSentence2")),
            round(
                707
                - graphics.font.getTextWidth(str(RunCodeOfType("Event_EndedSentence2")))
                  / Engine.SCALE / 2
            ), 447
        )
    if save.MenuType == 5 and save.MenuType2 == 10 and this._UIinventoryOn2[143] == 1:
        if StringTools.replace(str(this._DummyList2[7]), "%", "") >= 100:
            s = save.MonsterDefinitionsGET
            temp = "FIGHTING" != s[save.AFKtarget].AFKtype
        else:
            temp = false
        if temp:
            if this._GeneralINFO[72] == 1:
                if this._UIinventoryOn2[146][1] == 1:
                    removeImage(this._UIinventory2[146][1])
                    this._UIinventory2[146][1] = addImgInst("afkbar2.png")
                    attachImageToActor(this._UIinventory2[146][1], this.actor, 416, 382, 1)
                this._GeneralINFO[72] = 0
            this._DummyList2[9] = RunCodeOfTypeXforThingY("RevProwCalc", str(this._DummyList2[5]))
            this._DummyList2[10] = RunCodeOfTypeXforThingY("RevProwCalc", str((this._DummyList2[5]
              + 1)))
        else:
            s = save.MonsterDefinitionsGET
            if "FIGHTING" == s[save.AFKtarget].AFKtype:
                s = save.MonsterDefinitionsGET
                if MonsterDamage(s[save.MapMonstersList[0].ActorEvents_1._MonsterType].Damages[0]) > 0.5:
                    graphics.setFont(getFont(95))
                    graphics.drawString('"', 573, 237)
                    graphics.setFont(getFont(33))
                    s = cache.DNSM
                    s.MonsterDmgRedux2 = max(TotalStats("Defence"), 1)
                    this._dummynumber2 = 1
                    while this._dummynumber2 > 0.5:
                        s = save.MonsterDefinitionsGET
                        temp = s[save.MapMonstersList[0].ActorEvents_1._MonsterType].Damages[0]
                          - 2.5
                            * pow(cache.DNSM.MonsterDmgRedux2, 0.8)
                        u = pow(cache.DNSM.MonsterDmgRedux2, 1.5) / 100
                        g = cache.DNSM.MonsterDmgRedux2
                        l = save.MonsterDefinitionsGET
                        this._dummynumber2 = temp
                          / max(1 + u * (g / max(l[save.MapMonstersList[0].ActorEvents_1._MonsterType].Damages[0], 1)), 1)
                        if this._dummynumber2 > 0.5:
                            b = cache.DNSM
                            b.MonsterDmgRedux2 = 1.05 * cache.DNSM.MonsterDmgRedux2
                    this._dummyText2 = "NO_DMG_REQ;"
                      + round(cache.DNSM.MonsterDmgRedux2)
                      + "@"
                    graphics.drawString(this._dummyText2, 587, 238)
                    graphics.setFont(getFont(484))
                    graphics.drawString(
                        "4", 587
                        + getFont(33).getTextWidth(this._dummyText2) / Engine.SCALE, 233
                    )
                if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1:
                    if this._GeneralINFO[72] == 1:
                        if this._UIinventoryOn2[146][0] == 1:
                            removeImage(this._UIinventory2[146][0])
                            this._UIinventory2[146][0] = addImgInst("Afkz9.png")
                            attachImageToActor(this._UIinventory2[146][0], this.actor, 351, 346, 1)
                        if this._UIinventoryOn2[146][1] == 1:
                            removeImage(this._UIinventory2[146][1])
                            this._UIinventory2[146][1] = addImgInst("afkbar3.png")
                            attachImageToActor(this._UIinventory2[146][1], this.actor, 416, 382, 1)
                        this._GeneralINFO[72] = 0
                    this._DummyList2[9] = this._GeneralINFO[93]
                    this._DummyList2[10] = this._GeneralINFO[94]
                    this._DummyList2[11] = DamageDealed("Max")
        if StringTools.replace(str(this._DummyList2[7]), "%", "") < 5:
            this._dummynumber = round(max(this._DummyList2[11]
              / (this._DummyList2[9] + 0.05)
              * 27, 0))
        else:
            if StringTools.replace(str(this._DummyList2[7]), "%", "") < 100:
                temp = true
            else:
                s = save.MonsterDefinitionsGET
                temp = "FIGHTING" == s[save.AFKtarget].AFKtype
                    and RunCodeOfTypeXforThingY("OverkillStuffs", "3") != 1
            this._dummynumber = if temp then round(max(27
              + (StringTools.replace(str(this._DummyList2[7]), "%", "") - 5)
              / 95 * 97, 0)) else round(max(27
              + (this._DummyList2[11] - this._DummyList2[9])
              / (this._DummyList2[10] - this._DummyList2[9])
              * 97, 0))
        this._dummynumber2 = max(min(this._dummynumber2, 124), 0)
        this._dummynumber = max(min(this._dummynumber, 124), 0)
        AdjustImgInst("width", this._UIinventory2[146][1], 100
          * min(this._dummynumber, 124))
        setXForImage(this._UIinventory2[146][2], 410 + this._dummynumber)
        graphics.setFont(getFont(109))
        s = save.MonsterDefinitionsGET
        if "FIGHTING" == s[save.AFKtarget].AFKtype
            and this._DummyList2[9] >= 1000000000000000000:
            graphics.setFont(getFont(475))
            this._dummyText2 = "官" + NotateNumber(this._DummyList2[9]
              / 1000000000000000000, "Big")
        else:
            this._dummyText2 = "(" + NotateNumber(this._DummyList2[9], "Big") + ")"
        graphics.drawString(
            this._dummyText2,
            round(443 - graphics.font.getTextWidth(this._dummyText2)
              / Engine.SCALE / 2), 412
        )
        graphics.setFont(getFont(109))
        s = save.MonsterDefinitionsGET
        if "FIGHTING" == s[save.AFKtarget].AFKtype
            and this._DummyList2[10] >= 1000000000000000000:
            graphics.setFont(getFont(475))
            this._dummyText2 = "官" + NotateNumber(this._DummyList2[10]
              / 1000000000000000000, "Big")
        else:
            this._dummyText2 = "(" + NotateNumber(this._DummyList2[10], "Big") + ")"
        graphics.drawString(
            this._dummyText2,
            round(541 - graphics.font.getTextWidth(this._dummyText2)
              / Engine.SCALE / 2), 412
        )
        graphics.setFont(getFont(109))
        s = save.MonsterDefinitionsGET
        if "FISHING" == s[save.AFKtarget].AFKtype
            and floor(100 * RunCodeOfTypeXforThingY("ChanceToHarvest", "Fishing")) < 100:
            this._dummyText2 = "(" + NotateNumber(this._DummyList2[12], "Big") + ")"
            graphics.drawString(
                this._dummyText2,
                round(492 - graphics.font.getTextWidth(this._dummyText2)
                  / Engine.SCALE / 2), 412
            )
        else:
            if "100%" == this._DummyList2[7]:
                s = save.MonsterDefinitionsGET
                temp = "FIGHTING" == s[save.AFKtarget].AFKtype
            else:
                temp = true
            if temp:
                if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1:
                    s = save.MonsterDefinitionsGET
                    temp = "FIGHTING" == s[save.AFKtarget].AFKtype
                else:
                    temp = false
                if temp:
                    graphics.setFont(getFont(244))
                    graphics.drawString(round(this._GeneralINFO[92]) + "[", 434, 396)
                    graphics.drawString(round(this._GeneralINFO[92] + 1)
                      + "[", 524, 396)
                else:
                    if "100%" != this._DummyList2[7]:
                        graphics.setFont(getFont(151))
                    else:
                        graphics.setFont(getFont(33))
                    graphics.drawString("5%", 434, 396)
                    graphics.drawString("100%", 524, 396)
            else:
                graphics.setFont(getFont(107))
                graphics.drawString(this._DummyList2[5]
                  + "[", round(443 - graphics.font.getTextWidth(this._DummyList2[5]
                  + "[") / Engine.SCALE / 2), 396)
                graphics.drawString(this._DummyList2[5]
                  + 1 + "[", round(541 - graphics.font.getTextWidth(this._DummyList2[5]
                  + "[") / Engine.SCALE / 2), 396)
        graphics.setFont(getFont(109))
        s = save.MonsterDefinitionsGET
        if "FIGHTING" == s[save.AFKtarget].AFKtype
            and this._DummyList2[11] >= 1000000000000000000:
            graphics.setFont(getFont(475))
            this._dummyText2 = "官" + NotateNumber(this._DummyList2[11]
              / 1000000000000000000, "Big")
        else:
            this._dummyText2 = str(NotateNumber(this._DummyList2[11], "Big"))
        graphics.drawString(
            this._dummyText2,
            round(416 + this._dummynumber
              - graphics.font.getTextWidth(this._dummyText2)
              / Engine.SCALE / 2), 357
        )
        graphics.setFont(getFont(33))
        for R in range(9):
            AFKdescriptions_entry = str(CustomMaps.AFKdescriptions[str(MonsterDefinitionsGET_entry.AFKtype)][R])
            if (Summoning("GrimoireWraith", 0, 0) == 1 or Windwalker("CompassTempest", 0, 0) == 1 or ArcaneType("TesseractArcanist", 0, 0) == 1)
                and R < 5:
                s = save.MonsterDefinitionsGET
                u = "FIGHTING" == s[save.AFKtarget].AFKtype
            else:
                u = false
            if u:
                temp = true
            else:
                l = CustomMaps.AFKdescriptions
                b = save.MonsterDefinitionsGET
                temp = "temp" == l[str(b[save.AFKtarget].AFKtype)][R]
            if temp:
                if Summoning("GrimoireWraith", 0, 0) == 1 and R == 0:
                    graphics.setFont(getFont(95))
                    graphics.drawString('"', 379, 180)
                    graphics.drawString("BONES_PER_DROP;", 394, 180)
                    graphics.drawString(
                        str(CommaNotation(Summoning("GrimoireBoneQTYbase", MonsterDrops_entry, 0))), 530, 180
                    )
                    graphics.setFont(getFont(650))
                    graphics.drawString(
                        str(["船", "般", "航", "舞"][floor(Summoning("GrimoireBoneType", I[F][0][2], 0))]),
                        round(
                            533
                            + getFont(650).getTextWidth(str(CommaNotation(Summoning("GrimoireBoneQTYbase", MonsterDrops_entry, 0))))
                              / Engine.SCALE
                        ), 178
                    )
                    graphics.setFont(getFont(95))
                    graphics.drawString('"', 379, 208)
                    graphics.drawString("ESTIMATED_BONES_PER_HOUR;", 394, 208)
                    this._dummynumber = (save.OptionsListAccount[329]
                      - this._GeneralINFO[98])
                      / max(this._GeneralINFO[99]
                      - 2, 1) * 3600
                    this._dummyText2 = if this._dummynumber < 1000000000
                        then str(CommaNotation(floor(this._dummynumber)))
                        else str(NotateNumber(this._dummynumber, "Big"))
                    graphics.drawString(this._dummyText2, 617, 208)
                    graphics.setFont(getFont(650))
                    graphics.drawString(
                        str(["船", "般", "航", "舞"][floor(Summoning("GrimoireBoneType", MonsterDrops_entry, 0))]),
                        round(
                            620
                            + getFont(95).getTextWidth(this._dummyText2) / Engine.SCALE
                        ), 206
                    )
                elif ArcaneType("TesseractArcanist", 0, 0) == 1 and R == 0:
                    graphics.setFont(getFont(95))
                    graphics.drawString('"', 379, 180)
                    graphics.drawString("TACHYONS_PER_DROP;", 394, 180)
                    graphics.drawString(
                        str(CommaNotation(ArcaneType("ArcaneTachyonQTYbase", MonsterDrops_entry, 0))), 554, 180
                    )
                    graphics.setFont(getFont(650))
                    graphics.drawString(
                        str("募勝務攻棄敗".split("")[floor(ArcaneType("ArcaneTachyonType", MonsterDrops_entry, 0))]),
                        round(
                            555
                            + getFont(650).getTextWidth(str(CommaNotation(ArcaneType("ArcaneTachyonQTYbase", MonsterDrops_entry, 0))))
                              / Engine.SCALE
                        ), 174
                    )
                    graphics.setFont(getFont(95))
                    graphics.drawString('"', 379, 208)
                    graphics.drawString("ESTIMATED_TACHYONS_PER_HOUR;", 394, 208)
                    this._dummynumber = (save.OptionsListAccount[394]
                      - this._GeneralINFO[107])
                      / max(this._GeneralINFO[99]
                      - 2, 1) * 3600
                    this._dummyText2 = if this._dummynumber < 1000000000
                        then str(CommaNotation(floor(this._dummynumber)))
                        else str(NotateNumber(this._dummynumber, "Big"))
                    graphics.drawString(this._dummyText2, 641, 208)
                    graphics.setFont(getFont(650))
                    graphics.drawString(
                        str("募勝務攻棄敗".split("")[floor(ArcaneType("ArcaneTachyonType", MonsterDrops_entry, 0))]),
                        round(
                            642
                            + getFont(95).getTextWidth(this._dummyText2) / Engine.SCALE
                        ), 202
                    )
                elif Windwalker("CompassTempest", 0, 0) == 1 and R == 0:
                    graphics.setFont(getFont(95))
                    graphics.drawString('"', 379, 180)
                    graphics.drawString("DUST_PER_DROP;", 394, 180)
                    if Windwalker("CompassDustQTYbase", MonsterDrops_entry, 0) < 1000000000:
                        this._dummyText2 = str(CommaNotation(ceil(Windwalker("CompassDustQTYbase", MonsterDrops_entry, 0))))
                    else:
                        this._dummyText2 = str(NotateNumber(Windwalker("CompassDustQTYbase", MonsterDrops_entry, 0), "Big"))
                    graphics.drawString(this._dummyText2, 530, 180)
                    graphics.setFont(getFont(555))
                    graphics.drawString(
                        str(["`", "/", "|", "{", "}"][floor(Windwalker("CompassDustType", MonsterDrops_entry, 0))]),
                        round(
                            530
                            + getFont(650).getTextWidth(this._dummyText2) / Engine.SCALE
                        ), 172
                    )
                    graphics.setFont(getFont(95))
                    graphics.drawString('"', 379, 208)
                    graphics.drawString("ESTIMATED_DUST_PER_HOUR;", 394, 208)
                    this._dummynumber = (save.OptionsListAccount[362]
                      - this._GeneralINFO[105])
                      / max(this._GeneralINFO[99]
                      - 2, 1) * 3600
                    this._dummyText2 = if this._dummynumber < 1000000000
                        then str(CommaNotation(this._dummynumber))
                        else str(NotateNumber(this._dummynumber, "Big"))
                    graphics.drawString(this._dummyText2, 617, 208)
                    graphics.setFont(getFont(555))
                    graphics.drawString(
                        str(["`", "/", "|", "{", "}"][floor(Windwalker("CompassDustType", MonsterDrops_entry, 0))]),
                        round(
                            615
                            + getFont(95).getTextWidth(this._dummyText2) / Engine.SCALE
                        ), 200
                    )
                    graphics.setFont(getFont(555))
                    this._dummyText2 = ""
                    if Windwalker("TempestWepDrop", MonsterDrops_entry, 0) >= 0:
                        this._dummyText2 = str(this._dummyText2)
                          + CustomLists.RANDOlist[110][floor(Windwalker("TempestWepDrop", MonsterDrops_entry, 0))]
                    if Windwalker("TempestRingDrop", MonsterDrops_entry, 0) >= 0:
                        this._dummyText2 = str(this._dummyText2)
                          + CustomLists.RANDOlist[111][floor(Windwalker("TempestRingDrop", MonsterDrops_entry, 0))]
                    graphics.drawString(this._dummyText2, 525, 230)
                    graphics.setFont(getFont(95))
                    if Windwalker("CompassBonus", 3, 0) > 0:
                        graphics.drawString('"', 379, 236)
                        if "" == this._dummyText2:
                            graphics.drawString("NO_DROPS", 394, 236)
                        else:
                            graphics.drawString("POSSIBLE_DROPS;", 394, 236)
                    graphics.setFont(getFont(95))
                    if Windwalker("MobWeakness", MonsterDrops_entry, 0) == 0:
                        this._dummyText2 = "WEAK_TO_FIRE膨"
                    elif Windwalker("MobWeakness", MonsterDrops_entry, 0) == 1:
                        this._dummyText2 = "WEAK_TO_WIND膛"
                    elif Windwalker("MobWeakness", MonsterDrops_entry, 0) == 2:
                        this._dummyText2 = "WEAK_TO_GRASS膊"
                    else:
                        this._dummyText2 = "WEAK_TO_ICE膝"
                    if Windwalker("CompassBonus", 2, 0) > 0:
                        graphics.drawString(
                            this._dummyText2,
                            round(754 - graphics.font.getTextWidth(this._dummyText2)
                              / Engine.SCALE), 180
                        )
            else:
                this._Xdraw = round(394 + 193
                  * (R + floor(R / 5) - 2 * floor((R + floor(R / 5)) / 2)))
                this._Ydraw = round(28 * floor((R + floor(R / 5)) / 2)
                  + 32 * floor((R + floor(R / 5)) / 6)
                  + 182)
                graphics.setFont(getFont(95))
                graphics.drawString('"', this._Xdraw - 15, this._Ydraw - 2)
                if StringTools.replace(str(this._DummyList2[7]), "%", "") != 100
                    and R == 7:
                    if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1:
                        Ge = "FIGHTING" == MonsterDefinitionsGET_entry.AFKtype
                    else:
                        Ge = false
                    if Ge:
                        graphics.setFont(getFont(244))
                    else:
                        graphics.setFont(getFont(151))
                else:
                    if StringTools.replace(str(this._DummyList2[7]), "%", "") == 100:
                        fe = "FIGHTING" != MonsterDefinitionsGET_entry.AFKtype and R == 5
                    else:
                        fe = false
                    if fe:
                        graphics.setFont(getFont(107))
                    elif R == 5 and "염" in str(this._DummyList2[5]):
                        graphics.setFont(getFont(108))
                    elif RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1 and R == 7:
                        graphics.setFont(getFont(244))
                    else:
                        graphics.setFont(getFont(33))
                if "," not in str(this._DummyList2[R]):
                    if R == 2:
                        graphics.drawString(AFKdescriptions_entry
                          + StringTools.replace(str(this._DummyList2[R]), "!", ","), this._Xdraw, this._Ydraw)
                    else:
                        if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1:
                            Le = "FIGHTING" == MonsterDefinitionsGET_entry.AFKtype
                        else:
                            Le = false
                        if Le and R == 7:
                            graphics.drawString("MULTIKILL;temp"
                              + floor(this._GeneralINFO[91])
                              + "%", this._Xdraw, this._Ydraw)
                        else:
                            if "MINING" != MonsterDefinitionsGET_entry.AFKtype:
                                Be = "CHOPPIN" == MonsterDefinitionsGET_entry.AFKtype
                            else:
                                Be = true
                            if Be and R == 5:
                                if this._DummyList2[R] > 999999:
                                    graphics.drawString(
                                        AFKdescriptions_entry
                                        + StringTools.replace(str(NotateNumber(this._DummyList2[R], "Big")), "!", ","), this._Xdraw, this._Ydraw
                                    )
                                else:
                                    graphics.drawString(AFKdescriptions_entry
                                      + StringTools.replace(str(floor(100 * this._DummyList2[R])
                                      / 100), "!", ","), this._Xdraw, this._Ydraw)
                            else:
                                graphics.drawString(AFKdescriptions_entry
                                  + StringTools.replace(str(this._DummyList2[R]), "!", ","), this._Xdraw, this._Ydraw)
                elif "money" != str(this._DummyList2[R]).split(",")[1]:
                    if R == 2:
                        this._dummyText3 = AFKdescriptions_entry
                          + StringTools.replace(str(str(this._DummyList2[R]).split(",")[0]), "!", ",")
                    else:
                        this._dummyText3 = AFKdescriptions_entry
                          + StringTools.replace(str(str(this._DummyList2[R]).split(",")[0]), "!", ",")
                    if "염" in str(str(this._DummyList2[R]).split(",")[1]):
                        this._dummyText3 = "MOB_HP;@"
                          + StringTools.replace(str(str(this._DummyList2[R]).split(",")[0]), "!", ",")
                    graphics.drawString(this._dummyText3, this._Xdraw, this._Ydraw)
                    graphics.setFont(getFont(95))
                    if "염" in str(str(this._DummyList2[R]).split(",")[1]):
                        graphics.setFont(getFont(108))
                    graphics.drawString(
                        str(str(this._DummyList2[R]).split(",")[1]),
                        round(
                            this._Xdraw + 3
                            + getFont(33).getTextWidth(this._dummyText3) / Engine.SCALE
                        ), this._Ydraw - 2
                    )
                    graphics.setFont(getFont(33))
                elif "money" == str(this._DummyList2[R]).split(",")[1]:
                    graphics.drawString(
                        CustomMaps.AFKdescriptions[str(MonsterDefinitionsGET_entry.AFKtype)][R]
                          + "temp", this._Xdraw, this._Ydraw
                    )
                    save.DummyNumber = str(this._DummyList2[R]).split(",")[0]
                    if save.DummyNumber > 2000000000:
                        graphics.setFont(getFont(33))
                        this._DummyList = organizeCoinTXT(save.DummyNumber)
                        for index in range(5):
                            if index != 0:
                                graphics.drawString(str(this._DummyList[0][index]), 801
                                  + 16 * floor(len(this._DummyList[0]) / 5)
                                  - 30 * len(this._DummyList[0])
                                  + (30 - 4 * floor(len(this._DummyList[0]) / 5))
                                  * (len(this._DummyList[0]) - (index + 1)), 167)
                                graphics.drawString(str(this._DummyList[1][index]), 801
                                  + 16 * floor(len(this._DummyList[0]) / 5)
                                  - 30 * len(this._DummyList[0])
                                  + 10 + (30 - 4 * floor(len(this._DummyList[0]) / 5))
                                  * (len(this._DummyList[0]) - (index + 1)), 189)
                    else:
                        save.DummyNumber2 = 0
                        for index2 in range(5):
                            if not (save.DummyNumber >= pow(100, index2)):
                                if index2 == 0:
                                    graphics.drawString(
                                        str(CustomLists.CoinStrings[0]), 672, 175
                                    )
                                    graphics.drawString("0", 687, 192)
                                break
                            save.DummyNumber2 += 1
                        for index3 in range(floor(save.DummyNumber2)):
                            graphics.drawString(
                                str(CustomLists.CoinStrings[index3]), 672
                                + (30 - 8 * floor(save.DummyNumber2 / 5))
                                * (save.DummyNumber2 - (index3 + 1)), 180
                            )
                            if len(str(save.DummyNumber)) - (2 + 2 * index3) >= 0:
                                if "0" != str(save.DummyNumber).charAt(len(str(save.DummyNumber)) - (2 + 2 * index3)):
                                    save.DummyText = str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                                      - (2 + 2 * index3))
                                      + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                                      - (1 + 2 * index3))
                                else:
                                    save.DummyText = "@@"
                                      + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                                      - (1 + 2 * index3))
                            else:
                                save.DummyText = "@@"
                                  + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                                  - (1 + 2 * index3))
                            graphics.drawString(
                                save.DummyText, 679
                                + (30 - 8 * floor(save.DummyNumber2 / 5))
                                * (save.DummyNumber2 - (index3 + 1)), 187
                            )
        graphics.setFont(getFont(109))
        s = CustomMaps.AFKdescriptions
        l = save.MonsterDefinitionsGET
        save.DummyList2 = str(s[str(l[save.AFKtarget].AFKtype)][9]).split("temp")
        for R in range(2):
            if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1:
                s = save.MonsterDefinitionsGET
                temp = "FIGHTING" == s[save.AFKtarget].AFKtype
            else:
                temp = false
            if temp:
                graphics.drawString(
                    "Max_Dmg",
                    round(
                        375
                        - graphics.font.getTextWidth(str(save.DummyList2[0]))
                          / Engine.SCALE / 2
                    ), 402
                )
            else:
                graphics.drawString(
                    str(save.DummyList2[0]),
                    round(
                        375
                        - graphics.font.getTextWidth(str(save.DummyList2[0]))
                          / Engine.SCALE / 2
                    ), 402
                )
            graphics.drawString(
                str(save.DummyList2[1]),
                round(
                    375
                    - graphics.font.getTextWidth(str(save.DummyList2[1]))
                      / Engine.SCALE / 2
                ), 413
            )
        s = save.MonsterDefinitionsGET
        if "FISHING" == s[save.AFKtarget].AFKtype:
            for index4 in range(2):
                this._dummynumber2 = index4
                for index5 in range(4):
                    if this._dummynumber2 == 0:
                        this._dummyText3 = str(CustomLists.FishItemXYcoords[0][index5])
                        this._dummynumber = 401
                        graphics.setFont(getFont(106))
                    else:
                        save.DummyNumber4 = FishingToolkit("Pct" + round(index5 + 1))
                        if save.DummyNumber4 > 10:
                            this._dummyText3 = str(round(save.DummyNumber4))
                        else:
                            this._dummyText3 = str(ceil(10 * save.DummyNumber4) / 10)
                        this._dummynumber = 415
                        if save.DummyNumber4 == 0:
                            graphics.setFont(getFont(74))
                        else:
                            graphics.setFont(getFont(33))
                        this._dummyText3 += "%"
                    graphics.drawString(this._dummyText3, round(this._dummynumber
                      + 68 * (index5 - 2 * floor(index5 / 2))), 320
                      - this._dummynumber2 + 14
                      * floor(index5 / 2))
```

**Uses:** `AdjustImgInst`, `ArcaneType`, `CommaNotation`, `DamageDealed`, `FishingToolkit`, `MonsterDamage`, `NotateNumber`, `RunCodeOfType`, `RunCodeOfTypeXforThingY`, `Summoning`, `TotalStats`, `Windwalker`, `addImgInst`, `charAt`, `drawString`, `eventStatus`, `getTextWidth`, `organizeCoinTXT`, `setFont`, `split`  
**Reads:** `AFKtarget`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyList2`, `DummyNumber`, `DummyNumber2`, `DummyNumber4`, `DummyText`, `MapMonstersList`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`  

### _event_Menutype

**Tables:** `MapName`

```python
if this.wrapper.enabled:
    if save.MenuType == 5 and save.MenuType2 == 13 and this._UIinventoryOn2[293] == 1:
        this._GeneralINFO[114] = 0
        if IsXYmouseWithinBounds(120, 240, 0, 120) == 1:
            openURLInBrowser("https://discord.com/invite/idleon")
        if "On" == str(eventStatus()):
            if IsXYmouseWithinBounds(701, 806, 267, 328) == 1:
                GemShop(1, 5, 3)
            elif IsXYmouseWithinBounds(657, 753, 430, 463) == 1:
                t = save.NONdummies[10] < 1639641600000
    if save.MenuType == 5 and this._UIinventoryOn2[132] == 1:
        if getMouseX() > 815 and getMouseY() > 274 and getMouseY() < 471:
            save.NONdummies[31] = save.TimeAway.GlobalTime - 200
            this._AFKnumberCalcs[0] = 1
            this._dummynumber2 = max(floor((getMouseY() - 279) / 32), 0)
            if save.MenuType2 == this._dummynumber2 + 8:
                save.MenuType2 = 0
                if this._UIinventoryOn2[121] == 1:
                    clearFiltersForImage(this._UIinventory2[121])
                if this._UIinventoryOn2[122] == 1:
                    clearFiltersForImage(this._UIinventory2[122])
                if this._UIinventoryOn2[123] == 1:
                    clearFiltersForImage(this._UIinventory2[123])
                if this._UIinventoryOn2[124] == 1:
                    clearFiltersForImage(this._UIinventory2[124])
                if this._UIinventoryOn2[125] == 1:
                    clearFiltersForImage(this._UIinventory2[125])
                if this._UIinventoryOn2[126] == 1:
                    clearFiltersForImage(this._UIinventory2[126])
            else:
                t = CustomMaps.NonAFKscreens
                i = str(save.CurrentMap)
                if i not in CustomMaps.NonAFKscreens or this._dummynumber2 != 2:
                    save.MenuType2 = round(this._dummynumber2 + 8)
                    for index in range(6):
                        if this._UIinventoryOn2[121 + index] == 1:
                            if this._dummynumber2 == 5:
                                this._GeneralINFO[97] = 0
                                save.OptionsListAccount[78] = FirebaseStorage.getServerVarLoad("NewStuffButton")
                                removeImage(this._UIinventory2[126])
                                if "On" == str(eventStatus()):
                                    this._UIinventory2[126] = addImgInst("menubutE.png")
                                elif Language() >= 0:
                                    this._UIinventory2[126] = addImgInst("menubut"
                                      + save.Number2Letter[floor(Language())]
                                      + "6.png")
                                else:
                                    this._UIinventory2[126] = addImgInst("menubut6.png")
                                attachImageToActor(this._UIinventory2[126], this.actor, 823, 441, 1)
                            if index == this._dummynumber2:
                                setFilterForImage(
                                    this._UIinventory2[121 + index],
                                    createBrightnessFilter(20)
                                )
                            else:
                                clearFiltersForImage(this._UIinventory2[121 + index])
                    if this._dummynumber2 == 2:
                        this._GeneralINFO[72] = 1
                    if this._dummynumber2 == 3 and Dungon() < 1:
                        SaveGamee()
                        t = GameModel.get().scenes[46].getID()
                        s = 41
                        r = 86
                        if null == r:
                            r = 0
                        if null == s:
                            s = 0
                        temp = createFadeOut(0.35, 24 << 16 | s << 8 | r)
                        r = 79
                        s = 36
                        switchScene(
                            t, temp,
                            createFadeIn(0.22, 28 << 16 | s << 8 | r)
                        )
        runLater(60, this.actor):
            this._GeneralINFO[83] = -1
    if save.MenuType == 5
        and save.MenuType2 == 8
        and this._UIinventoryOn2[133] == 1
        and getMouseY() > 49:
        if getMouseY() < 92:
            if getMouseX() > 220 and getMouseX() < 789:
                if getMouseX() > 266 and getMouseX() < 740:
                    this._GeneralINFO[18] = floor((getMouseX() - 266) / 60)
                      + 8 * this._GeneralINFO[17]
                    for index2 in range(8):
                        if this._UIinventoryOn2[129][index2] == 1:
                            if this._GeneralINFO[18] == index2 + 8 * this._GeneralINFO[17]:
                                clearFiltersForImage(this._UIinventory2[129][index2])
                            else:
                                setFilterForImage(
                                    this._UIinventory2[129][index2],
                                    createBrightnessFilter(-30)
                                )
                else:
                    if getMouseX() < 266:
                        this._GeneralINFO[17] -= 1
                    else:
                        this._GeneralINFO[17] += 1
                    if this._GeneralINFO[17] < 0:
                        this._GeneralINFO[17] = 0
                    elif this._GeneralINFO[17] > this._GeneralINFO[19]:
                        this._GeneralINFO[17] = this._GeneralINFO[19]
                    for index3 in range(8):
                        if this._UIinventoryOn2[129][index3] == 1:
                            removeImage(this._UIinventory2[129][index3])
                            this._UIinventory2[129][index3] = addImgInst("menuservertab"
                              + round(index3 + 1 + 8 * this._GeneralINFO[17])
                              + ".png")
                            attachImageToActor(this._UIinventory2[129][index3], this.actor, floor(266
                              + this._Xdraw + 60 * index3), floor(50
                              + this._Ydraw), 1)
                            if this._GeneralINFO[18] != index3 + 8 * this._GeneralINFO[17]:
                                setFilterForImage(
                                    this._UIinventory2[129][index3],
                                    createBrightnessFilter(-30)
                                )
        elif getMouseX() > 227
            and getMouseX() < 776
            and getMouseY() > 145
            and getMouseY() < 410:
            if this._GeneralINFO[21] == 0:
                this._dummynumber = floor((getMouseX() - 227) / 113)
                  + (5 * floor((getMouseY() - 145) / 68) + 20 * this._GeneralINFO[18])
                if this._dummynumber != this._GeneralINFO[22]:
                    save.NONdummies[28] = new StringMap()
                    this._GeneralINFO[21] = 1
                    save.FamilyValuesMap.WorldSelected = this._dummynumber
                    setFilterForImage(
                        this._UIinventory2[131][floor(this._dummynumber
                          - 20 * this._GeneralINFO[18])],
                        createBrightnessFilter(20)
                    )
                    if not isTransitioning():
                        t = CustomMaps.NonAFKscreens
                        i = str(save.CurrentMap)
                        if i in CustomMaps.NonAFKscreens:
                            t = GameModel.get().scenes
                            i = CustomLists.MapName
                            s = CustomMaps.NonAFKscreens
                            i = getIDForScene(str(i[round(s[str(save.CurrentMap)])]))
                            t = t[i].getID()
                            r = 0
                            s = 0
                            i = 0
                            if null == s:
                                s = 0
                            if null == i:
                                i = 0
                            temp = createFadeOut(0.3, i << 16 | s << 8 | r)
                            r = 0
                            s = 0
                            i = 0
                            if null == s:
                                s = 0
                            if null == i:
                                i = 0
                            switchScene(
                                t, temp,
                                createFadeIn(0.3, i << 16 | s << 8 | r)
                            )
                        else:
                            r = 0
                            s = 0
                            i = 0
                            if null == s:
                                s = 0
                            if null == i:
                                i = 0
                            t = createFadeOut(0.3, i << 16 | s << 8 | r)
                            r = 0
                            s = 0
                            i = 0
                            if null == s:
                                s = 0
                            if null == i:
                                i = 0
                            reloadCurrentScene(
                                t,
                                createFadeIn(0.2, i << 16 | s << 8 | r)
                            )
        elif IsXYmouseWithinBounds(700, 789, 409, 453) == 1:
            t = save.PlayerDATABASE
            if t[str(save.GetPlayersUsernames[0])].Lv0[0] > 12:
                if save.OptionsListAccount[61] == save.FamilyValuesMap.WorldSelected + 1:
                    save.OptionsListAccount[61] = 0
                else:
                    save.OptionsListAccount[61] = save.FamilyValuesMap.WorldSelected + 1
    if getMouseY() > 431 and getMouseY() < 466:
        if this._UIinventoryOn2[232] == 1
            and save.MenuType2 == 6
            and this._GeneralINFO[28] == 0
            and getMouseX() > 762
            and getMouseX() < 957:
            this._GeneralINFO[28] = 1
        if this._UIinventoryOn2[233] == 1
            and save.MenuType2 == 6
            and this._GeneralINFO[28] == 0
            and getMouseX() > 480
            and getMouseX() < 619:
            this._GeneralINFO[28] = 2
    if getMouseY() > 193
        and getMouseY() < 239
        and save.MenuType2 == 6
        and this._UIinventoryOn2[232] == 1:
        if getMouseX() > 508 and getMouseX() < 590:
            if this._GeneralINFO[28] == 1:
                save.Money -= this._GeneralINFO[23]
                save.MoneyBANK += this._GeneralINFO[23]
                this._GeneralINFO[28] = 0
                this._GeneralINFO[23] = 0
            elif save.MenuType2 == 6 and this._GeneralINFO[28] == 2:
                save.MoneyBANK -= this._GeneralINFO[23]
                save.Money += this._GeneralINFO[23]
                this._GeneralINFO[28] = 0
                this._GeneralINFO[23] = 0
            elif save.MenuType2 == 6 and this._GeneralINFO[28] == 3:
                runLater(20, this.actor):
                    this._GeneralINFO[28] = 0
                    this._GeneralINFO[23] = 0
        elif getMouseX() > 375 and getMouseX() < 450:
            this._GeneralINFO[28] = 0
            this._GeneralINFO[23] = 0
        elif getMouseX() > 451 and getMouseX() < 508:
            if this._GeneralINFO[28] == 1:
                this._GeneralINFO[23] = save.Money
                save.Money -= this._GeneralINFO[23]
                save.MoneyBANK += this._GeneralINFO[23]
                this._GeneralINFO[28] = 0
                this._GeneralINFO[23] = 0
            elif save.MenuType2 == 6 and this._GeneralINFO[28] == 2:
                this._GeneralINFO[23] = save.MoneyBANK
                save.MoneyBANK -= this._GeneralINFO[23]
                save.Money += this._GeneralINFO[23]
                this._GeneralINFO[28] = 0
                this._GeneralINFO[23] = 0
    if save.MenuType == 5 and save.MenuType2 == 9 and this._UIinventoryOn2[134] == 1:
        if getMouseX() > 440
            and getMouseX() < 565
            and getMouseY() > 377
            and getMouseY() < 422:
            if this._GeneralINFO[33] != -1
                and len(save.GetPlayersUsernames) > this._GeneralINFO[33]
                and save.UserInfo[0] != save.GetPlayersUsernames[floor(this._GeneralINFO[33])]
                and this._GeneralINFO[35] == 0
                and not isTransitioning():
                save.CloudsaveTimer += 2
                save.DummyText = str(add_new_player_to_database(str(save.UserInfo[0])))
                CloudSAVE()
                save.CloudsaveTimer += 2
                SaveGamee()
                this._GeneralINFO[35] = 1
                save.OptionsList[15] = this._GeneralINFO[33]
                FirebaseStorage.playButton(str(save.GetPlayersUsernames[floor(save.OptionsList[15])]))
                save.FamilyValuesMap.SwapPlayerStatus = "Swap"
                t = GameModel.get().scenes[19].getID()
                r = 0
                s = 0
                i = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                temp = createFadeOut(0.3, i << 16 | s << 8 | r)
                r = 0
                s = 0
                i = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                switchScene(
                    t, temp,
                    createFadeIn(0.3, i << 16 | s << 8 | r)
                )
        elif IsXYmouseWithinBounds(227, 375, 53, 97) == 1:
            if not isTransitioning():
                save.DummyText = str(add_new_player_to_database(str(save.UserInfo[0])))
                CloudSAVE()
                save.CloudsaveTimer += 2
                SaveGamee()
                t = GameModel.get().scenes[19].getID()
                r = 0
                s = 0
                i = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                temp = createFadeOut(0.5, i << 16 | s << 8 | r)
                r = 0
                s = 0
                i = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                switchScene(
                    t, temp,
                    createFadeIn(0.2, i << 16 | s << 8 | r)
                )
        elif IsXYmouseWithinBounds(747, 790, 56, 96) == 1:
            if save.OptionsListAccount[17] == 0:
                save.OptionsListAccount[17] = 1
            else:
                save.OptionsListAccount[17] = 0
        elif getMouseX() > 232
            and getMouseX() < 773
            and getMouseY() > 103
            and getMouseY() < 361:
            this._dummynumber2 = round(
                floor((getMouseX() - 232) / 187)
                + 3 * floor((getMouseY() - 103) / 140)
                + 6 * save.OptionsList[14]
            )
            if this._GeneralINFO[35] == 0
                and len(save.GetPlayersUsernames) > this._dummynumber2
                and this._dummynumber2 != this._GeneralINFO[33]:
                this._GeneralINFO[33] = this._dummynumber2
                if not (this._GeneralINFO[35] != 0 or isTransitioning()):
                    save.CloudsaveTimer += 2
                    save.DummyText = str(add_new_player_to_database(str(save.UserInfo[0])))
                    CloudSAVE()
                    save.CloudsaveTimer += 2
                    SaveGamee()
                    this._GeneralINFO[35] = 1
                    save.OptionsList[15] = this._GeneralINFO[33]
                    FirebaseStorage.playButton(str(save.GetPlayersUsernames[floor(save.OptionsList[15])]))
                    save.FamilyValuesMap.SwapPlayerStatus = "Swap"
                    t = GameModel.get().scenes[19].getID()
                    r = 0
                    s = 0
                    i = 0
                    if null == s:
                        s = 0
                    if null == i:
                        i = 0
                    temp = createFadeOut(0.2, i << 16 | s << 8 | r)
                    r = 0
                    s = 0
                    i = 0
                    if null == s:
                        s = 0
                    if null == i:
                        i = 0
                    switchScene(
                        t, temp,
                        createFadeIn(0.2, i << 16 | s << 8 | r)
                    )
        elif getMouseY() > 370 and getMouseY() < 440:
            if getMouseX() > 237 and getMouseX() < 327:
                if save.OptionsList[14] > 0:
                    this._GeneralINFO[34] = -1
                    save.OptionsList[14] -= 1
                    t = save.PlayerDATABASE
                    t = keys(t)
                    i = len(t)
                    s = 0
                    while s < i:
                        r = t[s++]
                        save.PlayerDATABASE[str(r)].OptionsList[14] = save.OptionsList[14]
            elif getMouseX() > 679
                and getMouseX() < 769
                and len(save.GetPlayersUsernames) > 6 * (save.OptionsList[14] + 1):
                this._GeneralINFO[34] = -1
                save.OptionsList[14] += 1
                t = save.PlayerDATABASE
                t = keys(t)
                i = len(t)
                s = 0
                while s < i:
                    r = t[s++]
                    save.PlayerDATABASE[str(r)].OptionsList[14] = save.OptionsList[14]
            for i in range(2):
                removeImage(this._UIinventory2[135 + i])
                if i == 0
                    and save.OptionsList[14] > 0
                    or i == 1
                    and len(save.GetPlayersUsernames) > 6 * (save.OptionsList[14] + 1):
                    this._UIinventory2[135 + i] = addImgInst("UIAnvilArrowsT"
                      + round(2 - i) + ".png")
                else:
                    this._UIinventory2[135 + i] = addImgInst("UIAnvilArrows"
                      + round(2 - i) + ".png")
                attachImageToActor(this._UIinventory2[135
                  + i], this.actor, 259 + 454
                  * i, 382, 1)
    if save.MenuType == 5 and save.MenuType2 == 10 and this._UIinventoryOn2[143] == 1:
        if save.OptionsListAccount[387] == 0
            and IsXYmouseWithinBounds(488, 553, 60, 105) == 1
            and Player("node")[0] == 1
            and save.CurrentMap == 2:
            if save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] < 6:
                if this._GeneralINFO[106] == 0:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 4
                    save.DummyText = str(DialogueETC("Lava_Flame2", "..._you?_You_think_YOU'RE_the_chosen_one?_YOU?", getScreenX(), getScreenY()
                      + 50))
                elif this._GeneralINFO[106] == 6:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 4
                    save.DummyText = str(DialogueETC("Lava_Flame2", "Yeaahhhh_no.", getScreenX()
                      + 30, getScreenY() + 140))
                elif this._GeneralINFO[106] == 12:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 6
                    save.DummyText = str(DialogueETC("Lava_Flame2", "I_don't_care_HOW_many_times_you_click,_you_ain't_it.", getScreenX()
                      + 10, getScreenY() + 230))
                elif this._GeneralINFO[106] == 18:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 6
                    save.DummyText = str(DialogueETC("Lava_Flame2", "Give_it_up_lil_bro,_you_could_never_click_enough_to_be_worthy.", getScreenX()
                      + 40, getScreenY() + 320))
                elif this._GeneralINFO[106] == 25:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    save.DummyText = str(DialogueETC("Lava_Flame2", "Wait,_25_CLICKS?_That's..._actually_the_IdleOn_record._Maybe_you_ARE_the_chosen_one...?", getScreenX()
                      + 20, getScreenY() + 90))
                    save.MenuType = 0
                    save.MenuType2 = 80
                    this._GeneralINFO[106] = 0
                this._GeneralINFO[106] = round(this._GeneralINFO[106] + 1)
            else:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 10
                save.DummyText = str(DialogueETC("Lava_Flame2", "You're_already_in_world_6,_just_go_get_Windwalker_yourself!_Masterius_will_help_you,_they're_in_the_4th_map_with_the_Baby_Trolls", getScreenX()
                  + 50, getScreenY() + 50))
        if getMouseY() > 50 and getMouseY() < 108:
            if getMouseX() > 275
                and getMouseX() < 333
                and this._UIinventoryOn2[147] == 1:
                removeImage(this._UIinventory2[147])
                this._UIinventoryOn2[147] = 0
            elif getMouseX() > 746 and getMouseX() < 809:
                if this._UIinventoryOn2[147] == 1:
                    removeImage(this._UIinventory2[147])
                    this._UIinventoryOn2[147] = 0
                else:
                    attachImageToActor(this._UIinventory2[147], this.actor, 60, 58, 1)
                    this._UIinventoryOn2[147] = 1
```

**Uses:** `CloudSAVE`, `DialogueETC`, `Dungon`, `GemShop`, `IsXYmouseWithinBounds`, `Language`, `Player`, `SaveGamee`, `addImgInst`, `add_new_player_to_database`, `eventStatus`, `getID`  
**Reads:** `CloudsaveTimer`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyText`, `DummyText3`, `FamilyValuesMap`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `Money`, `MoneyBANK`, `NONdummies`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `TimeAway`, `UserInfo`  

### _event_PopupButtons

**Tables:** `ColosseumInfo`, `ColosseumInfo[*][2]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled:
    if "TutorialA" == getCurrentSceneName():
        this._GeneralINFO[83] = -1
    if this._GeneralINFO[4] == 0.5
        and getMouseY() + getScreenY() > this._GeneralINFO[6][1] - 45
        and getMouseY() + getScreenY() < this._GeneralINFO[6][1] + -1:
        if getMouseX() + getScreenX() > this._GeneralINFO[6][0] - 56
            and getMouseX() + getScreenX() < this._GeneralINFO[6][0] + 68 - 56:
            if save.OptionsListAccount[33] > max(0, prayersReal(10, 1) - 1)
                and (save.MenuType == 0 or save.MenuType == 6 and save.PixelHelperActor[1].ActorEvents_116._AttackQty == 0)
                and save.MenuType2 == 0:
                performETCaction("DisableAutoMove")
                save.MenuType = 0
                save.MenuType2 = 0
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
                save.OptionsListAccount[33] = max(round(save.OptionsListAccount[33]
                  - (1 + max(0, prayersReal(10, 1) - 1))), 0)
                this._DummyList = []
                i = CustomMaps.MinigameANItoHS
                s = save.OtherPlayers
                temp = s[UserInfo_entry].getAnimation()
                this._dummynumber3 = i[temp]
                for temp in range(len(str(save.FamilyValuesMap.MinigameHiscores[floor(this._dummynumber3)]))):
                    this._DummyList.push(addImgInst(str(save.FamilyValuesMap.MinigameHiscores[floor(this._dummynumber3)]).charAt(temp)
                      + "_s.png"))
                this._DummyList.push(addImgInst("UIgameBEST.png"))
                this._UIinventory2[104] = this._DummyList
                i = save.OtherPlayers
                if "6" == i[UserInfo_entry].getAnimation():
                    this._UIinventory2[94] = addImgInst("UIgamechoppin.png")
                    save.OptionsList[5] = save.FamilyValuesMap.MinigameHiscores[0]
                    this._GeneralINFO[7][1] = 1
                    this._GeneralINFO[4] = 1
                else:
                    i = save.OtherPlayers
                    if "7" == i[UserInfo_entry].getAnimation():
                        this._UIinventory2[94] = addImgInst("UIgamefishing.png")
                        save.OptionsList[5] = save.FamilyValuesMap.MinigameHiscores[1]
                        this._GeneralINFO[7][1] = 1
                        this._GeneralINFO[4] = 1
                        save.PixelHelperActor[4].ActorEvents_229._GenInfo[0] = 1
                    else:
                        i = save.OtherPlayers
                        if "8" == i[UserInfo_entry].getAnimation():
                            this._UIinventory2[94] = addImgInst("UIgamecatching.png")
                            save.OptionsList[5] = save.FamilyValuesMap.MinigameHiscores[2]
                            this._GeneralINFO[7][1] = 1
                            this._GeneralINFO[4] = 1
                            save.PixelHelperActor[4].ActorEvents_229._GenInfo[0] = 2
                        else:
                            i = save.OtherPlayers
                            if "5" == i[UserInfo_entry].getAnimation():
                                this._UIinventory2[94] = addImgInst("UIgamemining.png")
                                save.OptionsList[5] = save.FamilyValuesMap.MinigameHiscores[3]
                                if save.FamilyValuesMap.MinigameHiscores[3] == 0:
                                    runLater(60, this.actor) given e:
                                        save.DummyText3 = "KillDialogueEarly"
                                        save.DummyNumber = 9
                                        save.DummyText = str(DialogueETC("Lava_Flame2", "Tap_to_jump,_tap_again_to_SLAM_down_onto_rocks_for_points!", getScreenX()
                                          + 280, getScreenY()
                                          + 92))
                                this._GeneralINFO[7][1] = 1
                                this._GeneralINFO[4] = 1
                                save.PixelHelperActor[4].ActorEvents_229._GenInfo[0] = 3
                save.MenuType = 7
        elif getMouseX() + getScreenX() > this._GeneralINFO[6][0] - 56 + 91
            and getMouseX() + getScreenX() < this._GeneralINFO[6][0] - 56 + 159:
            this._GeneralINFO[4] = 1.05
    if this._GeneralINFO[8] == 2 and save.MenuType2 != 63 and save.MenuType2 != 87:
        o = getSceneWidth() - 80
        i = save.OtherPlayers
        this._dummynumber2 = max(80, min(o, i[UserInfo_entry].getXCenter()))
        save.DummyNumber3 = 0
        m = getMouseY() + getScreenY()
        i = save.OtherPlayers
        r = UserInfo_entry
        if m > max(i[r].getY(), 55) - 47:
            m = getMouseY() + getScreenY()
            i = save.OtherPlayers
            o = m < max(i[UserInfo_entry].getY(), 55) - 47 + 45
        else:
            o = false
        if o:
            if getMouseX() + getScreenX() > this._dummynumber2 - 76
                and getMouseX() + getScreenX() < this._dummynumber2:
                save.DummyNumber4 = 0
                for index in range(len(CustomLists.ColosseumInfo)):
                    if save.CurrentMap == CustomLists.ColosseumInfo[index][2]:
                        save.DummyNumber4 = 1
                        break
                if save.CurrentMap == 216
                    and save.PixelHelperActor[25].ActorEvents_670._GenINFO[55] != 1:
                    save.DummyNumber4 = 1
                if Dungon() > 0:
                    save.DummyNumber4 = 1
                if save.DummyNumber4 == 1:
                    save.DummyNumber3 = 3
                else:
                    save.DummyNumber3 = 1
            elif getMouseX() + getScreenX() > this._dummynumber2 - 76 + 91
                and getMouseX() + getScreenX() < 91 + this._dummynumber2:
                save.DummyNumber3 = 2
            if save.DummyNumber3 == 1:
                if not isTransitioning():
                    this._GeneralINFO[8] = 3
                    runLater(1500, this.actor) given e:
                        save.QuestStatus.Picnic_Stowaway7[2] = 0
                        save.PlayerHP = PlayerHPmax()
                    if save.CurrentMap < 50:
                        if save.CurrentMap < 20 or save.CurrentMap > 23:
                            o = GameModel.get().scenes[3].getID()
                            r = 0
                            temp = 0
                            i = 0
                            if null == temp:
                                temp = 0
                            if null == i:
                                i = 0
                            m = createFadeOut(1.7, i << 16 | temp << 8 | r)
                            r = 0
                            temp = 0
                            i = 0
                            if null == temp:
                                temp = 0
                            if null == i:
                                i = 0
                            switchScene(
                                o, m,
                                createFadeIn(0.8, i << 16 | temp << 8 | r)
                            )
                        else:
                            r = 0
                            temp = 0
                            i = 0
                            if null == temp:
                                temp = 0
                            if null == i:
                                i = 0
                            o = createFadeOut(2, i << 16 | temp << 8 | r)
                            r = 0
                            temp = 0
                            i = 0
                            if null == temp:
                                temp = 0
                            if null == i:
                                i = 0
                            reloadCurrentScene(
                                o,
                                createFadeIn(0.8, i << 16 | temp << 8 | r)
                            )
                    else:
                        o = if save.CurrentMap < 100
                            then GameModel.get().scenes[29].getID()
                            else if save.CurrentMap < 150
                            then GameModel.get().scenes[53].getID()
                            else if save.CurrentMap < 200
                            then GameModel.get().scenes[78].getID()
                            else if save.CurrentMap < 250
                            then GameModel.get().scenes[95].getID()
                            else if save.CurrentMap < 300
                            then GameModel.get().scenes[115].getID()
                            else GameModel.get().scenes[137].getID()
                        r = 0
                        temp = 0
                        i = 0
                        if null == temp:
                            temp = 0
                        if null == i:
                            i = 0
                        m = createFadeOut(1.7, i << 16 | temp << 8 | r)
                        r = 0
                        temp = 0
                        i = 0
                        if null == temp:
                            temp = 0
                        if null == i:
                            i = 0
                        switchScene(
                            o, m,
                            createFadeIn(0.8, i << 16 | temp << 8 | r)
                        )
            elif (save.DummyNumber3 == 2 or save.DummyNumber3 == 3)
                and (save.PersonalValuesMap.InstaRevives > 0.5 or save.CharacterClass < 0 or save.DummyNumber3 == 3):
                if save.DummyNumber3 == 2:
                    if save.CharacterClass > 0:
                        i = save.PersonalValuesMap
                        i.InstaRevives = max(round(save.PersonalValuesMap.InstaRevives
                          - 1), 0)
                elif save.DummyNumber3 == 3:
                    save.PixelHelperActor[3].ActorEvents_201._GenINFO[35] = 0
                    if Dungon() > 0:
                        AddBuffType(615, 15)
                    temp = Utils.mapToList(
                        save.DungItems, "keys"
                    )
                    save.DummyList2 = temp
                    for temp in range(floor(min(2, len(save.DummyList2)))):
                        i = save.DungItems
                        r = str(save.DummyList2[temp])
                        if i[r] == 1:
                            s = save.DungItems
                            temp = str(save.DummyList2[temp])
                            if temp in s:
                                deletei[temp]
                        else:
                            i = save.DungItems
                            r = str(save.DummyList2[temp])
                            s = save.DungItems
                            temp = str(save.DummyList2[temp])
                            i[r] = s[temp] - 1
                    save.DummyList2 = []
                this._GeneralINFO[8] = 3
                i = save.OtherPlayers
                i[UserInfo_entry].growTo(0, 0, 0.4, Easing.linear)
                i = save.OtherPlayers
                i[UserInfo_entry].ActorEvents_20._CapeActor.growTo(0, 0, 0.4, Easing.linear)
                i = save.OtherPlayers
                i[UserInfo_entry].ActorEvents_20._ShirtActor.growTo(0, 0, 0.4, Easing.linear)
                runLater(900, this.actor) given i:
                    s = save.OtherPlayers
                    i = s[UserInfo_entry]
                    s = save.OtherPlayers
                    s = s[UserInfo_entry]
                    i.ActorEvents_20._MouseClickX = s.getXCenter()
                    i = save.SceneEvents_n
                    s = save.OtherPlayers
                    setValueForScene(
                        i, "_MouseClickX",
                        s[UserInfo_entry].getXCenter()
                    )
                    s = save.OtherPlayers
                    s[UserInfo_entry].setAnimation("0")
                    s = save.OtherPlayers
                    i = s[UserInfo_entry]
                    s = save.OtherPlayers
                    i.growTo(200 * round(2 * s[UserInfo_entry].ActorEvents_20._PlayerDirection
                      - 1) / 100, 2, 1, Easing.elasticOut)
                    s = save.OtherPlayers
                    i = s[UserInfo_entry].ActorEvents_20._CapeActor
                    s = save.OtherPlayers
                    i.growTo(200 * round(2 * s[UserInfo_entry].ActorEvents_20._PlayerDirection
                      - 1) / 100, 2, 1, Easing.elasticOut)
                    s = save.OtherPlayers
                    i = s[UserInfo_entry].ActorEvents_20._ShirtActor
                    s = save.OtherPlayers
                    i.growTo(200 * round(2 * s[UserInfo_entry].ActorEvents_20._PlayerDirection
                      - 1) / 100, 2, 1, Easing.elasticOut)
                    s = save.PlayerMoveMaps[0]
                    s[UserInfo_entry] = 1
                    save.PlayerHP = PlayerHPmax()
                    save.TakeDmgTimer = 5
                    this._GeneralINFO[8] = 0
```

**Uses:** `AddBuffType`, `DialogueETC`, `Dungon`, `PlayerHPmax`, `addImgInst`, `charAt`, `getAnimation`, `getID`, `getValue`, `getXCenter`, `getY`, `growTo`, `performETCaction`, `prayersReal`, `push`, `setAnimation`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList2`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyText`, `DummyText3`, `DungItems`, `FamilyValuesMap`, `MenuType`, `MenuType2`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PersonalValuesMap`, `PixelHelperActor`, `PlayerHP`, `PlayerMoveMaps`, `QuestStatus`, `SceneEvents_n`, `TakeDmgTimer`, `UserInfo`  

### _event_QuestLISTS

**Inputs:** `e`

**Tables:** `RANDOlist[114]`, `RANDOlist[19]`, `RANDOlist[20]`, `RANDOlist[21]`, `RANDOlist[58]`, `RANDOlist[79]`, `RANDOlist[80]`, `SceneNPCquestInfo[*][1]`, `SceneNPCquestOrder`

```python
if this.wrapper.enabled and this._GeneralINFO[10][5] == 1:
    this._GeneralINFO[10][5] = 0
    this._GeneralINFO[11] = []
    this._GeneralINFO[12] = []
    e = save.QuestComplete
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        s = e[i++]
        if save.QuestComplete[str(s)] == 0:
            this._GeneralINFO[11].push(s)
        elif save.QuestComplete[str(s)] == 1:
            this._GeneralINFO[12].push(s)
        elif save.QuestComplete[str(s)] == -1 and s in this._GeneralINFO[11]:
            HxOverrides.remove(this._GeneralINFO[11], s)
    for s in range(2):
        save.DummyList2 = if s == 0 then this._GeneralINFO[12] else this._GeneralINFO[11]
        save.DummyList = []
        for r in range(len(save.DummyList2)):
            save.DummyNumber = r
            r = save.DummyList2[r]
            save.DummyList3 = r
            if save.DummyNumber == 0:
                save.DummyList.push(save.DummyList2[0])
            else:
                r = 0
                while r < round(len(save.DummyList)):
                    temp = r++
                    save.DummyNumber2 = temp
                    this._dummynumber2 = save.Number2Letter.indexOf(str(save.DummyList2[floor(save.DummyNumber)]).toLowerCase().charAt(0))
                    this._dummynumber3 = save.Number2Letter.indexOf(str(save.DummyList[temp]).toLowerCase().charAt(0))
                    if CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList2[floor(save.DummyNumber)])][1] in CustomLists.RANDOlist[19]:
                        this._dummynumber2 -= 800
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList2[floor(save.DummyNumber)])][1] in CustomLists.RANDOlist[20]:
                        this._dummynumber2 -= 700
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList2[floor(save.DummyNumber)])][1] in CustomLists.RANDOlist[21]:
                        this._dummynumber2 -= 600
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList2[floor(save.DummyNumber)])][1] in CustomLists.RANDOlist[58]:
                        this._dummynumber2 -= 500
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList2[floor(save.DummyNumber)])][1] in CustomLists.RANDOlist[79]:
                        this._dummynumber2 -= 400
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList2[floor(save.DummyNumber)])][1] in CustomLists.RANDOlist[80]:
                        this._dummynumber2 -= 300
                    else:
                        CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList2[floor(save.DummyNumber)])][1] in CustomLists.RANDOlist[114]
                    if CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList[temp])][1] in CustomLists.RANDOlist[19]:
                        this._dummynumber3 -= 800
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList[temp])][1] in CustomLists.RANDOlist[20]:
                        this._dummynumber3 -= 700
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList[temp])][1] in CustomLists.RANDOlist[21]:
                        this._dummynumber3 -= 600
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList[temp])][1] in CustomLists.RANDOlist[58]:
                        this._dummynumber3 -= 500
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList[temp])][1] in CustomLists.RANDOlist[79]:
                        this._dummynumber3 -= 400
                    elif CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList[temp])][1] in CustomLists.RANDOlist[80]:
                        this._dummynumber3 -= 300
                    else:
                        CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyList[temp])][1] in CustomLists.RANDOlist[114]
                    if 1000 * this._dummynumber2 + (2 * save.Number2Letter.indexOf(str(save.DummyList2[floor(save.DummyNumber)]).toLowerCase().charAt(1)) + 0.01 * save.Number2Letter.indexOf(str(save.DummyList2[floor(save.DummyNumber)]).toLowerCase().charAt(2))) < 1000 * this._dummynumber3 + (2 * save.Number2Letter.indexOf(str(save.DummyList[temp]).toLowerCase().charAt(1)) + 0.01 * save.Number2Letter.indexOf(str(save.DummyList[temp]).toLowerCase().charAt(2))):
                        r = save.DummyList
                        r.splice(
                            temp, 0,
                            save.DummyList2[floor(save.DummyNumber)]
                        )
                        break
                    if round(len(save.DummyList) - temp) == 1:
                        save.DummyList.push(save.DummyList2[floor(save.DummyNumber)])
                        break
        if s == 0:
            this._GeneralINFO[12] = save.DummyList
        else:
            this._GeneralINFO[11] = save.DummyList
        save.DummyList = []
        save.DummyList2 = []
    this._GeneralINFO[68] = []
    this._GeneralINFO[69] = []
    this._DummyList4 = []
    this._DummyList4 = FirebaseStorage.getCurrentFriendsList()
    e = 0
    t = this._DummyList4
    while e < len(t):
        s = t[e]
        e += 1
        if "@" != s[2] and s[1] != s[2]:
            this._GeneralINFO[68].push(s[1] + "temp(aka_" + s[2] + ")")
        else:
            this._GeneralINFO[68].push(s[1])
```

**Uses:** `charAt`, `indexOf`, `push`, `splice`, `toLowerCase`  
**Reads:** `CustomLists`, `DummyList`, `DummyList2`, `DummyList3`, `DummyNumber`, `DummyNumber2`, `Number2Letter`, `QuestComplete`  

### _event_Quests

**Inputs:** `e`

**Tables:** `SceneNPCquestInfo[*][1]`, `SceneNPCquestInfo[*][2]`, `SceneNPCquestInfo[*][3]`, `SceneNPCquestOrder`

```python
OptionsList_entry = save.OptionsList[13][2]
if this.wrapper.enabled:
    if save.MenuType == 3
        and save.OptionsList[12] == 0
        and this._UIinventoryOn2[107] == 0:
        this._GeneralINFO[11] = []
        this._GeneralINFO[12] = []
        e = save.QuestComplete
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            s = e[i++]
            if save.QuestComplete[str(s)] == 0:
                this._GeneralINFO[11].push(s)
            elif save.QuestComplete[str(s)] == 1:
                this._GeneralINFO[12].push(s)
            elif save.QuestComplete[str(s)] == -1 and s in this._GeneralINFO[11]:
                HxOverrides.remove(this._GeneralINFO[11], s)
        this._GeneralINFO[10][5] = 1
        attachImageToActor(this._UIinventory2[107], this.actor, 393, 65, 1)
        this._UIinventoryOn2[107] = 1
        this._UIinventory2[110].set_alpha(0)
        attachImageToActor(this._UIinventory2[110], this.actor, 402, 10, 1)
        this._UIinventoryOn2[110] = 1
        attachImageToActor(this._UIinventory2[111], this.actor, 625, round(this._GeneralINFO[13][1]), 1)
        this._UIinventoryOn2[111] = 1
        if null != OptionsList_entry:
            this._dummytext = str(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(OptionsList_entry)][1])
            save.PixelHelperActor[13].setAnimation(this._dummytext)
            AdjustImgInst(
                "width", this._UIinventory2[109],
                round(
                    100
                    * (
                        12
                        * CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(OptionsList_entry)][2]
                          - 3
                    )
                )
            )
            attachImageToActor(this._UIinventory2[109], this.actor, 694, 202, 1)
            this._UIinventoryOn2[109] = 1
            attachImageToActor(this._UIinventory2[108], this.actor, 691, 185, 1)
            this._UIinventoryOn2[108] = 1
            attachImageToActor(this._UIinventory2[112], this.actor, 843, 197, 1)
            this._UIinventoryOn2[112] = 1
            if OptionsList_entry in this._GeneralINFO[11]:
                if this._UIinventoryOn2[113] == 0:
                    attachImageToActor(this._UIinventory2[113], this.actor, 673, 417, 1)
                    this._UIinventoryOn2[113] = 1
                if this._UIinventoryOn2[114] == 0:
                    attachImageToActor(this._UIinventory2[114], this.actor, 863, 417, 1)
                    this._UIinventoryOn2[114] = 1
    elif save.MenuType == 3
        and save.OptionsList[12] != 0
        and this._UIinventoryOn2[107] == 0:
        attachImageToActor(this._UIinventory2[107], this.actor, 393, 65, 1)
        this._UIinventoryOn2[107] = 1
        this._GeneralINFO[10][5] = 1
        if save.OptionsList[12] == 5:
            this._GeneralINFO[68] = []
            this._GeneralINFO[69] = []
            this._DummyList4 = []
            this._DummyList4 = FirebaseStorage.getCurrentFriendsList()
            e = 0
            t = this._DummyList4
            while e < len(t):
                s = t[e]
                e += 1
                if "@" != s[2] and s[1] != s[2]:
                    this._GeneralINFO[68].push(s[1] + "temp(aka_" + s[2] + ")")
                else:
                    this._GeneralINFO[68].push(s[1])
            this._UIinventory2[110].set_alpha(0)
            attachImageToActor(this._UIinventory2[110], this.actor, 402, 10, 1)
            this._UIinventoryOn2[110] = 1
            attachImageToActor(this._UIinventory2[111], this.actor, 625, round(this._GeneralINFO[70][1]), 1)
            this._UIinventoryOn2[111] = 1
    elif save.MenuType == 3
        and save.OptionsList[12] == 0
        and this._UIinventoryOn2[107] == 1:
        if OptionsList_entry != this._GeneralINFO[13][7]:
            if null != OptionsList_entry:
                this._dummytext = str(OptionsList_entry)
                this._dummytext = str(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)][1])
                if save.PixelHelperActor[13].getAnimation() != this._dummytext:
                    save.PixelHelperActor[13].setAnimation(this._dummytext)
                if this._UIinventoryOn2[108] == 1:
                    removeImage(this._UIinventory2[108])
                    this._UIinventoryOn2[108] = 0
                if this._UIinventoryOn2[109] == 1:
                    removeImage(this._UIinventory2[109])
                    this._UIinventoryOn2[109] = 0
                if this._UIinventoryOn2[112] == 1:
                    removeImage(this._UIinventory2[112])
                    this._UIinventoryOn2[112] = 0
                this._dummytext = str(OptionsList_entry)
                this._UIinventory2[109] = addImgInst("UIbar"
                  + ceil(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)][2]
                  / 2) + ".png")
                AdjustImgInst(
                    "width", this._UIinventory2[109],
                    round(
                        100
                        * (
                            12
                            * CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)][2]
                              - 3
                        )
                    )
                )
                attachImageToActor(this._UIinventory2[109], this.actor, 694, 202, 1)
                this._UIinventoryOn2[109] = 1
                attachImageToActor(this._UIinventory2[108], this.actor, 691, 185, 1)
                this._UIinventoryOn2[108] = 1
                if this._UIinventoryOn2[111] == 0:
                    attachImageToActor(this._UIinventory2[111], this.actor, 625, round(this._GeneralINFO[13][1]), 1)
                    this._UIinventoryOn2[111] = 1
                setYForImage(this._UIinventory2[111], round(this._GeneralINFO[13][1]))
                if this._UIinventoryOn2[110] == 0:
                    attachImageToActor(this._UIinventory2[110], this.actor, 402, 10, 1)
                    this._UIinventoryOn2[110] = 1
                attachImageToActor(this._UIinventory2[112], this.actor, 843, 197, 1)
                this._UIinventoryOn2[112] = 1
                for index in range(2):
                    if this._UIinventoryOn2[113 + index] == 1:
                        removeImage(this._UIinventory2[113 + index])
                        this._UIinventoryOn2[113 + index] = 0
                    if OptionsList_entry in this._GeneralINFO[11]:
                        if index == 0:
                            save.DummyList = []
                            for index2 in range(len(save.QuestHelperMenu)):
                                save.DummyList.push(save.QuestHelperMenu[index2][0])
                            t = save.DummyList
                            i = save.DialogueDefGET
                            if i[str(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(OptionsList_entry)][1])][1][floor(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(OptionsList_entry)][3])][8] in t:
                                this._UIinventory2[113] = addImgInst("queb3.png")
                            else:
                                this._UIinventory2[113] = addImgInst("queb2.png")
                        attachImageToActor(this._UIinventory2[113
                          + index], this.actor, 673
                          + 190 * index, 417, 1)
                        this._UIinventoryOn2[113 + index] = 1
            elif "questDisp" != save.PixelHelperActor[13].getAnimation():
                save.PixelHelperActor[13].setAnimation("questDisp")
                e = 0
                while e < 7:
                    s = e
                    e += 1
                    if (108 + s <= 109 or 108 + s >= 112)
                        and this._UIinventoryOn2[108 + s] == 1:
                        removeImage(this._UIinventory2[108 + s])
                        this._UIinventoryOn2[108 + s] = 0
            this._GeneralINFO[13][7] = OptionsList_entry
        this._GeneralINFO[71] = save.OptionsList[12]
    elif save.MenuType == 3
        and this._UIinventoryOn2[107] == 1
        and this._GeneralINFO[71] != save.OptionsList[12]:
        if save.OptionsList[12] != 0:
            if this._UIinventoryOn2[108] == 1:
                removeImage(this._UIinventory2[108])
                this._UIinventoryOn2[108] = 0
            if this._UIinventoryOn2[109] == 1:
                removeImage(this._UIinventory2[109])
                this._UIinventoryOn2[109] = 0
            if this._UIinventoryOn2[110] == 1:
                removeImage(this._UIinventory2[110])
                this._UIinventoryOn2[110] = 0
            if this._UIinventoryOn2[111] == 1:
                removeImage(this._UIinventory2[111])
                this._UIinventoryOn2[111] = 0
            if this._UIinventoryOn2[112] == 1:
                removeImage(this._UIinventory2[112])
                this._UIinventoryOn2[112] = 0
            if this._UIinventoryOn2[113] == 1:
                removeImage(this._UIinventory2[113])
                this._UIinventoryOn2[113] = 0
            if this._UIinventoryOn2[114] == 1:
                removeImage(this._UIinventory2[114])
                this._UIinventoryOn2[114] = 0
            save.PixelHelperActor[13].setAnimation("questDisp")
            if save.OptionsList[12] == 5:
                if this._UIinventoryOn2[111] == 0:
                    attachImageToActor(this._UIinventory2[111], this.actor, 625, round(this._GeneralINFO[70][1]), 1)
                    this._UIinventoryOn2[111] = 1
                if this._UIinventoryOn2[110] == 0:
                    attachImageToActor(this._UIinventory2[110], this.actor, 402, 10, 1)
                    this._UIinventoryOn2[110] = 1
                setYForImage(this._UIinventory2[111], round(this._GeneralINFO[70][1]))
                if "N/A" == save.NonCloudsave[2]:
                    this._UIinventory2[110].set_alpha(0)
                else:
                    this._UIinventory2[110].set_alpha(1)
        this._GeneralINFO[71] = save.OptionsList[12]
    if save.MenuType == 3
        and save.OptionsList[12] == 5
        and this._UIinventoryOn2[107] == 1:
        if save.NonCloudsave[0][2] != this._GeneralINFO[70][7]:
            if null != save.NonCloudsave[0][2]:
                if this._UIinventoryOn2[111] == 0:
                    attachImageToActor(this._UIinventory2[111], this.actor, 625, round(this._GeneralINFO[70][1]), 1)
                    this._UIinventoryOn2[111] = 1
                if this._UIinventoryOn2[110] == 0:
                    this._UIinventory2[110].set_alpha(0)
                    attachImageToActor(this._UIinventory2[110], this.actor, 402, 10, 1)
                    this._UIinventoryOn2[110] = 1
            this._GeneralINFO[70][7] = save.NonCloudsave[0][2]
    elif save.MenuType != 3 and this._UIinventoryOn2[107] == 1:
        if this._UIinventoryOn2[107] == 1:
            removeImage(this._UIinventory2[107])
            this._UIinventoryOn2[107] = 0
        if this._UIinventoryOn2[108] == 1:
            removeImage(this._UIinventory2[108])
            this._UIinventoryOn2[108] = 0
        if this._UIinventoryOn2[109] == 1:
            removeImage(this._UIinventory2[109])
            this._UIinventoryOn2[109] = 0
        if this._UIinventoryOn2[110] == 1:
            removeImage(this._UIinventory2[110])
            this._UIinventoryOn2[110] = 0
        if this._UIinventoryOn2[111] == 1:
            removeImage(this._UIinventory2[111])
            this._UIinventoryOn2[111] = 0
        if this._UIinventoryOn2[112] == 1:
            removeImage(this._UIinventory2[112])
            this._UIinventoryOn2[112] = 0
        if this._UIinventoryOn2[113] == 1:
            removeImage(this._UIinventory2[113])
            this._UIinventoryOn2[113] = 0
        if this._UIinventoryOn2[114] == 1:
            removeImage(this._UIinventory2[114])
            this._UIinventoryOn2[114] = 0
        save.PixelHelperActor[13].setAnimation("questDisp")
    if save.MenuType == 3
        and save.OptionsList[12] == 5
        and this._UIinventoryOn2[107] == 1:
        if this._UIinventoryOn2[279] == 0:
            attachImageToActor(this._UIinventory2[279], this.actor, 419, 417, 1)
            this._UIinventoryOn2[279] = 1
            attachImageToActor(this._UIinventory2[280], this.actor, 542, 417, 1)
            this._UIinventoryOn2[280] = 1
    elif this._UIinventoryOn2[279] == 1:
        removeImage(this._UIinventory2[279])
        this._UIinventoryOn2[279] = 0
        removeImage(this._UIinventory2[280])
        this._UIinventoryOn2[280] = 0
```

**Uses:** `AdjustImgInst`, `addImgInst`, `getAnimation`, `indexOf`, `push`, `setAnimation`, `set_alpha`  
**Reads:** `CustomLists`, `DialogueDefGET`, `DummyList`, `MenuType`, `NonCloudsave`, `OptionsList`, `PixelHelperActor`, `QuestComplete`, `QuestHelperMenu`  

### _event_Quests2

**Tables:** `QuestsToRECLAIM`, `SceneNPCquestInfo[*]`, `SceneNPCquestInfo[*][1]`, `SceneNPCquestInfo[*][3]`, `SceneNPCquestOrder`, `TalentOrder[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
SceneNPCquestInfo_entry = CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)]
if this.wrapper.enabled:
    if save.MenuType == 3 and getMouseY() > 66 and getMouseY() < 122:
        if getMouseX() > 402
            and getMouseX() < 941
            and save.PixelHelperActor[3].ActorEvents_201._GenINFO[12] == 0
            and this._GeneralINFO[13][0] == 0
            and this._GeneralINFO[70][0] == 0
            and save.PixelHelperActor[6].ActorEvents_312._GenINFO[39] != 0
            and save.PixelHelperActor[6].ActorEvents_312._GenINFO[68] == 0
            and floor((getMouseX() - 402) / 78) != 999
            and floor((getMouseX() - 402) / 78) != 999:
            save.OptionsList[12] = floor((getMouseX() - 402) / 78)
            if floor((getMouseX() - 402) / 78) == 0:
                this._GeneralINFO[13][7] = "a3aa"
    elif save.MenuType == 3
        and save.OptionsList[12] == 0
        and this._UIinventoryOn2[107] == 1:
        if this._GeneralINFO[13][0] == 0:
            if getMouseX() > 405
                and getMouseX() < 607
                and getMouseY() > 127
                and getMouseY() < 161:
                if save.OptionsList[13][0] == 1:
                    save.OptionsList[13][0] = 0
                else:
                    save.OptionsList[13][0] = 1
                save.OptionsList[13][3] = 0
                this._GeneralINFO[13][1] = 134
                setYForImage(this._UIinventory2[111], 134)
            elif getMouseX() > 405
                and getMouseX() < 593 + this._GeneralINFO[13][4]
                and getMouseY() > this._GeneralINFO[13][3] - 12
                and getMouseY() < this._GeneralINFO[13][3] + 22:
                if save.OptionsList[13][1] == 1 and save.OptionsList[13][0] == 1:
                    save.OptionsList[13][1] = 0
                    this._GeneralINFO[13][6] = 1
                else:
                    if save.OptionsList[13][1] == 1:
                        save.OptionsList[13][1] = 0
                    else:
                        save.OptionsList[13][1] = 1
                    if save.OptionsList[13][0] != 1:
                        save.OptionsList[13][3] = 0
                        this._GeneralINFO[13][1] = 134
                        setYForImage(this._UIinventory2[111], 134)
            elif getMouseX() > 400
                and getMouseX() < 600
                and getMouseY() > 156
                and getMouseY() < 452:
                this._dummynumber2 = floor(
                    (
                        getMouseY() + 6
                        - (167 - round(save.OptionsList[13][3]))
                    ) / 24
                )
                if save.OptionsList[13][0] == 1:
                    if this._dummynumber2 < len(this._GeneralINFO[11]):
                        save.OptionsList[13][2] = this._GeneralINFO[11][floor(this._dummynumber2)]
                    elif save.OptionsList[13][1] == 1
                        and this._dummynumber2 > len(this._GeneralINFO[11])
                        and this._dummynumber2 - (len(this._GeneralINFO[11]) + 1) < len(this._GeneralINFO[12]):
                        save.OptionsList[13][2] = this._GeneralINFO[12][floor(this._dummynumber2
                          - (len(this._GeneralINFO[11]) + 1))]
                elif save.OptionsList[13][1] == 1:
                    this._dummynumber2 -= 1
                    if this._dummynumber2 > -1
                        and this._dummynumber2 < len(this._GeneralINFO[12]):
                        save.OptionsList[13][2] = this._GeneralINFO[12][floor(this._dummynumber2)]
            if null != save.OptionsList[13][2]:
                if save.OptionsList[13][2] in this._GeneralINFO[11]:
                    if getMouseX() > 665
                        and getMouseX() < 751
                        and getMouseY() > 410
                        and getMouseY() < 462:
                        save.DummyList = []
                        for index in range(len(save.QuestHelperMenu)):
                            save.DummyList.push(save.QuestHelperMenu[index][0])
                        i = save.DummyList
                        t = save.DialogueDefGET
                        if t[str(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.OptionsList[13][2])][1])][1][floor(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.OptionsList[13][2])][3])][8] in i:
                            this._dummytext = str(save.OptionsList[13][2])
                            this._DummyList = SceneNPCquestInfo_entry
                            this._dummytext = str(this._DummyList[3])
                            this._dummyText2 = str(this._DummyList[1])
                            this._dummyText3 = str(RemoveQuestFromHelper(this._dummytext, this._dummyText2))
                            removeImage(this._UIinventory2[113])
                            this._UIinventory2[113] = addImgInst("queb2.png")
                        else:
                            this._dummytext = str(save.OptionsList[13][2])
                            this._DummyList = SceneNPCquestInfo_entry
                            this._dummytext = str(this._DummyList[3])
                            this._dummyText2 = str(this._DummyList[1])
                            save.DummyText = "burgersonrepeat635"
                            this._dummyText3 = str(ArbCode2Input(this._dummytext, this._dummyText2))
                            removeImage(this._UIinventory2[113])
                            this._UIinventory2[113] = addImgInst("queb3.png")
                        attachImageToActor(this._UIinventory2[113], this.actor, 673, 417, 1)
                    elif getMouseX() > 863
                        and getMouseX() < 939
                        and getMouseY() > 417
                        and getMouseY() < 454
                        and save.NONdummies[1] < 1
                        and null != save.OptionsList[13][2]:
                        save.NONdummies[1] = 60
                        this._dummytext = str(save.OptionsList[13][2])
                        this._DummyList = SceneNPCquestInfo_entry
                        save.DummyList3 = save.DialogueDefGET[str(this._DummyList[1])][1][floor(this._DummyList[3])]
                        if save.DummyList3[0] == 1 or save.DummyList3[0] == 4:
                            save.DummyList2 = []
                            for s in range(len(save.DummyList3[3])):
                                if save.DummyList3[0] == 4:
                                    save.DummyList2.push(save.DummyList3[3][s][3])
                                elif save.DummyList3[0] == 1:
                                    save.DummyList2.push(0)
                            save.DialogueDefGET[str(this._DummyList[1])][3] = 1
                            t = save.QuestStatus
                            s = str(save.DummyList3[8])
                            t[s] = save.DummyList2
                            t = save.QuestComplete
                            s = str(save.DummyList3[8])
                            t[s] = -1
                            save.DummyList = []
                            for s in range(len(save.QuestHelperMenu)):
                                save.DummyList.push(save.QuestHelperMenu[s][0])
                            if save.OptionsList[13][2] in save.DummyList:
                                this._dummytext = str(this._DummyList[3])
                                this._dummyText2 = str(this._DummyList[1])
                                this._dummyText3 = str(RemoveQuestFromHelper(this._dummytext, this._dummyText2))
                            save.OptionsList[13][2] = null
                            this._GeneralINFO[10][5] = 1
                elif getMouseX() > 665
                    and getMouseX() < 751
                    and getMouseY() > 410
                    and getMouseY() < 462:
                    this._dummytext = str(save.OptionsList[13][2])
                    this._DummyList = SceneNPCquestInfo_entry
                    this._dummyText2 = str(this._DummyList[1])
                    this._DummyList2 = save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][7]
                    if null != save.OptionsList[13][2]
                        and save.OptionsList[13][2] in CustomLists.QuestsToRECLAIM
                        and this._GeneralINFO[74] == 0
                        and (save.InvBagsUsed[3] != 2 or "InvBag4" != str(this._DummyList2[0])):
                        if "Rocklyte3" == save.OptionsList[13][2]:
                            i = str(this._DummyList2[0])
                            t = save.OtherPlayers
                            r = t[UserInfo_entry].ActorEvents_20._PlayerNode
                            t = save.OtherPlayers
                            temp = t[UserInfo_entry].getXCenter() - 16
                            t = save.OtherPlayers
                            DropSomething(i, 362550, 0, 0, 0, r, 0, temp, t[UserInfo_entry].ActorEvents_20._PlayerNode)
                            t = save.OtherPlayers
                            i = t[UserInfo_entry].ActorEvents_20._PlayerNode
                            t = save.OtherPlayers
                            r = t[UserInfo_entry].getXCenter() - 16
                            t = save.OtherPlayers
                            DropSomething("Trophy3", 1, 0, 2, 2, i, 0, r, t[UserInfo_entry].ActorEvents_20._PlayerNode)
                        elif "Rocklyte1" == save.OptionsList[13][2]:
                            i = str(this._DummyList2[0])
                            t = save.OtherPlayers
                            r = t[UserInfo_entry].ActorEvents_20._PlayerNode
                            t = save.OtherPlayers
                            temp = t[UserInfo_entry].getXCenter() - 16
                            t = save.OtherPlayers
                            DropSomething(i, 51, 51, 0, 0, r, 0, temp, t[UserInfo_entry].ActorEvents_20._PlayerNode)
                        else:
                            i = str(this._DummyList2[0])
                            t = save.OtherPlayers
                            r = t[UserInfo_entry].ActorEvents_20._PlayerNode
                            t = save.OtherPlayers
                            temp = t[UserInfo_entry].getXCenter() - 16
                            t = save.OtherPlayers
                            DropSomething(i, 1, 0, 0, 0, r, 0, temp, t[UserInfo_entry].ActorEvents_20._PlayerNode)
                        this._GeneralINFO[74] = 1
                        runLater(2000, this.actor):
                            this._GeneralINFO[74] = 2
                t = 0
                while t < 3:
                    s = t++
                    if getMouseX() > 674
                        and getMouseX() < 932
                        and getMouseY() > 332 + 23 * s
                        and getMouseY() < 354 + 23 * s:
                        this._dummytext = str(save.OptionsList[13][2])
                        this._DummyList = SceneNPCquestInfo_entry
                        this._dummyText2 = str(this._DummyList[1])
                        this._DummyList2 = save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][7]
                        if s < round(len(this._DummyList2) / 2):
                            this._dummytext = str(this._DummyList2[2 * s])
                            if "COIN" != this._dummytext
                                and "Experience" != str(this._dummytext).substring(0, 10)
                                and save.ShowItemDescriptionBox == 0:
                                save.ShowItemDescriptionBox = 1
                                save.ItemToDisplayStats = this._dummytext
                                t = Engine.engine
                                save.ItemMapToDisplayStats = new StringMap()
                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = this._DummyList2[2
                                  * s + 1]
                                if "SmithingRecipes" in this._dummytext:
                                    t = save.ItemMapToDisplayStats
                                    t.Speed = round(this._dummytext.charAt(15) - 1)
                                    save.ItemMapToDisplayStats.Reach = str(this._DummyList2[2
                                      * s + 1])
                                elif "TalentBook" in this._dummytext:
                                    this._dummyText3 = str(this._DummyList2[2 * s + 1])
                                    t = save.ItemMapToDisplayStats
                                    t.Speed = CustomLists.TalentOrder[floor(this._dummyText3.substring(1, floor(this._dummyText3.charAt(0)
                                      + 1)))]
                                    t = save.ItemMapToDisplayStats
                                    t.Reach = this._dummyText3.substring(floor(this._dummyText3.charAt(0)
                                      + 1), len(this._dummyText3)
                                      + 1)
                                save.ItemMapToDisplayStats.SuperFunItemDisplayType = "QuestRewardInfo"
                        break
    elif save.MenuType == 3
        and save.OptionsList[12] == 5
        and this._UIinventoryOn2[107] == 1
        and this._GeneralINFO[70][0] == 0:
        if getMouseX() > 405
            and getMouseX() < 607
            and getMouseY() > 127
            and getMouseY() < 161:
            if save.NonCloudsave[0][0] == 1:
                save.NonCloudsave[0][0] = 0
            else:
                save.NonCloudsave[0][0] = 1
            save.NonCloudsave[0][3] = 0
            this._GeneralINFO[70][1] = 134
            setYForImage(this._UIinventory2[111], 134)
        elif getMouseX() > 405
            and getMouseX() < 593 + this._GeneralINFO[70][4]
            and getMouseY() > this._GeneralINFO[70][3] - 12
            and getMouseY() < this._GeneralINFO[70][3] + 22:
            if save.NonCloudsave[0][1] == 1 and save.NonCloudsave[0][0] == 1:
                save.NonCloudsave[0][1] = 0
                this._GeneralINFO[70][6] = 1
            else:
                if save.NonCloudsave[0][1] == 1:
                    save.NonCloudsave[0][1] = 0
                else:
                    save.NonCloudsave[0][1] = 1
                if save.NonCloudsave[0][0] != 1:
                    save.NonCloudsave[0][3] = 0
                    this._GeneralINFO[70][1] = 134
                    setYForImage(this._UIinventory2[111], 134)
        elif getMouseX() > 400
            and getMouseX() < 600
            and getMouseY() > 156
            and getMouseY() < 414:
            this._dummynumber2 = floor(
                (
                    getMouseY() + 6
                    - (167 - round(save.NonCloudsave[0][3]))
                ) / 24
            )
            if save.NonCloudsave[0][0] == 1:
                if this._dummynumber2 < len(this._GeneralINFO[68]):
                    save.NonCloudsave[0][2] = this._GeneralINFO[68][floor(this._dummynumber2)]
                    this._GeneralINFO[108] = str(save.NonCloudsave[0][2]).split("temp(")[0]
                elif save.NonCloudsave[0][1] == 1
                    and this._dummynumber2 > len(this._GeneralINFO[68])
                    and this._dummynumber2 - (len(this._GeneralINFO[68]) + 1) < len(this._GeneralINFO[69]):
                    save.NonCloudsave[0][2] = this._GeneralINFO[69][floor(this._dummynumber2
                      - (len(this._GeneralINFO[68]) + 1))]
                    this._GeneralINFO[108] = str(save.NonCloudsave[0][2]).split("temp(")[0]
            elif save.NonCloudsave[0][1] == 1:
                this._dummynumber2 -= 1
                if this._dummynumber2 > -1
                    and this._dummynumber2 < len(this._GeneralINFO[69]):
                    save.NonCloudsave[0][2] = this._GeneralINFO[69][floor(this._dummynumber2)]
                    this._GeneralINFO[108] = str(save.NonCloudsave[0][2]).split("temp(")[0]
        elif getMouseX() > 319
            and getMouseX() < 366
            and getMouseY() > 151
            and getMouseY() < 394:
            if "none" != this._GeneralINFO[108] and this._GeneralINFO[112] < 100:
                if save.Tasks[5][0] == 19:
                    TaskProgress(0, 8, "total", 1)
                FirebaseStorage.sendFriendMessage(
                    str(this._GeneralINFO[110]).split(",")[floor((getMouseY() - 151)
                      / 41)]
                    + ("," + Thingies("AccountLV", 0, 0)), str(this._GeneralINFO[108])
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38), 230 - randomInt(-50, 50), 110
                      - randomInt(-5, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38), 230 - randomInt(-50, 50), 110
                      - randomInt(-5, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38), 230 - randomInt(-50, 50), 110
                      - randomInt(-5, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38), 230 - randomInt(-50, 50), 110
                      - randomInt(-5, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38), 230 - randomInt(-50, 50), 110
                      - randomInt(-5, 5), 0
                )
                save.PopupType = 183
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40), 116, 44, 0
                )
                this._GeneralINFO[112] = round(this._GeneralINFO[112] + 1)
        elif getMouseX() > 865
            and getMouseX() < 959
            and getMouseY() > 355
            and getMouseY() < 456:
            if "0" != str(save.OptionsListAccount[477])
                and "" != str(save.OptionsListAccount[477])
                and round(floor((getMouseY() - 355) / 34)) < len(str(save.OptionsListAccount[477]).split(";")):
                if getMouseX() < 908:
                    if "0" == str(save.OptionsListAccount[476]):
                        save.OptionsListAccount[476] = ""
                    if len(str(save.OptionsListAccount[476]).split(";")) < Thingies("FriendBonusSlots", 0, 0):
                        this._DummyList = []
                        if "" != str(save.OptionsListAccount[476]):
                            for index2 in range(len(str(save.OptionsListAccount[476]).split(";"))):
                                this._DummyList.push(str(str(save.OptionsListAccount[476]).split(";")[index2]).split(",")[0])
                        if str(str(save.OptionsListAccount[477]).split(";")[floor((getMouseY() - 355) / 34)]).split(",")[0] in this._DummyList:
                            this._GeneralINFO[108] = "none"
                            save.DummyText3 = "KillDialogueEarly"
                            save.DummyNumber = 8
                            save.DummyText = str(DialogueETC("Friendly_Bonus", "Omg_hi!!_I'm_so_flattered_you_want_to_choose_me,_but_you_already_have_this_bonus_type_active!_Delete_that_one_first,_then_you_can_select_me!", getScreenX()
                              + 140, getScreenY() + 320))
                        else:
                            if "" != save.OptionsListAccount[476]:
                                save.OptionsListAccount[476] += ";"
                            save.OptionsListAccount[476] += str(str(save.OptionsListAccount[477]).split(";")[floor((getMouseY()
                              - 355) / 34)])
                            this._DummyList = str(save.OptionsListAccount[477]).split(";")
                            this._DummyList.splice(
                                floor((getMouseY() - 355) / 34), 1
                            )
                            this._DummyText = ""
                            t = 0
                            while t < len(this._DummyList):
                                s = t
                                t += 1
                                if s != 0:
                                    this._DummyText += ";"
                                this._DummyText += str(this._DummyList[s])
                            save.OptionsListAccount[477] = this._DummyText
                            this._dummynumber = Thingies("FriendBonusStatz", -1, 0)
                    else:
                        this._GeneralINFO[108] = "none"
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 5
                        save.DummyText = str(DialogueETC("Friendly_Bonus", "I'd_love_to_join_you,_but_you_don't_have_any_open_slots_for_a_new_bonus!", getScreenX()
                          + 140, getScreenY() + 320))
                else:
                    this._DummyList = str(save.OptionsListAccount[477]).split(";")
                    this._DummyList.splice(
                        floor((getMouseY() - 355) / 34), 1
                    )
                    this._DummyText = ""
                    t = 0
                    while t < len(this._DummyList):
                        s = t
                        t += 1
                        if s != 0:
                            this._DummyText += ";"
                        this._DummyText += str(this._DummyList[s])
                    save.OptionsListAccount[477] = this._DummyText
                    this._dummynumber = Thingies("FriendBonusStatz", -1, 0)
        elif getMouseX() > 903
            and getMouseX() < 948
            and getMouseY() > 178
            and getMouseY() < 312:
            if "0" != str(save.OptionsListAccount[476])
                and "" != str(save.OptionsListAccount[476])
                and round(floor((getMouseY() - 178) / 34) + 4 * this._GeneralINFO[111]) < len(str(save.OptionsListAccount[476]).split(";")):
                this._DummyList = str(save.OptionsListAccount[476]).split(";")
                this._DummyList.splice(
                    round(floor((getMouseY() - 178) / 34)
                      + 4 * this._GeneralINFO[111]), 1
                )
                this._DummyText = ""
                t = 0
                while t < len(this._DummyList):
                    s = t
                    t += 1
                    if s != 0:
                        this._DummyText += ";"
                    this._DummyText += str(this._DummyList[s])
                save.OptionsListAccount[476] = this._DummyText
                this._dummynumber = Thingies("FriendBonusStatz", -1, 0)
        elif getMouseX() > 724
            and getMouseX() < 875
            and getMouseY() > 312
            and getMouseY() < 337
            and Thingies("FriendBonusSlots", 0, 0) > 4:
            if getMouseX() < 755:
                if this._GeneralINFO[111] > 0:
                    this._GeneralINFO[111] = round(this._GeneralINFO[111] - 1)
            elif getMouseX() > 845
                and this._GeneralINFO[111] < floor((Thingies("FriendBonusSlots", 0, 0) - 1) / 4):
                this._GeneralINFO[111] = round(this._GeneralINFO[111] + 1)
    if save.MenuType == 3
        and save.OptionsList[12] == 5
        and this._UIinventoryOn2[107] == 1:
        if IsXYmouseWithinBounds(414, 494, 416, 459) == 1:
            this._GeneralINFO[108] = "none"
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 8
            save.DummyText = str(DialogueETC("Friendly_Button", "Yooo!!_That's_dope_you_wanna_send_some_bonuses,_but_you_gotta_click_on_their_name_instead!_Then,_click_the_envelope_button_next_to_the_bonus_you_wanna_send!", getScreenX()
              + 140, getScreenY() + 320))
        elif IsXYmouseWithinBounds(537, 617, 416, 459) == 1
            and "N/A" != save.NonCloudsave[0][2]:
            this._dummyText3 = str(str(save.NonCloudsave[0][2]).split("temp(")[0])
            FirebaseStorage.removeFriend(this._dummyText3)
            save.NonCloudsave[0][2] = "N/A"
            this._GeneralINFO[10][5] = 1
            for index3 in range(50):
                runLater(1000 * (0.2 + 0.1 * index3), this.actor):
                    if save.MenuType == 3
                        and save.OptionsList[12] == 5
                        and this._UIinventoryOn2[107] == 1:
                        this._GeneralINFO[10][5] = 1
            this._UIinventory2[110].set_alpha(0)
    runLater(10, this.actor):
        this._GeneralINFO[13][0] = 0
        this._GeneralINFO[70][0] = 0
```

**Uses:** `ArbCode2Input`, `DialogueETC`, `DropSomething`, `IsXYmouseWithinBounds`, `RemoveQuestFromHelper`, `TaskProgress`, `Thingies`, `addImgInst`, `charAt`, `getXCenter`, `indexOf`, `push`, `set_alpha`, `splice`, `split`, `substring`  
**Reads:** `CustomLists`, `DialogueDefGET`, `DummyList`, `DummyList2`, `DummyList3`, `DummyNumber`, `DummyPixelType`, `DummyText`, `DummyText3`, `InvBagsUsed`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `MenuType`, `NONdummies`, `NonCloudsave`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PopupType`, `QuestComplete`, `QuestHelperMenu`, `QuestStatus`, `ShowItemDescriptionBox`, `Tasks`, `UserInfo`  

### _event_Quests3

**Inputs:** `graphics`, `t`, `i`

**Tables:** `QuestsToRECLAIM`, `RANDOlist[114]`, `RANDOlist[19]`, `RANDOlist[20]`, `RANDOlist[58]`, `RANDOlist[79]`, `RANDOlist[80]`, `RandostuffLANG[*][0]`, `RandostuffLANG[*][1]`, `SceneNPCquestInfo[*]`, `SceneNPCquestInfo[*][0]`, `SceneNPCquestInfo[*][1]`, `SceneNPCquestInfo[*][3]`, `SceneNPCquestOrder`, `SkillNames[*]`

```python
if this.wrapper.enabled
    and save.MenuType == 3
    and (save.OptionsList[12] == 0 or save.OptionsList[12] == 5)
    and this._UIinventoryOn2[107] == 1:
    if save.OptionsList[12] == 5:
        if len(this._GeneralINFO[68]) == 0:
            graphics.setFont(getFont(734))
            graphics.drawString("(", 411, 205)
            if save.OptionsList[23] == 0:
                graphics.drawString("&", 485, 339)
                graphics.drawString("*", 13, 80)
        if "none" != this._GeneralINFO[108]:
            graphics.setFont(getFont(734))
            graphics.drawString("{", 75, 100)
            this._DummyText = "to_" + this._GeneralINFO[108]
            graphics.setFont(getFont(109))
            graphics.drawString(
                this._DummyText,
                round(221 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 134
            )
            for index in range(6):
                graphics.setFont(fontorealz("FriendBonusLV", Thingies("AccountLV", 0, 0)))
                this._DummyText = "+" + StringTools.replace(
                    str(str(this._GeneralINFO[109]).split(",")[floor(str(this._GeneralINFO[110]).split(",")[index])]), "{",
                    str(
                        floor(
                            10
                            * Thingies(
                                "FriendBonusQTY", str(this._GeneralINFO[110]).split(",")[index],
                                Thingies("AccountLV", 0, 0)
                            )
                        ) / 10
                    )
                )
                graphics.drawString(this._DummyText, 104, round(166 + 41 * index))
            graphics.alpha = (75 + 15 * Trigg("sin", 0, 1)) / 100
            graphics.setFont(getFont(109))
            this._DummyText = "Bonus_amounts_are_based_on_your"
            graphics.drawString(
                this._DummyText,
                round(225 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 409
            )
            this._DummyText = "Account_LV_of_" + Thingies("AccountLV", 0, 0)
            graphics.drawString(
                this._DummyText,
                round(225 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 424
            )
            graphics.alpha = 1
        graphics.setFont(getFont(734))
        graphics.drawString("}", 683, 135)
        graphics.drawString('"', 662, 343)
        graphics.drawString("<", 667, 167)
        if Thingies("FriendBonusSlots", 0, 0) > round(4 * this._GeneralINFO[111]):
            graphics.drawString(">", 666, 181)
        if Thingies("FriendBonusSlots", 0, 0) > round(1 + 4 * this._GeneralINFO[111]):
            graphics.drawString(">", 666, 215)
        if Thingies("FriendBonusSlots", 0, 0) > round(2 + 4 * this._GeneralINFO[111]):
            graphics.drawString(">", 666, 249)
        if Thingies("FriendBonusSlots", 0, 0) > round(3 + 4 * this._GeneralINFO[111]):
            graphics.drawString(">", 666, 283)
        if "0" != str(save.OptionsListAccount[476])
            and "" != str(save.OptionsListAccount[476]):
            this._DummyList = str(save.OptionsListAccount[476]).split(";")
            for index2 in range(floor(min(4, len(this._DummyList)))):
                if Thingies("FriendBonusSlots", 0, 0) > round(index2 + 4 * this._GeneralINFO[111])
                    and len(this._DummyList) > round(index2 + 4 * this._GeneralINFO[111]):
                    this._DummyList2 = str(this._DummyList[round(index2
                      + 4 * this._GeneralINFO[111])]).split(",")
                    graphics.setFont(fontorealz("FriendBonusLV", this._DummyList2[1]))
                    this._DummyText = "+" + StringTools.replace(
                        str(str(this._GeneralINFO[109]).split(",")[floor(this._DummyList2[0])]), "{",
                        str(
                            floor(
                                Thingies("FriendBonusQTY", this._DummyList2[0], this._DummyList2[1])
                                * Thingies("FriendBonusXtraMulti", 0, 0) * 10
                            ) / 10
                        )
                    )
                    graphics.drawString(
                        this._DummyText,
                        round(799 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), round(185
                          + 34 * index2)
                    )
                    graphics.alpha = 0.7
                    graphics.setFont(getFont(109))
                    this._DummyText = "(Sent_by_" + this._DummyList2[2] + ")"
                    graphics.drawString(
                        this._DummyText,
                        round(799 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), round(200
                          + 34 * index2)
                    )
                    graphics.alpha = 1
                    graphics.setFont(getFont(734))
                    graphics.drawString("'", 919, round(188 + 34 * index2))
        if Thingies("FriendBonusSlots", 0, 0) > 4:
            graphics.setFont(getFont(734))
            if this._GeneralINFO[111] > 0:
                this._DummyText = "!"
            else:
                this._DummyText = "#"
            graphics.drawString(this._DummyText, 734, 315)
            if this._GeneralINFO[111] < floor((Thingies("FriendBonusSlots", 0, 0) - 1) / 4):
                this._DummyText = "@"
            else:
                this._DummyText = "$"
            graphics.drawString(this._DummyText, 851, 315)
            this._DummyText = ""
            for index3 in range(ceil(Thingies("FriendBonusSlots", 0, 0) / 4)):
                this._DummyText = if this._GeneralINFO[111] == index3 then this._DummyText
                  + "%" else this._DummyText
                  + "^"
            graphics.drawString(
                this._DummyText,
                round(799 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 315
            )
        graphics.drawString("]", 666, 357)
        graphics.drawString("]", 666, 391)
        graphics.drawString("]", 666, 425)
        if "0" != str(save.OptionsListAccount[477])
            and "" != str(save.OptionsListAccount[477]):
            this._DummyList = str(save.OptionsListAccount[477]).split(";")
            for index4 in range(floor(min(3, len(this._DummyList)))):
                this._DummyList2 = str(this._DummyList[index4]).split(",")
                graphics.setFont(fontorealz("FriendBonusLV", this._DummyList2[1]))
                this._DummyText = "+" + StringTools.replace(
                    str(str(this._GeneralINFO[109]).split(",")[floor(this._DummyList2[0])]), "{",
                    str(
                        floor(
                            Thingies("FriendBonusQTY", this._DummyList2[0], this._DummyList2[1])
                            * Thingies("FriendBonusXtraMulti", 0, 0) * 10
                        ) / 10
                    )
                )
                graphics.drawString(
                    this._DummyText,
                    round(771 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(361
                      + 34 * index4)
                )
                graphics.alpha = 0.7
                graphics.setFont(getFont(109))
                this._DummyText = "(Sent_by_" + this._DummyList2[2] + ")"
                graphics.drawString(
                    this._DummyText,
                    round(771 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(376
                      + 34 * index4)
                )
                graphics.alpha = 1
                graphics.setFont(getFont(734))
                graphics.drawString("[", 877, round(360 + 34 * index4))
    if save.OptionsList[12] == 0:
        this._CodexList = save.OptionsList[13]
        this._CodexListsETC = []
        this._CodexListsETC.push(this._GeneralINFO[11])
        this._CodexListsETC.push(this._GeneralINFO[12])
        this._CodexListsETC.push(this._GeneralINFO[13])
    elif save.OptionsList[12] == 5:
        this._CodexList = save.NonCloudsave[0]
        this._CodexListsETC = []
        this._CodexListsETC.push(this._GeneralINFO[68])
        this._CodexListsETC.push(this._GeneralINFO[69])
        this._CodexListsETC.push(this._GeneralINFO[70])
    this._UIinventory2[110].set_alpha(0)
    this._Ydraw = 143 - round(this._CodexList[3])
    this._dummytext = if this._CodexList[0] == 1 then "/" else "`"
    graphics.setFont(getFont(33))
    if save.OptionsList[12] == 0:
        this._dummyText3 = "Quests_In_Progress"
    else:
        this._dummyText3 = "Friends_[" + round(len(this._CodexListsETC[0])) + "\\"
    graphics.drawString(this._dummyText3 + this._dummytext, 409, 143)
    this._Ydraw += 24
    if this._CodexList[0] == 1:
        this._DummyList3 = []
        for i in range(len(save.QuestHelperMenu)):
            this._DummyList3.push(save.QuestHelperMenu[i][0])
        for i in range(len(this._CodexListsETC[0])):
            if this._Ydraw > 149 and this._Ydraw < 452 - 8 * save.OptionsList[12]:
                this._dummytext = str(this._CodexListsETC[0][i])
                if this._CodexList[2] == this._dummytext:
                    this._UIinventory2[110].set_alpha(1)
                    setYForImage(this._UIinventory2[110], round(max(158, min(this._Ydraw, 442)))
                      - 5)
                if this._Ydraw < 161 or this._Ydraw > 436 - 8 * save.OptionsList[12]:
                    graphics.alpha = if this._Ydraw < 161 then (100
                      - 9 * (161 - this._Ydraw))
                      / 100 else (100 - 6.5 * (this._Ydraw
                      - (436 - 8 * save.OptionsList[12])))
                      / 100
                    if this._CodexList[2] == this._dummytext:
                        this._UIinventory2[110].set_alpha(0.5)
                graphics.setFont(getFont(492))
                if save.OptionsList[12] == 0:
                    this._DummyList4 = CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)]
                    this._dummytext = str(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)][0])
                    if this._DummyList4[1] in CustomLists.RANDOlist[19]:
                        this._dummytext = "`" + this._dummytext
                    elif this._DummyList4[1] in CustomLists.RANDOlist[20]:
                        this._dummytext = '"' + this._dummytext
                    elif this._DummyList4[1] in CustomLists.RANDOlist[58]:
                        this._dummytext = "^" + this._dummytext
                    elif this._DummyList4[1] in CustomLists.RANDOlist[79]:
                        this._dummytext = "~" + this._dummytext
                    elif this._DummyList4[1] in CustomLists.RANDOlist[80]:
                        this._dummytext = ">" + this._dummytext
                    elif this._DummyList4[1] in CustomLists.RANDOlist[114]:
                        this._dummytext = "$" + this._dummytext
                    else:
                        this._dummytext = "}" + this._dummytext
                    if len(this._dummytext) > 32:
                        if "temp" == this._dummytext.charAt(32):
                            this._dummytext = this._dummytext.substring(0, 32)
                        this._dummytext = this._dummytext.substring(0, 33) + "..."
                    while graphics.font.getTextWidth(this._dummytext) / Engine.SCALE > 208:
                        this._dummytext = this._dummytext.substring(0, len(this._dummytext)
                          - 6) + "..."
                else:
                    this._dummytext = "*" + this._dummytext
                r = CustomMaps.MainQuests
                if str(this._DummyList4[1]) in CustomMaps.MainQuests
                    and this._DummyList4[3] in CustomMaps.MainQuests[str(this._DummyList4[1])][1]:
                    graphics.setFont(getFont(223))
                    this._dummytext = StringTools.replace(this._dummytext, this._dummytext.charAt(0), "`")
                graphics.drawString(
                    this._dummytext, 414,
                    round(max(158, min(this._Ydraw, 442 - 8 * save.OptionsList[12])))
                )
                graphics.alpha = 1
                if save.OptionsList[12] == 0
                    and save.Lv0[0] > 20
                    and save.DialogueDefGET[str(this._DummyList4[1])][1][floor(this._DummyList4[3])][8] in this._DummyList3:
                    graphics.setFont(getFont(360))
                    graphics.drawString(")", 402, round(max(158, min(this._Ydraw, 442
                      - 8 * save.OptionsList[12]))
                      - 3))
            this._Ydraw += 24
    this._dummytext = if this._CodexList[1] == 1 then "/" else "`"
    if this._Ydraw < 441 - 8 * save.OptionsList[12]:
        graphics.setFont(getFont(33))
        if save.OptionsList[12] == 0:
            this._dummyText3 = "Quests_Completed"
        else:
            this._dummyText3 = "Blocked_List"
        graphics.drawString(this._dummyText3
          + "temp[" + round(len(this._CodexListsETC[1]))
          + "\\" + this._dummytext, 409, max(this._Ydraw, 167))
        this._CodexListsETC[2][3] = max(this._Ydraw, 167)
        this._CodexListsETC[2][4] = graphics.font.getTextWidth("temp["
          + round(len(this._CodexListsETC[1]))
          + "\\") / Engine.SCALE
    else:
        this._CodexListsETC[2][3] = -100
    this._Ydraw += 24
    if this._CodexList[1] == 1:
        if save.OptionsList[12] == 0:
            this._dummynumber3 = 0
        else:
            this._dummynumber3 = 40
        for index5 in range(len(this._CodexListsETC[1])):
            if this._Ydraw > 170 and this._Ydraw < 452 - this._dummynumber3:
                this._dummytext = str(this._CodexListsETC[1][index5])
                if this._CodexList[2] == this._dummytext:
                    this._UIinventory2[110].set_alpha(1)
                    setYForImage(this._UIinventory2[110], round(max(182, min(this._Ydraw, 442 - this._dummynumber3)))
                      - 5)
                if this._Ydraw < 185 or this._Ydraw > 436 - this._dummynumber3:
                    graphics.alpha = 0.5
                    if this._CodexList[2] == this._dummytext:
                        this._UIinventory2[110].set_alpha(0.5)
                graphics.setFont(getFont(492))
                if save.OptionsList[12] == 0:
                    this._dummyText2 = str(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)][1])
                    this._dummytext = str(CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)][0])
                    if this._dummyText2 in CustomLists.RANDOlist[19]:
                        this._dummytext = "`" + this._dummytext
                    elif this._dummyText2 in CustomLists.RANDOlist[20]:
                        this._dummytext = '"' + this._dummytext
                    elif this._dummyText2 in CustomLists.RANDOlist[58]:
                        this._dummytext = "^" + this._dummytext
                    elif this._dummyText2 in CustomLists.RANDOlist[79]:
                        this._dummytext = "~" + this._dummytext
                    elif this._dummyText2 in CustomLists.RANDOlist[80]:
                        this._dummytext = ">" + this._dummytext
                    elif this._dummyText2 in CustomLists.RANDOlist[114]:
                        this._dummytext = "$" + this._dummytext
                    else:
                        this._dummytext = "}" + this._dummytext
                    if len(this._dummytext) > 32:
                        if "temp" == this._dummytext.charAt(32):
                            this._dummytext = this._dummytext.substring(0, 32)
                        this._dummytext = this._dummytext.substring(0, 33) + "..."
                    while graphics.font.getTextWidth(this._dummytext) / Engine.SCALE > 208:
                        this._dummytext = this._dummytext.substring(0, len(this._dummytext)
                          - 6) + "..."
                else:
                    this._dummytext = "*" + this._dummytext
                graphics.drawString(this._dummytext, 416, round(max(182, min(this._Ydraw, 442 - this._dummynumber3))))
                graphics.alpha = 1
            this._Ydraw += 24
    this._CodexListsETC[2][2] = this._Ydraw + round(this._CodexList[3]) - 300
    if this._CodexListsETC[2][2] != this._CodexListsETC[2][5]:
        if this._CodexListsETC[2][6] == 1:
            if this._CodexList[3] / (this._CodexListsETC[2][2] - 143) > 1:
                this._CodexListsETC[2][1] = 430
                this._CodexList[3] = floor(max(this._CodexListsETC[2][2] - 143, 0))
                setYForImage(this._UIinventory2[111], 430)
                this._CodexListsETC[2][6] = 0
        else:
            setYForImage(this._UIinventory2[111], 134
              + this._CodexList[3] / (this._CodexListsETC[2][2] - 143)
              * 296)
        this._CodexListsETC[2][5] = this._CodexListsETC[2][2]
    this._CodexList = []
    if save.OptionsList[12] == 0 and null != save.OptionsList[13][2]:
        this._dummytext = str(save.OptionsList[13][2])
        this._DummyList = CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(this._dummytext)]
        this._dummytext = str(this._DummyList[0])
        this._DummyList2 = this._dummytext.split("temp")
        this._DummyList3 = []
        for i in range(3):
            this._dummyText2 = ""
            while getFont(33).getTextWidth(str(this._dummyText2) + this._DummyList2[0]) / Engine.SCALE < 175 + 100 * floor(i / 2)
                and (this._dummyText2 += this._DummyList2[0] + "temp", this._DummyList2.splice(0, 1), len(this._DummyList2) != 0):
            if i == 2 and len(this._dummyText2) > 18:
                if "temp" == this._dummyText2.charAt(18):
                    this._dummyText2 = this._dummyText2.substring(0, 18)
                this._dummyText2 = this._dummyText2.substring(0, 19) + "..."
            this._DummyList3.push(this._dummyText2)
            if len(this._DummyList2) == 0:
                break
        for i in range(len(this._DummyList3)):
            graphics.setFont(getFont(33))
            graphics.drawString(str(this._DummyList3[i]), 666, 149
              - 7 * (len(this._DummyList3) - 1)
              + 15 * i)
        graphics.drawString("REQUIREMENTS;", 666, 234)
        graphics.drawString("REWARDS;", 666, 316)
        this._dummytext = str(this._DummyList[1])
        this._dummytext = "=@+@" + this._dummytext + "@+@="
        if getFont(75).getTextWidth(this._dummytext) / Engine.SCALE > 114:
            this._dummytext = str(this._DummyList[1])
        graphics.setFont(getFont(75))
        graphics.drawString(
            this._dummytext,
            round(887 - graphics.font.getTextWidth(this._dummytext)
              / Engine.SCALE / 2), 216
        )
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
        this._dummyText2 = str(this._DummyList[1])
        if save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][0] == 4:
            this._DummyList2 = save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][3]
            for index6 in range(len(this._DummyList2)):
                r = save.QuestStatus
                this._dummytext = ("*" + this._DummyList2[index6][0])
                  + "__" + r[str(save.OptionsList[13][2])][index6]
                  + "/" + this._DummyList2[index6][1]
                if Language() >= 0:
                    this._dummytext = StringTools.replace(
                        this._dummytext, "Defeat",
                        str(CustomLists.RandostuffLANG[floor(Language())][1])
                    )
                    if Language() >= 2:
                        graphics.setFont(LANGUAGEfont())
                        this._dummytext = StringTools.replace(this._dummytext, ";", ":")
                graphics.drawString(this._dummytext, 675, 255 + 17 * index6)
        elif save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][0] == 1:
            this._DummyList2 = save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][2]
            for index7 in range(len(this._DummyList2)):
                r = save.QuestComplete
                if r[str(save.OptionsList[13][2])] == 1:
                    this._dummyText3 = str(save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][3][index7])
                else:
                    r = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                    if str(this._DummyList2[index7]) in save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap:
                        this._dummyText3 = str(save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap[str(this._DummyList2[index7])])
                    else:
                        this._dummyText3 = "0"
                if Language() >= 0:
                    this._dummytext = "*" + CustomLists.RandostuffLANG[floor(Language())][0]
                      + StringTools.replace(str(save.ItemDefinitionsGET[str(this._DummyList2[index7])].displayName), "|", "temp")
                      + ";__" + this._dummyText3
                      + "/" + save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][3][index7]
                else:
                    this._dummytext = "*Collect_"
                      + StringTools.replace(str(save.ItemDefinitionsGET[str(this._DummyList2[index7])].displayName), "|", "temp")
                      + ";__" + this._dummyText3
                      + "/" + save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][3][index7]
                if Language() >= 2:
                    this._dummytext = StringTools.replace(this._dummytext, ";", ":")
                    this._dummytext = StringTools.replace(this._dummytext, "*", "・")
                graphics.drawString(this._dummytext, 675, 255 + 17 * index7)
        this._DummyList2 = save.DialogueDefGET[this._dummyText2][1][floor(this._DummyList[3])][7]
        s = round(len(this._DummyList2) / 2)
        for i in range(s):
            if "SmithingRecipes" in str(this._DummyList2[2 * i])
                or "TalentBook" in str(this._DummyList2[2 * i]):
                this._dummyText2 = "1"
            else:
                this._dummyText2 = str(round(this._DummyList2[2 * i + 1]))
            if "Experience" == str(this._DummyList2[2 * i]).substring(0, 10):
                this._dummyText2 = str(round(this._dummyText2
                  * ArbitraryCode("QuestEXP")))
                if str(this._DummyList2[2 * i]).substring(10, len(str(this._DummyList2[2 * i]))) > 0:
                    this._dummytext = "*" + this._dummyText2
                      + "temp" + CustomLists.SkillNames[floor(str(this._DummyList2[2
                      * i]).substring(10, len(str(this._DummyList2[2 * i])))
                      - 1)] + "_Exp"
                else:
                    this._dummytext = "*" + this._dummyText2 + "_Main_Exp"
            else:
                this._dummytext = "*" + this._dummyText2
                  + "temp" + StringTools.replace(str(save.ItemDefinitionsGET[str(this._DummyList2[2
                  * i])].displayName), "|", "temp")
                if "COIN" != str(this._DummyList2[2 * i]):
                    this._dummytext += '"'
            if Language() >= 2:
                this._dummytext = StringTools.replace(this._dummytext, "*", "^")
            graphics.drawString(this._dummytext, 675, 339 + 23 * i)
        if save.OptionsList[13][2] in CustomLists.QuestsToRECLAIM:
            r = save.QuestComplete
            if r[str(save.OptionsList[13][2])] == 1:
                graphics.setFont(getFont(6))
                graphics.drawString("~", 673, 417)
                if this._GeneralINFO[74] == 1:
                    graphics.setFont(getFont(75))
                    graphics.drawString("Item_Dropped_at_your_feet!", 749, 429)
        r = save.QuestComplete
        if r[str(save.OptionsList[13][2])] == 0 and save.NONdummies[1] > 0:
            graphics.setFont(getFont(75))
            this._DummyText = "Please_wait_" + save.NONdummies[1] + "s"
            graphics.drawString(
                this._DummyText,
                round(934 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE), 405
            )
```

**Uses:** `ArbitraryCode`, `LANGUAGEfont`, `Language`, `Thingies`, `Trigg`, `charAt`, `drawString`, `fontorealz`, `getTextWidth`, `indexOf`, `push`, `setFont`, `set_alpha`, `splice`, `split`, `substring`  
**Reads:** `CustomLists`, `CustomMaps`, `DialogueDefGET`, `ItemDefinitionsGET`, `Lv0`, `MenuType`, `NONdummies`, `NonCloudsave`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `QuestComplete`, `QuestHelperMenu`, `QuestStatus`  

### _event_STAMPS

**Inputs:** `e`

**Tables:** `BribeDescriptions[*][2]`, `BribeDescriptions[*][3]`, `StampDescriptions[*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 1 and save.MenuType2 == 14 and this._UIinventoryOn2[249] == 0:
        attachImageToActor(this._UIinventory2[249], this.actor, 228, 71, 1)
        this._UIinventoryOn2[249] = 1
        for t in range(5):
            if save.MenuType == t + 1:
                setFilterForImage(
                    save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton"
                      + (t + 1)),
                    createBrightnessFilter(20)
                )
            else:
                clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton"
                  + (t + 1)))
        for t in range(4):
            attachImageToActor(this._UIinventory2[252
              + t], this.actor, 75 * t + 65
              * floor(t / 3) + 238, 80, 1)
            this._UIinventoryOn2[252 + t] = 1
            if this._GeneralINFO[36] == t:
                clearFiltersForImage(this._UIinventory2[t + 252])
            else:
                setFilterForImage(
                    this._UIinventory2[t + 252],
                    createBrightnessFilter(-30)
                )
        if this._GeneralINFO[36] < 3:
            this._GeneralINFO[44] = 1
        else:
            this._GeneralINFO[44] = 2
            this._GeneralINFO[58] = 1
    if save.MenuType == 1 and save.MenuType2 == 14 and this._UIinventoryOn2[249] == 1:
        if this._GeneralINFO[36] >= 3:
            if this._GeneralINFO[56] != this._GeneralINFO[57]:
                this._GeneralINFO[58] = 1
                this._GeneralINFO[57] = this._GeneralINFO[56]
            if this._GeneralINFO[60] != this._GeneralINFO[61]:
                this._GeneralINFO[58] = 1
                this._GeneralINFO[61] = this._GeneralINFO[60]
        if this._GeneralINFO[36] != this._GeneralINFO[37]:
            if this._GeneralINFO[36] == 0:
                clearFiltersForImage(this._UIinventory2[252])
            else:
                setFilterForImage(
                    this._UIinventory2[252],
                    createBrightnessFilter(-30)
                )
            if this._GeneralINFO[36] == 1:
                clearFiltersForImage(this._UIinventory2[253])
            else:
                setFilterForImage(
                    this._UIinventory2[253],
                    createBrightnessFilter(-30)
                )
            if this._GeneralINFO[36] == 2:
                clearFiltersForImage(this._UIinventory2[254])
            else:
                setFilterForImage(
                    this._UIinventory2[254],
                    createBrightnessFilter(-30)
                )
            if this._GeneralINFO[36] == 3:
                clearFiltersForImage(this._UIinventory2[255])
            else:
                setFilterForImage(
                    this._UIinventory2[255],
                    createBrightnessFilter(-30)
                )
            this._GeneralINFO[37] = this._GeneralINFO[36]
            if this._GeneralINFO[36] < 3:
                if this._UIinventoryOn2[251] == 1:
                    removeImage(this._UIinventory2[251])
                    this._UIinventoryOn2[251] = 0
                for index in range(len(this._UIinventory2[271])):
                    this._dummynumber = index
                    for index2 in range(len(this._UIinventory2[271][floor(this._dummynumber)])):
                        if this._UIinventoryOn2[271][floor(this._dummynumber)][index2] == 1:
                            removeImage(this._UIinventory2[271][floor(this._dummynumber)][index2])
                            this._UIinventoryOn2[271][floor(this._dummynumber)][index2] = 0
                this._GeneralINFO[44] = 1
            else:
                for t in range(len(this._UIinventory2[270])):
                    if this._UIinventoryOn2[270][t] == 1:
                        removeImage(this._UIinventory2[270][t])
                        this._UIinventoryOn2[270][t] = 0
                if this._UIinventoryOn2[250] == 1:
                    removeImage(this._UIinventory2[250])
                    this._UIinventoryOn2[250] = 0
                for t in range(14):
                    if this._UIinventoryOn2[256 + t] == 1:
                        removeImage(this._UIinventory2[256 + t])
                        this._UIinventoryOn2[256 + t] = 0
                this._GeneralINFO[58] = 1
                this._GeneralINFO[44] = 2
        if this._GeneralINFO[42] != this._GeneralINFO[43]:
            this._GeneralINFO[43] = this._GeneralINFO[42]
            if this._UIinventoryOn2[250] == 1:
                removeImage(this._UIinventory2[250])
                this._UIinventoryOn2[250] = 0
            for index3 in range(len(this._UIinventory2[270])):
                if this._UIinventoryOn2[270][index3] == 1:
                    removeImage(this._UIinventory2[270][index3])
                    this._UIinventoryOn2[270][index3] = 0
            if this._GeneralINFO[36] < 3:
                this._GeneralINFO[44] = 1
        if this._GeneralINFO[45] == 1:
            this._GeneralINFO[41] = min(333, max(getMouseY() - 13, 135))
            setYForImage(this._UIinventory2[256], this._GeneralINFO[41])
            this._GeneralINFO[42] = floor((this._GeneralINFO[41] - 135)
              / (199 / (1 + ceil((len(CustomLists.StampDescriptions[floor(this._GeneralINFO[36])]) - 12) / 4))))
        if this._GeneralINFO[59] == 1:
            this._GeneralINFO[55] = min(387, max(getMouseY() - 13, 135))
            setYForImage(this._UIinventory2[271][3][0], this._GeneralINFO[55])
            this._GeneralINFO[56] = floor((this._GeneralINFO[55] - 135)
              / (253 / (1 + ceil(max(len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]) - 3, 0)))))
    if save.MenuType2 == 0 and this._UIinventoryOn2[249] == 1:
        for t in range(21):
            if this._UIinventoryOn2[249 + t] == 1:
                removeImage(this._UIinventory2[249 + t])
                this._UIinventoryOn2[249 + t] = 0
        for t in range(len(this._UIinventory2[270])):
            if this._UIinventoryOn2[270][t] == 1:
                removeImage(this._UIinventory2[270][t])
                this._UIinventoryOn2[270][t] = 0
        for t in range(len(this._UIinventory2[271])):
            this._dummynumber = t
            for index4 in range(len(this._UIinventory2[271][floor(this._dummynumber)])):
                if this._UIinventoryOn2[271][floor(this._dummynumber)][index4] == 1:
                    removeImage(this._UIinventory2[271][floor(this._dummynumber)][index4])
                    this._UIinventoryOn2[271][floor(this._dummynumber)][index4] = 0
    if this._GeneralINFO[44] == 1:
        this._GeneralINFO[44] = 0
        attachImageToActor(this._UIinventory2[250], this.actor, 228, 135, 1)
        this._UIinventoryOn2[250] = 1
        for index5 in range(12):
            if this._UIinventoryOn2[257 + index5] == 1:
                removeImage(this._UIinventory2[257 + index5])
            if index5 + 1 + 4 * this._GeneralINFO[42] <= len(CustomLists.StampDescriptions[floor(this._GeneralINFO[36])])
                and save.StampLevelMAX[floor(this._GeneralINFO[36])][round(index5 + 4 * this._GeneralINFO[42])] > 0:
                this._UIinventory2[257 + index5] = addImgInst("Stamp"
                  + this._GeneralINFO[46][floor(this._GeneralINFO[36])]
                  + round(index5 + 1 + 4 * this._GeneralINFO[42])
                  + ".png")
            else:
                this._UIinventory2[257 + index5] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory2[257
              + index5], this.actor, 250
              + 76 * (index5 - 4 * floor(index5 / 4)), 141
              + 68 * floor(index5 / 4), 1)
            this._UIinventoryOn2[257 + index5] = 1
        attachImageToActor(this._UIinventory2[256], this.actor, 565, floor(this._GeneralINFO[41]), 1)
        this._UIinventoryOn2[256] = 1
        if this._UIinventoryOn2[270][0] == 1:
            removeImage(this._UIinventory2[270][0])
            this._UIinventoryOn2[270][0] = 0
        if this._UIinventoryOn2[270][1] == 1:
            removeImage(this._UIinventory2[270][1])
            this._UIinventoryOn2[270][1] = 0
        if this._UIinventoryOn2[269] == 1:
            removeImage(this._UIinventory2[269])
            this._UIinventoryOn2[269] = 0
        if this._GeneralINFO[38] != -1:
            this._UIinventory2[270][0] = addImgInst("Shadow.png")
            save.DummyText2 = str(StampCostss(floor(this._GeneralINFO[38]
              / 1000), this._GeneralINFO[38]
              - 1000 * floor(this._GeneralINFO[38]
              / 1000))[0])
            if "Money" != save.DummyText2:
                this._UIinventory2[270][1] = addImgInst(save.DummyText2 + "_x1.png")
            else:
                this._UIinventory2[270][1] = addImgInst("Blank.png")
        else:
            this._UIinventory2[270][0] = addImgInst("Blank.png")
            this._UIinventory2[270][1] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory2[270][0], this.actor, 250, 371, 1)
        this._UIinventoryOn2[270][0] = 1
        attachImageToActor(this._UIinventory2[270][1], this.actor, 378, 414, 1)
        this._UIinventoryOn2[270][1] = 1
        attachImageToActor(this._UIinventory2[269], this.actor, 248, 363, 1)
        this._UIinventoryOn2[269] = 1
    if this._GeneralINFO[44] == 2:
        this._GeneralINFO[44] = 0
        attachImageToActor(this._UIinventory2[251], this.actor, 228, 135, 1)
        this._UIinventoryOn2[251] = 1
    if this._GeneralINFO[58] != 0:
        this._DummyList2 = []
        this._DummyList2.push([])
        this._DummyList2.push([])
        for t in range(len(save.BribeStatus)):
            if not (save.BribeStatus[t] != 0 and save.BribeStatus[t] != 1):
                this._DummyList2[round(save.BribeStatus[t])].push(t)
        this._GeneralINFO[52] = this._DummyList2
        if this._GeneralINFO[58] == 1:
            for t in range(3):
                if this._UIinventoryOn2[271][4][t] == 1:
                    removeImage(this._UIinventory2[271][4][t])
                    this._UIinventoryOn2[271][4][t] = 0
                if t + this._GeneralINFO[56] < len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]):
                    attachImageToActor(this._UIinventory2[271][4][t], this.actor, 243, 148
                      + 86 * t, 1)
                    this._UIinventoryOn2[271][4][t] = 1
            if this._UIinventoryOn2[271][6][0] == 0:
                attachImageToActor(this._UIinventory2[271][6][0], this.actor, 574, 148, 1)
                this._UIinventoryOn2[271][6][0] = 1
            if this._UIinventoryOn2[271][3][0] == 0:
                attachImageToActor(this._UIinventory2[271][3][0], this.actor, 565, 135, 1)
                this._UIinventoryOn2[271][3][0] = 1
            if this._UIinventoryOn2[271][5][0] == 0:
                attachImageToActor(this._UIinventory2[271][5][0], this.actor, 349, 414, 1)
                this._UIinventoryOn2[271][5][0] = 1
            if this._UIinventoryOn2[271][1][0] != 0:
                removeImage(this._UIinventory2[271][1][0])
                this._UIinventory2[271][1][0] = addImgInst("BribeEye"
                  + this._GeneralINFO[53] + ".png")
            attachImageToActor(this._UIinventory2[271][1][0], this.actor, 544, 421, 1)
            this._UIinventoryOn2[271][1][0] = 1
            for t in range(3):
                if this._UIinventoryOn2[271][2][t] == 1:
                    removeImage(this._UIinventory2[271][2][t])
                    this._UIinventoryOn2[271][2][t] = 0
                if this._GeneralINFO[53] == 1
                    and t + this._GeneralINFO[56] < len(this._GeneralINFO[52][1]):
                    attachImageToActor(this._UIinventory2[271][2][t], this.actor, 414, 150
                      + 86 * t, 1)
                    this._UIinventoryOn2[271][2][t] = 1
            for t in range(3):
                if this._UIinventoryOn2[271][0][t] == 1:
                    removeImage(this._UIinventory2[271][0][t])
                    this._UIinventoryOn2[271][0][t] = 0
                if t + this._GeneralINFO[56] < len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]):
                    this._UIinventory2[271][0][t] = addImgInst("BribeO"
                      + CustomLists.BribeDescriptions[floor(this._GeneralINFO[52][floor(this._GeneralINFO[53])][floor(t
                      + this._GeneralINFO[56])])][3]
                      + ".png")
                    attachImageToActor(this._UIinventory2[271][0][t], this.actor, 245, 150
                      + 86 * t, 1)
                    this._UIinventoryOn2[271][0][t] = 1
            if this._GeneralINFO[58] == 1 or this._GeneralINFO[58] == 2:
                if this._UIinventoryOn2[271][5][0] == 1:
                    removeImage(this._UIinventory2[271][5][0])
                    if this._GeneralINFO[60] == -1:
                        this._UIinventory2[271][5][0] = if len(this._GeneralINFO[52][0]) > 0
                            then addImgInst("BribeBase1.png")
                            else addImgInst("BribeBase4.png")
                    elif save.Money >= CustomLists.BribeDescriptions[floor(this._GeneralINFO[60])][2]:
                        this._UIinventory2[271][5][0] = addImgInst("BribeBase2.png")
                    else:
                        this._UIinventory2[271][5][0] = addImgInst("BribeBase3.png")
                    attachImageToActor(this._UIinventory2[271][5][0], this.actor, 349, 414, 1)
                    if this._GeneralINFO[53] == 1:
                        this._UIinventory2[271][5][0].set_alpha(0)
                    else:
                        this._UIinventory2[271][5][0].set_alpha(1)
                for index6 in range(3):
                    if this._GeneralINFO[52][floor(this._GeneralINFO[53])].indexOf(this._GeneralINFO[60]) == index6 + this._GeneralINFO[56]
                        and this._GeneralINFO[53] == 0:
                        setFilterForImage(
                            this._UIinventory2[271][0][index6],
                            createBrightnessFilter(10)
                        )
                        setFilterForImage(
                            this._UIinventory2[271][4][index6],
                            createBrightnessFilter(10)
                        )
                    else:
                        clearFiltersForImage(this._UIinventory2[271][0][index6])
                        clearFiltersForImage(this._UIinventory2[271][4][index6])
        this._GeneralINFO[58] = 0
```

**Uses:** `StampCostss`, `addImgInst`, `getValue`, `indexOf`, `push`, `set_alpha`  
**Reads:** `BribeStatus`, `CustomLists`, `DummyText2`, `MenuType`, `MenuType2`, `Money`, `PixelHelperActor`, `StampLevelMAX`  

### _event_STAMPS2

**Tables:** `BribeDescriptions[*]`, `BribeDescriptions[*][2]`, `BribeDescriptions[*][4]`, `BribeDescriptions[*][5]`

```python
BribeDescriptions_entry = CustomLists.BribeDescriptions[floor(this._GeneralINFO[60])][2]
if this.wrapper.enabled:
    if this._GeneralINFO[45] == 0
        and this._GeneralINFO[59] == 0
        and save.MenuType == 1
        and save.MenuType2 == 14
        and this._UIinventoryOn2[249] == 1:
        if getMouseX() > 238
            and getMouseX() < 596
            and getMouseY() > 80
            and getMouseY() < 122:
            this._dummynumber2 = min(3, floor((getMouseX() - 238) / 75))
            this._GeneralINFO[36] = this._dummynumber2
            this._GeneralINFO[41] = 135
            this._GeneralINFO[42] = 0
            PlaySound("aTabSel")
        if this._GeneralINFO[36] != 3:
            if getMouseX() > 250
                and getMouseX() < 549
                and getMouseY() > 135
                and getMouseY() < 345:
                this._dummynumber2 = round(
                    1000 * this._GeneralINFO[36]
                    + floor((getMouseX() - 250) / 76)
                    + 4 * floor((getMouseY() - 135) / 68) + 4 * this._GeneralINFO[42]
                )
                if save.StampLevelMAX[floor(this._dummynumber2 / 1000)][floor(this._dummynumber2 - 1000 * floor(this._dummynumber2 / 1000))] > 0:
                    if this._GeneralINFO[38] == this._dummynumber2:
                        this._GeneralINFO[38] = -1
                        if this._UIinventoryOn2[269] == 1:
                            removeImage(this._UIinventory2[269])
                            this._UIinventoryOn2[269] = 0
                        this._UIinventory2[269] = addImgInst("Blank.png")
                    else:
                        this._GeneralINFO[38] = this._dummynumber2
                        if this._UIinventoryOn2[269] == 1:
                            removeImage(this._UIinventory2[269])
                            this._UIinventoryOn2[269] = 0
                        this._UIinventory2[269] = addImgInst("Stamp"
                          + this._GeneralINFO[46][floor(this._GeneralINFO[36])]
                          + (this._dummynumber2 - 1000
                          * round(this._dummynumber2 / 1000)
                          + 1) + ".png")
                        GrowImgInstREAL(this._UIinventory2[269], 1, 1, 1, "OriginCentered")
                        PlaySound("aStampSel")
                    if this._UIinventoryOn2[270][0] == 1:
                        removeImage(this._UIinventory2[270][0])
                        this._UIinventoryOn2[270][0] = 0
                    if this._GeneralINFO[38] != -1:
                        this._UIinventory2[270][0] = addImgInst("Shadow.png")
                        save.DummyText2 = str(StampCostss(floor(this._GeneralINFO[38]
                          / 1000), this._GeneralINFO[38]
                          - 1000 * floor(this._GeneralINFO[38]
                          / 1000))[0])
                    else:
                        this._UIinventory2[270][0] = addImgInst("Blank.png")
                    attachImageToActor(this._UIinventory2[270][0], this.actor, 250, 371, 1)
                    this._UIinventoryOn2[270][0] = 1
                    attachImageToActor(this._UIinventory2[269], this.actor, 248, 363, 1)
                    this._UIinventoryOn2[269] = 1
                    this._GeneralINFO[44] = 3
            elif getMouseX() > 498
                and getMouseX() < 600
                and getMouseY() > 404
                and getMouseY() < 457:
                if this._GeneralINFO[38] != -1:
                    if "Money" == StampCostss(floor(this._GeneralINFO[38] / 1000), this._GeneralINFO[38] - 1000 * floor(this._GeneralINFO[38] / 1000))[0]
                        and save.Money >= StampCostss(floor(this._GeneralINFO[38] / 1000), this._GeneralINFO[38] - 1000 * floor(this._GeneralINFO[38] / 1000))[1]:
                        save.Money -= StampCostss(floor(this._GeneralINFO[38]
                          / 1000), this._GeneralINFO[38]
                          - 1000 * floor(this._GeneralINFO[38]
                          / 1000))[1]
                        save.StampLevel[floor(this._GeneralINFO[38]
                          / 1000)][floor(this._GeneralINFO[38]
                          - 1000 * floor(this._GeneralINFO[38]
                          / 1000))] = round(1 + save.StampLevel[floor(this._GeneralINFO[38]
                          / 1000)][floor(this._GeneralINFO[38]
                          - 1000 * floor(this._GeneralINFO[38] / 1000))])
                        this._GeneralINFO[44] = 3
                        e = cache.DNSM
                        e.StampBonuses_Map_Of_Val = new StringMap()
                        AdjustImgInst("width", this._UIinventory2[269], 150)
                        AdjustImgInst("height", this._UIinventory2[269], 65)
                        GrowImgInstREAL(this._UIinventory2[269], 100, 100, 0.9, "Bounce Out")
                        save.DummyPixelType = 10
                        save.DummyNumber = 20 + randomInt(-6, 22)
                        createRecycledActor(
                            getActorType(38), 280
                              + randomInt(-15, 15), 395
                              + randomInt(-15, 15), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = 20 + randomInt(-6, 22)
                        createRecycledActor(
                            getActorType(38), 280
                              + randomInt(-15, 15), 395
                              + randomInt(-15, 15), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = 20 + randomInt(-6, 22)
                        createRecycledActor(
                            getActorType(38), 280
                              + randomInt(-15, 15), 395
                              + randomInt(-15, 15), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = 20 + randomInt(-6, 22)
                        createRecycledActor(
                            getActorType(38), 280
                              + randomInt(-15, 15), 395
                              + randomInt(-15, 15), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = 20 + randomInt(-6, 22)
                        createRecycledActor(
                            getActorType(38), 280
                              + randomInt(-15, 15), 395
                              + randomInt(-15, 15), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = 20 + randomInt(-6, 22)
                        createRecycledActor(
                            getActorType(38), 280
                              + randomInt(-15, 15), 395
                              + randomInt(-15, 15), 0
                        )
                        PlaySound("aBlingS")
                    else:
                        save.DummyText2 = str(StampCostss(floor(this._GeneralINFO[38]
                          / 1000), this._GeneralINFO[38]
                          - 1000 * floor(this._GeneralINFO[38]
                          / 1000))[0])
                        save.DummyNumber4 = StampCostss(floor(this._GeneralINFO[38]
                          / 1000), this._GeneralINFO[38]
                          - 1000 * floor(this._GeneralINFO[38]
                          / 1000))[1]
                        e = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                        t = save.DummyText2
                        if e[t] >= save.DummyNumber4:
                            save.StampLevelMAX[floor(this._GeneralINFO[38]
                              / 1000)][floor(this._GeneralINFO[38]
                              - 1000 * floor(this._GeneralINFO[38]
                              / 1000))] = StampDetails(this._GeneralINFO[38])[4]
                              + save.StampLevelMAX[floor(this._GeneralINFO[38]
                              / 1000)][floor(this._GeneralINFO[38]
                              - 1000 * floor(this._GeneralINFO[38]
                              / 1000))]
                            for index in range(floor(save.InventorySlotsOwned)):
                                if not (save.DummyNumber4 > 0):
                                    break
                                if save.InventoryOrder[index] == save.DummyText2:
                                    save.DummyNumber3 = save.DummyNumber4
                                    save.DummyNumber4 -= min(
                                        save.ItemQuantity[index],
                                        save.DummyNumber3
                                    )
                                    e = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                                    t = save.DummyText2
                                    temp = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                                    e[t] = temp[save.DummyText2]
                                      - min(save.ItemQuantity[index], save.DummyNumber3)
                                    save.ItemQuantity[index] = round(save.ItemQuantity[index]
                                      - min(save.ItemQuantity[index], save.DummyNumber3))
                                    if save.ItemQuantity[index] <= 0:
                                        save.ItemQuantity[index] = 0
                                        save.InventoryOrder[index] = "Blank"
                            save.OptionsListAccount[134 = Days since Hydrogen atom upgrade] = 0
                            save.OptionsListAccount[154 = Gilded stamps owned] = max(round(save.OptionsListAccount[154 = Gilded stamps owned]
                              - 1), 0)
                            AdjustImgInst("width", this._UIinventory2[269], 160)
                            AdjustImgInst("height", this._UIinventory2[269], 67)
                            GrowImgInstREAL(this._UIinventory2[269], 100, 100, 1.6, "Bounce Out")
                            save.DummyPixelType = 10
                            save.DummyNumber = 120 + randomInt(-13, 18)
                            createRecycledActor(
                                getActorType(38), 280
                                  + randomInt(-15, 15), 395
                                  + randomInt(-15, 15), 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = 120 + randomInt(-13, 18)
                            createRecycledActor(
                                getActorType(38), 280
                                  + randomInt(-15, 15), 395
                                  + randomInt(-15, 15), 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = 120 + randomInt(-13, 18)
                            createRecycledActor(
                                getActorType(38), 280
                                  + randomInt(-15, 15), 395
                                  + randomInt(-15, 15), 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = 120 + randomInt(-13, 18)
                            createRecycledActor(
                                getActorType(38), 280
                                  + randomInt(-15, 15), 395
                                  + randomInt(-15, 15), 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = 120 + randomInt(-13, 18)
                            createRecycledActor(
                                getActorType(38), 280
                                  + randomInt(-15, 15), 395
                                  + randomInt(-15, 15), 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = 120 + randomInt(-13, 18)
                            createRecycledActor(
                                getActorType(38), 280
                                  + randomInt(-15, 15), 395
                                  + randomInt(-15, 15), 0
                            )
                            PlaySound("aBling")
                        this._GeneralINFO[44] = 3
            elif IsXYmouseWithinBounds(155, 216, 60, 93) == 1:
                if this._GeneralINFO[38] != -1
                    and save.Number2Letter[floor(this._GeneralINFO[38] / 1000)] + str(round(this._GeneralINFO[38] - 1000 * floor(this._GeneralINFO[38] / 1000))) not in save.Compass[4]
                    and Windwalker("StampDoublersLeft", 0, 0) >= 1:
                    save.Compass[4].push(save.Number2Letter[floor(this._GeneralINFO[38]
                      / 1000)] + str(round(this._GeneralINFO[38]
                      - 1000 * floor(this._GeneralINFO[38] / 1000))))
                    e = cache.DNSM
                    e.StampBonuses_Map_Of_Val = new StringMap()
                    PlaySound("aBlingS")
            elif IsXYmouseWithinBounds(127, 214, 255, 293) == 1
                and this._GeneralINFO[38] != -1
                and (save.CurrentMap % 50 == 0 or Companions(2 = Dedotated Ram) == 1 or Companions(30 = Mr Pig) == 1)
                and Dungon() == -1:
                save.MenuType = 1
                save.DummyText2 = str(StampCostss(floor(this._GeneralINFO[38]
                  / 1000), this._GeneralINFO[38]
                  - 1000 * floor(this._GeneralINFO[38]
                  / 1000))[0])
                for index2 in range(len(save.ChestOrder)):
                    if save.DummyText2 == save.ChestOrder[index2]:
                        save.OptionsList[3] = floor(index2 / 24)
                        break
                save.MenuType2 = 6
            if this._GeneralINFO[44] == 3:
                this._GeneralINFO[44] = 0
                if this._GeneralINFO[38] != -1:
                    save.DummyText2 = str(StampCostss(floor(this._GeneralINFO[38]
                      / 1000), this._GeneralINFO[38]
                      - 1000 * floor(this._GeneralINFO[38]
                      / 1000))[0])
                    if this._UIinventoryOn2[270][1] == 1:
                        removeImage(this._UIinventory2[270][1])
                        this._UIinventoryOn2[270][1] = 0
                    if "Money" != save.DummyText2:
                        this._UIinventory2[270][1] = addImgInst(save.DummyText2
                          + "_x1.png")
                    else:
                        this._UIinventory2[270][1] = addImgInst("Blank.png")
                    attachImageToActor(this._UIinventory2[270][1], this.actor, 378, 414, 1)
                    this._UIinventoryOn2[270][1] = 1
                else:
                    if this._UIinventoryOn2[270][0] == 1:
                        removeImage(this._UIinventory2[270][0])
                        this._UIinventoryOn2[270][0] = 0
                    if this._UIinventoryOn2[270][1] == 1:
                        removeImage(this._UIinventory2[270][1])
                        this._UIinventoryOn2[270][1] = 0
        elif getMouseX() > 243
            and getMouseX() < 561
            and getMouseY() > 148
            and getMouseY() < 403:
            if this._GeneralINFO[53] == 0:
                this._dummynumber2 = floor((getMouseY() - 148)
                  / 86 + this._GeneralINFO[56])
                if this._dummynumber2 < len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]):
                    if this._GeneralINFO[60] != this._GeneralINFO[52][floor(this._GeneralINFO[53])][floor(this._dummynumber2)]:
                        this._GeneralINFO[60] = this._GeneralINFO[52][floor(this._GeneralINFO[53])][floor(this._dummynumber2)]
                    else:
                        this._GeneralINFO[60] = -1
        elif getMouseX() > 527
            and getMouseX() < 597
            and getMouseY() > 414
            and getMouseY() < 457:
            if this._GeneralINFO[53] == 0:
                this._GeneralINFO[60] = -1
                this._GeneralINFO[53] = 1
            else:
                this._GeneralINFO[60] = -1
                this._GeneralINFO[53] = 0
            this._GeneralINFO[55] = 135
            setYForImage(this._UIinventory2[271][3][0], this._GeneralINFO[55])
            this._GeneralINFO[56] = 0
            this._GeneralINFO[57] = 0
            this._GeneralINFO[58] = 1
        elif getMouseX() > 345
            and getMouseX() < 477
            and getMouseY() > 411
            and getMouseY() < 456
            and this._GeneralINFO[53] != 1
            and this._GeneralINFO[60] != -1
            and save.Money >= BribeDescriptions_entry
            and (save.OptionsListAccount[165] == 1 and this._GeneralINFO[60] == 26 or Ninja("EmporiumBonus", 36, 0) == 1 and this._GeneralINFO[60] == 33 or BribeDescriptions_entry != 99999999):
            save.Money -= BribeDescriptions_entry
            this._DummyList2 = CustomLists.BribeDescriptions[floor(this._GeneralINFO[60])]
            this._DummyList3 = str(this._DummyList2[5]).split("&")
            if "BribeExpansion" == this._DummyList2[4]:
                for index3 in range(floor(this._DummyList3[1])):
                    save.BribeStatus[floor(index3 + this._DummyList3[0])] = 0
            save.BribeStatus[floor(this._GeneralINFO[60])] = 1
            this._GeneralINFO[58] = 1
            this._GeneralINFO[60] = -1
            save.PopupType = 3
            createRecycledActor(
                getActorType(40), 371, 394, 0
            )
    this._GeneralINFO[45] = 0
    this._GeneralINFO[59] = 0
    this._GeneralINFO[81] = 1
```

**Uses:** `AdjustImgInst`, `Companions`, `Dungon`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Ninja`, `PlaySound`, `StampCostss`, `StampDetails`, `Windwalker`, `addImgInst`, `push`, `split`  
**Reads:** `BribeStatus`, `ChestOrder`, `Compass`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyPixelType`, `DummyText2`, `InventoryOrder`, `InventorySlotsOwned`, `ItemQuantity`, `MenuType`, `MenuType2`, `Money`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `StampLevel`, `StampLevelMAX`  

### _event_STAMPS3

**Inputs:** `graphics`, `t`, `i`

**Tables:** `BribeDescriptions[*][0]`, `BribeDescriptions[*][1]`, `BribeDescriptions[*][2]`, `CardBonusDesc[*][*]`, `CoinStrings[*]`, `EquipmentBonusMISC[*][*]`, `StampDescriptions[*][*]`

```python
_GeneralINFO_value = this._GeneralINFO[38] - 1000 * _GeneralINFO_value2
_GeneralINFO_value2 = floor(this._GeneralINFO[38] / 1000)
StampLevel_entry2 = round(save.StampLevel[floor(this._DummyNumber6
  / 1000)][floor(this._DummyNumber6
  - 1000 * floor(this._DummyNumber6 / 1000))])
StampLevel_entry = save.StampLevel[_GeneralINFO_value2][floor(_GeneralINFO_value)]
if this.wrapper.enabled
    and save.MenuType == 1
    and save.MenuType2 == 14
    and this._UIinventoryOn2[249] == 1:
    if this._GeneralINFO[36] < 3:
        for s in range(12):
            this._DummyNumber6 = round(1000
              * this._GeneralINFO[36] + (s + 4 * this._GeneralINFO[42]))
            if save.StampLevelMAX[floor(this._DummyNumber6 / 1000)][floor(this._DummyNumber6 - 1000 * floor(this._DummyNumber6 / 1000))] > 0:
                this._dummynumber = 240 + 76 * (s - 4 * floor(s / 4))
                this._dummynumber2 = 180 + 68 * floor(s / 4)
                graphics.setFont(getFont(95))
                if save.Number2Letter[floor(this._DummyNumber6 / 1000)] + str(round(this._DummyNumber6 - 1000 * floor(this._DummyNumber6 / 1000))) in save.Compass[4]:
                    graphics.drawString("蒲", round(this._dummynumber
                      + 3), round(this._dummynumber2
                      + -38))
                this._DummyNumber4 = StampLevel_entry2
                  / max(1, StampDetails(round(this._DummyNumber6))[4])
                if this._DummyNumber4 > 0.5:
                    this._DummyNumber4 = 1 + this._DummyNumber4 / 3
                if this._DummyNumber4 > 3.99:
                    graphics.setFont(getFont(108))
                    this._dummynumber2 += 2
                elif this._DummyNumber4 > 2.99:
                    graphics.setFont(getFont(652))
                elif this._DummyNumber4 > 1.99:
                    graphics.setFont(getFont(651))
                elif this._DummyNumber4 > 0.99:
                    graphics.setFont(getFont(650))
                else:
                    graphics.setFont(getFont(95))
                graphics.alpha = 0
                graphics.drawString("~", round(this._dummynumber
                  + 28), round(this._dummynumber2
                  + 12))
                graphics.alpha = 1
                this._DummyText = "誠" + StampLevel_entry2
                graphics.drawString(
                    this._DummyText,
                    round(this._dummynumber
                      + (64 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2)), round(this._dummynumber2
                      + 16)
                )
                graphics.setFont(getFont(95))
                this._DummyText = ""
                if round(save.StampLevelMAX[floor(this._DummyNumber6 / 1000)][floor(this._DummyNumber6 - 1000 * floor(this._DummyNumber6 / 1000))]) == StampLevel_entry2:
                    i = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                    if i[str(StampCostss(floor(this._DummyNumber6 / 1000), this._DummyNumber6 - 1000 * floor(this._DummyNumber6 / 1000))[0])] >= StampCostss(floor(this._DummyNumber6 / 1000), this._DummyNumber6 - 1000 * floor(this._DummyNumber6 / 1000))[1]:
                        this._DummyText = "£"
                elif save.Money >= StampCostss(floor(this._DummyNumber6 / 1000), this._DummyNumber6 - 1000 * floor(this._DummyNumber6 / 1000))[1]:
                    this._DummyText = "₣"
                else:
                    this._DummyText = "€"
                graphics.drawString(this._DummyText, round(this._dummynumber
                  + 62), round(this._dummynumber2
                  + -32))
        if save.Atoms[0] > 0.5:
            graphics.setFont(getFont(6))
            graphics.drawString("Z", 77, 94)
            graphics.setFont(getFont(109))
            this._DummyText = round(100
              * (1 - max(0.1, 1 - AtomCollider("AtomBonuses", 0, 0) / 100)))
              + "%_cost_reduction"
            graphics.drawString(
                this._DummyText,
                round(149 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 136
            )
        if save.Rift[0] > 24:
            graphics.setFont(getFont(6))
            graphics.drawString("Y", 77, 161)
            graphics.setFont(getFont(336))
            this._DummyText = str(save.OptionsListAccount[154 = Gilded stamps owned])
            graphics.drawString(
                this._DummyText,
                round(166 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 195
            )
        if Windwalker("StampDoublersLeft", 999, 0) > 0:
            graphics.setFont(getFont(6))
            graphics.drawString("蒙", 77, 23)
            if Windwalker("StampDoublersLeft", 0, 0) < 1 or this._GeneralINFO[38] == -1:
                graphics.drawString("蒂", 168, 70)
            graphics.setFont(getFont(336))
            this._DummyText = StringTools.replace(
                str(NotateNumber(1 + Windwalker("StampDoubler", 0, 0)
                  / 100, "MultiplierInfo")), "#", "x"
            )
            graphics.drawString(
                this._DummyText,
                round(168 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 44
            )
            graphics.setFont(getFont(223))
            this._DummyText = Windwalker("StampDoublersLeft", 0, 0) + "_left"
            graphics.drawString(
                this._DummyText,
                round(123 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 73
            )
        if this._GeneralINFO[38] != -1:
            graphics.setFont(getFont(6))
            if StampLevel_entry == save.StampLevelMAX[_GeneralINFO_value2][floor(_GeneralINFO_value)]:
                i = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                if i[str(StampCostss(_GeneralINFO_value2, _GeneralINFO_value)[0])] >= StampCostss(_GeneralINFO_value2, _GeneralINFO_value)[1]:
                    graphics.drawString("&", 508, 410)
                else:
                    graphics.drawString("$", 508, 410)
                    if not (save.CurrentMap % 50 != 0
                        and Companions(2 = Dedotated Ram) != 1
                        and Companions(30 = Mr Pig) != 1):
                        graphics.drawString("T", 77, 228)
            elif save.Money >= StampCostss(_GeneralINFO_value2, _GeneralINFO_value)[1]:
                graphics.drawString("^", 508, 410)
            else:
                graphics.drawString("%", 508, 410)
            graphics.setFont(getFont(109))
            save.DummyText = str(CustomLists.StampDescriptions[_GeneralINFO_value2][floor(_GeneralINFO_value)])
            this._dummynumber2 = ArbitraryCode5Inputs(
                str(StampDetails(this._GeneralINFO[38])[1]),
                StampDetails(this._GeneralINFO[38])[2],
                StampDetails(this._GeneralINFO[38])[3], StampLevel_entry, 0, 0
            )
            if MainframeBonus(7) == 2 and this._GeneralINFO[38] < 2:
                this._dummynumber2 *= 2
            if save.Number2Letter[_GeneralINFO_value2] + str(round(_GeneralINFO_value)) in save.Compass[4]:
                this._dummynumber2 *= 1 + Windwalker("StampDoubler", 0, 0) / 100
            if this._dummynumber2 < 0.3
                and "decay" == StampDetails(this._GeneralINFO[38])[1]:
                this._dummynumber2 = round(100 * this._dummynumber2) / 100
            elif this._dummynumber2 < 1
                or this._dummynumber2 < 100
                and "decay" == StampDetails(this._GeneralINFO[38])[1]
                or "add" == StampDetails(this._GeneralINFO[38])[1]
                and StampDetails(this._GeneralINFO[38])[2] > 0
                and StampDetails(this._GeneralINFO[38])[2] < 1
                and this._dummynumber2 < 100:
                this._dummynumber2 = round(10 * this._dummynumber2) / 10
            else:
                this._dummynumber2 = round(this._dummynumber2)
            if Language() >= 0:
                if Utils.mapContainsValue(CustomMaps.IDforETCbonus, StringTools.replace(StringTools.replace(StringTools.replace(save.DummyText, "}", ""), "{", ""), "+", "").toUpperCase()):
                    for index in range(len(CustomMaps.IDforETCbonus)):
                        if CustomMaps.IDforETCbonus[str(index)] == StringTools.replace(StringTools.replace(StringTools.replace(save.DummyText, "}", ""), "{", ""), "+", "").toUpperCase():
                            if Language() >= 2:
                                graphics.setFont(LANGUAGEfont())
                            save.DummyText = "+{"
                              + CustomLists.EquipmentBonusMISC[floor(Language())][index]
                            break
                elif Utils.mapContainsValue(CustomMaps.IDforCardBonus, save.DummyText):
                    for index2 in range(len(CustomMaps.IDforCardBonus)):
                        if CustomMaps.IDforCardBonus[str(index2)] == save.DummyText:
                            if Language() >= 2:
                                graphics.setFont(LANGUAGEfont())
                            save.DummyText = str(CustomLists.CardBonusDesc[floor(Language())][index2])
                            break
            save.DummyText = StringTools.replace(save.DummyText, "{", str(this._dummynumber2))
            save.DummyText2 = ""
            temp = []
            r = Engine.engine
            save.DummyList = temp
            for s in range(len(save.DummyText.split("temp"))):
                if graphics.font.getTextWidth(str(save.DummyText2) + save.DummyText.split("temp")[s]) / Engine.SCALE < 251
                    and s + 1 <= len(save.DummyText.split("temp")):
                    r = Engine.engine
                    save.DummyText2 += (save.DummyText.split("temp")[s] + "temp")
                else:
                    save.DummyList.push(save.DummyText2)
                    save.DummyText2 = ""
                    r = Engine.engine
                    save.DummyText2 += (save.DummyText.split("temp")[s] + "temp")
                if s + 1 >= len(save.DummyText.split("temp")):
                    save.DummyList.push(save.DummyText2)
                    save.DummyText2 = ""
                    break
            i = len(save.DummyList)
            for s in range(i): # walks save.DummyList[0..i - 1]
                graphics.drawString(
                    str(save.DummyList[s]), 338, 384 + 14 * s
                )
            graphics.setFont(getFont(33))
            temp = "LV@" + StampLevel_entry
              + "]" + save.StampLevelMAX[_GeneralINFO_value2][floor(_GeneralINFO_value)]
            save.DummyText = temp
            graphics.drawString(
                save.DummyText,
                round(
                    284
                    - graphics.font.getTextWidth(save.DummyText) / Engine.SCALE / 2
                ), 440
            )
            cache.DNSM.NAME_OF_STAMP = this._GeneralINFO[38]
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            graphics.drawString(
                StringTools.replace(str(RunCodeOfType("StampNames")), "|", "temp"), 332, 367
            )
            graphics.setFont(getFont(33))
            graphics.drawString("COST;", 332, 432)
            this._dummynumber2 = StampCostss(_GeneralINFO_value2, _GeneralINFO_value)[1]
            if "Money" == StampCostss(_GeneralINFO_value2, _GeneralINFO_value)[0]:
                save.DummyNumber3 = 0
                save.DummyNumber = this._dummynumber2
                t = 0
                save.DummyNumber2 = 0
                while t < floor(totalcointypes(3)):
                    t += 1
                    if save.DummyNumber > 10000000000:
                        save.DummyNumber /= 10000000000
                        r = Engine.engine
                        save.DummyNumber3 = round(save.DummyNumber3 + 1)
                for s in range(5):
                    if save.DummyNumber < pow(100, s):
                        break
                    save.DummyNumber2 += 1
                this._dummynumber3 = str(save.DummyNumber).indexOf(".")
                if this._dummynumber3 < 0:
                    this._dummynumber3 = 10
                this._dummyText3 = str(save.DummyNumber).substring(0, floor(min(min(10, this._dummynumber3), len(str(save.DummyNumber)))))
                for s in range(floor(save.DummyNumber2)):
                    graphics.drawString(
                        str(CustomLists.CoinStrings[round(s
                          + 5 * save.DummyNumber3)]), 379
                        + (30 - 4 * floor(save.DummyNumber2 / 5))
                        * (save.DummyNumber2 - (s + 1)), 419
                    )
                    if len(str(this._dummyText3)) - (2 + 2 * s) >= 0
                        and "0" != str(this._dummyText3).charAt(len(str(this._dummyText3)) - (2 + 2 * s)):
                        save.DummyText = str(this._dummyText3).charAt(len(str(this._dummyText3))
                          - (2 + 2 * s)) + str(this._dummyText3).charAt(len(str(this._dummyText3))
                          - (1 + 2 * s))
                    else:
                        save.DummyText = "@@" + str(this._dummyText3).charAt(len(str(this._dummyText3))
                          - (1 + 2 * s))
                    graphics.drawString(
                        save.DummyText, 389
                        + (30 - 4 * floor(save.DummyNumber2 / 5))
                        * (save.DummyNumber2 - (s + 1)), 436
                    )
            else:
                i = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                this._dummynumber = i[str(StampCostss(_GeneralINFO_value2, _GeneralINFO_value)[0])]
                if this._dummynumber >= this._dummynumber2:
                    graphics.setFont(getFont(33))
                else:
                    graphics.setFont(getFont(74))
                graphics.drawString(NotateNumber(this._dummynumber, "Big")
                  + "]" + NotateNumber(this._dummynumber2, "Big"), round(405
                  + StampDetails(this._GeneralINFO[38])[12]), 438)
            this._dummynumber2 = StampOverLevel(this._GeneralINFO[38])
            if this._dummynumber2 != StampLevel_entry:
                graphics.setFont(getFont(6))
                graphics.drawString("?", 23, 372)
                graphics.setFont(getFont(75))
                if StampDetails(this._GeneralINFO[38])[10] == 0:
                    graphics.drawString("Main", 135, 403)
                else:
                    graphics.setFont(getFont(6))
                    graphics.drawString(
                        str(round(StampDetails(this._GeneralINFO[38])[10]
                          - 1)), 143, 398
                    )
                save.DummyText = str(StampDetails(this._GeneralINFO[38])[11])
                this._dummynumber2 = ArbitraryCode5Inputs(
                    str(StampDetails(this._GeneralINFO[38])[1]),
                    StampDetails(this._GeneralINFO[38])[2],
                    StampDetails(this._GeneralINFO[38])[3],
                    floor(StampOverLevel(this._GeneralINFO[38])), 0, 0
                )
                if MainframeBonus(7) == 2 and this._GeneralINFO[38] < 2:
                    this._dummynumber2 *= 2
                if this._dummynumber2 < 0.3
                    and "decay" == StampDetails(this._GeneralINFO[38])[1]:
                    this._dummynumber2 = round(100 * this._dummynumber2) / 100
                elif this._dummynumber2 < 1
                    or this._dummynumber2 < 100
                    and "decay" == StampDetails(this._GeneralINFO[38])[1]
                    or "add" == StampDetails(this._GeneralINFO[38])[1]
                    and StampDetails(this._GeneralINFO[38])[2] > 0
                    and StampDetails(this._GeneralINFO[38])[2] < 1
                    and this._dummynumber2 < 100:
                    this._dummynumber2 = round(10 * this._dummynumber2) / 10
                else:
                    this._dummynumber2 = round(this._dummynumber2)
                Language()
                save.DummyText = StringTools.replace(save.DummyText, "}", str(this._dummynumber2))
                graphics.setFont(getFont(75))
                graphics.drawString(
                    save.DummyText, 31, 437
                )
                graphics.setFont(getFont(75))
            save.DummyNumber3 = StampBonus(str(StampDetails(this._GeneralINFO[38])[0]))
    else:
        t = 0
        while t < floor(min(len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]), 3)):
            s = t
            t += 1
            if s + this._GeneralINFO[56] < len(this._GeneralINFO[52][floor(this._GeneralINFO[53])]):
                this._dummynumber = s
                graphics.setFont(getFont(169))
                graphics.drawString(
                    str(CustomLists.BribeDescriptions[floor(this._GeneralINFO[52][floor(this._GeneralINFO[53])][floor(s
                      + this._GeneralINFO[56])])][0]).toUpperCase(), 255, 156
                      + 86 * this._dummynumber
                )
                graphics.setFont(getFont(169))
                save.DummyText = str(CustomLists.BribeDescriptions[floor(this._GeneralINFO[52][floor(this._GeneralINFO[53])][floor(s
                  + this._GeneralINFO[56])])][1])
                temp = []
                save.DummyList = temp
                save.DummyText2 = ""
                temp = len(save.DummyText.split("temp"))
                for o in range(temp):
                    if graphics.font.getTextWidth(str(save.DummyText2) + save.DummyText.split("temp")[o]) / Engine.SCALE < 271
                        or len(save.DummyList) == 1:
                        save.DummyText2 += (save.DummyText.split("temp")[o] + "temp")
                    else:
                        save.DummyList.push(save.DummyText2)
                        save.DummyText2 = ""
                        u = Engine.engine
                        save.DummyText2 += (save.DummyText.split("temp")[o] + "temp")
                    if o + 1 >= len(save.DummyText.split("temp")):
                        save.DummyList.push(save.DummyText2)
                        save.DummyText2 = ""
                        break
                temp = len(save.DummyList)
                for o in range(temp): # walks save.DummyList[0..temp - 1]
                    graphics.drawString(
                        str(save.DummyList[o]), 255, 173
                          + 14 * o + 86 * this._dummynumber
                    )
                if this._GeneralINFO[53] == 0:
                    this._dummynumber2 = CustomLists.BribeDescriptions[floor(this._GeneralINFO[52][floor(this._GeneralINFO[53])][floor(s
                      + this._GeneralINFO[56])])][2]
                    this._DummyList = []
                    this._DummyList.push(graphics.font.getTextWidth("Total_Amount_to_be_Paid;")
                      / Engine.SCALE + (6 + 29
                      * min(5, ceil(len(str(this._dummynumber2)) / 2))))
                    graphics.drawString("Total_Amount_to_be_Paid;", round(402
                      - this._DummyList[0] / 2), 209
                      + 86 * s)
                    graphics.setFont(getFont(33))
                    this._DummyList4 = organizeCoinTXT(this._dummynumber2)
                    for index3 in range(len(this._DummyList4[0])):
                        this._Ydraw = 0
                        if this._dummynumber2 / max(1, 100 * (4 - index3)) > 9999999999:
                            this._Ydraw = -3
                        graphics.drawString(str(this._DummyList4[0][index3]), round(round(this._Ydraw
                          / 3) + (round(402 - this._DummyList[0] / 2)
                          + 161 + (30 - 4 * floor(len(this._DummyList4[0]) / 5))
                          * (len(this._DummyList4[0]) - (index3 + 1)))), this._Ydraw
                          + 196 + 86 * this._dummynumber)
                        graphics.drawString(str(this._DummyList4[1][index3]), round(round(412
                          - this._DummyList[0] / 2)
                          + 161 + (30 - 4 * floor(len(this._DummyList4[0]) / 5))
                          * (len(this._DummyList4[0])
                          - (index3 + 1))), 213 + 86
                          * this._dummynumber)
        graphics.setFont(getFont(109))
        graphics.drawString("View_Paid", 531, 441)
```

**Uses:** `ArbitraryCode5Inputs`, `AtomCollider`, `Companions`, `LANGUAGEfont`, `Language`, `MainframeBonus`, `NotateNumber`, `RunCodeOfType`, `StampBonus`, `StampCostss`, `StampDetails`, `StampOverLevel`, `Windwalker`, `charAt`, `drawString`, `getTextWidth`, `indexOf`, `organizeCoinTXT`, `push`, `setFont`, `split`, `substring`, `toUpperCase`, `totalcointypes`  
**Reads:** `Atoms`, `Compass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumbersStatManager`, `DummyText`, `DummyText2`, `MenuType`, `MenuType2`, `Money`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `Rift`, `StampLevel`, `StampLevelMAX`  

### _event_SkillsInfo

**Inputs:** `graphics`, `t`, `i`

**Tables:** `DivStyle[*][0]`, `GodsInfo[*][0]`, `NinjaInfo[11][*]`, `SkillDescriptions[*][*]`

```python
CauldronJobs_entry = save.CauldronJobs[1][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]
xp_entry = CustomLists.NinjaInfo[11 = xp][floor(save.Ninja[save.GetPlayersUsernames.indexOf(save.UserInfo[0])][0])]
if this.wrapper.enabled
    and (save.MenuType == 1 and save.MenuType2 == 0 or save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[76] == 1)
    and save.PixelHelperActor[0].ActorEvents_29._UIinventoryOn[195] == 1
    and save.MenuType2TabSelected > 0
    and save.MenuType2TabSelected != 1
    and save.MenuType2TabSelected > 1
    and save.MenuType2TabSelected < 26:
    if save.MenuType2TabSelected - 2 == 0:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("MiningEfficiency"), "Big")))
        this._PlayerInfoNumbers.push(round(60 / (SkillStats("MiningSpeed") + 0.4))
          + "]MIN")
        this._PlayerInfoNumbers.push(
            NotateNumber(
                SkillStats("MiningMultiOre"), "Small"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(round(SkillStats("OreValue")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("MiningEXPmulti"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("MiningMinigame"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push("temp")
        t = save.OtherPlayers
        i = str(save.UserInfo[0])
        if "5" == t[i].getAnimation():
            t = save.OtherPlayers
            s = null != t[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy
        else:
            s = false
        if s:
            t = save.MonsterDefinitionsGET
            s = save.OtherPlayers
            i = str(save.UserInfo[0])
            if "Ore" == t[s[i].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType].Type:
                if RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05:
                    this._PlayerInfoNumbers.push(round(min(100
                      * RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining"), 100))
                      + "%")
                else:
                    this._PlayerInfoNumbers.push("0%")
            else:
                this._PlayerInfoNumbers.push("N]A")
        else:
            this._PlayerInfoNumbers.push("N]A")
        this._PlayerInfoNumbers.push("temp")
        this._PlayerInfoNumbers.push("temp")
    elif save.MenuType2TabSelected - 2 == 1:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(
            NotateNumber(
                SkillStats("SmithingSpecCraftPCT"), "Small"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(NotateNumber(3600
          * AnvilProduceStats("ProductionSpeed"), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(str(NotateNumber(AnvilProduceStats("ProdSpdBonusFromAGI"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("SmithingEXPmulti"), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 2:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("ChoppinEfficiency"), "Big")))
        this._PlayerInfoNumbers.push(round(60 / (SkillStats("ChoppinSpeed") + 0.4))
          + "]MIN")
        this._PlayerInfoNumbers.push(
            NotateNumber(
                SkillStats("ChoppinMultiOre"), "Small"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(round(SkillStats("ChoppinOreValue")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("ChoppinEXPmulti"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("ChoppinMinigame"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push("temp")
        t = save.OtherPlayers
        i = str(save.UserInfo[0])
        if "6" == t[i].getAnimation():
            t = save.OtherPlayers
            s = null != t[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy
        else:
            s = false
        if s:
            t = save.MonsterDefinitionsGET
            s = save.OtherPlayers
            i = str(save.UserInfo[0])
            if "Tree" == t[s[i].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType].Type:
                if RunCodeOfTypeXforThingY("ChanceToHarvest", "Choppin") > 0.05:
                    this._PlayerInfoNumbers.push(round(min(100
                      * RunCodeOfTypeXforThingY("ChanceToHarvest", "Choppin"), 100))
                      + "%")
                else:
                    this._PlayerInfoNumbers.push("0%")
            else:
                this._PlayerInfoNumbers.push("N]A")
        else:
            this._PlayerInfoNumbers.push("N]A")
    elif save.MenuType2TabSelected - 2 == 3:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("FishingEfficiency"), "Big")))
        this._PlayerInfoNumbers.push(round(SkillStats("FishingSpeed") + 0.4) + "_SEC")
        this._PlayerInfoNumbers.push(
            NotateNumber(
                SkillStats("FishingMultiOre"), "Small"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(round(SkillStats("FishingOreValue")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("FishingEXPmulti"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("FishingMinigame"), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 4:
        this._PlayerInfoNumbers = []
        if max(0, CauldronJobs_entry + 1) >= 90:
            this._PlayerInfoNumbers.push("SIGIL_" + round(CauldronJobs_entry - 99))
        else:
            this._PlayerInfoNumbers.push(this._GeneralINFO[73][floor(max(0, CauldronJobs_entry
              + 1))])
        save.DummyText3 = "gimmeBrewSPDnonLiquid"
        this._PlayerInfoNumbers.push(NotateNumber(CauldronStats("ResearchSpeed", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(str(NotateNumber(1
          + RunCodeOfTypeXforThingY("Stat2num", str(TotalStats("WIS")))
          / 0.6, "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(ExpMulti(5), "MultiplierInfo")))
        save.DummyText3 = "nahh"
    elif save.MenuType2TabSelected - 2 == 5:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("CatchingEfficiency"), "Big")))
        this._PlayerInfoNumbers.push(round(60 / (SkillStats("CatchingSpeed") + 0.4))
          + "]MIN")
        this._PlayerInfoNumbers.push(
            NotateNumber(
                SkillStats("CatchingMultiOre"), "Small"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(round(SkillStats("CatchingOreValue")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("CatchingEXPmulti"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("CatchingMinigame"), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 6:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("TrappingEfficiency"), "Big")))
        this._PlayerInfoNumbers.push("temp")
        this._PlayerInfoNumbers.push(
            NotateNumber(
                TrappingStuffs(
                    "EfficiencyBonusQTY",
                    save.CurrentMap
                ), "Big"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("TrappingEXPmulti"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("TrappingMinigame"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push("temp")
        save.DummyNumber = 0
        for s in range(len(save.PlacedTraps)):
            if save.PlacedTraps[s][0] != -1:
                s = Engine.engine
                save.DummyNumber += 1
        this._PlayerInfoNumbers.push(save.DummyNumber
          + "]" + TrappingStuffs("NumOfTrapsPlaceable", 0))
    elif save.MenuType2TabSelected - 2 == 7:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(NotateNumber(WorkbenchStuff("PlayerBuildSpd", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(str(NotateNumber(1
          + RunCodeOfTypeXforThingY("Stat2num", str(TotalStats("STR")))
          / 0.6, "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(1
          + (cache.DNSM.AlchBubbles.conEXPACTIVE + (StampBonus("ConstructionExp") + (Summoning("VotingBonusz", 18, 0) + ArbitraryCode("StatueBonusGiven18"))))
          / 100, "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(WorkbenchStuff("TotalGildedBoostio", 0, 0), "MultiplierInfo")))
        this._PlayerInfoNumbers.push("temp")
        this._PlayerInfoNumbers.push(floor(1000
          * WorkbenchStuff("SampleSizeBONUS", 0, 0))
          / 10 + "%")
    elif save.MenuType2TabSelected - 2 == 8:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("WorshipEfficiency"), "Big")))
        this._PlayerInfoNumbers.push(
            NotateNumber(
                WorshipStuff("EfficiencyBonusQTY", 1), "Big"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(round(24 * SkillStats("WorshipSpeed")) + "%]DAY")
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("WorshipEXPmulti"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("WorshipMinigame"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(floor(save.PlayerStuff[0])
          + "]" + SkillStats("WorshipChargeMax")
          + "%")
    elif save.MenuType2TabSelected - 2 == 9:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("CookingEfficiency"), "Big")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("CookingEXPmulti"), "MultiplierInfo")))
        s = this._PlayerInfoNumbers
        r = SkillStats("CookingEfficiency")
        t = save.MonsterDefinitionsGET
        s.push(str(NotateNumber(floor(max(pow(r / (10 * t[save.AFKtarget].Defence), 0.25 + ArbitraryCode("CookingProwess")), 1)), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 10:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("BreedingEXPmulti"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push("temp")
        this._PlayerInfoNumbers.push("temp")
        this._PlayerInfoNumbers.push("temp")
    elif save.MenuType2TabSelected - 2 == 11:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("LaboratoryEfficiency"), "Big")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("LaboratoryEXPmulti_DispA"), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(Labb("Dist", "Player", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0), "Small")))
        this._PlayerInfoNumbers.push(str(NotateNumber(SkillStats("LaboratoryEXPmulti_DispB"), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 12:
        this._PlayerInfoNumbers = []
        this._dummynumber2 = Sailing("BoatSpeed", 0, 0)
        this._PlayerInfoNumbers.push(str(NotateNumber(cache.DNSM.SailzDN3, "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(Sailing("SailingExpMulti", 0, 0), "MultiplierInfo")))
        if save.OptionsListAccount[124] > 259200:
            this._PlayerInfoNumbers.push(floor(save.OptionsListAccount[124] / 8640)
              / 10 + "_DAYS")
        else:
            this._PlayerInfoNumbers.push(floor(save.OptionsListAccount[124] / 3600)
              + "_HR")
        this._PlayerInfoNumbers.push(str(NotateNumber(Sailing("BoatArtiMulti", 0, 0), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 13:
        this._PlayerInfoNumbers = []
        if Divinity("DivPTSPerHr", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 999) > 1000000:
            this._PlayerInfoNumbers.push(str(NotateNumber(Divinity("DivPTSPerHr", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 999), "Big")))
        else:
            this._PlayerInfoNumbers.push(round(Divinity("DivPTSPerHr", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 999)))
        this._PlayerInfoNumbers.push(str(NotateNumber(Divinity("DivPerHr_EXP", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0), "MultiplierInfo")))
        if save.Divinity[12 + save.GetPlayersUsernames.indexOf(save.UserInfo[0])] >= 0:
            this._PlayerInfoNumbers.push(CustomLists.GodsInfo[floor(save.Divinity[12
              + save.GetPlayersUsernames.indexOf(save.UserInfo[0])])][0])
        else:
            this._PlayerInfoNumbers.push("NONE")
        this._PlayerInfoNumbers.push(CustomLists.DivStyle[floor(save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0])])][0])
    elif save.MenuType2TabSelected - 2 == 14:
        this._PlayerInfoNumbers = []
        this._DummyNumber4 = 0
        for index in range(25): # walks save.GamingSprout[0..24]
            if save.GamingSprout[index][1] > 0:
                this._DummyNumber4 += 1
        this._PlayerInfoNumbers.push(this._DummyNumber4
          + "]" + GamingStatType("SproutCapacity", 0, 0))
        this._PlayerInfoNumbers.push(
            NotateNumber(
                GamingStatType("SproutValueNonPlantMulti", 0, 0), "Big"
            ) + "#"
        )
        this._PlayerInfoNumbers.push(str(NotateNumber(1
          + GamingStatType("GamingExpPCT", 0, 0)
          / 100, "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 15:
        this._PlayerInfoNumbers = []
        if FarmingStuffs("CropsBonusValue", 0, 69420) > 1000:
            this._PlayerInfoNumbers.push(round(FarmingStuffs("CropsBonusValue", 0, 69420))
              + "#")
        else:
            this._PlayerInfoNumbers.push(str(NotateNumber(FarmingStuffs("CropsBonusValue", 0, 69420), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(FarmingStuffs("GrowthRate", 0, 0), "MultiplierInfo")))
        if FarmingStuffs("NextCropChance", 99, 99) > 1000000000:
            this._PlayerInfoNumbers.push(
                str(NotateNumber(FarmingStuffs("NextCropChance", 99, 99), "Big")).toUpperCase()
                  + "#"
            )
        elif FarmingStuffs("NextCropChance", 99, 99) > 1000000:
            this._PlayerInfoNumbers.push(StringTools.replace(str(NotateNumber(FarmingStuffs("NextCropChance", 99, 99) / 1000000, "MultiplierInfo")), "#", "M#"))
        else:
            this._PlayerInfoNumbers.push(str(NotateNumber(FarmingStuffs("NextCropChance", 99, 99), "MultiplierInfo")))
        if FarmingStuffs("FarmingEXP", 0, 0) > 100000000000:
            this._PlayerInfoNumbers.push(round(FarmingStuffs("FarmingEXP", 0, 0)
              / 1000000000) + "B#")
        elif FarmingStuffs("FarmingEXP", 0, 0) > 100000000:
            this._PlayerInfoNumbers.push(round(FarmingStuffs("FarmingEXP", 0, 0)
              / 1000000) + "M#")
        elif FarmingStuffs("FarmingEXP", 0, 0) > 10000:
            this._PlayerInfoNumbers.push(round(FarmingStuffs("FarmingEXP", 0, 0)) + "#")
        else:
            this._PlayerInfoNumbers.push(str(NotateNumber(FarmingStuffs("FarmingEXP", 0, 0), "MultiplierInfo")))
        this._PlayerInfoNumbers.push(str(NotateNumber(max(1, FarmingStuffs("BeanTradeQTY", 0, 0))
          / max(pow(cache.DNSM.FarmiBeanDN, 0.5), 1), "MultiplierInfo")))
        if FarmingStuffs("PlotRankGain", 0, 0) > 100000000:
            this._PlayerInfoNumbers.push(round(FarmingStuffs("PlotRankGain", 0, 0)
              / 1000000) + "M#")
        elif FarmingStuffs("PlotRankGain", 0, 0) > 10000:
            this._PlayerInfoNumbers.push(round(FarmingStuffs("PlotRankGain", 0, 0))
              + "#")
        else:
            this._PlayerInfoNumbers.push(str(NotateNumber(FarmingStuffs("PlotRankGain", 0, 0), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 16:
        this._PlayerInfoNumbers = []
        if Ninja("ActionDisp", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) == 2:
            this._PlayerInfoNumbers.push("0_[TIED_UP\\")
        else:
            this._PlayerInfoNumbers.push(str(NotateNumber(Ninja("Stealth", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0), "Big")))
        if Ninja("xp", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) / xp_entry > 1000000:
            this._PlayerInfoNumbers.push(
                NotateNumber(
                    Ninja(
                        "xp",
                        save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
                    ) / xp_entry, "Big"
                ) + "#"
            )
        elif Ninja("xp", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) / xp_entry > 1000:
            this._PlayerInfoNumbers.push(
                round(
                    Ninja(
                        "xp",
                        save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
                    ) / xp_entry
                ) + "#"
            )
        else:
            this._PlayerInfoNumbers.push(str(NotateNumber(Ninja("xp", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)
              / xp_entry, "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 17:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 0, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 1, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 2, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 3, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 4, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 5, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 6, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(NotateNumber(Summoning("SummRockEssGen", 7, 0), "Big")
          + "]HR")
        this._PlayerInfoNumbers.push(str(NotateNumber(Summoning("SummEXPgain", 0, 0), "MultiplierInfo")))
    elif save.MenuType2TabSelected - 2 == 18:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(str(NotateNumber(Spelunk("SpelunkingEfficiency", 0, 0), "Big")))
        this._PlayerInfoNumbers.push(round(60 / Spelunk("SpelunkingSpeed", 0, 0))
          + "]MIN")
        this._PlayerInfoNumbers.push(
            NotateNumber(
                Spelunk("SpelunkingMultiOre", 0, 0), "Small"
            ) + "%"
        )
        this._PlayerInfoNumbers.push(round(Spelunk("SpelunkingOreValue", 0, 0)))
        this._PlayerInfoNumbers.push(str(NotateNumber(Spelunk("SpelunkingExpMulti", 0, 0), "MultiplierInfo")))
        this._PlayerInfoNumbers.push("temp")
        this._PlayerInfoNumbers.push("temp")
        this._PlayerInfoNumbers.push(
            NotateNumber(
                Spelunk("POW_multi", 0, 0), "Big"
            ) + "#"
        )
        this._PlayerInfoNumbers.push(
            NotateNumber(
                Spelunk("AmberGain", 0, 0), "Big"
            ) + "#"
        )
    elif save.MenuType2TabSelected - 2 == 19:
        this._PlayerInfoNumbers = []
        this._PlayerInfoNumbers.push(NotateNumber(ResearchStuff("ResearchEXPrateTOT", 0, 0), "Big")
          + "]HR")
        if ResearchStuff("ResearchEXPmulti", 0, 0) < 10000:
            this._PlayerInfoNumbers.push(str(NotateNumber(ResearchStuff("ResearchEXPmulti", 0, 0), "MultiplierInfo")))
        else:
            this._PlayerInfoNumbers.push(
                NotateNumber(
                    ResearchStuff("ResearchEXPmulti", 0, 0), "Big"
                ) + "#"
            )
        this._PlayerInfoNumbers.push(
            NotateNumber(
                100
                * AFKgainrates("Research"), "Small"
            ) + "%"
        )
    graphics.setFont(getFont(33))
    for s in range(len(this._PlayerInfoNumbers)):
        graphics.drawString(
            str(this._PlayerInfoNumbers[s]),
            round(
                206
                + getFont(75).getTextWidth(StringTools.replace(str(CustomLists.SkillDescriptions[floor(save.MenuType2TabSelected - 2)][s]), ":", ""))
                  / Engine.SCALE
            ), 234 + 18 * s
        )
```

**Uses:** `AFKgainrates`, `AnvilProduceStats`, `ArbitraryCode`, `CauldronStats`, `Divinity`, `ExpMulti`, `FarmingStuffs`, `GamingStatType`, `Labb`, `Ninja`, `NotateNumber`, `ResearchStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `SkillStats`, `Spelunk`, `StampBonus`, `Summoning`, `TotalStats`, `TrappingStuffs`, `WorkbenchStuff`, `WorshipStuff`, `drawString`, `getAnimation`, `getTextWidth`, `indexOf`, `push`, `setFont`, `toUpperCase`  
**Reads:** `AFKtarget`, `CauldronJobs`, `CurrentMap`, `CustomLists`, `DNSM`, `Divinity`, `DummyNumber`, `DummyText3`, `GamingSprout`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `MonsterDefinitionsGET`, `Ninja`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlacedTraps`, `PlayerStuff`, `UserInfo`  
