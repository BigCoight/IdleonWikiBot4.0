# ActorEvents_229

7 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_TomeQTY](#_customevent_tomeqty)
- [_event_](#_event_)
- [_event_2](#_event_2)
- [_event_MinigamesRELEASE](#_event_minigamesrelease)
- [_event_Tome](#_event_tome)
- [_event_Tome2](#_event_tome2)
- [init](#init)

---

### _customEvent_TomeQTY

**Tables:** `DeathNoteMobs`, `DeathNoteMobs[*]`, `DeathNoteMobs[*][*]`, `MapAFKtarget`, `MapDetails[*][0][0]`, `NinjaInfo[30]`, `SceneNPCquestOrder`, `SceneNPCquestOrder[*]`, `Tome`

```python
CauldronInfo_entry = len(save.CauldronInfo[floor(this._DummyNumber3)])
e = cache.DNSM
if cache.DNSM.TomeQTY is not set:
    t = []
    e = cache.DNSM
    cache.DNSM.TomeQTY = t
    i = 0
    while i < len(CustomLists.Tome):
        i += 1
        cache.DNSM.TomeQTY.push(0)
if getCurrentSceneName().indexOf("utorial") != 1:
    if save.MoneyBANK > save.OptionsListAccount[198]:
        save.OptionsListAccount[198] = save.MoneyBANK
    if TotalStats("Drop_Rarity") > save.OptionsListAccount[200]
        and save.CurrentMap != 216:
        save.OptionsListAccount[200] = TotalStats("Drop_Rarity")
    if ArbitraryCode("CrystalSpawn") > save.OptionsListAccount[202]:
        save.OptionsListAccount[202] = ArbitraryCode("CrystalSpawn")
    e = cache.DNSM
    if cache.DNSM.LabMFbonuses is set
        and cache.DNSM.LabMFbonuses.GrStk > save.OptionsListAccount[224]:
        save.OptionsListAccount[224] = cache.DNSM.LabMFbonuses.GrStk
    cache.DNSM.TomeQTY[0] = save.PixelHelperActor[8].ActorEvents_481._GenINFO[106]
    this._DummyNumber = 0
    for r in range(len(save.StatueLevels)):
        this._DummyNumber += save.StatueLevels[r][0]
    cache.DNSM.TomeQTY[1] = this._DummyNumber
    this._DummyNumber = 0
    e = save.Cards[0]
    t = keys(e)
    temp = len(t)
    o = 0
    while o < temp:
        g = t[o++]
        e = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
        if str(g) in save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]:
            this._DummyNumber += RunCodeOfTypeXforThingY("CardLv", str(g))
    cache.DNSM.TomeQTY[2] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.SkillLevelsMAX)):
        this._DummyNumber3 = r
        this._DummyNumber2 = 0
        for index in range(len(save.GetPlayersUsernames)):
            e = save.PlayerDATABASE
            if e[str(save.GetPlayersUsernames[index])].SkillLevelsMAX[floor(this._DummyNumber3)] > this._DummyNumber2:
                e = save.PlayerDATABASE
                this._DummyNumber2 = e[str(save.GetPlayersUsernames[index])].SkillLevelsMAX[floor(this._DummyNumber3)]
        this._DummyNumber += this._DummyNumber2
    cache.DNSM.TomeQTY[3] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(CustomLists.SceneNPCquestOrder)):
        this._DummyNumber3 = r
        for index2 in range(len(save.GetPlayersUsernames)):
            e = save.PlayerDATABASE
            e = e[str(save.GetPlayersUsernames[index2])].QuestComplete
            if e[str(CustomLists.SceneNPCquestOrder[floor(this._DummyNumber3)])] == 1:
                this._DummyNumber += 1
                break
    cache.DNSM.TomeQTY[4] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.GetPlayersUsernames)):
        l = this._DummyNumber
        e = save.PlayerDATABASE
        this._DummyNumber = l + e[str(save.GetPlayersUsernames[r])].Lv0[0]
    cache.DNSM.TomeQTY[5] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Tasks[1])):
        this._DummyNumber3 = r
        this._DummyNumber = (this._DummyNumber += save.Tasks[1][floor(this._DummyNumber3)][0])
          + save.Tasks[1][floor(this._DummyNumber3)][1]
        this._DummyNumber = (this._DummyNumber += save.Tasks[1][floor(this._DummyNumber3)][2])
          + save.Tasks[1][floor(this._DummyNumber3)][3]
        this._DummyNumber = (this._DummyNumber += save.Tasks[1][floor(this._DummyNumber3)][4])
          + save.Tasks[1][floor(this._DummyNumber3)][5]
        this._DummyNumber = (this._DummyNumber += save.Tasks[1][floor(this._DummyNumber3)][6])
          + save.Tasks[1][floor(this._DummyNumber3)][7]
    cache.DNSM.TomeQTY[6] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.AchieveReg)):
        if save.AchieveReg[r] == -1:
            this._DummyNumber += 1
    cache.DNSM.TomeQTY[7] = this._DummyNumber
    cache.DNSM.TomeQTY[8] = save.OptionsListAccount[198]
    this._DummyNumber = 0
    for r in range(len(save.InventoryOrder)): # walks save.ItemQuantity[0..len(save.InventoryOrder) - 1]
        if "Grasslands1" == save.InventoryOrder[r]:
            this._DummyNumber += save.ItemQuantity[r]
    if this._DummyNumber > save.OptionsListAccount[208]:
        save.OptionsListAccount[208] = this._DummyNumber
    cache.DNSM.TomeQTY[9] = save.OptionsListAccount[208]
    this._DummyNumber3 = 0
    this._DummyNumber2 = 0
    this._DummyNumber = 0
    for r in range(len(save.Cards[1])):
        if str(save.Cards[1][r]).startswith("Trophy"):
            this._DummyNumber += 1
        elif str(save.Cards[1][r]).startswith("Obol"):
            this._DummyNumber2 += 1
        elif str(save.Cards[1][r]).startswith("EquipmentNametag"):
            this._DummyNumber3 += 1
    cache.DNSM.TomeQTY[10] = this._DummyNumber
    cache.DNSM.TomeQTY[21] = this._DummyNumber2
    cache.DNSM.TomeQTY[107] = this._DummyNumber3
    this._DummyNumber = 0
    for r in range(len(save.GetPlayersUsernames)):
        this._DummyNumber3 = r
        for index3 in range(21):
            l = this._DummyNumber
            e = save.PlayerDATABASE
            this._DummyNumber = l + max(0, e[str(save.GetPlayersUsernames[floor(this._DummyNumber3)])].Lv0[index3
              + 1])
    cache.DNSM.TomeQTY[11] = this._DummyNumber
    cache.DNSM.TomeQTY[12] = save.OptionsListAccount[201]
    cache.DNSM.TomeQTY[13] = save.Tasks[0][0][2]
    cache.DNSM.TomeQTY[14] = save.OptionsListAccount[172]
    t = []
    save.DummyList2 = t
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    cache.DNSM.TomeQTY[15] = TotalTalentPoints(save.DummyList2)[5]
    cache.DNSM.TomeQTY[16] = 1 / save.OptionsListAccount[202]
    cache.DNSM.TomeQTY[17] = save.PixelHelperActor[9].ActorEvents_498._GenINFO[12]
    cache.DNSM.TomeQTY[18] = save.OptionsListAccount[200]
    this._DummyNumber = 0
    for r in range(len(save.StarSignProg)):
        if save.StarSignProg[r][1] == 1:
            this._DummyNumber += 1
    cache.DNSM.TomeQTY[19] = this._DummyNumber
    cache.DNSM.TomeQTY[20] = save.OptionsListAccount[203]
    this._DummyNumber3 = 0
    this._DummyNumber = 0
    for t in range(CauldronInfo_entry):
        this._DummyNumber += save.CauldronInfo[floor(this._DummyNumber3)][t]
    this._DummyNumber3 = 1
    for t in range(CauldronInfo_entry):
        this._DummyNumber += save.CauldronInfo[floor(this._DummyNumber3)][t]
    this._DummyNumber3 = 2
    for t in range(CauldronInfo_entry):
        this._DummyNumber += save.CauldronInfo[floor(this._DummyNumber3)][t]
    this._DummyNumber3 = 3
    for t in range(CauldronInfo_entry):
        this._DummyNumber += save.CauldronInfo[floor(this._DummyNumber3)][t]
    cache.DNSM.TomeQTY[22] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.CauldronInfo[4])):
        this._DummyNumber += save.CauldronInfo[4][r]
    cache.DNSM.TomeQTY[23] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(ceil(len(save.CauldronP2W[4]) / 2)):
        this._DummyNumber += save.CauldronP2W[4][1 + 2 * r] + 1
    cache.DNSM.TomeQTY[24] = this._DummyNumber
    cache.DNSM.TomeQTY[25] = save.OptionsListAccount[199]
    cache.DNSM.TomeQTY[26] = round(save.CurrenciesOwned.DeliveryBoxComplete)
      + (round(save.CurrenciesOwned.DeliveryBoxStreak)
      + round(save.CurrenciesOwned.DeliveryBoxMisc))
    cache.DNSM.TomeQTY[27] = save.OptionsListAccount[204]
    cache.DNSM.TomeQTY[28] = save.OptionsListAccount[205]
    cache.DNSM.TomeQTY[29] = save.OptionsListAccount[206]
    cache.DNSM.TomeQTY[30] = 1000 - save.OptionsListAccount[207]
    cache.DNSM.TomeQTY[31] = save.OptionsListAccount[211]
    cache.DNSM.TomeQTY[32] = save.OptionsListAccount[212]
    cache.DNSM.TomeQTY[33] = save.OptionsListAccount[213]
    cache.DNSM.TomeQTY[34] = save.OptionsListAccount[214]
    cache.DNSM.TomeQTY[35] = save.OptionsListAccount[215]
    cache.DNSM.TomeQTY[36] = save.OptionsListAccount[209]
    this._DummyNumber = 0
    for r in range(len(save.TotemInfo[0])):
        this._DummyNumber += save.TotemInfo[0][r]
    cache.DNSM.TomeQTY[37] = this._DummyNumber
    save.DummyNumber2 = 0
    for r in range(len(CustomLists.DeathNoteMobs)):
        save.DummyNumber = r
        for t in range(len(CustomLists.DeathNoteMobs[floor(save.DummyNumber)])):
            t = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(save.DummyNumber)][t])
            save.DummyNumber3 = t
            if save.DummyNumber3 >= 0:
                save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                e = save.PlayerDATABASE
                t = keys(e)
                temp = len(t)
                o = 0
                while o < temp:
                    g = t[o++]
                    if save.UserInfo[0] != g:
                        e = Engine.engine
                        save.DummyNumber4 += (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(g)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
                e = Engine.engine
                save.DummyNumber2 += ceil(getLOG(save.DummyNumber4))
    if Ninja("EmporiumBonus", 7, 0) == 1:
        for index4 in range(floor(len(CustomLists.NinjaInfo[30 = OverkillQTY]))):
            save.DummyNumber4 = save.Ninja[105][index4]
            e = Engine.engine
            save.DummyNumber2 += ceil(getLOG(save.DummyNumber4))
    cache.DNSM.TomeQTY[38] = save.DummyNumber2
    this._DummyNumber = 0
    e = save.WeeklyBoss
    t = keys(e)
    temp = len(t)
    o = 0
    while o < temp:
        if str((g = t[o++])).startswith("d_") and save.WeeklyBoss[str(g)] == -1:
            this._DummyNumber += 1
    cache.DNSM.TomeQTY[39] = this._DummyNumber
    this._DummyNumber = 0
    this._DummyNumber = (this._DummyNumber += save.Refinery[3][1]) + save.Refinery[4][1]
    this._DummyNumber = (this._DummyNumber += save.Refinery[5][1]) + save.Refinery[6][1]
    this._DummyNumber = (this._DummyNumber += save.Refinery[7][1]) + save.Refinery[8][1]
    cache.DNSM.TomeQTY[40] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Atoms)):
        this._DummyNumber += save.Atoms[r]
    cache.DNSM.TomeQTY[41] = this._DummyNumber
    cache.DNSM.TomeQTY[42] = save.PixelHelperActor[8].ActorEvents_481._GenINFO[111]
    this._DummyNumber = 0
    if "Critter11A" in save.ChestOrder:
        this._DummyNumber = save.ChestQuantity[save.ChestOrder.indexOf("Critter11A")]
    cache.DNSM.TomeQTY[43] = this._DummyNumber
    cache.DNSM.TomeQTY[44] = save.OptionsListAccount[224]
    cache.DNSM.TomeQTY[45] = save.Rift[0]
    this._DummyNumber = 0
    for r in range(len(save.Pets)):
        if save.Pets[r][2] > this._DummyNumber:
            this._DummyNumber = save.Pets[r][2]
    for r in range(len(save.PetsStored)):
        if save.PetsStored[r][2] > this._DummyNumber:
            this._DummyNumber = save.PetsStored[r][2]
    cache.DNSM.TomeQTY[46] = this._DummyNumber
    cache.DNSM.TomeQTY[47] = 1000 - save.OptionsListAccount[220]
    this._DummyNumber = 0
    for r in range(10): # walks save.Cooking[0..9]
        this._DummyNumber += save.Cooking[r][6]
          + (save.Cooking[r][7] + save.Cooking[r][8])
    cache.DNSM.TomeQTY[48] = this._DummyNumber
    this._DummyNumber2 = 0
    this._DummyNumber = 0
    for r in range(len(save.PixelHelperActor[22].ActorEvents_548._GenINFO[76])):
        t = str(save.PixelHelperActor[22].ActorEvents_548._GenINFO[76][r])
        save.DummyText = t
        save.DummyNumber2 = -1
        for t in range(9):
            if save.DummyText in save.PixelHelperActor[22].ActorEvents_548._GenINFO[65][t]:
                e = Engine.engine
                save.DummyNumber2 = save.PixelHelperActor[22].ActorEvents_548._GenINFO[65][t].indexOf(save.DummyText)
                save.DummyNumber3 = t
                break
        if save.DummyNumber2 != -1:
            this._DummyNumber += Breeding(
                "SpecialPassives", "Lv",
                save.DummyNumber3,
                save.DummyNumber2
            )
            this._DummyNumber2 += min(
                9,
                floor(pow(Breeding("2ndMulti", "0", save.DummyNumber3, save.DummyNumber2)
                  - 1, 0.8)) + 1
            )
    cache.DNSM.TomeQTY[49] = this._DummyNumber
    cache.DNSM.TomeQTY[51] = this._DummyNumber2
    this._DummyNumber = 0
    for r in range(len(save.Meals[0])):
        this._DummyNumber += save.Meals[0][r]
    cache.DNSM.TomeQTY[50] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Lab[15])):
        this._DummyNumber += max(save.Lab[15][r], 0)
    cache.DNSM.TomeQTY[52] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.FamilyValuesMap.ColosseumHighscores)):
        this._DummyNumber += save.FamilyValuesMap.ColosseumHighscores[r]
    cache.DNSM.TomeQTY[53] = this._DummyNumber
    cache.DNSM.TomeQTY[54] = save.OptionsListAccount[217]
    cache.DNSM.TomeQTY[55] = ArbitraryCode("StatueOnyxOwned")
    cache.DNSM.TomeQTY[56] = 1000 - save.OptionsListAccount[218]
    this._DummyNumber = 0
    for r in range(len(save.Boats)):
        this._DummyNumber += save.Boats[r][3] + save.Boats[r][5]
    cache.DNSM.TomeQTY[57] = this._DummyNumber
    cache.DNSM.TomeQTY[58] = max(0, save.Divinity[25] - 10)
    cache.DNSM.TomeQTY[59] = save.GamingSprout[28][1]
    this._DummyNumber = 0
    for r in range(len(save.Sailing[3])):
        this._DummyNumber += save.Sailing[3][r]
    cache.DNSM.TomeQTY[60] = this._DummyNumber
    cache.DNSM.TomeQTY[61] = save.Sailing[1][0]
    this._DummyNumber = 0
    for r in range(20): # walks save.Captains[0..19]
        this._DummyNumber = max(this._DummyNumber, save.Captains[r][3])
    cache.DNSM.TomeQTY[62] = this._DummyNumber
    cache.DNSM.TomeQTY[63] = max(save.GamingSprout[32][1], save.OptionsListAccount[210])
    cache.DNSM.TomeQTY[64] = save.Gaming[8]
    cache.DNSM.TomeQTY[65] = len(save.Cards[1])
    cache.DNSM.TomeQTY[66] = save.Gaming[0]
    cache.DNSM.TomeQTY[67] = pow(2, save.OptionsListAccount[219])
    cache.DNSM.TomeQTY[68] = len(save.FarmCrop)
    this._DummyNumber = 0
    for r in range(len(save.Ninja[104])):
        this._DummyNumber += save.Ninja[104][r]
    cache.DNSM.TomeQTY[69] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Summon[0])):
        this._DummyNumber += save.Summon[0][r]
    cache.DNSM.TomeQTY[70] = this._DummyNumber
    cache.DNSM.TomeQTY[71] = save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][9]
    if save.OptionsListAccount[232] > 0:
        cache.DNSM.TomeQTY[72] = 12 * save.OptionsListAccount[232]
    else:
        cache.DNSM.TomeQTY[72] = Ninja("FloorsUnlocked", 0, 0)
    cache.DNSM.TomeQTY[74] = len(str(save.Ninja[102][9]))
    this._DummyNumber = 0
    this._DummyNumber2 = 1
    for r in range(9):
        this._DummyNumber += this._DummyNumber2 * save.Summon[4][r]
        this._DummyNumber2 *= r + 3
    cache.DNSM.TomeQTY[73] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.PrayersUnlocked)):
        this._DummyNumber += save.PrayersUnlocked[r]
    cache.DNSM.TomeQTY[75] = save.FamilyValuesMap.MinigameHiscores[0]
      + (save.FamilyValuesMap.MinigameHiscores[1]
      + (save.FamilyValuesMap.MinigameHiscores[2]
      + (save.FamilyValuesMap.MinigameHiscores[3] + save.OptionsListAccount[99])))
    cache.DNSM.TomeQTY[76] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.FarmRank[0])):
        this._DummyNumber += save.FarmRank[0][r]
    cache.DNSM.TomeQTY[77] = this._DummyNumber
    cache.DNSM.TomeQTY[78] = save.OptionsListAccount[221]
    cache.DNSM.TomeQTY[79] = save.OptionsListAccount[222]
    this._DummyNumber = 0
    for r in range(len(save.ArcadeUpg)):
        this._DummyNumber += save.ArcadeUpg[r]
    cache.DNSM.TomeQTY[80] = this._DummyNumber
    cache.DNSM.TomeQTY[81] = min(1500, Summoning("VaultUpgBonus", 57, 0))
    cache.DNSM.TomeQTY[82] = save.Holes[11][65]
      + (save.Holes[11][66] + (save.Holes[11][67]
      + (save.Holes[11][68] + (save.Holes[11][69] + save.Holes[11][70]))))
    this._DummyNumber = 0
    for r in range(len(save.Holes[9])):
        this._DummyNumber += ceil(getLOG(save.Holes[9][r]))
    cache.DNSM.TomeQTY[83] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Holes[1])):
        this._DummyNumber += round(max(0, save.Holes[1][r]))
    cache.DNSM.TomeQTY[84] = this._DummyNumber
    cache.DNSM.TomeQTY[85] = save.OptionsListAccount[262]
    cache.DNSM.TomeQTY[86] = save.OptionsListAccount[279]
    cache.DNSM.TomeQTY[87] = save.Holes[11][73]
    cache.DNSM.TomeQTY[88] = save.Holes[11][74]
    cache.DNSM.TomeQTY[89] = save.Holes[11][75]
    cache.DNSM.TomeQTY[90] = save.OptionsListAccount[356]
    cache.DNSM.TomeQTY[91] = save.Holes[11][8]
    this._DummyNumber = 0
    this._DummyNumber = (this._DummyNumber += round(max(0, save.Holes[11][1])))
      + round(max(0, save.Holes[11][3]))
    this._DummyNumber = (this._DummyNumber += round(max(0, save.Holes[11][5])))
      + round(max(0, save.Holes[11][7]))
    cache.DNSM.TomeQTY[92] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Holes[7])):
        this._DummyNumber += round(max(0, save.Holes[7][r]))
    cache.DNSM.TomeQTY[93] = this._DummyNumber
    cache.DNSM.TomeQTY[94] = round(min(12, save.OptionsListAccount[353]) + 1)
    cache.DNSM.TomeQTY[95] = round(save.OptionsListAccount[369 = Emperor kills])
    this._DummyNumber = 0
    this._DummyNumber = (this._DummyNumber += round(Thingies("SumStoneTrialz", 0, 0)))
      + round(Thingies("SumStoneTrialz", 1, 0))
    this._DummyNumber = (this._DummyNumber += round(Thingies("SumStoneTrialz", 2, 0)))
      + round(Thingies("SumStoneTrialz", 3, 0))
    this._DummyNumber = (this._DummyNumber += round(Thingies("SumStoneTrialz", 4, 0)))
      + round(Thingies("SumStoneTrialz", 5, 0))
    this._DummyNumber = (this._DummyNumber += round(Thingies("SumStoneTrialz", 6, 0)))
      + round(Thingies("SumStoneTrialz", 7, 0))
    this._DummyNumber += round(Thingies("SumStoneTrialz", 8, 0))
    cache.DNSM.TomeQTY[96] = this._DummyNumber
    this._DummyNumber = 0
    this._DummyNumber = (this._DummyNumber += save.Spelunk[13][0]) + save.Spelunk[13][1]
    this._DummyNumber = (this._DummyNumber += save.Spelunk[13][2]) + save.Spelunk[13][3]
    this._DummyNumber = (this._DummyNumber += save.Spelunk[13][4]) + save.Spelunk[13][5]
    cache.DNSM.TomeQTY[97] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Spelunk[1])):
        if save.Spelunk[1][r] > this._DummyNumber:
            this._DummyNumber = save.Spelunk[1][r]
    cache.DNSM.TomeQTY[98] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Ninja[103])):
        this._DummyNumber += save.Ninja[103][r]
    cache.DNSM.TomeQTY[99] = this._DummyNumber
    cache.DNSM.TomeQTY[100] = save.OptionsListAccount[445]
    cache.DNSM.TomeQTY[101] = save.OptionsListAccount[446]
    this._DummyNumber = 0
    for r in range(len(save.Spelunk[2])):
        if save.Spelunk[2][r] > this._DummyNumber:
            this._DummyNumber = save.Spelunk[2][r]
    cache.DNSM.TomeQTY[102] = this._DummyNumber
    this._DummyNumber = 0
    for r in range(len(save.Spelunk[5])):
        this._DummyNumber += max(0, save.Spelunk[5][r])
    cache.DNSM.TomeQTY[103] = this._DummyNumber
    cache.DNSM.TomeQTY[104] = len(save.Spelunk[6])
    this._DummyNumber = 0
    for r in range(len(save.GetPlayersUsernames)):
        e = save.PlayerDATABASE
        if e[str(save.GetPlayersUsernames[r])].Lv0[19] > this._DummyNumber:
            e = save.PlayerDATABASE
            this._DummyNumber = e[str(save.GetPlayersUsernames[r])].Lv0[19]
    cache.DNSM.TomeQTY[105] = this._DummyNumber
    cache.DNSM.TomeQTY[106] = save.OptionsListAccount[443]
    cache.DNSM.TomeQTY[108] = save.Bubba[1][8]
    cache.DNSM.TomeQTY[109] = len(save.Spelunk[46])
    cache.DNSM.TomeQTY[110] = save.Research[7][4]
    cache.DNSM.TomeQTY[111] = len(save.Research[11])
    cache.DNSM.TomeQTY[112] = FarmingStuffs("TotalStickers", 0, 0)
    cache.DNSM.TomeQTY[113] = save.OptionsListAccount[498]
    cache.DNSM.TomeQTY[114] = ResearchStuff("Grid_PTSspent", 0, 0)
    this._DummyNumber = 0
    for r in range(len(save.Research[12])):
        this._DummyNumber += round(max(0, save.Research[12][r]))
    cache.DNSM.TomeQTY[115] = this._DummyNumber
    cache.DNSM.TomeQTY[116] = SushiStuff("UniqueSushi", 0, 0)
    cache.DNSM.TomeQTY[117] = save.OptionsListAccount[594]
    this._DummyNumber = 0
    for r in range(len(save.RoyalG[0])):
        this._DummyNumber += max(0, save.RoyalG[0][r])
    cache.DNSM.TomeQTY[118] = this._DummyNumber
    cache.DNSM.TomeQTY[119] = RoyalG("TotalStatz", 4, 0)
    cache.DNSM.TomeQTY[120] = RoyalG("TotalStatz", 0, 0)
    cache.DNSM.TomeQTY[121] = save.Research[7][9]
    this._DummyNumber3 = 0
    e = cache.DNSM
    if cache.DNSM.TomeQTY is set:
        e = cache.DNSM
        if cache.DNSM.TomeQTYtot is set:
            this._DummyNumber3 = cache.DNSM.TomeQTYtot
        else:
            for index5 in range(len(cache.DNSM.TomeQTY)):
                this._DummyNumber3 += Summoning("TomePTS", index5, 0)
            cache.DNSM.TomeQTYtot = this._DummyNumber3
    this._GenInfo[84] = this._DummyNumber3
    this._DummyList = FirebaseStorage.getServerVarLoadList("TomePct")
    this._DummyNumber = -1
    for r in range(7):
        if not not (this._GenInfo[84] < this._DummyList[r]):
            break
        this._DummyNumber = r
    if this._DummyNumber == -1:
        for index6 in range(5):
            if this._GenInfo[84] >= this._DummyList[index6 + 7]:
                this._DummyNumber = index6 + 7
                break
    this._GenInfo[86] = this._DummyNumber
```

**Uses:** `ArbitraryCode`, `Breeding`, `FarmingStuffs`, `Ninja`, `ResearchStuff`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Summoning`, `SushiStuff`, `Thingies`, `TotalStats`, `TotalTalentPoints`, `getLOG`, `indexOf`, `push`  
**Reads:** `AchieveReg`, `ArcadeUpg`, `Atoms`, `Boats`, `Bubba`, `Captains`, `Cards`, `CauldronInfo`, `CauldronP2W`, `ChestOrder`, `ChestQuantity`, `Cooking`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `DNSM`, `Divinity`, `DummyList2`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyText`, `FamilyValuesMap`, `FarmCrop`, `FarmRank`, `Gaming`, `GamingSprout`, `GetPlayersUsernames`, `Holes`, `InventoryOrder`, `ItemQuantity`, `KillsLeft2Advance`, `Lab`, `Meals`, `MoneyBANK`, `Ninja`, `OptionsListAccount`, `Pets`, `PetsStored`, `PixelHelperActor`, `PlayerDATABASE`, `PrayersUnlocked`, `Refinery`, `Research`, `Rift`, `RoyalG`, `Sailing`, `SkillLevelsMAX`, `Spelunk`, `StarSignProg`, `StatueLevels`, `Summon`, `Tasks`, `TotemInfo`, `UserInfo`, `WeeklyBoss`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `BugNestCurrentMap`, `BugNestInfo[*][2]`

```python
if this.wrapper.enabled:
    s = 255
    i = 255
    t = 255
    if null == s:
        s = 0
    if null == i:
        i = 0
    if null == t:
        t = 0
    t = t << 16 | i << 8 | s
    graphics.fillColor = if t < 0 then t + 16777216 else t
    s = 233
    i = 242
    t = 245
    graphics.strokeColor = t << 16 | i << 8 | s
    graphics.strokeSize = 1
    if this._GenInfo[0] == 1 and this._GenInfo[10][0] == 1:
        graphics.drawLine(
            round(this._GenInfo[7][6][0] - 67 - getScreenX()),
            round(this._GenInfo[7][6][1] - 37 - getScreenY()),
            round(
                this._UIinventory5[0][0].get_x() / Engine.SCALE + 11
                - getScreenX()
            ),
            round(
                this._UIinventory5[0][0].get_y() / Engine.SCALE + 12
                - getScreenY()
            )
        )
    graphics.setFont(getFont(33))
    if this._GenInfo[29] == 1:
        t = save.BugInfo[1]
        i = save.MonsterDefinitionsGET
        this._DummyText = round(
            0.1
            * pow(
                getLOG(t[floor(i[save.MapMonstersList[round(CustomLists.BugNestInfo[CustomLists.BugNestCurrentMap.indexOf(save.CurrentMap)][2]
                  - 1)].ActorEvents_1._MonsterType].DeathFrame)]), 3.5
            )
        ) + "%"
        graphics.drawString(
            this._DummyText,
            round(
                this._UIinventory5[13].get_x() / Engine.SCALE
                - getScreenX() + 107
                - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2
            ),
            round(
                this._UIinventory5[13].get_y() / Engine.SCALE
                - getScreenY() + 9
            )
        )
```

**Uses:** `drawLine`, `drawString`, `getLOG`, `getTextWidth`, `get_x`, `get_y`, `indexOf`, `setFont`  
**Reads:** `BugInfo`, `CurrentMap`, `CustomLists`, `MapMonstersList`, `MonsterDefinitionsGET`  

### _event_2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `FishItemXYcoords[*][*]`, `FishItemXYcoords[0][*]`, `FishToolkitInfo[*][*][*]`, `FishToolkitInfo[0][*][0]`, `FishToolkitInfo[1][*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 19 and this._UIinventoryOn5[3] == 1:
        this._GenInfo[20][0] = this._GenInfo[19][0] - getScreenX()
        this._GenInfo[20][1] = this._GenInfo[19][1] - getScreenY()
        graphics.setFont(getFont(109))
        if save.CurrentMap == 61:
            this._DummyText = "Med_Fish_*_Depth-o-meter"
        elif save.CurrentMap == 72:
            this._DummyText = "Big_Fish_*_Depth-o-meter"
        else:
            this._DummyText = "Small_Fish_*_Depth-o-meter"
        graphics.drawString(
            this._DummyText,
            round(this._GenInfo[20][0]
              + 103 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), this._GenInfo[20][1]
              + 13
        )
        this._DummyText = "+" + round(FishingToolkit("EXP")) + "%_EXP"
        graphics.drawString(
            this._DummyText,
            round(this._GenInfo[20][0]
              + 86 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE), this._GenInfo[20][1]
              + 121
        )
        this._DummyText = "+" + round(FishingToolkit("SPEED")) + "%_SPEED"
        graphics.drawString(
            this._DummyText,
            round(this._GenInfo[20][0]
              + 213 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE), this._GenInfo[20][1]
              + 121
        )
        this._DummyText = "+" + round(FishingToolkit("POW")) + "_POW"
        graphics.drawString(
            this._DummyText,
            round(this._GenInfo[20][0]
              + 311 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE), this._GenInfo[20][1]
              + 121
        )
        this._DummyText = str(CustomLists.FishToolkitInfo[0][floor(save.PersonalValuesMap.FishingToolkit[0])][0])
        graphics.drawString(
            this._DummyText,
            round(this._GenInfo[20][0]
              + 266 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), this._GenInfo[20][1]
              + 68
        )
        this._DummyText = str(CustomLists.FishToolkitInfo[1][floor(save.PersonalValuesMap.FishingToolkit[1])][0])
        graphics.drawString(
            this._DummyText,
            round(this._GenInfo[20][0]
              + 266 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), this._GenInfo[20][1]
              + 98
        )
        if this._UIinventoryOn5[8] == 1:
            graphics.setFont(getFont(80))
            graphics.drawString(
                str(NotateNumber(SkillStats("FishingEfficiency"), "Big")), this._GenInfo[20][0]
                  + 146, this._GenInfo[20][1]
                  + -18
            )
        this._GenInfo[28] = 0
        for i in range(4):
            graphics.setFont(getFont(33))
            this._DummyNumber3 = FishingToolkit("Pct" + round(i + 1))
            if this._DummyNumber3 > 10:
                this._DummyNumber3 = round(this._DummyNumber3)
            elif this._DummyNumber3 > 1:
                this._DummyNumber3 = round(10 * this._DummyNumber3) / 10
            this._DummyText = this._DummyNumber3 + "%"
            if "0%" == this._DummyText:
                graphics.setFont(getFont(74))
                this._DummyText = NotateNumber(
                    FishingToolkit("EffReq" + round(i)), "Big"
                ) + "!"
                this._GenInfo[28] = 1
            graphics.drawString(this._DummyText, round(this._GenInfo[20][0]
              + 128), this._GenInfo[20][1]
              + (40 + 20 * i))
        if this._GenInfo[23] != 0:
            graphics.setFont(getFont(109))
            this._DummyText = if this._GenInfo[23] == 1 then "Bait_n'_Tackle" else "Fishing_Lines"
            graphics.drawString(
                this._DummyText,
                round(this._GenInfo[20][0]
                  + 460 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), this._GenInfo[20][1]
                  + -25
            )
            for index in range(2):
                this._DummyNumber2 = index
                for index2 in range(7):
                    this._DummyNumber = CustomLists.FishToolkitInfo[round(this._GenInfo[23]
                      - 1)][floor(save.PersonalValuesMap.FishingToolkit[round(this._GenInfo[23]
                      - 1)])][index2 + 1]
                    if this._DummyNumber != 0:
                        if index2 < 4:
                            if this._DummyNumber > 0:
                                this._DummyText = "+" + this._DummyNumber
                        else:
                            this._DummyText = "{" + this._DummyNumber
                        if index2 > 3 and index2 < 6:
                            this._DummyText += "%"
                        if this._DummyNumber > 0:
                            if index2 < 4:
                                graphics.setFont(getFont(33))
                            else:
                                graphics.setFont(getFont(75))
                        elif this._DummyNumber < 0:
                            graphics.setFont(getFont(74))
                            this._DummyText = str(this._DummyNumber)
                        if this._DummyNumber2 == 0:
                            graphics.setFont(getFont(106))
                            this._DummyText = str(CustomLists.FishItemXYcoords[0][index2])
                        this._DummyNumber3 = if this._DummyNumber2 == 1 and index2 > 3
                            then round(
                                this._GenInfo[20][0]
                                + CustomLists.FishItemXYcoords[floor(1
                                  + 2 * this._DummyNumber2)][index2]
                                - graphics.font.getTextWidth(this._DummyText)
                                  / Engine.SCALE
                            )
                            else round(this._GenInfo[20][0]
                              + CustomLists.FishItemXYcoords[floor(1
                              + 2 * this._DummyNumber2)][index2])
                        graphics.drawString(
                            this._DummyText, this._DummyNumber3, this._GenInfo[20][1]
                            + CustomLists.FishItemXYcoords[floor(2
                              + 2 * this._DummyNumber2)][index2]
                        )
    if this._GenInfo[0] == 4:
        graphics.setFont(getFont(360))
        graphics.drawString("SCORE;temp" + round(this._GenInfo[70]), 40, 57)
        if this._UIinventoryOn5[30] == 1:
            this._UIinventory5[30].set_rotation(5 * Trigg("sin", 0, 1.05))
            if this._GenInfo[69] == 1:
                graphics.setFont(getFont(472))
                graphics.drawString("Tap_anywhere_to_play!", 400, 200)
                if save.OptionsListAccount[99] > 200:
                    graphics.setFont(getFont(564))
                elif save.OptionsListAccount[99] > 125:
                    graphics.setFont(getFont(324))
                elif save.OptionsListAccount[99] > 50:
                    graphics.setFont(getFont(323))
                else:
                    graphics.setFont(getFont(322))
                this._DummyText = "BEST_SCORE;temp" + save.OptionsListAccount[99]
                graphics.drawString(
                    this._DummyText,
                    round(479 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 283
                )
                graphics.setFont(getFont(109))
                for index3 in range(9):
                    this._DummyText = "temp"
                    if save.OptionsListAccount[99] > 25 * index3 + 24:
                        if index3 == 0:
                            this._DummyText = "+5%_Trapping_EXP"
                        elif index3 == 1:
                            this._DummyText = "+5%_Trapping_Efficiency"
                        elif index3 == 2:
                            this._DummyText = "+15%_Shiny_Critter_Chance"
                        elif index3 == 3:
                            this._DummyText = "+5%_Trapping_EXP"
                        elif index3 == 4:
                            this._DummyText = "+10%_Critter_Gain"
                        elif index3 == 5:
                            this._DummyText = "+15%_Shiny_Critter_Chance"
                        elif index3 == 6:
                            this._DummyText = "+5%_Trapping_Efficiency"
                        elif index3 == 7:
                            this._DummyText = "+10%_Critter_Gain"
                        elif index3 == 8:
                            this._DummyText = "+1%_Skill_AFK_Gain_rate"
                    graphics.drawString(
                        this._DummyText,
                        round(479 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 301
                          + 14 * index3
                    )
        if this._GenInfo[74] == 1:
            this._GenInfo[74] = 0
            runLater(3000, this.actor):
                this._TRIGGEREDtext = "c"
                this.actor.shout("_customEvent_TrappinMG")
```

**Uses:** `FishingToolkit`, `NotateNumber`, `SkillStats`, `Trigg`, `drawString`, `getTextWidth`, `setFont`, `set_rotation`, `shout`  
**Reads:** `CurrentMap`, `CustomLists`, `MenuType2`, `OptionsListAccount`, `PersonalValuesMap`  

### _event_MinigamesRELEASE

**Tables:** `NinjaInfo[32][*]`, `Tome[*][5]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 62:
        if this._GenInfo[79] == 0:
            if IsXYmouseWithinBounds(770, 803, 13, 44) == 1
                or IsXYmouseWithinBounds(134, 830, 0, 540) == 0
                and IsXYmouseWithinBounds(48, 129, 437, 472) == 0:
                save.BlockMovement = 1
                save.MenuType2 = 0
            elif IsXYmouseWithinBounds(713, 747, 4, 35) == 1:
                this._GenInfo[85] = if this._GenInfo[85] == 0 then -1 else 0
            elif IsXYmouseWithinBounds(185, 757, 101, 438) == 1:
                this._DummyNumber = CustomLists.NinjaInfo[32 = isTomeUnlocked][floor(this._GenInfo[77]
                  + floor((getMouseY() - 101) / 29))]
                this._GenInfo[85] = -1
                if "filler" != CustomLists.Tome[floor(this._DummyNumber)][5]
                    and this._DummyNumber != 0:
                    this._GenInfo[85] = this._DummyNumber
            elif IsXYmouseWithinBounds(48, 129, 437, 472) == 1
                and this._GenInfo[86] >= 0
                and this._GenInfo[86] <= 6
                and this._GenInfo[86] >= save.OptionsListAccount[447]
                and save.OptionsListAccount[447] < 7:
                if "Blank" in save.InventoryOrder:
                    GiveItem(
                        "EquipmentNametag"
                        + round(22 + save.OptionsListAccount[447]), 1,
                        new StringMap()
                    )
                    save.OptionsListAccount[447] = round(save.OptionsListAccount[447]
                      + 1)
                    save.OptionsListAccount[448] = floor(save.TimeAway.GlobalTime
                      / 2628000)
                    this._GenInfo[87] = save.OptionsListAccount[447]
                else:
                    save.PopupType = 142
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
        this._GenInfo[79] = 0
    if this._GenInfo[0] == 1 and this._GenInfo[1] == 0 and this._GenInfo[3] == 1:
        this._GenInfo[1] = 1
        this._GenInfo[3] = 0
        this._GenInfo[8][0] = 0
        this._GenInfo[8][1] = 0
        this._GenInfo[9][0] = 0.4 + 2.06 * this._GenInfo[2]
        this._GenInfo[9][1] = -1.4 - 1.45 * this._GenInfo[2]
    elif this._GenInfo[1] == 2 and this._GenInfo[5] < 3:
        this._GenInfo[5] = 0.1
    if this._GenInfo[23] == 0
        and getMouseX() > this._GenInfo[20][0] + 305
        and getMouseX() < this._GenInfo[20][0] + 347:
        if getMouseY() > this._GenInfo[20][1] + 50
            and getMouseY() < this._GenInfo[20][1] + 87:
            this._GenInfo[23] = 1
        elif getMouseY() > this._GenInfo[20][1] + 88
            and getMouseY() < this._GenInfo[20][1] + 120:
            this._GenInfo[23] = 2
    elif not (getMouseX() > this._GenInfo[20][0] + 344
        and getMouseX() < this._GenInfo[20][0] + 565
        and getMouseY() > this._GenInfo[20][1] + -22
        and getMouseY() < this._GenInfo[20][1] + 140):
        this._GenInfo[23] = 0
    if save.MenuType2 == 19
        and this._GenInfo[23] != 0
        and getMouseX() > this._GenInfo[20][0] + 358
        and getMouseX() < this._GenInfo[20][0] + 556
        and getMouseY() > this._GenInfo[20][1] + -9
        and getMouseY() < this._GenInfo[20][1] + 95:
        this._DummyNumber = floor((getMouseX() - (this._GenInfo[20][0] + 357)) / 40) + 5
            * floor((getMouseY() - (this._GenInfo[20][1] + -9)) / 36)
        if this._DummyNumber + 15 * this._GenInfo[round(this._GenInfo[23] + 20)] in save.FamilyValuesMap.FishingToolkitOwned[round(this._GenInfo[23] - 1)]:
            save.PersonalValuesMap.FishingToolkit[round(this._GenInfo[23]
              - 1)] = this._DummyNumber + 15
              * this._GenInfo[round(this._GenInfo[23]
              + 20)]
            if this._UIinventoryOn5[10] == 1:
                removeImage(this._UIinventory5[10])
                this._UIinventoryOn5[10] = 0
            for index in range(15):
                if save.PersonalValuesMap.FishingToolkit[round(this._GenInfo[23] - 1)] == index + 15 * this._GenInfo[round(this._GenInfo[23] + 20)]
                    and this._UIinventoryOn5[10] == 0:
                    attachImageToActor(
                        this._UIinventory5[10],
                        save.OriginPixelActor[0], floor(this._GenInfo[19][0]
                          + (361 + 40 * (index - 5
                          * floor(index / 5)))), floor(this._GenInfo[19][1]
                          + (36 * floor(index / 5)
                          - 9)), 1
                    )
                    this._UIinventoryOn5[10] = 1
    if save.MenuType2 == 19
        and this._UIinventoryOn5[3] == 1
        and IsXYmouseWithinBounds(this._GenInfo[20][0] + -20, this._GenInfo[20][0] + 575, this._GenInfo[20][1] + -46, this._GenInfo[20][1] + 142) != 1:
        save.MenuType2 = 0
    if this._GenInfo[0] == 4:
        if this._GenInfo[69] == 1 and this._UIinventoryOn5[30] == 1:
            if IsXYmouseWithinBounds(244, 723, 79, 431) == 1:
                this._GenInfo[69] = 0
                this._TRIGGEREDtext = "d"
            else:
                this._TRIGGEREDtext = "e"
            this.actor.shout("_customEvent_TrappinMG")
        elif this._GenInfo[64] == 1:
            if getMouseX() > save.PixelHelperActor[4].ActorEvents_229._GenInfo[62]
                and getMouseX() < 925 + save.PixelHelperActor[4].ActorEvents_229._GenInfo[62]
                and getMouseY() > 40 + save.PixelHelperActor[4].ActorEvents_229._GenInfo[63]
                and getMouseY() < 396 + save.PixelHelperActor[4].ActorEvents_229._GenInfo[63]:
                if getMouseX() > 224 + save.PixelHelperActor[4].ActorEvents_229._GenInfo[62]
                    and getMouseX() < 715 + save.PixelHelperActor[4].ActorEvents_229._GenInfo[62]
                    and getMouseY() > 40 + save.PixelHelperActor[4].ActorEvents_229._GenInfo[63]
                    and getMouseY() < 396 + save.PixelHelperActor[4].ActorEvents_229._GenInfo[63]:
                    this._GenInfo[65].setXCenter(this._GenInfo[65].ActorEvents_356._CritterList[7])
                    this._GenInfo[65].setYCenter(this._GenInfo[65].ActorEvents_356._CritterList[8])
                    this._GenInfo[65].ActorEvents_356._CritterList[0] = 0
                else:
                    if getMouseX() < 480:
                        if getMouseY() < this._GenInfo[63] + 212:
                            this._DummyNumber = 0
                        else:
                            this._DummyNumber = 2
                    elif getMouseY() < this._GenInfo[63] + 212:
                        this._DummyNumber = 1
                    else:
                        this._DummyNumber = 3
                    this._DummyNumber2 = this._GenInfo[65].ActorEvents_356._CritterList[9]
                    this._TRIGGEREDtext = "a"
                    this.actor.shout("_customEvent_TrappinMG")
                    if this._DummyNumber2 != this._GenInfo[66][floor(this._DummyNumber)]:
                        save.PopupType = 0
                        save.DummyText2 = "TrapMG"
                        save.DummyNumber2 = 0
                        createRecycledActor(
                            getActorType(262),
                            this._GenInfo[65].getXCenter(),
                            this._GenInfo[65].getYCenter(), 0
                        )
                    recycleActor(this._GenInfo[65])
            else:
                this._GenInfo[65].setXCenter(this._GenInfo[65].ActorEvents_356._CritterList[7])
                this._GenInfo[65].setYCenter(this._GenInfo[65].ActorEvents_356._CritterList[8])
                this._GenInfo[65].ActorEvents_356._CritterList[0] = 0
            this._GenInfo[64] = 0
            this._GenInfo[65] = null
```

**Uses:** `GiveItem`, `IsXYmouseWithinBounds`, `getXCenter`, `getYCenter`, `setXCenter`, `setYCenter`, `shout`  
**Reads:** `BlockMovement`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyText2`, `FamilyValuesMap`, `InventoryOrder`, `MenuType2`, `OptionsListAccount`, `OriginPixelActor`, `PersonalValuesMap`, `PixelHelperActor`, `PopupType`, `TimeAway`  

### _event_Tome

**Inputs:** `e`

**Tables:** `NinjaInfo[32][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 62:
        if this._UIinventoryOn5[31] == 0:
            if save.OptionsListAccount[196] == 1:
                this._GenInfo[81][1] = 1
            if save.OptionsListAccount[197] == 1:
                this._GenInfo[81][2] = 1
            this._GenInfo[85] = -1
            this._customEvent_TomeQTY()
            attachImageToActor(this._UIinventory5[31], this.actor, 127, 2, 1)
            this._UIinventoryOn5[31] = 1
            this._GenInfo[78] = -1
            if this._GenInfo[84] < 100000
                and save.OptionsListAccount[223] != 3
                and save.OptionsListAccount[68] == 0:
                FirebaseStorage.sendNumberToServer(round(this._GenInfo[84]))
                save.OptionsListAccount[223] = 3
            if this._GenInfo[86] >= 0:
                this._UIinventory5[33] = addImgInst("TomeTop"
                  + min(11, round(this._GenInfo[86]))
                  + ".png")
            if FirebaseStorage.getServerVarLoad("TomeOn") == 1:
                attachImageToActor(this._UIinventory5[33], this.actor, 628, 25, 1)
                this._UIinventoryOn5[33] = 1
            this._GenInfo[88] = -1
            if floor(save.TimeAway.GlobalTime / 2628000) != save.OptionsListAccount[448]:
                save.OptionsListAccount[447] = 0
        if this._GenInfo[87] != this._GenInfo[88]:
            this._GenInfo[88] = this._GenInfo[87]
            if this._UIinventoryOn5[35] == 1:
                removeImage(this._UIinventory5[35])
                this._UIinventoryOn5[35] = 0
            if this._UIinventoryOn5[36] == 1:
                removeImage(this._UIinventory5[36])
                this._UIinventoryOn5[36] = 0
            if this._GenInfo[86] >= 0
                and this._GenInfo[86] <= 6
                and this._GenInfo[86] >= save.OptionsListAccount[447]
                and save.OptionsListAccount[447] < 7:
                this._UIinventory5[35] = addImgInst("TomeClaim.png")
                this._UIinventoryOn5[35] = 1
                attachImageToActor(this._UIinventory5[35], this.actor, 2, 409, 1)
                this._UIinventory5[36] = addImgInst("EquipmentNametag"
                  + round(22 + save.OptionsListAccount[447])
                  + "_x1.png")
                GrowImgInstREAL(this._UIinventory5[36], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory5[36], this.actor, 11, 431, 1)
                this._UIinventoryOn5[36] = 1
        if this._UIinventoryOn5[35] == 1:
            this._UIinventory5[36].set_rotation(14 * Trigg("sin", 0, 1.8))
        if this._GenInfo[79] == 1:
            this._GenInfo[76] = max(107, min(446, getMouseY()))
            this._GenInfo[77] = round((this._GenInfo[76] - 107)
              / 339 * (this._GenInfo[80] - 12))
        if this._GenInfo[77] != this._GenInfo[78]:
            for index in range(12):
                this._DummyNumber3 = CustomLists.NinjaInfo[32 = isTomeUnlocked][floor(index
                  + this._GenInfo[77])]
                this._DummyNumber = Summoning("TomePCT", this._DummyNumber3, 0)
                this._DummyNumber2 = 0
                if this._UIinventoryOn5[32][index] == 1:
                    removeImage(this._UIinventory5[32][index])
                this._UIinventory5[32][index] = if this._DummyNumber < 0.4
                    then addImgInst("PetTerritoryBar18.png") else if this._DummyNumber < 0.75
                    then addImgInst("PetTerritoryBar13.png") else if this._DummyNumber < 1
                    then addImgInst("PetTerritoryBar5.png")
                    else addImgInst("PetTerritoryBar6.png")
                attachImageToActor(this._UIinventory5[32][index], this.actor, 192, round(120
                  + 29 * index), 1)
                this._UIinventoryOn5[32][index] = 1
                AdjustImgInst("width", this._UIinventory5[32][index], this._DummyNumber2)
                if this._GenInfo[78] >= 0
                    and index + this._GenInfo[77] >= this._GenInfo[78]
                    and index + this._GenInfo[77] < this._GenInfo[78] + 12:
                    AdjustImgInst("width", this._UIinventory5[32][index], 56400
                      * min(1, this._DummyNumber))
                if Summoning("isTomeUnlocked", this._DummyNumber3, 0) == 0:
                    AdjustImgInst("width", this._UIinventory5[32][index], 0)
                GrowImgInstREAL(this._UIinventory5[32][index], 56400
                  * min(1, this._DummyNumber), 100, 0.5, "Normal Out")
            this._GenInfo[78] = this._GenInfo[77]
    elif this._UIinventoryOn5[31] == 1:
        this._GenInfo[79] = 0
        if this._UIinventoryOn5[31] == 1:
            removeImage(this._UIinventory5[31])
            this._UIinventoryOn5[31] = 0
        if this._UIinventoryOn5[33] == 1:
            removeImage(this._UIinventory5[33])
            this._UIinventoryOn5[33] = 0
        if this._UIinventoryOn5[35] == 1:
            removeImage(this._UIinventory5[35])
            this._UIinventoryOn5[35] = 0
        if this._UIinventoryOn5[36] == 1:
            removeImage(this._UIinventory5[36])
            this._UIinventoryOn5[36] = 0
        for index2 in range(len(this._UIinventory5[32])):
            if this._UIinventoryOn5[32][index2] == 1:
                removeImage(this._UIinventory5[32][index2])
                this._UIinventoryOn5[32][index2] = 0
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `Summoning`, `Trigg`, `_customEvent_TomeQTY`, `addImgInst`, `set_rotation`  
**Reads:** `CustomLists`, `MenuType2`, `OptionsListAccount`, `TimeAway`  

### _event_Tome2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `NinjaInfo[32]`, `NinjaInfo[32][*]`, `NinjaInfo[33][*]`, `Spelunky[20][*]`, `Tome[*][0]`, `Tome[*][2]`, `Tome[*][4]`, `Tome[*][5]`

```python
TomeQTY_entry = cache.DNSM.TomeQTY[floor(this._DummyNumber3)]
if this.wrapper.enabled and save.MenuType2 == 62:
    for i in range(6):
        if this._GenInfo[81][i] == 1:
            this._DummyNumber = Summoning("TomeBonus", i, 0)
            this._DummyNumber2 = 0
            if i == 0 and Summoning("EventShopOwned", 0, 0) == 1:
                this._DummyNumber2 = -5
                graphics.setFont(getFont(223))
                graphics.drawString(
                    StringTools.replace(StringTools.replace(StringTools.replace(str(CustomLists.NinjaInfo[33][i]), "+", ""), "%", "x"), "{", "temp"
                      + StringTools.replace(str(NotateNumber(1 + Summoning("TomeBonus", 6, 0) / 100, "MultiplierInfo")), "#", "")), round(360
                      + 142 * (i - 3 * floor(i / 3))), round(62
                      + this._DummyNumber2 + 24
                      * floor(i / 3))
                )
            if i == 1 and Summoning("GrimoireUpgBonus", 17, 0) >= 1:
                this._DummyNumber2 = -5
                graphics.setFont(getFont(352))
                graphics.drawString(
                    StringTools.replace(StringTools.replace(StringTools.replace("+{%_All_Tome", "+", ""), "%", "x"), "{", "temp"
                      + StringTools.replace(str(NotateNumber(1 + Summoning("GrimoireUpgBonus", 17, 0) / 100, "MultiplierInfo")), "#", "")), round(360
                      + 142 * (i - 3 * floor(i / 3))), round(62
                      + this._DummyNumber2 + 24
                      * floor(i / 3))
                )
            if i == 2 and Summoning("EventShopOwned", 27, 0) == 1:
                this._DummyNumber2 = -5
                graphics.setFont(getFont(315))
                graphics.drawString(
                    StringTools.replace(StringTools.replace(StringTools.replace(str(CustomLists.NinjaInfo[33][i]), "+", ""), "%", "x"), "{", "temp"
                      + StringTools.replace(str(NotateNumber(1 + Summoning("TomeBonus", 7, 0) / 100, "MultiplierInfo")), "#", "")), round(360
                      + 142 * (i - 3 * floor(i / 3))), round(62
                      + this._DummyNumber2 + 24
                      * floor(i / 3))
                )
            graphics.setFont(getFont(109))
            graphics.drawString(
                StringTools.replace(str(CustomLists.NinjaInfo[33][i]), "{", str(NotateNumber(this._DummyNumber, "Big"))), round(360
                  + 142 * (i - 3 * floor(i / 3))), round(50
                  + this._DummyNumber2 + 24
                  * floor(i / 3))
            )
        else:
            graphics.setFont(getFont(652))
            graphics.drawString("|", round(334
              + 142 * (i - 3 * floor(i / 3))), round(44
              + 24 * floor(i / 3)))
    if Summoning("EventShopOwned", 0, 0) == 1:
        graphics.setFont(getFont(223))
        graphics.drawString("\\", 333, 45)
    if Summoning("GrimoireUpgBonus", 17, 0) >= 1:
        graphics.setFont(getFont(352))
        graphics.drawString("|", 475, 45)
    if Summoning("EventShopOwned", 27, 0) == 1:
        graphics.setFont(getFont(315))
        graphics.drawString("饮", 616, 45)
    graphics.setFont(getFont(319))
    this._DummyText = CommaNotation(this._GenInfo[84]) + "_PTS"
    graphics.drawString(
        this._DummyText,
        round(254 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2), 70
    )
    graphics.setFont(getFont(652))
    graphics.drawString("^", 774, round(this._GenInfo[76] + -10))
    if this._GenInfo[85] != -1:
        graphics.setFont(getFont(650))
        this._DummyList = []
        this._texto = getFont(109)
        this._DummyList.push(109)
        this._DummyList.push(1)
        this._DummyList.push("")
        this._DummyList.push(this._texto)
        this._DummyText = str(CustomLists.Tome[floor(this._GenInfo[85])][5])
        if this._GenInfo[85] == 0:
            this._DummyText = StringTools.replace(this._DummyText, "#", str(CommaNotation(this._GenInfo[84])))
            if this._GenInfo[86] >= 0:
                this._DummyText = StringTools.replace(this._DummyText, "$", str("50% 25% 10% 5% 1% 0.5% 0.1% 60% 70% 80% 90% 95%".split(" ")[floor(this._GenInfo[86])]))
            else:
                this._DummyText = StringTools.replace(this._DummyText, "$", "100%")
            if this._GenInfo[86] >= 0 and this._GenInfo[86] < 6:
                this._DummyText = StringTools.replace(
                    this._DummyText, "~",
                    str(CommaNotation(FirebaseStorage.getServerVarLoadList("TomePct")[round(this._GenInfo[86]
                      + 1)]))
                )
                this._DummyText = StringTools.replace(this._DummyText, "`", str("50% 25% 10% 5% 1% 0.5% 0.1% 60% 70% 80% 90% 95%".split(" ")[round(this._GenInfo[86]
                  + 1)]))
            elif this._GenInfo[86] == 7:
                this._DummyText = StringTools.replace(
                    this._DummyText, "~",
                    str(CommaNotation(FirebaseStorage.getServerVarLoadList("TomePct")[0]))
                )
                this._DummyText = StringTools.replace(this._DummyText, "`", "50%")
            elif this._GenInfo[86] >= 8 and this._GenInfo[86] < 12:
                this._DummyText = StringTools.replace(
                    this._DummyText, "~",
                    str(CommaNotation(FirebaseStorage.getServerVarLoadList("TomePct")[round(this._GenInfo[86]
                      + -1)]))
                )
                this._DummyText = StringTools.replace(this._DummyText, "`", str("50% 25% 10% 5% 1% 0.5% 0.1% 60% 70% 80% 90% 95%".split(" ")[round(this._GenInfo[86]
                  + -1)]))
            elif this._GenInfo[86] == -1:
                this._DummyText = StringTools.replace(
                    this._DummyText, "~",
                    str(CommaNotation(FirebaseStorage.getServerVarLoadList("TomePct")[11]))
                )
                this._DummyText = StringTools.replace(this._DummyText, "`", "95%")
            else:
                this._DummyText = StringTools.replace(this._DummyText, "If_you_can_reach_~_PTS,_you'll_be_in_the_Top_`_of_all_players!", "That_makes_you_one_of_the_best_gamers!_Right_on!")
            if this._GenInfo[86] != -1
                and (this._GenInfo[86] < 6 or this._GenInfo[86] == 7):
                this._DummyText += "temp@___@_If_you_reach_that,_you'll_get_a_special_Nametag_as_a_reward!"
        this._DummyList2 = linesofText(this._DummyText, this._DummyList)
        graphics.drawString("&", 1, 77)
        for i in range(len(this._DummyList2)):
            graphics.drawString("[", 1, round(104 + 16 * i))
        graphics.setFont(getFont(109))
        for i in range(len(this._DummyList2)):
            graphics.drawString(str(this._DummyList2[i]), 9, round(103 + 16 * i))
    for i in range(12):
        this._DummyNumber3 = CustomLists.NinjaInfo[32 = isTomeUnlocked][floor(i
          + this._GenInfo[77])]
        if Summoning("isTomeUnlocked", this._DummyNumber3, 0) == 0:
            graphics.setFont(getFont(352))
            this._DummyText = "Account_LV_is_too_low_for_this_metric._Level_up_your_players_"
              + CommaNotation(round(Summoning("TomeLvReq", CustomLists.NinjaInfo[32 = isTomeUnlocked].indexOf(str(this._DummyNumber3)), 0)
              - this._GenInfo[83])) + "_more_times."
            graphics.drawString(this._DummyText, 193, round(106 + 29 * i))
        else:
            graphics.setFont(getFont(109))
            if TomeQTY_entry > 1000000000
                and CustomLists.Tome[floor(this._DummyNumber3)][2] == 1:
                this._DummyText = StringTools.replace(str(NotateNumber(TomeQTY_entry, "Big")), "E", "e")
            elif CustomLists.Tome[floor(this._DummyNumber3)][4] == 1:
                this._DummyText = round(100 * TomeQTY_entry) / 100 + "x"
            else:
                this._DummyText = str(CommaNotation(TomeQTY_entry))
            graphics.drawString(this._DummyText, 193, round(106 + 29 * i))
            graphics.setFont(getFont(109))
            graphics.drawString(
                "temp-temp"
                + CustomLists.Tome[floor(this._DummyNumber3)][0],
                round(193 + getFont(109).getTextWidth(this._DummyText)
                  / Engine.SCALE), round(106
                  + 29 * i)
            )
            this._DummyNumber = Summoning("TomePCT", this._DummyNumber3, 0)
            if this._DummyNumber < 0.4:
                graphics.setFont(getFont(322))
            elif this._DummyNumber < 0.75:
                graphics.setFont(getFont(323))
            elif this._DummyNumber < 0.999:
                graphics.setFont(getFont(324))
            else:
                graphics.setFont(getFont(564))
            this._DummyText = CommaNotation(Summoning("TomePTS", this._DummyNumber3, 0))
              + "_PTS"
            graphics.drawString(
                this._DummyText,
                round(755 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE), round(106
                  + 29 * i)
            )
    if save.Spelunk[13][2] > 0:
        graphics.setFont(getFont(724))
        graphics.drawString("砣", 828, 77)
        this._DummyNumber = 106
        for index in range(10):
            if save.Spelunk[13][2] > index:
                this._DummyText = StringTools.replace(
                    StringTools.replace(
                        str(CustomLists.Spelunky[20][index]), "}",
                        StringTools.replace(
                            str(NotateNumber(1 + Thingies("LoreEpiBon", index, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    ), "{",
                    str(floor(Thingies("LoreEpiBon", index, 0)))
                )
                if index % 2 == 1:
                    graphics.drawString("研", 828, this._DummyNumber)
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        str(this._DummyText.split("|")[0]),
                        round(904 - graphics.font.getTextWidth(str(this._DummyText.split("|")[0]))
                          / Engine.SCALE / 2), round(this._DummyNumber
                          + 3)
                    )
                    graphics.drawString(
                        str(this._DummyText.split("|")[1]),
                        round(904 - graphics.font.getTextWidth(str(this._DummyText.split("|")[1]))
                          / Engine.SCALE / 2), round(this._DummyNumber
                          + 15)
                    )
                else:
                    if index != 0:
                        graphics.drawString("砂", 828, this._DummyNumber)
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        this._DummyText,
                        round(904 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), round(this._DummyNumber
                          + 7)
                    )
                graphics.setFont(getFont(724))
                graphics.drawString(str("短矛睡眠盹直盲盘盗盖".split("")[index]), 833, this._DummyNumber)
                this._DummyNumber = if index % 2 == 1 then this._DummyNumber
                  + 28 else this._DummyNumber
                  + 22
        graphics.drawString("石", 828, this._DummyNumber)
```

**Uses:** `CommaNotation`, `NotateNumber`, `Summoning`, `Thingies`, `drawString`, `getTextWidth`, `indexOf`, `linesofText`, `push`, `setFont`, `split`  
**Reads:** `CustomLists`, `DNSM`, `MenuType2`, `Spelunk`  

### init

**Tables:** `Tome`

```python
this.actor.anchorToScreen()
save.PixelHelperActor[4] = this.actor
createRecycledActor(
    getActorType(232), 0, 0, 0
)
this._DummyNumber3 = 0
this._DummyNumber2 = 0
this._DummyNumber = 0
this._DummyText = "Nothing"
this._GenInfo = []
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._DummyList = []
for i in range(11):
    this._DummyList2 = []
    this._DummyList2.push(300)
    this._DummyList2.push(min(i + 1, 5))
    this._DummyList.push(this._DummyList2)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push([])
runLater(40, this.actor):
    this._GenInfo[7] = save.PixelHelperActor[1].ActorEvents_116._GeneralINFO
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(90)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._DummyList = []
this._DummyList.push(6)
this._DummyList.push(6)
this._DummyList.push(9)
this._DummyList.push(10)
this._DummyList.push(12)
this._DummyList.push(13)
this._DummyList.push(17)
this._DummyList.push(17)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(120)
this._DummyList.push(240)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._DummyList = []
this._DummyList.push(607)
this._DummyList.push(155)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(607)
this._DummyList.push(155)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._DummyList = []
this._DummyList.push(-1)
this._DummyList.push(-1)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(40)
this._DummyList = []
this._DummyList.push(300)
this._DummyList.push(300)
this._DummyList.push(300)
this._DummyList.push(300)
this._DummyList.push(300)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(80)
this._DummyList.push(80)
this._DummyList.push(80)
this._DummyList.push(80)
this._DummyList.push(80)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(35)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(50)
this._DummyList.push(50)
this._DummyList.push(50)
this._DummyList.push(50)
this._DummyList.push(50)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push("none")
this._GenInfo.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(35)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenInfo.push(this._DummyList)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push([])
this._GenInfo.push(16)
this._GenInfo.push(41)
this._GenInfo.push(0)
this._GenInfo.push(null)
this._GenInfo.push([])
this._GenInfo[66].push(randomInt(1, 3))
this._DummyNumber2 = randomInt(1, floor(max(save.OptionsListAccount[47], 2)))
while this._DummyNumber2 in this._GenInfo[66]:
    this._DummyNumber2 = randomInt(1, floor(max(save.OptionsListAccount[47], 2)))
this._GenInfo[66].push(this._DummyNumber2)
this._DummyNumber2 = randomInt(1, floor(max(save.OptionsListAccount[47], 3)))
while this._DummyNumber2 in this._GenInfo[66]:
    this._DummyNumber2 = randomInt(1, floor(max(save.OptionsListAccount[47], 3)))
this._GenInfo[66].push(this._DummyNumber2)
this._DummyNumber2 = randomInt(1, floor(max(save.OptionsListAccount[47], 4)))
while this._DummyNumber2 in this._GenInfo[66]:
    this._DummyNumber2 = randomInt(1, floor(max(save.OptionsListAccount[47], 4)))
this._GenInfo[66].push(this._DummyNumber2)
this._GenInfo.push([])
this._GenInfo[67].push(90)
this._GenInfo[67].push(0)
this._GenInfo[67].push(235)
this._GenInfo[67].push(205)
this._GenInfo[67].push(30)
this._GenInfo[67].push(50)
this._GenInfo[67].push(340)
this._GenInfo[67].push(268)
this._GenInfo[67].push(184)
this._GenInfo[67].push(310)
this._GenInfo[67].push(310)
this._GenInfo.push(3)
this._GenInfo.push(1)
this._GenInfo.push(0)
this._GenInfo.push(2)
this._GenInfo.push(0)
this._GenInfo.push(2)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(107)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(0)
this._GenInfo.push(len(CustomLists.Tome))
this._GenInfo.push([])
this._GenInfo[81].push(0)
this._GenInfo[81].push(0)
this._GenInfo[81].push(0)
this._GenInfo[81].push(0)
this._GenInfo[81].push(0)
this._GenInfo[81].push(0)
this._GenInfo[81][0] = 1
runLater(150, this.actor):
    if save.OptionsListAccount[196] == 1:
        this._GenInfo[81][1] = 1
    if save.OptionsListAccount[197] == 1:
        this._GenInfo[81][2] = 1
    if cache.DNSM.AlchBubbles.W8 > 0:
        this._GenInfo[81][3] = 1
    if cache.DNSM.AlchBubbles.A9 > 0:
        this._GenInfo[81][4] = 1
    if cache.DNSM.AlchBubbles.M9 > 0:
        this._GenInfo[81][5] = 1
this._GenInfo.push(0)
this._GenInfo.push(0)
for i in range(len(save.GetPlayersUsernames)):
    if save.UserInfo[0] == save.GetPlayersUsernames[i]:
        this._GenInfo[83] += save.Lv0[0]
    else:
        o = save.PlayerDATABASE
        this._GenInfo[83] += o[str(save.GetPlayersUsernames[i])].Lv0[0]
this._GenInfo.push(0)
o = cache.DNSM
if cache.DNSM.TomeQTY is set:
    o = cache.DNSM
    if cache.DNSM.TomeQTYtot is set:
        this._GenInfo[84] = cache.DNSM.TomeQTYtot
    else:
        for index in range(len(cache.DNSM.TomeQTY)):
            this._GenInfo[84] += Summoning("TomePTS", index, 0)
        cache.DNSM.TomeQTYtot = this._GenInfo[84]
o = cache.DNSM
if cache.DNSM.TomeQTY is not set:
    runLater(100, this.actor) given t:
        this._customEvent_TomeQTY()
        save.DummyNumber = Thingies("LoreEpiBon", -1, 0)
runLater(110, this.actor) given t:
    if save.CurrentMap == 150 and FirebaseStorage.getServerVarLoad("TomeOn") == 1:
        if this._GenInfo[86] >= 0:
            this._UIinventory5[34] = addImgInst("TomeTop"
              + min(11, round(this._GenInfo[86]))
              + ".png")
        attachImageToActor(
            this._UIinventory5[34],
            save.OriginPixelActor[6], 1324,
            floor(311 + 3 * Trigg("sin", 0, 1)), 1
        )
        runPeriodically(20, this.actor):
            setYForImage(
                this._UIinventory5[34], 311 + 3
                * Trigg("sin", 0, 1)
            )
this._GenInfo.push(-1)
this._GenInfo.push(-1)
if "Tutorial" not in getCurrentSceneName():
    this._DummyList = FirebaseStorage.getServerVarLoadList("TomePct")
    this._DummyNumber = -1
    for i in range(7):
        if not not (this._GenInfo[84] < this._DummyList[i]):
            break
        this._DummyNumber = i
    if this._DummyNumber == -1:
        for index2 in range(5):
            if this._GenInfo[84] >= this._DummyList[index2 + 7]:
                this._DummyNumber = index2 + 7
                break
    this._GenInfo[86] = this._DummyNumber
this._GenInfo.push(save.OptionsListAccount[447])
this._GenInfo.push(0)
this._UIinventory5 = []
this._UIinventoryOn5 = []
this._DummyList = []
this._DummyList2 = []
for i in range(10):
    this._DummyList.push(addImgInst("MGfsh" + round(min(i + 1, 5)) + ".png"))
    this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGfsh6.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGfsh7.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("MGfshpow.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("MGfshpowB.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("FishTKbase.png"))
this._UIinventoryOn5.push(0)
if save.CurrentMap == 61:
    this._UIinventory5.push(addImgInst("FishTKtank2.png"))
elif save.CurrentMap == 72:
    this._UIinventory5.push(addImgInst("FishTKtank3.png"))
else:
    this._UIinventory5.push(addImgInst("FishTKtank1.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("FishTKrod1.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("FishTKline1.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("FishTKweight1.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("FishTKlow.png"))
this._UIinventoryOn5.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("FishTKsel.png"))
this._UIinventoryOn5.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("FishTKunlock.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("FishTKbase2.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("NestTimeBG.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("NestTimeBar.png"))
this._UIinventoryOn5.push(0)
if save.CurrentMap == 63:
    this._UIinventory5.push(addImgInst("Bug4breal.png"))
elif save.CurrentMap == 59:
    this._UIinventory5.push(addImgInst("Bug3breal.png"))
elif save.CurrentMap == 67:
    this._UIinventory5.push(addImgInst("Bug2real.png"))
elif save.CurrentMap == 106:
    this._UIinventory5.push(addImgInst("Bug5real.png"))
elif save.CurrentMap == 112:
    this._UIinventory5.push(addImgInst("Bug6real.png"))
elif save.CurrentMap == 157:
    this._UIinventory5.push(addImgInst("Bug7real.png"))
elif save.CurrentMap == 160:
    this._UIinventory5.push(addImgInst("Bug8real.png"))
elif save.CurrentMap == 205:
    this._UIinventory5.push(addImgInst("Bug9real.png"))
elif save.CurrentMap == 207:
    this._UIinventory5.push(addImgInst("Bug10real.png"))
elif save.CurrentMap == 120:
    this._UIinventory5.push(addImgInst("Bug11real.png"))
elif save.CurrentMap == 254:
    this._UIinventory5.push(addImgInst("Bug12real.png"))
elif save.CurrentMap == 257:
    this._UIinventory5.push(addImgInst("Bug13real.png"))
elif save.CurrentMap == 307:
    this._UIinventory5.push(addImgInst("Bug15breal.png"))
else:
    this._UIinventory5.push(addImgInst("Bug1real.png"))
setOriginForImage(
    this._UIinventory5[15],
    this._UIinventory5[15].get_width() / Engine.SCALE / (2 * Engine.SCALE),
    this._UIinventory5[15].get_height() / Engine.SCALE / (2 * Engine.SCALE)
)
this._UIinventoryOn5.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("MGhoopA1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA1.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("MGhoopA2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MGhoopA2.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
t = 0
while t < 10:
    i = t
    t += 1
    if i == 2 or i == 8:
        this._DummyList.push(addImgInst("MGscene1.png"))
    else:
        this._DummyList.push(addImgInst("MGscene4.png"))
    this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("Mgpush.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("Mgpushb.png"))
this._UIinventoryOn5.push(0)
this._DummyList = []
this._DummyList2 = []
t = 0
while t < 12:
    i = t
    t += 1
    if i == 5 or i == 11:
        this._DummyList.push(addImgInst("Mgpush2.png"))
        this._GenInfo[48][i] = 0
    elif i == 10:
        this._DummyList.push(addImgInst("Mgpush4.png"))
        this._GenInfo[48][i] = 1
    else:
        this._DummyList.push(addImgInst("Blank.png"))
        this._GenInfo[48][i] = -1
    this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("TrapMGbg.png"))
this._UIinventoryOn5.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TrapMGpen0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TrapMGpen0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TrapMGpen0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TrapMGpen0.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("TrapMGmain.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push([])
this._UIinventoryOn5.push([])
this._UIinventory5.push([])
this._UIinventoryOn5.push([])
this._UIinventory5.push([])
this._UIinventoryOn5.push([])
this._UIinventory5.push([])
this._UIinventoryOn5.push([])
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("TrapMGhp.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TrapMGhp.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("TrapMGhp.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("TrapMGname.png"))
this._UIinventoryOn5.push(0)
GrowImgInstREAL(this._UIinventory5[30], 1, 1, 1, "OriginCentered")
this._UIinventory5.push(addImgInst("TomeBG.png"))
this._UIinventoryOn5.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("PetTerritoryBar18.png"))
this._DummyList2.push(0)
this._UIinventory5.push(this._DummyList)
this._UIinventoryOn5.push(this._DummyList2)
this._UIinventory5.push(addImgInst("Blank.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("Blank.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("Blank.png"))
this._UIinventoryOn5.push(0)
this._UIinventory5.push(addImgInst("Blank.png"))
this._UIinventoryOn5.push(0)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Minigames1)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Minigames2)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_FishingToolkit)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_2)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Minigames3)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Minigames4trappin)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_NestBar)
)
runPeriodically(
    100,
    v(this, this._event_01seconds), this.actor
)
runPeriodically(
    20,
    v(this, this._event_002seconds), this.actor
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_MinigamesTAP)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_MinigamesRELEASE)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_OtherPlayerSelecting)
)
this.addListener(
    Script.engine.whenKeyPressedEvents.getOrCreateEvent("Space"),
    v(this, this._event_Keyboard)
)
this.addListener(
    Script.engine.whenKeyPressedEvents.getOrCreateEvent("Space"),
    v(this, this._event_KeyboardCopy)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Tome)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Tome2)
)
```

**Uses:** `GrowImgInstREAL`, `Summoning`, `Thingies`, `Trigg`, `_customEvent_TomeQTY`, `addImgInst`, `addListener`, `anchorToScreen`, `getOrCreateEvent`, `get_height`, `get_width`, `push`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber`, `GetPlayersUsernames`, `Lv0`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `PlayerDATABASE`, `UserInfo`  
