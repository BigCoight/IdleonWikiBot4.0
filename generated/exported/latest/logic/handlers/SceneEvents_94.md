# SceneEvents_94

4 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_HitShieldMob](#_customevent_hitshieldmob)
- [_customEvent_Minigame_over](#_customevent_minigame_over)
- [_customEvent_Minigame_start](#_customevent_minigame_start)
- [init](#init)

---

### _customEvent_HitShieldMob

**Tables:** `RANDOlist[74][*]`, `RANDOlist[75]`, `RANDOlist[75][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this._STUFF[3] == 8:
    this._STUFF[6] += 1
    if this._STUFF[6] >= 100:
        this._STUFF[6] = 1
        runLater(500, null):
            this._STUFF[6] = 1
            shoutToScene("_customEvent_Minigame_over")
if this._STUFF[2] > 0 and this._STUFF[5] <= 0:
    this._STUFF[2] -= 1
    if this._STUFF[2] <= 0:
        save.DummyText3 = "KillDialogueEarly"
        save.DummyNumber = 6
        this._dummytexto = str(DialogueETC("Massive_Troll", "Hehe_stop_that!_It_tickles!!!_Alright_alright_fine,_we_can_fight..._lets_get_it_on_\\", 567, 140))
        runLater(6500, null) given t:
            this._STUFF[3] = randomInt(0, 10)
            this._STUFF[4] = 1
            this._STUFF[6] = 0
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 13
            this._dummytexto = str(DialogueETC("Massive_Troll", str(CustomLists.RANDOlist[74][floor(this._STUFF[3])]), 567, 140))
            shoutToScene("_customEvent_Minigame_start")
elif this._STUFF[5] > 0:
    this._STUFF[5] -= 1
    i = save.BossHP - save.dummyDamageDealt
    save.BossHP = i
    if save.BossHP <= 0:
        if this._STUFF[11] == 0:
            this._STUFF[11] = 1
            if this._STUFF[9] == 0 and save.Tasks[1][3][6] == 2:
                TaskProgress(3, 6, "add", 1)
            elif save.Tasks[1][3][6] == 6:
                if save.BossInfo[3][0] == 1 and this._STUFF[10] <= 10:
                    TaskProgress(3, 6, "add", 1)
            elif save.Tasks[1][3][6] == 9
                and save.BossInfo[3][0] == 2
                and save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[16] == 0
                and this._STUFF[10] <= 5:
                TaskProgress(3, 6, "add", 1)
            save.PixelHelperActor[2].shout("_customEvent_TrollDed")
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 15
            this._dummytexto = str(DialogueETC("Massive_Troll", str(CustomLists.RANDOlist[75][randomInt(0, len(CustomLists.RANDOlist[75]) - 1)]), 567, 140))
            runLater(23000, null) given t:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 10
                t = DialogueETC("Massive_Troll", "Don't_look_at_me_like_that,_I_assure_you_I_am_very_much_dead!_No,_that's_not_me_breathing,_it's_uhhhhh_a_graphical_glitch..._\\", 567, 140)
                this._dummytexto = str(t)
                runLater(20000, null) given t:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 10
                    t = DialogueETC("Massive_Troll", "Why_are_you_still_here?_I'm_obviously_dead_and_gone..._look,_I'll_even_turn_slightly_invisible!_That's_proof_I'm_dead!", 567, 140)
                    this._dummytexto = str(t)
                    runLater(5500, null):
                        this._STUFF[1].set_alpha(0.4)
                    runLater(20000, null) given t:
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 15
                        t = DialogueETC("Massive_Troll", "Look,_I'll_PROVE_I'm_still_alive_by_mind_controlling_you_to_go_into_the_portal._See?temp@_Wait_no,_I_meant_dead,_that_proves_I'm..._@_Eh_forget_it_lol_\\", 567, 140)
                        this._dummytexto = str(t)
                        runPeriodically(5000, null) given e:
                            if MovementBlocker() == 1:
                                t = save.PlayerMoveMaps[0]
                                if t[UserInfo_entry] != 0:
                                    t = save.PlayerMoveMaps[0]
                                    if t[UserInfo_entry] != 1:
                                        t = save.PlayerMoveMaps[0]
                                        if t[UserInfo_entry] != 2:
                                            t = save.PlayerMoveMaps[0]
                                            e = t[UserInfo_entry] == 5
                                        else:
                                            e = true
                                    else:
                                        e = true
                                else:
                                    e = true
                                if e:
                                    t = save.PlayerMoveMaps[0]
                                    t[UserInfo_entry] = 5
                                    t = save.PlayerMoveMaps[1]
                                    t[UserInfo_entry] = 0
                                    t = save.PlayerMoveMaps[2]
                                    t[UserInfo_entry] = 12
                                    t = save.OtherPlayers
                                    e = t[UserInfo_entry].getX()
                                    t = save.OtherPlayers
                                    s = round(t[UserInfo_entry].ActorEvents_20._PlayerNode)
                                    t = save.PlayerMoveMaps[2]
                                    NetworkMove(
                                        e, s,
                                        getMouseX(), round(t[UserInfo_entry])
                                    )
    elif this._STUFF[5] <= 0:
        t = 0
        i = getActorsOfType(getActorType(1))
        while t < len(i):
            s = i[t]
            t += 1
            if not (null == s or s.dead or s.recycled):
                if "BossPart" == s.ActorEvents_1._MonsterType:
                    AddStatusToMonster("StatusBlockFull", s, 360000)
        this._STUFF[3] = randomInt(0, 10)
        this._STUFF[4] = 1
        this._STUFF[6] = 0
        save.DummyText3 = "KillDialogueEarly"
        save.DummyNumber = 13
        this._dummytexto = str(DialogueETC("Massive_Troll", str(CustomLists.RANDOlist[74][floor(this._STUFF[3])]), 567, 140))
        shoutToScene("_customEvent_Minigame_start")
```

**Uses:** `AddStatusToMonster`, `DialogueETC`, `MovementBlocker`, `NetworkMove`, `TaskProgress`, `getX`, `set_alpha`, `shout`  
**Reads:** `BossHP`, `BossInfo`, `CustomLists`, `DummyNumber`, `DummyText3`, `OtherPlayers`, `PixelHelperActor`, `PlayerMoveMaps`, `Tasks`, `UserInfo`, `dummyDamageDealt`  

### _customEvent_Minigame_over

**Tables:** `RANDOlist[74][*]`

```python
t = 0
i = getActorsOfType(getActorType(1))
while t < len(i):
    s = i[t]
    t += 1
    if not (null == s or s.dead or s.recycled):
        if "BossPart" != s.ActorEvents_1._MonsterType:
            save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] = -69.42069
t = 0
i = getActorsOfType(getActorType(44))
while t < len(i):
    s = i[t]
    t += 1
    if not (null == s or s.dead or s.recycled):
        if "LootDice" == s.ActorEvents_44._DropType:
            recycleActor(s)
t = 0
i = getActorsOfType(getActorType(198))
while t < len(i):
    s = i[t]
    t += 1
    if not (null == s or s.dead or s.recycled):
        if "2" == s.getAnimation() or "3" == s.getAnimation():
            recycleActor(s)
if this._STUFF[6] > 0:
    if save.Tasks[1][3][6] == 1:
        TaskProgress(3, 6, "add", 1)
    save.DummyText3 = "KillDialogueEarly"
    save.DummyNumber = 10
    this._dummytexto = if this._STUFF[6] == 69.69
        then str(DialogueETC("Massive_Troll", "Technically_you_weren't_facing_left_nor_right..._smart_move,_I'll_allow_it!_Fire_away!", 567, 140))
        else str(DialogueETC("Massive_Troll", "Wowwowow,_you_won!_Guess_it's_only_fair_to_give_you_some_attacks_after_that_stylish_victory!", 567, 140))
    this._STUFF[5] = max(1, randomInt(2, 6) - save.BossInfo[3][0])
    t = 0
    i = getActorsOfType(getActorType(1))
    while t < len(i):
        s = i[t]
        t += 1
        if null != s
            and not s.dead
            and not s.recycled
            and "BossPart" == s.ActorEvents_1._MonsterType
            and len(s.ActorEvents_1._StatusImgInst) > 0:
            for index in range(len(s.ActorEvents_1._StatusImgInst)):
                this._DummyList = s.ActorEvents_1._StatusActive[round(index)]
                if "StatusBlockFull" == this._DummyList[0]:
                    HxOverrides.remove(s.ActorEvents_1._StatusList, this._DummyList[0])
                    removeImage(s.ActorEvents_1._StatusImgInst[s.ActorEvents_1._StatusActive.indexOf(this._DummyList)])
                    s.ActorEvents_1._StatusImgInst.splice(s.ActorEvents_1._StatusActive.indexOf(this._DummyList), 1)
                    HxOverrides.remove(s.ActorEvents_1._StatusActive, this._DummyList)
                    this._DummyList = []
                    break
else:
    this._STUFF[9] = 1
    save.DummyText3 = "KillDialogueEarly"
    save.DummyNumber = 5
    this._dummytexto = if this._STUFF[3] == 2 or this._STUFF[3] == 6
        then str(DialogueETC("Massive_Troll", "Oof_unlucky!!_I_win,_so_that_means_I_get_a_free_heal!_Yeehaw_\\\\", 567, 140)) else if this._STUFF[3] == 4 then if this._STUFF[6] == -11.11
        then str(DialogueETC("Massive_Troll", "I_said_CLIMBING,_not_descending,_I_ain't_countin'_that!_Sorry_not_sorry_\\_Free_heal_for_me!", 567, 140))
        else str(DialogueETC("Massive_Troll", "NOPE!_I_saw_that_I_saw_that!!!_You_weren't_climbing_at_all!_I_get_healz_haha_\\", 567, 140))
        else str(DialogueETC("Massive_Troll", "That_kinda_sucked..._|_eugh,_I'm_gonna_need_a_heal_just_to_recover_from_that_cringe!", 567, 140))
    for index2 in range(6):
        save.DummyPixelType = 0
        save.DummyNumber = randomInt(240, 300)
        i = Engine.engine
        save.DummyNumber2 = 70 + 5 * randomInt(-2, 2)
        save.DummyText = "Parabola"
        save.DummyText2 = "ParticleY"
        save.DummyText3 = "slow"
        createRecycledActor(
            getActorType(119), 853, 160, 0
        )
        save.DummyText3 = "none"
    if save.BossInfo[3][0] == 0:
        s = randomInt(2, 5)
    elif save.BossInfo[3][0] == 1:
        s = randomInt(3, 10)
    else:
        s = randomInt(5, 20)
    save.DummyNumber = s
    save.BossHP = min(
        save.BossInfo[floor(save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[4][6])][1],
        save.BossHP
        + save.BossInfo[floor(save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[4][6])][1]
        * (save.DummyNumber / 100)
    )
    runLater(5000, null) given t:
        this._STUFF[3] = randomInt(0, 10)
        this._STUFF[4] = 1
        this._STUFF[6] = 0
        save.DummyText3 = "KillDialogueEarly"
        save.DummyNumber = 13
        this._dummytexto = str(DialogueETC("Massive_Troll", str(CustomLists.RANDOlist[74][floor(this._STUFF[3])]), 567, 140))
        shoutToScene("_customEvent_Minigame_start")
this._STUFF[4] = 0
```

**Uses:** `DialogueETC`, `TaskProgress`, `getAnimation`, `indexOf`, `splice`  
**Reads:** `BossHP`, `BossInfo`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `MonsterHP`, `PixelHelperActor`, `Tasks`  

### _customEvent_Minigame_start

**Tables:** `DeathNoteMobs[3][*]`, `DeathNoteMobs[3][0]`, `DeathNoteMobs[3][1]`, `DeathNoteMobs[3][4]`

```python
this._STUFF[6] = 0
this._STUFF[10] += 1
if this._STUFF[3] == 0:
    t = 0
    while t < 17:
        i = t++
        runLater(1000 * (0.08 * i + 0.5), null) given e:
            e = Engine.engine
            save.DummyNumber = randomInt(0, 11)
            CreateMonster(
                str(CustomLists.DeathNoteMobs[3][randomInt(0, 3)]),
                save.DummyNumber,
                randomInt(
                    floor(save.NodeX[floor(save.DummyNumber)]),
                    floor(save.NodeLength[floor(save.DummyNumber)])
                )
            )
    this._STUFF[7] = 26
elif this._STUFF[3] == 1:
    t = 0
    while t < 25:
        i = [t++]
        runLater(1000 * (0.08 * i[0] + 0.5), null) with t = i given i:
            if this._STUFF[4] == 1:
                if t[0] < 22:
                    save.DummyNumber = randomInt(0, 11)
                    CreateMonster(
                        str(CustomLists.DeathNoteMobs[3][randomInt(0, 8)]),
                        save.DummyNumber,
                        randomInt(
                            floor(save.NodeX[floor(save.DummyNumber)]),
                            floor(save.NodeLength[floor(save.DummyNumber)])
                        )
                    )
                else:
                    save.DummyNumber = randomInt(0, 11)
                    CreateMonster(
                        "mushG",
                        save.DummyNumber,
                        randomInt(
                            floor(save.NodeX[floor(save.DummyNumber)]),
                            floor(save.NodeLength[floor(save.DummyNumber)])
                        )
                    )
    this._STUFF[7] = 30
elif this._STUFF[3] == 2:
    t = 0
    while t < randomInt(3, 6):
        n = Engine.engine
        save.DummyNumber = randomInt(0, 11)
        DropSomething(
            "LootDice", 1, 0, 0, 0, 0, 0,
            randomInt(
                floor(
                    save.NodeX[floor(save.DummyNumber)] + 50
                ),
                floor(
                    save.NodeLength[floor(save.DummyNumber)] + -50
                )
            ),
            save.DummyNumber
        )
    this._STUFF[6] = -1
    this._STUFF[7] = 40
elif this._STUFF[3] == 3:
    t = 0
    while t < 60:
        n = t++
        runLater(1000 * (0.21 * n + 0.5), null) given t:
            if this._STUFF[3] == 3 and this._STUFF[4] == 1:
                save.WeaponType = 2
                save.DummyList = []
                save.DummyNumber3 = randomInt(0, 11)
                if randomInt(1, 3) == 3:
                    save.DummyNumber3 = 11
                save.DummyList.push(randomInt(floor(save.NodeX[floor(save.DummyNumber3)]
                  + 5), floor(save.NodeLength[floor(save.DummyNumber3)]
                  + -5)))
                save.DummyList.push(save.NodeY[floor(save.DummyNumber3)])
                save.DummyNumber5 = 3243.43
                createRecycledActor(
                    getActorType(198), 886 + randomInt(-50, 50), 141
                      + randomInt(-25, 25), 0
                )
    this._STUFF[6] = 1
    this._STUFF[7] = 18
elif this._STUFF[3] == 4:
    runLater(10000, null):
        if "4" == Player("actor")[0].getAnimation():
            if Player("actor")[0].getYVelocity() < 0:
                this._STUFF[6] = 5
            else:
                this._STUFF[6] = -11.11
        else:
            this._STUFF[6] = -2
        shoutToScene("_customEvent_Minigame_over")
    this._STUFF[7] = 10
elif this._STUFF[3] == 5:
    save.DummyNumber = randomInt(0, 11)
    CreateMonster(
        str(CustomLists.DeathNoteMobs[3][0]),
        save.DummyNumber,
        randomInt(
            floor(save.NodeX[floor(save.DummyNumber)]),
            floor(save.NodeLength[floor(save.DummyNumber)])
        )
    )
    this._STUFF[7] = 20
elif this._STUFF[3] == 6:
    runLater(7000, null):
        if "4" == Player("actor")[0].getAnimation():
            this._STUFF[6] = 69.69
        elif randomInt(1, 2) == 1:
            this._STUFF[6] = 5
        else:
            this._STUFF[6] = -3
        shoutToScene("_customEvent_Minigame_over")
    this._STUFF[7] = randomInt(7, 9)
elif this._STUFF[3] == 7:
    t = 0
    while t < 13:
        n = [t++]
        runLater(1000 * (0.08 * n[0] + 0.5), null) with e = n given t:
            save.DummyNumber = randomInt(3, 11)
            CreateMonster(
                str(CustomLists.DeathNoteMobs[3][e[0]]),
                save.DummyNumber,
                randomInt(
                    floor(save.NodeX[floor(save.DummyNumber)]),
                    floor(save.NodeLength[floor(save.DummyNumber)])
                )
            )
    this._STUFF[7] = 60
elif this._STUFF[3] == 8:
    t = 0
    while t < 20:
        i = t++
        runLater(1000 * (0.08 * i + 0.5), null) given e:
            e = Engine.engine
            save.DummyNumber = randomInt(11, 11)
            CreateMonster(
                str(CustomLists.DeathNoteMobs[3][1]),
                save.DummyNumber,
                randomInt(
                    floor(save.NodeX[floor(save.DummyNumber)]),
                    floor(save.NodeLength[floor(save.DummyNumber)])
                )
            )
            AddStatusToMonster(
                "StatusBlockFull",
                getLastCreatedActor(), 360000
            )
    this._STUFF[7] = 23
elif this._STUFF[3] == 9:
    t = 0
    while t < 40:
        i = t++
        runLater(1000 * (0.07 * i + 0.5), null) given e:
            e = Engine.engine
            save.DummyNumber = randomInt(4, 11)
            CreateMonster(
                str(CustomLists.DeathNoteMobs[3][0]),
                save.DummyNumber,
                randomInt(
                    floor(save.NodeX[floor(save.DummyNumber)]),
                    floor(save.NodeLength[floor(save.DummyNumber)])
                )
            )
    this._STUFF[7] = 36
elif this._STUFF[3] == 10:
    this._STUFF[8] = null
    t = 0
    while t < 35:
        i = [t++]
        runLater(1000 * (0.05 * i[0] + 0.05), null) with t = i given i:
            if this._STUFF[4] == 1:
                if t[0] == 11:
                    save.DummyNumber = 7
                    CreateMonster(
                        "crabcake",
                        save.DummyNumber,
                        randomInt(
                            floor(save.NodeX[floor(save.DummyNumber)]),
                            floor(save.NodeLength[floor(save.DummyNumber)])
                        )
                    )
                    getLastCreatedActor().setFilter([createHueFilter(280)])
                else:
                    save.DummyNumber = randomInt(0, 11)
                    CreateMonster(
                        str(CustomLists.DeathNoteMobs[3][4]),
                        save.DummyNumber,
                        randomInt(
                            floor(save.NodeX[floor(save.DummyNumber)]),
                            floor(save.NodeLength[floor(save.DummyNumber)])
                        )
                    )
    this._STUFF[7] = 26
this._STUFF[4] = 1
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `DropSomething`, `Player`, `getAnimation`, `getYVelocity`, `push`, `setFilter`  
**Reads:** `CustomLists`, `DummyList`, `DummyNumber`, `DummyNumber3`, `DummyNumber5`, `NodeLength`, `NodeX`, `NodeY`, `WeaponType`  

### init

**Tables:** `BossDetails[2][*]`, `RANDOlist[73][*]`

```python
save.BossHP = save.BossInfo[3][1]
t = save.MonsterDefinitionsGET.EfauntArm
t.Defence = save.BossInfo[3][2]
t = save.MonsterDefinitionsGET.BossPart
t.Defence = save.BossInfo[3][2]
for t in range(100):
    runLater(1000 * (0.1 + 0.1 * t), null) given e:
        e = save.MonsterDefinitionsGET.EfauntArm
        e.Defence = save.BossInfo[3][2]
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[3][2]
this._STUFF = []
this._STUFF.push(0)
this._STUFF.push(0)
if save.Tasks[1][3][6] > 2.5:
    this._STUFF.push(0)
else:
    this._STUFF.push(randomInt(6, 12))
this._STUFF.push(0)
this._STUFF.push(0)
if save.Tasks[1][3][6] > 2.5:
    this._STUFF.push(5)
else:
    this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(null)
this._STUFF.push(0)
this._STUFF.push(0)
this._STUFF.push(0)
runLater(20, null) given t:
    if save.BossInfo[3][0] == 0:
        this._STUFF[1] = addImgInst("Boss4A.png")
    elif save.BossInfo[3][0] == 1:
        this._STUFF[1] = addImgInst("Boss4B.png")
    else:
        this._STUFF[1] = addImgInst("Boss4C.png")
    if save.BossInfo[3][0] > 0.5:
        if Engine.SCALE == 1:
            attachImageToActor(
                this._STUFF[1],
                save.OriginPixelActor[6], 795, 255, 1
            )
        else:
            attachImageToActor(
                this._STUFF[1],
                save.OriginPixelActor[6], 871, 332, 1
            )
        GrowImgInstREAL(this._STUFF[1], 1, 1, 1, "OriginBotCenter")
        AdjustImgInst("width", this._STUFF[1], 200)
        AdjustImgInst("height", this._STUFF[1], 200)
        GrowImgInstREAL(this._STUFF[1], 214, 190, 2.5, "Normal Out")
        runLater(2300, null):
            GrowImgInstREAL(this._STUFF[1], 194, 208, 1, "none")
        runPeriodically(3700, null) given t:
            GrowImgInstREAL(this._STUFF[1], 214, 190, 2.5, "Normal Out")
            runLater(2500, null):
                GrowImgInstREAL(this._STUFF[1], 194, 208, 1.15, "none")
    else:
        attachImageToActor(
            this._STUFF[1],
            save.OriginPixelActor[6], 800, 238, 1
        )
        GrowImgInstREAL(this._STUFF[1], 1, 1, 1, "OriginBotCenter")
        GrowImgInstREAL(this._STUFF[1], 107
          * round(2 / Engine.SCALE), 95
          * round(2 / Engine.SCALE), 2.5, "Normal Out")
        runLater(2300, null):
            GrowImgInstREAL(this._STUFF[1], 97
              * round(2 / Engine.SCALE), 104
              * round(2 / Engine.SCALE), 1, "none")
        runPeriodically(3700, null) given t:
            GrowImgInstREAL(this._STUFF[1], 107
              * round(2 / Engine.SCALE), 95
              * round(2 / Engine.SCALE), 2.5, "Normal Out")
            runLater(2500, null):
                GrowImgInstREAL(this._STUFF[1], 97
                  * round(2 / Engine.SCALE), 104
                  * round(2 / Engine.SCALE), 1.15, "none")
    save.DummyText3 = "KillDialogueEarly"
    save.DummyNumber = 4
    t = DialogueETC(
        "Massive_Troll",
        str(CustomLists.RANDOlist[73][randomInt(0, 9)]), 567, 140
    )
    this._dummytexto = str(t)
    runLater(4000, null) given t:
        if save.BossHP > 1:
            if save.Tasks[1][3][6] > 2.5:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 8
                t = DialogueETC("Massive_Troll", "Look_bud,_you_know_what?_I'm_just_gonna_let_you_hit_me_a_bit,_since_you've_already_fake_killed_me_so_many_times._Go_ahead!_Hit_me!", 567, 140)
            else:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 8
                t = DialogueETC("Massive_Troll", "You're_too_adorable_to_attack,_I_would_never_hurt_a_lil'_thing_like_u_#", 567, 140)
            this._dummytexto = str(t)
save.KillsLeft2Advance[114][0] = 1
save.Platforms[0] = 2
save.Platforms[1] = 125
getActor(1).setX(0)
getActor(1).setY(0)
getActor(2).setY(-100)
save.DummyText = "TrueOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
save.DummyText = "CameraOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
this._LastMap = save.CurrentMap
this._SceneEventsn = "SceneEvents_94"
this._PlayerNodeTemp = 0
this._FadeRockWall = 0
this._CastBlock = 0
save.CurrentMap = 165
save.SceneEvents_n = "SceneEvents_94"
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
for t in range(floor(save.CurrentMap)): # walks save.MonstersOnScreen[0..floor(save.CurrentMap) - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[t]
    )
setValueForScene(
    save.SceneEvents_n, "_DefaultExpType", 0
)
this._NumberOfNodes = 12
setValueForScene(
    save.SceneEvents_n, "_NumberOfNodes", this._NumberOfNodes
)
save.ItemGetPixelQueue = []
save.MenuType2TabSelected = 0
save.MenuType2 = 0
setValueForScene(
    save.SceneEvents_n, "_PortalsXY", []
)
this._OffscreenPortals = []
this._PortalOffscreenShown = []
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(336)
this._dummyList.push(12)
this._dummyList.push(0)
this._dummyList.push(0)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
createRecycledActor(
    getActorType(29), 0, 0, 0
)
setValueForScene(
    save.SceneEvents_n, "_MonsterHPtotal",
    save.PixelHelperActor[0].ActorEvents_29._MonsterHPtotal
)
this._HeightofMonster = save.PixelHelperActor[0].ActorEvents_29._HeightofMonster
this._HProcksUsed = 0
save.MapMonstersList = []
save.MonsterHP = []
save.Player = []
save.NodeNeighbors = []
save.MonsterAlive = []
save.MonsterWillDie = []
save.DamagePixels = []
this._IdlePlatforms = []
this._IdlePlatforms.push(999)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(2)
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(4)
this._dummyList.push(7)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(7)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(5)
this._dummyList.push(6)
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(7)
this._dummyList.push(8)
this._dummyList.push(10)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(9)
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(10)
this._dummyList.push(12)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(11)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
save.NodeNeighborConnectorX = []
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(89)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(89)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._CustomNumbList = []
this._CustomNumbList.push(0)
save.NodeX[0] = 227
save.NodeX[1] = 306
save.NodeX[2] = 486
save.NodeX[3] = 4
save.NodeX[4] = 363
save.NodeX[5] = 235
save.NodeX[6] = 625
save.NodeX[7] = 347
save.NodeX[8] = 117
save.NodeX[9] = 169
save.NodeX[10] = 272
save.NodeX[11] = 5
save.NodeX[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeLength[0] = 298
save.NodeLength[1] = 358
save.NodeLength[2] = 560
save.NodeLength[3] = 131
save.NodeLength[4] = 490
save.NodeLength[5] = 360
save.NodeLength[6] = 697
save.NodeLength[7] = 621
save.NodeLength[8] = 189
save.NodeLength[9] = 444
save.NodeLength[10] = 346
save.NodeLength[11] = 870
save.NodeLength[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0] + 22
save.NodeY[0] = 124
save.NodeY[1] = 144
save.NodeY[2] = 146
save.NodeY[3] = 168
save.NodeY[4] = 177
save.NodeY[5] = 213
save.NodeY[6] = 219
save.NodeY[7] = 247
save.NodeY[8] = 267
save.NodeY[9] = 299
save.NodeY[10] = 351
save.NodeY[11] = 412
save.NodeY[12] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1] + 77
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
runLater(40, null):
    CreateMonster("BossPart", 11, 780)
    if save.Tasks[1][3][6] <= 2.5:
        AddStatusToMonster(
            "StatusBlockFull",
            getLastCreatedActor(), 360000
        )
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
this._Ycamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1]
this._Xcamera = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
Script.engine.moveCamera(this._Xcamera, this._Ycamera)
save.dummyMonsterNODE = 11
save.OptionsList[6] = this._Xcamera
save.OptionsList[6] -= 24
t = save.PlayerMoveMaps[2]
s = str(save.UserInfo[0])
t[s] = save.dummyMonsterNODE
save.DummyText = str(save.UserInfo[0])
createRecycledActor(
    getActorType(20),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
setValueForScene(
    save.SceneEvents_n, "_MouseClickX",
    save.OptionsList[6] + 35
)
save.Player.push(getLastCreatedActor())
t = save.OtherPlayers
s = str(save.UserInfo[0])
t[s] = getLastCreatedActor()
createRecycledActor(
    getActorType(31),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
createRecycledActor(
    getActorType(24),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
NetworkMove(
    getLastCreatedActor().getX(),
    round(save.dummyMonsterNODE),
    getLastCreatedActor().getX(),
    round(save.dummyMonsterNODE)
)
FirebaseStorage.switchLevels(str(ServerName(getCurrentSceneName(), save.FamilyValuesMap.WorldSelected)))
save.dummyActor = []
save.dummyActor.push(-1)
save.dummyActor.push(0)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47),
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0],
    getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][1], 2
)
getLastCreatedActor().makeAlwaysSimulate()
this._OffscreenPortals.push(getLastCreatedActor())
this._OffscreenPortals.push(addImgInst("PortalArrow1.png"))
bringImageBack(this._OffscreenPortals[1])
setOrderForImage(
    this._OffscreenPortals[1],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._OffscreenPortals.push(0)
this._OffscreenPortals.push(new BitmapWrapper(new Bitmap(getImageForActor(this._OffscreenPortals[0]))))
bringImageBack(this._OffscreenPortals[3])
setOrderForImage(
    this._OffscreenPortals[3],
    getOrderForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[0]) - 1
)
this._PortalOffscreenShown.push(0)
getActor(1).sendToBack()
getActor(2).sendToBack()
t = cache.DNSM
t.BossDmgValuesZ = CustomLists.BossDetails[2][round(4 + save.BossInfo[2][0])]
this._PossibleAttacks = []
this._PossibleAttacks.push(0)
this._PossibleAttacks.push(1)
this._PossibleAttacks.push(2)
this._PossibleAttacks.push(3)
this._PossibleAttacks.push(4)
this._PossibleAttacks.push(5)
this._PossibleAttacks.push(8)
this._PossibleAttacks.push(9)
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal1)
)
runPeriodically(
    1000,
    v(this, this._event_1sec), null
)
```

**Uses:** `AddStatusToMonster`, `AdjustImgInst`, `ArbitraryCode`, `CreateMonster`, `DialogueETC`, `GrowImgInstREAL`, `NetworkMove`, `ServerName`, `addImgInst`, `addListener`, `getX`, `makeAlwaysSimulate`, `moveCamera`, `push`, `sendToBack`, `setX`, `setY`, `v`  
**Reads:** `BossHP`, `BossInfo`, `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DummyNumber`, `DummyText`, `DummyText3`, `FamilyValuesMap`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterHP`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `Tasks`, `UserInfo`, `dummyActor`, `dummyMonsterNODE`  
