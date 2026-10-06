# ActorEvents_167

13 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_EmperorDed](#_customevent_emperorded)
- [_customEvent_KrukDed](#_customevent_krukded)
- [_customEvent_TrollDed](#_customevent_trollded)
- [_event_](#_event_)
- [_event_Boss0Death](#_event_boss0death)
- [_event_Boss1Death](#_event_boss1death)
- [_event_Boss2Death](#_event_boss2death)
- [_event_BossDoor](#_event_bossdoor)
- [_event_BossDoor2](#_event_bossdoor2)
- [_event_GrassActions](#_event_grassactions)
- [_event_Promo](#_event_promo)
- [_event_bossDoorText](#_event_bossdoortext)
- [init](#init)

---

### _customEvent_EmperorDed

**Tables:** `BossDetails[4][2][*]`, `TalentOrder[*]`

```python
Tasks_entry = save.Tasks[1][5][6]
if this._GeneralInfo[4][0] == 1
    and this._GeneralInfo[4][6] == 5
    and this._GeneralInfo[9] == 1
    and save.BossHP <= 0:
    save.OptionsListAccount[117] = max(4, save.OptionsListAccount[117])
    save.OptionsListAccount[369 = Emperor kills] = round(save.OptionsListAccount[369 = Emperor kills]
      + 1)
    save.QuestStatus.Potti7[0] = save.OptionsListAccount[369 = Emperor kills]
    save.OptionsListAccount[369 = Emperor kills]
    if save.QuestComplete.Potti1 == 0:
        save.QuestStatus.Potti1[0] = 1
    this._dummynumber2 = Thingies("EmperorBon", -1, 0)
    t = 0
    i = getActorsOfType(getActorType(1))
    while t < len(i):
        s = i[t]
        t += 1
        if not (null == s or s.dead or s.recycled):
            if "BossPart" != s.ActorEvents_1._MonsterType:
                save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] = -69.42069
    if (save.CharacterClass == 4 or save.CharacterClass == 5)
        and GetBuffBonuses(45, 1) > 0
        and Talent(2, 47 = BOSSING VAIN) > 0
        and "Boss5" not in save.NONdummies[54]:
        t = 0
        while t < round(save.BossInfo[4][0] + 1):
            save.NONdummies[55] += 1
            save.NONdummies[54].push("Boss5")
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            s = Engine.engine
            save.dummyDisplayPopup = "PORTALS_UNLOCKED;temp"
              + round(len(save.NONdummies[54]))
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        if len(save.NONdummies[54]) > save.OptionsListAccount[158]:
            save.OptionsListAccount[158] = len(save.NONdummies[54])
    TaskProgress(0, 10, "Guild", 1)
    TaskProgress(0, 3, "Guild", 1)
    if save.BossInfo[4][0] != 1:
        save.BossInfo
    if Tasks_entry == 0:
        TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 1:
        if save.OptionsListAccount[369 = Emperor kills] >= 2:
            TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 2:
        if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][5][6]:
            TaskProgress(5, 6, "add", 1)
    elif Tasks_entry == 3:
        if save.OptionsListAccount[369 = Emperor kills] >= 4:
            TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 4:
        if save.OptionsListAccount[369 = Emperor kills] >= 9:
            TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 5:
        if save.OptionsListAccount[369 = Emperor kills] >= 14:
            TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 6:
        if save.OptionsListAccount[369 = Emperor kills] >= 20:
            TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 7:
        if save.OptionsListAccount[369 = Emperor kills] >= 49:
            TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 8:
        if save.OptionsListAccount[369 = Emperor kills] >= 69:
            TaskProgress(5, 6, "total", 1)
    elif Tasks_entry == 9 and save.OptionsListAccount[369 = Emperor kills] >= 99:
        TaskProgress(5, 6, "total", 1)
    r = CustomLists.BossDetails[4][2][floor(save.BossInfo[4][0])]
    save.dummyDamageDealt = r
    giveEXP(
        0,
        save.dummyDamageDealt
    )
    save.NodeLength[4] = 1300
    this._GeneralInfo[9] = 0
    if this._GeneralInfo[4][6] == 5:
        save.MonsterHP[2] = 0
        t = 0
        save.MonsterHP[1] = 0
        i = len(save.MonsterHP)
        while t < i:
            s = t
            t += 1
            if s > 4:
                save.MonsterHP[s] = 0
        if this._GeneralInfo[4][0] == 1:
            runLater(500, this.actor) given t:
                runLater(500, this.actor) given t:
                    this._GeneralInfo[20] = 0
                    save.DummyText3 = "Boss6"
                    this._DummyList = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    t = 0
                    i = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while t < len(i):
                        s = i[t]
                        t += 1
                        this._DummyList.push(s)
                    t = 0
                    i = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while t < len(i):
                        s = i[t]
                        t += 1
                        this._DummyList.push(s)
                    this._DummyList3 = []
                    this._DummyList3.push("Crystal6")
                    this._DummyList3.push(1)
                    s = this._DummyList
                    s.splice(randomInt(0, len(this._DummyList)
                      - 1), 0, this._DummyList3)
                    if save.Tasks[2][1][4] > 0:
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat():
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat() + 0.85:
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                    for index in range(len(this._DummyList)):
                        save.DummyNumber = -1
                        save.dummyDisplayPopup = str(this._DummyList[index][0])
                        s = Engine.engine
                        save.DummyNumber = this._DummyList[index][1]
                        save.dummyActor = []
                        save.dummyActor.push(index)
                        save.dummyActor.push(len(this._DummyList) - 1)
                        save.dummyActor.push(4)
                        save.dummyActor.push(0)
                        if "SmithingRecipes" in save.dummyDisplayPopup:
                            save.DummyNumber2 = save.DummyNumber
                            s = Engine.engine
                            save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
                        elif "TalentBook" in save.dummyDisplayPopup:
                            save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                              + 1), len(str(save.DummyNumber))
                              + 1)
                            s = Engine.engine
                            save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                              + 1)))]
                        createRecycledActor(
                            getActorType(44), 730,
                            save.NodeY[4] - 36, 0
                        )
```

**Uses:** `GenerateMonsterDrops`, `GetBuffBonuses`, `Talent`, `TaskProgress`, `Thingies`, `charAt`, `giveEXP`, `indexOf`, `push`, `splice`, `substring`  
**Reads:** `BossHP`, `BossInfo`, `CharacterClass`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `MonsterHP`, `NONdummies`, `NodeLength`, `NodeY`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Tasks`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _customEvent_KrukDed

**Tables:** `BossDetails[4][2][*]`, `TalentOrder[*]`

```python
Tasks_entry = save.Tasks[1][4][6]
BossInfo_entry = save.BossInfo[4][0]
if this._GeneralInfo[4][0] == 1
    and this._GeneralInfo[4][6] == 4
    and this._GeneralInfo[9] == 1
    and save.BossHP <= 0:
    save.OptionsListAccount[117] = max(4, save.OptionsListAccount[117])
    for i in range(36):
        runLater(40 * i * (1 + pow(i, 1.07) / 15), this.actor):
            save.DummyText3 = "Explosion"
            createRecycledActor(
                getActorType(358), randomInt(580, 760), randomInt(300, 520), 0
            )
    t = 0
    s = getActorsOfType(getActorType(1))
    indexOf_value = save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][4][6]
    while t < len(s):
        i = s[t]
        t += 1
        if not (null == i or i.dead or i.recycled):
            if "BossPart" != i.ActorEvents_1._MonsterType:
                save.MonsterHP[floor(i.ActorEvents_1._MonsterID)] = -69.42069
    if (save.CharacterClass == 4 or save.CharacterClass == 5)
        and GetBuffBonuses(45, 1) > 0
        and Talent(2, 47 = BOSSING VAIN) > 0
        and "Boss4" not in save.NONdummies[54]:
        t = 0
        while t < round(BossInfo_entry + 1):
            save.NONdummies[55] += 1
            save.NONdummies[54].push("Boss4")
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            i = Engine.engine
            save.dummyDisplayPopup = "PORTALS_UNLOCKED;temp"
              + round(len(save.NONdummies[54]))
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        if len(save.NONdummies[54]) > save.OptionsListAccount[158]:
            save.OptionsListAccount[158] = len(save.NONdummies[54])
    if ArcaneType("TesseractArcanist", 0, 0) == 1:
        if "200_0" not in save.Tess[0]:
            save.Tess[0].push("200_0")
    TaskProgress(0, 10, "Guild", 1)
    TaskProgress(0, 3, "Guild", 1)
    if not (BossInfo_entry != 1 and BossInfo_entry != 2):
        TaskProgress(0, 23, "Guild", 1)
    if Tasks_entry == 0:
        TaskProgress(4, 6, "total", 1)
    elif Tasks_entry == 1:
        if this._GeneralInfo[28] < 6:
            TaskProgress(4, 6, "total", 1)
    elif Tasks_entry == 2:
        if indexOf_value:
            TaskProgress(4, 6, "add", 1)
    elif Tasks_entry == 3:
        if BossInfo_entry == 1:
            TaskProgress(4, 6, "total", 1)
    elif Tasks_entry == 4:
        if BossInfo_entry == 1 and this._GeneralInfo[28] < 4:
            TaskProgress(4, 6, "total", 1)
    elif Tasks_entry == 5:
        if BossInfo_entry == 1 and this._BossKillTimer < 31:
            TaskProgress(4, 6, "total", 1)
    elif Tasks_entry == 6:
        if BossInfo_entry == 1 and indexOf_value:
            TaskProgress(4, 6, "add", 1)
    elif Tasks_entry == 7:
        if BossInfo_entry == 2:
            TaskProgress(4, 6, "total", 1)
    elif Tasks_entry == 8:
        if BossInfo_entry == 2 and this._GeneralInfo[28] < 1:
            TaskProgress(4, 6, "total", 1)
    elif Tasks_entry == 9 and BossInfo_entry == 2 and indexOf_value:
        TaskProgress(4, 6, "add", 1)
    r = CustomLists.BossDetails[4][2][floor(BossInfo_entry)]
    save.dummyDamageDealt = r
    giveEXP(
        0,
        save.dummyDamageDealt
    )
    this._GeneralInfo[9] = 0
    if this._GeneralInfo[4][6] == 4:
        t = 0
        save.MonsterHP[1] = 0
        s = len(save.MonsterHP)
        while t < s:
            i = t
            t += 1
            if i > 4:
                save.MonsterHP[i] = 0
        if this._GeneralInfo[4][0] == 1:
            runLater(500, this.actor) given t:
                runLater(500, this.actor) given t:
                    this._GeneralInfo[20] = 1
                    if BossInfo_entry == 0:
                        save.DummyText3 = "Boss5A"
                    elif BossInfo_entry == 1:
                        save.DummyText3 = "Boss5B"
                    else:
                        save.DummyText3 = "Boss5C"
                    this._DummyList = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    t = 0
                    i = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while t < len(i):
                        s = i[t]
                        t += 1
                        this._DummyList.push(s)
                    t = 0
                    i = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while t < len(i):
                        s = i[t]
                        t += 1
                        this._DummyList.push(s)
                    this._DummyList3 = []
                    this._DummyList3.push("Crystal5")
                    this._DummyList3.push(1)
                    s = this._DummyList
                    s.splice(randomInt(0, len(this._DummyList)
                      - 1), 0, this._DummyList3)
                    if save.Tasks[2][1][4] > 0:
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat():
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat() + 0.85:
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                    if save.Tasks[2][0][4] > 0
                        and save.Tasks[2][0][4] / 25 > randomFloat():
                        this._DummyList3 = []
                        this._DummyList3.push("Key5")
                        this._DummyList3.push(1)
                        s = this._DummyList
                        s.splice(randomInt(0, len(this._DummyList)
                          - 1), 0, this._DummyList3)
                    for index in range(len(this._DummyList)):
                        save.DummyNumber = -1
                        save.dummyDisplayPopup = str(this._DummyList[index][0])
                        s = Engine.engine
                        save.DummyNumber = this._DummyList[index][1]
                        save.dummyActor = []
                        save.dummyActor.push(index)
                        save.dummyActor.push(len(this._DummyList) - 1)
                        save.dummyActor.push(0)
                        save.dummyActor.push(0)
                        if "SmithingRecipes" in save.dummyDisplayPopup:
                            save.DummyNumber2 = save.DummyNumber
                            s = Engine.engine
                            save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
                        elif "TalentBook" in save.dummyDisplayPopup:
                            save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                              + 1), len(str(save.DummyNumber))
                              + 1)
                            s = Engine.engine
                            save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                              + 1)))]
                        createRecycledActor(
                            getActorType(44), 637,
                            save.NodeY[0] - 36, 0
                        )
```

**Uses:** `ArcaneType`, `GenerateMonsterDrops`, `GetBuffBonuses`, `Talent`, `TaskProgress`, `charAt`, `giveEXP`, `indexOf`, `push`, `splice`, `substring`  
**Reads:** `BossHP`, `BossInfo`, `CharacterClass`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `MonsterHP`, `NONdummies`, `NodeY`, `OptionsListAccount`, `Tasks`, `Tess`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _customEvent_TrollDed

**Tables:** `BossDetails[3][2][*]`, `TalentOrder[*]`

```python
Tasks_entry = save.Tasks[1][3][6]
BossInfo_entry = save.BossInfo[3][0]
if this._GeneralInfo[4][0] == 1
    and this._GeneralInfo[4][6] == 3
    and this._GeneralInfo[9] == 1
    and save.BossHP <= 0:
    indexOf_value = save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][3][6]
    save.OptionsListAccount[117] = max(4, save.OptionsListAccount[117])
    if save.Breeding[1][3] == 0:
        save.Breeding[1][3] = 1
    if (save.CharacterClass == 4 or save.CharacterClass == 5)
        and GetBuffBonuses(45, 1) > 0
        and Talent(2, 47 = BOSSING VAIN) > 0
        and "Boss3" not in save.NONdummies[54]:
        t = 0
        while t < round(BossInfo_entry + 1):
            save.NONdummies[55] += 1
            save.NONdummies[54].push("Boss3")
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            s = Engine.engine
            save.dummyDisplayPopup = "PORTALS_UNLOCKED;temp"
              + round(len(save.NONdummies[54]))
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        if len(save.NONdummies[54]) > save.OptionsListAccount[158]:
            save.OptionsListAccount[158] = len(save.NONdummies[54])
    if ArcaneType("TesseractArcanist", 0, 0) == 1:
        if "150_0" not in save.Tess[0]:
            save.Tess[0].push("150_0")
    if BossInfo_entry == 2 and save.QuestComplete.Royal_Worm7 == 0:
        save.QuestStatus.Royal_Worm7[0] += 1
    TaskProgress(0, 10, "Guild", 1)
    TaskProgress(0, 3, "Guild", 1)
    if not (BossInfo_entry != 1 and BossInfo_entry != 2):
        TaskProgress(0, 23, "Guild", 1)
    if Tasks_entry == 0:
        TaskProgress(3, 6, "total", 1)
    elif Tasks_entry == 3:
        if indexOf_value:
            TaskProgress(3, 6, "add", 1)
    elif Tasks_entry == 4:
        if BossInfo_entry == 1:
            TaskProgress(3, 6, "total", 1)
    elif Tasks_entry == 5:
        if BossInfo_entry == 1 and indexOf_value:
            TaskProgress(3, 6, "add", 1)
    elif Tasks_entry == 7:
        if BossInfo_entry == 2:
            TaskProgress(3, 6, "total", 1)
    elif Tasks_entry == 8 and BossInfo_entry == 2 and indexOf_value:
        TaskProgress(3, 6, "add", 1)
    r = CustomLists.BossDetails[3][2][floor(BossInfo_entry)]
    save.dummyDamageDealt = r
    giveEXP(
        0,
        save.dummyDamageDealt
    )
    this._GeneralInfo[9] = 0
    save.NodeLength[11] = 1302
    if this._GeneralInfo[4][6] == 3:
        t = 0
        save.MonsterHP[1] = 0
        i = len(save.MonsterHP)
        while t < i:
            s = t
            t += 1
            if s > 4:
                save.MonsterHP[s] = 0
        if this._GeneralInfo[4][0] == 1:
            runLater(500, this.actor) given t:
                runLater(800, this.actor) given t:
                    this._GeneralInfo[20] = 1
                    if BossInfo_entry == 0:
                        save.DummyText3 = "Boss4A"
                    elif BossInfo_entry == 1:
                        save.DummyText3 = "Boss4B"
                    else:
                        save.DummyText3 = "Boss4C"
                    this._DummyList = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    t = 0
                    i = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while t < len(i):
                        s = i[t]
                        t += 1
                        this._DummyList.push(s)
                    t = 0
                    i = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while t < len(i):
                        s = i[t]
                        t += 1
                        this._DummyList.push(s)
                    this._DummyList3 = []
                    this._DummyList3.push("Crystal4")
                    this._DummyList3.push(1)
                    s = this._DummyList
                    s.splice(randomInt(0, len(this._DummyList)
                      - 1), 0, this._DummyList3)
                    if save.Tasks[2][1][4] > 0:
                        if save.Tasks[2][1][4] / 12 > randomFloat()
                            and save.OptionsListAccount[195] < 600:
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                        if save.Tasks[2][1][4] / 12 > randomFloat() + 0.85
                            and save.OptionsListAccount[195] < 600:
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                    if save.Tasks[2][0][4] > 0
                        and save.Tasks[2][0][4] / 25 > randomFloat():
                        this._DummyList3 = []
                        this._DummyList3.push("Key4")
                        this._DummyList3.push(1)
                        s = this._DummyList
                        s.splice(randomInt(0, len(this._DummyList)
                          - 1), 0, this._DummyList3)
                    for index in range(len(this._DummyList)):
                        save.DummyNumber = -1
                        save.dummyDisplayPopup = str(this._DummyList[index][0])
                        s = Engine.engine
                        save.DummyNumber = this._DummyList[index][1]
                        save.dummyActor = []
                        save.dummyActor.push(index)
                        save.dummyActor.push(len(this._DummyList) - 1)
                        save.dummyActor.push(11)
                        save.dummyActor.push(0)
                        if "SmithingRecipes" in save.dummyDisplayPopup:
                            save.DummyNumber2 = save.DummyNumber
                            s = Engine.engine
                            save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
                        elif "TalentBook" in save.dummyDisplayPopup:
                            save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                              + 1), len(str(save.DummyNumber))
                              + 1)
                            s = Engine.engine
                            save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                              + 1)))]
                        createRecycledActor(
                            getActorType(44), 930,
                            save.NodeY[11] - 36, 0
                        )
