# TalentCalc

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [TalentCalc](#talentcalc)

---

### TalentCalc

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
i = cache.DNSM
if cache.DNSM.TotStatMAP is not set:
    i = cache.DNSM
    i.TotStatMAP = new StringMap()
i = cache.DNSM
if cache.DNSM.TotalStatsETCmap is not set:
    i = cache.DNSM
    i.TotalStatsETCmap = new StringMap()
i = cache.DNSM
if cache.DNSM.AlchBubbles is not set:
    i = cache.DNSM
    i.AlchBubbles = new StringMap()
i = cache.DNSM
if cache.DNSM.AlchVials is not set:
    i = cache.DNSM
    i.AlchVials = new StringMap()
i = cache.DNSM
if cache.DNSM.BoxRewards is not set:
    i = cache.DNSM
    i.BoxRewards = new StringMap()
i = cache.DNSM
if cache.DNSM.FamBonusQTYs is not set:
    i = cache.DNSM
    i.FamBonusQTYs = new StringMap()
i = cache.DNSM
if cache.DNSM.CardBonusS is not set:
    i = cache.DNSM
    i.CardBonusS = new StringMap()
i = cache.DNSM
if cache.DNSM.MealBonusesS is not set:
    i = cache.DNSM
    i.MealBonusesS = new StringMap()
i = cache.DNSM
if cache.DNSM.LabMFbonuses is not set:
    i = cache.DNSM
    i.LabMFbonuses = new StringMap()
i = cache.DNSM
if cache.DNSM.StampBonuses_Map_Of_Val is not set:
    i = cache.DNSM
    i.StampBonuses_Map_Of_Val = new StringMap()
i = cache.DNSM
if cache.DNSM.CalcTalentMAP is not set:
    i = cache.DNSM
    i.CalcTalentMAP = new StringMap()
    cache.DNSM.CalcTalentDLz = []
    s = []
    i = cache.DNSM
    cache.DNSM.CalcTalentDL2z = s
    r = 0
    while r < 9:
        r += 1
        cache.DNSM.CalcTalentDLz.push(0)
        cache.DNSM.CalcTalentDL2z.push(0)
    i = cache.DNSM.CalcTalentMAP
    i[42] = cache.DNSM.CalcTalentDLz
    i = cache.DNSM.CalcTalentMAP
    i[43] = cache.DNSM.CalcTalentDL2z
if e != -7044.5:
    if getCurrentSceneName().indexOf("utorial") != 1:
        if e <= 0:
            i = cache.DNSM
            i.CalcTalentMAP = new StringMap()
            cache.DNSM.CalcTalentMAP.arena = 0
            for temp in range(16):
                if not (save.OptionsListAccount[89] >= CustomLists.RANDOlist[53][temp]):
                    break
                cache.DNSM.CalcTalentMAP.arena = temp + 1
            cache.DNSM.CalcTalentMAP.arenaCruc = 0
            if MenagerieStuff("UnlockOwned", 8, 0) == 1:
                for index in range(16):
                    if save.OptionsListAccount[628] < CustomLists.RANDOlist[115][index]:
                        break
                    cache.DNSM.CalcTalentMAP.arenaCruc = index + 1
            cache.DNSM.CalcTalentDN1 = 1000
            r = 0
            while r < 9:
                temp = r
                r += 1
                if (not (temp > 8) or save.KillsLeft2Advance[100][0] < 1)
                    and save.Lv0[temp + 1] < cache.DNSM.CalcTalentDN1:
                    i = cache.DNSM
                    i.CalcTalentDN1 = save.Lv0[temp + 1]
            i = cache.DNSM.CalcTalentMAP
            i[31] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            cache.DNSM.CalcTalentDLz = []
            s = []
            i = cache.DNSM
            cache.DNSM.CalcTalentDL2z = s
            r = 0
            while r < 9:
                r += 1
                cache.DNSM.CalcTalentDLz.push(0)
                cache.DNSM.CalcTalentDL2z.push(0)
            cache.DNSM.CalcTalentDT1 = "No"
            o = save.PlayerDATABASE
            o = keys(o)
            u = len(o)
            g = 0
            while g < u:
                d = o[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass >= 3
                    and save.PlayerDATABASE[str(d)].CharacterClass < 6:
                    cache.DNSM.CalcTalentDT1 = d
            if "No" != cache.DNSM.CalcTalentDT1
                and cache.DNSM.CalcTalentDT1 != save.UserInfo[0]:
                for index2 in range(9): # walks save.Lv0[1..9]
                    b = save.Lv0[index2 + 1]
                    i = save.PlayerDATABASE
                    if b < i[str(cache.DNSM.CalcTalentDT1)].Lv0[index2 + 1]:
                        o = cache.DNSM.CalcTalentDLz
                        u = str(CustomLists.TalentDescriptions[42][1][2])
                        g = CustomLists.TalentDescriptions[42][1][0]
                        d = CustomLists.TalentDescriptions[42][1][1]
                        R = save.PlayerDATABASE
                        o[index2] = ArbitraryCode5Inputs(u, g, d, R[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0)
                        o = cache.DNSM.CalcTalentDL2z
                        u = str(CustomLists.TalentDescriptions[43][1][2])
                        g = CustomLists.TalentDescriptions[43][1][0]
                        d = CustomLists.TalentDescriptions[43][1][1]
                        i = save.PlayerDATABASE
                        o[index2] = ArbitraryCode5Inputs(u, g, d, i[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0)
            elif cache.DNSM.CalcTalentDT1 == save.UserInfo[0]
                and save.CharacterClass >= 3
                and save.CharacterClass < 6:
                for index3 in range(9):
                    if TalentEnh(42 = LEFT HAND OF LEARNING) == 1:
                        b = cache.DNSM.CalcTalentDLz
                        o = str(CustomLists.TalentDescriptions[42][1][2])
                        u = CustomLists.TalentDescriptions[42][1][0]
                        g = CustomLists.TalentDescriptions[42][1][1]
                        i = save.PlayerDATABASE
                        b[index3] = 2
                            * ArbitraryCode5Inputs(
                                o, u, g,
                                i[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0
                            )
                    if TalentEnh(43 = RIGHT HAND OF ACTION) == 1:
                        d = cache.DNSM.CalcTalentDL2z
                        o = str(CustomLists.TalentDescriptions[43][1][2])
                        u = CustomLists.TalentDescriptions[43][1][0]
                        g = CustomLists.TalentDescriptions[43][1][1]
                        R = save.PlayerDATABASE
                        d[index3] = 2
                            * ArbitraryCode5Inputs(
                                o, u, g,
                                R[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0
                            )
            i = cache.DNSM.CalcTalentMAP
            i[42] = cache.DNSM.CalcTalentDLz
            i = cache.DNSM.CalcTalentMAP
            i[43] = cache.DNSM.CalcTalentDL2z
            cache.DNSM.CalcTalentDN1 = 0
            o = save.PlayerDATABASE
            o = keys(o)
            u = len(o)
            g = 0
            while g < u:
                d = o[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass < 6
                    and save.PlayerDATABASE[str(d)].Lv0[7] + save.PlayerDATABASE[str(d)].Lv0[9] > cache.DNSM.CalcTalentDN1:
                    i = cache.DNSM
                    i.CalcTalentDN1 = save.PlayerDATABASE[str(d)].Lv0[7]
                      + save.PlayerDATABASE[str(d)].Lv0[9]
            i = cache.DNSM.CalcTalentMAP
            i[57] = max(0, cache.DNSM.CalcTalentDN1 - 100)
            cache.DNSM.CalcTalentDN1 = 0
            d = len(save.Meals[0])
            for temp in range(d):
                i = cache.DNSM
                i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.Meals[0][temp]
            i = cache.DNSM.CalcTalentMAP
            i[59] = max(0, cache.DNSM.CalcTalentDN1)
            cache.DNSM.CalcTalentDN1 = 0
            cache.DNSM.CalcTalentDN2 = 0
            cache.DNSM.CalcTalentDN3 = 0
            cache.DNSM.CalcTalentDN4 = 0
            cache.DNSM.CalcTalentDT1 = "No"
            o = save.PlayerDATABASE
            o = keys(o)
            u = len(o)
            g = 0
            while g < u:
                d = o[g++]
                if ReturnClasses(save.PlayerDATABASE[str(d)].CharacterClass)[3] == 10
                    and ("No" == cache.DNSM.CalcTalentDT1 or save.GetPlayersUsernames.indexOf(d) > save.GetPlayersUsernames.indexOf(cache.DNSM.CalcTalentDT1)):
                    cache.DNSM.CalcTalentDT1 = d
            for temp in range(len(CustomLists.MapAFKtarget)):
                MapDetails_entry = CustomLists.MapDetails[temp][0][0]
                i = save.MonsterDefinitionsGET
                N = str(CustomLists.MapAFKtarget[temp])
                if N in save.MonsterDefinitionsGET:
                    if not (temp < len(save.KillsLeft2Advance)):
                        break
                    R = save.MonsterDefinitionsGET
                    b = str(CustomLists.MapAFKtarget[temp])
                    if "FIGHTING" == R[b].AFKtype:
                        if MapDetails_entry - save.KillsLeft2Advance[temp][0] >= 100000:
                            i = cache.DNSM
                            i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
                        if MapDetails_entry - save.KillsLeft2Advance[temp][0] >= 1000000:
                            R = cache.DNSM
                            R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + 1
                        if "No" != cache.DNSM.CalcTalentDT1:
                            b = MapDetails_entry
                            A = save.PlayerDATABASE
                            if b - A[str(cache.DNSM.CalcTalentDT1)].KillsLeft2Advance[temp][0] >= 100000000:
                                R = cache.DNSM
                                R.CalcTalentDN3 = cache.DNSM.CalcTalentDN3 + 1
                            o = MapDetails_entry
                            N = save.PlayerDATABASE
                            if o - N[str(cache.DNSM.CalcTalentDT1)].KillsLeft2Advance[temp][0] >= 1000000000:
                                R = cache.DNSM
                                R.CalcTalentDN4 = cache.DNSM.CalcTalentDN4 + 1
            i = cache.DNSM.CalcTalentMAP
            i[110] = min(cache.DNSM.CalcTalentDN1, Talent(2, 110 = APOCALYPSE ZOW))
            i = cache.DNSM.CalcTalentMAP
            i[146] = min(cache.DNSM.CalcTalentDN2, Talent(2, 146 = APOCALYPSE CHOW))
            i = cache.DNSM.CalcTalentMAP
            i[209] = cache.DNSM.CalcTalentDN4
            i = cache.DNSM.CalcTalentMAP
            i["49_4"] = cache.DNSM.CalcTalentDN3
            cache.DNSM.CalcTalentDN1 = 0
            for temp in range(8):
                i = cache.DNSM
                i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.RoyalG[0][temp]
            i = cache.DNSM.CalcTalentMAP
            i[235] = round(cache.DNSM.CalcTalentDN1)
            i = cache.DNSM
            i.CalcTalentDL1 = FirebaseStorage.deepCopyList(save.Cards[1])
            for temp in range(len(cache.DNSM.CalcTalentDL1)):
                if str(cache.DNSM.CalcTalentDL1[floor(temp - cache.DNSM.CalcTalentDN1)]).startswith("Gem")
                    or str(cache.DNSM.CalcTalentDL1[floor(temp - cache.DNSM.CalcTalentDN1)]).startswith("Cards"):
                    HxOverrides.remove(
                        cache.DNSM.CalcTalentDL1,
                        cache.DNSM.CalcTalentDL1[floor(temp - cache.DNSM.CalcTalentDN1)]
                    )
                    i = cache.DNSM
                    i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
            i = cache.DNSM.CalcTalentMAP
            i[305] = len(cache.DNSM.CalcTalentDL1)
            cache.DNSM.CalcTalentDN1 = 0
            for temp in range(len(save.Ninja[103])):
                i = cache.DNSM
                i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.Ninja[103][temp]
            i = cache.DNSM.CalcTalentMAP
            i[430] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            for temp in range(3):
                cache.DNSM.CalcTalentDN2 = temp
                for index4 in range(len(save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)])):
                    if save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)][index4] > 0.5:
                        i = cache.DNSM
                        i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
            i = cache.DNSM.CalcTalentMAP
            i[470] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            for temp in range(len(save.CauldronInfo[4])):
                if save.CauldronInfo[4][temp] > 3:
                    i = cache.DNSM
                    i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
            i = cache.DNSM.CalcTalentMAP
            i[485] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            d = len(save.Summon[0])
            for temp in range(d):
                i = cache.DNSM
                i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.Summon[0][temp]
            i = cache.DNSM.CalcTalentMAP
            i[595] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentMAP[616] = 0
            cache.DNSM.CalcTalentMAP[620] = 0
            o = save.PlayerDATABASE
            o = keys(o)
            u = len(o)
            g = 0
            while g < u:
                d = o[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass < 6
                    and save.PlayerDATABASE[str(d)].Lv0[0] > cache.DNSM.CalcTalentMAP[616]:
                    i = cache.DNSM.CalcTalentMAP
                    i[616] = save.PlayerDATABASE[str(d)].Lv0[0]
                if save.PlayerDATABASE[str(d)].Lv0[0] > cache.DNSM.CalcTalentMAP[620]:
                    R = cache.DNSM.CalcTalentMAP
                    R[620] = save.PlayerDATABASE[str(d)].Lv0[0]
            cache.DNSM.CalcTalentMAP[643] = -11
            i = cache.DNSM.CalcTalentMAP
            i[644] = save.Lv0[10] / 10
            cache.DNSM.CalcTalentMAP[645] = -11
            cache.DNSM.CalcTalentMAP[650] = 0
            for temp in range(5):
                cache.DNSM.CalcTalentDN1 = temp
                for index5 in range(len(CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)])):
                    if CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)][index5] in save.Cards[1]:
                        i = cache.DNSM.CalcTalentMAP
                        i[650] = cache.DNSM.CalcTalentMAP[650] + 1
            cache.DNSM.CalcTalentMAP[656] = 0
            if "Tutorial" not in getCurrentSceneName():
                for index6 in range(len(CustomLists.DreamChallenge)):
                    if save.WeeklyBoss["d_" + index6] == -1:
                        i = cache.DNSM.CalcTalentMAP
                        i[656] = cache.DNSM.CalcTalentMAP[656] + 1
            i = cache.DNSM
            s = new StringMap()
            i.BoxRewards = s
            d = len(CustomLists.PostOffUpgradeInfo)
            for temp in range(d):
                cache.DNSM.CalcTalentDN3 = temp
                for index7 in range(3):
                    i = cache.DNSM.BoxRewards
                    N = str(CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.CalcTalentDN3)][16
                      + index7])
                    s = PostOfficeINFO(
                        "BonusAmount",
                        cache.DNSM.CalcTalentDN3, str(index7)
                    )
                    R = cache.DNSM.BoxRewards
                    y = s + R[str(CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.CalcTalentDN3)][16
                      + index7])]
                    i[N] = y
            if e == -2:
                i = cache.DNSM
                s = new StringMap()
                i.AlchBubbles = s
                for temp in range(4):
                    cache.DNSM.CalcTalentDN2 = temp
                    for G in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        s = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][G][15])
                        save.DummyText = s
                        if (Companions(4 = Sheepie) == 1 or "ACTIVE" in save.DummyText and save.Number2Letter[floor(cache.DNSM.CalcTalentDN2)] + str(G) in save.CauldronBubbles[save.GetPlayersUsernames.indexOf(save.UserInfo[0])] or "ACTIVE" not in save.DummyText)
                            and save.CauldronInfo[floor(cache.DNSM.CalcTalentDN2)][G] > 0:
                            i = cache.DNSM.AlchBubbles
                            N = save.DummyText
                            y = CauldronStats(
                                "BubbleBonus",
                                cache.DNSM.CalcTalentDN2, G, 0
                            )
                            i[N] = y
                            if "MinEff" == save.DummyText:
                                R = cache.DNSM.AlchBubbles
                                b = save.DummyText
                                i = cache.DNSM.AlchBubbles
                                s = i[save.DummyText]
                                    * getLOG(PlayerHPmax())
                                R[b] = s
                            if "ChopEff" == save.DummyText:
                                R = cache.DNSM.AlchBubbles
                                y = save.DummyText
                                A = cache.DNSM.AlchBubbles
                                b = A[save.DummyText]
                                    * getLOG(PlayerMPmax())
                                R[y] = b
                            if "passz" not in save.DummyText
                                and "ACTIVE" not in save.DummyText
                                and "AllCharz" not in save.DummyText:
                                if save.CharacterClass > 6 and G != 16 and G < 30:
                                    if cache.DNSM.CalcTalentDN2 == 0
                                        and save.CharacterClass < 18
                                        and "Construction" != save.DummyText:
                                        R = cache.DNSM.AlchBubbles
                                        b = save.DummyText
                                        N = cache.DNSM.AlchBubbles
                                        A = N[save.DummyText]
                                            * max(1, cache.DNSM.AlchBubbles.Opassz)
                                        R[b] = A
                                    elif cache.DNSM.CalcTalentDN2 == 1
                                        and save.CharacterClass < 30
                                        and save.CharacterClass >= 18:
                                        R = cache.DNSM.AlchBubbles
                                        i = save.DummyText
                                        b = cache.DNSM.AlchBubbles
                                        s = b[save.DummyText]
                                            * max(1, cache.DNSM.AlchBubbles.Gpassz)
                                        R[i] = s
                                    elif cache.DNSM.CalcTalentDN2 == 2
                                        and save.CharacterClass < 42
                                        and save.CharacterClass >= 30:
                                        R = cache.DNSM.AlchBubbles
                                        b = save.DummyText
                                        i = cache.DNSM.AlchBubbles
                                        G = save.DummyText
                                        R[b] = i[G] * max(1, cache.DNSM.AlchBubbles.Ppassz)
                                if cache.DNSM.CalcTalentDN2 == 3:
                                    b = cache.DNSM.AlchBubbles
                                    N = save.DummyText
                                    i = cache.DNSM.AlchBubbles
                                    s = i[save.DummyText]
                                    b[N] = s
                for temp in range(4):
                    cache.DNSM.CalcTalentDN2 = temp
                    for index8 in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        s = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][index8][15])
                        save.DummyText = s
                        if cache.DNSM.CalcTalentDN2 == 0:
                            if not (index8 != 0
                                and index8 != 2
                                and index8 != 4
                                and index8 != 7
                                and index8 != 14):
                                i = cache.DNSM.AlchBubbles
                                N = save.DummyText
                                R = cache.DNSM.AlchBubbles
                                y = R[save.DummyText]
                                    * max(1, cache.DNSM.AlchBubbles.MultiOr)
                                i[N] = y
                        elif cache.DNSM.CalcTalentDN2 == 1:
                            if not (index8 != 0
                                and index8 != 6
                                and index8 != 9
                                and index8 != 12
                                and index8 != 14):
                                i = cache.DNSM.AlchBubbles
                                N = save.DummyText
                                R = cache.DNSM.AlchBubbles
                                s = R[save.DummyText]
                                    * max(1, cache.DNSM.AlchBubbles.MultiGr)
                                i[N] = s
                        elif not (cache.DNSM.CalcTalentDN2 != 2
                            or index8 != 0
                            and index8 != 2
                            and index8 != 6
                            and index8 != 12
                            and index8 != 14):
                            A = cache.DNSM.AlchBubbles
                            i = save.DummyText
                            R = cache.DNSM.AlchBubbles
                            b = save.DummyText
                            A[i] = R[b] * max(1, cache.DNSM.AlchBubbles.MultiPu)
                cache.DNSM.CalcTalentDN2 = 0
                d = len(save.Meals[0])
                for temp in range(d):
                    if save.Meals[0][temp] >= 11:
                        i = cache.DNSM
                        i.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + 1
                i = cache.DNSM.AlchBubbles
                i.MealSpdz = pow(
                    cache.DNSM.AlchBubbles.MealSpdz,
                    cache.DNSM.CalcTalentDN2
                )
                i = cache.DNSM
                i.CalcTalentDN2 = floor(len(save.Cards[1]) / 100)
                for temp in range(2):
                    i = cache.DNSM.AlchBubbles
                    N = "W" + round(2 * (1 + temp))
                    i[N] = cache.DNSM.AlchBubbles["W" + round(2 * (1 + temp))]
                        * cache.DNSM.CalcTalentDN2
                    R = cache.DNSM.AlchBubbles
                    b = "A" + round(2 * (1 + temp))
                    R[b] = cache.DNSM.AlchBubbles["A" + round(2 * (1 + temp))]
                        * cache.DNSM.CalcTalentDN2
                    i = cache.DNSM.AlchBubbles
                    N = "M" + round(2 * (1 + temp))
                    i[N] = cache.DNSM.AlchBubbles["M" + round(2 * (1 + temp))]
                        * cache.DNSM.CalcTalentDN2
                i = cache.DNSM
                i.CalcTalentDN2 = floor(max(0, (save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
                  - 5000) / 2000))
                i = cache.DNSM.AlchBubbles
                i.W8 = cache.DNSM.AlchBubbles.W8
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning("GrimoireUpgBonus", 17, 0)
                            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                        ) / 100
                    )
                i = cache.DNSM.AlchBubbles
                i.A9 = cache.DNSM.AlchBubbles.A9
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning("GrimoireUpgBonus", 17, 0)
                            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                        ) / 100
                    )
                i = cache.DNSM.AlchBubbles
                i.M9 = cache.DNSM.AlchBubbles.M9
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning("GrimoireUpgBonus", 17, 0)
                            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                        ) / 100
                    )
                i = cache.DNSM.AlchBubbles
                i.W10AllCharz = cache.DNSM.AlchBubbles.W10AllCharz
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                i.A10AllCharz = cache.DNSM.AlchBubbles.A10AllCharz
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                i.M10AllCharz = cache.DNSM.AlchBubbles.M10AllCharz
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM
                i.CalcTalentDN2 = max(1, floor((save.Lv0[0] - 500) / 10))
                i = cache.DNSM.AlchBubbles
                i.W7 = cache.DNSM.AlchBubbles.W7
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                i.A8 = cache.DNSM.AlchBubbles.A8
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                i.M7 = cache.DNSM.AlchBubbles.M7
                    * cache.DNSM.CalcTalentDN2
                cache.DNSM.CalcTalentDN1 = 0
                cache.DNSM.CalcTalentDN2 = 0
                cache.DNSM.CalcTalentDN3 = 0
                o = save.PlayerDATABASE
                o = keys(o)
                u = len(o)
                g = 0
                while g < u:
                    d = o[g++]
                    if save.PlayerDATABASE[str(d)].CharacterClass >= 6:
                        if save.PlayerDATABASE[str(d)].CharacterClass < 18:
                            i = cache.DNSM
                            i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1
                              + save.PlayerDATABASE[str(d)].Lv0[0]
                        elif save.PlayerDATABASE[str(d)].CharacterClass < 30:
                            R = cache.DNSM
                            R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                              + save.PlayerDATABASE[str(d)].Lv0[0]
                        elif save.PlayerDATABASE[str(d)].CharacterClass < 42:
                            i = cache.DNSM
                            i.CalcTalentDN3 = cache.DNSM.CalcTalentDN3
                              + save.PlayerDATABASE[str(d)].Lv0[0]
                i = cache.DNSM.AlchBubbles
                i.W9AllCharz = cache.DNSM.AlchBubbles.W9AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN1
                        / (cache.DNSM.CalcTalentDN1 + 1000)
                    )
                i = cache.DNSM.AlchBubbles
                i.A7AllCharz = cache.DNSM.AlchBubbles.A7AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN2
                        / (cache.DNSM.CalcTalentDN2 + 1000)
                    )
                i = cache.DNSM.AlchBubbles
                i.M8AllCharz = cache.DNSM.AlchBubbles.M8AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN3
                        / (cache.DNSM.CalcTalentDN3 + 1000)
                    )
                if save.CharacterClass < 7:
                    cache.DNSM.AlchBubbles.W1 = 0
                    cache.DNSM.AlchBubbles.A1 = 0
                    cache.DNSM.AlchBubbles.A5 = 0
                    cache.DNSM.AlchBubbles.M5 = 0
                elif save.CharacterClass < 18:
                    cache.DNSM.AlchBubbles.A1 = 0
                    cache.DNSM.AlchBubbles.A5 = 0
                    cache.DNSM.AlchBubbles.A6 = 0
                    cache.DNSM.AlchBubbles.M1 = 0
                    cache.DNSM.AlchBubbles.M5 = 0
                    cache.DNSM.AlchBubbles.M6 = 0
                elif save.CharacterClass < 30:
                    cache.DNSM.AlchBubbles.M1 = 0
                    cache.DNSM.AlchBubbles.M5 = 0
                    cache.DNSM.AlchBubbles.M6 = 0
                    cache.DNSM.AlchBubbles.W1 = 0
                    cache.DNSM.AlchBubbles.W5 = 0
                    cache.DNSM.AlchBubbles.W6 = 0
                else:
                    cache.DNSM.AlchBubbles.W1 = 0
                    cache.DNSM.AlchBubbles.W5 = 0
                    cache.DNSM.AlchBubbles.W6 = 0
                    cache.DNSM.AlchBubbles.A1 = 0
                    cache.DNSM.AlchBubbles.A5 = 0
                    cache.DNSM.AlchBubbles.A6 = 0
                cache.DNSM.CalcTalentDN1 = 0
                o = save.PlayerDATABASE
                o = keys(o)
                u = len(o)
                g = 0
                while g < u:
                    d = o[g++]
                    for index9 in range(13):
                        if save.PlayerDATABASE[str(d)].KillsLeft2Advance[251 + index9][0] < 1:
                            i = cache.DNSM
                            i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
                i = cache.DNSM.AlchBubbles
                i.Y6 = cache.DNSM.AlchBubbles.Y6
                    * cache.DNSM.CalcTalentDN1
                i = cache.DNSM
                s = new StringMap()
                i.AlchVials = s
                for temp in range(len(CustomLists.AlchemyDescription[4])):
                    i = cache.DNSM.AlchVials
                    N = str(CustomLists.AlchemyDescription[4][temp][11])
                    s = CauldronStats("VialBonus", 4, temp, 0)
                    R = cache.DNSM.AlchVials
                    y = s + R[str(CustomLists.AlchemyDescription[4][temp][11])]
                    i[N] = y
            if e == -3:
                i = cache.DNSM
                s = new StringMap()
                i.FamBonusQTYs = s
                o = save.PlayerDATABASE
                o = keys(o)
                u = len(o)
                g = 0
                while g < u:
                    d = o[g++]
                    cache.DNSM.CalcTalentDT1 = d
                    if cache.DNSM.CalcTalentDT1 == save.UserInfo[0]:
                        i = cache.DNSM
                        i.CalcTalentDN1 = save.Lv0[0]
                        R = cache.DNSM
                        R.CalcTalentDL1 = ReturnClasses(save.CharacterClass)
                    else:
                        i = cache.DNSM
                        R = save.PlayerDATABASE
                        i.CalcTalentDN1 = R[str(cache.DNSM.CalcTalentDT1)].Lv0[0]
                        A = cache.DNSM
                        R = save.PlayerDATABASE
                        s = ReturnClasses(R[str(cache.DNSM.CalcTalentDT1)].CharacterClass)
                        A.CalcTalentDL1 = s
                    for index10 in range(len(cache.DNSM.CalcTalentDL1)):
                        cache.DNSM.CalcTalentDN2 = index10
                        for G in range(2):
                            N = cache.DNSM
                            N.CalcTalentDN3 = FamilyBonsuesREAL(
                                cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)], G,
                                cache.DNSM.CalcTalentDN1
                            )
                            b = cache.DNSM.CalcTalentDN3
                            R = cache.DNSM.FamBonusQTYs
                            if b > R[str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)] + G))]:
                                b = cache.DNSM.FamBonusQTYs
                                y = str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                  + G))
                                b[y] = cache.DNSM.CalcTalentDN3
                                if Talent(1, 144 = THE FAMILY GUY) > 0
                                    and cache.DNSM.CalcTalentDT1 == save.UserInfo[0]:
                                    R = cache.DNSM.FamBonusQTYs
                                    i = str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                      + G))
                                    R[i] = cache.DNSM.CalcTalentDN3
                                        * (1 + Talent(1, 144 = THE FAMILY GUY) / 100)
                                if not ("24" != str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)] + G))
                                    and "44" != str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)] + G))):
                                    i = cache.DNSM.FamBonusQTYs
                                    b = str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                      + G))
                                    i[b] = cache.DNSM.CalcTalentDN3
                                        * (1 + getbonus2(1, 144, -1) / 100)
                                cache.DNSM.CalcTalentDL2 = []
                                cache.DNSM.CalcTalentDL2.push(cache.DNSM.CalcTalentDT1)
                                cache.DNSM.CalcTalentDL2.push(cache.DNSM.CalcTalentDN1)
                                i = cache.DNSM.FamBonusQTYs
                                G = round(
                                    2
                                    * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                ) + "list"
                                i[G] = cache.DNSM.CalcTalentDL2
            if e == -4:
                i = cache.DNSM
                i.CardBonusS = new StringMap()
                s = []
                i = cache.DNSM
                cache.DNSM.CardBonusSdl = s
                if null != save.Cards[2]
                    and null != save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]:
                    for temp in range(10):
                        if "B" != save.Cards[2][temp]:
                            i = cache.DNSM
                            R = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                            i.CardBonusSdl = R[str(save.Cards[2][temp])]
                            if temp == 0
                                and chipBonuses("card1") == 1
                                or temp == 7
                                and chipBonuses("card2") == 1:
                                i = cache.DNSM.CardBonusS
                                b = str(cache.DNSM.CardBonusSdl[3])
                                s = 2
                                    * (1 + Thingies("LegendPTS_bonus", 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        "CardLv",
                                        str(save.Cards[2][temp])
                                    )
                                    * cache.DNSM.CardBonusSdl[4]
                                R = cache.DNSM.CardBonusS
                                y = s + R[str(cache.DNSM.CardBonusSdl[3])]
                                i[b] = y
                            else:
                                A = cache.DNSM.CardBonusS
                                y = str(cache.DNSM.CardBonusSdl[3])
                                s = (1 + Thingies("LegendPTS_bonus", 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        "CardLv",
                                        str(save.Cards[2][temp])
                                    )
                                    * cache.DNSM.CardBonusSdl[4]
                                R = cache.DNSM.CardBonusS
                                b = s + R[str(cache.DNSM.CardBonusSdl[3])]
                                A[y] = b
                    i = cache.DNSM
                    s = FirebaseStorage.deepCopyMap(cache.DNSM.CardBonusS)
                    i.CardBonusS_old = s
                    if RiftStuff("RiftSkillBonus,0", 2) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[24])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[25])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[33])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[34])] = 0
                    if RiftStuff("RiftSkillBonus,2", 2) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[27])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[28])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[36])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[37])] = 0
                    if RiftStuff("RiftSkillBonus,3", 2) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[30])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[31])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[39])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[45])] = 0
                    if RiftStuff("RiftSkillBonus,5", 2) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[32])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[40])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[41])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[75])] = 0
                    if RiftStuff("RiftSkillBonus,6", 2) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[53])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[57])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[58])] = 0
                    if RiftStuff("RiftSkillBonus,8", 2) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[54])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[55])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[52])] = 0
                    if RiftStuff("RiftSkillBonus,18", 2) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[97])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[98])] = 0
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[99])] = 0
                    if Summoning("VaultUpgBonus", 44, 0) > 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[12])] = 0
                    o = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                    o = keys(o)
                    u = len(o)
                    g = 0
                    while g < u:
                        d = o[g++]
                        i = cache.DNSM
                        s = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45][str(d)]
                        i.CardBonusSdl = s
                        if "Mining" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,0", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            N = str(cache.DNSM.CardBonusSdl[3])
                            y = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            i = cache.DNSM.CardBonusS
                            s = y + i[str(cache.DNSM.CardBonusSdl[3])]
                            R[N] = s
                        elif "Choppin" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,2", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            N = str(cache.DNSM.CardBonusSdl[3])
                            b = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            A = cache.DNSM.CardBonusS
                            A = b + A[str(cache.DNSM.CardBonusSdl[3])]
                            R[N] = A
                        elif "Fishing" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,3", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            i = str(cache.DNSM.CardBonusSdl[3])
                            s = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            N = cache.DNSM.CardBonusS
                            G = s + N[str(cache.DNSM.CardBonusSdl[3])]
                            R[i] = G
                        elif "Catching" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,5", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            G = str(cache.DNSM.CardBonusSdl[3])
                            s = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            b = cache.DNSM.CardBonusS
                            b = s + b[str(cache.DNSM.CardBonusSdl[3])]
                            R[G] = b
                        elif ("Trapping" in str(cache.DNSM.CardBonusSdl[3]) or "+{%_Shiny_Critter_Chance" == cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,6", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            G = str(cache.DNSM.CardBonusSdl[3])
                            r = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            i = cache.DNSM.CardBonusS
                            r += i[str(cache.DNSM.CardBonusSdl[3])]
                            R[G] = r
                        elif ("+{%_Charge_Rate" == cache.DNSM.CardBonusSdl[3] or "+{_Starting_Pts_in_Worship" == cache.DNSM.CardBonusSdl[3] or "+{%_Max_Charge" == cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,8", 2) > 0.1:
                            b = cache.DNSM.CardBonusS
                            G = str(cache.DNSM.CardBonusSdl[3])
                            r = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            i = cache.DNSM.CardBonusS
                            r += i[str(cache.DNSM.CardBonusSdl[3])]
                            b[G] = r
                        elif "Spelunking" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,18", 2) > 0.1:
                            r = cache.DNSM.CardBonusS
                            R = str(cache.DNSM.CardBonusSdl[3])
                            d = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            temp = cache.DNSM.CardBonusS
                            d += temp[str(cache.DNSM.CardBonusSdl[3])]
                            r[R] = d
                        elif "+{%_Card_Drop_Chance" == cache.DNSM.CardBonusSdl[3]
                            and Summoning("VaultUpgBonus", 44, 0) > 0.1:
                            r = cache.DNSM.CardBonusS
                            temp = str(cache.DNSM.CardBonusSdl[3])
                            d = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            R = cache.DNSM.CardBonusS
                            d += R[str(cache.DNSM.CardBonusSdl[3])]
                            r[temp] = d
            if e == -6:
                i = cache.DNSM
                s = new StringMap()
                i.MealBonusesS = s
                for index11 in range(74): # walks save.Ribbon[28..101]
                    MealINFO_entry = str(CustomLists.MealINFO[index11][5])
                    if "PxLine" == CustomLists.MealINFO[index11][5]:
                        i = cache.DNSM.MealBonusesS
                        N = MealINFO_entry
                        s = save.Meals[0][index11]
                            * CustomLists.MealINFO[index11][2]
                        R = cache.DNSM.MealBonusesS
                        y = s + R[MealINFO_entry]
                        i[N] = y
                    else:
                        i = cache.DNSM.MealBonusesS
                        N = MealINFO_entry
                        s = Summoning2("BonusMultiCook", index11, 0)
                            * CookingR("CookingMealBonusMultioo", 0, 0)
                            * Summoning(
                                "RibbonBonus",
                                save.Ribbon[round(28 + index11)], 0
                            )
                            * save.Meals[0][index11]
                            * CustomLists.MealINFO[index11][2]
                        R = cache.DNSM.MealBonusesS
                        b = s + R[MealINFO_entry]
                        i[N] = b
            if e == -7:
                i = cache.DNSM
                i.LabMFbonuses = new StringMap()
                i = cache.DNSM.LabMFbonuses
                s = MainframeBonus(100)
                i[100] = s
                for temp in range(len(CustomLists.JewelDesc)):
                    i = cache.DNSM.LabMFbonuses
                    i[str((100 + temp))] = MainframeBonus(100 + temp)
                d = len(CustomLists.LabMainBonus)
                for temp in range(d):
                    i = cache.DNSM.LabMFbonuses
                    i[str(temp)] = MainframeBonus(temp)
                cache.DNSM.LabMFbonuses.YES = 1
                if cache.DNSM.LabMFbonuses[114] > 0:
                    cache.DNSM.CalcTalentDN2 = 0
                    for index12 in range(10):
                        cache.DNSM.CalcTalentDN1 = index12
                        if save.Cooking[index12][0] == 0:
                            break
                        i = cache.DNSM
                        i.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                          + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][6]
                        R = cache.DNSM
                        R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                          + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][7]
                        i = cache.DNSM
                        i.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                          + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][8]
                    i = cache.DNSM.LabMFbonuses
                    i[114] = cache.DNSM.LabMFbonuses[114]
                        * floor((cache.DNSM.CalcTalentDN2 + 0.5) / 25)
                if cache.DNSM.LabMFbonuses[9] > 0:
                    s = CustomLists.MapAFKtarget.indexOf("mushG")
                    save.DummyNumber3 = s
                    save.DummyNumber4 = 0
                    if save.DummyNumber3 >= 0:
                        save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                          - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        o = save.PlayerDATABASE
                        o = keys(o)
                        u = len(o)
                        g = 0
                        while g < u:
                            d = o[g++]
                            if save.UserInfo[0] != d:
                                R = Engine.engine
                                save.DummyNumber4 += (
                                    CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                                    - save.PlayerDATABASE[str(d)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                                )
                    if save.DummyNumber4 / 1000000 < 100000000:
                        i = cache.DNSM.LabMFbonuses
                        s = cache.DNSM.LabMFbonuses[9]
                            * floor(save.DummyNumber4 / 1000000)
                    else:
                        i = cache.DNSM.LabMFbonuses
                        s = cache.DNSM.LabMFbonuses[9]
                            * (save.DummyNumber4 / 1000000)
                    i[9] = s
                cache.DNSM.LabMFbonuses.GrStk = 0
                if cache.DNSM.LabMFbonuses[11] > 0:
                    i = cache.DNSM.LabMFbonuses
                    i.GrStk = len(save.GreenStacks)
                i = cache.DNSM.LabMFbonuses
                i[11] = cache.DNSM.LabMFbonuses[11]
                    * len(save.GreenStacks)
            if e == -9:
                i = cache.DNSM
                i.InitArtiBonz = Sailing("ArtifactBonus", -1, 0)
                i = cache.DNSM
                i.random39 = TalentEnh(-1)
                i = cache.DNSM
                i.random39 = RiftStuff("skillLvRanks", 0)
        if e == 31:
            return Talent(1, 31 = SKILLAGE DAMAGE)
                * floor(cache.DNSM.CalcTalentMAP[31] / 5)
        if e == 57:
            return getbonus2(1, 57, -1)
                * cache.DNSM.CalcTalentMAP[57]
        if e == 59:
            return if Talent(1, 59 = BLOOD MARROW) > 0
                then pow(
                    min(1.012, 1 + Talent(1, 59 = BLOOD MARROW) / 100),
                    cache.DNSM.CalcTalentMAP[59]
                )
                else pow(
                    min(1.012, 1 + getbonus2(1, 59, -1) / 100),
                    cache.DNSM.CalcTalentMAP[59]
                )
        if e == 110:
            return Talent(1, 110 = APOCALYPSE ZOW)
                * cache.DNSM.CalcTalentMAP[110]
        if e == 125:
            cache.DNSM.CalcTalentDN1 = 0
            b = PlayerAccTot()
            i = save.MonsterDefinitionsGET
            if b >= 2.25 * i[save.AFKtarget].Defence:
                for index13 in range(6): # walks save.Refinery[3..8]
                    i = cache.DNSM
                    i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1
                      + save.Refinery[3 + index13][1]
                return cache.DNSM.CalcTalentDN1
            return 0
        if e == 146:
            return Talent(1, 146 = APOCALYPSE CHOW)
                * cache.DNSM.CalcTalentMAP[146]
        if e == 209:
            return Talent(1, 209 = APOCALYPSE WOW)
                * cache.DNSM.CalcTalentMAP[209]
        if e == 305:
            return Talent(1, 305 = LOOTY MC SHOOTY)
                * cache.DNSM.CalcTalentMAP[305]
        if e == 430:
            return if Talent(1, 430 = PRICE RECESSION) > 0
                then Talent(1, 430 = PRICE RECESSION)
                * floor(cache.DNSM.CalcTalentMAP[430] / 10)
                else getbonus2(1, 430, -1)
                * floor(cache.DNSM.CalcTalentMAP[430] / 10)
        if e == 470:
            return Talent(1, 470 = PAPERWORK GREAT...)
                * cache.DNSM.CalcTalentMAP[470]
        if e == 485:
            return Talent(1, 485 = VIRILE VIALS)
                * cache.DNSM.CalcTalentMAP[485]
        if e == 493:
            cache.DNSM.CalcTalentDN1 = 0
            for index14 in range(len(save.GetPlayersUsernames)):
                if save.GetPlayersUsernames[index14] == save.UserInfo[0]:
                    i = cache.DNSM
                    i.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + Talent(
                        1, 493 = SHARING SOME SMARTS
                    )
                elif save.CauldronJobs[1][index14] + 1 == save.CauldronJobs[1][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] + 1:
                    R = cache.DNSM
                    y = cache.DNSM.CalcTalentDN1
                    s = str(CustomLists.TalentDescriptions[493][1][2])
                    b = CustomLists.TalentDescriptions[493][1][0]
                    A = CustomLists.TalentDescriptions[493][1][1]
                    i = save.PlayerDATABASE
                    s = y + ArbitraryCode5Inputs(
                        s, b, A,
                        i[str(save.GetPlayersUsernames[index14])].SkillLevels[493], 0, 0
                    )
                    R.CalcTalentDN1 = s
            return cache.DNSM.CalcTalentDN1
        if e == 616:
            return min(
                Talent(1, 616 = BEGINNER BEST CLASS),
                floor(cache.DNSM.CalcTalentMAP[616] / 10)
            )
        elif e == 620:
            return min(
                Talent(1, 620 = WILL OF THE ELDEST),
                floor(cache.DNSM.CalcTalentMAP[620] / 10)
            )
        elif e == 656:
            return Talent(1, 656 = DREAMER DAMAGE)
                * cache.DNSM.CalcTalentMAP[656]
        elif e == 643 or e == 644 or e == 645:
            if e == 643 and cache.DNSM.CalcTalentMAP[str(e)] == -11:
                i = cache.DNSM.CalcTalentMAP
                i[643] = RunCodeOfTypeXforThingY("OverkillStuffs", "2")
            elif e == 645 and cache.DNSM.CalcTalentMAP[str(e)] == -11:
                cache.DNSM.CalcTalentDN1 = 0
                b = floor(PlayerAccTot())
                i = save.MonsterDefinitionsGET
                if b > 1.5 * i[save.AFKtarget].Defence:
                    i = cache.DNSM
                    s = PlayerAccTot()
                    R = save.MonsterDefinitionsGET
                    y = getLOG(s - 1.5 * R[save.AFKtarget].Defence)
                    i.CalcTalentDN1 = y
                i = cache.DNSM.CalcTalentMAP
                i[645] = cache.DNSM.CalcTalentDN1
            return Talent(1, e)
                * cache.DNSM.CalcTalentMAP[str(e)]
        elif e == 650:
            return Talent(1, 650 = RANDO EVENT LOOTY)
                * cache.DNSM.CalcTalentMAP[650]
        else:
            return 1
    return 1
i = cache.DNSM
if cache.DNSM.ItemzzSellPricesz is not set:
    i = CustomLists
    if "ItemToCraftNAME" not in i:
        i = CustomLists
        i.ItemToCraftNAME = CustomLists.ItemToCraftNAME()
    i = CustomLists
    if "ItemToCraftCostTYPE" not in i:
        i = CustomLists
        i.ItemToCraftCostTYPE = CustomLists.ItemToCraftCostTYPE()
    if len(save.ItemDefinitionsGET) == 0:
        save.ItemDefinitionsGET = FirebaseStorage.deepCopyMap(ItemDefinitions.get())
        R = Engine.engine
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions2.get())
        o = save.DummyMap
        o = keys(o)
        u = len(o)
        g = 0
        while g < u:
            d = o[g++]
            i = save.ItemDefinitionsGET
            i[str(d)] = save.DummyMap[str(d)]
        save.DummyMap = new StringMap()
        R = Engine.engine
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
        o = save.DummyMap
        o = keys(o)
        u = len(o)
        g = 0
        while g < u:
            d = o[g++]
            i = save.ItemDefinitionsGET
            i[str(d)] = save.DummyMap[str(d)]
        save.DummyMap = new StringMap()
        ActionBlock("InitItemDefinitions", "no", 0, 0)
    if Language() >= 0:
        i = CustomLists
        i.ItemNamesLANG = LanguageLists2.ItemNamesLANG()
        o = save.ItemDefinitionsGET
        o = keys(o)
        u = len(o)
        g = 0
        while g < u:
            d = o[g++]
            i = cache.DNSM
            i.ItemLangNameDN = CustomLists.ItemNamesLANG[0].indexOf(save.ItemDefinitionsGET[str(d)].displayName)
            if cache.DNSM.ItemLangNameDN >= 0:
                R = save.ItemDefinitionsGET[str(d)]
                R.displayName = CustomLists.ItemNamesLANG[floor(Language()
                  + 1)][floor(cache.DNSM.ItemLangNameDN)]
    i = cache.DNSM
    i.ItemzzSellPricesz = new StringMap()
    for index15 in range(len(CustomLists.ItemToCraftNAME)):
        cache.DNSM.CalcTalentDN1 = index15
        for index16 in range(len(CustomLists.ItemToCraftNAME[floor(cache.DNSM.CalcTalentDN1)])):
            cache.DNSM.CalcTalentDN2 = index16
            cache.DNSM.CalcTalentDN3 = 0
            i = cache.DNSM
            i.CalcTalentDL1 = CustomLists.ItemToCraftCostTYPE[floor(cache.DNSM.CalcTalentDN1)][floor(cache.DNSM.CalcTalentDN2)]
            for index17 in range(len(cache.DNSM.CalcTalentDL1)):
                R = cache.DNSM
                R.CalcTalentDN3 = cache.DNSM.CalcTalentDN3 + RunCodeOfTypeXforThingY(
                    "SellPrice",
                    str(cache.DNSM.CalcTalentDL1[index17][0])
                )
                    * cache.DNSM.CalcTalentDL1[index17][1]
            i = cache.DNSM.ItemzzSellPricesz
            N = str(CustomLists.ItemToCraftNAME[floor(cache.DNSM.CalcTalentDN1)][floor(cache.DNSM.CalcTalentDN2)])
            i[N] = cache.DNSM.CalcTalentDN3
