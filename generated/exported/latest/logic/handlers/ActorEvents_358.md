# ActorEvents_358

5 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_01sec](#_event_01sec)
- [_event_01secsailing](#_event_01secsailing)
- [_event_1sec](#_event_1sec)
- [_event_Drawing](#_event_drawing)
- [init](#init)

---

### _event_01sec

**Inputs:** `e`

**Tables:** `RANDOlist[6][*]`, `TrappingInfo`, `TrappingInfo[*][0]`, `TrappingInfo[*][1]`, `WorshipNODESnETC[*][0]`, `WorshipNODESnETC[*][1][*]`

```python
WorshipNODESnETC_entry = CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][0]
if this.wrapper.enabled:
    if "BoxTrap" == this.actor.getAnimation():
        if this.actor.getCurrentFrame() == CustomLists.RANDOlist[6][floor(this._PersonalLIST[0] + 1)] - 1
            and this._PersonalLIST[1] != 1:
            if this._PersonalLIST[1] == 0:
                this._PersonalLIST[1] = 2
            if this._PersonalLIST[1] == 2:
                this.actor.setCurrentFrame(this.actor.getCurrentFrame())
        elif this._PersonalLIST[1] == 0:
            this.actor.setCurrentFrame(
                this.actor.getCurrentFrame() + 1
            )
        elif this._PersonalLIST[1] == 1:
            if this.actor.getCurrentFrame() == CustomLists.RANDOlist[6][floor(this._PersonalLIST[0])]:
                this._PersonalLIST[1] = 3
                this.actor.setCurrentFrame(this.actor.getCurrentFrame())
                this.actor.fadeTo(0, 0.95, Easing.quadIn)
                runLater(1000, this.actor) given e:
                    TaskProgress(2, 5, "add", 1)
                    giveEXP(
                        7,
                        save.PlacedTraps[floor(this._PersonalNUM)][7]
                    )
                    if "Critter1" == save.PlacedTraps[floor(this._PersonalNUM)][3]:
                        if save.Tasks[5][2] == 0:
                            TaskProgress(2, 8, "add", 1)
                    elif "Critter3" == save.PlacedTraps[floor(this._PersonalNUM)][3]:
                        if save.Tasks[5][2] == 1:
                            TaskProgress(2, 8, "add", 1)
                    elif "Critter4" == save.PlacedTraps[floor(this._PersonalNUM)][3]:
                        if save.Tasks[5][2] == 2:
                            TaskProgress(2, 8, "add", 1)
                    elif "Critter6" == save.PlacedTraps[floor(this._PersonalNUM)][3]
                        and save.Tasks[5][2] == 3:
                        TaskProgress(2, 8, "add", 1)
                    for n in range(len(CustomLists.TrappingInfo)):
                        if CustomLists.TrappingInfo[n][0] == save.CurrentMap:
                            this._DummyNumber = CustomLists.TrappingInfo[n][1]
                    e = 0
                    while e < 5:
                        n = e
                        e += 1
                        if n < 4:
                            if n == 3:
                                DropSomething(
                                    str(save.PlacedTraps[floor(this._PersonalNUM)][3]),
                                    floor(
                                        save.PlacedTraps[floor(this._PersonalNUM)][4] % 4
                                        + save.PlacedTraps[floor(this._PersonalNUM)][4]
                                          / 4
                                    ), 0, n, 3, this._DummyNumber, 0,
                                    this.actor.getXCenter() - 28, this._DummyNumber
                                )
                            else:
                                DropSomething(
                                    str(save.PlacedTraps[floor(this._PersonalNUM)][3]),
                                    floor(save.PlacedTraps[floor(this._PersonalNUM)][4]
                                      / 4), 0, n, 3, this._DummyNumber, 0,
                                    this.actor.getXCenter() - 28, this._DummyNumber
                                )
                        elif save.PlacedTraps[floor(this._PersonalNUM)][8] * (1 + TrappingStuffs("RareBonusOnOpen", 0) / 100) / round(1 + prayersReal(3, 1)) > 100 * randomFloat():
                            DropSomething(
                                save.PlacedTraps[floor(this._PersonalNUM)][3] + "A",
                                round(
                                    (1 + prayersReal(3, 0))
                                    * TrappingStuffs("RareBonusOnOpenMULTI", 0)
                                ), 0, 5, 5, this._DummyNumber, 0,
                                this.actor.getXCenter() - 28, this._DummyNumber
                            )
                    if pow(save.PlacedTraps[floor(this._PersonalNUM)][6] / 3600 * 4, 0.62) * ArbitraryCode("CardChanceMulti") > 100 * randomFloat():
                        save.DummyNumber = round(StringTools.replace(str(save.PlacedTraps[floor(this._PersonalNUM)][3]), "Critter", ""))
                        if save.DummyNumber < 4:
                            save.DummyText2 = "CardsD" + (18 + save.DummyNumber)
                        elif save.DummyNumber < 8:
                            save.DummyText2 = "CardsF" + save.DummyNumber
                        elif save.DummyNumber < 11:
                            save.DummyText2 = "CardsF" + (9 + save.DummyNumber)
                        elif save.DummyNumber == 11:
                            save.DummyText2 = "CardsF47"
                        else:
                            save.DummyText2 = "Blank"
                        if "Blank" != save.DummyText2:
                            DropSomething(
                                save.DummyText2, 1, 0, 0, 0, this._DummyNumber, 1,
                                this.actor.getXCenter() - 28, this._DummyNumber
                            )
                    ConsumeFoods(-9)
                    this._DummyList = []
                    this._DummyList.push(-1)
                    this._DummyList.push(0)
                    this._DummyList.push(0)
                    this._DummyList.push(0)
                    this._DummyList.push(0)
                    this._DummyList.push(0)
                    this._DummyList.push(0)
                    this._DummyList.push(0)
                    save.PlacedTraps[floor(this._PersonalNUM)] = this._DummyList
                    recycleActor(this.actor)
            else:
                this.actor.setCurrentFrame(
                    this.actor.getCurrentFrame() - 1
                )
    elif "Tower" == this.actor.getAnimation():
        if len(str(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][9])) > 0.5:
            this.actor.setCurrentFrame(floor(1
              + this._PersonalLIST[0] + 9
              * max(0, min(1, floor((save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5] + -5) / 10)))))
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Shrine" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Switch" != this.actor.getAnimation():
        if "Skull" == this.actor.getAnimation():
            if this.actor.getCurrentFrame() == 27:
                this.actor.setCurrentFrame(21)
        elif "Wizard" == this.actor.getAnimation():
            getCurrentFrame_value = round(this.actor.getCurrentFrame()
              - 15 * this._PersonalNUM)
            if not (getCurrentFrame_value != 14 and getCurrentFrame_value != 4):
                this.actor.setCurrentFrame(this.actor.getCurrentFrame())
            if getCurrentFrame_value == 4:
                this._PersonalLIST[2] = "Filler"
                this._PersonalLIST[3] = 0
                this._PersonalLIST[4] = -1
                this._PersonalLIST[5] = -1
                if this._PersonalLIST[0] == 6:
                    if len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][6].ActorEvents_358._PersonalLIST[4]) < round(4 + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][4]):
                        save.DummyList = []
                        save.DummyList.push(TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]))
                        save.DummyList.push(this.actor.getXCenter())
                        save.DummyList.push(
                            2
                            + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][5]
                        )
                        save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][1])
                        if this._PersonalLIST[8] == 1:
                            save.DummyList.push(-1)
                        else:
                            save.DummyList.push(1)
                        save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][6].ActorEvents_358._PersonalLIST[4])
                        save.DummyList.push(max(1, TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5])))
                        save.WeaponType = 5
                        createRecycledActor(
                            getActorType(478),
                            round(this.actor.getXCenter() - 19),
                            round(this.actor.getYCenter() - 19), 0
                        )
                        save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][6].ActorEvents_358._PersonalLIST[4].push(getLastCreatedActor())
                        save.DummyList = []
                        this.actor.setCurrentFrame(round(5
                          + 15 * this._PersonalLIST[0]))
                        save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                else:
                    for r in range(len(save.MapMonstersList)):
                        this._PersonalLIST[6] = 0
                        if save.MapMonstersList[r].ActorEvents_1._IsWorshipMob == 1
                            and Hitscanning(r, this.actor.getXCenter(), this.actor.getYCenter(), TowerStats("range", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5])) == 1:
                            if this._PersonalLIST[5] == -1
                                and this._PersonalLIST[4] == -1:
                                this._PersonalLIST[6] = 1
                            elif WorshipNODESnETC_entry.indexOf(save.MapMonstersList[r].ActorEvents_1._MonsterNODE) == WorshipNODESnETC_entry.indexOf(this._PersonalLIST[4]):
                                if CustomLists.WorshipNODESnETC[floor(WorshipStuff("TrialType", save.CurrentMap))][1][WorshipNODESnETC_entry.indexOf(save.MapMonstersList[r].ActorEvents_1._MonsterNODE)] == 0:
                                    if save.MapMonstersList[r].getXCenter() > this._PersonalLIST[5]:
                                        this._PersonalLIST[6] = 1
                                elif save.MapMonstersList[r].getXCenter() < this._PersonalLIST[5]:
                                    this._PersonalLIST[6] = 1
                            elif WorshipNODESnETC_entry.indexOf(save.MapMonstersList[r].ActorEvents_1._MonsterNODE) > WorshipNODESnETC_entry.indexOf(this._PersonalLIST[4]):
                                this._PersonalLIST[6] = 1
                            if this._PersonalLIST[6] == 1:
                                this._PersonalLIST[2] = save.MapMonstersList[r]
                                this._PersonalLIST[3] = 1
                                this._PersonalLIST[4] = save.MapMonstersList[r].ActorEvents_1._MonsterNODE
                                this._PersonalLIST[5] = save.MapMonstersList[r].getXCenter()
                                this._PersonalLIST[6] = 0
                    if this._PersonalLIST[3] != 0:
                        if this._PersonalLIST[0] == 0:
                            save.DummyText = "WorshipTowerDMG" + TowerStats(
                                "damage", this._PersonalLIST[0],
                                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]
                            )
                            save.DummyList = []
                            save.DummyList.push(1)
                            this._DummyNumber = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][3]
                            if this._DummyNumber - 100 * floor(this._DummyNumber / 100) > randomInt(0, 100):
                                this._DummyNumber = 2 + floor(this._DummyNumber / 100)
                            else:
                                this._DummyNumber = 1 + floor(this._DummyNumber / 100)
                            if save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][1] > randomInt(0, 1000) / 10:
                                save.dummyCritDmgMulti = WorshipStuff("TowerCritDmg", 0)
                            else:
                                save.dummyCritDmgMulti = 1
                            save.DummyText2 = str(CreateDmgPixel(round(this._DummyNumber), this._PersonalLIST[2], save.DummyList))
                            if this._PersonalLIST[2].ActorEvents_1._SizeMulti != 4:
                                for index in range(round(this._DummyNumber)):
                                    this._DummyNumber = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][5]
                                    if this._DummyNumber > 0:
                                        if this._PersonalLIST[2].getXVelocity() > 0:
                                            this._PersonalLIST[2].setX(round(max(save.NodeX[floor(this._PersonalLIST[2].ActorEvents_1._MonsterNODE)]
                                              + 10, this._PersonalLIST[2].getX()
                                              - this._DummyNumber)))
                                        else:
                                            this._PersonalLIST[2].setX(round(min(save.NodeLength[floor(this._PersonalLIST[2].ActorEvents_1._MonsterNODE)]
                                              - 10, this._PersonalLIST[2].getX()
                                              + this._DummyNumber)))
                            this.actor.setCurrentFrame(round(5
                              + 15 * this._PersonalLIST[0]))
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                        elif this._PersonalLIST[0] == 1:
                            save.DummyList = []
                            if this._PersonalLIST[2].getXCenter() + 12 * this._PersonalLIST[2].getXVelocity() > this.actor.getXCenter():
                                save.DummyList.push(1)
                            else:
                                save.DummyList.push(-1)
                            save.DummyList.push(this._PersonalLIST[2].ActorEvents_1._MonsterNODE)
                            save.DummyList.push(max(save.NodeX[floor(save.DummyList[1])], min(save.NodeLength[floor(save.DummyList[1])], round(this._PersonalLIST[2].getXCenter() + 18.3 * this._PersonalLIST[2].getXVelocity()))))
                            save.DummyList.push(TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]))
                            save.DummyList.push(round(100
                              + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][5]))
                            save.DummyList.push(0)
                            save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][1])
                            save.WeaponType = 1
                            createRecycledActor(
                                getActorType(478),
                                this.actor.getXCenter() - 22,
                                round(
                                    save.NodeY[floor(save.DummyList[1])] - 51
                                ), 0
                            )
                            if save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][4] > randomInt(1, 100):
                                save.WeaponType = 1
                                save.DummyList = FirebaseStorage.deepCopyList(save.DummyList)
                                save.DummyList[2] = max(save.NodeX[floor(save.DummyList[1])], min(save.NodeLength[floor(save.DummyList[1])], round(randomInt(-50, 50)
                                  + (this._PersonalLIST[2].getXCenter() + 12 * this._PersonalLIST[2].getXVelocity()))))
                                save.DummyList[5] = 0.5
                                createRecycledActor(
                                    getActorType(478),
                                    this.actor.getXCenter() - 22,
                                    round(
                                        save.NodeY[floor(save.DummyList[1])] - 51
                                    ), 0
                                )
                            save.DummyList = []
                            this.actor.setCurrentFrame(round(5
                              + 15 * this._PersonalLIST[0]))
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                        elif this._PersonalLIST[0] == 2:
                            if this._PersonalLIST[2].ActorEvents_1._MonsterNODE == save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][1]:
                                save.DummyList = []
                                if this._PersonalLIST[2].getXCenter() > this.actor.getXCenter():
                                    save.DummyList.push(1)
                                else:
                                    save.DummyList.push(-1)
                                save.DummyList.push(TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]))
                                save.DummyList.push(
                                    2.5
                                    * (1 + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][4]
                                      / 100)
                                )
                                save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][1])
                                save.DummyList.push(
                                    5
                                    + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][5]
                                )
                                save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][1])
                                save.WeaponType = 0
                                createRecycledActor(
                                    getActorType(478),
                                    this.actor.getXCenter(),
                                    round(
                                        save.NodeY[floor(save.DummyList[3])] - 31
                                    ), 0
                                )
                                save.DummyList = []
                                this.actor.setCurrentFrame(round(5
                                  + 15 * this._PersonalLIST[0]))
                                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                        elif this._PersonalLIST[0] == 3:
                            if this.actor.getXCenter() > this._PersonalLIST[2].getXCenter()
                                and this._PersonalLIST[8] == -1
                                or this._PersonalLIST[8] == 1
                                and this._PersonalLIST[2].getXCenter() > this.actor.getXCenter():
                                save.DummyList = []
                                save.DummyList.push(TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]))
                                save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][4])
                                save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][5])
                                save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][1])
                                save.DummyList.push(
                                    TowerStats(
                                        "range", this._PersonalLIST[0],
                                        save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]
                                    ) - 6
                                )
                                save.WeaponType = 3
                                createRecycledActor(
                                    getActorType(478),
                                    round(this.actor.getXCenter() - 19),
                                    round(this.actor.getYCenter() - 5), 0
                                )
                                save.DummyList = []
                                this.actor.setCurrentFrame(round(5
                                  + 15 * this._PersonalLIST[0]))
                                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                        elif this._PersonalLIST[0] == 8:
                            save.DummyList = []
                            save.DummyList.push(TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]))
                            save.DummyList.push(0)
                            save.DummyList.push(0)
                            save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][1])
                            save.DummyList.push(
                                TowerStats(
                                    "range", this._PersonalLIST[0],
                                    save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]
                                ) - 6
                            )
                            save.WeaponType = 7
                            createRecycledActor(
                                getActorType(478),
                                round(this.actor.getXCenter() - 19),
                                round(this.actor.getYCenter() - 5), 0
                            )
                            save.DummyList = []
                            this.actor.setCurrentFrame(round(5
                              + 15 * this._PersonalLIST[0]))
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                            if randomInt(1, 100) < save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][4]:
                                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = 0.5
                                  * save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4]
                        elif this._PersonalLIST[0] == 4:
                            save.DummyList = []
                            save.DummyList.push(this._PersonalLIST[2])
                            save.DummyList.push(TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]))
                            if save.MonsterHP[floor(this._PersonalLIST[2].ActorEvents_1._MonsterID)] / this._PersonalLIST[2].ActorEvents_1._MonsterHPtot < 0.6:
                                save.DummyList[1] *= (1
                                  + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][4]
                                  / 100)
                            save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][1])
                            save.WeaponType = 2
                            createRecycledActor(
                                getActorType(478),
                                this._PersonalLIST[2].getXCenter(),
                                round(save.NodeY[floor(this._PersonalLIST[2].ActorEvents_1._MonsterNODE)]
                                  - 55), 0
                            )
                            save.DummyList = []
                            this.actor.setCurrentFrame(round(5
                              + 15 * this._PersonalLIST[0]))
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                        elif this._PersonalLIST[0] == 5:
                            this.actor.setCurrentFrame(round(5
                              + 15 * this._PersonalLIST[0]))
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
                        elif this._PersonalLIST[0] == 7:
                            save.DummyList = []
                            save.DummyList.push(TowerStats("damage", this._PersonalLIST[0], save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][5]))
                            save.DummyList.push(this._PersonalLIST[2].ActorEvents_1._MonsterNODE)
                            save.DummyList.push(
                                10
                                + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][4]
                            )
                            save.DummyList.push(
                                2
                                / (1 + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][5]
                                  / 100)
                            )
                            save.DummyList.push(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][10][1])
                            save.WeaponType = 6
                            createRecycledActor(
                                getActorType(478),
                                this._PersonalLIST[2].getXCenter(),
                                round(save.NodeY[floor(this._PersonalLIST[2].ActorEvents_1._MonsterNODE)]
                                  - 24), 0
                            )
                            save.DummyList = []
                            this.actor.setCurrentFrame(round(5
                              + 15 * this._PersonalLIST[0]))
                            save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][4] = save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][floor(this._PersonalLIST[1])][8]
        elif "W6shop" == this.actor.getAnimation():
            if this.actor.getCurrentFrame() == 0 and randomInt(1, 25) == 1:
                this.actor.setCurrentFrame(1)
            if this.actor.getCurrentFrame() == 13 and randomInt(1, 15) == 1:
                if randomInt(1, 3) == 1:
                    this.actor.setCurrentFrame(14)
                else:
                    this.actor.setCurrentFrame(8)
```

**Uses:** `ArbitraryCode`, `ConsumeFoods`, `CreateDmgPixel`, `DropSomething`, `Hitscanning`, `TaskProgress`, `TowerStats`, `TrappingStuffs`, `WorshipStuff`, `fadeTo`, `getAnimation`, `getCurrentFrame`, `getX`, `getXCenter`, `getXVelocity`, `getYCenter`, `giveEXP`, `indexOf`, `prayersReal`, `push`, `setCurrentFrame`, `setX`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyList`, `DummyNumber`, `DummyText`, `DummyText2`, `MapMonstersList`, `MonsterHP`, `NodeLength`, `NodeX`, `NodeY`, `PixelHelperActor`, `PlacedTraps`, `Tasks`, `WeaponType`, `dummyCritDmgMulti`  

### _event_01secsailing

**Inputs:** `e`

**Tables:** `RiftStuff[0][*]`

```python
NodeX_entry = save.NodeX[floor(this._PersonalNUM)]
if this.wrapper.enabled:
    if "RiftPortal" == this.actor.getAnimation():
        if this._PersonalNUM == 2.1:
            this._DummynumberLIST[4].push(addImgInst("PongBall.png"))
            setFilterForImage(
                this._DummynumberLIST[4][len(this._DummynumberLIST[4]) - 1],
                createHueFilter(160)
            )
            attachImageToActor(this._DummynumberLIST[4][len(this._DummynumberLIST[4])
              - 1], this.actor, floor(33
              + randomInt(25, 60) * pow(-1, randomInt(1, 2))), floor(41
              + randomInt(32, 60) * pow(-1, randomInt(1, 2))), 1)
            this._DummyNumber = 10 * randomInt(2, 5)
            AdjustImgInst("width", this._DummynumberLIST[4][len(this._DummynumberLIST[4])
              - 1], this._DummyNumber)
            AdjustImgInst("height", this._DummynumberLIST[4][len(this._DummynumberLIST[4])
              - 1], this._DummyNumber)
            this._DummyNumber = randomFloatBetween(0.5, 0.9)
            moveImageTo(this._DummynumberLIST[4][len(this._DummynumberLIST[4])
              - 1], 33, 41, this._DummyNumber, Easing.quadInOut)
            fadeImageTo(this._DummynumberLIST[4][len(this._DummynumberLIST[4])
              - 1], 0, this._DummyNumber
              - 0.12, Easing.quadIn)
            this._DummyNumber = 0
            for index in range(len(this._DummynumberLIST[4])):
                if this._DummynumberLIST[4][round(index + this._DummyNumber)].get_alpha() < 0.01:
                    removeImage(this._DummynumberLIST[4][round(index
                      + this._DummyNumber)])
                    this._DummynumberLIST[4].splice(round(index + this._DummyNumber), 1)
                    this._DummyNumber -= 1
            if this.actor.getCurrentFrame() == 14:
                runLater(50, this.actor):
                    this.actor.setCurrentFrame(9)
            if not isTransitioning()
                and DistanceEqn(Player("actor")[0].getXCenter(), Player("actor")[0].getY(), this.actor.getXCenter(), this.actor.getYCenter()) < 120:
                Teleport(166)
                save.Rift[0] = round(save.PixelHelperActor[8].ActorEvents_481._GenINFO[89]
                  + 1)
                save.Rift[1 = Rift task progress] = 0
                save.Rift[2] = ""
        if this._PersonalNUM == 0:
            this.actor.setCurrentFrame(0)
            if DistanceEqn(Player("actor")[0].getXCenter(), Player("actor")[0].getY(), this.actor.getXCenter(), this.actor.getYCenter()) < 160:
                this._PersonalNUM = 0.5
                this.actor.setCurrentFrame(1)
                this._DummynumberLIST[1] = 1
                runLater(350, this.actor) given e:
                    this._DummynumberLIST[0] = 0
                    if len(this._PersonalLIST) != 0:
                        for index2 in range(len(this._PersonalLIST)):
                            removeImage(this._PersonalLIST[index2])
                    this._PersonalLIST = []
                    save.DummyText = StringTools.replace(
                        str(CustomLists.RiftStuff[0][floor(RiftStuff("Task", 0))]), "{",
                        str(round(save.Rift[1 = Rift task progress]))
                    )
                    temp = []
                    save.DummyList = temp
                    save.DummyList.push(180)
                    save.DummyList.push(10)
                    save.DummyList.push("")
                    this._fonto = getFont(33)
                    save.DummyList.push(this._fonto)
                    this._PersonalLIST2 = linesofText(
                        save.DummyText,
                        save.DummyList
                    )
                    this._DummyNumber = 0
                    e = 0
                    save.DummyNumber5 = 0
                    n = len(this._PersonalLIST2)
                    while e < n:
                        s = [e++]
                        this._DummyNumber2 = s[0]
                        if this._DummyNumber2 - 1 >= 0:
                            r = Engine.engine
                            save.DummyNumber5 += 0.03
                              * len(str(this._PersonalLIST2[floor(this._DummyNumber2
                              - 1)]))
                        runLater(1000 * save.DummyNumber5, this.actor) with e = s given n:
                            this._DummyNumber2 = e[0]
                            n = 0
                            while n < len(str(this._PersonalLIST2[floor(this._DummyNumber2)])):
                                r = [n++]
                                this._DummyNumber = 0
                                runLater(30 * r[0], this.actor) with e = r given n:
                                    if "." == str(this._PersonalLIST2[floor(this._DummyNumber2)]).charAt(e[0]):
                                        this._PersonalLIST.push(addImgInst("periodr_w.png"))
                                    elif "'" == str(this._PersonalLIST2[floor(this._DummyNumber2)]).charAt(e[0]):
                                        this._PersonalLIST.push(addImgInst("apostrophe_w.png"))
                                    elif "," == str(this._PersonalLIST2[floor(this._DummyNumber2)]).charAt(e[0]):
                                        this._PersonalLIST.push(addImgInst("comma_w.png"))
                                    else:
                                        this._PersonalLIST.push(addImgInst(str(this._PersonalLIST2[floor(this._DummyNumber2)]).charAt(e[0])
                                          + "_w.png"))
                                    this._PersonalLIST[floor(this._DummynumberLIST[0])].set_alpha(0)
                                    attachImageToActor(this._PersonalLIST[floor(this._DummynumberLIST[0])], this.actor, randomInt(-100, 100), randomInt(-50, 50), 1)
                                    fadeImageTo(this._PersonalLIST[floor(this._DummynumberLIST[0])], 1, 0.5, Easing.linear)
                                    moveImageTo(
                                        this._PersonalLIST[floor(this._DummynumberLIST[0])],
                                        round(
                                            54 + this._DummyNumber
                                            - getFont(33).getTextWidth(str(this._PersonalLIST2[floor(this._DummyNumber2)]))
                                              / Engine.SCALE / 2
                                        ), 16 * this._DummyNumber2
                                          - 50, 0.5, Easing.expoInOut
                                    )
                                    n = this._DummyNumber - 1
                                    this._DummyNumber = n
                                      + (this._PersonalLIST[floor(this._DummynumberLIST[0])].get_width()
                                      / Engine.SCALE)
                                    if "temp" == str(this._PersonalLIST2[floor(this._DummyNumber2)]).charAt(e[0]):
                                        this._DummyNumber += 1
                                    this._DummynumberLIST[0] += 1
                                    if this._DummyNumber2 + 1 == len(this._PersonalLIST2):
                                        runLater(1250, this.actor):
                                            this._DummynumberLIST[1] = 0
        if this._PersonalNUM == 0.5
            and this.actor.getCurrentFrame() == 8
            and this._DummynumberLIST[1] == 0:
            this._PersonalNUM = 1
        if this._PersonalNUM == 1:
            this.actor.setCurrentFrame(8)
            if not (DistanceEqn(Player("actor")[0].getXCenter(), Player("actor")[0].getY(), this.actor.getXCenter(), this.actor.getYCenter()) < 175):
                this._PersonalNUM = 1.5
                this.actor.setCurrentFrame(7)
                for r in range(len(this._PersonalLIST)):
                    fadeImageTo(this._PersonalLIST[r], 0, 0.25, Easing.linear)
                e = 0
                while e < 7:
                    r = [e++]
                    runLater(100 * (r[0] + 1), this.actor) with e = r given t:
                        this.actor.setCurrentFrame(6 - e[0])
                        if e[0] == 6:
                            for index3 in range(len(this._PersonalLIST)):
                                removeImage(this._PersonalLIST[index3])
                            this._PersonalLIST = []
                            this._PersonalNUM = 0
        if RiftStuff("RiftCompleted", 0) == 1
            and (this._PersonalNUM == 0 or this._PersonalNUM == 1):
            if len(this._PersonalLIST) != 0:
                for index4 in range(len(this._PersonalLIST)):
                    removeImage(this._PersonalLIST[index4])
            this._PersonalNUM = 1.95
            save.PixelHelperActor[4].ActorEvents_229._GenInfo[16][0] = 0
            runLater(2000, this.actor) given e:
                this.actor.setCurrentFrame(1)
                runLater(620, this.actor) given e:
                    save.PopupType = 0
                    save.DummyText2 = "ParticlateExplosion"
                    save.DummyNumber2 = 0
                    createRecycledActor(
                        getActorType(262), 705, 315, 0
                    )
                    save.PopupType = 0
                    save.DummyText2 = "ParticlateExplosion"
                    save.DummyNumber2 = 0
                    createRecycledActor(
                        getActorType(262), 705, 315, 0
                    )
                    this._PersonalNUM = 2
                    runLater(1300, this.actor):
                        this._PersonalNUM = 2.1
                    runLater(120, this.actor):
                        this.actor.setCurrentFrame(9)
    if "Captain" == this.actor.getAnimation():
        if this._PersonalLIST[3] == 0 or this._PersonalLIST[3] == 3:
            e = 0
            while e < 5:
                r = e++
                runLater(20 * (r + 1), this.actor) given e:
                    this._DummyNumber = round((this.actor.getCurrentFrame()
                      - 18 * this._PersonalLIST[2]))
                    if this._DummyNumber == 8:
                        this.actor.setCurrentFrame(floor(18 * this._PersonalLIST[2]))
                    if this._DummyNumber == 17:
                        this.actor.setCurrentFrame(floor(9
                          + 18 * this._PersonalLIST[2]))
            if this._PersonalLIST[3] != 3:
                this._DummyNumber = 0
                this._PersonalLIST[1] -= 0.1
                if this._PersonalLIST[1] < 0:
                    this._PersonalLIST[1] = randomInt(6, 9)
                    if randomInt(1, 3) == 1:
                        this._PersonalLIST[0] = 0
                    else:
                        this._PersonalLIST[0] = pow(-1, randomInt(1, 2))
                    this.actor.setXVelocity(randomInt(3, 4) * this._PersonalLIST[0])
                    this._DummyNumber = 1
                if (this.actor.getX() < save.NodeX[9] + 25 or this.actor.getX() > save.NodeLength[9] - 66)
                    and abs(this.actor.getXVelocity()) > 0.5:
                    this._PersonalLIST[1] = randomInt(6, 9)
                    this._PersonalLIST[0] = -1 * this._PersonalLIST[0]
                    this.actor.setXVelocity(randomInt(3, 4) * this._PersonalLIST[0])
                    if this.actor.getX() < save.NodeX[9] + 25:
                        this.actor.setX(
                            save.NodeX[9] + 25
                        )
                    else:
                        this.actor.setX(
                            save.NodeLength[9] - 66
                        )
                    this.actor.setX(
                        this.actor.getX() + 2 * this._PersonalLIST[0]
                    )
                    this._DummyNumber = 1
                if this._DummyNumber == 1:
                    if this._PersonalLIST[0] == 0:
                        this.actor.setCurrentFrame(floor(18 * this._PersonalLIST[2]))
                    else:
                        this.actor.growTo(round(200 * this._PersonalLIST[0])
                          / 100, 2, 0, Easing.linear)
                        this.actor.setCurrentFrame(floor(9
                          + 18 * this._PersonalLIST[2]))
    elif not ("ChestSlug" != this.actor.getAnimation()
        and "ChestSlug2" != this.actor.getAnimation()
        and "DivSpirit" != this.actor.getAnimation()
        and "RupieSlug" != this.actor.getAnimation()
        and "RupieSlug2" != this.actor.getAnimation()):
        if this.actor.getX() < NodeX_entry + 15
            or this.actor.getX() > save.NodeLength[floor(this._PersonalNUM)] - 40:
            this.actor.setXVelocity(
                -1 * randomFloatBetween(0.4, 2.1)
                * round(2 * ceil(this.actor.getXVelocity() / 100) - 1)
            )
            if this.actor.getX() < NodeX_entry + 15:
                this.actor.setX(NodeX_entry + 17)
            else:
                this.actor.setX(
                    save.NodeLength[floor(this._PersonalNUM)] - 42
                )
            this.actor.setX(
                this.actor.getX() + 3
                * this.actor.getXVelocity()
            )
            if "ChestSlug" == this.actor.getAnimation()
                or "ChestSlug2" == this.actor.getAnimation()
                or "RupieSlug" == this.actor.getAnimation()
                or "RupieSlug2" == this.actor.getAnimation():
                this.actor.growTo(
                    round(100 * (2 * ceil(this.actor.getXVelocity() / 100) - 1))
                      / 100, 1, 0.1, Easing.linear
                )
            else:
                this.actor.growTo(
                    round(200 * (2 * ceil(this.actor.getXVelocity() / 100) - 1))
                      / 100, 2, 0.1, Easing.linear
                )
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `Player`, `RiftStuff`, `Teleport`, `addImgInst`, `charAt`, `getAnimation`, `getCurrentFrame`, `getTextWidth`, `getX`, `getXCenter`, `getXVelocity`, `getY`, `getYCenter`, `get_alpha`, `get_width`, `growTo`, `linesofText`, `push`, `setCurrentFrame`, `setX`, `setXVelocity`, `set_alpha`, `splice`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber2`, `DummyNumber5`, `DummyText`, `DummyText2`, `NodeLength`, `NodeX`, `PixelHelperActor`, `PopupType`, `Rift`  

### _event_1sec

**Inputs:** `e`

**Tables:** `WeeklyBOSS[*][8]`

```python
if this.wrapper.enabled:
    if "HuntSign" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
        if save.OptionsListAccount[47] > this.actor.getCurrentFrame():
            this.actor.enableActorDrawing()
    elif "Scenery" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif str(this.actor.getAnimation()).startswith("Weekly"):
        if save.OptionsListAccount[187] == 5:
            this._PersonalNUM = Dreamstuff("CloudProgressTOTAL,6", 1)
            this.actor.growTo(2, 0, 0.5, Easing.quadOut)
            runLater(500, this.actor):
                this.actor.moveBy(
                    0, 20
                    + CustomLists.WeeklyBOSS[floor(StringTools.replace(str(this.actor.getAnimation()), "Weekly", ""))][8], 0.05, Easing.linear
                )
            runLater(600, this.actor):
                this.actor.setAnimation("Grave")
                this.actor.growTo(2, 2, 0.5, Easing.quadOut)
    elif "RiftRock" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "RiftBonus" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Volcane" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Map" == this.actor.getAnimation():
        if randomInt(1, 8) == 1:
            if this.actor.getCurrentFrame() == 0:
                this.actor.setCurrentFrame(1)
            elif this.actor.getCurrentFrame() == 4:
                this.actor.setCurrentFrame(5)
    elif "ChipJewel" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Snoww" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Skull" == this.actor.getAnimation():
        if this.actor.getCurrentFrame() in (0, 6, 13, 20):
            if this.actor.getCurrentFrame() == 20:
                this.actor.setCurrentFrame(0)
            if randomInt(1, 5) == 1:
                if randomInt(1, 6) == 1:
                    this.actor.setCurrentFrame(14)
                elif randomInt(1, 4) == 1:
                    this.actor.setCurrentFrame(1)
                else:
                    this.actor.setCurrentFrame(7)
        elif this.actor.getCurrentFrame() == 27:
            this.actor.setCurrentFrame(21)
    elif "Switch" == this.actor.getAnimation():
        if this._PersonalLIST[1] != this._PersonalLIST[2]:
            this._PersonalLIST[3] = 5
            if this._PersonalLIST[2] == 0:
                DungAction("SwitchActivated", 0, 0)
                for index in range(7):
                    runLater(1000 * (0.1 + 0.1 * index), this.actor):
                        this.actor.setCurrentFrame(floor(min(this.actor.getCurrentFrame()
                          + 1, 5)))
                        if this.actor.getCurrentFrame() == 5:
                            this._PersonalLIST[2] = this._PersonalLIST[1]
            else:
                for index2 in range(7):
                    runLater(1000 * (0.1 + 0.1 * index2), this.actor):
                        this.actor.setCurrentFrame(floor(max(0, this.actor.getCurrentFrame()
                          + -1)))
                        if this.actor.getCurrentFrame() == 0:
                            this._PersonalLIST[2] = this._PersonalLIST[1]
        elif this._PersonalLIST[3] <= 0
            and this._PersonalLIST[0] == Player("node")[0]
            and DistanceEqn(Player("actor")[0].getXCenter(), 0, this.actor.getXCenter(), 0) < 75:
            this._PersonalLIST[1] = if this._PersonalLIST[1] == 0 then 1 else 0
        else:
            this._PersonalLIST[3] -= 1
            if this._PersonalLIST[1] == 4:
                this._PersonalLIST[1] = 0
                this._PersonalLIST[2] = 1
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
```

**Uses:** `DistanceEqn`, `Dreamstuff`, `DungAction`, `Player`, `enableActorDrawing`, `getAnimation`, `getCurrentFrame`, `getXCenter`, `growTo`, `moveBy`, `setAnimation`, `setCurrentFrame`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### _event_Drawing

**Inputs:** `graphics`, `i`, `s`

**Tables:** `NinjaInfo[4][*]`, `NinjaInfo[5][*]`

```python
Ninja_entry = save.Ninja[floor(this._PersonalNUM)][0]
if this.wrapper.enabled:
    if "Captain" == this.actor.getAnimation():
        if save.PixelHelperActor[23].ActorEvents_577._GenINFO[111] == 1
            and null != this._PersonalLIST
            and this._PersonalLIST[3] != 3:
            graphics.setFont(getFont(33))
            graphics.drawString(
                str(save.Number2Letter[floor(this._PersonalLIST[4] + 1)]), 9, -24
            )
    elif "NinjaJan" == this.actor.getAnimation():
        this.actor.set_alpha(
            (75 + 20 * Trigg("sin", 0, 0.18)) / 100
        )
    elif "AdartsP" == this.actor.getAnimation():
        if this.actor.getCurrentFrame() == 0:
            this.actor.setCurrentFrame(0)
    elif "RupieSlug" == this.actor.getAnimation():
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 10:
            this.actor.enableActorDrawing()
        else:
            this.actor.disableActorDrawing()
    elif "NinjaBoss" == this.actor.getAnimation():
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Ninja" == this.actor.getAnimation():
        if this.actor.getCurrentFrame() == 6:
            this.actor.setCurrentFrame(0)
        elif this.actor.getCurrentFrame() == 15:
            this.actor.setCurrentFrame(7)
        elif this.actor.getCurrentFrame() == 22:
            if randomInt(1, 3) == 1:
                this.actor.setCurrentFrame(23)
            else:
                this.actor.setCurrentFrame(16)
        elif this.actor.getCurrentFrame() == 30:
            if this._PersonalLIST[6] <= 0:
                this._PersonalLIST[6] = 1
                if randomInt(1, 3) == 1:
                    this.actor.setCurrentFrame(23)
                else:
                    this.actor.setCurrentFrame(16)
        elif this.actor.getCurrentFrame() == 41:
            this.actor.setCurrentFrame(31)
        elif this.actor.getCurrentFrame() == 49:
            if randomInt(1, 2) == 1:
                this.actor.setCurrentFrame(50)
            else:
                this.actor.setCurrentFrame(42)
        elif this.actor.getCurrentFrame() == 55:
            if this._PersonalLIST[6] <= 0:
                this._PersonalLIST[6] = 1
                if randomInt(1, 2) == 1:
                    this.actor.setCurrentFrame(50)
                else:
                    this.actor.setCurrentFrame(42)
        elif this.actor.getCurrentFrame() == 63 or this.actor.getCurrentFrame() == 73:
            if randomInt(1, 5) == 1:
                this.actor.setCurrentFrame(64)
            else:
                this.actor.setCurrentFrame(56)
        elif this.actor.getCurrentFrame() == 81 or this.actor.getCurrentFrame() == 89:
            if randomInt(1, 3) == 1:
                this.actor.setCurrentFrame(74)
            else:
                this.actor.setCurrentFrame(82)
        elif this.actor.getCurrentFrame() == 105:
            this.actor.setCurrentFrame(99)
        if this._PersonalLIST[4] == 1:
            if save.PixelHelperActor[24].ActorEvents_623._GenINFO[80] != 1
                and (this._PersonalNUM == save.PixelHelperActor[24].ActorEvents_623._GenINFO[74] or Ninja_entry >= 3 * save.Ninja[102][0] and Ninja_entry <= 3 * save.Ninja[102][0] + 2):
                if save.PixelHelperActor[24].ActorEvents_623._GenINFO[92] == 1
                    and Ninja_entry % 3 != 0:
                    this._PersonalLIST[2].set_alpha(0)
                else:
                    this._PersonalLIST[2].set_alpha(1)
            else:
                this._PersonalLIST[2].set_alpha(0)
            setXForImage(
                this._PersonalLIST[2],
                round(
                    4
                    + CustomLists.NinjaInfo[4][floor(this.actor.getCurrentFrame())]
                )
            )
            setYForImage(
                this._PersonalLIST[2],
                round(
                    -4
                    + CustomLists.NinjaInfo[5][floor(this.actor.getCurrentFrame())]
                )
            )
            if this.actor.getCurrentFrame() >= 16
                and this.actor.getCurrentFrame() <= 23
                or this.actor.getCurrentFrame() == 29
                or this.actor.getCurrentFrame() == 30:
                if this._PersonalLIST[5] == 0:
                    this._PersonalLIST[2].set_scaleX(round(-100
                      * this._PersonalLIST[2].get_scaleX())
                      / 100)
                    this._PersonalLIST[5] = 1
            elif this._PersonalLIST[5] == 1:
                this._PersonalLIST[2].set_scaleX(round(-100
                  * this._PersonalLIST[2].get_scaleX())
                  / 100)
                this._PersonalLIST[5] = 0
            if this._PersonalLIST[5] == 1:
                setXForImage(
                    this._PersonalLIST[2],
                    round(
                        37
                        + CustomLists.NinjaInfo[4][floor(this.actor.getCurrentFrame())]
                    )
                )
    elif "NinjaWep" == this.actor.getAnimation():
        this._DummyNumber = save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(this._PersonalNUM)][0].getCurrentFrame()
        if this._DummyNumber >= 56 and this._DummyNumber <= 73:
            this.actor.setCurrentFrame(round(this._DummyNumber - 55))
            this.actor.setCurrentFrame(floor(this.actor.getCurrentFrame()
              + 18 * this._PersonalLIST[1]))
        else:
            this.actor.setCurrentFrame(0)
        this.actor.setX(round(-10 + save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(this._PersonalNUM)][0].getX()))
        this.actor.setY(round(-10 + save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(this._PersonalNUM)][0].getY()))
        if this._PersonalLIST[0] != this._PersonalLIST[floor(save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(this._PersonalNUM)][0])]:
            this._PersonalLIST[0] = this._PersonalLIST[floor(save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(this._PersonalNUM)][0])]
            if this._PersonalLIST[0] != 0:
                this.actor.growTo(round(200 * this._PersonalLIST[0])
                  / 100, 2, 0.1, Easing.linear)
    elif "DummyTarg" == this.actor.getAnimation()
        and save.PixelHelperActor[24].ActorEvents_623._GenINFO[11] == 1:
        if this.actor.getCurrentFrame() >= 2:
            this.actor.setCurrentFrame(0)
        save.PixelHelperActor[24].ActorEvents_623._GenINFO[11] = 0
    if "CaptBoat" == this.actor.getAnimation():
        if null != this._PersonalLIST:
            if save.PixelHelperActor[23].ActorEvents_577._GenINFO[111] == 1:
                graphics.setFont(getFont(80))
                graphics.drawString(str((this._PersonalLIST[1] + 1)), 50, 3)
            graphics.setFont(getFont(348))
            this.actor.setCurrentFrame(floor(Sailing("BoatFrame", this._PersonalLIST[1], 0)))
            if save.Boats[floor(this._PersonalLIST[1])][0] == -1:
                if save.PixelHelperActor[23].ActorEvents_577._GenINFO[0] == this._PersonalLIST[1]:
                    graphics.drawString("*", -10, -44)
                else:
                    graphics.drawString("#", -8, -44)
            elif save.PixelHelperActor[23].ActorEvents_577._GenINFO[0] == this._PersonalLIST[1]:
                graphics.drawString("$", 0, -53)
            elif save.Boats[floor(this._PersonalLIST[1])][2] >= 2
                and save.Boats[floor(this._PersonalLIST[1])][2] < 2.25:
                graphics.drawString("!", 0, -53)
            elif this._PersonalLIST[2] == 1:
                this._PersonalLIST[2] = 1.1
                runLater(1000, this.actor) given e:
                    getValueForScene(save.SceneEvents_n, "_ActorsBnC")[2][getValueForScene(save.SceneEvents_n, "_ActorsBnC")[2].indexOf(this._PersonalLIST[1])] = -1
                    t = getValueForScene(save.SceneEvents_n, "_ActorsBnC")[0]
                    graphics = str(this._PersonalLIST[1])
                    if graphics in t:
                        deletet[graphics]
                    t = getValueForScene(save.SceneEvents_n, "_ActorsBnC")[1]
                    graphics = str(save.Boats[floor(this._PersonalLIST[1])][0])
                    recycleActor(t[graphics])
                    t = getValueForScene(save.SceneEvents_n, "_ActorsBnC")[1]
                    graphics = str(save.Boats[floor(this._PersonalLIST[1])][0])
                    if graphics in t:
                        deletet[graphics]
                    recycleActor(this.actor)
    elif "RiftPortal" == this.actor.getAnimation():
        if this._PersonalNUM == 1.95:
            this._DummynumberLIST[3] += 0.8
            this.actor.setY(round(305 + 10
              * Trigg("sin", 0, 0.4 + this._DummynumberLIST[3] / 25)))
            this.actor.setX(round(738 + 7
              * Trigg("sin", 0, 0.1 + this._DummynumberLIST[3] / 35)))
        elif this._PersonalNUM == 2:
            this._DummynumberLIST[3] = max(1, this._DummynumberLIST[3] - 1.2)
            this.actor.setY(
                305
                + 10 * Trigg("sin", 0, 0.4)
                + this._DummynumberLIST[3] / 15 * Trigg("sin", 0, 8.12)
            )
            this.actor.setX(
                738 + this._DummynumberLIST[3] / 20
                * Trigg("sin", 0, 5.614285714285714)
            )
        else:
            this.actor.setY(
                305 + 10
                * Trigg("sin", 0, 0.4)
            )
            this.actor.setX(738)
    elif "AC" == this.actor.getAnimation():
        if save.OptionsListAccount[132] == 0:
            this.actor.setCurrentFrame(5)
        elif this.actor.getCurrentFrame() >= 4:
            this.actor.setCurrentFrame(0)
    elif "RiftBonus" == this.actor.getAnimation():
        this.actor.setY(
            -8 + this._DummynumberLIST[0]
            + 5 * Trigg("sin", this._PersonalNUM / 7, 0.5)
        )
        if this.actor.getCurrentFrame() == 0 and save.Rift[0] >= 5 * this._PersonalNUM:
            graphics.setFont(getFont(319))
            save.DummyText2 = "RIFT_" + round(5 * (this._PersonalNUM + 1) + 1)
            graphics.drawString(
                save.DummyText2,
                round(-len(save.DummyText2) / 2), -4
            )
    elif "Vote" == this.actor.getAnimation():
        if this._PersonalLIST[1] == 1:
            setYForImage(
                this._PersonalLIST[0], 3
                * Trigg("sin", 50, 0.75) - 30
            )
    elif "Doggy" == this.actor.getAnimation()
        and save.CurrentMap != 41
        and null != FirebaseStorage.getInboundTrades()
        and len(FirebaseStorage.getInboundTrades()) >= 1:
        graphics.setFont(getFont(95))
        save.DummyText2 = "YOU_HAVE_" + len(FirebaseStorage.getInboundTrades())
        graphics.drawString(
            save.DummyText2,
            round(
                38
                - graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE / 2
            ),
            round(5 * Trigg("sin", 0, 1.3) - 55)
        )
        if len(FirebaseStorage.getInboundTrades()) == 1:
            save.DummyText2 = "TRADE_OFFER"
        else:
            save.DummyText2 = "TRADE_OFFERS"
        graphics.drawString(
            save.DummyText2,
            round(
                38
                - graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE / 2
            ),
            round(5 * Trigg("sin", -0.1, 1.3) - 37)
        )