```

**Uses:** `ArcaneType`, `GenerateMonsterDrops`, `GetBuffBonuses`, `Talent`, `TaskProgress`, `charAt`, `giveEXP`, `indexOf`, `push`, `splice`, `substring`  
**Reads:** `BossHP`, `BossInfo`, `Breeding`, `CharacterClass`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `MonsterHP`, `NONdummies`, `NodeLength`, `NodeY`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Tasks`, `Tess`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `BossDetails[*][3][*]`

```python
if this.wrapper.enabled:
    i = save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[4]
    save.DummyList = i
    if save.DummyList[0] == 1:
        graphics.setFont(getFont(80))
        if save.BossInfo[floor(save.DummyList[6])][1] < 10000000:
            i = round(max(save.BossHP, 0))
              + ("/" + round(save.BossInfo[floor(save.DummyList[6])][1]))
        else:
            i = NotateNumber(max(save.BossHP, 0), "Whole")
              + ("/" + NotateNumber(save.BossInfo[floor(save.DummyList[6])][1], "Whole"))
        save.DummyText = i
        if save.DummyList[6] == 4:
            if save.BossInfo[4][0] == 0:
                save.DummyText = NotateNumber(max(save.BossHP, 0), "Whole")
                  + ("/" + NotateNumber(100 * save.BossInfo[4][1], "Big"))
            elif save.BossInfo[4][0] == 1:
                save.DummyText = NotateNumber(max(save.BossHP, 0), "Whole")
                  + ("/" + NotateNumber(2500 * save.BossInfo[4][1], "Big"))
            elif save.BossInfo[4][0] == 2:
                save.DummyText = NotateNumber(max(save.BossHP, 0), "Whole")
                  + ("/" + NotateNumber(1000000 * save.BossInfo[4][1], "Big"))
        if save.DummyList[6] == 5:
            save.DummyText = NotateNumber(max(save.BossHP, 0), "Big")
              + ("/" + NotateNumber(save.BossInfo[5][1], "Big"))
        graphics.drawString(
            save.DummyText,
            round(
                save.DummyList[4]
                + save.DummyList[5] / 2
                - graphics.font.getTextWidth(save.DummyText) / Engine.SCALE / 2
            ),
            save.DummyList[3] + 26
        )
        if save.DummyList[6] == 5:
            this._DummyText = "`"
            this._dummynumber = this._GeneralInfo[30]
            this._DummyList = "500 400 100 90 50 40 10 9 5 4 1".split(" ")
            this._DummyList2 = ": <: < }< / }/ } {} | {| {".split(" ")
            for index in range(11):
                while this._dummynumber >= this._DummyList[index]:
                    this._dummynumber = round(this._dummynumber
                      - this._DummyList[index])
                    this._DummyText += str(this._DummyList2[index])
            graphics.setFont(getFont(557))
            graphics.drawString(this._DummyText, 53, 57)
    if not (this._GeneralInfo[21] != 2
        or save.MenuType != 0
        and save.MenuType != 6
        or save.MenuType2 != 0):
        if save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])] >= CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]:
            graphics.setFont(getFont(33))
        else:
            graphics.setFont(getFont(74))
        save.DummyText2 = str(NotateNumber(save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])], "Big"))
        graphics.drawString(
            save.DummyText2,
            round(
                this._GeneralInfo[29]
                + (
                    167
                    - graphics.font.getTextWidth(save.DummyText2) / Engine.SCALE
                )
            ), 55
        )
        save.DummyText2 = str(round(CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]))
        graphics.drawString(
            save.DummyText2, round(this._GeneralInfo[29] + 180), 62
        )
```

**Uses:** `NotateNumber`, `drawString`, `getTextWidth`, `setFont`, `split`  
**Reads:** `BossHP`, `BossInfo`, `CurrenciesOwned`, `CustomLists`, `DummyList`, `DummyText`, `DummyText2`, `MenuType`, `MenuType2`, `PixelHelperActor`  

### _event_Boss0Death

**Inputs:** `e`

**Tables:** `BossDetails[0][2][*]`, `TalentOrder[*]`

```python
Tasks_entry = save.Tasks[1][0][6]
BossInfo_entry = save.BossInfo[0][0]
if this.wrapper.enabled
    and this._GeneralInfo[4][0] == 1
    and this._GeneralInfo[4][6] == 0
    and this._GeneralInfo[9] == 1
    and save.BossHP <= 0:
    if (save.CharacterClass == 4 or save.CharacterClass == 5)
        and GetBuffBonuses(45, 1) > 0
        and Talent(2, 47 = BOSSING VAIN) > 0
        and "Boss0" not in save.NONdummies[54]:
        e = 0
        while e < round(BossInfo_entry + 1):
            e += 1
            save.NONdummies[55] += 1
            save.NONdummies[54].push("Boss0")
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            save.dummyDisplayPopup = "PORTALS_UNLOCKED;temp"
              + round(len(save.NONdummies[54]))
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        if len(save.NONdummies[54]) > save.OptionsListAccount[158]:
            save.OptionsListAccount[158] = len(save.NONdummies[54])
    if ArcaneType("TesseractArcanist", 0, 0) == 1:
        if "0_0" not in save.Tess[0]:
            save.Tess[0].push("0_0")
    Reg_ach_add_status(18, 1)
    TaskProgress(0, 10, "Guild", 1)
    TaskProgress(0, 3, "Guild", 1)
    if not (BossInfo_entry != 1 and BossInfo_entry != 2):
        TaskProgress(0, 23, "Guild", 1)
    if Tasks_entry == 0:
        TaskProgress(0, 6, "total", 1)
    elif Tasks_entry == 1:
        TaskProgress(0, 6, "add", 1)
    elif Tasks_entry == 2:
        if this._GeneralInfo[16] == 0:
            TaskProgress(0, 6, "total", 1)
    elif Tasks_entry == 3:
        if this._GeneralInfo[17] == 0:
            TaskProgress(0, 6, "total", 1)
    elif Tasks_entry == 4:
        if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][0][6]:
            TaskProgress(0, 6, "add", 1)
    elif Tasks_entry == 5:
        if BossInfo_entry == 1:
            TaskProgress(0, 6, "total", 1)
    elif Tasks_entry == 6:
        if BossInfo_entry == 1 and this._GeneralInfo[18] == 0:
            TaskProgress(0, 6, "total", 1)
    elif Tasks_entry == 7:
        if BossInfo_entry == 1
            and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][0][6]:
            TaskProgress(0, 6, "add", 1)
    elif Tasks_entry == 8:
        if BossInfo_entry == 2:
            TaskProgress(0, 6, "total", 1)
    elif Tasks_entry == 9 and BossInfo_entry == 2 and this._GeneralInfo[27] != 1:
        TaskProgress(0, 6, "total", 1)
    if save.Tasks[1][0][3] == 7 and "Blank" == save.EquipmentOrder[0][1]:
        TaskProgress(0, 3, "add", 1)
    if save.QuestComplete.Scripticus11 == 0:
        save.QuestStatus.Scripticus11[0] = 1
    if save.QuestComplete.Tiki_Chief4 == 0:
        if this._BossKillTimer < 30:
            save.QuestStatus.Tiki_Chief4[1] = 1
        save.QuestStatus.Tiki_Chief4[0] += 1
    if this._BossKillTimer < 20:
        ProgressStarsign(8, 100)
    temp = CustomLists.BossDetails[0][2][floor(BossInfo_entry)]
    save.dummyDamageDealt = temp
    giveEXP(
        0,
        save.dummyDamageDealt
    )
    e = CustomMaps.GrassBossLimbs
    e = keys(e)
    s = len(e)
    r = 0
    while r < s:
        temp = e[r++]
        this._LimbT2XY[str(temp)][4] = 0
    this._GeneralInfo[9] = 0
    if this._GeneralInfo[4][6] == 0:
        save.MonsterHP[2] = 0
        save.MonsterHP[1] = 0
        runLater(3000, this.actor):
            pass
        save.NodeLength[5] = 1020
        e = CustomMaps.GrassBossLimbs
        e = keys(e)
        s = len(e)
        r = 0
        while r < s:
            temp = e[r++]
            spinImageTo(this._UIinventory3[4][str(temp)], 0, 0.5, Easing.linear)
            moveImageTo(this._UIinventory3[4][str(temp)], this._LimbXY[str(temp)][0], this._LimbXY[str(temp)][1], 0.5, Easing.linear)
            fadeImageTo(this._UIinventory3[4][str(temp)], 1, 0.3, Easing.quadIn)
        if this._GeneralInfo[4][0] == 1:
            runLater(500, this.actor) given e:
                runLater(700, this.actor):
                    PlaySound("aBigRocks")
                fadeImageTo(this._UIinventory3[4].gem, 0, 0.1, Easing.quadIn)
                e = CustomMaps.GrassBossLimbs
                e = keys(e)
                s = len(e)
                r = 0
                while r < s:
                    temp = [e[r++]]
                    this._LimbT2XY[str(temp[0])][4] = 0
                    if "head" != temp[0]:
                        moveImageTo(this._UIinventory3[4][str(temp[0])], this._LimbXY[str(temp[0])][0]
                          + randomInt(-25, 25), this._LimbXY[str(temp[0])][1]
                          + (randomInt(300, 400)
                          + (540 - this._LimbXY[str(temp[0])][1])), 2, Easing.quadIn)
                    runLater(1700, this.actor) with e = temp:
                        fadeImageTo(this._UIinventory3[4][str(e[0])], 0, 0.5, Easing.linear)
                    if "torso1" == temp[0]:
                        this._LimbXY[str(temp[0])][0] += 18
                    if "lh2" == temp[0]:
                        this._LimbXY[str(temp[0])][0] += -15
                    this._dummynumber = CustomMaps.GrassBossLimbs[str(temp[0])][7]
                    spinImageTo(this._UIinventory3[4][str(temp[0])], randomInt(-30, 30), 1.5, Easing.quadIn)
                    if "torso1" == temp[0]:
                        spinImageTo(this._UIinventory3[4][str(temp[0])], -25, 1.5, Easing.expoIn)
                    moveImageTo(this._UIinventory3[4][str(temp[0])], this._LimbXY[str(temp[0])][0], this._dummynumber, 0.8, Easing.expoIn)
                    runLater(850, this.actor) with e = temp given n:
                        n = CustomMaps.GrassBossLimbs
                        this._dummynumber = n[str(e[0])][7]
                        if "head" != e[0]:
                            n = this._dummynumber
                            this._dummynumber = n - (45 * randomFloatBetween(0.7, 1.2))
                        else:
                            this._dummynumber -= 87
                        moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0], this._dummynumber, 0.31, Easing.expoOut)
                        runLater(310, this.actor) with e = e given n:
                            n = CustomMaps.GrassBossLimbs
                            this._dummynumber = n[str(e[0])][7]
                            moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0], this._dummynumber, 0.25, Easing.quadIn)
                            runLater(250, this.actor) with e = e given n:
                                n = CustomMaps.GrassBossLimbs
                                this._dummynumber = n[str(e[0])][7]
                                moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0], this._dummynumber
                                  - randomInt(15, 25), 0.15, Easing.expoOut)
                                runLater(150, this.actor) with e = e given n:
                                    this._dummynumber = CustomMaps.GrassBossLimbs[str(e[0])][7]
                                    moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0], this._dummynumber, 0.15, Easing.quadIn)
                runLater(2000, this.actor) given e:
                    this._GeneralInfo[20] = 1
                    if BossInfo_entry == 0:
                        save.DummyText3 = "wolfA"
                    elif BossInfo_entry == 1:
                        save.DummyText3 = "wolfB"
                        steamachieve(36, 1)
                    else:
                        save.DummyText3 = "wolfC"
                    this._DummyList = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    e = 0
                    t = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while e < len(t):
                        s = t[e]
                        e += 1
                        this._DummyList.push(s)
                    e = 0
                    t = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while e < len(t):
                        s = t[e]
                        e += 1
                        this._DummyList.push(s)
                    this._DummyList3 = []
                    this._DummyList3.push("Crystal1")
                    this._DummyList3.push(1)
                    s = this._DummyList
                    s.splice(randomInt(0, len(this._DummyList)
                      - 1), 0, this._DummyList3)
                    if save.Tasks[2][1][4] > 0:
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat():
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat() + 0.85:
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                    if save.Tasks[2][0][4] > 0
                        and save.Tasks[2][0][4] / 25 > randomFloat():
                        this._DummyList3 = []
                        this._DummyList3.push("Key1")
                        this._DummyList3.push(1)
                        s = this._DummyList
                        s.splice(randomInt(0, len(this._DummyList)
                          - 1), 0, this._DummyList3)
                    for index in range(len(this._DummyList)):
                        save.DummyNumber = -1
                        save.dummyDisplayPopup = str(this._DummyList[index][0])
                        s = Engine.engine
                        save.DummyNumber = this._DummyList[index][1]
                        save.dummyActor = []
                        save.dummyActor.push(index)
                        save.dummyActor.push(len(this._DummyList) - 1)
                        save.dummyActor.push(5)
                        save.dummyActor.push(0)
                        if "SmithingRecipes" in save.dummyDisplayPopup:
                            save.DummyNumber2 = save.DummyNumber
                            s = Engine.engine
                            save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
                        elif "TalentBook" in save.dummyDisplayPopup:
                            save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                              + 1), len(str(save.DummyNumber))
                              + 1)
                            s = Engine.engine
                            save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                              + 1)))]
                        createRecycledActor(
                            getActorType(44), 827,
                            save.NodeY[5] - 36, 0
                        )
