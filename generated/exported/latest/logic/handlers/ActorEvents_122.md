# ActorEvents_122

3 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Click2](#_event_click2)
- [_event_QuestDesc](#_event_questdesc)
- [init](#init)

---

### _event_Click2

**Tables:** `MapAFKtarget`, `MapAFKtarget[*]`, `MapName`, `SkullShopDesc[*][1]`, `SkullShopDesc[*][2]`, `SkullShopDesc[*][3]`, `SkullShopDesc[*][4]`

```python
SkullShopDesc_entry = CustomLists.SkullShopDesc[floor(this._Qinfo[7])][4]
MapAFKtarget_entry = str(CustomLists.MapAFKtarget[CustomLists.MapName.indexOf(this._Qinfo[9][floor(this._DummyRepeatIndex)])])
if this.wrapper.enabled:
    this._ImgInstances[2][0] = 0
    this._ImgInstances[2][5] = 0
    this._ImgInstances[2][7] = save.OptionsList[10]
    save.OptionsListAccount[103]
    if save.CurrentMap == 50
        and (MovementBlocker() == 1 or this._Qinfo[2] != 1)
        and not isTransitioning():
        if this._Qinfo[2] == 1
            and IsXYmouseWithinBounds(this._Qinfo[5] - getScreenX(), 91 + this._Qinfo[5] - getScreenX(), 13 + this._Qinfo[6] - getScreenY(), 102 + this._Qinfo[6] - getScreenY()) == 1:
            this._Qinfo[2] = 0.5
            this._Qinfo[0].set_alpha(1)
            this._Qinfo[1].set_alpha(0)
            runLater(350, this.actor):
                this._Qinfo[2] = 0
            moveImageTo(this._Qinfo[0], 78
              + this._Qinfo[5], -87 + this._Qinfo[6], 0.35, Easing.linear)
            GrowImgInstREAL(this._Qinfo[0], 100, 100, 0.5, "Strong Out")
            GrowImgInstREAL(this._Qinfo[1], 0, 0, 0.2, "Normal Out")
        elif this._Qinfo[2] != 3
            and IsXYmouseWithinBounds(198 + this._Qinfo[5] - getScreenX(), 300 + this._Qinfo[5] - getScreenX(), -142 + this._Qinfo[6] - getScreenY(), -97 + this._Qinfo[6] - getScreenY()) == 1:
            if this._Qinfo[2] != 1 and this._Qinfo[2] != 0.5:
                for r in range(floor(this._Qinfo[13])):
                    if str((r + 1)) not in str(save.OptionsListAccount[113]):
                        break
                    if r + 1 == this._Qinfo[13]
                        and save.OptionsListAccount[115] == 0
                        and save.GemsOwned > 399.9:
                        save.GemsOwned = round(save.GemsOwned - 400)
                        this._Qinfo[2] = 0
                        save.OptionsListAccount[113] = 0
                        save.OptionsListAccount[115] = 1
                        temp = 0
                        r = getActorsOfType(getActorType(358))
                        while temp < len(r):
                            o = r[temp]
                            temp += 1
                            if not (null == o or o.dead or o.recycled):
                                if "Skull" == o.getAnimation():
                                    o.setCurrentFrame(1)
                        for o in range(3):
                            this._DummyRepeatIndex = o
                            for o in range(4):
                                if this._Qinfo[floor(10 + this._DummyRepeatIndex)][o + 4] == 1:
                                    removeImage(this._Qinfo[floor(10
                                      + this._DummyRepeatIndex)][o])
                                    this._Qinfo[floor(10 + this._DummyRepeatIndex)][o
                                      + 4] = 0
                                    clearFiltersForImage(this._Qinfo[floor(10
                                      + this._DummyRepeatIndex)][o])
        elif IsXYmouseWithinBounds(398 + this._Qinfo[5] - getScreenX(), 443 + this._Qinfo[5] - getScreenX(), -94 + this._Qinfo[6] - getScreenY(), -53 + this._Qinfo[6] - getScreenY()) == 1
            or IsXYmouseWithinBounds(this._Qinfo[5] - getScreenX(), 91 + this._Qinfo[5] - getScreenX(), 13 + this._Qinfo[6] - getScreenY(), 102 + this._Qinfo[6] - getScreenY()) == 1:
            if this._Qinfo[2] == 0:
                this._Qinfo[2] = 0.5
                GrowImgInstREAL(this._Qinfo[0], 0, 0, 0.5, "Strong Out")
                moveImageTo(this._Qinfo[0], 78
                  + this._Qinfo[5], 31 + this._Qinfo[6], 0.35, Easing.linear)
                runLater(500, this.actor):
                    this._Qinfo[2] = 1
                    this._Qinfo[0].set_alpha(0)
                runLater(250, this.actor):
                    this._Qinfo[1].set_alpha(1)
                    GrowImgInstREAL(this._Qinfo[1], 100, 100, 0.5, "Strong Out")
            elif not (this._Qinfo[2] != 2
                and this._Qinfo[2] != 3
                or this._Qinfo[2] == 3
                and RiftStuff("KillroyXtra", 0) == 1):
                this._Qinfo[2] = 0
            this._DummyRepeatIndex = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][0])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][1])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][2])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][3])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] = 0
            this._DummyRepeatIndex = 1
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][0])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][1])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][2])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][3])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] = 0
            this._DummyRepeatIndex = 2
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][0])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][1])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][2])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][3])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] = 0
        elif this._Qinfo[2] == 3
            and RiftStuff("KillroyXtra", 0) == 1
            and (RiftStuff("KillroyXtra2", 0) == 1 and IsXYmouseWithinBounds(398 + this._Qinfo[5] - getScreenX(), 443 + this._Qinfo[5] - getScreenX(), -213 + this._Qinfo[6] - getScreenY(), -172 + this._Qinfo[6] - getScreenY()) == 1 or RiftStuff("KillroyXtra2", 0) == 0 and IsXYmouseWithinBounds(398 + this._Qinfo[5] - getScreenX(), 443 + this._Qinfo[5] - getScreenX(), -154 + this._Qinfo[6] - getScreenY(), -113 + this._Qinfo[6] - getScreenY()) == 1):
            this._DummyRepeatIndex = 0
            this._Qinfo[2] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][0])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][1])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][2])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][3])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] = 0
            this._DummyRepeatIndex = 1
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][0])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][1])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][2])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][3])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] = 0
            this._DummyRepeatIndex = 2
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][0])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][4] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][1])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][5] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][2])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][6] = 0
            if this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] == 1:
                removeImage(this._Qinfo[floor(10 + this._DummyRepeatIndex)][3])
                this._Qinfo[floor(10 + this._DummyRepeatIndex)][7] = 0
        elif this._Qinfo[2] == 3
            and IsXYmouseWithinBounds(94 + this._Qinfo[5] - getScreenX(), 420 + this._Qinfo[5] - getScreenX(), -77 + this._Qinfo[6] - getScreenY(), 38 + this._Qinfo[6] - getScreenY()) == 1:
            this._DummyRepeatIndex = round(
                floor(
                    (
                        getMouseX()
                        - (94 + this._Qinfo[5] - getScreenX())
                    ) / 66
                ) + 5
                * floor(
                    (
                        getMouseY()
                        - (-77 + this._Qinfo[6] - getScreenY())
                    ) / 59
                )
            )
            this._Qinfo[7] = if this._Qinfo[7] == this._DummyRepeatIndex then -1 else this._DummyRepeatIndex
        elif this._Qinfo[2] == 3
            and RiftStuff("KillroyXtra", 0) == 1
            and IsXYmouseWithinBounds(94 + this._Qinfo[5] - getScreenX(), 420 + this._Qinfo[5] - getScreenX(), -136 + this._Qinfo[6] - getScreenY(), -80 + this._Qinfo[6] - getScreenY()) == 1:
            this._DummyRepeatIndex = round(
                floor(
                    (
                        getMouseX()
                        - (94 + this._Qinfo[5] - getScreenX())
                    ) / 66
                ) + 10
            )
            this._Qinfo[7] = if this._Qinfo[7] == this._DummyRepeatIndex then -1 else this._DummyRepeatIndex
        elif this._Qinfo[2] == 3
            and RiftStuff("KillroyXtra2", 0) == 1
            and IsXYmouseWithinBounds(94 + this._Qinfo[5] - getScreenX(), 420 + this._Qinfo[5] - getScreenX(), -196 + this._Qinfo[6] - getScreenY(), -140 + this._Qinfo[6] - getScreenY()) == 1:
            this._DummyRepeatIndex = round(
                floor(
                    (
                        getMouseX()
                        - (94 + this._Qinfo[5] - getScreenX())
                    ) / 66
                ) + 15
            )
            this._Qinfo[7] = if this._Qinfo[7] == this._DummyRepeatIndex then -1 else this._DummyRepeatIndex
        elif this._Qinfo[2] == 3
            and IsXYmouseWithinBounds(361 + this._Qinfo[5] - getScreenX(), 430 + this._Qinfo[5] - getScreenX(), 41 + this._Qinfo[6] - getScreenY(), 76 + this._Qinfo[6] - getScreenY()) == 1:
            if this._Qinfo[7] != -1
                and save.OptionsListAccount[105] >= CustomLists.SkullShopDesc[floor(this._Qinfo[7])][1]
                and not (save.OptionsListAccount[227] == 1 and this._Qinfo[7] == 10 or save.OptionsListAccount[417] >= 50 and this._Qinfo[7] == 5):
                save.OptionsListAccount[105] = round(save.OptionsListAccount[105]
                  - CustomLists.SkullShopDesc[floor(this._Qinfo[7])][1])
                if "0" != CustomLists.SkullShopDesc[floor(this._Qinfo[7])][2]:
                    if randomFloat() < 0.1:
                        DropSomething(
                            StringTools.replace(str(CustomLists.SkullShopDesc[floor(this._Qinfo[7])][3]), "#", str(randomInt(2, 3))), SkullShopDesc_entry, 0, randomInt(3, 8), 9, 0, 0, 145, 3
                        )
                    else:
                        DropSomething(
                            StringTools.replace(str(CustomLists.SkullShopDesc[floor(this._Qinfo[7])][3]), "#", str(randomInt(1, 2))), SkullShopDesc_entry, 0, randomInt(3, 8), 9, 0, 0, 145, 3
                        )
                elif this._Qinfo[7] == 3:
                    save.OptionsListAccount[101] -= SkullShopDesc_entry
                elif this._Qinfo[7] == 5:
                    save.OptionsListAccount[74] += 10
                    save.OptionsListAccount[417] += 1
                elif this._Qinfo[7] == 6:
                    save.OptionsListAccount[55] += SkullShopDesc_entry
                elif this._Qinfo[7] == 7:
                    for index in range(round(min(2, 1 + floor(save.Refinery[0][0] / 3)))):
                        save.Refinery[0][index
                          + 1] += Refinery("CycleInitialTime", index)
                          * SkullShopDesc_entry
                elif this._Qinfo[7] == 10:
                    if randomInt(1, 100) == 1:
                        save.OptionsListAccount[227] = 1
                        save.PopupType = 112
                        save.DummyNumber = 0
                        save.DummyText2 = "SF1"
                    else:
                        save.PopupType = 113
                        save.DummyNumber = 0
                        save.DummyText2 = "SF2"
                    save.DummyNumber4 = 1
                    createRecycledActor(
                        getActorType(40), 240, 90, 0
                    )
                    getLastCreatedActor().moveBy(
                        0, -30, 1.2, Easing.quadOut
                    )
                elif this._Qinfo[7] == 11:
                    save.OptionsListAccount[228 = Killroy Skull Shop purchases, Artifact Find] += 1
                elif this._Qinfo[7] == 12:
                    save.DummyNumber3 = floor(pow(save.GamingSprout[26][1]
                      / 3600, 0.44))
                    save.GamingSprout[26][1] = 3600
                        * (pow(save.DummyNumber3 + 1, 2.272727272727273)
                          - pow(save.DummyNumber3, 2.272727272727273))
                          + save.GamingSprout[26][1]
                elif this._Qinfo[7] == 13:
                    save.OptionsListAccount[229 = Killroy Skull Shop purchases, Crop Evolution] += 1
                elif this._Qinfo[7] == 14:
                    save.OptionsListAccount[230 = Killroy Skull Shop purchases, Jade Gain] += 1
                elif this._Qinfo[7] == 15:
                    if save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery] < 2:
                        if randomInt(1, 100) < 6:
                            save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery] = round(save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery]
                              + 1)
                            save.PopupType = 112
                            save.DummyNumber = 0
                            save.DummyText2 = "SF1"
                        else:
                            save.PopupType = 113
                            save.DummyNumber = 0
                            save.DummyText2 = "SF2"
                        save.DummyNumber4 = 1
                        createRecycledActor(
                            getActorType(40), 240, 90, 0
                        )
                        getLastCreatedActor().moveBy(
                            0, -30, 1.2, Easing.quadOut
                        )
                    else:
                        save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery] = round(save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery]
                          + 1)
                elif this._Qinfo[7] == 16:
                    save.OptionsListAccount[468 = Killroy Skull Shop purchases, Masterclass drops] = round(save.OptionsListAccount[468 = Killroy Skull Shop purchases, Masterclass drops]
                      + 1)
                elif this._Qinfo[7] == 17:
                    save.OptionsListAccount[469 = Killroy Skull Shop purchases, World 7 skill EXP] = round(save.OptionsListAccount[469 = Killroy Skull Shop purchases, World 7 skill EXP]
                      + 1)
                elif this._Qinfo[7] == 18:
                    save.OptionsListAccount[470 = Killroy Skull Shop purchases, daily coral] = round(save.OptionsListAccount[470 = Killroy Skull Shop purchases, daily coral]
                      + 1)
                elif this._Qinfo[7] == 19:
                    save.OptionsListAccount[471 = Killroy Skull Shop purchases, last offer] = round(save.OptionsListAccount[471 = Killroy Skull Shop purchases, last offer]
                      + 1)
        elif this._Qinfo[2] == 2
            and IsXYmouseWithinBounds(103 + this._Qinfo[5] - getScreenX(), 450 + this._Qinfo[5] - getScreenX(), -46 + this._Qinfo[6] - getScreenY(), 60 + this._Qinfo[6] - getScreenY()) == 1:
            if Windwalker("CompassTempest", 0, 0) == 0:
                i = 0
                s = floor(this._Qinfo[13])
                while i < s:
                    r = i++
                    this._DummyRepeatIndex = r
                    if IsXYmouseWithinBounds(this._Qinfo[14] + this._Qinfo[5] - getScreenX() + 116 * r, this._Qinfo[14] + 110 + this._Qinfo[5] - getScreenX() + 116 * r, -46 + this._Qinfo[6] - getScreenY(), 60 + this._Qinfo[6] - getScreenY()) == 1
                        and (this._Qinfo[8][r] == 0 and save.CharacterClass < 6 or this._Qinfo[8][r] == 1 and save.CharacterClass >= 7 and save.CharacterClass < 18 or this._Qinfo[8][r] == 2 and save.CharacterClass >= 19 and save.CharacterClass < 30 or this._Qinfo[8][r] == 3 and save.CharacterClass >= 31 and save.CharacterClass < 41)
                        and str((this._DummyRepeatIndex + 1)) not in str(save.OptionsListAccount[113]):
                        save.NONdummies[46] = 2
                        save.NONdummies[47] = 0
                        save.OptionsListAccount[113] = (r + 1)
                          * pow(10, r) + save.OptionsListAccount[113]
                        u = GameModel.get().scenes
                        r = u[getIDForScene(str(this._Qinfo[9][floor(this._DummyRepeatIndex)]))].getID()
                        temp = 0
                        s = 0
                        i = 0
                        if null == s:
                            s = 0
                        if null == i:
                            i = 0
                        i = createFadeOut(0.8, i << 16 | s << 8 | temp)
                        o = 0
                        temp = 0
                        s = 0
                        if null == temp:
                            temp = 0
                        if null == s:
                            s = 0
                        switchScene(
                            r, i,
                            createFadeIn(0.3, s << 16 | temp << 8 | o)
                        )
                        break
        elif this._Qinfo[2] == 2
            and IsXYmouseWithinBounds(83 + this._Qinfo[5] - getScreenX(), 200 + this._Qinfo[5] - getScreenX(), -83 + this._Qinfo[6] - getScreenY(), -54 + this._Qinfo[6] - getScreenY()) == 1:
            if RiftStuff("KillroyXtra", 0) == 1:
                this._Qinfo[15] = if this._Qinfo[15] == 1 then 0 else 1
        elif this._Qinfo[2] == 0
            and IsXYmouseWithinBounds(103 + this._Qinfo[5] - getScreenX(), 232 + this._Qinfo[5] - getScreenX(), -46 + this._Qinfo[6] - getScreenY(), 60 + this._Qinfo[6] - getScreenY()) == 1:
            this._Qinfo[2] = 2
            for r in range(floor(this._Qinfo[13])):
                this._DummyRepeatIndex = r
                for index2 in range(4):
                    if this._Qinfo[floor(10 + this._DummyRepeatIndex)][index2 + 4] == 0:
                        if str((this._DummyRepeatIndex + 1)) in str(save.OptionsListAccount[113]):
                            setFilterForImage(
                                this._Qinfo[floor(10 + this._DummyRepeatIndex)][index2],
                                createSaturationFilter(0)
                            )
                            this._Qinfo[floor(10 + this._DummyRepeatIndex)][index2].set_alpha(0.75)
                        if index2 == 0:
                            attachImageToActor(this._Qinfo[floor(10
                              + this._DummyRepeatIndex)][index2], this._Qinfo[3], round(this._Qinfo[14]
                              + this._Qinfo[5] + 116
                              * this._DummyRepeatIndex), round(-50
                              + this._Qinfo[6]), 1)
                        elif index2 == 1:
                            attachImageToActor(this._Qinfo[floor(10
                              + this._DummyRepeatIndex)][index2], this._Qinfo[3], round(44
                              + (this._Qinfo[14] + this._Qinfo[5]
                              + 116 * this._DummyRepeatIndex)), round(32
                              + (-50 + this._Qinfo[6])), 1)
                        else:
                            r = this._Qinfo[floor(10 + this._DummyRepeatIndex)]
                            u = save.PixelHelperActor[22].ActorEvents_548._MobImgMap
                            r[index2] = imginstACTOR(u[MapAFKtarget_entry].clone())
                            AdjustImgInst("width", this._Qinfo[floor(10
                              + this._DummyRepeatIndex)][index2], 100
                              / Engine.SCALE)
                            AdjustImgInst("height", this._Qinfo[floor(10
                              + this._DummyRepeatIndex)][index2], 100
                              / Engine.SCALE)
                            if str((this._DummyRepeatIndex + 1)) in str(save.OptionsListAccount[113]):
                                setFilterForImage(
                                    this._Qinfo[floor(10
                                      + this._DummyRepeatIndex)][index2],
                                    createSaturationFilter(0)
                                )
                                this._Qinfo[floor(10
                                  + this._DummyRepeatIndex)][index2].set_alpha(0.75)
                            attachImageToActor(
                                this._Qinfo[floor(10
                                  + this._DummyRepeatIndex)][index2], this._Qinfo[3],
                                round(-11 + PetStuff("Xoffset_PetDisplay", MapAFKtarget_entry, 0, 0)
                                  + 20 * (index2 - 2)
                                  + (this._Qinfo[14] + this._Qinfo[5]
                                  + 116 * this._DummyRepeatIndex)),
                                round(31 + PetStuff("Yoffset_PetDisplay", MapAFKtarget_entry, 0, 0)
                                  + 15 * (index2 - 2)
                                  + (-50 + this._Qinfo[6])), 1
                            )
                        this._Qinfo[floor(10 + this._DummyRepeatIndex)][index2 + 4] = 1
        elif this._Qinfo[2] == 0
            and IsXYmouseWithinBounds(279 + this._Qinfo[5] - getScreenX(), 408 + this._Qinfo[5] - getScreenX(), -46 + this._Qinfo[6] - getScreenY(), 60 + this._Qinfo[6] - getScreenY()) == 1:
            this._Qinfo[2] = 3
            this._Qinfo[7] = -1
```

**Uses:** `AdjustImgInst`, `DropSomething`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `MovementBlocker`, `PetStuff`, `Refinery`, `RiftStuff`, `Windwalker`, `clone`, `getAnimation`, `getID`, `imginstACTOR`, `indexOf`, `moveBy`, `setCurrentFrame`, `set_alpha`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyText2`, `GamingSprout`, `GemsOwned`, `NONdummies`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `Refinery`  

### _event_QuestDesc

**Inputs:** `graphics`, `t`, `i`

**Tables:** `MapAFKtarget`, `MapAFKtarget[*]`, `MapName`, `RandostuffLANG[*][1]`, `SceneNPCquestInfo`, `SceneNPCquestInfo[*]`, `SceneNPCquestOrder`, `SkullShopDesc[*][0]`, `SkullShopDesc[*][1]`

```python
if this.wrapper.enabled:
    if save.CurrentMap == 50 and len(this._Qinfo) > 0:
        _Qinfo_value = this._Qinfo[0].get_x() / Engine.SCALE
        setDrawingLayerToActorLayer(this._Qinfo[3])
        graphics.translateToActor(this._Qinfo[3])
        graphics.setFont(getFont(544))
        this._DummyText = "temp"
        if this._Qinfo[2] == 0:
            this._DummyText = "1"
        elif this._Qinfo[2] == 2:
            this._DummyText = "8"
        elif this._Qinfo[2] == 3:
            this._DummyText = "2"
        graphics.drawString(
            this._DummyText, round(_Qinfo_value + 5),
            round(this._Qinfo[0].get_y() / Engine.SCALE + 6)
        )
        if this._Qinfo[2] != 1 and this._Qinfo[2] != 0.5 and not isTransitioning():
            for index in range(floor(this._Qinfo[13])):
                if str((index + 1)) not in str(save.OptionsListAccount[113]):
                    break
                if index + 1 == this._Qinfo[13]
                    and save.OptionsListAccount[115] == 0
                    and this._Qinfo[2] != 3:
                    graphics.drawString(
                        "9", round(_Qinfo_value),
                        round(this._Qinfo[0].get_y() / Engine.SCALE - 78)
                    )
                    graphics.setFont(getFont(108))
                    this._DummyText = str(round(save.GemsOwned))
                    graphics.drawString(
                        this._DummyText,
                        round(71 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2 + _Qinfo_value),
                        round(this._Qinfo[0].get_y() / Engine.SCALE - 29)
                    )
        if this._Qinfo[2] == 2:
            graphics.setFont(getFont(109))
            this._DummyText = "Rooms_reset_in_"
              + TimerDisplay(round(save.TimeAway.ShopRestock
              + 86400 * save.OptionsListAccount[39]))
            graphics.drawString(
                this._DummyText,
                round(180 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + _Qinfo_value),
                round(150 + this._Qinfo[0].get_y() / Engine.SCALE)
            )
            for index2 in range(floor(this._Qinfo[13])):
                this._DummyText = if this._Qinfo[8][index2] == 0 then "BEGINNER" else if this._Qinfo[8][index2] == 1 then "WARRIOR" else if this._Qinfo[8][index2] == 2 then "ARCHER" else "MAGE"
                if str((index2 + 1)) in str(save.OptionsListAccount[113])
                    or this._Qinfo[8][index2] == 0
                    and save.CharacterClass < 6
                    or this._Qinfo[8][index2] == 1
                    and save.CharacterClass >= 7
                    and save.CharacterClass < 18
                    or this._Qinfo[8][index2] == 2
                    and save.CharacterClass >= 19
                    and save.CharacterClass < 30
                    or this._Qinfo[8][index2] == 3
                    and save.CharacterClass >= 31
                    and save.CharacterClass < 41:
                    graphics.setFont(getFont(95))
                    this._DummyRepeatIndex2 = 2
                else:
                    graphics.setFont(getFont(74))
                    this._DummyText += "$"
                    this._DummyRepeatIndex2 = 4
                graphics.drawString(
                    this._DummyText,
                    round(
                        56
                        - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2
                        + this._Qinfo[10 + index2][0].get_x() / Engine.SCALE
                    ),
                    round(5 + this._DummyRepeatIndex2
                      + this._Qinfo[10 + index2][0].get_y()
                      / Engine.SCALE)
                )
                if RiftStuff("KillroyXtra", 0) == 1:
                    graphics.setFont(getFont(651))
                    if index2 == 0:
                        graphics.drawString(
                            "Ö", round(6 + _Qinfo_value),
                            round(7 + this._Qinfo[0].get_y() / Engine.SCALE)
                        )
                        if this._Qinfo[15] == 1:
                            graphics.drawString(
                                "$", round(6 + _Qinfo_value),
                                round(7 + this._Qinfo[0].get_y() / Engine.SCALE)
                            )
                    if this._Qinfo[15] == 1:
                        graphics.drawString(
                            "Â",
                            round(3 + this._Qinfo[10
                              + index2][0].get_x() / Engine.SCALE),
                            round(88 + this._Qinfo[10
                              + index2][0].get_y() / Engine.SCALE)
                        )
                        temp = save.KRbest
                        o = CustomLists.MapAFKtarget
                        u = CustomLists.MapName
                        save.DummyNumber = temp[str(o[u.indexOf(this._Qinfo[9][index2])])]
                        graphics.setFont(getFont(108))
                        if save.DummyNumber < 500:
                            graphics.setFont(getFont(95))
                        elif save.DummyNumber < 1000:
                            graphics.setFont(getFont(650))
                        elif save.DummyNumber < 2500:
                            graphics.setFont(getFont(651))
                        elif save.DummyNumber < 5000:
                            graphics.setFont(getFont(652))
                        graphics.drawString(
                            str(save.DummyNumber),
                            round(11 + this._Qinfo[10
                              + index2][0].get_x() / Engine.SCALE),
                            round(88 + this._Qinfo[10
                              + index2][0].get_y() / Engine.SCALE)
                        )
            graphics.setFont(getFont(544))
        if this._Qinfo[2] == 3:
            graphics.setFont(getFont(109))
            if this._Qinfo[7] != -1:
                this._DummyText = str(str(CustomLists.SkullShopDesc[floor(this._Qinfo[7])][0]).split("|")[0])
                this._DummyText2 = str(str(CustomLists.SkullShopDesc[floor(this._Qinfo[7])][0]).split("|")[1])
                if this._Qinfo[7] == 11:
                    this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(floor(100
                      * RandomEvent("KillroyBonuses", 0, 0))
                      / 100))
                elif this._Qinfo[7] == 13:
                    this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(floor(100
                      * RandomEvent("KillroyBonuses", 1, 0))
                      / 100))
                elif this._Qinfo[7] == 14:
                    this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(floor(100
                      * RandomEvent("KillroyBonuses", 2, 0))
                      / 100))
                if this._Qinfo[7] == 5:
                    this._DummyText = StringTools.replace(this._DummyText, "10", "10")
                    if save.OptionsListAccount[417] >= 50:
                        this._DummyText = "Hey_now!_I've_only_got_so_many"
                        this._DummyText2 = "balls..._Come_back_next_week!"
                if this._Qinfo[7] == 15
                    and save.OptionsListAccount[467 = Killroy Skull Shop purchases, Gallery] >= 2:
                    this._DummyText = "Permanently_boosts_your_Gallery"
                    this._DummyText2 = "Multiplier_by_+}x"
                    this._DummyText2 = StringTools.replace(this._DummyText2, "}", str(floor(RandomEvent("KillroyBonuses", 3, 0))
                      / 100))
                elif this._Qinfo[7] == 16:
                    this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(ceil(100
                      * RandomEvent("KillroyBonuses", 4, 0))
                      / 100))
                elif this._Qinfo[7] == 17:
                    this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(ceil(100
                      * RandomEvent("KillroyBonuses", 5, 0))
                      / 100))
                elif this._Qinfo[7] == 18:
                    this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(ceil(100
                      * RandomEvent("KillroyBonuses", 6, 0))
                      / 100))
                elif this._Qinfo[7] == 19:
                    this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(ceil(100
                      * RandomEvent("KillroyBonuses", 7, 0))
                      / 100))
            else:
                this._DummyText = "____Spend_your_skulls_here_now!"
                this._DummyText2 = "______They_RESET_each_week!"
            this._DummyRepeatIndex2 = round(save.OptionsListAccount[105])
            graphics.drawString(
                this._DummyText,
                round(
                    _Qinfo_value
                    + getFont(259).getTextWidth(str(this._DummyRepeatIndex2))
                      / Engine.SCALE + 50
                ),
                round(this._Qinfo[0].get_y() / Engine.SCALE + 134)
            )
            graphics.drawString(
                this._DummyText2,
                round(
                    _Qinfo_value
                    + getFont(259).getTextWidth(str(this._DummyRepeatIndex2))
                      / Engine.SCALE + 50
                ),
                round(this._Qinfo[0].get_y() / Engine.SCALE + 149)
            )
            graphics.setFont(getFont(259))
            graphics.drawString(
                str(this._DummyRepeatIndex2), round(_Qinfo_value + 44),
                round(this._Qinfo[0].get_y() / Engine.SCALE + 140)
            )
            if RiftStuff("KillroyXtra", 0) == 1:
                graphics.setFont(getFont(652))
                graphics.drawString("[", round(_Qinfo_value
                  + 1), round(this._Qinfo[0].get_y()
                  / Engine.SCALE + 12 - 70))
            if RiftStuff("KillroyXtra2", 0) == 1:
                graphics.setFont(getFont(726))
                graphics.drawString(
                    "{", round(_Qinfo_value + 1),
                    round(this._Qinfo[0].get_y() / Engine.SCALE + 12 - 129)
                )
            graphics.setFont(getFont(544))
            if this._Qinfo[7] != -1:
                graphics.drawString(
                    "3", round(_Qinfo_value
                      + 18 + 66 * (this._Qinfo[7] - 5 * floor(this._Qinfo[7] / 5))),
                    round(this._Qinfo[0].get_y()
                      / Engine.SCALE + 11 + 59
                      * (floor(this._Qinfo[7] / 5)
                      - 3 * floor((this._Qinfo[7] + 90) / 100)
                      - 2 * floor((this._Qinfo[7] + 85) / 100)))
                )
                if save.OptionsListAccount[227] == 1
                    and this._Qinfo[7] == 10
                    or this._DummyRepeatIndex2 < CustomLists.SkullShopDesc[floor(this._Qinfo[7])][1]:
                    graphics.drawString(
                        "4", round(_Qinfo_value + 295),
                        round(this._Qinfo[0].get_y() / Engine.SCALE + 133)
                    )
            else:
                graphics.drawString(
                    "4", round(_Qinfo_value + 295),
                    round(this._Qinfo[0].get_y() / Engine.SCALE + 133)
                )
        graphics.translateToScreen()
    if save.OptionsList[9] == 1:
        setDrawingLayerToActorLayer(this.actor)
        graphics.translateToActor(this.actor)
        this._Xdraw = 9
        this._Ydraw = 28 + save.OptionsList[10]
        for s in range(len(save.QuestHelperMenu)):
            this._Xdraw = 9
            this._DummyRepeatIndex = s
            graphics.setFont(getFont(33))
            u = CustomLists.SceneNPCquestInfo
            s = CustomLists.SceneNPCquestOrder
            temp = save.QuestHelperMenu
            save.DummyList3 = u[s.indexOf(temp[floor(this._DummyRepeatIndex)][0])]
            if this._Ydraw > 22 and this._Ydraw < 181:
                r = Engine.engine
                save.DummyText = str(save.DummyList3[0])
                temp = CustomMaps.MainQuests
                if str(save.DummyList3[1]) in CustomMaps.MainQuests:
                    r = CustomMaps.MainQuests
                    if save.DummyList3[3] in r[str(save.DummyList3[1])][1]:
                        graphics.setFont(getFont(251))
                        r = Engine.engine
                        save.DummyText = "*" + save.DummyText
                if len(save.DummyText) > 23:
                    if "temp" == save.DummyText.charAt(21):
                        r = Engine.engine
                        save.DummyText = save.DummyText.substring(0, 21)
                    r = Engine.engine
                    save.DummyText = save.DummyText.substring(0, 22) + "..."
                r = CustomMaps.MainQuests
                if str(save.DummyList3[1]) in CustomMaps.MainQuests:
                    r = CustomMaps.MainQuests
                    if save.DummyList3[3] in r[str(save.DummyList3[1])][1]:
                        graphics.drawString('"', round(this._Xdraw
                          - 2), round(max(27, min(this._Ydraw, 176))
                          - 2))
                graphics.drawString(
                    save.DummyText, round(this._Xdraw), round(max(27, min(this._Ydraw, 176)))
                )
            this._Ydraw += 20
            graphics.setFont(getFont(75))
            for u in range(round((len(save.QuestHelperMenu[floor(this._DummyRepeatIndex)]) - 1) / 3)):
                this._Xdraw = 0
                this._DummyRepeatIndex2 = u
                temp = 0
                while temp < 3:
                    o = temp
                    temp += 1
                    if o == 1:
                        g = save.DialogueDefGET
                        l = str(save.DummyList3[1])
                        if g[l][1][floor(save.DummyList3[3])][0] == 1:
                            g = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
                            l = save.QuestHelperMenu
                            if str(l[floor(this._DummyRepeatIndex)][floor(3 * this._DummyRepeatIndex2 + o)]) in save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap:
                                g = save.QuestHelperMenu[floor(this._DummyRepeatIndex)]
                                l = floor(3 * this._DummyRepeatIndex2 + 2)
                                g[l] = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap[str(save.QuestHelperMenu[floor(this._DummyRepeatIndex)][floor(3
                                  * this._DummyRepeatIndex2
                                  + o)])]
                            else:
                                save.QuestHelperMenu[floor(this._DummyRepeatIndex)][floor(3
                                  * this._DummyRepeatIndex2
                                  + 2)] = 0
                        else:
                            g = save.DialogueDefGET
                            l = str(save.DummyList3[1])
                            if g[l][1][floor(save.DummyList3[3])][0] == 4:
                                g = save.QuestHelperMenu[floor(this._DummyRepeatIndex)]
                                l = floor(3 * this._DummyRepeatIndex2 + 2)
                                g[l] = save.QuestStatus[str(save.QuestHelperMenu[floor(this._DummyRepeatIndex)][0])][floor(this._DummyRepeatIndex2)]
                    this._DummyText = str(save.QuestHelperMenu[floor(this._DummyRepeatIndex)][floor(3
                      * this._DummyRepeatIndex2
                      + (o + 1))])
                    if o == 0:
                        graphics.setFont(getFont(75))
                        g = save.DialogueDefGET
                        if g[str(save.DummyList3[1])][1][floor(save.DummyList3[3])][0] == 1:
                            this._DummyText = save.ItemDefinitionsGET[this._DummyText].displayName
                              + ";"
                            if Language() >= 2:
                                graphics.setFont(LANGUAGEfont())
                        if len(this._DummyText) > 23:
                            this._DummyText = StringTools.replace(this._DummyText, this._DummyText.substring(19, len(this._DummyText)), "...")
                        if Language() >= 2 and len(this._DummyText) > 9:
                            this._DummyText = StringTools.replace(this._DummyText, this._DummyText.substring(9, len(this._DummyText)), "...")
                    if this._Ydraw > 22 and this._Ydraw < 181:
                        if o == 0:
                            this._QuestDescName = StringTools.replace(this._DummyText, "|", "temp")
                        if o == 1
                            and this._DummyText >= save.QuestHelperMenu[floor(this._DummyRepeatIndex)][floor(3 * this._DummyRepeatIndex2 + 3)]:
                            graphics.setFont(getFont(137))
                        if o == 1:
                            this._DummyText = if len(this._QuestDescName) > 20
                                then NotateNumber(this._DummyText, "Big") + "/"
                                else NotateNumber(this._DummyText, "Big") + "temp/temp"
                            graphics.drawString(this._DummyText, round(this._Xdraw
                              + 16), round(max(27, min(this._Ydraw, 176))))
                        elif o == 2:
                            graphics.drawString(
                                str(NotateNumber(this._DummyText, "Big")), round(this._Xdraw
                                  + 16), round(max(27, min(this._Ydraw, 176)))
                            )
                        else:
                            if Language() >= 0:
                                this._DummyText = StringTools.replace(
                                    this._DummyText, "Defeat_",
                                    str(CustomLists.RandostuffLANG[floor(Language())][1])
                                )
                                if Language() >= 2:
                                    graphics.setFont(LANGUAGEfont())
                                    this._DummyText = StringTools.replace(this._DummyText, ";", ":")
                            graphics.drawString(StringTools.replace(this._DummyText, "|", "temp"), round(this._Xdraw
                              + 16), round(max(27, min(this._Ydraw, 176))))
                    if o == 0:
                        this._Xdraw = 0
                        if Language() >= 2:
                            this._Xdraw = LANGUAGEfont().getTextWidth(StringTools.replace(this._DummyText, "|", "temp"))
                              / Engine.SCALE
                        else:
                            this._Xdraw = getFont(75).getTextWidth(StringTools.replace(this._DummyText, "|", "temp"))
                              / Engine.SCALE
                        this._Xdraw += 20
                    elif o == 1:
                        if Language() >= 2:
                            this._Xdraw += LANGUAGEfont().getTextWidth(this._DummyText)
                              / Engine.SCALE
                        else:
                            this._Xdraw += getFont(75).getTextWidth(this._DummyText)
                              / Engine.SCALE
                if u + 1 < round((len(save.QuestHelperMenu[floor(this._DummyRepeatIndex)]) - 1) / 3):
                    this._Ydraw += 18
            this._Ydraw += 23
        if this._Ydraw < 197:
            save.OptionsList[10] = 0
            setYForImage(this._ImgInstances[3], 24)
            this._ImgInstances[3].set_alpha(0)
        else:
            this._ImgInstances[3].set_alpha(1)
        this._ImgInstances[2][8] = round(max(this._Ydraw
          - save.OptionsList[10] - 197, 0))
        graphics.translateToScreen()