```

**Uses:** `Sailing`, `Trigg`, `disableActorDrawing`, `drawString`, `enableActorDrawing`, `getAnimation`, `getCurrentFrame`, `getTextWidth`, `getX`, `getY`, `get_scaleX`, `growTo`, `indexOf`, `setCurrentFrame`, `setFont`, `setX`, `setY`, `set_alpha`, `set_scaleX`  
**Reads:** `Boats`, `CurrentMap`, `CustomLists`, `DummyText2`, `GetPlayersUsernames`, `Holes`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `Rift`, `SceneEvents_n`, `UserInfo`  

### init

**Tables:** `RANDOlist[6][*]`, `RiftStuff[6][*]`, `WeeklyBOSS[*][8]`

```python
setZIndex_value = this.actor.setZIndex(
    save.OriginPixelActor[0].getZIndex() - 1
)
MapMonstersList_entry = save.MapMonstersList[round(len(save.MapMonstersList) - 1)]
this.actor.makeAlwaysSimulate()
if "BoxTrap" == save.DummyText3
    or "ChipJewel" == save.DummyText3
    or "Tower" == save.DummyText3
    or "Wizard" == save.DummyText3
    or "Shrine" == save.DummyText3
    or "Switch" == save.DummyText3
    or "Splotch" == save.DummyText3
    or "Splotch2" == save.DummyText3
    or "Drone" == save.DummyText3
    or "TotemMini" == save.DummyText3
    or "Snoww" == save.DummyText3
    or "mushh" == save.DummyText3
    or "Lava" == save.DummyText3
    or "Skulls" == save.DummyText3
    or "Skull" == save.DummyText3
    or "Phone" == save.DummyText3
    or "Toucan" == save.DummyText3
    or "Toucan2" == save.DummyText3
    or "Toucan3" == save.DummyText3
    or "Captain" == save.DummyText3
    or "CaptBoat" == save.DummyText3
    or "Map" == save.DummyText3
    or "Keymaster" == save.DummyText3
    or "Loot" == save.DummyText3
    or "Computer" == save.DummyText3
    or "Altare" == save.DummyText3
    or "Volcane" == save.DummyText3
    or "Slab" == save.DummyText3
    or "Tome" == save.DummyText3
    or "BlobG" == save.DummyText3
    or "DivSpirit" == save.DummyText3
    or "ChestSlug" == save.DummyText3
    or "ChestSlug2" == save.DummyText3
    or "RupieSlug" == save.DummyText3
    or "RupieSlug2" == save.DummyText3
    or "Sapp" == save.DummyText3
    or "Moneybags" == save.DummyText3
    or "AnniCake" == save.DummyText3
    or "Seal" == save.DummyText3
    or "Hoot" == save.DummyText3
    or "AhoopsP" == save.DummyText3
    or "AhoopsB" == save.DummyText3
    or "AhoopsH" == save.DummyText3
    or "AhoopsH2" == save.DummyText3
    or "AhoopsBlob" == save.DummyText3
    or "AhoopsBase" == save.DummyText3
    or "AdartsP" == save.DummyText3
    or "Owl" == save.DummyText3
    or "Kangaroo" == save.DummyText3:
    this.actor.setAnimation(save.DummyText3)