```

**Uses:** `ArcaneType`, `GenerateMonsterDrops`, `GetBuffBonuses`, `PlaySound`, `ProgressStarsign`, `Reg_ach_add_status`, `Talent`, `TaskProgress`, `charAt`, `giveEXP`, `indexOf`, `push`, `splice`, `steamachieve`, `substring`  
**Reads:** `BossHP`, `BossInfo`, `CharacterClass`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber2`, `DummyText`, `DummyText3`, `EquipmentOrder`, `GetPlayersUsernames`, `MonsterHP`, `NONdummies`, `NodeLength`, `NodeY`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Tasks`, `Tess`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_Boss1Death

**Inputs:** `e`

**Tables:** `BossDetails[1][2][*]`, `TalentOrder[*]`

```python
Tasks_entry = save.Tasks[1][1][6]
BossInfo_entry = save.BossInfo[1][0]
if this.wrapper.enabled
    and this._GeneralInfo[4][0] == 1
    and this._GeneralInfo[4][6] == 1
    and this._GeneralInfo[9] == 1
    and save.BossHP <= 0:
    if (save.CharacterClass == 4 or save.CharacterClass == 5)
        and GetBuffBonuses(45, 1) > 0
        and Talent(2, 47 = BOSSING VAIN) > 0
        and "Boss1" not in save.NONdummies[54]:
        e = 0
        while e < round(BossInfo_entry + 1):
            save.NONdummies[55] += 1
            save.NONdummies[54].push("Boss1")
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            r = Engine.engine
            save.dummyDisplayPopup = "PORTALS_UNLOCKED;temp"
              + round(len(save.NONdummies[54]))
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        if len(save.NONdummies[54]) > save.OptionsListAccount[158]:
            save.OptionsListAccount[158] = len(save.NONdummies[54])
    if ArcaneType("TesseractArcanist", 0, 0) == 1:
        if "50_0" not in save.Tess[0]:
            save.Tess[0].push("50_0")
    Reg_ach_add_status(87, 1)
    TaskProgress(0, 10, "Guild", 1)
    TaskProgress(0, 3, "Guild", 1)
    if not (BossInfo_entry != 1 and BossInfo_entry != 2):
        TaskProgress(0, 23, "Guild", 1)
    if BossInfo_entry == 1
        and 1000 - this._BossKillTimer > save.OptionsListAccount[207]:
        save.OptionsListAccount[207] = 1000 - this._BossKillTimer
    if Tasks_entry == 0:
        TaskProgress(1, 6, "total", 1)
    elif Tasks_entry == 1:
        TaskProgress(1, 6, "add", 1)
    elif Tasks_entry == 2:
        if this._GeneralInfo[22] == 0:
            TaskProgress(1, 6, "total", 1)
    elif Tasks_entry == 3:
        if this._BossKillTimer < 120:
            TaskProgress(1, 6, "add", 1)
    elif Tasks_entry == 4:
        if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][1][6]:
            TaskProgress(1, 6, "add", 1)
    elif Tasks_entry == 6:
        if this._GeneralInfo[22] == 0 and BossInfo_entry == 1:
            TaskProgress(1, 6, "total", 1)
    elif Tasks_entry == 7:
        if BossInfo_entry == 2:
            TaskProgress(1, 6, "total", 1)
    elif Tasks_entry == 8:
        if this._BossKillTimer < 120 and BossInfo_entry == 2:
            TaskProgress(1, 6, "total", 1)
    elif Tasks_entry == 9 and BossInfo_entry == 2 and this._GeneralInfo[18] == 0:
        TaskProgress(1, 6, "total", 1)
    if save.QuestComplete.Cowbo_Jones14 == 0:
        save.QuestStatus.Cowbo_Jones14[0] += 1
    save.dummyDamageDealt = CustomLists.BossDetails[1][2][floor(BossInfo_entry)]
    giveEXP(
        0,
        save.dummyDamageDealt
    )
    e = CustomMaps.DesertBossLimbs
    e = len(e)
    s = 0
    while s < e:
        s += 1
    if save.CharacterClass < 5:
        ProgressStarsign(17, 100)
    this._GeneralInfo[9] = 0
    e = 0
    save.MonsterHP[1] = 0
    while e < 6:
        r = [e++]
        runLater(1000 * (0.01 + 0.45 * r[0]), this.actor) with e = r given n:
            spinImageTo(this._UIinventory3[4].head, 16
              - 2 * e[0], 0.22, Easing.quadInOut)
            runLater(10, this.actor):
                spinImageTo(this._UIinventory3[4].t1, 31, 0.22, Easing.quadInOut)
            runLater(90, this.actor):
                spinImageTo(this._UIinventory3[4].t2, 44, 0.22, Easing.quadInOut)
            runLater(170, this.actor):
                spinImageTo(this._UIinventory3[4].t3, 57, 0.22, Easing.quadInOut)
            runLater(250, this.actor):
                spinImageTo(this._UIinventory3[4].t4, 70, 0.22, Easing.quadInOut)
            runLater(330, this.actor):
                spinImageTo(this._UIinventory3[4].t5, 83, 0.22, Easing.quadInOut)
            runLater(220, this.actor) with e = e:
                spinImageTo(this._UIinventory3[4].head, 2
                  * e[0] - 16, 0.22, Easing.quadInOut)
                if e[0] == 5:
                    setFilterForImage(
                        this._UIinventory3[4].head,
                        createGrayscaleFilter()
                    )
                runLater(10, this.actor):
                    spinImageTo(this._UIinventory3[4].t1, -31, 0.22, Easing.quadInOut)
                runLater(90, this.actor):
                    spinImageTo(this._UIinventory3[4].t2, -44, 0.22, Easing.quadInOut)
                runLater(170, this.actor):
                    spinImageTo(this._UIinventory3[4].t3, -57, 0.22, Easing.quadInOut)
                runLater(250, this.actor):
                    spinImageTo(this._UIinventory3[4].t4, -70, 0.22, Easing.quadInOut)
                runLater(330, this.actor):
                    spinImageTo(this._UIinventory3[4].t5, -83, 0.22, Easing.quadInOut)
    runLater(10, this.actor):
        setFilterForImage(
            this._UIinventory3[4].t5,
            createGrayscaleFilter()
        )
    runLater(550, this.actor):
        setFilterForImage(
            this._UIinventory3[4].t4,
            createGrayscaleFilter()
        )
    runLater(1090, this.actor):
        setFilterForImage(
            this._UIinventory3[4].t3,
            createGrayscaleFilter()
        )
    runLater(1630.0000000000002, this.actor):
        setFilterForImage(
            this._UIinventory3[4].t2,
            createGrayscaleFilter()
        )
    runLater(2170, this.actor):
        setFilterForImage(
            this._UIinventory3[4].t1,
            createGrayscaleFilter()
        )
    runLater(2260, this.actor):
        setFilterForImage(
            this._UIinventory3[4].torso,
            createGrayscaleFilter()
        )
    runLater(2100, this.actor):
        setFilterForImage(
            this._UIinventory3[4].ll1,
            createGrayscaleFilter()
        )
    runLater(600, this.actor):
        setFilterForImage(
            this._UIinventory3[4].ll2,
            createGrayscaleFilter()
        )
    runLater(900, this.actor):
        setFilterForImage(
            this._UIinventory3[4].ll3,
            createGrayscaleFilter()
        )
    runLater(1800, this.actor):
        setFilterForImage(
            this._UIinventory3[4].rl1,
            createGrayscaleFilter()
        )
    runLater(1300, this.actor):
        setFilterForImage(
            this._UIinventory3[4].rl2,
            createGrayscaleFilter()
        )
    runLater(1550, this.actor):
        setFilterForImage(
            this._UIinventory3[4].rl3,
            createGrayscaleFilter()
        )
    if this._GeneralInfo[4][0] == 1:
        runLater(500, this.actor) given e:
            e = CustomMaps.DesertBossLimbs
            e = len(e)
            t = 0
            while t < e:
                t += 1
            runLater(1000, this.actor) given e:
                this._GeneralInfo[20] = 1
                if BossInfo_entry == 0:
                    save.DummyText3 = "Boss2A"
                elif BossInfo_entry == 1:
                    save.DummyText3 = "Boss2B"
                    steamachieve(37, 1)
                    if FirebaseStorage.isElectron() == 1:
                        FirebaseStorage.areaCheck("Achieve37")
                else:
                    save.DummyText3 = "Boss2C"
                this._DummyList = GenerateMonsterDrops(
                    1,
                    str(save.DummyText3)
                )
                e = 0
                t = GenerateMonsterDrops(
                    1,
                    str(save.DummyText3)
                )
                while e < len(t):
                    s = t[e]
                    e += 1
                    this._DummyList.push(s)
                e = 0
                t = GenerateMonsterDrops(
                    1,
                    str(save.DummyText3)
                )
                while e < len(t):
                    s = t[e]
                    e += 1
                    this._DummyList.push(s)
                this._DummyList3 = []
                this._DummyList3.push("Crystal2")
                this._DummyList3.push(1)
                r = this._DummyList
                r.splice(randomInt(0, len(this._DummyList) - 1), 0, this._DummyList3)
                if save.Tasks[2][1][4] > 0:
                    if save.Tasks[2][1][4] / 12 > randomFloat()
                        and save.OptionsListAccount[195] < 600:
                        this._DummyList3 = []
                        this._DummyList3.push("PremiumGem")
                        this._DummyList3.push(1)
                        r = this._DummyList
                        r.splice(randomInt(0, len(this._DummyList)
                          - 1), 0, this._DummyList3)
                    if save.Tasks[2][1][4] / 12 > randomFloat() + 0.85
                        and save.OptionsListAccount[195] < 600:
                        this._DummyList3 = []
                        this._DummyList3.push("PremiumGem")
                        this._DummyList3.push(1)
                        r = this._DummyList
                        r.splice(randomInt(0, len(this._DummyList)
                          - 1), 0, this._DummyList3)
                if save.Tasks[2][0][4] > 0 and save.Tasks[2][0][4] / 25 > randomFloat():
                    this._DummyList3 = []
                    this._DummyList3.push("Key2")
                    this._DummyList3.push(1)
                    r = this._DummyList
                    r.splice(randomInt(0, len(this._DummyList)
                      - 1), 0, this._DummyList3)
                for s in range(len(this._DummyList)):
                    save.DummyNumber = -1
                    save.dummyDisplayPopup = str(this._DummyList[s][0])
                    r = Engine.engine
                    save.DummyNumber = this._DummyList[s][1]
                    save.dummyActor = []
                    save.dummyActor.push(floor(s / 3))
                    save.dummyActor.push(ceil((len(this._DummyList) - 1 + s % 3) / 3))
                    if s % 3 == 0:
                        save.dummyActor.push(13)
                    elif s % 3 == 1:
                        save.dummyActor.push(12)
                    else:
                        save.dummyActor.push(14)
                    save.dummyActor.push(0)
                    if "SmithingRecipes" in save.dummyDisplayPopup:
                        save.DummyNumber2 = save.DummyNumber
                        r = Engine.engine
                        save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
                    elif "TalentBook" in save.dummyDisplayPopup:
                        save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                          + 1), len(str(save.DummyNumber))
                          + 1)
                        r = Engine.engine
                        save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                          + 1)))]
                    if s % 3 == 0:
                        createRecycledActor(
                            getActorType(44), 629,
                            save.NodeY[13] - 36, 0
                        )
                    elif s % 3 == 1:
                        createRecycledActor(
                            getActorType(44), 798,
                            save.NodeY[12] - 36, 0
                        )
                    else:
                        createRecycledActor(
                            getActorType(44), 971,
                            save.NodeY[14] - 36, 0
                        )
