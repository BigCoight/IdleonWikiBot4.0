# Design_23_23_EveryScene

11 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_AttackInputs](#_event_attackinputs)
- [_event_AttackQueue](#_event_attackqueue)
- [_event_Every005Seconds](#_event_every005seconds)
- [_event_Every1sec](#_event_every1sec)
- [_event_Every5secs](#_event_every5secs)
- [_event_KeyboardMovement](#_event_keyboardmovement)
- [_event_KeyboardMovement2](#_event_keyboardmovement2)
- [_event_MultiplayerCheck](#_event_multiplayercheck)
- [_event_PChotkeys](#_event_pchotkeys)
- [_event_RateGame](#_event_rategame)
- [init](#init)

---

### _event_AttackInputs

**Tables:** `TalentIconNames[*]`

```python
if this.wrapper.enabled:
    e = save.AttackCooldowns
    if e[str(save.AttackSelected)] > 0:
        e = save.AttackMoveGET
        if e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq == 1
            and save.PixelHelperActor[1].ActorEvents_116._AttackQty > 0:
            save.DummyText2 = str(CastAttackofID1(save.AttackSelected))
```

**Uses:** `CastAttackofID1`  
**Reads:** `AttackCooldowns`, `AttackMoveGET`, `AttackSelected`, `CustomLists`, `DummyText2`, `PixelHelperActor`  

### _event_AttackQueue

**Inputs:** `e`

**Tables:** `TalentIconNames[*]`

```python
if this.wrapper.enabled and save.AttackSelected != -1 and save.AttackQueue == 0:
    e = save.AttackCooldowns
    t = str(save.AttackSelected)
    if e[t] <= 0:
        this._DummyText = "notcast"
        e = save.AttackMoveGET
        t = str(CustomLists.TalentIconNames[floor(save.AttackSelected)])
        if e[t].inputReq == 0:
            save.DummyText2 = str(CastAttackofID1(save.AttackSelected))
            save.PixelHelperActor[1].ActorEvents_116._AttackQty = 0
            this._DummyText = "cast"
        else:
            e = save.AttackMoveGET
            if e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq != 2:
                save.PixelHelperActor[1].ActorEvents_116._AttackQty = 3
                save.PixelHelperActor[1].ActorEvents_116._AttackBuffer = 1
                this._DummyText = "cast"
        if "cast" == this._DummyText:
            e = save.AttackMoveGET
            s = e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].castTime
            save.AttackQueue = s
            e = save.AttackCooldowns
            t = str(save.AttackSelected)
            i = save.AttackMoveGET
            s = str(CustomLists.TalentIconNames[floor(save.AttackSelected)])
            s = ceil(i[s].cooldown / ArbitraryCode("AtkCooldownDEC"))
            e[t] = s
            if save.AttackSelected == 490:
                e = save.AttackCooldowns
                t = str(save.AttackSelected)
                i = save.AttackCooldowns
                s = str(save.AttackSelected)
                e[t] = ceil(i[s] / (1 + cache.DNSM.AlchBubbles.AlchemyACTIVE / 100))
            if save.AttackSelected == 315:
                e = save.AttackCooldowns
                t = str(save.AttackSelected)
                i = save.AttackCooldowns
                s = str(save.AttackSelected)
                e[t] = ceil(i[s] / (1 + Talent(1, 422 = SPIRIT BALLISTA) / 100))
            if save.AttackSelected == 362:
                e = save.AttackCooldowns
                t = str(save.AttackSelected)
                i = save.AttackCooldowns
                s = str(save.AttackSelected)
                e[t] = ceil(i[s] / (1 + Talent(1, 424 = SOME COMMANDMENTS) / 130))
            if save.AttackSelected == 168:
                e = save.AttackCooldowns
                t = str(save.AttackSelected)
                i = save.AttackCooldowns
                s = str(save.AttackSelected)
                e[t] = ceil(max(i[s], Talent(1, 168 = ORB OF REMEMBRANCE) + 10))
            if save.AttackSelected == 498:
                e = save.AttackCooldowns
                t = str(save.AttackSelected)
                i = save.AttackCooldowns
                s = str(save.AttackSelected)
                e[t] = ceil(max(i[s], Talent(2, 498 = DIMENSIONAL WORMHOLE) + 10))
            if Dungon() != -1:
                if len(save.PixelHelperActor[9].ActorEvents_498._GenINFO[82]) > 0:
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[82].splice(0, 1)
                else:
                    s = save.PlayerMP
                    e = save.AttackMoveGET
                    r = s - e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].manaCost
                    save.PlayerMP = r
                    if Dungon() != -1:
                        e = save.AttackMoveGET
                        if e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq == 0
                            and randomFloat() < cache.DNSM.DungeonStats.doubleAbility / 100:
                            if save.AttackSelected not in save.PixelHelperActor[9].ActorEvents_498._GenINFO[82]:
                                save.PixelHelperActor[9].ActorEvents_498._GenINFO[82].push(save.AttackSelected)
                            runLater(
                                1000
                                * (1 + 0.2 * len(save.PixelHelperActor[9].ActorEvents_498._GenINFO[82])), null
                            ) given e:
                                if len(save.PixelHelperActor[9].ActorEvents_498._GenINFO[82]) > 0:
                                    save.AttackSelected = save.PixelHelperActor[9].ActorEvents_498._GenINFO[82][0]
                                    e = save.AttackCooldowns
                                    e[str(save.AttackSelected)] = 0
                                    save.AttackQueue = 0
            else:
                s = save.PlayerMP
                r = Holes("MPcostboost", 0, 0)
                e = save.AttackMoveGET
                e = s - r
                    * e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].manaCost
                save.PlayerMP = e
            e = save.AttackMoveGET
            if e[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq != 1:
                save.AttackSelected = -1
        this._DummyText = "notcast"
```

**Uses:** `ArbitraryCode`, `CastAttackofID1`, `Dungon`, `Holes`, `Talent`, `push`, `splice`  
**Reads:** `AttackCooldowns`, `AttackMoveGET`, `AttackQueue`, `AttackSelected`, `CustomLists`, `DNSM`, `DummyText2`, `PixelHelperActor`, `PlayerMP`  

### _event_Every005Seconds

**Inputs:** `e`

**Tables:** `BugNestCurrentMap[*]`, `BugNestInfo[*][0]`, `BugNestInfo[*][1]`, `BugNestInfo[*][2]`

```python
if this.wrapper.enabled:
    save.NONdummies[7] = []
    if this._GenInfoALL[5] == 1:
        this._GenInfoALL[5] = 2
        runLater(7000, null):
            this._GenInfoALL[5] = 0
    if save.OptionsListAccount[34] == 1 and save.MenuType == 0 and save.MenuType2 == 0:
        save.OptionsListAccount[34] = 0
    if save.AttackQueue > 0:
        save.AttackQueue -= 0.05
    elif save.AttackQueue < 0:
        save.AttackQueue = 0
    if save.PlayerMP < this._playerMPmaxLocal:
        for index in range(floor(save.FoodSlotsOwned)):
            if "Blank" != save.EquipmentOrder[2][index]:
                temp = save.ItemDefinitionsGET
                save.DummyMap = temp[str(save.EquipmentOrder[2][index])]
                if save.DummyMap.Trigger == -3
                    and randomFloatBetween(0, 100) < ArbitraryCode("PctMPperSec") / 20
                    and randomFloatBetween(0, 100) < save.DummyMap.Cooldown * FoodBonuses(save.DummyMap.Effect + "CooldownBonus")
                    and ArbitraryCode("FoodNOTconsume") < randomFloatBetween(0, 100):
                    save.EquipmentQuantity[2][index] -= 1
                    if save.EquipmentQuantity[2][index] <= 0
                        and "Blank" != save.EquipmentOrder[2][index]:
                        save.EquipmentQuantity[2][index] = 0
                        if save.Lab[16][1] == 1:
                            i = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                            i = i[str(save.EquipmentOrder[2][index])] > 0
                        else:
                            i = false
                        if i:
                            i = save.EquipmentQuantity[2]
                            temp = MaxCapacity("cFood")
                            i[index] = min(temp, save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED[str(save.EquipmentOrder[2][index])])
                            removeitems(
                                str(save.EquipmentOrder[2][index]),
                                save.EquipmentQuantity[2][index], "Storage"
                            )
                        else:
                            save.EquipmentOrder[2][index] = "Blank"
    for r in range(len(save.BugInfo[0])):
        if save.BugInfo[0][r] > 0:
            save.BugInfo[0][r] -= 0.05
        elif save.BugInfo[0][r] > -5
            and this._CreateBugSwarm == 0
            and CustomLists.BugNestCurrentMap[r] == save.CurrentMap:
            save.PixelHelperActor[4].ActorEvents_229._GenInfo[29] = 0
            this._CreateBugSwarm = 1
            CreateMonster(
                "Bug" + round(r + 1),
                CustomLists.BugNestInfo[r][0],
                CustomLists.BugNestInfo[r][1]
            )
            save.MonsterHP[floor(CustomLists.BugNestInfo[r][2])] = 0
    this._DummyText = "none"
    if "5" == Player("actor")[0].getAnimation()
        and Player("actor")[0].getCurrentFrame() == 3:
        this._DummyText = "bMining" + randomInt(1, 2)
    elif "6" == Player("actor")[0].getAnimation()
        and Player("actor")[0].getCurrentFrame() == 3
        or "6" == Player("actor")[0].getAnimation()
        and Player("actor")[0].getCurrentFrame() == 3:
        this._DummyText = "bChop" + randomInt(1, 2)
    elif "7" == Player("actor")[0].getAnimation():
        if Player("actor")[0].getCurrentFrame() == 0:
            this._DummyText = "bFishA"
        elif Player("actor")[0].getCurrentFrame() == 12:
            this._DummyText = "bFishB"
    if this._GenInfoALL[12] == 0 and "none" != this._DummyText:
        PlaySound(this._DummyText)
        this._GenInfoALL[12] = 4
    this._GenInfoALL[12] = max(this._GenInfoALL[12] - 1, 0)
```

**Uses:** `ArbitraryCode`, `CreateMonster`, `FoodBonuses`, `MaxCapacity`, `PlaySound`, `Player`, `getAnimation`, `getCurrentFrame`, `removeitems`  
**Reads:** `AttackQueue`, `BugInfo`, `CurrentMap`, `CustomLists`, `DummyMap`, `EquipmentOrder`, `EquipmentQuantity`, `FoodSlotsOwned`, `ItemDefinitionsGET`, `Lab`, `MenuType`, `MenuType2`, `MonsterHP`, `NONdummies`, `OptionsListAccount`, `PixelHelperActor`, `PlayerMP`  

### _event_Every1sec

**Inputs:** `e`

**Tables:** `AlchemyDescription[5]`, `AlchemyDescription[5][*][16]`, `MTXinfo[1][5][1][0]`, `ShopQTY`, `ShopQTY[*]`, `ShopQTY[*][*]`, `TaskDescriptions[*]`

```python
if this.wrapper.enabled:
    if save.Lv0[0] > save.PixelHelperActor[8].ActorEvents_481._GenINFO[50] + 2
        and save.PixelHelperActor[8].ActorEvents_481._GenINFO[49] == 0
        and save.OptionsListAccount[26] == 0:
        FirebaseStorage.cleanMarkedFiles(true)
        save.OptionsListAccount[26] = 7
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[49] = 0
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[50] = save.Lv0[0]
    e = cache.DNSM
    e.TotStatMAP = new StringMap()
    e = cache.DNSM
    e.TotStatSkMAP = new StringMap()
    if save.Lv0[0] < 5 and len(save.GetPlayersUsernames) < 3:
        save.OptionsListAccount[34] = 0
    if "Tutorial" not in getCurrentSceneName():
        CheckQuests()
    if save.CurrenciesOwned.Gems > 0:
        save.GemsOwned = round(
            save.GemsOwned
            + save.CurrenciesOwned.Gems
        )
        save.PixelHelperActor[8].ActorEvents_481._GenINFO[26] = save.GemsOwned
        save.CurrenciesOwned.Gems = 0
    e = save.AttackCooldowns
    r = keys(e)
    temp = len(r)
    o = 0
    while o < temp:
        g = r[o++]
        if round(save.AttackCooldowns[str(g)]) == 1 and save.AttackSelected == g:
            save.AttackSelected = -1
        if save.AttackCooldowns[str(g)] > 0:
            e = save.AttackCooldowns
            e[str(g)] = round(max(save.AttackCooldowns[str(g)] - 1, 0))
    if this._playerMPmaxLocal == 1:
        this._playerMPmaxLocal = PlayerMPmax()
    save.PlayerMP = min(
        save.PlayerMP
        + ArbitraryCode("PctMPperSec")
          / 100 * this._playerMPmaxLocal, this._playerMPmaxLocal
    )
    save.PlayerStuff[0] = min(save.PlayerStuff[0]
      + 0.0002777777777777778 * SkillStats("WorshipSpeed"), SkillStats("WorshipChargeMax"))
    e = save.TimeAway
    e.GlobalTime = save.TimeAway.GlobalTime + 1
    if save.CurrentMap < 20 or save.CurrentMap > 23:
        if "Tutorial" not in getCurrentSceneName():
            save.CloudsaveTimer += 1
            save.CloudSaveCD[0] += 1
        if save.CloudSaveCD[0] > 240 and Dungon() < 0.5:
            save.CloudSaveCD[0] = 0
            if "Tutorial" not in getCurrentSceneName():
                FirebaseStorage.notifyOnline()
                save.CloudsaveTimer = round(save.CloudsaveTimer - 2)
                CloudSAVE()
                save.CloudsaveTimer += 2
                SaveGamee()
    e = save.TimeAway
    e.Forge = save.TimeAway.GlobalTime
    e = save.TimeAway
    e.Cauldron = save.TimeAway.GlobalTime
    e = save.TimeAway
    e.Construction = save.TimeAway.GlobalTime
    e = save.TimeAway
    e.Cooking = save.TimeAway.GlobalTime
    e = save.TimeAway
    e.Pets = save.TimeAway.GlobalTime
    e = save.TimeAway
    e.Sailing = save.TimeAway.GlobalTime
    if this._LoadServerTime != 1:
        e = save.TimeAway
        e.Player = save.TimeAway.GlobalTime
    if save.TimeAway.ShopRestock > 86400:
        save.TimeAway.ShopRestock = 86400
    if save.TimeAway.PostOfficeRefresh > 86400:
        save.TimeAway.PostOfficeRefresh = 86400
    if save.OptionsListAccount[45] < 10000000 and save.OptionsListAccount[46] == 1:
        save.OptionsListAccount[45] += 1
    e = save.TimeAway
    e.ShopRestock = save.TimeAway.ShopRestock - 1
    save.OptionsListAccount[423 = Hoops cooldown, seconds] -= 1
    save.OptionsListAccount[439] -= 1
    if save.OptionsListAccount[423 = Hoops cooldown, seconds] < 1:
        save.OptionsListAccount[243] = 0
    if save.OptionsListAccount[439] < 1:
        save.OptionsListAccount[441 = Darts cooldown, seconds] = 0
    if save.CurrentMap == 27
        and save.QuestComplete.Walupiggy2 == 0
        and save.MenuType == 1
        and save.MenuType2 == 4
        and save.QuestStatus.Walupiggy2[0] == 3
        and round(save.TimeAway.ShopRestock % 1800) < 4:
        save.QuestStatus.Walupiggy2[0] = 4
    e = save.TimeAway
    e.PostOfficeRefresh = save.TimeAway.PostOfficeRefresh - 1
    e = save.TimeAway
    i = save.TimeAway.BookLib + 1
    e.BookLib = i
    if save.TimeAway.ShopRestock <= 0:
        bun_s_value = save.BundlesReceived.bun_s == 1
        if "Tutorial" not in getCurrentSceneName():
            for index in range(len(save.PixelHelperActor[6].ActorEvents_312._GenINFO[55])):
                this._DummyText = str(save.PixelHelperActor[6].ActorEvents_312._GenINFO[55][index][0])
                if this._DummyText in save.GetPlayersUsernames:
                    FirebaseStorage.updateGuildRep(
                        this._DummyText,
                        round(save.PlayerDATABASE[this._DummyText].CharacterClass),
                        round(save.PlayerDATABASE[this._DummyText].Lv0[0])
                    )
                    break
            if GetBribeBonus("25" = Guild GP Hack) != 0:
                contributeGP(30)
                TaskProgress(0, 5, "Guild", 30)
            elif GetBribeBonus("17" = Guild VIP Fraud) != 0:
                contributeGP(20)
                TaskProgress(0, 5, "Guild", 20)
            else:
                contributeGP(10)
                TaskProgress(0, 5, "Guild", 10)
            if round(Summoning("VotingBonusz", 4, 0)) > 1:
                contributeGP(round(Summoning("VotingBonusz", 4, 0)))
                TaskProgress(
                    0, 5, "Guild",
                    round(Summoning("VotingBonusz", 4, 0))
                )
        if save.OptionsListAccount[315] == 0:
            save.PixelHelperActor[3].shout("_customEvent_RestockRes")
            save.Holes[11][25] += floor(Holes("LampWishPerDay", 0, 0) + randomFloat())
            save.GemItemsPurchased[0] = 0
            save.OptionsListAccount[317] = 0
            save.OptionsListAccount[318] = 0
            save.OptionsListAccount[102] = 0
            save.OptionsListAccount[326] = 0
            save.OptionsListAccount[492] = 0
            if "Quest101" == CustomLists.MTXinfo[1][5][1][0]:
                save.GemItemsPurchased[88] = 0
            save.OptionsListAccount[381] += 1
            if Spelunk("BiggestHaulUnlocked", 0, 0) == 1:
                for index2 in range(len(save.Spelunk[2])):
                    save.Spelunk[4][0] += save.Spelunk[2][index2]
                        * Spelunk("AmberDailyHaul", 0, 0)
            save.Holes[11][84] = 0
            save.OptionsListAccount[444] = round(save.OptionsListAccount[444] - 1)
            save.Research[7][2] = ResearchStuff("RollsPerDay", 0, 0)
            save.OptionsListAccount[499] += ResearchStuff("Grid_Bonus", 150, 0)
            save.OptionsListAccount[500] += ResearchStuff("Grid_Bonus", 151, 0)
            save.Research[7][8] = round(Minehead("DailyTries", 0, 0))
            save.Research[7][10] = round(max(JellyOperation("DailyTries", 0, 0), save.Research[7][10]))
            save.Research[7][11] += JellyOperation("BloodcellDaily", 0, 0)
            if ResearchStuff("TinyCogsUnlocked", 0, 0) == 1:
                for index3 in range(floor(ResearchStuff("TinyCogsPerDay", 0, 0))):
                    save.DummyNumber = -1
                    for index4 in range(floor(WorkbenchStuff("CogSlots", 0, 0))):
                        if "Blank" == save.CogOrder[index4 + 108]:
                            save.DummyNumber = index4 + 108
                            break
                    if save.DummyNumber != -1:
                        i = floor(min(2, randomFloat()
                          + (ResearchStuff("Grid_Bonus", 69, 0)
                          + JellyOperation("RoG_BonusQTY", 29, 0))
                          / 100))
                        save.DummyNumber2 = i
                        for index5 in range(9):
                            if randomFloat() >= 0.5:
                                break
                            i = Engine.engine
                            save.DummyNumber2 = round(save.DummyNumber2 + 1)
                        save.CogOrder[floor(save.DummyNumber)] = "CogSm"
                          + save.Number2Letter[randomInt(0, 2)]
                          + max(0, min(9, save.DummyNumber2))
                        if save.DummyNumber2 == 5:
                            i = Engine.engine
                            save.DummyNumber = Dreamstuff("CloudProgressTOTAL,60", 1)
            if ResearchStuff("Grid_Bonus", 189, 1) >= 1:
                save.PixelHelperActor[27].ActorEvents_741._TRIGGEREDtext = "l"
                save.PixelHelperActor[27].shout("_customEvent_sushistuff")
            if randomFloat() < ResearchStuff("Grid_Bonus", 126, 0) / 100:
                save.OptionsListAccount[595] = round(save.OptionsListAccount[595] + 1)
        if Summoning("EventShopOwned", 49, 0) == 1:
            save.OptionsListAccount[607] = round(save.OptionsListAccount[607] + 1)
        save.OptionsListAccount[501] = 0
        save.OptionsListAccount[396] = 0
        save.OptionsListAccount[397] = 0
        save.OptionsListAccount[315] = 0
        save.OptionsListAccount[604] = 0
        if round(save.OptionsListAccount[370] - Thingies("DailyEmperorTries", 0, 0)) > -1 * Thingies("MaxEmperorAttemptStack", 0, 0):
            save.OptionsListAccount[370] = round(save.OptionsListAccount[370]
              - Thingies("DailyEmperorTries", 0, 0))
            if randomInt(1, 2) == 1
                and Ninja("EmporiumBonus", 39, 0) == 1
                and round(save.OptionsListAccount[370] - 1) > -1 * Thingies("MaxEmperorAttemptStack", 0, 0):
                save.OptionsListAccount[370] = round(save.OptionsListAccount[370] - 1)
        save.Holes[11][64] = 0
        save.CookMaster[1][2] = 0
        if save.OptionsListAccount[526] == 1:
            ActionBlock("GiveAllEZaccessFR", "0", 0, 0)
        if save.OptionsListAccount[531] == 1:
            ActionBlock("AutoUseAllEggies", "0", 0, 0)
        if Summoning("EventShopOwned", 47, 0) == 1:
            for index6 in range(40):
                if save.Holes[15][index6] >= 1:
                    save.Holes[15][index6] = round(save.Holes[15][index6] + 100)
        if save.BundlesReceived.ban_e == 1:
            for index7 in range(40):
                if save.Holes[15][index7] >= 1:
                    save.Holes[15][index7] = round(save.Holes[15][index7] + 150)
        if Summoning("GrimoireUpgBonus", 5, 0) >= 1
            or save.BundlesReceived.bun_v == 1
            or save.BundlesReceived.ban_f == 1
            or Summoning("EventShopOwned", 13, 0) == 1:
            for index8 in range(floor((1 + Summoning2("MeritocBonusz", 11, 0) / 100) * (1 + 3 * Summoning("EventShopOwned", 13, 0) + (min(5, 5 * save.BundlesReceived.bun_v) + min(5, 5 * save.BundlesReceived.ban_f) + Thingies("LegendPTS_bonus", 13, 0)) + (randomFloat() + getbonus2(1, 204, -1) / 100 + min(3, floor(randomFloat() + GamingStatType("PaletteBonus", 33, 0) / 100)))))):
                save.DummyNumber = 1
                for index9 in range(7):
                    if randomFloat() < min(0.65, 0.1 + (Summoning("GrimoireUpgBonus", 5, 0) + 15 * save.BundlesReceived.bun_v) / 100):
                        save.DummyNumber += 1
                    elif index9 > 1:
                        break
                if SushiStuff("RoG_BonusQTY", 14, 0) >= 1 and randomFloat() < 0.1:
                    save.DummyNumber = round(save.DummyNumber + 1)
                if save.BundlesReceived.ban_a >= 1:
                    i = Engine.engine
                    save.DummyNumber = round(save.DummyNumber + 1)
                if Summoning2("BonusAmountcook", 3, 99) > 0:
                    i = Engine.engine
                    save.DummyNumber = floor(
                        save.DummyNumber
                        + min(3, Summoning2("BonusAmountcook", 3, 99)
                          / 100 + randomFloat())
                    )
                if randomFloat() < (RoyalG("ArmoryUpgBonus", 82, 0) + 25 * Summoning("EventShopOwned", 51, 0)) / 100:
                    save.DummyNumber = round(save.DummyNumber + 1)
                if Companions(169 = Bin Goosey) == 1:
                    if randomFloat() < 0.1:
                        o = Engine.engine
                        save.DummyNumber = round(
                            save.DummyNumber + 5
                            + 3 * CompLV2(169)
                        )
                    elif randomFloat() < 0.45:
                        o = Engine.engine
                        save.DummyNumber = round(
                            save.DummyNumber + 3
                            + CompLV2(169)
                        )
                    else:
                        o = Engine.engine
                        save.DummyNumber = round(save.DummyNumber + 1)
                if save.DummyNumber > 20:
                    save.DummyNumber = 2
                for index10 in range(28):
                    if save.Ribbon[index10] == 0:
                        save.Ribbon[index10] = save.DummyNumber
                        break
                    if index10 == 27:
                        for index11 in range(28):
                            if save.Ribbon[index11] == save.DummyNumber:
                                save.Ribbon[index11] = save.DummyNumber + 1
                                break
                            if index11 == 27:
                                for index12 in range(28):
                                    if save.Ribbon[index12] < save.DummyNumber:
                                        save.Ribbon[index12] = save.DummyNumber
                                        break
        save.DummyNumber = 1
        for temp in range(floor(save.DummyNumber)):
            save.FarmUpg[19] += 2 * save.GemItemsPurchased[139]
        if save.Rift[0] >= 5:
            save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "s"
            save.PixelHelperActor[8].shout("_customEvent_anotherThing")
        if randomFloat() < RiftStuff("gildedStampChance", 0):
            save.OptionsListAccount[154 = Gilded stamps owned] = round(save.OptionsListAccount[154 = Gilded stamps owned]
              + 1)
            save.PopupType = 0
            save.DummyText2 = "Popups4Realz"
            save.DummyText3 = "GildedStamp.png"
            save.DummyNumber2 = 1
            createRecycledActor(
                getActorType(262),
                Player("actor")[0].getXCenter() + randomInt(60, 80),
                Player("actor")[0].getY() - randomInt(90, 100), 0
            )
        save.OptionsListAccount[33] = max(save.OptionsListAccount[33], 8
          + 4 * save.GemItemsPurchased[72])
        if save.Lv0[0] < 5:
            save.OptionsListAccount[33] = 20 + 4 * save.GemItemsPurchased[72]
        save.Ninja[102][8] = Ninja("NLbonuses", 16, 0)
        save.Summon[3][3] = round(save.Summon[3][3] - 1)
        save.Summon[3][0] = 3
        if save.Summon[3][3] < 0:
            save.Summon[3][3] = 3
            save.Summon[0][2] = 0
        if Summoning("EventShopOwned", 4, 0) > 0.5:
            save.OptionsListAccount[323] = min(save.OptionsListAccount[323] + 1, 50)
        if Companions(17 = Biggole Mole) > 0.5:
            save.OptionsListAccount[354] = min(save.OptionsListAccount[354] + 1, 100)
        if Sailing("ArtifactBonus", 4, 0) >= 1:
            save.OptionsListAccount[125] = min(save.OptionsListAccount[125]
              + 1, 20 + 20 * save.Sailing[3][4])
        if Sailing("ArtifactBonus", 24, 0) >= 1:
            save.OptionsListAccount[126] += Sailing("ArtifactBonus", 24, 0)
        if save.Atoms[0] > 0.5:
            save.OptionsListAccount[134 = Days since Hydrogen atom upgrade] += 1
        if save.Atoms[3] > 0.5
            and save.CurrenciesOwned.SilverPens >= AtomCollider("AtomBonuses", 3, 0):
            e = save.CurrenciesOwned
            e.SilverPens = save.CurrenciesOwned.SilverPens - AtomCollider(
                "AtomBonuses", 3, 0
            )
            save.OptionsListAccount[131] = round(save.OptionsListAccount[131]
              + AtomCollider("AtomBonuses", 3, 0)
              * (1 + Summoning2("MeritocBonusz", 13, 0) / 100))
        if Thingies("DailyPOboxes", 0, 0) > 0:
            save.OptionsListAccount[131] += Thingies("DailyPOboxes", 0, 0)
        if save.Atoms[4] > 0.5:
            if Thingies("LegendPTS_bonus", 14, 0) > 0
                and save.OptionsListAccount[135] > 0:
                save.CauldronInfo[0][0] = floor(save.CauldronInfo[0][0]
                  + 2 * ceil(save.OptionsListAccount[135] / 4))
                save.CauldronInfo[1][0] = floor(save.CauldronInfo[1][0]
                  + 2 * ceil(save.OptionsListAccount[135] / 4))
                save.CauldronInfo[2][0] = floor(save.CauldronInfo[2][0]
                  + 2 * ceil(save.OptionsListAccount[135] / 4))
                save.CauldronInfo[3][0] = floor(save.CauldronInfo[3][0]
                  + 2 * ceil(save.OptionsListAccount[135] / 4))
            save.OptionsListAccount[135] = (AtomCollider("AtomBonuses", 4, 0)
              + 10 * AchieveStatus(293 = All Hail Purrmep))
                * (1 + min(1, Holes("GambitBonuses", 13, 0)))
        if save.Atoms[11] > 0.5:
            save.OptionsListAccount[363] = min(save.OptionsListAccount[363]
              + 1, round(60 + Minehead("BonusQTY", 16, 0)))
        if Windwalker("CompassBonus", 43, 0) > 0.001:
            save.OptionsListAccount[364] = min(save.OptionsListAccount[364] + 1, 100)
        if Windwalker("CompassBonus", 9, 0) > 0.1:
            save.OptionsListAccount[365] = Windwalker("CompassBonus", 9, 0)
              + Windwalker("CompassBonus", 71, 0)
        if Thingies("LegendPTS_bonus", 17, 0) > 0.001:
            save.OptionsListAccount[479] = min(save.OptionsListAccount[479] + 1, 20)
        save.OptionsListAccount[100] = 0
        save.OptionsListAccount[137] = 0
        save.OptionsListAccount[195] = 0
        save.OptionsListAccount[223] = 0
        save.OptionsListAccount[243] = 0
        save.OptionsListAccount[402] = 0
        save.OptionsListAccount[410] = 0
        save.OptionsListAccount[414] = 0
        save.OptionsListAccount[423 = Hoops cooldown, seconds] = 0
        save.OptionsListAccount[424] = 0
        save.OptionsListAccount[439] = 0
        save.OptionsListAccount[440] = 0
        save.OptionsListAccount[441 = Darts cooldown, seconds] = 0
        save.OptionsListAccount[480] = 0
        save.NONdummies[52] = 0
        for temp in range(27): # walks save.Pets[0..26]
            if "none" != save.Pets[temp][0] and save.Pets[temp][1] == 25:
                save.OptionsListAccount[100] -= 25
        save.OptionsListAccount[101] = 0
        if save.Lab[16][2] == 1:
            save.DummyNumber3 = AnvilProduceStats("QuickDespositALL")
            save.DummyNumber3 = AnvilProduceStats("QuickDespositALLautoALL")
        if save.Lab[16][0] == 1:
            e = 0
            while e < 16:
                temp = e
                e += 1
                if 3 * temp + 2 < len(save.ForgeItemOrder)
                    and save.ForgeItemOrder[3 * temp + 2] in save.ChestOrder
                    and save.ForgeItemOrder[3 * temp + 2] in save.ChestOrder
                    and save.ForgeItemQuantity[3 * temp + 2] > 2:
                    save.ChestQuantity[save.ChestOrder.indexOf(save.ForgeItemOrder[3
                      * temp + 2])] += max(0, save.ForgeItemQuantity[3
                      * temp + 2] - 1)
                    save.ForgeItemQuantity[3 * temp + 2] = 1
        if save.MenuType == 1 and save.MenuType2 == 4 or save.MenuType2 == 23:
            save.MenuType = 0
            save.MenuType2 = 0
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[129] = 1
        r = floor(min(round(1 + max(0, floor((save.Lv0[13] - 5) / 10))), 4))
        for temp in range(r):
            save.DummyNumber = 30 + temp
            save.Captains[floor(save.DummyNumber)][0] = Sailing("CaptainPedastalTypeGen", 0, 0)
            save.Captains[floor(save.DummyNumber)][1] = Sailing("CaptainPedastalBonusGen", save.Captains[floor(save.DummyNumber)][0], 0)
            save.Captains[floor(save.DummyNumber)][2] = Sailing("CaptainPedastalBonusGen", save.Captains[floor(save.DummyNumber)][0], 1)
            save.Captains[floor(save.DummyNumber)][3] = 1
            save.Captains[floor(save.DummyNumber)][4] = 0
            save.Captains[floor(save.DummyNumber)][5] = Sailing("CaptainPedastalBonusQTYGen", save.Captains[floor(save.DummyNumber)][1], save.Captains[floor(save.DummyNumber)][0])
            save.Captains[floor(save.DummyNumber)][6] = Sailing("CaptainPedastalBonusQTYGen", save.Captains[floor(save.DummyNumber)][2], save.Captains[floor(save.DummyNumber)][0])
        if save.CurrentMap == 200:
            setValueForScene(
                save.SceneEvents_n, "_TRIGGEREDtext", "b"
            )
            shoutToScene("_customEvent_W5stuff")
        save.OptionsListAccount[347] = round(save.OptionsListAccount[347]
          + Summoning("VaultUpgBonus", 47, 0))
        save.OptionsListAccount[348] = 0
        if Ninja("EmporiumBonus", 16, 0) == 1 or bun_s_value:
            for index13 in range(1):
                save.DummyNumber3 = 999
                save.DummyNumber4 = -1
                save.DummyNumber = 0
                if bun_s_value:
                    save.DummyNumber = round(save.DummyNumber + 2)
                if Ninja("EmporiumBonus", 16, 0) == 1:
                    i = Engine.engine
                    save.DummyNumber = round(save.DummyNumber + 1)
                for index14 in range(len(save.Meals[0])):
                    if save.Meals[0][index14] >= 2
                        and save.Meals[0][index14] <= save.DummyNumber3
                        and save.Meals[0][index14] < CookingR("CookingMealMaxLVlol", 0, 0):
                        save.DummyNumber4 = index14
                        i = Engine.engine
                        save.DummyNumber3 = save.Meals[0][index14]
                if save.DummyNumber4 != -1:
                    save.Meals[0][floor(save.DummyNumber4)] = min(CookingR("CookingMealMaxLVlol", 0, 0), save.Meals[0][floor(save.DummyNumber4)]
                      + save.DummyNumber)
                    save.DummyText2 = "MealPopup"
                    i = Engine.engine
                    save.DummyNumber2 = save.DummyNumber
                    createRecycledActor(
                        getActorType(262),
                        Player("actor")[0].getXCenter() + -38,
                        Player("actor")[0].getY() - 120, 0
                    )
        if bun_s_value
            or Summoning("EventShopOwned", 1, 0) == 1
            or Summoning("WinBonus", 20, 0) > 0:
            save.DummyNumber3 = 0
            save.DummyNumber2 = 0
            for d in range(len(save.StampLevel[floor(save.DummyNumber2)])):
                if save.StampLevel[floor(save.DummyNumber2)][d] > 0:
                    save.DummyNumber3 += 1
            save.DummyNumber2 = 1
            for d in range(len(save.StampLevel[floor(save.DummyNumber2)])):
                if save.StampLevel[floor(save.DummyNumber2)][d] > 0:
                    save.DummyNumber3 += 1
            save.DummyNumber2 = 2
            for d in range(len(save.StampLevel[floor(save.DummyNumber2)])):
                if save.StampLevel[floor(save.DummyNumber2)][d] > 0:
                    save.DummyNumber3 += 1
            if save.DummyNumber3 > 0:
                i = randomInt(1, round(save.DummyNumber3))
                save.DummyNumber5 = i
                save.DummyNumber3 = 0
                for index15 in range(3):
                    save.DummyNumber2 = index15
                    o = len(save.StampLevel[floor(save.DummyNumber2)])
                    for index16 in range(o):
                        if save.StampLevel[floor(save.DummyNumber2)][index16] > 0:
                            i = round(save.DummyNumber3 + 1)
                            save.DummyNumber3 = i
                            save.DummyNumber = 0
                            if bun_s_value:
                                i = Engine.engine
                                save.DummyNumber = round(save.DummyNumber + 5)
                            if Summoning("EventShopOwned", 1, 0) == 1:
                                i = Engine.engine
                                save.DummyNumber = round(save.DummyNumber + 3)
                            if Summoning("WinBonus", 20, 0) > 0:
                                i = Engine.engine
                                save.DummyNumber = round(
                                    save.DummyNumber
                                    + Summoning("WinBonus", 20, 0)
                                )
                            if save.DummyNumber3 == save.DummyNumber5:
                                save.StampLevel[floor(save.DummyNumber2)][index16] = round(save.StampLevel[floor(save.DummyNumber2)][index16]
                                  + save.DummyNumber)
                                while save.StampLevel[floor(save.DummyNumber2)][index16] > save.StampLevelMAX[floor(save.DummyNumber2)][index16]:
                                    save.StampLevelMAX[floor(save.DummyNumber2)][index16] = round(save.StampLevelMAX[floor(save.DummyNumber2)][index16]
                                      + StampDetails(index16 + 1000 * save.DummyNumber2)[4])
                                save.DummyText2 = "StampPopup"
                                o = Engine.engine
                                save.DummyNumber4 = index16 + 1000 * save.DummyNumber2
                                createRecycledActor(
                                    getActorType(262),
                                    Player("actor")[0].getXCenter() + -122,
                                    Player("actor")[0].getY() - 132, 0
                                )
                                break
        if Thingies("GrindTimeDaily", 0, 0) > 0:
            save.CauldronInfo[3][8] = floor(save.CauldronInfo[3][8]
              + Thingies("GrindTimeDaily", 0, 0))
        if Divinity("Bonus_MAJOR", 0, 8) > 0:
            save.CauldronInfo[0][0] = floor(save.CauldronInfo[0][0]
              + Thingies("KrukBubblesDaily", 0, 0))
            save.CauldronInfo[1][0] = floor(save.CauldronInfo[1][0]
              + Thingies("KrukBubblesDaily", 0, 0))
            save.CauldronInfo[2][0] = floor(save.CauldronInfo[2][0]
              + Thingies("KrukBubblesDaily", 0, 0))
            if Thingies("ZenithMarketBonus", 1, 0) >= 1:
                save.CauldronInfo[3][0] = floor(save.CauldronInfo[3][0]
                  + Thingies("KrukBubblesDaily", 0, 0))
            if Thingies("ZenithMarketBonus", 1, 0) >= 2:
                save.CauldronInfo[3][9] = floor(save.CauldronInfo[3][9]
                  + Thingies("KrukBubblesDaily", 0, 0))
            if Thingies("ZenithMarketBonus", 1, 0) >= 3:
                save.CauldronInfo[0][11] = floor(save.CauldronInfo[0][11]
                  + Thingies("KrukBubblesDaily", 0, 0))
            if Thingies("ZenithMarketBonus", 1, 0) >= 4:
                save.CauldronInfo[1][11] = floor(save.CauldronInfo[1][11]
                  + Thingies("KrukBubblesDaily", 0, 0))
            if Thingies("ZenithMarketBonus", 1, 0) >= 5:
                save.CauldronInfo[1][2] = floor(save.CauldronInfo[1][2]
                  + Thingies("KrukBubblesDaily", 0, 0))
        if ArcaneType("is_NBLB_on", 0, 0) == 1:
            i = []
            save.DummyList = i
            for index17 in range(floor(ArcaneType("NBLB_bubbleQTY", 0.99, 0))):
                save.DummyNumber3 = 99999
                for index18 in range(4):
                    save.DummyNumber2 = index18
                    save.DummyNumber = 15
                    if randomFloat() < 0.15 and save.Atoms[2] > 0.5:
                        save.DummyNumber = 30
                    for index19 in range(floor(save.DummyNumber)):
                        if 1000 * save.DummyNumber2 + index19 not in save.DummyList
                            and save.CauldronInfo[floor(save.DummyNumber2)][index19] >= 2
                            and save.CauldronInfo[floor(save.DummyNumber2)][index19] <= save.DummyNumber3:
                            save.DummyNumber3 = save.CauldronInfo[floor(save.DummyNumber2)][index19]
                            i = Engine.engine
                            save.DummyNumber4 = save.DummyNumber2
                            save.DummyNumber5 = index19
                if save.DummyNumber3 < 10000:
                    i = Engine.engine
                    save.DummyNumber = max(1, MainframeBonus(3) - 1)
                    if randomFloat() < AtomCollider("AtomBonuses", 2, 0) / 100:
                        i = Engine.engine
                        save.DummyNumber = round(save.DummyNumber + 1)
                    if index17 < 3:
                        if bun_s_value:
                            if save.DummyNumber == 1:
                                o = Engine.engine
                                save.DummyNumber = round(save.DummyNumber + 2)
                            else:
                                o = Engine.engine
                                save.DummyNumber = round(save.DummyNumber + 3)
                            if index17 == 0:
                                o = Engine.engine
                                save.DummyNumber = round(save.DummyNumber + 1)
                            if MainframeBonus(3) > 0.5:
                                o = Engine.engine
                                save.DummyNumber = round(save.DummyNumber + 1)
                        if Summoning("EventShopOwned", 2, 0) == 1:
                            o = Engine.engine
                            save.DummyNumber = round(save.DummyNumber
                              + min(2, 1 + index17))
                    if randomFloat() < max(0, getbonus2(1, 598, -1)) * getLOG(save.OptionsListAccount[394]) / 100:
                        o = Engine.engine
                        save.DummyNumber = round(save.DummyNumber + 3)
                    o = Engine.engine
                    save.DummyNumber = min(20, save.DummyNumber)
                    save.CauldronInfo[floor(save.DummyNumber4)][floor(save.DummyNumber5)] = floor(save.CauldronInfo[floor(save.DummyNumber4)][floor(save.DummyNumber5)]
                      + save.DummyNumber)
                    save.DummyList.push(
                        1000
                        * save.DummyNumber4
                        + save.DummyNumber5
                    )
                    save.PopupType = 0
                    if save.DummyNumber4 == 0:
                        o = Engine.engine
                        save.DummyText2 = "aUpgradesO" + save.DummyNumber5
                    elif save.DummyNumber4 == 1:
                        o = Engine.engine
                        save.DummyText2 = "aUpgradesG" + save.DummyNumber5
                    elif save.DummyNumber4 == 2:
                        o = Engine.engine
                        save.DummyText2 = "aUpgradesP" + save.DummyNumber5
                    else:
                        o = Engine.engine
                        save.DummyText2 = "aUpgradesY" + save.DummyNumber5
                    o = Engine.engine
                    save.DummyNumber2 = save.DummyNumber
                    createRecycledActor(
                        getActorType(262),
                        Player("actor")[0].getXCenter()
                          - 40 + 38 * ceil(index17 / 2)
                          * pow(-1, index17),
                        Player("actor")[0].getY() - randomInt(50, 60), 0
                    )
        if MainframeBonus(106) > 0.5:
            i = []
            save.DummyList = i
            for index20 in range(floor(min(MainframeBonus(106), 3))):
                save.DummyNumber3 = 999
                for index21 in range(10):
                    save.DummyNumber2 = index21
                    if save.Cooking[index21][0] == 0:
                        break
                    for index22 in range(3):
                        if 1000 * save.DummyNumber2 + (index22 + 6) not in save.DummyList
                            and save.Cooking[floor(save.DummyNumber2)][index22 + 6] >= 1
                            and save.Cooking[floor(save.DummyNumber2)][index22 + 6] <= save.DummyNumber3:
                            save.DummyNumber3 = save.Cooking[floor(save.DummyNumber2)][index22
                              + 6]
                            i = Engine.engine
                            save.DummyNumber4 = save.DummyNumber2
                            save.DummyNumber5 = index22 + 6
                if save.DummyNumber3 < 999:
                    save.DummyNumber = 1
                    save.Cooking[floor(save.DummyNumber4)][floor(save.DummyNumber5)] += save.DummyNumber
                    save.DummyList.push(
                        1000
                        * save.DummyNumber4
                        + save.DummyNumber5
                    )
        for temp in range(4):
            this._DummyRepeatIndex = temp
            save.Tasks[1][temp][8] = 0
            save.Tasks[0][temp][8] = 0
            for index23 in range(4):
                save.DummyNumber = randomInt(0, round(len(CustomLists.TaskDescriptions[floor(this._DummyRepeatIndex)])
                  - 9))
                if save.DummyNumber != save.Tasks[5][floor(this._DummyRepeatIndex)]:
                    save.Tasks[5][floor(this._DummyRepeatIndex)] = save.DummyNumber
                    break
        runLater(50, null) given e:
            this._DailyRepeatINDEX = 0
            while save.TimeAway.ShopRestock <= 0:
                if "g" in str(save.Gaming[6]):
                    save.Gaming[13] += floor((1 + Summoning2("MeritocBonusz", 2, 0) / 100)
                      * (1 + (randomFloat() + save.GamingSprout[32][0] / 100))
                      * (1 + min(1, Holes("GambitBonuses", 10, 0)))
                      * (1 + max(0, min(1, floor(randomFloat() + (GamingStatType("PaletteBonus", 17, 0) + FarmingStuffs("ExoticBonusQTY", 46, 0)) / 100)))))
                if save.OptionsListAccount[44] > 0:
                    save.GemsOwned += 350
                    save.PixelHelperActor[8].ActorEvents_481._GenINFO[26] = save.GemsOwned
                    save.OptionsListAccount[44] = round(save.OptionsListAccount[44] - 1)
                e = save.TimeAway
                i = save.TimeAway.ShopRestock + 86400
                e.ShopRestock = i
                if save.TimeAway.ShopRestock <= -9504000:
                    e = save.TimeAway
                    e.ShopRestock = save.TimeAway.ShopRestock + 8640000
                if save.TimeAway.ShopRestock <= -95040000:
                    save.TimeAway.ShopRestock = 86400
                if "Tutorial" not in getCurrentSceneName():
                    save.OptionsListAccount[33] = 5 + 4 * save.GemItemsPurchased[72]
                    e = save.PlayerDATABASE
                    e = keys(e)
                    r = len(e)
                    s = 0
                    while s < r:
                        i = e[s++]
                        save.PlayerDATABASE[str(i)].PersonalValuesMap.InstaRevives = 1
                        temp = save.PlayerDATABASE[str(i)].PersonalValuesMap
                        temp.MinigamePlays = 5 + 4 * save.GemItemsPurchased[72]
                    if this._DailyRepeatINDEX < 10:
                        e = save.CurrenciesOwned
                        e.WorldTeleports = save.CurrenciesOwned.WorldTeleports + 22
                        if GetBribeBonus("11" = Fake Teleport Tickets) != 0
                            and this._DailyRepeatINDEX < GetBribeBonus("11" = Fake Teleport Tickets):
                            e = save.CurrenciesOwned
                            e.WorldTeleports = save.CurrenciesOwned.WorldTeleports + (
                                2
                                + GetBribeBonus("13" = Counterfeit Telepassports)
                            )
                        e = save.CurrenciesOwned
                        e.WorldTeleports = min(
                            save.CurrenciesOwned.WorldTeleports
                            + 13 * save.GemItemsPurchased[71], 100
                            + 160 * save.GemItemsPurchased[71]
                        )
                    if save.CurrenciesOwned.WorldTeleports == 0:
                        e = save.CurrenciesOwned
                        e.WorldTeleports = max(save.CurrenciesOwned.WorldTeleports, 1)
                    save.GemItemsPurchased[47] = 0
                    save.GemItemsPurchased[48] = 0
                    save.GemItemsPurchased[49] = 0
                    save.GemItemsPurchased[50] = 0
                    save.GemItemsPurchased[54] = 0
                    save.GemItemsPurchased[127] = 0
                    save.GemItemsPurchased[128] = 0
                    save.GemItemsPurchased[132] = 0
                    save.GemItemsPurchased[136] = 0
                    save.GemItemsPurchased[138] = 0
                    save.GemItemsPurchased[140] = 0
                    save.GemItemsPurchased[150] = 0
                    save.GemItemsPurchased[151] = 0
                    save.GemItemsPurchased[13] = 0
                    save.OptionsListAccount[121] = round(save.OptionsListAccount[121]
                      - 1)
                    save.OptionsListAccount[160] += 1
                    if save.OptionsListAccount[161] == 0:
                        save.OptionsListAccount[160] = min(10, save.OptionsListAccount[160])
                    save.OptionsListAccount[170] += 1
                    if save.OptionsListAccount[162] < 0.5:
                        save.OptionsListAccount[170] = min(13, save.OptionsListAccount[170]
                          + 1)
                    save.OptionsListAccount[171] = min(14, save.OptionsListAccount[171]
                      + 1)
                    if this._DailyRepeatINDEX < 5:
                        if save.TowerInfo[0] > 0.5:
                            save.OptionsListAccount[96] += 1
                        if save.OptionsListAccount[85] > 0.5:
                            save.OptionsListAccount[98] += 1
                        save.OptionsListAccount[225] += 1
                        save.OptionsListAccount[226] += 1
                    if this._DailyRepeatINDEX < 100
                        and Gallery("GalleryBonusSystemON", 0, 0) == 1:
                        save.Spelunk[4][5] += Thingies("ReefDayGains", 0, 0)
                    e = save.PersonalValuesMap
                    r = 5 + 4 * save.GemItemsPurchased[72]
                    e.MinigamePlays = r
                    save.PersonalValuesMap.InstaRevives = 1
                    if save.OptionsListAccount[7] == 0:
                        save.OptionsListAccount[7] = 1
                    save.OptionsListAccount[15] += 1
                    save.OptionsListAccount[16] += 1
                    save.OptionsListAccount[31] += 1
                    save.OptionsListAccount[80] += 1
                    save.OptionsListAccount[35] += 1
                    save.OptionsListAccount[56] += 1
                    save.OptionsListAccount[88] = 1
                    save.ShopStock = []
                    i = len(CustomLists.ShopQTY)
                    for r in range(i):
                        save.DummyNumber = r
                        save.DummyList3 = []
                        for index24 in range(len(CustomLists.ShopQTY[floor(save.DummyNumber)])):
                            save.DummyList3.push(round(CustomLists.ShopQTY[floor(save.DummyNumber)][index24]
                              * RunCodeOfTypeXforThingY("ShopQtyBonus", "a")))
                        save.ShopStock.push(save.DummyList3)
                    for i in range(len(CustomLists.AlchemyDescription[5])):
                        if CustomLists.AlchemyDescription[5][i][16] == 1:
                            save.CauldronInfo[10][i] = 0
                    save.CauldronP2W[5][0] = cauldronp2wbonuses("VialAttempts", 0, 0, "0")
                    if save.NPCdialogue.Picnic_Stowaway > 20:
                        save.NPCdialogue.Picnic_Stowaway = 20
                    e = save.PlayerDATABASE
                    e = keys(e)
                    r = len(e)
                    i = 0
                    while i < r:
                        s = e[i++]
                        if save.PlayerDATABASE[str(s)].NPCdialogue.Picnic_Stowaway > 20:
                            save.PlayerDATABASE[str(s)].NPCdialogue.Picnic_Stowaway = 20
                    for i in range((len(save.DialogueDefGET.Picnic_Stowaway[1]) - 20)):
                        save.DummyText3 = str(RemoveQuestFromHelper(str((i + 20)), "Picnic_Stowaway"))
                        resetQuest("Picnic_Stowaway", i + 20)
                    save.OptionsListAccount[77] = max(0, save.OptionsListAccount[77]
                      - 1)
                    save.NPCdialogue.Coastiolyte = 0
                    e = save.PlayerDATABASE
                    e = keys(e)
                    r = len(e)
                    i = 0
                    while i < r:
                        s = e[i++]
                        save.PlayerDATABASE[str(s)].NPCdialogue.Coastiolyte = 0
                        resetQuest("Coastiolyte", 0)
                        resetQuest("Coastiolyte", 1)
                        resetQuest("Coastiolyte", 2)
                        resetQuest("Coastiolyte", 3)
                        resetQuest("Coastiolyte", 4)
                        resetQuest("Coastiolyte", 5)
                        resetQuest("Coastiolyte", 6)
                        resetQuest("Coastiolyte", 7)
                        resetQuest("Coastiolyte", 8)
                    save.OptionsListAccount[29] = 0
                    save.OptionsListAccount[67] = 0
                    save.OptionsListAccount[190] = 0
                this._DailyRepeatINDEX += 1
                save.OptionsListAccount[39] = round(save.OptionsListAccount[39] - 1)
            save.GuildTasks[2][0] = 1
            save.GuildTasks[3][0] = 2
            save.GuildTasks[6][0] = 3
            save.GuildTasks[7][0] = 4
            save.GuildTasks[8][0] = 5
            e = 0
            while e < 5:
                r = e
                e += 1
                if r >= 3:
                    if r == 3:
                        save.DummyNumber2 = save.GuildTasks[4][0]
                        s = Engine.engine
                        save.DummyNumber = randomInt(6, 15)
                        while save.DummyNumber == save.GuildTasks[5][0]
                            or save.DummyNumber == save.DummyNumber2:
                            s = Engine.engine
                            save.DummyNumber = randomInt(6, 15)
                    else:
                        save.DummyNumber = randomInt(6, 15)
                        while save.DummyNumber == save.GuildTasks[5][0]
                            or save.DummyNumber == save.GuildTasks[4][0]
                            or save.DummyNumber == save.DummyNumber2:
                            s = Engine.engine
                            save.DummyNumber = randomInt(6, 15)
                    save.GuildTasks[r + 1][0] = save.DummyNumber
                save.GuildTasks[r + 1][1] = 0
                save.GuildTasks[r + 1][2] = 0
            if save.Lv0[0] > 10 and not (save.ServerGemsReceived > 3999):
                save.OptionsListAccount[60] = "non"
                save.OptionsListAccount[46] = 1
            if save.OptionsListAccount[39] < 0:
                if save.ServerGemsReceived <= 3999:
                    save.OptionsListAccount[60] = "non"
                    save.OptionsListAccount[46] = 1
                save.OptionsListAccount[168] = 0
                save.OptionsListAccount[181] = 0
                save.OptionsListAccount[182] = 0
                e = 0
                save.OptionsListAccount[216] = 0
                while e < 10:
                    e += 1
                    save.DummyNumber = randomInt(0, 21)
                    if save.DummyNumber != save.OptionsListAccount[183]:
                        save.OptionsListAccount[183] = save.DummyNumber
                        break
                save.OptionsListAccount[595] = round(save.OptionsListAccount[595]
                  + ResearchStuff("Grid_Bonus", 126, 1))
                save.Divinity[38] = 2
                save.OptionsListAccount[105] = max(RoyalG("ArmoryUpgBonus", 81, 0), 0)
                save.OptionsListAccount[113] = 0
                save.OptionsListAccount[115] = 0
                save.OptionsListAccount[244] = 0
                save.OptionsListAccount[307] = 0
                save.OptionsListAccount[417] = 0
                if save.OptionsListAccount[76] < 1:
                    save.OptionsListAccount[76] = 1
                save.OptionsListAccount[76] += (12 + 3 * save.GemItemsPurchased[84])
                if -1 * save.OptionsListAccount[39] > 6.9:
                    save.OptionsListAccount[76] += (8 + 2 * save.GemItemsPurchased[84])
                        * min(2, ceil(-1 * save.OptionsListAccount[39] / 7))
                save.OptionsListAccount[93] = 1
                while save.OptionsListAccount[39] < 0:
                    save.OptionsListAccount[39] += 7
                e = 0
                while e < 4:
                    r = e
                    e += 1
                    if r >= 3:
                        s = randomInt(21, 24)
                        save.DummyNumber = s
                        while save.DummyNumber == save.GuildTasks[9][0]:
                            s = Engine.engine
                            save.DummyNumber = randomInt(21, 24)
                        save.GuildTasks[r + 6][0] = save.DummyNumber
                    save.GuildTasks[r + 6][1] = 0
                    save.GuildTasks[r + 6][2] = 0
                save.DummyNumber = 0
                save.DummyNumber = floor(GuildBonuses(0 = Guild Gifts) / 100)
                if (GuildBonuses(0 = Guild Gifts) - 100 * floor(GuildBonuses(0 = Guild Gifts) / 100)) / 100 > randomFloat():
                    save.DummyNumber += 1
                save.OptionsListAccount[41] = 2 + save.DummyNumber
                save.GemItemsPurchased[73] = 0
                save.GemItemsPurchased[74] = 0
                save.GemItemsPurchased[76] = 0
                save.GemItemsPurchased[121] = 0
                save.GemItemsPurchased[122] = 0
                save.GemItemsPurchased[134] = 0
                save.OptionsListAccount[57] = 0
            save.MonsterRespawnTime[149] = 2
            for r in range(30): # walks save.MonsterRespawnTime[468..497]
                save.MonsterRespawnTime[468 + r] = 2
        if "Tutorial" not in getCurrentSceneName():
            save.TimeAway.PostOfficeRefresh = 86400
            for index25 in range(len(save.PostOfficeInfo[0])):
                if save.PostOfficeInfo[0][index25][2] == 1:
                    OfficeboxOrders("Change", index25)
                    Sailing("ArtifactBonus", 19, 0)
                elif save.PostOfficeInfo[1][index25][2] > 0:
                    save.PostOfficeInfo[1][index25][2] = round(save.PostOfficeInfo[1][index25][2]
                      - 1)
                else:
                    if save.PostOfficeInfo[1][index25][1] <= 0:
                        save.PostOfficeInfo[1][index25][1] -= 1
                    else:
                        save.PostOfficeInfo[1][index25][1] = 0
                    save.PostOfficeInfo[2][index25][0] = 0
            save.PixelHelperActor[5].ActorEvents_232._GenINFO[10] = 1
    if save.NPCdialogue.Scripticus == 17:
        UnlockHint(0, 3)
    if save.NPCdialogue.Scripticus == 23:
        UnlockHint(0, 15)
    1second()
```

**Uses:** `1second`, `AchieveStatus`, `ActionBlock`, `AnvilProduceStats`, `ArbitraryCode`, `ArcaneType`, `AtomCollider`, `CheckQuests`, `CloudSAVE`, `CompLV2`, `Companions`, `CookingR`, `Divinity`, `Dreamstuff`, `Dungon`, `FarmingStuffs`, `Gallery`, `GamingStatType`, `GetBribeBonus`, `GuildBonuses`, `Holes`, `JellyOperation`, `MainframeBonus`, `Minehead`, `Ninja`, `OfficeboxOrders`, `Player`, `PlayerMPmax`, `RemoveQuestFromHelper`, `ResearchStuff`, `RiftStuff`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Sailing`, `SaveGamee`, `SkillStats`, `Spelunk`, `StampDetails`, `Summoning`, `Summoning2`, `SushiStuff`, `TaskProgress`, `Thingies`, `UnlockHint`, `Windwalker`, `WorkbenchStuff`, `cauldronp2wbonuses`, `contributeGP`, `getLOG`, `getXCenter`, `getY`, `getbonus2`, `indexOf`, `push`, `resetQuest`, `shout`  
**Reads:** `Atoms`, `AttackCooldowns`, `AttackSelected`, `BundlesReceived`, `Captains`, `CauldronInfo`, `CauldronP2W`, `ChestOrder`, `ChestQuantity`, `CloudSaveCD`, `CloudsaveTimer`, `CogOrder`, `CookMaster`, `Cooking`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `DNSM`, `DialogueDefGET`, `Divinity`, `DummyList`, `DummyList3`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `DummyText2`, `DummyText3`, `FarmUpg`, `ForgeItemOrder`, `ForgeItemQuantity`, `Gaming`, `GamingSprout`, `GemItemsPurchased`, `GemsOwned`, `GetPlayersUsernames`, `GuildTasks`, `Holes`, `Lab`, `Lv0`, `Meals`, `MenuType`, `MenuType2`, `MonsterRespawnTime`, `NONdummies`, `NPCdialogue`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PersonalValuesMap`, `Pets`, `PixelHelperActor`, `PlayerDATABASE`, `PlayerMP`, `PlayerStuff`, `PopupType`, `PostOfficeInfo`, `QuestComplete`, `QuestStatus`, `Research`, `Ribbon`, `Rift`, `Sailing`, `SceneEvents_n`, `ServerGemsReceived`, `ShopStock`, `Spelunk`, `StampLevel`, `StampLevelMAX`, `Summon`, `Tasks`, `TimeAway`, `TowerInfo`  

### _event_Every5secs

**Inputs:** `e`

**Tables:** `TalentIconNames[*]`

```python
if this.wrapper.enabled:
    i = TalentCalc(0 = HEALTH BOOSTER)
    save.DummyNumber3 = i
    if save.Tasks[5][0] == 18 and "Blank" != save.EquipmentOrder[0][8]:
        TaskProgress(0, 8, "total", 1)
    if "Tutorial" not in getCurrentSceneName():
        5sec()
    if save.Tasks[5][0] == 23:
        for index in range(16):
            if "IronBar" == save.ForgeItemOrder[2 + 3 * index]:
                TaskProgress(
                    0, 8, "total",
                    save.ForgeItemQuantity[2 + 3 * index]
                )
                break
    this._playerMPmaxLocal = PlayerMPmax()
    for n in range(16): # walks save.ForgeItemQuantity[0..15]
        if save.ForgeItemQuantity[n] % 1 != 0:
            save.ForgeItemQuantity[n] = round(save.ForgeItemQuantity[n])
    save.NONdummies[3] = 0
    e = save.AttackCooldowns
    e = keys(e)
    n = len(e)
    s = 0
    while s < n:
        r = e[s++]
        if save.AttackCooldowns[str(r)] > 0:
            t = save.AttackMoveGET
            i = str(CustomLists.TalentIconNames[floor(r)])
            if i in save.AttackMoveGET:
                t = save.AttackCooldowns[str(r)]
                i = save.AttackMoveGET
                if t > 4 * i[str(CustomLists.TalentIconNames[floor(r)])].cooldown:
                    t = save.AttackCooldowns
                    i = save.AttackMoveGET
                    i = ceil(
                        i[str(CustomLists.TalentIconNames[floor(r)])].cooldown
                        / ArbitraryCode("AtkCooldownDEC")
                    )
                    t[str(r)] = i
            else:
                t = save.AttackCooldowns
                r = str(r)
                if r in save.AttackCooldowns:
                    deletet[r]
    if save.OptionsListAccount[41] > 0
        and "Tutorial" not in getCurrentSceneName()
        and "" != save.OptionsListAccount[37]
        and ("Blank" in save.ChestOrder or "Quest38" in save.ChestOrder):
        save.DummyText2 = "YESputInChest8910"
        save.DummyText = str(GiveItem("Quest38", save.OptionsListAccount[41]))
        save.OptionsListAccount[41] = 0
    if "Epic_Gamer" != save.UserInfo[0]:
        getCurrentSceneName().indexOf("Tutorial")
    if FirebaseStorage.getServerVarLoad("abc") == 145
        and (Companions(335) != 0 or save.BundlesReceived.bun_p == 1 and FirebaseStorage.getLoad("bun_p") == -1 and save.BundlesReceived.bun_u == 1 and FirebaseStorage.getLoad("bun_u") == -1):
        FirebaseStorage.requestLoot("yes")
        t = GameModel.get().scenes[10].getID()
        s = 0
        n = 0
        e = 0
        if null == n:
            n = 0
        if null == e:
            e = 0
        r = createFadeOut(0.5, e << 16 | n << 8 | s)
        s = 0
        n = 0
        e = 0
        if null == n:
            n = 0
        if null == e:
            e = 0
        switchScene(
            t, r,
            createFadeIn(0.5, e << 16 | n << 8 | s)
        )
    if save.QuestComplete.Cactolyte1 == 0:
        save.QuestStatus.Cactolyte1[0] = save.Lv0[1]
        save.QuestStatus.Cactolyte1[1] = save.Lv0[2]
        save.QuestStatus.Cactolyte1[2] = save.Lv0[3]
    elif save.QuestComplete.Cactolyte2 == 0:
        save.QuestStatus.Cactolyte2[0] = save.Lv0[4]
        save.QuestStatus.Cactolyte2[1] = save.Lv0[5]
        save.QuestStatus.Cactolyte2[2] = save.Lv0[6]
```

**Uses:** `5sec`, `ArbitraryCode`, `Companions`, `GiveItem`, `PlayerMPmax`, `TalentCalc`, `TaskProgress`, `getID`, `indexOf`  
**Reads:** `AttackCooldowns`, `AttackMoveGET`, `BundlesReceived`, `ChestOrder`, `CustomLists`, `DummyNumber3`, `DummyText`, `DummyText2`, `EquipmentOrder`, `ForgeItemOrder`, `ForgeItemQuantity`, `Lv0`, `NONdummies`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Tasks`, `UserInfo`  

### _event_KeyboardMovement

**Inputs:** `e`

**Tables:** `SceneTransitions[*]`, `SceneTransitions[*][*][0]`

```python
if this.wrapper.enabled
    and save.PixelHelperActor[20].ActorEvents_93._TextMode == 0
    and "JungleGAME" != getCurrentSceneName()
    and "TutorialC" != getCurrentSceneName()
    and "TutorialD" != getCurrentSceneName():
    if e.keyCode == 37 or e.keyCode == save.OptionsListAccount[142]:
        this._GenInfoALL[17] = 1
        this._MVMT = -1
    elif not (e.keyCode != 39 and e.keyCode != save.OptionsListAccount[143]):
        this._MVMT = 1
        this._GenInfoALL[18] = 1
    if not (e.keyCode != 40 and e.keyCode != save.OptionsListAccount[141]):
        this._MVMT = 2
    if e.keyCode == 38 or e.keyCode == save.OptionsListAccount[140]:
        if save.BlockMovement == 0:
            t = 0
            i = len(CustomLists.SceneTransitions[floor(save.CurrentMap)])
            while t < i:
                s = t++
                if not (Windwalker("CanWeEnterPortal", save.CurrentMap, s - 1) != 1
                    and s != 0
                    or save.CurrentMap == 64
                    and s > 1
                    or s == 1
                    and save.CurrentMap == 0
                    and save.KillsLeft2Advance[0][0] > 0):
                    save.DummyNumber = s
                    r = save.NodeX[floor(CustomLists.SceneTransitions[floor(save.CurrentMap)][s][0])]
                    temp = save.OtherPlayers
                    if DistanceEqn(r, 0, temp[str(save.UserInfo[0])].getXCenter(), 0) < 50:
                        r = save.NodeY[floor(CustomLists.SceneTransitions[floor(save.CurrentMap)][s][0])]
                        temp = save.NodeY
                        if DistanceEqn(0, r, 0, temp[floor(save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)]) < 25
                            and (save.QuestComplete.Lafu_Shi6 == 1 or save.CurrentMap != 250):
                            save.DummyNumber2 = 1
                            r = CustomMaps.MapMulticharReq
                            temp = str(save.CurrentMap)
                            if temp in CustomMaps.MapMulticharReq:
                                if s == 1:
                                    r = Summoning(
                                        "RegionLockMulticharProg",
                                        save.CurrentMap, 0
                                    )
                                    temp = CustomMaps.MapMulticharReq
                                    r = not (r >= temp[str(save.CurrentMap)])
                                else:
                                    r = false
                                if r:
                                    save.DummyNumber2 = 0
                            if save.DummyNumber2 == 1:
                                this._MVMT = 0
                                t = save.PlayerMoveMaps[0]
                                t[str(save.UserInfo[0])] = 5
                                t = save.PlayerMoveMaps[1]
                                t[str(save.UserInfo[0])] = 0
                                t = save.PlayerMoveMaps[2]
                                i = str(save.UserInfo[0])
                                t[i] = CustomLists.SceneTransitions[floor(save.CurrentMap)][s][0]
                                save.BlockMovement = 0.5
                                break
        if save.BlockMovement == 0:
            this._MVMT = 4
    if save.PixelHelperActor[3].ActorEvents_201._GenINFO[69] >= 0:
        save.OptionsListAccount[floor(140
          + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = e.keyCode
        if e.keyCode == 13:
            save.OptionsListAccount[floor(146
              + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = "ENTER"
        elif e.keyCode == 8:
            save.OptionsListAccount[floor(146
              + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = "BKSP"
        elif e.keyCode == 46:
            save.OptionsListAccount[floor(146
              + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = "DELETE"
        elif e.keyCode == 16:
            save.OptionsListAccount[floor(146
              + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = "SHIFT"
        elif e.keyCode == 17:
            save.OptionsListAccount[floor(146
              + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = "CTRL"
        else:
            temp = save.MiscText
            if charFromCharCode(e.charCode) in save.MiscText:
                save.OptionsListAccount[floor(146
                  + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = charFromCharCode(e.charCode)
            else:
                save.OptionsListAccount[floor(146
                  + save.PixelHelperActor[3].ActorEvents_201._GenINFO[69])] = "???"
        save.PixelHelperActor[3].ActorEvents_201._GenINFO[69] = -1
```

**Uses:** `DistanceEqn`, `Summoning`, `Windwalker`, `getXCenter`  
**Reads:** `BlockMovement`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber2`, `KillsLeft2Advance`, `MiscText`, `NodeX`, `NodeY`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerMoveMaps`, `QuestComplete`, `UserInfo`  

### _event_KeyboardMovement2

**Inputs:** `e`

**Tables:** `SceneNPCnodes[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
SceneNPCnodes_entry = CustomLists.SceneNPCnodes[floor(save.CurrentMap)]
if this.wrapper.enabled
    and this._MVMT != 0
    and save.BlockMovement == 0
    and MiningChance() == 0
    and MovementBlocker() == 1:
    if save.OptionsList[18] == 0 and isTransitioning() == 0:
        if save.CurrentMap == 37:
            t = save.OtherPlayers
            s = t[UserInfo_entry].getY() > 550
        else:
            s = false
        if not s:
            t = save.PlayerMoveMaps[0]
            if t[UserInfo_entry] != 0:
                t = save.PlayerMoveMaps[0]
                if t[UserInfo_entry] != 1:
                    t = save.PlayerMoveMaps[0]
                    if t[UserInfo_entry] != 2:
                        t = save.PlayerMoveMaps[0]
                        s = t[UserInfo_entry] == 5
                    else:
                        s = true
                else:
                    s = true
            else:
                s = true
            if s and save.BlockMovement == 0:
                save.DummyText = "Unfound"
                for index in range(len(save.NodeNeighborType)):
                    if "Found" != save.DummyText:
                        save.DummyNumber = index
                        if 1 in save.NodeNeighborType[floor(save.DummyNumber)]:
                            for index2 in range(len(save.NodeNeighborType[floor(save.DummyNumber)])):
                                if save.NodeNeighborType[floor(save.DummyNumber)][index2] == 1:
                                    t = save.OtherPlayers
                                    if abs(t[UserInfo_entry].getXCenter() - save.NodeNeighborConnectorX[floor(save.DummyNumber)][index2]) < 60:
                                        if abs(save.OtherPlayers[UserInfo_entry].getYCenter() - min(save.NodeY[floor(save.NodeNeighbors[floor(save.DummyNumber)][index2])], save.NodeY[floor(save.DummyNumber)])) < 50
                                            and this._MVMT == 2:
                                            s = true
                                        else:
                                            s = abs(
                                                save.OtherPlayers[UserInfo_entry].getYCenter()
                                                - max(
                                                    save.NodeY[floor(save.NodeNeighbors[floor(save.DummyNumber)][index2])],
                                                    save.NodeY[floor(save.DummyNumber)]
                                                )
                                            ) < 50 and this._MVMT == 4
                                        if s:
                                            save.DummyNumber2 = save.NodeNeighbors[floor(save.DummyNumber)][index2]
                                            if save.NodeY[floor(save.DummyNumber2)] < save.NodeY[floor(save.DummyNumber)]:
                                                save.DummyNumber3 = save.DummyNumber2
                                                save.DummyNumber4 = save.DummyNumber
                                            else:
                                                save.DummyNumber3 = save.DummyNumber
                                                save.DummyNumber4 = save.DummyNumber2
                                            v = save.OtherPlayers
                                            if v[UserInfo_entry].getY() < save.NodeY[floor(save.DummyNumber3)] - 38:
                                                O = save.PlayerMoveMaps[2]
                                                O[UserInfo_entry] = save.DummyNumber4
                                            else:
                                                U = save.PlayerMoveMaps[2]
                                                U[UserInfo_entry] = save.DummyNumber3
                                            save.PlayerMoveMaps[0][UserInfo_entry] = 5
                                            save.PlayerMoveMaps[1][UserInfo_entry] = 0
                                            Z = save.CurrentMap < 20
                                                or save.CurrentMap > 23
                                            if save.PlayerAutoMoveTOGGLE == 0:
                                                H = save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode
                                                Q = save.PlayerMoveMaps[2]
                                                if H != Q[UserInfo_entry]:
                                                    save.OtherPlayers[UserInfo_entry].ActorEvents_20._TargetEnemy = null
                                                    save.PixelHelperActor[10].ActorEvents_112._HiddenStatus = 1.5
                                                    save.PixelHelperActor[10].disableActorDrawing()
                                                    $ = save.OtherPlayers
                                                    te = $[UserInfo_entry]
                                                    te.ActorEvents_20._MouseClickX = save.NodeNeighborConnectorX[floor(save.DummyNumber)][index2]
                                                    save.PixelHelperActor[11].ActorEvents_112._Xcoord = round((save.NodeNeighborConnectorX[floor(save.DummyNumber)][index2]
                                                      - 18))
                                            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[47] = 1
                                            runLater(50, null):
                                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[47] = 0
                                            save.DummyText = "Found"
                                            save.BlockMovement = 0.5
                                            this._MVMT = 0
                                            break
            r = 0
            while r < floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes") + 10):
                o = r
                r += 1
                if o < getValueForScene(save.SceneEvents_n, "_NumberOfNodes")
                    or o in getValueForScene(save.SceneEvents_n, "_IdlePlatforms"):
                    if this._MVMT == -1 or this._MVMT == 1:
                        t = save.OtherPlayers
                        if t[UserInfo_entry].ActorEvents_20._PlayerNode == o:
                            if save.OtherPlayers[UserInfo_entry].getXCenter() + 35 * this._MVMT > save.NodeX[o]:
                                s = save.OtherPlayers[UserInfo_entry].getXCenter() + 35
                                    * this._MVMT < save.NodeLength[o]
                            else:
                                s = false
                        else:
                            s = false
                    else:
                        s = false
                    if s:
                        v = save.PlayerMoveMaps[0]
                        if v[UserInfo_entry] != 0:
                            O = save.PlayerMoveMaps[0]
                            if O[UserInfo_entry] != 1:
                                U = save.PlayerMoveMaps[0]
                                if U[UserInfo_entry] != 2:
                                    Z = save.PlayerMoveMaps[0][UserInfo_entry] == 5
                                else:
                                    Z = true
                            else:
                                Z = true
                        else:
                            Z = true
                        if Z:
                            save.PlayerMoveMaps[1][UserInfo_entry] = 0
                            if save.PlayerAutoMoveTOGGLE == 0:
                                save.OtherPlayers[UserInfo_entry].ActorEvents_20._TargetEnemy = null
                                save.PixelHelperActor[10].ActorEvents_112._HiddenStatus = 1
                                save.PixelHelperActor[10].disableActorDrawing()
                                Q = save.OtherPlayers
                                H = Q[UserInfo_entry]
                                te = max(
                                    save.OtherPlayers[UserInfo_entry].getXCenter() + 50
                                    * (PlayerSpeedBonus() - 0.1) * this._MVMT,
                                    save.NodeX[o]
                                )
                                H.ActorEvents_20._MouseClickX = min(te, save.NodeLength[o])
                                $ = save.OtherPlayers
                                ne = min(
                                    max(
                                        $[UserInfo_entry].getXCenter() + 50
                                        * (PlayerSpeedBonus() - 0.1) * this._MVMT - 18,
                                        save.NodeX[o]
                                    ),
                                    save.NodeLength[o]
                                )
                                save.PixelHelperActor[11].ActorEvents_112._Xcoord = round(ne)
                                save.PixelHelperActor[11].ActorEvents_112._HiddenStatus = 1.5
                            if save.PlayerMoveMaps[0][UserInfo_entry] != 2
                                or save.PlayerAutoMoveTOGGLE == 0:
                                save.PlayerMoveMaps[0][UserInfo_entry] = 1
                                save.PlayerMoveMaps[2][UserInfo_entry] = o
                                if save.PlayerMoveMaps[1][UserInfo_entry] != 2:
                                    le = save.PlayerMoveMaps[1][UserInfo_entry] == 0
                                else:
                                    le = true
                                if le:
                                    de[be].ActorEvents_20._MouseClickX = min(max(save.OtherPlayers[UserInfo_entry].getXCenter()
                                      + 50 * (PlayerSpeedBonus() - 0.1)
                                      * this._MVMT, save.NodeX[o]), save.NodeLength[o])
                                if save.CurrentMap >= 20:
                                    save.CurrentMap
                            break
                    else:
                        if save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode != o:
                            if save.OtherPlayers[UserInfo_entry].getXCenter() > save.NodeX[o] + -70:
                                Me = save.OtherPlayers[UserInfo_entry].getXCenter() < 70
                                  + save.NodeLength[o]
                            else:
                                Me = false
                            if Me or str(o) in SceneNPCnodes_entry:
                                if abs(save.OtherPlayers[UserInfo_entry].getYCenter() + 30 - save.NodeY[o]) < 75:
                                    if this._MVMT == -1:
                                        if str(save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode) in SceneNPCnodes_entry:
                                            Ee = true
                                        elif save.OtherPlayers[UserInfo_entry].getXCenter() > save.NodeX[o] + (save.NodeLength[o] - save.NodeX[o]) / 2:
                                            Ee = abs(
                                                xe[Pe].getXCenter()
                                                - save.NodeX[floor(save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode)]
                                            ) < 40
                                        else:
                                            Ee = false
                                    else:
                                        Ee = false
                                    if Ee:
                                        ze = true
                                    elif this._MVMT == 1:
                                        if str(save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode) in SceneNPCnodes_entry:
                                            ze = true
                                        elif save.OtherPlayers[UserInfo_entry].getXCenter() < save.NodeX[o] + (save.NodeLength[o] - save.NodeX[o]) / 2:
                                            ze = abs(
                                                Ke[Je].getXCenter()
                                                - save.NodeLength[floor(save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode)]
                                            ) < 55
                                        else:
                                            ze = false
                                    else:
                                        ze = false
                                    if ze:
                                        tt = true
                                    else:
                                        if this._MVMT == 2:
                                            at = save.OtherPlayers[UserInfo_entry].getYCenter()
                                              + 30 < save.NodeY[o]
                                        else:
                                            at = false
                                        if at:
                                            tt = true
                                        elif this._MVMT == 4:
                                            tt = save.OtherPlayers[UserInfo_entry].getYCenter()
                                              + 30 > save.NodeY[o]
                                        else:
                                            tt = false
                                else:
                                    tt = false
                            else:
                                tt = false
                        else:
                            tt = false
                        if tt:
                            if save.PlayerMoveMaps[0][UserInfo_entry] != 0:
                                if save.PlayerMoveMaps[0][UserInfo_entry] != 1:
                                    if save.PlayerMoveMaps[0][UserInfo_entry] != 2:
                                        dt = save.PlayerMoveMaps[0][UserInfo_entry] == 5
                                    else:
                                        dt = true
                                else:
                                    dt = true
                            else:
                                dt = true
                            if dt:
                                save.PlayerMoveMaps[1][UserInfo_entry] = 0
                                if save.PlayerAutoMoveTOGGLE == 0:
                                    save.OtherPlayers[UserInfo_entry].ActorEvents_20._TargetEnemy = null
                                    save.PixelHelperActor[10].ActorEvents_112._HiddenStatus = 1
                                    save.PixelHelperActor[10].disableActorDrawing()
                                    if this._MVMT == -1 or this._MVMT == 1:
                                        yt[At].ActorEvents_20._MouseClickX = It[Ft].getXCenter()
                                          + (50 * (PlayerSpeedBonus() - 0.1) * this._MVMT)
                                        save.PixelHelperActor[11].ActorEvents_112._Xcoord = round((save.OtherPlayers[UserInfo_entry].getXCenter()
                                          + 50 * (PlayerSpeedBonus() - 0.1)
                                          * this._MVMT - 18))
                                    else:
                                        vt[Lt].ActorEvents_20._MouseClickX = kt[Et].getXCenter()
                                          + (50 * (PlayerSpeedBonus() - 0.1) * this._MVMT)
                                        save.PixelHelperActor[11].ActorEvents_112._Xcoord = round((save.OtherPlayers[UserInfo_entry].getXCenter()
                                          + 50 * (PlayerSpeedBonus() - 0.1)
                                          * this._MVMT - 18))
                                    save.PixelHelperActor[11].ActorEvents_112._HiddenStatus = 1.5
                                if save.OtherPlayers[UserInfo_entry].ActorEvents_20._PlayerNode != o:
                                    Wt[zt].ActorEvents_20._MouseClickX = Yt[Xt].getXCenter()
                                      + (30 * (PlayerSpeedBonus() - 0.1) * this._MVMT)
                                    save.PlayerMoveMaps[0][UserInfo_entry] = 5
                                    save.PlayerMoveMaps[2][UserInfo_entry] = o
                                    if save.CurrentMap >= 20:
                                        save.CurrentMap
                                if not (this._MVMT != 2 and this._MVMT != 4):
                                    this._MVMT = 0
                                break
    t = save.OtherPlayers
    s = t[UserInfo_entry]
    t = save.OtherPlayers
    Z = t[UserInfo_entry].ActorEvents_20._MouseClickX
    H = save.NodeX
    t = save.OtherPlayers
    te = max(Z, H[floor(t[UserInfo_entry].ActorEvents_20._PlayerNode)])
    Z = save.NodeLength
    t = save.OtherPlayers
    H = Z[floor(t[UserInfo_entry].ActorEvents_20._PlayerNode)]
    s.ActorEvents_20._MouseClickX = min(te, H)
    save.OptionsList[7] = 0
```

**Uses:** `MiningChance`, `MovementBlocker`, `PlayerSpeedBonus`, `disableActorDrawing`, `getXCenter`, `getY`, `getYCenter`  
**Reads:** `BlockMovement`, `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyText`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`  

### _event_MultiplayerCheck

**Inputs:** `e`

**Tables:** `GuildIcons`, `GuildIcons[*][2]`

```python
if this.wrapper.enabled:
    if save.CurrentMap < 20 or save.CurrentMap > 23:
        if save.CurrentMap != 69 and save.CurrentMap != 37:
            t = CustomMaps.NonAFKscreens
            s = str(save.CurrentMap) not in CustomMaps.NonAFKscreens
                or Dungon() != -1
        else:
            s = true
    else:
        s = false
    if s:
        this._DummyList2 = FirebaseStorage.getDelta()
        r = 0
        temp = this._DummyList2
        while r < len(temp):
            o = temp[r]
            r += 1
            if "JOIN" == o[0]:
                save.DummyList = o
                if (len(save.OtherPlayers) < 19 or Dungon() == 0 and len(save.OtherPlayers) < 30 or len(save.OtherPlayers) < 29 and (save.CurrentMap == 0 or save.CurrentMap == 1 or save.CurrentMap == 2) or save.CurrentMap == 8 or "Lava_Flame2" == save.DummyList[1])
                    and (not (Dungon() > 0) or save.DummyList[1] in save.PixelHelperActor[21].ActorEvents_510._GenINFO[57]):
                    if "Lava_Flame2" == save.DummyList[1]:
                        steamachieve(41, 1)
                    save.DummyNumber = ArbitraryCode("AddNewPlayer")
            elif "CHANGE" == o[0]:
                save.DummyList = o
                save.DummyNumber = ArbitraryCode("ChangeExistingPlayer")
            elif "REMOVE" == o[0]:
                save.DummyList = o
                save.DummyNumber = ArbitraryCode("RemoveExistingPlayer")
        this._DummyList2 = FirebaseStorage.getEvents()
        s = len(this._DummyList2) != 0
        r = 0
        temp = this._DummyList2
        while r < len(temp):
            o = temp[r]
            r += 1
            if "CHAT" == o[0]:
                if this._BlockMessages == 0:
                    save.DummyList = o
                    if save.DummyList[1] not in save.GetPlayersUsernames:
                        save.DummyNumber = ArbitraryCode("AddChatMessage")
            elif "FRIEND_BONUS" == o[0]:
                save.DummyList = o
                if len(str(save.OptionsListAccount[477]).split(";")) < 10:
                    if "0" == str(save.OptionsListAccount[477]):
                        save.OptionsListAccount[477] = ""
                    if "" != save.OptionsListAccount[477]:
                        save.OptionsListAccount[477] += ";"
                    save.OptionsListAccount[477] += (str(save.DummyList[2]).split(",")[0]
                      + ("," + str(save.DummyList[2]).split(",")[1]
                      + "," + save.DummyList[3]))
            elif "SERVER_MESSAGE" == o[0]:
                FriendsListREALz("Server", "SERVER", str(o[1]))
            elif "GUILD_CHAT" == o[0]:
                save.DummyList = o
                save.DummyList2 = FirebaseStorage.getFromGuild(str(save.DummyList[1]))
                if null != save.DummyList2 and len(save.DummyList2) != 0:
                    FriendsListREALz(
                        "Guild",
                        str(save.DummyList2[0]), str(o[2])
                    )
            elif "SERVER_CODE" == o[0]:
                if "DUP_LOG" == o[1]:
                    save.DummyText = str(add_new_player_to_database(str(save.UserInfo[0])))
                    s = GameModel.get().scenes[10].getID()
                    y = 0
                    G = 0
                    I = 0
                    if null == I:
                        I = 0
                    if null == G:
                        G = 0
                    if null == y:
                        y = 0
                    f = 0
                    T = 0
                    M = 0
                    if null == M:
                        M = 0
                    if null == T:
                        T = 0
                    if null == f:
                        f = 0
                    switchScene(
                        s,
                        createFadeOut(0.5, y << 16 | G << 8 | I),
                        createFadeIn(0.2, f << 16 | T << 8 | M)
                    )
                elif "SERVER_GEM_TOTAL" == o[1]:
                    save.GemsOwned = round(
                        save.GemsOwned
                        + max(o[2] - save.ServerGemsReceived, 0)
                    )
                    save.PixelHelperActor[8].ActorEvents_481._GenINFO[26] = save.GemsOwned
                    if round(max(o[2] - save.ServerGemsReceived, 0)) == 6501:
                        save.OptionsListAccount[608] = round(save.OptionsListAccount[608]
                          + 1)
                    save.ServerGemsReceived = max(save.ServerGemsReceived, o[2])
                elif "SERVER_ITEM_BUNDLE" == o[1]:
                    if "bun_a" == o[2]:
                        if save.BundlesReceived.bun_a != 1
                            and "Blank" in save.InventoryOrder:
                            GiveItem(
                                "Trophy8", 1,
                                new StringMap()
                            )
                            GiveItem(
                                "Timecandy3", 7,
                                new StringMap()
                            )
                            save.BundlesReceived.bun_a = 1
                    elif "bun_b" == o[2]:
                        if save.BundlesReceived.bun_b != 1:
                            save.DummyNumber5 = 0
                            for index in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index]
                                    and save.ItemQuantity[index] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 3:
                                GiveItem(
                                    "EquipmentHats45", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "CardPack1", 4,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Timecandy4", 4,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_b = 1
                    elif "bun_c" == o[2]:
                        if save.BundlesReceived.bun_c != 1:
                            save.DummyNumber5 = 0
                            for index2 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index2]
                                    and save.ItemQuantity[index2] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                save.OptionsListAccount[45] = 259201
                                if save.OptionsListAccount[44] < 0:
                                    save.OptionsListAccount[44] = 0
                                save.OptionsListAccount[44] += 4
                                GiveItem(
                                    "CardPack1", 4,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_c = 1
                    elif "bun_d" == o[2]:
                        if save.BundlesReceived.bun_d != 1:
                            save.DummyNumber5 = 0
                            for index3 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index3]
                                    and save.ItemQuantity[index3] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 4:
                                GiveItem(
                                    "EquipmentHats57", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Timecandy2", 5,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Timecandy3", 2,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Timecandy5", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_d = 1
                    elif "bun_e" == o[2]:
                        if save.BundlesReceived.bun_e != 1:
                            q = 0
                            save.DummyNumber5 = 0
                            while q < floor(save.InventorySlotsOwned):
                                $ = q++
                                if "Blank" == save.InventoryOrder[$]
                                    and save.ItemQuantity[$] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 3:
                                GiveItem(
                                    "EquipmentHats62", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "CardPack3", 3,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Timecandy5", 4,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_e = 1
                    elif "bun_f" == o[2]:
                        if save.BundlesReceived.bun_f != 1:
                            save.DummyNumber5 = 0
                            for index4 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index4]
                                    and save.ItemQuantity[index4] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 3:
                                GiveItem(
                                    "Trophy14", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "GemP9", 3,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Timecandy2", 20,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_f = 1
                    elif "bun_g" == o[2]:
                        if save.BundlesReceived.bun_g != 1:
                            save.DummyNumber5 = 0
                            for index5 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index5]
                                    and save.ItemQuantity[index5] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                save.OptionsListAccount[76] = floor(save.OptionsListAccount[76]
                                  + 20)
                                GiveItem(
                                    "CardPack4", 3,
                                    new StringMap()
                                )
                                save.OptionsListAccount[74] = floor(save.OptionsListAccount[74]
                                  + 250)
                                save.BundlesReceived.bun_g = 1
                    elif "bun_h" == o[2]:
                        if save.BundlesReceived.bun_h != 1:
                            save.DummyNumber5 = 0
                            for index6 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index6]
                                    and save.ItemQuantity[index6] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 4:
                                GiveItem(
                                    "EquipmentHats69", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentHats69", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentHats69", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Quest64", 250,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_h = 1
                    elif "bun_i" == o[2]:
                        if save.BundlesReceived.bun_i != 1:
                            save.BundlesReceived.bun_i = 1
                    elif "bun_j" == o[2]:
                        if save.BundlesReceived.bun_j != 1:
                            save.DummyNumber5 = 0
                            for index7 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index7]
                                    and save.ItemQuantity[index7] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 2:
                                GiveItem(
                                    "EquipmentCape0", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "CardPack5", 3,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_j = 1
                    elif "bun_k" == o[2]:
                        if save.BundlesReceived.bun_k != 1:
                            save.DummyNumber5 = 0
                            for index8 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index8]
                                    and save.ItemQuantity[index8] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 3:
                                GiveItem(
                                    "EquipmentCape2", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Quest42", 250,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Quest44", 60,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_k = 1
                    elif "bun_l" == o[2]:
                        if save.BundlesReceived.bun_l != 1:
                            save.DummyNumber5 = 0
                            for index9 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index9]
                                    and save.ItemQuantity[index9] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 4:
                                GiveItem(
                                    "EquipmentCape7", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "CardPack6", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Quest72", 3,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Quest73", 3,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_l = 1
                    elif "bun_m" == o[2]:
                        if save.BundlesReceived.bun_m != 1:
                            save.DummyNumber5 = 0
                            for index10 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index10]
                                    and save.ItemQuantity[index10] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "Quest71", 100,
                                    new StringMap()
                                )
                                if save.OptionsListAccount[44] < 0:
                                    save.OptionsListAccount[44] = 0
                                save.OptionsListAccount[44] += 11
                                save.BundlesReceived.bun_m = 1
                    elif "bun_n" == o[2]:
                        if save.BundlesReceived.bun_n != 1:
                            save.DummyNumber5 = 0
                            for index11 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index11]
                                    and save.ItemQuantity[index11] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 2:
                                GiveItem(
                                    "EquipmentCape11", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag1", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "CardPack5", 2,
                                    new StringMap()
                                )
                                GiveItem(
                                    "CardPack6", 2,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_n = 1
                    elif "bun_o" == o[2]:
                        if save.BundlesReceived.bun_o != 1:
                            save.DummyNumber5 = 0
                            for index12 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index12]
                                    and save.ItemQuantity[index12] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentCape12", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_o = 1
                    elif "bun_p" == o[2]:
                        if save.BundlesReceived.bun_p != 1:
                            save.DummyNumber5 = 0
                            for index13 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index13]
                                    and save.ItemQuantity[index13] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentNametag7", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_p = 1
                    elif "bun_q" == o[2]:
                        if save.BundlesReceived.bun_q != 1:
                            save.DummyNumber5 = 0
                            for index14 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index14]
                                    and save.ItemQuantity[index14] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentRingsChat11", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_q = 1
                    elif "bun_r" == o[2]:
                        if save.BundlesReceived.bun_r != 1:
                            save.DummyNumber5 = 0
                            for index15 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index15]
                                    and save.ItemQuantity[index15] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 5:
                                GiveItem(
                                    "EquipmentCape14", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "CardPack7", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Quest81", 4,
                                    new StringMap()
                                )
                                GiveItem(
                                    "GemP30", 4,
                                    new StringMap()
                                )
                                GiveItem(
                                    "Quest82", 4,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_r = 1
                    elif "bun_s" == o[2]:
                        if save.BundlesReceived.bun_s != 1:
                            save.DummyNumber5 = 0
                            for index16 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index16]
                                    and save.ItemQuantity[index16] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "Quest77", 1,
                                    new StringMap()
                                )
                            save.BundlesReceived.bun_s = 1
                    elif "bun_t" == o[2]:
                        if save.BundlesReceived.bun_t != 1:
                            save.DummyNumber5 = 0
                            for index17 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index17]
                                    and save.ItemQuantity[index17] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 2:
                                GiveItem(
                                    "EquipmentCape16", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag13", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_t = 1
                    elif "bun_u" == o[2]:
                        if save.BundlesReceived.bun_u != 1:
                            save.DummyNumber5 = 0
                            for index18 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index18]
                                    and save.ItemQuantity[index18] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentGown1", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_u = 1
                    elif "bun_v" == o[2]:
                        if save.BundlesReceived.bun_v != 1:
                            save.DummyNumber5 = 0
                            for index19 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index19]
                                    and save.ItemQuantity[index19] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentGown2", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_v = 1
                    elif "bun_w" == o[2]:
                        if save.BundlesReceived.bun_w != 1:
                            save.DummyNumber5 = 0
                            for index20 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index20]
                                    and save.ItemQuantity[index20] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 2:
                                GiveItem(
                                    "EquipmentGown3", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag19", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_w = 1
                    elif "bun_x" == o[2]:
                        if save.BundlesReceived.bun_x != 1:
                            save.DummyNumber5 = 0
                            for index21 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index21]
                                    and save.ItemQuantity[index21] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentGown4", 1,
                                    new StringMap()
                                )
                                save.OptionsListAccount[383] = round(save.OptionsListAccount[383]
                                  + 20)
                                save.BundlesReceived.bun_x = 1
                    elif "bun_y" == o[2]:
                        if save.BundlesReceived.bun_y != 1:
                            save.OptionsListAccount[325] += 12
                            save.BundlesReceived.bun_y = 1
                    elif "bun_z" == o[2]:
                        if save.BundlesReceived.bun_z != 1:
                            save.DummyNumber5 = 0
                            for index22 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index22]
                                    and save.ItemQuantity[index22] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentHats114", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bun_z = 1
                    elif "bon_a" == o[2]:
                        if save.BundlesReceived.bon_a != 1:
                            save.BundlesReceived.bon_a = 1
                    elif "bon_c" == o[2]:
                        if save.BundlesReceived.bon_c != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.bon_c = 1
                    elif "bon_d" == o[2]:
                        if save.BundlesReceived.bon_d != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.bon_d = 1
                    elif "bon_e" == o[2]:
                        if save.BundlesReceived.bon_e != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.bon_e = 1
                    elif "bon_f" == o[2]:
                        if save.BundlesReceived.bon_f != 1:
                            save.BundlesReceived.bon_f = 1
                    elif "bon_g" == o[2]:
                        if save.BundlesReceived.bon_g != 1:
                            save.DummyNumber5 = 0
                            for index23 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index23]
                                    and save.ItemQuantity[index23] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentCape18", 1,
                                    new StringMap()
                                )
                                save.OptionsListAccount[325] += 15
                                save.OptionsListAccount[383] = round(save.OptionsListAccount[383]
                                  + 10)
                                save.BundlesReceived.bon_g = 1
                    elif "bon_h" == o[2]:
                        if save.BundlesReceived.bon_h != 1:
                            save.BundlesReceived.bon_h = 1
                    elif "bon_i" == o[2]:
                        if save.BundlesReceived.bon_i != 1:
                            save.DummyNumber5 = 0
                            for index24 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index24]
                                    and save.ItemQuantity[index24] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentGown5", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bon_i = 1
                    elif "bon_j" == o[2]:
                        if save.BundlesReceived.bon_j != 1:
                            save.BundlesReceived.bon_j = 1
                    elif "bon_k" == o[2]:
                        if save.BundlesReceived.bon_k != 1:
                            save.OptionsListAccount[325] += 20
                            save.BundlesReceived.bon_k = 1
                    elif "bon_l" == o[2]:
                        if save.BundlesReceived.bon_l != 1:
                            $t = 0
                            save.DummyNumber5 = 0
                            while $t < floor(save.InventorySlotsOwned):
                                ti = $t++
                                if "Blank" == save.InventoryOrder[ti]
                                    and save.ItemQuantity[ti] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentHats127", 1,
                                    new StringMap()
                                )
                                save.OptionsListAccount[325] += 25
                                save.BundlesReceived.bon_l = 1
                    elif "bon_m" == o[2]:
                        if save.BundlesReceived.bon_m != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.bon_m = 1
                    elif "bon_n" == o[2]:
                        if save.BundlesReceived.bon_n != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.bon_n = 1
                    elif "bon_o" == o[2]:
                        if save.BundlesReceived.bon_o != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.bon_o = 1
                    elif "bon_p" == o[2]:
                        if save.BundlesReceived.bon_p != 1:
                            save.OptionsListAccount[325] += 20
                            save.BundlesReceived.bon_p = 1
                    elif "bon_q" == o[2]:
                        if save.BundlesReceived.bon_q != 1:
                            save.BundlesReceived.bon_q = 1
                    elif "bon_r" == o[2]:
                        if save.BundlesReceived.bon_r != 1:
                            save.BundlesReceived.bon_r = 1
                    elif "bon_s" == o[2]:
                        if save.BundlesReceived.bon_s != 1:
                            save.DummyNumber5 = 0
                            for index25 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index25]
                                    and save.ItemQuantity[index25] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentGown6", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bon_s = 1
                    elif "bon_t" == o[2]:
                        if save.BundlesReceived.bon_t != 1:
                            save.OptionsListAccount[325] += 25
                            save.BundlesReceived.bon_t = 1
                    elif "bon_u" == o[2]:
                        if save.BundlesReceived.bon_u != 1:
                            save.OptionsListAccount[325] += 10
                            save.BundlesReceived.bon_u = 1
                    elif "bon_v" == o[2]:
                        if save.BundlesReceived.bon_v != 1:
                            save.DummyNumber5 = 0
                            for index26 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index26]
                                    and save.ItemQuantity[index26] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentCape19", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.bon_v = 1
                    elif "ban_a" == o[2]:
                        if save.BundlesReceived.ban_a != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.ban_a = 1
                    elif "ban_b" == o[2]:
                        if save.BundlesReceived.ban_b != 1:
                            save.DummyNumber5 = 0
                            for index27 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index27]
                                    and save.ItemQuantity[index27] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 2:
                                GiveItem(
                                    "EquipmentGown7", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentHats132", 1,
                                    new StringMap()
                                )
                                save.OptionsListAccount[325] += 20
                                save.BundlesReceived.ban_b = 1
                    elif "ban_c" == o[2]:
                        if save.BundlesReceived.ban_c != 1:
                            save.DummyNumber5 = 0
                            for index28 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index28]
                                    and save.ItemQuantity[index28] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 2:
                                GiveItem(
                                    "EquipmentCape20", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag37", 1,
                                    new StringMap()
                                )
                                save.OptionsListAccount[325] += 25
                                save.BundlesReceived.ban_c = 1
                    elif "ban_d" == o[2]:
                        if save.BundlesReceived.ban_d != 1:
                            save.BundlesReceived.ban_d = 1
                    elif "ban_e" == o[2]:
                        if save.BundlesReceived.ban_e != 1:
                            save.BundlesReceived.ban_e = 1
                    elif "ban_f" == o[2]:
                        if save.BundlesReceived.ban_f != 1:
                            save.OptionsListAccount[325] += 20
                            save.BundlesReceived.ban_f = 1
                    elif "ban_g" == o[2]:
                        if save.BundlesReceived.ban_g != 1:
                            save.DummyNumber5 = 0
                            for index29 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index29]
                                    and save.ItemQuantity[index29] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 1:
                                GiveItem(
                                    "EquipmentCape21", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.ban_g = 1
                    elif "ban_h" == o[2]:
                        if save.BundlesReceived.ban_h != 1:
                            save.DummyNumber5 = 0
                            for index30 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index30]
                                    and save.ItemQuantity[index30] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 2:
                                GiveItem(
                                    "EquipmentCape22", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentGown8", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.ban_h = 1
                    elif "ban_i" == o[2]:
                        if save.BundlesReceived.ban_i != 1:
                            save.OptionsListAccount[325] += 15
                            save.BundlesReceived.ban_i = 1
                    elif "ban_j" == o[2]:
                        if save.BundlesReceived.ban_j != 1:
                            save.DummyNumber5 = 0
                            for index31 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                                if "Blank" == save.InventoryOrder[index31]
                                    and save.ItemQuantity[index31] == 0:
                                    save.DummyNumber5 += 1
                            if save.DummyNumber5 >= 5:
                                GiveItem(
                                    "EquipmentNametag15", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag16", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag17", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag20", 1,
                                    new StringMap()
                                )
                                GiveItem(
                                    "EquipmentNametag31", 1,
                                    new StringMap()
                                )
                                save.BundlesReceived.ban_j = 1
                    elif "bon_w" == o[2]:
                        if save.BundlesReceived.bon_w != 1:
                            if "Blank" != save.EquipmentOrder[0][12]:
                                if "Blank" in save.InventoryOrder:
                                    save.ItemQuantity[save.InventoryOrder.indexOf("Blank")] = 1
                                    save.ItemMap[save.InventoryOrder.indexOf("Blank")] = new StringMap()
                                    save.InventoryOrder[save.InventoryOrder.indexOf("Blank")] = "EquipmentCape10"
                                else:
                                    save.ItemQuantity[15] = 1
                                    save.ItemMap[15] = new StringMap()
                                    save.InventoryOrder[15] = "EquipmentCape10"
                            else:
                                save.EquipmentOrder[0][12] = "EquipmentCape10"
                                save.EquipmentQuantity[0][12] = 1
                                save.EquipmentMap[0][12] = new StringMap()
                            save.BundlesReceived.bon_w = 1
                            save.BundlesReceived.bun_i = 1
                            save.OptionsListAccount[83] = 0
                            FirebaseStorage.analyticsEvent("D1purch_0")
                    elif "bon_x" == o[2]:
                        if save.BundlesReceived.bon_x != 1:
                            if "Blank" != save.EquipmentOrder[0][12]:
                                if "Blank" in save.InventoryOrder:
                                    save.ItemQuantity[save.InventoryOrder.indexOf("Blank")] = 1
                                    save.ItemMap[save.InventoryOrder.indexOf("Blank")] = new StringMap()
                                    save.InventoryOrder[save.InventoryOrder.indexOf("Blank")] = "EquipmentCape14"
                                else:
                                    save.ItemQuantity[15] = 1
                                    save.ItemMap[15] = new StringMap()
                                    save.InventoryOrder[15] = "EquipmentCape14"
                            else:
                                save.EquipmentOrder[0][12] = "EquipmentCape14"
                                save.EquipmentQuantity[0][12] = 1
                                save.EquipmentMap[0][12] = new StringMap()
                            save.BundlesReceived.bon_x = 1
                            save.BundlesReceived.bun_i = 1
                            save.OptionsListAccount[83] = 0
                            FirebaseStorage.analyticsEvent("D1purch_1")
                    elif "bon_y" == o[2]:
                        if save.BundlesReceived.bon_y != 1:
                            if "Blank" != save.EquipmentOrder[0][12]:
                                if "Blank" in save.InventoryOrder:
                                    save.ItemQuantity[save.InventoryOrder.indexOf("Blank")] = 1
                                    save.ItemMap[save.InventoryOrder.indexOf("Blank")] = new StringMap()
                                    save.InventoryOrder[save.InventoryOrder.indexOf("Blank")] = "EquipmentCape16"
                                else:
                                    save.ItemQuantity[15] = 1
                                    save.ItemMap[15] = new StringMap()
                                    save.InventoryOrder[15] = "EquipmentCape16"
                            else:
                                save.EquipmentOrder[0][12] = "EquipmentCape16"
                                save.EquipmentQuantity[0][12] = 1
                                save.EquipmentMap[0][12] = new StringMap()
                            save.BundlesReceived.bon_y = 1
                            save.BundlesReceived.bun_i = 1
                            save.OptionsListAccount[83] = 0
                            FirebaseStorage.analyticsEvent("D1purch_2")
                    elif save.BundlesReceived[str(o[2])] != 1:
                        save.BundlesReceived[str(o[2])] = 1
        this._DummyList2 = FirebaseStorage.getGuildEvents()
        r = 0
        temp = this._DummyList2
        while r < len(temp):
            o = temp[r]
            r += 1
            if "GUILD_EVENT_DISPLAY_LOAD" == o[0]:
                save.OptionsListAccount[37] = o[1][0]
                save.OptionsListAccount[38] = max(o[1][1], 0)
                t = save.displayData
                t.GN = save.OptionsListAccount[37]
                save.displayData.Gi = save.OptionsListAccount[38]
                save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._Pinfo[2] = save.displayData.GN
                save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._Pinfo[3] = save.displayData.Gi
                SaveGamee()
            elif "GUILD_EVENT_GUILD_INVITE" == o[0]:
                save.SuperDL = []
                save.SuperDL.push(o[1][1])
                save.SuperDL.push(randomInt(3, 50))
                save.SuperDL.push(min(max(o[1][2], 0), CustomLists.GuildIcons[round(len(CustomLists.GuildIcons)
                  - 1)][2]))
                save.SuperDL.push(o[1][0])
                save.PixelHelperActor[6].ActorEvents_312._GenINFO[82].push(save.SuperDL)
                save.PixelHelperActor[6].ActorEvents_312._GenINFO[83].push(0)
            elif "GUILD_EVENT_NOT_IN_GUILD" == o[0]:
                save.PixelHelperActor[6].ActorEvents_312._GenINFO[55] = []
                save.OptionsListAccount[37] = ""
                save.OptionsListAccount[38] = 0
                save.displayData.GN = save.OptionsListAccount[37]
                save.displayData.Gi = save.OptionsListAccount[38]
                save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._Pinfo[2] = save.displayData.GN
                save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._Pinfo[3] = save.displayData.Gi
                if save.MenuType == 3:
                    save.MenuType = 0
                    save.MenuType2 = 0
                    save.PixelHelperActor[6].ActorEvents_312._GenINFO[61] = 0
                    save.PixelHelperActor[6].ActorEvents_312._GenINFO[62] = 0
                    save.PixelHelperActor[6].ActorEvents_312._GuildBonusXoffset = 0
                    save.PixelHelperActor[6].ActorEvents_312._GuildBonusXoffset2 = 0
                for index32 in range(len(save.GuildTasks[0])):
                    save.GuildTasks[0][index32] = 0
                save.PixelHelperActor[6].ActorEvents_312._GenINFO[59] = save.GuildTasks[0]
                SaveGamee()
            elif "GUILD_EVENT_GUILD_STAT_CHANGE" == o[0]:
                for index33 in range(len(o[1])):
                    save.GuildTasks[0][index33] = o[1][index33]
                save.PixelHelperActor[6].ActorEvents_312._GenINFO[59] = save.GuildTasks[0]
                SaveGamee()
            elif "GUILD_EVENT_RANK_CHANGE" == o[0]:
                save.PixelHelperActor[6].ActorEvents_312._GenINFO[75] = o[1][0]
```

**Uses:** `ArbitraryCode`, `Dungon`, `FriendsListREALz`, `GiveItem`, `SaveGamee`, `add_new_player_to_database`, `getID`, `indexOf`, `push`, `split`, `steamachieve`  
**Reads:** `BundlesReceived`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyNumber5`, `DummyText`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `GemsOwned`, `GetPlayersUsernames`, `GuildTasks`, `InventoryOrder`, `InventorySlotsOwned`, `ItemMap`, `ItemQuantity`, `MenuType`, `MenuType2`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `ServerGemsReceived`, `SuperDL`, `UserInfo`, `displayData`  

### _event_PChotkeys

**Inputs:** `e`

**Tables:** `SceneNPCnodes[*]`, `SceneNPCnodes[*][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
t = this
if this.wrapper.enabled:
    if save.PixelHelperActor[20].ActorEvents_93._TextMode == 0:
        if e.keyCode == 37 or e.keyCode == save.OptionsListAccount[142]:
            this._GenInfoALL[17] = 0
        elif not (e.keyCode != 39 and e.keyCode != save.OptionsListAccount[143]):
            this._GenInfoALL[18] = 0
        if this._GenInfoALL[18] == 1:
            this._MVMT = 1
        elif this._GenInfoALL[17] == 1:
            this._MVMT = -1
        else:
            save.PixelHelperActor[8].ActorEvents_481._GenINFO[86] = 3
            this._MVMT = 0
            i = save.OtherPlayers
            i[UserInfo_entry].setXVelocity(0)
            i = save.OtherPlayers
            r = i[UserInfo_entry]
            i = save.OtherPlayers
            temp = i[UserInfo_entry]
            r.ActorEvents_20._MouseClickX = temp.getXCenter()
            i = save.OtherPlayers
            r = i[UserInfo_entry]
            i = save.OtherPlayers
            temp = i[UserInfo_entry].ActorEvents_20._MouseClickX
            o = save.NodeX
            i = save.OtherPlayers
            m = max(temp, o[floor(i[UserInfo_entry].ActorEvents_20._PlayerNode)] + 12)
            temp = save.NodeLength
            i = save.OtherPlayers
            s = UserInfo_entry
            o = temp[floor(i[s].ActorEvents_20._PlayerNode)] - 12
            r.ActorEvents_20._MouseClickX = min(m, o)
            for index in range(4):
                runLater(1000 * (0.04 + 0.04 * index), null) given e:
                    if t._MVMT == 0:
                        e = save.OtherPlayers
                        s = e[UserInfo_entry]
                        e = save.OtherPlayers
                        r = e[UserInfo_entry].ActorEvents_20._MouseClickX
                        temp = save.NodeX
                        e = save.OtherPlayers
                        o = max(r, temp[floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)]
                          + 12)
                        r = save.NodeLength
                        e = save.OtherPlayers
                        temp = r[floor(e[UserInfo_entry].ActorEvents_20._PlayerNode)]
                          - 12
                        s.ActorEvents_20._MouseClickX = min(o, temp)
        r = e.keyCode == 38 or e.keyCode == save.OptionsListAccount[140]
        if (e.keyCode == 17 or e.keyCode == save.OptionsListAccount[145])
            and save.BlockMovement == 0:
            save.DummyNumber5 = 0
            this._DummyDistanceBEST = 999
            for index2 in range(len(save.MapMonstersList)): # walks save.MonsterAlive[1..len(save.MapMonstersList)], save.MonsterWillDie[1..len(save.MapMonstersList)]
                if save.MonsterAlive[index2 + 1] == 1
                    and save.MonsterWillDie[index2 + 1] == 0:
                    if save.MapMonstersList[index2].ActorEvents_1._PetStatus == 0:
                        temp = save.MapMonstersList[index2].ActorEvents_1._MonsterNODE
                        i = save.OtherPlayers
                        r = temp == i[UserInfo_entry].ActorEvents_20._PlayerNode
                    else:
                        r = false
                    if r:
                        i = save.OtherPlayers
                        this._DummyDistance = DistanceEqn(
                            i[UserInfo_entry].getXCenter(), 0,
                            save.MapMonstersList[index2].getXCenter(), 0
                        )
                        r = save.MonsterDefinitionsGET
                        i = save.MapMonstersList[index2].ActorEvents_1._MonsterType
                        if "Monster" == r[i].Type:
                            r = save.OtherPlayers
                            i = UserInfo_entry
                            if null == r[i].ActorEvents_20._TargetEnemy:
                                r = save.ItemDefinitionsGET
                                i = str(save.EquipmentOrder[0][1])
                                if "Null" != r[i].Reach:
                                    r = Engine.engine
                                    i = save.ItemDefinitionsGET
                                    temp = i[str(save.EquipmentOrder[0][1])].Reach
                                      + GetBuffBonuses(288, 1)
                                    save.DummyNumber5 = temp
                                else:
                                    r = Engine.engine
                                    save.DummyNumber5 = 200 + GetBuffBonuses(288, 1)
                        else:
                            save.DummyNumber5 = 100
                        r = save.OtherPlayers
                        i = UserInfo_entry
                        if r[i].ActorEvents_20._PlayerDirection == 0:
                            r = save.OtherPlayers
                            m = r[UserInfo_entry].getXCenter() > save.MapMonstersList[index2].getXCenter()
                        else:
                            m = false
                        if m:
                            o = true
                        else:
                            r = save.OtherPlayers
                            if r[UserInfo_entry].ActorEvents_20._PlayerDirection == 1:
                                r = save.OtherPlayers
                                o = r[UserInfo_entry].getXCenter() < save.MapMonstersList[index2].getXCenter()
                            else:
                                o = false
                        if o
                            and this._DummyDistance < this._DummyDistanceBEST
                            and this._DummyDistance < PlayerReach() + save.DummyNumber5:
                            this._DummyDistanceBEST = this._DummyDistance
                            this._MVMT = 0
                            r = save.PlayerMoveMaps[0]
                            i = save.OtherPlayers
                            i = i[UserInfo_entry].ActorEvents_20._PlayerID
                            r[i] = 1
                            r = save.OtherPlayers
                            r[UserInfo_entry].ActorEvents_20._TargetEnemy = save.MapMonstersList[index2]
                            r = save.OtherPlayers
                            r[UserInfo_entry].ActorEvents_20._TargetEnemyTEMP = save.MapMonstersList[index2]
                            r = save.OtherPlayers
                            r[UserInfo_entry].ActorEvents_20._MouseClickX = save.MapMonstersList[index2].getX()
                            save.BlockMovement = 0.5
                            save.ActionTimer = 0
        if (e.keyCode == 32 or e.keyCode == save.OptionsListAccount[144])
            and save.MenuType2 == 0:
            if save.BlockMovement == 0:
                this._DummyDistanceBEST = 999
                save.DummyNumber5 = -1
                for index3 in range(len(CustomLists.SceneNPCnodes[floor(save.CurrentMap)])):
                    SceneNPCnodes_entry = floor(CustomLists.SceneNPCnodes[floor(save.CurrentMap)][index3])
                    i = save.OtherPlayers
                    r = i[UserInfo_entry].getXCenter()
                    i = save.OtherPlayers
                    this._DummyDistance = DistanceEqn(
                        r,
                        i[UserInfo_entry].getYCenter(),
                        (
                            save.NodeX[SceneNPCnodes_entry]
                            + save.NodeLength[SceneNPCnodes_entry]
                        ) / 2,
                        save.NodeY[SceneNPCnodes_entry]
                    )
                    if this._DummyDistance < 100
                        and this._DummyDistance < this._DummyDistanceBEST:
                        r = Engine.engine
                        save.DummyNumber5 = CustomLists.SceneNPCnodes[floor(save.CurrentMap)][index3]
                        this._DummyDistanceBEST = this._DummyDistance
                if save.DummyNumber5 >= 0:
                    this._MVMT = 0
                    i = save.PlayerMoveMaps[0]
                    i[UserInfo_entry] = 5
                    i = save.PlayerMoveMaps[1]
                    i[UserInfo_entry] = 0
                    i = save.PlayerMoveMaps[2]
                    s = UserInfo_entry
                    i[s] = save.DummyNumber5
                    save.BlockMovement = 0.5
            if save.BlockMovement == 0:
                runLater(30, null) given e:
                    if (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
                        and Dungon() < 1
                        and MiningChance() == 0
                        and save.MenuType2 == 0
                        and save.BlockMovement != 1.263
                        and save.PixelHelperActor[5].ActorEvents_232._GenINFO[68] == 0
                        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] < 1:
                        e = 0
                        t = getActorsOfType(getActorType(83))
                        while e < len(t):
                            i = t[e]
                            e += 1
                            if null != i
                                and not i.dead
                                and not i.recycled
                                and "questDisp" != i.ActorEvents_83._NPCname:
                                s = save.OtherPlayers
                                s = s[UserInfo_entry].getXCenter()
                                r = save.OtherPlayers
                                if DistanceEqn(s, r[UserInfo_entry].getYCenter(), i.getXCenter(), i.getYCenter()) < 100:
                                    save.OptionsList[7] = 1
                                    i.shout("_customEvent_TalkToNPC")
                                    save.BlockMovement = 0.5
                                    break
    if "Tutorial" not in getCurrentSceneName()
        and "yes" == str(RunCodeOfType("AllowUI"))
        and save.PixelHelperActor[3].ActorEvents_201._GenINFO[68] == 0
        and e.keyCode != save.OptionsListAccount[140]
        and e.keyCode != save.OptionsListAccount[141]
        and e.keyCode != save.OptionsListAccount[142]
        and e.keyCode != save.OptionsListAccount[143]
        and e.keyCode != save.OptionsListAccount[144]
        and e.keyCode != save.OptionsListAccount[145]
        and not (save.MenuType2 == 44 and save.OptionsListAccount[124] > 100)
        and save.PixelHelperActor[4].ActorEvents_229._GenInfo[0] == 0
        and save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[4] != 1:
        if e.keyCode == 16:
            save.PixelHelperActor[7].ActorEvents_340._GenINFO[82] = 0
        if save.PixelHelperActor[6].ActorEvents_312._GenINFO[81][0] == 0
            and save.PixelHelperActor[20].ActorEvents_93._TextMode == 0
            and save.OptionsList[18] == 0:
            save.DummyNumber = -1
            if e.keyCode == 27:
                if Dungon() == 0
                    and save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] != -1:
                    save.PixelHelperActor[9].ActorEvents_498._GenINFO[15] = -1
                    save.MenuType = 0
                    save.MenuType2 = 0
                elif save.MenuType == 0 and save.MenuType2 == 0:
                    save.DummyNumber = 5
                else:
                    save.MenuType = 0
                    save.MenuType2 = 0
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
            elif e.keyCode == 73:
                save.DummyNumber = 1
            elif e.keyCode == 84:
                if Dungon() <= 0:
                    save.DummyNumber = 2
            elif e.keyCode == 67:
                save.DummyNumber = 3
            elif e.keyCode == 77:
                save.DummyNumber = 4
            elif not (e.keyCode != 81 and e.keyCode != 81):
                save.DummyNumber = -1
                if save.MenuType == 6:
                    save.MenuType = 0
                else:
                    save.MenuType = 6
                save.MenuType2 = 0
                save.AttackSelected = -1
            if save.DummyNumber > 0:
                if save.MenuType != save.DummyNumber:
                    save.MenuType = save.DummyNumber
                    save.MenuType2 = 0
                    for index4 in range(5):
                        if save.MenuType == index4 + 1:
                            setFilterForImage(
                                save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton"
                                  + (index4 + 1)),
                                createBrightnessFilter(20)
                            )
                        else:
                            clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton"
                              + (index4 + 1)))
                    clearFiltersForImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[334])
                    if save.MenuType == 1
                        and save.MenuType2TabSelected > 1
                        and save.MenuType2TabSelected < 26:
                        save.MenuType2TabSelected = 0
                    if save.MenuType == 2:
                        save.DummyList2 = ReturnClasses(save.CharacterClass)
                        if save.SkillTabSelected not in save.DummyList2
                            and save.SkillTabSelected > 0:
                            save.SkillTabSelected = save.DummyList2[0]
                else:
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
                    clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
                    save.MenuType = 0
                    save.MenuType2 = 0
```

**Uses:** `DistanceEqn`, `Dungon`, `GetBuffBonuses`, `MiningChance`, `PlayerReach`, `ReturnClasses`, `RunCodeOfType`, `getValue`, `getX`, `getXCenter`, `getYCenter`, `setXVelocity`, `shout`  
**Reads:** `ActionTimer`, `AttackSelected`, `BlockMovement`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyList2`, `DummyNumber`, `DummyNumber5`, `EquipmentOrder`, `ItemDefinitionsGET`, `MapMonstersList`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterDefinitionsGET`, `MonsterWillDie`, `NodeLength`, `NodeX`, `NodeY`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerMoveMaps`, `SkillTabSelected`, `UserInfo`  

### _event_RateGame

**Tables:** `TalentIconNames[*]`

```python
if this.wrapper.enabled:
    if not (this._GenInfoALL[1] != 2
        or IsXYmouseWithinBounds(532, 678, 28, 93) != 1
        and IsXYmouseWithinBounds(532, 678, 93, 158) != 1):
        this._GenInfoALL[1] = 3
        if save.OptionsListAccount[53] == 0:
            save.OptionsListAccount[53] = 1
            fadeImageTo(this._GenInfoALL[7], 0, 1, Easing.linear)
            runLater(60, null) given e:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 15
                save.DummyText = str(DialogueETC("Lava_Flame2", "You..._think_I'm_lame?temp...Oh,_thats_um..._sorry,_I_just..._I_thought_we_were_best_bros_^temp@_You_could've_pressed_the_tiny_'Sure_LavaCool2,_I'll_rate_your_game!'_button_in_the_bottom_left_corner,_but_you_didn't_and_no_I'm_not_crying_you_are_^^^^", getScreenX()
                  + 280, getScreenY() + 100))
            runLater(1000, null):
                removeImage(this._GenInfoALL[7])
        elif save.OptionsListAccount[53] == 1:
            this._GenInfoALL[10] = 1
        elif save.OptionsListAccount[53] == 2:
            save.OptionsListAccount[53] = 3
            fadeImageTo(this._GenInfoALL[9], 0, 1, Easing.linear)
            runLater(60, null) given e:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 15
                t = str(DialogueETC("Lava_Flame2", "HAHAHA!!_You_feel_RIGHT_into_my_trap!!!_You_see,_you_just_said_you_would_NOT_never_rate_the_game,_which_CLEARLY_means_you..._um..._which_means_you_are_legally_obligated_to_never_have_to..._not_rate_the_game?_But_without_the_need_tonotrefusemyrequesttoraterequires..._@temp'Lava.exe_has_stopped_working'", getScreenX()
                  + 280, getScreenY() + 100))
                save.DummyText = t
                e = 0
                while e < 20:
                    t = e++
                    runLater(1000 * (0.2 + 0.05 * t), null) given e:
                        t = save.NodeX
                        e = save.OtherPlayers
                        s = floor(t[floor(e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)])
                        t = save.NodeLength
                        e = save.OtherPlayers
                        t = randomInt(s, floor(t[floor(e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)]))
                        e = save.OtherPlayers
                        DropSomething(
                            "PremiumGem", 1, 0, 0, 0, 0, 0, t,
                            e[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                        )
            runLater(1000, null):
                removeImage(this._GenInfoALL[9])
    i = save.AttackCooldowns
    if i[str(save.AttackSelected)] > 0:
        i = save.AttackMoveGET
        if i[str(CustomLists.TalentIconNames[floor(save.AttackSelected)])].inputReq == 1:
            if save.PixelHelperActor[1].ActorEvents_116._AttackBuffer == 1:
                save.PixelHelperActor[1].ActorEvents_116._AttackBuffer = 0
            elif save.PixelHelperActor[1].ActorEvents_116._AttackQty > 0:
                save.PixelHelperActor[1].ActorEvents_116._AttackQty = round((save.PixelHelperActor[1].ActorEvents_116._AttackQty
                  - 1))
                if save.PixelHelperActor[1].ActorEvents_116._AttackQty == 0:
                    save.AttackSelected = -1
                    save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[16] = 1
```

**Uses:** `DialogueETC`, `DropSomething`, `IsXYmouseWithinBounds`  
**Reads:** `AttackCooldowns`, `AttackMoveGET`, `AttackSelected`, `CustomLists`, `DummyNumber`, `DummyText`, `DummyText3`, `NodeLength`, `NodeX`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`  

### init

**Tables:** `ChatboxMapRandoms[0]`, `ChatboxMapRandoms[0][*]`, `ChatboxMapRandoms[0][0]`, `MapAFKtarget`, `MapAFKtargetSide[*]`, `MapAFKtarget[*]`, `MapDetails[*][0][0]`, `MapName`, `RandostuffLANG[*][36]`, `StarQuests`, `StarQuests[*][0]`, `StarQuests[*][1]`, `StarQuests[*][2]`, `TalentOrder[*]`, `TaskDescriptions[1][3][2]`, `TournyStuff[*]`, `TournyStuff[*][*]`, `WorldServerNames[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
this._MVMT = 0
i = cache.DNSM
i.TotStatMAP = new StringMap()
i = cache.DNSM
s = new StringMap()
i.TotStatSkMAP = s
runLater(10, null) given e:
    e = cache.DNSM
    e.TotStatMAP = new StringMap()
    e = cache.DNSM
    e.TotStatSkMAP = new StringMap()
runLater(110, null) given e:
    e = cache.DNSM
    e.TotStatMAP = new StringMap()
    e = cache.DNSM
    e.TotStatSkMAP = new StringMap()
runLater(210.00000000000003, null) given e:
    e = cache.DNSM
    e.TotStatMAP = new StringMap()
    e = cache.DNSM
    e.TotStatSkMAP = new StringMap()
runLater(310.00000000000006, null) given e:
    e = cache.DNSM
    e.TotStatMAP = new StringMap()
    e = cache.DNSM
    e.TotStatSkMAP = new StringMap()
runLater(410.00000000000006, null) given e:
    e = cache.DNSM
    e.TotStatMAP = new StringMap()
    e = cache.DNSM
    e.TotStatSkMAP = new StringMap()
if "Tutorial" not in getCurrentSceneName()
    and save.OptionsListAccount[34] == 1
    and (save.MenuType2 != 0 or save.MenuType != 0):
    save.MenuType = 0
    save.MenuType2 = 0
    for index in range(10):
        runLater(1000 * (0.04 + 0.04 * index), null):
            save.MenuType = 0
            save.MenuType2 = 0
    save.OptionsListAccount[34] = 0
runLater(50, null):
    if isKeyDown("A") or isKeyDown("left"):
        this._MVMT = -1
        this._GenInfoALL[17] = 1
    elif isKeyDown("D") or isKeyDown("right"):
        this._MVMT = 1
        this._GenInfoALL[18] = 1
if save.NONdummies[46] == 2:
    save.NONdummies[46] = 1
    runLater(20, null):
        save.DummyText3 = "Skull"
        createRecycledActor(
            getActorType(358),
            save.NodeX[1] + 70,
            save.NodeY[1] - 99, 0
        )
        save.DummyText3 = "Skulls"
        createRecycledActor(
            getActorType(358), save.NodeX[1]
            + 70, save.NodeY[1] + -52, 0
        )
else:
    save.NONdummies[46] = 0
if len(save.SaltLick) == 0:
    for index2 in range(25):
        save.SaltLick.push(0)
save.ObolInventorySlotsOwned[0] = round(5
  + (ceil(SaltLick(1 = +4 Obol storage slots per upgrade! Circle…) / 4)
  + save.GemItemsPurchased[57]))
save.ObolInventorySlotsOwned[1] = round(4
  + (ceil((SaltLick(1 = +4 Obol storage slots per upgrade! Circle…) - 1) / 4)
  + floor(save.GemItemsPurchased[57] / 2)))
save.ObolInventorySlotsOwned[2] = round(3
  + (ceil((SaltLick(1 = +4 Obol storage slots per upgrade! Circle…) - 2) / 4)
  + floor(save.GemItemsPurchased[57] / 3)))
save.ObolInventorySlotsOwned[3] = round(2
  + (ceil((SaltLick(1 = +4 Obol storage slots per upgrade! Circle…) - 3) / 4)
  + floor(save.GemItemsPurchased[57] / 3)))
if "Tutorial" not in getCurrentSceneName():
    for index3 in range(4):
        save.DummyNumber = index3
        for index4 in range(floor(4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber)])):
            if index4 < len(save.ObolInventoryOrder[floor(save.DummyNumber)]):
                if not ("LockedInvSpace" != save.ObolInventoryOrder[floor(save.DummyNumber)][index4]
                    and "null" != save.ObolInventoryOrder[floor(save.DummyNumber)][index4]
                    and null != save.ObolInventoryOrder[floor(save.DummyNumber)][index4]):
                    save.ObolInventoryOrder[floor(save.DummyNumber)][index4] = "Blank"
            else:
                save.ObolInventoryOrder[floor(save.DummyNumber)].push("Blank")
                save.ObolInventoryMap[floor(save.DummyNumber)].push(new StringMap())
        for index5 in range(4):
            if len(save.ObolInventoryOrder[floor(save.DummyNumber)]) < 4 * (save.ObolInventorySlotsOwned[floor(save.DummyNumber)] + 1):
                save.ObolInventoryOrder[floor(save.DummyNumber)].push("LockedInvSpace")
                save.ObolInventoryMap[floor(save.DummyNumber)].push(new StringMap())
            else:
                save.ObolInventoryOrder[floor(save.DummyNumber)][len(save.ObolInventoryOrder[floor(save.DummyNumber)])
                  - (index5 + 1)] = "LockedInvSpace"
                save.ObolInventoryMap[floor(save.DummyNumber)][len(save.ObolInventoryMap[floor(save.DummyNumber)])
                  - (index5 + 1)] = new StringMap()
if "Tutorial" not in getCurrentSceneName():
    for index6 in range(4):
        save.DummyNumber = index6
        for index7 in range(len(save.ObolInventoryMap[floor(save.DummyNumber)])):
            if null == save.ObolInventoryMap[floor(save.DummyNumber)][index7]:
                save.ObolInventoryMap[floor(save.DummyNumber)][index7] = new StringMap()
this._GenInfoALL = []
this._GenInfoALL.push(save.AFKtarget)
this._GenInfoALL.push(0)
this._GenInfoALL.push(addImgInst("rategame.png"))
this._GenInfoALL.push(addImgInst("rategame2.png"))
this._GenInfoALL.push(0)
this._GenInfoALL.push(0)
this._GenInfoALL.push(0)
this._GenInfoALL.push(addImgInst("rategame3.png"))
this._GenInfoALL.push(addImgInst("rategame4.png"))
this._GenInfoALL.push(addImgInst("rategame5.png"))
this._GenInfoALL.push(0)
this._GenInfoALL.push(0)
runLater(1200, null):
    this._GenInfoALL[11] = 1
this._GenInfoALL.push(0)
if "Tutorial" not in getCurrentSceneName():
    i = CustomMaps.GemPopupBundleMessages
    if FirebaseStorage.getServerVarLoadString("GemPopupBundle") in CustomMaps.GemPopupBundleMessages:
        this._GenInfoALL.push(addImgInst(FirebaseStorage.getServerVarLoadString("GemPopupBundle")
          + ".png"))
    else:
        this._GenInfoALL.push(addImgInst("Blank.png"))
else:
    this._GenInfoALL.push(addImgInst("Blank.png"))
this._GenInfoALL.push(0)
this._GenInfoALL.push(0)
this._GenInfoALL.push(-1)
this._GenInfoALL.push(0)
this._GenInfoALL.push(0)
this._GenInfoALL.push(1)
this._GenInfoALL.push(0)
this._GenInfoALL.push(0)
if "Tutorial" not in getCurrentSceneName():
    i = CustomMaps.GemPopupBundleMessages
    if FirebaseStorage.getServerVarLoadString("GemPopupBundle") in CustomMaps.GemPopupBundleMessages:
        this._GenInfoALL.push(FirebaseStorage.getServerVarLoadString("GemPopupBundle"))
        if save.ServerGemsReceived < 3999 and "non" == str(save.OptionsListAccount[60]):
            if randomFloat() < 0.4 and save.BundlesReceived.bun_i != 1:
                this._GenInfoALL[22] = "bun_i"
            elif randomFloat() < 0.8 and save.BundlesReceived.bon_a != 1:
                this._GenInfoALL[22] = "bon_a"
            else:
                this._GenInfoALL[22] = "bun_c"
        this._GenInfoALL[13] = addImgInst(this._GenInfoALL[22] + ".png")
    else:
        this._GenInfoALL.push("Blank")
else:
    this._GenInfoALL.push("Blank")
this._GenInfoALL.push(addImgInst("RedX.png"))
save.NONdummies[6] = 1
save.NONdummies[7] = []
for r in range(31):
    setVolumeForChannel(
        save.OptionsListAccount[52] / 100, round(r + 1)
    )
runLater(30, null) given t:
    this._dummyList = []
    this._dummyList.push(0)
    this._dummyList.push(0)
    this._dummyList.push(0)
    t = CustomMaps.MusicTracks
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        if save.NONdummies[5] in CustomMaps.MusicTracks[str(s)]:
            this._dummyList[0] = s
            break
    t = CustomMaps.MusicTracks
    t = keys(t)
    i = len(t)
    n = 0
    while n < i:
        s = t[n++]
        if save.CurrentMap in CustomMaps.MusicTracks[str(s)]:
            this._dummyList[1] = s
            this._Soundio = getSoundByName(str(s))
            this._dummyList[2] = 1
            break
    if not (this._dummyList[2] == 0
        or str(this._dummyList[0]) == str(this._dummyList[1])
        and save.NONdummies[5] != 99):
        save.NONdummies[4] = this._dummyList[1]
        fadeOutSoundOnChannel(0, 0.39)
        runLater(400, null):
            if save.OptionsListAccount[51] > 2 and save.OptionsListAccount[50] > 2:
                loopSoundOnChannel(this._Soundio, 0)
                setVolumeForChannel(
                    save.OptionsListAccount[51] / 100, 0
                )
            else:
                stopAllSounds()
    save.NONdummies[5] = CustomLists.MapName.indexOf(getCurrentSceneName())
StarSigns(0)
save.OptionsListAccount[3] = 0
save.BlockMovement = 0
save.MinimizeTime = new Date().getTime() / 1000
s = TalentCalc(-7044.5)
save.DummyNumber = s
if "Tutorial" not in getCurrentSceneName():
    s = round(
        2
        + save.GemItemsPurchased[59]
        + floor(save.Tasks[2][2][0] / 2)
    )
else:
    s = round(2 + save.GemItemsPurchased[59])
save.FoodSlotsOwned = s
this._playerMPmaxLocal = 1
this._BlockMessages = 1
runLater(500, null):
    this._BlockMessages = 0
if "Tutorial" not in getCurrentSceneName():
    save.NonCloudsave[0][2] = "N/A"
    if save.OptionsListAccount[13] == 1:
        save.OptionsList[21] = 1
    save.DummyList2 = []
    save.DummyList = []
    save.DummyList.push("Note")
    if FirebaseStorage.getServerVarLoad("SteamEvent") == 1:
        save.DummyList.push(CustomLists.ChatboxMapRandoms[0][0])
    else:
        save.DummyList.push(CustomLists.ChatboxMapRandoms[0][randomInt(0, round(len(CustomLists.ChatboxMapRandoms[0])
          - 1))])
    save.DummyList2.push(save.DummyList)
    i = save.Chat
    i.Map = save.DummyList2
    save.Chat["NumMsgRead*"][0] = 1
    cache.DNSM.ChatYvals.Map = 0
addTileLayer(
    "one",
    Script.engine.getOrderOfLayer(Script.engine.getLayerByName("Fronte")) + 1
)
addTileLayer(
    "two",
    Script.engine.getOrderOfLayer(Script.engine.getLayerByName("one")) + 1
)
addTileLayer(
    "three",
    Script.engine.getOrderOfLayer(Script.engine.getLayerByName("two")) + 1
)
save.MTXpreSelect[0] = 1
save.MTXpreSelect[1] = -1
save.MTXpreSelect[2] = -1
save.MTXpreSelect[3] = -1
if "Tutorial" not in getCurrentSceneName():
    i = CustomMaps.NonAFKscreens
    if not (str(CustomLists.MapName.indexOf(getCurrentSceneName())) in CustomMaps.NonAFKscreens
        or "GrasslandsH" == getCurrentSceneName()):
        save.PreviousMap = CustomLists.MapName.indexOf(getCurrentSceneName())
    if save.Lv0[0] > 25:
        save.OptionsListAccount[6] = 1
    if save.OptionsListAccount[5] < 1:
        save.OptionsListAccount[5] = 1
if save.MenuType2 == 15:
    save.MenuType = 0
    save.MenuType2 = 0
if save.MenuType2 == 2:
    save.MenuType = 0
    save.MenuType2 = 0
runLater(50, null) given e:
    e = cache.DNSM
    if cache.DNSM.ChipBbonusz is set:
        if save.UserInfo[0] != cache.DNSM.ChipBbonusz.PlayerNAME:
            ActionBlock("RecalcChipBonuses", "0", 0, 0)
    else:
        ActionBlock("RecalcChipBonuses", "0", 0, 0)
    save.DummyNumber = WorkbenchStuff("OverkillQTY", -1, 0)
    save.DummyNumber = TalentCalc(-2)
    save.DummyNumber = TalentCalc(-3)
    save.DummyNumber = TalentCalc(-9)
    save.DummyNumber = TalentCalc(-6)
    if "Tutorial" not in getCurrentSceneName():
        save.DummyNumber = TalentEnh(-1)
runLater(150, null) given e:
    save.DummyNumber = TalentCalc(-2)
    save.DummyNumber = TalentCalc(-3)
runLater(450, null) given e:
    save.DummyNumber = TalentCalc(-9)
this._CreateBugSwarm = 0
this._LoadServerTime = 0
if "Tutorial" not in getCurrentSceneName():
    if "Swap" == save.FamilyValuesMap.SwapPlayerStatus
        or "Starting" == save.FamilyValuesMap.SwapPlayerStatus:
        i = save.PlayerDATABASE
        save.AFKtarget = str(i[UserInfo_entry].AFKtarget)
    elif not (save.AFKtarget in CustomLists.MapAFKtargetSide[CustomLists.MapName.indexOf(getCurrentSceneName())]
        or "Cooking" == save.AFKtarget
        and "xSpaceaaTown" == getCurrentSceneName()
        or "ySnowD3" == getCurrentSceneName()
        and ("Marble" == save.AFKtarget or "Tree11" == save.AFKtarget or "Bug11" == save.AFKtarget or "FishEquinox" == save.AFKtarget)
        or "wLavaAhole" == getCurrentSceneName()
        and ("Motherlode" == save.AFKtarget or "MotherlodeTREE" == save.AFKtarget or "MotherlodeFISH" == save.AFKtarget or "Bug14" == save.AFKtarget or "caveB" == save.AFKtarget or "caveC" == save.AFKtarget or "caveD" == save.AFKtarget or "Filler" == save.AFKtarget or "Monument" in save.AFKtarget)):
        save.AFKtarget = str(CustomLists.MapAFKtarget[CustomLists.MapName.indexOf(getCurrentSceneName())])
        if "ForestBOSS" == getCurrentSceneName():
            save.AFKtarget = "plank"
        i = save.PlayerDATABASE
        temp = UserInfo_entry
        temp = i[temp]
        temp.AFKtarget = save.AFKtarget
else:
    save.PlayerHP = 1000
    runLater(100, null) given e:
        save.PlayerHP = PlayerHPmax()
if save.PlayerHP == 15.525:
    runLater(150, null) given e:
        save.PlayerHP = PlayerHPmax()
cache.DNSM.HurtPlayerDN = 1
save.ChatBubbleActors = new StringMap()
save.FamilyValuesMap.SwapPlayerStatus = "Login"
save.InventorySlotsOwned = 16 + Thingies("ExtraInventory", 0, 0)
if len(save.InvBagsUsed) != 0:
    i = save.InvBagsUsed
    temp = save.InvBagsUsed
    temp = keys(temp)
    o = len(temp)
    g = 0
    while g < o:
        d = i[temp[g++]]
        save.InventorySlotsOwned += d
if bun_i_value:
    save.InventorySlotsOwned += 5
r = Engine.engine
save.InventorySlotsOwned = min(112, round(save.InventorySlotsOwned))
save.ChestSlotsOwned = 54
i = save.InvStorageUsed
temp = save.InvStorageUsed
temp = keys(temp)
o = len(temp)
g = 0
while g < o:
    d = i[temp[g++]]
    r = Engine.engine
    save.ChestSlotsOwned += d
temp = floor(2 * save.TowerInfo[4])
for r in range(temp):
    if "LockedInvSpace" == save.ChestOrder[round(save.ChestSlotsOwned + r)]:
        save.ChestOrder[floor(save.ChestSlotsOwned + r)] = "Blank"
        save.ChestQuantity[floor(save.ChestSlotsOwned + r)] = 0
        save.ChestMap[floor(save.ChestSlotsOwned + r)] = new StringMap()
save.ChestSlotsOwned = round(
    save.ChestSlotsOwned + 2
    * save.TowerInfo[4]
)
if bun_i_value:
    save.ChestSlotsOwned = round(save.ChestSlotsOwned + 8)
if save.BundlesReceived.bun_c == 1:
    save.ChestSlotsOwned = round(save.ChestSlotsOwned + 16)
if save.BundlesReceived.bon_a == 1:
    save.ChestSlotsOwned = round(save.ChestSlotsOwned + 20)
save.ChestSlotsOwned = round(
    save.ChestSlotsOwned + 9
    * save.GemItemsPurchased[109]
)
s = round(
    save.ChestSlotsOwned
    + Thingies("ExtraStorage", 0, 0)
)
save.ChestSlotsOwned = s
if save.ChestSlotsOwned > 480:
    for r in range(floor(max(0, round(24 * ceil(save.ChestSlotsOwned / 24) - len(save.ChestOrder))))):
        save.ChestOrder.push("LockedInvSpace")
        save.ChestQuantity.push(0)
        save.ChestMap.push(new StringMap())
    for r in range(floor(max(0, ceil(save.ChestSlotsOwned - 480)))): # walks save.ChestOrder[480..479 + floor(max(0, ceil(save.ChestSlotsOwned - 480)))]
        if "LockedInvSpace" == save.ChestOrder[480 + r]:
            save.ChestOrder[480 + r] = "Blank"
if "TutorialD" != getCurrentSceneName():
    save.PortalSelectedArrow = -1
    save.DummyText = "Arrow"
    createRecycledActor(
        getActorType(112), 10, 10, 1
    )
    save.DummyText = "Person"
    createRecycledActor(
        getActorType(112), 10, 10, 1
    )
createRecycledActor(
    getActorType(179), 0, 0, 0
)
if "Tutorial" not in getCurrentSceneName():
    createRecycledActor(
        getActorType(293),
        save.OptionsListAccount[8],
        save.OptionsListAccount[9], 0
    )
createRecycledActor(
    getActorType(93), 821, 478, 0
)
if len(save.OptionsList) > 8:
    createRecycledActor(
        getActorType(122), save.OptionsList[11][0]
        + getScreenX(), save.OptionsList[11][1]
        + getScreenY(), 0
    )
this._MoveCameraOnce = 0
save.PixelHelperActor[14] = []
save.PixelHelperActor[18] = "none"
this._AFKdistanced = 0
save.AttackQueue = 0
if save.MenuType == 5:
    save.MenuType = 0
    save.MenuType2 = 0
runLater(20, null) given t:
    if save.CurrentMap < 20 or save.CurrentMap > 23:
        this._GenInfoALL[16] = 0
        if save.Lv0[0] < 3 and len(save.GetPlayersUsernames) < 2:
            this._DummyRepeatIndex = 413
            attachImageToHUD(
                addImgInst("LockTut.png"), floor(this._DummyRepeatIndex), 480
            )
            this._GenInfoALL[19] = 0
        if save.CharacterClass == 1 and this._GenInfoALL[16] == 0:
            this._DummyRepeatIndex = 478
            this._GenInfoALL[15] = addImgInst("LockTut.png")
            attachImageToHUD(this._GenInfoALL[15], floor(this._DummyRepeatIndex), 480)
            this._GenInfoALL[16] = 1
        if len(save.GetPlayersUsernames) == 1:
            this._DummyRepeatIndex = 825
            if "Tutorial" not in getCurrentSceneName():
                this._GenInfoALL[20] = addImgInst("Blank.png")
            else:
                this._GenInfoALL[20] = addImgInst("LockTut.png")
            attachImageToHUD(this._GenInfoALL[20], floor(this._DummyRepeatIndex), 480)
            this._GenInfoALL[21] = 1
    else:
        for index8 in range(7):
            this._DummyRepeatIndex = if index8 < 2 then 413
              + 65 * index8 else if index8 < 5 then 619
              + 65 * (index8 - 2) else 825
              + 65 * (index8 - 5)
            attachImageToHUD(
                addImgInst("LockTut.png"), floor(this._DummyRepeatIndex), 480
            )
runLater(2500, null):
    if "Epic_Gamer" != save.UserInfo[0]:
        SaveGamee()
if "Epic_Gamer" != save.UserInfo[0] and "Tutorial" not in getCurrentSceneName():
    runLater(300, null):
        if save.NONdummies[38] != 3.2:
            SteamAchievements()
            save.NONdummies[38] = 3.2
    runLater(500, null) given e:
        e = Engine.engine
        t = save.MonsterDefinitionsGET
        n = str(t[save.AFKtarget].AFKtype).charAt(0).toUpperCase()
        t = save.MonsterDefinitionsGET
        s = str(t[save.AFKtarget].AFKtype)
        t = save.MonsterDefinitionsGET
        n += s.substring(
            1,
            len(str(t[save.AFKtarget].AFKtype)) + 1
        ).toLowerCase() + "temp"
        t = save.MonsterDefinitionsGET
        save.DummyText2 = n + (t[save.AFKtarget].Name + "s")
        if not ("Nothing_s" != save.DummyText2
            and "Nothing__s" != save.DummyText2
            and "Nothings" != save.DummyText2
            and "Nothing" != save.DummyText2):
            e = Engine.engine
            save.DummyText2 = "Idle In W" + floor(save.CurrentMap / 50 + 1) + " Town"
        e = Engine.engine
        save.DummyText2 = StringTools.replace(save.DummyText2, "temp", " ")
        FirebaseStorage.setRich(
            str(CustomLists.WorldServerNames[floor(save.FamilyValuesMap.WorldSelected
              / 20)]),
            round(round(save.FamilyValuesMap.WorldSelected
              - 20 * floor(save.FamilyValuesMap.WorldSelected / 20)
              + 1)),
            save.DummyText2
        )
save.OptionsList[18] = 0
if GlobalTime_value > 120:
    runLater(50, null) given e:
        save.PlayerAutoMoveTOGGLE = 0
        e = save.OtherPlayers
        e[UserInfo_entry].setXVelocity(0)
        e = save.OtherPlayers
        e[UserInfo_entry].setAnimation("0")
        e = save.OtherPlayers
        e[UserInfo_entry].ActorEvents_20._TargetEnemy = null
runLater(200, null) given e:
    save.DummyNumber3 = TotalStats("calcEtcBonuses")
runLater(400, null) given e:
    save.DummyNumber3 = TotalStats("calcEtcBonuses")
    if save.NONdummies[69] == 0:
        save.NONdummies[69] = 1
        save.DummyNumber3 = Gallery("InitializeTrophyBonuses", -1, 0)
        save.DummyNumber3 = Gallery("InitializeNametagBonuses", -1, 0)
        save.DummyNumber = TalentCalc(-7044.5)
runLater(500, null) given t:
    if save.PlayerHP > 0.01 and "Tutorial" not in getCurrentSceneName():
        this._GenInfoALL[4] = GlobalTime_value
        if save.CurrentMap == 120
            and save.TimeAway.GlobalTime > save.TimeAway.Player + 60:
            t = save.TimeAway
            t.Player = save.TimeAway.GlobalTime - 60
        if save.Lv0[0] < 10 and GlobalTime_value < 120 and GlobalTime_value > 10:
            t = save.TimeAway
            t.Player = save.TimeAway.GlobalTime - 121
        t = save.AttackCooldowns
        n = keys(t)
        s = len(n)
        r = 0
        while r < s:
            temp = n[r++]
            t = save.AttackCooldowns
            t[str(temp)] = max(round(save.AttackCooldowns[str(temp)]
              - this._GenInfoALL[4]), 0)
        if Dungon() == -1:
            n = Engine.engine
            t = save.MonsterDefinitionsGET
            i = save.AFKtarget
            save.DummyMap = AFKgains(
                str(t[i].AFKtype),
                save.DummyList
            )
s = 0
GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Player
bun_i_value = save.BundlesReceived.bun_i == 1
while s < 2:
    r = s++
    save.DummyNumber = r
    runLater(1000 * (0.5 + 5 * r), null) given t:
        for i in range(6):
            if i == 0:
                this._DummyText = "Forge"
            elif i == 1:
                this._DummyText = "Cauldron"
            elif i == 2:
                this._DummyText = "Construction"
            elif i == 3:
                this._DummyText = "Cooking"
            elif i == 4:
                this._DummyText = "Pets"
            elif i == 5:
                this._DummyText = "Sailing"
            elif i == 6:
                this._DummyText = "Fillerz"
            i = Engine.engine
            save.DummyNumber3 = save.TimeAway.GlobalTime
              - save.TimeAway[this._DummyText]
            if save.DummyNumber3 > 10:
                AFKcode(
                    this._DummyText,
                    save.DummyNumber3
                )
            i = save.TimeAway
            n = this._DummyText
            i[n] = save.TimeAway.GlobalTime
runLater(500, null) given e:
    if save.OptionsListAccount[7] > 1:
        for index9 in range(floor(min(ceil(save.OptionsListAccount[7] / 2), 15))):
            if save.OptionsListAccount[7] % 2 == 1
                and index9 == floor(save.OptionsListAccount[7] / 2):
                s = ceil(save.OptionsListAccount[7] / 2)
                r = save.OtherPlayers
                r = r[UserInfo_entry].ActorEvents_20._PlayerNode
                temp = save.OtherPlayers
                temp = temp[UserInfo_entry].getXCenter() - 16
                o = save.OtherPlayers
                DropSomething("PremiumGem", 1, 0, index9, s, r, 0, temp, o[UserInfo_entry].ActorEvents_20._PlayerNode)
            else:
                s = ceil(save.OptionsListAccount[7] / 2)
                r = save.OtherPlayers
                r = r[UserInfo_entry].ActorEvents_20._PlayerNode
                temp = save.OtherPlayers
                temp = temp[UserInfo_entry].getXCenter() - 16
                o = save.OtherPlayers
                DropSomething("PremiumGem", 2, 0, index9, s, r, 0, temp, o[UserInfo_entry].ActorEvents_20._PlayerNode)
        if save.SteamAchieve[27] != -1:
            save.SteamAchieve[27] = save.OptionsListAccount[7]
            steamachieve(27, 0)
        save.OptionsListAccount[7] = 0
if save.gemshopCloudsave == 1:
    CloudSAVE()
    save.gemshopCloudsave = 0
if "Tutorial" not in getCurrentSceneName():
    performETCaction("MonsterRespawnTimeReset")
    runLater(200, null):
        performETCaction("MonsterRespawnTimeReset")
        save.NONdummies[50] = Shrine(7 = Undead Shrine)
          + chipBonuses("resp") + EtcBonus("47" = % MOB RESPAWN)
    runPeriodically(5000, null):
        if save.NONdummies[50] != Shrine(7 = Undead Shrine) + chipBonuses("resp") + EtcBonus("47" = % MOB RESPAWN):
            save.NONdummies[50] = Shrine(7 = Undead Shrine)
              + chipBonuses("resp") + EtcBonus("47" = % MOB RESPAWN)
            performETCaction("MonsterRespawnTimeReset")
    for r in range(len(save.LockedSlots)): # walks save.InventoryOrder[0..len(save.LockedSlots) - 1], save.ItemQuantity[0..len(save.LockedSlots) - 1]
        if "Blank" == save.InventoryOrder[r] and save.LockedSlots[r] == 1:
            save.LockedSlots[r] = 0
        if "null" == str(save.InventoryOrder[r]):
            save.InventoryOrder[r] = "Blank"
            save.ItemQuantity[r] = 0
        if null == save.InventoryOrder[r]:
            save.InventoryOrder[r] = "Blank"
            save.ItemQuantity[r] = 0
    if len(save.Number2Letter) < 100:
        for index10 in range(13):
            save.DummyNumber = index10
            for index11 in range(len(CustomLists.TournyStuff[floor(save.DummyNumber)])):
                save.Number2Letter.push(CustomLists.TournyStuff[floor(save.DummyNumber)][index11])
    if len(save.GetPlayersUsernames) >= 2
        and save.QuestComplete.Scripticus13 == 0
        and save.QuestStatus.Scripticus13[0] == 1:
        runLater(250, null) given e:
            save.QuestStatus.Scripticus13[0] = 2
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 25
            if Language() >= 0:
                e = Engine.engine
                t = str(DialogueETC("Lava_Flame2", StringTools.replace(str(CustomLists.RandostuffLANG[floor(Language())][36]), "[", UserInfo_entry), getScreenX()
                  + 280, getScreenY() + 120))
            else:
                e = Engine.engine
                t = str(DialogueETC("Lava_Flame2", "Dang_"
                  + save.UserInfo[0] + ",_you're_really_figuring_things_out_fast!_You_can_quickly_swap_between_your_players_using_the_PLAYERS_button!_Have_fun_specializing_all_your_characters_into_different_classes!", getScreenX()
                  + 280, getScreenY() + 120))
            save.DummyText = t
    runLater(20, null) given e:
        if save.NONdummies[13] == 0 and Dungon() < 1:
            save.NONdummies[13] = 1
            for t in range(3):
                save.DummyNumber = t
                for t in range(8):
                    if "Dung" in str(save.EquipmentOrder[floor(save.DummyNumber)][t]):
                        save.EquipmentOrder[floor(save.DummyNumber)][t] = "Blank"
                        save.EquipmentQuantity[floor(save.DummyNumber)][t] = 0
                        save.EquipmentMap[floor(save.DummyNumber)][t] = new StringMap()
            for t in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1], save.ItemMap[0..floor(save.InventorySlotsOwned) - 1]
                if "Dung" in str(save.InventoryOrder[t]):
                    save.InventoryOrder[t] = "Blank"
                    save.ItemQuantity[t] = 0
                    save.ItemMap[t] = new StringMap()
        elif Dungon() >= 1:
            save.NONdummies[13] = 0
    i = save.PlayerDATABASE
    temp = save.PlayerDATABASE
    temp = keys(temp)
    o = len(temp)
    g = 0
    while g < o:
        d = temp[g++]
        if null != save.PlayerDATABASE[str(d)].SkillLevelsMAX
            and len(save.PlayerDATABASE[str(d)].SkillLevelsMAX) > 1200:
            save.DummyList2 = []
            for index12 in range(875):
                save.DummyList2.push(save.PlayerDATABASE[str(d)].SkillLevelsMAX[index12])
            i = save.PlayerDATABASE[str(d)]
            i.SkillLevelsMAX = FirebaseStorage.deepCopyList(save.DummyList2)
            save.DummyList2 = []
    cache.DNSM.HourlyKillsHealsHRdn2 = 0
    runLater(50, null) given e:
        if len(save.MapMonstersList) != 0:
            e = cache.DNSM
            e.HourlyKillsHealsHRdn2 = HourlyKillRate("Fighting")
                * (HourlyKillRate("SurvivabilityPCT") / 100)
                * AFKgainrates("Fighting")
    runLater(399.99999999999994, null) given e:
        if len(save.MapMonstersList) != 0:
            e = cache.DNSM
            e.HourlyKillsHealsHRdn2 = HourlyKillRate("Fighting")
                * (HourlyKillRate("SurvivabilityPCT") / 100)
                * AFKgainrates("Fighting")
    s = 0
    while s < 6:
        if (r = s++) == 5 and save.Tasks[2][0][0] > 0:
            i = save.PlayerDATABASE
            temp = str(save.GetPlayersUsernames[0])
            if "0" in i[temp].InvBagsUsed:
                i = save.PlayerDATABASE
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    d = temp[g++]
                    save.PlayerDATABASE[str(d)].InvBagsUsed[0] = 1
        if save.Tasks[2][0][0] > r:
            if r == 0:
                temp = save.PlayerDATABASE
                temp = "1" in temp[str(save.GetPlayersUsernames[0])].InvBagsUsed
            else:
                temp = false
            if temp:
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    i = temp[g++]
                    save.PlayerDATABASE[str(i)].InvBagsUsed[1] = 1
            if r == 1:
                temp = save.PlayerDATABASE
                temp = "2" in temp[str(save.GetPlayersUsernames[0])].InvBagsUsed
            else:
                temp = false
            if temp:
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    i = temp[g++]
                    save.PlayerDATABASE[str(i)].InvBagsUsed[2] = 1
            if r == 2:
                temp = save.PlayerDATABASE
                temp = "4" in temp[str(save.GetPlayersUsernames[0])].InvBagsUsed
            else:
                temp = false
            if temp:
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    i = temp[g++]
                    save.PlayerDATABASE[str(i)].InvBagsUsed[4] = 2
            if r == 3:
                temp = save.PlayerDATABASE
                temp = "5" in temp[str(save.GetPlayersUsernames[0])].InvBagsUsed
            else:
                temp = false
            if temp:
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    i = temp[g++]
                    save.PlayerDATABASE[str(i)].InvBagsUsed[5] = 2
            if r == 4:
                r = save.PlayerDATABASE
                r = "7" in r[str(save.GetPlayersUsernames[0])].InvBagsUsed
            else:
                r = false
            if r:
                r = save.PlayerDATABASE
                r = keys(r)
                temp = len(r)
                o = 0
                while o < temp:
                    g = r[o++]
                    save.PlayerDATABASE[str(g)].InvBagsUsed[7] = 2
    save.InventorySlotsOwned = 16 + Thingies("ExtraInventory", 0, 0)
    if len(save.InvBagsUsed) != 0:
        i = save.InvBagsUsed
        temp = save.InvBagsUsed
        temp = keys(temp)
        o = len(temp)
        g = 0
        while g < o:
            d = i[temp[g++]]
            save.InventorySlotsOwned += d
    if bun_i_value:
        save.InventorySlotsOwned += 5
    s = min(112, round(save.InventorySlotsOwned))
    save.InventorySlotsOwned = s
    runLater(200, null) given e:
        if save.QuestComplete.Mutton1 == 1:
            e = save.InvStorageUsed
            if "4" not in save.InvStorageUsed:
                e = save.OtherPlayers
                i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                e = save.OtherPlayers
                s = e[UserInfo_entry].getX()
                e = save.OtherPlayers
                DropSomething("InvStorage5", 1, 0, 0, 1, i, 0, s, e[UserInfo_entry].ActorEvents_20._PlayerNode)
    runLater(200, null):
        performETCaction("LootDropOddsReset")
    if save.CauldronInfo[5][0] < 0:
        save.CauldronInfo[5][0] = 0
    if save.CauldronInfo[5][1] < 0:
        save.CauldronInfo[5][1] = 0
    if save.CauldronInfo[5][2] < 0:
        save.CauldronInfo[5][2] = 0
    if save.CauldronInfo[5][3] < 0:
        save.CauldronInfo[5][3] = 0
    runLater(2000, null) given e:
        for index13 in range(8):
            if index13 == 0:
                save.DummyNumber3 = SkillStats("MiningEfficiency")
            elif index13 == 1:
                i = Engine.engine
                save.DummyNumber3 = SkillStats("ChoppinEfficiency")
            elif index13 == 2:
                i = Engine.engine
                save.DummyNumber3 = SkillStats("FishingEfficiency")
            elif index13 == 3:
                i = Engine.engine
                save.DummyNumber3 = SkillStats("CatchingEfficiency")
            elif index13 == 4:
                i = Engine.engine
                save.DummyNumber3 = SkillStats("TrappingEfficiency")
            elif index13 == 5:
                i = Engine.engine
                save.DummyNumber3 = SkillStats("WorshipEfficiency")
            elif index13 == 6:
                i = Engine.engine
                save.DummyNumber3 = SkillStats("CookingEfficiency")
            else:
                i = Engine.engine
                save.DummyNumber3 = SkillStats("LaboratoryEfficiency")
            if save.DummyNumber3 >= str(CustomLists.TaskDescriptions[1][3][2]).split("|")[floor(save.Tasks[1][1][3])]
                and "." + index13 + ".|" not in str(save.OptionsListAccount[19]):
                save.OptionsListAccount[19] += ("." + index13 + ".|")
if "Tutorial" not in getCurrentSceneName()
    and (save.CurrentMap < 20 or save.CurrentMap > 23):
    bun_c_value = save.BundlesReceived.bun_c != 1
    if save.OptionsListAccount[20] != 10
        and FirebaseStorage.getServerVarLoad("RateAgain") != save.OptionsListAccount[63]:
        save.OptionsListAccount[20] = 1
        save.OptionsListAccount[63] = FirebaseStorage.getServerVarLoad("RateAgain")
    runLater(1000, null):
        save.OptionsList
        if save.OptionsListAccount[26] == 0:
            if save.Lv0[0] > 1999:
                FirebaseStorage.cleanMarkedFiles(true)
                save.OptionsListAccount[26] = 1
            DamageDealed("Max")
            if save.GemsOwned > 1000000:
                FirebaseStorage.cleanMarkedFiles(true)
                save.OptionsListAccount[26] = 4
            if save.PersonalValuesMap.StatList[0] > 1000000000:
                FirebaseStorage.cleanMarkedFiles(true)
                save.OptionsListAccount[26] = 1
            if save.PersonalValuesMap.StatList[1] > 1000000000:
                FirebaseStorage.cleanMarkedFiles(true)
                save.OptionsListAccount[26] = 1
            if save.PersonalValuesMap.StatList[2] > 1000000000:
                FirebaseStorage.cleanMarkedFiles(true)
                save.OptionsListAccount[26] = 1
            if save.PersonalValuesMap.StatList[3] > 1000000000:
                FirebaseStorage.cleanMarkedFiles(true)
                save.OptionsListAccount[26] = 1
        elif save.OptionsListAccount[26] == -67.843:
            save.OptionsListAccount[26] = 0
            FirebaseStorage.cleanMarkedFiles(false)
        elif save.OptionsListAccount[26] == 34:
            save.OptionsListAccount[26] = 35
            FirebaseStorage.cleanMarkedFiles(true)
        if ("EquipmentCape1" in save.EquipmentOrder[0] or "Trophy4" in save.EquipmentOrder[0] or "TestObj5" in save.EquipmentOrder[0] or "TestObj16" in save.EquipmentOrder[0] or "EquipmentWeapons2" in save.EquipmentOrder[0] or "Trophy4" in save.EquipmentOrder[0])
            and "Lava_Flame2" != save.UserInfo[0]:
            FirebaseStorage.cleanMarkedFiles(true)
        elif "Trophy4" == save.EquipmentOrder[0][10]:
            save.UserInfo
    runLater(10, null) given e:
        for index14 in range(len(CustomLists.StarQuests)):
            if str(save.CurrentMap) == CustomLists.StarQuests[index14][0]:
                save.dummyDisplayPopup = "StarSign"
                createRecycledActor(
                    getActorType(53),
                    CustomLists.StarQuests[index14][1] - 8,
                    CustomLists.StarQuests[index14][2] - 40, 0
                )
                getLastCreatedActor().setAnimation("StarSign")
                if save.StarSignProg[index14][1] == 1:
                    getLastCreatedActor().setCurrentFrame(
                        2 * index14 + 1
                    )
                else:
                    getLastCreatedActor().setCurrentFrame(
                        2 * index14
                    )
                break
    runLater(50, null) given e:
        if save.OptionsListAccount[42] == 1
            and "Tutorial" not in getCurrentSceneName()
            and save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Blank > 1:
            save.OptionsListAccount[42] = 0
            save.DummyText = str(GiveItem("ClassSwap", 3))
            save.DummyText = str(GiveItem("ResetBox", 5))
    runLater(1000, null) given e:
        save.DummyList = ReturnClasses(save.CharacterClass)
        if len(save.DummyList) > 1:
            for index15 in range(len(save.DummyList)):
                save.DummyNumber = index15
                for index16 in range(15):
                    if save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(index16 + 15 * (save.DummyList[floor(save.DummyNumber)] - 1))])] == -1:
                        save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(index16
                          + 15 * (save.DummyList[floor(save.DummyNumber)] - 1))])] = 100
    temp = len(save.ChestQuantity)
    for index17 in range(temp): # walks save.ChestQuantity[0..temp - 1], save.ChestOrder[0..temp - 1]
        if save.ChestQuantity[index17] >= 0:
            save.ChestQuantity[index17] = round(save.ChestQuantity[index17])
        else:
            save.ChestOrder[index17] = "Blank"
            save.ChestQuantity[index17] = 0
    if save.Money <= 0:
        save.Money = 0
    if save.MoneyBANK <= 0:
        save.MoneyBANK = 0
    if FirebaseStorage.getServerVarLoad("StarterBundleReset") != save.OptionsListAccount[49]:
        save.OptionsListAccount[49] = FirebaseStorage.getServerVarLoad("StarterBundleReset")
        if bun_c_value:
            if save.OptionsListAccount[49] % 2 == 0:
                save.OptionsListAccount[45] = 86400
            else:
                save.OptionsListAccount[45] = 0
            save.OptionsListAccount[46] = 0
    runLater(20, null) given i:
        if FirebaseStorage.getServerVarLoad("0TwitchLive") == 1
            and save.NONdummies[11] == 0:
            save.PixelHelperActor[2].ActorEvents_167._UIinventory3[11] = addImgInst("TwitchTap.png")
            attachImageToHUD(
                save.PixelHelperActor[2].ActorEvents_167._UIinventory3[11], 0, 0
            )
            save.PixelHelperActor[2].ActorEvents_167._UIinventoryOn3[11] = 1
        elif FirebaseStorage.getServerVarLoad("0TwitchLive") == 2:
            if save.OptionsListAccount[66] != 12 and save.Lv0[0] > 14:
                attachImageToHUD(
                    addImgInst("TwitchTapYT.png"), 0, 0
                )
        elif save.OptionsListAccount[45] > 172800 or save.BundlesReceived.bun_c == 1:
            if save.Lv0[0] > FirebaseStorage.getServerVarLoad("GemPopupLvREQ")
                and save.CurrentMap % 50 == 0
                and save.OptionsListAccount[322] <= 0
                and len(save.GetPlayersUsernames) >= 2:
                if this._GenInfoALL[22] != save.OptionsListAccount[60]:
                    save.OptionsListAccount[60] = this._GenInfoALL[22]
                    if "Blank" != this._GenInfoALL[22]
                        and save.BundlesReceived[str(this._GenInfoALL[22])] != 1:
                        this._GenInfoALL[14] = 1
                        if save.ServerGemsReceived < 3000
                            and save.BundlesReceived.bun_i != 1:
                            this._GenInfoALL[13] = addImgInst("bun_i.png")
                            this._GenInfoALL[22] = "bun_i"
                        elif save.ServerGemsReceived < 4000 and bun_c_value:
                            this._GenInfoALL[13] = addImgInst("bun_c.png")
                            this._GenInfoALL[22] = "bun_c"
                        elif save.ServerGemsReceived < 6000
                            and save.BundlesReceived.bon_a != 1:
                            this._GenInfoALL[13] = addImgInst("bon_a.png")
                            this._GenInfoALL[22] = "bon_a"
                        elif save.ServerGemsReceived < 7000
                            and save.BundlesReceived.bon_f != 1:
                            this._GenInfoALL[13] = addImgInst("bon_f.png")
                            this._GenInfoALL[22] = "bon_f"
                        attachImageToHUD(this._GenInfoALL[13], 20, -200)
                        moveImageTo(this._GenInfoALL[13], 20, 20, 0.7, Easing.quadOut)
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 13
                        s = CustomMaps.GemPopupBundleMessages
                        if str(this._GenInfoALL[22]) in CustomMaps.GemPopupBundleMessages:
                            temp = StringTools.replace(
                                StringTools.replace(str(CustomMaps.GemPopupBundleMessages[str(this._GenInfoALL[22])]), "{", UserInfo_entry), "}",
                                str(save.GemsOwned)
                            )
                            s = save.ItemDefinitionsGET
                            s = str(DialogueETC("Lava_Flame2", StringTools.replace(temp, "+", str(s[str(save.EquipmentOrder[0][0])].displayName)), getScreenX()
                              + 130, getScreenY() + 330))
                            save.DummyText = s
                            attachImageToHUD(this._GenInfoALL[23], 735, -200)
                            moveImageTo(this._GenInfoALL[23], 735, 20, 4.5, Easing.expoIn)
                        else:
                            save.DummyText = str(DialogueETC("Lava_Flame2", "Hey._Playing_some_IdleOn?_Heh_nice.", getScreenX()
                              + 130, getScreenY() + 330))
                        runLater(21000, null):
                            fadeImageTo(this._GenInfoALL[13], 0, 6, Easing.linear)
                            fadeImageTo(this._GenInfoALL[23], 0, 6, Easing.linear)
                            runLater(6000, null):
                                this._GenInfoALL[14] = 0
                elif save.OptionsListAccount[118] != FirebaseStorage.getServerVarLoad("LtdShopNum"):
                    save.OptionsListAccount[118] = FirebaseStorage.getServerVarLoad("LtdShopNum")
                    runLater(1600, null):
                        pass
                    this._GenInfoALL[14] = 2
                    this._GenInfoALL[13] = addImgInst("MTXshopPica5.png")
                    attachImageToHUD(this._GenInfoALL[13], -200, 20)
                    moveImageTo(this._GenInfoALL[13], 20, 20, 0.7, Easing.quadOut)
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 16
                    save.DummyText = str(DialogueETC("Lava_Flame2", "New_Limited_Time_gemshop_items_are_HERE!_Dont_forget,_one_of_them_is_freeeee!", getScreenX()
                      + 230, getScreenY() + 185))
                    runLater(15000, null):
                        fadeImageTo(this._GenInfoALL[13], 0, 6, Easing.linear)
                        runLater(6000, null):
                            this._GenInfoALL[14] = 0
        elif save.OptionsListAccount[45] < 172800
            and bun_c_value
            and save.Lv0[0] > 18
            and save.CurrentMap % 50 == 0
            and save.OptionsListAccount[322] <= 0
            and len(save.GetPlayersUsernames) >= 2
            and save.OptionsListAccount[79] != 1.7:
            save.OptionsListAccount[79] = 1.7
            this._GenInfoALL[13] = addImgInst("bun_c.png")
            this._GenInfoALL[22] = "bun_c"
            this._GenInfoALL[14] = 1
            attachImageToHUD(this._GenInfoALL[13], 20, -200)
            moveImageTo(this._GenInfoALL[13], 20, 20, 0.7, Easing.quadOut)
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 10
            temp = StringTools.replace(
                StringTools.replace(str(CustomMaps.GemPopupBundleMessages.bun_c), "{", UserInfo_entry), "}",
                str(save.GemsOwned)
            )
            s = save.ItemDefinitionsGET
            s = str(DialogueETC("Lava_Flame2", StringTools.replace(temp, "+", str(s[str(save.EquipmentOrder[0][0])].displayName)), getScreenX()
              + 130, getScreenY() + 330))
            save.DummyText = s
            runLater(11000, null):
                fadeImageTo(this._GenInfoALL[13], 0, 6, Easing.linear)
                runLater(6000, null):
                    this._GenInfoALL[14] = 0
    save.DummyNumber = Shrine(-1 = Primordial Shrine)
    runLater(50, null) given e:
        save.DummyNumber = Shrine(-1 = Primordial Shrine)
    runLater(150, null) given e:
        save.DummyNumber = Shrine(-1 = Primordial Shrine)
if "Tutorial" not in getCurrentSceneName():
    if save.KillsLeft2Advance[100][0] == 1
        and save.NPCdialogue.Carpenter_Cardinal > 1.5:
        save.KillsLeft2Advance[100][0] = 0
    ("On" == str(eventStatus())) = save.Lv0[0] > 29
    runLater(50, null):
        if save.TowerInfo[0] > 0:
            save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "lm"
            save.PixelHelperActor[8].shout("_customEvent_WorkbenchStuff2")
    runLater(100, null) given e:
        if save.CurrentMap == 16:
            t = CustomLists.MapAFKtarget.indexOf("slimeG")
            save.DummyNumber3 = t
            save.DummyNumber4 = 0
            if save.DummyNumber3 >= 0:
                t = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                save.DummyNumber4 = t
                e = save.PlayerDATABASE
                i = keys(e)
                n = len(i)
                s = 0
                while s < n:
                    t = i[s++]
                    if save.UserInfo[0] != t:
                        e = Engine.engine
                        save.DummyNumber4 += (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(t)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            if save.DummyNumber4 >= 25000:
                Reg_ach_add_status(20, 1)
        elif save.CurrentMap == 51:
            t = CustomLists.MapAFKtarget.indexOf("jarSand")
            save.DummyNumber3 = t
            save.DummyNumber4 = 0
            if save.DummyNumber3 >= 0:
                t = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                save.DummyNumber4 = t
                e = save.PlayerDATABASE
                i = keys(e)
                n = len(i)
                s = 0
                while s < n:
                    t = i[s++]
                    if save.UserInfo[0] != t:
                        e = Engine.engine
                        save.DummyNumber4 += (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(t)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            if save.DummyNumber4 >= 250000:
                Reg_ach_add_status(95, 1)
    runLater(2000, null):
        if save.Lv0[20] >= 1:
            ActionBlock("ReSync_Skill_Type_N1", "non", 20, 0)
    runLater(100, null) given e:
        if save.TimeAway.BookLib > WorkbenchStuff("BookReqTime", 0, 0):
            e = save.TimeAway
            e.BookLib = save.TimeAway.BookLib - WorkbenchStuff(
                "BookReqTime", 0, 0
            )
            save.OptionsListAccount[55] = round(save.OptionsListAccount[55] + 1)
    runLater(100, null):
        if save.AchieveReg[97 = Coarse Cards] != -1
            and RunCodeOfTypeXforThingY("CardLv", "coconut") >= 2
            and RunCodeOfTypeXforThingY("CardLv", "sandcastle") >= 2
            and RunCodeOfTypeXforThingY("CardLv", "pincermin") >= 2
            and RunCodeOfTypeXforThingY("CardLv", "potato") >= 2:
            Reg_ach_add_status(97, 1)
        if save.QuestComplete.Walupiggy4 == 1:
            Reg_ach_add_status(115, 1)
        if save.CurrentMap == 50:
            save.NONdummies[31] = save.TimeAway.GlobalTime
        elif PlayerSpeedBonus() < 11.32:
            if save.CurrentMap == 65
                and RunCodeOfTypeXforThingY("KillroyRoom", "0") == 0
                and save.TimeAway.GlobalTime - save.NONdummies[31] < 120
                and PlayerSpeedBonus() < 11.32:
                Reg_ach_add_status(98, 1)
        else:
            save.NONdummies[31] = save.TimeAway.GlobalTime - 200
    runLater(50, null) given e:
        if save.QuestComplete.Masterius1 == 0
            and save.QuestStatus.Masterius1[0] == 0
            and save.CharacterClass == 25:
            if save.NONdummies[66] != 0:
                if save.CurrentMap == save.NONdummies[66]:
                    save.DummyText = "Look,_over_there!_Quickly,_strike_them_down_before_they_flee!"
                    save.DummyNumber = randomInt(
                        1,
                        floor(max(1, getValueForScene(save.SceneEvents_n, "_NumberOfNodes")
                          - 2))
                    )
                    CreateMonster(
                        "reindeer",
                        save.DummyNumber,
                        randomInt(
                            floor(save.NodeX[floor(save.DummyNumber)]),
                            floor(
                                save.NodeLength[floor(save.DummyNumber)] - 50
                            )
                        ) + 50
                    )
                elif abs(save.CurrentMap - save.NONdummies[66]) < 3:
                    save.DummyText = "The_reindeer_is_very_close_by..."
                elif abs(save.CurrentMap - save.NONdummies[66]) < 5:
                    save.DummyText = "The_reindeer_is_near..."
                elif abs(save.CurrentMap - save.NONdummies[66]) < 12:
                    save.DummyText = "The_reindeer_is_somewhere_around_here..."
                elif floor(save.NONdummies[66] / 50) == floor(save.CurrentMap / 50):
                    save.DummyText = "I_feel_their_presence_somewhere_in_this_world..."
                else:
                    save.DummyText = "There_are_no_signs_here..."
                save.DummyNumber = 5
            else:
                if save.CurrentMap == 250:
                    save.NONdummies[66] = "31 28 64 112 117 162 213 211".split(" ")[randomInt(0, 7)]
                    save.DummyText = "I've_been_tracking_the_Spirit_Reindeer_for_many_moons..._lets_visit_all_corners_of_the_IdleOn_world,_and_I_will_help_find_them!"
                else:
                    save.DummyText = "Let's_discuss_more_at_the_Spirited_Valley_town_in_World_6..._remember,_no_teleporting!"
                save.DummyNumber = 13
            save.DummyText3 = "KillDialogueEarly"
            save.DummyText = str(DialogueETC("Inner_Voice", save.DummyText, Player("actor")[0].getX()
              - 65, Player("actor")[0].getY()
              - 35))
    runLater(2000, null) given e:
        if save.OptionsListAccount[520] == 1 and FirebaseStorage.isElectron() == 1:
            save.OptionsListAccount[520] = 2
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 10
            t = str(DialogueETC("Lava_Flame2", "Yooo_"
              + save.UserInfo[0] + "_you_made_it_to_Steam!_Here's_your_2000_Gems,_have_fun_dog", 350, 120))
            save.DummyText2 = t
            e = 0
            while e < 20:
                e += 1
                t = randomInt(0, 960)
                i = save.OtherPlayers
                DropSomething("PremiumGem", 100, 0, 0, 0, 0, 0, t, i[UserInfo_entry].ActorEvents_20._PlayerNode)
    runLater(2000, null):
        save.OptionsListAccount
this.addListener(
    Script.engine.whenFocusChanged,
    v(this, this._event_Focus)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_servertime)
)
this.addListener(
    Script.engine.whenFocusChanged,
    v(this, this._event_Focus2)
)
runPeriodically(
    250,
    v(this, this._event_Forge), null
)
runPeriodically(
    30000,
    v(this, this._event_SAVING), null
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_MultiplayerCheck)
)
runPeriodically(
    5000,
    v(this, this._event_Every5secs), null
)
runPeriodically(
    1000,
    v(this, this._event_Every1sec), null
)
runPeriodically(
    250,
    v(this, this._event_Every025secs), null
)
runPeriodically(
    50,
    v(this, this._event_Every005Seconds), null
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_ClickonotherPlayer)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_MoveNodesNEW)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_OffscreenPortals)
)
this.addListener(
    Script.engine.whenAnyKeyReleased,
    v(this, this._event_PChotkeys)
)
this.addListener(
    Script.engine.whenAnyKeyPressed,
    v(this, this._event_KeyboardMovement)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_KeyboardMovement2)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_CloseUIs)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_AttackQueue)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_AttackInputs)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_RateGame)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_CAMERAFlexible)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Ropes)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_ExpType)
)
```

**Uses:** `AFKcode`, `AFKgainrates`, `AFKgains`, `ActionBlock`, `CloudSAVE`, `CreateMonster`, `DamageDealed`, `DialogueETC`, `DropSomething`, `Dungon`, `EtcBonus`, `Gallery`, `GiveItem`, `HourlyKillRate`, `Language`, `Player`, `PlayerHPmax`, `PlayerSpeedBonus`, `Reg_ach_add_status`, `ReturnClasses`, `RunCodeOfTypeXforThingY`, `SaltLick`, `SaveGamee`, `Shrine`, `SkillStats`, `StarSigns`, `SteamAchievements`, `TalentCalc`, `TalentEnh`, `Thingies`, `TotalStats`, `WorkbenchStuff`, `addImgInst`, `addListener`, `charAt`, `chipBonuses`, `eventStatus`, `getLayerByName`, `getOrderOfLayer`, `getTime`, `getX`, `getXCenter`, `getY`, `indexOf`, `performETCaction`, `push`, `setAnimation`, `setCurrentFrame`, `setXVelocity`, `shout`, `split`, `steamachieve`, `substring`, `toLowerCase`, `toUpperCase`, `v`  
**Reads:** `AFKtarget`, `AchieveReg`, `AttackCooldowns`, `AttackQueue`, `BlockMovement`, `BundlesReceived`, `CauldronInfo`, `CharacterClass`, `Chat`, `ChatBubbleActors`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `ChestSlotsOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyList`, `DummyList2`, `DummyMap`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyNumbersStatManager`, `DummyText`, `DummyText2`, `DummyText3`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `FamilyValuesMap`, `FoodSlotsOwned`, `GemItemsPurchased`, `GemsOwned`, `GetPlayersUsernames`, `InvBagsUsed`, `InvStorageUsed`, `InventoryOrder`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `KillsLeft2Advance`, `LockedSlots`, `Lv0`, `MTXpreSelect`, `MapMonstersList`, `MenuType`, `MenuType2`, `MinimizeTime`, `Money`, `MoneyBANK`, `MonsterDefinitionsGET`, `NONdummies`, `NPCdialogue`, `NodeLength`, `NodeX`, `NodeY`, `NonCloudsave`, `Number2Letter`, `ObolInventoryMap`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PersonalValuesMap`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerDATABASE`, `PlayerHP`, `PortalSelectedArrow`, `PreviousMap`, `QuestComplete`, `QuestStatus`, `SaltLick`, `SceneEvents_n`, `ServerGemsReceived`, `SkillLevelsMAX`, `StarSignProg`, `SteamAchieve`, `Tasks`, `TimeAway`, `TowerInfo`, `UserInfo`, `dummyDisplayPopup`, `gemshopCloudsave`  