elif not ("RiftPortal" != save.DummyText3
    and "Sapp" != save.DummyText3
    and "RiftRock" != save.DummyText3
    and "RiftBonus" != save.DummyText3
    and "Doggy" != save.DummyText3
    and "Scenery" != save.DummyText3
    and "Explosion" != save.DummyText3
    and "Raft" != save.DummyText3
    and "Tuna" != save.DummyText3
    and "IslandBoard" != save.DummyText3
    and "RandoRock" != save.DummyText3
    and "Bottle" != save.DummyText3
    and "Fairy" != save.DummyText3
    and "Fairy2" != save.DummyText3
    and "DummyTarg" != save.DummyText3
    and "Riftyo" != save.DummyText3
    and "Deadeyz" != save.DummyText3
    and save.DummyText3.indexOf("Weekly") != 0
    and "Trophie" != save.DummyText3
    and "WeeklyTown" != save.DummyText3
    and "Stall" != save.DummyText3
    and "Compost" != save.DummyText3
    and "bs" != save.DummyText3
    and "BN" != save.DummyText3):
    this.actor.setAnimation(save.DummyText3)
    if "Scenery" == save.DummyText3:
        this.actor.setCurrentFrame(floor(save.DummyNumber5))
        runLater(20, this.actor):
            if this.actor.getCurrentFrame() == 3:
                this.actor.sendToBack()
                this.actor.setZIndex(3)