```

**Uses:** `ArcaneType`, `GenerateMonsterDrops`, `GetBuffBonuses`, `ProgressStarsign`, `Reg_ach_add_status`, `Talent`, `TaskProgress`, `charAt`, `giveEXP`, `indexOf`, `push`, `splice`, `steamachieve`, `substring`  
**Reads:** `BossHP`, `BossInfo`, `CharacterClass`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber2`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `MonsterHP`, `NONdummies`, `NodeY`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Tasks`, `Tess`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_Boss2Death

**Inputs:** `e`

**Tables:** `BossDetails[2][2][*]`, `TalentOrder[*]`

```python
Tasks_entry = save.Tasks[1][2][6]
BossInfo_entry = save.BossInfo[2][0]
if this.wrapper.enabled
    and this._GeneralInfo[4][0] == 1
    and this._GeneralInfo[4][6] == 2
    and this._GeneralInfo[9] == 1
    and save.BossHP <= 0:
    if (save.CharacterClass == 4 or save.CharacterClass == 5)
        and GetBuffBonuses(45, 1) > 0
        and Talent(2, 47 = BOSSING VAIN) > 0
        and "Boss2" not in save.NONdummies[54]:
        e = 0
        while e < round(BossInfo_entry + 1):
            save.NONdummies[55] += 1
            save.NONdummies[54].push("Boss2")
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            r = Engine.engine
            save.dummyDisplayPopup = "PORTALS_UNLOCKED;temp"
              + round(len(save.NONdummies[54]))
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        if len(save.NONdummies[54]) > save.OptionsListAccount[158]:
            save.OptionsListAccount[158] = len(save.NONdummies[54])
    if ArcaneType("TesseractArcanist", 0, 0) == 1:
        if "100_0" not in save.Tess[0]:
            save.Tess[0].push("100_0")
    TaskProgress(0, 10, "Guild", 1)
    TaskProgress(0, 3, "Guild", 1)
    if not (BossInfo_entry != 1 and BossInfo_entry != 2):
        TaskProgress(0, 23, "Guild", 1)
        if save.QuestComplete.Nebulyte2 == 0:
            save.QuestStatus.Nebulyte2[0] += 1
    if Tasks_entry == 0:
        TaskProgress(2, 6, "total", 1)
    elif Tasks_entry == 1:
        TaskProgress(2, 6, "add", 1)
    elif Tasks_entry == 2:
        if this._GeneralInfo[25] == 0:
            TaskProgress(2, 6, "total", 1)
    elif Tasks_entry == 3:
        if this._GeneralInfo[26] < 2:
            TaskProgress(2, 6, "total", 1)
    elif Tasks_entry == 4:
        if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][2][6]:
            TaskProgress(2, 6, "add", 1)
    elif Tasks_entry == 5:
        if BossInfo_entry == 1:
            TaskProgress(2, 6, "add", 1)
    elif Tasks_entry == 6:
        if this._GeneralInfo[22] == 0 and BossInfo_entry == 1:
            TaskProgress(2, 6, "total", 1)
    elif Tasks_entry == 7:
        if BossInfo_entry == 2:
            TaskProgress(2, 6, "total", 1)
    elif Tasks_entry == 8:
        if BossInfo_entry == 2 and this._GeneralInfo[26] < 3:
            TaskProgress(2, 6, "total", 1)
    elif Tasks_entry == 9
        and BossInfo_entry == 2
        and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.Tasks[0][2][6]:
        TaskProgress(2, 6, "add", 1)
    temp = CustomLists.BossDetails[2][2][floor(BossInfo_entry)]
    save.dummyDamageDealt = temp
    giveEXP(
        0,
        save.dummyDamageDealt
    )
    e = CustomMaps.SnowBossLimbs
    e = keys(e)
    s = len(e)
    r = 0
    while r < s:
        temp = e[r++]
        this._LimbT2XY[str(temp)][4] = 0
    this._GeneralInfo[9] = 0
    if this._GeneralInfo[4][6] == 2:
        if save.QuestComplete.Hoggindaz9 == 0:
            save.QuestStatus.Hoggindaz9[0] += 1
        save.MonsterHP[4] = 0
        save.MonsterHP[3] = 0
        save.MonsterHP[2] = 0
        e = 0
        save.MonsterHP[1] = 0
        while e < len(save.MonsterHP):
            r = e
            e += 1
            if r > 4:
                save.MonsterHP[r] = 0
        runLater(3000, this.actor):
            pass
        e = CustomMaps.SnowBossLimbs
        e = keys(e)
        s = len(e)
        r = 0
        while r < s:
            temp = e[r++]
            spinImageTo(this._UIinventory3[4][str(temp)], 0, 0.5, Easing.linear)
            moveImageTo(this._UIinventory3[4][str(temp)], this._LimbXY[str(temp)][0], this._LimbXY[str(temp)][1], 0.5, Easing.linear)
            fadeImageTo(this._UIinventory3[4][str(temp)], 1, 0.3, Easing.quadIn)
        if this._GeneralInfo[4][0] == 1:
            spinImageTo(this._UIinventory3[4].headB, 55, 1.2, Easing.elasticOut)
            runLater(500, this.actor) given e:
                runLater(700, this.actor):
                    pass
                fadeImageTo(this._UIinventory3[4].headD, 0, 0.1, Easing.quadIn)
                e = CustomMaps.SnowBossLimbs
                e = keys(e)
                s = len(e)
                r = 0
                while r < s:
                    temp = [e[r++]]
                    this._LimbT2XY[str(temp[0])][4] = 0
                    this._dummynumber = 713
                      - (this._UIinventory3[4][str(temp[0])].get_height()
                      / Engine.SCALE)
                    if "headB" != temp[0]:
                        moveImageTo(this._UIinventory3[4][str(temp[0])], this._LimbXY[str(temp[0])][0]
                          + randomInt(-25, 25), this._dummynumber, 1.8, Easing.expoIn)
                    runLater(2500, this.actor) with e = temp:
                        fadeImageTo(this._UIinventory3[4][str(e[0])], 0, 2.5, Easing.quadIn)
                    this._dummynumber = 700
                      - (this._UIinventory3[4][str(temp[0])].get_height()
                      / Engine.SCALE)
                    runLater(700, this.actor) with e = temp:
                        if "headB" != e[0]
                            and "headA" != e[0]
                            and "headB" != e[0]
                            and "headC" != e[0]:
                            spinImageTo(this._UIinventory3[4][str(e[0])], 25
                              * pow(-1, randomInt(1, 2)), 1.5, Easing.expoIn)
                    runLater(10, this.actor) with e = temp given n:
                        this._dummynumber = 700
                          - (this._UIinventory3[4][str(e[0])].get_height()
                          / Engine.SCALE)
                        if "headB" == e[0]:
                            moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0], this._dummynumber
                              + 400, 1.4, Easing.expoIn)
                    runLater(1850, this.actor) with e = temp given n:
                        n = this._UIinventory3[4][str(e[0])].get_height() / Engine.SCALE
                        this._dummynumber = 700 - n
                        this._dummynumber = if "headA" != e[0] and "headB" != e[0] and "headC" != e[0] then this._dummynumber
                          - 20 else if "saddle" == e[0] or "tail" == e[0] then this._dummynumber
                          - -50 else this._dummynumber
                          - 5
                        if "headB" != e[0]:
                            moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0], this._dummynumber, 1.1, Easing.expoOut)
                        if not ("headA" != e[0]
                            and "headB" != e[0]
                            and "headC" != e[0]
                            or "headB" == e[0]):
                            spinImageTo(this._UIinventory3[4][str(e[0])], 500, 2.5, Easing.linear)
                        runLater(250, this.actor) with e = e given n:
                            n = this._UIinventory3[4][str(e[0])].get_height()
                              / Engine.SCALE
                            this._dummynumber = 740 - n
                            if "headB" != e[0]:
                                if not ("saddle" != e[0] and "tail" != e[0]):
                                    this._dummynumber = 860
                                      - (this._UIinventory3[4][str(e[0])].get_height()
                                      / Engine.SCALE)
                                moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0], this._dummynumber, 0.55, Easing.quadIn)
                            if not ("headA" != e[0]
                                and "headB" != e[0]
                                and "headC" != e[0]):
                                runLater(200, this.actor):
                                    pass
                                n = "headB" != e[0]
                                this._dummynumber = 750
                                  - (this._UIinventory3[4][str(e[0])].get_height()
                                  / Engine.SCALE)
                                runLater(100, this.actor) with e = e given ("headB" != e[0]):
                                    this._dummynumber = 750
                                      - (this._UIinventory3[4][str(e[0])].get_height()
                                      / Engine.SCALE)
                                    if "headB" != e[0]:
                                        moveImageTo(this._UIinventory3[4][str(e[0])], this._LimbXY[str(e[0])][0]
                                          + randomInt(120, 150), this._dummynumber
                                          + 400, 2, Easing.quadIn)
                runLater(1000, this.actor) given e:
                    this._GeneralInfo[20] = 1
                    if BossInfo_entry == 0:
                        save.DummyText3 = "Boss3A"
                    elif BossInfo_entry == 1:
                        save.DummyText3 = "Boss3B"
                        if save.QuestComplete.Bill_Brr7 == 0:
                            save.QuestStatus.Bill_Brr7[0] += 1
                    else:
                        save.DummyText3 = "Boss3C"
                    this._DummyList = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    e = 0
                    t = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while e < len(t):
                        s = t[e]
                        e += 1
                        this._DummyList.push(s)
                    e = 0
                    t = GenerateMonsterDrops(
                        1,
                        str(save.DummyText3)
                    )
                    while e < len(t):
                        s = t[e]
                        e += 1
                        this._DummyList.push(s)
                    this._DummyList3 = []
                    this._DummyList3.push("Crystal3")
                    this._DummyList3.push(1)
                    s = this._DummyList
                    s.splice(randomInt(0, len(this._DummyList)
                      - 1), 0, this._DummyList3)
                    if save.Tasks[2][1][4] > 0:
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat():
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                        if save.OptionsListAccount[195] < 600
                            and save.Tasks[2][1][4] / 12 > randomFloat() + 0.85:
                            this._DummyList3 = []
                            this._DummyList3.push("PremiumGem")
                            this._DummyList3.push(1)
                            s = this._DummyList
                            s.splice(randomInt(0, len(this._DummyList)
                              - 1), 0, this._DummyList3)
                    if save.Tasks[2][0][4] > 0
                        and save.Tasks[2][0][4] / 25 > randomFloat():
                        this._DummyList3 = []
                        this._DummyList3.push("Key3")
                        this._DummyList3.push(1)
                        s = this._DummyList
                        s.splice(randomInt(0, len(this._DummyList)
                          - 1), 0, this._DummyList3)
                    for index in range(len(this._DummyList)):
                        save.DummyNumber = -1
                        save.dummyDisplayPopup = str(this._DummyList[index][0])
                        s = Engine.engine
                        save.DummyNumber = this._DummyList[index][1]
                        save.dummyActor = []
                        save.dummyActor.push(index)
                        save.dummyActor.push(len(this._DummyList) - 1)
                        save.dummyActor.push(3)
                        save.dummyActor.push(0)
                        if "SmithingRecipes" in save.dummyDisplayPopup:
                            save.DummyNumber2 = save.DummyNumber
                            s = Engine.engine
                            save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
                        elif "TalentBook" in save.dummyDisplayPopup:
                            save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                              + 1), len(str(save.DummyNumber))
                              + 1)
                            s = Engine.engine
                            save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                              + 1)))]
                        createRecycledActor(
                            getActorType(44), 400,
                            save.NodeY[3] - 36, 0
                        )
```

**Uses:** `ArcaneType`, `GenerateMonsterDrops`, `GetBuffBonuses`, `Talent`, `TaskProgress`, `charAt`, `get_height`, `giveEXP`, `indexOf`, `push`, `splice`, `substring`  
**Reads:** `BossHP`, `BossInfo`, `CharacterClass`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber2`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `MonsterHP`, `NONdummies`, `NodeY`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Tasks`, `Tess`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### _event_BossDoor

**Inputs:** `e`

**Tables:** `BossDetails[*][3][*]`

```python
BossInfo_entry = save.BossInfo[floor(this._GeneralInfo[4][6])][0]
if this.wrapper.enabled:
    if save.MenuType == 0 and save.MenuType2 == 16 and this._UIinventoryOn3[5] == 0:
        attachImageToActor(this._UIinventory3[5], this.actor, floor(this._GeneralInfo[12][0]), floor(this._GeneralInfo[12][1]), 1)
        this._UIinventoryOn3[5] = 1
        attachImageToActor(this._UIinventory3[6], this.actor, floor(this._GeneralInfo[12][0]
          + 12), floor(this._GeneralInfo[12][1]
          + 34), 1)
        this._UIinventoryOn3[6] = 1
        attachImageToActor(this._UIinventory3[7], this.actor, floor(this._GeneralInfo[12][0]
          + 15), floor(this._GeneralInfo[12][1]
          + 89), 1)
        this._UIinventoryOn3[7] = 1
        attachImageToActor(this._UIinventory3[8], this.actor, floor(this._GeneralInfo[12][0]
          + 124), floor(this._GeneralInfo[12][1]
          + 90), 1)
        this._UIinventoryOn3[8] = 1
        attachImageToActor(this._UIinventory3[9], this.actor, floor(this._GeneralInfo[12][0]), floor(this._GeneralInfo[12][1]), 1)
        this._UIinventoryOn3[9] = 1
        if save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])] < CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(BossInfo_entry)]:
            setFilterForImage(
                this._UIinventory3[8],
                createSaturationFilter(0)
            )
        else:
            clearFiltersForImage(this._UIinventory3[8])
    elif save.MenuType == 0 and save.MenuType2 == 16 and this._UIinventoryOn3[5] == 1:
        if BossInfo_entry != this._GeneralInfo[11]:
            if this._UIinventoryOn3[6] == 1:
                removeImage(this._UIinventory3[6])
            this._UIinventory3[6] = addImgInst("Bdiff"
              + round(BossInfo_entry + 1)
              + ".png")
            attachImageToActor(this._UIinventory3[6], this.actor, floor(this._GeneralInfo[12][0]
              + 12), floor(this._GeneralInfo[12][1]
              + 34), 1)
            this._GeneralInfo[11] = BossInfo_entry
            if save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])] < CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(BossInfo_entry)]:
                setFilterForImage(
                    this._UIinventory3[8],
                    createSaturationFilter(0)
                )
            else:
                clearFiltersForImage(this._UIinventory3[8])
    elif save.MenuType2 != 16 and this._UIinventoryOn3[5] == 1:
        removeImage(this._UIinventory3[5])
        this._UIinventoryOn3[5] = 0
        if this._UIinventoryOn3[6] == 1:
            removeImage(this._UIinventory3[6])
            this._UIinventoryOn3[6] = 0
        if this._UIinventoryOn3[7] == 1:
            removeImage(this._UIinventory3[7])
            this._UIinventoryOn3[7] = 0
        if this._UIinventoryOn3[8] == 1:
            removeImage(this._UIinventory3[8])
            this._UIinventoryOn3[8] = 0
        if this._UIinventoryOn3[9] == 1:
            removeImage(this._UIinventory3[9])
            this._UIinventoryOn3[9] = 0
