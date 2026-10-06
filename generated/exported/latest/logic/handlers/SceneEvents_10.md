# SceneEvents_10

11 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_AddNewStuff](#_customevent_addnewstuff)
- [_customEvent_LoadAllData](#_customevent_loadalldata)
- [_customEvent_onPLAY](#_customevent_onplay)
- [_event_CharacterCreation](#_event_charactercreation)
- [_event_CreatePlayer](#_event_createplayer)
- [_event_CreationINFO](#_event_creationinfo)
- [_event_PLAY](#_event_play)
- [_event_PlayerCustomizing](#_event_playercustomizing)
- [_event_ServerReached](#_event_serverreached)
- [_event_swappages](#_event_swappages)
- [init](#init)

---

### _customEvent_AddNewStuff

**Tables:** `StatueInfo`, `TalentDescriptions`, `TalentDescriptions[*][3][0]`

```python
t = []
save.BuffsActive = t
if len(save.DialogueDefGET) != 0:
    e = save.PlayerDATABASE
    i = str(save.GetPlayersUsernames[0])
    if i in save.PlayerDATABASE:
        for s in range(65): # walks save.SkillLevelsMAX[615..679]
            this._DummyNumber = 0
            i = save.PlayerDATABASE
            r = keys(i)
            temp = len(r)
            o = 0
            while o < temp:
                i = r[o++]
                if save.PlayerDATABASE[str(i)].SkillLevelsMAX[615 + s] > this._DummyNumber:
                    this._DummyNumber = save.PlayerDATABASE[str(i)].SkillLevelsMAX[615
                      + s]
            if this._DummyNumber > 0:
                save.SkillLevelsMAX[615 + s] = this._DummyNumber
                i = keys(save.PlayerDATABASE)
                e = len(i)
                t = 0
                while t < e:
                    m = i[t++]
                    save.PlayerDATABASE[str(m)].SkillLevelsMAX[615
                      + s] = this._DummyNumber
        i = save.DialogueDefGET
        r = keys(i)
        temp = len(r)
        o = 0
        while o < temp:
            i = r[o++]
            save.DummyText = str(i)
            e = save.DialogueDefGET
            i = save.DummyText
            for s in range(len(e[i][1])):
                this._DummyRepeatIndex = s
                e = Engine.engine
                i = save.DialogueDefGET
                t = save.DummyText
                save.DummyList3 = i[t][1][floor(this._DummyRepeatIndex)]
                if save.DummyList3[0] == 4 or save.DummyList3[0] == 1:
                    save.DummyList2 = []
                    for m in range(len(save.DummyList3[3])):
                        if save.DummyList3[0] == 4:
                            save.DummyList2.push(save.DummyList3[3][m][3])
                        elif save.DummyList3[0] == 1:
                            save.DummyList2.push(0)
                    i = save.QuestStatus
                    t = str(save.DummyList3[8])
                    i[t] = save.DummyList2
                    e = save.QuestComplete
                    t = str(save.DummyList3[8])
                    e[t] = -1
                    s = save.PlayerDATABASE
                    d = s[str(save.GetPlayersUsernames[0])].QuestStatus
                    l = str(save.DummyList3[8])
                    if l not in d:
                        i = save.PlayerDATABASE
                        i = keys(i)
                        e = len(i)
                        t = 0
                        while t < e:
                            m = i[t++]
                            d = save.PlayerDATABASE[str(m)].QuestComplete
                            l = str(save.DummyList3[8])
                            if l not in save.PlayerDATABASE[str(m)].QuestComplete:
                                s = save.PlayerDATABASE[str(m)].QuestStatus
                                l = str(save.DummyList3[8])
                                s[l] = FirebaseStorage.deepCopyList(save.DummyList2)
                                s = save.PlayerDATABASE[str(m)].QuestComplete
                                s[str(save.DummyList3[8])] = -1
        for s in range(len(CustomLists.TalentDescriptions)):
            if CustomLists.TalentDescriptions[s][3][0] == 1:
                e = save.PlayerDATABASE
                i = str(save.GetPlayersUsernames[0])
                if str(s) not in e[i].AttackCooldowns:
                    i = save.PlayerDATABASE
                    r = keys(i)
                    temp = len(r)
                    o = 0
                    while o < temp:
                        i = r[o++]
                        save.PlayerDATABASE[str(i)].AttackCooldowns[str(s)] = 0
        for s in range(len(CustomLists.StatueInfo)):
            e = save.PlayerDATABASE
            i = str(save.GetPlayersUsernames[0])
            if s >= len(e[i].StatueLevels):
                i = save.PlayerDATABASE
                r = keys(i)
                temp = len(r)
                o = 0
                while o < temp:
                    i = r[o++]
                    this._dummyList = []
                    this._dummyList.push(0)
                    this._dummyList.push(0)
                    save.PlayerDATABASE[str(i)].StatueLevels.push(this._dummyList)
        e = save.PlayerDATABASE
        i = str(save.GetPlayersUsernames[0])
        if e[i].QuestComplete.Secretkeeper1 == 1:
            save.DummyList2 = []
            save.DummyList2.push(0)
            i = save.PlayerDATABASE
            r = keys(i)
            temp = len(r)
            o = 0
            while o < temp:
                i = r[o++]
                e = save.PlayerDATABASE[str(i)].QuestStatus
                e.Secretkeeper1 = save.DummyList2
                save.PlayerDATABASE[str(i)].QuestComplete.Secretkeeper1 = 1
i = save.PlayerDATABASE
r = keys(i)
temp = len(r)
o = 0
while o < temp:
    i = r[o++]
    if len(save.PlayerDATABASE[str(i)].OptionsList) < 34:
        save.PlayerDATABASE[str(i)].OptionsList.push(1)
i = CustomMaps.AccountWideQuests
r = keys(i)
temp = len(r)
o = 0
while o < temp:
    i = r[o++]
    t = str(CustomMaps.AccountWideQuests[str(i)][0])
    save.DummyText = t
    e = CustomMaps.AccountWideQuests[str(i)][1]
    save.DummyNumber = e
    d = CustomMaps.AccountWideQuests[str(i)][2]
    save.DummyNumber2 = d
    n = 0
    g = len(save.GetPlayersUsernames)
    while n < g:
        s = n++
        e = save.PlayerDATABASE
        i = str(save.GetPlayersUsernames[s])
        if i in save.PlayerDATABASE:
            i = save.PlayerDATABASE
            i = i[str(save.GetPlayersUsernames[s])].QuestComplete
            e = save.DialogueDefGET
            t = save.DummyText
            t = str(e[t][1][floor(save.DummyNumber)][8])
            if i[t] == 1:
                i = save.PlayerDATABASE
                i = keys(i)
                e = len(i)
                t = 0
                while t < e:
                    m = i[t++]
                    s = save.PlayerDATABASE[str(m)].QuestComplete
                    d = save.DialogueDefGET
                    l = save.DummyText
                    l = str(d[l][1][floor(save.DummyNumber)][8])
                    if s[l] != 1:
                        d = save.PlayerDATABASE[str(m)].QuestComplete
                        s = save.DialogueDefGET
                        l = save.DummyText
                        d[str(s[l][1][floor(save.DummyNumber)][8])] = 1
                        if save.DummyNumber2 == 1:
                            s = save.PlayerDATABASE[str(m)].NPCdialogue
                            d = save.DummyText
                            n = save.PlayerDATABASE[str(m)].NPCdialogue
                            n = n[save.DummyText]
                            g = save.DialogueDefGET
                            n = max(
                                n,
                                g[save.DummyText][1][floor(save.DummyNumber)][1]
                            )
                            s[d] = n
                        else:
                            n = save.PlayerDATABASE[str(m)].NPCdialogue
                            n[save.DummyText] = 9999
                break
i = save.PlayerDATABASE
r = keys(i)
temp = len(r)
o = 0
while o < temp:
    i = r[o++]
    save.DummyNumber4 = len(save.PlayerDATABASE[str(i)].KillsLeft2Advance)
    if save.DummyNumber4 < len(save.KillsLeft2Advance):
        for index in range(round(len(save.KillsLeft2Advance) - save.DummyNumber4)):
            this._DummyRepeatIndex = index + save.DummyNumber4
            save.PlayerDATABASE[str(i)].KillsLeft2Advance.push(save.KillsLeft2Advance[floor(this._DummyRepeatIndex)])
    e = 0
    while e < len(save.KillsLeft2Advance):
        this._DummyRepeatIndex = e++
        for index2 in range(len(save.KillsLeft2Advance[floor(this._DummyRepeatIndex)])):
            KillsLeft2Advance_entry = save.KillsLeft2Advance[floor(this._DummyRepeatIndex)][index2]
            if KillsLeft2Advance_entry < save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(this._DummyRepeatIndex)][index2]:
                save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(this._DummyRepeatIndex)][index2] = KillsLeft2Advance_entry
            elif not (null != save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(this._DummyRepeatIndex)][index2]
                and "nan" != str(save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(this._DummyRepeatIndex)][index2]).toLowerCase()):
                save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(this._DummyRepeatIndex)][index2] = KillsLeft2Advance_entry
    if len(save.PlayerDATABASE[str(i)].KillsLeft2Advance[17]) < 1:
        save.PlayerDATABASE[str(i)].KillsLeft2Advance[17].push(0)
i = save.PlayerDATABASE
r = keys(i)
temp = len(r)
o = 0
while o < temp:
    i = r[o++]
    if len(save.PlayerDATABASE[str(i)].OptionsList) < 34:
        save.PlayerDATABASE[str(i)].OptionsList.push(1)
```

**Uses:** `push`, `toLowerCase`  
**Reads:** `BuffsActive`, `CustomLists`, `CustomMaps`, `DialogueDefGET`, `DummyList2`, `DummyList3`, `DummyNumber`, `DummyNumber2`, `DummyNumber4`, `DummyText`, `GetPlayersUsernames`, `KillsLeft2Advance`, `PlayerDATABASE`, `QuestComplete`, `QuestStatus`, `SkillLevelsMAX`  

### _customEvent_LoadAllData

**Tables:** `EvolvingBundles`, `EvolvingBundles[*][4]`

```python
this._CloudLoadComplete = 1
e = 0
t = save.GetPlayersUsernames
while e < len(t):
    i = t[e]
    e += 1
    s = save.PlayerDATABASE
    if str(i) not in save.PlayerDATABASE:
        r = save.PlayerDATABASE
        temp = str(i)
        r[temp] = new StringMap()
        save.DummyText2 = str(add_new_player_to_database(str(i)))
b = keys(save.PlayerDATABASE)
p = len(b)
N = 0
while N < p:
    i = b[N++]
    if i not in save.GetPlayersUsernames:
        m = save.PlayerDATABASE
        temp = str(i)
        if temp in save.PlayerDATABASE:
            deletem[temp]
if this._MergePrevent[0] != save.GetPlayersUsernames[0]:
    this._MergePrevent[1] = 1
if FirebaseStorage.getLoad("CloudsaveTimer") >= save.CloudsaveTimer:
    if FirebaseStorage.getLoad("CSver") >= 2:
        if len(save.GetPlayersUsernames) > 0:
            s = save.PlayerDATABASE
            if s[str(save.GetPlayersUsernames[0])].Lv0[0] < 10
                and save.MonsterRespawnTime[149] <= 0:
                save.MonsterRespawnTime[149] = 600
                for index in range(30): # walks save.MonsterRespawnTime[468..497]
                    save.MonsterRespawnTime[468 + index] = 600
        b = keys(save.PlayerDATABASE)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            this._pNAME = str(i)
            this._pID = save.GetPlayersUsernames.indexOf(i)
            if FirebaseStorage.getLoad("CharSAVED_" + this._pID) != -1
                and "superdude2" != i:
                s = save.PlayerDATABASE[str(i)]
                s.AFKtarget = FirebaseStorage.getLoadString("AFKtarget_" + this._pID)
                r = save.PlayerDATABASE[str(i)]
                r.AnvilPA = FirebaseStorage.getLoadList("AnvilPA_" + this._pID)
                y = save.PlayerDATABASE[str(i)]
                y.AnvilPAselect = FirebaseStorage.getLoadList("AnvilPAselect_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].AnvilPAstats = FirebaseStorage.getLoadList("AnvilPAstats_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].AttackLoadout = FirebaseStorage.getLoadJsonList("AttackLoadout_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].BuffsActive = FirebaseStorage.getLoadList("BuffsActive_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].CharacterClass = FirebaseStorage.getLoad("CharacterClass_"
                  + this._pID)
                if FirebaseStorage.getLoad("CSver") >= 3.5:
                    save.PlayerDATABASE[str(i)].AttackCooldowns = FirebaseStorage.getLoadMap("AtkCD_"
                      + this._pID)
                save.PlayerDATABASE[str(i)].CurrentMap = FirebaseStorage.getLoad("CurrentMap_"
                  + this._pID)
                this._DummyNumber = FirebaseStorage.getLoad("EMmLENGTH0_" + this._pID)
                save.PlayerDATABASE[str(i)].EquipmentMap[0] = FirebaseStorage.getLoadSparseList("EMm0_"
                  + this._pID, round(this._DummyNumber))
                this._DummyNumber = FirebaseStorage.getLoad("EMmLENGTH1_" + this._pID)
                save.PlayerDATABASE[str(i)].EquipmentMap[1] = FirebaseStorage.getLoadSparseList("EMm1_"
                  + this._pID, round(this._DummyNumber))
                save.PlayerDATABASE[str(i)].EquipmentOrder = FirebaseStorage.getLoadList("EquipOrder_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].EquipmentQuantity = FirebaseStorage.getLoadList("EquipQTY_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].Exp0 = FirebaseStorage.getLoadList("Exp0_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].ExpReq0 = FirebaseStorage.getLoadList("ExpReq0_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].FoodSlotsOwned = FirebaseStorage.getLoad("FoodSlO_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].FoodCooldowns = FirebaseStorage.getLoadList("FoodCD_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].InvBagsUsed = FirebaseStorage.getLoadMap("InvBagsUsed_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].InventoryOrder = FirebaseStorage.getLoadList("InventoryOrder_"
                  + this._pID)
                this._DummyNumber = FirebaseStorage.getLoad("IMmLENGTH_" + this._pID)
                save.PlayerDATABASE[str(i)].ItemMap = FirebaseStorage.getLoadSparseList("IMm_"
                  + this._pID, round(this._DummyNumber))
                save.PlayerDATABASE[str(i)].ItemQuantity = FirebaseStorage.getLoadList("ItemQTY_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].KillsLeft2Advance = FirebaseStorage.getLoadJsonList("KLA_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].Lv0 = FirebaseStorage.getLoadList("Lv0_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].MaxCarryCap = FirebaseStorage.getLoadMap("MaxCarryCap_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].Money = FirebaseStorage.getLoad("Money_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].NPCdialogue = FirebaseStorage.getLoadMap("NPCdialogue_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].ObolEquippedOrder = FirebaseStorage.getLoadList("ObolEqO0_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].OptionsList = FirebaseStorage.getLoadList("OptL_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].OptionsList[11] = FirebaseStorage.getLoadList("OptL2_"
                  + this._pID)[0]
                save.PlayerDATABASE[str(i)].OptionsList[13] = FirebaseStorage.getLoadList("OptL2_"
                  + this._pID)[1]
                for index2 in range(len(FirebaseStorage.getLoadJsonList("POu_" + this._pID))):
                    save.PlayerDATABASE[str(i)].PostOfficeInfo[index2][0] = FirebaseStorage.getLoadJsonList("POu_"
                      + this._pID)[index2]
                save.PlayerDATABASE[str(i)].PlayerAwayTime = 1000
                  * FirebaseStorage.getLoad("PTimeAway_" + this._pID)
                Re = keys(save.PersonalValuesMap)
                ye = len(Re)
                Ae = 0
                while Ae < ye:
                    Ge = Re[Ae++]
                    if "FishingToolkit" == Ge or "StatList" == Ge:
                        save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)] = FirebaseStorage.getLoadList("PV"
                          + Ge + "temp" + this._pID)
                    elif "StarSign" == Ge:
                        if FirebaseStorage.getLoad("CSver") >= 4:
                            save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)] = FirebaseStorage.getLoadString("PVt"
                              + Ge + "temp" + this._pID)
                            if "" == save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)]:
                                save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)] = str(FirebaseStorage.getLoad("PV"
                                  + Ge + "temp" + this._pID))
                                if "-1" == save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)]:
                                    save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)] = "0"
                        else:
                            save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)] = str(FirebaseStorage.getLoad("PV"
                              + Ge + "temp" + this._pID))
                    else:
                        save.PlayerDATABASE[this._pNAME].PersonalValuesMap[str(Ge)] = FirebaseStorage.getLoad("PV"
                          + Ge + "temp" + this._pID)
                save.PlayerDATABASE[str(i)].QuestComplete = FirebaseStorage.getLoadMap("QuestComplete_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].QuestStatus = FirebaseStorage.getLoadMap("QuestStatus_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].QuestHelperMenu = FirebaseStorage.getLoadList("QuestHm_"
                  + this._pID)
                save.PlayerDATABASE[str(i)].RespawnTime = FirebaseStorage.getLoad("RespTime_"
                  + this._pID)
                for index3 in range(len(save.PlayerDATABASE[this._pNAME].SkillLevels)):
                    save.PlayerDATABASE[this._pNAME].SkillLevels[index3] = 0
                save.DummyMap = FirebaseStorage.getLoadMap("SL_" + this._pID)
                if len(save.DummyMap) != 0:
                    Qe = 0
                    while Qe < len(Xe):
                        Ke = keys(Ye)[Qe++]
                        save.PlayerDATABASE[this._pNAME].SkillLevels[floor(Ke)] = save.DummyMap[str(Ke)]
                save.DummyMap = FirebaseStorage.getLoadMap("SM_" + this._pID)
                if len(save.DummyMap) != 0:
                    tt = 0
                    while tt < len($e):
                        it = keys(je)[tt++]
                        save.PlayerDATABASE[this._pNAME].SkillLevelsMAX[floor(it)] = save.DummyMap[str(it)]
                save.DummyMap = new StringMap()
                save.PlayerDATABASE[str(i)].StatueLevels = FirebaseStorage.getLoadJsonList("StatueLevels_"
                  + this._pID)
        if FirebaseStorage.getLoad("DoOnceREAL") != -1:
            save.DoOnceREAL = FirebaseStorage.getLoad("DoOnceREAL")
        save.AnvilCraftStatus = FirebaseStorage.getLoadJsonList("AnvilCraftStatus")
        save.BGselected = FirebaseStorage.getLoad("BGsel")
        save.BGunlocked = FirebaseStorage.getLoadList("BGunlocked")
        save.BossInfo = FirebaseStorage.getLoadList("BossInfo")
        save.BribeStatus = FirebaseStorage.getLoadList("BribeStatus")
        save.BugInfo = FirebaseStorage.getLoadJsonList("BugInfo")
        save.BundlesReceived = FirebaseStorage.getLoadMap("BundlesReceived")
        save.CauldronBubbles = FirebaseStorage.getLoadJsonList("CauldronBubbles")
        save.CauldronJobs[0] = FirebaseStorage.getLoadJsonList("CauldronJobs0")
        save.CauldronJobs[1] = FirebaseStorage.getLoadJsonList("CauldronJobs1")
        save.CauldronP2W = FirebaseStorage.getLoadJsonList("CauldronP2W")
        this._DummyNumber = FirebaseStorage.getLoad("CMmLENGTH")
        save.ChestMap = FirebaseStorage.getLoadSparseList("CMm", round(this._DummyNumber))
        save.ChestOrder = FirebaseStorage.getLoadList("ChestOrder")
        m = Engine.engine
        save.ChestQuantity = FirebaseStorage.getLoadList("ChestQuantity")
        b = keys(save.CurrenciesOwned)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            if "NPC" == i:
                if FirebaseStorage.getLoad("CSver") >= 6.4:
                    s = save.CurrenciesOwned
                    s[str(i)] = FirebaseStorage.getLoadList("CY" + i)
            elif "KeysAll" == i or "TalentPoints" == i:
                r = save.CurrenciesOwned
                r[str(i)] = FirebaseStorage.getLoadList("CY" + i)
            else:
                y = save.CurrenciesOwned
                y[str(i)] = FirebaseStorage.getLoad("CY" + i)
        save.CloudsaveTimer = FirebaseStorage.getLoad("CloudsaveTimer")
        save.ForgeIntervalProgress = FirebaseStorage.getLoadList("ForgeIntProg")
        save.ForgeItemOrder = FirebaseStorage.getLoadList("ForgeItemOrder")
        save.ForgeItemQuantity = FirebaseStorage.getLoadList("ForgeItemQty")
        m = Engine.engine
        save.FurnaceLevels = FirebaseStorage.getLoadList("ForgeLV")
        b = keys(save.FamilyValuesMap)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            if "FishingToolkitOwned" == i
                or "ColosseumHighscores" == i
                or "MinigameHiscores" == i
                or "Fillerz" == i:
                s = save.FamilyValuesMap
                s[str(i)] = FirebaseStorage.getLoadList("FamVal" + i)
            else:
                r = save.FamilyValuesMap
                r[str(i)] = FirebaseStorage.getLoad("FamVal" + i)
        save.FamilyValuesMap.SwapPlayerStatus = "Swap"
        save.GemItemsPurchased = FirebaseStorage.getLoadJsonList("GemItemsPurchased")
        save.GemsOwned = FirebaseStorage.getLoad("GemsOwned")
        save.GemsPacksPurchased = FirebaseStorage.getLoadList("GemsPacksPurchased")
        save.HintStatus = FirebaseStorage.getLoadJsonList("HintStatus")
        save.InvStorageUsed = FirebaseStorage.getLoadMap("InvStorageUsed")
        save.MoneyBANK = FirebaseStorage.getLoad("MoneyBANK")
        save.ObolEquippedOrder[1] = FirebaseStorage.getLoadList("ObolEqO1")
        save.ObolEquippedOrder[2] = FirebaseStorage.getLoadList("ObolEqO2")
        save.ObolInventoryOrder = FirebaseStorage.getLoadList("ObolInvOr")
        save.ObolInventorySlotsOwned = FirebaseStorage.getLoadList("ObolInvOwn")
        save.OptionsListAccount = FirebaseStorage.getLoadList("OptLacc")
        save.PostOfficeInfo[0] = FirebaseStorage.getLoadList("PostOfficeInfo0")
        save.PostOfficeInfo[1] = FirebaseStorage.getLoadList("PostOfficeInfo1")
        save.PostOfficeInfo[2] = FirebaseStorage.getLoadList("PostOfficeInfo2")
        save.ServerGemsReceived = FirebaseStorage.getLoad("ServerGemsReceived")
        save.ShopStock = FirebaseStorage.getLoadList("ShopStock")
        save.StampLevel = FirebaseStorage.getLoadList("StampLv")
        save.StampLevelMAX = FirebaseStorage.getLoadList("StampLvM")
        save.StarSignsUnlocked = FirebaseStorage.getLoadMap("StarSg")
        save.TimeAway = FirebaseStorage.getLoadMap("TimeAway")
        save.CauldronInfo = FirebaseStorage.getLoadList("CauldronInfo")
        save.CauldronInfo[8] = []
        if len(save.CauldronInfo[8]) < 8:
            for index4 in range(round(8 - len(save.CauldronInfo[8]))):
                save.DummyList2 = []
                save.DummyList = []
                save.DummyList.push(0)
                save.DummyList.push(0)
                save.DummyList2.push(save.DummyList)
                save.DummyList = []
                save.DummyList.push(0)
                save.DummyList.push(0)
                save.DummyList2.push(save.DummyList)
                save.DummyList = []
                save.DummyList.push(0)
                save.DummyList.push(0)
                save.DummyList2.push(save.DummyList)
                save.DummyList = []
                save.DummyList.push(0)
                save.DummyList.push(0)
                save.DummyList2.push(save.DummyList)
                save.CauldronInfo[8].push(save.DummyList2)
        for R in range(32):
            save.CauldronInfo[8][floor(R
              / 4)][round(R - 4 * floor(R
              / 4))][0] = FirebaseStorage.getLoadList("CauldUpgXPs")[R]
            save.CauldronInfo[8][floor(R
              / 4)][round(R - 4 * floor(R
              / 4))][1] = FirebaseStorage.getLoadList("CauldUpgLVs")[R]
    if FirebaseStorage.getLoad("CSver") >= 3:
        save.Tasks[0] = FirebaseStorage.getLoadJsonList("TaskZZ0")
        save.Tasks[1] = FirebaseStorage.getLoadJsonList("TaskZZ1")
        save.Tasks[2] = FirebaseStorage.getLoadJsonList("TaskZZ2")
        save.Tasks[3] = FirebaseStorage.getLoadJsonList("TaskZZ3")
        save.Tasks[4] = FirebaseStorage.getLoadJsonList("TaskZZ4")
        save.Tasks[5] = FirebaseStorage.getLoadJsonList("TaskZZ5")
        b = keys(save.PlayerDATABASE)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            this._pNAME = str(i)
            this._pID = save.GetPlayersUsernames.indexOf(i)
            if FirebaseStorage.getLoad("CharSAVED_" + this._pID) != -1:
                s = save.PlayerDATABASE[str(i)]
                s.CardEquip = FirebaseStorage.getLoadList("CardEquip_" + this._pID)
                if len(save.PlayerDATABASE[str(i)].CardEquip) == 0:
                    g = []
                    r = save.PlayerDATABASE[str(i)]
                    save.PlayerDATABASE[str(i)].CardEquip = g
                    for index5 in range(12):
                        save.PlayerDATABASE[str(i)].CardEquip.push("B")
        save.Cards[0] = FirebaseStorage.getLoadMap("Cards0")
        save.Cards[1] = FirebaseStorage.getLoadJsonList("Cards1")
    if FirebaseStorage.getLoad("CSver") >= 4:
        save.GuildTasks = FirebaseStorage.getLoadJsonList("Guild")
    if FirebaseStorage.getLoad("CSver") >= 4.1:
        save.StarSignProg = FirebaseStorage.getLoadJsonList("SSprog")
    if FirebaseStorage.getLoad("CSver") >= 5:
        b = keys(save.PlayerDATABASE)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            this._pNAME = str(i)
            this._pID = save.GetPlayersUsernames.indexOf(i)
            if FirebaseStorage.getLoad("CharSAVED_" + this._pID) >= 2:
                s = save.PlayerDATABASE[str(i)]
                s.CSetEq = new StringMap()
                r = save.PlayerDATABASE[str(i)]
                r.CSetEq = FirebaseStorage.getLoadMap("CSetEq_" + this._pID)
    if FirebaseStorage.getLoad("CSver") >= 5.5:
        save.SteamAchieve = FirebaseStorage.getLoadJsonList("SteamAchieve")
    if FirebaseStorage.getLoad("CSver") >= 6:
        save.Refinery = FirebaseStorage.getLoadJsonList("Refinery")
        save.TotemInfo = FirebaseStorage.getLoadJsonList("TotemInfo")
        m = Engine.engine
        save.PrayersUnlocked = FirebaseStorage.getLoadJsonList("PrayOwned")
        b = keys(save.PlayerDATABASE)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            this._pNAME = str(i)
            this._pID = save.GetPlayersUsernames.indexOf(i)
            if FirebaseStorage.getLoad("CharSAVED_" + this._pID) >= 2:
                s = save.PlayerDATABASE[str(i)]
                s.Prayers = FirebaseStorage.getLoadJsonList("Prayers_" + this._pID)
                r = save.PlayerDATABASE[str(i)]
                r.PlayerStuff = FirebaseStorage.getLoadJsonList("PlayerStuff_"
                  + this._pID)
                y = save.PlayerDATABASE[str(i)]
                y.PldTraps = FirebaseStorage.getLoadJsonList("PldTraps_" + this._pID)
    if FirebaseStorage.getLoad("CSver") >= 6.1:
        save.CogOrder = FirebaseStorage.getLoadJsonList("CogO")
        if FirebaseStorage.getLoad("CSver") >= 29:
            save.CogMap = FirebaseStorage.getLoadSparseList("CogM", 252)
        else:
            save.CogMap = FirebaseStorage.getLoadSparseList("CogM", 228)
            while len(save.CogMap) < 252:
                save.CogMap.push(new StringMap())
        save.FlagUnlock = FirebaseStorage.getLoadJsonList("FlagU")
        save.FlagsPlaced = FirebaseStorage.getLoadJsonList("FlagP")
        save.TowerInfo = FirebaseStorage.getLoadJsonList("Tower")
        save.ShrineInfo = FirebaseStorage.getLoadJsonList("Shrine")
        save.Printer = FirebaseStorage.getLoadJsonList("Print")
    if FirebaseStorage.getLoad("CSver") >= 6.2:
        save.SaltLick = FirebaseStorage.getLoadJsonList("SaltLick")
    if FirebaseStorage.getLoad("CSver") >= 6.3:
        save.ObolInventoryMap[0] = FirebaseStorage.getLoadSparseList("ObolInvMAP_0", len(save.ObolInventoryOrder[0]))
        save.ObolInventoryMap[1] = FirebaseStorage.getLoadSparseList("ObolInvMAP_1", len(save.ObolInventoryOrder[1]))
        save.ObolInventoryMap[2] = FirebaseStorage.getLoadSparseList("ObolInvMAP_2", len(save.ObolInventoryOrder[2]))
        save.ObolInventoryMap[3] = FirebaseStorage.getLoadSparseList("ObolInvMAP_3", len(save.ObolInventoryOrder[3]))
        save.ObolEquippedMap[1] = FirebaseStorage.getLoadSparseList("ObolEqMAPz1", 24)
        save.ObolEquippedMap[2] = FirebaseStorage.getLoadSparseList("ObolEqMAPz2", 3)
        b = keys(save.PlayerDATABASE)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            this._pNAME = str(i)
            this._pID = save.GetPlayersUsernames.indexOf(i)
            if FirebaseStorage.getLoad("CharSAVED_" + this._pID) >= 2:
                s = save.PlayerDATABASE[str(i)]
                s.ObolEquippedMap = FirebaseStorage.getLoadSparseList("ObolEqMAP_"
                  + this._pID, 21)
    if FirebaseStorage.getLoad("CSver") >= 6.44:
        save.StatueG = FirebaseStorage.getLoadJsonList("StuG")
    if FirebaseStorage.getLoad("CSver") >= 6.51:
        save.DungUpg = FirebaseStorage.getLoadJsonList("DungUpg")
    if FirebaseStorage.getLoad("CSver") >= 6.61:
        save.AchieveReg = FirebaseStorage.getLoadJsonList("AchieveReg")
    if FirebaseStorage.getLoad("CSver") >= 6.7:
        save.ArcadeUpg = FirebaseStorage.getLoadJsonList("ArcadeUpg")
        save.ArcUnclaim = FirebaseStorage.getLoadMap("ArcUnclaim")
    if FirebaseStorage.getLoad("CSver") >= 7:
        save.Cooking = FirebaseStorage.getLoadJsonList("Cooking")
        save.Meals = FirebaseStorage.getLoadJsonList("Meals")
        save.Pets = FirebaseStorage.getLoadJsonList("Pets")
        save.PetsStored = FirebaseStorage.getLoadJsonList("PetsStored")
        save.Territory = FirebaseStorage.getLoadJsonList("Territory")
        save.Breeding = FirebaseStorage.getLoadJsonList("Breeding")
        save.Lab = FirebaseStorage.getLoadJsonList("Lab")
    if FirebaseStorage.getLoad("CSver") >= 8:
        save.Captains = FirebaseStorage.getLoadJsonList("Captains")
        save.Boats = FirebaseStorage.getLoadJsonList("Boats")
        save.Sailing = FirebaseStorage.getLoadJsonList("Sailing")
        save.SailChests = FirebaseStorage.getLoadJsonList("SailChests")
        save.GamingSprout = FirebaseStorage.getLoadJsonList("GamingSprout")
        save.Gaming = FirebaseStorage.getLoadList("Gaming")
        save.Divinity = FirebaseStorage.getLoadList("Divinity")
    if FirebaseStorage.getLoad("CSver") >= 9:
        save.Atoms = FirebaseStorage.getLoadList("Atoms")
    if FirebaseStorage.getLoad("CSver") >= 10:
        save.PrinterXtra = FirebaseStorage.getLoadList("PrinterXtra")
    if FirebaseStorage.getLoad("CSver") >= 11:
        save.Rift = FirebaseStorage.getLoadList("Rift")
    if FirebaseStorage.getLoad("CSver") >= 12:
        save.WeeklyBoss = FirebaseStorage.getLoadMap("WeeklyBoss")
    if FirebaseStorage.getLoad("CSver") >= 13:
        save.Dream = FirebaseStorage.getLoadList("Dream")
    if FirebaseStorage.getLoad("CSver") >= 14:
        save.FarmPlot = FirebaseStorage.getLoadJsonList("FarmPlot")
        save.FarmCrop = FirebaseStorage.getLoadMap("FarmCrop")
        save.FarmUpg = FirebaseStorage.getLoadList("FarmUpg")
        save.Ninja = FirebaseStorage.getLoadJsonList("Ninja")
        save.Summon = FirebaseStorage.getLoadJsonList("Summon")
    if FirebaseStorage.getLoad("CSver") >= 16:
        b = keys(save.PlayerDATABASE)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            this._pNAME = str(i)
            this._pID = save.GetPlayersUsernames.indexOf(i)
            s = save.PlayerDATABASE[str(i)]
            s.CardPreset = FirebaseStorage.getLoadJsonList("CardPreset_" + this._pID)
            r = save.PlayerDATABASE[str(i)]
            r.LockedSlots = FirebaseStorage.getLoadList("LockedSlots_" + this._pID)
        b = keys(save.PlayerDATABASE)
        p = len(b)
        N = 0
        while N < p:
            i = b[N++]
            this._pNAME = str(i)
            this._pID = save.GetPlayersUsernames.indexOf(i)
            if FirebaseStorage.getLoad("CharSAVED_" + this._pID) >= 5:
                s = save.PlayerDATABASE[str(i)]
                if "TalPresetATTACKS" not in save.PlayerDATABASE[str(i)]:
                    o = []
                    r = save.PlayerDATABASE[str(i)]
                    save.PlayerDATABASE[str(i)].TalPresetATTACKS = o
                    save.DummyList2 = []
                    for index6 in range(len(save.AttackLoadout)): # walks save.DummyList2[0..len(save.AttackLoadout) - 1]
                        save.DummyList2.push([])
                        save.DummyList2[index6].push("Null")
                        save.DummyList2[index6].push("Null")
                        save.DummyList2[index6].push("Null")
                        save.DummyList2[index6].push("Null")
                        save.DummyList2[index6].push("Null")
                        save.DummyList2[index6].push("Null")
                    save.PlayerDATABASE[str(i)].TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
                    save.PlayerDATABASE[str(i)].TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
                    save.PlayerDATABASE[str(i)].TalPresetATTACKS[floor(save.PlayerDATABASE[str(i)].PlayerStuff[1])] = FirebaseStorage.deepCopyList(save.PlayerDATABASE[str(i)].AttackLoadout)
                save.PlayerDATABASE[str(i)].TalPresetATTACKS[floor(1
                  - save.PlayerDATABASE[str(i)].PlayerStuff[1])] = FirebaseStorage.getLoadJsonList("AttackLoadoutpre_"
                  + this._pID)
                y = save.PlayerDATABASE[str(i)]
                if "TalPresetLISTS" not in save.PlayerDATABASE[str(i)]:
                    save.PlayerDATABASE[str(i)].TalPresetLISTS = []
                    save.DummyList2 = []
                    for index7 in range(len(save.SkillLevels)):
                        save.DummyList2.push(0)
                    save.PlayerDATABASE[str(i)].TalPresetLISTS.push(FirebaseStorage.deepCopyList(save.DummyList2))
                    save.PlayerDATABASE[str(i)].TalPresetLISTS.push(FirebaseStorage.deepCopyList(save.DummyList2))
                    save.PlayerDATABASE[str(i)].TalPresetLISTS[floor(save.PlayerDATABASE[str(i)].PlayerStuff[1])] = FirebaseStorage.deepCopyList(save.PlayerDATABASE[str(i)].SkillLevels)
                for index8 in range(len(save.PlayerDATABASE[this._pNAME].TalPresetLISTS[floor(1 - save.PlayerDATABASE[str(i)].PlayerStuff[1])])):
                    save.PlayerDATABASE[this._pNAME].TalPresetLISTS[floor(1
                      - save.PlayerDATABASE[str(i)].PlayerStuff[1])][index8] = 0
                save.DummyMap = FirebaseStorage.getLoadMap("SLpre_" + this._pID)
                if len(save.DummyMap) != 0:
                    Re = keys(save.DummyMap)
                    ye = len(Re)
                    Ae = 0
                    while Ae < ye:
                        Ge = Re[Ae++]
                        save.PlayerDATABASE[this._pNAME].TalPresetLISTS[floor(1
                          - save.PlayerDATABASE[this._pNAME].PlayerStuff[1])][floor(Ge)] = save.DummyMap[str(Ge)]
    if FirebaseStorage.getLoad("CSver") >= 17:
        save.KRbest = FirebaseStorage.getLoadMap("KRbest")
    if FirebaseStorage.getLoad("CSver") >= 18:
        save.FarmRank = FirebaseStorage.getLoadJsonList("FarmRank")
    if FirebaseStorage.getLoad("CSver") >= 19:
        save.Holes = FirebaseStorage.getLoadJsonList("Holes")
    if FirebaseStorage.getLoad("CSver") >= 20:
        save.Grimoire = FirebaseStorage.getLoadList("Grimoire")
    if FirebaseStorage.getLoad("CSver") >= 21:
        save.Ribbon = FirebaseStorage.getLoadList("Ribbon")
    if FirebaseStorage.getLoad("CSver") >= 22:
        save.UpgVault = FirebaseStorage.getLoadList("UpgVault")
    if FirebaseStorage.getLoad("CSver") >= 23:
        save.Jars = FirebaseStorage.getLoadJsonList("Jars")
    if FirebaseStorage.getLoad("CSver") >= 24:
        save.Compass = FirebaseStorage.getLoadJsonList("Compass")
    if FirebaseStorage.getLoad("CSver") >= 25:
        save.Arcane = FirebaseStorage.getLoadList("Arcane")
    if FirebaseStorage.getLoad("CSver") >= 26:
        save.MapBon = FirebaseStorage.getLoadJsonList("MapBon")
        save.Tess = FirebaseStorage.getLoadJsonList("Tess")
    if FirebaseStorage.getLoad("CSver") >= 27:
        save.Spelunk = FirebaseStorage.getLoadJsonList("Spelunk")
    if FirebaseStorage.getLoad("CSver") >= 28:
        save.Bubba = FirebaseStorage.getLoadJsonList("Bubba")
    if FirebaseStorage.getLoad("CSver") >= 29:
        save.Research = FirebaseStorage.getLoadJsonList("Research")
    if FirebaseStorage.getLoad("CSver") >= 30:
        save.Sushi = FirebaseStorage.getLoadJsonList("Sushi")
    if FirebaseStorage.getLoad("CSver") >= 31:
        save.GreenStacks = FirebaseStorage.getLoadList("GreenStacks")
    if FirebaseStorage.getLoad("CSver") >= 32:
        save.CookMaster = FirebaseStorage.getLoadJsonList("CookMaster")
    if FirebaseStorage.getLoad("CSver") >= 33:
        save.RoyalG = FirebaseStorage.getLoadJsonList("RoyalG")
        save.RoyalMaps = FirebaseStorage.getLoadJsonList("RoyalMaps")
initialize1()
this._DummyGEMS = max(FirebaseStorage.getLoad("ServerGems"), 0)
save.GemsOwned += max(this._DummyGEMS - save.ServerGemsReceived, 0)
m = Engine.engine
save.ServerGemsReceived = max(save.ServerGemsReceived, this._DummyGEMS)
if save.BundlesReceived.bun_a != 1 and FirebaseStorage.getLoad("bun_a") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_a")
if save.BundlesReceived.bun_b != 1 and FirebaseStorage.getLoad("bun_b") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_b")
if save.BundlesReceived.bun_c != 1 and FirebaseStorage.getLoad("bun_c") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_c")
if save.BundlesReceived.bun_d != 1 and FirebaseStorage.getLoad("bun_d") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_d")
if save.BundlesReceived.bun_e != 1 and FirebaseStorage.getLoad("bun_e") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_e")
if save.BundlesReceived.bun_f != 1 and FirebaseStorage.getLoad("bun_f") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_f")
if save.BundlesReceived.bun_g != 1 and FirebaseStorage.getLoad("bun_g") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_g")
if save.BundlesReceived.bun_h != 1 and FirebaseStorage.getLoad("bun_h") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_h")
if save.BundlesReceived.bun_i != 1 and FirebaseStorage.getLoad("bun_i") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_i")
if save.BundlesReceived.bun_j != 1 and FirebaseStorage.getLoad("bun_j") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_j")
if save.BundlesReceived.bun_k != 1 and FirebaseStorage.getLoad("bun_k") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_k")
if save.BundlesReceived.bun_l != 1 and FirebaseStorage.getLoad("bun_l") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_l")
if save.BundlesReceived.bun_m != 1 and FirebaseStorage.getLoad("bun_m") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_m")
if save.BundlesReceived.bun_n != 1 and FirebaseStorage.getLoad("bun_n") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_n")
if save.BundlesReceived.bun_o != 1 and FirebaseStorage.getLoad("bun_o") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_o")
if save.BundlesReceived.bun_p != 1 and FirebaseStorage.getLoad("bun_p") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_p")
if save.BundlesReceived.bun_q != 1 and FirebaseStorage.getLoad("bun_q") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_q")
if save.BundlesReceived.bun_r != 1 and FirebaseStorage.getLoad("bun_r") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_r")
if save.BundlesReceived.bun_s != 1 and FirebaseStorage.getLoad("bun_s") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_s")
if save.BundlesReceived.bun_t != 1 and FirebaseStorage.getLoad("bun_t") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_t")
if save.BundlesReceived.bun_u != 1 and FirebaseStorage.getLoad("bun_u") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_u")
if save.BundlesReceived.bun_v != 1 and FirebaseStorage.getLoad("bun_v") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_v")
if save.BundlesReceived.bun_w != 1 and FirebaseStorage.getLoad("bun_w") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_w")
if save.BundlesReceived.bun_x != 1 and FirebaseStorage.getLoad("bun_x") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_x")
if save.BundlesReceived.bun_y != 1 and FirebaseStorage.getLoad("bun_y") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_y")
if save.BundlesReceived.bun_z != 1 and FirebaseStorage.getLoad("bun_z") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bun_z")
if save.BundlesReceived.bon_a != 1 and FirebaseStorage.getLoad("bon_a") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_a")
if save.BundlesReceived.bon_c != 1 and FirebaseStorage.getLoad("bon_c") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_c")
if save.BundlesReceived.bon_d != 1 and FirebaseStorage.getLoad("bon_d") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_d")
if save.BundlesReceived.bon_e != 1 and FirebaseStorage.getLoad("bon_e") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_e")
if save.BundlesReceived.bon_f != 1 and FirebaseStorage.getLoad("bon_f") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_f")
if save.BundlesReceived.bon_g != 1 and FirebaseStorage.getLoad("bon_g") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_g")
if save.BundlesReceived.bon_h != 1 and FirebaseStorage.getLoad("bon_h") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_h")
if save.BundlesReceived.bon_i != 1 and FirebaseStorage.getLoad("bon_i") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_i")
if save.BundlesReceived.bon_j != 1 and FirebaseStorage.getLoad("bon_j") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_j")
if save.BundlesReceived.bon_k != 1 and FirebaseStorage.getLoad("bon_k") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_k")
if save.BundlesReceived.bon_l != 1 and FirebaseStorage.getLoad("bon_l") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_l")
if save.BundlesReceived.bon_m != 1 and FirebaseStorage.getLoad("bon_m") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_m")
if save.BundlesReceived.bon_n != 1 and FirebaseStorage.getLoad("bon_n") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_n")
if save.BundlesReceived.bon_o != 1 and FirebaseStorage.getLoad("bon_o") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_o")
if save.BundlesReceived.bon_p != 1 and FirebaseStorage.getLoad("bon_p") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_p")
if save.BundlesReceived.bon_q != 1 and FirebaseStorage.getLoad("bon_q") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_q")
if save.BundlesReceived.bon_r != 1 and FirebaseStorage.getLoad("bon_r") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_r")
if save.BundlesReceived.bon_s != 1 and FirebaseStorage.getLoad("bon_s") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_s")
if save.BundlesReceived.bon_t != 1 and FirebaseStorage.getLoad("bon_t") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_t")
if save.BundlesReceived.bon_u != 1 and FirebaseStorage.getLoad("bon_u") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_u")
if save.BundlesReceived.bon_v != 1 and FirebaseStorage.getLoad("bon_v") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_v")
if save.BundlesReceived.bon_w != 1 and FirebaseStorage.getLoad("bon_w") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_w")
if save.BundlesReceived.bon_x != 1 and FirebaseStorage.getLoad("bon_x") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_x")
if save.BundlesReceived.bon_y != 1 and FirebaseStorage.getLoad("bon_y") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "bon_y")
if save.BundlesReceived.ban_a != 1 and FirebaseStorage.getLoad("ban_a") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_a")
if save.BundlesReceived.ban_b != 1 and FirebaseStorage.getLoad("ban_b") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_b")
if save.BundlesReceived.ban_c != 1 and FirebaseStorage.getLoad("ban_c") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_c")
if save.BundlesReceived.ban_d != 1 and FirebaseStorage.getLoad("ban_d") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_d")
if save.BundlesReceived.ban_e != 1 and FirebaseStorage.getLoad("ban_e") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_e")
if save.BundlesReceived.ban_f != 1 and FirebaseStorage.getLoad("ban_f") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_f")
if save.BundlesReceived.ban_g != 1 and FirebaseStorage.getLoad("ban_g") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_g")
if save.BundlesReceived.ban_h != 1 and FirebaseStorage.getLoad("ban_h") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_h")
if save.BundlesReceived.ban_i != 1 and FirebaseStorage.getLoad("ban_i") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_i")
if save.BundlesReceived.ban_j != 1 and FirebaseStorage.getLoad("ban_j") == 1:
    FirebaseStorage.addToMessageQueue("SERVER_CODE", "SERVER_ITEM_BUNDLE", "ban_j")
for R in range(len(CustomLists.EvolvingBundles)):
    s = save.BundlesReceived
    if s[str(CustomLists.EvolvingBundles[R][4])] != 1
        and FirebaseStorage.getLoad(str(CustomLists.EvolvingBundles[R][4])) == 1:
        FirebaseStorage.addToMessageQueue(
            "SERVER_CODE", "SERVER_ITEM_BUNDLE",
            str(CustomLists.EvolvingBundles[R][4])
        )
```

**Uses:** `add_new_player_to_database`, `indexOf`, `initialize1`, `push`  
**Reads:** `AchieveReg`, `AnvilCraftStatus`, `ArcUnclaim`, `ArcadeUpg`, `Arcane`, `Atoms`, `AttackLoadout`, `BGselected`, `BGunlocked`, `Boats`, `BossInfo`, `Breeding`, `BribeStatus`, `Bubba`, `BugInfo`, `BundlesReceived`, `Captains`, `Cards`, `CauldronBubbles`, `CauldronInfo`, `CauldronJobs`, `CauldronP2W`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `CloudsaveTimer`, `CogMap`, `CogOrder`, `Compass`, `CookMaster`, `Cooking`, `CurrenciesOwned`, `CustomLists`, `Divinity`, `DoOnceREAL`, `Dream`, `DummyList`, `DummyList2`, `DummyMap`, `DummyText2`, `DungUpg`, `FamilyValuesMap`, `FarmCrop`, `FarmPlot`, `FarmRank`, `FarmUpg`, `FlagUnlock`, `FlagsPlaced`, `ForgeIntervalProgress`, `ForgeItemOrder`, `ForgeItemQuantity`, `FurnaceLevels`, `Gaming`, `GamingSprout`, `GemItemsPurchased`, `GemsOwned`, `GemsPacksPurchased`, `GetPlayersUsernames`, `GreenStacks`, `Grimoire`, `GuildTasks`, `HintStatus`, `Holes`, `InvStorageUsed`, `Jars`, `KRbest`, `Lab`, `MapBon`, `Meals`, `MoneyBANK`, `MonsterRespawnTime`, `Ninja`, `ObolEquippedMap`, `ObolEquippedOrder`, `ObolInventoryMap`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsListAccount`, `PersonalValuesMap`, `Pets`, `PetsStored`, `PlayerDATABASE`, `PostOfficeInfo`, `PrayersUnlocked`, `Printer`, `PrinterXtra`, `Refinery`, `Research`, `Ribbon`, `Rift`, `RoyalG`, `RoyalMaps`, `SailChests`, `Sailing`, `SaltLick`, `ServerGemsReceived`, `ShopStock`, `ShrineInfo`, `SkillLevels`, `Spelunk`, `StampLevel`, `StampLevelMAX`, `StarSignProg`, `StarSignsUnlocked`, `StatueG`, `SteamAchieve`, `Summon`, `Sushi`, `Tasks`, `Territory`, `Tess`, `TimeAway`, `TotemInfo`, `TowerInfo`, `UpgVault`, `WeeklyBoss`  

### _customEvent_onPLAY

**Tables:** `StampDescriptions`, `StampDescriptions[*]`

```python
e = 0
while e < 2:
    this._DummyNumber = e++
    this._dummyList2 = []
    for index in range(len(CustomLists.StampDescriptions)):
        this._dummyList = []
        this._DummyRepeatIndex = index
        for index2 in range(len(CustomLists.StampDescriptions[floor(this._DummyRepeatIndex)])):
            if this._DummyNumber == 0:
                if index2 < len(save.StampLevel[floor(this._DummyRepeatIndex)]):
                    this._dummyList.push(save.StampLevel[floor(this._DummyRepeatIndex)][index2])
                else:
                    this._dummyList.push(0)
            if this._DummyNumber == 1:
                if index2 < len(save.StampLevelMAX[floor(this._DummyRepeatIndex)]):
                    this._dummyList.push(save.StampLevelMAX[floor(this._DummyRepeatIndex)][index2])
                else:
                    this._dummyList.push(0)
        this._dummyList2.push(this._dummyList)
    if this._DummyNumber == 0:
        save.StampLevel = this._dummyList2
    else:
        save.StampLevelMAX = this._dummyList2
```

**Uses:** `push`  
**Reads:** `CustomLists`, `StampLevel`, `StampLevelMAX`  

### _event_CharacterCreation

**Inputs:** `e`

**Tables:** `ItemNamesLANG[*][*]`, `ItemNamesLANG[0]`, `PlayerSelectBG[*][0]`, `PlayerSelectBG[*][1]`, `RandostuffLANG[*][34]`

```python
if this.wrapper.enabled and this._loggingOut == 0:
    if this._PlayerCreationInfo[8] == 1:
        if FirebaseStorage.getRegisterPlayerNameStatus() == 1:
            this._playerWasCreated = 1
            this._PlayerCreationInfo[0] = 0
            save.UserInfo[0] = StringTools.replace(str(this._PlayerCreationInfo[1]), " ", "temp")
            save.PersonalValuesMap.StarSign = str(this._PlayerCreationInfo[2])
            save.PersonalValuesMap.Gender = this._PlayerCreationInfo[3]
            save.NPCdialogue = new StringMap()
            if this._PlayerCreationInfo[7] != 0:
                this._customEvent_NewCharStuffs()
            save.CurrentMap = 0
            save.DummyText2 = "hmm"
            this._DummyMapSAVE = new StringMap()
            i = this._DummyMapSAVE
            i.DummyNumbersStatManager = cache.DNSM
            cache.DNSM = new StringMap()
            i = this._DummyMapSAVE
            i.DamagePixels = save.DamagePixels
            save.DamagePixels = []
            i = this._DummyMapSAVE
            i.dummyActor = save.dummyActor
            save.dummyActor = []
            i = this._DummyMapSAVE
            i.OtherPlayers = save.OtherPlayers
            save.OtherPlayers = new StringMap()
            i = this._DummyMapSAVE
            i.OriginPixelActor = save.OriginPixelActor
            save.OriginPixelActor = []
            i = this._DummyMapSAVE
            i.PixelHelperActor = save.PixelHelperActor
            save.PixelHelperActor = []
            i = this._DummyMapSAVE
            i.PlayerImgInst = save.PlayerImgInst
            e = []
            t = Engine.engine
            save.PlayerImgInst = e
            e = 0
            while e < 12:
                t = e
                e += 1
                if t < 7:
                    save.PlayerImgInst.push(0)
                else:
                    this._dummyList = []
                    this._dummyList.push(0)
                    this._dummyList.push(0)
                    save.PlayerImgInst.push(this._dummyList)
            i = this._DummyMapSAVE
            i.Player = save.Player
            save.Player = []
            i = this._DummyMapSAVE
            i.MapMonstersList = save.MapMonstersList
            save.MapMonstersList = []
            i = this._DummyMapSAVE
            i.ItemGetPixelQueue = save.ItemGetPixelQueue
            save.ItemGetPixelQueue = []
            i = this._DummyMapSAVE
            i.DummyListDMGpixel = save.DummyListDMGpixel
            save.DummyListDMGpixel = []
            i = this._DummyMapSAVE
            i.DummyList = save.DummyList
            save.DummyList = []
            i = this._DummyMapSAVE
            i.DummyList2 = save.DummyList2
            save.DummyList2 = []
            i = this._DummyMapSAVE
            i.DummyList3 = save.DummyList3
            save.DummyList3 = []
            this._DummyMapSAVE._ = 3
            if "Epic_Gamer" != save.UserInfo[0]:
                save.DummyText2 = str(add_new_player_to_database(str(save.UserInfo[0])))
            saveGame("mySave"):
                pass
            save.ItemDefinitionsGET = FirebaseStorage.deepCopyMap(ItemDefinitions.get())
            save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions2.get())
            t = keys(save.DummyMap)
            s = len(t)
            r = 0
            while r < s:
                temp = t[r++]
                i = save.ItemDefinitionsGET
                i[str(temp)] = save.DummyMap[str(temp)]
            save.DummyMap = new StringMap()
            save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
            t = keys(save.DummyMap)
            s = len(t)
            r = 0
            while r < s:
                temp = t[r++]
                i = save.ItemDefinitionsGET
                i[str(temp)] = save.DummyMap[str(temp)]
            e = new StringMap()
            save.DummyMap = e
            ActionBlock("InitItemDefinitions", "no", 0, 0)
            if Language() >= 0:
                i = CustomLists
                i.ItemNamesLANG = LanguageLists2.ItemNamesLANG()
                e = save.ItemDefinitionsGET
                t = keys(e)
                s = len(t)
                r = 0
                while r < s:
                    temp = t[r++]
                    i = cache.DNSM
                    e = CustomLists.ItemNamesLANG[0].indexOf(save.ItemDefinitionsGET[str(temp)].displayName)
                    i.ItemLangNameDN = e
                    if cache.DNSM.ItemLangNameDN >= 0:
                        e = save.ItemDefinitionsGET[str(temp)]
                        e.displayName = CustomLists.ItemNamesLANG[floor(Language()
                          + 1)][floor(cache.DNSM.ItemLangNameDN)]
            save.MonsterDefinitionsGET = MonsterDefinitions.get()
            performETCaction("MonsterRespawnTimeReset")
            save.DialogueDefGET = DialogueDefinitions.get()
            cache.DNSM = this._DummyMapSAVE.DummyNumbersStatManager
            save.DamagePixels = this._DummyMapSAVE.DamagePixels
            save.dummyActor = this._DummyMapSAVE.dummyActor
            save.OtherPlayers = this._DummyMapSAVE.OtherPlayers
            save.OriginPixelActor = this._DummyMapSAVE.OriginPixelActor
            save.PixelHelperActor = this._DummyMapSAVE.PixelHelperActor
            save.Player = this._DummyMapSAVE.Player
            save.MapMonstersList = this._DummyMapSAVE.MapMonstersList
            save.ItemGetPixelQueue = this._DummyMapSAVE.ItemGetPixelQueue
            save.PlayerImgInst = this._DummyMapSAVE.PlayerImgInst
            save.DummyListDMGpixel = this._DummyMapSAVE.DummyListDMGpixel
            save.DummyList = this._DummyMapSAVE.DummyList
            save.DummyList2 = this._DummyMapSAVE.DummyList2
            save.DummyList3 = this._DummyMapSAVE.DummyList3
            save.GetPlayersUsernames[floor(this._PlayerCreationInfo[7])] = StringTools.replace(str(this._PlayerCreationInfo[1]), " ", "temp")
            this._ImgInstList[2][floor(this._PlayerCreationInfo[7]
              - 6 * this._PlayerCreationInfo[15])].set_alpha(0)
            if len(this._PlayerNamesOnAccount) == 2:
                recycleActor(getLastCreatedActor())
                if Language() >= 0:
                    save.DummyText = str(CustomLists.RandostuffLANG[floor(Language())][34])
                else:
                    save.DummyText = "I'm_alive!_Ah_it_feels_so_good_to|move_around!_Well,_thanks_for_your|help,_but_I_gotta_go._See_ya_later!!_________________________________________________________________________|Wait_why_am_I_not_moving...?|Welp,_guess_I'm_here_to_stay.|Lets_get_gaming!"
                save.dummyActor = save.DummyText.split("|")
                t = save.dummyActor
                t.splice(0, 0, StringTools.replace(str(this._PlayerCreationInfo[1]), " ", "temp"))
                save.DummyList3 = []
                save.DummyList3.push(100)
                save.DummyList3.push(
                    358
                    - (16 * (len(save.dummyActor) - 2) + 50 + 10)
                )
                save.DummyText = "Unmade_Character"
                save.DummyPixelType = 6.01
                createRecycledActor(
                    getActorType(38),
                    save.DummyList3[0],
                    save.DummyList3[1], 0
                )
            recycleActor(this._Characters[floor(this._PlayerCreationInfo[7]
              - 6 * this._PlayerCreationInfo[15])])
            save.DummyText = str(save.UserInfo[0])
            createRecycledActor(
                getActorType(20), 17 + 126
                  * (this._PlayerCreationInfo[7]
                  - 6 * this._PlayerCreationInfo[15]), 380, 0
            )
            i = save.OtherPlayers
            t = str(save.UserInfo[0])
            i[t] = getLastCreatedActor()
            save.DummyText = str(save.UserInfo[0])
            createRecycledActor(
                getActorType(31), 17 + 126
                  * (this._PlayerCreationInfo[7]
                  - 6 * this._PlayerCreationInfo[15]), 380, 1
            )
            this._PlayerCreationInfo[8] = 0
            this._PlayerCreationInfo[18] = 1
            initialize1()
        elif FirebaseStorage.getRegisterPlayerNameStatus() == -1
            or FirebaseStorage.getRegisterPlayerNameStatus() == -2
            or FirebaseStorage.getRegisterPlayerNameStatus() == -3:
            this._PlayerCreationInfo[9] = this._PlayerCreationInfo[1]
            this._PlayerCreationInfo[8] = 0
    if save.UserInfo[0] != this._PlayerCreationInfo[11]:
        this._dummyList = []
        this._dummyList.push(
            38 + 126
            * (
                save.GetPlayersUsernames.indexOf(save.UserInfo[0])
                  - 6 * this._PlayerCreationInfo[15]
            ) - 6
        )
        this._dummyList.push(345)
        getActor(3).setX(this._dummyList[0])
        getActor(3).setY(this._dummyList[1])
        if null != save.UserInfo[0]:
            i = save.OtherPlayers
            i[str(save.UserInfo[0])].setAnimation("1")
        if null != this._PlayerCreationInfo[11]:
            i = save.OtherPlayers
            if str(this._PlayerCreationInfo[11]) in save.OtherPlayers:
                save.OtherPlayers[str(this._PlayerCreationInfo[11])].setAnimation("0")
        runLater(10, null):
            getActor(3).enableActorDrawing()
        this._PlayerCreationInfo[11] = save.UserInfo[0]
    this._PlayerCreationInfo[13] = save.BGselected
    if this._PlayerCreationInfo[13] != this._PlayerCreationInfo[14]:
        this._PlayerCreationInfo[14] = this._PlayerCreationInfo[13]
        removeImage(getActor(1).ActorEvents_81._ImgInst)
        getActor(1).ActorEvents_81._ImgInst = addImgInst(str(CustomLists.PlayerSelectBG[floor(this._PlayerCreationInfo[13])][0]))
        attachImageToActor(
            getActor(1).ActorEvents_81._ImgInst,
            getActor(1), 0, 0, 1
        )
        removeImage(getActor(2).ActorEvents_67._ImgInst)
        getActor(2).ActorEvents_67._ImgInst = addImgInst(str(CustomLists.PlayerSelectBG[floor(this._PlayerCreationInfo[13])][1]))
        attachImageToActor(
            getActor(2).ActorEvents_67._ImgInst,
            getActor(2), 0, 0, 1
        )
        if null != Script.engine.getLayerByName("A", false):
            Script.engine.removeLayer(Script.engine.getLayerByName("A"))
        if null != Script.engine.getLayerByName("B", false):
            Script.engine.removeLayer(Script.engine.getLayerByName("B"))
        if this._PlayerCreationInfo[13] == 0:
            addBackground("test2", "A", 0)
            addBackground("test2 Copy", "B", 0)
            getActor(2).setY(202)
            getActor(1).setY(-133)
        elif this._PlayerCreationInfo[13] == 2:
            getActor(2).setY(322)
            getActor(1).setY(-200)
        elif this._PlayerCreationInfo[13] == 10:
            addBackground("des", "A", 0)
            getActor(2).setY(322)
            getActor(1).setY(-200)
        elif this._PlayerCreationInfo[13] == 11:
            getActor(2).setY(0)
            getActor(1).setY(0)
        elif this._PlayerCreationInfo[13] == 13:
            addBackground("Beach", "A", 0)
            getActor(2).setY(322)
            getActor(1).setY(-100)
        elif this._PlayerCreationInfo[13] == 14:
            addBackground("Beach", "A", 0)
            getActor(2).setY(322)
            getActor(1).setY(-200)
        elif this._PlayerCreationInfo[13] == 15:
            addBackground("dez", "A", 0)
            getActor(2).setY(322)
            getActor(1).setY(0)
        elif this._PlayerCreationInfo[13] == 19:
            getActor(2).setY(322)
            getActor(1).setY(-210)
        elif this._PlayerCreationInfo[13] == 16:
            addBackground("testi", "A", 0)
            addBackground("testorama", "B", 0)
            getActor(2).setY(322)
            getActor(1).setY(-83)
        elif this._PlayerCreationInfo[13] == 28:
            addBackground("Beach", "A", 0)
            getActor(2).setY(322)
            getActor(1).setY(-100)
        else:
            getActor(2).setY(322)
            getActor(1).setY(-140)
    if this._PlayerCreationInfo[17] == 1 and this._ShowPgArrows == 1:
        this._PlayerCreationInfo[17] = 0
        for index in range(2):
            removeImage(this._ImgInstList[3][index])
            if index == 0:
                if this._PlayerCreationInfo[15] > 0:
                    this._ImgInstList[3][index] = addImgInst("UIAnvilArrowsG"
                      + round(2 - index) + ".png")
                else:
                    this._ImgInstList[3][index] = addImgInst("UIAnvilArrows"
                      + round(2 - index) + ".png")
            elif len(this._PlayerNamesOnAccount) >= 6 * (this._PlayerCreationInfo[15] + 1):
                this._ImgInstList[3][index] = addImgInst("UIAnvilArrowsG"
                  + round(2 - index) + ".png")
            else:
                this._ImgInstList[3][index] = addImgInst("UIAnvilArrows"
                  + round(2 - index) + ".png")
            attachImageToHUD(this._ImgInstList[3][index], 799 + 101 * index, 489)
    for t in range(6):
        if this._PlayerCreationInfo[29 + t] == 1:
            if save.OptionsListAccount[48] == 1:
                setYForImage(
                    this._PlayerCreationInfo[23 + t], 245
                    + 8 * Math.sin(0.01745329251994278
                      * (this._PlayerCreationInfo[35] + -45 * t))
                      + (-25 * (t - 2 * floor(t / 2))
                      - 20)
                )
            else:
                setYForImage(
                    this._PlayerCreationInfo[23 + t], 245 + 8
                    * Math.sin(0.01745329251994278
                      * (this._PlayerCreationInfo[35] + -45 * t))
                )
            if save.PixelHelperActor[16].ActorEvents_245._GenInfoz[3] != 0:
                this._PlayerCreationInfo[23 + t].set_alpha(0)
            else:
                this._PlayerCreationInfo[23
                  + t].set_alpha((75 + 15 * Math.sin(0.01745329251994278
                  * (this._PlayerCreationInfo[35] / 2.5 + -45 * t)))
                  / 100)
```

**Uses:** `ActionBlock`, `Language`, `_customEvent_NewCharStuffs`, `addImgInst`, `add_new_player_to_database`, `enableActorDrawing`, `getLayerByName`, `indexOf`, `initialize1`, `performETCaction`, `push`, `removeLayer`, `setAnimation`, `setX`, `setY`, `set_alpha`, `splice`, `split`  
**Reads:** `BGselected`, `CurrentMap`, `CustomLists`, `DNSM`, `DamagePixels`, `DialogueDefGET`, `DummyList`, `DummyList2`, `DummyList3`, `DummyListDMGpixel`, `DummyMap`, `DummyNumbersStatManager`, `DummyPixelType`, `DummyText`, `DummyText2`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `ItemGetPixelQueue`, `MapMonstersList`, `MonsterDefinitionsGET`, `NPCdialogue`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PersonalValuesMap`, `PixelHelperActor`, `Player`, `PlayerImgInst`, `UserInfo`, `dummyActor`  

### _event_CreatePlayer

**Tables:** `NewCharLvReq[*]`

```python
if this.wrapper.enabled
    and null != this._PlayerNamesOnAccount
    and this._PlayerCreationInfo[0] == 0:
    for t in range(6):
        this._dummyList = []
        this._dummyList.push(38 + 126 * t - 14)
        this._dummyList.push(315)
        if t + 6 * this._PlayerCreationInfo[15] == len(this._PlayerNamesOnAccount):
            if this._PlayerCreationInfo[18] == 0
                and getMouseX() > this._dummyList[0]
                and getMouseX() < this._dummyList[0] + 82
                and getMouseY() > this._dummyList[1]
                and getMouseY() < this._dummyList[1] + 49:
                save.DummyNumber4 = 0
                i = save.PlayerDATABASE
                s = 0
                while s < len((i = keys(i))):
                    r = i[s++]
                    save.DummyNumber4 += save.PlayerDATABASE[str(r)].Lv0[0]
                if save.DummyNumber4 >= CustomLists.NewCharLvReq[floor(t + 6 * this._PlayerCreationInfo[15])]:
                    if this._PlayerCreationInfo[37] == 0:
                        save.UserInfo[0] = null
                        this._PlayerCreationInfo[0] = 1
                        this._PlayerCreationInfo[1] = "Tap_Here_to_Change"
                        this._PlayerCreationInfo[2] = 0
                        this._PlayerCreationInfo[3] = 0
                        this._PlayerCreationInfo[4] = 0
                        this._PlayerCreationInfo[5] = 0
                        this._PlayerCreationInfo[6] = 0
                        this._PlayerCreationInfo[7] = t
                          + 6 * this._PlayerCreationInfo[15]
                        this._PlayerCreationInfo[8] = 0
                        this._PlayerCreationInfo[9] = "@"
                        this._PlayerCreationInfo[18] = 1
                        t = 0
                        while t < 6:
                            i = t
                            t += 1
                            if i + 6 * this._PlayerCreationInfo[15] != this._PlayerCreationInfo[7]
                                and this._ImgInstListOn[2][i] == 1:
                                this._ImgInstList[2][i].set_alpha(0)
                    else:
                        save.PopupType = 139
                        createRecycledActor(
                            getActorType(40), 520, 260, 0
                        )
        elif t + 6 * this._PlayerCreationInfo[15] < len(this._PlayerNamesOnAccount)
            and getMouseX() > this._dummyList[0]
            and getMouseX() < this._dummyList[0] + 82
            and getMouseY() > this._dummyList[1] + 25
            and getMouseY() < this._dummyList[1] + 116
            and this._PlayerCreationInfo[12] == 0
            and not isTransitioning():
            if save.GetPlayersUsernames[floor(t + 6 * this._PlayerCreationInfo[15])] == save.UserInfo[0]:
                getRegion(0).setLocation(getMouseX() - 130, getMouseY() - 100)
            else:
                save.UserInfo[0] = save.GetPlayersUsernames[floor(t
                  + 6 * this._PlayerCreationInfo[15])]
                getRegion(0).setLocation(757, 289)
```

**Uses:** `push`, `setLocation`, `set_alpha`  
**Reads:** `CustomLists`, `DummyNumber4`, `GetPlayersUsernames`, `PlayerDATABASE`, `PopupType`, `UserInfo`  

### _event_CreationINFO

**Inputs:** `graphics`, `t`, `i`

**Tables:** `Genders[*]`, `NewCharLvReq[*]`, `PatchNotesInfo[*][0]`, `PatchNotesInfo[*][1]`, `PatchNotesInfo[*][2]`, `PatchNotesInfo[*][3]`, `RandostuffLANG[*][*]`, `RandostuffLANG[*][46]`, `RandostuffLANG[*][52]`, `StarSigns[*][0]`, `StarSigns[*][1]`, `StarSigns[*][2]`, `StarSigns[*][3]`, `StartingHat[*][0]`, `StartingHat[*][1]`

```python
if this.wrapper.enabled:
    PixelHelperActor_value = save.PixelHelperActor[16].ActorEvents_245._GenInfoz[3] == 0
    if null != this._PlayerNamesOnAccount
        and "On" == str(eventStatus())
        and this._PlayerCreationInfo[36] != 1:
        graphics.setFont(getFont(106))
        graphics.drawString("`", 502, 498)
        graphics.setFont(getFont(109))
        this._DummyTexto = str(RunCodeOfType("Event_EndedSentence"))
        graphics.drawString(
            this._DummyTexto,
            round(628 - graphics.font.getTextWidth(str(this._DummyTexto))
              / Engine.SCALE / 2), 520
        )
    if this._PlayerCreationInfo[21] > 25 and this._PlayerCreationInfo[20] == 0:
        graphics.setFont(getFont(74))
        this._DummyTexto = "$_FAILED_TO_CONNECT"
        graphics.drawString(
            this._DummyTexto,
            round(950 - graphics.font.getTextWidth(this._DummyTexto) / Engine.SCALE), 20
        )
        this._DummyTexto = "TRY_LOGGING_OUT_AND_LOGGING_IN"
        graphics.drawString(
            this._DummyTexto,
            round(950 - graphics.font.getTextWidth(this._DummyTexto) / Engine.SCALE), 38
        )
        this._DummyTexto = "OR_TRY_USING_A_DIFFERENT_WIFI"
        graphics.drawString(
            this._DummyTexto,
            round(950 - graphics.font.getTextWidth(this._DummyTexto) / Engine.SCALE), 56
        )
    elif this._PlayerCreationInfo[21] > 9 and this._PlayerCreationInfo[20] == 0:
        if this._PlayerCreationInfo[21] > 16:
            graphics.setFont(getFont(107))
            this._DummyTexto = "STILL_TRYING_TO_CONNECT_TO_SERVER..."
        else:
            graphics.setFont(getFont(251))
            this._DummyTexto = "STILL_CONNECTING_TO_SERVER..."
        graphics.drawString(
            this._DummyTexto,
            round(950 - graphics.font.getTextWidth(this._DummyTexto) / Engine.SCALE), 20
        )
    elif this._PlayerCreationInfo[21] > 4.5 and this._PlayerCreationInfo[20] == 0:
        graphics.setFont(getFont(33))
        this._DummyTexto = "CONNECTING_TO_SERVER..."
        graphics.drawString(
            this._DummyTexto,
            round(950 - graphics.font.getTextWidth(this._DummyTexto) / Engine.SCALE), 20
        )
    graphics.setFont(getFont(106))
    graphics.drawString("p", 259, 482)
    if save.OptionsListAccount[153] > 4:
        graphics.drawString(
            "r",
            round(281 + 24 * (save.OptionsListAccount[153] - 5)), 486
        )
    elif save.OptionsListAccount[153] > 0:
        graphics.drawString(
            "r",
            round(269 + 24 * (save.OptionsListAccount[153] - 1)), 501
        )
    if this._PlayerCreationInfo[36] == 1:
        graphics.drawString("q", 385, 493)
    if not (this._PlayerCreationInfo[36] != 0 or save.OptionsListAccount[153] >= 1):
        this._PlayerCreationInfo[38] += 4
        graphics.drawString(
            "z", 390 + 12
            * Math.sin(0.01745329251994278 * this._PlayerCreationInfo[38]), 496
        )
    graphics.setFont(getFont(106))
    graphics.drawString("6jm", 6, 475)
    if this._LogoutCheck == 1:
        graphics.setFont(getFont(106))
        graphics.drawString("k", 6, 484)
    if this._PatchNotesOpen == 1:
        if this._PatchNotesList[10] != this._PatchNotesList[11]:
            if this._PatchNotesList[12] == 1:
                removeImage(this._PatchNotesList[9])
            this._PatchNotesList[9] = addImgInst("uiPatchTop"
              + this._PatchNotesList[10]
              + ".png")
            attachImageToHUD(this._PatchNotesList[9], 85, 12)
            this._PatchNotesList[11] = this._PatchNotesList[10]
            this._PatchNotesList[12] = 1
        if this._PatchNotesList[10] == this._PatchNotesList[13]:
            save.DummyText = "a"
            save.DummyText2 = "d"
        elif this._PatchNotesList[10] == 0:
            save.DummyText = "b"
            save.DummyText2 = "c"
        else:
            save.DummyText = "b"
            save.DummyText2 = "d"
        graphics.setFont(getFont(318))
        graphics.drawString(
            save.DummyText, 731, 12
        )
        graphics.drawString(
            save.DummyText2, 731, 57
        )
        graphics.setFont(getFont(259))
        graphics.drawString(
            str(CustomLists.PatchNotesInfo[floor(this._PatchNotesList[10])][0]), 653, 88
        )
        save.DummyText = str(CustomLists.PatchNotesInfo[floor(this._PatchNotesList[10])][1])
        save.DummyList = []
        save.DummyList2 = save.DummyText.split("temp")
        save.DummyList2.push("")
        save.DummyText2 = ""
        graphics.setFont(getFont(75))
        temp = round(len(save.DummyList2) - 1)
        for i in range(temp): # walks save.DummyList2[0..temp - 1]
            if "@" != save.DummyList2[i]:
                if graphics.font.getTextWidth(str(save.DummyText2) + save.DummyList2[i]) / Engine.SCALE < 600:
                    save.DummyText2 = str(save.DummyText2) + save.DummyList2[i] + "temp"
                else:
                    save.DummyList.push(save.DummyText2)
                    s = Engine.engine
                    save.DummyText2 = save.DummyList2[i] + "temp"
                if i == round(len(save.DummyList2) - 2):
                    save.DummyList.push(save.DummyText2)
                    save.DummyText2 = ""
            else:
                save.DummyList.push(save.DummyText2)
                save.DummyText2 = ""
        this._DummyNumber2 = 0
        for i in range(len(save.DummyList)):
            if "*" not in str(save.DummyList[i]):
                graphics.setFont(getFont(33))
                this._DummyNumber2 += 23
            else:
                graphics.setFont(getFont(109))
                this._DummyNumber2 += 18
            graphics.drawString(
                str(save.DummyList[i]), 106, 65 + this._DummyNumber2
            )
        graphics.setFont(getFont(75))
        graphics.drawString(
            str(CustomLists.PatchNotesInfo[floor(this._PatchNotesList[10])][2]), 188, 420
        )
        graphics.drawString(
            str(CustomLists.PatchNotesInfo[floor(this._PatchNotesList[10])][3]), 188, 437
        )
    if this._PlayerCreationInfo[0] == 1:
        graphics.setFont(getFont(109))
        if this._ImgInstListOn[0] == 0:
            attachImageToHUD(this._ImgInstList[0], 748, 10)
            this._ImgInstListOn[0] = 1
        if this._ImgInstListOn[1] == 0:
            this._ImgInstList[1].set_alpha(0)
            attachImageToHUD(
                this._ImgInstList[1],
                round(848 + graphics.font.getTextWidth(str(this._PlayerCreationInfo[1]))
                  / Engine.SCALE / 2), 38
            )
            this._ImgInstListOn[1] = 1
        if "Tap_Here_to_Change" != this._PlayerCreationInfo[1]:
            setXForImage(
                this._ImgInstList[1],
                round(848 + graphics.font.getTextWidth(str(this._PlayerCreationInfo[1]))
                  / Engine.SCALE / 2)
            )
        if Language() >= 0 and "Tap_Here_to_Change" == this._PlayerCreationInfo[1]:
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            this._DummyTexto = str(CustomLists.RandostuffLANG[floor(Language())][46])
            if Language() >= 2:
                graphics.drawString(
                    this._DummyTexto,
                    round(848 - graphics.font.getTextWidth(this._DummyTexto)
                      / Engine.SCALE / 2), 37
                )
            else:
                graphics.drawString(
                    this._DummyTexto,
                    round(848 - graphics.font.getTextWidth(this._DummyTexto)
                      / Engine.SCALE / 2), 39
                )
        else:
            graphics.drawString(
                str(this._PlayerCreationInfo[1]),
                round(848 - graphics.font.getTextWidth(str(this._PlayerCreationInfo[1]))
                  / Engine.SCALE / 2), 39
            )
        graphics.setFont(getFont(6))
        graphics.drawString("<", 759, 85)
        graphics.drawString(">", 923, 85)
        this._DummyTexto = str(CustomLists.StarSigns[floor(this._PlayerCreationInfo[2])][0])
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DummyTexto,
            round(848 - graphics.font.getTextWidth(this._DummyTexto)
              / Engine.SCALE / 2), 90
        )
        this._DummyTexto = str(CustomLists.StarSigns[floor(this._PlayerCreationInfo[2])][1])
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DummyTexto,
            round(848 - graphics.font.getTextWidth(this._DummyTexto)
              / Engine.SCALE / 2), 114
        )
        this._DummyTexto = str(CustomLists.StarSigns[floor(this._PlayerCreationInfo[2])][2])
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DummyTexto,
            round(848 - graphics.font.getTextWidth(this._DummyTexto)
              / Engine.SCALE / 2), 130
        )
        this._DummyTexto = str(CustomLists.StarSigns[floor(this._PlayerCreationInfo[2])][3])
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DummyTexto,
            round(848 - graphics.font.getTextWidth(this._DummyTexto)
              / Engine.SCALE / 2), 146
        )
        graphics.setFont(getFont(6))
        graphics.drawString("<", 759, 192)
        graphics.drawString(">", 923, 192)
        if Language() >= 0:
            this._DummyTexto = str(CustomLists.RandostuffLANG[floor(Language())][floor(47
              + this._PlayerCreationInfo[3])])
        else:
            this._DummyTexto = str(CustomLists.Genders[floor(this._PlayerCreationInfo[3])])
        graphics.setFont(getFont(109))
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
            graphics.drawString(
                this._DummyTexto,
                round(848 - graphics.font.getTextWidth(this._DummyTexto)
                  / Engine.SCALE / 2), 195
            )
        else:
            graphics.drawString(
                this._DummyTexto,
                round(848 - graphics.font.getTextWidth(this._DummyTexto)
                  / Engine.SCALE / 2), 197
            )
        graphics.setFont(getFont(6))
        graphics.drawString("<", 759, 243)
        graphics.drawString(">", 923, 243)
        if this._PlayerCreationInfo[4] != 0:
            temp = save.ItemDefinitionsGET
            this._DummyTexto = str(temp[str(CustomLists.StartingHat[floor(this._PlayerCreationInfo[4])][0])].displayName)
            save.EquipmentOrder[0][0] = CustomLists.StartingHat[floor(this._PlayerCreationInfo[4])][0]
            save.EquipmentQuantity[0][0] = 1
        else:
            this._DummyTexto = str(CustomLists.StartingHat[floor(this._PlayerCreationInfo[4])][0])
            save.EquipmentOrder[0][0] = "Blank"
            save.EquipmentQuantity[0][0] = 0
        graphics.setFont(getFont(109))
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
            graphics.drawString(
                this._DummyTexto,
                round(848 - graphics.font.getTextWidth(this._DummyTexto)
                  / Engine.SCALE / 2), 246
            )
        else:
            graphics.drawString(
                this._DummyTexto,
                round(848 - graphics.font.getTextWidth(this._DummyTexto)
                  / Engine.SCALE / 2), 248
            )
        graphics.setFont(getFont(6))
        if this._PlayerCreationInfo[8] == 1:
            graphics.drawString('"', 806, 278)
            graphics.setFont(getFont(109))
            this._DummyTexto = "Checking_Name_Availability..."
            graphics.drawString(
                this._DummyTexto,
                round(848 - graphics.font.getTextWidth(this._DummyTexto)
                  / Engine.SCALE / 2), 317
            )
        elif this._PlayerCreationInfo[1] == this._PlayerCreationInfo[9]:
            graphics.drawString("'", 802, 278)
            graphics.setFont(getFont(109))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            if Language() >= 0:
                this._DummyTexto = str(CustomLists.RandostuffLANG[floor(Language())][52])
            else:
                this._DummyTexto = "Please_Choose_A_New_Name!"
            graphics.drawString(
                this._DummyTexto,
                round(848 - graphics.font.getTextWidth(this._DummyTexto)
                  / Engine.SCALE / 2), 317
            )
        elif "" != this._PlayerCreationInfo[1]
            and "Tap_Here_to_Change" != this._PlayerCreationInfo[1]:
            graphics.drawString("=", 812, 278)
        else:
            graphics.drawString("+", 812, 278)
        graphics.setFont(getFont(6))
        this._dummyList = []
        this._dummyList.push(46 + 126
          * (this._PlayerCreationInfo[7] - 6 * this._PlayerCreationInfo[15]))
        this._dummyList.push(343)
        graphics.drawString(
            str(CustomLists.StartingHat[floor(this._PlayerCreationInfo[4])][1]), this._dummyList[0], this._dummyList[1]
        )
    else:
        if this._ImgInstListOn[0] == 1:
            removeImage(this._ImgInstList[0])
            this._ImgInstListOn[0] = 0
        if this._ImgInstListOn[1] == 1:
            removeImage(this._ImgInstList[1])
            this._ImgInstListOn[1] = 0
        for index in range(6):
            if null != this._PlayerNamesOnAccount
                and len(save.GetPlayersUsernames) > 0
                and index + 6 * this._PlayerCreationInfo[15] >= len(save.GetPlayersUsernames):
                save.DummyNumber4 = 0
                temp = keys(save.PlayerDATABASE)
                o = len(temp)
                u = 0
                while u < o:
                    r = temp[u++]
                    save.DummyNumber4 += save.PlayerDATABASE[str(r)].Lv0[0]
                if not (this._PlayerCreationInfo[18] == 1
                    or save.DummyNumber4 >= CustomLists.NewCharLvReq[floor(index + 6 * this._PlayerCreationInfo[15] + save.CurrenciesOwned.CharSlotsMTX)]
                    or this._PatchNotesOpen != 0):
                    graphics.setFont(getFont(33))
                    this._dummyList = []
                    this._dummyList.push(74 + 126 * index)
                    this._dummyList.push(320)
                    this._DummyTexto = "LV."
                      + round(CustomLists.NewCharLvReq[floor(index
                      + 6 * this._PlayerCreationInfo[15]
                      + save.CurrenciesOwned.CharSlotsMTX)])
                    graphics.drawString(
                        this._DummyTexto,
                        round(this._dummyList[0]
                          - 5 - graphics.font.getTextWidth(this._DummyTexto)
                          / Engine.SCALE / 2), this._dummyList[1]
                          - 15
                    )
    if PixelHelperActor_value
        and null != this._PlayerNamesOnAccount
        and len(this._PlayerNamesOnAccount) > 1:
        temp = save.PlayerDATABASE
        if temp[str(save.GetPlayersUsernames[0])].Lv0[0] > 15:
            graphics.setFont(getFont(106))
            graphics.drawString("l", 3, 70)
    for i in range(6):
        if save.OptionsListAccount[48] == 1:
            if null != this._PlayerNamesOnAccount
                and i + 6 * this._PlayerCreationInfo[15] < len(save.GetPlayersUsernames)
                and this._PatchNotesOpen == 0:
                this._dummyList = []
                this._dummyList.push(126 * i - 16 - 239)
                this._dummyList.push(329 + -25 * (i - 2 * floor(i / 2)) - 148)
                graphics.setFont(getFont(106))
                graphics.drawString("+", 239
                  + this._dummyList[0], 148
                  + this._dummyList[1])
                graphics.setFont(getFont(109))
                r = save.TimeAway.GlobalTime
                temp = save.PlayerDATABASE
                r = str(timeDisp2(r - temp[str(save.GetPlayersUsernames[floor(i + 6 * this._PlayerCreationInfo[15])])].PlayerAwayTime))
                save.DummyText2 = r
                graphics.drawString(
                    save.DummyText2,
                    round(327 + this._dummyList[0]
                      - graphics.font.getTextWidth(save.DummyText2)
                      / Engine.SCALE / 2), 157
                      + this._dummyList[1]
                )
            save.DummyText2 = "i"
        else:
            save.DummyText2 = "h"
        if i == 0
            and PixelHelperActor_value
            and null != this._PlayerNamesOnAccount
            and len(this._PlayerNamesOnAccount) > 1:
            i = save.PlayerDATABASE
            if i[str(save.GetPlayersUsernames[0])].Lv0[0] > 15:
                graphics.setFont(getFont(106))
                graphics.drawString(
                    save.DummyText2, 16, 63
                )
    if null != this._PlayerNamesOnAccount:
        if this._PlayerCreationInfo[22] == -1:
            save.DummyNumber4 = 0
            s = save.PlayerDATABASE
            temp = keys(s)
            o = len(temp)
            u = 0
            while u < o:
                r = temp[u++]
                s = Engine.engine
                save.DummyNumber4 += save.PlayerDATABASE[str(r)].Lv0[0]
            this._PlayerCreationInfo[22] = save.DummyNumber4
        if this._PlayerCreationInfo[22] > 7:
            if this._PlayerCreationInfo[22] > 5999:
                this._DummyTexto = "Y"
            elif this._PlayerCreationInfo[22] > 4999:
                this._DummyTexto = "x"
            elif this._PlayerCreationInfo[22] > 3999:
                this._DummyTexto = "w"
            elif this._PlayerCreationInfo[22] > 2999:
                this._DummyTexto = "v"
            elif this._PlayerCreationInfo[22] > 1999:
                this._DummyTexto = "u"
            elif this._PlayerCreationInfo[22] > 999:
                this._DummyTexto = "t"
            elif this._PlayerCreationInfo[22] > 499:
                this._DummyTexto = "s"
            elif this._PlayerCreationInfo[22] > 199:
                this._DummyTexto = "r"
            else:
                this._DummyTexto = "q"
            if PixelHelperActor_value:
                graphics.setFont(getFont(484))
                graphics.drawString(this._DummyTexto, 3, 103)
                graphics.setFont(getFont(319))
                this._DummyTexto = "/" + round(this._PlayerCreationInfo[22])
                graphics.drawString(
                    this._DummyTexto,
                    round(32 - graphics.font.getTextWidth(this._DummyTexto)
                      / Engine.SCALE / 2), 115
                )
    if null != this._PlayerNamesOnAccount
        and save.OptionsListAccount[97] != this._PatchNotesList[13]
        and save.OptionsListAccount[153] >= 1:
        save.DummyNumber4 = 0
        s = save.PlayerDATABASE
        temp = keys(s)
        o = len(temp)
        u = 0
        while u < o:
            r = temp[u++]
            s = Engine.engine
            save.DummyNumber4 += save.PlayerDATABASE[str(r)].Lv0[0]
        if save.DummyNumber4 > 100:
            graphics.setFont(getFont(106))
            graphics.drawString("o", 142, 473)
            graphics.drawString(
                "n", 98 + 6
                * Math.sin(0.01745329251994278 * this._PatchNotesList[14]), 444
            )
            this._PatchNotesList[14] += 4
    t = 0
    temp = getActorsOfType(getActorType(179))
    while t < len(temp):
        i = temp[t]
        t += 1
        if not (null == i or i.dead or i.recycled):
            graphics.moveTo(
                i.getX(),
                i.getY()
            )
            i.drawImage(graphics)
    graphics.moveTo(0, 0)
```

**Uses:** `LANGUAGEfont`, `Language`, `RunCodeOfType`, `addImgInst`, `drawImage`, `drawString`, `eventStatus`, `getTextWidth`, `getX`, `getY`, `moveTo`, `push`, `setFont`, `set_alpha`, `split`, `timeDisp2`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyList`, `DummyList2`, `DummyNumber4`, `DummyText`, `DummyText2`, `EquipmentOrder`, `EquipmentQuantity`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `TimeAway`  

### _event_PLAY

**Inputs:** `e`

**Tables:** `ItemToCraftNAME[*]`, `MapDetails[*][0][0]`, `MapName[*]`, `NinjaInfo[29]`, `NinjaInfo[30]`, `RANDOlist[29][*]`, `SceneNPCquestInfo`, `SceneNPCquestInfo[*][3]`, `SceneNPCquestOrder`, `TournyStuff[*]`, `TournyStuff[*][*]`

```python
if this.wrapper.enabled and e == 5:
    if save.aa == 0:
        if FirebaseStorage.getServerVarLoad("GameVERSION") == 141
            or FirebaseStorage.getServerVarLoad("GameVERSION") == 140:
            if this._CloudLoadComplete == 1
                and this._PlayerCreationInfo[20] == 1
                and null != save.GetPlayersUsernames
                and len(save.GetPlayersUsernames) > 0.5:
                t = save.PlayerDATABASE
                i = str(save.GetPlayersUsernames[0])
                if t[i].Lv0[0] < 3
                    and len(save.GetPlayersUsernames) > 1
                    and this._PlayerCreationInfo[22] < 500:
                    save.PopupType = 145
                    createRecycledActor(
                        getActorType(40), 520, 260, 0
                    )
                elif save.OptionsListAccount[241] <= 141:
                    save.OptionsListAccount[241] = 141
                    if null != save.UserInfo[0]
                        and null != save.TimeAway.GlobalTime
                        and save.TimeAway.GlobalTime != 0:
                        if this._PlayerCreationInfo[12] == 0:
                            if save.OptionsListAccount[61] > 0.5:
                                t = save.FamilyValuesMap
                                t.WorldSelected = round(save.OptionsListAccount[61] - 1)
                            else:
                                if not (save.FamilyValuesMap.WorldSelected > FirebaseStorage.getServerVarLoad("WorldSelRNG")):
                                    t = save.FamilyValuesMap
                                    t.WorldSelected = randomInt(0, floor(FirebaseStorage.getServerVarLoad("WorldSelRNG")))
                                    s = 0
                                    while s < 30
                                        and (s++, FirebaseStorage.getServerVarLoadList("worldCounts")[floor(min(save.FamilyValuesMap.WorldSelected, len(FirebaseStorage.getServerVarLoadList("worldCounts"))))] > 50):
                                        t = save.FamilyValuesMap
                                        t.WorldSelected = randomInt(0, floor(FirebaseStorage.getServerVarLoad("WorldSelRNG")))
                                if len(save.GetPlayersUsernames) == 1:
                                    save.FamilyValuesMap.WorldSelected = 1
                            save.MinimizeTime = new Date().getTime() / 1000
                            this._PlayerCreationInfo[12] = 1
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                if save.PlayerDATABASE[str(o)].KillsLeft2Advance[163][0] == 100000
                                    or save.PlayerDATABASE[str(o)].KillsLeft2Advance[161][0] == 100000
                                    or save.PlayerDATABASE[str(o)].KillsLeft2Advance[156][0] == 100000
                                    or save.PlayerDATABASE[str(o)].KillsLeft2Advance[164][0] == 1000:
                                    for index in range(15):
                                        save.PlayerDATABASE[str(o)].KillsLeft2Advance[151
                                          + index][0] = CustomLists.MapDetails[151
                                          + index][0][0]
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                for index2 in range(len(save.PlayerDATABASE[str(o)].AnvilPA)):
                                    this._DummyNumber = index2
                                    for index3 in range(4):
                                        if save.PlayerDATABASE[str(o)].AnvilPA[floor(this._DummyNumber)][index3] < 0:
                                            save.PlayerDATABASE[str(o)].AnvilPA[floor(this._DummyNumber)][index3] = 0
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                save.PlayerDATABASE[str(o)].OptionsList[12] = 2
                            this._PlayerCreationInfo[37] = 1
                            WhenUPressPlayButton()
                            this._customEvent_onPLAY()
                            this._DummyTexto = str(LoadPlayerInfo(str(save.UserInfo[0])))
                            FirebaseStorage.selectUsername(FirebaseStorage.getUserNameList().indexOf(str(save.UserInfo[0])))
                            t = save.displayData
                            t.PlayerEquipmentOrder = save.EquipmentOrder
                            t = save.displayData
                            n = save.CharacterClass
                            t.PlayerClass = n
                            t = save.PlayerDATABASE
                            if "StatList" in t[str(save.UserInfo[0])].PersonalValuesMap:
                                t = save.PlayerDATABASE
                                n = FirebaseStorage.deepCopyList(t[str(save.UserInfo[0])].PersonalValuesMap.StatList)
                                save.DummyList = n
                            else:
                                n = []
                                r = Engine.engine
                                save.DummyList = n
                                save.DummyList.push(0)
                                save.DummyList.push(0)
                                save.DummyList.push(0)
                                save.DummyList.push(0)
                            while len(save.DummyList) < 4:
                                save.DummyList.push(0)
                            if len(save.DummyList) == 5:
                                save.DummyList.splice(
                                    4, 1
                                )
                            save.DummyList.push(save.Lv0[0])
                            this._DummyNumber = 0
                            for r in range(60):
                                if save.OptionsListAccount[71] < CustomLists.RANDOlist[29][r]:
                                    this._DummyNumber = min(50, r)
                                    break
                            save.DummyList.push(this._DummyNumber)
                            while len(save.DummyList) > 6:
                                save.DummyList.splice(
                                    6, 1
                                )
                            t = save.displayData
                            t.SAWLFstats = save.DummyList
                            save.DummyList = []
                            t = save.displayData
                            t.GN = save.OptionsListAccount[37]
                            t = save.displayData
                            n = save.OptionsListAccount[38]
                            t.Gi = n
                            t = CustomMaps.NonAFKscreens
                            if str(save.CurrentMap) in CustomMaps.NonAFKscreens:
                                r = Engine.engine
                                t = CustomMaps.NonAFKscreens
                                n = t[str(save.CurrentMap)]
                                save.CurrentMap = n
                            n = []
                            r = Engine.engine
                            save.LvTotal0 = n
                            save.LvTotal0.push(0)
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                save.LvTotal0[0] += save.PlayerDATABASE[str(o)].Lv0[0]
                            if save.GemItemsPurchased[55] > 0:
                                save.InvBagsUsed[20] = 4
                            if save.GemItemsPurchased[55] > 1:
                                save.InvBagsUsed[21] = 4
                            if save.GemItemsPurchased[55] > 2:
                                save.InvBagsUsed[22] = 4
                            if save.GemItemsPurchased[55] > 3:
                                save.InvBagsUsed[23] = 4
                            if save.GemItemsPurchased[55] > 4:
                                save.InvBagsUsed[24] = 4
                            if save.GemItemsPurchased[55] > 5:
                                save.InvBagsUsed[25] = 4
                            t = save.PlayerDATABASE
                            if "112" in t[str(save.GetPlayersUsernames[0])].InvBagsUsed:
                                save.InvBagsUsed[112] = 8
                            if not (save.OptionsListAccount[26] != 1
                                and save.OptionsListAccount[26] != 2):
                                FirebaseStorage.cleanMarkedFiles(true)
                            t = save.PlayerDATABASE
                            if t[str(save.GetPlayersUsernames[0])].Lv0[0] < 10
                                and (save.MonsterRespawnTime[149] > 100000 or save.MonsterRespawnTime[468] > 100000):
                                save.MonsterRespawnTime[149] = 86000
                                for index4 in range(30): # walks save.MonsterRespawnTime[468..497]
                                    save.MonsterRespawnTime[468 + index4] = 86000
                            n = []
                            save.DummyList = n
                            save.DummyList.push(0)
                            save.DummyList.push(0)
                            save.DummyList.push(0)
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                if save.PlayerDATABASE[str(o)].Lv0[5] > save.DummyList[2]:
                                    save.DummyList[2] = save.PlayerDATABASE[str(o)].Lv0[5]
                            if save.DummyList[2] > 15:
                                for index5 in range(4):
                                    save.DummyNumber4 = index5
                                    for index6 in range(4):
                                        save.DummyNumber5 = index6
                                        if save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1] == 0:
                                            save.DummyList[0] += 1
                                        save.DummyList[1] += save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1]
                            if save.DummyList[0] > 14:
                                for index7 in range(7):
                                    save.DummyNumber4 = index7
                                    for index8 in range(round(4 - 2 * floor(save.DummyNumber4 / 4))):
                                        if save.DummyNumber4 < 4:
                                            save.DummyNumber5 = index8
                                            save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1] = max(round(pow(save.DummyList[2], 1.07)), save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1])
                                        else:
                                            save.DummyNumber5 = index8
                                            save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1] = max(max(round(pow(save.DummyList[2], 0.8)
                                              - 6 * (save.DummyNumber4 - 4)), 0), save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1])
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                if save.PlayerDATABASE[str(o)].NPCdialogue.Lord_of_the_Hunt == 9999:
                                    for index9 in range(10):
                                        if save.PlayerDATABASE[str(o)].QuestComplete["Lord_of_the_Hunt" + round(index9 + 1)] == -1:
                                            t = save.PlayerDATABASE[str(o)].NPCdialogue
                                            n = CustomLists.SceneNPCquestInfo
                                            t.Lord_of_the_Hunt = n[CustomLists.SceneNPCquestOrder.indexOf("Lord_of_the_Hunt"
                                              + round(index9 + 1))][3]
                                            break
                                for t in range(9):
                                    if save.PlayerDATABASE[str(o)].QuestComplete["Lord_of_the_Hunt" + round(t + 1)] == 1
                                        and save.OptionsListAccount[47] < round(t + 1):
                                        save.OptionsListAccount[47] = round(t + 1)
                            if len(save.FurnaceLevels) > 6:
                                while len(save.FurnaceLevels) > 6:
                                    save.FurnaceLevels.splice(
                                        6, 1
                                    )
                            if len(save.AnvilCraftStatus) < 3:
                                this._dummyList = []
                                this._DummyNumber = 2
                                s = 0
                                while s < len(CustomLists.ItemToCraftNAME[floor(this._DummyNumber)]):
                                    r = s
                                    s += 1
                                    if r < 4 or r >= 22 and r < 28 or r == 47:
                                        this._dummyList.push(0)
                                    else:
                                        this._dummyList.push(-1)
                                save.AnvilCraftStatus.push(this._dummyList)
                                this._dummyList = []
                            for r in range(len(save.Boats)):
                                if save.Boats[r][0] > -1
                                    and save.Captains[floor(save.Boats[r][0])][0] == -1:
                                    save.Boats[r][0] = -1
                                    save.Boats[r][1] = -1
                                    save.Boats[r][2] = -1
                                    save.Boats[r][4] = 0
                            save.DummyList = []
                            save.DummyList.push(-1)
                            for r in range(len(save.Boats)):
                                if save.Boats[r][0] in save.DummyList:
                                    if save.Boats[r][0] != -1:
                                        save.Boats[r][0] = -1
                                        save.Boats[r][1] = -1
                                        save.Boats[r][2] = -1
                                        save.Boats[r][4] = 0
                                else:
                                    save.DummyList.push(save.Boats[r][0])
                            save.DummyList = []
                            for r in range(280):
                                Reg_ach_add_status(r, 0)
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                for index10 in range(len(save.PlayerDATABASE[str(o)].CardEquip)):
                                    if null == save.PlayerDATABASE[str(o)].CardEquip[index10]
                                        or "null" == str(save.PlayerDATABASE[str(o)].CardEquip[index10]):
                                        save.PlayerDATABASE[str(o)].CardEquip[index10] = "B"
                            save.DummyNumber4 = 0
                            g = len(save.SailChests)
                            for r in range(g):
                                if null == save.SailChests[floor(r - save.DummyNumber4)]:
                                    save.SailChests.splice(
                                        floor(r - save.DummyNumber4), 1
                                    )
                                    r = Engine.engine
                                    save.DummyNumber4 += 1
                            if save.InventorySelected < 0:
                                save.InventorySelected = 0
                            while floor(len(save.Ninja[104])) < floor(len(CustomLists.NinjaInfo[29]) / 3):
                                save.Ninja[104].push(0)
                            while floor(len(save.Ninja[105])) < floor(len(CustomLists.NinjaInfo[30 = OverkillQTY])):
                                save.Ninja[105].push(0)
                            e = save.PlayerDATABASE
                            e = keys(e)
                            i = len(e)
                            temp = 0
                            while temp < i:
                                o = e[temp++]
                                if null == save.PlayerDATABASE[str(o)].CardPreset:
                                    save.CardPreset = []
                                    if len(save.CardPreset) == 0:
                                        save.DummyList2 = []
                                        s = 0
                                        while s < 7:
                                            s += 1
                                            save.DummyList2 = []
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.DummyList2.push("B")
                                            save.CardPreset.push(FirebaseStorage.deepCopyList(save.DummyList2))
                                    t = save.PlayerDATABASE[str(o)]
                                    t.CardPreset = FirebaseStorage.deepCopyList(save.CardPreset)
                                if null == save.PlayerDATABASE[str(o)].LockedSlots:
                                    save.PlayerDATABASE[str(o)].LockedSlots = []
                                if len(save.PlayerDATABASE[str(o)].LockedSlots) == 0:
                                    save.LockedSlots = []
                                    if len(save.LockedSlots) == 0:
                                        save.DummyList2 = []
                                        g = 0
                                        while g < 112:
                                            g += 1
                                            save.DummyList2.push(0)
                                        g = Engine.engine
                                        save.LockedSlots = FirebaseStorage.deepCopyList(save.DummyList2)
                                    o = save.PlayerDATABASE[str(o)]
                                    o.LockedSlots = FirebaseStorage.deepCopyList(save.LockedSlots)
                            for r in range(len(save.CogOrder)):
                                if str(save.CogOrder[r]).startswith("Player_")
                                    and str(save.CogOrder[r]).substring(7, len(str(save.CogOrder[r]))) not in save.GetPlayersUsernames:
                                    save.CogOrder[r] = "Blank"
                            for r in range(len(save.BGunlocked)):
                                if null == save.BGunlocked[r]:
                                    save.BGunlocked[r] = 0
                            for r in range(len(save.ForgeItemQuantity)):
                                if save.ForgeItemQuantity[r] > 2000000000:
                                    save.ForgeItemQuantity[r] = 2000000000
                                save.ForgeItemQuantity[r] = round(save.ForgeItemQuantity[r])
                                if save.ForgeItemQuantity[r] < 0:
                                    save.ForgeItemQuantity[r] = 999000000
                            if save.GemItemsPurchased[105] == 4:
                                save.OptionsListAccount[32] = "1111"
                            if len(str(save.OptionsListAccount[32])) > 3
                                and "1111" != str(save.OptionsListAccount[32])
                                and round(str(save.OptionsListAccount[32]).charAt(0) + (str(save.OptionsListAccount[32]).charAt(1) + (str(save.OptionsListAccount[32]).charAt(2) + str(save.OptionsListAccount[32]).charAt(3)))) < save.GemItemsPurchased[105]:
                                save.OptionsListAccount[32] = str(save.OptionsListAccount[32]).charAt(0)
                                  + (str(save.OptionsListAccount[32]).charAt(1)
                                  + (str(save.OptionsListAccount[32]).charAt(2) + "1"))
                            if save.OptionsListAccount[322] > 0:
                                save.OptionsListAccount[322] = round(save.OptionsListAccount[322]
                                  - 1)
                            elif null != this._PlayerNamesOnAccount:
                                for index11 in range(len(save.GetPlayersUsernames)):
                                    e = save.TimeAway.GlobalTime
                                    t = save.PlayerDATABASE
                                    if e - t[str(save.GetPlayersUsernames[index11])].PlayerAwayTime <= 2592000:
                                        break
                                    if index11 == round(len(save.GetPlayersUsernames) - 1):
                                        save.OptionsListAccount[322] = 1
                            save.DummyNumber4 = Windwalker("InitializeTitanHP", 0, 0)
                            if len(save.Number2Letter) < 100:
                                for index12 in range(13):
                                    this._DummyNumber = index12
                                    for index13 in range(len(CustomLists.TournyStuff[floor(this._DummyNumber)])):
                                        save.Number2Letter.push(CustomLists.TournyStuff[floor(this._DummyNumber)][index13])
                            g = len(save.CogMap)
                            for r in range(g): # walks save.CogMap[0..g - 1]
                                if null == save.CogMap[r]:
                                    save.CogMap[r] = new StringMap()
                            if save.OptionsListAccount[153] >= 1:
                                FirebaseStorage.playButton(str(save.UserInfo[0]))
                                FirebaseStorage.setPlayerStatic(save.displayData)
                                save.NONdummies[7] = []
                                PlaySound("aShimmerz")
                                save.NONdummies[5] = -1
                                fadeOutSoundOnChannel(0, 0.4)
                                t = GameModel.get().scenes
                                e = t[getIDForScene(str(CustomLists.MapName[floor(save.CurrentMap)]))].getID()
                                o = 0
                                temp = 0
                                i = 0
                                if null == temp:
                                    temp = 0
                                if null == i:
                                    i = 0
                                g = createFadeOut(0.5, i << 16 | temp << 8 | o)
                                o = 0
                                temp = 0
                                i = 0
                                if null == temp:
                                    temp = 0
                                if null == i:
                                    i = 0
                                switchScene(
                                    e, g,
                                    createFadeIn(0.3, i << 16 | temp << 8 | o)
                                )
                            else:
                                save.PopupType = 160
                                createRecycledActor(
                                    getActorType(40), 520, 260, 0
                                )
                                this._PlayerCreationInfo[12] = 0
                    elif this._PlayerCreationInfo[0] != 1:
                        save.PopupType = 109
                        createRecycledActor(
                            getActorType(40), 780, 270, 0
                        )
                else:
                    save.PopupType = 172
                    createRecycledActor(
                        getActorType(40), 520, 260, 0
                    )
        else:
            if FirebaseStorage.getServerVarLoad("GameVERSION") == 9999:
                save.PopupType = 140
            else:
                save.PopupType = 139
            if Engine.SCALE != 2:
                createRecycledActor(
                    getActorType(40), 520, 260, 0
                )
            else:
                createRecycledActor(
                    getActorType(40), 700, 260, 0
                )
    else:
        recycleActor(getLastCreatedActor())
        save.DummyText = "I'm_gonna_have_to_ask_you_to_delete|your_Local_Storage_for_the|game_before_you_start_playing!|Come_ask_for_help_in|the_Discord_if_you_dont|know_how!"
        save.dummyActor = save.DummyText.split("|")
        r = save.dummyActor
        r.splice(0, 0, StringTools.replace(str(this._PlayerCreationInfo[1]), " ", "temp"))
        save.DummyList3 = []
        save.DummyList3.push(300)
        save.DummyList3.push(
            200
            - (16 * (len(save.dummyActor) - 2) + 50 + 10)
        )
        save.DummyText = "Game_Message"
        save.DummyPixelType = 6.01
        createRecycledActor(
            getActorType(38),
            save.DummyList3[0],
            save.DummyList3[1], 0
        )
```

**Uses:** `LoadPlayerInfo`, `PlaySound`, `Reg_ach_add_status`, `WhenUPressPlayButton`, `Windwalker`, `_customEvent_onPLAY`, `charAt`, `getID`, `getTime`, `indexOf`, `push`, `splice`, `split`, `substring`  
**Reads:** `AnvilCraftStatus`, `BGunlocked`, `Boats`, `Captains`, `CardPreset`, `CauldronInfo`, `CharacterClass`, `CogMap`, `CogOrder`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyList2`, `DummyList3`, `DummyNumber4`, `DummyNumber5`, `DummyPixelType`, `DummyText`, `EquipmentOrder`, `FamilyValuesMap`, `ForgeItemQuantity`, `FurnaceLevels`, `GemItemsPurchased`, `GetPlayersUsernames`, `InvBagsUsed`, `InventorySelected`, `LockedSlots`, `Lv0`, `LvTotal0`, `MinimizeTime`, `MonsterRespawnTime`, `NONdummies`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PlayerDATABASE`, `PopupType`, `SailChests`, `TimeAway`, `UserInfo`, `aa`, `displayData`, `dummyActor`  

### _event_PlayerCustomizing

**Tables:** `Genders`, `StarSigns`, `StarSigns[*][0]`, `StartingHat`

```python
if this.wrapper.enabled and this._PlayerCreationInfo[0] == 1:
    if getMouseX() > 760
        and getMouseX() < 936
        and getMouseY() > 23
        and getMouseY() < 63:
        if "Tap_Here_to_Change" == this._PlayerCreationInfo[1]:
            this._PlayerCreationInfo[1] = ""
        this._PlayerCreationInfo[5] = 1
        FirebaseStorage.showKeyboard(0)
    else:
        this._PlayerCreationInfo[5] = 0
        if getMouseX() > 717
            and getMouseX() < 808
            and getMouseY() > 64
            and getMouseY() < 133:
            this._PlayerCreationInfo[2] = if this._PlayerCreationInfo[2] == 0 then len(CustomLists.StarSigns)
              - 1 else this._PlayerCreationInfo[2]
              - 1
            while :
                if str(CustomLists.StarSigns[floor(this._PlayerCreationInfo[2])][0]) in save.StarSignsUnlocked:
                    break
                this._PlayerCreationInfo[2] = if this._PlayerCreationInfo[2] == 0 then len(CustomLists.StarSigns)
                  - 1 else this._PlayerCreationInfo[2]
                  - 1
        elif getMouseX() > 881
            and getMouseX() < 972
            and getMouseY() > 64
            and getMouseY() < 133:
            if this._PlayerCreationInfo[2] + 1 >= len(CustomLists.StarSigns):
                this._PlayerCreationInfo[2] = 0
            else:
                this._PlayerCreationInfo[2] += 1
            while e = save.StarSignsUnlocked, t = str(CustomLists.StarSigns[floor(this._PlayerCreationInfo[2])][0]), t not in save.StarSignsUnlocked:
                if this._PlayerCreationInfo[2] + 1 >= len(CustomLists.StarSigns):
                    this._PlayerCreationInfo[2] = 0
                else:
                    this._PlayerCreationInfo[2] += 1
        elif getMouseX() > 717
            and getMouseX() < 808
            and getMouseY() > 152
            and getMouseY() < 226:
            this._PlayerCreationInfo[3] = if this._PlayerCreationInfo[3] == 0 then len(CustomLists.Genders)
              - 1 else this._PlayerCreationInfo[3]
              - 1
        elif getMouseX() > 881
            and getMouseX() < 972
            and getMouseY() > 152
            and getMouseY() < 226:
            if this._PlayerCreationInfo[3] + 1 >= len(CustomLists.Genders):
                this._PlayerCreationInfo[3] = 0
            else:
                this._PlayerCreationInfo[3] += 1
        elif getMouseX() > 717
            and getMouseX() < 797
            and getMouseY() > 228
            and getMouseY() < 281:
            this._PlayerCreationInfo[4] = if this._PlayerCreationInfo[4] == 0 then len(CustomLists.StartingHat)
              - 1 else this._PlayerCreationInfo[4]
              - 1
        elif getMouseX() > 881
            and getMouseX() < 960
            and getMouseY() > 228
            and getMouseY() < 281:
            if this._PlayerCreationInfo[4] + 1 >= len(CustomLists.StartingHat):
                this._PlayerCreationInfo[4] = 0
            else:
                this._PlayerCreationInfo[4] += 1
        elif getMouseX() > 808
            and getMouseX() < 888
            and getMouseY() > 278
            and getMouseY() < 319
            and "" != this._PlayerCreationInfo[1]
            and "Tap_Here_to_Change" != this._PlayerCreationInfo[1]
            and this._PlayerCreationInfo[1] != this._PlayerCreationInfo[9]
            and this._PlayerCreationInfo[8] == 0:
            if "temp" == str(this._PlayerCreationInfo[1]).charAt(len(str(this._PlayerCreationInfo[1])) - 1)
                or "temp" == str(this._PlayerCreationInfo[1]).charAt(0):
                this._PlayerCreationInfo[9] = this._PlayerCreationInfo[1]
                this._PlayerCreationInfo[8] = 0
            else:
                FirebaseStorage.registerUsername(
                    StringTools.replace(str(this._PlayerCreationInfo[1]), " ", "temp"),
                    len(save.GetPlayersUsernames)
                )
                this._PlayerCreationInfo[8] = 1
```

**Uses:** `charAt`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `StarSignsUnlocked`  

### _event_ServerReached

**Inputs:** `e`

**Tables:** `NewCharLvReq[*]`

```python
if this.wrapper.enabled and this._loggingOut == 0:
    if null != FirebaseStorage.getUserNameList() and null == this._PlayerNamesOnAccount:
        save.GetPlayersUsernames = FirebaseStorage.getUserNameList()
        if this._ChangeServerVars == 0:
            this._ChangeServerVars = 1
            FirebaseStorage.startLoad()
        if FirebaseStorage.loadStatus() != 0:
            if this._CloudLoadComplete == 0:
                this._customEvent_LoadAllData()
            if this._CloudLoadComplete == 1 and FirebaseStorage.loadVarStatus() == 1:
                if this._ChangeTime == 0:
                    this._ChangeTime = 1
                    FirebaseStorage.requestTime()
                this._DummyTime = FirebaseStorage.getTime()
                if this._DummyTime != -1 and this._DummyTime > 0:
                    this._customEvent_AddNewStuff()
                    this._PlayerCreationInfo[20] = 1
                    save.MinimizeTime = new Date().getTime()
                    save.DummyNumber2 = this._DummyTime / 1000
                    save.DummyNumber4 = ArbitraryCode("InitializeNewAwayTime")
                    this._DummyNumber = save.DummyNumber2 - save.TimeAway.GlobalTime
                    s = save.TimeAway
                    s.GlobalTime = save.DummyNumber2
                    AwayTimers(this._DummyNumber)
                    this._PlayerNamesOnAccount = save.GetPlayersUsernames
                    this._PlayerCreationInfo[17] = 1
                    initialize1()
                    if len(save.PlayerDATABASE) != 0:
                        s = save.PlayerDATABASE
                        r = str(save.GetPlayersUsernames[0])
                        if r in save.PlayerDATABASE:
                            for index in range(6):
                                s = save.PlayerDATABASE
                                r = str(save.GetPlayersUsernames[0])
                                if str((index + 20)) in s[r].InvBagsUsed:
                                    r = save.InvBagsUsed
                                    o = save.PlayerDATABASE
                                    r[str((index + 20))] = o[str(save.GetPlayersUsernames[0])].InvBagsUsed[str((index
                                      + 20))]
                            s = save.PlayerDATABASE
                            if "112" in s[str(save.GetPlayersUsernames[0])].InvBagsUsed:
                                save.InvBagsUsed[112] = 8
                        o = save.PlayerDATABASE
                        o = keys(o)
                        r = len(o)
                        m = 0
                        while m < r:
                            s = o[m++]
                            if save.PlayerDATABASE[str(s)].PlayerAwayTime < 1000:
                                s = save.PlayerDATABASE[str(s)]
                                s.PlayerAwayTime = save.TimeAway.GlobalTime
    if null != this._PlayerNamesOnAccount
        and (this._PlayerCreationInfo[10] == 0 or this._PlayerCreationInfo[10] == 2):
        if this._PlayerCreationInfo[10] == 2:
            e = 0
            temp = this._Characters
            while e < len(temp):
                s = temp[e]
                e += 1
                recycleActor(s)
            for temp in range(6):
                if this._ImgInstListOn[2][temp] == 1:
                    removeImage(this._ImgInstList[2][temp])
                    this._ImgInstListOn[2][temp] = 0
                save.DummyNumber4 = 0
                o = save.PlayerDATABASE
                o = keys(o)
                r = len(o)
                m = 0
                while m < r:
                    s = o[m++]
                    save.DummyNumber4 += save.PlayerDATABASE[str(s)].Lv0[0]
                if len(this._PlayerNamesOnAccount) > temp + 6 * this._PlayerCreationInfo[16]:
                    save.DummyText = str(this._PlayerNamesOnAccount[floor(temp
                      + 6 * this._PlayerCreationInfo[16])])
                    s = save.OtherPlayers
                    recycleActor(s[save.DummyText].ActorEvents_20._HelmetActor)
                    r = save.OtherPlayers
                    recycleActor(r[save.DummyText].ActorEvents_20._WeaponActor)
                    o = save.OtherPlayers
                    recycleActor(o[save.DummyText].ActorEvents_20._CapeActor)
                    temp = save.OtherPlayers
                    recycleActor(temp[save.DummyText].ActorEvents_20._ShirtActor)
                    temp = save.OtherPlayers
                    recycleActor(temp[save.DummyText])
                    o = save.OtherPlayers
                    temp = save.DummyText
                    if temp in save.OtherPlayers:
                        deleteo[temp]
            this._PlayerCreationInfo[16] = this._PlayerCreationInfo[15]
        this._PlayerCreationInfo[10] = 1
        if len(this._PlayerNamesOnAccount) > 0:
            this._Characters = []
            for index2 in range(6):
                if len(this._PlayerNamesOnAccount) > index2 + 6 * this._PlayerCreationInfo[15]:
                    save.DummyText = str(this._PlayerNamesOnAccount[floor(index2
                      + 6 * this._PlayerCreationInfo[15])])
                    this._dummyList = []
                    this._dummyList.push(38 + 126 * index2)
                    this._dummyList.push(353)
                    createRecycledActor(
                        getActorType(20), this._dummyList[0]
                          - 21, this._dummyList[1]
                          - -27, 0
                    )
                    this._Characters.push(getLastCreatedActor())
                    s = save.OtherPlayers
                    r = str(this._PlayerNamesOnAccount[floor(index2
                      + 6 * this._PlayerCreationInfo[15])])
                    s[r] = getLastCreatedActor()
                    r = Engine.engine
                    save.DummyText = str(this._PlayerNamesOnAccount[floor(index2
                      + 6 * this._PlayerCreationInfo[15])])
                    createRecycledActor(
                        getActorType(31), this._dummyList[0]
                          - 21, this._dummyList[1]
                          - -27, 0
                    )
                    o = Engine.engine
                    save.DummyText = str(this._PlayerNamesOnAccount[floor(index2
                      + 6 * this._PlayerCreationInfo[15])])
                    createRecycledActor(
                        getActorType(24), this._dummyList[0]
                          - 21, this._dummyList[1]
                          - -27, 0
                    )
                else:
                    this._dummyList = []
                    this._dummyList.push(38 + 126 * index2)
                    this._dummyList.push(353)
                    save.DummyNumber4 = 0
                    o = save.PlayerDATABASE
                    o = keys(o)
                    r = len(o)
                    m = 0
                    while m < r:
                        s = o[m++]
                        save.DummyNumber4 += save.PlayerDATABASE[str(s)].Lv0[0]
                    if save.DummyNumber4 >= CustomLists.NewCharLvReq[floor(index2 + 6 * this._PlayerCreationInfo[15] + save.CurrenciesOwned.CharSlotsMTX)]:
                        this._ImgInstList[2][index2] = addImgInst("crb.png")
                        attachImageToHUD(this._ImgInstList[2][index2], floor(this._dummyList[0]
                          - 7), floor(this._dummyList[1]
                          - 28))
                    else:
                        this._ImgInstList[2][index2] = addImgInst("crbLock.png")
                        attachImageToHUD(this._ImgInstList[2][index2], floor(this._dummyList[0]
                          - 7), floor(this._dummyList[1]
                          - 59))
                    this._ImgInstListOn[2][index2] = 1
                    createRecycledActor(
                        getActorType(140), this._dummyList[0], this._dummyList[1], 0
                    )
                    this._Characters.push(getLastCreatedActor())
        else:
            this._dummyList = []
            this._dummyList.push(38)
            this._dummyList.push(353)
            attachImageToHUD(this._ImgInstList[2][0], floor(this._dummyList[0]
              - 7), floor(this._dummyList[1]
              - 28))
            this._ImgInstListOn[2][0] = 1
            createRecycledActor(
                getActorType(140), this._dummyList[0], this._dummyList[1], 0
            )
            this._Characters.push(getLastCreatedActor())
        this._customEvent_DivGods()
```

**Uses:** `ArbitraryCode`, `AwayTimers`, `_customEvent_AddNewStuff`, `_customEvent_DivGods`, `_customEvent_LoadAllData`, `addImgInst`, `getTime`, `initialize1`, `push`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber2`, `DummyNumber4`, `DummyText`, `GetPlayersUsernames`, `InvBagsUsed`, `MinimizeTime`, `OtherPlayers`, `PlayerDATABASE`, `TimeAway`  

### _event_swappages

**Tables:** `ItemNamesLANG[*][*]`, `ItemNamesLANG[0]`

```python
if this.wrapper.enabled:
    if IsXYmouseWithinBounds(0, 80, 476, 540) == 1:
        if this._LogoutCheck == 0:
            this._LogoutCheck = 1
        else:
            this._loggingOut = 1
            FirebaseStorage.signout()
            save.FamilyValuesMap.SwapPlayerStatus = "LoggedOut"
            e = GameModel.get().scenes[19].getID()
            t = 0
            i = 0
            s = 0
            if null == s:
                s = 0
            if null == i:
                i = 0
            if null == t:
                t = 0
            r = createFadeOut(0.5, t << 16 | i << 8 | s)
            s = 0
            i = 0
            t = 0
            if null == i:
                i = 0
            if null == t:
                t = 0
            switchScene(
                e, r,
                createFadeIn(0.5, t << 16 | i << 8 | s)
            )
    else:
        this._LogoutCheck = 0
    if IsXYmouseWithinBounds(195, 270, 476, 540) == 1:
        openURLInBrowser("https://discord.com/invite/idleon")
    if IsXYmouseWithinBounds(85, 190, 476, 540) == 1:
        if this._PatchNotesOpen == 0:
            this._PatchNotesOpen = 1
            attachImageToHUD(this._PatchNotesList[0], 85, 12)
            if this._PatchNotesList[12] == 0:
                this._PatchNotesList[9] = addImgInst("uiPatchTop"
                  + this._PatchNotesList[10]
                  + ".png")
                attachImageToHUD(this._PatchNotesList[9], 85, 12)
                this._PatchNotesList[12] = 1
            save.OptionsListAccount[97] = this._PatchNotesList[13]
        else:
            this._PatchNotesOpen = 0
            removeImage(this._PatchNotesList[0])
            if this._PatchNotesList[12] == 1:
                removeImage(this._PatchNotesList[9])
                this._PatchNotesList[12] = 0
    if this._PatchNotesOpen == 1:
        if IsXYmouseWithinBounds(726, 771, 5, 52) == 1:
            this._PatchNotesList[10] = min(this._PatchNotesList[10]
              + 1, this._PatchNotesList[13])
        elif IsXYmouseWithinBounds(726, 771, 53, 100) == 1:
            this._PatchNotesList[10] = max(this._PatchNotesList[10] - 1, 0)
    if IsXYmouseWithinBounds(256, 370, 476, 540) == 1:
        this._PlayerCreationInfo[36] = if this._PlayerCreationInfo[36] == 0 then 1 else 0
    if IsXYmouseWithinBounds(382, 690, 480, 530) == 1
        and this._PlayerCreationInfo[36] == 1:
        save.OptionsListAccount[153] = max(1, min(7, floor((getMouseX() - 382) / 44)
          + 1))
        this._PlayerCreationInfo[36] = 0
        save.ItemDefinitionsGET = FirebaseStorage.deepCopyMap(ItemDefinitions.get())
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions2.get())
        e = save.DummyMap
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            temp = e[i++]
            r = save.ItemDefinitionsGET
            r[str(temp)] = save.DummyMap[str(temp)]
        save.DummyMap = new StringMap()
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
        e = save.DummyMap
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            temp = e[i++]
            r = save.ItemDefinitionsGET
            r[str(temp)] = save.DummyMap[str(temp)]
        s = new StringMap()
        save.DummyMap = s
        ActionBlock("InitItemDefinitions", "no", 0, 0)
        if Language() >= 0:
            r = CustomLists
            s = LanguageLists2.ItemNamesLANG()
            r.ItemNamesLANG = s
            e = save.ItemDefinitionsGET
            e = keys(e)
            t = len(e)
            i = 0
            while i < t:
                temp = e[i++]
                r = cache.DNSM
                s = CustomLists.ItemNamesLANG[0].indexOf(save.ItemDefinitionsGET[str(temp)].displayName)
                r.ItemLangNameDN = s
                if cache.DNSM.ItemLangNameDN >= 0:
                    s = save.ItemDefinitionsGET[str(temp)]
                    s.displayName = CustomLists.ItemNamesLANG[floor(Language()
                      + 1)][floor(cache.DNSM.ItemLangNameDN)]
    if not (null == this._PlayerNamesOnAccount
        or this._ShowPgArrows != 1
        or isTransitioning()
        or this._PlayerCreationInfo[0] != 0
        or IsXYmouseWithinBounds(785, 955, 469, 536) != 1):
        if getMouseX() < 871:
            if this._PlayerCreationInfo[15] > 0:
                getActor(3).disableActorDrawing()
                save.UserInfo[0] = null
                this._PlayerCreationInfo[15] -= 1
                this._PlayerCreationInfo[10] = 2
        elif len(this._PlayerNamesOnAccount) >= 6 * (this._PlayerCreationInfo[15] + 1):
            getActor(3).disableActorDrawing()
            save.UserInfo[0] = null
            this._PlayerCreationInfo[15] += 1
            this._PlayerCreationInfo[10] = 2
        if this._PatchNotesOpen != 0:
            this._PatchNotesOpen = 0
            removeImage(this._PatchNotesList[0])
            if this._PatchNotesList[12] == 1:
                removeImage(this._PatchNotesList[9])
                this._PatchNotesList[12] = 0
        this._PlayerCreationInfo[17] = 1
    if IsXYmouseWithinBounds(4, 65, 67, 104) == 1
        and null != this._PlayerNamesOnAccount
        and save.PixelHelperActor[16].ActorEvents_245._GenInfoz[3] == 0
        and len(this._PlayerNamesOnAccount) > 1:
        r = save.PlayerDATABASE
        if r[str(save.GetPlayersUsernames[0])].Lv0[0] > 15:
            if save.OptionsListAccount[48] == 0:
                save.OptionsListAccount[48] = 1
            else:
                save.OptionsListAccount[48] = 0
```

**Uses:** `ActionBlock`, `IsXYmouseWithinBounds`, `Language`, `addImgInst`, `disableActorDrawing`, `getID`, `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `DummyMap`, `FamilyValuesMap`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `UserInfo`  

### init

**Tables:** `AnvilProductionInfo`, `BossDetails`, `BossDetails[*][0][0]`, `BossDetails[*][1][0]`, `BribeDescriptions`, `BugNestCurrentMap`, `EvolvingBundles`, `Hints`, `Hints[*]`, `ItemNamesLANG[*][*]`, `ItemNamesLANG[0]`, `ItemToCraftNAME`, `ItemToCraftNAME[*]`, `MapDetails`, `MapDetails[*][0]`, `MapDetails[*][0][*]`, `MapDetails[*][1][0]`, `PostOfficePossibleOrders`, `RANDOlist[31]`, `RANDOlist[31][*]`, `ShopQTY`, `ShopQTY[*]`, `ShopQTY[*][*]`, `StampDescriptions`, `StampDescriptions[*]`, `TalentDescriptions`, `TalentDescriptions[*][3][0]`, `TalentIconNames`, `TalentOrder[*]`

```python
t = CustomLists
i = CustomLists.BribeDescriptions()
t.BribeDescriptions = i
runLater(200, null) given e:
    e = 0
    while e < len(CustomLists.EvolvingBundles):
        e += 1
runLater(400, null) given e:
    if len(save.OptionsListAccount) != 0:
        for index in range(len(save.OptionsListAccount)):
            if not (null != save.OptionsListAccount[index]
                and "null" != str(save.OptionsListAccount[index])):
                save.OptionsListAccount[index] = 0
if len(save.OptionsListAccount) != 0:
    for index2 in range(len(save.OptionsListAccount)):
        if null == save.OptionsListAccount[index2]
            or "null" == str(save.OptionsListAccount[index2]):
            save.OptionsListAccount[index2] = 0
save.DummyNumber = TalentCalc(-7044.5)
getActor(3).setAnimation("CharSelect")
this._PatchNotesOpen = 0
this._loggingOut = 0
this._ChangeTime = 0
this._PatchNotesList = []
this._MergePrevent = []
if len(save.GetPlayersUsernames) == 0:
    this._MergePrevent.push("temp")
else:
    this._MergePrevent.push(save.GetPlayersUsernames[0])
this._MergePrevent.push(0)
this._PatchNotesList.push(addImgInst("uiPatch.png"))
this._PatchNotesList.push("V1.05")
this._PatchNotesList.push("NEW_CONTENT;temp@temp*Complete_180_tasks_to_unlock_Recipes,_account_bonuses,_and_gems!temp@temp*Collect_cards_from_monsters_and_resources,_and_equip_them_for_bonuses!_Also_view_drop_tables!temp@temp*Desert_Boss_added!_Find_them_in_the_Twilight_Desert!")
this._PatchNotesList.push("temp@temp*Mining_minigame_is_here!_Smash_rocks_and_jump_over_holes!temp@_REQUESTED_FEATURES;temp@temp*Split_item_stacks_at_the_Storage_Chest!_Press_the_arrow_in_the_bottom_left_to_access!")
this._PatchNotesList.push("temp@temp*Storage_Info_now_viewable!_Open_your_inventory,_it's_the_3rd_button_above_your_stats!temp@temp*Power_of_10_Talents_will_now_show_exactly_how_much_of_a_bonus_you're_getting!")
this._PatchNotesList.push("temp@_GEM_SHOP_HAS_NEW_ITEMS;temp@temp*Brimstone_Forge_slots_now_available!_These_boost_speed_and_multi_bar_chance._@temp*Card_Slots_and_Packs_now_available!_You_can_EASILY_get_every_cardwithout_these,_dont_worry!temp@temp*TURKEY_HAT_IS_LEAVING_THE_STORE_VERY_SOON!_Buy_it_before_it's_gone_forever!")
this._PatchNotesList.push("temp@_BUG_FIXES;temp@temp*AFK_formula_now_calculates_the_multi_kills_that_your_talents_give_you._@temp*Several_talents,_bubbles,_and_Equipment_Misc_bonuses_have_been_fixed._@temp*FOR_FULL_PATCH_NOTES,_come_check_out_the_discord!_There's_a_JOIN_button_in_the_options!")
this._PatchNotesList.push("Some_of_your_Anvil_Items_are_missing,_you_have_to_unlock_them_again_in_tasks!")
this._PatchNotesList.push("Don't_worry,_they're_easy_to_unlock,_wont_take_you_more_than_a_day_or_two!")
this._PatchNotesList.push(addImgInst("uiPatchTop2.png"))
this._PatchNotesList.push(19)
this._PatchNotesList.push(-1)
this._PatchNotesList.push(0)
this._PatchNotesList.push(this._PatchNotesList[10])
this._PatchNotesList.push(0)
this._CloudLoadComplete = 0
this._ChangeServerVars = 0
this._LogoutCheck = 0
this._ShowPgArrows = 1
this._DummyNumber2 = 0
getActor(3).disableActorDrawing()
FirebaseStorage.init()
FirebaseStorage.switchLevels("PlayerSelect")
FirebaseStorage.startServerVarLoad()
save.CurrentMap = 0
this._dummyList = FirebaseStorage.getUserNameList()
runLater(2000, null):
    pass
this._Characters = []
save.GetPlayersUsernames = null
i = []
t = Engine.engine
save.UserInfo = i
save.UserInfo.push(null)
runLater(60, null):
    createRecycledActor(
        getActorType(179), 0, 0, 0
    )
t = save.NormalText
if "*" in save.NormalText:
    deletet["*"]
t = save.NormalText
if "," in save.NormalText:
    deletet[","]
t = save.NormalText
if "!" in save.NormalText:
    deletet["!"]
t = save.NormalText
if "?" in save.NormalText:
    deletet["?"]
t = save.NormalText
if "'" in save.NormalText:
    deletet["'"]
t = save.NormalText
if "#" in save.NormalText:
    deletet["#"]
t = save.NormalText
if "|" in save.NormalText:
    deletet["|"]
t = save.NormalText
if "\\" in save.NormalText:
    deletet["\\"]
StarSigns(0)
save.PlayerHP = 15.525
save.Platforms[0] = 0
save.Platforms[1] = 17
getActor(2).setX(0)
getActor(2).setY(322)
getActor(1).setY(-83)
this._PlayerCreationInfo = []
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push("@")
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(null)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(save.BGselected)
this._PlayerCreationInfo.push(-1)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(-1)
this._PlayerCreationInfo.push(addImgInst("Blank.png"))
this._PlayerCreationInfo.push(addImgInst("Blank.png"))
this._PlayerCreationInfo.push(addImgInst("Blank.png"))
this._PlayerCreationInfo.push(addImgInst("Blank.png"))
this._PlayerCreationInfo.push(addImgInst("Blank.png"))
this._PlayerCreationInfo.push(addImgInst("Blank.png"))
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
runLater(3300, null):
    if save.OptionsListAccount[153] < 1:
        this._PlayerCreationInfo[36] = 1
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
this._PlayerCreationInfo.push(0)
runPeriodically(20, null):
    this._PlayerCreationInfo[35] += 1
    if this._PlayerCreationInfo[35] >= 3600:
        this._PlayerCreationInfo[35] = -1
this._PlayerCreationInfo[13] = 1
this._ImgInstList = []
this._ImgInstListOn = []
if Language() >= 0:
    this._ImgInstList.push(addImgInst("UIPlayerCreate"
      + save.Number2Letter[floor(Language())]
      + ".png"))
else:
    this._ImgInstList.push(addImgInst("UIPlayerCreate.png"))
this._ImgInstListOn.push(0)
this._ImgInstList.push(addImgInst("CharTxt.png"))
this._ImgInstListOn.push(0)
this._dummyList = []
for i in range(25):
    this._dummyList.push(addImgInst("crb.png"))
this._ImgInstList.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._dummyList.push(0)
this._ImgInstListOn.push(this._dummyList)
this._dummyList = []
this._dummyList.push(addImgInst("UIAnvilArrows2.png"))
this._dummyList.push(addImgInst("UIAnvilArrows1.png"))
this._ImgInstList.push(this._dummyList)
this._dummyList = []
attachImageToHUD(this._ImgInstList[3][0], 799, 489)
this._dummyList.push(0)
attachImageToHUD(this._ImgInstList[3][1], 900, 489)
this._dummyList.push(0)
this._ImgInstListOn.push(this._dummyList)
for i in range(20):
    t = save.MiscText
    if "ExpType5" not in save.MiscText:
        save.MiscText["ExpType" + round(5 + i)] = "LevelReq" + round(5 + i)
t = save.MiscText
if "ExpType12" not in save.MiscText:
    for index3 in range(19):
        save.MiscText["ExpType" + round(6 + index3)] = "LevelReq" + round(6 + index3)
t = save.NPCdialogue
if "Unmade_Character" not in save.NPCdialogue:
    save.NPCdialogue.Unmade_Character = -1
for i in range(12): # walks save.PlayerImgInst[0..11]
    save.PlayerImgInst[i] = if i < 8 then 0 else []
save.FamilyValuesMap.SwapPlayerStatus = "Login"
cache.DNSM.NPCaniTEMP = "Null"
this._playerWasCreated = 0
if save.DoOnce == 0:
    save.MenuType = 0
    save.MenuType2 = 0
    save.TakeDmgTimer = 0
    save.CurrentMap = 0
    r = keys(save.PlayerDATABASE)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        t = save.PlayerDATABASE[str(g)].MaxCarryCap
        if "Fishing" not in save.PlayerDATABASE[str(g)].MaxCarryCap:
            save.PlayerDATABASE[str(g)].MaxCarryCap.Fishing = 10
    save.MiscText.ExpType6 = "LevelReq6"
    save.MiscText["/"] = "slash"
    t = cache.DNSM
    if cache.DNSM.arbAcc3 is not set:
        cache.DNSM.arbAcc3 = 0.444
    save.CharacterClass = 1
    i = []
    t = Engine.engine
    save.LvTotal0 = i
    save.LvTotal0.push(0)
    r = keys(save.PlayerDATABASE)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        save.LvTotal0[0] += save.PlayerDATABASE[str(g)].Lv0[0]
    t = CustomLists
    i = CustomLists.ShopQTY()
    t.ShopQTY = i
    for i in range(len(CustomLists.ShopQTY)):
        save.DummyNumber = i
        this._dummyList = []
        for index4 in range(len(CustomLists.ShopQTY[floor(save.DummyNumber)])):
            this._dummyList.push(CustomLists.ShopQTY[floor(save.DummyNumber)][index4])
            if save.DummyNumber < len(save.ShopStock)
                and index4 >= len(save.ShopStock[floor(save.DummyNumber)]):
                save.ShopStock[floor(save.DummyNumber)].push(CustomLists.ShopQTY[floor(save.DummyNumber)][index4])
        if save.DummyNumber >= len(save.ShopStock):
            save.ShopStock.push(this._dummyList)
    for i in range(336): # walks save.ChestOrder[0..335]
        if null == save.ChestOrder[i]:
            if i < 24:
                save.ChestOrder.push("Blank")
            else:
                save.ChestOrder.push("LockedInvSpace")
            save.ChestQuantity.push(0)
            save.ChestMap.push(new StringMap())
    "WorldSelected" in save.FamilyValuesMap
    t = save.FamilyValuesMap
    if "SwapPlayerStatus" not in save.FamilyValuesMap:
        save.FamilyValuesMap.SwapPlayerStatus = "Starting"
    t = save.FamilyValuesMap
    if "MinigameHiscores" not in save.FamilyValuesMap:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.FamilyValuesMap.MinigameHiscores = this._dummyList
    t = save.FamilyValuesMap
    if "FishingToolkitOwned" not in save.FamilyValuesMap:
        i = []
        t = save.FamilyValuesMap
        save.FamilyValuesMap.FishingToolkitOwned = i
        save.FamilyValuesMap.FishingToolkitOwned.push([])
        save.FamilyValuesMap.FishingToolkitOwned[0].push(0)
        save.FamilyValuesMap.FishingToolkitOwned.push([])
        save.FamilyValuesMap.FishingToolkitOwned[1].push(0)
    t = save.FamilyValuesMap
    if "ColosseumHighscores" not in save.FamilyValuesMap:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.FamilyValuesMap.ColosseumHighscores = this._dummyList
    save.PersonalValuesMap.InstaRevives = 10
    if len(save.GemItemsPurchased) != 0 and len(save.GemItemsPurchased) > 73:
        t = save.PersonalValuesMap
        t.MinigamePlays = 12 + 4 * save.GemItemsPurchased[72]
    else:
        save.PersonalValuesMap.MinigamePlays = 12
    save.PersonalValuesMap.StarSign = 0
    save.PersonalValuesMap.Gender = 0
    save.PersonalValuesMap.FishingToolkit = []
    save.PersonalValuesMap.FishingToolkit.push(0)
    save.PersonalValuesMap.FishingToolkit.push(0)
    save.PersonalValuesMap.FishingSpotIndex = 0
    save.PersonalValuesMap.StatList = []
    save.PersonalValuesMap.StatList.push(0)
    save.PersonalValuesMap.StatList.push(0)
    save.PersonalValuesMap.StatList.push(0)
    save.PersonalValuesMap.StatList.push(0)
    t = CustomLists
    i = CustomLists.ItemToCraftNAME()
    t.ItemToCraftNAME = i
    n = 0
    while n < len(CustomLists.ItemToCraftNAME):
        i = n
        n += 1
        if i >= len(save.AnvilCraftStatus):
            save.AnvilCraftStatus.push([])
        this._dummyList = []
        this._DummyNumber = i
        i = 0
        while i < len(CustomLists.ItemToCraftNAME[floor(this._DummyNumber)]):
            d = i
            i += 1
            if d >= len(save.AnvilCraftStatus[floor(this._DummyNumber)]):
                save.AnvilCraftStatus[floor(this._DummyNumber)].push(-1)
            if this._DummyNumber == 0:
                if d != 19
                    and d != 18
                    and d != 17
                    and d != 15
                    and d != 13
                    and d != 11
                    and d != 9
                    and d != 7
                    and d != 6
                    and d != 999
                    and d != 999
                    and d != 999
                    and (d < 20 or d >= 28 and d < 36):
                    this._dummyList.push(max(0, save.AnvilCraftStatus[floor(this._DummyNumber)][d]))
                else:
                    this._dummyList.push(max(-1, save.AnvilCraftStatus[floor(this._DummyNumber)][d]))
            elif this._DummyNumber == 1:
                if d < 4 or d >= 18 and d < 24 or d == 39 or d == 40:
                    this._dummyList.push(max(0, save.AnvilCraftStatus[floor(this._DummyNumber)][d]))
                else:
                    this._dummyList.push(max(-1, save.AnvilCraftStatus[floor(this._DummyNumber)][d]))
            elif this._DummyNumber == 2 and (d < 4 or d >= 22 and d < 28 or d == 47):
                this._dummyList.push(max(0, save.AnvilCraftStatus[floor(this._DummyNumber)][d]))
            else:
                this._dummyList.push(max(-1, save.AnvilCraftStatus[floor(this._DummyNumber)][d]))
        save.AnvilCraftStatus[floor(this._DummyNumber)] = this._dummyList
    this._dummyList = []
    this._dummyList2 = []
    i = []
    save.StatueLevels = i
    for i in range(len(CustomLists.StatueInfo())):
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.StatueLevels.push(this._dummyList)
    save.UserInfo = []
    save.UserInfo.push(null)
    save.displayData = new StringMap()
    save.PlayerMoveMaps = []
    i = []
    t = Engine.engine
    save.DummyList2 = i
    save.PlayerMoveMaps.push(new StringMap())
    save.PlayerMoveMaps.push(new StringMap())
    save.PlayerMoveMaps.push(new StringMap())
    save.PlayerMoveMaps.push(new StringMap())
    for i in range(112): # walks save.InventoryOrder[0..111], save.ItemQuantity[0..111], save.ItemMap[0..111]
        save.InventoryOrder[i] = "Blank"
        save.ItemQuantity[i] = 0
        this._DummyMap = new StringMap()
        save.ItemMap[i] = this._DummyMap
    i = []
    save.SkillLevels = i
    if null == save.MonsterRespawnTime:
        i = []
        save.MonsterRespawnTime = i
        for i in range(2500):
            save.MonsterRespawnTime.push(0)
    elif len(save.MonsterRespawnTime) == 0:
        i = []
        save.MonsterRespawnTime = i
        for i in range(2500):
            save.MonsterRespawnTime.push(0)
    save.KillsLeft2Advance = []
    save.MonstersOnScreen = []
    t = CustomLists
    i = CustomLists.MapDetails()
    t.MapDetails = i
    for i in range(len(CustomLists.MapDetails)):
        this._DummyRepeatIndex = i
        this._dummyList = []
        for index5 in range(len(CustomLists.MapDetails[floor(this._DummyRepeatIndex)][0])):
            this._dummyList.push(CustomLists.MapDetails[floor(this._DummyRepeatIndex)][0][index5])
        save.KillsLeft2Advance.push(this._dummyList)
        this._DummyDistance = CustomLists.MapDetails[floor(this._DummyRepeatIndex)][1][0]
        save.MonstersOnScreen.push(this._DummyDistance)
    i = save.PlayerDATABASE
    r = keys(i)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        i = len(save.PlayerDATABASE[str(g)].KillsLeft2Advance)
        save.DummyNumber4 = i
        if save.DummyNumber4 < len(save.KillsLeft2Advance):
            for index6 in range(round(len(save.KillsLeft2Advance) - save.DummyNumber4)):
                this._DummyRepeatIndex = index6 + save.DummyNumber4
                save.PlayerDATABASE[str(g)].KillsLeft2Advance.push(save.KillsLeft2Advance[floor(this._DummyRepeatIndex)])
        i = 0
        while i < len(save.KillsLeft2Advance):
            this._DummyRepeatIndex = i++
            for index7 in range(len(save.KillsLeft2Advance[floor(this._DummyRepeatIndex)])):
                if save.KillsLeft2Advance[floor(this._DummyRepeatIndex)][index7] < save.PlayerDATABASE[str(g)].KillsLeft2Advance[floor(this._DummyRepeatIndex)][index7]:
                    save.PlayerDATABASE[str(g)].KillsLeft2Advance[floor(this._DummyRepeatIndex)][index7] = save.KillsLeft2Advance[floor(this._DummyRepeatIndex)][index7]
    n = 0
    while n < 12:
        i = n
        n += 1
        if i < 7:
            save.PlayerImgInst.push(0)
        else:
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.PlayerImgInst.push(this._dummyList)
    i = []
    save.PixelHelperActor = i
    save.PixelHelperActor.push(0)
    save.PixelHelperActor.push(0)
    for i in range(30):
        save.PixelHelperActor.push(0)
    createRecycledActor(
        getActorType(245), 0, 0, 0
    )
    save.ExpReq0 = []
    save.Lv0 = []
    i = []
    t = Engine.engine
    save.Exp0 = i
    n = 0
    while n < 25:
        i = n
        n += 1
        if i < 4:
            save.Lv0.push(1)
        elif i < 22:
            save.Lv0.push(0)
        else:
            save.Lv0.push(-1)
        save.Exp0.push(0)
        save.ExpReq0.push(15)
    save.EquipmentOrder = []
    save.EquipmentQuantity = []
    i = []
    t = Engine.engine
    save.EquipmentMap = i
    for i in range(3):
        this._dummyList = []
        this._dummyList.push("Blank")
        this._dummyList.push("Blank")
        this._dummyList.push("Blank")
        this._dummyList.push("Blank")
        this._dummyList.push("Blank")
        this._dummyList.push("Blank")
        this._dummyList.push("Blank")
        this._dummyList.push("Blank")
        if i != 2:
            this._dummyList.push("Blank")
            this._dummyList.push("Blank")
            this._dummyList.push("Blank")
            this._dummyList.push("Blank")
            this._dummyList.push("Blank")
            this._dummyList.push("Blank")
            this._dummyList.push("Blank")
            this._dummyList.push("Blank")
        save.EquipmentOrder.push(this._dummyList)
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        if i != 2:
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
        save.EquipmentQuantity.push(this._dummyList)
        this._dummyList = []
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        this._DummyMap = new StringMap()
        this._dummyList.push(this._DummyMap)
        if i != 2:
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
            this._DummyMap = new StringMap()
            this._dummyList.push(this._DummyMap)
        save.EquipmentMap.push(this._dummyList)
    save.QuestHelperMenu = []
if save.DoOnce == 0:
    save.AFKtarget = "Nothing"
    save.DoOnce = 0
    CustomLists = new StringMap()
    t = CustomLists
    t.ShopQTY = CustomLists.ShopQTY()
    t = CustomLists
    t.ShopNames = CustomLists.ShopNames()
    t = CustomLists
    t.TalentDescriptions = CustomLists.TalentDescriptions()
    t = CustomLists
    t.TalentIconNames = CustomLists.TalentIconNames()
    t = CustomLists
    t.ExpBarHues = CustomLists.ExpBarHues()
    t = CustomLists
    t.SkillNames = CustomLists.SkillNames()
    t = CustomLists
    t.SkillDescriptions = CustomLists.SkillDescriptions()
    t = CustomLists
    t.ObolXYcoords = CustomLists.ObolXYcoords()
    t = CustomLists
    t.ObolShapes = CustomLists.ObolShapes()
    t = CustomLists
    t.ObolRarities = CustomLists.ObolRarities()
    t = CustomLists
    t.ItemToCraftNAME = CustomLists.ItemToCraftNAME()
    t = CustomLists
    t.EquipmentTypeReq = CustomLists.EquipmentTypeReq()
    t = CustomLists
    t.SpeedNames = CustomLists.SpeedNames()
    t = CustomLists
    t.SceneTransitions = CustomLists.SceneTransitions()
    t = CustomLists
    t.PowerSuffixes = CustomLists.PowerSuffixes()
    t = CustomLists
    t.CarryCapItemNames = CustomLists.CarryCapItemNames()
    t = CustomLists
    t.ItemToCraftEXP = CustomLists.ItemToCraftEXP()
    t = CustomLists
    t.SceneNPCnodes = CustomLists.SceneNPCnodes()
    t = CustomLists
    t.SceneNPCquestOrder = CustomLists.SceneNPCquestOrder()
    t = CustomLists
    t.SceneNPCquestInfo = CustomLists.SceneNPCquestInfo()
    t = CustomLists
    t.ClassAccountBonus = CustomLists.ClassAccountBonus()
    t = CustomLists
    t.MapType = CustomLists.MapType()
    t = CustomLists
    t.MapDetails = CustomLists.MapDetails()
    t = CustomLists
    t.AnimationOffsets = CustomLists.AnimationOffsets()
    t = CustomLists
    t.StarSigns = CustomLists.StarSigns()
    t = CustomLists
    t.Genders = CustomLists.Genders()
    t = CustomLists
    t.StartingHat = CustomLists.StartingHat()
    t = CustomLists
    t.TalentOrder = CustomLists.TalentOrder()
    t = CustomLists
    t.WorldServerNames = CustomLists.WorldServerNames()
    t = CustomLists
    t.Num = CustomLists.Num()
    t = CustomLists
    t.CoinStrings = CustomLists.CoinStrings()
    t = CustomLists
    t.StampDescriptions = CustomLists.StampDescriptions()
    t = CustomLists
    t.MapName = CustomLists.MapName()
    t = CustomLists
    t.EquiptypeGens = CustomLists.EquiptypeGens()
    t = CustomLists
    t.PlayerSelectBG = CustomLists.PlayerSelectBG()
    t = CustomLists
    t.MapAFKtarget = CustomLists.MapAFKtarget()
    t = CustomLists
    t.MapMainNPC = CustomLists.MapMainNPC()
    t = CustomLists
    t.ClassPromotionChoices = CustomLists.ClassPromotionChoices()
    t = CustomLists
    t.BribeDescriptions = CustomLists.BribeDescriptions()
    t = CustomLists
    t.BossDetails = CustomLists.BossDetails()
    t = CustomLists
    t.BossAttackSequences = CustomLists.BossAttackSequences()
    t = CustomLists
    t.NonAFKmonsters = CustomLists.NonAFKmonsters()
    t = CustomLists
    t.AnvilProductionInfo = CustomLists.AnvilProductionInfo()
    t = CustomLists
    t.Hints = CustomLists3.Hints()
    t = CustomLists
    t.MapDispName = CustomLists.MapDispName()
    t = CustomLists
    t.OptionsTogglesData = CustomLists.OptionsTogglesData()
    t = CustomLists
    t.StampBonusIndex = CustomLists.StampBonusIndex()
    t = CustomLists
    t.NewCharLvReq = CustomLists.NewCharLvReq()
    t = CustomLists
    t.MapAFKtargetSide = CustomLists.MapAFKtargetSide()
    t = CustomLists
    t.StatueInfo = CustomLists.StatueInfo()
    t = CustomLists
    t.ColosseumInfo = CustomLists.ColosseumInfo()
    t = CustomLists
    t.ColosseumWaves = CustomLists.ColosseumWaves()
    t = CustomLists
    t.SkillLvReqSymbol = CustomLists.SkillLvReqSymbol()
    t = CustomLists
    t.FishToolkitInfo = CustomLists.FishToolkitInfo()
    t = CustomLists
    t.FishItemXYcoords = CustomLists.FishItemXYcoords()
    t = CustomLists
    t.ShopLocations = CustomLists.ShopLocations()
    t = CustomLists
    t.PostOfficePossibleOrders = CustomLists.PostOfficePossibleOrders()
    t = CustomLists
    t.PostOffUpgradeInfo = CustomLists2.PostOffUpgradeInfo()
    t = CustomLists
    t.NonDMGLinemonsterTypes = CustomLists.NonDMGLinemonsterTypes()
    t = CustomLists
    t.BugNestCurrentMap = CustomLists.BugNestCurrentMap()
    t = CustomLists
    t.BugNestInfo = CustomLists.BugNestInfo()
    t = CustomLists
    t.ClassNames = CustomLists.ClassNames()
    t = CustomLists
    t.BGselectOrder = CustomLists.BGselectOrder()
    t = CustomLists
    t.AlchemyCoords = CustomLists.AlchemyCoords()
    t = CustomLists
    t.AlchemyVialItems = CustomLists.AlchemyVialItems()
    t = CustomLists
    t.AlchemyDescription = CustomLists.AlchemyDescription()
    t = CustomLists
    t.AlchemyVialQTYreq = CustomLists.AlchemyVialQTYreq()
    t = CustomLists
    t.MTXinfo = CustomLists.MTXinfo()
    t = CustomLists
    t.MTXdescriptions = CustomLists.MTXdescriptions()
    t = CustomLists
    t.ClassFamilyBonuses = CustomLists.ClassFamilyBonuses()
    t = CustomLists
    t.ClassFamilyBonusDISPorder = CustomLists.ClassFamilyBonusDISPorder()
    t = CustomLists
    t.ChatboxMapRandoms = CustomLists.ChatboxMapRandoms()
    t = CustomLists
    t.CauldronP2Wbonuses = CustomLists.CauldronP2Wbonuses()
    t = CustomLists
    t.AlchemyVialItemsPCT = CustomLists.AlchemyVialItemsPCT()
    t = CustomLists
    t.QuestsToRECLAIM = CustomLists.QuestsToRECLAIM()
    t = CustomLists
    t.PlayerCapacities = CustomLists2.PlayerCapacities()
    t = CustomLists
    t.TaskDescriptions = CustomLists3.TaskDescriptions()
    t = CustomLists
    t.TaskShopDesc = CustomLists3.TaskShopDesc()
    t = CustomLists
    t.TaskUnlocks = CustomLists3.TaskUnlocks()
    t = CustomLists
    t.RANDOlist = CustomLists.RANDOlist()
    t = CustomLists
    t.CardStuff = CustomLists2.CardStuff()
    t = CustomLists
    t.PatchNotesInfo = CustomLists2.PatchNotesInfo()
    t = CustomLists
    t.CardsHideStats = CustomLists.CardsHideStats()
    t = CustomLists
    t.GuildBonuses = CustomLists2.GuildBonuses()
    t = CustomLists
    t.GuildIcons = CustomLists2.GuildIcons()
    t = CustomLists
    t.GuildGPtasks = CustomLists.GuildGPtasks()
    t = CustomLists
    t.SSignInfoUI = CustomLists3.SSignInfoUI()
    t = CustomLists
    t.StarQuests = CustomLists2.StarQuests()
    t = CustomLists
    t.CardSets = CustomLists2.CardSets()
    t = CustomLists
    t.WorshipInfo = CustomLists.WorshipInfo()
    t = CustomLists
    t.TrappingInfo = CustomLists3.TrappingInfo()
    t = CustomLists
    t.TrapBoxInfo = CustomLists3.TrapBoxInfo()
    t = CustomLists
    t.RefineryInfo = CustomLists3.RefineryInfo()
    t = CustomLists
    t.SteamAchieves = CustomLists3.SteamAchieves()
    t = CustomLists
    t.PrayerInfo = CustomLists2.PrayerInfo()
    t = CustomLists
    t.WorshipBASEinfos = CustomLists.WorshipBASEinfos()
    t = CustomLists
    t.WorshipNODESnETC = CustomLists.WorshipNODESnETC()
    t = CustomLists
    t.TDtraits = CustomLists3.TDtraits()
    t = CustomLists
    t.FlagReqs = CustomLists3.FlagReqs()
    t = CustomLists
    t.CogMatrices = CustomLists3.CogMatrices()
    t = CustomLists
    t.TowerInfo = CustomLists2.TowerInfo()
    t = CustomLists
    t.ShrineInfo = CustomLists2.ShrineInfo()
    t = CustomLists
    t.SaltLicks = CustomLists2.SaltLicks()
    t = CustomLists
    t.DeathNoteMobs = CustomLists.DeathNoteMobs()
    t = CustomLists
    t.CharFamInfo = CustomLists2.CharFamInfo()
    t = CustomLists
    t.YoutubeVideos = CustomLists2.YoutubeVideos()
    t = CustomLists
    t.AnvilRecipeHints = CustomLists2.AnvilRecipeHints()
    t = CustomLists
    t.DungPassiveStats = CustomLists2.DungPassiveStats()
    t = CustomLists
    t.DungEquipClassReq = CustomLists2.DungEquipClassReq()
    t = CustomLists
    t.RegAchieves = CustomLists3.RegAchieves()
    t = CustomLists
    t.AchieveSpacing = CustomLists2.AchieveSpacing()
    t = CustomLists
    t.DungPlatforms = CustomLists3.DungPlatforms()
    t = CustomLists
    t.AchieveOrderingz = CustomLists2.AchieveOrderingz()
    t = CustomLists
    t.AchSteam2Reg = CustomLists2.AchSteam2Reg()
    t = CustomLists
    t.ArcadeShopInfo = CustomLists2.ArcadeShopInfo()
    t = CustomLists
    t.DungEnhanceINFO = CustomLists2.DungEnhanceINFO()
    t = CustomLists
    t.AchBallzBonuses = CustomLists2.AchBallzBonuses()
    t = CustomLists
    t.UnlockinRNGitems = CustomLists2.UnlockinRNGitems()
    t = CustomLists
    t.DungPassiveStats2 = CustomLists2.DungPassiveStats2()
    t = CustomLists
    t.DungFlurboShop = CustomLists2.DungFlurboShop()
    t = CustomLists
    t.TraitDescriptions = CustomLists2.TraitDescriptions()
    t = CustomLists
    t.DungKEYCHAINS = CustomLists2.DungKEYCHAINS()
    t = CustomLists
    t.ArcadeRewardPossibilities = CustomLists2.ArcadeRewardPossibilities()
    t = CustomLists
    t.Dungeon3Jobs = CustomLists2.Dungeon3Jobs()
    t = CustomLists
    t.MealINFO = CustomLists2.MealINFO()
    t = CustomLists
    t.PetGenes = CustomLists3.PetGenes()
    t = CustomLists
    t.PetStats = CustomLists2.PetStats()
    t = CustomLists
    t.TerritoryInfo = CustomLists2.TerritoryInfo()
    t = CustomLists
    t.PetUpgradeINFO = CustomLists2.PetUpgradeINFO()
    t = CustomLists
    t.TerritoryINF = CustomLists2.TerritoryINF()
    t = CustomLists
    t.LabMainBonus = CustomLists2.LabMainBonus()
    t = CustomLists
    t.LabMainBonusDESC = CustomLists2.LabMainBonusDESC()
    t = CustomLists
    t.ChipDesc = CustomLists2.ChipDesc()
    t = CustomLists
    t.JewelDesc = CustomLists2.JewelDesc()
    t = CustomLists
    t.SigilDesc = CustomLists2.SigilDesc()
    t = CustomLists
    t.SkullShopDesc = CustomLists2.SkullShopDesc()
    t = CustomLists
    t.SailingMapPaths = CustomLists2.SailingMapPaths()
    t = CustomLists
    t.BoatsInHarbor = CustomLists2.BoatsInHarbor()
    t = CustomLists
    t.IslandInfo = CustomLists2.IslandInfo()
    t = CustomLists
    t.CloudsMap = CustomLists2.CloudsMap()
    t = CustomLists
    t.IslandInfobox = CustomLists2.IslandInfobox()
    t = CustomLists
    t.CaptainBonuses = CustomLists2.CaptainBonuses()
    t = CustomLists
    t.ArtifactInfo = CustomLists2.ArtifactInfo()
    t = CustomLists
    t.GamingUpgrades = CustomLists2.GamingUpgrades()
    t = CustomLists
    t.GamingBoxes = CustomLists2.GamingBoxes()
    t = CustomLists
    t.RandoListo2 = CustomLists2.RandoListo2()
    t = CustomLists
    t.GodsInfo = CustomLists2.GodsInfo()
    t = CustomLists
    t.DivStyle = CustomLists2.DivStyle()
    t = CustomLists
    t.SlabItemSort = CustomLists2.SlabItemSort()
    t = CustomLists
    t.AtomInfo = CustomLists2.AtomInfo()
    t = CustomLists
    t.RiftStuff = CustomLists2.RiftStuff()
    t = CustomLists
    t.GamingUpg = CustomLists2.GamingUpg()
    t = CustomLists
    t.CompanionDB = CustomLists2.CompanionDB()
    t = CustomLists
    t.IslandPlatformsInfo = CustomLists2.IslandPlatformsInfo()
    t = CustomLists
    t.WeeklyBOSS = CustomLists2.WeeklyBOSS()
    t = CustomLists
    t.WeeklyTASK = CustomLists2.WeeklyTASK()
    t = CustomLists
    t.WeeklyACTION = CustomLists2.WeeklyACTION()
    t = CustomLists
    t.WeeklySHOP = CustomLists2.WeeklySHOP()
    t = CustomLists
    t.DreamChallenge = CustomLists2.DreamChallenge()
    t = CustomLists
    t.DreamUpg = CustomLists2.DreamUpg()
    t = CustomLists
    t.SeedInfo = CustomLists2.SeedInfo()
    t = CustomLists
    t.MarketInfo = CustomLists2.MarketInfo()
    t = CustomLists
    t.NinjaInfo = CustomLists2.NinjaInfo()
    t = CustomLists
    t.NinjaUpg = CustomLists2.NinjaUpg()
    t = CustomLists
    t.JadeUpg = CustomLists2.JadeUpg()
    t = CustomLists
    t.SummonUnits = CustomLists2.SummonUnits()
    t = CustomLists
    t.SummonEnemies = CustomLists2.SummonEnemies()
    t = CustomLists
    t.SummonUPG = CustomLists3.SummonUPG()
    t = CustomLists
    t.Tome = CustomLists2.Tome()
    t = CustomLists
    t.Owlz = CustomLists2.Owlz()
    t = CustomLists
    t.LampWishes = CustomLists2.LampWishes()
    t = CustomLists
    t.HolesInfo = CustomLists2.HolesInfo()
    t = CustomLists
    t.HolesBuildings = CustomLists2.HolesBuildings()
    t = CustomLists
    t.CosmoUpgrades = CustomLists2.CosmoUpgrades()
    t = CustomLists
    t.GrimoireUpg = CustomLists2.GrimoireUpg()
    t = CustomLists
    t.UpgradeVault = CustomLists2.UpgradeVault()
    t = CustomLists
    t.CompanionSetsInfo = CustomLists2.CompanionSetsInfo()
    t = CustomLists
    t.CompassUpg = CustomLists3.CompassUpg()
    t = CustomLists
    t.Titans = CustomLists2.Titans()
    t = CustomLists
    t.EmperorBon = CustomLists2.EmperorBon()
    t = CustomLists
    t.ArcaneUpg = CustomLists2.ArcaneUpg()
    t = CustomLists
    t.Spelunky = CustomLists3.Spelunky()
    t = CustomLists
    t.SpelunkUpg = CustomLists3.SpelunkUpg()
    t = CustomLists
    t.SpelunkRocks = CustomLists3.SpelunkRocks()
    t = CustomLists
    t.SpelunkChapters = CustomLists3.SpelunkChapters()
    t = CustomLists
    t.GamingPalette = CustomLists3.GamingPalette()
    t = CustomLists
    t.MarketExoticInfo = CustomLists3.MarketExoticInfo()
    t = CustomLists
    t.CoralReef = CustomLists3.CoralReef()
    t = CustomLists
    t.LegendTalents = CustomLists3.LegendTalents()
    t = CustomLists
    t.ZenithMarket = CustomLists3.ZenithMarket()
    t = CustomLists
    t.BubbaUpg = CustomLists3.BubbaUpg()
    t = CustomLists
    t.Research = CustomLists3.Research()
    t = CustomLists
    t.ResGridSquares = CustomLists3.ResGridSquares()
    t = CustomLists
    t.Occurrences = CustomLists3.Occurrences()
    t = CustomLists
    t.MineheadUPG = CustomLists3.MineheadUPG()
    t = CustomLists
    t.TournyStuff = CustomLists3.TournyStuff()
    t = CustomLists
    t.EvolvingBundles = CustomLists3.EvolvingBundles()
    t = CustomLists
    t.AdvancedOptions = CustomLists3.AdvancedOptions()
    t = CustomLists
    t.TournyRewards = CustomLists3.TournyRewards()
    t = CustomLists
    t.ButtonTasks = CustomLists3.ButtonTasks()
    t = CustomLists
    t.SushiUPG = CustomLists3.SushiUPG()
    t = CustomLists
    t.HoleFountUPG = CustomLists3.HoleFountUPG()
    t = CustomLists
    t.ArmoryUpg = CustomLists3.ArmoryUpg()
    t = CustomLists
    t.RoyalResources = CustomLists3.RoyalResources()
    t = CustomLists
    t.OrbletMarket = CustomLists3.OrbletMarket()
    t = CustomLists
    t.JellyUPG = CustomLists3.JellyUPG()
    t = CustomLists
    t.LangMapName = LanguageLists.LangMapName()
    t = CustomLists
    t.TalentNamesLANG = LanguageLists.TalentNamesLANG()
    t = CustomLists
    t.TalentDescLANG = LanguageLists.TalentDescLANG()
    t = CustomLists
    t.BubbleLANG = LanguageLists3.BubbleLANG()
    t = CustomLists
    t.VialsLANG = LanguageLists3.VialsLANG()
    t = CustomLists
    t.AlchemyShopsLANG = LanguageLists3.AlchemyShopsLANG()
    t = CustomLists
    t.ItemNamesLANG = LanguageLists2.ItemNamesLANG()
    t = CustomLists
    t.MobNamesLANG = LanguageLists2.MobNamesLANG()
    t = CustomLists
    t.GemshopEtcLANG = LanguageLists2.GemshopEtcLANG()
    t = CustomLists
    t.gemshopDescLANG = LanguageLists2.gemshopDescLANG()
    t = CustomLists
    t.PlayerInfoStatsLANG = LanguageLists2.PlayerInfoStatsLANG()
    t = CustomLists
    t.ClassNamesLANG = LanguageLists2.ClassNamesLANG()
    t = CustomLists
    t.RandostuffLANG = LanguageLists2.RandostuffLANG()
    t = CustomLists
    t.EquipmentBonusMISC = LanguageLists2.EquipmentBonusMISC()
    t = CustomLists
    t.CardBonusDesc = LanguageLists2.CardBonusDesc()
    t = CustomLists
    t.SkillInfoDesc = LanguageLists2.SkillInfoDesc()
    t = CustomLists
    t.CompanionDefLANG = LanguageLists2.CompanionDefLANG()
    save.AttackMoveGET = CustomMaps.get()
    t = Engine.engine
    i = new StringMap()
    save.AttackCooldowns = i
    for i in range(len(CustomLists.TalentDescriptions)):
        if CustomLists.TalentDescriptions[i][3][0] == 1:
            save.AttackCooldowns[str(i)] = 0
    CustomMaps = new StringMap()
    t = CustomMaps
    t.NumberOfWeaponsMAP = CustomMapsREAL.NumberOfWeaponsMAP()
    t = CustomMaps
    t.TotalFramesPerSpriteForAnimationABC = CustomMapsREAL.TotalFramesPerSpriteForAnimationABC()
    t = CustomMaps
    t.AFKicons = CustomMapsREAL.AFKicons()
    t = CustomMaps
    t.AFKdescriptions = CustomMapsREAL.AFKdescriptions()
    t = CustomMaps
    t.MonsterDrops = CustomMapsREAL.MonsterDrops()
    t = CustomMaps
    t.DropTables = CustomMapsREAL.DropTables()
    t = CustomMaps
    t.ClassStatTypes = CustomMapsREAL.ClassStatTypes()
    t = CustomMaps
    t.GrassBossLimbs = CustomMapsREAL.GrassBossLimbs()
    t = CustomMaps
    t.ItemEquipDesc = CustomMapsREAL.ItemEquipDesc()
    t = CustomMaps
    t.ArrowBulletFrames = CustomMapsREAL.ArrowBulletFrames()
    t = CustomMaps
    t.Censorship = CustomMapsREAL.Censorship()
    t = CustomMaps
    t.ExtraLetters4Chat = CustomMapsREAL.ExtraLetters4Chat()
    t = CustomMaps
    t.MainQuests = CustomMapsREAL.MainQuests()
    t = CustomMaps
    t.NonAFKscreens = CustomMapsREAL.NonAFKscreens()
    t = CustomMaps
    t.MinigameANItoHS = CustomMapsREAL.MinigameANItoHS()
    t = CustomMaps
    t.FishPools = CustomMapsREAL.FishPools()
    t = CustomMaps
    t.NestActorNum = CustomMapsREAL.NestActorNum()
    t = CustomMaps
    t.NoReviveScreens = CustomMapsREAL.NoReviveScreens()
    t = CustomMaps
    t.IDforETCbonus = CustomMapsREAL.IDforETCbonus()
    t = CustomMaps
    t.TalentPow10Disp = CustomMapsREAL.TalentPow10Disp()
    t = CustomMaps
    t.DesertBossLimbs = CustomMapsREAL.DesertBossLimbs()
    t = CustomMaps
    t.ImgInstCards = CustomMapsREAL.ImgInstCards()
    t = CustomMaps
    t.IDforCardBonus = CustomMapsREAL.IDforCardBonus()
    t = CustomMaps
    t.AccountWideQuests = CustomMapsREAL.AccountWideQuests()
    t = CustomMaps
    t.TalentMultiDisp = CustomMapsREAL.TalentMultiDisp()
    t = CustomMaps
    t.GemShopExtraDisplay = CustomMapsREAL.GemShopExtraDisplay()
    t = CustomMaps
    t.IDforCardSETbonus = CustomMapsREAL.IDforCardSETbonus()
    t = CustomMaps
    t.MusicTracks = CustomMapsREAL.MusicTracks()
    t = CustomMaps
    t.WorshipMapType = CustomMapsREAL.WorshipMapType()
    t = CustomMaps
    t.CogMapKeys = CustomMapsREAL.CogMapKeys()
    t = CustomMaps
    t.CogMapSurroundDisp = CustomMapsREAL.CogMapSurroundDisp()
    t = CustomMaps
    t.GemPopupBundleMessages = CustomMapsREAL.GemPopupBundleMessages()
    t = CustomMaps
    t.DungMobs = CustomMapsREAL.DungMobs()
    t = CustomMaps
    t.DungItems = CustomMapsREAL.DungItems()
    t = CustomMaps
    t.XYoffsetCape = CustomMapsREAL.XYoffsetCape()
    t = CustomMaps
    t.RandoMap = CustomMapsREAL.RandoMap()
    t = CustomMaps
    t.SpecLetters = CustomMapsREAL.SpecLetters()
    t = CustomMaps
    t.SpecLetters2 = CustomMapsREAL.SpecLetters2()
    t = CustomMaps
    t.TalentEnhDisp = CustomMapsREAL.TalentEnhDisp()
    t = CustomMaps
    t.NjEQ = CustomMapsREAL.NjEQ()
    t = CustomMaps
    t.MapMulticharReq = CustomMapsREAL.MapMulticharReq()
    t = CustomMaps
    t.CompassIconz = CustomMapsREAL.CompassIconz()
    t = CustomMaps
    t.EquipmentSets = CustomMapsREAL.EquipmentSets()
    t = CustomMaps
    t.SpelunkingOverworldZones = CustomMapsREAL.SpelunkingOverworldZones()
    t = CustomMaps
    t.PetIDtoBundle = CustomMapsREAL.PetIDtoBundle()
    t = CustomMaps
    t.RG_KillReq = CustomMapsREAL.RG_KillReq()
    t = CustomMaps
    t.BuffChanger = CustomMapsREAL.BuffChanger()
    t = CustomMaps
    t.NPCdialogue0 = LanguageNPClist.NPCdialogue0()
    t = CustomMaps
    t.NPCdialogue1 = LanguageNPClist2.NPCdialogueGer()
    t = CustomMaps
    t.NPCdialogue2 = LanguageNPClist4.NPCdialogueKorea()
    t = CustomMaps
    t.NPCdialogue3 = LanguageNPClist3.NPCdialogueJapan()
    t = CustomMaps
    t.NPCdialogue4 = LanguageNPClist5.NPCdialogueChina()
    save.ItemDefinitionsGET = FirebaseStorage.deepCopyMap(ItemDefinitions.get())
    t = Engine.engine
    save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions2.get())
    r = keys(save.DummyMap)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        t = save.ItemDefinitionsGET
        t[str(g)] = save.DummyMap[str(g)]
    save.DummyMap = new StringMap()
    t = Engine.engine
    save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
    r = keys(save.DummyMap)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        t = save.ItemDefinitionsGET
        t[str(g)] = save.DummyMap[str(g)]
    save.DummyMap = new StringMap()
    ActionBlock("InitItemDefinitions", "no", 0, 0)
    save.MonsterDefinitionsGET = MonsterDefinitions.get()
    performETCaction("MonsterRespawnTimeReset")
    save.DialogueDefGET = DialogueDefinitions.get()
    t = Engine.engine
    save.DummyMap = DialogueDefinitions2.get()
    r = keys(save.DummyMap)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        t = save.DialogueDefGET
        t[str(g)] = save.DummyMap[str(g)]
    save.DummyMap = new StringMap()
    if Language() >= 0:
        t = CustomLists
        t.ItemNamesLANG = LanguageLists2.ItemNamesLANG()
        r = keys(save.ItemDefinitionsGET)
        temp = len(r)
        o = 0
        while o < temp:
            g = r[o++]
            t = cache.DNSM
            t.ItemLangNameDN = CustomLists.ItemNamesLANG[0].indexOf(save.ItemDefinitionsGET[str(g)].displayName)
            if cache.DNSM.ItemLangNameDN >= 0:
                g = save.ItemDefinitionsGET[str(g)]
                g.displayName = CustomLists.ItemNamesLANG[floor(Language()
                  + 1)][floor(cache.DNSM.ItemLangNameDN)]
    save.NPCdialogue = new StringMap()
    save.MaxCarryCap = new StringMap()
    save.MaxCarryCap.Mining = 10
    save.MaxCarryCap.Chopping = 10
    save.MaxCarryCap.Foods = 10
    save.MaxCarryCap.Quests = 10
    save.MaxCarryCap.Statues = 10
    save.MaxCarryCap.bCraft = 10
    save.MaxCarryCap.Fishing = 10
    save.MaxCarryCap.Bugs = 10
    save.MaxCarryCap.Critters = 10
    save.MaxCarryCap.Souls = 10
    save.MaxCarryCap.fillerz = 10
    i = []
    t = Engine.engine
    save.FoodCooldowns = i
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    save.FoodCooldowns.push(0)
    if save.OptionsList[17] == 1:
        this._TutQuestDid = 1
    i = []
    t = Engine.engine
    save.OptionsList = i
    if len(save.OptionsList) == 0:
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(2)
        save.OptionsList.push(0)
        save.OptionsList.push(1)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push([])
        save.OptionsList.push(-1)
        save.OptionsList.push(0)
        save.OptionsList.push([])
        save.OptionsList[11].push(710)
        save.OptionsList[11].push(10)
        save.OptionsList.push(0)
        save.OptionsList.push([])
        save.OptionsList[13].push(1)
        save.OptionsList[13].push(1)
        save.OptionsList[13].push("Scripticus2")
        save.OptionsList[13].push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(1)
        save.OptionsList.push(1)
        save.OptionsList.push(1)
        save.OptionsList.push(0)
        save.OptionsList.push(1)
        save.OptionsList.push(1)
        save.OptionsList.push(0)
        save.OptionsList.push(1)
        save.OptionsList.push(1)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
        save.OptionsList.push(0)
    if len(save.OptionsList) < 34:
        save.OptionsList.push(0)
    r = keys(save.PlayerDATABASE)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        if len(save.PlayerDATABASE[str(g)].OptionsList) < 34:
            save.PlayerDATABASE[str(g)].OptionsList.push(0)
    if len(Utils.mapToList(save.PlayerDATABASE, "keys")) > 0:
        t = save.PlayerDATABASE
        Config.antialias = t[str(Utils.mapToList(save.PlayerDATABASE, "keys")[0])].OptionsList[33] == 1
    save.OptionsList[13][3] = 0
    t = save.CurrenciesOwned
    if "KeysAll" not in save.CurrenciesOwned:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.CurrenciesOwned.KeysAll = this._dummyList
    t = save.CurrenciesOwned
    if "TalentPoints" not in save.CurrenciesOwned:
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.CurrenciesOwned.TalentPoints = this._dummyList
    t = save.CurrenciesOwned
    if "ObolFragments" not in save.CurrenciesOwned:
        save.CurrenciesOwned.ObolFragments = 0
    t = save.CurrenciesOwned
    if "AFKdoubles" not in save.CurrenciesOwned:
        save.CurrenciesOwned.AFKdoubles = 3
    t = save.CurrenciesOwned
    if "WorldTeleports" not in save.CurrenciesOwned:
        save.CurrenciesOwned.WorldTeleports = 50
    t = save.CurrenciesOwned
    if "CharSlotsMTX" not in save.CurrenciesOwned:
        save.CurrenciesOwned.CharSlotsMTX = 0
    t = save.CurrenciesOwned
    if "Gems" not in save.CurrenciesOwned:
        save.CurrenciesOwned.Gems = 0
    t = save.CurrenciesOwned
    if "ColosseumTickets" not in save.CurrenciesOwned:
        save.CurrenciesOwned.ColosseumTickets = 5
    t = save.CurrenciesOwned
    if "DeliveryBoxComplete" not in save.CurrenciesOwned:
        save.CurrenciesOwned.DeliveryBoxComplete = 0
    t = save.CurrenciesOwned
    if "DeliveryBoxStreak" not in save.CurrenciesOwned:
        save.CurrenciesOwned.DeliveryBoxStreak = 0
    t = save.CurrenciesOwned
    if "DeliveryBoxMisc" not in save.CurrenciesOwned:
        save.CurrenciesOwned.DeliveryBoxMisc = 0
    t = save.CurrenciesOwned
    if "SilverPens" not in save.CurrenciesOwned:
        save.CurrenciesOwned.SilverPens = 0
    t = save.CurrenciesOwned
    if "GoldPens" not in save.CurrenciesOwned:
        save.CurrenciesOwned.GoldPens = 0
    t = save.CurrenciesOwned
    if "AnvilTabsOwned" not in save.CurrenciesOwned:
        save.CurrenciesOwned.AnvilTabsOwned = 1
    i = []
    t = Engine.engine
    save.AttackLoadout = i
    for i in range(10):
        this._DummyRepeatIndex = i
        this._dummyList = []
        this._dummyList.push("Null")
        this._dummyList.push("Null")
        this._dummyList.push("Null")
        this._dummyList.push("Null")
        this._dummyList.push("Null")
        this._dummyList.push("Null")
        save.AttackLoadout.push(this._dummyList)
    if len(save.StampLevel) == 0:
        save.StampLevel.push([])
        save.StampLevel.push([])
        save.StampLevel.push([])
        save.StampLevelMAX.push([])
        save.StampLevelMAX.push([])
        save.StampLevelMAX.push([])
    save.Money = 0
    i = round(2 + save.GemItemsPurchased[59])
    save.FoodSlotsOwned = i
    for i in range(2):
        this._DummyNumber = i
        this._dummyList2 = []
        for index8 in range(len(CustomLists.StampDescriptions)):
            this._dummyList = []
            this._DummyRepeatIndex = index8
            for index9 in range(len(CustomLists.StampDescriptions[floor(this._DummyRepeatIndex)])):
                if this._DummyNumber == 0:
                    if index9 < len(save.StampLevel[floor(this._DummyRepeatIndex)]):
                        this._dummyList.push(save.StampLevel[floor(this._DummyRepeatIndex)][index9])
                    else:
                        this._dummyList.push(0)
                if this._DummyNumber == 1:
                    if index9 < len(save.StampLevelMAX[floor(this._DummyRepeatIndex)]):
                        this._dummyList.push(save.StampLevelMAX[floor(this._DummyRepeatIndex)][index9])
                    else:
                        this._dummyList.push(0)
            this._dummyList2.push(this._dummyList)
        if this._DummyNumber == 0:
            save.StampLevel = this._dummyList2
        else:
            save.StampLevelMAX = this._dummyList2
    n = 0
    while n < len(CustomLists.BribeDescriptions):
        i = n
        n += 1
        if i >= len(save.BribeStatus):
            if i < 6:
                save.BribeStatus.push(0)
            else:
                save.BribeStatus.push(-1)
    this._DummyNumber = len(save.BossInfo)
    for i in range(len(CustomLists.BossDetails)):
        if len(save.BossInfo) < len(CustomLists.BossDetails):
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(CustomLists.BossDetails[floor(i
              + this._DummyNumber)][0][0])
            this._dummyList.push(CustomLists.BossDetails[floor(i
              + this._DummyNumber)][1][0])
            save.BossInfo.push(this._dummyList)
    save.AnvilPA = []
    i = []
    t = Engine.engine
    save.AnvilPAstats = i
    for i in range(len(CustomLists.AnvilProductionInfo)):
        if len(save.AnvilPA) < round(i + 1):
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.AnvilPA.push(this._dummyList)
    if len(save.AnvilPAselect) == 0:
        save.AnvilPAselect.push(-1)
    if len(save.AnvilPAstats) == 0:
        save.AnvilPAstats.push(1)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
        save.AnvilPAstats.push(0)
    for i in range(len(CustomLists.Hints)):
        save.DummyNumber4 = i
        if i >= len(save.HintStatus):
            save.HintStatus.push([])
        i = 0
        while i < len(CustomLists.Hints[floor(save.DummyNumber4)]):
            d = i
            i += 1
            if d >= len(save.HintStatus[floor(save.DummyNumber4)]):
                save.HintStatus[floor(save.DummyNumber4)].push(-1)
    save.SkillLevelsMAX = []
    i = []
    t = Engine.engine
    save.SkillLevels = i
    for i in range(len(CustomLists.TalentIconNames)):
        save.SkillLevels.push(0)
        save.SkillLevelsMAX.push(-1)
    n = 0
    while n < len(CustomLists.TalentIconNames):
        i = n
        n += 1
        if i < 10 and i != 1 and i != 2 and i != 3:
            save.SkillLevelsMAX[floor(CustomLists.TalentOrder[i])] = 100
    cache.DNSM.ExtraMinEff = 1
    i = new StringMap()
    save.InvBagsUsed = i
    if len(save.BugInfo) < 1:
        this._dummyList = []
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        this._dummyList.push(-10)
        save.BugInfo.push(this._dummyList)
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.BugInfo.push(this._dummyList)
        this._dummyList = []
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        this._dummyList.push(0)
        save.BugInfo.push(this._dummyList)
    if len(CustomLists.BugNestCurrentMap) > len(save.BugInfo[0]):
        this._DummyNumber = len(CustomLists.BugNestCurrentMap) - len(save.BugInfo[0])
        for index10 in range(floor(this._DummyNumber)):
            save.BugInfo[0].push(-10)
            save.BugInfo[1].push(0)
            save.BugInfo[2].push(0)
    if len(save.PostOfficeInfo) < 3:
        i = []
        save.PostOfficeInfo = i
        save.PostOfficeInfo.push([])
        save.PostOfficeInfo.push([])
        save.PostOfficeInfo.push([])
        for i in range(len(CustomLists.PostOfficePossibleOrders)):
            if len(save.PostOfficeInfo[0]) <= i:
                this._dummyList = []
                this._dummyList.push(0)
                this._dummyList.push(0)
                this._dummyList.push(-1)
                save.PostOfficeInfo[0].push(this._dummyList)
                this._dummyList = []
                this._dummyList.push(0)
                this._dummyList.push(0)
                save.PostOfficeInfo[1].push(this._dummyList)
                this._dummyList = []
                this._dummyList.push(0)
                this._dummyList.push(0)
                this._dummyList.push(0)
                this._dummyList.push(0)
                this._dummyList.push(0)
                this._dummyList.push(0)
                this._dummyList.push(0)
                this._dummyList.push(0)
                save.PostOfficeInfo[2].push(this._dummyList)
                OfficeboxOrders("Change", i)
    i = []
    save.DummyList2 = i
    while 0 < 36:
        i = []
        t = Engine.engine
        save.DummyList = i
        save.DummyList.push(0)
        save.DummyList2.push(save.DummyList)
    if len(save.PostOfficeInfo) < 4:
        save.PostOfficeInfo.push([])
    save.PostOfficeInfo[3] = save.DummyList2
    save.PrayersActive = []
    save.PlayerStuff = []
    save.PlacedTraps = []
n = 0
while n < len(CustomLists.RANDOlist[31]):
    i = n
    n += 1
    if i < 26:
        t = save.MiscText
        g = "1" + CustomLists.RANDOlist[31][i]
        if g in save.MiscText:
            g = save.MiscText
            t = str(CustomLists.RANDOlist[31][i])
            if g[t] != "1" + CustomLists.RANDOlist[31][i]:
                g = save.MiscText
                t = str(CustomLists.RANDOlist[31][i])
                g[t] = "1" + CustomLists.RANDOlist[31][i]
        else:
            g = save.MiscText
            b = str(CustomLists.RANDOlist[31][i])
            g[b] = "1" + CustomLists.RANDOlist[31][i]
    else:
        d = save.MiscText
        R = str(CustomLists.RANDOlist[31][i])
        if R in save.MiscText:
            if CustomLists.RANDOlist[31][i] != CustomLists.RANDOlist[31][i]:
                b = save.MiscText
                d = str(CustomLists.RANDOlist[31][i])
                b[d] = CustomLists.RANDOlist[31][i]
        else:
            d = save.MiscText
            R = str(CustomLists.RANDOlist[31][i])
            d[R] = CustomLists.RANDOlist[31][i]
save.QuestStatus = new StringMap()
t = Engine.engine
save.QuestComplete = new StringMap()
i = save.DialogueDefGET
r = keys(i)
temp = len(r)
o = 0
while o < temp:
    g = r[o++]
    save.DummyText = str(g)
    t = save.DialogueDefGET
    g = save.DummyText
    for i in range(len(t[g][1])):
        this._DummyRepeatIndex = i
        t = Engine.engine
        g = save.DialogueDefGET
        b = save.DummyText
        save.DummyList3 = g[b][1][floor(this._DummyRepeatIndex)]
        if save.DummyList3[0] == 4 or save.DummyList3[0] == 1:
            save.DummyList2 = []
            for d in range(len(save.DummyList3[3])):
                if save.DummyList3[0] == 4:
                    save.DummyList2.push(save.DummyList3[3][d][3])
                elif save.DummyList3[0] == 1:
                    save.DummyList2.push(0)
            g = save.QuestStatus
            t = str(save.DummyList3[8])
            g[t] = FirebaseStorage.deepCopyList(save.DummyList2)
            g = save.QuestComplete
            g[str(save.DummyList3[8])] = -1
            i = save.PlayerDATABASE
            i = keys(i)
            g = len(i)
            t = 0
            while t < g:
                b = i[t++]
                d = save.PlayerDATABASE[str(b)].QuestStatus
                R = str(save.DummyList3[8])
                if R not in save.PlayerDATABASE[str(b)].QuestStatus:
                    d = save.PlayerDATABASE[str(b)].QuestStatus
                    R = str(save.DummyList3[8])
                    d[R] = FirebaseStorage.deepCopyList(save.DummyList2)
                    b = save.PlayerDATABASE[str(b)].QuestComplete
                    b[str(save.DummyList3[8])] = -1
if this._TutQuestDid == 1:
    save.DummyList2 = []
    save.DummyList2.push(0)
    t = save.QuestStatus
    t.Secretkeeper1 = save.DummyList2
    save.QuestComplete.Secretkeeper1 = 1
initialize1()
if save.OptionsListAccount[50] > 5 and save.OptionsListAccount[51] > 5:
    setVolumeForAllSounds(
        save.OptionsListAccount[50] / 100
    )
    loopSoundOnChannel(
        getSound(420), 0
    )
    setVolumeForChannel(
        save.OptionsListAccount[51] / 100, 0
    )
save.DummyList = []
i = []
t = Engine.engine
save.DummyList2 = i
for i in range(21):
    save.DummyList.push("Blank")
    save.DummyList2.push(this._DummyMap)
save.ObolEquippedOrder[0] = save.DummyList
save.ObolEquippedMap[0] = save.DummyList2
if len(save.ObolEquippedMap) < 2:
    save.ObolEquippedMap = []
    save.DummyList2 = []
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.ObolEquippedMap.push(save.DummyList2)
    i = []
    t = Engine.engine
    save.DummyList2 = i
    for i in range(24):
        save.DummyList2.push(new StringMap())
    save.ObolEquippedMap.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.ObolEquippedMap.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(new StringMap())
    save.ObolEquippedMap.push(save.DummyList2)
if len(save.ObolEquippedOrder) < 2:
    save.DummyList = []
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.ObolEquippedOrder.push(save.DummyList)
if len(save.ObolEquippedOrder) < 3:
    save.DummyList = []
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.DummyList.push("Blank")
    save.ObolEquippedOrder.push(save.DummyList)
if len(save.ObolEquippedOrder) < 4:
    save.DummyList = []
    save.DummyList.push("Blank")
    save.ObolEquippedOrder.push(save.DummyList)
save.Cards[2] = []
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.Cards[2].push("B")
save.AnvilPAselect = []
save.AnvilPAselect.push(-1)
t = save.TimeAway
t.Player = save.TimeAway.GlobalTime
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_ServerReached)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_CharacterCreation)
)
this.addListener(
    Script.engine.whenDrawing,
    v(this, this._event_CreationINFO)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_swappages)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_PlayerCustomizing)
)
runPeriodically(
    530,
    v(this, this._event_TextBlinking), null
)
runPeriodically(
    1000,
    v(this, this._event_1sec), null
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_CreatePlayer)
)
this.addListener(
    Script.engine.whenAnyKeyPressed,
    v(this, this._event_InputNamePC)
)
this.addListener(
    Script.engine.whenAnyKeyReleased,
    v(this, this._event_InputNamePC2)
)
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_PLAY)
)
```

**Uses:** `ActionBlock`, `Language`, `OfficeboxOrders`, `StarSigns`, `TalentCalc`, `addImgInst`, `addListener`, `disableActorDrawing`, `indexOf`, `initialize1`, `performETCaction`, `push`, `setAnimation`, `setX`, `setY`, `v`  
**Reads:** `AFKtarget`, `AnvilCraftStatus`, `AnvilPA`, `AnvilPAselect`, `AnvilPAstats`, `AttackCooldowns`, `AttackLoadout`, `AttackMoveGET`, `BGselected`, `BossInfo`, `BribeStatus`, `BugInfo`, `Cards`, `CharacterClass`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DialogueDefGET`, `DoOnce`, `DummyList`, `DummyList2`, `DummyList3`, `DummyMap`, `DummyNumber`, `DummyNumber4`, `DummyNumbersStatManager`, `DummyText`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `Exp0`, `ExpReq0`, `FamilyValuesMap`, `FoodCooldowns`, `FoodSlotsOwned`, `GemItemsPurchased`, `GetPlayersUsernames`, `HintStatus`, `InvBagsUsed`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `KillsLeft2Advance`, `Lv0`, `LvTotal0`, `MaxCarryCap`, `MenuType`, `MenuType2`, `MiscText`, `Money`, `MonsterDefinitionsGET`, `MonsterRespawnTime`, `MonstersOnScreen`, `NPCdialogue`, `NormalText`, `Number2Letter`, `ObolEquippedMap`, `ObolEquippedOrder`, `OptionsList`, `OptionsListAccount`, `PersonalValuesMap`, `PixelHelperActor`, `PlacedTraps`, `Platforms`, `PlayerDATABASE`, `PlayerHP`, `PlayerImgInst`, `PlayerMoveMaps`, `PlayerStuff`, `PostOfficeInfo`, `PrayersActive`, `QuestComplete`, `QuestHelperMenu`, `QuestStatus`, `ShopStock`, `SkillLevels`, `SkillLevelsMAX`, `StampLevel`, `StampLevelMAX`, `StatueLevels`, `TakeDmgTimer`, `TimeAway`, `UserInfo`, `displayData`  
