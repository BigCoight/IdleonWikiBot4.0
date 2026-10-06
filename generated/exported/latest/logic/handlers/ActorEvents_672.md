# ActorEvents_672

4 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Drawing](#_event_drawing)
- [_event_Pressed](#_event_pressed)
- [_event_Release](#_event_release)
- [init](#init)

---

### _event_Drawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `Occurrences[*][6]`

```python
if this.wrapper.enabled:
    if "tribesman" == this.actor.getAnimation() and this.actor.getY() >= 600:
        if "" == this._PersonalLIST[6]:
            this._PersonalLIST[6] = "Yippie!!!_I_can_go_back_home!"
            this._PersonalLIST[7] = "Q"
            while getFont(628).getTextWidth(str(this._PersonalLIST[7])) / Engine.SCALE < getFont(109).getTextWidth(str(this._PersonalLIST[6])) / Engine.SCALE + 3:
                this._PersonalLIST[7] += "R"
            this._PersonalLIST[7] += "S"
        graphics.alpha = 100 * this.actor.get_alpha() / 100
        setDrawingLayerToActorLayer(save.PixelHelperActor[4])
        graphics.setFont(getFont(628))
        graphics.drawString(
            str(this._PersonalLIST[7]),
            round(min(960 - getFont(628).getTextWidth(str(this._PersonalLIST[7]))
              / Engine.SCALE, 20 - getFont(628).getTextWidth(str(this._PersonalLIST[7]))
              / Engine.SCALE / 2)), -25
        )
        graphics.setFont(getFont(109))
        graphics.drawString(
            str(this._PersonalLIST[6]),
            round(min(966 - getFont(628).getTextWidth(str(this._PersonalLIST[7]))
              / Engine.SCALE, 26 - getFont(628).getTextWidth(str(this._PersonalLIST[7]))
              / Engine.SCALE / 2)), -18
        )
        graphics.alpha = 1
        graphics.translateToScreen()
        setDrawingLayerToSceneLayer()
    if "Obs" == this.actor.getAnimation() and this._PersonalLIST[0].get_alpha() >= 1:
        graphics.alpha = min(100, 170 * this._PersonalLIST[0].get_scaleX()) / 100
        if this._PersonalLIST[2] == 0 and save.Research[7][2] <= 0:
            graphics.setFont(getFont(74))
            this._DT1 = "COME_BACK_TOMORROW"
            graphics.drawString(
                this._DT1,
                round(
                    this._PersonalLIST[0].get_x() / Engine.SCALE * 2
                    - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2 + 24
                ),
                round(this._PersonalLIST[0].get_y()
                  / Engine.SCALE * 2 + 80 + (-20 + this._PersonalNUM))
            )
        else:
            graphics.setFont(getFont(95))
            if this._PersonalLIST[2] == 1:
                if this._PersonalLIST[3] >= CustomLists.Occurrences[floor(this._PersonalLIST[1])][6]:
                    graphics.setFont(getFont(652))
                else:
                    graphics.setFont(getFont(74))
            this._DT1 = str(round(this._PersonalLIST[3]))
            graphics.drawString(
                this._DT1,
                round(
                    this._PersonalLIST[0].get_x() / Engine.SCALE * 2
                    - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2 + 6
                ),
                round(this._PersonalLIST[0].get_y()
                  / Engine.SCALE * 2 + 21 + (-20 + this._PersonalNUM))
            )
        graphics.setFont(getFont(746))
        graphics.drawString("$", -74, -70)
        graphics.setFont(getFont(109))
        this._DT1 = "OBSERVATION_议" + round(this._PersonalLIST[1] + 1)
        graphics.drawString(
            this._DT1,
            round(55 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), -65
        )
        graphics.setFont(getFont(95))
        this._DT1 = "複" + CustomLists.Occurrences[floor(this._PersonalLIST[1])][6]
          + "+製"
        graphics.drawString(
            this._DT1,
            round(55 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), -53
        )
        graphics.setFont(getFont(80))
        this._DT1 = "歩_" + round(save.Research[7][2])
        if round(save.Research[7][2]) <= 0:
            this._DT1 = "桩"
        graphics.drawString(
            this._DT1,
            round(55 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), -34
        )
        graphics.alpha = 1
    if "Summz" == this.actor.getAnimation():
        graphics.alpha = 100 * this._PersonalLIST[21].get_alpha() / 100
        if Thingies("SumStoneTrialz", this.actor.getCurrentFrame(), 0) == 0:
            graphics.alpha = 60 * this._PersonalLIST[21].get_alpha() / 100
        setDrawingLayerToActorLayer(save.PixelHelperActor[4])
        this._DummyNumber = 34
        this._DN2 = this._PersonalLIST[21].get_y()
            / Engine.SCALE - (this.actor.getY() - 116) - 4
        graphics.setFont(getFont(109))
        if Thingies("SumStoneTrialz", this.actor.getCurrentFrame(), 0) == 0:
            this._DT1 = "Win_the_Challenge_first..."
            graphics.drawString(
                this._DT1,
                round(this._DummyNumber - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + -15)
            )
        else:
            this._DT1 = "White Green Yellow Blue Purple Red Cyan".split(" ")[floor(this.actor.getCurrentFrame())]
              + "_summoning_upgrades_give"
            graphics.drawString(
                this._DT1,
                round(this._DummyNumber - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + -19)
            )
            this._DT1 = max(
                2, 1
                + Thingies(
                    "SumStoneTrialz",
                    this.actor.getCurrentFrame(), 0
                )
            ) + "x_higher_bonuses"
            graphics.drawString(
                this._DT1,
                round(this._DummyNumber - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 15 + -19)
            )
        graphics.alpha = 1
        graphics.translateToScreen()
        setDrawingLayerToSceneLayer()
    if "Ballio" == this.actor.getAnimation():
        setDrawingLayerToActorLayer(save.OriginPixelActor[6])
        graphics.setFont(getFont(259))
        if save.OptionsListAccount[243] == 0:
            this._DT1 = "["
            this._DN2 = -12
        else:
            this._DT1 = max(0, floor(save.OptionsListAccount[423 = Hoops cooldown, seconds]
              / 60)) + (":" + ceil(save.OptionsListAccount[423 = Hoops cooldown, seconds]
              - 60 * floor(save.OptionsListAccount[423 = Hoops cooldown, seconds] / 60)))
            if save.OptionsListAccount[423 = Hoops cooldown, seconds] - 60 * floor(save.OptionsListAccount[423 = Hoops cooldown, seconds] / 60) < 10:
                this._DT1 = StringTools.replace(this._DT1, ":", ":0")
            this._DN2 = 0
        graphics.drawString(
            this._DT1,
            round(8 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2),
            round(-41 + (this._DN2 + this._DN2 / -3 * Trigg("sin", -0.15, 2)))
        )
        if save.OptionsListAccount[418] > 0
            and (save.OptionsListAccount[418] >= Thingies("HoopsUpgCost", 0, 0) or save.OptionsListAccount[418] >= Thingies("HoopsUpgCost", 1, 0) and save.OptionsListAccount[420] > 0 or save.OptionsListAccount[418] >= Thingies("HoopsUpgCost", 2, 0) and save.OptionsListAccount[421] > 0 or save.OptionsListAccount[418] >= Thingies("HoopsUpgCost", 3, 0) and save.OptionsListAccount[422] > 0):
            graphics.drawString(
                ">",
                round(82 - graphics.font.getTextWidth(">") / Engine.SCALE / 2),
                round(3 * Trigg("sin", 0, 2) - 71)
            )
        graphics.translateToScreen()
        setDrawingLayerToSceneLayer()
    if "Dartio" == this.actor.getAnimation():
        setDrawingLayerToActorLayer(save.OriginPixelActor[6])
        graphics.setFont(getFont(259))
        if save.OptionsListAccount[441 = Darts cooldown, seconds] == 0:
            this._DT1 = "["
            this._DN2 = -12
        else:
            this._DT1 = max(0, floor(save.OptionsListAccount[439]
              / 60)) + (":" + ceil(save.OptionsListAccount[439]
              - 60 * floor(save.OptionsListAccount[439] / 60)))
            if save.OptionsListAccount[439] - 60 * floor(save.OptionsListAccount[439] / 60) < 10:
                this._DT1 = StringTools.replace(this._DT1, ":", ":0")
            this._DN2 = 0
        graphics.drawString(
            this._DT1,
            round(21 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2),
            round(-41 + (this._DN2 + this._DN2 / -3 * Trigg("sin", -0.15, 2)))
        )
        if save.OptionsListAccount[434] > 0
            and (save.OptionsListAccount[434] >= Thingies("DartsUpgCost", 0, 0) or save.OptionsListAccount[434] >= Thingies("DartsUpgCost", 1, 0) and save.OptionsListAccount[435] > 0 or save.OptionsListAccount[434] >= Thingies("DartsUpgCost", 2, 0) and save.OptionsListAccount[436] > 0 or save.OptionsListAccount[434] >= Thingies("DartsUpgCost", 3, 0) and save.OptionsListAccount[437] > 0):
            graphics.drawString(
                ">",
                round(144 - graphics.font.getTextWidth(">") / Engine.SCALE / 2),
                round(3 * Trigg("sin", 0, 2) - 79)
            )
        graphics.translateToScreen()
        setDrawingLayerToSceneLayer()
    if "Shoppy7" == this.actor.getAnimation():
        if this.actor.getCurrentFrame() == 6:
            if randomInt(1, 4) == 1:
                this.actor.setCurrentFrame(13)
            elif randomInt(1, 6) == 1:
                this.actor.setCurrentFrame(7)
            elif randomInt(1, 8) == 1:
                this.actor.setCurrentFrame(19)
            elif randomInt(1, 15) == 1:
                this.actor.setCurrentFrame(30)
            else:
                this.actor.setCurrentFrame(0)
        elif this.actor.getCurrentFrame() == 12:
            this.actor.setCurrentFrame(4)
        elif this.actor.getCurrentFrame() == 18:
            this.actor.setCurrentFrame(5)
        elif this.actor.getCurrentFrame() == 29:
            this.actor.setCurrentFrame(4)
        elif this.actor.getCurrentFrame() == 24 and randomInt(1, 350) == 1:
            this.actor.setCurrentFrame(25)
    elif "Ballot2" == this.actor.getAnimation() and this._PersonalLIST[1] == 1:
        setYForImage(
            this._PersonalLIST[0], 3
            * Trigg("sin", 50, 0.75) - 30
        )
    if "CardPopup" == this.actor.getAnimation():
        graphics.alpha = 100 * this._PersonalLIST[2].get_alpha() / 100
        graphics.setFont(getFont(259))
        this._DT1 = this._PersonalLIST[3] + ("/" + this._PersonalLIST[4] + "_COLLECTED")
        graphics.drawString(
            this._DT1,
            round(
                this._PersonalLIST[2].get_x() / Engine.SCALE
                + (160 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2)
            ), 101
        )
        graphics.alpha = 1
```

**Uses:** `Thingies`, `Trigg`, `drawString`, `getAnimation`, `getCurrentFrame`, `getTextWidth`, `getY`, `get_alpha`, `get_scaleX`, `get_x`, `get_y`, `setCurrentFrame`, `setFont`, `split`, `translateToScreen`  
**Reads:** `CustomLists`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `Research`  

### _event_Pressed

**Inputs:** `e`

**Tables:** `HolesInfo[38][*]`

```python
if this.wrapper.enabled and e == 3:
    if "tribedown" == this.actor.getAnimation()
        and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == this._PersonalLIST[0]:
        save.BlockMovement = 2
        if this._PersonalLIST[2] == 0:
            this._PersonalLIST[2] = 1
            this.actor.growTo(0, 0, 2, Easing.expoOut)
            runLater(1400, this.actor) given e:
                save.Holes[1][round(1 + this.actor.getCurrentFrame())] = 1
                save.DummyText3 = "tribesman"
                save.DummyNumber5 = CustomLists.HolesInfo[38][round(1
                  + this.actor.getCurrentFrame())]
                createRecycledActor(
                    getActorType(672), 450, 318, 0
                )
                createRecycledActor(
                    getActorType(672),
                    this.actor.getX(), 818, 0
                )
                getLastCreatedActor().fadeTo(
                    0, 4, Easing.expoIn
                )
                recycleActor(this.actor)
    if "Obs" == this.actor.getAnimation()
        and this._PersonalLIST[2] == 0
        and save.Research[7][2] > 0
        and save.MenuType2 == 0
        and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1):
        save.BlockMovement = 3
        GrowImgInstREAL(this._PersonalLIST[0], 80, 80, 0.2, "none")
    if not ("Wheelz" != this.actor.getAnimation()
        and "Event_cardo" != this.actor.getAnimation()
        and "Ticketz" != this.actor.getAnimation()
        and "Chesto" != this.actor.getAnimation()
        and "Event_Choco" != this.actor.getAnimation()
        and "Event_PotG" != this.actor.getAnimation()
        or MovementBlocker() != 1
        or "On" != str(eventStatus())
        or save.MenuType != 0
        and save.MenuType != 6
        or save.MenuType2 != 0):
        save.MenuType2 = 70
    if not ("Summz" != this.actor.getAnimation()
        or save.MenuType != 0
        and save.MenuType != 6
        or save.MenuType2 != 0):
        save.BlockMovement = 1
        if Summoning("RegionLockMulticharProg", 255, 0) >= CustomMaps.MapMulticharReq[255]:
            if this._PersonalLIST[22] == 0:
                this._PersonalLIST[22] = 0.5
                fadeImageTo(this._PersonalLIST[21], 1, 0.3, Easing.linear)
                moveImageBy(this._PersonalLIST[21], 0, -15, 0.3, Easing.quadOut)
                runLater(300, this.actor):
                    this._PersonalLIST[22] = 1
        else:
            save.PopupType = 177
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40),
                getMouseX() - 67,
                getMouseY() - 100, 0
            )
    if "RGstatC" == this.actor.getAnimation() and MovementBlocker() == 1:
        this.actor.growTo(2.4, 1.8, 0, Easing.linear)
        this.actor.growTo(2, 2, 1.5, Easing.elasticOut)
        if save.RoyalG[0][this.actor.getCurrentFrame()] == 0:
            save.MenuType2 = 105
            save.PixelHelperActor[27].ActorEvents_741._GenINFO[187] = this.actor.getCurrentFrame()
    if "RGstat" == this.actor.getAnimation()
        and save.RoyalG[0][this.actor.getCurrentFrame()] >= 1
        and MovementBlocker() == 1:
        this.actor.growTo(2.4, 1.8, 0, Easing.linear)
        this.actor.growTo(2, 2, 1.5, Easing.elasticOut)
        save.MenuType2 = 105
        save.PixelHelperActor[27].ActorEvents_741._GenINFO[187] = this.actor.getCurrentFrame()
```

**Uses:** `GrowImgInstREAL`, `MovementBlocker`, `Summoning`, `eventStatus`, `fadeTo`, `getAnimation`, `getCurrentFrame`, `getX`, `growTo`, `indexOf`  
**Reads:** `AttackSelected`, `BlockMovement`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber5`, `DummyText3`, `GetPlayersUsernames`, `Holes`, `MenuType`, `MenuType2`, `PixelHelperActor`, `PopupType`, `Research`, `RoyalG`, `UserInfo`  

### _event_Release

**Inputs:** `e`

**Tables:** `Occurrences[*][6]`

```python
if this.wrapper.enabled and e == 5:
    if "LilC" == this.actor.getAnimation() and MovementBlocker() == 1:
        if not (save.MenuType != 0 and save.MenuType != 6 or save.MenuType2 != 0):
            save.MenuType2 = 79
    if "CoralRed" == this.actor.getAnimation() and MovementBlocker() == 1:
        runLater(20, this.actor):
            save.MenuType2 = 85
    if "ButtonG" == this.actor.getAnimation():
        if MovementBlocker() == 1:
            if not (save.MenuType != 0 and save.MenuType != 6 or save.MenuType2 != 0):
                runLater(20, this.actor):
                    save.MenuType2 = 103
        if this.actor.getCurrentFrame() != 7:
            this.actor.setCurrentFrame(1)
    if "Obs" == this.actor.getAnimation()
        and this._PersonalLIST[2] == 0
        and save.Research[7][2] > 0
        and save.MenuType2 == 0
        and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and save.Research[2][floor(this._PersonalLIST[1])] == 0:
        save.Research[7][2] = round(save.Research[7][2] - 1)
        this._PersonalLIST[3] = randomInt(floor(ResearchStuff("MinRoll", 0, 0)), floor(ResearchStuff("MaxRoll", 0, 0)))
        this._PersonalLIST[2] = 1
        this._PersonalNUM = -6
        n = this.attributeTweens._PersonalNUM
        if null == n:
            (n = new TweenFloat()).doOnUpdate():
                this._PersonalNUM = n.value
            this.attributeTweens._PersonalNUM = n
        n.tween(this._PersonalNUM, 0, Easing.backIn, 750)
        if this._PersonalLIST[3] < CustomLists.Occurrences[floor(this._PersonalLIST[1])][6]:
            save.OptionsListAccount[514] = round(save.OptionsListAccount[514] + 1)
            GrowImgInstREAL(this._PersonalLIST[0], 100, 100, 0.2, "none")
            this._PersonalLIST[0].set_rotation(30)
            spinImageTo(this._PersonalLIST[0], 0, 0.3, Easing.backOut)
            save.PopupType = 11
            save.DummyNumber = 0
            save.DummyText2 = "SF2"
            save.DummyNumber4 = 1
            createRecycledActor(
                getActorType(40), getMouseX()
                + getScreenX()
                + 23, getMouseY()
                + getScreenY() + 2, 0
            )
            getLastCreatedActor().moveBy(
                30, 0, 0.7, Easing.quadOut
            )
            runLater(750, this.actor):
                this._PersonalLIST[2] = 0
        else:
            save.OptionsListAccount[512] = max(1, save.OptionsListAccount[512])
            save.OptionsListAccount[514] = 0
            if save.QuestComplete.Toobus_Goobus4 == 0:
                save.QuestStatus.Toobus_Goobus4[0] = 1
            AdjustImgInst("width", this._PersonalLIST[4], 0)
            AdjustImgInst("height", this._PersonalLIST[4], 0)
            this._PersonalLIST[4].set_alpha(1)
            GrowImgInstREAL(this._PersonalLIST[4], 50, 50, 0.6, "Back Out")
            this._PersonalLIST[4].set_rotation(1000)
            spinImageTo(this._PersonalLIST[4], 0, 1.3, Easing.backOut)
            AdjustImgInst("width", this._PersonalLIST[5], 0)
            AdjustImgInst("height", this._PersonalLIST[5], 0)
            this._PersonalLIST[5].set_alpha(1)
            GrowImgInstREAL(this._PersonalLIST[5], 100, 100, 0.3, "Back Out")
            spinImageTo(this._PersonalLIST[5], -55, 0.4, Easing.quadOut)
            moveImageBy(this._PersonalLIST[5], 116, 0, 1.3, Easing.backIn)
            runLater(300, this.actor):
                spinImageTo(this._PersonalLIST[5], 12, 1, Easing.expoIn)
            runLater(1300, this.actor) given e:
                showCursor()
                moveImageBy(this._PersonalLIST[4], 15, 0, 0.2, Easing.quadOut)
                moveImageBy(this._PersonalLIST[5], 15, 0, 0.2, Easing.quadOut)
                spinImageTo(this._PersonalLIST[4], 15, 0.2, Easing.expoOut)
                spinImageTo(this._PersonalLIST[5], 27, 0.2, Easing.expoOut)
                runLater(200, this.actor):
                    moveImageBy(this._PersonalLIST[4], -15, 0, 0.2, Easing.quadIn)
                    moveImageBy(this._PersonalLIST[5], -15, 0, 0.2, Easing.quadIn)
                    spinImageTo(this._PersonalLIST[4], 0, 0.2, Easing.expoIn)
                    spinImageTo(this._PersonalLIST[5], 12, 0.2, Easing.expoIn)
                AdjustImgInst("width", this._PersonalLIST[6], 50)
                AdjustImgInst("height", this._PersonalLIST[6], 50)
                fadeImageTo(this._PersonalLIST[6], 1, 0.5, Easing.linear)
                moveImageBy(this._PersonalLIST[6], -40, 0, 1.2, Easing.backOut)
                runLater(2200, this.actor):
                    fadeImageTo(this._PersonalLIST[4], 0, 0.5, Easing.linear)
                    fadeImageTo(this._PersonalLIST[5], 0, 0.5, Easing.linear)
                    fadeImageTo(this._PersonalLIST[6], 0, 0.5, Easing.linear)
            AdjustImgInst("width", this._PersonalLIST[0], 63)
            AdjustImgInst("height", this._PersonalLIST[0], 63)
            GrowImgInstREAL(this._PersonalLIST[0], 120, 120, 1.7, "Bounce Out")
            save.Research[2][floor(this._PersonalLIST[1])] = 1
            runLater(3700, this.actor) given e:
                GrowImgInstREAL(this._PersonalLIST[0], 0, 0, 1, "None")
                runLater(1000, this.actor):
                    showCursor()
                    removeImage(this._PersonalLIST[0])
                    recycleActor(this.actor)
        SaveGamee()
    if "CoralBoi" == this.actor.getAnimation():
        if MovementBlocker() == 1:
            runLater(20, this.actor):
                save.MenuType2 = 86
    elif "Ballot2" == this.actor.getAnimation()
        and IsXYmouseWithinBounds(this.actor.getX() - getScreenX() - 50, this.actor.getX() - getScreenX() + 50, this.actor.getY() - getScreenY() - 50, this.actor.getY() - getScreenY() + 50) == 1:
        if not (save.MenuType != 0
            and (save.MenuType != 6 or save.AttackSelected != -1)
            or save.MenuType2 != 0
            and save.MenuType2 != 90):
            if save.MenuType2 != 90:
                save.MenuType2 = 90
            else:
                save.MenuType2 = 0
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `MovementBlocker`, `ResearchStuff`, `SaveGamee`, `doOnUpdate`, `getAnimation`, `getCurrentFrame`, `getX`, `getY`, `moveBy`, `setCurrentFrame`, `set_alpha`, `set_rotation`, `tween`  
**Reads:** `AttackSelected`, `CustomLists`, `DummyNumber`, `DummyNumber4`, `DummyText2`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PopupType`, `QuestComplete`, `QuestStatus`, `Research`  

### init

**Tables:** `CardStuff`, `CardStuff[*]`, `CardStuff[*][*][0]`, `CardStuff[*][*][1]`, `HolesInfo[39][*]`

```python
getAnimation_value = this.actor.getAnimation().indexOf("Fishie") == 0
this.actor.makeAlwaysSimulate()
if "fillerz" != save.DummyText3:
    if not (str(this.actor.getAnimation()) in "Wheelz JellyCube Event_cardo Ticketz Chesto poster LilC Ballio CoralRed CoralBoi CoralBowl Dartio xyz butler Whale Ballot2 bs2 Construb Bloohome Hatrack Research_Desk Research_Paper Obs PirateShop Event_Choco CardPopup Event_PotG SushiKitchen Charfire ButtonG ButtongGglow LeafB0 LeafB1 KngUnit".split(" ")
        or getAnimation_value):
        this.actor.setAnimation(save.DummyText3)
    if "filler" != this.actor.getAnimation():
        this.actor.sendToBack()
        this.actor.moveToTop()
    if str(this.actor.getAnimation()) in "Wheelz Ticketz JellyCube Event_cardo Chesto poster LilC Ballio FishCage CoralRed CoralBoi CoralBowl Dartio butler Whale Ballot2 Construb Bloohome Hatrack Research_Desk Research_Paper Obs PirateShop Event_Choco nahzz Event_PotG ButtonG KngUnit RGstatC RGstat".split(" ")
        or getAnimation_value:
        this.actor.growTo(2, 2, 0.01, Easing.linear)
    if "fillerzzz" == this.actor.getAnimation():
        this.actor.growTo(2, 2, 0.1, Easing.linear)
if "Smile" == this.actor.getAnimation():
    if save.OptionsListAccount[69] == 0:
        this.actor.setCurrentFrame(0)
    elif save.OptionsListAccount[69] == 1:
        this.actor.setCurrentFrame(1)
    else:
        this.actor.setCurrentFrame(2)
    if Summoning("EventShopOwned", 19, 0) == 0:
        this.actor.disableActorDrawing()
    this.actor.sendToBack()
    this.actor.setZIndex(
        save.OriginPixelActor[0].getZIndex() - 1
    )
    runLater(50, this.actor):
        this.actor.sendToBack()
        this.actor.setZIndex(
            save.OriginPixelActor[0].getZIndex() - 2
        )
if "Abom" == this.actor.getAnimation():
    this.actor.anchorToScreen()
    this.actor.setX(28)
    this.actor.setY(184)
    runLater(3300, this.actor):
        this.actor.fadeTo(0, 1, Easing.linear)
        runLater(5000, this.actor):
            recycleActor(this.actor)
this.actor.getAnimation()
if "JellyCube" == this.actor.getAnimation():
    this.actor.setCurrentFrame(floor(save.Research[7][9] / 12))
    this.actor.growTo(2.4, 2.4, 0.01, Easing.linear)
    this.actor.growTo(2.7, 1.8, 2.6, Easing.quadOut)
    runLater(2600, this.actor):
        this.actor.growTo(2.3, 2.4, 2.2, Easing.quadIn)
    runPeriodically(4800, this.actor) given i:
        this.actor.growTo(2.7, 1.8, 2.6, Easing.quadOut)
        runLater(2600, this.actor):
            this.actor.growTo(2.3, 2.4, 2.2, Easing.quadIn)
if "LeafB0" == this.actor.getAnimation() or "LeafB1" == this.actor.getAnimation():
    this.actor.setCurrentFrame(randomInt(0, this.actor.getNumFrames() - 2))
    if randomFloat() < 0.5:
        this.actor.growTo(-1, randomInt(100, 150) / 100, 0.01, Easing.linear)
    else:
        this.actor.growTo(1, randomInt(100, 150) / 100, 0.01, Easing.linear)
else:
    if "Charfire" == this.actor.getAnimation():
        this.actor.anchorToScreen()
        this._PersonalNUM = save.DummyNumber
        this.actor.setCurrentFrame(round(10 * this._PersonalNUM + randomInt(0, 8)))
    if "Construb" == this.actor.getAnimation():
        this._PersonalLIST = []
        this._PersonalLIST.push(0)
    if not ("RGstatC" != this.actor.getAnimation()
        and "RGstat" != this.actor.getAnimation()):
        this.actor.sendToBack()
        this.actor.moveToTop()
        this.actor.setCurrentFrame(floor(save.DummyNumber))
        if "RGstatC" == this.actor.getAnimation()
            and 100 * this.actor.get_alpha() != 0
            and save.RoyalG[0][this.actor.getCurrentFrame()] >= 1:
            this.actor.set_alpha(0)
        this._PersonalLIST = []
        this._PersonalLIST.push([])
        this._PersonalLIST.push(save.RoyalG[0][this.actor.getCurrentFrame()])
    if "FishCage" == this.actor.getAnimation():
        this.actor.setCurrentFrame(floor(save.DummyNumber))
        this._PersonalLIST = []
        this._PersonalLIST.push(save.DummyNumber2)
        this._PersonalLIST.push(3)
        this._PersonalLIST.push(save.DummyNumber3)
        this._PersonalLIST.push(0)
    if getAnimation_value
        and save.CurrentMap == 300
        and save.Spelunk[12][floor(StringTools.replace(this.actor.getAnimation(), "Fishie", ""))] == 0:
        this.actor.disableActorDrawing()
    if "CardPopup" == this.actor.getAnimation():
        PlaySound("aCardPickup")
        this.actor.anchorToScreen()
        this._PersonalLIST = []
        this._DT1 = save.DummyText2
        this._PersonalLIST.push(addImgInst("2CardsA0.png"))
        this._PersonalLIST.push(addImgInst("NewCardA.png"))
        for r in range(len(CustomLists.CardStuff)):
            this._DN2 = r
            for index in range(len(CustomLists.CardStuff[floor(this._DN2)])):
                if this._DT1 == CustomLists.CardStuff[floor(this._DN2)][index][0]:
                    this._PersonalLIST[0] = addImgInst("2Cards"
                      + CustomLists.CardStuff[floor(this._DN2)][index][1]
                      + ".png")
                    if CustomLists.CardStuff[floor(this._DN2)][index][1] in "F1 F2 F3 F4 F5 F8 F9 F12 F13 F14 F20 F21 F22 F23".split(" "):
                        this._PersonalLIST[1] = addImgInst("NewCardD.png")
                    else:
                        this._PersonalLIST[1] = addImgInst("NewCard"
                          + str(CustomLists.CardStuff[floor(this._DN2)][index][1]).charAt(0)
                          + ".png")
                    break
        this._PersonalLIST.push(addImgInst("NewCardCodex.png"))
        this._PersonalLIST.push(round(Stuff2("CardsCollected", -1, 0) + 1))
        this._PersonalLIST.push(Stuff2("UniqueCardsInGame", 0, 0))
        this._PersonalLIST.push(this._DT1)
        i = 0
        while i < 3:
            r = i
            i += 1
            if r == 2:
                GrowImgInstREAL(this._PersonalLIST[round(2
                  - r)], 1, 1, 1, "OriginCentered")
            else:
                GrowImgInstREAL(this._PersonalLIST[round(2
                  - r)], 1, 1, 1, "OriginCenterLeft")
            if round(2 - r) == 0:
                attachImageToActor(this._PersonalLIST[round(2
                  - r)], this.actor, 0, 30, 1)
            elif round(2 - r) == 1:
                attachImageToActor(this._PersonalLIST[round(2
                  - r)], this.actor, 0, 11, 1)
            else:
                attachImageToActor(this._PersonalLIST[round(2
                  - r)], this.actor, 0, 88, 1)
            this._PersonalLIST[round(2 - r)].set_alpha(0)
        this.actor.moveBy(0, -110, 1.4, Easing.backOut)
        fadeImageTo(this._PersonalLIST[0], 1, 0.15, Easing.linear)
        GrowImgInstREAL(this._PersonalLIST[0], 0, 200, 0.08, "Normal In")
        runLater(80, this.actor) given t:
            GrowImgInstREAL(this._PersonalLIST[0], 200, 200, 0.09, "Normal Out")
            runLater(90, this.actor) given t:
                GrowImgInstREAL(this._PersonalLIST[0], 0, 200, 0.1, "Normal In")
                runLater(100, this.actor) given t:
                    GrowImgInstREAL(this._PersonalLIST[0], -200, 200, 0.11, "Normal Out")
                    runLater(110, this.actor) given t:
                        GrowImgInstREAL(this._PersonalLIST[0], 0, 200, 0.12, "Normal In")
                        runLater(120, this.actor) given t:
                            GrowImgInstREAL(this._PersonalLIST[0], 200, 200, 0.13, "Back Out")
                            runLater(130, this.actor) given t:
                                GrowImgInstREAL(this._PersonalLIST[0], 0, 200, 0.14, "Normal In")
                                runLater(140, this.actor) given t:
                                    GrowImgInstREAL(this._PersonalLIST[0], -200, 200, 0.14, "Normal Out")
                                    runLater(140, this.actor) given t:
                                        GrowImgInstREAL(this._PersonalLIST[0], 0, 200, 0.14, "Normal In")
                                        runLater(140, this.actor):
                                            GrowImgInstREAL(this._PersonalLIST[0], 200, 200, 0.14, "Normal In")
        runLater(1250, this.actor) given i:
            moveImageBy(this._PersonalLIST[0], -110, 0, 0.8, Easing.backInOut)
            spinImageBy(this._PersonalLIST[0], 10, 0.2, Easing.linear)
            runLater(200, this.actor):
                AdjustImgInst("width", this._PersonalLIST[1], 0)
                GrowImgInstREAL(this._PersonalLIST[1], 100, 100, 0.2, "none")
                fadeImageTo(this._PersonalLIST[1], 1, 0.1, Easing.linear)
                moveImageBy(this._PersonalLIST[1], 10, 0, 0.3, Easing.linear)
            runLater(400, this.actor):
                AdjustImgInst("width", this._PersonalLIST[2], 0)
                GrowImgInstREAL(this._PersonalLIST[2], 100, 100, 0.2, "none")
                fadeImageTo(this._PersonalLIST[2], 1, 0.1, Easing.linear)
                moveImageBy(this._PersonalLIST[2], 10, 0, 0.3, Easing.linear)
            runLater(600, this.actor):
                spinImageTo(this._PersonalLIST[0], 0, 0.2, Easing.backOut)
            runLater(4200, this.actor) given i:
                fadeImageTo(this._PersonalLIST[1], 0, 0.6, Easing.linear)
                fadeImageTo(this._PersonalLIST[2], 0, 0.8, Easing.linear)
                runLater(100, this.actor) given i:
                    moveImageTo(this._PersonalLIST[0], 309, 353, 1.3, Easing.quadIn)
                    GrowImgInstREAL(this._PersonalLIST[0], 0, 0, 1.3, "Strong In")
                    runLater(1300, this.actor) given i:
                        moveImageTo(
                            save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"), 684, 460, 0.4, Easing.quadOut
                        )
                        PlaySound("aLilDing")
                        runLater(400, this.actor):
                            moveImageTo(
                                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"), 684, 480, 0.4, Easing.quadIn
                            )
                            runLater(1000, this.actor):
                                recycleActor(this.actor)
    if "Obs" == this.actor.getAnimation():
        this._PersonalLIST = []
        this._PersonalLIST.push(addImgInst("ResMagni0.png"))
        this._PersonalLIST.push(save.DummyNumber2)
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(randomInt(1, 100))
        this._PersonalLIST.push(addImgInst("ResObsClip.png"))
        this._PersonalLIST.push(addImgInst("ResObj" + this._PersonalLIST[1] + ".png"))
        this._PersonalLIST.push(addImgInst("ResObsFound.png"))
        this._PersonalNUM = 0
        GrowImgInstREAL(this._PersonalLIST[0], 0, 0, 0, "OriginCentered")
        attachImageToActor(this._PersonalLIST[0], this.actor, 0, 0, 1)
        this._PersonalLIST[0].set_alpha(0)
        this._DT1 = "30,-110;-51,-69;-23,-73"
        for index2 in range(3):
            GrowImgInstREAL(this._PersonalLIST[round(4
              + index2)], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._PersonalLIST[round(4
              + index2)], this.actor, floor(str(this._DT1.split(";")[index2]).split(",")[0]), floor(str(this._DT1.split(";")[index2]).split(",")[1]), 1)
            this._PersonalLIST[round(4 + index2)].set_alpha(0)
    if "Summz" == this.actor.getAnimation():
        this._PersonalLIST = []
        this._PersonalLIST.push(0)
        for index3 in range(20):
            this._PersonalLIST.push(addImgInst("PachiUpgBar"
              + "34 11 30 18 21 46 35".split(" ")[floor(this.actor.getCurrentFrame())]
              + ".png"))
            attachImageToActor(this._PersonalLIST[round(index3
              + 1)], this.actor, randomInt(15, 45), 0, 1)
            this._PersonalLIST[round(index3 + 1)].set_alpha(0)
            this._DummyNumber = randomInt(3, 8)
            AdjustImgInst("width", this._PersonalLIST[round(index3 + 1)], 100
              * this._DummyNumber)
            AdjustImgInst("height", this._PersonalLIST[round(index3
              + 1)], this._DummyNumber / 6
              * 100)
        this._PersonalLIST.push(addImgInst("SumzRealz"
          + this.actor.getCurrentFrame()
          + ".png"))
        attachImageToActor(
            this._PersonalLIST[21],
            save.OriginPixelActor[4],
            floor(max(5, min(getSceneWidth() - 226, this.actor.getXCenter() - 110))),
            round(this.actor.getY() - 128), 1
        )
        this._PersonalLIST[21].set_alpha(0)
        this._PersonalLIST.push(0)
        runPeriodically(100, this.actor):
            if this._PersonalLIST[22] == 1:
                setYForImage(this._PersonalLIST[round(this._PersonalLIST[0]
                  + 1)], randomInt(-154, -139))
            else:
                setYForImage(this._PersonalLIST[round(this._PersonalLIST[0]
                  + 1)], randomInt(-10, 5))
            moveImageBy(this._PersonalLIST[round(this._PersonalLIST[0]
              + 1)], 0, randomInt(-15, -30), randomFloatBetween(1.2, 1.7), Easing.quadOut)
            this._PersonalLIST[round(this._PersonalLIST[0] + 1)].set_alpha(1)
            fadeImageTo(this._PersonalLIST[round(this._PersonalLIST[0]
              + 1)], 0, 1.2, Easing.linear)
            this._PersonalLIST[0] = round(this._PersonalLIST[0] + 1)
            if this._PersonalLIST[0] >= 19:
                this._PersonalLIST[0] = 0
    if "arm" == this.actor.getAnimation():
        this.actor.sendToBack()
        this.actor.moveToTop()
        this.actor.fadeTo(0, 0, Easing.linear)
        this.actor.growTo(2, 2, 0.1, Easing.linear)
        runLater(5900, this.actor):
            this.actor.fadeTo(1, 0, Easing.linear)
        runLater(8189.999999999999, this.actor):
            save.Holes[11][18] = 1.5
            startShakingScreen(0.01, 0.4)
        runLater(9690, this.actor):
            recycleActor(this.actor)
    if str(this.actor.getAnimation()).startswith("Blob"):
        this.actor.growTo(2, 2, 0.05, Easing.elasticOut)
        this.actor.set_alpha(0)
        this.actor.sendToBack()
        this.actor.moveToTop()
        this._PersonalLIST = []
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(0)
    if "tribedown" == this.actor.getAnimation():
        this.actor.setCurrentFrame(floor(save.DummyNumber5))
        this.actor.growTo(0, 0, 0.05, Easing.elasticOut)
        this.actor.set_alpha(0)
        this.actor.sendToBack()
        this.actor.moveToTop()
        this._PersonalLIST = []
        this._PersonalLIST.push(CustomLists.HolesInfo[39][floor(save.DummyNumber5)])
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(0)
    elif "KngUnit" == this.actor.getAnimation():
        this._PersonalLIST = []
        this._PersonalLIST.push(randomInt(-1, 1))
        if save.DummyNumber5 == 3:
            this._PersonalLIST[0] = 0
        this._PersonalLIST.push(randomInt(3, 6))
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(randomFloatBetween(2.2, 2.5))
        this._PersonalLIST.push(save.DummyNumber4)
        if this._PersonalLIST[3] != 3:
            if this._PersonalLIST[3] == 0:
                this.actor.setXVelocity(this._PersonalLIST[4] * this._PersonalLIST[0])
            if this._PersonalLIST[0] == 0:
                this.actor.growTo(200 * pow(-1, randomInt(1, 2))
                  / 100, 2, 1.4, Easing.elasticOut)
                this.actor.setCurrentFrame(floor(22 * this._PersonalLIST[2]))
            else:
                this.actor.growTo(round(200 * this._PersonalLIST[0])
                  / 100, 2, 1.4, Easing.elasticOut)
                this.actor.setCurrentFrame(floor(9 + 22 * this._PersonalLIST[2]))
            this.actor.sendToBack()
            this.actor.moveToTop()
    elif "tribesman" == this.actor.getAnimation():
        this._PersonalLIST = []
        this._PersonalLIST.push(randomInt(-1, 1))
        if save.DummyNumber5 == 3:
            this._PersonalLIST[0] = 0
        this._PersonalLIST.push(randomInt(3, 6))
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(randomFloatBetween(2.2, 2.5))
        this._PersonalLIST.push(0)
        this._PersonalLIST.push("")
        this._PersonalLIST.push("")
        this._PersonalNUM = 0
        if this._PersonalLIST[3] != 3:
            if this._PersonalLIST[3] == 0:
                this.actor.setXVelocity(this._PersonalLIST[4] * this._PersonalLIST[0])
            if this._PersonalLIST[0] == 0:
                this.actor.growTo(200 * pow(-1, randomInt(1, 2))
                  / 100, 2, 1.4, Easing.elasticOut)
                this.actor.setCurrentFrame(floor(20 * this._PersonalLIST[2]))
            else:
                this.actor.growTo(round(200 * this._PersonalLIST[0])
                  / 100, 2, 1.4, Easing.elasticOut)
                this.actor.setCurrentFrame(floor(8 + 20 * this._PersonalLIST[2]))
            this.actor.sendToBack()
            this.actor.moveToTop()
    if "Ballio" != this.actor.getAnimation() and "Ballot2" == this.actor.getAnimation():
        this._PersonalLIST = []
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(0)
        runLater(50, this.actor):
            this._PersonalLIST[0] = save.PixelHelperActor[25].ActorEvents_670._UIinventory15[77]
            this._PersonalLIST[1] = 1
            GrowImgInstREAL(this._PersonalLIST[0], 1, 1, 1, "OriginCentered")
            attachImageToActor(
                this._PersonalLIST[0], this.actor, 8,
                floor(3 * Trigg("sin", 50, 0.75) - 30), 1
            )
this.addListener(
    this.actor.whenMousedOver,
    v(this, this._event_Pressed)
)
this.addListener(
    this.actor.whenMousedOver,
    v(this, this._event_Release)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Click)
)
runPeriodically(
    100,
    v(this, this._event_01sec), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Drawing)
)
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `PlaySound`, `Stuff2`, `Summoning`, `Trigg`, `addImgInst`, `addListener`, `anchorToScreen`, `charAt`, `disableActorDrawing`, `fadeTo`, `getAnimation`, `getCurrentFrame`, `getNumFrames`, `getValue`, `getXCenter`, `getY`, `getZIndex`, `get_alpha`, `growTo`, `indexOf`, `makeAlwaysSimulate`, `moveBy`, `moveToTop`, `push`, `sendToBack`, `setAnimation`, `setCurrentFrame`, `setX`, `setXVelocity`, `setY`, `setZIndex`, `set_alpha`, `split`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText2`, `DummyText3`, `Holes`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `Research`, `RoyalG`, `Spelunk`  