if "SailingImgInst" == save.DummyText3:
    this.actor.setAnimation("Captain")
    for s in range(30): # walks save.Captains[0..29]
        if save.Captains[s][0] > -0.5:
            this.actor.setCurrentFrame(floor(18 * save.Captains[s][0]))
            save.PixelHelperActor[23].ActorEvents_577._UIinventory13[1][s] = imginstACTOR(getImageForActor(this.actor).clone())
            AdjustImgInst(
                "height",
                save.PixelHelperActor[23].ActorEvents_577._UIinventory13[1][s], round(100
                  / Engine.SCALE)
            )
            AdjustImgInst(
                "width",
                save.PixelHelperActor[23].ActorEvents_577._UIinventory13[1][s], round(100
                  / Engine.SCALE)
            )
        else:
            save.PixelHelperActor[23].ActorEvents_577._UIinventory13[1][s] = addImgInst("Blank.png")
    this.actor.setAnimation("CaptBoat")
    for s in range(20): # walks save.Boats[0..19]
        if save.Boats[s][3] > 0.5:
            this.actor.setCurrentFrame(floor(Sailing("BoatFrame", s, 0)))
            save.PixelHelperActor[23].ActorEvents_577._UIinventory13[2][s] = imginstACTOR(getImageForActor(this.actor).clone())
            AdjustImgInst(
                "height",
                save.PixelHelperActor[23].ActorEvents_577._UIinventory13[2][s], round(100
                  / Engine.SCALE)
            )
            AdjustImgInst(
                "width",
                save.PixelHelperActor[23].ActorEvents_577._UIinventory13[2][s], round(100
                  / Engine.SCALE)
            )
        else:
            save.PixelHelperActor[23].ActorEvents_577._UIinventory13[2][s] = addImgInst("Blank.png")
    this.actor.setAnimation("Captain")
    for s in range(7):
        this.actor.setCurrentFrame(18 * s)
        save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[0].push(getImageForActor(this.actor).clone())
    this.actor.setAnimation("CaptBoat")
    this.actor.setCurrentFrame(0)
    save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[1].push(getImageForActor(this.actor).clone())
    this.actor.setCurrentFrame(1)
    save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[1].push(getImageForActor(this.actor).clone())
    this.actor.setCurrentFrame(2)
    save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[1].push(getImageForActor(this.actor).clone())
    this.actor.setCurrentFrame(3)
    save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[1].push(getImageForActor(this.actor).clone())
    this.actor.setCurrentFrame(4)
    save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[1].push(getImageForActor(this.actor).clone())
    this.actor.setCurrentFrame(5)
    save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[1].push(getImageForActor(this.actor).clone())
    this.actor.setCurrentFrame(6)
    save.PixelHelperActor[23].ActorEvents_577._IMGinstCaptBoat[1].push(getImageForActor(this.actor).clone())
    recycleActor(this.actor)
