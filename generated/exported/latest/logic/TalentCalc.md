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
t = cache.DNSM
if cache.DNSM.TotStatMAP is not set:
    t = cache.DNSM
    t.TotStatMAP = new StringMap()
t = cache.DNSM
if cache.DNSM.TotalStatsETCmap is not set:
    t = cache.DNSM
    t.TotalStatsETCmap = new StringMap()
t = cache.DNSM
if cache.DNSM.AlchBubbles is not set:
    t = cache.DNSM
    t.AlchBubbles = new StringMap()
t = cache.DNSM
if cache.DNSM.AlchVials is not set:
    t = cache.DNSM
    t.AlchVials = new StringMap()
t = cache.DNSM
if cache.DNSM.BoxRewards is not set:
    t = cache.DNSM
    t.BoxRewards = new StringMap()
t = cache.DNSM
if cache.DNSM.FamBonusQTYs is not set:
    t = cache.DNSM
    t.FamBonusQTYs = new StringMap()
t = cache.DNSM
if cache.DNSM.CardBonusS is not set:
    t = cache.DNSM
    t.CardBonusS = new StringMap()
t = cache.DNSM
if cache.DNSM.MealBonusesS is not set:
    t = cache.DNSM
    t.MealBonusesS = new StringMap()
t = cache.DNSM
if cache.DNSM.LabMFbonuses is not set:
    t = cache.DNSM
    t.LabMFbonuses = new StringMap()
t = cache.DNSM
if cache.DNSM.StampBonuses_Map_Of_Val is not set:
    t = cache.DNSM
    t.StampBonuses_Map_Of_Val = new StringMap()
t = cache.DNSM
if cache.DNSM.CalcTalentMAP is not set:
    t = cache.DNSM
    t.CalcTalentMAP = new StringMap()
    cache.DNSM.CalcTalentDLz = []
    i = []
    t = cache.DNSM
    cache.DNSM.CalcTalentDL2z = i
    s = 0
    while s < 9:
        s += 1
        cache.DNSM.CalcTalentDLz.push(0)
        cache.DNSM.CalcTalentDL2z.push(0)
    t = cache.DNSM.CalcTalentMAP
    t[42] = cache.DNSM.CalcTalentDLz
    t = cache.DNSM.CalcTalentMAP
    t[43] = cache.DNSM.CalcTalentDL2z
