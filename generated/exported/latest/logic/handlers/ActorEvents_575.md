# ActorEvents_575

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `MapAFKtarget[*]`

```python
setZIndex_value = this.actor.setZIndex(
    save.OriginPixelActor[0].getZIndex() - 1
)
setZIndex_value2 = this.actor.setZIndex(
    save.OriginPixelActor[5].getZIndex() - -1
)
NodeY_entry = save.NodeY[floor(this._DummyfNumberLIST[0])]
MapAFKtarget_entry = str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])
this.actor.makeAlwaysSimulate()
this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
if "OtherPlayerCastedThisBulletLOL71" == save.DummyText2:
    this._Owner = 0
    this._WeaponType = save.WeaponType
    this._MPcode = save.DummyNumber5
    if save.WeaponType in (1, 23, 12, 24, 8, 9, 10, 27):
        this.actor.growTo(
            200
            * min(save.DummyNumber5, 1) / 100, 2, 0.01, Easing.linear
        )
    elif save.WeaponType == 14 or save.WeaponType == 22:
        this.actor.growTo(
            150
            * save.DummyNumber5 / 100, 1.5, 0.01, Easing.linear
        )
    elif save.WeaponType == 10:
        this.actor.growTo(
            -200
            * save.DummyNumber5 / 100, 2, 0.01, Easing.linear
        )
else:
    this._Owner = 1
    this._WeaponType = save.WeaponType
    i = save.OtherPlayers
    this._MPcode = 2 * i[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection - 1
save.DummyText2 = "none"
if this._WeaponType < 100:
    this.actor.setAnimation(str(this._WeaponType))
else:
    this.actor.setAnimation("100")
this._CritStatus = 0
if this.actor.getAnimation() == 1:
    setYVelocity_value = this.actor.setYVelocity(
        this.actor.getYVelocity() + 4
    )
    this.actor.disableActorDrawing()
    this.actor.fadeTo(0, 0.01, Easing.linear)
    runLater(20, this.actor):
        this.actor.enableActorDrawing()
        this.actor.fadeTo(1, 0.2, Easing.linear)
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._TargetEnemy = save.dummyActor[0]
    this._CritStatus = save.DummyNumber2
    runLater(10, this.actor):
        setYVelocity_value
    runLater(90, this.actor):
        setYVelocity_value
    runLater(170, this.actor):
        setYVelocity_value
    runLater(250, this.actor):
        setYVelocity_value
    runLater(330, this.actor):
        setYVelocity_value
    runPeriodically(50, this.actor) given i:
        if this.actor.getY() > save.NodeY[floor(this._CritStatus)] - 36:
            this.actor.setCurrentFrame(1)
            this.actor.setYVelocity(0)
            this.actor.setY(
                save.NodeY[floor(this._CritStatus)] - 36
            )
            save.DummyList = []
            save.DummyList.push(
                Talent(2, 362 = WHALE WALLOP) / 100
            )
            save.DummyText2 = str(CreateDmgPixel(randomInt(2, 3), this._TargetEnemy, save.DummyList))
            this.actor.fadeTo(0, 0.7, Easing.linear)
            runLater(700, this.actor):
                recycleActor(this.actor)
            i.repeats = false
elif this.actor.getAnimation() == 12:
    this.actor.disableActorDrawing()
    this._CritStatus = save.DummyNumber
    this._DummyDistance = save.DummyNumber2
    this._DummyDistanceBEST = save.DummyNumber3
    this._Num1 = randomInt(2, 3)
    if this._Num1 == 4:
        this._Num1 = 3.5
    runLater(1000 * (0.1 + 0.15 * this._DummyDistanceBEST), this.actor) given i:
        if this._DummyDistance == 1:
            this.actor.growTo(100 * this._Num1
              / 100, 100 * this._Num1 / 100, 0, Easing.linear)
        else:
            this.actor.growTo(-100 * this._Num1
              / 100, 100 * this._Num1 / 100, 0, Easing.linear)
        this.actor.enableActorDrawing()
        this.actor.setCurrentFrame(0)
        runLater(400, this.actor) given t:
            for index in range(len(save.MapMonstersList)):
                if Hitscanning(index, this.actor.getXCenter() + 15 * this._Num1 * this._DummyDistance, this.actor.getYCenter() - 20, 26 * this._Num1) == 1:
                    save.DummyList = []
                    save.DummyList.push(
                        Talent(1, 495 = METEOR SHOWER) / 100
                    )
                    save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[index], save.DummyList))
        runLater(1300, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 3:
    this.actor.growTo(3, 3, 0.01, Easing.linear)
    runLater(700, this.actor):
        recycleActor(this.actor)
elif this.actor.getAnimation() == 4:
    if this._Owner == 1:
        this._TargetEnemy = save.dummyActor[0]
        this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
        runLater(250, this.actor):
            this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
        runLater(500, this.actor):
            this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
        runLater(500, this.actor):
            this.actor.setXVelocity(0)
        runLater(950, this.actor) given t:
            save.DummyList = []
            save.DummyList.push(
                Talent(1, 527 = TAMPERED INJECTION) / 100
            )
            save.DummyText = str(CreateDmgPixel(max(1, min(10, pow(save.PixelHelperActor[7].ActorEvents_340._GenINFO[81], 0.3))), this._TargetEnemy, save.DummyList))
            save.PixelHelperActor[7].ActorEvents_340._GenINFO[81] = 0
    runLater(1250, this.actor):
        this.actor.fadeTo(0, 0.3, Easing.linear)
        runLater(300, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 5:
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    runLater(900, this.actor):
        this.actor.fadeTo(0, 0.2, Easing.linear)
        runLater(200, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 6:
    this.actor.sendToBack()
    setZIndex_value
    if save.CurrentMap == 216:
        this.actor.moveToTop()
    this.actor.growTo(3, 3, 0.01, Easing.linear)
    this.actor.set_alpha(0.6)
    this._DummyDistance = save.DummyNumber2
    this._DummyDistanceBEST = save.DummyNumber3
    runPeriodically(2000, this.actor) given t:
        for index2 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
            if this._DummyDistanceBEST == save.MapMonstersList[index2].ActorEvents_1._MonsterNODE
                and save.MapMonstersList[index2].ActorEvents_1._PetStatus == 0
                and save.MonsterAlive[index2 + 1] == 1
                and DistanceEqn(this.actor.getXCenter(), 0, save.MapMonstersList[index2].getXCenter(), 0) < 92
                and not ("StatusArc0" in save.MapMonstersList[index2].ActorEvents_1._StatusList or "StatusArc1" in save.MapMonstersList[index2].ActorEvents_1._StatusList or "StatusArc2" in save.MapMonstersList[index2].ActorEvents_1._StatusList):
                save.PixelHelperActor[7].ActorEvents_340._GenINFO[81] += 1
                AddStatusToMonster(
                    "StatusPoison",
                    save.MapMonstersList[index2], 10
                )
    runLater(1000 * this._DummyDistance, this.actor):
        this.actor.fadeTo(0, 0.7, Easing.linear)
        runLater(700, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 7:
    this.actor.sendToBack()
    setZIndex_value
    if save.CurrentMap == 216:
        this.actor.moveToTop()
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._DummyDistance = save.DummyNumber2
    this._DummyDistanceBEST = save.DummyNumber3
    for index3 in range(ceil((Talent(1, 165 = KNIGHTLY DISCIPLE) + 20 * TalentEnh(165 = KNIGHTLY DISCIPLE)) / 4)):
        runLater(1000 * (0.2 + 4.3 * index3), this.actor) given t:
            this.actor.setCurrentFrame(1)
            runLater(660, this.actor):
                save.WeaponType = 25
                save.DummyNumber = -1
                save.DummyNumber5 = -1
                createRecycledActor(
                    getActorType(7), this.actor.getXCenter() + -10
                    + -35, this.actor.getY() + 25, 0
                )
                save.DummyText2 = "none"
                save.WeaponType = 25
                save.DummyNumber = 1
                save.DummyNumber5 = 1
                createRecycledActor(
                    getActorType(7), this.actor.getXCenter() + -10
                    + 35, this.actor.getY() + 25, 0
                )
                save.DummyText2 = "none"
    runLater(
        1000
        * round(
            Talent(1, 165 = KNIGHTLY DISCIPLE) + 20
            * TalentEnh(165 = KNIGHTLY DISCIPLE)
        ), this.actor
    ):
        this.actor.fadeTo(0, 0.6, Easing.linear)
        runLater(650, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 8:
    this.actor.sendToBack()
    setZIndex_value
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    runLater(
        1000
        * max(3, save.DummyNumber2 - 2), this.actor
    ) given i:
        this.actor.fadeTo(0, 2, Easing.linear)
        s = len(this._DummyfNumberLIST)
        for index4 in range(s):
            fadeImageTo(this._DummyfNumberLIST[index4], 0, 2, Easing.linear)
        runLater(2050, this.actor) given t:
            this._DummyDistanceBEST = 0
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] = 0
            for index5 in range(len(this._DummyfNumberLIST)):
                removeImage(this._DummyfNumberLIST[index5])
            recycleActor(this.actor)
    this._DummyDistanceBEST = 1
    this._DummyDistance = 0
    this._DummyfNumberLIST = []
    for r in range(len(str(this._DummyDistance))):
        this._DummyfNumberLIST.push(addImgInst(str(round(this._DummyDistance)).charAt(r)
          + "temp.png"))
        attachImageToActor(
            this._DummyfNumberLIST[r],
            save.OriginPixelActor[4],
            round(this.actor.getX() + 20
              + (12 * r - 6 * len(str(this._DummyDistance)))),
            round(this.actor.getY() + -60), 1
        )
elif this.actor.getAnimation() == 2 or this.actor.getAnimation() == 99999:
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    runLater(1000, this.actor):
        this.actor.disableActorDrawing()
    runLater(3000, this.actor):
        recycleActor(this.actor)
    if this._Owner == 1:
        runLater(2000, this.actor) given e:
            if GetBuffBonuses(135, 1) > 0 and randomFloat() < 0.8:
                save.WeaponType = 2
                e = getActorType(575)
                t = save.OtherPlayers
                n = t[str(save.UserInfo[0])].getX() + 8
                t = save.OtherPlayers
                createRecycledActor(
                    e, n,
                    t[str(save.UserInfo[0])].getY() - -15, 1
                )
        if this.actor.getAnimation() == 2:
            this._MultiArrow = Talent(2, 137 = SERRATED SWIPE)
            this._CritStatus = 0.4
        runLater(1000 * this._CritStatus, this.actor) given t:
            for index6 in range(len(save.MapMonstersList)):
                if not (this._DummyDistance < this._MultiArrow):
                    break
                if save.MonsterAlive[index6 + 1] == 1:
                    if this.actor.getAnimation() == 2:
                        save.DummyNumber2 = 0
                        save.DummyNumber4 = 105
                        save.DummyList2 = []
                        save.DummyList2.push(
                            Talent(1, 137 = SERRATED SWIPE) / 100
                        )
                    else:
                        this.actor.getAnimation()
                    if DistanceEqn(this.actor.getXCenter() + save.DummyNumber2, this.actor.getYCenter() + 18, save.MapMonstersList[index6].getXCenter(), save.MapMonstersList[index6].getYCenter()) < save.DummyNumber4
                        and save.MonsterHP[floor(save.MapMonstersList[index6].ActorEvents_1._MonsterID)] > 0:
                        this._DummyDistance += 1
                        save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[index6], save.DummyList2))
elif this.actor.getAnimation() == 9:
    this.actor.sendToBack()
    setZIndex_value
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._CritStatus = save.DummyNumber2
    runLater(1000 * this._CritStatus, this.actor) given i:
        this.actor.fadeTo(0, 2, Easing.linear)
        runLater(2050, this.actor) given t:
            this._DummyDistanceBEST = 0
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] = 0
            for index7 in range(len(this._DummyfNumberLIST)):
                removeImage(this._DummyfNumberLIST[index7])
            recycleActor(this.actor)
    runPeriodically(380, this.actor) given t:
        if this._DummyDistanceBEST == 1
            and save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] > 0.5:
            for index8 in range(len(save.MapMonstersList)):
                if save.MonsterRespawnTime[floor(save.MapMonstersList[index8].ActorEvents_1._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] > 0
                    and save.MonsterRespawnTime[floor(save.MapMonstersList[index8].ActorEvents_1._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] < save.MapMonstersList[index8].ActorEvents_1._RespawnTime - 2.5:
                    r = save.MonsterDefinitionsGET
                    if "a" not in str(r[save.MapMonstersList[index8].ActorEvents_1._MonsterType].SpecialType):
                        save.MonsterRespawnTime[floor(save.MapMonstersList[index8].ActorEvents_1._MonsterID
                          + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = 0
                        save.PixelHelperActor[8].ActorEvents_481._GenINFO[79] = max(0, round(save.PixelHelperActor[8].ActorEvents_481._GenINFO[79]
                          + -1))
                        break
    this._DummyDistanceBEST = 1
    this._DummyDistance = 0
    this._DummyfNumberLIST = []
    for r in range(len(str(this._DummyDistance))):
        this._DummyfNumberLIST.push(addImgInst(str(round(this._DummyDistance)).charAt(r)
          + "_b.png"))
        attachImageToActor(
            this._DummyfNumberLIST[r],
            save.OriginPixelActor[4],
            round(this.actor.getX() + 20
              + (12 * r - 6 * len(str(this._DummyDistance)))),
            round(this.actor.getY() + -60), 1
        )
elif this.actor.getAnimation() == 13:
    this.actor.sendToBack()
    setZIndex_value
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._CritStatus = save.DummyNumber2
    runLater(1000 * this._CritStatus, this.actor) given i:
        this.actor.fadeTo(0, 2, Easing.linear)
        runLater(2050, this.actor) given t:
            ActionBlock("KillWormholeMobs", "yo", 0, 0)
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[87] += this._DummyDistance
            this._DummyDistanceBEST = 0
            for index9 in range(len(this._DummyfNumberLIST)):
                removeImage(this._DummyfNumberLIST[index9])
            recycleActor(this.actor)
    runPeriodically(380, this.actor):
        pass
    ActionBlock("KillWormholeMobs", "yo", 0, 0)
    runLater(500, this.actor):
        ActionBlock("WormholeMob", MapAFKtarget_entry, 8, 0)
    this._Num1 = save.DummyNumber3
    this._Num2 = 0
    this._DummyDistanceBEST = 1
    this._DummyDistance = 0
    this._DummyfNumberLIST = []
    s = len(str(this._DummyDistance))
    for r in range(s):
        this._DummyfNumberLIST.push(addImgInst(str(round(this._DummyDistance)).charAt(r)
          + "_p.png"))
        attachImageToActor(
            this._DummyfNumberLIST[r],
            save.OriginPixelActor[4],
            round(this.actor.getX() + 24
              + (12 * r - 6 * len(str(this._DummyDistance)))),
            round(this.actor.getY() + -85), 1
        )
    runPeriodically(250, this.actor) given t:
        if this._DummyDistanceBEST == 1 and this._Num2 > 0.5:
            for index10 in range(len(save.MapMonstersList)):
                if save.MonsterRespawnTime[floor(save.MapMonstersList[index10].ActorEvents_1._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] > 0
                    and save.MonsterRespawnTime[floor(save.MapMonstersList[index10].ActorEvents_1._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] < save.MapMonstersList[index10].ActorEvents_1._RespawnTime - 2.5:
                    r = save.MonsterDefinitionsGET
                    if "a" not in str(r[save.MapMonstersList[index10].ActorEvents_1._MonsterType].SpecialType):
                        save.MonsterRespawnTime[floor(save.MapMonstersList[index10].ActorEvents_1._MonsterID
                          + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = 0
                        this._Num2 = round(this._Num2 - 1)
                        save.PixelHelperActor[8].ActorEvents_481._GenINFO[87] += 1
                        break
elif this.actor.getAnimation() == 10:
    this._DummyDistance = save.DummyNumber5
    runLater(530, this.actor):
        save.WeaponType = 34
        save.DummyNumber5 = this._DummyDistance
        createRecycledActor(
            getActorType(7),
            this.actor.getXCenter() - 10 + 38 * (2 * this._DummyDistance - 1),
            this.actor.getYCenter() - 17, 1
        )
    runLater(760, this.actor):
        this.actor.fadeTo(0, 0.15, Easing.linear)
        runLater(160, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 11:
    this._DummyDistance = save.DummyNumber5
    runLater(510, this.actor) given t:
        for index11 in range(ceil(max(1, Talent(2, 316 = SUPPRESSING FIRE)))):
            runLater(1000 * (0.01 + 0.06 * index11), this.actor):
                save.WeaponType = 33
                save.DummyNumber5 = this._DummyDistance
                createRecycledActor(
                    getActorType(7), this.actor.getXCenter() + 5
                    + 40 * (this._DummyDistance - 1), this.actor.getYCenter() - 13, 1
                )
    runLater(1150, this.actor):
        this.actor.fadeTo(0, 0.25, Easing.linear)
        runLater(2260, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 14:
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._TargetEnemy = save.dummyActor[0]
    this._DummyDistance = 0
    this._DummyfNumberLIST = []
    if null == save.dummyActor[0]
        or save.CurrentMap == 216
        and this._TargetEnemy.getYCenter() > 950:
        this._DummyDistanceBEST = randomInt(0, 360)
        this.actor.setVelocity(this._DummyDistanceBEST, 18)
        this.actor.setAngle(0.01745329251994278 * (45 + this._DummyDistanceBEST))
        this.actor.fadeTo(0, 0.5, Easing.linear)
        runLater(500, this.actor):
            recycleActor(this.actor)
    else:
        this._DummyDistanceBEST = 57.29577951308402
            * Math.atan2(
                this._TargetEnemy.getYCenter()
                - this.actor.getYCenter(),
                this._TargetEnemy.getXCenter()
                - this.actor.getXCenter()
            )
        this.actor.setVelocity(this._DummyDistanceBEST, 21)
        this.actor.setAngle(0.01745329251994278 * (45 + this._DummyDistanceBEST))
        runPeriodically(40, this.actor) given i:
            if null != this._TargetEnemy:
                if DistanceEqn(this._TargetEnemy.getXCenter(), this._TargetEnemy.getYCenter(), this.actor.getXCenter(), this.actor.getYCenter()) < 25:
                    save.DummyList2 = []
                    save.DummyList2.push(
                        Talent(1, 497 = RADIANT CHAINBOLT) / 100
                        * pow(0.75 + 0.1 * TalentEnh(497 = RADIANT CHAINBOLT), this._DummyDistance)
                    )
                    save.DummyText2 = str(CreateDmgPixel(1, this._TargetEnemy, save.DummyList2))
                    this._DummyfNumberLIST.push(this._TargetEnemy)
                    if this._DummyDistance < Talent(2, 497 = RADIANT CHAINBOLT) + 1:
                        if len(this._DummyfNumberLIST) > 8:
                            this._DummyfNumberLIST.splice(0, 1)
                            this._DummyfNumberLIST.splice(0, 1)
                            this._DummyfNumberLIST.splice(0, 1)
                            this._DummyfNumberLIST.splice(0, 1)
                            this._DummyfNumberLIST.splice(0, 1)
                            this._DummyfNumberLIST.splice(0, 1)
                            this._DummyfNumberLIST.splice(0, 1)
                        save.DummyNumber4 = 100000
                        for index12 in range(len(save.MapMonstersList)):
                            if Hitscanning(index12, this.actor.getXCenter(), this.actor.getYCenter(), 900) == 1
                                and not (save.MapMonstersList[index12] in this._DummyfNumberLIST or save.CurrentMap == 216 and save.MapMonstersList[index12].getYCenter() > 950)
                                and DistanceEqn(this.actor.getXCenter(), this.actor.getYCenter(), save.MapMonstersList[index12].getXCenter(), save.MapMonstersList[index12].getYCenter()) < save.DummyNumber4:
                                save.DummyNumber4 = DistanceEqn(
                                    this.actor.getXCenter(),
                                    this.actor.getYCenter(),
                                    save.MapMonstersList[index12].getXCenter(),
                                    save.MapMonstersList[index12].getYCenter()
                                )
                                this._TargetEnemy = save.MapMonstersList[index12]
                            if index12 + 1 == len(save.MapMonstersList):
                                this._DummyDistanceBEST = 57.29577951308402
                                    * Math.atan2(
                                        this._TargetEnemy.getYCenter()
                                        - this.actor.getYCenter(),
                                        this._TargetEnemy.getXCenter()
                                        - this.actor.getXCenter()
                                    )
                                this._DummyDistance += 1
                                this.actor.setVelocity(this._DummyDistanceBEST, 23
                                  + 0.7 * this._DummyDistance)
                                this.actor.setAngle(0.01745329251994278
                                  * (45 + this._DummyDistanceBEST))
                                if save.DummyNumber4 == 100000:
                                    this._TargetEnemy = null
                                    this.actor.fadeTo(0, 0.5, Easing.linear)
                                    runLater(500, this.actor):
                                        recycleActor(this.actor)
                    else:
                        this._TargetEnemy = null
                        this.actor.fadeTo(0, 0.5, Easing.linear)
                        runLater(500, this.actor):
                            recycleActor(this.actor)
                else:
                    this._DummyDistanceBEST = 57.29577951308402
                        * Math.atan2(
                            this._TargetEnemy.getYCenter()
                            - this.actor.getYCenter(),
                            this._TargetEnemy.getXCenter()
                            - this.actor.getXCenter()
                        )
                    this.actor.setVelocity(this._DummyDistanceBEST, 23
                      + 0.7 * this._DummyDistance)
                    this.actor.setAngle(0.01745329251994278
                      * (45 + this._DummyDistanceBEST))
if this.actor.getAnimation() == 15:
    this._TargetEnemy = Player("actor")[0]
    this._DummyDistance = 57.29577951308402
        * Math.atan2(
            this._TargetEnemy.getYCenter()
            - this.actor.getYCenter(),
            this._TargetEnemy.getXCenter()
            - this.actor.getXCenter()
        ) - 90
    this._DummyDistance -= 360 * floor(this._DummyDistance / 360)
    this._DummyfNumberLIST = []
    this._DummyfNumberLIST.push(randomInt(20, 25))
    this._DummyfNumberLIST.push(save.PixelHelperActor[8].ActorEvents_481._GenINFO[88])
    this._DummyDistanceBEST = 57.29577951308402
        * Math.atan2(
            this._TargetEnemy.getYCenter()
            - this.actor.getYCenter(),
            this._TargetEnemy.getXCenter()
            - this.actor.getXCenter()
        )
    this._DummyDistanceBEST -= 360 * floor(this._DummyDistanceBEST / 360)
    this._Num1 = 0
    this.actor.setVelocity(this._DummyDistance, this._DummyfNumberLIST[0])
    if this.actor.getXCenter() > this._TargetEnemy.getXCenter():
        this.actor.growTo(2, 2, 0.15, Easing.linear)
    else:
        this.actor.growTo(-2, 2, 0.15, Easing.linear)
    runPeriodically(150, this.actor) given i:
        this._Num1 = round(this._Num1 + 1)
        if this._Num1 > 120:
            if save.ServerGemsReceived > 100 or len(save.BundlesReceived) != 0:
                this._DummyDistanceBEST = -180 + (
                    57.29577951308402
                    * Math.atan2(
                        this._TargetEnemy.getYCenter()
                        - this.actor.getYCenter(),
                        this._TargetEnemy.getXCenter()
                        - this.actor.getXCenter()
                    )
                )
                this.actor.setVelocity(this._DummyDistanceBEST, 25)
                if this._Num1 < 9999:
                    FirebaseStorage.analyticsEvent("Fingore_Paid")
                    save.NONdummies[53] = 15
                    this._Num1 = 99999
                    this.actor.fadeTo(0, 0.75, Easing.linear)
                    runLater(750, this.actor):
                        recycleActor(this.actor)
            else:
                this._DummyDistanceBEST = 57.29577951308402
                    * Math.atan2(
                        this._TargetEnemy.getYCenter()
                        - this.actor.getYCenter(),
                        this._TargetEnemy.getXCenter()
                        - this.actor.getXCenter()
                    )
                this.actor.setVelocity(this._DummyDistanceBEST, 40)
                if DistanceEqn(this.actor.getXCenter(), this.actor.getYCenter(), this._TargetEnemy.getXCenter(), this._TargetEnemy.getYCenter()) < 50
                    and this._Num1 < 9999:
                    FirebaseStorage.analyticsEvent("Fingore_F2p")
                    save.PersonalValuesMap.InstaRevives = 3
                    save.NONdummies[53] = 50
                    this._Num1 = 99999
                    save.DummyText = str(DealDmgToPlayer(9999999, "0", "0"))
                    save.PlayerHP = 0
                    this.actor.fadeTo(0, 0.75, Easing.linear)
                    runLater(750, this.actor):
                        recycleActor(this.actor)
        elif this._Num1 > 80:
            if this._Num1 == 82:
                if save.ServerGemsReceived > 100 or len(save.BundlesReceived) != 0:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    if this._DummyfNumberLIST[1] == 1:
                        n = str(DialogueETC("Null_Nightmare", "If_you_close_your_eyes,_does_it_almost_feel_like_nothing_changed_at_all...?", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    elif this._DummyfNumberLIST[1] == 2:
                        n = str(DialogueETC("Null_Nightmare", "You_are_not_worthy_of_our_attention...", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    elif this._DummyfNumberLIST[1] == 3:
                        n = str(DialogueETC("Null_Nightmare", "Your_time_has_come._We_promise_to_make_this_painless..._wait,_you're_not_"
                          + save.UserInfo[0] + "2,_our_apologies.", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    elif this._DummyfNumberLIST[1] == 4:
                        n = str(DialogueETC("Null_Nightmare", "Huh...", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    else:
                        n = str(DialogueETC("Null_Nightmare", "We_have_no_issue_with_you...", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                else:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    if this._DummyfNumberLIST[1] == 1:
                        n = str(DialogueETC("NULL_NIGHTMARE", "Your_name_starts_with_"
                          + str(save.UserInfo[0]).charAt(0)
                          + "._We_don't_like_that.", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    elif this._DummyfNumberLIST[1] == 2:
                        n = str(DialogueETC("NULL_NIGHTMARE", "SKILL_ISSUE_DETECTED!!!_OOoooOOOoOOO!!!", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    elif this._DummyfNumberLIST[1] == 3:
                        n = str(DialogueETC("NULL_NIGHTMARE", "YOU_ARE_THE_ONE_WE_HAVE_BEEN_SEARCHING_FOR!", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    elif this._DummyfNumberLIST[1] == 4:
                        n = str(DialogueETC("NULL_NIGHTMARE", "You_are_surrounded._There_is_no_escape.", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                    else:
                        n = str(DialogueETC("NULL_NIGHTMARE", "OoOOooOOooOO_ooOOooOO_ooOOOO!!!!!", this.actor.getX()
                          - 75, this.actor.getY()
                          - 35))
                save.DummyText = n
                this.actor.setVelocity(this._DummyDistance, 0)
        else:
            this._DummyDistanceBEST = 57.29577951308402
                * Math.atan2(
                    this._TargetEnemy.getYCenter()
                    - this.actor.getYCenter(),
                    this._TargetEnemy.getXCenter()
                    - this.actor.getXCenter()
                )
            this._DummyDistanceBEST -= 360 * floor(this._DummyDistanceBEST / 360)
            this._DummyDistance = (this._DummyDistance += (this._DummyDistanceBEST
              - this._DummyDistance - 360
              * floor((this._DummyDistanceBEST - this._DummyDistance) / 360))
              / 10) - 360 * floor(this._DummyDistance
              / 360)
            this.actor.setVelocity(this._DummyDistance, this._DummyfNumberLIST[0])
            if this.actor.getXCenter() > this._TargetEnemy.getXCenter():
                this.actor.growTo(2, 2, 0.15, Easing.linear)
            else:
                this.actor.growTo(-2, 2, 0.15, Easing.linear)
elif this.actor.getAnimation() == 16:
    this.actor.sendToBack()
    setZIndex_value2
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._CritStatus = save.DummyNumber2
    runLater(1000 * this._CritStatus, this.actor) given i:
        this.actor.fadeTo(0, 2, Easing.linear)
        runLater(2050, this.actor) given t:
            this._DummyDistanceBEST = 0
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[125] = 0
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[126] = 0
            for index13 in range(len(this._DummyfNumberLIST)):
                removeImage(this._DummyfNumberLIST[index13])
            recycleActor(this.actor)
    ActionBlock("KillGraveyardMobs", "yo", 0, 0)
    ActionBlock("WormholeMob", MapAFKtarget_entry, 8, 0)
    this._Num1 = save.DummyNumber3
    this._DummyDistanceBEST = 1
    this._DummyDistance = 0
    this._DummyfNumberLIST = []
    for index14 in range(len(str(this._DummyDistance))):
        this._DummyfNumberLIST.push(addImgInst(str(round(this._DummyDistance)).charAt(index14)
          + "_b.png"))
        attachImageToActor(
            this._DummyfNumberLIST[index14],
            save.OriginPixelActor[4],
            round(this.actor.getX() + 20
              + (12 * index14 - 6 * len(str(this._DummyDistance)))),
            round(this.actor.getY() + -64), 1
        )
elif this.actor.getAnimation() == 17:
    this.actor.setCurrentFrame(randomInt(0, 3))
    this.actor.sendToBack()
    this.actor.setZIndex(
        save.OriginPixelActor[5].getZIndex() + 2
    )
    this.actor.growTo(1, 1, 0.01, Easing.linear)
    this._CritStatus = save.DummyNumber2
    runLater(1000 * this._CritStatus, this.actor):
        this.actor.fadeTo(0, 2, Easing.linear)
        runLater(2050, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 18:
    this.actor.sendToBack()
    setZIndex_value2
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._CritStatus = save.DummyNumber2
    runLater(1000 * this._CritStatus, this.actor) given i:
        this.actor.fadeTo(0, 2, Easing.linear)
        runLater(2050, this.actor) given t:
            this._DummyDistanceBEST = 0
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[132] = 0
            for index15 in range(len(this._DummyfNumberLIST)):
                removeImage(this._DummyfNumberLIST[index15])
            recycleActor(this.actor)
    this._DummyDistance = randomInt(
        0,
        floor(
            getValueForScene(
                save.SceneEvents_n, "_NumberOfNodes"
            ) - 1
        )
    )
    ActionBlock("KillReindeer", "yo", 0, 0)
    ActionBlock("WormholeMob", MapAFKtarget_entry, 8, 0)
    save.DummyText3 = "reindeer"
    CreateMonster(
        "reindeer", this._DummyDistance,
        randomInt(
            floor(save.NodeX[floor(this._DummyDistance)]),
            floor(save.NodeLength[floor(this._DummyDistance)])
        )
    )
    this._Num1 = save.DummyNumber3
    this._DummyDistanceBEST = 1
    this._DummyDistance = 0
    this._DummyfNumberLIST = []
    for index16 in range(len(str(this._DummyDistance))):
        this._DummyfNumberLIST.push(addImgInst(str(round(this._DummyDistance)).charAt(index16)
          + "_c.png"))
        attachImageToActor(
            this._DummyfNumberLIST[index16],
            save.OriginPixelActor[4],
            round(this.actor.getX() + 18
              + (12 * index16 - 6 * len(str(this._DummyDistance)))),
            round(this.actor.getY() + -67), 1
        )
elif this.actor.getAnimation() == 19:
    ActionBlock("WormholeMob", MapAFKtarget_entry, 8, 0)
    save.PixelHelperActor[26].ActorEvents_713._GenINFO[41] = 0
    this.actor.sendToBack()
    setZIndex_value2
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._DummyfNumberLIST = []
    this._DummyfNumberLIST.push(save.DummyNumber3)
    this._DummyfNumberLIST.push(-1)
    this._DummyfNumberLIST.push(save.PixelHelperActor[26].ActorEvents_713._GenINFO[40])
    this._DummyfNumberLIST.push(addImgInst("ArcMeter"
      + this._DummyfNumberLIST[2] + ".png"))
    this._DummyfNumberLIST.push(addImgInst("RankBar.png"))
    this._DummyfNumberLIST.push(0)
    this._DummyfNumberLIST.push(ArcaneType("CrystalChargeReq", 0, 0))
    attachImageToActor(
        this._DummyfNumberLIST[3],
        save.OriginPixelActor[4],
        round(this.actor.getX() + -13),
        round(this.actor.getY() + -79), 1
    )
    attachImageToActor(
        this._DummyfNumberLIST[4],
        save.OriginPixelActor[4],
        round(this.actor.getX() + -11),
        round(this.actor.getY() + -77), 1
    )
    save.PixelHelperActor[26].ActorEvents_713._GenINFO[40] = round(save.PixelHelperActor[26].ActorEvents_713._GenINFO[40]
      + 1)
    if save.PixelHelperActor[26].ActorEvents_713._GenINFO[40] >= 3:
        save.PixelHelperActor[26].ActorEvents_713._GenINFO[40] = 0
    this.actor.setYCenter(round(NodeY_entry + (5 * Trigg("sin", 0, 0.6) - 96)))
    this.actor.setCurrentFrame(floor(this._DummyfNumberLIST[2]))
    setYForImage(
        this._DummyfNumberLIST[3],
        round(NodeY_entry + (5 * Trigg("sin", 0, 0.6) - 96 - 79))
    )
    setYForImage(
        this._DummyfNumberLIST[4],
        round(NodeY_entry + (5 * Trigg("sin", 0, 0.6) - 96 - 77))
    )
    AdjustImgInst("height", this._DummyfNumberLIST[4], 3300
      * (1 - min(1, this._DummyfNumberLIST[5] / this._DummyfNumberLIST[6])))
    AdjustImgInst("width", this._DummyfNumberLIST[4], 135)
    i = 0
    s = getActorsOfType(getActorType(575))
    while i < len(s):
        r = s[i]
        i += 1
        if not (null == r or r.dead or r.recycled):
            if r.getAnimation() == 19 and r.ActorEvents_575._DummyfNumberLIST[1] == 0:
                r.ActorEvents_575._DummyfNumberLIST[1] = 1
    runLater(100, this.actor):
        this._DummyfNumberLIST[1] = 0
elif this.actor.getAnimation() == 20:
    this._DummyfNumberLIST = []
    this._DummyfNumberLIST.push(save.DummyNumber3)
    this._DummyfNumberLIST.push(randomInt(-1, 1))
    this._DummyfNumberLIST.push(randomInt(2, 5))
    this._DummyfNumberLIST.push(2)
    this._DummyfNumberLIST.push(0)
    this.actor.setXVelocity(this._DummyfNumberLIST[1] * this._DummyfNumberLIST[3])
    if this._DummyfNumberLIST[1] == 0:
        this._DummyDistance = pow(-1, randomInt(1, 2))
        this.actor.growTo(200 * this._DummyDistance / 100, 2, 1.4, Easing.elasticOut)
        this.actor.setCurrentFrame(0)
        this._DummyfNumberLIST[4] = round(this._DummyDistance)
    else:
        this.actor.growTo(round(200 * this._DummyfNumberLIST[1])
          / 100, 2, 1.4, Easing.elasticOut)
        this.actor.setCurrentFrame(9)
        this._DummyfNumberLIST[4] = round(this._DummyfNumberLIST[1])
    this.actor.sendToBack()
    this.actor.moveToTop()
    runPeriodically(2000, this.actor) given t:
        for index17 in range(len(save.MapMonstersList)):
            if Hitscanning(index17, this.actor.getXCenter(), this.actor.getYCenter(), 55) == 1:
                save.DummyList = []
                save.DummyList.push(1)
                save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[index17], save.DummyList))
    runPeriodically(3000, this.actor) given t:
        if randomInt(1, 3) == 1:
            save.WeaponType = 102
            save.DummyNumber5 = 69
            save.DummyNumber3 = this._DummyfNumberLIST[4]
            createRecycledActor(
                getActorType(7), this.actor.getXCenter() + -19
                + 15 * this._DummyfNumberLIST[4], this.actor.getY() + 15, 1
            )
            save.DummyNumber5 = 0
    runLater(
        1000
        * ceil(Talent(1, 227 = GUARDIAN DISCIPLE)), this.actor
    ):
        this.actor.fadeTo(0, 0.6, Easing.linear)
        runLater(650, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 21:
    this.actor.sendToBack()
    setZIndex_value
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._CritStatus = save.DummyNumber3
    runLater(
        1000
        * max(3, save.DummyNumber2 - 2), this.actor
    ) given i:
        this.actor.fadeTo(0, 2, Easing.linear)
        if save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] >= 1000
            and Talent(1, 228 = ORB OF VERISIMILITUDE) > 0.1:
            this._MultiArrow = floor(min(5, 1
              + (RoyalG("OrbletMultiDrop", 0, 0) / 100 + randomFloat())))
            for index18 in range(floor(this._MultiArrow)):
                DropSomething(
                    "Orblet",
                    floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[77]
                      / 1000), 0, index18, this._MultiArrow, 0, 0,
                    this.actor.getXCenter(), this._CritStatus
                )
        runLater(1300, this.actor) given i:
            for index19 in range(len(this._DummyfNumberLIST)):
                fadeImageTo(this._DummyfNumberLIST[index19], 0, 0.7, Easing.linear)
        runLater(2050, this.actor) given t:
            this._DummyDistanceBEST = 0
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] = 0
            for index20 in range(len(this._DummyfNumberLIST)):
                removeImage(this._DummyfNumberLIST[index20])
            recycleActor(this.actor)
    this._DummyDistanceBEST = 1
    this._DummyDistance = 0
    this._DummyfNumberLIST = []
    for r in range(len(str(this._DummyDistance))):
        this._DummyfNumberLIST.push(addImgInst("z_"
          + str(round(this._DummyDistance)).charAt(r)
          + ".png"))
        attachImageToActor(
            this._DummyfNumberLIST[r],
            save.OriginPixelActor[4],
            round(this.actor.getX() + 29
              + (20 * r - 10 * len(str(this._DummyDistance)))),
            round(this.actor.getY() + -76), 1
        )
if save.CurrentMap == 216:
    this.actor.moveToTop()
runPeriodically(
    100,
    v(this, this._event_891316181920), this.actor
)
```