elif "SummStonePed" == this.actor.getAnimation():
    this.actor.sendToBack()
    setZIndex_value
    if this.actor.getX() < 192:
        this._PersonalNUM = 3
    elif this.actor.getX() < 236:
        this._PersonalNUM = 6
    elif this.actor.getX() < 275:
        this._PersonalNUM = 2
    elif this.actor.getX() < 314:
        this._PersonalNUM = 0
    elif this.actor.getX() < 358:
        this._PersonalNUM = 5
    elif this.actor.getX() < 398:
        this._PersonalNUM = 1
    elif this.actor.getX() < 445:
        this._PersonalNUM = 4
    elif this.actor.getX() < 490:
        this._PersonalNUM = 7
    this.actor.setCurrentFrame(floor(this._PersonalNUM))
    runPeriodically(500, this.actor):
        this.actor.setCurrentFrame(floor(this._PersonalNUM))
    if Summoning("SummRockUnlocked", this._PersonalNUM, 0) == 0:
        this.actor.disableActorDrawing()
        runPeriodically(1000, this.actor):
            if Summoning("SummRockUnlocked", this._PersonalNUM, 0) == 1:
                this.actor.enableActorDrawing()
elif "SailingImgInstInvis" == save.DummyText3:
    this.actor.setAnimation("Nothing")
    save.PixelHelperActor[23].ActorEvents_577._GenINFO[5] = this.actor
    save.PixelHelperActor[23].ActorEvents_577._GenINFO[6] = 1