return 1
```

**Uses:** `ActionBlock`, `ArbitraryCode5Inputs`, `CauldronStats`, `Companions`, `CookingR`, `FamilyBonsuesREAL`, `GetSetBonus`, `Language`, `MainframeBonus`, `MenagerieStuff`, `PlayerAccTot`, `PlayerHPmax`, `PlayerMPmax`, `PostOfficeINFO`, `ReturnClasses`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Summoning`, `Summoning2`, `Talent`, `TalentEnh`, `Thingies`, `chipBonuses`, `getLOG`, `getbonus2`, `indexOf`, `push`  
**Reads:** `AFKtarget`, `Cards`, `CauldronBubbles`, `CauldronInfo`, `CauldronJobs`, `CharacterClass`, `Cooking`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyMap`, `DummyNumber3`, `DummyNumber4`, `DummyText`, `GetPlayersUsernames`, `GreenStacks`, `ItemDefinitionsGET`, `KillsLeft2Advance`, `Lv0`, `Meals`, `MonsterDefinitionsGET`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `Refinery`, `Ribbon`, `RoyalG`, `StampLevelMAX`, `Summon`, `UserInfo`, `WeeklyBoss`  

**Engine residue:** `engine-behavior`, `index-search`, `post-increment`, `uncounted-loop`
