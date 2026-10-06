# ActorEvents_1

3 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_KILL](#_event_kill)
- [_event_TARGET](#_event_target)
- [init](#init)

---

### _event_KILL

**Inputs:** `e`, `i`, `s`

**Tables:** `RANDOlist[112]`, `RANDOlist[81]`, `TalentOrder[*]`

```python
MonsterHP_entry = save.MonsterHP[floor(this._MonsterID)]
MonsterDefinitionsGET_entry = save.MonsterDefinitionsGET[this._MonsterType]
MonsterDrops_entry2 = CustomMaps.MonsterDrops[str(this._MonsterType)][0][2]
MonsterDrops_entry = CustomMaps.MonsterDrops[str(this._MonsterType)][0][0]
if this.wrapper.enabled
    and this._IsCardDisp == 0
    and (this._PetStatus == 0 or this._PetStatus == 4)
    and save.CurrentMap != 23
    and MonsterHP_entry <= 0
    and save.MonsterRespawnTime[floor(this._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] <= 0
    and save.MonsterAlive[floor(this._MonsterID)] == 1:
    if save.NONdummies[46] == 1
        and save.PixelHelperActor[8].ActorEvents_481._GenINFO[64] == 0:
        if randomFloat() < 0.6:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[71] = 1
              + save.PixelHelperActor[8].ActorEvents_481._GenINFO[71]
        save.NONdummies[47] = round(save.NONdummies[47] + 1)
        if randomFloat() < (1 + Summoning2("MeritocBonusz", 18, 0) / 100) * min(0.25, 0.25 * (1 + save.OptionsListAccount[108] / 100) * max(0.1, 1 - 0.995 * save.NONdummies[47] / (save.NONdummies[47] + 50))):
            DropSomething(
                "Quest69", 1, 0, 0, 0, this._MonsterNODE, 0,
                this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
            )
            if save.NONdummies[47] < 150
                and (save.NONdummies[47] < 50 and randomFloat() < 0.16 or randomFloat() < 0.06):
                DropSomething(
                    "Quest69", 1, 0, 0, 0, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
        if save.OptionsListAccount[107] > 0.5
            and randomFloat() < (1 + 0.05 * save.OptionsListAccount[107]) / max(10, pow(save.OptionsListAccount[114], 2) + 10 * (save.OptionsListAccount[114] + 1)):
            if save.OptionsListAccount[114] % 9 == 7:
                DropSomething(
                    "TalentPoint6", 1, 0, 2, 3, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            else:
                DropSomething(
                    "TalentPoint"
                    + max(
                        1,
                        min(
                            4,
                            round(
                                save.OptionsListAccount[114] - 4
                                * floor(save.OptionsListAccount[114] / 4) + 1
                            )
                        )
                    ), 1, 0, 2, 3, this._MonsterNODE, 0, this.actor.getX()
                      + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            save.OptionsListAccount[114] += 1
        if save.OptionsListAccount[110] > 0.5
            and randomFloat() < 0.01 * (1 + save.OptionsListAccount[110] / 100):
            DropSomething(
                "DungCredits"
                + randomInt(1, 2), 1, 0, 2, 3, this._MonsterNODE, 0, this.actor.getX()
                  + this._Monster0ffsetX - 18, this._MonsterNODE
            )
        if save.OptionsListAccount[111] > 0.5
            and randomFloat() < 0.002 * (1 + save.OptionsListAccount[111] / 100):
            if randomFloat() < 0.5:
                DropSomething(
                    "Pearl4", 1, 0, 2, 3, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            elif randomFloat() < 0.9:
                DropSomething(
                    "Pearl5", 1, 0, 2, 3, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            else:
                DropSomething(
                    "Pearl6", 1, 0, 2, 3, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
    runLater(100, this.actor):
        if "_Rune" in str(MonsterDefinitionsGET_entry.Name)
            or "Ore" == MonsterDefinitionsGET_entry.Type:
            PlaySound("aRockFall")
        elif "mushPtutorial" == this._MonsterType or "mushW" == this._MonsterType:
            PlaySound("aMonsDieSpearMush")
        elif "poopSmall" == this._MonsterType or "poopD" == this._MonsterType:
            PlaySound("aMonsDieslimeG")
        elif "snakeY" == this._MonsterType or "snakeB" == this._MonsterType:
            PlaySound("aMonsDiesnakeG")
        elif "skele" == this._MonsterType or "skele2" == this._MonsterType:
            PlaySound("aMonsDiepincermin")
        elif this._MonsterType.indexOf("Crystal") == 0:
            PlaySound("aMonsDieCrystal0")
        elif Dungon() != 3 or MonsterHP_entry != -69.42069:
            PlaySound("aMonsDie" + this._MonsterType)
    e = save.OtherPlayers
    i = str(save.UserInfo[0])
    if e[i].ActorEvents_20._TargetEnemy == this.actor
        and save.PlayerAutoMoveTOGGLE == 0:
        e = save.OtherPlayers
        e[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy = null
    if save.QuestComplete.Capital_P3 == 0
        and save.CurrentMap == 157
        and "w4b3" == this._MonsterType:
        if this.actor.getXVelocity() == 0:
            save.QuestStatus.Capital_P3[0] = max(0, save.QuestStatus.Capital_P3[0]
              + randomInt(-200, -1000))
        else:
            save.QuestStatus.Capital_P3[0] += randomInt(5, 500)
    this.actor.setXVelocity(0)
    runLater(700, this.actor):
        if "frogBIG" == this.actor.getAnimation():
            this.actor.growTo(2, 2, 0.01, Easing.linear)
    if "frogGR" == this.actor.getAnimation():
        runLater(500, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(1000, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(1500, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(2000, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(2500, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(3000, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(3500, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(4000, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(4500, this.actor):
            this.actor.setCurrentFrame(7)
        runLater(5000, this.actor):
            this.actor.setCurrentFrame(7)
    if this._TempMonster == 0
        or this._IsWorshipMob != 2
        and this._PetStatus != 4
        and MonsterHP_entry != -69.42069:
        if "rockS" == this._MonsterType
            and MonsterHP_entry != -69.42
            and MonsterHP_entry != -69.42069
            and Dungon() == -1:
            CreateMonster(
                "skele", this._MonsterNODE,
                this.actor.getX()
            )
            CreateMonster(
                "skele", this._MonsterNODE,
                this.actor.getX()
            )
            CreateMonster(
                "skele", this._MonsterNODE,
                this.actor.getX()
            )
            CreateMonster(
                "skele", this._MonsterNODE,
                this.actor.getX()
            )
            CreateMonster(
                "skele", this._MonsterNODE,
                this.actor.getX()
            )
        if "reindeer" == this._MonsterType and GetBuffBonuses(423, 1) >= 0.01:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[132] += 1
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[133] = 1
            for index in range(8):
                CreateMonster(
                    str(save.PixelHelperActor[8].ActorEvents_481._GenINFO[85]), this._MonsterNODE,
                    max(
                        save.NodeX[floor(this._MonsterNODE)] + 25,
                        min(
                            save.NodeLength[floor(this._MonsterNODE)] - 25,
                            this.actor.getXCenter() + randomInt(-200, 200)
                        )
                    )
                )
        if this._MonsterType.indexOf("Crystal") == 0
            and randomFloat() < chipBonuses("crys") / 100:
            CreateMonster(
                this._MonsterType, this._MonsterNODE,
                randomInt(
                    floor(save.NodeX[floor(this._MonsterNODE)]),
                    floor(save.NodeLength[floor(this._MonsterNODE)])
                )
            )
        if "Tutorial" not in getCurrentSceneName()
            and (save.CurrentMap < 20 or save.CurrentMap > 23)
            and this._IsWorshipMob != 1
            and "On" == str(eventStatus())
            and "Tutorial" not in getCurrentSceneName()
            and (save.CurrentMap < 20 or save.CurrentMap > 23)
            and save.Lv0[0] > 12
            and save.OptionsListAccount[29] < 50:
            if randomInt(1, floor(max(3, 3 + round(2 * floor(save.Lv0[0] / 25) + 20 * floor(save.Lv0[0] / 300))))) == 1:
                DropSomething(
                    str(RunCodeOfType("Event_BoxDrop")), 1, 0, 0, 0, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
                save.OptionsListAccount[29] = round(save.OptionsListAccount[29] + 1)
                if save.OptionsListAccount[29] == 50:
                    save.OptionsListAccount[325] = round(save.OptionsListAccount[325]
                      + 1)
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 25
                    save.DummyText = str(DialogueETC("Lava_Flame2", "That's_all_50_daily_"
                      + RunCodeOfType("Event_BoxDropNAME")
                      + "_collected,_you've_earned_a_FREE_PLAY_at_the_"
                      + RunCodeOfType("Event_Game_Name")
                      + "_game_back_in_World_1_town!", getScreenX()
                      + 300, getScreenY()))
            "Quest95" in save.InventoryOrder
            if "Quest111" not in save.InventoryOrder:
                DropSomething(
                    "Quest111", 1, 0, 0, 0, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            if "Quest114" not in save.InventoryOrder:
                DropSomething(
                    "Quest114", 1, 0, 0, 0, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            if "Quest119" in save.InventoryOrder:
                save.OptionsListAccount
            if not ("Quest119" in save.InventoryOrder
                and save.OptionsListAccount[615] != 0):
                DropSomething(
                    "Quest119", 1, 0, 0, 0, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
                save.OptionsListAccount[615] = 1
        save.dummyDamageDealt = MonsterDefinitionsGET_entry.ExpGiven
          * ExpMulti(MonsterDefinitionsGET_entry.ExpType)
        i = save.dummyDamageDealt
            * (
                1
                + (
                    cache.DNSM.FamBonusQTYs[40]
                    + CardBonus(20 = +{% Monster EXP While Active)
                    + Summoning("VaultUpgBonus", 39, 0)
                ) / 100
            )
            * (
                1
                + (
                    cache.DNSM.StarSigns.ExpActive
                    + Shrine(6 = Crescent Shrine)
                ) / 100
            )
            * (1 + save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] / 100)
        save.dummyDamageDealt = i
        if save.QuestComplete.Bellows2 == 0 and "eye" == this._MonsterType:
            save.QuestStatus.Bellows2[0] = floor(save.dummyDamageDealt)
        this._dummyVar = MonsterDefinitionsGET_entry.ExpType
        if "StatusExp" in this._StatusList:
            save.dummyDamageDealt = 1.25 * save.dummyDamageDealt
        if "StatusPtyMob" in this._StatusList:
            save.dummyDamageDealt = 3 * save.dummyDamageDealt
        if "StatusPlunder" in this._StatusList:
            save.dummyDamageDealt *= (1 + Talent(2, 318 = PIRATE FLAG) / 100)
        if "StatusWormhole" in this._StatusList:
            ActionBlock("WormholeMob", this._MonsterType, 1, 0)
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[83] += 1
            save.dummyDamageDealt *= (
                1
                + Talent(1, 498 = DIMENSIONAL WORMHOLE)
                * save.PixelHelperActor[8].ActorEvents_481._GenINFO[83] / 100
            )
        if this._IsWorshipMob == 1:
            if save.OptionsListAccount[327] != 1
                and save.Lv0[9] >= 15
                and randomFloat() < 0.15:
                DropSomething(
                    "Quest93", 1, 0, 0, 0, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            s = 0
            while s < 17:
                i = s++
                if save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] != -1
                    and save.PixelHelperActor[7].ActorEvents_340._GenINFO[23][1] > 0.5
                    and "StatusSkull" + i in this._StatusList:
                    save.PixelHelperActor[7].ActorEvents_340._GenINFO[19].push(i)
                    save.PixelHelperActor[7].ActorEvents_340._GenINFO[51] = round(save.PixelHelperActor[7].ActorEvents_340._GenINFO[51]
                      + ceil(WorshipStuff("SkullCurrency", i)
                      * max(0.34, 2 * this._SizeMulti - min(this._SizeMulti + 1, 4))
                      * (1 + MealBonus("TDpts") / 100)
                      * (1 + Summoning2("MeritocBonusz", 16, 0) / 100)))
                    giveEXP(
                        9,
                        pow(
                            WorshipStuff(
                                "TrialType",
                                save.CurrentMap
                            ) + 1, 2
                        )
                        + (
                            2 + 2
                            * (
                                WorshipStuff(
                                    "TrialType",
                                    save.CurrentMap
                                ) + 1
                            )
                        ) * i
                    )
                    killmonsterQuest(this._MonsterType + "TD", 1)
                    save.dummyDisplayPopup = "POINTS"
                    save.dummyDamageDealt = ceil(WorshipStuff("SkullCurrency", i)
                      * max(0.34, 2 * this._SizeMulti - min(this._SizeMulti + 1, 4)))
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    save.dummyDisplayEXPTYPE = "Null"
                    if this._WorshipMOD == 4:
                        for index2 in range(len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56])):
                            if DistanceEqn(this.actor.getXCenter(), this.actor.getYCenter(), save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][2], save.NodeY[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][1])]) < 70
                                and save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][4] < 0.1 + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][8]:
                                save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][4] = 4
                                  + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][8]
                                save.DummyList = []
                                save.DummyList.push(
                                    4 + 0.8
                                    * save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][8]
                                )
                                save.WeaponType = 4
                                createRecycledActor(
                                    getActorType(478), -14
                                    + save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][2], -96
                                    + save.NodeY[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56][index2][1])], 0
                                )
                    elif this._WorshipMOD == 1:
                        for index3 in range(len(save.MapMonstersList)):
                            if Hitscanning(index3, this.actor.getXCenter(), this.actor.getYCenter(), 60) == 1:
                                AddStatusToMonster(
                                    "StatusBuffHeal",
                                    save.MapMonstersList[index3], 3
                                )
                    break
        if Dungon() > 0.2:
            dungeonKill(this.actor)
        if this._IsWorshipMob != 1
            and Dungon() == -1
            and save.NONdummies[46] == 0
            and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1:
            giveEXP(
                this._dummyVar,
                save.dummyDamageDealt
            )
            if "Monster" == MonsterDefinitionsGET_entry.Type:
                save.NONdummies[3] += 1
                if save.NONdummies[3] >= 4 and save.SkillLevels[468] > 0:
                    save.NONdummies[3] = 0
                    AddBuffType(
                        468,
                        Talent(2, 468 = SPEEDY BOOK)
                    )
                MonsterKill(this.actor)
            if cache.DNSM.StarSigns.RingDrop >= 1 and randomInt(1, 1000000) == 69:
                DropSomething(
                    "EquipmentRings15", 1, 0, 0, 0, this._MonsterNODE, 0,
                    this.actor.getX() + this._Monster0ffsetX - 18, this._MonsterNODE
                )
            if ("babayaga" == this._MonsterType or "poopBig" == this._MonsterType)
                and save.Tasks[2][0][6] > 0
                and (save.SkillLevelsMAX[628] < 100 or save.SkillLevelsMAX[629] < 100)
                and 0.1 * (1 + 30 * save.Tasks[2][0][6] / 100) > randomFloat():
                if randomFloat() > 0.5:
                    DropSomething(
                        "TalentBook1", "3628"
                        + 4 * randomInt(5, 25), 1, 0, 0, this._MonsterNODE, 0, this.actor.getX()
                          + this._Monster0ffsetX
                          - 18, this._MonsterNODE
                    )
                else:
                    DropSomething(
                        "TalentBook1", "3629"
                        + 4 * randomInt(5, 25), 1, 0, 0, this._MonsterNODE, 0, this.actor.getX()
                          + this._Monster0ffsetX
                          - 18, this._MonsterNODE
                    )
            if not ("babaHour" != this._MonsterType
                and "babaMummy" != this._MonsterType):
                if "babaMummy" == this._MonsterType:
                    if "Quest56" not in save.InventoryOrder:
                        DropSomething(
                            "Quest56", 1, 0, 0, 0, this._MonsterNODE, 0,
                            this.actor.getX() + this._Monster0ffsetX
                              - 18, this._MonsterNODE
                        )
                if save.Tasks[2][1][6] > 0
                    and (save.SkillLevelsMAX[631] < 100 or save.SkillLevelsMAX[632] < 100)
                    and 0.1 * (1 + 30 * save.Tasks[2][1][6] / 100) > randomFloat():
                    if randomFloat() > 0.5:
                        DropSomething(
                            "TalentBook1", "3631"
                            + 4 * randomInt(5, 25), 1, 0, 0, this._MonsterNODE, 0, this.actor.getX()
                              + this._Monster0ffsetX
                              - 18, this._MonsterNODE
                        )
                    else:
                        DropSomething(
                            "TalentBook1", "3632"
                            + 4 * randomInt(5, 25), 1, 0, 0, this._MonsterNODE, 0, this.actor.getX()
                              + this._Monster0ffsetX
                              - 18, this._MonsterNODE
                        )
            if save.PixelHelperActor[8].ActorEvents_481._GenINFO[74] == 1
                and this._MonsterType in CustomLists.RANDOlist[81]:
                save.DummyNumber = RandomEvent(
                    "BossKilledNice", this._MonsterNODE,
                    this.actor.getXCenter()
                )
            runLater(250, this.actor) given e:
                if "Monster" == MonsterDefinitionsGET_entry.Type:
                    if this._PersNum == 177:
                        this._DummyList = GenerateMonsterDrops(
                            round(1 + floor(Talent(1, 498 = DIMENSIONAL WORMHOLE)
                              * save.PixelHelperActor[8].ActorEvents_481._GenINFO[83]
                              / 100)), str(this._MonsterType)
                        )
                        save.OptionsListAccount[152] += 1
                        Reg_ach_add_status(241, 1)
                    elif this._SizeMulti == 5 and this._PersNum != 177:
                        this._DummyList = GenerateMonsterDrops(250, str(this._MonsterType))
                        if randomFloat() < 0.15:
                            e = 0
                            t = GenerateMonsterDrops(1, "GiantMobzz69")
                            while e < len(t):
                                i = t[e]
                                e += 1
                                this._DummyList.push(i)
                        e = 0
                        t = GenerateMonsterDrops(1, "GiantMobzz69")
                        while e < len(t):
                            i = t[e]
                            e += 1
                            this._DummyList.push(i)
                        if randomFloat() < prayersReal(18, 0) / 100:
                            CreateMonster(
                                "Crystal"
                                + floor(save.CurrentMap
                                  / 50), this._MonsterNODE, this.actor.getX()
                                  + randomInt(-70, 70)
                            )
                            CreateMonster(
                                "Crystal"
                                + floor(save.CurrentMap
                                  / 50), this._MonsterNODE, this.actor.getX()
                                  + randomInt(-70, 70)
                            )
                        if save.CurrentMap == 259:
                            ProgressStarsign(59, 100)
                        save.OptionsListAccount[216] += 1
                        if save.OptionsListAccount[216] > save.OptionsListAccount[217]:
                            save.OptionsListAccount[217] = save.OptionsListAccount[216]
                        if save.QuestComplete.Bellows3 == 0
                            and "eye" == this._MonsterType:
                            save.QuestStatus.Bellows3[0] += 1
                        if save.QuestComplete.Snouts3 == 0
                            and "stache" == str(this._MonsterType):
                            save.QuestStatus.Snouts3[0] += 1
                        Reg_ach_add_status(149, 1)
                        if save.AchieveReg[157 = Giant Slayer] > -0.5:
                            for index4 in range(5):
                                if save.AchieveReg[157 = Giant Slayer] < 5 * (index4 + 1):
                                    if index4 == 0
                                        and "bloque" == str(this._MonsterType)
                                        or index4 == 1
                                        and "mamoth" == str(this._MonsterType)
                                        or index4 == 2
                                        and "snowball" == str(this._MonsterType)
                                        or index4 == 3
                                        and "penguin" == str(this._MonsterType)
                                        or index4 == 4
                                        and "thermostat" == str(this._MonsterType):
                                        Reg_ach_add_status(157, 1)
                                    if ("bloque" == str(this._MonsterType) or "mamoth" == str(this._MonsterType) or "snowball" == str(this._MonsterType) or "penguin" == str(this._MonsterType) or "penguin" == str(this._MonsterType))
                                        and index4 < 4
                                        and save.AchieveReg[157 = Giant Slayer] % 5 == 0:
                                        save.DummyText3 = "KillDialogueEarly"
                                        save.DummyNumber = 15
                                        save.DummyText = str(DialogueETC("Lava_Flame2", "I_think_that_was_5_"
                                          + this._MonsterType
                                          + "s...?_Eh,_I'm_sure_it_was,_go_fight_the_next_monster_type.", getScreenX()
                                          + 280, getScreenY()
                                          + 120))
                    elif this._SizeMulti == 8:
                        this._DummyList = GenerateMonsterDrops(2000, str(this._MonsterType))
                    elif "mini4a" != this._MonsterType
                        and "mini3a" != this._MonsterType
                        and "babaMummy" != this._MonsterType
                        and "babaHour" != this._MonsterType
                        and GetBuffBonuses(19, 1) > randomFloatBetween(0.05, 100):
                        this._DummyList = GenerateMonsterDrops(2, str(this._MonsterType))
                    elif ("Colosseum" not in getCurrentSceneName() or save.CurrentMap < 200)
                        and save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] > 0:
                        this._DummyList = GenerateMonsterDrops(
                            round((1 + floor(randomFloat() + save.PixelHelperActor[8].ActorEvents_481._GenINFO[77] / 100))
                              * Breeding("crystalmob_DropMulti", str(this._MonsterType), 0, 0)), str(this._MonsterType)
                        )
                    elif this._PersNum == 176:
                        this._DummyList = GenerateMonsterDrops(
                            round((1 + floor(randomFloat() + Talent(2, 318 = PIRATE FLAG) / 100))
                              * Breeding("crystalmob_DropMulti", str(this._MonsterType), 0, 0)), str(this._MonsterType)
                        )
                        save.OptionsListAccount[139] += 1
                        Reg_ach_add_status(240, 1)
                        if Talent(1, 319 = PLUNDER YE DECEASED) > 0.5:
                            AddBuffType(
                                319,
                                Talent(1, 319 = PLUNDER YE DECEASED)
                            )
                            save.DummyNumber = randomInt(3, 8)
                            for index5 in range(floor(save.DummyNumber)):
                                DropSomething(
                                    "Quest51", 1, 0, index5,
                                    save.DummyNumber, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                    else:
                        e = round(Breeding("crystalmob_DropMulti", str(this._MonsterType), 0, 0))
                        this._DummyList = GenerateMonsterDrops(e, str(this._MonsterType))
                        if GetBuffBonuses(319, 1) > 0:
                            DropSomething(
                                "Quest51", 1, 0, randomInt(2, 4), 5, this._MonsterNODE, 0,
                                this.actor.getX() + this._Monster0ffsetX
                                  - 18, this._MonsterNODE
                            )
                            if randomInt(1, 4) == 1:
                                DropSomething(
                                    "Quest51", 1, 0, randomInt(0, 2), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                        if GetBuffBonuses(195, 1) > 0
                            and Summoning("GrimoireWraith", 0, 0) == 1
                            and randomFloat() < 0.25
                            and "COIN" == MonsterDrops_entry
                            and "Crystal" not in str(this._MonsterType)
                            and "Chest" not in str(this._MonsterType)
                            and save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] <= 0:
                            e = 0
                            while e < randomInt(1, 2):
                                e += 1
                                DropSomething(
                                    "Bone"
                                    + Summoning("GrimoireBoneType", MonsterDrops_entry2, 0), Summoning("GrimoireBoneQTYbase", MonsterDrops_entry2, 0)
                                      * Summoning("GrimoireBonesDropDEC", 0, 0), 0, randomInt(0, 4), 5, this._MonsterNODE, 0, this.actor.getX()
                                      + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                            if randomFloat() < 0.02
                                and save.OptionsListAccount[367] == 0:
                                DropSomething(
                                    "Quest98", 1, 0, randomInt(0, 2), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                        if GetBuffBonuses(420, 1) > 0
                            and Windwalker("CompassTempest", 0, 0) == 1:
                            if randomFloat() < 0.25
                                and "COIN" == MonsterDrops_entry
                                and "mini" not in str(this._MonsterType)
                                and "baba" not in str(this._MonsterType)
                                and "Crystal" not in str(this._MonsterType)
                                and "Chest" not in str(this._MonsterType)
                                and save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] <= 0
                                and save.CurrentMap != 216:
                                e = 0
                                while e < randomInt(1, 2):
                                    e += 1
                                    DropSomething(
                                        "Dust"
                                        + Windwalker("CompassDustType", MonsterDrops_entry2, 0), Windwalker("CompassDustQTYbase", MonsterDrops_entry2, 0)
                                          * Windwalker("ExtraDust", 0, 0), 0, randomInt(0, 4), 5, this._MonsterNODE, 0, this.actor.getX()
                                          + this._Monster0ffsetX
                                          - 18, this._MonsterNODE
                                    )
                                if randomFloat() < 0.05
                                    and save.OptionsListAccount[401] == 0:
                                    DropSomething(
                                        "Quest100", 1, 0, randomInt(0, 2), 5, this._MonsterNODE, 0,
                                        this.actor.getX()
                                          + this._Monster0ffsetX
                                          - 18, this._MonsterNODE
                                    )
                            if randomFloat() < Windwalker("TempestNovadustChance", 0, 0)
                                and Windwalker("CompassBonus", 33, 0) >= 1:
                                DropSomething(
                                    "Dust4",
                                    Windwalker("ExtraDust", 0, 0), 0, randomInt(0, 4), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                            if Windwalker("TempestWepDrop", MonsterDrops_entry2, 0) != -1
                                and randomFloat() < Windwalker("TempestWepDropChance", 0, 0)
                                and save.OptionsListAccount[398] == 0
                                and save.PixelHelperActor[26].ActorEvents_713._GenINFO[20] > 0:
                                save.DummyText3 = "EquipmentBowsTempest"
                                  + Windwalker("TempestWepDrop", MonsterDrops_entry2, 0)
                                save.DummyMap = new StringMap()
                                save.DummyMap.AwesomeStats = 1
                                s = save.DummyMap
                                s.Speed = round(
                                    randomInt(-2, 6)
                                    * pow(
                                        randomFloatBetween(
                                            min(
                                                0.7, 0.4
                                                + Windwalker(
                                                    "TempestWeaponXtraPowerChance",
                                                    Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0
                                                ) / 600
                                            ), 1
                                        ), 15
                                    )
                                )
                                s = save.DummyMap
                                s.Weapon_Power = round(
                                    randomInt(-5, 25)
                                    * pow(
                                        randomFloatBetween(
                                            min(
                                                0.92, 0.8
                                                + Windwalker(
                                                    "TempestWeaponXtraPowerChance",
                                                    Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0
                                                ) / 2000
                                            ), 1
                                        ), 15
                                    ) + 7
                                    * floor(save.CurrentMap / 50)
                                )
                                s = save.DummyMap
                                s.UQ1val = round(
                                    randomInt(-5, 30)
                                    * pow(
                                        randomFloatBetween(
                                            min(
                                                0.92, 0.8
                                                + Windwalker(
                                                    "TempestWeaponXtraPowerChance",
                                                    Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0
                                                ) / 2000
                                            ), 1
                                        ), 15
                                    )
                                )
                                DropSomething(
                                    save.DummyText3, 1, 0, randomInt(0, 4), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                                save.PixelHelperActor[26].ActorEvents_713._GenINFO[20] -= 1
                            if Windwalker("TempestRingDrop", MonsterDrops_entry2, 0) != -1
                                and randomFloat() < Windwalker("TempestRingDropChance", 0, 0)
                                and save.OptionsListAccount[399] == 0
                                and save.PixelHelperActor[26].ActorEvents_713._GenINFO[20] > 0:
                                save.DummyText3 = "EquipmentRingsTempest"
                                  + Windwalker("TempestRingDrop", MonsterDrops_entry2, 0)
                                save.DummyMap = new StringMap()
                                save.DummyMap.AwesomeStats = 1
                                s = save.DummyMap
                                s.UQ1val = round(randomInt(-5, 25)
                                  * pow(randomFloatBetween(0.4, 0.999), 15))
                                DropSomething(
                                    save.DummyText3, 1, 0, randomInt(0, 4), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                                save.PixelHelperActor[26].ActorEvents_713._GenINFO[20] -= 1
                            if randomFloat() < Windwalker("TempestStoneDropChance", 0, 0)
                                and save.OptionsListAccount[400] == 0
                                and Windwalker("CompassBonus", 4, 0) >= 1:
                                save.DummyMap = new StringMap()
                                save.DummyText3 = "StoneTempestB" + randomInt(0, 2)
                                if randomFloat() < 0.5:
                                    save.DummyText3 = "StoneTempestR" + randomInt(0, 2)
                                DropSomething(
                                    save.DummyText3, 1, 0, randomInt(0, 4), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                            if randomFloat() < Windwalker("TempestMedallionDropChance", 0, 0)
                                and Windwalker("CompassBonus", 5, 0) >= 1
                                and str(this._MonsterType) not in save.Compass[3]
                                and str(this._MonsterType) in CustomLists.RANDOlist[112]:
                                save.DummyText3 = "WWcoin"
                                save.DummyMap = new StringMap()
                                save.DummyMap.ItemDropLol420 = 1
                                save.DummyMap.CommCoinMobType = str(this._MonsterType)
                                DropSomething(
                                    save.DummyText3, 1, 0, randomInt(0, 4), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                            save.OptionsListAccount[365] -= 1
                        if GetBuffBonuses(585, 1) > 0
                            and ArcaneType("TesseractArcanist", 0, 0) == 1:
                            if randomFloat() < 0.25
                                and "COIN" == MonsterDrops_entry
                                and "mini" not in str(this._MonsterType)
                                and "baba" not in str(this._MonsterType)
                                and "Crystal" not in str(this._MonsterType)
                                and "Chest" not in str(this._MonsterType)
                                and save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[100] <= 0
                                and save.CurrentMap != 216:
                                e = 0
                                while e < randomInt(1, 2):
                                    e += 1
                                    DropSomething(
                                        "Tach"
                                        + ArcaneType("ArcaneTachyonType", MonsterDrops_entry2, 0), ArcaneType("ArcaneTachyonQTYbase", MonsterDrops_entry2, 0)
                                          * ArcaneType("ExtraTachyon", 0, 0), 0, randomInt(0, 4), 5, this._MonsterNODE, 0, this.actor.getX()
                                          + this._Monster0ffsetX
                                          - 18, this._MonsterNODE
                                    )
                                if randomFloat() < 0.02
                                    and save.OptionsListAccount[452] == 0:
                                    DropSomething(
                                        "Quest107", 1, 0, randomInt(0, 2), 5, this._MonsterNODE, 0,
                                        this.actor.getX()
                                          + this._Monster0ffsetX
                                          - 18, this._MonsterNODE
                                    )
                            if randomFloat() < ArcaneType("WepDropChance", 0, 0)
                                and ArcaneType("ArcaneUpgBonus", 5, 0) > 0
                                and save.OptionsListAccount[598] == 0
                                and save.OptionsListAccount[396] < 100:
                                save.OptionsListAccount[396] += 1
                                save.DummyText3 = "EquipmentWandsArc0"
                                save.DummyMap = new StringMap()
                                save.DummyMap.AwesomeStats = 1
                                s = save.DummyMap
                                s.Speed = round(
                                    randomInt(-2, floor(min(6, 2
                                      + floor(ArcaneType("WepDropQuality", 0, 0) / 300))))
                                    * pow(randomFloatBetween(min(0.7, 0.4
                                      + ArcaneType("WepDropQuality", 0, 0)
                                      / 6000), 1), 15)
                                )
                                s = save.DummyMap
                                s.Weapon_Power = round(
                                    randomInt(-5, 15)
                                    * pow(randomFloatBetween(min(0.92, 0.8
                                      + ArcaneType("WepDropQuality", 0, 0)
                                      / 20000), 1), 15)
                                    + floor(ArcaneType("WepDropQuality", 0, 0) / 25)
                                )
                                s = save.DummyMap
                                s.UQ1val = round(
                                    randomInt(-10, 50)
                                    * pow(randomFloatBetween(min(0.92, 0.8
                                      + ArcaneType("WepDropQuality", 0, 0)
                                      / 20000), 1), 15)
                                    + floor(ArcaneType("WepDropQuality", 0, 0) / 20)
                                )
                                s = save.DummyMap
                                s.UQ2val = round(
                                    randomInt(-1, 30)
                                    * pow(randomFloatBetween(min(0.92, 0.8
                                      + ArcaneType("WepDropQuality", 0, 0)
                                      / 20000), 1), 15)
                                    + floor(ArcaneType("WepDropQuality", 0, 0) / 15)
                                )
                                DropSomething(
                                    save.DummyText3, 1, 0, randomInt(0, 4), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                            if randomFloat() < ArcaneType("RingDropChance", 0, 0)
                                and ArcaneType("ArcaneUpgBonus", 23, 0) > 0
                                and save.OptionsListAccount[599] == 0
                                and save.OptionsListAccount[397] < 100:
                                save.OptionsListAccount[397] += 1
                                save.DummyText3 = "EquipmentRingsArc0"
                                save.DummyMap = new StringMap()
                                save.DummyMap.AwesomeStats = 1
                                s = save.DummyMap
                                s.UQ1val = round(
                                    randomInt(-5, 40)
                                    * pow(randomFloatBetween(min(0.92, 0.8
                                      + ArcaneType("RingDropQuality", 0, 0)
                                      / 20000), 1), 15)
                                    + floor(ArcaneType("RingDropQuality", 0, 0) / 15)
                                )
                                s = save.DummyMap
                                s.UQ2val = round(
                                    randomInt(-1, 30)
                                    * pow(randomFloatBetween(min(0.92, 0.8
                                      + ArcaneType("RingDropQuality", 0, 0)
                                      / 20000), 1), 15)
                                    + floor(ArcaneType("RingDropQuality", 0, 0) / 10)
                                )
                                DropSomething(
                                    save.DummyText3, 1, 0, randomInt(0, 4), 5, this._MonsterNODE, 0,
                                    this.actor.getX() + this._Monster0ffsetX
                                      - 18, this._MonsterNODE
                                )
                else:
                    this._DummyList = []
                if not ("caveD" != this._MonsterType
                    or this._MonsterNODE != 3
                    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17):
                    this._DummyList = []
                for i in range(len(this._DummyList)):
                    save.DummyNumber = -1
                    save.dummyDisplayPopup = str(this._DummyList[i][0])
                    temp = this._DummyList[i][1]
                    save.DummyNumber = temp
                    if "SmithingRecipes" in save.dummyDisplayPopup:
                        save.DummyNumber2 = save.DummyNumber
                        temp = Engine.engine
                        save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
                    elif "TalentBook" in save.dummyDisplayPopup:
                        save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                          + 1), len(str(save.DummyNumber))
                          + 1)
                        temp = Engine.engine
                        save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                          + 1)))]
                    else:
                        s = save.ItemDefinitionsGET
                        temp = save.dummyDisplayPopup
                        if "MONSTER_DROP" == s[temp].Type
                            and RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1:
                            s = 0
                            while s < 4:
                                temp = s++
                                if "N/A" == CustomMaps.MonsterDrops[this._MonsterType][temp][3]
                                    and "COIN" != CustomMaps.MonsterDrops[this._MonsterType][temp][0]
                                    and "Cards" not in str(CustomMaps.MonsterDrops[this._MonsterType][temp][0]):
                                    s = cache.DNSM
                                    s["3dSamplDT"] = CustomMaps.MonsterDrops[this._MonsterType][temp][0]
                                    break
                            if save.dummyDisplayPopup == cache.DNSM["3dSamplDT"]:
                                temp = Engine.engine
                                save.DummyNumber = ceil(
                                    save.DummyNumber
                                    * max(1, 1 + WorkbenchStuff("MultiKillTOTAL", -1, 0)
                                      / 100)
                                )
                    save.dummyActor = []
                    save.dummyActor.push(i)
                    save.dummyActor.push(len(this._DummyList) - 1)
                    save.dummyActor.push(this._MonsterNODE)
                    save.dummyActor.push(0)
                    createRecycledActor(
                        getActorType(44),
                        this.actor.getX() + this._Monster0ffsetX - 18,
                        save.NodeY[floor(this._MonsterNODE)] - 36, 0
                    )
        if "StatusGrave" in this._StatusList:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[127] = round(save.PixelHelperActor[8].ActorEvents_481._GenINFO[127]
              + -1)
            if save.PixelHelperActor[8].ActorEvents_481._GenINFO[127] <= 0:
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[125] += 1
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[127] = 999
                if randomFloat() < Talent(1, 199 = DETONATION) / 100:
                    save.DummyText3 = str(CastAttackofID1(136))
    if randomFloat() < ArcaneType("TenteyeclePCT", 0, 0) / 100
        and (RunCodeOfTypeXforThingY("KillroyRoom", "0") == 0 or randomInt(1, 5) == 1):
        e = save.AttackCooldowns
        s = keys(e)
        temp = len(s)
        o = 0
        while o < temp:
            u = s[o++]
            if round(save.AttackCooldowns[str(u)]) == 1 and save.AttackSelected == u:
                save.AttackSelected = -1
            if save.AttackCooldowns[str(u)] > 0:
                e = save.AttackCooldowns
                e[str(u)] = max(round(save.AttackCooldowns[str(u)]
                  - min(4, Talent(2, 483 = TENTEYECLE))), 1)
    if this._TempMonster == 0:
        save.MonsterRespawnTime[floor(this._MonsterID
          + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = max(this._RespawnTime
          - GetBuffBonuses(302, 1), 4)
        if GetBuffBonuses(198, 2) > 0 and save.NONdummies[46] == 0:
            save.MonsterRespawnTime[floor(this._MonsterID
              + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = max(this._RespawnTime
              / (1 + GetBuffBonuses(198, 2) / 100), 2)
    save.MonsterAlive[floor(this._MonsterID)] = 0
    if not ("Monster" != MonsterDefinitionsGET_entry.Type
        and "Ore" != MonsterDefinitionsGET_entry.Type):
        this.actor.setCurrentFrame(floor(this._DeathFrame))
        if "frogGR" == this.actor.getAnimation():
            this.actor.setCurrentFrame(7)
            this._DeathFrame = -15
            runLater(1000, this.actor):
                this._DeathFrame = 7
        elif "snakeZ" == this.actor.getAnimation():
            this.actor.setCurrentFrame(9)
            this._DeathFrame = -13
            runLater(1000, this.actor):
                this._DeathFrame = 9
    runLater(
        round(this.actor.getNumFrames() - this._DeathFrame + 1) / 10 * 1000, this.actor
    ) given e:
        if this._MonsterMoving == 1:
            runLater(600, this.actor):
                if save.MonsterAlive[floor(this._MonsterID)] == 0:
                    this.actor.setXVelocity(randomInt(-5, 5))
        this.actor.fadeTo(0, 0.5, Easing.linear)
        runLater(500, this.actor) given e:
            if this._TempMonster == 1:
                this._DummyDistance = this._MonsterID - 1
                save.MonsterWillDie.splice(
                    floor(this._MonsterID), 1
                )
                save.MonsterAlive.splice(
                    floor(this._MonsterID), 1
                )
                save.MonsterHP.splice(
                    floor(this._MonsterID), 1
                )
                setValueForScene(
                    save.SceneEvents_n, "_NumberOfEnemiesTEMP",
                    getValueForScene(
                        save.SceneEvents_n, "_NumberOfEnemiesTEMP"
                    ) - 1
                )
                for index6 in range(floor(len(save.MapMonstersList) - (this._DummyDistance + 1))):
                    s = save.MapMonstersList
                    temp = floor(this._DummyDistance + (index6 + 1))
                    o = save.MapMonstersList
                    s[temp].ActorEvents_1._MonsterID = o[floor(this._DummyDistance
                      + (index6 + 1))].ActorEvents_1._MonsterID
                      - 1
                HxOverrides.remove(save.MapMonstersList, this.actor)
                recycleActor(this.actor)
    if len(this._StatusImgInst) > 0:
        this._DummyDistance = 0
        for index7 in range(len(this._StatusImgInst)):
            this._DummyList = this._StatusActive[round(index7 - this._DummyDistance)]
            if this._DummyList[1] >= 0:
                this._DummyDistance += 1
                HxOverrides.remove(this._StatusList, this._DummyList[0])
                removeImage(this._StatusImgInst[this._StatusActive.indexOf(this._DummyList)])
                this._StatusImgInst.splice(this._StatusActive.indexOf(this._DummyList), 1)
                HxOverrides.remove(this._StatusActive, this._DummyList)
```

**Uses:** `ActionBlock`, `AddBuffType`, `AddStatusToMonster`, `ArcaneType`, `Breeding`, `CardBonus`, `CastAttackofID1`, `CreateMonster`, `DialogueETC`, `DistanceEqn`, `DropSomething`, `Dungon`, `ExpMulti`, `GenerateMonsterDrops`, `GetBuffBonuses`, `Hitscanning`, `MealBonus`, `MonsterKill`, `PlaySound`, `ProgressStarsign`, `RandomEvent`, `Reg_ach_add_status`, `RunCodeOfType`, `RunCodeOfTypeXforThingY`, `Shrine`, `Summoning`, `Summoning2`, `Talent`, `Windwalker`, `WorkbenchStuff`, `WorshipStuff`, `charAt`, `chipBonuses`, `dungeonKill`, `eventStatus`, `fadeTo`, `getAnimation`, `getNumFrames`, `getX`, `getXCenter`, `getXVelocity`, `getYCenter`, `giveEXP`, `growTo`, `indexOf`, `killmonsterQuest`, `prayersReal`, `push`, `setCurrentFrame`, `setXVelocity`, `splice`, `substring`  
**Reads:** `AchieveReg`, `AttackCooldowns`, `AttackSelected`, `Compass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyList`, `DummyMap`, `DummyNumber`, `DummyNumber2`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `Holes`, `InventoryOrder`, `ItemDefinitionsGET`, `Lv0`, `MapMonstersList`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `NONdummies`, `NodeLength`, `NodeX`, `NodeY`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`, `SkillLevels`, `SkillLevelsMAX`, `Tasks`, `UserInfo`, `WeaponType`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_TARGET

**Tables:** `TalentIconNames[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled and this._IsCardDisp == 0 and this._PetStatus == 0:
    runLater(10, this.actor) given t:
        t = save.PlayerMoveMaps[0]
        i = UserInfo_entry
        if t[i] != 7 and MiningChance() == 0 and MovementBlocker() == 1:
            if save.OptionsList[7] == 0
                and isTransitioning() == 0
                and save.OptionsList[18] == 0
                and save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[47] == 0
                and save.MonsterAlive[floor(this._MonsterID)] == 1:
                if save.MenuType != 0:
                    if save.MenuType == 6:
                        t = save.AttackMoveGET
                        s = t[str(CustomLists.TalentIconNames[floor(max(save.AttackSelected, 14))])].inputReq != 1
                    else:
                        s = false
                else:
                    s = true
                if s
                    and (t = save.PlayerMoveMaps[0], i = UserInfo_entry, if t[i] != 3 then (t = save.PlayerMoveMaps[0], i = UserInfo_entry, if t[i] != 4 then (t = save.PlayerMoveMaps[0], i = UserInfo_entry, s = t[i] != 6) else (s = false)) else (s = false), s and getMouseY() < 473 and (RunCodeOfTypeXforThingY("KillroyRoom", "0") != 1 or "Monster" == save.MonsterDefinitionsGET[this._MonsterType].Type) and getMouseX() + getScreenX() > this.actor.getX() and getMouseX() + getScreenX() < this.actor.getX() + this.actor.getWidth() and getMouseY() + getScreenY() > this.actor.getY() - 15 and getMouseY() + getScreenY() < this.actor.getY() + (this.actor.getHeight() + 15)):
                    save.ActionTimer = 0
                    save.MenuType2 = 0
                    if "Tree" == save.MonsterDefinitionsGET[this._MonsterType].Type:
                        save.PlayerAutoMoveTOGGLE = 0
                    t = save.OtherPlayers
                    t[UserInfo_entry].ActorEvents_20._TargetEnemy = null
                    t = save.OtherPlayers
                    s = t[UserInfo_entry]
                    t = getMouseX()
                    s.ActorEvents_20._MouseClickX = t + getScreenX()
                    save.PixelHelperActor[11].ActorEvents_112._Xcoord = (getMouseX()
                      + getScreenX()) - 18
                    save.PixelHelperActor[10].ActorEvents_112._HiddenStatus = 2
                    save.PortalSelectedArrow = -1
                    t = save.PlayerMoveMaps[1]
                    t[UserInfo_entry] = 0
                    save.PixelHelperActor[10].ActorEvents_112._HiddenStatus = 1
                    t = save.OtherPlayers
                    t[UserInfo_entry].ActorEvents_20._TargetEnemy = this.actor
                    t = save.PlayerMoveMaps[2]
                    s = save.OtherPlayers
                    s = s[UserInfo_entry].ActorEvents_20._PlayerID
                    t[s] = this._MonsterNODE
                    t = save.PlayerMoveMaps[1]
                    s = save.OtherPlayers
                    s = s[UserInfo_entry].ActorEvents_20._PlayerID
                    t[s] = 0
                    t = save.OtherPlayers
                    t[UserInfo_entry].ActorEvents_20._TargetEnemyTEMP = this.actor
                    if save.CurrentMap < 20 or save.CurrentMap > 23:
                        t = save.OtherPlayers
                        s = t[UserInfo_entry].getX()
                        t = save.OtherPlayers
                        NetworkMove(
                            s, round(t[UserInfo_entry].ActorEvents_20._PlayerNode),
                            this.actor.getX(), round(this._MonsterNODE)
                        )
                    t = save.OtherPlayers
                    if t[UserInfo_entry].ActorEvents_20._PlayerNode == this._MonsterNODE:
                        t = save.PlayerMoveMaps[0]
                        s = save.OtherPlayers
                        s = s[UserInfo_entry].ActorEvents_20._PlayerID
                        t[s] = 1
                    else:
                        t = save.PlayerMoveMaps[0]
                        s = save.OtherPlayers
                        s = s[UserInfo_entry].ActorEvents_20._PlayerID
                        t[s] = 0
            save.OptionsList[7] = 0
```

**Uses:** `MiningChance`, `MovementBlocker`, `NetworkMove`, `RunCodeOfTypeXforThingY`, `getHeight`, `getWidth`, `getX`, `getY`  
**Reads:** `ActionTimer`, `AttackMoveGET`, `AttackSelected`, `CurrentMap`, `CustomLists`, `MenuType`, `MenuType2`, `MonsterAlive`, `MonsterDefinitionsGET`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `PortalSelectedArrow`, `UserInfo`  

### init

**Tables:** `NinjaInfo[30]`, `PetStats`, `PetStats[*]`, `RANDOlist[65]`, `RANDOlist[81]`, `RANDOlist[87]`, `RANDOlist[87][*]`, `RiftStuff[2][*]`, `RiftStuff[3][*]`, `SceneNPCnodes[*]`

```python
NodeX_entry = save.NodeX[floor(this._MonsterNODE)]
NodeLength_entry = save.NodeLength[floor(this._MonsterNODE)]
MonsterDefinitionsGET_entry = save.MonsterDefinitionsGET[this._MonsterType]
RiftStuff_entry = CustomLists.RiftStuff[3][floor(RiftStuff("Mob", 0))]
if "ThisMonsterIsForUseInTheCardsSectionOfCodex!" == save.DummyText:
    runLater(10, this.actor) given t:
        for s in range(len(CustomLists.PetStats)):
            r = 0
            s = CustomLists.PetStats[s]
            while r < len(s):
                temp = s[r]
                r += 1
                this.actor.setAnimation(str(temp[0]))
                this.actor.setCurrentFrame(0)
                o = save.PixelHelperActor[22].ActorEvents_548._MobImgMap
                u = str(temp[0])
                o[u] = getImageForActor(this.actor).clone()
                o = save.PixelHelperActor[22].ActorEvents_548._MobWidth
                temp = str(temp[0])
                o[temp] = this.actor.getWidth()
        for s in range(len(CustomLists.RANDOlist[87])):
            if "Bug2" == CustomLists.RANDOlist[87][s]:
                this.actor.setAnimation("Bugs")
                this.actor.setCurrentFrame(1)
            else:
                this.actor.setAnimation(str(CustomLists.RANDOlist[87][s]))
                this.actor.setCurrentFrame(0)
            o = save.PixelHelperActor[22].ActorEvents_548._MobImgMap
            u = str(CustomLists.RANDOlist[87][s])
            o[u] = getImageForActor(this.actor).clone()
            o = save.PixelHelperActor[22].ActorEvents_548._MobWidth
            temp = str(CustomLists.RANDOlist[87][s])
            o[temp] = this.actor.getWidth()
        this.actor.setAnimation(str(CustomLists.RiftStuff[2 = WormholeMob][floor(RiftStuff("Mob", 0))]))
        this.actor.setCurrentFrame(0)
        if RiftStuff_entry != 0:
            this.actor.setFilter([createHueFilter(RiftStuff_entry)])
        o = save.PixelHelperActor[22].ActorEvents_548._MobImgMap
        o.riftAll = getImageForActor(this.actor).clone()
        o = save.PixelHelperActor[22].ActorEvents_548._MobWidth
        o.riftAll = this.actor.getWidth()
        o = save.PixelHelperActor[22].ActorEvents_548._MobImgMap
        o.Boss6 = getExternalImage("Boss6.png").clone()
    this._IsCardDisp = 1
    this.actor.growTo(-2, 2, 0.01, Easing.linear)
    this.actor.anchorToScreen()
    this._MonsterType = "mushG"
    this._DeathFrame = MonsterDefinitionsGET_entry.DeathFrame
    this._MovingFrame = MonsterDefinitionsGET_entry.MovingFrame
    this._PetStatus = 0
elif "PetInTerritoryBattle" == save.DummyText3:
    this.actor.anchorToScreen()
    this._PetStatus = 1
    this._MonsterType = "mushG"
    this._DeathFrame = MonsterDefinitionsGET_entry.DeathFrame
    this._MovingFrame = MonsterDefinitionsGET_entry.MovingFrame
    this._MonsterHPtotal2 = 0
    this._MonsterHPtot = 0
    this._LeashSize = randomInt(0, 1)
else:
    runLater(100, this.actor) given t:
        if "StatusMultiCombat" in this._StatusList:
            save.MonsterHP[floor(this._MonsterID)] = ceil(DungeonStat("BossHP_Adjust")
              * save.MonsterHP[floor(this._MonsterID)])
            this._MonsterHPtot = save.MonsterHP[floor(this._MonsterID)]
    if "WorshipMobboSpawn" == save.DummyText3
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] >= 0:
        this._IsWorshipMob = 1
    else:
        this._IsWorshipMob = 0
    if "PetByYourSide" == save.DummyText3:
        this._PetFade = 0
        this._LeashSize = round(
            randomInt(65, 85)
            + PetStuff(
                "Xoffset_Leash",
                save.dummyMonsterTYPE, 0, 0
            )
        )
        this._PetStatus = 3
        this._MobOwnerID = save.DummyText
        save.OtherPlayers[this._MobOwnerID].ActorEvents_20._PetActor = this.actor
        this._SizeMulti = 1
        this._MonsterType = save.dummyMonsterTYPE
        this._DeathFrame = MonsterDefinitionsGET_entry.DeathFrame
        this._MovingFrame = MonsterDefinitionsGET_entry.MovingFrame
        this._MonsterNODE = save.OtherPlayers[this._MobOwnerID].ActorEvents_20._PlayerNode
        save.dummyMonsterNODE = save.OtherPlayers[this._MobOwnerID].ActorEvents_20._PlayerNode
        i = this.actor
        s = PetStuff(
            "Yoffset_PetSpawn",
            save.dummyMonsterTYPE, 0, 0
        )
        r = save.NodeY[floor(save.dummyMonsterNODE)]
        temp = save.MonsterDefinitionsGET
        r -= temp[save.dummyMonsterTYPE].HeightOfMonster
        temp = save.MonsterDefinitionsGET
        i.setY(
            s + r
            + (temp[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2
        )
        this.actor.setXCenter(
            save.OtherPlayers[this._MobOwnerID].getXCenter() + randomInt(-100, 100)
        )
        this.actor.setXCenter(max(min(this.actor.getXCenter(), NodeLength_entry), NodeX_entry))
        runPeriodically(200, this.actor) given i:
            i = save.OtherPlayers
            if this._MobOwnerID in save.OtherPlayers
                and null != save.OtherPlayers[this._MobOwnerID]:
                if not (this._PetFade != 2
                    and this._MonsterNODE == save.OtherPlayers[this._MobOwnerID].ActorEvents_20._PlayerNode
                    or str(save.OtherPlayers[this._MobOwnerID].ActorEvents_20._PlayerNode) in CustomLists.SceneNPCnodes[floor(save.CurrentMap)]):
                    if this._PetFade == 0:
                        this._PetFade = 1
                        this.actor.fadeTo(0, 0.25, Easing.expoOut)
                        runLater(250, this.actor):
                            this._PetFade = 2
                    elif this._PetFade == 2:
                        this._PetFade = 0
                        this._MonsterNODE = save.OtherPlayers[this._MobOwnerID].ActorEvents_20._PlayerNode
                        this.actor.setXCenter(
                            save.OtherPlayers[this._MobOwnerID].getXCenter() - 30
                            * round(2 * save.OtherPlayers[this._MobOwnerID].ActorEvents_20._PlayerDirection
                              - 1)
                        )
                        this.actor.setXCenter(max(min(this.actor.getXCenter(), NodeLength_entry), NodeX_entry))
                        this.actor.setY(
                            PetStuff("Yoffset_PetReset", this._MonsterType, 0, 0)
                            + (save.NodeY[floor(this._MonsterNODE)]
                              - MonsterDefinitionsGET_entry.HeightOfMonster)
                        )
                        this.actor.set_alpha(0)
                        this.actor.fadeTo(1, 0.25, Easing.expoOut)
                if abs(this.actor.getXCenter() - save.OtherPlayers[this._MobOwnerID].getXCenter()) > this._LeashSize:
                    if this.actor.getXCenter() > save.OtherPlayers[this._MobOwnerID].getXCenter():
                        this.actor.setXVelocity(-1.9 * this._MoveSPEED)
                        this.actor.growTo(-100
                          * this._SizeMulti / 100, 100
                          * this._SizeMulti / 100, 0.01, Easing.linear)
                    else:
                        this.actor.setXVelocity(1.9 * this._MoveSPEED)
                        this.actor.growTo(100 * this._SizeMulti
                          / 100, 100 * this._SizeMulti
                          / 100, 0.01, Easing.linear)
                elif this.actor.getXVelocity() != 0:
                    this.actor.setXVelocity(0)
    elif "PetSummonSpawn" == save.DummyText3:
        this._SizeMulti = 2
        this._PetStatus = 4
        this._PersNum = save.DummyNumber2
        this._MonsterType = save.dummyMonsterTYPE
        runLater(100, this.actor):
            this._PersNum = -1
        runLater(120000, this.actor):
            save.MonsterHP[floor(this._MonsterID)] = 0
        if "Pet5" == this._MonsterType:
            runPeriodically(
                60
                / max(1, Talent(1, 363 = NACHO PARTY)) * 1000, this.actor
            ) given t:
                if save.MonsterHP[floor(this._MonsterID)] > 0:
                    save.WeaponType = 104
                    save.DummyNumber3 = randomFloatBetween(-1.5, 1.5)
                    createRecycledActor(
                        getActorType(7),
                        this.actor.getX() + 30,
                        this.actor.getY() - 30, 1
                    )
        elif "pghost" == this._MonsterType:
            runPeriodically(1000, this.actor):
                save.MonsterHP[floor(this._MonsterID)] -= 1
            runPeriodically(2000, this.actor):
                if randomInt(1, 3) == 3:
                    save.WeaponType = 6
                    save.DummyNumber2 = 40
                    save.DummyNumber3 = this._MonsterNODE
                    createRecycledActor(
                        getActorType(575),
                        this.actor.getXCenter() - 20,
                        this.actor.getY() + 21, 0
                    )
            runPeriodically(8000, this.actor) given i:
                if save.CurrentMap != 216:
                    this._MonsterNODE = max(
                        0,
                        min(
                            getValueForScene(
                                save.SceneEvents_n, "_NumberOfNodes"
                            ) - 1,
                            randomInt(
                                floor(Player("actor")[0].ActorEvents_20._PlayerNode
                                  + -2),
                                floor(Player("actor")[0].ActorEvents_20._PlayerNode + 2)
                            )
                        )
                    )
                    this.actor.setXCenter(randomInt(floor(NodeX_entry
                      + 40), floor(NodeLength_entry
                      - 40)))
                    this.actor.setY(
                        save.NodeY[floor(this._MonsterNODE)]
                          - MonsterDefinitionsGET_entry.HeightOfMonster
                          + (MonsterDefinitionsGET_entry.HeightOfMonster - 50)
                          / 2
                    )
                    if this.actor.getXVelocity() < 0:
                        this.actor.growTo(-100
                          * this._SizeMulti / 100, 100
                          * this._SizeMulti / 100, 0.01, Easing.linear)
                    else:
                        this.actor.growTo(100 * this._SizeMulti
                          / 100, 100 * this._SizeMulti
                          / 100, 0.01, Easing.linear)
        runPeriodically(50, this.actor) given t:
            if this._PersNum == -1 and save.MonsterAlive[floor(this._MonsterID)] == 1:
                for index in range(len(save.MapMonstersList)):
                    if save.MapMonstersList[index].ActorEvents_1._PetStatus == 0
                        and save.MapMonstersList[index].ActorEvents_1._MonsterNODE == this._MonsterNODE
                        and save.MapMonstersList[index] != this.actor
                        and save.MonsterAlive[floor(save.MapMonstersList[index].ActorEvents_1._MonsterID)] == 1
                        and abs(save.MapMonstersList[index].getXCenter() - this.actor.getXCenter()) < 25:
                        if "pghost" != this._MonsterType and this._PersNum == -1:
                            save.MonsterHP[floor(this._MonsterID)] -= 1
                            save.dummyCritDmgMulti = -1
                            save.dummyDamageDealt = 1
                            createRecycledActor(
                                getActorType(10),
                                this.actor.getXCenter(),
                                this.actor.getY() + -5, 0
                            )
                        this._PersNum = 0.2
                        if "Pet2" == this._MonsterType:
                            save.DummyList = []
                            save.DummyList.push(
                                Talent(2, 361 = BOAR RUSH) / 100
                            )
                            save.DummyText = str(CreateDmgPixel(1, save.MapMonstersList[index], save.DummyList))
                        elif "pghost" == this._MonsterType
                            and "StatusPoison" in save.MapMonstersList[index].ActorEvents_1._StatusList:
                            save.DummyList = []
                            save.DummyList.push(
                                Talent(2, 526 = FLATULENT SPIRIT) / 100
                            )
                            r = Engine.engine
                            save.DummyText = str(CreateDmgPixel(1, save.MapMonstersList[index], save.DummyList))
                if this._PersNum == 0.2 and save.MonsterHP[floor(this._MonsterID)] > 0:
                    this._PersNum = 0.3
                    if "pghost" != this._MonsterType:
                        runLater(150, this.actor) given t:
                            this.actor.set_alpha(0.6)
                            runLater(150, this.actor):
                                this.actor.set_alpha(1)
                        runLater(449.99999999999994, this.actor) given t:
                            this.actor.set_alpha(0.6)
                            runLater(150, this.actor):
                                this.actor.set_alpha(1)
                        runLater(750, this.actor) given t:
                            this.actor.set_alpha(0.6)
                            runLater(150, this.actor):
                                this.actor.set_alpha(1)
                        runLater(1049.9999999999998, this.actor) given t:
                            this.actor.set_alpha(0.6)
                            runLater(150, this.actor):
                                this.actor.set_alpha(1)
                        runLater(1349.9999999999998, this.actor) given t:
                            this.actor.set_alpha(0.6)
                            runLater(150, this.actor):
                                this.actor.set_alpha(1)
                        runLater(1650, this.actor) given t:
                            this.actor.set_alpha(0.6)
                            runLater(150, this.actor):
                                this.actor.set_alpha(1)
                        runLater(1949.9999999999998, this.actor) given t:
                            this.actor.set_alpha(0.6)
                            runLater(150, this.actor):
                                this.actor.set_alpha(1)
                    runLater(2200, this.actor):
                        this.actor.set_alpha(1)
                        this._PersNum = -1
    elif "PetInFenceYard" == save.DummyText3:
        this._PetStatus = 2
        this._LeashSize = 5
    elif "PetInTerritoryBattle" == save.DummyText3:
        this._PetStatus = 1
    else:
        this._PetStatus = 0
    this._IsCardDisp = 0
    if this._PetStatus != 4:
        this._PersNum = 0
    this._WorshipMOD = 0
    if save.DummyNumber == 0:
        this.actor.sendToBack()
        this.actor.moveToBottom()
    else:
        this.actor.sendToBack()
        this.actor.setZIndex(
            save.OriginPixelActor[0].getZIndex() - 1
        )
    this.actor.makeAlwaysSimulate()
    this.actor.growTo(2, 2, 0.01, Easing.linear)
    this._Frozen = 0
    this._StatusList = []
    this._StatusActive = []
    this._StatusImgInst = []
    this._HpBarImgInst = []
    this._ImgInstList = []
    this._HpBarImgInst.push(addImgInst("MonsterHPa.png"))
    this._HpBarImgInst.push(addImgInst("MonsterHPb.png"))
    this._HpBarImgInst.push(0)
    this._HpBarImgInst.push(-1)
    this._HpBarImgInst.push(0)
    this._HpBarImgInst.push(0)
    this._MonsterType = save.dummyMonsterTYPE
    if this._MonsterType in CustomLists.RANDOlist[65]
        or ("caveB" == this._MonsterType or "caveC" == this._MonsterType)
        and save.DummyNumber == 1:
        this._HpBarImgInst[0] = addImgInst("DungHP.png")
        this._HpBarImgInst[1] = addImgInst("PetTotalHP.png")
        this._HpBarImgInst[5] = 1
    this._TempMonster = save.DummyNumber
    this._MonsterID = save.dummyMonsterID
    if this._MonsterID == 1:
        performETCaction("MonsterRespawnTimeReset")
    if save.MonsterRespawnTime[floor(this._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] < -100000:
        save.MonsterRespawnTime[floor(this._MonsterID
          + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] = -10
    this._MonsterNODE = save.dummyMonsterNODE
    if "Chest" in this._MonsterType:
        this._Drops = save.DummyNumber4
    else:
        this._Drops = 1
    this._MonsterMoving = MonsterDefinitionsGET_entry.MonsterMoving
    this._DeathFrame = MonsterDefinitionsGET_entry.DeathFrame
    this._MonsterHPtot = MonsterDefinitionsGET_entry.MonsterHPTotal
    if "Meteor" == this._MonsterType or this._MonsterType in CustomLists.RANDOlist[81]:
        this.actor.sendToBack()
        this.actor.setZIndex(3)
    if this._PetStatus == 3:
        this.actor.moveToLayer(Script.engine.getLayerById(save.OtherPlayers[this._MobOwnerID].getLayerID()))
        this.actor.setZIndex(floor(max(0, save.OtherPlayers[this._MobOwnerID].getZIndex()
          - 1)))
    if "Tree" == MonsterDefinitionsGET_entry.Type:
        this.actor.setAnimation("Tree")
        this.actor.setCurrentFrame(floor(this._DeathFrame))
    elif "Bug" == MonsterDefinitionsGET_entry.Type:
        this.actor.setAnimation("Bug")
        for s in range(8):
            if "Bug3" == this._MonsterType
                or "Bug4" == this._MonsterType
                or "Bug15" == this._MonsterType:
                this._ImgInstList.push(addImgInst(this._MonsterType
                  + (save.Number2Letter[randomInt(1, 4)] + "real.png")))
            else:
                this._ImgInstList.push(addImgInst(this._MonsterType + "real.png"))
            if save.CurrentMap == 216:
                attachImageToActor(
                    this._ImgInstList[s],
                    save.OriginPixelActor[2],
                    floor(this.actor.getX() + randomInt(0, 70)),
                    floor(this.actor.getY() + randomInt(-55, 15)), 1
                )
            else:
                attachImageToActor(
                    this._ImgInstList[s],
                    save.OriginPixelActor[0],
                    floor(this.actor.getX() + randomInt(0, 70)),
                    floor(this.actor.getY() + randomInt(-55, 15)), 1
                )
        i = 0
        while i < 7:
            s = i++
            runLater(1000 * (0.14 + 0.14 * s), this.actor) given i:
                i = 0
                a = this._ImgInstList
                while i < len(a):
                    s = a[i]
                    i += 1
                    moveImageBy(s, randomInt(-6, 6), randomInt(-6, 6), 0.13, Easing.quadOut)
    elif "BugNest" in this._MonsterType:
        this.actor.setAnimation("Bugs")
        this.actor.setCurrentFrame(floor(this._DeathFrame))
    elif "demonP" in this._MonsterType:
        this.actor.setAnimation("demonP")
    elif "mushP" in this._MonsterType:
        this.actor.setAnimation("mushP")
    elif "ChestA" in this._MonsterType:
        this.actor.setAnimation("ChestA")
    elif "ChestB" in this._MonsterType:
        this.actor.setAnimation("ChestB")
    elif "ChestC" in this._MonsterType:
        this.actor.setAnimation("ChestC")
    elif "ChestD" in this._MonsterType:
        this.actor.setAnimation("ChestD")
    else:
        this.actor.setAnimation(this._MonsterType)
    this._Monster0ffsetX = round(this.actor.getWidth() / 2)
    this._Monster0ffsetY = MonsterDefinitionsGET_entry.MonsterOffsetY
    this._MovingFrame = MonsterDefinitionsGET_entry.MovingFrame
    this._RespawnTime = MonsterDefinitionsGET_entry.RespawnTime
    this._MoveSPEED = MonsterDefinitionsGET_entry.MoveSPEED
    if this._IsWorshipMob == 1:
        this._MoveSPEED = save.PixelHelperActor[7].ActorEvents_340._GenINFO[24][3]
          * MonsterDefinitionsGET_entry.MoveSPEED
    this._MoveSPEEDinitial = this._MoveSPEED
    this._SizeMulti = 2
    if this._PetStatus == 2 or this._PetStatus != 0 and this._PetStatus != 4:
        this._SizeMulti = 1
    if "BigBadGiantMonster" == save.DummyText3:
        this._SizeMulti = 5
        this._MonsterHPtot = 40 * MonsterDefinitionsGET_entry.MonsterHPTotal
        this.actor.growTo(round(100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
    elif "PiratePlunderMonster" == save.DummyText3:
        this._PersNum = 176
        this._SizeMulti = 3
        this._MonsterHPtot = max(10, Talent(1, 318 = PIRATE FLAG))
          * MonsterDefinitionsGET_entry.MonsterHPTotal
        this.actor.growTo(round(100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
    elif "WormholeMobSpawn" == save.DummyText3:
        this._PersNum = 177
    elif "ArcaneMobSpawn" == save.DummyText3:
        this._SizeMulti = 3
        this.actor.growTo(round(100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
    elif "PartyOutsideDungMob" == save.DummyText3:
        this._PersNum = 178
        this._MonsterMoving = 0
    elif "SuperBigBadGiantMonster" == save.DummyText3:
        this._SizeMulti = 8
        this._MonsterHPtot = 100 * MonsterDefinitionsGET_entry.MonsterHPTotal
        this.actor.growTo(round(100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
        this.actor.setFilter([createHueFilter(180)])
    if this._PetStatus == 4:
        this._MonsterHPtot = this._PersNum
        save.MonsterHP[floor(this._MonsterID)] = this._MonsterHPtot
    if this._IsWorshipMob == 1:
        this._SizeMulti = round(save.PixelHelperActor[7].ActorEvents_340._GenINFO[24][4])
        this._WorshipMOD = save.PixelHelperActor[7].ActorEvents_340._DummyList[3]
    if this._PetStatus == 4:
        if "Pet2" == this._MonsterType:
            i = this.actor
            temp = save.OtherPlayers
            i.setXVelocity(
                pow(-1, 1 + temp[str(save.UserInfo[0])].ActorEvents_20._PlayerDirection)
                  * this._MoveSPEED
            )
        elif "Pet5" == this._MonsterType:
            this._MoveSPEED = 0
        else:
            this.actor.setXVelocity(pow(-1, randomInt(1, 2)) * this._MoveSPEED)
    elif this._PetStatus != 3 and this._MonsterMoving == 1:
        this.actor.setXVelocity(randomInt(-1, 1) * this._MoveSPEED)
    if this.actor.getXVelocity() < 0:
        this.actor.growTo(round(-100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
    else:
        this.actor.growTo(round(100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
    if save.MonsterRespawnTime[floor(this._MonsterID + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies"))] > 0
        and this._TempMonster == 0:
        save.MonsterWillDie[floor(this._MonsterID)] = 1
        save.MonsterAlive[floor(this._MonsterID)] = 0
        this.actor.disableActorDrawing()
        this.actor.fadeTo(0, 0.01, Easing.linear)
    if this._TempMonster == 1 and this._IsWorshipMob != 1 and this._PetStatus == 0:
        runLater(10, this.actor):
            if "TutorialD" != getCurrentSceneName() and Dungon() == -10:
                save.WeaponType = 4
                createRecycledActor(
                    getActorType(198),
                    this.actor.getXCenter(),
                    this.actor.getYCenter(), 0
                )
if "RiftMonsterz93z" == save.DummyText3:
    this._MonsterType = "riftAll"
    this._MonsterHPtot = RiftStuff("mobHP", 0)
    save.MonsterHP[floor(this._MonsterID)] = this._MonsterHPtot
    this._RespawnTime = save.MonsterDefinitionsGET.riftAll.RespawnTime
    if RiftStuff_entry != 0:
        this.actor.setFilter([createHueFilter(RiftStuff_entry)])
if "w5b6" == this._MonsterType and save.CurrentMap == 214:
    i = this.actor
    s = Script.engine
    temp = save.OtherPlayers
    i.moveToLayer(s.getLayerById(temp[str(save.UserInfo[0])].getLayerID()))
    i = this.actor
    temp = save.OtherPlayers
    i.setZIndex(floor(max(0, temp[str(save.UserInfo[0])].getZIndex() - 1)))
    if this.actor.getX() < 500:
        this.actor.setXVelocity(2.8)
        this.actor.growTo(round(100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.1, Easing.linear)
    else:
        this.actor.setXVelocity(-3.3)
        this.actor.growTo(round(-100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.1, Easing.linear)
    runLater(15000, this.actor) given t:
        if save.MonsterHP[floor(this._MonsterID)] > 0.5 and save.BossHP > 1:
            save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[28] = 1
              + save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[28]
            t = 0
            while t < 3:
                t += 1
                if (save.MenuType == 0 or save.MenuType == 6) and save.MenuType2 == 0:
                    save.DummyPixelType = 0
                    if this.actor.getXVelocity() > 0:
                        save.DummyNumber = randomInt(275, 295)
                    else:
                        i = Engine.engine
                        save.DummyNumber = randomInt(245, 265)
                    i = Engine.engine
                    save.DummyNumber2 = 20 + 5 * randomInt(-2, 2)
                    save.DummyText = "ParabolaBigRandomsize"
                    save.DummyText2 = "ParticleR"
                    save.DummyText3 = "noo"
                    createRecycledActor(
                        getActorType(119),
                        this.actor.getXCenter(),
                        this.actor.getY(), 0
                    )
                    save.DummyText3 = "none"
            save.MonsterHP[floor(this._MonsterID)] = -69.42069
            if save.BossInfo[4][0] == 0:
                save.DummyNumber = 1.5
                s = 100 * save.BossInfo[4][1]
            elif save.BossInfo[4][0] == 1:
                save.DummyNumber = 2
                s = 2500 * save.BossInfo[4][1]
            else:
                save.DummyNumber = 2
                s = 1000000 * save.BossInfo[4][1]
            save.DummyNumber2 = s
            save.BossHP = min(
                save.DummyNumber2,
                save.BossHP
                + save.DummyNumber2
                * (save.DummyNumber / 100)
            )
if "caveA" == this._MonsterType:
    this._PersNum = -10
    this._PersNum2 = save.PixelHelperActor[25].ActorEvents_670._GenINFO[63]
    runPeriodically(100, this.actor) given i:
        if save.MonsterHP[floor(this._MonsterID)] > 0:
            if max(0, this._PersNum) % 30 == 29 and Holes("AmpDebuff", 2, 0) > 0:
                save.MonsterHP[floor(this._MonsterID)] = min(this._MonsterHPtot, save.MonsterHP[floor(this._MonsterID)]
                  + this._MonsterHPtot * (Holes("AmpDebuff", 2, 0) / 100))
            if max(0, this._PersNum) % (50 - Holes("AmpDebuff", 7, 0)) == round(49 - 10 * Holes("AmpDebuff", 7, 0)):
                save.DummyNumber = 1
                if "StatusSkull5" in this.actor.ActorEvents_1._StatusList:
                    save.DummyNumber = Holes("AmpDebuff", 5, 0)
                r = 0
                while r < floor(save.DummyNumber):
                    r += 1
                    save.DummyList = []
                    save.DummyList.push(addImgInst("Fear.png"))
                    save.DummyList.push(0)
                    save.DummyList.push(1)
                    save.PixelHelperActor[25].ActorEvents_670._GenINFO[65].push(save.DummyList)
                    attachImageToActor(
                        save.DummyList[0],
                        save.OriginPixelActor[6],
                        floor(this.actor.getXCenter()),
                        floor(this.actor.getY()), 1
                    )
                    if this.actor.getXCenter() < 480:
                        AdjustImgInst(
                            "width",
                            save.DummyList[0], -100
                        )
                    moveImageBy(
                        save.DummyList[0], randomInt(-55, 55), randomInt(-40, -78), 0.5, Easing.quadOut
                    )
            this._PersNum = round(this._PersNum + 1)
if "mini4a" == this._MonsterType:
    runLater(5000 * randomFloat(), this.actor) given t:
        runPeriodically(5000, this.actor) given t:
            save.WeaponType = 2
            save.DummyList = []
            save.DummyNumber3 = Player("node")[0]
            save.DummyList.push(randomInt(floor(Player("actor")[0].getX()
              + 40), floor(Player("actor")[0].getX()
              - 40)))
            save.DummyList.push(save.NodeY[floor(save.DummyNumber3)])
            save.DummyNumber5 = 3243.43
            createRecycledActor(
                getActorType(198),
                this.actor.getXCenter(),
                this.actor.getY() - 75, 0
            )
if "ColosseumC" == getCurrentSceneName() and "rockS" == this._MonsterType:
    runLater(15000, this.actor):
        if save.MonsterHP[floor(this._MonsterID)] > 0:
            save.MonsterHP[floor(this._MonsterID)] = -69.42
if this._IsWorshipMob == 1:
    if this.actor.getX() > NodeX_entry + (NodeLength_entry - NodeX_entry) / 2:
        this.actor.growTo(round(-100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
        this.actor.setXVelocity(-1 * this._MoveSPEED)
    else:
        this.actor.growTo(round(100 * this._SizeMulti)
          / 100, round(100 * this._SizeMulti)
          / 100, 0.01, Easing.linear)
        this.actor.setXVelocity(this._MoveSPEED)
if this._PetStatus == 0
    and this._MonsterType in CustomLists.NinjaInfo[30 = OverkillQTY]
    and Dungon() == -1:
    runLater(100, this.actor) given t:
        this._PersNum = 0.81
        for index2 in range(len(save.InventoryOrder)): # walks save.ItemQuantity[0..len(save.InventoryOrder) - 1]
            if "BoneJoePickle" == save.InventoryOrder[index2]:
                this._PersNum = save.ItemQuantity[index2] + 0.81
        this._MonsterHPtot *= pow(1.1, floor(this._PersNum))
        save.MonsterHP[floor(this._MonsterID)] = this._MonsterHPtot
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_HPbars)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_StatusEffectsHPbar)
)
runPeriodically(
    2000,
    v(this, this._event_Movement), this.actor
)
runPeriodically(
    1000,
    v(this, this._event_1sec), this.actor
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_TARGET)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Respawn)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_FRAME)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_NodeBoundary)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_KILL)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Corrections)
)
```

**Uses:** `AdjustImgInst`, `CreateDmgPixel`, `DungeonStat`, `Dungon`, `Holes`, `PetStuff`, `Player`, `RiftStuff`, `Talent`, `addImgInst`, `addListener`, `anchorToScreen`, `clone`, `disableActorDrawing`, `fadeTo`, `getLayerById`, `getLayerID`, `getWidth`, `getX`, `getXCenter`, `getXVelocity`, `getY`, `getYCenter`, `getZIndex`, `growTo`, `makeAlwaysSimulate`, `moveToBottom`, `moveToLayer`, `performETCaction`, `push`, `sendToBack`, `setAnimation`, `setCurrentFrame`, `setFilter`, `setXCenter`, `setXVelocity`, `setY`, `setZIndex`, `set_alpha`, `v`  
**Reads:** `BossHP`, `BossInfo`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `InventoryOrder`, `ItemQuantity`, `MapMonstersList`, `MenuType`, `MenuType2`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `NodeLength`, `NodeX`, `NodeY`, `Number2Letter`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `SceneEvents_n`, `UserInfo`, `WeaponType`, `dummyCritDmgMulti`, `dummyDamageDealt`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