elif "WeeklyTown" == save.DummyText3:
    this.actor.setAnimation(
        "Weekly"
        + WeeklyBoss("BossID", 0)
    )
    this.actor.sendToBack()
    setZIndex_value
    if save.OptionsListAccount[187] == 5:
        this.actor.disableActorDrawing()
        this.actor.growTo(2, 0, 0.5, Easing.quadOut)
        runLater(500, this.actor):
            this.actor.moveBy(
                0, 20
                + CustomLists.WeeklyBOSS[floor(StringTools.replace(str(this.actor.getAnimation()), "Weekly", ""))][8], 0.05, Easing.linear
            )
        runLater(600, this.actor):
            this.actor.enableActorDrawing()
            this.actor.setAnimation("Grave")
            this.actor.growTo(2, 2, 0.5, Easing.quadOut)
    else:
        this.actor.growTo(2, 2, 0.17, Easing.quadOut)
elif "Hoot" == save.DummyText3:
    this.actor.set_alpha(0)
    this.actor.growTo(0, 0, 0.1, Easing.linear)
    runLater(300, this.actor) given i:
        this.actor.set_alpha(1)
        this.actor.growTo(1, 1, 1, Easing.elasticOut)
        runLater(1050, this.actor):
            this.actor.growTo(1, 1, 0.1, Easing.linear)
        runLater(3700, this.actor):
            this.actor.fadeTo(0, 1.3, Easing.linear)
elif "AdartsP" == save.DummyText3:
    this.actor.growTo(3, 3, 0, Easing.linear)
    this.actor.anchorToScreen()
    if save.CharacterClass < 5:
        if save.CharacterClass == 3:
            this.actor.setFilter([createHueFilter(215)])
        elif save.CharacterClass == 4:
            this.actor.setFilter([createSaturationFilter(0)])
    elif save.CharacterClass < 5:
        this.actor.setFilter([createHueFilter(136)])
    elif save.CharacterClass < 18:
        this.actor.setFilter([createHueFilter(182)])
    elif save.CharacterClass < 30:
        this.actor.setFilter([createHueFilter(300)])
    elif save.CharacterClass < 250:
        this.actor.setFilter([createHueFilter(90)])
elif "AhoopsP" == save.DummyText3
    or "AhoopsB" == save.DummyText3
    or "AhoopsH" == save.DummyText3
    or "AhoopsH2" == save.DummyText3
    or "AhoopsBlob" == save.DummyText3
    or "AhoopsBase" == save.DummyText3:
    if "AhoopsH2" == save.DummyText3:
        this.actor.growTo(1.5, 1.5, 0, Easing.linear)
    elif "AhoopsBase" != save.DummyText3:
        this.actor.growTo(3, 3, 0, Easing.linear)
    this.actor.anchorToScreen()
    if "AhoopsBlob" == save.DummyText3:
        this._PersonalLIST = []
        this._PersonalLIST.push(addImgInst("Popup27.png"))
        runPeriodically(100, this.actor):
            if this.actor.getCurrentFrame() == 11:
                this.actor.setCurrentFrame(11)
        runLater(1200, this.actor):
            attachImageToActor(
                this._PersonalLIST[0],
                save.OriginPixelActor[7], 44, 290, 1
            )
            moveImageTo(this._PersonalLIST[0], 44, 240, 0.7, Easing.quadOut)
            this._PersonalLIST[0].set_alpha(0)
            fadeImageTo(this._PersonalLIST[0], 1, 0.7, Easing.linear)
    else:
        if "AhoopsB" != save.DummyText3:
            if save.CharacterClass < 5:
                if save.CharacterClass == 3:
                    this.actor.setFilter([createHueFilter(215)])
                elif save.CharacterClass == 4:
                    this.actor.setFilter([createSaturationFilter(0)])
            elif save.CharacterClass < 5:
                this.actor.setFilter([createHueFilter(136)])
            elif save.CharacterClass < 18:
                this.actor.setFilter([createHueFilter(182)])
            elif save.CharacterClass < 30:
                this.actor.setFilter([createHueFilter(300)])
            elif save.CharacterClass < 250:
                this.actor.setFilter([createHueFilter(90)])
        runPeriodically(100, this.actor):
            if this.actor.getCurrentFrame() == 0:
                this.actor.setCurrentFrame(0)
elif save.DummyText3.indexOf("Trophie") == 0:
    this.actor.anchorToScreen()
    this.actor.bringToFront()
    this.actor.setZIndex(
        2
        + save.PixelHelperActor[24].getZIndex()
    )
    this.actor.setAnimation(save.DummyText3)
    this._PersonalNUM = randomInt(60, 300)
    this._PersonalLIST = []
    this._PersonalLIST.push(randomInt(50, 80))
    this.actor.moveBy(
        this._PersonalLIST[0]
        * Math.sin(0.01745329251994278 * this._PersonalNUM), this._PersonalLIST[0]
        * Math.cos(0.01745329251994278 * this._PersonalNUM), 0.85, Easing.expoOut
    )
    runLater(1250, this.actor):
        this.actor.moveTo(
            35
            + save.PixelHelperActor[24].ActorEvents_623._GenINFO[29], 29, 0.8, Easing.quadOut
        )
        this.actor.fadeTo(0, 0.8, Easing.quadIn)
        runLater(1000, this.actor):
            recycleActor(this.actor)
elif save.DummyText3.indexOf("Weekly") == 0:
    this.actor.anchorToScreen()
    this.actor.bringToFront()
    this.actor.setZIndex(
        1
        + save.PixelHelperActor[24].getZIndex()
    )
    this.actor.setAnimation(save.DummyText3)
    if save.OptionsListAccount[187] == 5:
        this.actor.disableActorDrawing()
        this.actor.growTo(2, 0, 0.5, Easing.quadOut)
        runLater(500, this.actor):
            this.actor.moveBy(
                0, 20
                + CustomLists.WeeklyBOSS[floor(StringTools.replace(str(this.actor.getAnimation()), "Weekly", ""))][8], 0.05, Easing.linear
            )
        runLater(600, this.actor):
            this.actor.enableActorDrawing()
            this.actor.setAnimation("Grave")
            this.actor.growTo(2, 2, 0.5, Easing.quadOut)
    else:
        this.actor.growTo(2, 2, 0.17, Easing.quadOut)
elif "Explosion" == save.DummyText3:
    this._PersonalNUM = randomInt(3, 6)
    this.actor.growTo(50 * this._PersonalNUM
      / 100, 50 * this._PersonalNUM
      / 100, 0.1, Easing.linear)
    runLater(600, this.actor):
        this.actor.fadeTo(0, 0.2, Easing.linear)
    i = this.actor
    s = Script.engine
    r = save.OtherPlayers
    i.moveToLayer(s.getLayerById(r[str(save.UserInfo[0])].getLayerID()))
    i = this.actor
    r = save.OtherPlayers
    i.setZIndex(floor(max(0, r[str(save.UserInfo[0])].getZIndex() - 1)))
elif "Ninja" == save.DummyText3
    or "NinjaWep" == save.DummyText3
    or "NinjaBoss" == save.DummyText3
    or "NinjaJan" == save.DummyText3:
    this.actor.sendToBack()
    setZIndex_value