```

**Uses:** `addImgInst`  
**Reads:** `BossInfo`, `CurrenciesOwned`, `CustomLists`, `MenuType`, `MenuType2`  

### _event_BossDoor2

**Tables:** `BossDetails[*][0][*]`, `BossDetails[*][1][*]`, `BossDetails[*][3][*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 0
        and save.MenuType2 == 16
        and this._UIinventoryOn3[5] == 1
        and isTransitioning() != 1:
        if getMouseY() > this._GeneralInfo[12][1] + 16
            and getMouseY() < this._GeneralInfo[12][1] + 75:
            if getMouseX() > this._GeneralInfo[12][0] + -14
                and getMouseX() < this._GeneralInfo[12][0] + 59:
                save.BossInfo[floor(this._GeneralInfo[4][6])][0] = round(max(save.BossInfo[floor(this._GeneralInfo[4][6])][0]
                  - 1, 0))
                save.BossInfo[floor(this._GeneralInfo[4][6])][1] = CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][0][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
                save.BossInfo[floor(this._GeneralInfo[4][6])][2] = CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][1][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
            elif getMouseX() > this._GeneralInfo[12][0] + 141
                and getMouseX() < this._GeneralInfo[12][0] + 214
                and (this._GeneralInfo[4][6] in (0, 1, 2, 3, 4))
                and save.BossInfo[floor(this._GeneralInfo[4][6])][0] < 2:
                save.BossInfo[floor(this._GeneralInfo[4][6])][0] = round(min(save.BossInfo[floor(this._GeneralInfo[4][6])][0]
                  + 1, 2))
                save.BossInfo[floor(this._GeneralInfo[4][6])][1] = CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][0][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
                save.BossInfo[floor(this._GeneralInfo[4][6])][2] = CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][1][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
        elif getMouseY() > this._GeneralInfo[12][1] + 78
            and getMouseY() < this._GeneralInfo[12][1] + 130
            and getMouseX() > this._GeneralInfo[12][0] + 109
            and getMouseX() < this._GeneralInfo[12][0] + 205
            and save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])] >= CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
            and isTransitioning() != 1
            and Windwalker("CompassTempest", 0, 0) == 0:
            save.BossInfo[floor(this._GeneralInfo[4][6])][1] = CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][0][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
            save.BossInfo[floor(this._GeneralInfo[4][6])][2] = CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][1][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
            save.OptionsListAccount[195] += 4
            save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])] -= CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
            if this._GeneralInfo[4][6] == 0:
                e = GameModel.get().scenes[30].getID()
                t = 0
                i = 0
                n = 0
                if null == n:
                    n = 0
                if null == i:
                    i = 0
                if null == t:
                    t = 0
                s = createFadeOut(1.5, t << 16 | i << 8 | n)
            else:
                e = if this._GeneralInfo[4][6] == 1
                    then GameModel.get().scenes[49].getID() else if this._GeneralInfo[4][6] == 2
                    then GameModel.get().scenes[75].getID() else if this._GeneralInfo[4][6] == 3
                    then GameModel.get().scenes[94].getID() else if this._GeneralInfo[4][6] == 4
                    then GameModel.get().scenes[112].getID()
                    else GameModel.get().scenes[3].getID()
                n = 0
                i = 0
                t = 0
                if null == i:
                    i = 0
                if null == t:
                    t = 0
                s = createFadeOut(1.5, t << 16 | i << 8 | n)
            n = 0
            i = 0
            t = 0
            if null == i:
                i = 0
            if null == t:
                t = 0
            switchScene(
                e, s,
                createFadeIn(0.7, t << 16 | i << 8 | n)
            )
    if not (IsXYmouseWithinBounds(0, 960, 33, 89) != 1
        or "BOSS" not in getCurrentSceneName()
        and "boss" not in getCurrentSceneName()):
        save.OptionsListAccount[195] += 1
        if this._GeneralInfo[21] == 2
            and (save.MenuType == 0 or save.MenuType == 6)
            and save.MenuType2 == 0
            and save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])] >= CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
            and this._GeneralInfo[23] == 0
            and IsXYmouseWithinBounds(141 + this._GeneralInfo[29], 286 + this._GeneralInfo[29], 33, 89) == 1:
            this._GeneralInfo[23] = 1
            save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])] -= CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
            n = 0
            i = 0
            t = 0
            if null == i:
                i = 0
            if null == t:
                t = 0
            e = createFadeOut(0.4, t << 16 | i << 8 | n)
            n = 0
            i = 0
            t = 0
            if null == i:
                i = 0
            if null == t:
                t = 0
            reloadCurrentScene(
                e,
                createFadeIn(0.5, t << 16 | i << 8 | n)
            )
        save.OptionsListAccount[195] += 1
