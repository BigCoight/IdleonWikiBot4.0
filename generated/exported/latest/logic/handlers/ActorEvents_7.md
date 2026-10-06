# ActorEvents_7

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `NonDMGLinemonsterTypes`, `RANDOlist[38]`

```python
setYVelocity_value2 = this.actor.setYVelocity(
    this.actor.getYVelocity() + 2
)
setXVelocity_value = this.actor.setXVelocity(
    -1
    * this.actor.getXVelocity()
)
UserInfo_entry = str(save.UserInfo[0])
NodeX_entry = save.NodeX[floor(this._DmageDealt)]
OtherPlayers_entry = save.OtherPlayers[UserInfo_entry]
this.actor.makeAlwaysSimulate()
this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
this._DN1 = 0
if "OtherPlayerCastedThisBulletLOL71" == save.DummyText2:
    this._Owner = 0
    this._WeaponType = save.WeaponType
    this._MPcode = save.DummyNumber5
    if save.WeaponType in (7, 23, 24, 8, 18, 27, 26, 28, 12, 11, 31, 29, 30):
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
    this._MPcode = 2 * i[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
save.DummyText2 = "none"
if this._WeaponType < 100:
    this.actor.setAnimation(str(this._WeaponType))
else:
    this.actor.setAnimation("100")
this._CritStatus = 0
if this.actor.getAnimation() != 1:
    if this.actor.getAnimation() == 2:
        runLater(650, this.actor) given i:
            this.actor.setAnimation("3")
            this.actor.setX(
                this.actor.getX() + 13
            )
            runLater(8000, this.actor):
                this.actor.fadeTo(0, 1, Easing.linear)
                runLater(1000, this.actor):
                    recycleActor(this.actor)
    elif this.actor.getAnimation() == 6:
        if this._Owner == 1:
            this.actor.setCurrentFrame(floor(save.DummyNumber2))
            this._TargetEnemy = save.dummyActor[0]
            this._DmageDealt = save.dummyDamageDealt
            this._MultiArrow = save.DummyNumber
            this._CritStatus = save.dummyCritDmgMulti
        else:
            this.actor.setCurrentFrame(floor(this._MPcode))
    elif this.actor.getAnimation() == 16:
        if this._Owner == 1:
            this.actor.growTo(2, 2, 0.01, Easing.linear)
            runLater(1050, this.actor):
                recycleActor(this.actor)
            runLater(50, this.actor):
                if isTransitioning():
                    this.actor.setXVelocity(0)
                    this.actor.setYVelocity(0)
            runLater(480, this.actor) given e:
                if isTransitioning():
                    OtherPlayers_entry.growTo(0, 0, 0.01, Easing.linear)
                    OtherPlayers_entry.ActorEvents_20._WeaponActor.disableActorDrawing()
                    if null != OtherPlayers_entry.ActorEvents_20._CapeActor:
                        OtherPlayers_entry.ActorEvents_20._CapeActor.disableActorDrawing()
                    if null != OtherPlayers_entry.ActorEvents_20._ShirtActor:
                        OtherPlayers_entry.ActorEvents_20._ShirtActor.disableActorDrawing()
    elif this.actor.getAnimation() in (7, 10, 18, 23, 24):
        if this.actor.getAnimation() == 7:
            if Talent(1, 138 = EMBER BEAR) > 0:
                this.actor.setCurrentFrame(9)
                this._MultiArrow = 12
            else:
                this._MultiArrow = 5
            if "Tutorial" in getCurrentSceneName():
                this.actor.setCurrentFrame(9)
            this._CritStatus = 0.28
        elif this.actor.getAnimation() == 10:
            this._MultiArrow = 2
            this._CritStatus = 0.2
        elif this.actor.getAnimation() == 18:
            this._MultiArrow = 1
            this._CritStatus = 0.2
        elif this.actor.getAnimation() == 23:
            this._MultiArrow = Talent(2, 15 = INDIANA ATTACK)
            this._CritStatus = 0.63
        elif this.actor.getAnimation() == 24:
            this._MultiArrow = Talent(2, 120 = SHOCKWAVE SLASH)
            this._CritStatus = 0.8
        this._DummyDistance = 0
        if this._Owner == 1:
            runLater(1000 * this._CritStatus, this.actor) given i:
                for r in range(len(save.MapMonstersList)):
                    if not (this._DummyDistance < this._MultiArrow):
                        break
                    if save.MonsterAlive[r + 1] == 1:
                        if this.actor.getAnimation() == 7:
                            save.DummyNumber2 = 0
                            save.DummyNumber4 = 125
                            if save.CharacterClass == 14:
                                save.DummyNumber4 = 300
                            save.DummyList2 = []
                            if "Tutorial" in getCurrentSceneName():
                                save.DummyList2.push(1.5)
                            else:
                                save.DummyList2.push(
                                    Talent(2, 105 = BEAR SWIPE) / 100
                                )
                        elif this.actor.getAnimation() == 10:
                            PlaySound("aSwordSwing")
                            save.DummyNumber2 = 0
                            save.DummyNumber4 = min(max(60, PlayerReach()), 95)
                            save.DummyList2 = []
                            save.DummyList2.push(
                                Talent(1, 90 = POWER STRIKE) / 100
                            )
                        elif this.actor.getAnimation() == 18:
                            PlaySound("aSword2")
                            save.DummyNumber2 = 0
                            save.DummyNumber4 = 48
                            save.DummyList2 = []
                            save.DummyList2.push(
                                Talent(2, 271 = KUNG FU KICK) / 100
                            )
                        elif this.actor.getAnimation() == 23:
                            save.DummyNumber2 = 0
                            save.DummyNumber4 = 98
                            save.DummyList2 = []
                            save.DummyList2.push(
                                Talent(1, 15 = INDIANA ATTACK) / 100
                            )
                        elif this.actor.getAnimation() == 24:
                            save.DummyNumber2 = 0
                            save.DummyNumber4 = 34
                            save.DummyList2 = []
                            save.DummyList2.push(
                                Talent(1, 120 = SHOCKWAVE SLASH) / 100
                            )
                        if DistanceEqn(this.actor.getXCenter() + save.DummyNumber2, this.actor.getYCenter() + 18, save.MapMonstersList[r].getXCenter(), save.MapMonstersList[r].getYCenter()) < save.DummyNumber4
                            and save.MonsterHP[floor(save.MapMonstersList[r].ActorEvents_1._MonsterID)] > 0:
                            this._DummyDistance += 1
                            if Talent(1, 138 = EMBER BEAR) > 0
                                and this.actor.getAnimation() == 7:
                                temp = Engine.engine
                                save.DummyText2 = str(CreateDmgPixel(ceil(randomFloatBetween(0, 1 + Talent(1, 138 = EMBER BEAR) / 100)), save.MapMonstersList[r], save.DummyList2))
                            else:
                                temp = Engine.engine
                                save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[r], save.DummyList2))
                            if this.actor.getAnimation() == 18:
                                if "StatusMultiCombat" in save.MapMonstersList[r].ActorEvents_1._StatusList:
                                    temp = false
                                else:
                                    temp = save.MonsterDefinitionsGET
                                    temp = temp[save.MapMonstersList[r].ActorEvents_1._MonsterType].MonsterMoving == 1
                                if temp:
                                    r = save.MapMonstersList[r]
                                    temp = Talent(1, 271 = KUNG FU KICK)
                                    o = save.OtherPlayers
                                    r.moveBy(temp * (2
                                      * o[UserInfo_entry].ActorEvents_20._PlayerDirection
                                      - 1), 0, 0.4, Easing.quadOut)
                            elif this.actor.getAnimation() == 23:
                                if "StatusMultiCombat" in save.MapMonstersList[r].ActorEvents_1._StatusList:
                                    temp = false
                                else:
                                    temp = save.MonsterDefinitionsGET
                                    temp = temp[save.MapMonstersList[r].ActorEvents_1._MonsterType].MonsterMoving == 1
                                if temp
                                    and save.MonsterHP[floor(save.MapMonstersList[r].ActorEvents_1._MonsterID)] > 0:
                                    save.MapMonstersList[r].moveBy(round(0.64
                                      * (Player("actor")[0].getXCenter()
                                      - save.MapMonstersList[r].getXCenter())), 0, 0.4, Easing.quadOut)
        if "7" == this.actor.getAnimation() and this.actor.getCurrentFrame() > 8:
            runLater(900, this.actor):
                recycleActor(this.actor)
        elif "23" == this.actor.getAnimation():
            runLater(1060, this.actor):
                this.actor.fadeTo(0, 0.23, Easing.linear)
                runLater(200, this.actor):
                    recycleActor(this.actor)
        elif "24" == this.actor.getAnimation():
            runLater(1000, this.actor):
                this.actor.fadeTo(0, 0.3, Easing.linear)
                runLater(1300, this.actor):
                    recycleActor(this.actor)
        else:
            runLater(600, this.actor):
                recycleActor(this.actor)
    elif this.actor.getAnimation() == 9:
        this._MultiArrow = save.DummyNumber
        runLater(1000 * (0.01 + 0.1 * this._MultiArrow), this.actor) given t:
            this.actor.setCurrentFrame(1)
            runLater(500, this.actor):
                recycleActor(this.actor)
    elif this.actor.getAnimation() == 11:
        PlaySound("aFireballCast")
        this._CritStatus = 0
        if this._Owner == 0:
            this.actor.setXVelocity(15 * pow(-1, randomInt(1, 2)))
        runLater(1900, this.actor):
            if this._CritStatus == 0:
                this._CritStatus = 1
                this.actor.fadeTo(0, 0.3, Easing.linear)
                runLater(200, this.actor):
                    recycleActor(this.actor)
        runLater(20, this.actor):
            if this.actor.getCurrentFrame() > 10:
                this.actor.growTo(3, 3, 0.1, Easing.linear)
                runLater(600, this.actor):
                    recycleActor(this.actor)
    elif this.actor.getAnimation() == 13:
        PlaySound("aSwordSwing2")
        this.actor.growTo(2, 2, 0.01, Easing.linear)
        if Summoning("VaultUpgBonus", 7, 0) == 2:
            this.actor.growTo(4, 4, 0.01, Easing.linear)
        this._MultiArrow = Talent(2, 91 = WHIRL) + Summoning("VaultUpgBonus", 7, 0)
        this._DummyDistance = 0
        if this._Owner == 1:
            runLater(240, this.actor) given t:
                for index in range(len(save.MapMonstersList)):
                    if not (this._DummyDistance < this._MultiArrow):
                        break
                    if save.MonsterAlive[index + 1] == 1:
                        save.DummyNumber2 = 0
                        save.DummyNumber4 = 96
                        if Summoning("VaultUpgBonus", 7, 0) == 2:
                            save.DummyNumber4 = 192
                        r = save.OtherPlayers
                        if r[UserInfo_entry].ActorEvents_20._PlayerNode == save.MapMonstersList[index].ActorEvents_1._MonsterNODE
                            and DistanceEqn(this.actor.getXCenter() + save.DummyNumber2, 1, save.MapMonstersList[index].getXCenter(), 1) < save.DummyNumber4
                            and save.MonsterHP[floor(save.MapMonstersList[index].ActorEvents_1._MonsterID)] > 0:
                            this._DummyDistance += 1
                            save.DummyList2 = []
                            save.DummyList2.push(
                                Talent(1, 91 = WHIRL) / 100
                            )
                            r = Engine.engine
                            save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[index], save.DummyList2))
        runLater(700, this.actor):
            recycleActor(this.actor)
    elif this.actor.getAnimation() == 14:
        PlaySound("aBowstring")
        if this._Owner == 1:
            this._MultiArrow = save.DummyNumber
            this._MPcode = save.DummyNumber
        else:
            this._MultiArrow = this._MPcode
        runLater(780, this.actor):
            save.WeaponType = 15
            save.DummyNumber = this._MultiArrow
            save.DummyNumber5 = this._MultiArrow
            if this._Owner == 1:
                save.DummyText2 = "32423"
                createRecycledActor(
                    getActorType(7),
                    this.actor.getXCenter() - 11 + 10 * this._MultiArrow,
                    this.actor.getYCenter() - 12, 0
                )
            save.DummyText2 = "none"
        runLater(1170, this.actor):
            this.actor.fadeTo(0, 0.25, Easing.linear)
            runLater(250, this.actor):
                recycleActor(this.actor)
    elif this.actor.getAnimation() == 17:
        this.actor.growTo(2, 2, 0.01, Easing.linear)
        runLater(1290, this.actor):
            this.actor.fadeTo(0, 0.2, Easing.linear)
            runLater(1500, this.actor):
                recycleActor(this.actor)
        if this._Owner == 1:
            runLater(
                800, this.actor
            ) given save.OtherPlayers:
                if "5" == OtherPlayers_entry.getAnimation():
                    if null != OtherPlayers_entry.ActorEvents_20._TargetEnemy:
                        DoActionOnActor(
                            "Mining", OtherPlayers_entry.ActorEvents_20._TargetEnemy,
                            Talent(1, 100 = BIG PICK), 0, "BigPick"
                        )
this.actor.setAnimation(str(this._WeaponType))
if this.actor.getAnimation() == 5:
    this._WeaponID = save.WeaponID
    this.actor.setXVelocity(
        10
        * Math.sin(this._WeaponID / 10 * 6.283185307179401)
    )
    this.actor.setYVelocity(
        10
        * Math.cos(this._WeaponID / 10 * 6.283185307179401)
    )
if this.actor.getAnimation() == 4:
    runLater(12000, this.actor):
        this.actor.fadeTo(0, 1, Easing.linear)
        runLater(1000, this.actor):
            recycleActor(this.actor)
    r = 0
    while r < 120:
        temp = [r++]
        runLater(100 * temp[0], this.actor) with t = temp:
            save.WeaponType = 5
            save.WeaponID = t[0]
            createRecycledActor(
                getActorType(7),
                this.actor.getXCenter() - 11,
                this.actor.getYCenter() - 12, 0
            )
if this.actor.getAnimation() == 8:
    if this._Owner == 1:
        this._TargetEnemy = save.dummyActor[0]
        this._DmageDealt = save.dummyDamageDealt
        this._DummyfNumberLIST = []
        this._DummyfNumberLIST.push(20 * randomInt(0, 18))
        this._DummyfNumberLIST.push(
            1.1
            * save.dummyActor[0].getHeight()
        )
        this._DummyfNumberLIST.push(1)
        this.actor.setX(round(this.actor.getX()
          - this._DummyfNumberLIST[1]
          * Math.cos(0.01745329251994278 * this._DummyfNumberLIST[0])))
        this.actor.setY(round(this.actor.getY()
          - this._DummyfNumberLIST[1]
          * Math.sin(0.01745329251994278 * this._DummyfNumberLIST[0])))
        this.actor.growTo(2, 2, 0.01, Easing.linear)
        this.actor.setAngle(
            0.01745329251994278
            * round(
                180 + 57.29577951308402
                * Math.atan2(
                    this._TargetEnemy.getYCenter()
                    - this.actor.getYCenter(),
                    this._TargetEnemy.getXCenter()
                    - this.actor.getXCenter()
                )
            )
        )
        runLater(720, this.actor) given i:
            this.actor.fadeTo(0, 0.3, Easing.linear)
            save.DummyList = []
            save.DummyList.push(
                max(Talent(2, 286 = MAGIC SHORTBOW), 20) / 100
            )
            save.DummyText = str(CreateDmgPixel(1, this._TargetEnemy, save.DummyList))
    else:
        runLater(720, this.actor):
            this.actor.fadeTo(0, 0.3, Easing.linear)
    runLater(1050, this.actor):
        recycleActor(this.actor)
if this.actor.getAnimation() == 12:
    PlaySound("aLightning")
    if this._Owner == 1:
        this._TargetEnemy = save.dummyActor[0]
        this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
        runLater(250, this.actor):
            this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
        runLater(500, this.actor):
            this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
        runLater(400, this.actor) given t:
            save.DummyList = []
            save.DummyList.push(
                Talent(1, 450 = ENERGY BOLT) / 100
            )
            save.DummyText = str(CreateDmgPixel(1, this._TargetEnemy, save.DummyList))
    runLater(1200, this.actor):
        recycleActor(this.actor)
elif this.actor.getAnimation() == 15 or this.actor.getAnimation() == 25:
    if this._Owner == 1:
        this._MultiArrow = save.DummyNumber
        this._MPcode = save.DummyNumber
    else:
        this._MultiArrow = this._MPcode
    if this.actor.getAnimation() == 15:
        this._DummyDistance = if this._Owner == 1 then Talent(2, 270 = PIERCING ARROW) else 2
        this.actor.growTo(150 * this._MultiArrow / 100, 1.5, 0.01, Easing.linear)
    elif this.actor.getAnimation() == 25:
        this._DummyDistance = max(3, Talent(2, 120 = SHOCKWAVE SLASH))
        this.actor.growTo(200 * this._MultiArrow / 100, 2, 0.01, Easing.linear)
    this._DummyfNumberLIST = []
    this.actor.setXVelocity(30 * this._MultiArrow)
    runLater(
        (this.actor.getAnimation() - 6) / 10 * 1000, this.actor
    ) given i:
        if this.actor.getAnimation() == 15:
            if this._Owner == 1:
                runLater(
                    1000
                    * (0.01 + GetBuffBonuses(288, 1) / 120), this.actor
                ):
                    if this._DummyDistance > -5:
                        this.actor.fadeTo(0, 0.2, Easing.linear)
                        runLater(200, this.actor):
                            recycleActor(this.actor)
            else:
                runLater(2500, this.actor):
                    if this._DummyDistance > -5:
                        this.actor.fadeTo(0, 0.2, Easing.linear)
                        runLater(200, this.actor):
                            recycleActor(this.actor)
        elif this._DummyDistance > -5:
            this.actor.fadeTo(0, 0.2, Easing.linear)
            runLater(200, this.actor):
                recycleActor(this.actor)
elif this.actor.getAnimation() == 19:
    this._CritStatus = 0
    if this._Owner == 1:
        this._MultiArrow = save.DummyNumber
        this._DummyDistance = save.DummyNumber2
        this._MPcode = save.DummyNumber2
    else:
        this._MultiArrow = 0
        this._DummyDistance = min(this._MPcode, len(save.NodeY) - 1)
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    if this._Owner == 1:
        for o in range(len(save.MapMonstersList)):
            if this._MultiArrow == 1 or this._MultiArrow == 4:
                i = save.OtherPlayers
                i = i[UserInfo_entry].ActorEvents_20._PlayerNode == this._DummyDistance
            else:
                i = false
            if i:
                i = this.actor.getXCenter()
                i = DistanceEqn(
                    i, 1,
                    OtherPlayers_entry.getXCenter(), 1
                ) < 55
            else:
                i = false
            if i:
                if o == 0:
                    if this._MultiArrow == 1:
                        if Dungon() == -1:
                            o = Engine.engine
                            save.PlayerHP = min(
                                PlayerHPmax(),
                                save.PlayerHP
                                + (
                                    5
                                    + Talent(1, 480 = CRAZY CONCOCTIONS)
                                    / (Talent(1, 480 = CRAZY CONCOCTIONS) + 2000)
                                ) / 100
                                * PlayerHPmax()
                            )
                    else:
                        save.TakeDmgTimer = 5
            elif save.MapMonstersList[o].ActorEvents_1._MonsterNODE == this._DummyDistance
                and save.MonsterAlive[o + 1] == 1
                and save.MonsterHP[floor(save.MapMonstersList[o].ActorEvents_1._MonsterID)] > 0
                and DistanceEqn(this.actor.getXCenter(), 1, save.MapMonstersList[o].getXCenter(), 1) < 50 + save.MapMonstersList[o].getWidth() / 2
                and this._CritStatus < 12:
                if this._MultiArrow == 0:
                    this._CritStatus += 1.02
                    save.DummyList2 = []
                    save.DummyList2.push(pow(1
                      + Talent(1, 480 = CRAZY CONCOCTIONS)
                      / 100, 0.7))
                    i = Engine.engine
                    save.DummyText2 = str(CreateDmgPixel(min(ceil(Talent(1, 480 = CRAZY CONCOCTIONS) / 100), 3), save.MapMonstersList[o], save.DummyList2))
                elif this._MultiArrow == 2:
                    AddStatusToMonster(
                        "StatusMark",
                        save.MapMonstersList[o],
                        ceil(
                            1
                            + Talent(1, 480 = CRAZY CONCOCTIONS)
                            / (Talent(1, 480 = CRAZY CONCOCTIONS) + 800) * 80
                        )
                    )
                elif this._MultiArrow == 3:
                    AddStatusToMonster(
                        "StatusExp",
                        save.MapMonstersList[o],
                        ceil(
                            1
                            + Talent(1, 480 = CRAZY CONCOCTIONS)
                            / (Talent(1, 480 = CRAZY CONCOCTIONS) + 800) * 80
                        )
                    )
    runLater(900, this.actor):
        this.actor.fadeTo(0, 0.2, Easing.linear)
        runLater(200, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 21:
    if this._Owner == 1:
        i = save.OtherPlayers
        this._DummyDistance = i[UserInfo_entry].ActorEvents_20._PlayerNode
        i = save.OtherPlayers
        this._MPcode = i[UserInfo_entry].ActorEvents_20._PlayerNode
    else:
        this._DummyDistance = this._MPcode
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    if this._Owner == 1:
        r = 0
        while r < 30:
            o = r++
            runLater(1000 * (0.2 + 1.1 * o), this.actor) given t:
                t = this.actor.getXCenter()
                i = save.OtherPlayers
                s = UserInfo_entry
                if DistanceEqn(t, 1, i[s].getXCenter(), 1) < 26 and Dungon() == -1:
                    r = Engine.engine
                    save.PlayerHP = min(
                        PlayerHPmax(),
                        save.PlayerHP
                        + (1 + pow(Talent(1, 481 = AUSPICIOUS AURA) / 100, 0.32)) / 100
                        * PlayerHPmax()
                    )
                for s in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
                    if save.MapMonstersList[s].ActorEvents_1._MonsterNODE == this._DummyDistance
                        and save.MonsterAlive[s + 1] == 1
                        and save.MonsterHP[floor(save.MapMonstersList[s].ActorEvents_1._MonsterID)] > 0
                        and DistanceEqn(this.actor.getXCenter(), 1, save.MapMonstersList[s].getXCenter(), 1) < 25 + save.MapMonstersList[s].getWidth() / 2
                        and not ("StatusArc0" in save.MapMonstersList[s].ActorEvents_1._StatusList or "StatusArc1" in save.MapMonstersList[s].ActorEvents_1._StatusList or "StatusArc2" in save.MapMonstersList[s].ActorEvents_1._StatusList):
                        save.DummyList2 = []
                        save.DummyList2.push(max(0.1, min(0.1
                          + 0.25 * pow(Talent(1, 481 = AUSPICIOUS AURA) / 100, 0.8), 1.25)))
                        r = Engine.engine
                        save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[s], save.DummyList2))
    runLater(
        1000
        * (2 + pow(Talent(1, 481 = AUSPICIOUS AURA) / 13, 0.6)), this.actor
    ):
        this.actor.fadeTo(0, 0.2, Easing.linear)
        runLater(200, this.actor):
            recycleActor(this.actor)
elif this.actor.getAnimation() == 22:
    if this._Owner == 1:
        this._DmageDealt = Talent(2, 482 = SIZZLING SKULL)
        this._MultiArrow = save.DummyNumber
        this._MPcode = save.DummyNumber
    else:
        this._DmageDealt = 20
        this._MultiArrow = this._MPcode
    this.actor.setXVelocity(15 * this._MultiArrow)
    this.actor.setYVelocity(-10)
    if Talent(1, 587 = ARCANE SKULLS) >= 1 and this._Owner == 1:
        this._DN1 = save.DummyNumber3
        this.actor.setCurrentFrame(8)
        this.actor.setY(
            this.actor.getY() + randomInt(0, 33)
        )
        this.actor.setYVelocity(0)
        this._DmageDealt = 100
    else:
        this._DN1 = -1
    this._DummyfNumberLIST = []
    this._DummyfNumberLIST.push(-1)
    if this._Owner == 1:
        r = 0
        while r < ceil(70 * (1 + Talent(1, 587 = ARCANE SKULLS) / 100)):
            o = r++
            runLater(1000 * (0.1 + 0.1 * o), this.actor) given i:
                if this._DN1 == -1:
                    this.actor.setYVelocity(
                        this.actor.getYVelocity() + 4
                    )
                if this._DmageDealt > 0:
                    s = 0
                    while s < len(save.MapMonstersList):
                        i = s++
                        if this._DummyfNumberLIST[0] != i
                            and Hitscanning(i, this.actor.getXCenter() + 20, this.actor.getYCenter() + 20, 40) == 1
                            and (this._DN1 != -1 or not ("StatusArc0" in save.MapMonstersList[i].ActorEvents_1._StatusList or "StatusArc1" in save.MapMonstersList[i].ActorEvents_1._StatusList or "StatusArc2" in save.MapMonstersList[i].ActorEvents_1._StatusList)):
                            this._DummyfNumberLIST[0] = i
                            this.actor.setX(
                                this.actor.getX() + 3 * this._MultiArrow
                            )
                            if this._DN1 == -1:
                                setXVelocity_value
                                this.actor.growTo(-150
                                  * this._MultiArrow / 100, 1.5, 0.01, Easing.linear)
                                this._MultiArrow *= -1
                                runLater(350, this.actor):
                                    this._DummyfNumberLIST[0] = -1
                            else:
                                runLater(150, this.actor):
                                    this._DummyfNumberLIST[0] = -1
                            save.DummyList = []
                            save.DummyList.push(
                                Talent(1, 482 = SIZZLING SKULL) / 100
                            )
                            s = Engine.engine
                            save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[i], save.DummyList))
                            this._DmageDealt -= 1
                            if this._DmageDealt <= 0:
                                this.actor.fadeTo(0, 0.4, Easing.linear)
                                runLater(400, this.actor):
                                    recycleActor(this.actor)
                            break
                if not (this._DN1 == -1
                    or this.actor.getXCenter() >= save.NodeX[floor(this._DN1)]
                    and this.actor.getXCenter() <= save.NodeLength[floor(this._DN1)]):
                    if this.actor.getXCenter() >= save.NodeLength[floor(this._DN1)]:
                        this.actor.setXCenter(
                            save.NodeLength[floor(this._DN1)] - 1
                        )
                    else:
                        this.actor.setXCenter(
                            save.NodeX[floor(this._DN1)] - 1
                        )
                    setXVelocity_value
                    this.actor.growTo(-150 * this._MultiArrow
                      / 100, 1.5, 0.01, Easing.linear)
                    this._MultiArrow *= -1
    if this._DN1 == -1:
        for index2 in range(70):
            runLater(1000 * (0.09 + 0.09 * index2), this.actor) given t:
                this.actor.setAngle(
                    0.01745329251994278
                    * round(
                        57.29577951308402
                        * Math.atan2(this.actor.getYVelocity(), this.actor.getXVelocity())
                          + (135 * this._MultiArrow - 90)
                    )
                )
                if this.actor.getYVelocity() > 0:
                    for index3 in range(floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes"))): # walks save.NodeX[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1], save.NodeLength[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1], save.NodeY[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1]
                        if this.actor.getXCenter() >= save.NodeX[index3]
                            and this.actor.getXCenter() <= save.NodeLength[index3]
                            and this.actor.getY() + 40 <= save.NodeY[index3]
                            and this.actor.getY() + 40 + this.actor.getYVelocity() >= save.NodeY[index3]:
                            this.actor.setY(
                                save.NodeY[index3] - 46
                            )
                            this.actor.setYVelocity(min(-1
                              * this.actor.getYVelocity(), -12))
    for o in range(320):
        runLater(50 * o, this.actor):
            if this.actor.getCurrentFrame() == 7:
                this.actor.setCurrentFrame(0)
            if this.actor.getCurrentFrame() == 15:
                this.actor.setCurrentFrame(8)
    if this._DN1 == -1:
        runLater(6000, this.actor):
            if this._DmageDealt > 0:
                this.actor.fadeTo(0, 0.4, Easing.linear)
                runLater(400, this.actor):
                    recycleActor(this.actor)
    else:
        runLater(
            6000
            * (1 + Talent(1, 587 = ARCANE SKULLS) / 100), this.actor
        ):
            if this._DmageDealt > 0:
                this.actor.fadeTo(0, 0.4, Easing.linear)
                runLater(400, this.actor):
                    recycleActor(this.actor)
if this.actor.getAnimation() == 23:
    PlaySound("aWhip")
elif this.actor.getAnimation() == 24:
    if this._Owner == 1:
        i = save.OtherPlayers
        this._DmageDealt = 2 * i[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
        i = save.OtherPlayers
        this._MPcode = 2 * i[UserInfo_entry].ActorEvents_20._PlayerDirection - 1
    else:
        this._DmageDealt = this._MPcode
        runLater(1050, this.actor):
            this.actor.fadeTo(0, 0.2, Easing.linear)
            recycleActor(this.actor)
    runLater(750, this.actor):
        save.WeaponType = 25
        save.DummyNumber = this._DmageDealt
        save.DummyNumber5 = this._DmageDealt
        if this._Owner == 0:
            save.DummyText2 = "OtherPlayerCastedThisBulletLOL71"
        createRecycledActor(
            getActorType(7), this.actor.getX() + 35
            + 35 * this._DmageDealt, this.actor.getY() + 25, 0
        )
        save.DummyText2 = "none"
elif this.actor.getAnimation() != 25:
    if this.actor.getAnimation() == 26:
        this._MultiArrow = 0
        if this._Owner == 1:
            this._DmageDealt = save.DummyNumber3
            i = save.OtherPlayers
            s = UserInfo_entry
            this._DummyDistance = 2 * i[s].ActorEvents_20._PlayerDirection - 1
            runLater(720, this.actor) given t:
                for s in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
                    if save.MonsterAlive[s + 1] == 1
                        and DistanceEqn(0, save.NodeY[floor(this._DmageDealt)], 0, save.NodeY[floor(save.MapMonstersList[s].ActorEvents_1._MonsterNODE)]) < 10
                        and (this._DummyDistance == -1 and this.actor.getXCenter() > save.MapMonstersList[s].getXCenter() or this._DummyDistance == 1 and this.actor.getXCenter() < save.MapMonstersList[s].getXCenter())
                        and save.MonsterHP[floor(save.MapMonstersList[s].ActorEvents_1._MonsterID)] > 0:
                        this._MultiArrow += 1
                if this._MultiArrow > 1:
                    this._MultiArrow += 1
                for s in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)]
                    if save.MonsterAlive[s + 1] == 1
                        and DistanceEqn(0, save.NodeY[floor(this._DmageDealt)], 0, save.NodeY[floor(save.MapMonstersList[s].ActorEvents_1._MonsterNODE)]) < 10
                        and (this._DummyDistance == -1 and this.actor.getXCenter() > save.MapMonstersList[s].getXCenter() or this._DummyDistance == 1 and this.actor.getXCenter() < save.MapMonstersList[s].getXCenter())
                        and save.MonsterHP[floor(save.MapMonstersList[s].ActorEvents_1._MonsterID)] > 0:
                        save.DummyList = []
                        save.DummyList.push(
                            Talent(1, 300 = 360 NOSCOPE)
                              / 100 / pow(max(this._MultiArrow, 1), 1.35)
                        )
                        save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[s], save.DummyList))
        runLater(1120, this.actor):
            recycleActor(this.actor)
    elif this.actor.getAnimation() == 27:
        if this._Owner == 1:
            this.actor.disableActorDrawing()
            this._DummyDistance = 0
            this._DmageDealt = 0
            runLater(1000 * (0.01 + 0.07 * (this._DummyDistance + 1)), this.actor):
                this.actor.setCurrentFrame(0)
                this.actor.enableActorDrawing()
                this._DmageDealt = 1
            this.actor.growTo(2, 2, 0.01, Easing.linear)
            runLater(30000, this.actor) given i:
                if this._DmageDealt == 1:
                    this.actor.setCurrentFrame(3)
                    this._DmageDealt = 4
                    runLater(1300, this.actor):
                        this.actor.fadeTo(0, 0.3, Easing.linear)
                        runLater(400, this.actor):
                            recycleActor(this.actor)
        else:
            runLater(1000 * randomInt(5, 10), this.actor) given i:
                this.actor.setCurrentFrame(3)
                runLater(1300, this.actor):
                    this.actor.fadeTo(0, 0.3, Easing.linear)
                    runLater(400, this.actor):
                        recycleActor(this.actor)
    elif this.actor.getAnimation() == 28:
        runLater(800, this.actor):
            this.actor.fadeTo(0, 0.4, Easing.linear)
            runLater(400, this.actor):
                recycleActor(this.actor)
    elif this.actor.getAnimation() == 29:
        this.actor.disableActorDrawing()
        this._DummyDistance = 0
        this._DmageDealt = save.DummyNumber
        runLater(1000 * (0.5 * this._DmageDealt + 0.01), this.actor):
            this.actor.setCurrentFrame(0)
            this.actor.enableActorDrawing()
        if this._Owner == 1:
            runLater(1000 * (0.5 * this._DmageDealt + 0.5), this.actor) given t:
                for index4 in range(len(save.MapMonstersList)):
                    if not (this._DummyDistance < 4):
                        break
                    if Hitscanning(index4, this.actor.getXCenter(), this.actor.getYCenter(), 50) == 1:
                        this._DummyDistance += 1.1
                        save.DummyList = []
                        save.DummyList.push(
                            max(20, Talent(2, 466 = FLOOR IS LAVA)) / 100
                        )
                        save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[index4], save.DummyList))
        runLater(1000 * (0.5 * this._DmageDealt + 1.2), this.actor):
            this.actor.fadeTo(0, 0.4, Easing.linear)
            runLater(400, this.actor):
                recycleActor(this.actor)
    elif this.actor.getAnimation() == 30:
        this.actor.setX(
            this.actor.getX() + -20
            * save.DummyNumber
        )
        this._DummyfNumberLIST = []
        this._DummyfNumberLIST.push(save.dummyActor[0])
        this._DummyfNumberLIST.push(0)
        runLater(350, this.actor) given t:
            for index5 in range(len(save.MapMonstersList)):
                if not (this._DummyfNumberLIST[1] < 8):
                    break
                if Hitscanning(index5, this.actor.getXCenter() + 20, this.actor.getYCenter() + 20, 70) == 1:
                    if save.MapMonstersList[index5] == this._DummyfNumberLIST[0]:
                        this._DummyfNumberLIST[1] += 1
                        save.DummyList = []
                        save.DummyList.push(
                            Talent(1, 465 = ICE SHARDS) / 100
                        )
                        save.DummyText2 = str(CreateDmgPixel(3, save.MapMonstersList[index5], save.DummyList))
                    if save.MapMonstersList[index5].getXVelocity() > 0:
                        save.MapMonstersList[index5].setXVelocity(ceil(0.6
                          * save.MapMonstersList[index5].getXVelocity()))
                        save.MapMonstersList[index5].ActorEvents_1._MoveSPEED = ceil(save.MapMonstersList[index5].getXVelocity())
                    else:
                        save.MapMonstersList[index5].setXVelocity(floor(0.6
                          * save.MapMonstersList[index5].getXVelocity()))
                        save.MapMonstersList[index5].ActorEvents_1._MoveSPEED = floor(save.MapMonstersList[index5].getXVelocity())
                    if "StatusMultiCombat" not in save.MapMonstersList[index5].ActorEvents_1._StatusList:
                        AddStatusToMonster(
                            "StatusFreeze",
                            save.MapMonstersList[index5], 10
                        )
        runLater(1130, this.actor):
            recycleActor(this.actor)
    elif this.actor.getAnimation() == 31:
        if this._Owner == 1:
            this._DmageDealt = save.DummyNumber3
            this._MPcode = save.DummyNumber3
        else:
            this._DmageDealt = this._MPcode
            save.DummyNumber = pow(-1, randomInt(0, 1))
        this.actor.setXVelocity(
            10
            * save.DummyNumber
        )
        for index6 in range(200):
            if this._Owner == 1:
                runLater(1000 * (0.2 + 0.1 * index6), this.actor) given t:
                    i = 0
                    while i < len(save.MapMonstersList):
                        t = i++
                        if Hitscanning(t, this.actor.getXCenter(), this.actor.getYCenter(), 50) == 1:
                            save.DummyList = []
                            save.DummyList.push(
                                max(10, Talent(1, 467 = TORNADO)) / 100
                            )
                            i = Engine.engine
                            save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[t], save.DummyList))
                            break
            runLater(1000 * (0.95 + 0.4 * index6), this.actor):
                if randomFloat() < 0.16:
                    this.actor.setXVelocity(
                        -1
                        * this.actor.getXVelocity() * randomFloatBetween(0.9, 1.25)
                    )
                elif this.actor.getXCenter() < NodeX_entry + 10
                    or this.actor.getXCenter() > save.NodeLength[floor(this._DmageDealt)] - 20:
                    if this.actor.getXCenter() < NodeX_entry + 10:
                        this.actor.setXCenter(NodeX_entry)
                    else:
                        this.actor.setXCenter(
                            save.NodeLength[floor(this._DmageDealt)] - 20
                        )
                    setXVelocity_value
        if this._Owner == 1:
            runLater(
                1000
                * max(Talent(2, 467 = TORNADO), 0.2), this.actor
            ):
                this.actor.fadeTo(0, 0.4, Easing.linear)
                runLater(400, this.actor):
                    recycleActor(this.actor)
        else:
            runLater(1000 * randomInt(4, 6), this.actor):
                this.actor.fadeTo(0, 0.4, Easing.linear)
                runLater(400, this.actor):
                    recycleActor(this.actor)
    elif this.actor.getAnimation() == 32:
        this._DmageDealt = 0
        this._DummyDistance = 5
        runPeriodically(100, this.actor) given i:
            if this._DmageDealt == 0:
                i = 0
                a = getActorsOfType(getActorType(1))
                while i < len(a):
                    s = [a[i]]
                    i += 1
                    if null != s[0]
                        and not s[0].dead
                        and not s[0].recycled
                        and "coconut" == s[0].ActorEvents_1._MonsterType
                        and DistanceEqn(this.actor.getXCenter(), this.actor.getY(), s[0].getXCenter(), s[0].getYCenter()) < 30:
                        this._DmageDealt = 1
                        if s[0].getXVelocity() > 0:
                            this._DummyDistance = 0.4 * s[0].ActorEvents_1._MoveSPEED
                        else:
                            this._DummyDistance = -0.4 * s[0].ActorEvents_1._MoveSPEED
                        s[0].setXVelocity(0.4 * s[0].getXVelocity())
                        this.actor.fadeTo(0, 1, Easing.linear)
                        runLater(3000, this.actor) with t = s:
                            if t[0].getXVelocity() > 0:
                                t[0].setXVelocity(abs(this._DummyDistance))
                            else:
                                t[0].setXVelocity(-1 * abs(this._DummyDistance))
                            recycleActor(this.actor)
    elif this.actor.getAnimation() == 33:
        this._CritStatus = 0
        this._DummyDistance = save.DummyNumber5
        if this._Owner == 0:
            this.actor.setXVelocity(20 * pow(-1, randomInt(1, 2)))
            this.actor.growTo(1, 1, 0.01, Easing.linear)
        else:
            this.actor.setXVelocity(20 * (2 * this._DummyDistance - 1))
            this.actor.growTo(100 * (2 * this._DummyDistance - 1)
              / 100, 1, 0.01, Easing.linear)
            this.actor.setYVelocity(randomFloatBetween(-0.8, 0.8))
        runLater(5000, this.actor):
            if this._CritStatus == 0:
                this._CritStatus = 1
                this.actor.fadeTo(0, 0.3, Easing.linear)
                runLater(200, this.actor):
                    recycleActor(this.actor)
    elif this.actor.getAnimation() == 34:
        this._CritStatus = 0
        this._DummyDistance = save.DummyNumber5
        if this._Owner == 0:
            this.actor.setXVelocity(8 * pow(-1, randomInt(1, 2)))
            this.actor.growTo(3, 3, 0.01, Easing.linear)
        else:
            this.actor.setXVelocity(8 * (2 * this._DummyDistance - 1))
            this.actor.growTo(300 * (2 * this._DummyDistance - 1)
              / 100, 3, 0.01, Easing.linear)
        runLater(7000, this.actor):
            if this._CritStatus == 0:
                this._CritStatus = 1
                this.actor.fadeTo(0, 0.3, Easing.linear)
                runLater(200, this.actor):
                    recycleActor(this.actor)
    elif this.actor.getAnimation() == 35:
        PlaySound("aLightning")
        if this._Owner == 1:
            this._TargetEnemy = save.MapMonstersList[floor(save.DummyNumber)]
            this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
            runLater(250, this.actor):
                this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
            runLater(500, this.actor):
                this.actor.setXVelocity(this._TargetEnemy.getXVelocity())
            runLater(300, this.actor) given t:
                save.DummyList = []
                save.DummyList.push(
                    Talent(1, 496 = LIGHTNING BARRAGE) / 100
                )
                save.DummyText = str(CreateDmgPixel(1, this._TargetEnemy, save.DummyList))
        runLater(1000, this.actor):
            recycleActor(this.actor)
if this._WeaponType == 100 or this._WeaponType == 104:
    this._MultiArrow = if this._Owner == 1 then save.DummyNumber3 else this._MPcode
    this.actor.setXVelocity(10 * this._MultiArrow)
    this.actor.setYVelocity(-30)
    if this._WeaponType == 104:
        this.actor.setYVelocity(-23)
    for o in range(17):
        runLater(140 * (o + 1), this.actor):
            this.actor.setYVelocity(
                this.actor.getYVelocity() + 6
            )
    runLater(560, this.actor):
        setYVelocity_value2
    runLater(700.0000000000001, this.actor):
        setYVelocity_value2
    runLater(840.0000000000001, this.actor):
        setYVelocity_value2
    runLater(980.0000000000001, this.actor):
        setYVelocity_value2
    this._DummyfNumberLIST = []
    if this._WeaponType == 100:
        if Talent(1, 197 = SENTINEL AXES) > 0:
            this._DummyImageInstance = addImgInst("AxeTossB.png")
            this.actor.setXVelocity(this._MultiArrow * randomInt(8, 23))
            this.actor.setYVelocity(randomInt(-15, -46))
        else:
            this._DummyImageInstance = addImgInst("AxeToss.png")
    elif this._WeaponType == 104:
        this._DummyImageInstance = addImgInst("CheeseChip.png")
    attachImageToActor(this._DummyImageInstance, this.actor, 0, 0, 1)
    GrowImgInstREAL(this._DummyImageInstance, 1, 1, 1, "OriginCentered")
    if this._WeaponType == 100:
        AdjustImgInst("width", this._DummyImageInstance, 100 * this._MultiArrow)
    if this._WeaponType == 100 and Talent(1, 197 = SENTINEL AXES) > 0:
        AdjustImgInst(
            "width", this._DummyImageInstance, 100 * this._MultiArrow
            * (1 + Talent(1, 197 = SENTINEL AXES) / 100)
        )
        AdjustImgInst(
            "height", this._DummyImageInstance, 100
            * (1 + Talent(1, 197 = SENTINEL AXES) / 100)
        )
    spinImageBy(this._DummyImageInstance, 3600 * this._MultiArrow, 5, Easing.linear)
    runLater(4000, this.actor):
        fadeImageTo(this._DummyImageInstance, 0, 0.3, Easing.linear)
    runLater(4300, this.actor):
        recycleActor(this.actor)
    if this._Owner == 1:
        r = 0
        while r < 30:
            o = r++
            runLater(150 * (o + 1), this.actor) given t:
                for index7 in range(len(save.MapMonstersList)):
                    if index7 not in this._DummyfNumberLIST
                        and Hitscanning(index7, this.actor.getXCenter() + 20, this.actor.getYCenter() + 20, round(60 * (1 + Talent(1, 197 = SENTINEL AXES) / 100))) == 1
                        and (len(this._DummyfNumberLIST) <= Talent(2, 106 = AXE HURL) + Talent(2, 197 = SENTINEL AXES) or len(this._DummyfNumberLIST) <= 3 and this._WeaponType == 104):
                        save.DummyList = []
                        if this._WeaponType == 100:
                            save.DummyList.push(
                                Talent(1, 106 = AXE HURL) / 100
                            )
                        elif this._WeaponType == 104:
                            save.DummyList.push(
                                Talent(1, 363 = NACHO PARTY) / 100
                            )
                        save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[index7], save.DummyList))
                        this._DummyfNumberLIST.push(index7)
elif this._WeaponType == 101:
    this._DummyImageInstance = addImgInst("ArrowHM.png")
    this._DummyImageInstance.set_alpha(0)
    this._DmageDealt = if this._Owner == 1 then save.dummyDamageDealt else this._MPcode
    GrowImgInstREAL(this._DummyImageInstance, 1, 1, 1, "OriginCentered")
    runLater(400 * (this._DmageDealt + 1), this.actor) given i:
        attachImageToActor(this._DummyImageInstance, this.actor, 0, 0, 1)
        fadeImageTo(this._DummyImageInstance, 1, 0.15, Easing.linear)
        this._DummyImageInstance.set_rotation(270)
        this.actor.setVelocity(270, 9)
        runLater(300, this.actor) given i:
            this._TargetEnemy = null
            r = 425 + GetBuffBonuses(288, 1)
            save.WeaponType = r
            temp = len(save.MapMonstersList)
            for o in range(temp): # walks save.MapMonstersList[0..temp - 1], save.MonsterAlive[1..temp]
                if save.MonsterHP[floor(save.MapMonstersList[o].ActorEvents_1._MonsterID)] > 0:
                    if save.MonsterAlive[o + 1] == 1:
                        s = CustomLists.NonDMGLinemonsterTypes
                        r = save.MonsterDefinitionsGET
                        s = r[save.MapMonstersList[o].ActorEvents_1._MonsterType].Type not in s
                    else:
                        s = false
                else:
                    s = false
                if not (not s
                    or save.CurrentMap == 216
                    and save.MapMonstersList[o].getYCenter() > 950):
                    s = Engine.engine
                    save.WeaponID = round(DistanceEqn(this.actor.getXCenter(), this.actor.getYCenter(), save.MapMonstersList[o].getXCenter(), save.MapMonstersList[o].getYCenter()))
                    if save.WeaponID < save.WeaponType:
                        s = Engine.engine
                        save.WeaponType = save.WeaponID
                        this._TargetEnemy = save.MapMonstersList[o]
            if null == this._TargetEnemy:
                this._DummyfNumberLIST = []
                this._DummyfNumberLIST.push(270)
                this._DummyfNumberLIST.push(200)
                this._DummyImageInstance.set_rotation(this._DummyfNumberLIST[0])
                i = 0
                while i < 25:
                    o = [i++]
                    runLater(20 * (o[0] + 1), this.actor) with t = o:
                        if t[0] <= 19:
                            this._DummyImageInstance.set_rotation(round(this._DummyfNumberLIST[0]
                              + (t[0] + 1) / 17 * this._DummyfNumberLIST[1]))
                            this.actor.setVelocity(this._DummyfNumberLIST[0]
                              + (t[0] + 1) / 17 * this._DummyfNumberLIST[1], 15
                              + 2 * t[0])
                            if t[0] == 19:
                                this._DummyfNumberLIST[0] = this._DummyImageInstance.get_rotation()
                                this._DummyfNumberLIST[1] = randomInt(115, 155)
                                  - (this._DummyfNumberLIST[0]
                                  - 360 * floor(this._DummyfNumberLIST[0] / 360))
                                if abs(this._DummyfNumberLIST[1]) > 180:
                                    if this._DummyfNumberLIST[1] > 0:
                                        this._DummyfNumberLIST[1] = 360
                                          - this._DummyfNumberLIST[1]
                                    else:
                                        this._DummyfNumberLIST[1] = 360
                                          + this._DummyfNumberLIST[1]
                        else:
                            this._DummyImageInstance.set_rotation(round(this._DummyfNumberLIST[0]
                              + (t[0] + -19 + 2 * (t[0] + -20)
                              - 4 * floor(t[0] / 23)
                              * (t[0] - 22)) / 5 * this._DummyfNumberLIST[1]))
                            this.actor.setVelocity(this._DummyfNumberLIST[0]
                              + (t[0] + -19 + 2 * (t[0] + -20)
                              - 4 * floor(t[0] / 23)
                              * (t[0] - 22)) / 5 * this._DummyfNumberLIST[1], 15
                              + 2 * t[0])
            else:
                this._DummyfNumberLIST = []
                this._DummyfNumberLIST.push(270)
                this._DummyfNumberLIST.push(
                    57.29577951308402
                    * Math.atan2(
                        this.actor.getYCenter()
                        - this._TargetEnemy.getYCenter(),
                        this._TargetEnemy.getXCenter()
                        - this.actor.getXCenter()
                    )
                )
                this._DummyfNumberLIST[1] = 90 + -1 * this._DummyfNumberLIST[1]
                this._DummyfNumberLIST.push(1)
                this._DummyImageInstance.set_rotation(this._DummyfNumberLIST[0])
                i = 0
                while i < 25:
                    temp = [i++]
                    runLater(20 * (temp[0] + 1), this.actor) with t = temp:
                        if t[0] <= 19:
                            this._DummyImageInstance.set_rotation(round(this._DummyfNumberLIST[0]
                              + (t[0] + 1) / 17 * this._DummyfNumberLIST[1]))
                            this.actor.setVelocity(this._DummyfNumberLIST[0]
                              + (t[0] + 1) / 17 * this._DummyfNumberLIST[1], 15
                              + 2 * t[0])
                            if t[0] == 19:
                                this._DummyfNumberLIST[0] = this._DummyImageInstance.get_rotation()
                                this._DummyfNumberLIST[1] = 17
                                  + RunCodeOfTypeXforThingY("atan2convert", str(round(57.29577951308402
                                  * Math.atan2(this.actor.getYCenter() - this._TargetEnemy.getYCenter(), this._TargetEnemy.getXCenter() - this.actor.getXCenter()))))
                                  - (this._DummyfNumberLIST[0]
                                  - 360 * floor(this._DummyfNumberLIST[0]
                                  / 360))
                                if abs(this._DummyfNumberLIST[1]) > 180:
                                    if this._DummyfNumberLIST[1] > 0:
                                        this._DummyfNumberLIST[1] = 360
                                          - this._DummyfNumberLIST[1]
                                    else:
                                        this._DummyfNumberLIST[1] = 360
                                          + this._DummyfNumberLIST[1]
                        else:
                            this._DummyImageInstance.set_rotation(round(this._DummyfNumberLIST[0]
                              + (t[0] + -19 + 2 * (t[0] + -20)
                              - 4 * floor(t[0] / 23)
                              * (t[0] - 22)) / 5 * this._DummyfNumberLIST[1]))
                            this.actor.setVelocity(this._DummyfNumberLIST[0]
                              + (t[0] + -19 + 2 * (t[0] + -20)
                              - 4 * floor(t[0] / 23)
                              * (t[0] - 22)) / 5 * this._DummyfNumberLIST[1], 15
                              + 2 * t[0])
            if null != this._TargetEnemy:
                runLater(500, this.actor) given t:
                    if null != this._TargetEnemy:
                        save.DummyNumber = DistanceEqn(
                            this.actor.getXCenter(),
                            this.actor.getYCenter(),
                            this._TargetEnemy.getXCenter(),
                            this._TargetEnemy.getYCenter()
                        )
                        if save.DummyNumber < 40:
                            save.DummyNumber = 0.01
                        else:
                            save.DummyNumber = floor(save.DummyNumber / 6.5)
                              / 100 - 0.04
                        runLater(
                            1000
                            * save.DummyNumber, this.actor
                        ) given t:
                            if this._Owner == 1:
                                save.DummyList = []
                                save.DummyList.push(
                                    Talent(2, 285 = HOMING ARROWS) / 100
                                )
                                save.DummyText = str(CreateDmgPixel(1, this._TargetEnemy, save.DummyList))
                            recycleActor(this.actor)
            else:
                runLater(1000, this.actor):
                    fadeImageTo(this._DummyImageInstance, 0, 0.2, Easing.linear)
                    runLater(200, this.actor):
                        recycleActor(this.actor)
elif this._WeaponType == 102:
    setYVelocity_value = this.actor.setYVelocity(
        this.actor.getYVelocity() + -1.5
    )
    if this._Owner == 1:
        this._MultiArrow = save.DummyNumber3
        this._MPcode = save.DummyNumber3
    else:
        this._MultiArrow = this._MPcode
    this._SmolD = 0
    if save.DummyNumber5 == 69:
        this._SmolD = 1
    this.actor.setXVelocity(13 * this._MultiArrow)
    this.actor.setYVelocity(35)
    for o in range(12):
        runLater(110 * (o + 1), this.actor):
            this.actor.setYVelocity(
                this.actor.getYVelocity() + -5.7
            )
            this.actor.setXVelocity(
                this.actor.getXVelocity() + 2.3 * this._MultiArrow
            )
    runLater(799.9999999999999, this.actor):
        setYVelocity_value
    runLater(899.9999999999999, this.actor):
        setYVelocity_value
    runLater(1000, this.actor):
        setYVelocity_value
    runLater(1100, this.actor):
        setYVelocity_value
    runLater(1200, this.actor):
        setYVelocity_value
    runLater(1300, this.actor):
        this.actor.setXVelocity(
            this.actor.getXVelocity() + -3 * this._MultiArrow
        )
    runLater(1400, this.actor):
        this.actor.setXVelocity(
            this.actor.getXVelocity() + -3 * this._MultiArrow
        )
    runLater(1500, this.actor):
        this.actor.setXVelocity(
            this.actor.getXVelocity() + -3 * this._MultiArrow
        )
    runLater(1600, this.actor):
        this.actor.setXVelocity(
            this.actor.getXVelocity() + -3 * this._MultiArrow
        )
    runLater(1700, this.actor):
        this.actor.setXVelocity(
            this.actor.getXVelocity() + -3 * this._MultiArrow
        )
    runLater(1800, this.actor):
        this.actor.setXVelocity(
            this.actor.getXVelocity() + -3 * this._MultiArrow
        )
    runLater(1900, this.actor):
        this.actor.setXVelocity(
            this.actor.getXVelocity() + -3 * this._MultiArrow
        )
    for o in range(8):
        runLater(1000 * (1.3 + 0.14 * (o + 1)), this.actor):
            this.actor.setYVelocity(
                this.actor.getYVelocity() + 6
            )
            this.actor.setXVelocity(
                this.actor.getXVelocity() + -9 * this._MultiArrow
            )
    for o in range(10):
        runLater(1000 * (1.8 + 0.14 * (o + 1)), this.actor):
            setYVelocity_value2
            this.actor.setXVelocity(
                this.actor.getXVelocity() + 2 * this._MultiArrow
            )
    this._ImgInstAttach = 0
    this._DmageDealt = 0
    runLater(500, this.actor):
        this._DmageDealt = 1
    this._DummyfNumberLIST = []
    if Talent(1, 166 = MEGA MONGORANG) > 90 and this._SmolD == 0:
        this._DummyImageInstance = addImgInst("Swordrang2.png")
    else:
        this._DummyImageInstance = addImgInst("Swordrang.png")
    attachImageToActor(this._DummyImageInstance, this.actor, 0, 0, 1)
    this._ImgInstAttach = 1
    GrowImgInstREAL(this._DummyImageInstance, 1, 1, 1, "OriginCentered")
    AdjustImgInst("width", this._DummyImageInstance, 100 * this._MultiArrow)
    if Talent(1, 166 = MEGA MONGORANG) > 90 and this._SmolD == 0:
        AdjustImgInst(
            "width", this._DummyImageInstance, this._MultiArrow
            * Talent(1, 166 = MEGA MONGORANG)
        )
        AdjustImgInst(
            "height", this._DummyImageInstance,
            Talent(1, 166 = MEGA MONGORANG)
        )
    spinImageBy(this._DummyImageInstance, 3600 * this._MultiArrow, 5, Easing.linear)
    runLater(4000, this.actor):
        if this._ImgInstAttach == 1:
            fadeImageTo(this._DummyImageInstance, 0, 0.3, Easing.linear)
    runLater(4300, this.actor):
        this._ImgInstAttach = 0
        recycleActor(this.actor)
    if this._Owner == 1:
        r = 0
        while r < 41:
            o = r++
            runLater(100 * (o + 1), this.actor) given t:
                if this._DmageDealt == 1:
                    if this._SmolD == 0:
                        t = this.actor.getXCenter()
                        i = this.actor.getYCenter()
                        n = save.OtherPlayers
                        r = n[UserInfo_entry].getXCenter()
                        n = save.OtherPlayers
                        t = DistanceEqn(
                            t, i, r,
                            n[UserInfo_entry].getYCenter()
                        ) < 50
                    else:
                        t = false
                else:
                    t = false
                if t:
                    save.AttackCooldowns[121] = 2
                    this._ImgInstAttach = 0
                    recycleActor(this.actor)
                else:
                    for index8 in range(len(save.MapMonstersList)):
                        if null != this._DummyfNumberLIST
                            and index8 not in this._DummyfNumberLIST
                            and Hitscanning(index8, this.actor.getXCenter() + 20, this.actor.getYCenter() + 20, 50 * max(1, (Talent(1, 166 = MEGA MONGORANG) - 100) / 100 * (1 - this._SmolD))) == 1
                            and len(this._DummyfNumberLIST) <= Talent(2, 121 = DAGGERANG) + Talent(2, 166 = MEGA MONGORANG):
                            save.DummyList = []
                            if "Tutorial" in getCurrentSceneName():
                                save.DummyList.push(1)
                            else:
                                save.DummyList.push(
                                    Talent(1, 121 = DAGGERANG) / 100
                                )
                            save.DummyText2 = str(CreateDmgPixel(1, save.MapMonstersList[index8], save.DummyList))
                            this._DummyfNumberLIST.push(index8)
if this._Owner == 1
    and Dungon() > 0
    and str(this._WeaponType) in CustomLists.RANDOlist[38]:
    FirebaseStorage.partyCastAbility(
        round(this._WeaponType),
        round(this.actor.getX()),
        round(this.actor.getY()), round(this._MPcode)
    )
runPeriodically(
    150,
    v(this, this._event_5), this.actor
)
runPeriodically(
    1000,
    v(this, this._event_3), this.actor
)
runPeriodically(
    100,
    v(this, this._event_6), this.actor
)
runPeriodically(
    100,
    v(this, this._event_113433), this.actor
)
runPeriodically(
    100,
    v(this, this._event_1525), this.actor
)
runPeriodically(
    100,
    v(this, this._event_27), this.actor
)
```