if e != -7044.5:
    if getCurrentSceneName().indexOf("utorial") != 1:
        if e <= 0:
            t = cache.DNSM
            t.CalcTalentMAP = new StringMap()
            cache.DNSM.CalcTalentMAP.arena = 0
            for r in range(16):
                if not (save.OptionsListAccount[89] >= CustomLists.RANDOlist[53][r]):
                    break
                cache.DNSM.CalcTalentMAP.arena = r + 1
            cache.DNSM.CalcTalentMAP.arenaCruc = 0
            if MenagerieStuff("UnlockOwned", 8, 0) == 1:
                for index in range(16):
                    if save.OptionsListAccount[628] < CustomLists.RANDOlist[115][index]:
                        break
                    cache.DNSM.CalcTalentMAP.arenaCruc = index + 1
            cache.DNSM.CalcTalentDN1 = 1000
            s = 0
            while s < 9:
                r = s
                s += 1
                if (not (r > 8) or save.KillsLeft2Advance[100][0] < 1)
                    and save.Lv0[r + 1] < cache.DNSM.CalcTalentDN1:
                    t = cache.DNSM
                    t.CalcTalentDN1 = save.Lv0[r + 1]
            t = cache.DNSM.CalcTalentMAP
            t[31] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            cache.DNSM.CalcTalentDLz = []
            i = []
            t = cache.DNSM
            cache.DNSM.CalcTalentDL2z = i
            s = 0
            while s < 9:
                s += 1
                cache.DNSM.CalcTalentDLz.push(0)
                cache.DNSM.CalcTalentDL2z.push(0)
            cache.DNSM.CalcTalentDT1 = "No"
            temp = save.PlayerDATABASE
            temp = keys(temp)
            o = len(temp)
            g = 0
            while g < o:
                d = temp[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass >= 3
                    and save.PlayerDATABASE[str(d)].CharacterClass < 6:
                    cache.DNSM.CalcTalentDT1 = d
            if "No" != cache.DNSM.CalcTalentDT1
                and cache.DNSM.CalcTalentDT1 != save.UserInfo[0]:
                for index2 in range(9): # walks save.Lv0[1..9]
                    b = save.Lv0[index2 + 1]
                    t = save.PlayerDATABASE
                    if b < t[str(cache.DNSM.CalcTalentDT1)].Lv0[index2 + 1]:
                        temp = cache.DNSM.CalcTalentDLz
                        o = str(CustomLists.TalentDescriptions[42][1][2])
                        g = CustomLists.TalentDescriptions[42][1][0]
                        d = CustomLists.TalentDescriptions[42][1][1]
                        R = save.PlayerDATABASE
                        temp[index2] = ArbitraryCode5Inputs(o, g, d, R[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0)
                        temp = cache.DNSM.CalcTalentDL2z
                        o = str(CustomLists.TalentDescriptions[43][1][2])
                        g = CustomLists.TalentDescriptions[43][1][0]
                        d = CustomLists.TalentDescriptions[43][1][1]
                        t = save.PlayerDATABASE
                        temp[index2] = ArbitraryCode5Inputs(o, g, d, t[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0)
            elif cache.DNSM.CalcTalentDT1 == save.UserInfo[0]
                and save.CharacterClass >= 3
                and save.CharacterClass < 6:
                for index3 in range(9):
                    if TalentEnh(42 = LEFT HAND OF LEARNING) == 1:
                        b = cache.DNSM.CalcTalentDLz
                        temp = str(CustomLists.TalentDescriptions[42][1][2])
                        o = CustomLists.TalentDescriptions[42][1][0]
                        g = CustomLists.TalentDescriptions[42][1][1]
                        t = save.PlayerDATABASE
                        b[index3] = 2
                            * ArbitraryCode5Inputs(
                                temp, o, g,
                                t[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0
                            )
                    if TalentEnh(43 = RIGHT HAND OF ACTION) == 1:
                        d = cache.DNSM.CalcTalentDL2z
                        temp = str(CustomLists.TalentDescriptions[43][1][2])
                        o = CustomLists.TalentDescriptions[43][1][0]
                        g = CustomLists.TalentDescriptions[43][1][1]
                        R = save.PlayerDATABASE
                        d[index3] = 2
                            * ArbitraryCode5Inputs(
                                temp, o, g,
                                R[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0
                            )
            t = cache.DNSM.CalcTalentMAP
            t[42] = cache.DNSM.CalcTalentDLz
            t = cache.DNSM.CalcTalentMAP
            t[43] = cache.DNSM.CalcTalentDL2z
            cache.DNSM.CalcTalentDN1 = 0
            temp = save.PlayerDATABASE
            temp = keys(temp)
            o = len(temp)
            g = 0
            while g < o:
                d = temp[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass < 6
                    and save.PlayerDATABASE[str(d)].Lv0[7] + save.PlayerDATABASE[str(d)].Lv0[9] > cache.DNSM.CalcTalentDN1:
                    t = cache.DNSM
                    t.CalcTalentDN1 = save.PlayerDATABASE[str(d)].Lv0[7]
                      + save.PlayerDATABASE[str(d)].Lv0[9]
            t = cache.DNSM.CalcTalentMAP
            t[57] = max(0, cache.DNSM.CalcTalentDN1 - 100)
            cache.DNSM.CalcTalentDN1 = 0
            d = len(save.Meals[0])
            for r in range(d):
                t = cache.DNSM
                t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.Meals[0][r]
            t = cache.DNSM.CalcTalentMAP
            t[59] = max(0, cache.DNSM.CalcTalentDN1)
            cache.DNSM.CalcTalentDN1 = 0
            cache.DNSM.CalcTalentDN2 = 0
            cache.DNSM.CalcTalentDN3 = 0
            cache.DNSM.CalcTalentDN4 = 0
            cache.DNSM.CalcTalentDT1 = "No"
            temp = save.PlayerDATABASE
            temp = keys(temp)
            o = len(temp)
            g = 0
            while g < o:
                d = temp[g++]
                if ReturnClasses(save.PlayerDATABASE[str(d)].CharacterClass)[3] == 10
                    and ("No" == cache.DNSM.CalcTalentDT1 or save.GetPlayersUsernames.indexOf(d) > save.GetPlayersUsernames.indexOf(cache.DNSM.CalcTalentDT1)):
                    cache.DNSM.CalcTalentDT1 = d
            for r in range(len(CustomLists.MapAFKtarget)):
                t = save.MonsterDefinitionsGET
                N = str(CustomLists.MapAFKtarget[r])
                if N in save.MonsterDefinitionsGET:
                    if not (r < len(save.KillsLeft2Advance)):
                        break
                    R = save.MonsterDefinitionsGET
                    b = str(CustomLists.MapAFKtarget[r])
                    if "FIGHTING" == R[b].AFKtype:
                        if CustomLists.MapDetails[r][0][0] - save.KillsLeft2Advance[r][0] >= 100000:
                            t = cache.DNSM
                            t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
                        if CustomLists.MapDetails[r][0][0] - save.KillsLeft2Advance[r][0] >= 1000000:
                            R = cache.DNSM
                            R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + 1
                        if "No" != cache.DNSM.CalcTalentDT1:
                            b = CustomLists.MapDetails[r][0][0]
                            A = save.PlayerDATABASE
                            if b - A[str(cache.DNSM.CalcTalentDT1)].KillsLeft2Advance[r][0] >= 100000000:
                                R = cache.DNSM
                                R.CalcTalentDN3 = cache.DNSM.CalcTalentDN3 + 1
                            temp = CustomLists.MapDetails[r][0][0]
                            N = save.PlayerDATABASE
                            if temp - N[str(cache.DNSM.CalcTalentDT1)].KillsLeft2Advance[r][0] >= 1000000000:
                                R = cache.DNSM
                                R.CalcTalentDN4 = cache.DNSM.CalcTalentDN4 + 1
            t = cache.DNSM.CalcTalentMAP
            t[110] = min(cache.DNSM.CalcTalentDN1, Talent(2, 110 = APOCALYPSE ZOW))
            t = cache.DNSM.CalcTalentMAP
            t[146] = min(cache.DNSM.CalcTalentDN2, Talent(2, 146 = APOCALYPSE CHOW))
            t = cache.DNSM.CalcTalentMAP
            t[209] = cache.DNSM.CalcTalentDN4
            t = cache.DNSM.CalcTalentMAP
            t["49_4"] = cache.DNSM.CalcTalentDN3
            cache.DNSM.CalcTalentDN1 = 0
            for r in range(8):
                t = cache.DNSM
                t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.RoyalG[0][r]
            t = cache.DNSM.CalcTalentMAP
            t[235] = round(cache.DNSM.CalcTalentDN1)
            t = cache.DNSM
            t.CalcTalentDL1 = FirebaseStorage.deepCopyList(save.Cards[1])
            for r in range(len(cache.DNSM.CalcTalentDL1)):
                if str(cache.DNSM.CalcTalentDL1[floor(r - cache.DNSM.CalcTalentDN1)]).startswith("Gem")
                    or str(cache.DNSM.CalcTalentDL1[floor(r - cache.DNSM.CalcTalentDN1)]).startswith("Cards"):
                    HxOverrides.remove(
                        cache.DNSM.CalcTalentDL1,
                        cache.DNSM.CalcTalentDL1[floor(r - cache.DNSM.CalcTalentDN1)]
                    )
                    t = cache.DNSM
                    t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
            t = cache.DNSM.CalcTalentMAP
            t[305] = len(cache.DNSM.CalcTalentDL1)
            cache.DNSM.CalcTalentDN1 = 0
            for r in range(len(save.Ninja[103])):
                t = cache.DNSM
                t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.Ninja[103][r]
            t = cache.DNSM.CalcTalentMAP
            t[430] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            for r in range(3):
                cache.DNSM.CalcTalentDN2 = r
                for index4 in range(len(save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)])):
                    if save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)][index4] > 0.5:
                        t = cache.DNSM
                        t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
            t = cache.DNSM.CalcTalentMAP
            t[470] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            for r in range(len(save.CauldronInfo[4])):
                if save.CauldronInfo[4][r] > 3:
                    t = cache.DNSM
                    t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
            t = cache.DNSM.CalcTalentMAP
            t[485] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            d = len(save.Summon[0])
            for r in range(d):
                t = cache.DNSM
                t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.Summon[0][r]
            t = cache.DNSM.CalcTalentMAP
            t[595] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentMAP[616] = 0
            cache.DNSM.CalcTalentMAP[620] = 0
            temp = save.PlayerDATABASE
            temp = keys(temp)
            o = len(temp)
            g = 0
            while g < o:
                d = temp[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass < 6
                    and save.PlayerDATABASE[str(d)].Lv0[0] > cache.DNSM.CalcTalentMAP[616]:
                    t = cache.DNSM.CalcTalentMAP
                    t[616] = save.PlayerDATABASE[str(d)].Lv0[0]
                if save.PlayerDATABASE[str(d)].Lv0[0] > cache.DNSM.CalcTalentMAP[620]:
                    R = cache.DNSM.CalcTalentMAP
                    R[620] = save.PlayerDATABASE[str(d)].Lv0[0]
            cache.DNSM.CalcTalentMAP[643] = -11
            t = cache.DNSM.CalcTalentMAP
            t[644] = save.Lv0[10] / 10
            cache.DNSM.CalcTalentMAP[645] = -11
            cache.DNSM.CalcTalentMAP[650] = 0
            for r in range(5):
                cache.DNSM.CalcTalentDN1 = r
                for index5 in range(len(CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)])):
                    if CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)][index5] in save.Cards[1]:
                        t = cache.DNSM.CalcTalentMAP
                        t[650] = cache.DNSM.CalcTalentMAP[650] + 1
            cache.DNSM.CalcTalentMAP[656] = 0
            if "Tutorial" not in getCurrentSceneName():
                for index6 in range(len(CustomLists.DreamChallenge)):
                    if save.WeeklyBoss["d_" + index6] == -1:
                        t = cache.DNSM.CalcTalentMAP
                        t[656] = cache.DNSM.CalcTalentMAP[656] + 1
            t = cache.DNSM
            i = new StringMap()
            t.BoxRewards = i
            d = len(CustomLists.PostOffUpgradeInfo)
            for r in range(d):
                cache.DNSM.CalcTalentDN3 = r
                for index7 in range(3):
                    t = cache.DNSM.BoxRewards
                    N = str(CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.CalcTalentDN3)][16
                      + index7])
                    i = PostOfficeINFO(
                        "BonusAmount",
                        cache.DNSM.CalcTalentDN3, str(index7)
                    )
                    R = cache.DNSM.BoxRewards
                    y = i + R[str(CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.CalcTalentDN3)][16
                      + index7])]
                    t[N] = y
            if e == -2:
                t = cache.DNSM
                i = new StringMap()
                t.AlchBubbles = i
                for r in range(4):
                    cache.DNSM.CalcTalentDN2 = r
                    for G in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        i = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][G][15])
                        save.DummyText = i
                        if (Companions(4 = Sheepie) == 1 or "ACTIVE" in save.DummyText and save.Number2Letter[floor(cache.DNSM.CalcTalentDN2)] + str(G) in save.CauldronBubbles[save.GetPlayersUsernames.indexOf(save.UserInfo[0])] or "ACTIVE" not in save.DummyText)
                            and save.CauldronInfo[floor(cache.DNSM.CalcTalentDN2)][G] > 0:
                            t = cache.DNSM.AlchBubbles
                            N = save.DummyText
                            y = CauldronStats(
                                "BubbleBonus",
                                cache.DNSM.CalcTalentDN2, G, 0
                            )
                            t[N] = y
                            if "MinEff" == save.DummyText:
                                R = cache.DNSM.AlchBubbles
                                b = save.DummyText
                                t = cache.DNSM.AlchBubbles
                                i = t[save.DummyText]
                                    * getLOG(PlayerHPmax())
                                R[b] = i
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
                                        t = save.DummyText
                                        b = cache.DNSM.AlchBubbles
                                        i = b[save.DummyText]
                                            * max(1, cache.DNSM.AlchBubbles.Gpassz)
                                        R[t] = i
                                    elif cache.DNSM.CalcTalentDN2 == 2
                                        and save.CharacterClass < 42
                                        and save.CharacterClass >= 30:
                                        R = cache.DNSM.AlchBubbles
                                        b = save.DummyText
                                        t = cache.DNSM.AlchBubbles
                                        G = save.DummyText
                                        R[b] = t[G] * max(1, cache.DNSM.AlchBubbles.Ppassz)
                                if cache.DNSM.CalcTalentDN2 == 3:
                                    b = cache.DNSM.AlchBubbles
                                    N = save.DummyText
                                    t = cache.DNSM.AlchBubbles
                                    i = t[save.DummyText]
                                    b[N] = i
                for r in range(4):
                    cache.DNSM.CalcTalentDN2 = r
                    for index8 in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        i = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][index8][15])
                        save.DummyText = i
                        if cache.DNSM.CalcTalentDN2 == 0:
                            if not (index8 != 0
                                and index8 != 2
                                and index8 != 4
                                and index8 != 7
                                and index8 != 14):
                                t = cache.DNSM.AlchBubbles
                                N = save.DummyText
                                R = cache.DNSM.AlchBubbles
                                y = R[save.DummyText]
                                    * max(1, cache.DNSM.AlchBubbles.MultiOr)
                                t[N] = y
                        elif cache.DNSM.CalcTalentDN2 == 1:
                            if not (index8 != 0
                                and index8 != 6
                                and index8 != 9
                                and index8 != 12
                                and index8 != 14):
                                t = cache.DNSM.AlchBubbles
                                N = save.DummyText
                                R = cache.DNSM.AlchBubbles
                                i = R[save.DummyText]
                                    * max(1, cache.DNSM.AlchBubbles.MultiGr)
                                t[N] = i
                        elif not (cache.DNSM.CalcTalentDN2 != 2
                            or index8 != 0
                            and index8 != 2
                            and index8 != 6
                            and index8 != 12
                            and index8 != 14):
                            A = cache.DNSM.AlchBubbles
                            t = save.DummyText
                            R = cache.DNSM.AlchBubbles
                            b = save.DummyText
                            A[t] = R[b] * max(1, cache.DNSM.AlchBubbles.MultiPu)
                cache.DNSM.CalcTalentDN2 = 0
                d = len(save.Meals[0])
                for r in range(d):
                    if save.Meals[0][r] >= 11:
                        t = cache.DNSM
                        t.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + 1
                t = cache.DNSM.AlchBubbles
                t.MealSpdz = pow(
                    cache.DNSM.AlchBubbles.MealSpdz,
                    cache.DNSM.CalcTalentDN2
                )
                t = cache.DNSM
                t.CalcTalentDN2 = floor(len(save.Cards[1]) / 100)
                for r in range(2):
                    t = cache.DNSM.AlchBubbles
                    N = "W" + round(2 * (1 + r))
                    t[N] = cache.DNSM.AlchBubbles["W" + round(2 * (1 + r))]
                        * cache.DNSM.CalcTalentDN2
                    R = cache.DNSM.AlchBubbles
                    b = "A" + round(2 * (1 + r))
                    R[b] = cache.DNSM.AlchBubbles["A" + round(2 * (1 + r))]
                        * cache.DNSM.CalcTalentDN2
                    t = cache.DNSM.AlchBubbles
                    N = "M" + round(2 * (1 + r))
                    t[N] = cache.DNSM.AlchBubbles["M" + round(2 * (1 + r))]
                        * cache.DNSM.CalcTalentDN2
                t = cache.DNSM
                t.CalcTalentDN2 = floor(max(0, (save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
                  - 5000) / 2000))
                t = cache.DNSM.AlchBubbles
                t.W8 = cache.DNSM.AlchBubbles.W8
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning("GrimoireUpgBonus", 17, 0)
                            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                        ) / 100
                    )
                t = cache.DNSM.AlchBubbles
                t.A9 = cache.DNSM.AlchBubbles.A9
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning("GrimoireUpgBonus", 17, 0)
                            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                        ) / 100
                    )
                t = cache.DNSM.AlchBubbles
                t.M9 = cache.DNSM.AlchBubbles.M9
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning("GrimoireUpgBonus", 17, 0)
                            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                        ) / 100
                    )
                t = cache.DNSM.AlchBubbles
                t.W10AllCharz = cache.DNSM.AlchBubbles.W10AllCharz
                    * cache.DNSM.CalcTalentDN2
                t = cache.DNSM.AlchBubbles
                t.A10AllCharz = cache.DNSM.AlchBubbles.A10AllCharz
                    * cache.DNSM.CalcTalentDN2
                t = cache.DNSM.AlchBubbles
                t.M10AllCharz = cache.DNSM.AlchBubbles.M10AllCharz
                    * cache.DNSM.CalcTalentDN2
                t = cache.DNSM
                t.CalcTalentDN2 = max(1, floor((save.Lv0[0] - 500) / 10))
                t = cache.DNSM.AlchBubbles
                t.W7 = cache.DNSM.AlchBubbles.W7
                    * cache.DNSM.CalcTalentDN2
                t = cache.DNSM.AlchBubbles
                t.A8 = cache.DNSM.AlchBubbles.A8
                    * cache.DNSM.CalcTalentDN2
                t = cache.DNSM.AlchBubbles
                t.M7 = cache.DNSM.AlchBubbles.M7
                    * cache.DNSM.CalcTalentDN2
                cache.DNSM.CalcTalentDN1 = 0
                cache.DNSM.CalcTalentDN2 = 0
                cache.DNSM.CalcTalentDN3 = 0
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    d = temp[g++]
                    if save.PlayerDATABASE[str(d)].CharacterClass >= 6:
                        if save.PlayerDATABASE[str(d)].CharacterClass < 18:
                            t = cache.DNSM
                            t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1
                              + save.PlayerDATABASE[str(d)].Lv0[0]
                        elif save.PlayerDATABASE[str(d)].CharacterClass < 30:
                            R = cache.DNSM
                            R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                              + save.PlayerDATABASE[str(d)].Lv0[0]
                        elif save.PlayerDATABASE[str(d)].CharacterClass < 42:
                            t = cache.DNSM
                            t.CalcTalentDN3 = cache.DNSM.CalcTalentDN3
                              + save.PlayerDATABASE[str(d)].Lv0[0]
                t = cache.DNSM.AlchBubbles
                t.W9AllCharz = cache.DNSM.AlchBubbles.W9AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN1
                        / (cache.DNSM.CalcTalentDN1 + 1000)
                    )
                t = cache.DNSM.AlchBubbles
                t.A7AllCharz = cache.DNSM.AlchBubbles.A7AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN2
                        / (cache.DNSM.CalcTalentDN2 + 1000)
                    )
                t = cache.DNSM.AlchBubbles
                t.M8AllCharz = cache.DNSM.AlchBubbles.M8AllCharz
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
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    d = temp[g++]
                    for index9 in range(13):
                        if save.PlayerDATABASE[str(d)].KillsLeft2Advance[251 + index9][0] < 1:
                            t = cache.DNSM
                            t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
                t = cache.DNSM.AlchBubbles
                t.Y6 = cache.DNSM.AlchBubbles.Y6
                    * cache.DNSM.CalcTalentDN1
                t = cache.DNSM
                i = new StringMap()
                t.AlchVials = i
                for r in range(len(CustomLists.AlchemyDescription[4])):
                    t = cache.DNSM.AlchVials
                    N = str(CustomLists.AlchemyDescription[4][r][11])
                    i = CauldronStats("VialBonus", 4, r, 0)
                    R = cache.DNSM.AlchVials
                    y = i + R[str(CustomLists.AlchemyDescription[4][r][11])]
                    t[N] = y
            if e == -3:
                t = cache.DNSM
                i = new StringMap()
                t.FamBonusQTYs = i
                temp = save.PlayerDATABASE
                temp = keys(temp)
                o = len(temp)
                g = 0
                while g < o:
                    d = temp[g++]
                    cache.DNSM.CalcTalentDT1 = d
                    if cache.DNSM.CalcTalentDT1 == save.UserInfo[0]:
                        t = cache.DNSM
                        t.CalcTalentDN1 = save.Lv0[0]
                        R = cache.DNSM
                        R.CalcTalentDL1 = ReturnClasses(save.CharacterClass)
                    else:
                        t = cache.DNSM
                        R = save.PlayerDATABASE
                        t.CalcTalentDN1 = R[str(cache.DNSM.CalcTalentDT1)].Lv0[0]
                        A = cache.DNSM
                        R = save.PlayerDATABASE
                        i = ReturnClasses(R[str(cache.DNSM.CalcTalentDT1)].CharacterClass)
                        A.CalcTalentDL1 = i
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
                                    t = str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                      + G))
                                    R[t] = cache.DNSM.CalcTalentDN3
                                        * (1 + Talent(1, 144 = THE FAMILY GUY) / 100)
                                if not ("24" != str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)] + G))
                                    and "44" != str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)] + G))):
                                    t = cache.DNSM.FamBonusQTYs
                                    b = str(round(2 * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                      + G))
                                    t[b] = cache.DNSM.CalcTalentDN3
                                        * (1 + getbonus2(1, 144, -1) / 100)
                                cache.DNSM.CalcTalentDL2 = []
                                cache.DNSM.CalcTalentDL2.push(cache.DNSM.CalcTalentDT1)
                                cache.DNSM.CalcTalentDL2.push(cache.DNSM.CalcTalentDN1)
                                t = cache.DNSM.FamBonusQTYs
                                G = round(
                                    2
                                    * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                ) + "list"
                                t[G] = cache.DNSM.CalcTalentDL2
            if e == -4:
                t = cache.DNSM
                t.CardBonusS = new StringMap()
                i = []
                t = cache.DNSM
                cache.DNSM.CardBonusSdl = i
                if null != save.Cards[2]
                    and null != save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]:
                    for r in range(10):
                        if "B" != save.Cards[2][r]:
                            t = cache.DNSM
                            R = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                            t.CardBonusSdl = R[str(save.Cards[2][r])]
                            if r == 0
                                and chipBonuses("card1") == 1
                                or r == 7
                                and chipBonuses("card2") == 1:
                                t = cache.DNSM.CardBonusS
                                b = str(cache.DNSM.CardBonusSdl[3])
                                i = 2
                                    * (1 + Thingies("LegendPTS_bonus", 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        "CardLv",
                                        str(save.Cards[2][r])
                                    )
                                    * cache.DNSM.CardBonusSdl[4]
                                R = cache.DNSM.CardBonusS
                                y = i + R[str(cache.DNSM.CardBonusSdl[3])]
                                t[b] = y
                            else:
                                A = cache.DNSM.CardBonusS
                                y = str(cache.DNSM.CardBonusSdl[3])
                                i = (1 + Thingies("LegendPTS_bonus", 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        "CardLv",
                                        str(save.Cards[2][r])
                                    )
                                    * cache.DNSM.CardBonusSdl[4]
                                R = cache.DNSM.CardBonusS
                                b = i + R[str(cache.DNSM.CardBonusSdl[3])]
                                A[y] = b
                    t = cache.DNSM
                    i = FirebaseStorage.deepCopyMap(cache.DNSM.CardBonusS)
                    t.CardBonusS_old = i
                    if RiftStuff("RiftSkillBonus,0", 2) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[24])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[25])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[33])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[34])] = 0
                    if RiftStuff("RiftSkillBonus,2", 2) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[27])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[28])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[36])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[37])] = 0
                    if RiftStuff("RiftSkillBonus,3", 2) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[30])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[31])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[39])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[45])] = 0
                    if RiftStuff("RiftSkillBonus,5", 2) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[32])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[40])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[41])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[75])] = 0
                    if RiftStuff("RiftSkillBonus,6", 2) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[53])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[57])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[58])] = 0
                    if RiftStuff("RiftSkillBonus,8", 2) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[54])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[55])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[52])] = 0
                    if RiftStuff("RiftSkillBonus,18", 2) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[97])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[98])] = 0
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[99])] = 0
                    if Summoning("VaultUpgBonus", 44, 0) > 0.1:
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[12])] = 0
                    temp = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                    temp = keys(temp)
                    o = len(temp)
                    g = 0
                    while g < o:
                        d = temp[g++]
                        t = cache.DNSM
                        i = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45][str(d)]
                        t.CardBonusSdl = i
                        if "Mining" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,0", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            N = str(cache.DNSM.CardBonusSdl[3])
                            y = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            t = cache.DNSM.CardBonusS
                            i = y + t[str(cache.DNSM.CardBonusSdl[3])]
                            R[N] = i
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
                            t = str(cache.DNSM.CardBonusSdl[3])
                            i = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            N = cache.DNSM.CardBonusS
                            G = i + N[str(cache.DNSM.CardBonusSdl[3])]
                            R[t] = G
                        elif "Catching" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,5", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            G = str(cache.DNSM.CardBonusSdl[3])
                            i = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            b = cache.DNSM.CardBonusS
                            b = i + b[str(cache.DNSM.CardBonusSdl[3])]
                            R[G] = b
                        elif ("Trapping" in str(cache.DNSM.CardBonusSdl[3]) or "+{%_Shiny_Critter_Chance" == cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,6", 2) > 0.1:
                            R = cache.DNSM.CardBonusS
                            G = str(cache.DNSM.CardBonusSdl[3])
                            s = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            t = cache.DNSM.CardBonusS
                            s += t[str(cache.DNSM.CardBonusSdl[3])]
                            R[G] = s
                        elif ("+{%_Charge_Rate" == cache.DNSM.CardBonusSdl[3] or "+{_Starting_Pts_in_Worship" == cache.DNSM.CardBonusSdl[3] or "+{%_Max_Charge" == cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,8", 2) > 0.1:
                            b = cache.DNSM.CardBonusS
                            G = str(cache.DNSM.CardBonusSdl[3])
                            s = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            t = cache.DNSM.CardBonusS
                            s += t[str(cache.DNSM.CardBonusSdl[3])]
                            b[G] = s
                        elif "Spelunking" in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff("RiftSkillBonus,18", 2) > 0.1:
                            s = cache.DNSM.CardBonusS
                            R = str(cache.DNSM.CardBonusSdl[3])
                            d = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            r = cache.DNSM.CardBonusS
                            d += r[str(cache.DNSM.CardBonusSdl[3])]
                            s[R] = d
                        elif "+{%_Card_Drop_Chance" == cache.DNSM.CardBonusSdl[3]
                            and Summoning("VaultUpgBonus", 44, 0) > 0.1:
                            s = cache.DNSM.CardBonusS
                            r = str(cache.DNSM.CardBonusSdl[3])
                            d = RunCodeOfTypeXforThingY("CardLv", str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            R = cache.DNSM.CardBonusS
                            d += R[str(cache.DNSM.CardBonusSdl[3])]
                            s[r] = d
            if e == -6:
                t = cache.DNSM
                i = new StringMap()
                t.MealBonusesS = i
                for index11 in range(74): # walks save.Ribbon[28..101]
                    MealINFO_entry = str(CustomLists.MealINFO[index11][5])
                    if "PxLine" == CustomLists.MealINFO[index11][5]:
                        t = cache.DNSM.MealBonusesS
                        N = MealINFO_entry
                        i = save.Meals[0][index11]
                            * CustomLists.MealINFO[index11][2]
                        R = cache.DNSM.MealBonusesS
                        y = i + R[MealINFO_entry]
                        t[N] = y
                    else:
                        t = cache.DNSM.MealBonusesS
                        N = MealINFO_entry
                        i = Summoning2("BonusMultiCook", index11, 0)
                            * CookingR("CookingMealBonusMultioo", 0, 0)
                            * Summoning(
                                "RibbonBonus",
                                save.Ribbon[round(28 + index11)], 0
                            )
                            * save.Meals[0][index11]
                            * CustomLists.MealINFO[index11][2]
                        R = cache.DNSM.MealBonusesS
                        b = i + R[MealINFO_entry]
                        t[N] = b
            if e == -7:
                t = cache.DNSM
                t.LabMFbonuses = new StringMap()
                t = cache.DNSM.LabMFbonuses
                i = MainframeBonus(100)
                t[100] = i
                for r in range(len(CustomLists.JewelDesc)):
                    t = cache.DNSM.LabMFbonuses
                    t[str((100 + r))] = MainframeBonus(100 + r)
                d = len(CustomLists.LabMainBonus)
                for r in range(d):
                    t = cache.DNSM.LabMFbonuses
                    t[str(r)] = MainframeBonus(r)
                cache.DNSM.LabMFbonuses.YES = 1
                if cache.DNSM.LabMFbonuses[114] > 0:
                    cache.DNSM.CalcTalentDN2 = 0
                    for index12 in range(10):
                        cache.DNSM.CalcTalentDN1 = index12
                        if save.Cooking[index12][0] == 0:
                            break
                        t = cache.DNSM
                        t.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                          + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][6]
                        R = cache.DNSM
                        R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                          + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][7]
                        t = cache.DNSM
                        t.CalcTalentDN2 = cache.DNSM.CalcTalentDN2
                          + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][8]
                    t = cache.DNSM.LabMFbonuses
                    t[114] = cache.DNSM.LabMFbonuses[114]
                        * floor((cache.DNSM.CalcTalentDN2 + 0.5) / 25)
                if cache.DNSM.LabMFbonuses[9] > 0:
                    i = CustomLists.MapAFKtarget.indexOf("mushG")
                    save.DummyNumber3 = i
                    save.DummyNumber4 = 0
                    if save.DummyNumber3 >= 0:
                        save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                          - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        temp = save.PlayerDATABASE
                        temp = keys(temp)
                        o = len(temp)
                        g = 0
                        while g < o:
                            d = temp[g++]
                            if save.UserInfo[0] != d:
                                R = Engine.engine
                                save.DummyNumber4 += (
                                    CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                                    - save.PlayerDATABASE[str(d)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                                )
                    if save.DummyNumber4 / 1000000 < 100000000:
                        t = cache.DNSM.LabMFbonuses
                        i = cache.DNSM.LabMFbonuses[9]
                            * floor(save.DummyNumber4 / 1000000)
                    else:
                        t = cache.DNSM.LabMFbonuses
                        i = cache.DNSM.LabMFbonuses[9]
                            * (save.DummyNumber4 / 1000000)
                    t[9] = i
                cache.DNSM.LabMFbonuses.GrStk = 0
                if cache.DNSM.LabMFbonuses[11] > 0:
                    t = cache.DNSM.LabMFbonuses
                    t.GrStk = len(save.GreenStacks)
                t = cache.DNSM.LabMFbonuses
                t[11] = cache.DNSM.LabMFbonuses[11]
                    * len(save.GreenStacks)
            if e == -9:
                t = cache.DNSM
                t.InitArtiBonz = Sailing("ArtifactBonus", -1, 0)
                t = cache.DNSM
                t.random39 = TalentEnh(-1)
                t = cache.DNSM
                t.random39 = RiftStuff("skillLvRanks", 0)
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
            t = save.MonsterDefinitionsGET
            if b >= 2.25 * t[save.AFKtarget].Defence:
                for index13 in range(6): # walks save.Refinery[3..8]
                    t = cache.DNSM
                    t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1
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
                    t = cache.DNSM
                    t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + Talent(
                        1, 493 = SHARING SOME SMARTS
                    )
                elif save.CauldronJobs[1][index14] + 1 == save.CauldronJobs[1][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] + 1:
                    R = cache.DNSM
                    y = cache.DNSM.CalcTalentDN1
                    i = str(CustomLists.TalentDescriptions[493][1][2])
                    b = CustomLists.TalentDescriptions[493][1][0]
                    A = CustomLists.TalentDescriptions[493][1][1]
                    t = save.PlayerDATABASE
                    i = y + ArbitraryCode5Inputs(
                        i, b, A,
                        t[str(save.GetPlayersUsernames[index14])].SkillLevels[493], 0, 0
                    )
                    R.CalcTalentDN1 = i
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
                t = cache.DNSM.CalcTalentMAP
                t[643] = RunCodeOfTypeXforThingY("OverkillStuffs", "2")
            elif e == 645 and cache.DNSM.CalcTalentMAP[str(e)] == -11:
                cache.DNSM.CalcTalentDN1 = 0
                b = floor(PlayerAccTot())
                t = save.MonsterDefinitionsGET
                if b > 1.5 * t[save.AFKtarget].Defence:
                    t = cache.DNSM
                    i = PlayerAccTot()
                    R = save.MonsterDefinitionsGET
                    y = getLOG(i - 1.5 * R[save.AFKtarget].Defence)
                    t.CalcTalentDN1 = y
                t = cache.DNSM.CalcTalentMAP
                t[645] = cache.DNSM.CalcTalentDN1
            return Talent(1, e)
                * cache.DNSM.CalcTalentMAP[str(e)]
        elif e == 650:
            return Talent(1, 650 = RANDO EVENT LOOTY)
                * cache.DNSM.CalcTalentMAP[650]
        else:
            return 1
    return 1
t = cache.DNSM
if cache.DNSM.ItemzzSellPricesz is not set:
    t = CustomLists
    if "ItemToCraftNAME" not in t:
        t = CustomLists
        t.ItemToCraftNAME = CustomLists.ItemToCraftNAME()
    t = CustomLists
    if "ItemToCraftCostTYPE" not in t:
        t = CustomLists
        t.ItemToCraftCostTYPE = CustomLists.ItemToCraftCostTYPE()
    if len(save.ItemDefinitionsGET) == 0:
        save.ItemDefinitionsGET = FirebaseStorage.deepCopyMap(ItemDefinitions.get())
        R = Engine.engine
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions2.get())
        temp = save.DummyMap
        temp = keys(temp)
        o = len(temp)
        g = 0
        while g < o:
            d = temp[g++]
            t = save.ItemDefinitionsGET
            t[str(d)] = save.DummyMap[str(d)]
        save.DummyMap = new StringMap()
        R = Engine.engine
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
        temp = save.DummyMap
        temp = keys(temp)
        o = len(temp)
        g = 0
        while g < o:
            d = temp[g++]
            t = save.ItemDefinitionsGET
            t[str(d)] = save.DummyMap[str(d)]
        save.DummyMap = new StringMap()
        ActionBlock("InitItemDefinitions", "no", 0, 0)
    if Language() >= 0:
        t = CustomLists
        t.ItemNamesLANG = LanguageLists2.ItemNamesLANG()
        temp = save.ItemDefinitionsGET
        temp = keys(temp)
        o = len(temp)
        g = 0
        while g < o:
            d = temp[g++]
            t = cache.DNSM
            t.ItemLangNameDN = CustomLists.ItemNamesLANG[0].indexOf(save.ItemDefinitionsGET[str(d)].displayName)
            if cache.DNSM.ItemLangNameDN >= 0:
                R = save.ItemDefinitionsGET[str(d)]
                R.displayName = CustomLists.ItemNamesLANG[floor(Language()
                  + 1)][floor(cache.DNSM.ItemLangNameDN)]
    t = cache.DNSM
    t.ItemzzSellPricesz = new StringMap()
    for index15 in range(len(CustomLists.ItemToCraftNAME)):
        cache.DNSM.CalcTalentDN1 = index15
        for index16 in range(len(CustomLists.ItemToCraftNAME[floor(cache.DNSM.CalcTalentDN1)])):
            cache.DNSM.CalcTalentDN2 = index16
            cache.DNSM.CalcTalentDN3 = 0
            t = cache.DNSM
            t.CalcTalentDL1 = CustomLists.ItemToCraftCostTYPE[floor(cache.DNSM.CalcTalentDN1)][floor(cache.DNSM.CalcTalentDN2)]
            for index17 in range(len(cache.DNSM.CalcTalentDL1)):
                R = cache.DNSM
                R.CalcTalentDN3 = cache.DNSM.CalcTalentDN3 + RunCodeOfTypeXforThingY(
                    "SellPrice",
                    str(cache.DNSM.CalcTalentDL1[index17][0])
                )
                    * cache.DNSM.CalcTalentDL1[index17][1]
            t = cache.DNSM.ItemzzSellPricesz
            N = str(CustomLists.ItemToCraftNAME[floor(cache.DNSM.CalcTalentDN1)][floor(cache.DNSM.CalcTalentDN2)])
            t[N] = cache.DNSM.CalcTalentDN3