else:
    this.actor.sendToBack()
    setZIndex_value
    if "BoxTrap" == this.actor.getAnimation():
        this._PersonalNUM = save.DummyNumber5
        this._PersonalLIST = []
        this._PersonalLIST.push(save.PlacedTraps[floor(this._PersonalNUM)][5])
        this._PersonalLIST.push(2)
        this.actor.setCurrentFrame(floor(CustomLists.RANDOlist[6][floor(this._PersonalLIST[0]
          + 1)] - 1))
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        setZIndex_value
        i = 0
        s = getActorsOfType(getActorType(356))
        while i < len(s):
            r = s[i]
            i += 1
            if not (null == r or r.dead or r.recycled):
                r.sendToBack()
                r.setZIndex(
                    save.OriginPixelActor[0].getZIndex() - 1
                )
    elif "Map" == this.actor.getAnimation()
        or "RiftRock" == this.actor.getAnimation()
        or "RiftPortal" == this.actor.getAnimation()
        or "RiftBonus" == this.actor.getAnimation()
        or "Loot" == this.actor.getAnimation()
        or "Moleoo" == this.actor.getAnimation()
        or "W6shop" == this.actor.getAnimation()
        or "Computer" == this.actor.getAnimation()
        or "Stall" == this.actor.getAnimation()
        or "Compost" == this.actor.getAnimation()
        or "Moneybags" == this.actor.getAnimation()
        or "bs" == this.actor.getAnimation()
        or "BN" == this.actor.getAnimation():
        if "RiftPortal" == this.actor.getAnimation():
            this.actor.set_alpha(0)
            this.actor.fadeTo(1, 0.25, Easing.linear)
            this._DummynumberLIST = []
            this._DummynumberLIST.push(0)
            this._DummynumberLIST.push(0)
            this._DummynumberLIST.push(0)
            this._DummynumberLIST.push(0)
            this._DummynumberLIST.push([])
            this._PersonalLIST = []
            this._PersonalNUM = 0
            if CustomLists.RiftStuff[6][floor(save.Rift[0] / 5) - 10 * floor(floor(save.Rift[0] / 5) / 10)] != 0:
                this.actor.setFilter([createHueFilter(CustomLists.RiftStuff[6][floor(save.Rift[0]
                  / 5) - 10 * floor(floor(save.Rift[0] / 5)
                  / 10)])])
        elif "RiftRock" == this.actor.getAnimation():
            this.actor.setCurrentFrame(floor(save.DummyNumber3))
            i = CustomLists.RiftStuff[6][floor(save.DummyNumber3)] != 0
        elif "RiftBonus" == this.actor.getAnimation():
            this._DummynumberLIST = []
            this._DummynumberLIST.push(this.actor.getY())
            this._PersonalNUM = save.DummyNumber3
            if save.Rift[0] >= 5 * (this._PersonalNUM + 1):
                this.actor.setCurrentFrame(floor(this._PersonalNUM + 1))
            elif save.Rift[0] >= 5 * this._PersonalNUM:
                this.actor.setCurrentFrame(0)
                if CustomLists.RiftStuff[6][floor(this._PersonalNUM)] != 0:
                    this.actor.setFilter([createHueFilter(CustomLists.RiftStuff[6][floor(this._PersonalNUM)])])
            else:
                this.actor.disableActorDrawing()
        this.actor.sendToBack()
        setZIndex_value
        if "bs" != this.actor.getAnimation():
            this.actor.growTo(2, 2, 0, Easing.linear)
    elif "CaptBoat" == this.actor.getAnimation():
        this.actor.makeAlwaysSimulate()
        this._PersonalNUM = 0
        this._PersonalLIST = []
        this._PersonalLIST.push(this.actor.getY())
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(0)
        if save.DummyNumber3 == -1.335:
            this._PersonalLIST[2] = -1
            this.actor.disableActorDrawing()
            this.actor.fadeTo(0, 0.01, Easing.linear)
            runLater(20, this.actor):
                this.actor.enableActorDrawing()
                this.actor.fadeTo(1, 0.27, Easing.linear)
                this.actor.moveBy(-25, 0, 0.35, Easing.quadOut)
            runLater(400, this.actor):
                this._PersonalLIST[2] = 0
        this._PersonalLIST.push(0)
        this.actor.sendToBack()
        this.actor.growTo(2, 2, 0, Easing.linear)
        setZIndex_value
        runLater(270, this.actor):
            setZIndex_value
    elif "Captain" == this.actor.getAnimation():
        this.actor.makeAlwaysSimulate()
        this._PersonalLIST = []
        this._PersonalLIST.push(randomInt(-1, 1))
        this._PersonalLIST.push(randomInt(3, 6))
        this._PersonalLIST.push(save.Captains[floor(save.DummyNumber5)][0])
        if this.actor.getX() > 1700:
            this._PersonalLIST.push(3)
            this.actor.growTo(-2, 2, 0, Easing.linear)
            this.actor.setCurrentFrame(floor(18 * this._PersonalLIST[2]))
        else:
            this._PersonalLIST.push(0)
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(0)
        if save.DummyNumber3 == -1.335:
            this._PersonalLIST[5] = -1
            this.actor.disableActorDrawing()
            this.actor.fadeTo(0, 0.01, Easing.linear)
            runLater(20, this.actor):
                this.actor.enableActorDrawing()
                this.actor.fadeTo(1, 0.27, Easing.linear)
                this.actor.moveBy(-25, 0, 0.35, Easing.quadOut)
            runLater(400, this.actor):
                this._PersonalLIST[5] = 0
        this._PersonalNUM = 0
        if this._PersonalLIST[3] != 3:
            if this._PersonalLIST[3] == 0:
                this.actor.setXVelocity(randomInt(3, 4) * this._PersonalLIST[0])
            if this._PersonalLIST[0] == 0:
                this.actor.growTo(200 * pow(-1, randomInt(1, 2))
                  / 100, 2, 0, Easing.linear)
                this.actor.setCurrentFrame(floor(18 * this._PersonalLIST[2]))
            else:
                this.actor.growTo(round(200 * this._PersonalLIST[0])
                  / 100, 2, 0, Easing.linear)
                this.actor.setCurrentFrame(floor(9 + 18 * this._PersonalLIST[2]))
            this.actor.sendToBack()
            setZIndex_value
            runLater(250, this.actor):
                setZIndex_value
    elif "Lava" == this.actor.getAnimation()
        or "Skulls" == this.actor.getAnimation()
        or "Skull" == this.actor.getAnimation()
        or "Phone" == this.actor.getAnimation()
        or "Altare" == this.actor.getAnimation()
        or "Slab" == this.actor.getAnimation()
        or "Tome" == this.actor.getAnimation()
        or "BlobG" == this.actor.getAnimation()
        or "Vote" == this.actor.getAnimation():
        if "Phone" == this.actor.getAnimation():
            this.actor.makeAlwaysSimulate()
            this._PersonalNUM = 0
        elif "Altare" == this.actor.getAnimation():
            this._PersonalNUM = 0
            this._PersonalLIST = []
            for index in range(15):
                this._PersonalLIST.push(addImgInst("PongBall.png"))
                this._PersonalLIST[index].set_alpha(0)
                attachImageToActor(this._PersonalLIST[index], this.actor, 0, 0, 1)
            runPeriodically(200, this.actor):
                AdjustImgInst("width", this._PersonalLIST[floor(this._PersonalNUM)], 10)
                AdjustImgInst("height", this._PersonalLIST[floor(this._PersonalNUM)], 10)
                this._PersonalLIST[floor(this._PersonalNUM)].set_alpha(1)
                setXForImage(this._PersonalLIST[floor(this._PersonalNUM)], 27
                  + -21 * pow(-1, this._PersonalNUM))
                setYForImage(this._PersonalLIST[floor(this._PersonalNUM)], -3)
                moveImageBy(this._PersonalLIST[floor(this._PersonalNUM)], randomInt(-8, 8), randomInt(-3, -13), randomFloatBetween(1.3, 2.1), Easing.linear)
                fadeImageTo(this._PersonalLIST[floor(this._PersonalNUM)], 0, randomFloatBetween(1.3, 2.1), Easing.linear)
                this._PersonalNUM = round(this._PersonalNUM + 1)
                if this._PersonalNUM > 13:
                    this._PersonalNUM = 0
        this.actor.growTo(2, 2, 0, Easing.linear)
    elif "ChestSlug" == this.actor.getAnimation()
        or "ChestSlug2" == this.actor.getAnimation()
        or "DivSpirit" == this.actor.getAnimation()
        or "RupieSlug" == this.actor.getAnimation()
        or "RupieSlug2" == this.actor.getAnimation():
        this.actor.setXVelocity(randomFloatBetween(0.4, 2.1) * pow(-1, randomInt(1, 2)))
        this._PersonalNUM = save.DummyNumber5
        if "ChestSlug" == this.actor.getAnimation()
            or "ChestSlug2" == this.actor.getAnimation()
            or "RupieSlug" == this.actor.getAnimation()
            or "RupieSlug2" == this.actor.getAnimation():
            this.actor.growTo(
                round(100 * (2 * ceil(this.actor.getXVelocity() / 100) - 1))
                  / 100, 1, 0, Easing.linear
            )
        else:
            this.actor.growTo(
                round(200 * (2 * ceil(this.actor.getXVelocity() / 100) - 1))
                  / 100, 2, 0, Easing.linear
            )
    elif "Splotch" == this.actor.getAnimation()
        or "Splotch2" == this.actor.getAnimation():
        this.actor.disableActorDrawing()
        this.actor.fadeTo(0, 0.01, Easing.linear)
        runLater(1400, this.actor):
            this.actor.enableActorDrawing()
            this.actor.fadeTo(1, 0.5, Easing.linear)
        this._PersonalLIST = []
        this._PersonalLIST.push(save.DummyNumber5)
    elif "Sapp" == this.actor.getAnimation():
        runPeriodically(1000, this.actor) given t:
            runLater(1000 * randomFloatBetween(0.05, 0.95), this.actor):
                if randomInt(1, 3) == 3 and this.actor.getCurrentFrame() == 5:
                    this.actor.setCurrentFrame(0)
    elif "Switch" == this.actor.getAnimation():
        this.actor.setY(
            this.actor.getY() + 10
        )
        this.actor.growTo(2, 2, 0, Easing.linear)
        this._PersonalLIST = []
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(0)
    elif "Shrine" == this.actor.getAnimation():
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        this._PersonalLIST = []
        this._PersonalLIST.push(save.DummyNumber5)
        if save.CurrentMap % 50 == 0 or len(save.MapMonstersList) < 1:
            this.actor.moveToTop()
        else:
            this.actor.setZIndex(
                MapMonstersList_entry.getZIndex() - 1
            )
        this.actor.setCurrentFrame(floor(3
          * this._PersonalLIST[0] + min(2, floor(save.ShrineInfo[floor(this._PersonalLIST[0])][3] / 5))))
    elif "Tower" == this.actor.getAnimation():
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        this._PersonalLIST = []
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(save.DummyNumber4)
        this._PersonalLIST.push(1)
        this._PersonalLIST.push(save.DummyNumber3)
        this._PersonalLIST.push([])
        runLater(500, this.actor):
            this._PersonalLIST[2] = 0
        this.actor.setZIndex(
            MapMonstersList_entry.getZIndex() - 1
        )
    elif "Wizard" == this.actor.getAnimation():
        this.actor.growTo(
            200
            * (-2 * save.DummyNumber3 + 1) / 100, 2, 0, Easing.linear
        )
        this._PersonalLIST = []
        this._PersonalLIST.push(save.DummyNumber5)
        this._PersonalLIST.push(save.DummyNumber4)
        this._PersonalLIST.push("Filler")
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(-1)
        this._PersonalLIST.push(-1)
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(save.DummyList[0])
        this._PersonalLIST.push(-2 * save.DummyNumber3 + 1)
        this.actor.sendToBack()
        this.actor.setZIndex(
            MapMonstersList_entry.getZIndex() - 1
        )
        this.actor.setCurrentFrame(floor(15 * this._PersonalLIST[0]))
        this._PersonalNUM = this._PersonalLIST[0]
    elif "HuntSign" == this.actor.getAnimation():
        this.actor.disableActorDrawing()
        if save.OptionsListAccount[47] > this.actor.getCurrentFrame():
            this.actor.enableActorDrawing()
    elif "ChipJewel" == this.actor.getAnimation():
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        this.actor.moveToTop()
        if save.DummyNumber5 == 0:
            this.actor.setCurrentFrame(0)
        else:
            this.actor.setCurrentFrame(1)
    elif "Computer" == this.actor.getAnimation():
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        this.actor.moveToTop()
    elif "Doggy" == this.actor.getAnimation()
        or "Tuna" == this.actor.getAnimation()
        or "IslandBoard" == this.actor.getAnimation()
        or "RandoRock" == this.actor.getAnimation()
        or "Fairy" == this.actor.getAnimation()
        or "Fairy2" == this.actor.getAnimation()
        or "DummyTarg" == this.actor.getAnimation()
        or "Riftyo" == this.actor.getAnimation()
        or "Deadeyz" == this.actor.getAnimation()
        or "AnniCake" == this.actor.getAnimation():
        if "DummyTarg" == this.actor.getAnimation():
            this.actor.setCurrentFrame(7)
            runPeriodically(20, this.actor):
                if save.PixelHelperActor[24].ActorEvents_623._GenINFO[12] > 0
                    and save.PixelHelperActor[24].ActorEvents_623._GenINFO[13] > 0:
                    save.PixelHelperActor[24].ActorEvents_623._GenINFO[12] -= 0.02
                    if save.PixelHelperActor[24].ActorEvents_623._GenINFO[12] <= 0:
                        if save.PixelHelperActor[24].ActorEvents_623._GenINFO[13] / 30 > save.OptionsListAccount[172]:
                            save.OptionsListAccount[172] = save.PixelHelperActor[24].ActorEvents_623._GenINFO[13]
                              / 30
                        if save.CharacterClass < 7:
                            ActionBlock(
                                "ShimmerTrial", "no", 5,
                                ceil(getLOG(save.PixelHelperActor[24].ActorEvents_623._GenINFO[13]
                                  / 30))
                            )
                        elif save.CharacterClass < 19:
                            ActionBlock(
                                "ShimmerTrial", "no", 6,
                                ceil(getLOG(save.PixelHelperActor[24].ActorEvents_623._GenINFO[13]
                                  / 30))
                            )
                        elif save.CharacterClass < 31:
                            ActionBlock(
                                "ShimmerTrial", "no", 7,
                                ceil(getLOG(save.PixelHelperActor[24].ActorEvents_623._GenINFO[13]
                                  / 30))
                            )
                        else:
                            ActionBlock(
                                "ShimmerTrial", "no", 8,
                                ceil(getLOG(save.PixelHelperActor[24].ActorEvents_623._GenINFO[13]
                                  / 30))
                            )
                        ActionBlock(
                            "ShimmerTrial", "no", 16,
                            save.PixelHelperActor[24].ActorEvents_623._GenINFO[22]
                        )
                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[12] = 30
                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[13] = 0
                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[22] = 0
                if save.PixelHelperActor[24].ActorEvents_623._GenINFO[15] > 0:
                    save.PixelHelperActor[24].ActorEvents_623._GenINFO[15] -= 0.02
                    if save.PixelHelperActor[24].ActorEvents_623._GenINFO[15] <= 0:
                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[14] = 0
        elif "Deadeyz" == this.actor.getAnimation():
            this._PersonalNUM = 0
        if "Fairy" != this.actor.getAnimation()
            and "Fairy2" != this.actor.getAnimation()
            or save.DummyNumber5 != 3.1415999:
            this.actor.growTo(2, 2, 0, Easing.linear)
        else:
            this.actor.setCurrentFrame(randomInt(0, 5))
        this.actor.sendToBack()
        this.actor.moveToTop()
    elif "Bottle" == this.actor.getAnimation():
        this._PersonalLIST = []
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(this.actor.getY())
        this._PersonalLIST.push(round(randomFloatBetween(3, 5)
          * (1 + RandomEvent("BottleIslandBonus", 0, 0) / 100)))
        this._PersonalLIST.push(randomFloat())
        this._PersonalLIST.push(this.actor.getX())
        this._PersonalLIST.push(addImgInst("BigBottle.png"))
        runLater(20, this.actor):
            this.actor.moveToLayer(Script.engine.getLayerById(save.PixelHelperActor[12].getLayerID()))
            attachImageToActor(this._PersonalLIST[5], this.actor, 0, 0, 1)
        runPeriodically(30, this.actor):
            if this._PersonalLIST[0] == 0:
                this.actor.setY(
                    this._PersonalLIST[1] + 2
                    * Trigg("sin", this._PersonalLIST[3], 1.05)
                )
                this.actor.setX(
                    this._PersonalLIST[4] + 10
                    * Trigg("sin", 2 * this._PersonalLIST[3], 0.29)
                )
    elif "Raft" == this.actor.getAnimation():
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        this.actor.moveToTop()
        this._PersonalNUM = this.actor.getY()
        runPeriodically(30, this.actor):
            this.actor.setY(
                this._PersonalNUM + 2
                * SinTime(1.05)
            )
    elif "Drone" == this.actor.getAnimation():
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        this.actor.moveToTop()
        this._PersonalNUM = this.actor.getY()
        runPeriodically(30, this.actor):
            this.actor.setY(
                this._PersonalNUM + 13
                * SinTime(1.12)
            )
    elif "Toucan" == this.actor.getAnimation()
        or "Toucan2" == this.actor.getAnimation()
        or "Toucan3" == this.actor.getAnimation()
        or "Keymaster" == this.actor.getAnimation():
        this._PersonalNUM = 0
        this.actor.growTo(2, 2, 0, Easing.linear)
        this.actor.sendToBack()
        this.actor.moveToTop()