```

**Uses:** `IsXYmouseWithinBounds`, `Windwalker`, `getID`  
**Reads:** `BossInfo`, `CurrenciesOwned`, `CustomLists`, `MenuType`, `MenuType2`, `OptionsListAccount`  

### _event_GrassActions

**Inputs:** `e`

**Tables:** `BossAttackSequences[0]`, `BossAttackSequences[0][3][*]`, `BossAttackSequences[0][4][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
BossAttackSequences_entry = CustomLists.BossAttackSequences[0][3][floor(save.BossInfo[0][0])]
if this.wrapper.enabled
    and this._GeneralInfo[4][0] == 1
    and this._GeneralInfo[4][6] == 0
    and this._GeneralInfo[9] == 1:
    if this._GeneralInfo[7] == -1:
        if this._GeneralInfo[8] == 0:
            this._GeneralInfo[7] = 0.5
            GrowImgInstREAL(this._UIinventory3[4].torso1, 100, 100, 1.7, "none")
            runLater(2200, this.actor):
                if this._GeneralInfo[9] == 1 and this._GeneralInfo[7] == 0.5:
                    this._GeneralInfo[7] = -1
                    this._GeneralInfo[8] = 1
            if this._GeneralInfo[6] != 3 and this._GeneralInfo[6] != 4:
                spinImageTo(this._UIinventory3[4].rh1, 0, 1.7, Easing.quadIn)
        else:
            this._GeneralInfo[8] = 0
            this._GeneralInfo[7] = 0
            GrowImgInstREAL(this._UIinventory3[4].torso1, 103, 107, 1.3, "none")
            runLater(1600, this.actor):
                if this._GeneralInfo[7] == 0:
                    this._GeneralInfo[7] = -1
            if this._GeneralInfo[6] != 3 and this._GeneralInfo[6] != 4:
                spinImageTo(this._UIinventory3[4].rh1, -15, 1.3, Easing.quadIn)
    if this._GeneralInfo[10] == 1:
        if this._GeneralInfo[6] == 1:
            this._GeneralInfo[10] = 0
            this._GeneralInfo[5].push(1)
            spinImageTo(this._UIinventory3[4].lh1, 73, 0.7, Easing.quadIn)
            spinImageTo(this._UIinventory3[4].lh2, 54, 0.7, Easing.quadIn)
            spinImageTo(this._UIinventory3[4].sword, 35, 0.7, Easing.quadIn)
            spinImageTo(this._UIinventory3[4].gem, 30, 0.3, Easing.linear)
            runLater(300, this.actor):
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].gem, -40, 0.3, Easing.linear)
            runLater(700, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].lh1, 85, 1.2, Easing.linear)
                    spinImageTo(this._UIinventory3[4].lh2, 63, 1.2, Easing.linear)
                    spinImageTo(this._UIinventory3[4].sword, 43, 1.2, Easing.linear)
                    spinImageTo(this._UIinventory3[4].gem, 20, 0.5, Easing.linear)
                    runLater(500, this.actor):
                        if this._GeneralInfo[9] == 1:
                            spinImageTo(this._UIinventory3[4].gem, 0, 1.4, Easing.elasticOut)
            runLater(2300, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].lh1, -14, 0.5, Easing.expoIn)
                    spinImageTo(this._UIinventory3[4].lh2, -111, 0.5, Easing.expoIn)
                    spinImageTo(this._UIinventory3[4].sword, -167, 0.5, Easing.expoIn)
                    spinImageTo(this._UIinventory3[4].gem, -180, 0.5, Easing.expoIn)
                    runLater(350, this.actor) given e:
                        if this._GeneralInfo[9] == 1:
                            e = save.OtherPlayers
                            if e[UserInfo_entry].ActorEvents_20._PlayerNode != 1:
                                e = save.OtherPlayers
                                e = e[UserInfo_entry].ActorEvents_20._PlayerNode == 5
                            else:
                                e = true
                            if e:
                                e = save.OtherPlayers
                                if "3" != e[UserInfo_entry].getAnimation():
                                    e = save.OtherPlayers
                                    if e[UserInfo_entry].getXCenter() < 733:
                                        cache.DNSM.HurtPlayerDN = 1
                                        save.DummyText2 = str(DealDmgToPlayer(cache.DNSM.BossDmgValuesZ[4], "none", "none"))
            runLater(2800, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    this._UIinventory3[4].gem.set_rotation(-60)
                    spinImageTo(this._UIinventory3[4].lh1, -20, 0.6, Easing.elasticOut)
                    spinImageTo(this._UIinventory3[4].lh2, -120, 0.6, Easing.elasticOut)
                    spinImageTo(this._UIinventory3[4].sword, -180, 0.6, Easing.elasticOut)
                    runLater(300, this.actor):
                        if this._GeneralInfo[9] == 1:
                            spinImageTo(this._UIinventory3[4].gem, 0, 1.2, Easing.elasticOut)
            runLater(3650, this.actor):
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].lh1, 0, 0.65, Easing.linear)
                    spinImageTo(this._UIinventory3[4].lh2, 0, 0.65, Easing.linear)
                    spinImageTo(this._UIinventory3[4].sword, 0, 0.65, Easing.linear)
            runLater(4350, this.actor):
                HxOverrides.remove(this._GeneralInfo[5], 1)
        elif this._GeneralInfo[6] == 5:
            this._GeneralInfo[10] = 0
            this._GeneralInfo[5].push(5)
            spinImageTo(this._UIinventory3[4].lh1, 65, 1, Easing.quadIn)
            spinImageTo(this._UIinventory3[4].lh2, 15, 1, Easing.quadIn)
            spinImageTo(this._UIinventory3[4].sword, -25, 1, Easing.quadIn)
            spinImageTo(this._UIinventory3[4].gem, 30, 1, Easing.linear)
            e = 0
            s = floor(4 + BossAttackSequences_entry)
            while e < s:
                r = [e++]
                if r[0] < BossAttackSequences_entry:
                    save.DummyNumber3 = 0.05 + 0.22 * r[0]
                else:
                    save.DummyNumber3 = 0.7100000000000001 + 2 * r[0]
                runLater(1000 * save.DummyNumber3, this.actor) with e = r given t:
                    if this._GeneralInfo[9] == 1:
                        save.WeaponType = 2
                        save.DummyList = []
                        s = save.OtherPlayers
                        if s[UserInfo_entry].ActorEvents_20._PlayerNode != 0:
                            s = save.OtherPlayers
                            if s[UserInfo_entry].ActorEvents_20._PlayerNode != 2:
                                s = save.OtherPlayers
                                t = s[UserInfo_entry].ActorEvents_20._PlayerNode == 4
                            else:
                                t = true
                        else:
                            t = true
                        if t:
                            t = CustomLists.BossAttackSequences[0]
                            s = save.OtherPlayers
                            t = t[floor(min(round(s[UserInfo_entry].ActorEvents_20._PlayerNode
                              / 2), 2))]
                            this._dummynumber = t[e[0]]
                            save.DummyList.push(randomInt(floor(CustomLists.BossAttackSequences[0][4][floor(this._dummynumber)]), floor(CustomLists.BossAttackSequences[0][4][floor(this._dummynumber + 1)])))
                        else:
                            s = save.OtherPlayers
                            this._dummynumber = s[UserInfo_entry].ActorEvents_20._PlayerNode
                            save.DummyList.push(randomInt(floor(save.NodeX[floor(this._dummynumber)]
                              + 40), floor(save.NodeLength[floor(this._dummynumber)]
                              - 40)))
                        save.DummyList.push(save.NodeY[floor(this._dummynumber)])
                        if save.BossInfo[0][0] == 2:
                            save.DummyNumber5 = 153.34
                        createRecycledActor(
                            getActorType(198), 664
                              - randomInt(-20, 20), 182
                              + randomInt(-20, 20), 0
                        )
            runLater(300, this.actor):
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].gem, -40, 0.3, Easing.linear)
            runLater(1000, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].gem, 20, 0.5, Easing.linear)
                    runLater(500, this.actor):
                        if this._GeneralInfo[9] == 1:
                            spinImageTo(this._UIinventory3[4].gem, 0, 1.4, Easing.elasticOut)
            runLater(1000 * (2.55 + 0.3 * BossAttackSequences_entry), this.actor):
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].lh1, 0, 0.65, Easing.linear)
                    spinImageTo(this._UIinventory3[4].lh2, 0, 0.65, Easing.linear)
                    spinImageTo(this._UIinventory3[4].sword, 0, 0.65, Easing.linear)
            runLater(4350, this.actor):
                HxOverrides.remove(this._GeneralInfo[5], 5)
        elif this._GeneralInfo[6] == 2:
            this._GeneralInfo[5].push(2)
            this._GeneralInfo[10] = 0
            spinImageTo(this._UIinventory3[4].ll1, 81, 1.12, Easing.linear)
            spinImageTo(this._UIinventory3[4].ll2, -45, 1.12, Easing.linear)
            spinImageTo(this._UIinventory3[4].ll3, -30, 0.72, Easing.linear)
            spinImageTo(this._UIinventory3[4].rl1, 3, 0.69, Easing.expoOut)
            spinImageTo(this._UIinventory3[4].rl2, 8, 0.69, Easing.expoOut)
            moveImageTo(this._UIinventory3[4].torso2, this._LimbXY.torso2[0]
              + 10, this._LimbXY.torso2[1]
              + -6, 1.25, Easing.expoOut)
            spinImageTo(this._UIinventory3[4].gem, 20, 0.3, Easing.linear)
            runLater(400, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].gem, -15, 0.35, Easing.linear)
                    runLater(450, this.actor):
                        if this._GeneralInfo[9] == 1:
                            spinImageTo(this._UIinventory3[4].gem, 0, 0.4, Easing.linear)
            runLater(2200, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    moveImageTo(this._UIinventory3[4].torso2, this._LimbXY.torso2[0]
                      + -22, this._LimbXY.torso2[1]
                      + 15, 0.5, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].ll1, 27, 0.5, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].ll2, 27, 0.5, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].ll3, 0, 0.15, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].rl1, -2, 0.5, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].rl2, -17, 0.5, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].gem, -45, 0.25, Easing.linear)
                    runLater(250, this.actor):
                        if this._GeneralInfo[9] == 1:
                            spinImageTo(this._UIinventory3[4].gem, 0, 1.5, Easing.elasticOut)
                    runLater(300, this.actor) given e:
                        if this._GeneralInfo[9] == 1:
                            e = 0
                            t = getActorsOfType(getActorType(53))
                            while e < len(t):
                                n = t[e]
                                e += 1
                                if not (null == n or n.dead or n.recycled):
                                    if n.getX() < 900 and n.getCurrentFrame() > 8:
                                        n.setCurrentFrame(0)
                    runLater(150, this.actor) given e:
                        if this._GeneralInfo[9] == 1:
                            e = save.OtherPlayers
                            if e[UserInfo_entry].ActorEvents_20._PlayerNode == 5:
                                e = save.OtherPlayers
                                if e[UserInfo_entry].getXCenter() > 677:
                                    cache.DNSM.HurtPlayerDN = 1
                                    save.DummyText2 = str(DealDmgToPlayer(cache.DNSM.BossDmgValuesZ[1], "none", "none"))
                        runLater(100, this.actor):
                            if this._GeneralInfo[9] == 1:
                                save.WeaponType = 1
                                createRecycledActor(
                                    getActorType(198), 665, 523, 0
                                )
                        runLater(339.99999999999994, this.actor):
                            if this._GeneralInfo[9] == 1:
                                save.WeaponType = 1
                                createRecycledActor(
                                    getActorType(198), 620, 523, 0
                                )
                        runLater(580, this.actor):
                            if this._GeneralInfo[9] == 1:
                                save.WeaponType = 1
                                createRecycledActor(
                                    getActorType(198), 575, 523, 0
                                )
                        runLater(820, this.actor):
                            if this._GeneralInfo[9] == 1:
                                save.WeaponType = 1
                                createRecycledActor(
                                    getActorType(198), 530, 523, 0
                                )
            runLater(3000, this.actor):
                if this._GeneralInfo[9] == 1:
                    moveImageTo(this._UIinventory3[4].torso2, this._LimbXY.torso2[0], this._LimbXY.torso2[1], 0.5, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].ll1, 0, 0.5, Easing.linear)
                    spinImageTo(this._UIinventory3[4].ll2, 0, 0.5, Easing.linear)
                    spinImageTo(this._UIinventory3[4].rl1, 0, 0.5, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].rl2, 0, 0.5, Easing.expoOut)
            runLater(3800, this.actor):
                HxOverrides.remove(this._GeneralInfo[5], 2)
        elif this._GeneralInfo[6] == 3:
            this._GeneralInfo[10] = 0
            this._GeneralInfo[5].push(3)
            spinImageTo(this._UIinventory3[4].rh1, -80, 1.2, Easing.quadOut)
            spinImageTo(this._UIinventory3[4].rh2, -20, 1.2, Easing.quadOut)
            spinImageTo(this._UIinventory3[4].rh3, -20, 1.2, Easing.quadOut)
            this._GrowAttribute = 0
            temp = this.attributeTweens._GrowAttribute
            if null == temp:
                (temp = new TweenFloat()).doOnUpdate():
                    this._GrowAttribute = temp.value
                this.attributeTweens._GrowAttribute = temp
            temp.tween(this._GrowAttribute, 50, Easing.linear, 1200)
            for index in range(40):
                runLater(1000 * (0.03 * index + 0.03), this.actor):
                    if this._GeneralInfo[9] == 1:
                        this._LimbT2XY.rh2[3] = this._GrowAttribute
            runLater(200, this.actor):
                if this._GeneralInfo[9] == 1:
                    GrowImgInstREAL(this._UIinventory3[4].rh3, 250, 275, 1, "none")
                    GrowImgInstREAL(this._UIinventory3[4].rh2, 140, 140, 1, "none")
                    GrowImgInstREAL(this._UIinventory3[4].rh1, 120, 120, 1, "none")
            runLater(1700, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].rh1, 40, 0.8, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].rh2, 63, 0.8, Easing.expoOut)
                    spinImageTo(this._UIinventory3[4].rh3, 120, 0.8, Easing.expoOut)
                    runLater(280, this.actor) given e:
                        if this._GeneralInfo[9] == 1
                            and "yes" == str(playerfitsinshape("circle", 922, 340, 400, 0)):
                            cache.DNSM.HurtPlayerDN = 1
                            save.DummyText2 = str(DealDmgToPlayer(cache.DNSM.BossDmgValuesZ[5], "none", "none"))
            runLater(3000, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    n = this.attributeTweens._GrowAttribute
                    if null == n:
                        (n = new TweenFloat()).doOnUpdate():
                            this._GrowAttribute = n.value
                        this.attributeTweens._GrowAttribute = n
                    n.tween(this._GrowAttribute, 0, Easing.linear, 600)
                    for index2 in range(20):
                        runLater(1000 * (0.03 * index2 + 0.03), this.actor):
                            if this._GeneralInfo[9] == 1:
                                this._LimbT2XY.rh2[3] = this._GrowAttribute
                    spinImageTo(this._UIinventory3[4].rh1, 0, 0.6, Easing.quadInOut)
                    spinImageTo(this._UIinventory3[4].rh2, 0, 0.6, Easing.quadInOut)
                    spinImageTo(this._UIinventory3[4].rh3, 0, 0.6, Easing.quadInOut)
                    GrowImgInstREAL(this._UIinventory3[4].rh3, 100, 100, 0.6, "none")
                    GrowImgInstREAL(this._UIinventory3[4].rh2, 100, 100, 0.6, "none")
                    GrowImgInstREAL(this._UIinventory3[4].rh1, 100, 100, 0.6, "none")
            runLater(3700, this.actor):
                HxOverrides.remove(this._GeneralInfo[5], 3)
        elif this._GeneralInfo[6] == 4:
            this._GeneralInfo[5].push(4)
            this._GeneralInfo[10] = 0
            spinImageTo(this._UIinventory3[4].rh1, 40, 1.2, Easing.quadOut)
            e = save.OtherPlayers
            r = e[UserInfo_entry].getYCenter() - 330
            e = save.OtherPlayers
            s = UserInfo_entry
            this._dummynumber = 57.29577951308402
                * Math.atan2(
                    r,
                    e[s].getXCenter() - 910
                ) - 5
            if this._dummynumber < 0:
                this._dummynumber += 360
            spinImageBy(
                this._UIinventory3[4].rh2, this._dummynumber
                + CustomMaps.GrassBossLimbs.rh2[6], 0.4, Easing.quadOut
            )
            spinImageBy(
                this._UIinventory3[4].rh3, this._dummynumber
                + (CustomMaps.GrassBossLimbs.rh3[6] - 116), 0.4, Easing.quadOut
            )
            runLater(400, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    e = 0
                    while e < 45:
                        t = e++
                        runLater(1000 * (0.05 * t + 0.05), this.actor) given e:
                            if this._GeneralInfo[9] == 1:
                                e = save.OtherPlayers
                                n = e[UserInfo_entry].getYCenter() - 330
                                e = save.OtherPlayers
                                e = 57.29577951308402
                                    * Math.atan2(
                                        n,
                                        e[UserInfo_entry].getXCenter() - 910
                                    )
                                this._dummynumber = e - 5
                                if this._dummynumber < 0:
                                    this._dummynumber += 360
                                this._UIinventory3[4].rh2.set_rotation(this._dummynumber
                                  + CustomMaps.GrassBossLimbs.rh2[6])
                                this._UIinventory3[4].rh3.set_rotation(this._dummynumber
                                  + (CustomMaps.GrassBossLimbs.rh3[6] - 116))
            runLater(2650, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    GrowImgInstREAL(this._UIinventory3[4].rh3, 125, 125, 0.2, "none")
                    runLater(200, this.actor):
                        if this._GeneralInfo[9] == 1:
                            GrowImgInstREAL(this._UIinventory3[4].rh3, 100, 100, 0.2, "none")
            runLater(3550, this.actor) given e:
                if this._GeneralInfo[9] == 1:
                    this._GrowAttribute = 0
                    n = this.attributeTweens._GrowAttribute
                    if null == n:
                        (n = new TweenFloat()).doOnUpdate():
                            this._GrowAttribute = n.value
                        this.attributeTweens._GrowAttribute = n
                    n.tween(
                        this._GrowAttribute, 580 + 100
                        * save.BossInfo[0][0], Easing.expoIn, 1200
                    )
                    e = 0
                    while e < 48:
                        s = [e++]
                        runLater(1000 * (0.03 * s[0]
                          + 0.03), this.actor) with e = s given t:
                            if this._GeneralInfo[9] == 1:
                                if e[0] < 40:
                                    this._LimbT2XY.rh2[3] = this._GrowAttribute
                                if "yes" == str(playerfitsinshape("circle", this._UIinventory3[4].rh3.get_x() / Engine.SCALE - 11, 48, this._UIinventory3[4].rh3.get_y() / Engine.SCALE + 14, 0)):
                                    cache.DNSM.HurtPlayerDN = 1
                                    t = Engine.engine
                                    save.DummyText2 = str(DealDmgToPlayer(cache.DNSM.BossDmgValuesZ[6], "none", "none"))
            runLater(5200, this.actor) given e:
                n = this.attributeTweens._GrowAttribute
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._GrowAttribute = n.value
                    this.attributeTweens._GrowAttribute = n
                n.tween(this._GrowAttribute, 0, Easing.expoOut, 1200)
                for index3 in range(40):
                    runLater(1000 * (0.03 * index3 + 0.03), this.actor):
                        if this._GeneralInfo[9] == 1:
                            this._LimbT2XY.rh2[3] = this._GrowAttribute
            runLater(6400, this.actor):
                if this._GeneralInfo[9] == 1:
                    spinImageTo(this._UIinventory3[4].rh1, 0, 0.6, Easing.quadInOut)
                    spinImageTo(this._UIinventory3[4].rh2, 0, 0.6, Easing.quadInOut)
                    spinImageTo(this._UIinventory3[4].rh3, 0, 0.6, Easing.quadInOut)
            runLater(7000, this.actor):
                HxOverrides.remove(this._GeneralInfo[5], 4)
    if round(100 * this._UIinventory3[4].torso1.get_scaleY() / Engine.SCALE) != 100:
        for index4 in range(3):
            this._DummyText3 = "head"
            if index4 == 0:
                if this._GeneralInfo[5] != 3 and this._GeneralInfo[5] != 4:
                    this._DummyText3 = "rh1"
            elif index4 == 1:
                if this._GeneralInfo[5] != 1:
                    this._DummyText3 = "lh1"
            else:
                this._DummyText3 = "head"
            this._LimbT2XY[this._DummyText3][0] = 0
            this._LimbT2XY[this._DummyText3][1] = round(120
              - this._UIinventory3[4].torso1.get_height()
              / Engine.SCALE)
            this._LimbT2XY[this._DummyText3][2] = "anchor"
    if round(this._UIinventory3[4].torso2.get_x() / Engine.SCALE - this._LimbXY.torso2[0]) != 0:
        this._LimbTXY.torso2[0] = round(this._UIinventory3[4].torso2.get_x()
          / Engine.SCALE - this._LimbXY.torso2[0])
    if round(this._UIinventory3[4].torso2.get_y() / Engine.SCALE - this._LimbXY.torso2[1]) != 0:
        this._LimbTXY.torso2[1] = round(this._UIinventory3[4].torso2.get_y()
          / Engine.SCALE - this._LimbXY.torso2[1])
```

**Uses:** `DealDmgToPlayer`, `GrowImgInstREAL`, `doOnUpdate`, `getAnimation`, `getCurrentFrame`, `getX`, `getXCenter`, `getYCenter`, `get_height`, `get_scaleY`, `get_x`, `get_y`, `playerfitsinshape`, `push`, `setCurrentFrame`, `set_rotation`, `tween`  
**Reads:** `BossInfo`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyList`, `DummyNumber3`, `DummyNumber5`, `DummyNumbersStatManager`, `DummyText2`, `NodeLength`, `NodeX`, `NodeY`, `OtherPlayers`, `UserInfo`, `WeaponType`  

### _event_Promo

**Tables:** `TalentOrder[*]`

```python
if this.wrapper.enabled and save.MenuType2 == 15:
    _UIinventoryOn3_value = 108 * (len(this._UIinventoryOn3[1]) - 1)
    if getMouseY() > 103 and getMouseY() < 408:
        if getMouseX() > 370 - _UIinventoryOn3_value
            and getMouseX() < 370 - _UIinventoryOn3_value + 216 * len(this._UIinventoryOn3[1]):
            this._dummynumber = floor((getMouseX() - (370 - _UIinventoryOn3_value))
              / 216)
            this._GeneralInfo[0] = if this._GeneralInfo[0] != this._dummynumber then this._dummynumber else -1
    elif getMouseY() > 411 and getMouseY() < 459:
        if this._GeneralInfo[0] != -1
            and getMouseX() > 424 - _UIinventoryOn3_value
            and getMouseX() < 320 - _UIinventoryOn3_value + 216 * len(this._UIinventoryOn3[1]):
            this._dummynumber = floor((getMouseX() - (370 - _UIinventoryOn3_value))
              / 216)
            if this._GeneralInfo[0] == this._dummynumber:
                this._ClassPromotionChoice = this._GeneralInfo[2][floor(this._dummynumber)]
                runLater(20, this.actor) given t:
                    if save.CharacterClass == 1
                        and Script.engine.EveryScene._GenInfoALL[16] == 1:
                        removeImage(Script.engine.EveryScene._GenInfoALL[15])
                        Script.engine.EveryScene._GenInfoALL[16] = 0
                    PlaySound("aNewClass")
                    save.CharacterClass = this._ClassPromotionChoice
                    t = save.displayData
                    i = save.CharacterClass
                    t.PlayerClass = i
                    FirebaseStorage.setPlayerStatic(save.displayData)
                    for i in range(15):
                        save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                          + 15 * (ReturnClasses(save.CharacterClass)[0]
                          - 1))])] = max(save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                          + 15 * (ReturnClasses(save.CharacterClass)[0] - 1))])], 100)
                        save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                          + 15 * (save.CharacterClass
                          - 1))])] = max(100, save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                          + 15 * (save.CharacterClass - 1))])])
                    UnlockHint(0, 4)
                    save.MenuType = 0
                    save.MenuType2 = 0
                    this._GeneralInfo[0] = -1
                    save.PopupType = 1
                    save.DummyNumber = 7
                    i = getActorType(40)
                    t = save.OtherPlayers
                    r = t[str(save.UserInfo[0])].getX() + 17
                    t = save.OtherPlayers
                    createRecycledActor(
                        i, r,
                        t[str(save.UserInfo[0])].getY() - 70, 2
                    )
                    save.PopupType = 2
                    save.DummyNumber = 0
                    i = getActorType(40)
                    t = save.OtherPlayers
                    r = t[str(save.UserInfo[0])].getX() + 12
                    t = save.OtherPlayers
                    createRecycledActor(
                        i, r,
                        t[str(save.UserInfo[0])].getY() - 90, 2
                    )
                    if save.CharacterClass > 5:
                        save.QuestStatus.Promotheus2[0] = 1
                    if save.CharacterClass == 2:
                        save.QuestStatus.Rocklyte3[0] = 1
                    if save.CharacterClass == 3:
                        save.QuestStatus.Cactolyte4[0] = 1
                        Reg_ach_add_status(118, 1)
                    if save.CharacterClass == 4:
                        save.QuestStatus.Nebulyte4[0] = 1
                        Reg_ach_add_status(242, 1)
                    if save.QuestComplete.Speccius2 == 0:
                        save.QuestStatus.Speccius2[0] = 1
                        Reg_ach_add_status(82, 1)
                    if save.QuestComplete.Masterius2 == 0:
                        save.QuestStatus.Masterius2[0] = 1
                    if save.QuestComplete.Scripticus8 == 0:
                        save.QuestStatus.Scripticus8[1] = 1
                    save.DummyNumber = TalentCalc(-3)
    elif getMouseY() > 43
        and getMouseY() < 100
        and getMouseX() > 753
        and getMouseX() < 823:
        save.MenuType = 0
        save.MenuType2 = 0
        this._GeneralInfo[0] = -1
```

**Uses:** `PlaySound`, `Reg_ach_add_status`, `ReturnClasses`, `TalentCalc`, `UnlockHint`, `getX`, `getY`  
**Reads:** `CharacterClass`, `CustomLists`, `DummyNumber`, `MenuType`, `MenuType2`, `OtherPlayers`, `PopupType`, `QuestComplete`, `QuestStatus`, `SkillLevelsMAX`, `UserInfo`, `displayData`  

### _event_bossDoorText

**Inputs:** `graphics`, `t`, `i`

**Tables:** `BossDetails[*][*]`, `BossDetails[*][1][*]`, `BossDetails[*][3][*]`

```python
BossInfo_entry = floor(save.BossInfo[floor(this._GeneralInfo[4][6])][0])
if this.wrapper.enabled
    and save.MenuType == 0
    and save.MenuType2 == 16
    and this._UIinventoryOn3[5] == 1:
    if save.QuestComplete.Scripticus10 == 0:
        save.QuestStatus.Scripticus10[0] = 1
    graphics.setFont(getFont(33))
    save.DummyText2 = str(NotateNumber(save.CurrenciesOwned.KeysAll[floor(this._GeneralInfo[4][6])], "Big"))
    graphics.drawString(
        save.DummyText2,
        round(this._GeneralInfo[12][0]
          + 88 - graphics.font.getTextWidth(save.DummyText2)
          / Engine.SCALE), this._GeneralInfo[12][1]
          + 100
    )
    save.DummyText2 = str(round(CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][3][BossInfo_entry]))
    graphics.drawString(
        save.DummyText2, this._GeneralInfo[12][0] + 100, this._GeneralInfo[12][1] + 107
    )
    if PlayerAccTot() < CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][1][BossInfo_entry]:
        graphics.setFont(getFont(74))
        graphics.drawString("{", 6 + this._GeneralInfo[12][0], -16
          + this._GeneralInfo[12][1])
        this._dummynumber = PlayerAccTot()
            / CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][1][BossInfo_entry]
        this._DummyText = if this._dummynumber >= 0.5 then str(floor(min(100
          * (0.95 * this._dummynumber - 0.425), 100))) else "0"
        graphics.drawString("ACCURACY_VERY_LOW*"
          + this._DummyText + "%", 22
          + this._GeneralInfo[12][0], -14
          + this._GeneralInfo[12][1])
    graphics = cache.DNSM
    graphics.BossDmgValuesZ = CustomLists.BossDetails[floor(this._GeneralInfo[4][6])][round(4
      + save.BossInfo[floor(this._GeneralInfo[4][6])][0])]
```

**Uses:** `NotateNumber`, `PlayerAccTot`, `drawString`, `getTextWidth`, `setFont`  
**Reads:** `BossInfo`, `CurrenciesOwned`, `CustomLists`, `DNSM`, `DummyText2`, `MenuType`, `MenuType2`, `QuestComplete`, `QuestStatus`  

### init

**Tables:** `ClassPromotionChoices[*]`

```python
this._ClassPromotionChoice = 0
this._BossKillTimer = 0
this.actor.anchorToScreen()
save.PixelHelperActor[2] = this.actor
if Dungon() == 0:
    save.BuffsActive = []
this._BuffIDsOn = []
this._BuffImgInst = []
for n in range(len(save.BuffsActive)):
    this._BuffIDsOn.push(save.BuffsActive[n][0])
createRecycledActor(
    getActorType(201), 0, 0, 0
)
if save.CurrentMap == 29:
    runLater(1000, this.actor):
        if save.BossInfo[0][0] == 1
            and save.QuestComplete.Walupiggy2 == 0
            and save.QuestStatus.Walupiggy2[0] == 6:
            save.QuestStatus.Walupiggy2[0] = 7
for n in range(len(save.BuffsActive)):
    s = CustomMaps.BuffChanger
    if str(save.BuffsActive[n][0]) in CustomMaps.BuffChanger:
        s = CustomMaps.BuffChanger
        if Talent(1, s[str(save.BuffsActive[n][0])]) > 0.1:
            s = this._BuffImgInst
            s.push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("UISkillIcon" + CustomMaps.BuffChanger[str(save.BuffsActive[n][0])] + ".png"), floor(5 / Engine.SCALE), floor(5 / Engine.SCALE), floor(46 / Engine.SCALE), floor(46 / Engine.SCALE)))))
        else:
            this._BuffImgInst.push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("UISkillIcon" + save.BuffsActive[n][0] + ".png"), floor(5 / Engine.SCALE), floor(5 / Engine.SCALE), floor(46 / Engine.SCALE), floor(46 / Engine.SCALE)))))
    else:
        this._BuffImgInst.push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("UISkillIcon" + save.BuffsActive[n][0] + ".png"), floor(5 / Engine.SCALE), floor(5 / Engine.SCALE), floor(46 / Engine.SCALE), floor(46 / Engine.SCALE)))))
    this._BuffImgInst[n].set_scaleY(100 * Engine.SCALE / 100)
    this._BuffImgInst[n].set_scaleX(100 * Engine.SCALE / 100)
    attachImageToHUD(this._BuffImgInst[n], 912, 2)
this._GeneralInfo = []
this._GeneralInfo.push(-1)
this._GeneralInfo.push(-1)
this._GeneralInfo.push(CustomLists.ClassPromotionChoices[floor(save.CharacterClass)])
if save.CurrentMap == 2:
    this._GeneralInfo[2] = []
    this._GeneralInfo[2].push(2)
if save.CurrentMap == 65:
    this._GeneralInfo[2] = []
    this._GeneralInfo[2].push(3)
if save.CurrentMap == 150:
    this._GeneralInfo[2] = []
    this._GeneralInfo[2].push(4)
this._GeneralInfo.push([])
for n in range(len(save.BuffsActive)):
    this._DummyList = []
    this._DummyList.push(addImgInst("BuffBorder.png"))
    this._DummyList.push(addImgInst("BuffFill.png"))
    this._GeneralInfo[3].push(this._DummyList)
for n in range(len(this._GeneralInfo[3])):
    attachImageToHUD(this._GeneralInfo[3][n][0], 912, 2)
    attachImageToHUD(this._GeneralInfo[3][n][1], 912, 2)
    this._GeneralInfo[3][n][1].set_scaleY(0)
    setOriginForImage(this._GeneralInfo[3][n][1], 0, 0)
i = len(this._BuffImgInst)
for n in range(i): # walks save.BuffsActive[0..i - 1]
    this._GeneralInfo[3][n][1].set_scaleY(round(100
      * (1 - save.BuffsActive[n][1] / (save.BuffsActive[n][2] + 0.01))
      * Engine.SCALE) / 100)
this._GeneralInfo.push([])
this._GeneralInfo[4].push(0)
this._GeneralInfo[4].push(0)
this._GeneralInfo[4].push(33)
this._GeneralInfo[4].push(0)
this._GeneralInfo[4].push(75)
this._GeneralInfo[4].push(721)
this._GeneralInfo[4].push(0)
this._GeneralInfo[4].push(0)
if save.CurrentMap == 27 or save.CurrentMap == 29:
    this._GeneralInfo[4][6] = 0
elif save.CurrentMap == 65 or save.CurrentMap == 66:
    this._GeneralInfo[4][6] = 1
elif save.CurrentMap == 113 or save.CurrentMap == 114:
    this._GeneralInfo[4][6] = 2
elif save.CurrentMap == 163 or save.CurrentMap == 165:
    this._GeneralInfo[4][6] = 3
elif save.CurrentMap == 211 or save.CurrentMap == 214:
    this._GeneralInfo[4][6] = 4
elif save.CurrentMap == 266 or save.CurrentMap == 266:
    this._GeneralInfo[4][6] = 5
else:
    this._GeneralInfo[4][6] = 0
this._GeneralInfo.push([])
this._GeneralInfo.push(0)
this._GeneralInfo.push(-1)
this._GeneralInfo.push(-1)
this._GeneralInfo.push(1)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
this._GeneralInfo.push([])
if save.CurrentMap == 113:
    this._GeneralInfo[12].push(585)
    this._GeneralInfo[12].push(118)
elif save.CurrentMap == 65:
    this._GeneralInfo[12].push(650)
    this._GeneralInfo[12].push(63)
elif save.CurrentMap == 163:
    this._GeneralInfo[12].push(383)
    this._GeneralInfo[12].push(68)
elif save.CurrentMap == 211:
    this._GeneralInfo[12].push(275)
    this._GeneralInfo[12].push(35)
else:
    this._GeneralInfo[12].push(471)
    this._GeneralInfo[12].push(33)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
if "EquipmentPunching1" == save.EquipmentOrder[0][1]:
    this._GeneralInfo.push(0)
else:
    this._GeneralInfo.push(1)
this._GeneralInfo.push(0)
if "Blank" == save.EquipmentOrder[0][0] and "Blank" == save.EquipmentOrder[0][1]:
    this._GeneralInfo.push(0)
else:
    this._GeneralInfo.push(1)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
if not (save.Tasks[1][1][6] != 2
    or "Blank" == save.EquipmentOrder[0][2]
    and "Blank" == save.EquipmentOrder[0][0]):
    this._GeneralInfo[22] = 1
this._GeneralInfo.push(0)
this._GeneralInfo.push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24].push([])
this._GeneralInfo[24][0].push(0)
this._GeneralInfo[24][0].push(877)
this._GeneralInfo[24][1].push(0)
this._GeneralInfo[24][1].push(1124)
this._GeneralInfo[24][2].push(1)
this._GeneralInfo[24][2].push(1004)
this._GeneralInfo[24][3].push(2)
this._GeneralInfo[24][3].push(808)
this._GeneralInfo[24][4].push(2)
this._GeneralInfo[24][4].push(1195)
this._GeneralInfo[24][5].push(3)
this._GeneralInfo[24][5].push(691)
this._GeneralInfo[24][6].push(3)
this._GeneralInfo[24][6].push(1003)
this._GeneralInfo[24][7].push(3)
this._GeneralInfo[24][7].push(1311)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
this._GeneralInfo.push(0)
for n in range(613): # walks save.SkillLevels[0..612]
    if save.SkillLevels[n] > 0.5:
        this._GeneralInfo[27] = 1
runPeriodically(5000, this.actor) given t:
    for index in range(613): # walks save.SkillLevels[0..612]
        if save.SkillLevels[index] > 0.5:
            this._GeneralInfo[27] = 1
this._GeneralInfo.push(0)
this._GeneralInfo.push(randomInt(0, 0))
this._GeneralInfo.push(round(save.OptionsListAccount[369 = Emperor kills] + 1))
this._UIinventory3 = []
this._UIinventoryOn3 = []
this._UIinventory3.push(addImgInst("ClassPromoUI.png"))
this._UIinventoryOn3.push(0)
this._DummyList = []
this._DummyList2 = []
for n in range(len(this._GeneralInfo[2])):
    this._DummyList.push(addImgInst("Ccards" + this._GeneralInfo[2][n] + ".png"))
    this._DummyList2.push(0)
this._UIinventory3.push(this._DummyList)
this._UIinventoryOn3.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
i = len(this._GeneralInfo[2])
for n in range(i):
    this._DummyList.push(addImgInst("Cselect0.png"))
    this._DummyList2.push(0)
this._UIinventory3.push(this._DummyList)
this._UIinventoryOn3.push(this._DummyList2)
if save.CurrentMap == 29:
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("BhpBg.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B1hpBar.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B1hp.png"))
    this._DummyList2.push(0)
    this._UIinventory3.push(this._DummyList)
    this._UIinventoryOn3.push(this._DummyList2)
    this._GeneralInfo[4][0] = 1
    this._GeneralInfo[4][6] = 0
elif save.CurrentMap == 66:
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("BhpBg.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B1hpBar.png"))
    this._DummyList2.push(0)
    if save.BossInfo[1][0] == 1:
        this._DummyList.push(addImgInst("B2hpb.png"))
    else:
        this._DummyList.push(addImgInst("B2hp.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B2hpBar.png"))
    this._DummyList2.push(0)
    this._UIinventory3.push(this._DummyList)
    this._UIinventoryOn3.push(this._DummyList2)
    this._GeneralInfo[4][0] = 1
    this._GeneralInfo[4][6] = 1
elif save.CurrentMap == 114:
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("BhpBg.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B1hpBar.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B3hp.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B2hpBar.png"))
    this._DummyList2.push(0)
    this._UIinventory3.push(this._DummyList)
    this._UIinventoryOn3.push(this._DummyList2)
    this._GeneralInfo[4][0] = 1
    this._GeneralInfo[4][6] = 2
elif save.CurrentMap == 165:
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("BhpBg.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B1hpBar.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B4hp.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B2hpBar.png"))
    this._DummyList2.push(0)
    this._UIinventory3.push(this._DummyList)
    this._UIinventoryOn3.push(this._DummyList2)
    this._GeneralInfo[4][0] = 1
    this._GeneralInfo[4][6] = 3
elif save.CurrentMap == 214:
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("BhpBg.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B3hpBar.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B5hp.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B3hpBar.png"))
    this._DummyList2.push(0)
    this._UIinventory3.push(this._DummyList)
    this._UIinventoryOn3.push(this._DummyList2)
    this._GeneralInfo[4][0] = 1
    this._GeneralInfo[4][6] = 4
elif save.CurrentMap == 266:
    this._DummyList = []
    this._DummyList2 = []
    this._DummyList.push(addImgInst("BhpBg.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B4hpBar.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B6hp.png"))
    this._DummyList2.push(0)
    this._DummyList.push(addImgInst("B4hpBar.png"))
    this._DummyList2.push(0)
    this._UIinventory3.push(this._DummyList)
    this._UIinventoryOn3.push(this._DummyList2)
    this._GeneralInfo[4][0] = 1
    this._GeneralInfo[4][6] = 5
    save.BossInfo[5][1] = Thingies("Boss6HP", 0, 0)
else:
    this._UIinventory3.push(addImgInst("Blank.png"))
    this._UIinventoryOn3.push(0)
if save.CurrentMap == 29:
    this._LimbXY = new StringMap()
    this._newLimbXY = new StringMap()
    this._LimbTXY = new StringMap()
    this._LimbT2XY = new StringMap()
    this._DummyMap = new StringMap()
    if save.BossInfo[0][0] == 0:
        this._DummyText = ""
    elif save.BossInfo[0][0] == 1:
        this._DummyText = "b"
    elif save.BossInfo[0][0] == 2:
        this._DummyText = "c"
    else:
        this._DummyText = ""
    s = this._DummyMap
    s.head = addImgInst("B1P1" + this._DummyText + ".png")
    s = this._DummyMap
    s.torso1 = addImgInst("B1P6" + this._DummyText + ".png")
    s = this._DummyMap
    s.torso2 = addImgInst("B1P5" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh1 = addImgInst("B1P2" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh2 = addImgInst("B1P4" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh3 = addImgInst("B1P3" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh1 = addImgInst("B1P9" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh2 = addImgInst("B1P8" + this._DummyText + ".png")
    s = this._DummyMap
    s.rl1 = addImgInst("B1P10" + this._DummyText + ".png")
    s = this._DummyMap
    s.rl2 = addImgInst("B1P11" + this._DummyText + ".png")
    s = this._DummyMap
    s.rl3 = addImgInst("B1P12" + this._DummyText + ".png")
    s = this._DummyMap
    s.ll1 = addImgInst("B1P13" + this._DummyText + ".png")
    s = this._DummyMap
    s.ll2 = addImgInst("B1P14" + this._DummyText + ".png")
    s = this._DummyMap
    s.ll3 = addImgInst("B1P15" + this._DummyText + ".png")
    s = this._DummyMap
    s.sword = addImgInst("B1P7" + this._DummyText + ".png")
    s = this._DummyMap
    s.gem = addImgInst("B1P16" + this._DummyText + ".png")
    this._UIinventory3.push(this._DummyMap)
    s = CustomMaps
    s.GrassBossLimbs = CustomMapsREAL.GrassBossLimbs()
    t = CustomMaps.GrassBossLimbs
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        CustomMaps.GrassBossLimbs[str(s)][2] /= Engine.SCALE
        CustomMaps.GrassBossLimbs[str(s)][3] /= Engine.SCALE
        setOriginForImage(
            this._UIinventory3[4][str(s)],
            round(CustomMaps.GrassBossLimbs[str(s)][2]),
            round(CustomMaps.GrassBossLimbs[str(s)][3])
        )
        if Engine.SCALE != 1:
            attachImageToActor(
                this._UIinventory3[4][str(s)],
                save.OriginPixelActor[0],
                round(
                    735
                    + CustomMaps.GrassBossLimbs[str(s)][2]
                    + CustomMaps.GrassBossLimbs[str(s)][0]
                ),
                round(
                    83
                    + CustomMaps.GrassBossLimbs[str(s)][3]
                    + CustomMaps.GrassBossLimbs[str(s)][1]
                ), 1
            )
            this._DummyList2 = []
            this._DummyList2.push(
                735
                + CustomMaps.GrassBossLimbs[str(s)][2]
                + CustomMaps.GrassBossLimbs[str(s)][0]
            )
            this._DummyList2.push(
                83
                + CustomMaps.GrassBossLimbs[str(s)][3]
                + CustomMaps.GrassBossLimbs[str(s)][1]
            )
        else:
            attachImageToActor(
                this._UIinventory3[4][str(s)],
                save.OriginPixelActor[0],
                floor(735 + CustomMaps.GrassBossLimbs[str(s)][0]),
                floor(83 + CustomMaps.GrassBossLimbs[str(s)][1]), 1
            )
            this._DummyList2 = []
            this._DummyList2.push(735 + CustomMaps.GrassBossLimbs[str(s)][0])
            this._DummyList2.push(83 + CustomMaps.GrassBossLimbs[str(s)][1])
        this._LimbXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._newLimbXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._LimbTXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push("unanchor")
        this._DummyList2.push(1)
        this._DummyList2.push(1)
        this._LimbT2XY[str(s)] = this._DummyList2
    this._DummyList2 = []
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._newLimbXY.none = this._DummyList2
    this._DummyList2 = []
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._LimbTXY.none = this._DummyList2
    this._DummyList = []
    for n in range(len(CustomMaps.GrassBossLimbs)):
        this._DummyList.push(0)
    t = CustomMaps.GrassBossLimbs
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        this._DummyList[floor(CustomMaps.GrassBossLimbs[str(s)][4])] = s
    for n in range(len(this._DummyList)):
        setOrderForImage(this._UIinventory3[4][str(this._DummyList[n])], n)
    this._UIinventoryOn3.push(0)
elif save.CurrentMap == 66:
    this._LimbXY = new StringMap()
    this._newLimbXY = new StringMap()
    this._LimbTXY = new StringMap()
    this._LimbT2XY = new StringMap()
    this._DummyMap = new StringMap()
    if save.BossInfo[1][0] == 0:
        this._DummyText = ""
    elif save.BossInfo[1][0] == 1:
        this._DummyText = "b"
    elif save.BossInfo[1][0] == 2:
        this._DummyText = "c"
    else:
        this._DummyText = ""
    s = this._DummyMap
    s.torso = addImgInst("B2P1" + this._DummyText + ".png")
    s = this._DummyMap
    s.ll1 = addImgInst("B2P2" + this._DummyText + ".png")
    s = this._DummyMap
    s.ll2 = addImgInst("B2P3" + this._DummyText + ".png")
    s = this._DummyMap
    s.ll3 = addImgInst("B2P4" + this._DummyText + ".png")
    s = this._DummyMap
    s.rl1 = addImgInst("B2P5" + this._DummyText + ".png")
    s = this._DummyMap
    s.rl2 = addImgInst("B2P6" + this._DummyText + ".png")
    s = this._DummyMap
    s.rl3 = addImgInst("B2P7" + this._DummyText + ".png")
    s = this._DummyMap
    s.head = addImgInst("B2P8" + this._DummyText + ".png")
    s = this._DummyMap
    s.t1 = addImgInst("B2P9" + this._DummyText + ".png")
    s = this._DummyMap
    s.t2 = addImgInst("B2P9" + this._DummyText + ".png")
    s = this._DummyMap
    s.t3 = addImgInst("B2P9" + this._DummyText + ".png")
    s = this._DummyMap
    s.t4 = addImgInst("B2P9" + this._DummyText + ".png")
    s = this._DummyMap
    s.t5 = addImgInst("B2P10" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh1a = addImgInst("B2P14" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh1b = addImgInst("B2P15" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh2a = addImgInst("B2P16" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh2b = addImgInst("B2P17" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh3a = addImgInst("B2P14" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh3b = addImgInst("B2P19" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh1a = addImgInst("B2P20" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh1b = addImgInst("B2P21" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh2a = addImgInst("B2P20" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh2b = addImgInst("B2P23" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh3a = addImgInst("B2P24" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh3b = addImgInst("B2P25" + this._DummyText + ".png")
    s = this._DummyMap
    s.lh2c = addImgInst("B2P26" + this._DummyText + ".png")
    s = this._DummyMap
    s.rh2c = addImgInst("B2P27" + this._DummyText + ".png")
    this._UIinventory3.push(this._DummyMap)
    s = CustomMaps
    s.DesertBossLimbs = CustomMapsREAL.DesertBossLimbs()
    t = CustomMaps.DesertBossLimbs
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        CustomMaps.DesertBossLimbs[str(s)][2] /= Engine.SCALE
        CustomMaps.DesertBossLimbs[str(s)][3] /= Engine.SCALE
        setOriginForImage(
            this._UIinventory3[4][str(s)],
            round(CustomMaps.DesertBossLimbs[str(s)][2]),
            round(CustomMaps.DesertBossLimbs[str(s)][3])
        )
        if Engine.SCALE != 1:
            attachImageToActor(
                this._UIinventory3[4][str(s)],
                save.OriginPixelActor[0],
                round(
                    CustomMaps.DesertBossLimbs[str(s)][2]
                    + CustomMaps.DesertBossLimbs[str(s)][0]
                ),
                round(
                    CustomMaps.DesertBossLimbs[str(s)][3]
                    + CustomMaps.DesertBossLimbs[str(s)][1]
                ), 1
            )
            this._DummyList2 = []
            this._DummyList2.push(
                CustomMaps.DesertBossLimbs[str(s)][2]
                + CustomMaps.DesertBossLimbs[str(s)][0]
            )
            this._DummyList2.push(
                CustomMaps.DesertBossLimbs[str(s)][3]
                + CustomMaps.DesertBossLimbs[str(s)][1]
            )
        else:
            attachImageToActor(
                this._UIinventory3[4][str(s)],
                save.OriginPixelActor[0],
                floor(CustomMaps.DesertBossLimbs[str(s)][0]),
                floor(CustomMaps.DesertBossLimbs[str(s)][1]), 1
            )
            this._DummyList2 = []
            this._DummyList2.push(CustomMaps.DesertBossLimbs[str(s)][0])
            this._DummyList2.push(CustomMaps.DesertBossLimbs[str(s)][1])
        this._LimbXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._newLimbXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._LimbTXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push("unanchor")
        this._DummyList2.push(1)
        this._DummyList2.push(1)
        this._LimbT2XY[str(s)] = this._DummyList2
    this._DummyList2 = []
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._newLimbXY.none = this._DummyList2
    this._DummyList2 = []
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._LimbTXY.none = this._DummyList2
    this._DummyList = []
    for n in range(len(CustomMaps.DesertBossLimbs)):
        this._DummyList.push(0)
    t = CustomMaps.DesertBossLimbs
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        this._DummyList[floor(CustomMaps.DesertBossLimbs[str(s)][4])] = s
    for n in range(len(this._DummyList)):
        setOrderForImage(this._UIinventory3[4][str(this._DummyList[n])], n)
    this._UIinventoryOn3.push(0)
elif save.CurrentMap != 114:
    this._UIinventory3.push(0)
    this._UIinventoryOn3.push(0)
if save.CurrentMap == 114:
    this._LimbXY = new StringMap()
    this._newLimbXY = new StringMap()
    this._LimbTXY = new StringMap()
    this._LimbT2XY = new StringMap()
    this._DummyMap = new StringMap()
    if save.BossInfo[2][0] == 0:
        this._DummyText = ""
    elif save.BossInfo[2][0] == 1:
        this._DummyText = "b"
    elif save.BossInfo[2][0] == 2:
        this._DummyText = "c"
    else:
        this._DummyText = ""
    s = this._DummyMap
    s.tail = addImgInst("B3P1" + this._DummyText + ".png")
    s = this._DummyMap
    s.spikeA = addImgInst("B3P2" + this._DummyText + ".png")
    s = this._DummyMap
    s.spikeB = addImgInst("B3P3" + this._DummyText + ".png")
    s = this._DummyMap
    s.spikeC = addImgInst("B3P4" + this._DummyText + ".png")
    s = this._DummyMap
    s.saddle = addImgInst("B3P5" + this._DummyText + ".png")
    s = this._DummyMap
    s.headA = addImgInst("B3P6" + this._DummyText + ".png")
    s = this._DummyMap
    s.headC = addImgInst("B3P7" + this._DummyText + ".png")
    s = this._DummyMap
    s.headB = addImgInst("B3P8" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg1A = addImgInst("B3P9" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg1B = addImgInst("B3P10" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg2A = addImgInst("B3P11" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg2B = addImgInst("B3P12" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg2C = addImgInst("B3P18" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg3A = addImgInst("B3P13" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg3B = addImgInst("B3P14" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg4A = addImgInst("B3P15" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg4B = addImgInst("B3P16" + this._DummyText + ".png")
    s = this._DummyMap
    s.leg4C = addImgInst("B3P17" + this._DummyText + ".png")
    s = this._DummyMap
    s.headD = addImgInst("B3P19" + this._DummyText + ".png")
    this._UIinventory3.push(this._DummyMap)
    s = CustomMaps
    s.SnowBossLimbs = CustomMapsREAL.SnowBossLimbs()
    t = CustomMaps.SnowBossLimbs
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        CustomMaps.SnowBossLimbs[str(s)][2] /= Engine.SCALE
        CustomMaps.SnowBossLimbs[str(s)][3] /= Engine.SCALE
        setOriginForImage(
            this._UIinventory3[4][str(s)],
            round(CustomMaps.SnowBossLimbs[str(s)][2]),
            round(CustomMaps.SnowBossLimbs[str(s)][3])
        )
        if Engine.SCALE != 1:
            attachImageToActor(
                this._UIinventory3[4][str(s)],
                save.OriginPixelActor[0],
                round(
                    CustomMaps.SnowBossLimbs[str(s)][2]
                    + CustomMaps.SnowBossLimbs[str(s)][0]
                ),
                round(
                    -69
                    + CustomMaps.SnowBossLimbs[str(s)][3]
                    + CustomMaps.SnowBossLimbs[str(s)][1]
                ), 1
            )
            this._DummyList2 = []
            this._DummyList2.push(
                CustomMaps.SnowBossLimbs[str(s)][2]
                + CustomMaps.SnowBossLimbs[str(s)][0]
            )
            this._DummyList2.push(
                -69
                + CustomMaps.SnowBossLimbs[str(s)][3]
                + CustomMaps.SnowBossLimbs[str(s)][1]
            )
        else:
            attachImageToActor(
                this._UIinventory3[4][str(s)],
                save.OriginPixelActor[0],
                floor(CustomMaps.SnowBossLimbs[str(s)][0]),
                floor(-69 + CustomMaps.SnowBossLimbs[str(s)][1]), 1
            )
            this._DummyList2 = []
            this._DummyList2.push(CustomMaps.SnowBossLimbs[str(s)][0])
            this._DummyList2.push(-69 + CustomMaps.SnowBossLimbs[str(s)][1])
        this._LimbXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._newLimbXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._LimbTXY[str(s)] = this._DummyList2
        this._DummyList2 = []
        this._DummyList2.push(0)
        this._DummyList2.push(0)
        this._DummyList2.push("unanchor")
        this._DummyList2.push(1)
        this._DummyList2.push(1)
        this._LimbT2XY[str(s)] = this._DummyList2
    this._DummyList2 = []
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._newLimbXY.none = this._DummyList2
    this._DummyList2 = []
    this._DummyList2.push(0)
    this._DummyList2.push(0)
    this._LimbTXY.none = this._DummyList2
    this._DummyList = []
    for n in range(len(CustomMaps.SnowBossLimbs)):
        this._DummyList.push(0)
    t = CustomMaps.SnowBossLimbs
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        this._DummyList[floor(CustomMaps.SnowBossLimbs[str(s)][4])] = s
    for n in range(len(this._DummyList)):
        setOrderForImage(this._UIinventory3[4][str(this._DummyList[n])], n)
    this._UIinventoryOn3.push(0)
this._UIinventory3.push(addImgInst("Bossbase.png"))
this._UIinventoryOn3.push(0)
this._UIinventory3.push(addImgInst("Bdiff"
  + round(min(5, save.BossInfo[floor(this._GeneralInfo[4][6])][0] + 1))
  + ".png"))
this._UIinventoryOn3.push(0)
this._UIinventory3.push(addImgInst("Bkey"
  + round(min(5, this._GeneralInfo[4][6] + 1))
  + ".png"))
this._UIinventoryOn3.push(0)
this._UIinventory3.push(addImgInst("Benter.png"))
this._UIinventoryOn3.push(0)
this._UIinventory3.push(addImgInst("BossTitle"
  + round(min(5, this._GeneralInfo[4][6] + 1))
  + ".png"))
this._UIinventoryOn3.push(0)
this._UIinventory3.push(addImgInst("BossHPReset"
  + round(min(5, this._GeneralInfo[4][6] + 1))
  + ".png"))
this._UIinventoryOn3.push(0)
if this._GeneralInfo[4][0] == 1:
    attachImageToActor(this._UIinventory3[10], this.actor, floor(92
      + this._GeneralInfo[29]), 18, 1)
    AdjustImgInst("height", this._UIinventory3[10], 48)
this._UIinventory3.push(addImgInst("Blank.png"))
this._UIinventoryOn3.push(0)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_ClassPROMOTION)
)
runPeriodically(
    1000,
    v(this, this._event_EveryNsecs), this.actor
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Promo)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_BossHPbar)
)
runPeriodically(
    100,
    v(this, this._event_BossHPbar2), this.actor
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Boss0Death)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Boss1Death)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Boss2Death)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_GrassActions)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_GrassActions2)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_DesertActions)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_DesertActions2)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_SnowActions)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_BodyLinking)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_BossDoor)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_bossDoorText)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_BossDoor2)
)
```

**Uses:** `AdjustImgInst`, `Dungon`, `Talent`, `Thingies`, `addImgInst`, `addListener`, `anchorToScreen`, `push`, `set_scaleX`, `set_scaleY`, `v`  
**Reads:** `BossInfo`, `BuffsActive`, `CharacterClass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `EquipmentOrder`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `SkillLevels`, `Tasks`  