return 1
```

**Uses:** `ActionBlock`, `ArbitraryCode5Inputs`, `CauldronStats`, `Companions`, `CookingR`, `FamilyBonsuesREAL`, `GetSetBonus`, `Language`, `MainframeBonus`, `MenagerieStuff`, `PlayerAccTot`, `PlayerHPmax`, `PlayerMPmax`, `PostOfficeINFO`, `ReturnClasses`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Summoning`, `Summoning2`, `Talent`, `TalentEnh`, `Thingies`, `chipBonuses`, `getLOG`, `getbonus2`, `indexOf`, `push`  
**Reads:** `AFKtarget`, `Cards`, `CauldronBubbles`, `CauldronInfo`, `CauldronJobs`, `CharacterClass`, `Cooking`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyMap`, `DummyNumber3`, `DummyNumber4`, `DummyText`, `GetPlayersUsernames`, `GreenStacks`, `ItemDefinitionsGET`, `KillsLeft2Advance`, `Lv0`, `Meals`, `MonsterDefinitionsGET`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `Refinery`, `Ribbon`, `RoyalG`, `StampLevelMAX`, `Summon`, `UserInfo`, `WeeklyBoss`  

**Engine residue:** `engine-behavior`, `index-search`, `post-increment`, `uncounted-loop`