```

**Uses:** `LANGUAGEfont`, `Language`, `NotateNumber`, `RandomEvent`, `RiftStuff`, `TimerDisplay`, `charAt`, `drawString`, `getTextWidth`, `get_x`, `get_y`, `indexOf`, `setFont`, `set_alpha`, `split`, `substring`, `translateToActor`, `translateToScreen`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DialogueDefGET`, `DummyList3`, `DummyNumber`, `DummyText`, `GemsOwned`, `ItemDefinitionsGET`, `KRbest`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `QuestHelperMenu`, `QuestStatus`, `TimeAway`  

### init

**Tables:** `RANDOlist`, `RANDOlist[*]`, `RANDOlist[*][*]`, `RANDOlist[72]`, `RANDOlist[72][*]`, `RANDOlist[99]`, `RANDOlist[99][*]`, `SceneNPCquestInfo[*]`, `SceneNPCquestOrder`

```python
this.actor.makeAlwaysSimulate()
runLater(10, this.actor):
    this.actor.moveToTop()
save.PixelHelperActor[12] = this.actor
this._LavaTutStuff = []
this._Qinfo = []
if "Tutorial" not in getCurrentSceneName():
    if save.NONdummies[46] != 0:
        runLater(20, this.actor) given e:
            e = 0
            t = getActorsOfType(getActorType(47))
            while e < len(t):
                i = t[e]
                e += 1
                if not (null == i or i.dead or i.recycled):
                    recycleActor(i)
            e = 0
            t = getActorsOfType(getActorType(83))
            while e < len(t):
                i = t[e]
                e += 1
                if not (null == i or i.dead or i.recycled):
                    recycleActor(i)
            e = 0
            t = getActorsOfType(getActorType(53))
            while e < len(t):
                i = t[e]
                e += 1
                if not (null == i or i.dead or i.recycled):
                    if "etc" != i.getAnimation()
                        and "PortalS" != i.getAnimation()
                        and "Rop" != i.getAnimation():
                        recycleActor(i)
            e = 0
            t = getActorsOfType(getActorType(358))
            while e < len(t):
                i = t[e]
                e += 1
                if not (null == i or i.dead or i.recycled):
                    if "mushh" == i.getAnimation() or "Snoww" == i.getAnimation():
                        recycleActor(i)
    runLater(10, this.actor) given i:
        if save.CurrentMap == 50:
            this._Qinfo.push(addImgInst("KillroyB.png"))
            this._Qinfo.push(addImgInst("KillroyA.png"))
            this._Qinfo.push(1)
            this._Qinfo.push(save.OriginPixelActor[4])
            this._Qinfo.push(1)
            this._Qinfo.push(153)
            this._Qinfo.push(270)
            this._Qinfo.push(-1)
            this._DL = []
            for s in range(3):
                FirebaseStorage.makeRandom(round(floor((save.TimeAway.GlobalTime + round(save.TimeAway.ShopRestock + 86400 * save.OptionsListAccount[39]))
                  / 604800) + (50 * s + FirebaseStorage.getServerVarLoad("KillroySwap"))))
                save.DummyNumber4 = max(0, min(3, ceil((3 * FirebaseStorage.getRandom())
                  - floor(s / 2))))
                this._DL.push(save.DummyNumber4)
            this._Qinfo.push(this._DL)
            this._DL = []
            for s in range(3):
                FirebaseStorage.makeRandom(round(floor((save.TimeAway.GlobalTime + round(save.TimeAway.ShopRestock + 86400 * save.OptionsListAccount[39]))
                  / 604800) + (50 * s + FirebaseStorage.getServerVarLoad("KillroySwap"))))
                temp = floor(1000 * FirebaseStorage.getRandom())
                save.DummyNumber4 = temp
                if save.DummyNumber4 < 300 or s == 0:
                    r = save.DummyNumber4
                    temp = floor(
                        save.DummyNumber4
                        / len(CustomLists.RANDOlist[round(68 + s)])
                    )
                    this._DummyRepeatIndex2 = round(r
                      - temp * len(CustomLists.RANDOlist[round(68 + s)]))
                    this._DL.push(CustomLists.RANDOlist[round(68
                      + s)][floor(this._DummyRepeatIndex2)])
                elif save.DummyNumber4 < 400 and save.KillsLeft2Advance[200][0] <= 0:
                    s = save.DummyNumber4
                    r = floor(
                        save.DummyNumber4
                        / len(CustomLists.RANDOlist[72])
                    )
                    this._DummyRepeatIndex2 = round(s
                      - r * len(CustomLists.RANDOlist[72]))
                    this._DL.push(CustomLists.RANDOlist[72][floor(this._DummyRepeatIndex2)])
                elif save.DummyNumber4 < 500 and save.Summon[3][2] >= 4:
                    s = save.DummyNumber4
                    r = floor(
                        save.DummyNumber4
                        / len(CustomLists.RANDOlist[99])
                    )
                    this._DummyRepeatIndex2 = round(s
                      - r * len(CustomLists.RANDOlist[99]))
                    this._DL.push(CustomLists.RANDOlist[99][floor(this._DummyRepeatIndex2)])
                else:
                    r = save.DummyNumber4
                    temp = floor(
                        save.DummyNumber4
                        / len(CustomLists.RANDOlist[round(69 + s)])
                    )
                    this._DummyRepeatIndex2 = round(r
                      - temp * len(CustomLists.RANDOlist[round(69 + s)]))
                    this._DL.push(CustomLists.RANDOlist[round(69
                      + s)][floor(this._DummyRepeatIndex2)])
            this._Qinfo.push(this._DL)
            for s in range(3):
                this._DL = []
                this._DL.push(addImgInst("KillroyC.png"))
                if this._Qinfo[8][s] == 0:
                    this._DL.push(addImgInst("ClassIcons1.png"))
                    setFilterForImage(
                        this._DL[0],
                        createHueFilter(90)
                    )
                elif this._Qinfo[8][s] == 1:
                    this._DL.push(addImgInst("ClassIcons6.png"))
                    setFilterForImage(
                        this._DL[0],
                        createHueFilter(270)
                    )
                elif this._Qinfo[8][s] == 2:
                    this._DL.push(addImgInst("ClassIcons18.png"))
                else:
                    this._DL.push(addImgInst("ClassIcons30.png"))
                    setFilterForImage(
                        this._DL[0],
                        createHueFilter(170)
                    )
                AdjustImgInst("width", this._DL[1], 200)
                AdjustImgInst("height", this._DL[1], 200)
                this._DL.push(addImgInst("Blank.png"))
                this._DL.push(addImgInst("Blank.png"))
                this._DL.push(0)
                this._DL.push(0)
                this._DL.push(0)
                this._DL.push(0)
                this._Qinfo.push(this._DL)
            this._Qinfo.push(1)
            if save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] >= 4:
                this._Qinfo[13] = 2
                if save.OptionsListAccount[227] == 1:
                    this._Qinfo[13] = 3
            if save.CurrentMap == 50:
                for s in range(floor(this._Qinfo[13])):
                    if str((s + 1)) not in str(save.OptionsListAccount[113]):
                        break
                    if s + 1 == this._Qinfo[13]:
                        s = 0
                        temp = getActorsOfType(getActorType(358))
                        while s < len(temp):
                            o = temp[s]
                            s += 1
                            if not (null == o or o.dead or o.recycled):
                                if "Skull" == o.getAnimation():
                                    o.setCurrentFrame(21)
            if this._Qinfo[13] == 1:
                this._Qinfo.push(201)
            elif this._Qinfo[13] == 2:
                this._Qinfo.push(141)
            else:
                this._Qinfo.push(85)
            this._Qinfo.push(0)
            this._DL = []
            attachImageToActor(this._Qinfo[0], this._Qinfo[3], floor(78
              + this._Qinfo[5]), floor(-87
              + this._Qinfo[6]), 1)
            attachImageToActor(this._Qinfo[1], this._Qinfo[3], floor(61
              + this._Qinfo[5]), floor(21
              + this._Qinfo[6]), 1)
            this._Qinfo[0].set_alpha(0)
            this._Qinfo[1].set_alpha(0)
            this._Qinfo[2] = 1
            this._Qinfo[1].set_alpha(1)
            GrowImgInstREAL(this._Qinfo[0], 0, 0, 0.01, "none")
            moveImageTo(this._Qinfo[0], 78
              + this._Qinfo[5], 31 + this._Qinfo[6], 0.01, Easing.linear)
    if save.OptionsListAccount[103] >= 7:
        save.OptionsListAccount[103] = -1
    elif save.OptionsListAccount[103] == -2:
        save.OptionsListAccount[103] = 7
    if save.OptionsListAccount[103] >= 0 and Dungon() == -1:
        runLater(10, this.actor):
            if Language() >= 0:
                if "b" == save.Number2Letter[floor(Language())]:
                    this._LavaTutStuff.push(addImgInst("LavaTutbb.png"))
                else:
                    this._LavaTutStuff.push(addImgInst("LavaTut"
                      + save.Number2Letter[floor(Language())]
                      + ".png"))
            else:
                this._LavaTutStuff.push(addImgInst("LavaTut.png"))
            this._LavaTutStuff.push(addImgInst("Blank.png"))
            this._LavaTutStuff.push(0)
            this._LavaTutStuff.push(save.OriginPixelActor[5])
            this._LavaTutStuff.push(addImgInst("PetTotalHP.png"))
            this._LavaTutStuff.push("filler")
            this._LavaTutStuff[0].set_alpha(0)
            this._LavaTutStuff[1].set_alpha(0)
            this._LavaTutStuff[4].set_alpha(0)
            save.DummyText3 = "Lava"
            createRecycledActor(
                getActorType(358), 0, 46, 0
            )
            this._LavaTutStuff.push(getLastCreatedActor())
            getLastCreatedActor().disableActorDrawing()
            attachImageToActor(this._LavaTutStuff[0], this._LavaTutStuff[3], 78, 3, 1)
            attachImageToActor(this._LavaTutStuff[1], this._LavaTutStuff[3], 61, 21, 1)
            attachImageToActor(this._LavaTutStuff[4], this._LavaTutStuff[3], 88, 115, 1)
            GrowImgInstREAL(
                this._LavaTutStuff[4], 100
                * round(284 * pow(save.OptionsListAccount[103]
                  / 7, 0.9)), 100, 0.01, "Normal Out"
            )
            runPeriodically(1000, this.actor):
                if this._LavaTutStuff[2] == 0:
                    GrowImgInstREAL(
                        this._LavaTutStuff[4], 100
                        * round(284 * pow(save.OptionsListAccount[103]
                          / 7, 0.9)), 100, 1, "Normal Out"
                    )
                if save.OptionsListAccount[103] == 1:
                    if save.QuestComplete.Scripticus6 == 0:
                        save.OptionsListAccount[103] = 2
                elif save.OptionsListAccount[103] == 2:
                    if save.QuestComplete.Scripticus7 == 0:
                        save.OptionsListAccount[103] = 3
                elif save.OptionsListAccount[103] == 3:
                    if save.QuestComplete.Scripticus7 == 1:
                        save.OptionsListAccount[103] = 5
                elif save.OptionsListAccount[103] == 4:
                    if save.QuestComplete.Scripticus8 == 1:
                        save.OptionsListAccount[103] = 5
                elif save.OptionsListAccount[103] == 5:
                    if save.CharacterClass > 4:
                        save.OptionsListAccount[103] = 7
                elif save.OptionsListAccount[103] == 6
                    and save.QuestComplete.Scripticus9 == 1:
                    save.OptionsListAccount[103] = 7
            if save.OptionsListAccount[104] == 1:
                this._LavaTutStuff[2] = 1
                this._LavaTutStuff[1].set_alpha(1)
                GrowImgInstREAL(this._LavaTutStuff[0], 0, 0, 0.01, "none")
                GrowImgInstREAL(this._LavaTutStuff[4], 0, 100, 0.01, "none")
                moveImageTo(this._LavaTutStuff[0], 78, 31, 0.01, Easing.linear)
            else:
                this._LavaTutStuff[2] = 0
                this._LavaTutStuff[0].set_alpha(1)
                this._LavaTutStuff[4].set_alpha(1)
                GrowImgInstREAL(this._LavaTutStuff[1], 0, 0, 0.01, "none")
this._ImgInstances = []
this._ImgInstancesON = []
this._QuestDescName = ""
if save.OptionsList[9] == 0:
    this._ImgInstances.push(addImgInst("UIquestBase1b.png"))
elif save.OptionsList[9] == 1:
    this._DummyRepeatIndex2 = 0
    for index in range(len(save.QuestHelperMenu)):
        this._DummyRepeatIndex2 += 1 + round((len(save.QuestHelperMenu[index]) - 1) / 3)
    this._DummyRepeatIndex2 *= 20
    if this._DummyRepeatIndex2 <= 70:
        this._ImgInstances.push(addImgInst("UIquestBase1s.png"))
    elif this._DummyRepeatIndex2 <= 110:
        this._ImgInstances.push(addImgInst("UIquestBase1m.png"))
    else:
        this._ImgInstances.push(addImgInst("UIquestBase1.png"))
else:
    this._ImgInstances.push(addImgInst("Blank.png"))
attachImageToActor(this._ImgInstances[0], this.actor, 0, 0, 1)
this._ImgInstancesON.push(1)
bringImageBack(this._ImgInstances[0])
this._ImgInstances.push(save.OptionsList[9])
this._ImgInstancesON.push(0)
save.DummyList = []
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(save.OptionsList[10])
save.DummyList.push(0)
save.DummyList.push(50)
save.DummyList.push(len(save.QuestHelperMenu))
this._ImgInstances.push(save.DummyList)
this._ImgInstancesON.push(0)
this._ImgInstances.push(addImgInst("UIquestscroll.png"))
if save.OptionsList[9] == 1:
    attachImageToActor(this._ImgInstances[3], this.actor, 221, 21, 1)
    this._ImgInstancesON.push(1)
    runLater(80, this.actor):
        setYForImage(
            this._ImgInstances[3],
            round(24 + max(144 * min(abs(save.OptionsList[10] / this._ImgInstances[2][8]), 1), 0))
        )
else:
    this._ImgInstancesON.push(0)
this._ImgInstancesON.push(save.NONdummies[0])
runLater(1000, this.actor) given t:
    this._DummyRepeatIndex = len(save.QuestHelperMenu)
    for n in range(len(save.QuestHelperMenu)):
        save.DummyText = str(save.QuestHelperMenu[round(this._DummyRepeatIndex
          - n - 1)][0])
        save.DummyList = CustomLists.SceneNPCquestInfo[CustomLists.SceneNPCquestOrder.indexOf(save.DummyText)]
        save.DummyText2 = str(save.DummyList[3])
        save.DummyText3 = str(save.DummyList[1])
        s = save.QuestComplete
        if s[str(save.QuestHelperMenu[round(this._DummyRepeatIndex - n - 1)][0])] != 0:
            n = Engine.engine
            save.DummyText = str(RemoveQuestFromHelper(save.DummyText2, save.DummyText3))
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Click)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Drawing)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click2)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_QuestDesc)
)
```

**Uses:** `AdjustImgInst`, `Dungon`, `GrowImgInstREAL`, `Language`, `RemoveQuestFromHelper`, `addImgInst`, `addListener`, `disableActorDrawing`, `getAnimation`, `indexOf`, `makeAlwaysSimulate`, `moveToTop`, `push`, `setCurrentFrame`, `set_alpha`, `v`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyNumber4`, `DummyText`, `DummyText2`, `DummyText3`, `KillsLeft2Advance`, `NONdummies`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `QuestComplete`, `QuestHelperMenu`, `Summon`, `TimeAway`  
