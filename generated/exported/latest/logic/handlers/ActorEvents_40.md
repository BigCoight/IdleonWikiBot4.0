# ActorEvents_40

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `ExpBarHues[*]`, `RANDOlist[60]`

```python
UserInfo_entry = str(save.UserInfo[0])
this._Animation = save.PopupType
this._DummyNumbo = save.DummyNumber
this._IncomingDMG = save.DummyNumber4
this._Textorama = save.DummyText2
this._TalOrbs = []
if this._Animation == 6:
    this._Textorama = save.DummyText2
    this._ImgInst = addImgInst(this._Textorama + ".png")
elif this._Animation == 0:
    this._ImgInst = addImgInst(save.DummyText2)
    setOriginForImage(
        this._ImgInst,
        this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
        this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
    )
    this._ImgInst.set_alpha(0)
    if "DungCredits1.png" == this._Textorama:
        attachImageToActor(this._ImgInst, this.actor, 74, -12, 1)
    else:
        attachImageToActor(this._ImgInst, this.actor, 82, -2, 1)
    AdjustImgInst("height", this._ImgInst, 50)
    AdjustImgInst("width", this._ImgInst, 50)
    GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
    if Engine.SCALE == 1:
        setXForImage(
            this._ImgInst,
            round(
                this._ImgInst.get_x() / Engine.SCALE
                - this._ImgInst.get_width() / Engine.SCALE / 4 * -3
            )
        )
        setYForImage(
            this._ImgInst,
            round(
                this._ImgInst.get_y() / Engine.SCALE
                - this._ImgInst.get_height() / Engine.SCALE / 4 * -3
            )
        )
    runLater(130, this.actor):
        moveImageBy(this._ImgInst, 0, -15, 0.4, Easing.quadOut)
        fadeImageTo(this._ImgInst, 1, 0.7, Easing.linear)
    if this._DummyNumbo == 0:
        this._TalOrbs.push(addImgInst("TalOrb.png"))
        GrowImgInstREAL(this._TalOrbs[0], 1, 1, 1, "OriginCentered")
        AdjustImgInst("height", this._TalOrbs[0], 0)
        AdjustImgInst("width", this._TalOrbs[0], 0)
        this._TalOrbs.push(addImgInst("TalOrb.png"))
        GrowImgInstREAL(this._TalOrbs[1], 1, 1, 1, "OriginCentered")
        AdjustImgInst("height", this._TalOrbs[1], 0)
        AdjustImgInst("width", this._TalOrbs[1], 0)
        this._TalOrbs.push(addImgInst("TalOrb.png"))
        GrowImgInstREAL(this._TalOrbs[2], 1, 1, 1, "OriginCentered")
        AdjustImgInst("height", this._TalOrbs[2], 0)
        AdjustImgInst("width", this._TalOrbs[2], 0)
        i = 0
        while i < 3:
            s = [i++]
            runLater(100 * s[0], this.actor) with i = s given n:
                attachImageToActor(this._TalOrbs[i[0]], this.actor, 33, 1, 1)
                GrowImgInstREAL(this._TalOrbs[i[0]], 50, 50, 1, "Bounce Out")
                moveImageBy(this._TalOrbs[i[0]], randomInt(15, 30)
                  * pow(-1, i[0]), randomInt(-9, -35), 0.8, Easing.quadOut)
                runLater(1700, this.actor) with i = i:
                    moveImageTo(
                        this._TalOrbs[i[0]],
                        (
                            713
                            - (
                                this.actor.getX()
                                - getScreenX()
                            )
                        ) / 2 - 18,
                        (
                            508
                            - (
                                this.actor.getY()
                                - getScreenY()
                            )
                        ) / 2 + 14, 2, Easing.backIn
                    )
        i = 0
        while i < 3:
            s = [i++]
            runLater(100 * s[0], this.actor) with i = s given n:
                runLater(3700, this.actor) with i = i:
                    if i[0] >= 1:
                        setYForImage(
                            save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"), 476
                        )
                    moveImageTo(
                        save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"), 619, 465, 0.4, Easing.quadOut
                    )
                    PlaySound("aLilDing")
                    runLater(400, this.actor):
                        moveImageTo(
                            save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"), 619, 480, 0.3, Easing.quadIn
                        )
elif this._Animation == 175:
    this.actor.anchorToScreen()
elif this._Animation == 7:
    this.actor.anchorToScreen()
    this._ImgInst = addImgInst("UIlilbox.png")
    this._UniqueNum = randomInt(1, 360)
    attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
    moveImageBy(
        this._ImgInst,
        Math.sin(0.01745329251994278 * this._UniqueNum) * randomInt(6, 20),
        Math.cos(0.01745329251994278 * this._UniqueNum)
          * randomInt(18, 23), 0.7, Easing.quadOut
    )
    runLater(1000 * this._DummyNumbo, this.actor) given i:
        moveImageTo(
            this._ImgInst, 100 * (this._IncomingDMG - 4 * floor(this._IncomingDMG / 4))
              - 85
            - (this.actor.getX() - 126), 136
              + 107 * (floor(this._IncomingDMG / 4) - 3 * floor(this._IncomingDMG / 12))
            - (
                this.actor.getY()
                - getScreenY()
            ), 2, Easing.quadIn
        )
        runLater(1800, this.actor):
            fadeImageTo(this._ImgInst, 0, 0.2, Easing.linear)
        runLater(2050, this.actor):
            recycleActor(this.actor)
elif this._Animation == 8:
    this.actor.anchorToScreen()
    this._ImgInst = addImgInst("UIorderz.png")
    attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
    setOriginForImage(
        this._ImgInst,
        this._ImgInst.get_width() / Engine.SCALE / Engine.SCALE, 0
    )
    setXForImage(
        this._ImgInst,
        round(
            this._ImgInst.get_x() / Engine.SCALE
            - this._ImgInst.get_width() / Engine.SCALE / 3 * 3
        )
    )
    GrowImgInstREAL(this._ImgInst, 0, 100, 1.5, "none")
    runLater(1500, this.actor):
        recycleActor(this.actor)
elif this._Animation == 9:
    this.actor.anchorToScreen()
    if save.PixelHelperActor[5].ActorEvents_232._GenINFO[13] == 1:
        this._ImgInst = addImgInst("UIorderzz2.png")
    else:
        this._ImgInst = addImgInst("UIorderzz.png")
    attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
    i = 0
    this._DummyNumbo = 0
    while i < 15:
        s = [i++]
        runLater(1000 * (0.05 + 0.14 * s[0]), this.actor) with i = s:
            moveImageBy(this._ImgInst, 9
              + 4 * pow(-1, i[0]), 16 * pow(-1, i[0]), 0.14, Easing.linear)
    runLater(1400, this.actor):
        fadeImageTo(this._ImgInst, 0, 0.3, Easing.linear)
    runLater(1700, this.actor):
        recycleActor(this.actor)
elif this._Animation == 10:
    this.actor.anchorToScreen()
    if this._DummyNumbo == 0:
        this._ImgInst = addImgInst("AlchEffectA.png")
    elif this._DummyNumbo == 1:
        this._ImgInst = addImgInst("AlchEffectB.png")
    if save.PixelHelperActor[5].ActorEvents_232._GenINFO[20] == 20:
        setFilterForImage(
            this._ImgInst,
            createHueFilter(260)
        )
    elif save.PixelHelperActor[5].ActorEvents_232._GenINFO[20] != 21:
        if save.PixelHelperActor[5].ActorEvents_232._GenINFO[20] == 22:
            setFilterForImage(
                this._ImgInst,
                createHueFilter(172)
            )
        else:
            setFilterForImage(
                this._ImgInst,
                createHueFilter(295)
            )
    setOriginForImage(
        this._ImgInst, 0,
        this._ImgInst.get_height() / Engine.SCALE / Engine.SCALE
    )
    attachImageToActor(
        this._ImgInst,
        save.PixelHelperActor[5],
        floor(save.PixelHelperActor[5].ActorEvents_232._DummyList[0]),
        floor(
            save.PixelHelperActor[5].ActorEvents_232._DummyList[1]
            - this._ImgInst.get_height() / Engine.SCALE / Engine.SCALE
        ), 1
    )
    setOrderForImage(
        this._ImgInst,
        getOrderForImage(save.PixelHelperActor[5].ActorEvents_232._UIinventory6[25]) + 1
    )
    this._ImgInst.set_rotation(this._IncomingDMG)
    if this._DummyNumbo == 0:
        spinImageBy(this._ImgInst, 175, 3.3, Easing.linear)
    else:
        spinImageBy(this._ImgInst, 360, 3.3, Easing.linear)
    runLater(2500, this.actor):
        fadeImageTo(this._ImgInst, 0, 0.8, Easing.linear)
    runLater(3300, this.actor):
        removeImage(this._ImgInst)
        recycleActor(this.actor)
elif this._Animation == 11:
    this.actor.anchorToScreen()
    this._ImgInst = if this._DummyNumbo == 0
        then addImgInst(this._Textorama + ".png")
        else addImgInst(this._Textorama + "_x1.png")
    if this._IncomingDMG == 1:
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this._ImgInst.set_scaleX(0)
        this._ImgInst.set_scaleY(0)
    if "SF2" == this._Textorama:
        attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
    else:
        attachImageToActor(
            this._ImgInst,
            save.PixelHelperActor[5],
            floor(this.actor.getX() - 18),
            floor(this.actor.getY() - 18), 1
        )
    if this._IncomingDMG == 1:
        GrowImgInstREAL(this._ImgInst, 100, 100, 1, "Bounce Out")
    runLater(2500, this.actor):
        if this._IncomingDMG == 1:
            GrowImgInstREAL(this._ImgInst, 0, 0, 0.5, "Normal In")
        else:
            fadeImageTo(this._ImgInst, 0, 0.8, Easing.linear)
    runLater(3300, this.actor):
        removeImage(this._ImgInst)
        recycleActor(this.actor)
    this.actor.setAnimation("5")
if this._Animation != 11:
    if this._Animation > 100:
        this.actor.setAnimation("100")
    elif this._Animation > 5:
        this.actor.setAnimation("5")
    else:
        this.actor.setAnimation(str(this._Animation))
    if this._Animation == 6:
        this._PlayerNameAttached = save.DummyText
    if save.DummyNumber != 0
        and "3" != this.actor.getAnimation()
        and "4" != this.actor.getAnimation():
        if CustomLists.ExpBarHues[floor(save.DummyNumber)] == -999:
            this.actor.setFilter([createSaturationFilter(20)])
        elif CustomLists.ExpBarHues[floor(save.DummyNumber)] == -500:
            this.actor.setFilter([createGrayscaleFilter()])
        elif save.DummyNumber == 18:
            this.actor.setFilter([createSaturationFilter(0)])
        else:
            this.actor.setFilter([createHueFilter(CustomLists.ExpBarHues[floor(save.DummyNumber)])])
    if this._Animation == 0:
        this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
        this.actor.growTo(2, 2, 0.05, Easing.linear)
        runLater(3700, this.actor):
            this.actor.fadeTo(0, 0.6, Easing.linear)
            runLater(2700, this.actor):
                recycleActor(this.actor)
    elif this._Animation == 5:
        this.actor.anchorToScreen()
        this._ImgInst = addImgInst("PopupNum" + this._DummyNumbo + ".png")
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this._ImgInst.set_scaleX(0)
        this._ImgInst.set_scaleY(0)
        this.actor.setYVelocity(-4)
        attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
        GrowImgInstREAL(this._ImgInst, 100, 100, 0.9, "Bounce Out")
        runLater(1100, this.actor):
            fadeImageTo(this._ImgInst, 0, 0.4, Easing.linear)
            runLater(700, this.actor):
                removeImage(this._ImgInst)
                recycleActor(this.actor)
    elif this._Animation == 1:
        this.actor.set_alpha(0.8)
        this.actor.fadeTo(0, 0.01, Easing.linear)
        this.actor.growTo(1, 2, 0.65, Easing.linear)
        runLater(50, this.actor):
            this.actor.fadeTo(1, 0.4, Easing.linear)
        runLater(1500, this.actor):
            this.actor.growTo(1, 1, 0.6, Easing.linear)
            this.actor.fadeTo(0, 0.8, Easing.linear)
        runLater(2400, this.actor):
            recycleActor(this.actor)
    elif this._Animation == 2:
        this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
        this.actor.fadeTo(0, 0.05, Easing.linear)
        this.actor.growTo(2, 2, 0.05, Easing.linear)
        runLater(100, this.actor):
            this.actor.fadeTo(1, 0.45, Easing.linear)
            n = this.attributeTweens._UniqueNum
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._UniqueNum = n.value
                this.attributeTweens._UniqueNum = n
            n.tween(this._UniqueNum, -15, Easing.linear, 400)
        runLater(500, this.actor):
            n = this.attributeTweens._UniqueNum
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._UniqueNum = n.value
                this.attributeTweens._UniqueNum = n
            n.tween(this._UniqueNum, -30, Easing.linear, 1600)
        runLater(2100, this.actor):
            this.actor.fadeTo(0, 0.45, Easing.linear)
            n = this.attributeTweens._UniqueNum
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._UniqueNum = n.value
                this.attributeTweens._UniqueNum = n
            n.tween(this._UniqueNum, -45, Easing.linear, 500)
        runLater(2600, this.actor):
            recycleActor(this.actor)
    elif this._Animation == 3:
        this.actor.anchorToScreen()
        this.actor.disableActorDrawing()
        runLater(1920, this.actor):
            recycleActor(this.actor)
    elif this._Animation == 4:
        this.actor.fadeTo(0.5, 2, Easing.linear)
        this.actor.anchorToScreen()
        this.actor.disableActorDrawing()
        runLater(4000, this.actor):
            recycleActor(this.actor)
    else:
        this._Animation
if this._Animation > 100:
    if this._Animation != 137 and this._Animation != 138:
        this.actor.anchorToScreen()
    this.actor.moveToLayer(Script.engine.getLayerByName("Fronte"))
    this.actor.moveToTop()
    if not ("GemShop" == getCurrentSceneName()
        or this._Animation >= 183
        or this._Animation == 137
        or this._Animation == 138
        or this._Animation == 153
        or this._Animation == 154
        or this._Animation == 155
        or this._Animation == 175
        or this._Animation == 177
        or this._Animation == 179
        or this._Animation == 180
        or this._Animation == 161
        or this._Animation == 166):
        this.actor.setX(
            getMouseX() - 30
        )
        this.actor.setY(
            getMouseY() - 30
        )
        if "PlayerSelect" == getCurrentSceneName():
            this.actor.setX(
                getMouseX() - 40
            )
            this.actor.setY(
                getMouseY() - 40
            )
    if this._Animation == 102:
        this.actor.setYVelocity(-6)
        this._dummynumber2 = 5
        this._ImgInst = addImgInst("NewItemAnimation1.png")
        this.actor.setX(round(this.actor.getX()
          - this._ImgInst.get_width()
          / Engine.SCALE / 2 + 20))
        this.actor.setY(round(this.actor.getY()
          - this._ImgInst.get_height()
          / Engine.SCALE / 2))
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this._ImgInst.set_scaleX(0)
        this._ImgInst.set_scaleY(0)
    elif this._Animation == 103:
        this.actor.setYVelocity(-4)
        this._dummynumber2 = 4
        this._ImgInst = addImgInst("OldItemAnimation1.png")
        this.actor.setX(round(this.actor.getX()
          - this._ImgInst.get_width()
          / Engine.SCALE / 2 + 20))
        this.actor.setY(round(this.actor.getY()
          - this._ImgInst.get_height()
          / Engine.SCALE / 2))
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
    elif this._Animation in (104, 112, 132, 133, 135, 136, 147, 170, 148):
        this.actor.setYVelocity(-6)
        this._dummynumber2 = 5
        if this._Animation == 104:
            this._ImgInst = addImgInst("CapInc.png")
            PlaySound("Comp_Beep1")
        elif this._Animation == 112:
            this._ImgInst = addImgInst("SF1.png")
        elif this._Animation == 132:
            this._ImgInst = addImgInst("InvInc.png")
            PlaySound("Comp_Beep1")
        elif this._Animation == 133:
            this._ImgInst = addImgInst("dblexp.png")
            this._DummyNumbo = CustomLists.ExpBarHues[floor(this._DummyNumbo)]
        elif this._Animation == 135:
            this._ImgInst = addImgInst("TRpop.png")
        elif this._Animation == 136:
            this._ImgInst = addImgInst("NewTab.png")
        elif this._Animation == 147:
            this._ImgInst = addImgInst("Popup12.png")
        elif this._Animation == 148:
            this._ImgInst = addImgInst("Popup13.png")
        elif this._Animation == 170:
            this._ImgInst = addImgInst("Popup24.png")
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this.actor.setX(round(this.actor.getX()
          - this._ImgInst.get_width()
          / Engine.SCALE / 2 + 20))
        this.actor.setY(round(this.actor.getY()
          - this._ImgInst.get_height()
          / Engine.SCALE / 2))
        this._ImgInst.set_scaleX(0)
        this._ImgInst.set_scaleY(0)
    elif str(this._Animation) in CustomLists.RANDOlist[60]:
        this.actor.setYVelocity(-4)
        this._dummynumber2 = 4
        if this._Animation == 105:
            this._ImgInst = addImgInst("AlUse.png")
        elif this._Animation == 110:
            this._ImgInst = addImgInst("PopupCntE.png")
        elif this._Animation == 111:
            this._ImgInst = addImgInst("moreMP.png")
        elif this._Animation == 113:
            this._ImgInst = addImgInst("SF2.png")
        elif this._Animation == 130:
            this._ImgInst = addImgInst("uiCraft1.png")
        elif this._Animation == 131:
            this._ImgInst = addImgInst("uiCraft2.png")
        elif this._Animation == 134:
            this._ImgInst = addImgInst("popupNum10.png")
        elif this._Animation == 137:
            this._ImgInst = addImgInst("PopupNum11.png")
        elif this._Animation == 138:
            this._ImgInst = addImgInst("PopupNum12.png")
        elif this._Animation == 142:
            this._ImgInst = addImgInst("FullInventPopup.png")
        elif this._Animation == 143:
            this._ImgInst = addImgInst("PopupNum13.png")
        elif this._Animation == 144:
            this._ImgInst = addImgInst("PopupG.png")
        elif this._Animation == 146:
            this._ImgInst = addImgInst("Popup11.png")
        elif this._Animation == 149:
            this._ImgInst = addImgInst("PopupNum14.png")
        elif this._Animation == 152:
            this._ImgInst = addImgInst("Popup14.png")
        elif this._Animation == 153:
            this._ImgInst = addImgInst("Popup15.png")
        elif this._Animation == 154:
            this._ImgInst = addImgInst("Popup16.png")
        elif this._Animation == 155:
            this._ImgInst = addImgInst("Popup17.png")
        elif this._Animation == 156:
            this._ImgInst = addImgInst("Popup18.png")
        elif this._Animation == 157:
            this._ImgInst = addImgInst("Popup19.png")
        elif this._Animation == 159:
            this._ImgInst = addImgInst("PopupNum16.png")
        elif this._Animation == 161:
            if Language() >= 0:
                this._ImgInst = addImgInst(
                    "PopupNum18"
                    + save.Number2Letter[floor(Language())] + ".png"
                )
            else:
                this._ImgInst = addImgInst("PopupNum18.png")
        elif this._Animation == 164:
            this._ImgInst = addImgInst("Popup21.png")
        elif this._Animation == 165:
            this._ImgInst = addImgInst("Popup22.png")
        elif this._Animation == 166:
            this._ImgInst = addImgInst("PopupNum19.png")
        elif this._Animation == 167:
            this._ImgInst = addImgInst("Popup23.png")
        elif this._Animation == 168:
            this._ImgInst = addImgInst("PopupNum20.png")
        elif this._Animation == 171:
            this._ImgInst = addImgInst("PopupNum21.png")
        elif this._Animation == 174:
            this._ImgInst = addImgInst("PopupCr5.png")
        elif this._Animation == 178:
            this._ImgInst = addImgInst("Popup28.png")
        elif this._Animation == 179:
            this._ImgInst = addImgInst("Popup29.png")
        elif this._Animation == 180:
            this._ImgInst = addImgInst("Popup30.png")
        elif this._Animation == 182:
            this._ImgInst = addImgInst("Popup31.png")
        elif this._Animation == 183:
            this._ImgInst = addImgInst("Popup32.png")
        elif this._Animation == 186:
            this._ImgInst = addImgInst("PopupNum23.png")
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        if this._Animation != 161
            and this._Animation != 166
            and this._Animation != 183
            and this._Animation != 186:
            this.actor.setX(round(this.actor.getX()
              - this._ImgInst.get_width()
              / Engine.SCALE / 2 + 30))
            this.actor.setY(round(this.actor.getY()
              - this._ImgInst.get_height()
              / Engine.SCALE / 2))
    elif this._Animation in (150, 151, 162, 169, 177, 181, 184, 185):
        this.actor.anchorToScreen()
        this.actor.setYVelocity(-4)
        this._dummynumber2 = 4
        if this._Animation == 150:
            this._ImgInst = addImgInst("PopupNum15.png")
        elif this._Animation == 151:
            this._ImgInst = addImgInst("PopupNum16.png")
        elif this._Animation == 162:
            this._ImgInst = addImgInst("PopupNum17.png")
        elif this._Animation == 169:
            this._ImgInst = addImgInst("PopupNum17b.png")
        elif this._Animation == 177:
            this._ImgInst = addImgInst("PopupCaa.png")
        elif this._Animation == 181:
            this._ImgInst = addImgInst("PopupNum17c.png")
        elif this._Animation == 184:
            this._ImgInst = addImgInst("Popup33.png")
        elif this._Animation == 185:
            this._ImgInst = addImgInst("Popup34.png")
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        this.actor.setX(round(this.actor.getX()
          - this._ImgInst.get_width()
          / Engine.SCALE / 2 + 30))
        this.actor.setY(round(this.actor.getY()
          - this._ImgInst.get_height()
          / Engine.SCALE / 2))
    elif this._Animation == 106 or this._Animation == 176:
        this.actor.setYVelocity(-4)
        this._dummynumber2 = 4
        this._ImgInst = if this._Animation == 176
            then addImgInst("Blank.png")
            else addImgInst("PopupCnt.png")
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this.actor.setX(round(this.actor.getX()
          - this._ImgInst.get_width()
          / Engine.SCALE / 2 + 20))
        this.actor.setY(round(max(25, this.actor.getY()
          - this._ImgInst.get_height()
          / Engine.SCALE / 2)))
    elif this._Animation == 107 or this._Animation == 108 or this._Animation == 163:
        this.actor.setYVelocity(-6)
        this._dummynumber2 = 5
        if this._Animation == 107:
            this._ImgInst = addImgInst("TalL.png")
            PlaySound("Comp_Beep1")
        elif this._Animation == 108:
            this._ImgInst = addImgInst("TalB.png")
            PlaySound("Comp_Beep1")
        elif this._Animation == 163:
            this._ImgInst = addImgInst("PopupCantSell.png")
        this.actor.setX(round(this.actor.getX()
          - this._ImgInst.get_width()
          / Engine.SCALE / 2 + 20))
        this.actor.setY(round(this.actor.getY()
          - this._ImgInst.get_height()
          / Engine.SCALE / 2))
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this._ImgInst.set_scaleX(0)
        this._ImgInst.set_scaleY(0)
    elif this._Animation in (109, 160, 139, 140, 145, 172, 173, 175, 177):
        this.actor.setYVelocity(-4)
        this._dummynumber2 = 4
        this._ImgInst = if this._Animation == 109
            then addImgInst("popupCr.png") else if this._Animation == 139
            then addImgInst("PopupCr2.png") else if this._Animation == 145
            then addImgInst("PopupCr4.png") else if this._Animation == 160
            then addImgInst("Popup20.png") else if this._Animation == 172
            then addImgInst("Popup26.png") else if this._Animation == 173
            then addImgInst("PopupNum22.png") else if this._Animation == 175
            then addImgInst("PopupVillagerLV.png")
            else addImgInst("PopupCr3.png")
        this.actor.setX(round(this.actor.getX()
          - this._ImgInst.get_width()
          / Engine.SCALE / 2))
        this.actor.setY(round(this.actor.getY()
          - this._ImgInst.get_height()
          / Engine.SCALE / 2))
        setOriginForImage(
            this._ImgInst,
            this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
            this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this._ImgInst.set_scaleX(0)
        this._ImgInst.set_scaleY(0)
    else:
        this._ImgInst = addImgInst("Blank.png")
    if this._Animation == 175:
        this.actor.setYVelocity(0)
    else:
        for index in range(floor(this._dummynumber2)):
            runLater(100 * (index + 1), this.actor):
                this.actor.setYVelocity(
                    this.actor.getYVelocity() + 1
                )
    if this._DummyNumbo != 0:
        setFilterForImage(
            this._ImgInst,
            createHueFilter(this._DummyNumbo)
        )
    if this._Animation in (150, 151, 162, 169, 181):
        attachImageToHUD(
            this._ImgInst,
            floor(this.actor.getX()),
            floor(this.actor.getY())
        )
        moveImageBy(this._ImgInst, 0, -20, 2, Easing.linear)
    else:
        attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
    if this._ImgInst.get_width() / Engine.SCALE < 0.05:
        this._ImgInst.set_scaleX(1)
        this._ImgInst.set_scaleY(1)
        GrowImgInstREAL(this._ImgInst, 1, 1, 1, "RepositionImgInst_Centered")
        this._ImgInst.set_scaleX(0)
        this._ImgInst.set_scaleY(0)
    if Engine.SCALE != 2:
        setXForImage(
            this._ImgInst,
            this._ImgInst.get_x() / Engine.SCALE
            - this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE)
        )
        setYForImage(
            this._ImgInst,
            this._ImgInst.get_y() / Engine.SCALE
            - this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
        )
    if this._Animation == 175:
        GrowImgInstREAL(this._ImgInst, 100, 100, 2, "Bounce Out")
    else:
        GrowImgInstREAL(this._ImgInst, 100, 100, 0.9, "Bounce Out")
    if this._Animation == 166 or this._Animation == 186:
        runLater(9000, this.actor):
            fadeImageTo(this._ImgInst, 0, 0.6, Easing.linear)
            runLater(700, this.actor):
                removeImage(this._ImgInst)
                recycleActor(this.actor)
    elif this._Animation == 175:
        runLater(4000, this.actor):
            fadeImageTo(this._ImgInst, 0, 0.6, Easing.linear)
            runLater(700, this.actor):
                removeImage(this._ImgInst)
                recycleActor(this.actor)
    elif this._Animation == 182:
        runLater(7000, this.actor):
            fadeImageTo(this._ImgInst, 0, 0.6, Easing.linear)
            runLater(700, this.actor):
                removeImage(this._ImgInst)
                recycleActor(this.actor)
    else:
        runLater(2000, this.actor):
            fadeImageTo(this._ImgInst, 0, 0.6, Easing.linear)
            runLater(700, this.actor):
                removeImage(this._ImgInst)
                recycleActor(this.actor)
if this._Animation == 6:
    this._ImgInst.set_alpha(0)
    setOriginForImage(
        this._ImgInst,
        this._ImgInst.get_width() / Engine.SCALE / (2 * Engine.SCALE),
        this._ImgInst.get_height() / Engine.SCALE / (2 * Engine.SCALE)
    )
    if Dungon() == 2 or Dungon() == 3:
        this.actor.makeAlwaysSimulate()
    else:
        if save.QuestComplete.Fishpaste972 == 0:
            if "Fish2" == str(this._Textorama):
                save.QuestStatus.Fishpaste972[0] += 1
            else:
                save.QuestStatus.Fishpaste972[0] = 0
        if save.OtherPlayers[this._PlayerNameAttached].ActorEvents_20._PlayerDirection == 1:
            AdjustImgInst("width", this._ImgInst, -100)
    attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
    runLater(300, this.actor) given i:
        if Dungon() == 2 or Dungon() == 3:
            this.actor.setYVelocity(-95)
            i = 0
            while i < 13:
                s = [i++]
                runLater(1000 * (0.05 + 0.15 * s[0]), this.actor) with t = s:
                    if t[0] < 10:
                        this.actor.setYVelocity(
                            this.actor.getYVelocity() + 10
                        )
                    else:
                        this.actor.setYVelocity(
                            this.actor.getYVelocity() + 3
                        )
                    if t[0] == 11:
                        this.actor.setXVelocity(0)
            this.actor.setXVelocity(randomInt(-12, 12))
        else:
            this.actor.setYVelocity(-48)
            for index2 in range(17):
                runLater(1000 * (0.05 + 0.15 * index2), this.actor):
                    this.actor.setYVelocity(
                        this.actor.getYVelocity() + 8
                    )
            this.actor.setXVelocity(
                8
                * (-2 * save.OtherPlayers[this._PlayerNameAttached].ActorEvents_20._PlayerDirection
                  + 1)
            )
        fadeImageTo(this._ImgInst, 1, 0.2, Easing.linear)
        if Dungon() == 2 or Dungon() == 3:
            runLater(5300, this.actor) given i:
                i = save.OtherPlayers
                if abs(i[UserInfo_entry].getXCenter() - (this.actor.getX() + 36)) < 40:
                    if this._IncomingDMG > 0:
                        if Dungon() == 3:
                            if this._IncomingDMG == 2:
                                i = save.OtherPlayers
                                r = i[UserInfo_entry].ActorEvents_20._PlayerNode
                                i = save.OtherPlayers
                                temp = i[UserInfo_entry].getXCenter() - 16
                                i = save.OtherPlayers
                                temp += 45 * (2 * i[UserInfo_entry].ActorEvents_20._PlayerDirection
                                  - 1)
                                i = save.OtherPlayers
                                DropSomething("Fish3D", 1, 0, 0, 0, r, 0, temp, i[UserInfo_entry].ActorEvents_20._PlayerNode)
                            else:
                                i = save.OtherPlayers
                                r = i[UserInfo_entry].ActorEvents_20._PlayerNode
                                i = save.OtherPlayers
                                temp = i[UserInfo_entry].getXCenter() - 16
                                i = save.OtherPlayers
                                temp += 45 * (2 * i[UserInfo_entry].ActorEvents_20._PlayerDirection
                                  - 1)
                                i = save.OtherPlayers
                                DropSomething("Fish1D", 1, 0, 0, 0, r, 0, temp, i[UserInfo_entry].ActorEvents_20._PlayerNode)
                        else:
                            save.DummyNumberSafe = DungeonCalc(
                                "DungeonScoreAdd", this._IncomingDMG
                                * max(1, 3 - (DungeonStat("PartySize") - 1) / 2)
                            )
                    else:
                        cache.DNSM.HurtPlayerDN = 1
                        if save.PixelHelperActor[4].ActorEvents_229._GenInfo[0] < 0.1:
                            this._DummyText = str(DealDmgToPlayer(abs(this._IncomingDMG), "none", "none"))
                    save.DummyNumber3 = randomInt(240, 300)
                    this.actor.setVelocity(
                        save.DummyNumber3, randomInt(14, 17)
                    )
                    if save.DummyNumber3 < 290:
                        spinImageTo(this._ImgInst, -330, 0.5, Easing.linear)
                    else:
                        spinImageTo(this._ImgInst, 330, 0.5, Easing.linear)
                    fadeImageTo(this._ImgInst, 0, 0.45, Easing.linear)
                    runLater(500, this.actor):
                        recycleActor(this.actor)
                else:
                    runLater(1000, this.actor):
                        fadeImageTo(this._ImgInst, 0, 0.45, Easing.linear)
                        runLater(500, this.actor):
                            recycleActor(this.actor)
        else:
            runLater(1400, this.actor) given i:
                i = save.OtherPlayers
                if abs(i[UserInfo_entry].getXCenter() - (this.actor.getX() + 36)) < 40:
                    cache.DNSM.HurtPlayerDN = 1
                    if save.PixelHelperActor[4].ActorEvents_229._GenInfo[0] < 0.1:
                        this._DummyText = str(DealDmgToPlayer(this._IncomingDMG, "none", "none"))
                    save.DummyNumber3 = randomInt(240, 300)
                    this.actor.setVelocity(
                        save.DummyNumber3, randomInt(14, 17)
                    )
                    if save.DummyNumber3 < 290:
                        spinImageTo(this._ImgInst, -330, 0.5, Easing.linear)
                    else:
                        spinImageTo(this._ImgInst, 330, 0.5, Easing.linear)
                fadeImageTo(this._ImgInst, 0, 0.45, Easing.linear)
            runLater(1850, this.actor) given t:
                save.DummyNumber2 = 1
                for s in range(floor(save.DummyNumber2)):
                    save.dummyActor = []
                    save.dummyActor.push(s)
                    save.dummyActor.push(
                        save.DummyNumber2 - 1
                    )
                    save.dummyActor.push(save.OtherPlayers[this._PlayerNameAttached].ActorEvents_20._PlayerNode)
                    save.dummyActor.push(0)
                    save.dummyDisplayPopup = str(this._Textorama)
                    s = Engine.engine
                    save.DummyNumber = round(SkillStats("FishingOreValue"))
                    createRecycledActor(
                        getActorType(44),
                        this.actor.getX() - 18,
                        save.NodeY[floor(save.dummyActor[2])] - 36, 0
                    )
                recycleActor(this.actor)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Drawing)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Updating)
)
```

**Uses:** `AdjustImgInst`, `DealDmgToPlayer`, `DropSomething`, `DungeonCalc`, `DungeonStat`, `Dungon`, `GrowImgInstREAL`, `Language`, `PlaySound`, `SkillStats`, `addImgInst`, `addListener`, `anchorToScreen`, `disableActorDrawing`, `doOnUpdate`, `fadeTo`, `getAnimation`, `getLayerByName`, `getValue`, `getX`, `getXCenter`, `getY`, `getYVelocity`, `get_height`, `get_width`, `get_x`, `get_y`, `growTo`, `makeAlwaysSimulate`, `moveToLayer`, `moveToTop`, `push`, `setAnimation`, `setFilter`, `setVelocity`, `setX`, `setXVelocity`, `setY`, `setYVelocity`, `set_alpha`, `set_rotation`, `set_scaleX`, `set_scaleY`, `tween`, `v`  
**Reads:** `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumberSafe`, `DummyNumbersStatManager`, `DummyText`, `DummyText2`, `NodeY`, `Number2Letter`, `OtherPlayers`, `PixelHelperActor`, `PopupType`, `QuestComplete`, `QuestStatus`, `UserInfo`, `dummyActor`, `dummyDisplayPopup`  