**Uses:** `AddStatusToMonster`, `AdjustImgInst`, `CreateDmgPixel`, `DistanceEqn`, `DoActionOnActor`, `Dungon`, `GetBuffBonuses`, `GrowImgInstREAL`, `Hitscanning`, `PlaySound`, `Player`, `PlayerHPmax`, `PlayerReach`, `RunCodeOfTypeXforThingY`, `Summoning`, `Talent`, `addImgInst`, `disableActorDrawing`, `enableActorDrawing`, `fadeTo`, `getAnimation`, `getCurrentFrame`, `getHeight`, `getLayerByName`, `getWidth`, `getX`, `getXCenter`, `getXVelocity`, `getY`, `getYCenter`, `getYVelocity`, `get_rotation`, `growTo`, `makeAlwaysSimulate`, `moveBy`, `moveToLayer`, `push`, `setAngle`, `setAnimation`, `setCurrentFrame`, `setVelocity`, `setX`, `setXCenter`, `setXVelocity`, `setY`, `setYVelocity`, `set_alpha`, `set_rotation`, `v`  
**Reads:** `AttackCooldowns`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText`, `DummyText2`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeLength`, `NodeX`, `NodeY`, `OtherPlayers`, `PlayerHP`, `SceneEvents_n`, `TakeDmgTimer`, `UserInfo`, `WeaponID`, `WeaponType`, `dummyActor`, `dummyCritDmgMulti`, `dummyDamageDealt`  