if "Vote" == this.actor.getAnimation():
    if Summoning("HighestLvPlayer", 0, 0) < 40:
        recycleActor(this.actor)
    else:
        this._PersonalLIST = []
        this._PersonalLIST.push(0)
        this._PersonalLIST.push(0)
        runLater(50, this.actor):
            this._PersonalLIST[0] = save.PixelHelperActor[25].ActorEvents_670._UIinventory15[25]
            this._PersonalLIST[1] = 1
            GrowImgInstREAL(this._PersonalLIST[0], 1, 1, 1, "OriginCentered")
            attachImageToActor(
                this._PersonalLIST[0], this.actor, 7,
                floor(3 * Trigg("sin", 50, 0.75) - 30), 1
            )
if "Ninja" == save.DummyText3:
    this.actor.setAnimation("Ninja")
    this._PersonalNUM = save.DummyNumber5
    this._PersonalLIST = []
    this._PersonalLIST.push(randomInt(-1, 1))
    this._PersonalLIST.push(0)
    this._PersonalLIST.push(addImgInst("Blank.png"))
    if "Blank" != save.Ninja[floor(12 + 4 * this._PersonalNUM)][0]:
        i = this._PersonalLIST
        r = CustomMaps.NjEQ
        i[2] = addImgInst("NjHat" + r[str(save.Ninja[floor(12
          + 4 * this._PersonalNUM)][0])][1]
          + ".png")
    this._PersonalLIST.push(save.Ninja[floor(12 + 4 * this._PersonalNUM)][0])
    this._PersonalLIST.push(0)
    this._PersonalLIST.push(0)
    this._PersonalLIST.push(1)
    this._PersonalLIST.push(1)
    this.actor.growTo(2, 2, 0, Easing.linear)
    this.actor.anchorToScreen()
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(this._PersonalNUM)][0] = this.actor
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(this._PersonalNUM)][1] = 1
    attachImageToActor(this._PersonalLIST[2], this.actor, 4, -4, 1)
    this._PersonalLIST[4] = 1
    this._customEvent_NinjaMvmt()
    r = save.PlayerDATABASE
    this._DummyNumber = r[str(save.GetPlayersUsernames[floor(this._PersonalNUM)])].CharacterClass
    if this._DummyNumber > 1:
        if this._DummyNumber < 5:
            if this._DummyNumber == 3:
                this.actor.setFilter([createHueFilter(215)])
                r = 0
                s = 239
                this.actor.setFilter([createTintFilter(255 << 16 | s << 8 | r, 0.07)])
            elif this._DummyNumber == 4:
                this.actor.setFilter([createSaturationFilter(0)])
            else:
                this.actor.setFilter([createHueFilter(10)])
        elif this._DummyNumber < 6:
            this.actor.setFilter([createHueFilter(136)])
            r = 255
            s = 0
            this.actor.setFilter([createTintFilter(255 << 16 | s << 8 | r, 0.07)])
        elif this._DummyNumber < 18:
            this.actor.setFilter([createHueFilter(182)])
        elif this._DummyNumber < 30:
            this.actor.setFilter([createHueFilter(300)])
        elif this._DummyNumber < 250:
            this.actor.setFilter([createHueFilter(90)])
elif "NinjaWep" == save.DummyText3:
    this.actor.setAnimation("NinjaWep")
    this._PersonalNUM = save.DummyNumber5
    this.actor.growTo(2, 2, 0, Easing.linear)
    this.actor.anchorToScreen()
    this._PersonalLIST = []
    this._PersonalLIST.push(-99)
    if "NjWep" not in str(save.Ninja[floor(13 + 4 * save.DummyNumber5)][0]):
        this._PersonalLIST.push(0)
    else:
        i = this._PersonalLIST
        r = CustomMaps.NjEQ
        i.push(r[str(save.Ninja[floor(13 + 4 * save.DummyNumber5)][0])][4])
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[73][floor(save.DummyNumber5)][2] = this.actor
elif "NinjaBoss" == save.DummyText3:
    this.actor.setAnimation("NinjaBoss")
    this.actor.growTo(1, 1, 0, Easing.linear)
    runLater(1000 * randomFloatBetween(0.8, 1.3), this.actor) given i:
        this._DummyNumber = randomFloatBetween(1.4, 1.8)
        this.actor.growTo(1.06, 1.09, this._DummyNumber, Easing.quadIn)
        runLater(1000 * (this._DummyNumber + 0.5), this.actor):
            this.actor.growTo(1, 1, randomFloatBetween(1.9, 2.5), Easing.quadOut)
    runPeriodically(1000 * randomFloatBetween(5.4, 6), this.actor) given i:
        this._DummyNumber = randomFloatBetween(1.4, 1.8)
        this.actor.growTo(1.06, 1.09, this._DummyNumber, Easing.quadIn)
        runLater(1000 * (this._DummyNumber + 0.5), this.actor):
            this.actor.growTo(1, 1, randomFloatBetween(1.9, 2.5), Easing.quadOut)
    this.actor.anchorToScreen()
    this._PersonalNUM = save.DummyNumber5
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[79][floor(save.DummyNumber5)][0] = this.actor
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[79][floor(save.DummyNumber5)][1] = 1
    this.actor.setCurrentFrame(round(this._PersonalNUM + 3 * save.Ninja[102][0] - 1))
    runPeriodically(500, this.actor):
        this.actor.setCurrentFrame(round(this._PersonalNUM
          + 3 * save.Ninja[102][0] - 1))
    this.actor.setX(this.actor.getX())
    this.actor.setY(this.actor.getY())
elif "NinjaJan" == save.DummyText3:
    this.actor.setAnimation("NinjaJan")
    this.actor.growTo(1, 1, 0, Easing.linear)
    this.actor.anchorToScreen()
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[95][0] = this.actor
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[95][1] = 1
    this._PersonalLIST = []
    this._PersonalLIST.push(randomInt(-1, 1))
    this._PersonalLIST.push(0)
    runPeriodically(100, this.actor):
        this._DummyNumber = 0
        this._PersonalLIST[1] -= 0.1
        if this._PersonalLIST[1] < 0:
            this._PersonalLIST[1] = randomInt(6, 9)
            if randomInt(1, 3) == 1
                or save.PixelHelperActor[24].ActorEvents_623._GenINFO[74] == this._PersonalNUM:
                this._PersonalLIST[0] = 0
            else:
                this._PersonalLIST[0] = pow(-1, randomInt(1, 2))
            this.actor.setXVelocity(randomFloatBetween(1.2, 2) * this._PersonalLIST[0])
            this._DummyNumber = 1
        if (this.actor.getX() < 100 or this.actor.getX() > 700)
            and abs(this.actor.getXVelocity()) > 0.5:
            this._PersonalLIST[1] = randomInt(6, 9)
            this._PersonalLIST[0] = -1 * this._PersonalLIST[0]
            this.actor.setXVelocity(randomFloatBetween(1.2, 2) * this._PersonalLIST[0])
            if this.actor.getX() < 100:
                this.actor.setX(101)
            else:
                this.actor.setX(698)
            this.actor.setX(
                this.actor.getX() + 2 * this._PersonalLIST[0]
            )
            this._DummyNumber = 1
        if this._DummyNumber == 1 and this._PersonalLIST[0] != 0:
            this.actor.growTo(round(100 * this._PersonalLIST[0])
              / 100, 1, 0.1, Easing.linear)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Drawing)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_press)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_release)
)
runPeriodically(
    100,
    v(this, this._event_01sec), this.actor
)
runPeriodically(
    100,
    v(this, this._event_01secsailing), this.actor
)
runPeriodically(
    100,
    v(this, this._event_01secninja), this.actor
)
runPeriodically(
    1000,
    v(this, this._event_1sec), this.actor
)
```

**Uses:** `ActionBlock`, `AdjustImgInst`, `GrowImgInstREAL`, `RandomEvent`, `Sailing`, `SinTime`, `Summoning`, `Trigg`, `WeeklyBoss`, `_customEvent_NinjaMvmt`, `addImgInst`, `addListener`, `anchorToScreen`, `bringToFront`, `clone`, `disableActorDrawing`, `enableActorDrawing`, `fadeTo`, `getAnimation`, `getCurrentFrame`, `getLOG`, `getLayerById`, `getLayerID`, `getX`, `getXVelocity`, `getY`, `getZIndex`, `growTo`, `imginstACTOR`, `indexOf`, `makeAlwaysSimulate`, `moveBy`, `moveTo`, `moveToLayer`, `moveToTop`, `push`, `sendToBack`, `setAnimation`, `setCurrentFrame`, `setFilter`, `setX`, `setXVelocity`, `setY`, `setZIndex`, `set_alpha`, `v`  
**Reads:** `Boats`, `Captains`, `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText3`, `GetPlayersUsernames`, `MapMonstersList`, `Ninja`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlacedTraps`, `PlayerDATABASE`, `Rift`, `ShrineInfo`, `UserInfo`  