**Uses:** `ActionBlock`, `AddStatusToMonster`, `AdjustImgInst`, `ArcaneType`, `CreateDmgPixel`, `CreateMonster`, `DealDmgToPlayer`, `DialogueETC`, `DistanceEqn`, `DropSomething`, `GetBuffBonuses`, `Hitscanning`, `Player`, `RoyalG`, `Talent`, `TalentEnh`, `Trigg`, `addImgInst`, `charAt`, `disableActorDrawing`, `enableActorDrawing`, `fadeTo`, `getAnimation`, `getLayerByName`, `getX`, `getXCenter`, `getXVelocity`, `getY`, `getYCenter`, `getYVelocity`, `getZIndex`, `growTo`, `makeAlwaysSimulate`, `moveToLayer`, `moveToTop`, `push`, `sendToBack`, `setAngle`, `setAnimation`, `setCurrentFrame`, `setVelocity`, `setXVelocity`, `setY`, `setYCenter`, `setYVelocity`, `setZIndex`, `set_alpha`, `splice`, `v`  
**Reads:** `BundlesReceived`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText`, `DummyText2`, `DummyText3`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `NONdummies`, `NodeLength`, `NodeX`, `NodeY`, `OriginPixelActor`, `OtherPlayers`, `PersonalValuesMap`, `PixelHelperActor`, `PlayerHP`, `SceneEvents_n`, `ServerGemsReceived`, `UserInfo`, `WeaponType`, `dummyActor`  
