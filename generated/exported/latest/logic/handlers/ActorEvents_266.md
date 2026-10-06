# ActorEvents_266

12 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customBlock_ClearLocalData](#_customblock_clearlocaldata)
- [_customBlock_OnPlayStart2](#_customblock_onplaystart2)
- [_customBlock_OnPlayStart3](#_customblock_onplaystart3)
- [_customBlock_OnPlayStart4](#_customblock_onplaystart4)
- [_customBlock_ProgressStarsign](#_customblock_progressstarsign)
- [_customBlock_QuestComplete](#_customblock_questcomplete)
- [_customBlock_StarSigns](#_customblock_starsigns)
- [_customBlock_WhenUPressPlayButton](#_customblock_whenupressplaybutton)
- [_customBlock_changemonsterDEF](#_customblock_changemonsterdef)
- [_customBlock_initialize1](#_customblock_initialize1)
- [_customBlock_initialize2](#_customblock_initialize2)
- [_customBlock_initialize3](#_customblock_initialize3)

---

### _customBlock_ClearLocalData

**Tables:** `Hints`, `Hints[*]`

```python
save.CloudsaveTimer = 0
save.PlayerDATABASE = new StringMap()
save.NonCloudsave = []
save.BundlesReceived = new StringMap()
cache.DNSM = new StringMap()
save.LockedSlots = []
save.TalPresetLISTS = []
save.TalPresetATTACKS = []
save.CardPreset = []
cache.DNSM = new StringMap()
save.DamagePixels = []
save.dummyActor = []
save.OtherPlayers = new StringMap()
save.OriginPixelActor = []
save.PixelHelperActor = []
save.PlayerImgInst = []
save.Player = []
save.MapMonstersList = []
save.ItemGetPixelQueue = []
save.DummyListDMGpixel = []
save.DummyList = []
save.DummyList2 = []
save.DummyList3 = []
save.ChatBubbleActors = new StringMap()
save.ItemDefinitionsGET = new StringMap()
save.MonsterDefinitionsGET = new StringMap()
save.DialogueDefGET = new StringMap()
save.TimeAway = new StringMap()
save.DummyNumber3 = 713423
save.AnvilCraftStatus = []
save.BGselected = 0
save.BGunlocked = []
save.BGunlocked.push(1)
save.DoOnceREAL = 0
save.BossInfo = []
save.BribeStatus = []
save.BugInfo = []
save.CauldronBubbles = []
save.CauldronP2W = []
save.ChestMap = []
save.ChestOrder = []
save.ChestQuantity = []
for e in range(168): # walks save.ChestOrder[0..167]
    if null == save.ChestOrder[e]:
        if e < 24:
            save.ChestOrder.push("Blank")
        else:
            save.ChestOrder.push("LockedInvSpace")
        save.ChestQuantity.push(0)
        save.ChestMap.push(new StringMap())
save.CurrenciesOwned = new StringMap()
save.ForgeIntervalProgress = []
save.ForgeIntervalProgress[0] = 0
save.ForgeIntervalProgress[1] = 0
save.ForgeIntervalProgress[2] = 0
save.ForgeIntervalProgress[3] = 0
save.ForgeIntervalProgress[4] = 0
save.ForgeIntervalProgress[5] = 0
save.ForgeIntervalProgress[6] = 0
save.ForgeIntervalProgress[7] = 0
save.ForgeIntervalProgress[8] = 0
save.ForgeIntervalProgress[9] = 0
save.ForgeIntervalProgress[10] = 0
save.ForgeIntervalProgress[11] = 0
save.ForgeIntervalProgress[12] = 0
save.ForgeIntervalProgress[13] = 0
save.ForgeIntervalProgress[14] = 0
save.ForgeIntervalProgress[15] = 0
save.ForgeItemOrder = []
t = []
e = Engine.engine
save.ForgeItemQuantity = t
for e in range(48): # walks save.ForgeItemOrder[0..47], save.ForgeItemQuantity[0..47]
    save.ForgeItemOrder[e] = "Blank"
    save.ForgeItemQuantity[e] = 0
save.FurnaceLevels = []
save.FurnaceLevels.push(1)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FurnaceLevels.push(0)
save.FamilyValuesMap = new StringMap()
save.GemItemsPurchased = []
save.GemsOwned = 0
save.GemsPacksPurchased = []
t = []
e = Engine.engine
save.HintStatus = t
for e in range(len(CustomLists.Hints)):
    save.DummyNumber4 = e
    if e >= len(save.HintStatus):
        save.HintStatus.push([])
    for index in range(len(CustomLists.Hints[floor(save.DummyNumber4)])):
        if index >= len(save.HintStatus[floor(save.DummyNumber4)]):
            save.HintStatus[floor(save.DummyNumber4)].push(-1)
save.InvStorageUsed = new StringMap()
save.MoneyBANK = 0
save.ObolInventoryOrder = []
save.ObolInventorySlotsOwned = []
save.ObolInventorySlotsOwned.push(5)
save.ObolInventorySlotsOwned.push(4)
save.ObolInventorySlotsOwned.push(3)
save.ObolInventorySlotsOwned.push(2)
save.OptionsListAccount = []
save.ObolEquippedOrder = []
save.PostOfficeInfo = []
t = []
e = Engine.engine
save.ShopStock = t
n = len(CustomLists.ShopQTY())
for e in range(n):
    save.DummyNumber = e
    save.DummyList = []
    for index2 in range(len(CustomLists.ShopQTY()[floor(save.DummyNumber)])):
        save.DummyList.push(CustomLists.ShopQTY()[floor(save.DummyNumber)][index2])
    save.ShopStock.push(save.DummyList)
save.StampLevel = []
t = []
e = Engine.engine
save.StampLevelMAX = t
if len(save.StampLevel) == 0:
    save.StampLevel.push([])
    save.StampLevel.push([])
    save.StampLevel.push([])
    save.StampLevelMAX.push([])
    save.StampLevelMAX.push([])
    save.StampLevelMAX.push([])
    save.StampLevelMAX[0][0] = 5
    save.StampLevelMAX[0][1] = 5
    save.StampLevelMAX[1][0] = 5
    save.StampLevelMAX[1][1] = 5
save.StarSignsUnlocked = new StringMap()
save.StarSignsUnlocked.The_Buff_Guy = 1
save.StarSignsUnlocked.Flexo_Bendo = 1
save.StarSignsUnlocked.The_Book_Worm = 1
save.StarSignsUnlocked.The_Fuzzy_Dice = 1
save.TimeAway = new StringMap()
save.CauldronInfo = []
save.ObolEquippedOrder = []
save.ObolEquippedMap = []
save.DummyList = []
t = []
e = Engine.engine
save.DummyList2 = t
i = 0
while i < 21:
    i += 1
    save.DummyList.push("Blank")
    e = Engine.engine
    save.DummyMap = new StringMap()
    save.DummyList2.push(save.DummyMap)
save.ObolEquippedOrder.push(save.DummyList)
save.ObolEquippedMap.push(save.DummyList2)
save.DummyList = []
t = []
e = Engine.engine
save.DummyList2 = t
i = 0
while i < 24:
    i += 1
    save.DummyList.push("Blank")
    e = Engine.engine
    save.DummyMap = new StringMap()
    save.DummyList2.push(save.DummyMap)
save.ObolEquippedOrder.push(save.DummyList)
save.ObolEquippedMap.push(save.DummyList2)
save.DummyList = []
save.DummyList2 = []
save.DummyList.push("Blank")
save.DummyMap = new StringMap()
save.DummyList2.push(save.DummyMap)
save.DummyList.push("Blank")
save.DummyMap = new StringMap()
save.DummyList2.push(save.DummyMap)
save.DummyList.push("Blank")
save.DummyMap = new StringMap()
save.DummyList2.push(save.DummyMap)
save.ObolEquippedOrder.push(save.DummyList)
save.ObolEquippedMap.push(save.DummyList2)
save.DummyList = []
save.DummyList2 = []
save.DummyList.push("Blank")
save.DummyMap = new StringMap()
save.DummyList2.push(save.DummyMap)
save.ObolEquippedOrder.push(save.DummyList)
save.ObolEquippedMap.push(save.DummyList2)
save.DummyList = []
save.DummyList2 = []
save.ObolInventoryOrder = []
t = []
e = Engine.engine
save.ObolInventoryMap = t
for e in range(4):
    save.DummyNumber = e
    t = []
    e = Engine.engine
    save.DummyList = t
    save.DummyList2 = []
    n = 0
    while n < floor(4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber)]):
        n += 1
        save.DummyList.push("Blank")
        e = Engine.engine
        save.DummyMap = new StringMap()
        save.DummyList2.push(save.DummyMap)
    if len(save.DummyList) < 16:
        e = 0
        while e < (16 - len(save.DummyList)):
            e += 1
            save.DummyList.push("LockedInvSpace")
            save.DummyMap = new StringMap()
            save.DummyList2.push(save.DummyMap)
    else:
        save.DummyList.push("LockedInvSpace")
        save.DummyMap = new StringMap()
        save.DummyList2.push(save.DummyMap)
        save.DummyList.push("LockedInvSpace")
        save.DummyMap = new StringMap()
        save.DummyList2.push(save.DummyMap)
        save.DummyList.push("LockedInvSpace")
        save.DummyMap = new StringMap()
        save.DummyList2.push(save.DummyMap)
        save.DummyList.push("LockedInvSpace")
        n = Engine.engine
        save.DummyMap = new StringMap()
        save.DummyList2.push(save.DummyMap)
    save.ObolInventoryOrder.push(save.DummyList)
    save.ObolInventoryMap.push(save.DummyList2)
save.Cards = []
save.Tasks = []
t = []
save.GuildTasks = t
if len(save.GuildTasks) == 0:
    t = []
    save.DummyList2 = t
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.GuildTasks.push(save.DummyList2)
    i = 0
    while i < 9:
        i += 1
        t = []
        e = Engine.engine
        save.DummyList2 = t
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.GuildTasks.push(save.DummyList2)
for e in range(9): # walks save.GuildTasks[1..9]
    save.GuildTasks[e + 1][0] = if e < 5 then e
      + 3 * floor(e / 3) else round(e - 2 + 15 * floor(e / 8))
    save.GuildTasks[e + 1][1] = 0
    save.GuildTasks[e + 1][2] = 0
save.StarSignProg = []
save.SteamAchieve = []
save.ServerGemsReceived = 0
save.Refinery = []
save.TotemInfo = []
save.PrayersUnlocked = []
save.PlayerStuff = []
save.CogOrder = []
save.CogMap = []
save.FlagsPlaced = []
save.TowerInfo = []
save.FlagUnlock = []
save.ShrineInfo = []
save.Printer = []
save.SaltLick = []
save.StatueG = []
save.ArcadeUpg = []
save.ArcUnclaim = new StringMap()
save.AchieveReg = []
save.DungUpg = []
save.Captains = []
save.Boats = []
save.Sailing = []
save.Gaming = []
save.Divinity = []
save.Atoms = []
save.PrinterXtra = []
save.Rift = []
save.WeeklyBoss = new StringMap()
save.Dream = []
save.FarmPlot = []
save.FarmCrop = new StringMap()
save.FarmUpg = []
save.Ninja = []
save.Summon = []
save.KRbest = new StringMap()
save.Holes = []
save.Grimoire = []
save.Ribbon = []
save.UpgVault = []
save.Jars = []
save.Compass = []
save.Arcane = []
save.Spelunk = []
save.Bubba = []
save.Research = []
save.GreenStacks = []
save.CookMaster = []
save.RoyalG = []
save.RoyalMaps = []
```

**Uses:** `push`  
**Reads:** `AchieveReg`, `AnvilCraftStatus`, `ArcUnclaim`, `ArcadeUpg`, `Arcane`, `Atoms`, `BGselected`, `BGunlocked`, `Boats`, `BossInfo`, `BribeStatus`, `Bubba`, `BugInfo`, `BundlesReceived`, `Captains`, `CardPreset`, `Cards`, `CauldronBubbles`, `CauldronInfo`, `CauldronP2W`, `ChatBubbleActors`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `CloudsaveTimer`, `CogMap`, `CogOrder`, `Compass`, `CookMaster`, `CurrenciesOwned`, `CustomLists`, `DNSM`, `DamagePixels`, `DialogueDefGET`, `Divinity`, `DoOnceREAL`, `Dream`, `DummyList`, `DummyList2`, `DummyList3`, `DummyListDMGpixel`, `DummyMap`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyNumbersStatManager`, `DungUpg`, `FamilyValuesMap`, `FarmCrop`, `FarmPlot`, `FarmUpg`, `FlagUnlock`, `FlagsPlaced`, `ForgeIntervalProgress`, `ForgeItemOrder`, `ForgeItemQuantity`, `FurnaceLevels`, `Gaming`, `GemItemsPurchased`, `GemsOwned`, `GemsPacksPurchased`, `GreenStacks`, `Grimoire`, `GuildTasks`, `HintStatus`, `Holes`, `InvStorageUsed`, `ItemDefinitionsGET`, `ItemGetPixelQueue`, `Jars`, `KRbest`, `LockedSlots`, `MapMonstersList`, `MoneyBANK`, `MonsterDefinitionsGET`, `Ninja`, `NonCloudsave`, `ObolEquippedMap`, `ObolEquippedOrder`, `ObolInventoryMap`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `Player`, `PlayerDATABASE`, `PlayerImgInst`, `PlayerStuff`, `PostOfficeInfo`, `PrayersUnlocked`, `Printer`, `PrinterXtra`, `Refinery`, `Research`, `Ribbon`, `Rift`, `RoyalG`, `RoyalMaps`, `Sailing`, `SaltLick`, `ServerGemsReceived`, `ShopStock`, `ShrineInfo`, `Spelunk`, `StampLevel`, `StampLevelMAX`, `StarSignProg`, `StarSignsUnlocked`, `StatueG`, `SteamAchieve`, `Summon`, `TalPresetATTACKS`, `TalPresetLISTS`, `Tasks`, `TimeAway`, `TotemInfo`, `TowerInfo`, `UpgVault`, `WeeklyBoss`, `dummyActor`  

### _customBlock_OnPlayStart2

**Tables:** `AchSteam2Reg[*]`, `ItemToCraftNAME[2]`, `ItemToCraftNAME[3]`, `ItemToCraftNAME[4]`, `MapDetails[*][0][0]`, `PetStats[0]`, `PetStats[1]`, `PetStats[2]`, `ShopQTY[5]`, `ShopQTY[5][*]`, `ShopQTY[6]`, `ShopQTY[6][*]`, `SteamAchieves[*][0]`

```python
if save.DoOnceREAL < 55:
    save.DoOnceREAL = 55.5
    for t in range(50): # walks save.SteamAchieve[0..49]
        if save.SteamAchieve[t] >= CustomLists.SteamAchieves[t][0]:
            save.SteamAchieve[t] = -1
    for t in range(len(save.SteamAchieve)):
        if save.SteamAchieve[t] == -1:
            save.AchieveReg[floor(CustomLists.AchSteam2Reg[t])] = -1
if save.DoOnceREAL < 56:
    save.DoOnceREAL = 56.5
    for t in range(len(save.PostOfficeInfo[1])):
        if len(save.PostOfficeInfo[1][t]) < 3:
            save.PostOfficeInfo[1][t].push(0)
    e = 0
    while e < len(save.PostOfficeInfo[2]):
        t = e
        e += 1
        if t > 2:
            save.PostOfficeInfo[2][t][4] = "Blank"
            save.PostOfficeInfo[2][t][6] = "Blank"
if save.DoOnceREAL < 57:
    save.DoOnceREAL = 57.5
if save.DoOnceREAL < 58:
    save.DoOnceREAL = 58.5
    save.HintStatus.push([])
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
    save.HintStatus[3].push(-1)
if save.DoOnceREAL < 60:
    save.DoOnceREAL = 60.5
    n = save.TimeAway
    n.Cooking = save.TimeAway.GlobalTime
    n = save.TimeAway
    n.Pets = save.TimeAway.GlobalTime
if save.DoOnceREAL < 61:
    save.DoOnceREAL = 61.5
    if len(save.OptionsListAccount) < 101:
        e = 0
        while e < round(101 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 63:
    save.DoOnceREAL = 63.5
if save.DoOnceREAL < 65:
    save.DoOnceREAL = 65.5
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        for index in range(13):
            save.PlayerDATABASE[str(o)].KillsLeft2Advance[151
              + index][0] = CustomLists.MapDetails[151
              + index][0][0]
if save.DoOnceREAL < 66:
    save.DoOnceREAL = 66.5
    if len(save.AnvilCraftStatus) < 3:
        save.AnvilCraftStatus.push([])
        for index2 in range(len(CustomLists.ItemToCraftNAME[2])):
            save.AnvilCraftStatus[2].push(-1)
            if index2 < 4 or index2 >= 22 and index2 < 28 or index2 == 47:
                save.AnvilCraftStatus[2].push(0)
            else:
                save.AnvilCraftStatus[2].push(-1)
    if len(save.AnvilCraftStatus) < 4:
        save.AnvilCraftStatus.push([])
    else:
        save.AnvilCraftStatus[3] = []
    e = 0
    while e < len(CustomLists.ItemToCraftNAME[3]):
        e += 1
        save.AnvilCraftStatus[3].push(-1)
    save.AnvilCraftStatus[3][0] = 0
    save.AnvilCraftStatus[3][1] = 0
    save.AnvilCraftStatus[3][2] = 0
    save.AnvilCraftStatus[3][3] = 0
    save.AnvilCraftStatus[3][26] = 0
    save.AnvilCraftStatus[3][27] = 0
    save.AnvilCraftStatus[3][51] = 0
if save.DoOnceREAL < 70:
    save.DoOnceREAL = 70.5
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        for index3 in range(15):
            save.PlayerDATABASE[str(o)].KillsLeft2Advance[151
              + index3][0] = CustomLists.MapDetails[151
              + index3][0][0]
    if save.OptionsListAccount[47] > 9:
        save.OptionsListAccount[47] = 9
if save.DoOnceREAL < 74:
    for t in range(12):
        n = save.InvStorageUsed
        if str(round(30 + t)) in save.InvStorageUsed:
            save.InvStorageUsed[str(round(30 + t))] = 9
    if len(save.ShopStock) < 6:
        save.DummyList = []
        for index4 in range(len(CustomLists.ShopQTY[5])):
            save.DummyList.push(CustomLists.ShopQTY[5][index4])
        save.ShopStock.push(save.DummyList)
    s = []
    save.DummyList = s
    for t in range(len(save.PrayersUnlocked)):
        if save.PrayersUnlocked[t] > WorkbenchStuff("PrayerMaxLv", t, 0):
            if t == 1:
                save.Printer = []
                save.Printer.push(0)
                save.Printer.push(0)
                save.Printer.push(0)
                save.Printer.push(0)
                save.Printer.push(0)
                s = 0
                while s < 18:
                    s += 1
                    save.Printer.push("Blank")
                    save.Printer.push(0)
                    save.Printer.push("Blank")
                    save.Printer.push(0)
                    save.Printer.push("Blank")
                    save.Printer.push(0)
                    save.Printer.push("Blank")
                    save.Printer.push(0)
                    save.Printer.push("Blank")
                    save.Printer.push(0)
                    save.Printer.push("Blank")
                    save.Printer.push(0)
                    save.Printer.push("Blank")
                    save.Printer.push(0)
            save.PrayersUnlocked[t] = WorkbenchStuff("PrayerMaxLv", t, 0)
    save.OptionsListAccount[93] = 1
    save.DoOnceREAL = 74.5
if save.DoOnceREAL < 75:
    save.DoOnceREAL = 75.5
    for index5 in range(3):
        i = keys(save.PlayerDATABASE)
        r = len(i)
        temp = 0
        while temp < r:
            o = i[temp++]
            save.PlayerDATABASE[str(o)].Lv0[10 + index5] = 0
            save.PlayerDATABASE[str(o)].Exp0[10 + index5] = 0
            save.PlayerDATABASE[str(o)].ExpReq0[10 + index5] = 15
if save.DoOnceREAL < 76:
    save.DoOnceREAL = 76.5
if save.DoOnceREAL < 77:
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        if save.PlayerDATABASE[str(o)].Lv0[10] > 14:
            save.PlayerDATABASE[str(o)].Lv0[10] = 1
            save.PlayerDATABASE[str(o)].Exp0[10] = 0
            save.PlayerDATABASE[str(o)].ExpReq0[10] = 15
    save.DoOnceREAL = 77.5
if save.DoOnceREAL < 78:
    save.GemItemsPurchased[75] = 0
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        if save.PlayerDATABASE[str(o)].Lv0[11] > 20:
            save.PlayerDATABASE[str(o)].Lv0[11] = 20
            save.PlayerDATABASE[str(o)].Exp0[11] = 0
            save.PlayerDATABASE[str(o)].ExpReq0[11] = 4048
    save.DoOnceREAL = 78.5
if save.DoOnceREAL < 79:
    Reg_ach_add_status(55, 0.1)
    save.DoOnceREAL = 79.5
if save.DoOnceREAL < 80:
    save.OptionsListAccount[89] = min(35, save.OptionsListAccount[89])
    save.DoOnceREAL = 80.5
if save.DoOnceREAL < 82:
    save.OptionsListAccount[96] = 10
    save.OptionsListAccount[98] = 10
    save.CauldronP2W[2][1] = min(45, save.CauldronP2W[2][1])
    save.DoOnceREAL = 82.5
if save.DoOnceREAL < 83:
    save.OptionsListAccount[85] = min(10, save.OptionsListAccount[85])
    save.DoOnceREAL = 83.5
if save.DoOnceREAL < 84:
    for index6 in range(10):
        save.DummyNumber4 = index6
        for index7 in range(5):
            if save.Cooking[floor(save.DummyNumber4)][1 + index7] < -1:
                save.Cooking[floor(save.DummyNumber4)][1 + index7] = -1
    if save.OptionsListAccount[26] == 1:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
    save.DoOnceREAL = 84.5
if save.DoOnceREAL < 85:
    for index8 in range(len(save.Meals[1])):
        if save.Meals[1][index8] <= 0:
            save.Meals[1][index8] = 0
    save.DoOnceREAL = 85.5
if save.DoOnceREAL < 86:
    save.DoOnceREAL = 86.5
    if len(save.OptionsListAccount) < 121:
        e = 0
        while e < round(121 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 87:
    for index9 in range(14):
        save.CauldronP2W[4][2 * (index9 + 2)] = 0
        save.CauldronP2W[4][1 + 2 * (index9 + 2)] = -1
    save.DoOnceREAL = 87.5
if save.DoOnceREAL < 92:
    for t in range(12):
        n = save.InvStorageUsed
        if str(round(30 + t)) in save.InvStorageUsed:
            save.InvStorageUsed[str(round(30 + t))] = 9
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        save.PlayerDATABASE[str(o)].NPCdialogue.Egggulyte = 0
        resetQuest("Egggulyte", 0)
        resetQuest("Egggulyte", 1)
        resetQuest("Egggulyte", 2)
        resetQuest("Egggulyte", 3)
        resetQuest("Egggulyte", 4)
        resetQuest("Egggulyte", 5)
        resetQuest("Egggulyte", 6)
        resetQuest("Egggulyte", 7)
        resetQuest("Egggulyte", 8)
    for t in range(60): # walks save.SteamAchieve[0..59]
        if save.SteamAchieve[t] >= CustomLists.SteamAchieves[t][0]:
            save.SteamAchieve[t] = -1
    for t in range(len(save.SteamAchieve)):
        if save.SteamAchieve[t] == -1:
            save.AchieveReg[floor(CustomLists.AchSteam2Reg[t])] = -1
    for t in range(len(save.Breeding[2])):
        if save.Breeding[2][t] > Breeding("PetUpgMaxLV", "0", t, 0):
            save.Breeding[2][t] = Breeding("PetUpgMaxLV", "0", t, 0)
    save.OptionsListAccount[25] = 0
    save.DoOnceREAL = 92.5
if save.DoOnceREAL < 95:
    if len(save.GetPlayersUsernames) > 1.2:
        save.OptionsListAccount[103] = -2
    save.DoOnceREAL = 95.5
if save.DoOnceREAL < 97:
    if save.Breeding[1][0] > len(CustomLists.PetStats[0]):
        save.Breeding[1][0] = len(CustomLists.PetStats[0])
    if save.Breeding[1][1] > len(CustomLists.PetStats[1]):
        save.Breeding[1][1] = len(CustomLists.PetStats[1])
    if save.Breeding[1][2] > len(CustomLists.PetStats[2]):
        save.Breeding[1][2] = len(CustomLists.PetStats[2])
    save.DoOnceREAL = 97.5
if save.DoOnceREAL < 100:
    save.GemItemsPurchased[75] = 0
    save.DungUpg[3][4] = min(3, save.DungUpg[3][4])
    save.DungUpg[3][5] = min(3, save.DungUpg[3][5])
    save.DungUpg[3][6] = min(3, save.DungUpg[3][6])
    save.DungUpg[3][7] = min(3, save.DungUpg[3][7])
    save.DungUpg[3][8] = min(3, save.DungUpg[3][8])
    save.DungUpg[3][9] = min(3, save.DungUpg[3][9])
    save.DoOnceREAL = 100.5
if save.DoOnceREAL < 101:
    save.OptionsListAccount[106] = 0
    save.OptionsListAccount[107] = 0
    save.OptionsListAccount[108] = 0
    save.OptionsListAccount[109] = 0
    save.OptionsListAccount[110] = 0
    save.OptionsListAccount[111] = 0
    save.OptionsListAccount[112] = 0
    save.OptionsListAccount[113] = 0
    save.DoOnceREAL = 101.5
if save.DoOnceREAL < 104:
    for index10 in range(4):
        save.DummyNumber4 = index10
        for index11 in range(4):
            save.DummyNumber5 = index11
            if save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1] > 170:
                save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][0] = 0
                save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1] = 170
    e = 0
    while e < 144:
        e += 1
        if len(save.ChestOrder) < 480:
            save.ChestOrder.push("LockedInvSpace")
            save.ChestQuantity.push(0)
            save.ChestMap.push(new StringMap())
    save.DoOnceREAL = 104.5
if save.DoOnceREAL < 106:
    save.OptionsListAccount[25] = 0
    save.OptionsListAccount[29] = 0
    save.DoOnceREAL = 106.5
if save.DoOnceREAL < 107:
    save.OptionsListAccount[82] = -6.3
    save.DoOnceREAL = 107.5
if save.DoOnceREAL < 108:
    if save.OptionsListAccount[26] == 8:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
    save.DoOnceREAL = 108.5
if save.DoOnceREAL < 109:
    if len(save.OptionsListAccount) < 146:
        e = 0
        while e < round(146 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
    save.DoOnceREAL = 109.5
if save.DoOnceREAL < 111:
    if save.OptionsListAccount[26] == 8:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
    save.OptionsListAccount[120] = 0
    save.OptionsListAccount[121] = 0
    save.OptionsListAccount[123] = 0
    save.GemItemsPurchased[87] = 0
    save.GemItemsPurchased[88] = 0
    save.GemItemsPurchased[89] = 0
    save.GemItemsPurchased[90] = 0
    save.DoOnceREAL = 111.5
if save.DoOnceREAL < 116:
    n = save.TimeAway
    n.Sailing = save.TimeAway.GlobalTime
    save.DoOnceREAL = 116.5
    if len(save.AnvilCraftStatus) < 5:
        save.AnvilCraftStatus.push([])
    else:
        save.AnvilCraftStatus[4] = []
    e = 0
    while e < len(CustomLists.ItemToCraftNAME[4]):
        e += 1
        save.AnvilCraftStatus[4].push(-1)
    save.AnvilCraftStatus[4][23] = 0
    save.AnvilCraftStatus[4][8] = 0
    save.AnvilCraftStatus[4][9] = 0
    save.AnvilCraftStatus[4][10] = 0
    save.AnvilCraftStatus[4][11] = 0
    save.AnvilCraftStatus[4][12] = 0
    save.AnvilCraftStatus[4][13] = 0
    save.AnvilCraftStatus[4][14] = 0
    save.AnvilCraftStatus[4][15] = 0
    save.AnvilCraftStatus[4][16] = 0
    save.AnvilCraftStatus[4][17] = 0
    save.AnvilCraftStatus[4][18] = 0
    save.AnvilCraftStatus[4][19] = 0
if save.DoOnceREAL < 120:
    save.DoOnceREAL = 120.5
    for t in range(3):
        i = keys(save.PlayerDATABASE)
        r = len(i)
        temp = 0
        while temp < r:
            o = i[temp++]
            save.PlayerDATABASE[str(o)].Lv0[13 + t] = 0
            save.PlayerDATABASE[str(o)].Exp0[13 + t] = 0
            save.PlayerDATABASE[str(o)].ExpReq0[13 + t] = 15
    if len(save.ShopStock) < 7:
        save.DummyList = []
        for index12 in range(len(CustomLists.ShopQTY[6])):
            save.DummyList.push(CustomLists.ShopQTY[6][index12])
        save.ShopStock.push(save.DummyList)
    save.GemItemsPurchased[75] = 0
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        for index13 in range(13):
            save.PlayerDATABASE[str(o)].KillsLeft2Advance[201
              + index13][0] = CustomLists.MapDetails[201
              + index13][0][0]
if save.DoOnceREAL < 124:
    save.DoOnceREAL = 124.5
    if save.OptionsListAccount[26] == 2:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
if save.DoOnceREAL < 127:
    save.DoOnceREAL = 127.5
    for index14 in range(4):
        save.DummyNumber2 = index14
        for index15 in range(len(save.CauldronInfo[floor(save.DummyNumber2)])):
            save.CauldronInfo[floor(save.DummyNumber2)][index15] = floor(save.CauldronInfo[floor(save.DummyNumber2)][index15])
            if index15 > 19
                and save.CauldronInfo[floor(save.DummyNumber2)][index15] > 15:
                save.CauldronInfo[floor(save.DummyNumber2)][index15] = 10
    if save.GemItemsPurchased[131] > 0:
        save.GamingSprout[25][0] = max(1, save.GamingSprout[25][0])
        if str(save.Number2Letter[0]) not in str(save.Gaming[6]):
            save.Gaming[6] += str(save.Number2Letter[0])
        save.GamingSprout[25][4] = 400
        save.GamingSprout[25][5] = 200
    if save.OptionsListAccount[26] == 8:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
    e = 0
    while e < 200:
        e += 1
        if len(save.ChestOrder) < 480:
            save.ChestOrder.push("LockedInvSpace")
            save.ChestQuantity.push(0)
            save.ChestMap.push(new StringMap())
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        if save.PlayerDATABASE[str(o)].Lv0[14] > 20:
            save.PlayerDATABASE[str(o)].Lv0[14] = 20
            save.PlayerDATABASE[str(o)].Exp0[14] = 0
            save.Divinity[24] = 0
            save.Divinity[25] = min(5, save.Divinity[25])
if save.DoOnceREAL < 129:
    save.DoOnceREAL = 129.5
    if not (save.OptionsListAccount[26] != 2 and save.OptionsListAccount[26] != 7):
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
    for index16 in range(4):
        save.DummyNumber4 = index16
        for index17 in range(4):
            save.DummyNumber5 = index17
            if save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1] > 170:
                save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][0] = 0
                save.CauldronInfo[8][floor(save.DummyNumber4)][floor(save.DummyNumber5)][1] = 170
    if save.Refinery[3][1] > 27:
        save.Refinery[3][1] = 27
    if save.Refinery[4][1] > 27:
        save.Refinery[4][1] = 27
    if save.Refinery[5][1] > 27:
        save.Refinery[5][1] = 27
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        if save.PlayerDATABASE[str(o)].Lv0[14] > 22:
            save.PlayerDATABASE[str(o)].Lv0[14] = 21
            save.PlayerDATABASE[str(o)].Exp0[14] = 0
            save.PlayerDATABASE[str(o)].ExpReq0[14] = 100
            save.Divinity[24] = 0
            save.Divinity[25] = min(5, save.Divinity[25])
            save.Divinity[0] = 0
            save.Divinity[1] = 0
            save.Divinity[2] = 0
            save.Divinity[3] = 0
            save.Divinity[4] = 0
            save.Divinity[5] = 0
            save.Divinity[6] = 0
            save.Divinity[7] = 0
            save.Divinity[8] = 0
            save.Divinity[9] = 0
            save.Divinity[10] = 0
            save.Divinity[11] = 0
if save.DoOnceREAL < 131:
    save.DoOnceREAL = 131.5
    if save.Gaming[0] > 5 * pow(10, 36):
        save.Gaming[0] = 0
if save.DoOnceREAL < 132:
    save.DoOnceREAL = 132.5
if save.DoOnceREAL < 133:
    save.DoOnceREAL = 133.5
    save.GemItemsPurchased[87] = 0
    save.GemItemsPurchased[88] = 0
    save.GemItemsPurchased[89] = 0
    save.GemItemsPurchased[90] = 0
    save.GemItemsPurchased[91] = 0
if save.DoOnceREAL < 134:
    save.DoOnceREAL = 134.5
    if len(save.Atoms) < 20:
        e = 0
        while e < round(20 - len(save.Atoms)):
            e += 1
            save.Atoms.push(0)
if save.DoOnceREAL < 135:
    save.DoOnceREAL = 135.5
    for index18 in range(len(save.Atoms)):
        if save.Atoms[index18] <= 0:
            save.Atoms[index18] = 0
if save.DoOnceREAL < 136:
    save.DoOnceREAL = 136.5
    save.GemItemsPurchased[87] = 0
    save.GemItemsPurchased[88] = 0
    save.GemItemsPurchased[89] = 0
    save.GemItemsPurchased[90] = 0
    save.GemItemsPurchased[91] = 0
if save.DoOnceREAL < 137:
    save.DoOnceREAL = 137.5
    save.GemItemsPurchased[87] = 0
    save.GemItemsPurchased[88] = 0
    save.GemItemsPurchased[89] = 0
    save.GemItemsPurchased[90] = 0
    save.GemItemsPurchased[91] = 0
    save.GemItemsPurchased[92] = 0
    save.GemItemsPurchased[93] = 0
if save.DoOnceREAL < 138:
    save.DoOnceREAL = 138.5
    save.OptionsList[33] = 0
    i = keys(save.PlayerDATABASE)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        if len(save.PlayerDATABASE[str(o)].OptionsList) > 33:
            save.PlayerDATABASE[str(o)].OptionsList[33] = 0
if save.DoOnceREAL < 140:
    save.DoOnceREAL = 140.5
    save.OptionsListAccount[25] = 0
    save.GemItemsPurchased[90] = 0
    save.NPCdialogue.Loveulyte = 0
    s = save.PlayerDATABASE
    i = keys(s)
    r = len(i)
    temp = 0
    while temp < r:
        o = i[temp++]
        save.PlayerDATABASE[str(o)].NPCdialogue.Loveulyte = 0
        n = save.PlayerDATABASE[str(o)].QuestStatus
        if "Loveulyte1" not in save.PlayerDATABASE[str(o)].QuestStatus:
            s = []
            e = save.PlayerDATABASE[str(o)].QuestStatus
            save.PlayerDATABASE[str(o)].QuestStatus.Loveulyte1 = s
            save.PlayerDATABASE[str(o)].QuestStatus.Loveulyte1.push(0)
        save.PlayerDATABASE[str(o)].QuestStatus.Loveulyte1[0] = 0
        resetQuest("Loveulyte", 0)
        resetQuest("Loveulyte", 1)
        resetQuest("Loveulyte", 2)
        resetQuest("Loveulyte", 3)
        resetQuest("Loveulyte", 4)
        resetQuest("Loveulyte", 5)
        resetQuest("Loveulyte", 6)
        resetQuest("Loveulyte", 7)
        resetQuest("Loveulyte", 8)
        resetQuest("Loveulyte", 9)
        resetQuest("Loveulyte", 10)
        resetQuest("Loveulyte", 11)
        resetQuest("Loveulyte", 12)
        resetQuest("Loveulyte", 13)
        resetQuest("Loveulyte", 14)
if save.DoOnceREAL < 143:
    save.DoOnceREAL = 143.5
    if len(save.OptionsListAccount) < 201:
        e = 0
        while e < round(201 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
    save.OptionsListAccount[140] = 87
    save.OptionsListAccount[141] = 83
    save.OptionsListAccount[142] = 65
    save.OptionsListAccount[143] = 68
    save.OptionsListAccount[144] = 69
    save.OptionsListAccount[145] = 82
    save.OptionsListAccount[146] = "W"
    save.OptionsListAccount[147] = "S"
    save.OptionsListAccount[148] = "A"
    save.OptionsListAccount[149] = "D"
    save.OptionsListAccount[150] = "E"
    save.OptionsListAccount[151] = "R"
if save.DoOnceREAL < 144:
    save.DoOnceREAL = 144.5
if save.DoOnceREAL < 145:
    save.DoOnceREAL = 145.5
if save.DoOnceREAL < 146:
    save.DoOnceREAL = 146.5
    Reg_ach_add_status(
        239,
        save.OptionsListAccount[138]
    )
    Reg_ach_add_status(
        240,
        save.OptionsListAccount[139]
    )
    Reg_ach_add_status(
        241,
        save.OptionsListAccount[152]
    )
if save.DoOnceREAL < 147:
    save.DoOnceREAL = 147.5
if save.DoOnceREAL < 150:
    save.DoOnceREAL = 150.5
    save.Rift[0] = 0
    save.Rift[1 = Rift task progress] = 0
    save.Rift[2] = ""
    save.Rift[3] = 0
    save.Rift[4] = 0
    for index19 in range(len(save.Sailing[3])):
        if save.Sailing[3][index19] == 3:
            save.Sailing[3][index19] = 2
if save.DoOnceREAL < 152:
    save.DoOnceREAL = 152.5
    save.Gaming[12] = ""
    save.Rift[2] = ""
    save.GemItemsPurchased[87] = 0
    save.GemItemsPurchased[88] = 0
    save.GemItemsPurchased[89] = 0
    save.GemItemsPurchased[90] = 0
    save.GemItemsPurchased[91] = 0
    save.GemItemsPurchased[92] = 0
    save.GemItemsPurchased[93] = 0
    save.GemItemsPurchased[94] = 0
    save.GamingSprout[32][1] = 0
OnPlayStart3()
```

**Uses:** `Breeding`, `OnPlayStart3`, `Reg_ach_add_status`, `WorkbenchStuff`, `push`, `resetQuest`  
**Reads:** `AchieveReg`, `AnvilCraftStatus`, `Atoms`, `Breeding`, `CauldronInfo`, `CauldronP2W`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `Cooking`, `CustomLists`, `Divinity`, `DoOnceREAL`, `DummyList`, `DummyNumber2`, `DummyNumber4`, `DummyNumber5`, `DungUpg`, `Gaming`, `GamingSprout`, `GemItemsPurchased`, `GetPlayersUsernames`, `HintStatus`, `InvStorageUsed`, `Meals`, `NPCdialogue`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `PlayerDATABASE`, `PostOfficeInfo`, `PrayersUnlocked`, `Printer`, `Refinery`, `Rift`, `Sailing`, `ShopStock`, `SteamAchieve`, `TimeAway`  

### _customBlock_OnPlayStart3

**Tables:** `ItemToCraftNAME[5]`, `MapDetails[*][0]`, `RANDOlist[103]`, `RANDOlist[103][*]`, `TalentOrder[*]`

```python
Cards_entry = save.Cards[1]
if save.DoOnceREAL < 159:
    if save.DoOnceREAL != 152.5:
        e = save.PlayerDATABASE
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            n = e[i++]
            if "TalPresetLISTS" in save.PlayerDATABASE[str(n)]:
                r = save.PlayerDATABASE[str(n)]
                if "TalPresetLISTS" in save.PlayerDATABASE[str(n)]:
                    deleter.TalPresetLISTS
            r = save.PlayerDATABASE[str(n)]
            if "TalPresetATTACKS" in save.PlayerDATABASE[str(n)]:
                temp = save.PlayerDATABASE[str(n)]
                if "TalPresetATTACKS" in save.PlayerDATABASE[str(n)]:
                    delete_.TalPresetATTACKS
    save.DoOnceREAL = 159.5
    save.TalPresetLISTS = []
    save.DummyList2 = []
    temp = 0
    r = len(save.SkillLevels)
    while temp < r:
        temp += 1
        save.DummyList2.push(0)
    save.TalPresetLISTS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    save.TalPresetLISTS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        if "TalPresetLISTS" not in save.PlayerDATABASE[str(n)]:
            save.TalPresetLISTS[0] = FirebaseStorage.deepCopyList(save.PlayerDATABASE[str(n)].SkillLevels)
            r = save.PlayerDATABASE[str(n)]
            r.TalPresetLISTS = FirebaseStorage.deepCopyList(save.TalPresetLISTS)
    save.TalPresetATTACKS = []
    save.DummyList2 = []
    r = len(save.AttackLoadout)
    for o in range(r): # walks save.DummyList2[0..r - 1]
        save.DummyList2.push([])
        save.DummyList2[o].push("Null")
        save.DummyList2[o].push("Null")
        save.DummyList2[o].push("Null")
        save.DummyList2[o].push("Null")
        save.DummyList2[o].push("Null")
        save.DummyList2[o].push("Null")
    save.TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    save.TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        if "TalPresetATTACKS" not in save.PlayerDATABASE[str(n)]:
            save.TalPresetATTACKS[0] = FirebaseStorage.deepCopyList(save.PlayerDATABASE[str(n)].AttackLoadout)
            r = save.PlayerDATABASE[str(n)]
            r.TalPresetATTACKS = FirebaseStorage.deepCopyList(save.TalPresetATTACKS)
    if save.GemItemsPurchased[88] > 0:
        e = save.PlayerDATABASE
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            n = e[i++]
            save.DummyList = ReturnClasses(save.PlayerDATABASE[str(n)].CharacterClass)
            for index in range(42):
                save.DummyNumber = index + 1
                if save.DummyNumber not in save.DummyList:
                    for index2 in range(15):
                        if CustomLists.TalentOrder[floor(index2 + 15 * (save.DummyNumber - 1))] > 99
                            and index2 != 14
                            and index2 != 9
                            and index2 != 8
                            and index2 != 7
                            and index2 != 6
                            and index2 + 15 * (save.DummyNumber - 1) < 615
                            and CustomLists.TalentOrder[floor(index2 + 15 * (save.DummyNumber - 1))] < 615
                            and save.PlayerDATABASE[str(n)].SkillLevels[floor(CustomLists.TalentOrder[floor(index2 + 15 * (save.DummyNumber - 1))])] > 0:
                            save.PlayerDATABASE[str(n)].SkillLevels[floor(CustomLists.TalentOrder[floor(index2
                              + 15 * (save.DummyNumber - 1))])] = 0
                            if "TalPresetLISTS" in save.PlayerDATABASE[str(n)]:
                                save.PlayerDATABASE[str(n)].TalPresetLISTS[0][floor(index2
                                  + 15 * (save.DummyNumber - 1))] = 0
                                save.PlayerDATABASE[str(n)].TalPresetLISTS[1][floor(index2
                                  + 15 * (save.DummyNumber - 1))] = 0
                                save.PlayerDATABASE[str(n)].TalPresetLISTS[0][floor(CustomLists.TalentOrder[floor(index2
                                  + 15 * (save.DummyNumber - 1))])] = 0
                                save.PlayerDATABASE[str(n)].TalPresetLISTS[1][floor(CustomLists.TalentOrder[floor(index2
                                  + 15 * (save.DummyNumber - 1))])] = 0
if save.DoOnceREAL < 168:
    save.DoOnceREAL = 168.5
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        if not (save.PlayerDATABASE[str(n)].Exp0[8] > 0
            and null != save.PlayerDATABASE[str(n)].Exp0[8]):
            save.PlayerDATABASE[str(n)].Exp0[8] = 0
        if save.PlayerDATABASE[str(n)].CharacterClass == 3:
            if "Quest27" not in Cards_entry:
                Cards_entry.push("Quest27")
            if "Quest47" not in Cards_entry:
                Cards_entry.push("Quest47")
            if "Quest48" not in Cards_entry:
                Cards_entry.push("Quest48")
            if "Trophy3" not in Cards_entry:
                Cards_entry.push("Trophy3")
    if "MaxCapBagT1" not in Cards_entry:
        Cards_entry.push("MaxCapBagT1")
    if "MaxCapBag6" not in Cards_entry:
        Cards_entry.push("MaxCapBag6")
    if "MaxCapBagT2" not in Cards_entry:
        Cards_entry.push("MaxCapBagT2")
    if "MaxCapBagM1" not in Cards_entry:
        Cards_entry.push("MaxCapBagM1")
    if "EquipmentTools1" not in Cards_entry:
        Cards_entry.push("EquipmentTools1")
    if "OilBarrel4" not in Cards_entry:
        Cards_entry.push("OilBarrel4")
    if "Trophy6" in Cards_entry:
        temp = 0
        while temp < 16:
            o = temp
            temp += 1
            if o != 0 and o != 8 and o != 16:
                if "NPCtoken" + o not in Cards_entry:
                    Cards_entry.push("NPCtoken" + o)
        if "BadgeG1" not in Cards_entry:
            Cards_entry.push("BadgeG1")
        if "BadgeG2" not in Cards_entry:
            Cards_entry.push("BadgeG2")
        if "BadgeG3" not in Cards_entry:
            Cards_entry.push("BadgeG3")
    if "Trophy11" in Cards_entry:
        for index3 in range(15):
            if "NPCtoken" + round(index3 + 16) not in Cards_entry:
                Cards_entry.push("NPCtoken" + round(index3 + 16))
        if "BadgeD1" not in Cards_entry:
            Cards_entry.push("BadgeD1")
        if "BadgeD2" not in Cards_entry:
            Cards_entry.push("BadgeD2")
        if "BadgeD3" not in Cards_entry:
            Cards_entry.push("BadgeD3")
    if "Trophy15" in Cards_entry:
        for index4 in range(11):
            if "NPCtoken" + round(index4 + 31) not in Cards_entry:
                Cards_entry.push("NPCtoken" + round(index4 + 31))
        if "BadgeI1" not in Cards_entry:
            Cards_entry.push("BadgeI1")
        if "BadgeI2" not in Cards_entry:
            Cards_entry.push("BadgeI2")
        if "BadgeI3" not in Cards_entry:
            Cards_entry.push("BadgeI3")
    for o in range(len(save.FlagUnlock)):
        if null == save.FlagUnlock[o] or "null" == str(save.FlagUnlock[o]):
            save.FlagUnlock[o] = 0
    for o in range(len(save.CogOrder)):
        if null == save.CogOrder[o] or "null" == str(save.CogOrder[o]):
            save.CogOrder[o] = "Blank"
    for o in range(3):
        save.DummyNumber = o
        for o in range(len(save.StampLevel[floor(save.DummyNumber)])):
            if save.StampLevel[floor(save.DummyNumber)][o] > 5:
                save.DummyText3 = "broStampCheckFR81"
                if StampCostss(save.DummyNumber, o)[1] * (1 + 20 * max(0, min(1, save.OptionsListAccount[154 = Gilded stamps owned]))) > 4000000000000:
                    save.StampLevel[floor(save.DummyNumber)][o] = 12
                        * StampDetails(round(1000 * save.DummyNumber + o))[4]
                    save.StampLevelMAX[floor(save.DummyNumber)][o] = 12
                        * StampDetails(round(1000 * save.DummyNumber + o))[4]
                save.DummyText3 = "nah"
if save.DoOnceREAL < 173:
    save.DoOnceREAL = 173.5
    save.OptionsListAccount[25] = 0
    save.OptionsListAccount[29] = 0
    if getLOG(save.Sailing[1][0]) > 16.5
        or save.Boats[0][3] > 225
        or save.Boats[1][3] > 225
        or save.Boats[2][3] > 225
        or save.Boats[3][3] > 225:
        save.OptionsListAccount[159] = 1
        e = save.PlayerDATABASE
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            n = e[i++]
            if save.PlayerDATABASE[str(n)].Lv0[0] > 500:
                save.PlayerDATABASE[str(n)].Lv0[0] = 500
                save.PlayerDATABASE[str(n)].Exp0[0] = 0
                save.PlayerDATABASE[str(n)].ExpReq0[0] = 100
        temp = 0
        save.Divinity[39] = 0
        while temp < len(save.Atoms):
            o = temp
            temp += 1
            if o > 4 and save.Atoms[o] > 13:
                save.Atoms[o] = 13
        save.SailChests = []
        save.Sailing[1][0] = 500000
        for o in range(len(save.Sailing[1])):
            if save.Sailing[1][o] > 10000000:
                save.Sailing[1][o] = 1000
        for o in range(len(save.Sailing[3])):
            if save.Sailing[3][o] == 3 and o > 5:
                save.Sailing[3][o] = 2
        temp = 0
        while temp < len(save.Boats):
            o = temp
            temp += 1
            if o < 4:
                save.Boats[o][3] = 60
                save.Boats[o][5] = 40
            elif o < 12:
                save.Boats[o][3] = 40
                save.Boats[o][5] = 30
            else:
                save.Boats[o][3] = 20
                save.Boats[o][5] = 20
        for o in range(70):
            save.Printer[round(5 + 2 * o)] = "Blank"
            save.Printer[round(6 + 2 * o)] = 0
        for o in range(50):
            save.PrinterXtra[round(2 * o)] = "Blank"
            save.PrinterXtra[round(1 + 2 * o)] = 0
    if save.OptionsListAccount[159] == 0 and save.Sailing[1][0] > 100:
        save.GemsOwned = round(save.GemsOwned + 511)
if save.DoOnceREAL < 175:
    save.DoOnceREAL = 175.5
if save.DoOnceREAL < 176:
    save.DoOnceREAL = 176.5
    temp = 0
    while temp < 8:
        temp += 1
        if len(save.AnvilCraftStatus[4]) < 36:
            save.AnvilCraftStatus[4].push(-1)
if save.DoOnceREAL < 177:
    save.DoOnceREAL = 177.5
if save.DoOnceREAL < 182:
    save.DoOnceREAL = 182.5
    save.OptionsListAccount[160] = 5
    save.OptionsListAccount[162] = 0
    save.OptionsListAccount[170] = 5
    save.OptionsListAccount[171] = 3
    save.OptionsListAccount[169] = ""
    save.OptionsListAccount[26] = 0
    FirebaseStorage.cleanMarkedFiles(false)
if save.DoOnceREAL < 183:
    save.DoOnceREAL = 183.5
    save.OptionsListAccount[25] = 0
    save.OptionsListAccount[29] = 0
    resetQuest("Coastiolyte", 2)
    resetQuest("Coastiolyte", 5)
if save.DoOnceREAL < 185:
    save.DoOnceREAL = 185.5
    save.WeeklyBoss = new StringMap()
    save.GemItemsPurchased[87] = 0
    save.GemItemsPurchased[88] = 0
    save.GemItemsPurchased[89] = 0
    save.GemItemsPurchased[90] = 0
    save.GemItemsPurchased[91] = 0
    save.GemItemsPurchased[92] = 0
    save.GemItemsPurchased[93] = 0
    save.GemItemsPurchased[94] = 0
    save.OptionsListAccount[185] = 0
    save.OptionsListAccount[186] = 0
    save.OptionsListAccount[187] = 0
    save.OptionsListAccount[188] = 0
    save.OptionsListAccount[189] = 0
    save.OptionsListAccount[190] = 0
if save.DoOnceREAL < 187:
    save.DoOnceREAL = 187.5
    temp = []
    save.Dream = temp
    if len(save.Dream) == 0:
        temp = 0
        while temp < 24:
            temp += 1
            save.Dream.push(0)
    e = save.WeeklyBoss
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        if str((n = e[i++])).startswith("d_"):
            r = save.WeeklyBoss
            n = str(n)
            if n in save.WeeklyBoss:
                deleter[n]
    save.Dream[0] = 999
if save.DoOnceREAL < 190:
    save.DoOnceREAL = 190.5
    if save.OptionsListAccount[123] > 2:
        save.GemItemsPurchased[88] = 1
    save.OptionsListAccount[25] = 0
    save.OptionsListAccount[29] = 0
    save.NPCdialogue.Falloween_Pumpkin = 0
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        save.PlayerDATABASE[str(n)].NPCdialogue.Falloween_Pumpkin = 0
    resetQuest("Falloween_Pumpkin", 3)
    resetQuest("Falloween_Pumpkin", 6)
    resetQuest("Falloween_Pumpkin", 9)
    resetQuest("Falloween_Pumpkin", 12)
    resetQuest("Falloween_Pumpkin", 15)
if save.DoOnceREAL < 198:
    save.DoOnceREAL = 198.3
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        if save.PlayerDATABASE[str(n)].Exp0[7] < 0:
            save.PlayerDATABASE[str(n)].Exp0[7] = 0
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        for index5 in range(19):
            if save.PlayerDATABASE[str(n)].Lv0[index5] == -1:
                save.PlayerDATABASE[str(n)].Lv0[index5] = 0
    save.OptionsListAccount[26] = 0
    FirebaseStorage.cleanMarkedFiles(false)
    for o in range(16):
        e = save.PlayerDATABASE
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            n = e[i++]
            save.PlayerDATABASE[str(n)].KillsLeft2Advance[250
              + o] = FirebaseStorage.deepCopyList(CustomLists.MapDetails[250 + o][0])
    if len(save.AnvilCraftStatus) < 6:
        save.AnvilCraftStatus.push([])
    else:
        save.AnvilCraftStatus[5] = []
    temp = 0
    while temp < len(CustomLists.ItemToCraftNAME[5 = OnPlayStart3]):
        temp += 1
        save.AnvilCraftStatus[5].push(-1)
    save.AnvilCraftStatus[5][47] = 0
    for o in range(14):
        save.AnvilCraftStatus[5][8 + o] = 0
    for o in range(14):
        save.AnvilCraftStatus[5][32 + o] = 0
    save.AnvilCraftStatus[5][0] = 0
    save.AnvilCraftStatus[5][1] = 0
    save.AnvilCraftStatus[5][2] = 0
    save.AnvilCraftStatus[5][3] = 0
if save.DoOnceREAL < 203:
    save.GemItemsPurchased[75] = 0
    save.DoOnceREAL = 203.3
    temp = 0
    while temp < 10:
        temp += 1
        if len(save.Lab[14]) < 25:
            save.Lab[14].push(0)
    temp = 0
    while temp < 10:
        temp += 1
        if len(save.Sailing[3]) < 35:
            save.Sailing[3].push(0)
    if len(save.OptionsListAccount) < 231:
        temp = 0
        while temp < round(231 - len(save.OptionsListAccount)):
            temp += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 204:
    save.DoOnceREAL = 204.3
if save.DoOnceREAL < 208:
    save.DoOnceREAL = 208.3
    temp = 0
    while temp < 6:
        temp += 1
        e = save.Cards[0]
        e = keys(e)
        t = len(e)
        i = 0
        while i < t:
            n = e[i++]
            if "temp" == n
                or "CopperBar" == n
                or "IronBar" == n
                or "GoldBar" == n
                or "Blank" == n
                or "whoops" == n:
                r = save.Cards[0]
                n = str(n)
                if n in save.Cards[0]:
                    deleter[n]
if save.DoOnceREAL < 209:
    save.DoOnceREAL = 209.3
    save.OptionsListAccount[225] += 7
    save.OptionsListAccount[226] += 7
if save.DoOnceREAL < 210:
    save.DoOnceREAL = 210.3
if save.DoOnceREAL < 211:
    save.DoOnceREAL = 211.3
    if len(save.OptionsListAccount) < 261:
        temp = 0
        while temp < round(261 - len(save.OptionsListAccount)):
            temp += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 212:
    save.DoOnceREAL = 212.3
    for index6 in range(len(save.Meals[0])):
        if save.Meals[0][index6] > 90:
            save.Meals[0][index6] = 90
if save.DoOnceREAL < 213:
    save.DoOnceREAL = 213.3
if save.DoOnceREAL < 214:
    save.DoOnceREAL = 214.3
    save.Summon[0].push(0)
if save.DoOnceREAL < 216:
    save.DoOnceREAL = 216.3
    if len(save.OptionsListAccount) < 301:
        temp = 0
        while temp < round(301 - len(save.OptionsListAccount)):
            temp += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 218:
    save.DoOnceREAL = 218.3
    if len(save.OptionsListAccount) < 401:
        temp = 0
        while temp < round(401 - len(save.OptionsListAccount)):
            temp += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 219:
    save.DoOnceREAL = 219.3
if save.DoOnceREAL < 221:
    save.DoOnceREAL = 221.3
    save.GemItemsPurchased[0] = 0
    save.GemItemsPurchased[1] = 0
    save.GemItemsPurchased[2] = 0
    save.GemItemsPurchased[3] = 0
    save.GemItemsPurchased[4] = 0
    save.GemItemsPurchased[5] = 0
    save.GemItemsPurchased[6] = 0
    save.GemItemsPurchased[7] = 0
if save.DoOnceREAL < 223:
    save.DoOnceREAL = 223.3
    save.OptionsListAccount[104] = 1
    save.OptionsListAccount[26] = 0
    FirebaseStorage.cleanMarkedFiles(false)
if save.DoOnceREAL < 226:
    save.DoOnceREAL = 226.3
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    if save.Holes[7][3] > 9:
        save.Holes[7][3] = 9
if save.DoOnceREAL < 227:
    save.DoOnceREAL = 227.3
if save.DoOnceREAL < 228:
    save.DoOnceREAL = 228.3
    save.OptionsListAccount[319] = 0
if save.DoOnceREAL < 231:
    save.DoOnceREAL = 231.3
    for index7 in range(len(CustomLists.RANDOlist[103])):
        if CustomLists.RANDOlist[103][index7] in Cards_entry:
            HxOverrides.remove(Cards_entry, CustomLists.RANDOlist[103][index7])
if save.DoOnceREAL < 232:
    save.DoOnceREAL = 232.3
if save.DoOnceREAL < 234:
    save.DoOnceREAL = 234.3
    save.OptionsListAccount[325] = round(save.OptionsListAccount[325] + 1)
if save.DoOnceREAL < 235:
    save.DoOnceREAL = 235.3
    save.DummyList2 = []
    if "Quest47" in Cards_entry:
        save.DummyList2.push("Quest47")
    if "Quest48" in Cards_entry:
        save.DummyList2.push("Quest48")
    if "Trophy3" in Cards_entry:
        save.DummyList2.push("Trophy3")
    while "Quest47" in Cards_entry:
        HxOverrides.remove(Cards_entry, "Quest47")
    while "Quest48" in Cards_entry:
        HxOverrides.remove(Cards_entry, "Quest48")
    while "Trophy3" in Cards_entry:
        HxOverrides.remove(Cards_entry, "Trophy3")
    if "Quest47" in save.DummyList2:
        Cards_entry.push("Quest47")
    if "Quest48" in save.DummyList2:
        Cards_entry.push("Quest48")
    if "Trophy3" in save.DummyList2:
        Cards_entry.push("Trophy3")
if save.DoOnceREAL < 236:
    save.DoOnceREAL = 236.3
if save.DoOnceREAL < 237:
    save.DoOnceREAL = 237.3
    if save.OptionsListAccount[335 = Grimoire elimination target count] > 60:
        save.OptionsListAccount[335 = Grimoire elimination target count] = 25
if save.DoOnceREAL < 240:
    save.DoOnceREAL = 240.3
    while len(save.Ninja[105]) < 12:
        save.Ninja[105].push(0)
    for index8 in range(round(len(save.Ninja[105]) - 1)):
        save.Ninja[105][round(round(len(save.Ninja[105])
          - (index8 + 1)))] = save.Ninja[105][round(len(save.Ninja[105])
          - (index8 + 2))]
    save.Ninja[105][0] = 0
if save.DoOnceREAL < 241:
    save.DoOnceREAL = 241.3
if save.DoOnceREAL < 242:
    save.DoOnceREAL = 242.3
    while len(save.UpgVault) < 100:
        save.UpgVault.push(0)
if save.DoOnceREAL < 243:
    save.DoOnceREAL = 243.3
    if save.Divinity[24] < 0:
        save.Divinity[24] = 0
if save.DoOnceREAL < 244:
    save.DoOnceREAL = 244.3
    if len(save.Holes) == 24:
        save.DummyList2 = []
        temp = 0
        while temp < 40:
            temp += 1
            save.DummyList2.push(0)
        save.Holes.push(save.DummyList2)
    if len(save.Holes) == 25:
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Holes.push(save.DummyList2)
if save.DoOnceREAL < 247:
    save.Holes[11][62] = -1
    if len(save.Holes) == 26:
        save.DummyList2 = []
        temp = 0
        while temp < 30:
            temp += 1
            save.DummyList2.push(0)
        save.Holes.push(save.DummyList2)
    if len(save.Holes) == 27:
        save.DummyList2 = []
        temp = 0
        while temp < 30:
            temp += 1
            save.DummyList2.push(0)
        save.Holes.push(save.DummyList2)
    while save.Holes[1][0] >= 13:
        save.Holes[2][1] += Holes("VillagerExpREQ", 0, 0) / 3
        save.Holes[2][2] += Holes("VillagerExpREQ", 0, 0) / 3
        save.Holes[2][3] += Holes("VillagerExpREQ", 0, 0) / 3
        save.Holes[1][0] = round(save.Holes[1][0] - 1)
        save.Holes[2][0] = 0
    save.DoOnceREAL = 247.3
if save.DoOnceREAL < 248:
    save.DoOnceREAL = 248.3
if save.DoOnceREAL < 251:
    save.DoOnceREAL = 251.3
    if save.Holes[24][0] > 30
        and save.Holes[24][1] > 30
        and save.Holes[24][2] > 30
        and save.Holes[24][3] > 30
        and save.Holes[24][4] > 30:
        for index9 in range(40):
            save.Holes[24][index9] = min(9, save.Holes[24][index9])
        save.Holes[14][0] = min(88888, save.Holes[14][0])
        save.Holes[14][1] = min(88888, save.Holes[14][1])
        save.Holes[14][2] = min(88888, save.Holes[14][2])
        save.Holes[14][3] = min(88888, save.Holes[14][3])
        save.Holes[14][4] = min(88888, save.Holes[14][4])
        save.Holes[14][5] = min(88888, save.Holes[14][5])
        save.Holes[9][20] = 0
        save.Holes[9][21] = 0
        save.Holes[9][22] = 0
        save.Holes[9][23] = 0
        save.Holes[9][24] = 0
        save.Holes[9][25] = 0
        save.Holes[9][26] = 0
        save.Holes[9][27] = 0
        save.Holes[9][28] = 0
        save.Holes[9][29] = 0
        save.Holes[17][0] = 0
        save.Holes[17][1] = 0
        save.Holes[17][2] = 0
        save.Holes[17][3] = 0
        save.Holes[17][4] = 0
        save.Holes[17][5] = 0
        save.Holes[22][10] = 0
        save.Holes[22][11] = 0
        save.Holes[22][12] = 0
        save.Holes[22][13] = 0
        save.Holes[22][14] = 0
        save.Holes[22][15] = 0
    if len(save.Holes) == 28:
        save.DummyList2 = []
        temp = 0
        while temp < 30:
            temp += 1
            save.DummyList2.push(-1)
        save.Holes.push(save.DummyList2)
    if len(save.Holes[11]) >= 71:
        save.Holes[11][65] = 0
        save.Holes[11][66] = 0
        save.Holes[11][67] = 0
        save.Holes[11][68] = 0
        save.Holes[11][69] = 0
        save.Holes[11][70] = 0
    save.Holes[11][64] = 0
if save.DoOnceREAL < 254:
    save.Holes[11][13] = 120000
    save.OptionsListAccount[354] = 11
    save.DoOnceREAL = 254.5
if save.DoOnceREAL < 262:
    save.AnvilCraftStatus[0][36] = 0
    if save.Holes[26][0] > 15 and save.Holes[26][1] > 15 and save.Holes[26][2] > 15:
        for o in range(len(save.Holes[26])):
            save.Holes[26][o] = 2
        for o in range(len(save.Holes[27])):
            save.Holes[27][o] = 420
        save.Holes[17][0] = 0
        save.Holes[17][1] = 0
        save.Holes[17][2] = 0
        save.Holes[17][3] = 0
        save.Holes[17][4] = 0
        save.Holes[17][5] = 0
        for o in range(len(save.Holes[22])):
            save.Holes[22][o] = min(150, save.Holes[22][o])
        save.Holes[11][38] = 1
        save.Holes[11][39] = 1
        save.Holes[16][5] = min(50, save.Holes[16][5])
        save.Holes[7][9] = 0
        save.Holes[3][4] = 0
        save.Holes[9][20] = 1
        save.Holes[9][21] = 1
        save.Holes[9][22] = 1
        save.Holes[9][23] = 1
        save.Holes[9][24] = 1
        save.Holes[9][25] = 1
        save.Holes[9][26] = 1
        save.Holes[9][27] = 1
        save.Holes[9][28] = 1
        save.Holes[9][29] = 1
    for o in range(len(save.TotemInfo[0])):
        if save.TotemInfo[0][o] > 239:
            save.TotemInfo[0][o] = 160
            save.TotemInfo[1][o] = 10
            save.TotemInfo[2][o] = 0
    if save.OptionsListAccount[209] > 160:
        save.OptionsListAccount[209] = 120
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        while len(save.PlayerDATABASE[str(n)].InventoryOrder) < 112:
            save.PlayerDATABASE[str(n)].InventoryOrder.push("Blank")
            save.PlayerDATABASE[str(n)].ItemMap.push(new StringMap())
            save.PlayerDATABASE[str(n)].ItemQuantity.push(0)
        while len(save.PlayerDATABASE[str(n)].LockedSlots) < 112:
            save.PlayerDATABASE[str(n)].LockedSlots.push(0)
    save.DoOnceREAL = 262.5
if save.DoOnceREAL < 263:
    save.DoOnceREAL = 263.5
    save.OptionsListAccount[103] = -1
    save.OptionsListAccount[26] = 0
    FirebaseStorage.cleanMarkedFiles(false)
OnPlayStart4()
save.DummyText3 = "lol"
```

**Uses:** `Holes`, `OnPlayStart4`, `ReturnClasses`, `StampCostss`, `StampDetails`, `getLOG`, `push`, `resetQuest`  
**Reads:** `AnvilCraftStatus`, `Atoms`, `AttackLoadout`, `Boats`, `Cards`, `CogOrder`, `CustomLists`, `Divinity`, `DoOnceREAL`, `Dream`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyText3`, `FlagUnlock`, `GemItemsPurchased`, `GemsOwned`, `Holes`, `Lab`, `Meals`, `NPCdialogue`, `Ninja`, `OptionsListAccount`, `PlayerDATABASE`, `Printer`, `PrinterXtra`, `SailChests`, `Sailing`, `SkillLevels`, `StampLevel`, `StampLevelMAX`, `Summon`, `TalPresetATTACKS`, `TalPresetLISTS`, `TotemInfo`, `UpgVault`, `WeeklyBoss`  

### _customBlock_OnPlayStart4

**Tables:** `ItemToCraftNAME[6]`, `MapDetails`, `MapDetails[*][0]`, `RANDOlist[112]`, `ShopQTY`, `ShopQTY[*]`, `ShopQTY[*][*]`

```python
if save.DoOnceREAL < 264:
    save.DoOnceREAL = 264.5
if save.DoOnceREAL < 265:
    save.GemItemsPurchased[75] = 0
    e = cache.DNSM
    t = len(save.Compass[3])
    e.MedallionzDN = t
    for t in range(floor(cache.DNSM.MedallionzDN)):
        if save.Compass[3][floor(cache.DNSM.MedallionzDN - (t + 1))] not in CustomLists.RANDOlist[112]:
            save.Compass[3].splice(floor(cache.DNSM.MedallionzDN - (t + 1)), 1)
    i = cache.DNSM
    if cache.DNSM.MedallionzDN is set:
        deletei.MedallionzDN
    save.DoOnceREAL = 265.5
if save.DoOnceREAL < 266:
    save.OptionsListAccount[370] = max(-1
      * Thingies("MaxEmperorAttemptStack", 0, 0), round(save.OptionsListAccount[370]
      - 5))
    save.DoOnceREAL = 266.5
if save.DoOnceREAL < 267:
    save.DoOnceREAL = 267.5
if save.DoOnceREAL < 268:
    if not (save.ServerGemsReceived + 1500 * save.BundlesReceived.bun_c >= 2000
        or save.OptionsListAccount[380] != 1):
        save.OptionsListAccount[380] = 0
        save.OptionsListAccount[379] = "null"
    save.DoOnceREAL = 268.5
if save.DoOnceREAL < 271:
    save.DoOnceREAL = 271.5
if save.DoOnceREAL < 272:
    save.DoOnceREAL = 272.3
    if len(save.OptionsListAccount) < 501:
        e = 0
        while e < round(501 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 273:
    save.DoOnceREAL = 273.3
if save.DoOnceREAL < 279:
    save.DoOnceREAL = 279.3
    for index in range(6): # walks save.Refinery[3..8]
        if save.Refinery[3 + index][4] > 0:
            save.Refinery[3 + index][4] = 0.01
    if save.Sailing[2][0 = Highest captain slot unlocked] > 2:
        save.OptionsListAccount[403] = 1
    if save.TowerInfo[0] > 0:
        save.OptionsListAccount[406] = 10
    if save.Printer[6] > 0.5:
        save.OptionsListAccount[407] = 1
if save.DoOnceREAL < 280:
    save.DoOnceREAL = 280.3
    while len(save.Sailing[1]) < 33:
        save.Sailing[1].push(-0.01)
if save.DoOnceREAL < 281:
    save.DoOnceREAL = 281.3
    save.AnvilCraftStatus[3][50] = save.AnvilCraftStatus[3][56]
    save.AnvilCraftStatus[3][56] = -1
if save.DoOnceREAL < 282:
    save.DoOnceREAL = 282.3
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
    save.Summon[0].push(0)
if save.DoOnceREAL < 289:
    save.DoOnceREAL = 289.3
    save.OptionsListAccount[47] = max(9, save.OptionsListAccount[47])
    while len(save.Ninja[103]) < 30:
        save.Ninja[103].push(0)
    if len(save.AnvilCraftStatus) < 7:
        save.AnvilCraftStatus.push([])
    else:
        save.AnvilCraftStatus[6] = []
    e = 0
    while e < len(CustomLists.ItemToCraftNAME[6 = OnPlayStart4]):
        e += 1
        save.AnvilCraftStatus[6].push(-1)
    for t in range(14):
        save.AnvilCraftStatus[6][8 + t] = 0
    while len(save.FarmUpg) < 100:
        save.FarmUpg.push(0)
    save.GemItemsPurchased[126] = 0
    t = []
    save.DummyList3 = t
    for t in range(len(CustomLists.ShopQTY[round(len(CustomLists.ShopQTY) - 1)])):
        save.DummyList3.push(round(CustomLists.ShopQTY[round(len(CustomLists.ShopQTY)
          - 1)][t] * RunCodeOfTypeXforThingY("ShopQtyBonus", "a")))
    save.ShopStock.push(save.DummyList3)
    for t in range(24): # walks save.GamingSprout[0..23]
        save.GamingSprout[t][2] = -1
if save.DoOnceREAL < 291:
    save.DoOnceREAL = 291.3
    while len(save.Meals[0]) < 100:
        save.Meals[0].push(0)
    while len(save.Meals[1]) < 100:
        save.Meals[1].push(0)
    while len(save.Meals[2]) < 100:
        save.Meals[2].push(0)
if save.DoOnceREAL < 294:
    save.DoOnceREAL = 294.3
    i = keys(save.PlayerDATABASE)
    n = len(i)
    s = 0
    while s < n:
        r = i[s++]
        for index2 in range(15):
            save.DummyNumber = 300 + index2
            save.PlayerDATABASE[str(r)].KillsLeft2Advance[floor(save.DummyNumber)] = FirebaseStorage.deepCopyList(CustomLists.MapDetails[floor(save.DummyNumber)][0])
    i = keys(save.PlayerDATABASE)
    n = len(i)
    s = 0
    while s < n:
        r = i[s++]
        save.PlayerDATABASE[str(r)].Lv0[19] = 0
        save.PlayerDATABASE[str(r)].Exp0[19] = 0
        save.PlayerDATABASE[str(r)].ExpReq0[19] = 25
    save.OptionsListAccount[464] = 0
if save.DoOnceREAL < 295:
    save.DoOnceREAL = 295.3
    save.OptionsListAccount[370] = round(save.OptionsListAccount[370] - 5)
if save.DoOnceREAL < 297:
    save.DoOnceREAL = 297.3
if save.DoOnceREAL < 299:
    save.DoOnceREAL = 299.3
if save.DoOnceREAL < 301:
    save.DoOnceREAL = 301.3
    if len(save.Spelunk) < 45:
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Spelunk.push(save.DummyList2)
    if len(save.Spelunk) < 46:
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Spelunk.push(save.DummyList2)
if save.DoOnceREAL < 302:
    save.DoOnceREAL = 302.3
if save.DoOnceREAL < 306:
    save.DoOnceREAL = 306.3
    if save.OptionsListAccount[330 = Grimoire femur bones] < 0:
        save.OptionsListAccount[330 = Grimoire femur bones] = 0
    if save.OptionsListAccount[331 = Grimoire ribcage bones] < 0:
        save.OptionsListAccount[331 = Grimoire ribcage bones] = 0
    if save.OptionsListAccount[332 = Grimoire cranium bones] < 0:
        save.OptionsListAccount[332 = Grimoire cranium bones] = 0
    if save.OptionsListAccount[333 = Grimoire bovinae bones] < 0:
        save.OptionsListAccount[333 = Grimoire bovinae bones] = 0
    if save.OptionsListAccount[357 = Compass stardust] < 0:
        save.OptionsListAccount[357 = Compass stardust] = 0
    if save.OptionsListAccount[358 = Compass moondust] < 0:
        save.OptionsListAccount[358 = Compass moondust] = 0
    if save.OptionsListAccount[359] < 0:
        save.OptionsListAccount[359] = 0
    if save.OptionsListAccount[360 = Compass cooldust] < 0:
        save.OptionsListAccount[360 = Compass cooldust] = 0
    if save.OptionsListAccount[361] < 0:
        save.OptionsListAccount[361] = 0
    if save.OptionsListAccount[388] < 0:
        save.OptionsListAccount[388] = 0
    if save.OptionsListAccount[389] < 0:
        save.OptionsListAccount[389] = 0
    if save.OptionsListAccount[390] < 0:
        save.OptionsListAccount[390] = 0
    if save.OptionsListAccount[391] < 0:
        save.OptionsListAccount[391] = 0
    if save.OptionsListAccount[392] < 0:
        save.OptionsListAccount[392] = 0
    if save.OptionsListAccount[393] < 0:
        save.OptionsListAccount[393] = 0
    i = keys(save.PlayerDATABASE)
    n = len(i)
    s = 0
    while s < n:
        r = i[s++]
        if save.PlayerDATABASE[str(r)].Lv0[7] >= 1:
            save.OptionsListAccount[266] = 1
            save.OptionsListAccount[489] = 2
if save.DoOnceREAL < 310:
    save.DoOnceREAL = 310.3
    if save.Gaming[13] > 10000:
        save.Gaming[13] = 0
    e = 0
    while e < 30:
        e += 1
        if len(save.Sailing[3]) < 50:
            save.Sailing[3].push(0)
    if len(save.Spelunk) == 46:
        save.DummyList2 = []
        save.Spelunk.push(save.DummyList2)
    if "EquipmentHats38" not in save.Spelunk[46]:
        save.Spelunk[46].push("EquipmentHats38")
if save.DoOnceREAL < 313:
    save.DoOnceREAL = 313.3
    if not (save.GemItemsPurchased[90] != 1 or "EquipmentHats81" in save.Spelunk[46]):
        save.Spelunk[46].push("EquipmentHats81")
    save.OptionsListAccount[26] = 0
    FirebaseStorage.cleanMarkedFiles(false)
if save.DoOnceREAL < 314:
    save.DoOnceREAL = 314.3
    if save.OptionsListAccount[484] > 10:
        save.OptionsListAccount[484] = 10
if save.DoOnceREAL < 315:
    save.DoOnceREAL = 315.3
    if save.OptionsListAccount[484] > 31:
        save.OptionsListAccount[484] = 10
if save.DoOnceREAL < 316:
    save.DoOnceREAL = 316.3
    if FirebaseStorage.isElectron() == 1:
        for index3 in range(len(save.AchieveReg)):
            if save.AchieveReg[index3] == -1:
                FirebaseStorage.areaCheck(
                    "_ach"
                    + save.Number2Letter[round(27 + floor(index3 / 70))]
                      + round(index3 - 70 * floor(index3 / 70))
                )
if save.DoOnceREAL < 327:
    save.DoOnceREAL = 327.1
    save.OptionsListAccount[493] = -1
    save.OptionsListAccount[496] = -1
    if save.StatueG[0] == 2 and save.OptionsListAccount[69] == 3:
        save.StatueG[0] = 3
    save.Gaming[6] = StringTools.replace(str(save.Gaming[6]), "h", "")
    save.GamingSprout[33][0] = 0
    save.GamingSprout[33][1] = 0
    save.GamingSprout[33][2] = 0
    save.GamingSprout[33][3] = 0
    if len(str(save.Gaming[11])) < 10:
        save.Gaming[11] += "temp"
    while len(save.CogOrder) < 252:
        save.CogOrder.push("Blank")
    while len(save.CogMap) < 252:
        save.CogMap.push(new StringMap())
    while len(save.FlagUnlock) < 252:
        save.FlagUnlock.push(0)
    save.Research[7][8] = 3
    while len(save.OptionsListAccount) < 601:
        save.OptionsListAccount.push(0)
if save.DoOnceREAL < 331:
    save.DoOnceREAL = 332.1
    save.OptionsListAccount[498] = min(9, save.OptionsListAccount[498])
    for index4 in range(len(save.Sailing[3])):
        if save.Sailing[3][index4] >= 6:
            save.Sailing[3][index4] = 5
if save.DoOnceREAL < 333:
    save.DoOnceREAL = 333.1
if save.DoOnceREAL < 337:
    save.DoOnceREAL = 337.1
    save.OptionsListAccount[590] = 1
    if save.ServerGemsReceived > 3999:
        save.OptionsListAccount[523] = 1
    for t in range(len(save.Sailing[3])):
        if null == save.Sailing[3][t]:
            save.Sailing[3][t] = 0
    for t in range(len(save.Cooking)):
        save.DummyNumber = t
        if save.Cooking[floor(save.DummyNumber)][2] >= 28:
            save.Cooking[floor(save.DummyNumber)][2] = -1
        if save.Cooking[floor(save.DummyNumber)][3] >= 28:
            save.Cooking[floor(save.DummyNumber)][3] = -1
        if save.Cooking[floor(save.DummyNumber)][4] >= 28:
            save.Cooking[floor(save.DummyNumber)][4] = -1
        if save.Cooking[floor(save.DummyNumber)][5] >= 28:
            save.Cooking[floor(save.DummyNumber)][5] = -1
if save.DoOnceREAL < 339:
    save.DoOnceREAL = 339.1
    if len(save.Research) < 14:
        save.DummyList2 = []
        e = 0
        while e < 150:
            e += 1
            save.DummyList2.push(-1)
        save.Research.push(save.DummyList2)
    if len(save.GetPlayersUsernames) > 1:
        save.OptionsListAccount[520] = 3
if save.DoOnceREAL < 340:
    save.DoOnceREAL = 340.1
if save.DoOnceREAL < 351:
    save.DoOnceREAL = 351.1
    save.Sushi[4][0] = 40
    save.OptionsListAccount[449] = 0
    while len(save.Sailing[3]) < 60:
        save.Sailing[3].push(0)
if save.DoOnceREAL < 352:
    save.DoOnceREAL = 352.1
    save.OptionsListAccount[325] = round(save.OptionsListAccount[325] + 5)
    save.GemsOwned = round(save.GemsOwned + 555)
if save.DoOnceREAL < 366:
    save.DoOnceREAL = 366.1
    save.MapBon[0] = []
    save.MapBon[0].push(0)
    save.MapBon[0].push(0)
    save.MapBon[0].push(0)
    save.DummyList2 = []
    save.DummyList2.push(save.MapBon[1][0])
    save.DummyList2.push(save.MapBon[1][1])
    save.DummyList2.push(save.MapBon[1][2])
    save.MapBon[1] = save.DummyList2
    save.DummyList2 = []
    if save.OptionsListAccount[498] > 0:
        save.Research[13][0] = 0
    save.DummyNumber = 1
    save.Research[13][floor(save.DummyNumber)] = round(max(0, save.OptionsListAccount[519]))
    save.OptionsListAccount[519] = -1
    if len(save.Holes) == 29:
        save.DummyList2 = []
        e = 0
        while e < 30:
            e += 1
            save.DummyList2.push([])
        save.Holes.push(save.DummyList2)
    if len(save.Holes) == 30:
        save.DummyList2 = []
        e = 0
        while e < 30:
            e += 1
            save.DummyList2.push(-1)
        save.Holes.push(save.DummyList2)
    if len(save.Holes) == 31:
        save.DummyList = []
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.Holes.push(save.DummyList)
    if len(save.Holes) == 32:
        save.DummyList = []
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList.push(save.DummyList2)
        save.Holes.push(save.DummyList)
    if len(save.Holes) == 33:
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Holes.push(save.DummyList2)
    if len(save.Holes) == 34:
        save.DummyList2 = []
        e = 0
        while e < 30:
            e += 1
            save.DummyList2.push(0)
        save.Holes.push(save.DummyList2)
    save.Holes[11][82] = -1
    save.OptionsListAccount[449] = 0
if save.DoOnceREAL < 367:
    save.DoOnceREAL = 367.1
    for index5 in range(len(save.Holes[29])):
        save.DummyNumber = index5
        for index6 in range(len(save.Holes[29][floor(save.DummyNumber)])):
            if null == save.Holes[29][floor(save.DummyNumber)][index6]:
                save.Holes[29][floor(save.DummyNumber)][index6] = 0
    if save.Holes[26][15] >= 20:
        save.Holes[26][15] = 20
        save.Holes[27][15] = 1
    if save.Holes[26][16] >= 20:
        save.Holes[26][16] = 20
        save.Holes[27][16] = 1
if save.DoOnceREAL < 369:
    save.DoOnceREAL = 369.1
    for index7 in range((len(save.CogOrder) - 228)):
        if "Player_" in str(save.CogOrder[index7 + 228]):
            save.CogOrder[index7 + 228] = "Blank"
if save.DoOnceREAL < 370:
    save.DoOnceREAL = 370.1
    for index8 in range(6):
        if save.CookMaster[1][0] < Summoning2("RankREQcook", index8, 0):
            save.CookMaster[1][0] = 2
            save.CookMaster[1][1] = 0
            save.CookMaster[2][index8] = 0
if save.DoOnceREAL < 371:
    save.DoOnceREAL = 371.1
    while len(save.OptionsListAccount) < 701:
        save.OptionsListAccount.push(0)
if save.DoOnceREAL < 374:
    save.DoOnceREAL = 374.1
    save.OptionsListAccount[602] = round(save.OptionsListAccount[602] + 2)
if save.DoOnceREAL < 375:
    save.DoOnceREAL = 375.1
    for index9 in range(len(save.Holes[11])):
        if null == save.Holes[11][index9]:
            save.Holes[11][index9] = 0
if save.DoOnceREAL < 378:
    save.DoOnceREAL = 378.1
    save.OptionsListAccount[200] = 1
    save.OptionsListAccount[606] = ""
if save.DoOnceREAL < 380:
    save.DoOnceREAL = 380.1
    i = len(CustomLists.MapDetails)
    for t in range(i): # walks save.RoyalMaps[0..i - 1]
        if len(save.RoyalMaps[t]) == 0 and RoyalG("HasOutpost", t, 0) == 1:
            save.RoyalMaps[t].push(0)
    if len(save.Spelunk) < 48:
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Spelunk.push(save.DummyList2)
    if len(save.Spelunk) < 49:
        t = []
        i = Engine.engine
        save.DummyList2 = t
        save.Spelunk.push(save.DummyList2)
    e = save.PlayerDATABASE
    i = keys(e)
    n = len(i)
    s = 0
    while s < n:
        r = i[s++]
        e = save.PlayerDATABASE[str(r)]
        if "LockedSlots" in save.PlayerDATABASE[str(r)]:
            while len(save.PlayerDATABASE[str(r)].LockedSlots) < 112:
                save.PlayerDATABASE[str(r)].LockedSlots.push(0)
    while len(save.LockedSlots) < 112:
        save.LockedSlots.push(0)
if save.DoOnceREAL < 382:
    save.DoOnceREAL = 382.1
    if len(save.RoyalG) == 23:
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.RoyalG.push(save.DummyList2)
if save.DoOnceREAL < 384:
    save.DoOnceREAL = 384.1
    save.OptionsListAccount[25] = 0
    save.OptionsListAccount[29] = 0
    save.OptionsListAccount[325] = round(save.OptionsListAccount[325] + 1)
    if save.BundlesReceived.bon_t == 1:
        save.OptionsListAccount[325] = round(save.OptionsListAccount[325] + 5)
    save.OptionsListAccount[325] = round(save.OptionsListAccount[325]
      + min(1, SushiStuff("RoG_BonusQTY", 5, 0)))
    save.OptionsListAccount[344] = 59
    save.OptionsListAccount[484] = 0
    save.OptionsListAccount[485] = 0
if save.DoOnceREAL < 385:
    save.DoOnceREAL = 385.1
    save.DummyNumber = 0
    for index10 in range(28): # walks save.Ribbon[0..27]
        if save.Ribbon[index10] > 50:
            if save.DummyNumber < 5:
                save.Ribbon[index10] = round(20 - save.DummyNumber)
            else:
                save.Ribbon[index10] = 5
            save.DummyNumber = round(save.DummyNumber + 1)
if save.DoOnceREAL < 386:
    save.DoOnceREAL = 386.1
    if len(save.Research) == 14:
        save.DummyList2 = []
        e = 0
        while e < 180:
            e += 1
            save.DummyList2.push(-1)
        save.Research.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Research.push(save.DummyList2)
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Research.push(save.DummyList2)
        t = []
        i = Engine.engine
        save.DummyList2 = t
        e = 0
        while e < 100:
            e += 1
            save.DummyList2.push(0)
        save.Research.push(save.DummyList2)
        save.DummyList2 = []
        save.Research.push(save.DummyList2)
if save.DoOnceREAL < 389:
    save.DoOnceREAL = 389.1
    save.Sushi[4][8] = 0
    save.Research[7][10] = 3
    if save.OptionsListAccount[498] > 0:
        save.Research[13][0] = 0
    save.DummyNumber = 4
    save.Research[13][floor(save.DummyNumber)] = round(max(0, save.OptionsListAccount[519]))
    save.OptionsListAccount[519] = -1
    save.GemItemsPurchased[87] = 0
    save.GemItemsPurchased[88] = 0
    save.GemItemsPurchased[89] = 0
    save.GemItemsPurchased[90] = 0
    save.GemItemsPurchased[91] = 0
    save.GemItemsPurchased[92] = 0
    save.GemItemsPurchased[93] = 0
    save.GemItemsPurchased[94] = 0
```

**Uses:** `RoyalG`, `RunCodeOfTypeXforThingY`, `Summoning2`, `SushiStuff`, `Thingies`, `push`, `splice`  
**Reads:** `AchieveReg`, `AnvilCraftStatus`, `BundlesReceived`, `CogMap`, `CogOrder`, `Compass`, `CookMaster`, `Cooking`, `CustomLists`, `DNSM`, `DoOnceREAL`, `DummyList`, `DummyList2`, `DummyList3`, `DummyNumber`, `FarmUpg`, `FlagUnlock`, `Gaming`, `GamingSprout`, `GemItemsPurchased`, `GemsOwned`, `GetPlayersUsernames`, `Holes`, `LockedSlots`, `MapBon`, `Meals`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PlayerDATABASE`, `Printer`, `Refinery`, `Research`, `Ribbon`, `RoyalG`, `RoyalMaps`, `Sailing`, `ServerGemsReceived`, `ShopStock`, `Spelunk`, `StatueG`, `Summon`, `Sushi`, `TowerInfo`  

### _customBlock_ProgressStarsign

**Inputs:** `e`, `t`

**Tables:** `StarQuests[*][3]`, `StarQuests[*][4]`, `StarQuests[*][8]`

```python
StarQuests_entry2 = CustomLists.StarQuests[floor(e)][3]
StarQuests_entry = CustomLists.StarQuests[floor(e)][8]
cache.DNSM.StarSignPROG = 0
if StarQuests_entry == 0:
    if t >= StarQuests_entry2 and t <= CustomLists.StarQuests[floor(e)][4]:
        cache.DNSM.StarSignPROG = 1
elif StarQuests_entry == 1:
    if save.Lv0[0] >= StarQuests_entry2:
        cache.DNSM.StarSignPROG = 1
elif StarQuests_entry != 2:
    if StarQuests_entry == 3:
        if t >= StarQuests_entry2:
            cache.DNSM.StarSignPROG = 1
    elif StarQuests_entry == 4 and t >= StarQuests_entry2:
        cache.DNSM.StarSignPROG = 1
if cache.DNSM.StarSignPROG == 1
    and save.StarSignProg[floor(e)][1] == 0
    and str(save.Number2Letter[save.GetPlayersUsernames.indexOf(save.UserInfo[0])]) not in str(save.StarSignProg[floor(e)][0]):
    save.StarSignProg[floor(e)][0] += str(save.Number2Letter[save.GetPlayersUsernames.indexOf(save.UserInfo[0])])
```

**Uses:** `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Lv0`, `Number2Letter`, `StarSignProg`, `UserInfo`  

### _customBlock_QuestComplete

**Inputs:** `e`, `t`

**Tables:** `AchSteam2Reg[*]`

```python
for s in range(3):
    if save.SteamAchieve[17 + s] != -1:
        save.SteamAchieve[17 + s] = 1
          + len(save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[12])
        if save.SteamAchieve[17 + s] != -1:
            steamachieve(17 + s, 0)
            break
    if save.SteamAchieve[17 + s] == -1:
        Reg_ach_add_status(
            CustomLists.AchSteam2Reg[17 + s], 2
        )
r = CustomMaps.AccountWideQuests
if str(e) + t in CustomMaps.AccountWideQuests:
    i = save.PlayerDATABASE
    i = keys(i)
    s = len(i)
    temp = 0
    while temp < s:
        o = i[temp++]
        if save.UserInfo[0] != o:
            save.PlayerDATABASE[str(o)].QuestComplete[str(save.DialogueDefGET[e][1][floor(t)][8])] = 1
            if CustomMaps.AccountWideQuests[str(e) + t][2] == 1:
                o = save.PlayerDATABASE[str(o)].NPCdialogue
                o[e] = save.DialogueDefGET[e][1][floor(t)][1]
                if "Lord_of_the_Hunt" == e
                    and StringTools.replace(str(save.DialogueDefGET[e][1][floor(t)][8]), "Lord_of_the_Hunt", "") < 10:
                    save.OptionsListAccount[47] = max(save.OptionsListAccount[47], StringTools.replace(str(save.DialogueDefGET[e][1][floor(t)][8]), "Lord_of_the_Hunt", ""))
            else:
                save.PlayerDATABASE[str(o)].NPCdialogue[e] = 9999
elif "Glumlee" == e and t == 6:
    if save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.OilBarrel4 > 0:
        steamachieve(38, 1)
elif "Goldric" == e and t == 17:
    save.QuestStatus.Cowbo_Jones10[1] = 1
elif "Picnic_Stowaway" == e and t == 27:
    if save.Tasks[5][0] == 12:
        TaskProgress(0, 8, "total", 1)
elif "Carpetiem" == e and t == 17:
    save.QuestStatus.Cowbo_Jones13[0] = 100
elif "Glumlee" == e and t == 9:
    steamachieve(42, 1)
elif "Picnic_Stowaway" == e and t == 12:
    steamachieve(43, 1)
elif "Stiltzcho" == e and t == 16:
    steamachieve(44, 1)
elif "Promotheus" == e and t == 10:
    steamachieve(45, 1)
elif "Snouts" == e and t == 8:
    save.DummyText = str(DealDmgToPlayer(100000, "none", "none"))
if "Rift_Ripper" == e and t == 4:
    i = GameModel.get().scenes[110].getID()
    r = 83
    temp = 32
    o = createFadeOut(4, 69 << 16 | temp << 8 | r)
    r = 102
    temp = 51
    switchScene(
        i, o,
        createFadeIn(1, 0 << 16 | temp << 8 | r)
    )
if "Monolith" == e and t == 4 and save.OptionsListAccount[69] != 3:
    save.StatueG[0] = max(save.StatueG[0], 2)
if "Zenelith" == e and t == 1:
    save.StatueG[0] = max(save.StatueG[0], 3)
if "Blobbo" == e and t == 4:
    save.OptionsListAccount[47] = 10
    save.dummyMonsterNODE = 2
    save.dummyMonsterTYPE = "Critter10"
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
    createRecycledActor(
        getActorType(356),
        randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        ),
        save.NodeY[floor(save.dummyMonsterNODE)], 0
    )
if "Sad_Urie" == e and t == 4:
    save.OptionsListAccount[474] = 1
    for index in range(len(save.InventoryOrder)):
        if "FoodG" in str(save.InventoryOrder[index])
            and save.ItemQuantity[index] >= 1000000:
            save.OptionsListAccount[474] = StringTools.replace(str(save.InventoryOrder[index]), "FoodG", "")
            break
```

**Uses:** `DealDmgToPlayer`, `Reg_ach_add_status`, `TaskProgress`, `getID`, `steamachieve`  
**Reads:** `CustomLists`, `CustomMaps`, `DialogueDefGET`, `DummyText`, `InventoryOrder`, `ItemQuantity`, `NodeLength`, `NodeX`, `NodeY`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `QuestStatus`, `StatueG`, `SteamAchieve`, `Tasks`, `UserInfo`, `dummyMonsterNODE`, `dummyMonsterTYPE`  

### _customBlock_StarSigns

**Inputs:** `e`

**Tables:** `StarSigns`, `StarSigns[*][0]`

```python
t = cache.DNSM
t.StarSignsDL = str(save.PersonalValuesMap.StarSign).split(",")
t = cache.DNSM
t.StarSignsDL2 = new StringMap()
t = cache.DNSM
if cache.DNSM.ShinyBonusS is not set:
    t = CustomLists
    t.PetStats = CustomLists2.PetStats()
    t = CustomLists
    t.RANDOlist = CustomLists.RANDOlist()
for r in range(floor(RiftStuff("enabledStarSigns", 0))):
    if "StarSigns" in CustomLists and r < len(CustomLists.StarSigns):
        temp = save.StarSignsUnlocked
        if str(CustomLists.StarSigns[r][0]) in save.StarSignsUnlocked:
            cache.DNSM.StarSignsDL.push(str(r))
t = cache.DNSM
t.StarSigns = new StringMap()
if null != save.PersonalValuesMap:
    t = save.PersonalValuesMap
    if "StarSign" in save.PersonalValuesMap:
        n = 0
        while n < 2:
            r = n
            n += 1
            if r == 0
                or chipBonuses("star") == 1
                and not (RiftStuff("enabledStarSigns", 0) >= 1):
                RiftStuff_value = RiftStuff("enabledStarSigns", 0) - 1
                if r == 1:
                    t = cache.DNSM
                    t.StarSignsDL = str(save.PersonalValuesMap.StarSign).split(",")
                    g = keys(cache.DNSM.StarSigns)
                    d = len(g)
                    b = 0
                    while b < d:
                        p = g[b++]
                        if cache.DNSM.StarSigns[str(p)] < 0:
                            cache.DNSM.StarSignsDL2[str(p)] = cache.DNSM.StarSigns[str(p)]
                if "0" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.PctDmg = 1 + cache.DNSM.StarSigns.PctDmg
                    cache.DNSM.StarSigns.STR = 3 + cache.DNSM.StarSigns.STR
                if "1" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.MoveSpd = 2 + cache.DNSM.StarSigns.MoveSpd
                    cache.DNSM.StarSigns.AGI = 3 + cache.DNSM.StarSigns.AGI
                if "2" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.MainXP = 1 + cache.DNSM.StarSigns.MainXP
                    cache.DNSM.StarSigns.WIS = 3 + cache.DNSM.StarSigns.WIS
                if "3" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.TalPts1 = 3 + cache.DNSM.StarSigns.TalPts1
                    cache.DNSM.StarSigns.LUK = 3 + cache.DNSM.StarSigns.LUK
                if "4" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.MiningEff = 5 + cache.DNSM.StarSigns.MiningEff
                    cache.DNSM.StarSigns.MultiOre = 20 + cache.DNSM.StarSigns.MultiOre
                if "5" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.ChopEff = 5 + cache.DNSM.StarSigns.ChopEff
                    cache.DNSM.StarSigns.MultiLog = 20 + cache.DNSM.StarSigns.MultiLog
                if "6" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.FishEff = 5 + cache.DNSM.StarSigns.FishEff
                    cache.DNSM.StarSigns.MultiFish = 20 + cache.DNSM.StarSigns.MultiFish
                if "7" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.CatchingEff = 5
                      + cache.DNSM.StarSigns.CatchingEff
                    cache.DNSM.StarSigns.MultiBug = 20 + cache.DNSM.StarSigns.MultiBug
                if "8" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.MoveSpd = 4 + cache.DNSM.StarSigns.MoveSpd
                    if "8" in str(save.PersonalValuesMap.StarSign).split(","):
                        cache.DNSM.StarSigns.RingDrop = 1
                if "9" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.TimeCandy = 20 + cache.DNSM.StarSigns.TimeCandy
                if "10" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.ExpActive = 15 + cache.DNSM.StarSigns.ExpActive
                if "11" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.CarryCap = 10 + cache.DNSM.StarSigns.CarryCap
                if "12" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.DefPct = 6 + cache.DNSM.StarSigns.DefPct
                    cache.DNSM.StarSigns.WepPow = 2 + cache.DNSM.StarSigns.WepPow
                if "13" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.AccPct = 4 + cache.DNSM.StarSigns.AccPct
                    cache.DNSM.StarSigns.MoveSpd = 2 + cache.DNSM.StarSigns.MoveSpd
                if "14" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.Drop = 5 + cache.DNSM.StarSigns.Drop
                if "15" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.STR = 8 + cache.DNSM.StarSigns.STR
                if "16" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.AGI = 8 + cache.DNSM.StarSigns.AGI
                if "17" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.WIS = 8 + cache.DNSM.StarSigns.WIS
                if "18" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.LUK = 8 + cache.DNSM.StarSigns.LUK
                if "19" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.FightAFK = 2 + cache.DNSM.StarSigns.FightAFK
                if "20" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.SkillAFK = 2 + cache.DNSM.StarSigns.SkillAFK
                if "21" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.Minigame = 30 + cache.DNSM.StarSigns.Minigame
                if "22" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.NoConsumeFood = 10
                      + cache.DNSM.StarSigns.NoConsumeFood
                    cache.DNSM.StarSigns.FoodEffect = 15
                      + cache.DNSM.StarSigns.FoodEffect
                if "23" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.TownSkillSpd = 10
                      + cache.DNSM.StarSigns.TownSkillSpd
                if "24" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.MainXP = 3 + cache.DNSM.StarSigns.MainXP
                if "25" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.CarryCap = 5 + cache.DNSM.StarSigns.CarryCap
                    cache.DNSM.StarSigns.SkillAFK = 1 + cache.DNSM.StarSigns.SkillAFK
                    cache.DNSM.StarSigns.SkillProw = 2 + cache.DNSM.StarSigns.SkillProw
                if "26" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.MobRespawn = 2
                      + cache.DNSM.StarSigns.MobRespawn
                if "27" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.BossDamage = 3
                      + cache.DNSM.StarSigns.BossDamage
                    cache.DNSM.StarSigns.CritChance = 4
                      + cache.DNSM.StarSigns.CritChance
                if "28" in cache.DNSM.StarSignsDL:
                    if RiftStuff_value < 28:
                        cache.DNSM.StarSigns.TotalHP = -80
                        cache.DNSM.StarSigns.DefPct = -50 + cache.DNSM.StarSigns.DefPct
                    cache.DNSM.StarSigns.FightAFK = 6 + cache.DNSM.StarSigns.FightAFK
                if "29" in cache.DNSM.StarSignsDL:
                    if RiftStuff_value < 29:
                        cache.DNSM.StarSigns.FightAFK = -6
                          + cache.DNSM.StarSigns.FightAFK
                        cache.DNSM.StarSigns.SkillAFK = -6
                          + cache.DNSM.StarSigns.SkillAFK
                    cache.DNSM.StarSigns.CarryCap = 30 + cache.DNSM.StarSigns.CarryCap
                if "30" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.SkillEXP = 3 + cache.DNSM.StarSigns.SkillEXP
                if "31" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.STR = 4 + cache.DNSM.StarSigns.STR
                    cache.DNSM.StarSigns.AGI = 4 + cache.DNSM.StarSigns.AGI
                    cache.DNSM.StarSigns.WIS = 4 + cache.DNSM.StarSigns.WIS
                    cache.DNSM.StarSigns.LUK = 4 + cache.DNSM.StarSigns.LUK
                if "32" in cache.DNSM.StarSignsDL:
                    if RiftStuff_value < 32:
                        cache.DNSM.StarSigns.MoveSpd = -3 + cache.DNSM.StarSigns.MoveSpd
                    cache.DNSM.StarSigns.DefPct = 5 + cache.DNSM.StarSigns.DefPct
                    cache.DNSM.StarSigns.PctDmg = 2 + cache.DNSM.StarSigns.PctDmg
                if "34" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.pctSTR = 1 + cache.DNSM.StarSigns.pctSTR
                    cache.DNSM.StarSigns.pctAGI = 1 + cache.DNSM.StarSigns.pctAGI
                    cache.DNSM.StarSigns.pctWIS = 1 + cache.DNSM.StarSigns.pctWIS
                    cache.DNSM.StarSigns.pctLUK = 1 + cache.DNSM.StarSigns.pctLUK
                if "35" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.AccPct = 10 + cache.DNSM.StarSigns.AccPct
                if "36" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.DefPct = 10 + cache.DNSM.StarSigns.DefPct
                if "37" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.pctSTR = 3 + cache.DNSM.StarSigns.pctSTR
                if "38" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.pctAGI = 3 + cache.DNSM.StarSigns.pctAGI
                if "39" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.pctWIS = 3 + cache.DNSM.StarSigns.pctWIS
                if "40" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.pctLUK = 3 + cache.DNSM.StarSigns.pctLUK
                if "41" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.pctCardDrop = 15
                      + cache.DNSM.StarSigns.pctCardDrop
                if "42" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.BossDamage = 3
                      + cache.DNSM.StarSigns.BossDamage
                if "44" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.pctCritter = 2
                      + cache.DNSM.StarSigns.pctCritter
                    cache.DNSM.StarSigns.TrapEff = 10 + cache.DNSM.StarSigns.TrapEff
                if "45" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.ConstExp = 25 + cache.DNSM.StarSigns.ConstExp
                if "46" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.WorshEff = 15 + cache.DNSM.StarSigns.WorshEff
                    cache.DNSM.StarSigns.WorshExp = 15 + cache.DNSM.StarSigns.WorshExp
                if "47" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.MultiKill = 15 + cache.DNSM.StarSigns.MultiKill
                if "48" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.TC40p = 40 + cache.DNSM.StarSigns.TC40p
                if "49" in cache.DNSM.StarSignsDL and save.Lv0[0] > 59:
                    cache.DNSM.StarSigns.MobRespawn = 4
                      + cache.DNSM.StarSigns.MobRespawn
                if "50" in cache.DNSM.StarSignsDL and save.Lv0[0] > 69:
                    cache.DNSM.StarSigns.SkillEXP = 6 + cache.DNSM.StarSigns.SkillEXP
                if "51" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.PctDmg = 20 + cache.DNSM.StarSigns.PctDmg
                    if RiftStuff_value < 51:
                        cache.DNSM.StarSigns.MoveSpd = -12
                          + cache.DNSM.StarSigns.MoveSpd
                if "52" in cache.DNSM.StarSignsDL and save.Lv0[0] > 79:
                    cache.DNSM.StarSigns.MainXP = 6 + cache.DNSM.StarSigns.MainXP
                if "53" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.PctDmg = 6 + cache.DNSM.StarSigns.PctDmg
                if "54" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.PctDmg = 15 + cache.DNSM.StarSigns.PctDmg
                    if RiftStuff_value < 54:
                        cache.DNSM.StarSigns.FightAFK = -7
                          + cache.DNSM.StarSigns.FightAFK
                if "55" in cache.DNSM.StarSignsDL and save.Lv0[0] > 89:
                    cache.DNSM.StarSigns.SkillAFK = 4 + cache.DNSM.StarSigns.SkillAFK
                if "56" in cache.DNSM.StarSignsDL and save.Lv0[0] > 99:
                    cache.DNSM.StarSigns.FightAFK = 4 + cache.DNSM.StarSigns.FightAFK
                if "57" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns["57a"] = 35 + cache.DNSM.StarSigns["57a"]
                    cache.DNSM.StarSigns["57b"] = 15 + cache.DNSM.StarSigns["57b"]
                if "58" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[58] = 15 + cache.DNSM.StarSigns[58]
                if "59" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[59] = 30 + cache.DNSM.StarSigns[59]
                if "60" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[60] = 20 + cache.DNSM.StarSigns[60]
                if "61" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[61] = 15 + cache.DNSM.StarSigns[61]
                if "62" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[62] = 30 + cache.DNSM.StarSigns[62]
                if "63" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[63] = 20 + cache.DNSM.StarSigns[63]
                if "64" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.STR = 50 + cache.DNSM.StarSigns.STR
                if "65" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[65] = 3 + cache.DNSM.StarSigns[65]
                if "66" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[66] = 20 + cache.DNSM.StarSigns[66]
                if "67" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[67] = 15 + cache.DNSM.StarSigns[67]
                if "68" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.AGI = 50 + cache.DNSM.StarSigns.AGI
                if "69" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[69] = 20 + cache.DNSM.StarSigns[69]
                if "70" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.PctDmg = 25 + cache.DNSM.StarSigns.PctDmg
                if "71" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.LUK = 50 + cache.DNSM.StarSigns.LUK
                if "72" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.WIS = 50 + cache.DNSM.StarSigns.WIS
                if "73" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[73] = 12 + cache.DNSM.StarSigns[73]
                if "74" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[74] = 15 + cache.DNSM.StarSigns[74]
                if "75" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[75] = 10 + cache.DNSM.StarSigns[75]
                if "76" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns.Drop = 12 + cache.DNSM.StarSigns.Drop
                if "77" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[77] = 20 + cache.DNSM.StarSigns[77]
                if "78" in cache.DNSM.StarSignsDL:
                    cache.DNSM.StarSigns[78] = 3 + cache.DNSM.StarSigns[78]
            In = 0
            while In < len(An):
                Fn = keys(yn)[In++]
                cache.DNSM.StarSigns[str(Fn)] = cache.DNSM.StarSignsDL2[str(Fn)]
        t = save.StarSignsUnlocked
        if "Seraph_Cosmos" in save.StarSignsUnlocked:
            g = keys(cache.DNSM.StarSigns)
            d = len(g)
            b = 0
            while b < d:
                p = g[b++]
                if cache.DNSM.StarSigns[str(p)] > 0:
                    t = cache.DNSM.StarSigns
                    t[str(p)] = cache.DNSM.StarSigns[str(p)]
                        * max(
                            1,
                            min(
                                2, 1
                                + chipBonuses("star")
                                * floor((999 + RiftStuff("enabledStarSigns", 0)) / 1000)
                            )
                        )
                        * (1 + Summoning2("MeritocBonusz", 22, 0) / 100)
                        * min(
                            5,
                            pow(
                                1.1
                                + min(save.Arcane[40], 10) / 100,
                                ceil((save.Lv0[18] + 1) / 20)
                            )
                        )
else:
    save.PersonalValuesMap = new StringMap()
```

**Uses:** `RiftStuff`, `Summoning2`, `chipBonuses`, `push`, `split`  
**Reads:** `Arcane`, `CustomLists`, `DNSM`, `Lv0`, `PersonalValuesMap`, `StarSignsUnlocked`  

### _customBlock_WhenUPressPlayButton

**Tables:** `AchSteam2Reg[*]`, `RANDOlist[2]`, `RANDOlist[2][*]`, `RANDOlist[3]`, `RANDOlist[3][*]`, `RANDOlist[42][*]`, `SaltLicks`, `SaltLicks[*][4]`, `StampDescriptions[2]`

```python
e = save.PlayerDATABASE
t = keys(e)
i = len(t)
n = 0
while n < i:
    e = t[n++]
    save.DummyText = str(e)
    s = save.PlayerDATABASE
    e = save.DummyText
    r = keys(s[e].NPCdialogue)
    temp = len(r)
    e = 0
    while e < temp:
        s = r[e++]
        if "Scripticus" == s:
            if save.PlayerDATABASE[save.DummyText].QuestComplete[s + "2"] == -1:
                save.PlayerDATABASE[save.DummyText].NPCdialogue[str(s)] = 0
        elif save.PlayerDATABASE[save.DummyText].QuestComplete[s + "1"] == -1:
            save.PlayerDATABASE[save.DummyText].NPCdialogue[str(s)] = 0
if save.DoOnceREAL == 0 or save.DoOnceREAL == 1:
    save.DoOnceREAL = 2
    if save.Tasks[4][0] == 0 and save.AnvilCraftStatus[1][6] != -1:
        for index in range(43):
            save.AnvilCraftStatus[1][index] = if index < 4 or index >= 18 and index < 24 or index == 39 or index == 40 then max(0, save.AnvilCraftStatus[1][index]) else -1
if save.DoOnceREAL < 4:
    save.DoOnceREAL = 4.1
    if save.Tasks[4][0] == 0:
        for temp in range(len(CustomLists.RANDOlist[2])):
            save.AnvilCraftStatus[0][floor(CustomLists.RANDOlist[2][temp])] = -1
        for temp in range(len(CustomLists.RANDOlist[3])):
            save.AnvilCraftStatus[1][floor(CustomLists.RANDOlist[3][temp])] = -1
if save.DoOnceREAL < 5:
    save.DoOnceREAL = 5.1
    if save.GemItemsPurchased[72] > 0:
        save.GemsOwned += 175
    if save.GemItemsPurchased[72] > 1:
        save.GemsOwned += 225
    if save.GemItemsPurchased[72] > 2:
        save.GemsOwned += 275
    if save.GemItemsPurchased[72] > 3:
        save.GemsOwned += 325
    save.GemItemsPurchased[72] = 0
if save.DoOnceREAL < 6:
    save.DoOnceREAL = 6.1
    if save.CurrenciesOwned.TalentPoints[1] > 20:
        save.CurrenciesOwned.TalentPoints[1] = 20
    for index2 in range(len(CustomLists.StampDescriptions[2 = WhenUPressPlayButton])):
        if save.StampLevelMAX[2][index2] > 0:
            save.StampLevel[2][index2] = 0
            save.StampLevelMAX[2][index2] = StampDetails(2000 + index2)[4]
if save.DoOnceREAL < 7:
    save.DoOnceREAL = 7.1
    r = 0
    s = len(save.OptionsListAccount)
    while r < s:
        temp = r
        r += 1
        if temp > 35:
            save.OptionsListAccount[temp] = 0
    if len(save.OptionsListAccount) >= 51 and len(save.OptionsListAccount) < 60:
        r = 0
        while r < (len(save.OptionsListAccount) - 50):
            r += 1
            save.OptionsListAccount.splice(
                50, 1
            )
    save.OptionsListAccount[36] = 0
    save.OptionsListAccount[37] = ""
    save.OptionsListAccount[38] = 0
    save.OptionsListAccount[39] = 6
    save.OptionsListAccount[40] = 0
    if len(save.GetPlayersUsernames) > 2:
        save.OptionsListAccount[42] = 1
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        s = save.PlayerDATABASE[str(e)].PersonalValuesMap
        s.StarSign = str(save.PlayerDATABASE[str(e)].PersonalValuesMap.StarSign)
        save.PlayerDATABASE[str(e)].OptionsList[26] = 0
    for temp in range(9): # walks save.GuildTasks[1..9]
        save.GuildTasks[temp + 1][0] = if temp < 5 then temp
          + 3 * floor(temp / 3) else round(temp - 2 + 15 * floor(temp / 8))
        save.GuildTasks[temp + 1][1] = 0
        save.GuildTasks[temp + 1][2] = 0
if save.DoOnceREAL < 8:
    save.DoOnceREAL = 8.1
    save.OptionsListAccount[25] = 1
if save.DoOnceREAL < 9.7:
    save.DoOnceREAL = 9.8
    save.GemItemsPurchased[75] = 0
    save.AnvilCraftStatus[1][floor(60)] = -1
    save.AnvilCraftStatus[1][floor(61)] = -1
    save.AnvilCraftStatus[1][floor(62)] = -1
    save.AnvilCraftStatus[1][floor(63)] = -1
    save.AnvilCraftStatus[1][floor(64)] = -1
    save.AnvilCraftStatus[1][floor(65)] = -1
    save.AnvilCraftStatus[1][floor(66)] = -1
    save.AnvilCraftStatus[1][floor(67)] = -1
    save.OptionsListAccount[50] = 45
    save.OptionsListAccount[51] = 47
    save.OptionsListAccount[52] = 39
    save.Tasks[4][2] += 2 * max(0, round(save.Tasks[2][1][5]))
    save.Tasks[2][1][5] = 0
if save.DoOnceREAL < 11.2:
    save.DoOnceREAL = 11.3
    if len(save.KillsLeft2Advance[17]) < 1:
        save.KillsLeft2Advance[17].push(0)
    save.OptionsListAccount[25] = 1
    save.OptionsListAccount[29] = 0
if save.DoOnceREAL < 11.8:
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        save.PlayerDATABASE[str(e)].MaxCarryCap.Critters = 10
        save.PlayerDATABASE[str(e)].MaxCarryCap.Souls = 10
    save.DoOnceREAL = 11.9
if save.DoOnceREAL < 12.5:
    s = save.TimeAway
    s.Construction = save.TimeAway.GlobalTime
    s = save.TimeAway
    s.Printer = save.TimeAway.GlobalTime
    save.TimeAway.BookLib = 0
    save.DoOnceREAL = 12.6
if save.DoOnceREAL < 13.5:
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        for index3 in range(len(save.PlayerDATABASE[str(e)].SkillLevelsMAX)):
            if save.PlayerDATABASE[str(e)].SkillLevelsMAX[index3] > 110:
                save.PlayerDATABASE[str(e)].SkillLevelsMAX[index3] = 100
    save.Printer = []
    save.Printer.push(0)
    save.Printer.push(0)
    save.Printer.push(0)
    save.Printer.push(0)
    save.Printer.push(0)
    r = 0
    while r < 18:
        r += 1
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
    for temp in range(18): # walks save.KillsLeft2Advance[100..117]
        e = save.PlayerDATABASE
        t = keys(e)
        i = len(t)
        n = 0
        while n < i:
            e = t[n++]
            save.PlayerDATABASE[str(e)].KillsLeft2Advance[100
              + temp] = FirebaseStorage.deepCopyList(save.KillsLeft2Advance[100 + temp])
    save.DummyList = []
    save.DoOnceREAL = 13.7
if save.DoOnceREAL < 14:
    save.CogOrder = []
    r = 0
    while r < 228:
        r += 1
        save.CogOrder.push("Blank")
    save.CogMap = []
    r = 0
    while r < 228:
        r += 1
        save.CogMap.push(new StringMap())
    save.FlagUnlock = []
    r = 0
    while r < 96:
        temp = r
        r += 1
        if temp >= 28
            and temp <= 31
            or temp >= 40
            and temp <= 43
            or temp >= 52
            and temp <= 55
            or temp >= 64
            and temp <= 67:
            save.FlagUnlock.push(-11)
        else:
            save.FlagUnlock.push(0)
    save.DoOnceREAL = 14.1
if save.DoOnceREAL < 14.5:
    save.DoOnceREAL = 14.7
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        save.PlayerDATABASE[str(e)].PlayerStuff[0] = 50
    for index4 in range(27): # walks save.TowerInfo[0..26]
        save.TowerInfo[index4] = 0
if save.DoOnceREAL < 15:
    save.DoOnceREAL = 15.5
    save.GemItemsPurchased[75] = 0
if save.DoOnceREAL < 18.2:
    save.DoOnceREAL = 18.5
    s = len(CustomLists.SaltLicks)
    for temp in range(s): # walks save.SaltLick[0..s - 1]
        if save.SaltLick[temp] > CustomLists.SaltLicks[temp][4]:
            save.SaltLick[temp] = round(CustomLists.SaltLicks[temp][4])
    for temp in range(18): # walks save.KillsLeft2Advance[100..117]
        e = save.PlayerDATABASE
        t = keys(e)
        i = len(t)
        n = 0
        while n < i:
            e = t[n++]
            if save.PlayerDATABASE[str(e)].KillsLeft2Advance[100 + temp][0] == 1000:
                save.PlayerDATABASE[str(e)].KillsLeft2Advance[100
                  + temp] = FirebaseStorage.deepCopyList(save.KillsLeft2Advance[100
                  + temp])
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        if WorkbenchStuff("maxBookLv", 0, 0) > 120:
            r = 0
            while r < len(save.PlayerDATABASE[str(e)].SkillLevelsMAX):
                temp = r
                r += 1
                if temp < 615
                    and save.PlayerDATABASE[str(e)].SkillLevelsMAX[temp] > WorkbenchStuff("maxBookLv", 0, 0):
                    save.PlayerDATABASE[str(e)].SkillLevelsMAX[temp] = WorkbenchStuff("maxBookLv", 0, 0)
    r = 0
    while r < 63:
        temp = r
        r += 1
        if 5 + 2 * temp < len(save.Printer):
            s = save.ItemDefinitionsGET
            if "bOre" == s[str(save.Printer[5 + 2 * temp])].typeGen:
                save.Printer[5 + 2 * temp] = "Blank"
                save.Printer[6 + 2 * temp] = 0
if save.DoOnceREAL < 21:
    save.DoOnceREAL = 21.5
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
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        s = save.PlayerDATABASE[str(e)]
        s.ObolEquippedMap = FirebaseStorage.deepCopyList(save.DummyList2)
    save.DummyList2 = []
    r = 0
    while r < 24:
        r += 1
        save.DummyList2.push(new StringMap())
    save.ObolEquippedMap[1] = save.DummyList2
    save.DummyList2 = []
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.DummyList2.push(new StringMap())
    save.ObolEquippedMap[2] = save.DummyList2
    save.DummyList2 = []
    save.DummyList2.push(new StringMap())
    save.ObolEquippedMap[3] = save.DummyList2
    r = []
    t = Engine.engine
    save.DummyList2 = r
    save.OptionsListAccount[29] = 0
    r = 0
    save.OptionsListAccount[25] = 0
    while r < 63:
        temp = r
        r += 1
        if 5 + 2 * temp < len(save.Printer):
            s = save.ItemDefinitionsGET
            if "bOre" == s[str(save.Printer[5 + 2 * temp])].typeGen:
                save.Printer[5 + 2 * temp] = "Blank"
                save.Printer[6 + 2 * temp] = 0
if save.DoOnceREAL < 22:
    save.DoOnceREAL = 22.5
    if len(save.OptionsListAccount) < 70:
        r = 0
        while r < 30:
            r += 1
            save.OptionsListAccount.push(0)
if save.DoOnceREAL < 23:
    save.DoOnceREAL = 23.2
    if "LockedInvSpace" == save.ObolEquippedOrder[2][0]:
        save.ObolEquippedOrder[2][0] = "Blank"
    if "LockedInvSpace" == save.ObolEquippedOrder[2][1]:
        save.ObolEquippedOrder[2][1] = "Blank"
    if "LockedInvSpace" == save.ObolEquippedOrder[2][2]:
        save.ObolEquippedOrder[2][2] = "Blank"
    if save.GemItemsPurchased[111] > 0.1:
        save.GemsOwned += 375
if save.DoOnceREAL < 24:
    save.DoOnceREAL = 24.1
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        if save.PlayerDATABASE[str(e)].NPCdialogue.Coastiolyte == 9999:
            save.PlayerDATABASE[str(e)].NPCdialogue.Coastiolyte = 0
            resetQuest("Coastiolyte", 0)
            resetQuest("Coastiolyte", 1)
            resetQuest("Coastiolyte", 2)
            resetQuest("Coastiolyte", 3)
            resetQuest("Coastiolyte", 4)
            resetQuest("Coastiolyte", 5)
            resetQuest("Coastiolyte", 6)
            resetQuest("Coastiolyte", 7)
            resetQuest("Coastiolyte", 8)
            resetQuest("Coastiolyte", 9)
            resetQuest("Coastiolyte", 10)
            resetQuest("Coastiolyte", 11)
            resetQuest("Coastiolyte", 12)
            resetQuest("Coastiolyte", 13)
            resetQuest("Coastiolyte", 14)
if save.DoOnceREAL < 26:
    save.DoOnceREAL = 26.5
    save.MonsterRespawnTime[149] = 2
    for index5 in range(30): # walks save.MonsterRespawnTime[468..497]
        save.MonsterRespawnTime[468 + index5] = 2
    if save.Tasks[3][2][12] == 1:
        save.AnvilCraftStatus[2][28] = 0
    if save.OptionsListAccount[65] == 1:
        save.GemsOwned = round(save.GemsOwned + 200)
    elif save.OptionsListAccount[65] == 3:
        save.GemsOwned = round(save.GemsOwned + 160)
    elif save.OptionsListAccount[65] == 2:
        save.GemsOwned = round(save.GemsOwned + 120)
    elif save.OptionsListAccount[65] == 4:
        save.GemsOwned = round(save.GemsOwned + 100)
    if save.Cards[0].SummerEvent1 > 350:
        save.OptionsListAccount[68] = 1
    if save.OptionsListAccount[26] == 2:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
if save.DoOnceREAL < 27:
    save.DoOnceREAL = 27.5
    if save.OptionsListAccount[26] == 4 and save.ServerGemsReceived > 1400:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
if save.DoOnceREAL < 35:
    save.DoOnceREAL = 35.5
    for index6 in range(len(save.SteamAchieve)):
        if save.SteamAchieve[index6] == -1:
            save.AchieveReg[floor(CustomLists.AchSteam2Reg[index6])] = -1
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        if save.PlayerDATABASE[str(e)].CharacterClass == 3:
            Reg_ach_add_status(118, 1)
        elif save.PlayerDATABASE[str(e)].CharacterClass >= 8
            and save.PlayerDATABASE[str(e)].CharacterClass <= 13
            or save.PlayerDATABASE[str(e)].CharacterClass >= 20
            and save.PlayerDATABASE[str(e)].CharacterClass <= 22
            or save.PlayerDATABASE[str(e)].CharacterClass >= 32
            and save.PlayerDATABASE[str(e)].CharacterClass <= 34:
            Reg_ach_add_status(82, 1)
if save.DoOnceREAL < 36:
    s = save.TimeAway
    s.Arcade = save.TimeAway.GlobalTime
    save.DoOnceREAL = 36.5
    for index7 in range(6): # walks save.FurnaceLevels[0..5]
        if round(save.FurnaceLevels[index7]) >= CustomLists.RANDOlist[42][index7]:
            save.FurnaceLevels[index7] = CustomLists.RANDOlist[42][index7]
    save.OptionsListAccount[74] = 0
    save.OptionsListAccount[74] = 15
if save.DoOnceREAL < 40:
    save.DoOnceREAL = 40.5
    save.OptionsListAccount[71] = 0
    save.OptionsListAccount[72 = Dungeon credits] = 0
    save.OptionsListAccount[73] = 0
    save.AnvilCraftStatus[0][59] = -1
    if len(save.AnvilCraftStatus) > 1:
        save.AnvilCraftStatus[1][44] = -1
    if len(save.AnvilCraftStatus) > 2:
        save.AnvilCraftStatus[2][59] = -1
if save.DoOnceREAL < 42
    and (save.OptionsListAccount[76] = 25, save.OptionsListAccount[77] = 0, save.DoOnceREAL = 42.5, save.OptionsListAccount[26] == 1 or save.OptionsListAccount[26] == 4 and save.ServerGemsReceived > 2400 or save.ServerGemsReceived > 3999):
    save.OptionsListAccount[26] = 0
    FirebaseStorage.cleanMarkedFiles(false)
if save.DoOnceREAL < 50:
    save.DoOnceREAL = 51.5
    save.GemItemsPurchased[75] = 0
    if save.OptionsListAccount[26] == 4:
        save.OptionsListAccount[26] = 0
        FirebaseStorage.cleanMarkedFiles(false)
    for index8 in range(len(save.SteamAchieve)):
        if save.SteamAchieve[index8] == -1:
            save.AchieveReg[floor(CustomLists.AchSteam2Reg[index8])] = -1
    e = save.PlayerDATABASE
    t = keys(e)
    i = len(t)
    n = 0
    while n < i:
        e = t[n++]
        if save.PlayerDATABASE[str(e)].CharacterClass == 3:
            Reg_ach_add_status(118, 1)
        elif save.PlayerDATABASE[str(e)].CharacterClass >= 8
            and save.PlayerDATABASE[str(e)].CharacterClass <= 13
            or save.PlayerDATABASE[str(e)].CharacterClass >= 20
            and save.PlayerDATABASE[str(e)].CharacterClass <= 22
            or save.PlayerDATABASE[str(e)].CharacterClass >= 32
            and save.PlayerDATABASE[str(e)].CharacterClass <= 34:
            Reg_ach_add_status(82, 1)
OnPlayStart2()
```

**Uses:** `OnPlayStart2`, `Reg_ach_add_status`, `StampDetails`, `WorkbenchStuff`, `push`, `resetQuest`, `splice`  
**Reads:** `AchieveReg`, `AnvilCraftStatus`, `Cards`, `CogMap`, `CogOrder`, `CurrenciesOwned`, `CustomLists`, `DoOnceREAL`, `DummyList`, `DummyList2`, `DummyText`, `FlagUnlock`, `FurnaceLevels`, `GemItemsPurchased`, `GemsOwned`, `GetPlayersUsernames`, `GuildTasks`, `ItemDefinitionsGET`, `KillsLeft2Advance`, `MonsterRespawnTime`, `ObolEquippedMap`, `ObolEquippedOrder`, `OptionsListAccount`, `PlayerDATABASE`, `Printer`, `SaltLick`, `ServerGemsReceived`, `StampLevel`, `StampLevelMAX`, `SteamAchieve`, `Tasks`, `TimeAway`, `TowerInfo`  

### _customBlock_changemonsterDEF

**Tables:** `NinjaInfo`, `NinjaInfo[10]`, `NinjaInfo[10][*]`, `NinjaInfo[10][11]`, `NinjaInfo[11]`, `NinjaInfo[11][*]`, `NinjaInfo[11][11]`, `NinjaInfo[13]`, `NinjaInfo[14]`, `NinjaInfo[15]`, `NinjaInfo[16]`, `NinjaInfo[17]`, `NinjaInfo[18]`, `NinjaInfo[20]`, `NinjaInfo[21]`, `NinjaInfo[3]`, `NinjaInfo[3][*]`, `NinjaInfo[3][0]`, `NinjaInfo[3][10]`, `NinjaInfo[3][1]`, `NinjaInfo[9]`, `NinjaInfo[9][*]`, `NinjaInfo[9][0]`, `NinjaInfo[9][11]`, `NinjaUpg[0][9]`, `NinjaUpg[1][9]`, `NinjaUpg[3][9]`, `NinjaUpg[6][9]`

```python
if "Player" not in getCurrentSceneName():
    if save.CurrentMap == 29:
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[0][2]
        if save.BossInfo[0][0] == 0:
            save.MonsterDefinitionsGET.rockG.MonsterHPTotal = 3000
            save.MonsterDefinitionsGET.rockB.MonsterHPTotal = 3000
        elif save.BossInfo[0][0] == 1:
            save.MonsterDefinitionsGET.rockG.MonsterHPTotal = 500000
            save.MonsterDefinitionsGET.rockB.MonsterHPTotal = 500000
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[0][2]
    if save.CurrentMap == 66:
        e = save.MonsterDefinitionsGET.EfauntArm
        e.Defence = save.BossInfo[1][2]
        e = save.MonsterDefinitionsGET.BossPart
        e.Defence = save.BossInfo[1][2]
    if save.OptionsListAccount[232] > 0.99:
        if CustomLists.NinjaInfo[3 = DoorMaxHP][1] == 150
            or save.CurrentMap == 166
            and save.OptionsListAccount[231] != 0:
            if save.OptionsListAccount[231] != 0:
                e = CustomLists
                e.NinjaInfo = CustomLists2.NinjaInfo()
                e = CustomLists
                e.NinjaInfo = FirebaseStorage.deepCopyList(CustomLists.NinjaInfo)
                for i in range(len(CustomLists.NinjaInfo[3 = DoorMaxHP])):
                    CustomLists.NinjaInfo[3 = DoorMaxHP][i] = 0.01
                        * CustomLists.NinjaInfo[3 = DoorMaxHP][i]
                        * pow(
                            CustomLists.NinjaInfo[3 = DoorMaxHP][10],
                            save.OptionsListAccount[231]
                        )
                CustomLists.NinjaInfo[3 = DoorMaxHP][0] = 1
                for i in range(len(CustomLists.NinjaInfo[9 = DetectionDEC])):
                    CustomLists.NinjaInfo[9 = DetectionDEC][i] = 0.1
                        * CustomLists.NinjaInfo[9 = DetectionDEC][i]
                        * pow(
                            CustomLists.NinjaInfo[9 = DetectionDEC][11],
                            save.OptionsListAccount[231]
                        )
                CustomLists.NinjaInfo[9 = DetectionDEC][0] = 0.01
                for i in range(len(CustomLists.NinjaInfo[10 = coin])):
                    CustomLists.NinjaInfo[10 = coin][i] = 0.1
                        * CustomLists.NinjaInfo[10 = coin][i]
                        * pow(
                            CustomLists.NinjaInfo[10 = coin][11],
                            save.OptionsListAccount[231]
                        )
                for i in range(len(CustomLists.NinjaInfo[11 = xp])):
                    CustomLists.NinjaInfo[11 = xp][i] = 0.1
                        * CustomLists.NinjaInfo[11 = xp][i]
                        * pow(
                            CustomLists.NinjaInfo[11 = xp][11],
                            save.OptionsListAccount[231]
                        )
        elif save.OptionsListAccount[231] == 0:
            e = CustomLists
            e.NinjaInfo = CustomLists2.NinjaInfo()
        if save.OptionsListAccount[232] >= 1:
            CustomLists.NinjaUpg[6][9] = 10
            CustomLists.NinjaUpg[3][9] = 5
        if save.OptionsListAccount[232] >= 3:
            CustomLists.NinjaUpg[1][9] = 4
        if save.OptionsListAccount[232] >= 5:
            CustomLists.NinjaUpg[0][9] = 1
        if save.OptionsListAccount[231] >= 1:
            if len(CustomLists.NinjaInfo[13]) < 14:
                e = CustomLists.NinjaInfo[13]
                e.splice(
                    (len(CustomLists.NinjaInfo[13]) - 2), 0, "NjGem0"
                )
                e = CustomLists.NinjaInfo[13]
                e.splice(
                    (len(CustomLists.NinjaInfo[13]) - 2), 0, "0.08"
                )
            if len(CustomLists.NinjaInfo[15]) < 12:
                e = CustomLists.NinjaInfo[15]
                e.splice(
                    (len(CustomLists.NinjaInfo[15]) - 2), 0, "NjGem1"
                )
                e = CustomLists.NinjaInfo[15]
                e.splice(
                    (len(CustomLists.NinjaInfo[15]) - 2), 0, "0.07"
                )
            if len(CustomLists.NinjaInfo[17]) < 10:
                e = CustomLists.NinjaInfo[17]
                e.splice(
                    (len(CustomLists.NinjaInfo[17]) - 2), 0, "NjGem2"
                )
                e = CustomLists.NinjaInfo[17]
                e.splice(
                    (len(CustomLists.NinjaInfo[17]) - 2), 0, "0.06"
                )
            if len(CustomLists.NinjaInfo[20]) < 10:
                e = CustomLists.NinjaInfo[20]
                e.splice(
                    (len(CustomLists.NinjaInfo[20]) - 2), 0, "NjGem3"
                )
                e = CustomLists.NinjaInfo[20]
                e.splice(
                    (len(CustomLists.NinjaInfo[20]) - 2), 0, "0.05"
                )
            if Thingies("hasClassTypeN", 29, 0) > 0:
                if "NjGem6" not in CustomLists.NinjaInfo[16]:
                    e = CustomLists.NinjaInfo[16]
                    e.splice(
                        (len(CustomLists.NinjaInfo[16]) - 2), 0, "NjGem6"
                    )
                    e = CustomLists.NinjaInfo[16]
                    e.splice(
                        (len(CustomLists.NinjaInfo[16]) - 2), 0, "0.08"
                    )
                if "NjGem7" not in CustomLists.NinjaInfo[21]:
                    e = CustomLists.NinjaInfo[21]
                    e.splice(
                        (len(CustomLists.NinjaInfo[21]) - 2), 0, "NjGem7"
                    )
                    e = CustomLists.NinjaInfo[21]
                    e.splice(
                        (len(CustomLists.NinjaInfo[21]) - 2), 0, "0.08"
                    )
        if save.OptionsListAccount[231] >= 2:
            if len(CustomLists.NinjaInfo[14]) < 12:
                e = CustomLists.NinjaInfo[14]
                e.splice(
                    (len(CustomLists.NinjaInfo[14]) - 2), 0, "NjTr20"
                )
                e = CustomLists.NinjaInfo[14]
                e.splice(
                    (len(CustomLists.NinjaInfo[14]) - 2), 0, "0.15"
                )
                e = CustomLists.NinjaInfo[14]
                e.splice(
                    (len(CustomLists.NinjaInfo[14]) - 2), 0, "NjGem4"
                )
                e = CustomLists.NinjaInfo[14]
                e.splice(
                    (len(CustomLists.NinjaInfo[14]) - 2), 0, "0.05"
                )
            if len(CustomLists.NinjaInfo[15]) < 14:
                e = CustomLists.NinjaInfo[15]
                e.splice(
                    (len(CustomLists.NinjaInfo[15]) - 2), 0, "NjTr24"
                )
                e = CustomLists.NinjaInfo[15]
                e.splice(
                    (len(CustomLists.NinjaInfo[15]) - 2), 0, "0.14"
                )
            if "NjTr21" not in CustomLists.NinjaInfo[16]:
                e = CustomLists.NinjaInfo[16]
                e.splice(
                    (len(CustomLists.NinjaInfo[16]) - 2), 0, "NjTr21"
                )
                e = CustomLists.NinjaInfo[16]
                e.splice(
                    (len(CustomLists.NinjaInfo[16]) - 2), 0, "0.14"
                )
            if len(CustomLists.NinjaInfo[18]) < 10:
                e = CustomLists.NinjaInfo[18]
                e.splice(
                    (len(CustomLists.NinjaInfo[18]) - 2), 0, "NjTr22"
                )
                e = CustomLists.NinjaInfo[18]
                e.splice(
                    (len(CustomLists.NinjaInfo[18]) - 2), 0, "0.13"
                )
                e = CustomLists.NinjaInfo[18]
                e.splice(
                    (len(CustomLists.NinjaInfo[18]) - 2), 0, "NjGem5"
                )
                e = CustomLists.NinjaInfo[18]
                e.splice(
                    (len(CustomLists.NinjaInfo[18]) - 2), 0, "0.05"
                )
            if "NjTr23" not in CustomLists.NinjaInfo[21]:
                e = CustomLists.NinjaInfo[21]
                e.splice(
                    (len(CustomLists.NinjaInfo[21]) - 2), 0, "NjTr23"
                )
                e = CustomLists.NinjaInfo[21]
                e.splice(
                    (len(CustomLists.NinjaInfo[21]) - 2), 0, "0.12"
                )
```

**Uses:** `Thingies`, `splice`  
**Reads:** `BossInfo`, `CurrentMap`, `CustomLists`, `MonsterDefinitionsGET`, `OptionsListAccount`  

### _customBlock_initialize1

**Tables:** `AlchemyCoords[*]`, `AlchemyDescription[4]`, `AlchemyDescription[5]`, `StatueInfo`, `TaskUnlocks`, `TaskUnlocks[*]`

```python
e = cache.DNSM
e.ChatYvals = new StringMap()
cache.DNSM.ChatChnlSEL = "Map"
cache.DNSM.ChatPgSEL = 0
save.Chat = new StringMap()
save.Chat["Order*"] = []
save.Chat["NumMsgRead*"] = []
save.DummyList2 = []
save.DummyList = []
save.DummyList.push("Note")
save.DummyList.push("Messages_from_all_players_in_your_current_map_show_up_here!")
save.DummyList2.push(save.DummyList)
e = save.Chat
e.Map = save.DummyList2
save.Chat["Order*"].push("Map")
save.Chat["NumMsgRead*"].push(1)
cache.DNSM.ChatYvals.Map = 0
save.DummyList2 = []
save.DummyList = []
save.DummyList.push("Note")
if "" != save.OptionsListAccount[37]:
    save.DummyList.push("Chat_with_all_your_guild_buddies_here!")
else:
    save.DummyList.push("You're_not_in_a_guild_yet._You_can_join_someone_elses_at_any_time,_or_make_your_own_after_reaching_Lv._30!")
save.DummyList2.push(save.DummyList)
e = save.Chat
e.Guild = save.DummyList2
save.Chat["Order*"].push("Guild")
save.Chat["NumMsgRead*"].push(1)
cache.DNSM.ChatYvals.Guild = 0
save.DummyList2 = []
save.DummyList = []
save.DummyList.push("Note")
save.DummyList.push("Messages_from_the_Developer_and_special_occasions_show_up_here!")
save.DummyList2.push(save.DummyList)
e = save.Chat
e.Server = save.DummyList2
save.Chat["Order*"].push("Server")
save.Chat["NumMsgRead*"].push(1)
cache.DNSM.ChatYvals.Server = 0
save.NonCloudsave = []
t = []
save.DummyList = t
save.DummyList.push(1)
save.DummyList.push(0)
save.DummyList.push("N/A")
save.DummyList.push(0)
save.NonCloudsave.push(save.DummyList)
if len(save.StarSignsUnlocked) == 0:
    save.StarSignsUnlocked.The_Buff_Guy = 1
    save.StarSignsUnlocked.Flexo_Bendo = 1
    save.StarSignsUnlocked.The_Book_Worm = 1
    save.StarSignsUnlocked.The_Fuzzy_Dice = 1
if len(save.GemItemsPurchased) < 300:
    for index in range(300):
        if len(save.GemItemsPurchased) < index + 1:
            save.GemItemsPurchased.push(0)
if len(save.OptionsListAccount) < 17:
    save.OptionsListAccount = []
    save.OptionsListAccount.push(2)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(1)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(1)
    save.OptionsListAccount.push(10)
    save.OptionsListAccount.push(10)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(-1)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
if len(save.OptionsListAccount) < 25:
    save.OptionsListAccount.push(1)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push("none.|")
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
if len(save.OptionsListAccount) < 35:
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(
        15 + 4
        * save.GemItemsPurchased[72]
    )
    save.OptionsListAccount.push(0)
if len(save.OptionsListAccount) < 40:
    save.OptionsListAccount.push(1)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push("")
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
while len(save.OptionsListAccount) < 50:
    save.OptionsListAccount.push(0)
if save.OptionsListAccount[37] != 1:
    save.OptionsListAccount
if len(str(save.OptionsListAccount[37])) < 3:
    save.OptionsListAccount[37] = ""
if len(save.OptionsListAccount) >= 51 and len(save.OptionsListAccount) < 60:
    e = 0
    while e < (len(save.OptionsListAccount) - 50):
        e += 1
        save.OptionsListAccount.splice(
            50, 1
        )
if len(save.OptionsListAccount) < 61:
    save.OptionsListAccount.push(45)
    save.OptionsListAccount.push(47)
    save.OptionsListAccount.push(39)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
    save.OptionsListAccount.push(0)
if len(save.OptionsListAccount) < 70:
    e = 0
    while e < 30:
        e += 1
        save.OptionsListAccount.push(0)
n = len(save.OptionsListAccount)
for t in range(n): # walks save.OptionsListAccount[0..n - 1]
    if null == save.OptionsListAccount[t]:
        save.OptionsListAccount[t] = 0
if getCurrentSceneName().indexOf("Tutorial") == 0:
    if len(save.OptionsListAccount) < 201:
        e = 0
        while e < round(201 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
    save.OptionsListAccount[140] = 87
    save.OptionsListAccount[141] = 83
    save.OptionsListAccount[142] = 65
    save.OptionsListAccount[143] = 68
    save.OptionsListAccount[144] = 69
    save.OptionsListAccount[145] = 82
    save.OptionsListAccount[146] = "W"
    save.OptionsListAccount[147] = "S"
    save.OptionsListAccount[148] = "A"
    save.OptionsListAccount[149] = "D"
    save.OptionsListAccount[150] = "E"
    save.OptionsListAccount[151] = "R"
    save.OptionsListAccount[74] = 15
    if len(save.OptionsListAccount) < 301:
        e = 0
        while e < round(301 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
    if len(save.OptionsListAccount) < 401:
        e = 0
        while e < round(401 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
    if len(save.OptionsListAccount) < 501:
        e = 0
        while e < round(501 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
    if len(save.OptionsListAccount) < 601:
        e = 0
        while e < round(601 - len(save.OptionsListAccount)):
            e += 1
            save.OptionsListAccount.push(0)
if null != save.GetPlayersUsernames:
    for index2 in range(len(save.GetPlayersUsernames)):
        if len(save.CauldronJobs[1]) <= index2:
            save.CauldronJobs[1].push(-1)
t = []
save.DummyList2 = t
e = 0
while e < 36:
    e += 1
    t = []
    i = Engine.engine
    save.DummyList = t
    save.DummyList.push(0)
    save.DummyList2.push(save.DummyList)
if len(save.PostOfficeInfo) < 4:
    save.PostOfficeInfo.push([])
    save.PostOfficeInfo[3] = save.DummyList2
if len(save.CauldronInfo) == 0:
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
    save.CauldronInfo.push([])
if len(save.CauldronInfo) < 10:
    e = 0
    while e < round(11 - len(save.CauldronInfo)):
        e += 1
        save.CauldronInfo.push([])
for t in range(5): # walks save.CauldronInfo[0..4]
    save.DummyNumber2 = t
    if len(CustomLists.AlchemyCoords[t]) > len(save.CauldronInfo[t]):
        save.DummyNumber3 = len(CustomLists.AlchemyCoords[t])
          - len(save.CauldronInfo[t])
        n = 0
        while n < floor(save.DummyNumber3):
            n += 1
            save.CauldronInfo[floor(save.DummyNumber2)].push(0)
if len(save.CauldronInfo[4]) < len(CustomLists.AlchemyDescription[4]):
    e = 0
    while e < round(len(CustomLists.AlchemyDescription[4]) - len(save.CauldronInfo[4])):
        e += 1
        save.CauldronInfo[4].push(0)
if len(save.CauldronInfo[5]) < 4:
    save.CauldronInfo[5].push(0)
    save.CauldronInfo[5].push(0)
    save.CauldronInfo[5].push(0)
    save.CauldronInfo[5].push(0)
if len(save.CauldronInfo[6]) < 4:
    save.CauldronInfo[6].push(0)
    save.CauldronInfo[6].push(-1)
    save.CauldronInfo[6].push(-1)
    save.CauldronInfo[6].push(-1)
if len(save.CauldronInfo[7]) < 4:
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
    save.CauldronInfo[7].push(0)
if null == save.CauldronInfo[8]:
    save.CauldronInfo[8] = []
if len(save.CauldronInfo[8]) < 8:
    e = 0
    while e < round(8 - len(save.CauldronInfo[8])):
        e += 1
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
if len(save.CauldronInfo[9]) < 4:
    save.CauldronInfo[9].push(0)
    save.CauldronInfo[9].push(0)
    save.CauldronInfo[9].push(0)
    save.CauldronInfo[9].push(0)
if len(save.CauldronInfo[10]) < len(CustomLists.AlchemyDescription[5]):
    e = 0
    while e < round(len(CustomLists.AlchemyDescription[5]) - len(save.CauldronInfo[10])):
        e += 1
        save.CauldronInfo[10].push(0)
if len(save.CauldronJobs) == 0:
    save.CauldronJobs.push([])
    save.CauldronJobs.push([])
    e = 0
    while e < 8:
        e += 1
        save.DummyList = []
        save.DummyList.push(-1)
        save.DummyList.push(-1)
        save.DummyList.push(-1)
        save.DummyList.push(-1)
        save.DummyList.push(-1)
        save.DummyList.push(-1)
        save.DummyList.push(-1)
        save.DummyList.push(-1)
        save.CauldronJobs[0].push(save.DummyList)
    e = 0
    while e < 30:
        e += 1
        save.CauldronJobs[1].push(-1)
if len(save.CauldronBubbles) == 0:
    e = 0
    while e < 36:
        e += 1
        save.DummyList = []
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.CauldronBubbles.push(save.DummyList)
e = save.PlayerDATABASE
s = keys(e)
temp = 0
while temp < len(s):
    o = s[temp++]
    if len(save.PlayerDATABASE[str(o)].StatueLevels) < len(CustomLists.StatueInfo):
        e = 0
        while e < round(len(CustomLists.StatueInfo) - len(save.PlayerDATABASE[str(o)].StatueLevels)):
            e += 1
            save.DummyList = []
            save.DummyList.push(0)
            save.DummyList.push(0)
            save.PlayerDATABASE[str(o)].StatueLevels.push(save.DummyList)
if len(save.CauldronP2W) == 0:
    save.DummyList = []
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.CauldronP2W.push(save.DummyList)
    save.DummyList = []
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(-1)
    save.DummyList.push(-1)
    save.DummyList.push(-1)
    save.DummyList.push(-1)
    save.DummyList.push(-1)
    save.DummyList.push(-1)
    save.CauldronP2W.push(save.DummyList)
    save.DummyList = []
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.CauldronP2W.push(save.DummyList)
    save.DummyList = []
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.CauldronP2W.push(save.DummyList)
    t = []
    i = Engine.engine
    save.DummyList = t
    e = 0
    while e < 24:
        e += 1
        save.DummyList.push(0)
        save.DummyList.push(-1)
    save.CauldronP2W.push(save.DummyList)
    save.DummyList = []
    save.DummyList.push(3)
    save.DummyList.push(3)
    save.CauldronP2W.push(save.DummyList)
save.DummyList2 = []
save.DummyList = []
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList2.push(save.DummyList)
save.DummyList = []
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList2.push(save.DummyList)
save.DummyList = []
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList.push("Blank")
save.DummyList2.push(save.DummyList)
e = save.displayData
e.PlayerEquipmentOrder = save.DummyList2
save.displayData.P0 = 0
save.displayData.P1 = 0
save.displayData.PlayerClass = 0
e = save.displayData
e.GN = save.OptionsListAccount[37]
e = save.displayData
e.Gi = save.OptionsListAccount[38]
save.DummyList = []
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
save.DummyList.push(0)
e = save.displayData
t = save.DummyList
e.SAWLFstats = t
if len(save.Tasks) == 0:
    t = []
    save.DummyList2 = t
    e = 0
    while e < 8:
        e += 1
        t = []
        i = Engine.engine
        save.DummyList = t
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList2.push(save.DummyList)
    save.Tasks.push(save.DummyList2)
    save.DummyList2 = FirebaseStorage.deepCopyList(save.DummyList2)
    save.Tasks.push(save.DummyList2)
    t = []
    i = Engine.engine
    save.DummyList2 = t
    e = 0
    while e < 8:
        e += 1
        t = []
        i = Engine.engine
        save.DummyList = t
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList2.push(save.DummyList)
    save.Tasks.push(save.DummyList2)
    t = []
    save.DummyList2 = t
    e = 0
    while e < 7:
        e += 1
        t = []
        i = Engine.engine
        save.DummyList = t
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList.push(0)
        save.DummyList2.push(save.DummyList)
    save.Tasks.push(save.DummyList2)
    save.DummyList = []
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.Tasks.push(save.DummyList)
    save.DummyList = []
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.DummyList.push(0)
    save.Tasks.push(save.DummyList)
for t in range(len(CustomLists.TaskUnlocks)):
    while len(CustomLists.TaskUnlocks[t]) > len(save.Tasks[3][t]):
        save.Tasks[3][t].push(0)
initialize2()
```

**Uses:** `indexOf`, `initialize2`, `push`, `splice`  
**Reads:** `CauldronBubbles`, `CauldronInfo`, `CauldronJobs`, `CauldronP2W`, `Chat`, `CustomLists`, `DNSM`, `DummyList`, `DummyList2`, `DummyNumber2`, `DummyNumber3`, `GemItemsPurchased`, `GetPlayersUsernames`, `NonCloudsave`, `OptionsListAccount`, `PlayerDATABASE`, `PostOfficeInfo`, `StarSignsUnlocked`, `Tasks`, `displayData`  

### _customBlock_initialize2

**Tables:** `ArcadeShopInfo`, `CardStuff`, `CardStuff[*]`, `CardStuff[*][*][0]`, `StarQuests`

```python
if save.Tasks[0][0][1] == 0:
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        TaskProgress(
            0, 1, "add",
            save.PlayerDATABASE[str(n)].Lv0[0]
        )
        TaskProgress(
            0, 1, "add",
            save.PlayerDATABASE[str(n)].Lv0[1]
        )
        TaskProgress(
            0, 1, "add",
            save.PlayerDATABASE[str(n)].Lv0[2]
        )
        TaskProgress(
            0, 1, "add",
            save.PlayerDATABASE[str(n)].Lv0[3]
        )
        TaskProgress(
            0, 1, "add",
            save.PlayerDATABASE[str(n)].Lv0[4]
        )
        TaskProgress(
            0, 1, "add",
            save.PlayerDATABASE[str(n)].Lv0[5]
        )
        TaskProgress(
            0, 1, "add",
            save.PlayerDATABASE[str(n)].Lv0[6]
        )
if len(save.Cards) == 0:
    save.Cards.push(new StringMap())
    save.Cards.push([])
    save.Cards[1].push("Mega-Rare_Drop")
    save.Cards[1].push("Rare_Drop")
    for i in range(len(CustomLists.CardStuff)):
        save.DummyNumber = i
        for index in range(len(CustomLists.CardStuff[floor(save.DummyNumber)])):
            r = save.Cards[0]
            if str(CustomLists.CardStuff[floor(save.DummyNumber)][index][0]) not in save.Cards[0]:
                r = save.Cards[0]
                r[str(CustomLists.CardStuff[floor(save.DummyNumber)][index][0])] = 0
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
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "CardEquip" not in save.PlayerDATABASE[str(n)]:
            r = save.PlayerDATABASE[str(n)]
            r.CardEquip = FirebaseStorage.deepCopyList(save.Cards[2])
save.Cards.splice(
    3, 1
)
if len(save.Cards) < 4:
    save.Cards.push(new StringMap())
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "CSetEq" not in save.PlayerDATABASE[str(n)]:
            r = save.PlayerDATABASE[str(n)]
            r.CSetEq = new StringMap()
s = []
save.NONdummies = s
save.NONdummies.push(0)
e = 0
while e < 100:
    e += 1
    save.NONdummies.push(0)
save.NONdummies[22] = new StringMap()
save.NONdummies[27] = new StringMap()
save.NONdummies[28] = new StringMap()
save.NONdummies[34] = []
save.NONdummies[40] = new StringMap()
save.NONdummies[54] = []
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[34].push(0)
save.NONdummies[62] = new StringMap()
if len(save.GuildTasks) == 0:
    s = []
    save.DummyList2 = s
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.GuildTasks.push(save.DummyList2)
    e = 0
    while e < 9:
        e += 1
        s = []
        r = Engine.engine
        save.DummyList2 = s
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.GuildTasks.push(save.DummyList2)
    for index2 in range(9): # walks save.GuildTasks[1..9]
        save.GuildTasks[index2 + 1][0] = if index2 < 5 then index2
          + 3 * floor(index2 / 3) else round(index2 - 2 + 15 * floor(index2 / 8))
        save.GuildTasks[index2 + 1][1] = 0
        save.GuildTasks[index2 + 1][2] = 0
e = 0
t = round(
    len(CustomLists.StarQuests)
    - len(save.StarSignProg)
)
while e < t:
    e += 1
    save.DummyList2 = []
    save.DummyList2.push("")
    save.DummyList2.push(0)
    save.StarSignProg.push(save.DummyList2)
if len(save.PlacedTraps) == 0:
    e = 0
    while e < 8:
        e += 1
        save.DummyList2 = []
        save.DummyList2.push(-1)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(1)
        save.DummyList2.push(0)
        save.DummyList2.push(1)
        save.PlacedTraps.push(save.DummyList2)
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "PldTraps" not in save.PlayerDATABASE[str(n)]:
            r = save.PlayerDATABASE[str(n)]
            r.PldTraps = FirebaseStorage.deepCopyList(save.PlacedTraps)
e = save.PlayerDATABASE
e = keys(e)
t = len(e)
i = 0
while i < t:
    n = e[i++]
    r = save.PlayerDATABASE[str(n)]
    if "PldTraps" not in save.PlayerDATABASE[str(n)]:
        save.DummyList2 = []
        save.DummyList2.push(-1)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(1)
        save.DummyList2.push(0)
        save.DummyList2.push(1)
        r = save.PlayerDATABASE[str(n)]
        r.PldTraps = FirebaseStorage.deepCopyList(save.DummyList2)
if len(save.Refinery) == 0:
    save.DummyList2 = []
    save.DummyList2.push(1)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Refinery.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push("Blank")
    save.DummyList2.push("Blank")
    save.DummyList2.push("Blank")
    save.DummyList2.push("Blank")
    save.DummyList2.push("Blank")
    save.DummyList2.push("Blank")
    save.DummyList2.push("Blank")
    save.DummyList2.push("Blank")
    save.Refinery.push(save.DummyList2)
    s = []
    r = Engine.engine
    save.DummyList2 = s
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Refinery.push(save.DummyList2)
    e = 0
    while e < 21:
        e += 1
        s = []
        r = Engine.engine
        save.DummyList2 = s
        save.DummyList2.push(0)
        save.DummyList2.push(1)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Refinery.push(save.DummyList2)
if len(save.SteamAchieve) == 0:
    e = 0
    while e < 100:
        e += 1
        save.SteamAchieve.push(0)
if len(save.PrayersUnlocked) == 0:
    e = 0
    while e < 25:
        e += 1
        save.PrayersUnlocked.push(0)
if len(save.PrayersActive) == 0:
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    save.PrayersActive.push(-1)
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "Prayers" not in save.PlayerDATABASE[str(n)]:
            r = save.PlayerDATABASE[str(n)]
            r.Prayers = FirebaseStorage.deepCopyList(save.PrayersActive)
if len(save.PlayerStuff) == 0:
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    save.PlayerStuff.push(0)
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "PlayerStuff" not in save.PlayerDATABASE[str(n)]:
            r = save.PlayerDATABASE[str(n)]
            r.PlayerStuff = FirebaseStorage.deepCopyList(save.PlayerStuff)
if len(save.TotemInfo) == 0:
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.TotemInfo.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.TotemInfo.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.TotemInfo.push(save.DummyList2)
    s = []
    r = Engine.engine
    save.DummyList2 = s
e = save.PlayerDATABASE
e = keys(e)
t = len(e)
i = 0
while i < t:
    n = e[i++]
    r = save.PlayerDATABASE[str(n)].MaxCarryCap
    if "Critters" not in save.PlayerDATABASE[str(n)].MaxCarryCap:
        save.PlayerDATABASE[str(n)].MaxCarryCap.Critters = 10
        save.PlayerDATABASE[str(n)].MaxCarryCap.Souls = 10
if len(save.CogOrder) == 0:
    e = 0
    while e < 252:
        e += 1
        save.CogOrder.push("Blank")
if len(save.CogMap) == 0:
    e = 0
    while e < 252:
        e += 1
        save.CogMap.push(new StringMap())
if len(save.FlagsPlaced) == 0:
    e = 0
    while e < 24:
        e += 1
        save.FlagsPlaced.push(-1)
if len(save.FlagUnlock) == 0:
    e = 0
    while e < 96:
        i = e
        e += 1
        if i >= 28
            and i <= 31
            or i >= 40
            and i <= 43
            or i >= 52
            and i <= 55
            or i >= 64
            and i <= 67:
            save.FlagUnlock.push(-11)
        else:
            save.FlagUnlock.push(0)
if len(save.TowerInfo) == 0:
    e = 0
    while e < 27:
        e += 1
        save.TowerInfo.push(0)
    e = 0
    while e < 27:
        e += 1
        save.TowerInfo.push(0)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(-1)
    save.TowerInfo.push(0)
    save.TowerInfo.push(0)
    save.TowerInfo.push(0)
    save.TowerInfo.push(0)
    e = 0
    while e < 27:
        e += 1
        save.TowerInfo.push(0)
if len(save.ShrineInfo) == 0:
    e = 0
    while e < 9:
        e += 1
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.ShrineInfo.push(save.DummyList2)
    save.DummyList2 = []
if len(save.Printer) == 0:
    save.Printer.push(0)
    save.Printer.push(0)
    save.Printer.push(0)
    save.Printer.push(0)
    save.Printer.push(0)
    e = 0
    while e < 18:
        e += 1
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
        save.Printer.push("Blank")
        save.Printer.push(0)
if len(save.PrinterXtra) == 0:
    e = 0
    while e < 12:
        e += 1
        save.PrinterXtra.push("Blank")
        save.PrinterXtra.push(0)
        save.PrinterXtra.push("Blank")
        save.PrinterXtra.push(0)
        save.PrinterXtra.push("Blank")
        save.PrinterXtra.push(0)
        save.PrinterXtra.push("Blank")
        save.PrinterXtra.push(0)
        save.PrinterXtra.push("Blank")
        save.PrinterXtra.push(0)
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
    save.PrinterXtra.push("Blank")
if len(save.PrinterXtra) < 232:
    e = 0
    while e < 32:
        e += 1
        if len(save.PrinterXtra) < 232:
            save.PrinterXtra.push("Blank")
if len(save.PrinterXtra) < 264:
    e = 0
    while e < 32:
        e += 1
        if len(save.PrinterXtra) < 264:
            save.PrinterXtra.push("Blank")
if len(save.SaltLick) == 0:
    e = 0
    while e < 25:
        e += 1
        save.SaltLick.push(0)
if len(save.LockedSlots) == 0:
    e = 0
    while e < 112:
        e += 1
        save.LockedSlots.push(0)
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "LockedSlots" not in save.PlayerDATABASE[str(n)]:
            r = save.PlayerDATABASE[str(n)]
            r.LockedSlots = FirebaseStorage.deepCopyList(save.LockedSlots)
r = save.CurrenciesOwned
if "NPC" not in save.CurrenciesOwned:
    save.DummyList2 = []
    e = 0
    while e < 36:
        e += 1
        save.DummyList2.push(0)
    r = save.CurrenciesOwned
    r.NPC = save.DummyList2
if len(save.StatueG) == 0:
    e = 0
    while e < 30:
        e += 1
        save.StatueG.push(0)
while len(save.StatueG) < 60:
    save.StatueG.push(0)
if len(save.TalPresetLISTS) == 0:
    save.DummyList2 = []
    e = 0
    while e < len(save.SkillLevels):
        e += 1
        save.DummyList2.push(0)
    save.TalPresetLISTS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    save.TalPresetLISTS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "TalPresetLISTS" not in save.PlayerDATABASE[str(n)]:
            save.TalPresetLISTS[0] = FirebaseStorage.deepCopyList(save.PlayerDATABASE[str(n)].SkillLevels)
            r = save.PlayerDATABASE[str(n)]
            r.TalPresetLISTS = FirebaseStorage.deepCopyList(save.TalPresetLISTS)
if len(save.TalPresetATTACKS) == 0:
    save.DummyList2 = []
    for i in range(len(save.AttackLoadout)): # walks save.DummyList2[0..len(save.AttackLoadout) - 1]
        save.DummyList2.push([])
        save.DummyList2[i].push("Null")
        save.DummyList2[i].push("Null")
        save.DummyList2[i].push("Null")
        save.DummyList2[i].push("Null")
        save.DummyList2[i].push("Null")
        save.DummyList2[i].push("Null")
    save.TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    save.TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    save.TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    save.TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    save.TalPresetATTACKS.push(FirebaseStorage.deepCopyList(save.DummyList2))
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "TalPresetATTACKS" not in save.PlayerDATABASE[str(n)]:
            save.TalPresetATTACKS[0] = FirebaseStorage.deepCopyList(save.PlayerDATABASE[str(n)].AttackLoadout)
            r = save.PlayerDATABASE[str(n)]
            r.TalPresetATTACKS = FirebaseStorage.deepCopyList(save.TalPresetATTACKS)
if len(save.CardPreset) == 0:
    save.CardPreset = []
    s = []
    r = Engine.engine
    save.DummyList2 = s
    e = 0
    while e < 7:
        e += 1
        s = []
        r = Engine.engine
        save.DummyList2 = s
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
        save.CardPreset.push(save.DummyList2)
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        r = save.PlayerDATABASE[str(n)]
        if "CardPreset" not in save.PlayerDATABASE[str(n)]:
            save.CardPreset[0] = FirebaseStorage.deepCopyList(save.PlayerDATABASE[str(n)].CardEquip)
            r = save.PlayerDATABASE[str(n)]
            r.CardPreset = FirebaseStorage.deepCopyList(save.CardPreset)
if len(save.DungUpg) == 0:
    save.DummyList2 = []
    e = 0
    while e < 48:
        i = e
        e += 1
        if i < 10 or i >= 20 and i <= 23 or i >= 32 and i <= 33:
            save.DummyList2.push(0)
        else:
            save.DummyList2.push(-1)
    save.DungUpg.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DungUpg.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DungUpg.push(save.DummyList2)
    s = []
    r = Engine.engine
    save.DummyList2 = s
    e = 0
    while e < 10:
        i = e
        e += 1
        if i < 4:
            save.DummyList2.push(0)
        else:
            save.DummyList2.push(-1)
    save.DungUpg.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DungUpg.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DungUpg.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DungUpg.push(save.DummyList2)
    save.DummyList2 = []
if len(save.DungUpg) < 5:
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DungUpg.push(save.DummyList2)
if len(save.DungUpg) < 6:
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DungUpg.push(save.DummyList2)
if len(save.DungUpg) < 7:
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DungUpg.push(save.DummyList2)
    save.DummyList2 = []
if len(save.AchieveReg) == 0:
    e = 0
    while e < 350:
        e += 1
        save.AchieveReg.push(0)
if len(save.AchieveReg) < 420:
    e = 0
    while e < round(420 - len(save.AchieveReg)):
        e += 1
        save.AchieveReg.push(0)
if len(save.ArcadeUpg) == 0:
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
    save.ArcadeUpg.push(0)
while len(save.ArcadeUpg) < len(CustomLists.ArcadeShopInfo):
    save.ArcadeUpg.push(0)
if save.DoOnceREAL < 71.2:
    save.Cooking = []
    save.Territory = []
    save.Meals = []
    save.PetsStored = []
    save.Pets = []
    save.Lab = []
    save.Breeding = []
if len(save.Cooking) == 0:
    for index3 in range(10):
        save.DummyList2 = []
        if index3 == 0:
            save.DummyList2.push(1)
        else:
            save.DummyList2.push(0)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Cooking.push(save.DummyList2)
for i in range(10): # walks save.Cooking[0..9]
    if len(save.Cooking[i]) < 10:
        save.Cooking[i].push(0)
if len(save.Meals) == 0:
    save.DummyList2 = []
    e = 0
    while e < 60:
        e += 1
        save.DummyList2.push(0)
    save.Meals.push(save.DummyList2)
    save.DummyList2 = []
    e = 0
    while e < 60:
        e += 1
        save.DummyList2.push(0)
    save.Meals.push(save.DummyList2)
    save.DummyList2 = []
    e = 0
    while e < 60:
        e += 1
        save.DummyList2.push(0)
    save.Meals.push(save.DummyList2)
    save.DummyList2 = []
    e = 0
    while e < 30:
        e += 1
        save.DummyList2.push(-1)
    save.Meals.push(save.DummyList2)
if len(save.Pets) == 0:
    e = 0
    while e < 120:
        e += 1
        save.DummyList2 = []
        save.DummyList2.push("none")
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Pets.push(save.DummyList2)
while len(save.Pets) < 150:
    save.DummyList2 = []
    save.DummyList2.push("none")
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Pets.push(save.DummyList2)
if len(save.PetsStored) == 0:
    e = 0
    while e < 180:
        e += 1
        save.DummyList2 = []
        save.DummyList2.push("none")
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.PetsStored.push(save.DummyList2)
if len(save.Territory) == 0:
    e = 0
    while e < 24:
        e += 1
        save.DummyList2 = []
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push("Blank")
        save.DummyList2.push(0)
        save.DummyList2.push("Blank")
        save.DummyList2.push(0)
        save.DummyList2.push("Blank")
        save.DummyList2.push(0)
        save.Territory.push(save.DummyList2)
while len(save.Territory) < 26:
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push("Blank")
    save.DummyList2.push(0)
    save.DummyList2.push("Blank")
    save.DummyList2.push(0)
    save.DummyList2.push("Blank")
    save.DummyList2.push(0)
    save.Territory.push(save.DummyList2)
initialize3()
```

**Uses:** `TaskProgress`, `initialize3`, `push`, `splice`  
**Reads:** `AchieveReg`, `ArcadeUpg`, `AttackLoadout`, `Breeding`, `CardPreset`, `Cards`, `CogMap`, `CogOrder`, `Cooking`, `CurrenciesOwned`, `CustomLists`, `DoOnceREAL`, `DummyList2`, `DummyNumber`, `DungUpg`, `FlagUnlock`, `FlagsPlaced`, `GuildTasks`, `Lab`, `LockedSlots`, `Meals`, `NONdummies`, `Pets`, `PetsStored`, `PlacedTraps`, `PlayerDATABASE`, `PlayerStuff`, `PrayersActive`, `PrayersUnlocked`, `Printer`, `PrinterXtra`, `Refinery`, `SaltLick`, `ShrineInfo`, `SkillLevels`, `StarSignProg`, `StatueG`, `SteamAchieve`, `TalPresetATTACKS`, `TalPresetLISTS`, `Tasks`, `Territory`, `TotemInfo`, `TowerInfo`  

### _customBlock_initialize3

**Tables:** `CompassUpg`, `HolesInfo[21][*]`, `MapAFKtarget`, `MapAFKtarget[*]`, `MealINFO`, `NinjaInfo[7][*]`, `PetStats[*]`, `SummonUPG`, `Titans`

```python
if len(save.Breeding) == 0:
    save.DummyList2 = []
    for n in range(20):
        if n < 3:
            save.DummyList2.push(1)
        else:
            save.DummyList2.push(0)
    save.Breeding.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(1)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Breeding.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Breeding.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Breeding.push(save.DummyList2)
    for n in range(8):
        save.DummyNumber2 = n
        save.DummyList2 = []
        s = 0
        while s < len(CustomLists.PetStats[floor(save.DummyNumber2)]):
            s += 1
            save.DummyList2.push(0)
        save.Breeding.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.Breeding.push(save.DummyList2)
    for n in range(8):
        save.DummyNumber2 = n
        save.DummyList2 = []
        s = 0
        while s < len(CustomLists.PetStats[floor(save.DummyNumber2)]):
            s += 1
            save.DummyList2.push(0)
        save.Breeding.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.Breeding.push(save.DummyList2)
    for n in range(8):
        save.DummyNumber2 = n
        save.DummyList2 = []
        s = 0
        while s < len(CustomLists.PetStats[floor(save.DummyNumber2)]):
            s += 1
            save.DummyList2.push(0)
        save.Breeding.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.Breeding.push(save.DummyList2)
for n in range(8):
    save.DummyNumber2 = n
    if len(CustomLists.PetStats[floor(save.DummyNumber2)]) - len(save.Breeding[floor(save.DummyNumber2 + 4)]) > 0:
        s = 0
        while s < (len(CustomLists.PetStats[floor(save.DummyNumber2)]) - len(save.Breeding[floor(save.DummyNumber2 + 4)])):
            s += 1
            save.Breeding[floor(save.DummyNumber2 + 4)].push(0)
for n in range(8):
    save.DummyNumber2 = n
    if len(CustomLists.PetStats[floor(save.DummyNumber2)]) - len(save.Breeding[floor(save.DummyNumber2 + 13)]) > 0:
        s = 0
        while s < (len(CustomLists.PetStats[floor(save.DummyNumber2)]) - len(save.Breeding[floor(save.DummyNumber2 + 13)])):
            s += 1
            save.Breeding[floor(save.DummyNumber2 + 13)].push(0)
for n in range(8):
    save.DummyNumber2 = n
    if len(CustomLists.PetStats[floor(save.DummyNumber2)]) - len(save.Breeding[floor(save.DummyNumber2 + 22)]) > 0:
        s = 0
        while s < (len(CustomLists.PetStats[floor(save.DummyNumber2)]) - len(save.Breeding[floor(save.DummyNumber2 + 22)])):
            s += 1
            save.Breeding[floor(save.DummyNumber2 + 22)].push(0)
if len(save.Lab) == 0:
    save.DummyList2 = []
    for index in range(12):
        save.DummyList2.push(40 + 40 * floor(index))
        save.DummyList2.push(100)
    save.Lab.push(save.DummyList2)
    i = 0
    while i < 12:
        i += 1
        save.DummyList2 = []
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.Lab.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.Lab.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.Lab.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 25:
        i += 1
        save.DummyList2.push(-1)
    save.Lab.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Lab.push(save.DummyList2)
if (len(save.Captains) < 32 or len(save.Sailing) < 3) and save.DoOnceREAL < 122:
    save.Captains = []
    save.Boats = []
    save.Sailing = []
    save.GamingSprout = []
    save.Gaming = []
    save.Divinity = []
if len(save.Captains) == 0:
    for index2 in range(34):
        save.DummyList2 = []
        if index2 == 0:
            save.DummyList2.push(0)
        else:
            save.DummyList2.push(-1)
        if index2 == 0:
            save.DummyList2.push(randomInt(0, 2))
        else:
            save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        if index2 == 0:
            save.DummyList2.push(1)
        else:
            save.DummyList2.push(0)
        save.DummyList2.push(0)
        if index2 == 0:
            save.DummyList2.push(randomInt(1, 3))
        else:
            save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Captains.push(save.DummyList2)
if len(save.Boats) == 0:
    for index3 in range(20):
        save.DummyList2 = []
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        if index3 == 0:
            save.DummyList2.push(1)
        else:
            save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Boats.push(save.DummyList2)
if len(save.Sailing) == 0:
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Sailing.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    save.DummyList2.push(0)
    i = 0
    while i < 32:
        i += 1
        save.DummyList2.push(-0.01)
    save.Sailing.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Sailing.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 60:
        i += 1
        save.DummyList2.push(0)
    save.Sailing.push(save.DummyList2)
if len(save.Gaming) == 0:
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
    save.Gaming.push(0)
if len(save.GamingSprout) == 0:
    for index4 in range(40):
        save.DummyList2 = []
        if index4 < 25:
            save.DummyList2.push(1)
        else:
            save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        if index4 < 25:
            save.DummyList2.push(-1)
        else:
            save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.GamingSprout.push(save.DummyList2)
    save.GamingSprout[0][1] = 1
    save.GamingSprout[0][3] = 0
    save.GamingSprout[0][4] = 150
    save.GamingSprout[0][5] = 100
    save.GamingSprout[1][1] = 1
    save.GamingSprout[1][3] = 0
    save.GamingSprout[1][4] = 600
    save.GamingSprout[1][5] = 250
if len(save.Divinity) == 0:
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(-1)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(3)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(0)
    save.Divinity.push(1)
    save.Divinity.push(0)
if len(save.Rift) == 0:
    i = 0
    while i < 10:
        n = i
        i += 1
        if n == 2:
            save.Rift.push("")
        else:
            save.Rift.push(0)
if len(save.Dream) == 0:
    i = 0
    while i < 24:
        i += 1
        save.Dream.push(0)
if save.DoOnceREAL < 195:
    save.FarmPlot = []
    save.FarmCrop = new StringMap()
    save.FarmUpg = []
    save.Ninja = []
    save.Summon = []
if len(save.FarmPlot) == 0:
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.FarmPlot.push(save.DummyList2)
len(save.FarmCrop)
if len(save.FarmUpg) == 0:
    save.FarmUpg.push(-1)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
    save.FarmUpg.push(0)
if len(save.Ninja) == 0:
    for index5 in range(12):
        save.DummyList2 = []
        save.DummyList2.push(CustomLists.NinjaInfo[7][index5])
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.Ninja.push(save.DummyList2)
    i = 0
    while i < 88:
        i += 1
        save.DummyList2 = []
        save.DummyList2.push("Blank")
        save.DummyList2.push(0)
        save.Ninja.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Ninja.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Ninja.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push("")
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Ninja.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.Ninja.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 35:
        i += 1
        save.DummyList2.push(0)
    save.Ninja.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Ninja.push(save.DummyList2)
    save.DummyList2 = []
    save.Ninja.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 40:
        i += 1
        save.DummyList2.push(0)
    save.Ninja.push(save.DummyList2)
if len(save.Summon) == 0:
    save.DummyList2 = []
    i = 0
    while i < len(CustomLists.SummonUPG):
        i += 1
        save.DummyList2.push(0)
    save.Summon.push(save.DummyList2)
    save.DummyList2 = []
    save.Summon.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Summon.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2[0] = 3
    save.Summon.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Summon.push(save.DummyList2)
if len(save.FarmRank) == 0:
    save.DummyList2 = []
    i = 0
    while i < 36:
        i += 1
        save.DummyList2.push(0)
    save.FarmRank.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 36:
        i += 1
        save.DummyList2.push(0)
    save.FarmRank.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.FarmRank.push(save.DummyList2)
if len(save.Holes) == 0:
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    for index6 in range(10):
        save.DummyList2.push(
            -1
            * CustomLists.HolesInfo[21 = SedimentMax][index6]
        )
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 60:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 100:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 150:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 60:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(1)
    save.DummyList2.push(0)
    save.DummyList2.push(1)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 40:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 40:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(-1)
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push([])
    save.Holes.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(-1)
    save.Holes.push(save.DummyList2)
    save.DummyList = []
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.Holes.push(save.DummyList)
    save.DummyList = []
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList.push(save.DummyList2)
    save.Holes.push(save.DummyList)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.Holes.push(save.DummyList2)
    save.Holes[11][82] = -1
if len(save.Grimoire) == 0:
    i = 0
    while i < 100:
        i += 1
        save.Grimoire.push(0)
if len(save.Ribbon) == 0:
    i = 0
    while i < 28:
        i += 1
        save.Ribbon.push(0)
while round(len(save.Ribbon) - 28) < len(CustomLists.MealINFO):
    save.Ribbon.push(0)
if len(save.UpgVault) == 0:
    i = 0
    while i < 100:
        i += 1
        save.UpgVault.push(0)
if len(save.Compass) == 0:
    save.Compass.push([])
    save.Compass.push([])
    save.Compass.push([])
    save.Compass.push([])
    save.Compass.push([])
while len(save.Compass[0]) < len(CustomLists.CompassUpg):
    save.Compass[0].push(0)
while len(save.Compass[1]) < len(CustomLists.Titans):
    save.Compass[1].push(0)
if len(save.Arcane) == 0:
    i = 0
    while i < 100:
        i += 1
        save.Arcane.push(0)
if len(save.MapBon) < len(CustomLists.MapAFKtarget):
    t = len(save.MapBon)
    save.DummyNumber2 = t
    for index7 in range(round(len(CustomLists.MapAFKtarget) - len(save.MapBon))):
        t = []
        e = Engine.engine
        save.DummyList2 = t
        if "Nothing" != CustomLists.MapAFKtarget[round(save.DummyNumber2 + index7)]
            and "Z" != CustomLists.MapAFKtarget[round(save.DummyNumber2 + index7)]:
            save.DummyList2.push(0)
            save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.MapBon.push(save.DummyList2)
s = len(save.MapBon)
for n in range(s):
    save.DummyNumber2 = n
    if null == save.MapBon[floor(save.DummyNumber2)]:
        save.MapBon[floor(save.DummyNumber2)] = []
        save.MapBon[floor(save.DummyNumber2)].push(0)
        save.MapBon[floor(save.DummyNumber2)].push(0)
        save.MapBon[floor(save.DummyNumber2)].push(0)
    elif len(save.MapBon[floor(save.DummyNumber2)]) == 1
        and "Nothing" != CustomLists.MapAFKtarget[floor(save.DummyNumber2)]
        and "Z" != CustomLists.MapAFKtarget[floor(save.DummyNumber2)]:
        save.MapBon[floor(save.DummyNumber2)].push(0)
        save.MapBon[floor(save.DummyNumber2)].push(0)
if len(save.Tess) == 0:
    save.Tess.push([])
    save.Tess.push([])
if len(save.Spelunk) == 0:
    i = save.PlayerDATABASE
    i = keys(i)
    s = len(i)
    e = 0
    while e < s:
        t = i[e++]
        save.PlayerDATABASE[str(t)].Lv0[19] = 0
        save.PlayerDATABASE[str(t)].Exp0[19] = 0
        save.PlayerDATABASE[str(t)].ExpReq0[19] = 25
    save.OptionsListAccount[478] = 0
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.DummyList2.push(100)
    save.Spelunk.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 90:
        i += 1
        save.DummyList2.push(-1)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.Spelunk.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 60:
        i += 1
        save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(1)
    save.DummyList2.push(1)
    save.DummyList2.push(1)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 63:
        i += 1
        save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 70:
        i += 1
        save.DummyList2.push(-1)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 70:
        i += 1
        save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 50:
        i += 1
        save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    t = []
    save.DummyList2 = t
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    i = 0
    while i < 12:
        i += 1
        t = []
        e = Engine.engine
        save.DummyList2 = t
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.Spelunk.push(save.DummyList2)
    i = 0
    while i < 12:
        i += 1
        save.DummyList2 = []
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.DummyList2.push(-1)
        save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Spelunk.push(save.DummyList2)
    save.DummyList2 = []
    save.Spelunk.push(save.DummyList2)
if len(save.Bubba) == 0:
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Bubba.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 28:
        i += 1
        save.DummyList2.push(0)
    save.Bubba.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 28:
        i += 1
        save.DummyList2.push(0)
    save.Bubba.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Bubba.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Bubba.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Bubba.push(save.DummyList2)
if len(save.Research) == 0:
    i = save.PlayerDATABASE
    i = keys(i)
    s = len(i)
    e = 0
    while e < s:
        t = i[e++]
        save.PlayerDATABASE[str(t)].Lv0[20] = 1
        save.PlayerDATABASE[str(t)].Exp0[20] = 0
        save.PlayerDATABASE[str(t)].ExpReq0[20] = 10
    save.DummyList2 = []
    i = 0
    while i < 240:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 240:
        i += 1
        save.DummyList2.push(-1)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 80:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 80:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 80:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    save.Research.push(save.DummyList2)
    while len(save.Research[5]) < 320:
        save.Research[5].push(randomInt(650, 900))
        save.Research[5].push(randomInt(280, 325))
        save.Research[5].push(-1)
        save.Research[5].push(0)
    save.DummyList2 = []
    save.Research.push(save.DummyList2)
    while len(save.Research[6]) < 80:
        save.Research[6].push(randomInt(70, 150))
        save.Research[6].push(randomInt(70, 125))
        save.Research[6].push(0)
        save.Research[6].push(0)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(75)
    save.DummyList2.push(3)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 50:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 36:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    save.Research.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 40:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 150:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 180:
        i += 1
        save.DummyList2.push(-1)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 100:
        i += 1
        save.DummyList2.push(0)
    save.Research.push(save.DummyList2)
    save.DummyList2 = []
    save.Research.push(save.DummyList2)
if len(save.Sushi) == 0:
    save.DummyList2 = []
    i = 0
    while i < 120:
        i += 1
        save.DummyList2.push(-1)
    save.Sushi.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 120:
        i += 1
        save.DummyList2.push(-1)
    save.Sushi.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 50:
        i += 1
        save.DummyList2.push(0)
    save.Sushi.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.DummyList2.push(-1)
    save.Sushi.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.Sushi.push(save.DummyList2)
    t = []
    e = Engine.engine
    save.DummyList2 = t
    i = 0
    while i < 100:
        i += 1
        save.DummyList2.push(-1)
    save.Sushi.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 100:
        i += 1
        save.DummyList2.push(0)
    save.Sushi.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 100:
        i += 1
        save.DummyList2.push(0)
    save.Sushi.push(save.DummyList2)
    save.Sushi[1][50] = 0
    save.Sushi[1][65] = 0
    save.Sushi[1][51] = 0
    save.Sushi[1][66] = 0
    save.Sushi[1][52] = 0
    save.Sushi[1][67] = 0
    save.Sushi[1][53] = 0
    save.Sushi[1][68] = 0
    save.Sushi[1][54] = 0
    save.Sushi[1][69] = 0
if len(save.CookMaster) == 0:
    save.DummyList2 = []
    i = 0
    while i < 100:
        i += 1
        save.DummyList2.push(0)
    save.CookMaster.push(save.DummyList2)
    save.DummyList2 = []
    i = 0
    while i < 30:
        i += 1
        save.DummyList2.push(0)
    save.CookMaster.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.CookMaster.push(save.DummyList2)
    save.DummyList2 = []
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.DummyList2.push(0)
    save.CookMaster.push(save.DummyList2)
initialize4()
```

**Uses:** `initialize4`, `push`  
**Reads:** `Arcane`, `Boats`, `Breeding`, `Bubba`, `Captains`, `Compass`, `CookMaster`, `CustomLists`, `Divinity`, `DoOnceREAL`, `Dream`, `DummyList`, `DummyList2`, `DummyNumber2`, `FarmCrop`, `FarmPlot`, `FarmRank`, `FarmUpg`, `Gaming`, `GamingSprout`, `Grimoire`, `Holes`, `Lab`, `MapBon`, `Ninja`, `OptionsListAccount`, `PlayerDATABASE`, `Research`, `Ribbon`, `Rift`, `Sailing`, `Spelunk`, `Summon`, `Sushi`, `Tess`, `UpgVault`  
