# ActionBlock

22 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AddDPSDummyDmg](#adddpsdummydmg)
- [anyBasicAttack](#anybasicattack)
- [AutoUseAllEggies](#autousealleggies)
- [CompleteSpelunkTut](#completespelunktut)
- [CondenseChest2B](#condensechest2b)
- [GiveAllEZaccessFR](#giveallezaccessfr)
- [GiveAtoms](#giveatoms)
- [GiveBreedEXP](#givebreedexp)
- [GiveCookRibbon](#givecookribbon)
- [GiveIdleSkillingReward](#giveidleskillingreward)
- [InitItemDefinitions](#inititemdefinitions)
- [KillArcaneMobs](#killarcanemobs)
- [KillGraveyardMobs](#killgraveyardmobs)
- [KillReindeer](#killreindeer)
- [KillWormholeMobs](#killwormholemobs)
- [MakeOutpost_RG](#makeoutpost_rg)
- [RecalcChipBonuses](#recalcchipbonuses)
- [ReSync_Skill_Type_N1](#resync_skill_type_n1)
- [RiftTaskProgress](#rifttaskprogress)
- [ShimmerTrial](#shimmertrial)
- [SwapPremStats](#swappremstats)
- [WormholeMob](#wormholemob)

---

### AddDPSDummyDmg

**Inputs:** `i`

```python
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[14] == 0:
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[13] = 0
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[22] = 0
save.PixelHelperActor[24].ActorEvents_623._GenINFO[13] += i
save.PixelHelperActor[24].ActorEvents_623._GenINFO[15] = 5
save.PixelHelperActor[24].ActorEvents_623._GenINFO[22] += 1
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[14] == 0
    and save.PixelHelperActor[24].ActorEvents_623._GenINFO[16] == 0:
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[14] = 1
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[12] = 30
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### anyBasicAttack

```python
if Dungon() != -1:
    Engine.engine.gameAttributes.PlayerMP = min(
        PlayerMPmax(),
        save.PlayerMP
        + PlayerMPmax()
        * cache.DNSM.DungeonStats.atkManaRegen / 100
    )
```

**Uses:** `Dungon`, `PlayerMPmax`  
**Reads:** `DNSM`, `PlayerMP`  

### AutoUseAllEggies

```python
for index in range(100):
    if save.Breeding[0][0] == 0:
        break
    save.Breeding[3][8] += Breeding("GeneticsPerTrashPet", "0", 0, 0)
    steamachieve(59, 1)
    ActionBlock("GiveBreedEXP", "0", 0, 0)
    F = 0
    while F < len(save.Breeding[0]):
        if f = F++ + 1 == len(save.Breeding[0]):
            save.Breeding[0][f] = 0
        else:
            save.Breeding[0][f] = save.Breeding[0][f + 1]
```

**Uses:** `ActionBlock`, `Breeding`, `steamachieve`  
**Reads:** `Breeding`  

**Engine residue:** `post-increment`, `uncounted-loop`

### CompleteSpelunkTut

**Inputs:** `i`

```python
if i == save.OptionsListAccount[478]:
    save.OptionsListAccount[478] = round(i + 1)
    if i == 5:
        save.Spelunk[4][0] = max(100, save.Spelunk[4][0])
```

**Reads:** `OptionsListAccount`, `Spelunk`  

### CondenseChest2B

```python
for index in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1]
    if save.ChestQuantity[index] > 1050000000:
        ActionBlock(
            "GiveAtoms", "0",
            (save.ChestQuantity[index] - 1050000000) / 10000000, 0
        )
        save.ChestQuantity[index] = 1050000000
```

**Uses:** `ActionBlock`  
**Reads:** `ChestOrder`, `ChestQuantity`  

### GiveAllEZaccessFR

```python
if save.AchieveReg[34 = Platinum 200G] == -1:
    Engine.engine.gameAttributes.DummyNumber = 0
    d = len(g = keys(save.PlayerDATABASE))
    b = 0
    while b < d:
        N = g[b++]
        if save.PlayerDATABASE[str(N)].NPCdialogue.Dog_Bone > 5:
            r = Engine.engine
            r.gameAttributes.DummyNumber = save.DummyNumber + 1
    if save.DummyNumber > 0 and save.OptionsListAccount[16] > 0:
        for index in range(floor(min(save.OptionsListAccount[16], 3))):
            save.CurrenciesOwned.KeysAll[0] += save.DummyNumber
        save.OptionsListAccount[16] = 0
if save.AchieveReg[118 = Skill Master] == -1:
    Engine.engine.gameAttributes.DummyNumber = 0
    d = len(g = keys(save.PlayerDATABASE))
    b = 0
    while b < d:
        N = g[b++]
        if save.PlayerDATABASE[str(N)].NPCdialogue.Djonnut > 5:
            r = Engine.engine
            r.gameAttributes.DummyNumber = save.DummyNumber + 1
    if save.DummyNumber > 0 and save.OptionsListAccount[31] > 0:
        for index2 in range(floor(min(save.OptionsListAccount[31], 3))):
            save.CurrenciesOwned.KeysAll[1] += save.DummyNumber
        save.OptionsListAccount[31] = 0
if save.AchieveReg[173 = Top Cogs] == -1:
    Engine.engine.gameAttributes.DummyNumber = 0
    d = len(g = keys(save.PlayerDATABASE))
    b = 0
    while b < d:
        N = g[b++]
        if save.PlayerDATABASE[str(N)].NPCdialogue.Bellows > 8.5:
            r = Engine.engine
            r.gameAttributes.DummyNumber = save.DummyNumber + 1
    if save.DummyNumber > 0 and save.OptionsListAccount[80] > 0:
        for index3 in range(floor(min(save.OptionsListAccount[80], 3))):
            save.CurrenciesOwned.KeysAll[0] += save.DummyNumber
        save.OptionsListAccount[80] = 0
if save.AchieveReg[42 = Half a Mill-log] == -1 and save.OptionsListAccount[15] > 0:
    for index4 in range(floor(min(save.OptionsListAccount[15], 3))):
        save.CurrenciesOwned.ColosseumTickets += 1
    save.OptionsListAccount[15] = 0
if save.AchieveReg[102 = Super Cereal] == -1 and save.OptionsListAccount[35] > 0:
    for index5 in range(floor(min(save.OptionsListAccount[35], 3))):
        save.CurrenciesOwned.ColosseumTickets += 1
    save.OptionsListAccount[35] = 0
if save.AchieveReg[183 = Cool Score!] == -1 and save.OptionsListAccount[56] > 0:
    for index6 in range(floor(min(save.OptionsListAccount[56], 3))):
        save.CurrenciesOwned.ColosseumTickets += 1
    save.OptionsListAccount[56] = 0
```

**Reads:** `AchieveReg`, `CurrenciesOwned`, `DummyNumber`, `OptionsListAccount`, `PlayerDATABASE`  

**Engine residue:** `post-increment`, `uncounted-loop`

### GiveAtoms

**Inputs:** `i`

```python
save.Divinity[39] += i
```

**Reads:** `Divinity`  

### GiveBreedEXP

**Inputs:** `i`

```python
if i == 0:
    giveEXP(
        11.5,
        (
            2
            + pow(Breeding("TotPetsFound", "0", 0, 0), 1.5)
            * pow(1.85, save.Breeding[0][0])
        )
        * SkillStats("BreedingEXPmulti")
    )
elif i == 1:
    giveEXP(
        11.5,
        (
            10
            + pow(Breeding("TotPetsFound", "0", 0, 0), 1.5)
            * pow(1.85, save.Breeding[0][0])
        )
        * SkillStats("BreedingEXPmulti")
    )
elif i == 2:
    giveEXP(
        11.5,
        (
            50
            + pow(Breeding("TotPetsFound", "0", 0, 0), 1.5)
            * pow(1.85, save.Breeding[0][0])
        )
        * SkillStats("BreedingEXPmulti")
    )
```

**Uses:** `Breeding`, `SkillStats`, `giveEXP`  
**Reads:** `Breeding`  

### GiveCookRibbon

**Inputs:** `i`

```python
save.OptionsListAccount[337] = 1
for index in range(28):
    if save.Ribbon[index] == 0:
        save.Ribbon[index] = i
        break
    if index == 27:
        for index2 in range(28):
            if save.Ribbon[index2] < i:
                save.Ribbon[index2] = i
                break
```

**Reads:** `OptionsListAccount`, `Ribbon`  

### GiveIdleSkillingReward

**Inputs:** `i`

```python
OtherPlayers_entry = save.OtherPlayers[str(save.UserInfo[0])]
cache.DNSM.IdleSkillinDT = ""
cache.DNSM.IdleSkillDN = 0
cache.DNSM.IdleSkillDN2 = 0
for index in range(len(save.GetPlayersUsernames)):
    cache.DNSM.IdleSkillinDT = save.GetPlayersUsernames[index]
    cache.DNSM.IdleSkillDN = 0
    for index2 in range(len(str(cache.DNSM.IdleSkillinDT))):
        if save.Number2Letter.indexOf(str(cache.DNSM.IdleSkillinDT).charAt(index2)) > 0.9:
            cache.DNSM.IdleSkillDN += (
                5 + 3
                * max(
                    0,
                    save.Number2Letter.indexOf(str(cache.DNSM.IdleSkillinDT).charAt(index2))
                      - 1
                )
            )
    for index3 in range(10):
        cache.DNSM.IdleSkillDN2 = cache.DNSM.IdleSkillDN + 150 * index3
        FirebaseStorage.makeRandom(round(cache.DNSM.IdleSkillDN2))
        cache.DNSM.IdleSkillDN2 = FirebaseStorage.getRandom()
        cache.DNSM.IdleSkillDN2 = floor(1000000 * cache.DNSM.IdleSkillDN2)
        if i == cache.DNSM.IdleSkillDN2:
            if save.OptionsListAccount[121] <= 0:
                if save.OptionsListAccount[120] == index3
                    or index3 > save.OptionsListAccount[120]
                    and index3 < save.OptionsListAccount[120] + 3:
                    save.OptionsListAccount[120] = round(index3 + 1)
                    save.OptionsListAccount[121] = 1
                    if index3 == 0:
                        for index4 in range(10):
                            DropSomething(
                                "PremiumGem", 30, 0, index4, 10, H[y].ActorEvents_20._PlayerNode, 0,
                                (J[v].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                    elif index3 == 1:
                        DropSomething(
                            "CardPack3", 1, 0, 0, 3, te[ie].ActorEvents_20._PlayerNode, 0,
                            (ae[se].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                        DropSomething(
                            "CardPack3", 1, 0, 1, 3, me[ue].ActorEvents_20._PlayerNode, 0,
                            (ge[ce].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                    elif index3 == 2:
                        DropSomething(
                            "EquipmentHats76", 1, 0, 0, 3, pe[Ne].ActorEvents_20._PlayerNode, 0,
                            (ye[Ae].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                        save.OptionsListAccount[121] = 2
                    elif index3 == 3:
                        DropSomething(
                            "GemP9", 1, 0, 0, 3, fe[De].ActorEvents_20._PlayerNode, 0,
                            (Me[Se].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                        DropSomething(
                            "GemP10", 1, 0, 2, 3, ke[Ee].ActorEvents_20._PlayerNode, 0,
                            (Be[xe].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                        save.OptionsListAccount[121] = 3
                    elif index3 == 4:
                        DropSomething(
                            "Timecandy9", 5, 0, 0, 3, Ve[We].ActorEvents_20._PlayerNode, 0,
                            (Ze[Ye].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                        DropSomething(
                            "Pearl4", 25, 0, 2, 3, Ke[Je].ActorEvents_20._PlayerNode, 0,
                            (je[$e].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                        save.OptionsListAccount[121] = 4
                    elif index3 == 5:
                        for index5 in range(11):
                            DropSomething(
                                "PremiumGem", 50, 0, index5, 10, st[rt].ActorEvents_20._PlayerNode, 0,
                                (ot[mt].getXCenter()
                                  - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                        save.OptionsListAccount[121] = 5
                    elif index3 == 6:
                        for index6 in range(10):
                            DropSomething(
                                "GemP16", 3, 0, index6, 10, dt[bt].ActorEvents_20._PlayerNode, 0,
                                (Nt[Rt].getXCenter()
                                  - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                        save.OptionsListAccount[121] = 6
                    elif index3 == 7:
                        for index7 in range(10):
                            DropSomething(
                                "PremiumGem", 70, 0, index7, 10, ft[Dt].ActorEvents_20._PlayerNode, 0,
                                (Mt[St].getXCenter()
                                  - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                            )
                        save.OptionsListAccount[121] = 7
                    elif index3 == 8:
                        save.OptionsListAccount[74] += 750
                        save.OptionsListAccount[121] = 14
                        Engine.engine.gameAttributes.DummyText3 = "KillDialogueEarly"
                        Engine.engine.gameAttributes.DummyNumber = 10
                        Engine.engine.gameAttributes.DummyText = str(DialogueETC("Lava_Flame2", "Nice_job_"
                          + save.UserInfo[0] + ",_I_deposited_the_750_balls_to_your_arcade!", getScreenX()
                          + 400, getScreenY() + 25))
                    elif index3 == 9:
                        DropSomething(
                            "Trophy16", 1, 0, 2, 3, Et[Ut].ActorEvents_20._PlayerNode, 0,
                            (xt[Pt].getXCenter() - 16), OtherPlayers_entry.ActorEvents_20._PlayerNode
                        )
                elif index3 > save.OptionsListAccount[120]:
                    Engine.engine.gameAttributes.DummyText3 = "KillDialogueEarly"
                    Engine.engine.gameAttributes.DummyNumber = 10
                    Engine.engine.gameAttributes.DummyText = str(DialogueETC("Lava_Flame2", "Woah_there_"
                      + save.UserInfo[0] + ",_you_gotta_claim_the_rewards_in_order!", getScreenX()
                      + 400, getScreenY() + 25))
                else:
                    Engine.engine.gameAttributes.DummyText3 = "KillDialogueEarly"
                    Engine.engine.gameAttributes.DummyNumber = 10
                    Engine.engine.gameAttributes.DummyText = str(DialogueETC("Lava_Flame2", "You_already_claimed_that_reward!_If_you_want_more_free_stuff,_you're_gonna_have_to_come_back_with_a_different_code!", getScreenX()
                      + 400, getScreenY() + 25))
                break
            Engine.engine.gameAttributes.DummyText3 = "KillDialogueEarly"
            Engine.engine.gameAttributes.DummyNumber = 10
            if save.OptionsListAccount[121] < 2:
                Engine.engine.gameAttributes.DummyText = str(DialogueETC("Lava_Flame2", "Yo_yo_hold_up_"
                  + save.UserInfo[0] + "!_Sorry_to_slow_you_down,_but_I'm_gonna_need_you_to_wait_until_tomorrow_before_you_claim_the_next_reward!", getScreenX()
                  + 400, getScreenY() + 25))
            else:
                Engine.engine.gameAttributes.DummyText = str(DialogueETC("Lava_Flame2", "Yo_yo_hold_up_"
                  + save.UserInfo[0] + "!_Sorry_to_slow_you_down,_but_I'm_gonna_need_you_to_wait_another_"
                  + save.OptionsListAccount[121]
                  + "_days_before_you_claim_more_rewards!", getScreenX()
                  + 400, getScreenY() + 25))
```

**Uses:** `DialogueETC`, `DropSomething`, `charAt`, `getXCenter`, `indexOf`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `Number2Letter`, `OptionsListAccount`, `OtherPlayers`, `UserInfo`  

**Engine residue:** `index-search`

### InitItemDefinitions

```python
r = Engine.engine
r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions4.get())
g = keys(save.DummyMap)
d = len(g)
b = 0
while b < d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
r = Engine.engine
r.gameAttributes.DummyMap = new StringMap()
r = Engine.engine
r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions5.get())
d = len(g = keys(save.DummyMap))
b = 0
while b < d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
r = Engine.engine
r.gameAttributes.DummyMap = new StringMap()
r = Engine.engine
r.gameAttributes.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions6.get())
d = len(g = keys(save.DummyMap))
b = 0
while b < d:
    N = g[b++]
    save.ItemDefinitionsGET[str(N)] = save.DummyMap[str(N)]
r = Engine.engine
r.gameAttributes.DummyMap = new StringMap()
```

**Reads:** `DummyMap`, `ItemDefinitionsGET`  

**Engine residue:** `post-increment`, `uncounted-loop`

### KillArcaneMobs

```python
for index in range(len(save.MapMonstersList)):
    cache.DNSM.KTMdznn3 = len(save.MapMonstersList)
    if "StatusArc0" in save.MapMonstersList[round(cache.DNSM.KTMdznn3 - (index + 1))].ActorEvents_1._StatusList
        or "StatusArc1" in save.MapMonstersList[round(cache.DNSM.KTMdznn3 - (index + 1))].ActorEvents_1._StatusList
        or "StatusArc2" in save.MapMonstersList[round(cache.DNSM.KTMdznn3 - (index + 1))].ActorEvents_1._StatusList:
        save.MonsterHP[round(cache.DNSM.KTMdznn3 - index)] = -69.42069
```

**Reads:** `DNSM`, `MapMonstersList`, `MonsterHP`  

### KillGraveyardMobs

```python
for index in range(len(save.MapMonstersList)):
    cache.DNSM.KTMdznn3 = len(save.MapMonstersList)
    if "StatusGrave" in save.MapMonstersList[round(cache.DNSM.KTMdznn3 - (index + 1))].ActorEvents_1._StatusList:
        save.MonsterHP[round(cache.DNSM.KTMdznn3 - index)] = -69.42069
```

**Reads:** `DNSM`, `MapMonstersList`, `MonsterHP`  

### KillReindeer

```python
for index in range(len(save.MapMonstersList)):
    cache.DNSM.KTMdznn3 = len(save.MapMonstersList)
    if "reindeer" == save.MapMonstersList[round(cache.DNSM.KTMdznn3 - (index + 1))].ActorEvents_1._MonsterType:
        save.MonsterHP[round(cache.DNSM.KTMdznn3 - index)] = -69.42069
```

**Reads:** `DNSM`, `MapMonstersList`, `MonsterHP`  

### KillWormholeMobs

```python
for index in range(len(save.MapMonstersList)):
    cache.DNSM.KTMdznn3 = len(save.MapMonstersList)
    if "StatusWormhole" in save.MapMonstersList[round(cache.DNSM.KTMdznn3 - (index + 1))].ActorEvents_1._StatusList:
        save.MonsterHP[round(cache.DNSM.KTMdznn3 - index)] = -69.42069
```

**Reads:** `DNSM`, `MapMonstersList`, `MonsterHP`  

### MakeOutpost_RG

**Inputs:** `i`

```python
if len(save.RoyalMaps[floor(i)]) < 3
    and (i == 2 and save.RoyalG[3][3] == 2 and save.RoyalG[3][3] = 3, temp = [], r = Engine.engine.gameAttributes.DummyList2 = temp, save.DummyList2.push(0), save.DummyList2.push(0), save.DummyList2.push(0), save.DummyList2.push(0), save.DummyList2.push(0), save.DummyList2.push(0), save.DummyList2.push(0), save.DummyList2.push(0), save.DummyList2.push(-1), save.DummyList2.push(-1), save.DummyList2.push(0), save.DummyList2.push(211111111), save.DummyList2.push(0), save.RoyalMaps[floor(i)] = save.DummyList2, temp = [], r = Engine.engine.gameAttributes.DummyList2 = temp, R = cache.DNSM, "TotKngdSt" in R and R = cache.DNSM.TotKngdSt, "4" in R):
    if cache.DNSM.TotKngdSt["4"] is set:
        deleter["4"]
```

**Uses:** `push`  
**Reads:** `DNSM`, `DummyList2`, `RoyalG`, `RoyalMaps`  

### RecalcChipBonuses

```python
if "PlayerSelect" != getCurrentSceneName()
    and "PlayerSwap" != getCurrentSceneName()
    and "Tutorial" not in getCurrentSceneName():
    R = cache.DNSM
    temp = new StringMap()
    R.ChipBbonusz = temp
    for index in range(7):
        Lab_entry = floor(save.Lab[1
          + save.GetPlayersUsernames.indexOf(save.UserInfo[0])][index])
        if save.Lab[1 + save.GetPlayersUsernames.indexOf(save.UserInfo[0])][index] != -1:
            R = cache.DNSM.ChipBbonusz
            y = str(CustomLists.ChipDesc[Lab_entry][10])
            temp = cache.DNSM.ChipBbonusz[str(CustomLists.ChipDesc[Lab_entry][10])]
              + CustomLists.ChipDesc[Lab_entry][11]
            R[y] = temp
    R = cache.DNSM.ChipBbonusz
    R.PlayerNAME = save.UserInfo[0]
```

**Uses:** `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Lab`, `UserInfo`  

**Engine residue:** `index-search`

### ReSync_Skill_Type_N1

**Inputs:** `i`

```python
Engine.engine.gameAttributes.DummyNumber3 = 1
Engine.engine.gameAttributes.DummyNumber4 = 0
Engine.engine.gameAttributes.DummyNumber5 = i
d = len(g = keys(save.PlayerDATABASE))
b = 0
while b < d:
    N = g[b++]
    if save.UserInfo[0] != N:
        if save.PlayerDATABASE[str(N)].Lv0[floor(save.DummyNumber5)] > save.DummyNumber3:
            r = Engine.engine
            r.gameAttributes.DummyNumber3 = save.PlayerDATABASE[str(N)].Lv0[floor(save.DummyNumber5)]
    elif save.Lv0[floor(save.DummyNumber5)] > save.DummyNumber3:
        Wt = Engine.engine
        Wt.gameAttributes.DummyNumber3 = save.Lv0[floor(save.DummyNumber5)]
d = len(g = keys(save.PlayerDATABASE))
b = 0
while b < d:
    N = g[b++]
    if save.UserInfo[0] != N:
        if save.PlayerDATABASE[str(N)].Lv0[floor(save.DummyNumber5)] == save.DummyNumber3
            and save.PlayerDATABASE[str(N)].Exp0[floor(save.DummyNumber5)] > save.DummyNumber4:
            r = Engine.engine
            r.gameAttributes.DummyNumber4 = save.PlayerDATABASE[str(N)].Exp0[floor(save.DummyNumber5)]
    elif save.Lv0[floor(save.DummyNumber5)] == save.DummyNumber3
        and save.Exp0[floor(save.DummyNumber5)] > save.DummyNumber4:
        Wt = Engine.engine
        Wt.gameAttributes.DummyNumber4 = save.Exp0[floor(save.DummyNumber5)]
if save.DummyNumber3 > save.Lv0[floor(save.DummyNumber5)]:
    save.Lv0[floor(save.DummyNumber5)] = save.DummyNumber3
    IncreaseExpREQ(save.DummyNumber5)
save.Exp0[floor(save.DummyNumber5)] = save.DummyNumber4
```

**Uses:** `IncreaseExpREQ`  
**Reads:** `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `Exp0`, `Lv0`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `post-increment`, `uncounted-loop`

### RiftTaskProgress

**Inputs:** `t`, `i`, `s`

```python
if RiftStuff("RiftCompleted", 0) == 0 and i == RiftStuff("Task", 0):
    if "add" == t:
        save.Rift[1 = Rift task progress] += s
    elif "total" == t:
        if s > save.Rift[1 = Rift task progress]:
            save.Rift[1 = Rift task progress] = s
    elif "reset" == t:
        save.Rift[1 = Rift task progress] = 0
    elif not ("name" != t or save.UserInfo[0] in str(save.Rift[2]).split(",")):
        save.Rift[2] += (save.UserInfo[0] + ",")
        save.Rift[1 = Rift task progress] += 1
```

**Uses:** `RiftStuff`, `split`  
**Reads:** `Rift`, `UserInfo`  

### ShimmerTrial

**Inputs:** `i`, `s`

```python
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[21] == i
    and s > save.OptionsListAccount[181]
    and save.OptionsListAccount[182] == 0
    and save.PixelHelperActor[24].ActorEvents_623._GenINFO[23] == 0:
    save.OptionsListAccount[181] = s
```

**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### SwapPremStats

**Inputs:** `i`

```python
ItemDefinitionsGET_entry2 = save.ItemDefinitionsGET[str(save.InventoryOrder[floor(i
  + 1)])]
ItemDefinitionsGET_entry = save.ItemDefinitionsGET[str(save.InventoryOrder[floor(i
  - 1)])]
if i > 0
    and i < len(save.InventoryOrder) - 1
    and "StonePremStatswap" == str(save.InventoryOrder[floor(i)])
    and (R = save.ItemDefinitionsGET, y = str(save.InventoryOrder[floor(i - 1)]), "PREMIUM_HELMET" == R[y].Type or save.ItemMap[floor(i - 1)].Premiumified == 1)
    and (R = save.ItemDefinitionsGET, y = str(save.InventoryOrder[floor(i + 1)]), "PREMIUM_HELMET" == R[y].Type or save.ItemMap[floor(i + 1)].Premiumified == 1):
    createRecycledActor_value = createRecycledActor(
        getActorType(38),
        getMouseX() - randomInt(-20, 20),
        getMouseY() - randomInt(-25, 5), 0
    )
    cache.DNSM.PremSwapUQtxt = "0"
    cache.DNSM.PremSwapUQval = 0
    R = save.ItemDefinitionsGET
    if "PREMIUM_HELMET" == R[str(save.InventoryOrder[floor(i - 1)])].Type:
        if save.ItemMap[floor(i - 1)].UQ2val != 0
            or save.ItemMap[floor(i - 1)].UQ1val < 0:
            R = cache.DNSM
            R.PremSwapUQtxt = str(save.ItemMap[floor(i - 1)].UQ2txt)
            R = cache.DNSM
            R.PremSwapUQval = save.ItemMap[floor(i - 1)].UQ2val
        else:
            R = cache.DNSM
            R.PremSwapUQtxt = str(ItemDefinitionsGET_entry.UQ1txt)
            R = cache.DNSM
            R.PremSwapUQval = ItemDefinitionsGET_entry.UQ1val
        R = save.ItemDefinitionsGET
        if "0" != str(R[str(save.InventoryOrder[floor(i - 1)])].UQ1txt):
            R = save.ItemMap[floor(i - 1)]
            temp = round(-1 * ItemDefinitionsGET_entry.UQ1val)
            R.UQ1val = temp
    elif save.ItemMap[floor(i - 1)].UQ2val > 0:
        R = cache.DNSM
        R.PremSwapUQtxt = str(save.ItemMap[floor(i - 1)].UQ2txt)
        R = cache.DNSM
        R.PremSwapUQval = save.ItemMap[floor(i - 1)].UQ2val
    save.ItemMap[floor(i - 1)].UQ2txt = "0"
    save.ItemMap[floor(i - 1)].UQ2val = 0
    R = save.ItemDefinitionsGET
    if "PREMIUM_HELMET" == R[str(save.InventoryOrder[floor(i + 1)])].Type:
        if save.ItemMap[floor(i + 1)].UQ2val != 0
            or save.ItemMap[floor(i + 1)].UQ1val < 0:
            R = save.ItemMap[floor(i - 1)]
            R.UQ2txt = str(save.ItemMap[floor(i + 1)].UQ2txt)
            R = save.ItemMap[floor(i - 1)]
            R.UQ2val = save.ItemMap[floor(i + 1)].UQ2val
        else:
            R = save.ItemMap[floor(i - 1)]
            R.UQ2txt = str(ItemDefinitionsGET_entry2.UQ1txt)
            R = save.ItemMap[floor(i - 1)]
            R.UQ2val = ItemDefinitionsGET_entry2.UQ1val
        R = save.ItemDefinitionsGET
        if "0" != str(R[str(save.InventoryOrder[floor(i + 1)])].UQ1txt):
            R = save.ItemMap[floor(i + 1)]
            temp = round(-1 * ItemDefinitionsGET_entry2.UQ1val)
            R.UQ1val = temp
    else:
        save.ItemMap[floor(i + 1)].UQ2val
        R = save.ItemMap[floor(i + 1)]
        if "UQ2txt" in save.ItemMap[floor(i + 1)]:
            R = save.ItemMap[floor(i - 1)]
            R.UQ2txt = str(save.ItemMap[floor(i + 1)].UQ2txt)
        else:
            save.ItemMap[floor(i - 1)].UQ2txt = "0"
        R = save.ItemMap[floor(i - 1)]
        R.UQ2val = save.ItemMap[floor(i + 1)].UQ2val
    R = save.ItemDefinitionsGET
    K = "PREMIUM_HELMET" != R[str(save.InventoryOrder[floor(i - 1)])].Type
        and save.ItemMap[floor(i + 1)].UQ2val == 0
    R = save.ItemMap[floor(i + 1)]
    R.UQ2txt = str(cache.DNSM.PremSwapUQtxt)
    R = save.ItemMap[floor(i + 1)]
    R.UQ2val = cache.DNSM.PremSwapUQval
    R = save.ItemDefinitionsGET
    K = "PREMIUM_HELMET" != R[str(save.InventoryOrder[floor(i + 1)])].Type
        and cache.DNSM.PremSwapUQval == 0
    Engine.engine.gameAttributes.DummyPixelType = 10
    r = Engine.engine
    r.gameAttributes.DummyNumber = randomInt(120, 140)
    createRecycledActor_value
    Engine.engine.gameAttributes.DummyPixelType = 10
    r = Engine.engine
    r.gameAttributes.DummyNumber = randomInt(120, 140)
    createRecycledActor_value
    Engine.engine.gameAttributes.DummyPixelType = 10
    r = Engine.engine
    r.gameAttributes.DummyNumber = randomInt(120, 140)
    createRecycledActor_value
    Engine.engine.gameAttributes.DummyPixelType = 10
    r = Engine.engine
    r.gameAttributes.DummyNumber = randomInt(120, 140)
    createRecycledActor_value
    Engine.engine.gameAttributes.DummyPixelType = 10
    r = Engine.engine
    r.gameAttributes.DummyNumber = randomInt(120, 140)
    createRecycledActor_value
```

**Reads:** `DNSM`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemMap`  

### WormholeMob

**Inputs:** `t`, `i`

```python
save.PixelHelperActor[8].ActorEvents_481._GenINFO[84] += i
save.PixelHelperActor[8].ActorEvents_481._GenINFO[85] = t
if save.CurrentMap == 166:
    save.PixelHelperActor[8].ActorEvents_481._GenINFO[85] = CustomLists.RiftStuff[2][floor(RiftStuff("Mob", 0))]
```

**Uses:** `RiftStuff`  
**Reads:** `CurrentMap`, `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`
