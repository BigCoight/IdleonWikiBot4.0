# TalentCalc

1.26 → 1.27. *1 changed.*

### `TalentCalc`

- **Retuned** `t.TotStatMAP  ->  i.TotStatMAP`
- **Retuned** `t.TotalStatsETCmap  ->  i.TotalStatsETCmap`
- **Retuned** `t.AlchBubbles  ->  i.AlchBubbles, in 2 places`
- **Retuned** `t.AlchVials  ->  i.AlchVials, in 2 places`
- **Retuned** `t.BoxRewards  ->  i.BoxRewards, in 2 places`
- **Retuned** `t.FamBonusQTYs  ->  i.FamBonusQTYs, in 2 places`
- **Retuned** `t.CardBonusS  ->  i.CardBonusS, in 2 places`
- **Retuned** `t.MealBonusesS  ->  i.MealBonusesS, in 2 places`
- **Retuned** `t.LabMFbonuses  ->  i.LabMFbonuses, in 2 places`
- **Retuned** `t.StampBonuses_Map_Of_Val  ->  i.StampBonuses_Map_Of_Val`
- **Retuned** `t.CalcTalentMAP  ->  i.CalcTalentMAP, in 2 places`
- **Retuned** `r  ->  temp, in 68 places`
- **Retuned** `t.CalcTalentDN1  ->  i.CalcTalentDN1, in 17 places`
- **Retuned** `temp  ->  o, in 69 places`
- **Added** `MapDetails_entry = CustomLists.MapDetails[temp][0][0]`
- **Retuned** `CustomLists.MapDetails[r][0][0]  ->  MapDetails_entry, in 4 places`
- **Retuned** `t.CalcTalentDL1  ->  i.CalcTalentDL1, in 2 places`
- **Retuned** `t.CalcTalentDN2  ->  i.CalcTalentDN2, in 6 places`
- **Retuned** `t.MealSpdz  ->  i.MealSpdz`
- **Retuned** `t.W8  ->  i.W8`
- **Retuned** `t.A9  ->  i.A9`
- **Retuned** `t.M9  ->  i.M9`
- **Retuned** `t.W10AllCharz  ->  i.W10AllCharz`
- **Retuned** `t.A10AllCharz  ->  i.A10AllCharz`
- **Retuned** `t.M10AllCharz  ->  i.M10AllCharz`
- **Retuned** `t.W7  ->  i.W7`
- **Retuned** `t.A8  ->  i.A8`
- **Retuned** `t.M7  ->  i.M7`
- **Retuned** `t.CalcTalentDN3  ->  i.CalcTalentDN3`
- **Retuned** `t.W9AllCharz  ->  i.W9AllCharz`
- **Retuned** `t.A7AllCharz  ->  i.A7AllCharz`
- **Retuned** `t.M8AllCharz  ->  i.M8AllCharz`
- **Retuned** `t.Y6  ->  i.Y6`
- **Retuned** `t.CardBonusSdl  ->  i.CardBonusSdl, in 2 places`
- **Retuned** `t.CardBonusS_old  ->  i.CardBonusS_old`
- **Retuned** `t.GrStk  ->  i.GrStk`
- **Retuned** `t.InitArtiBonz  ->  i.InitArtiBonz`
- **Retuned** `t.random39  ->  i.random39, in 2 places`
- **Retuned** `t.ItemToCraftNAME  ->  i.ItemToCraftNAME`
- **Retuned** `t.ItemToCraftCostTYPE  ->  i.ItemToCraftCostTYPE`
- **Retuned** `t.ItemNamesLANG  ->  i.ItemNamesLANG`
- **Retuned** `t.ItemLangNameDN  ->  i.ItemLangNameDN`
- **Retuned** `t.ItemzzSellPricesz  ->  i.ItemzzSellPricesz`

<details><summary>the whole rule</summary>

<pre>
i = cache.DNSM
if cache.DNSM.TotStatMAP is not set:
    i = cache.DNSM
    <i>i.TotStatMAP</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.TotalStatsETCmap is not set:
    i = cache.DNSM
    <i>i.TotalStatsETCmap</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.AlchBubbles is not set:
    i = cache.DNSM
    <i>i.AlchBubbles</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.AlchVials is not set:
    i = cache.DNSM
    <i>i.AlchVials</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.BoxRewards is not set:
    i = cache.DNSM
    <i>i.BoxRewards</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.FamBonusQTYs is not set:
    i = cache.DNSM
    <i>i.FamBonusQTYs</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.CardBonusS is not set:
    i = cache.DNSM
    <i>i.CardBonusS</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.MealBonusesS is not set:
    i = cache.DNSM
    <i>i.MealBonusesS</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.LabMFbonuses is not set:
    i = cache.DNSM
    <i>i.LabMFbonuses</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.StampBonuses_Map_Of_Val is not set:
    i = cache.DNSM
    <i>i.StampBonuses_Map_Of_Val</i> = new StringMap()
i = cache.DNSM
if cache.DNSM.CalcTalentMAP is not set:
    i = cache.DNSM
    <i>i.CalcTalentMAP</i> = new StringMap()
    cache.DNSM.CalcTalentDLz = []
    s = []
    i = cache.DNSM
… 11 unchanged lines
    if getCurrentSceneName().indexOf(&quot;utorial&quot;) != 1:
        if e &lt;= 0:
            i = cache.DNSM
            <i>i.CalcTalentMAP</i> = new StringMap()
            cache.DNSM.CalcTalentMAP.arena = 0
            for <i>temp</i> in range(16):
                if not (save.OptionsListAccount[89] &gt;= CustomLists.RANDOlist[53][<i>temp</i>]):
                    break
                cache.DNSM.CalcTalentMAP.arena = <i>temp</i> + 1
            cache.DNSM.CalcTalentMAP.arenaCruc = 0
            if MenagerieStuff(&quot;UnlockOwned&quot;, 8, 0) == 1:
                for index in range(16):
                    if save.OptionsListAccount[628] &lt; CustomLists.RANDOlist[115][index]:
                        break
                    cache.DNSM.CalcTalentMAP.arenaCruc = index + 1
            cache.DNSM.CalcTalentDN1 = 1000
            r = 0
            while r &lt; 9:
                <b>temp =</b> r<s>= s</s>
                r += 1
                if (not (<i>temp</i> &gt; 8) or save.KillsLeft2Advance[100][0] &lt; 1)
                    and save.Lv0[<i>temp</i> + 1] &lt; cache.DNSM.CalcTalentDN1:
                    i = cache.DNSM
                    <i>i.CalcTalentDN1</i> = save.Lv0[<i>temp</i> + 1]
            i = cache.DNSM.CalcTalentMAP
            i[31] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
… 7 unchanged lines
                cache.DNSM.CalcTalentDLz.push(0)
                cache.DNSM.CalcTalentDL2z.push(0)
            cache.DNSM.CalcTalentDT1 = &quot;No&quot;
            <i>o</i> = save.PlayerDATABASE
            <i>o</i> = keys(<i>o</i>)
            <i>u</i> = len(<i>o</i>)
            g = 0
            while g &lt; u:
                d = <i>o</i>[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass &gt;= 3
                    and save.PlayerDATABASE[str(d)].CharacterClass &lt; 6:
                    cache.DNSM.CalcTalentDT1 = d
            if &quot;No&quot; != cache.DNSM.CalcTalentDT1
                and cache.DNSM.CalcTalentDT1 != save.UserInfo[0]:
                for index2 in range(9): # walks save.Lv0[1..9]
                    b = save.Lv0[index2 + 1]
                    i = save.PlayerDATABASE
                    if b &lt; i[str(cache.DNSM.CalcTalentDT1)].Lv0[index2 + 1]:
                        <i>o</i> = cache.DNSM.CalcTalentDLz
                        u = str(CustomLists.TalentDescriptions[42][1][2])
                        g = CustomLists.TalentDescriptions[42][1][0]
                        d = CustomLists.TalentDescriptions[42][1][1]
                        R = save.PlayerDATABASE
                        <i>o</i>[index2] = ArbitraryCode5Inputs(<i>u</i>, g, d, R[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0)
                        <i>o</i> = cache.DNSM.CalcTalentDL2z
                        u = str(CustomLists.TalentDescriptions[43][1][2])
                        g = CustomLists.TalentDescriptions[43][1][0]
                        d = CustomLists.TalentDescriptions[43][1][1]
                        i = save.PlayerDATABASE
                        <i>o</i>[index2] = ArbitraryCode5Inputs(<i>u</i>, g, d, <i>i</i>[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0)
            elif cache.DNSM.CalcTalentDT1 == save.UserInfo[0]
                and save.CharacterClass &gt;= 3
                and save.CharacterClass &lt; 6:
                for index3 in range(9):
                    if TalentEnh(42 = LEFT HAND OF LEARNING) == 1:
                        b = cache.DNSM.CalcTalentDLz
                        <i>o</i> = str(CustomLists.TalentDescriptions[42][1][2])
                        u = CustomLists.TalentDescriptions[42][1][0]
                        g = CustomLists.TalentDescriptions[42][1][1]
                        i = save.PlayerDATABASE
                        b[index3] = 2
                            * ArbitraryCode5Inputs(
                                <i>o</i>, <i>u</i>, g,
                                i[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0
                            )
                    if TalentEnh(43 = RIGHT HAND OF ACTION) == 1:
                        d = cache.DNSM.CalcTalentDL2z
                        <i>o</i> = str(CustomLists.TalentDescriptions[43][1][2])
                        u = CustomLists.TalentDescriptions[43][1][0]
                        g = CustomLists.TalentDescriptions[43][1][1]
                        R = save.PlayerDATABASE
                        d[index3] = 2
                            * ArbitraryCode5Inputs(
                                <i>o</i>, <i>u</i>, g,
                                R[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0
                            )
            i = cache.DNSM.CalcTalentMAP
            i[42] = cache.DNSM.CalcTalentDLz
            i = cache.DNSM.CalcTalentMAP
            i[43] = cache.DNSM.CalcTalentDL2z
            cache.DNSM.CalcTalentDN1 = 0
            <i>o</i> = save.PlayerDATABASE
            <i>o</i> = keys(<i>o</i>)
            <i>u</i> = len(<i>o</i>)
            g = 0
            while g &lt; u:
                d = <i>o</i>[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass &lt; 6
                    and save.PlayerDATABASE[str(d)].Lv0[7] + save.PlayerDATABASE[str(d)].Lv0[9] &gt; cache.DNSM.CalcTalentDN1:
                    i = cache.DNSM
                    <i>i.CalcTalentDN1</i> = save.PlayerDATABASE[str(d)].Lv0[7] + save.PlayerDATABASE[str(d)].Lv0[9]
            i = cache.DNSM.CalcTalentMAP
            i[57] = max(0, cache.DNSM.CalcTalentDN1 - 100)
            cache.DNSM.CalcTalentDN1 = 0
            d = len(save.Meals[0])
            for <i>temp</i> in range(d):
                i = cache.DNSM
                <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + save.Meals[0][<i>temp</i>]
            i = cache.DNSM.CalcTalentMAP
            i[59] = max(0, cache.DNSM.CalcTalentDN1)
            cache.DNSM.CalcTalentDN1 = 0
            cache.DNSM.CalcTalentDN2 = 0
            cache.DNSM.CalcTalentDN3 = 0
            cache.DNSM.CalcTalentDN4 = 0
            cache.DNSM.CalcTalentDT1 = &quot;No&quot;
            <i>o</i> = save.PlayerDATABASE
            <i>o</i> = keys(<i>o</i>)
            <i>u</i> = len(<i>o</i>)
            g = 0
            while g &lt; u:
                d = <i>o</i>[g++]
                if ReturnClasses(save.PlayerDATABASE[str(d)].CharacterClass)[3] == 10
                    and (&quot;No&quot; == cache.DNSM.CalcTalentDT1 or save.GetPlayersUsernames.indexOf(d) &gt; save.GetPlayersUsernames.indexOf(cache.DNSM.CalcTalentDT1)):
                    cache.DNSM.CalcTalentDT1 = d
            for <i>temp</i> in range(len(CustomLists.MapAFKtarget)):
                <b>MapDetails_entry = CustomLists.MapDetails[temp][0][0]</b>
                i = save.MonsterDefinitionsGET
                N = str(CustomLists.MapAFKtarget[<i>temp</i>])
                if N in save.MonsterDefinitionsGET:
                    if not (<i>temp</i> &lt; len(save.KillsLeft2Advance)):
                        break
                    R = save.MonsterDefinitionsGET
                    b = str(CustomLists.MapAFKtarget[<i>temp</i>])
                    if &quot;FIGHTING&quot; == R[b].AFKtype:
                        if <i>MapDetails_entry</i> - save.KillsLeft2Advance[<i>temp</i>][0] &gt;= 100000:
                            i = cache.DNSM
                            <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + 1
                        if <i>MapDetails_entry</i> - save.KillsLeft2Advance[<i>temp</i>][0] &gt;= 1000000:
                            R = cache.DNSM
                            R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + 1
                        if &quot;No&quot; != cache.DNSM.CalcTalentDT1:
                            b = <i>MapDetails_entry</i>
                            A = save.PlayerDATABASE
                            if b - A[str(cache.DNSM.CalcTalentDT1)].KillsLeft2Advance[<i>temp</i>][0] &gt;= 100000000:
                                R = cache.DNSM
                                R.CalcTalentDN3 = cache.DNSM.CalcTalentDN3 + 1
                            <i>o</i> = <i>MapDetails_entry</i>
                            N = save.PlayerDATABASE
                            if <i>o</i> - N[str(cache.DNSM.CalcTalentDT1)].KillsLeft2Advance[<i>temp</i>][0] &gt;= 1000000000:
                                R = cache.DNSM
                                R.CalcTalentDN4 = cache.DNSM.CalcTalentDN4 + 1
            i = cache.DNSM.CalcTalentMAP
… 5 unchanged lines
            i = cache.DNSM.CalcTalentMAP
            i[&quot;49_4&quot;] = cache.DNSM.CalcTalentDN3
            cache.DNSM.CalcTalentDN1 = 0
            for <i>temp</i> in range(8):
                i = cache.DNSM
                <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + save.RoyalG[0][<i>temp</i>]
            i = cache.DNSM.CalcTalentMAP
            i[235] = round(cache.DNSM.CalcTalentDN1)
            i = cache.DNSM
            <i>i.CalcTalentDL1</i> = FirebaseStorage.deepCopyList(save.Cards[1])
            for <i>temp</i> in range(len(cache.DNSM.CalcTalentDL1)):
                if str(cache.DNSM.CalcTalentDL1[floor(<i>temp</i> - cache.DNSM.CalcTalentDN1)]).startswith(&quot;Gem&quot;)
                    or str(cache.DNSM.CalcTalentDL1[floor(<i>temp</i> - cache.DNSM.CalcTalentDN1)]).startswith(&quot;Cards&quot;):
                    HxOverrides.remove(
                        cache.DNSM.CalcTalentDL1,
                        cache.DNSM.CalcTalentDL1[floor(<i>temp</i> - cache.DNSM.CalcTalentDN1)]
                    )
                    i = cache.DNSM
                    <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + 1
            i = cache.DNSM.CalcTalentMAP
            i[305] = len(cache.DNSM.CalcTalentDL1)
            cache.DNSM.CalcTalentDN1 = 0
            for <i>temp</i> in range(len(save.Ninja[103])):
                i = cache.DNSM
                <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + save.Ninja[103][<i>temp</i>]
            i = cache.DNSM.CalcTalentMAP
            i[430] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            for <i>temp</i> in range(3):
                cache.DNSM.CalcTalentDN2 = <i>temp</i>
                for index4 in range(len(save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)])):
                    if save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)][index4] &gt; 0.5:
                        i = cache.DNSM
                        <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + 1
            i = cache.DNSM.CalcTalentMAP
            i[470] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            for <i>temp</i> in range(len(save.CauldronInfo[4])):
                if save.CauldronInfo[4][<i>temp</i>] &gt; 3:
                    i = cache.DNSM
                    <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + 1
            i = cache.DNSM.CalcTalentMAP
            i[485] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentDN1 = 0
            d = len(save.Summon[0])
            for <i>temp</i> in range(d):
                i = cache.DNSM
                <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + save.Summon[0][<i>temp</i>]
            i = cache.DNSM.CalcTalentMAP
            i[595] = cache.DNSM.CalcTalentDN1
            cache.DNSM.CalcTalentMAP[616] = 0
            cache.DNSM.CalcTalentMAP[620] = 0
            <i>o</i> = save.PlayerDATABASE
            <i>o</i> = keys(<i>o</i>)
            <i>u</i> = len(<i>o</i>)
            g = 0
            while g &lt; u:
                d = <i>o</i>[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass &lt; 6
                    and save.PlayerDATABASE[str(d)].Lv0[0] &gt; cache.DNSM.CalcTalentMAP[616]:
                    i = cache.DNSM.CalcTalentMAP
… 6 unchanged lines
            i[644] = save.Lv0[10] / 10
            cache.DNSM.CalcTalentMAP[645] = -11
            cache.DNSM.CalcTalentMAP[650] = 0
            for <i>temp</i> in range(5):
                cache.DNSM.CalcTalentDN1 = <i>temp</i>
                for index5 in range(len(CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)])):
                    if CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)][index5] in save.Cards[1]:
                        i = cache.DNSM.CalcTalentMAP
… 6 unchanged lines
                        i[656] = cache.DNSM.CalcTalentMAP[656] + 1
            i = cache.DNSM
            s = new StringMap()
            <i>i.BoxRewards</i> = <i>s</i>
            d = len(CustomLists.PostOffUpgradeInfo)
            for <i>temp</i> in range(d):
                cache.DNSM.CalcTalentDN3 = <i>temp</i>
                for index7 in range(3):
                    i = cache.DNSM.BoxRewards
                    N = str(CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.CalcTalentDN3)][16 + index7])
… 7 unchanged lines
            if e == -2:
                i = cache.DNSM
                s = new StringMap()
                <i>i.AlchBubbles</i> = <i>s</i>
                for <i>temp</i> in range(4):
                    cache.DNSM.CalcTalentDN2 = <i>temp</i>
                    for G in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        s = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][G][15])
                        save.DummyText = s
… 58 unchanged lines
                                    i = cache.DNSM.AlchBubbles
                                    s = i[save.DummyText]
                                    b[N] = s
                for <i>temp</i> in range(4):
                    cache.DNSM.CalcTalentDN2 = <i>temp</i>
                    for index8 in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        s = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][index8][15])
                        save.DummyText = s
… 34 unchanged lines
                            A[i] = R[b] * max(1, cache.DNSM.AlchBubbles.MultiPu)
                cache.DNSM.CalcTalentDN2 = 0
                d = len(save.Meals[0])
                for <i>temp</i> in range(d):
                    if save.Meals[0][<i>temp</i>] &gt;= 11:
                        i = cache.DNSM
                        <i>i.CalcTalentDN2</i> = cache.DNSM.CalcTalentDN2 + 1
                i = cache.DNSM.AlchBubbles
                <i>i.MealSpdz</i> = pow(
                    cache.DNSM.AlchBubbles.MealSpdz,
                    cache.DNSM.CalcTalentDN2
                )
                i = cache.DNSM
                <i>i.CalcTalentDN2</i> = floor(len(save.Cards[1]) / 100)
                for <i>temp</i> in range(2):
                    i = cache.DNSM.AlchBubbles
                    N = &quot;W&quot; + round(2 * (1 + <i>temp</i>))
                    <i>i</i>[N] = cache.DNSM.AlchBubbles[&quot;W&quot; + round(2 * (1 + <i>temp</i>))]
                        * cache.DNSM.CalcTalentDN2
                    R = cache.DNSM.AlchBubbles
                    b = &quot;A&quot; + round(2 * (1 + <i>temp</i>))
                    R[b] = cache.DNSM.AlchBubbles[&quot;A&quot; + round(2 * (1 + <i>temp</i>))]
                        * cache.DNSM.CalcTalentDN2
                    i = cache.DNSM.AlchBubbles
                    N = &quot;M&quot; + round(2 * (1 + <i>temp</i>))
                    <i>i</i>[N] = cache.DNSM.AlchBubbles[&quot;M&quot; + round(2 * (1 + <i>temp</i>))]
                        * cache.DNSM.CalcTalentDN2
                i = cache.DNSM
                <i>i.CalcTalentDN2</i> = floor(max(0, (save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] - 5000) / 2000))
                i = cache.DNSM.AlchBubbles
                <i>i.W8</i> = cache.DNSM.AlchBubbles.W8
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning(&quot;GrimoireUpgBonus&quot;, 17, 0)
                            + GetSetBonus(&quot;TROLL_SET&quot;, &quot;Bonus&quot;, 0, 0)
                        ) / 100
                    )
                i = cache.DNSM.AlchBubbles
                <i>i.A9</i> = cache.DNSM.AlchBubbles.A9
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning(&quot;GrimoireUpgBonus&quot;, 17, 0)
                            + GetSetBonus(&quot;TROLL_SET&quot;, &quot;Bonus&quot;, 0, 0)
                        ) / 100
                    )
                i = cache.DNSM.AlchBubbles
                <i>i.M9</i> = cache.DNSM.AlchBubbles.M9
                    * cache.DNSM.CalcTalentDN2
                    * (
                        1
                        + (
                            Summoning(&quot;GrimoireUpgBonus&quot;, 17, 0)
                            + GetSetBonus(&quot;TROLL_SET&quot;, &quot;Bonus&quot;, 0, 0)
                        ) / 100
                    )
                i = cache.DNSM.AlchBubbles
                <i>i.W10AllCharz</i> = cache.DNSM.AlchBubbles.W10AllCharz
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                <i>i.A10AllCharz</i> = cache.DNSM.AlchBubbles.A10AllCharz
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                <i>i.M10AllCharz</i> = cache.DNSM.AlchBubbles.M10AllCharz
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM
                <i>i.CalcTalentDN2</i> = max(1, floor((save.Lv0[0] - 500) / 10))
                i = cache.DNSM.AlchBubbles
                <i>i.W7</i> = cache.DNSM.AlchBubbles.W7
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                <i>i.A8</i> = cache.DNSM.AlchBubbles.A8
                    * cache.DNSM.CalcTalentDN2
                i = cache.DNSM.AlchBubbles
                <i>i.M7</i> = cache.DNSM.AlchBubbles.M7
                    * cache.DNSM.CalcTalentDN2
                cache.DNSM.CalcTalentDN1 = 0
                cache.DNSM.CalcTalentDN2 = 0
                cache.DNSM.CalcTalentDN3 = 0
                <i>o</i> = save.PlayerDATABASE
                <i>o</i> = keys(<i>o</i>)
                <i>u</i> = len(<i>o</i>)
                g = 0
                while g &lt; u:
                    d = <i>o</i>[g++]
                    if save.PlayerDATABASE[str(d)].CharacterClass &gt;= 6:
                        if save.PlayerDATABASE[str(d)].CharacterClass &lt; 18:
                            i = cache.DNSM
                            <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + save.PlayerDATABASE[str(d)].Lv0[0]
                        elif save.PlayerDATABASE[str(d)].CharacterClass &lt; 30:
                            R = cache.DNSM
                            R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + save.PlayerDATABASE[str(d)].Lv0[0]
                        elif save.PlayerDATABASE[str(d)].CharacterClass &lt; 42:
                            i = cache.DNSM
                            <i>i.CalcTalentDN3</i> = cache.DNSM.CalcTalentDN3 + save.PlayerDATABASE[str(d)].Lv0[0]
                i = cache.DNSM.AlchBubbles
                <i>i.W9AllCharz</i> = cache.DNSM.AlchBubbles.W9AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN1
                        / (cache.DNSM.CalcTalentDN1 + 1000)
                    )
                i = cache.DNSM.AlchBubbles
                <i>i.A7AllCharz</i> = cache.DNSM.AlchBubbles.A7AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN2
                        / (cache.DNSM.CalcTalentDN2 + 1000)
                    )
                i = cache.DNSM.AlchBubbles
                <i>i.M8AllCharz</i> = cache.DNSM.AlchBubbles.M8AllCharz
                    * (
                        1 + 4
                        * cache.DNSM.CalcTalentDN3
… 26 unchanged lines
                    cache.DNSM.AlchBubbles.A5 = 0
                    cache.DNSM.AlchBubbles.A6 = 0
                cache.DNSM.CalcTalentDN1 = 0
                <i>o</i> = save.PlayerDATABASE
                <i>o</i> = keys(<i>o</i>)
                <i>u</i> = len(<i>o</i>)
                g = 0
                while g &lt; u:
                    d = <i>o</i>[g++]
                    for index9 in range(13):
                        if save.PlayerDATABASE[str(d)].KillsLeft2Advance[251 + index9][0] &lt; 1:
                            i = cache.DNSM
                            <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + 1
                i = cache.DNSM.AlchBubbles
                <i>i.Y6</i> = cache.DNSM.AlchBubbles.Y6
                    * cache.DNSM.CalcTalentDN1
                i = cache.DNSM
                s = new StringMap()
                <i>i.AlchVials</i> = <i>s</i>
                for <i>temp</i> in range(len(CustomLists.AlchemyDescription[4])):
                    i = cache.DNSM.AlchVials
                    N = str(CustomLists.AlchemyDescription[4][<i>temp</i>][11])
                    <i>s</i> = CauldronStats(&quot;VialBonus&quot;, 4, <i>temp</i>, 0)
                    R = cache.DNSM.AlchVials
                    y = <i>s</i> + R[str(CustomLists.AlchemyDescription[4][<i>temp</i>][11])]
                    i[N] = y
            if e == -3:
                i = cache.DNSM
                s = new StringMap()
                <i>i.FamBonusQTYs</i> = <i>s</i>
                <i>o</i> = save.PlayerDATABASE
                <i>o</i> = keys(<i>o</i>)
                <i>u</i> = len(<i>o</i>)
                g = 0
                while g &lt; u:
                    d = <i>o</i>[g++]
                    cache.DNSM.CalcTalentDT1 = d
                    if cache.DNSM.CalcTalentDT1 == save.UserInfo[0]:
                        i = cache.DNSM
                        <i>i.CalcTalentDN1</i> = save.Lv0[0]
                        R = cache.DNSM
                        R.CalcTalentDL1 = ReturnClasses(save.CharacterClass)
                    else:
                        i = cache.DNSM
                        R = save.PlayerDATABASE
                        <i>i.CalcTalentDN1</i> = R[str(cache.DNSM.CalcTalentDT1)].Lv0[0]
                        A = cache.DNSM
                        R = save.PlayerDATABASE
                        s = ReturnClasses(R[str(cache.DNSM.CalcTalentDT1)].CharacterClass)
… 35 unchanged lines
                                i[G] = cache.DNSM.CalcTalentDL2
            if e == -4:
                i = cache.DNSM
                <i>i.CardBonusS</i> = new StringMap()
                s = []
                i = cache.DNSM
                cache.DNSM.CardBonusSdl = s
                if null != save.Cards[2]
                    and null != save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]:
                    for <i>temp</i> in range(10):
                        if &quot;B&quot; != save.Cards[2][<i>temp</i>]:
                            i = cache.DNSM
                            R = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                            <i>i.CardBonusSdl</i> = R[str(save.Cards[2][<i>temp</i>])]
                            if <i>temp</i> == 0
                                and chipBonuses(&quot;card1&quot;) == 1
                                or <i>temp</i> == 7
                                and chipBonuses(&quot;card2&quot;) == 1:
                                i = cache.DNSM.CardBonusS
                                b = str(cache.DNSM.CardBonusSdl[3])
                                s = 2
                                    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        &quot;CardLv&quot;,
                                        str(save.Cards[2][<i>temp</i>])
                                    )
                                    * cache.DNSM.CardBonusSdl[4]
                                R = cache.DNSM.CardBonusS
… 5 unchanged lines
                                s = (1 + Thingies(&quot;LegendPTS_bonus&quot;, 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        &quot;CardLv&quot;,
                                        str(save.Cards[2][<i>temp</i>])
                                    )
                                    * cache.DNSM.CardBonusSdl[4]
                                R = cache.DNSM.CardBonusS
                                b = s + R[str(cache.DNSM.CardBonusSdl[3])]
                                A[y] = b
                    i = cache.DNSM
                    s = FirebaseStorage.deepCopyMap(cache.DNSM.CardBonusS)
                    <i>i.CardBonusS_old</i> = <i>s</i>
                    if RiftStuff(&quot;RiftSkillBonus,0&quot;, 2) &gt; 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[24])] = 0
… 54 unchanged lines
                    if Summoning(&quot;VaultUpgBonus&quot;, 44, 0) &gt; 0.1:
                        i = cache.DNSM.CardBonusS
                        i[str(CustomMaps.IDforCardBonus[12])] = 0
                    <i>o</i> = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                    <i>o</i> = keys(<i>o</i>)
                    <i>u</i> = len(<i>o</i>)
                    g = 0
                    while g &lt; u:
                        d = <i>o</i>[g++]
                        i = cache.DNSM
                        s = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45][str(d)]
                        <i>i.CardBonusSdl</i> = <i>s</i>
                        if &quot;Mining&quot; in str(cache.DNSM.CardBonusSdl[3])
                            and RiftStuff(&quot;RiftSkillBonus,0&quot;, 2) &gt; 0.1:
                            R = cache.DNSM.CardBonusS
… 54 unchanged lines
                            R = str(cache.DNSM.CardBonusSdl[3])
                            d = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            <i>temp</i> = cache.DNSM.CardBonusS
                            d += <i>temp</i>[str(cache.DNSM.CardBonusSdl[3])]
                            r[R] = d
                        elif &quot;+{%_Card_Drop_Chance&quot; == cache.DNSM.CardBonusSdl[3]
                            and Summoning(&quot;VaultUpgBonus&quot;, 44, 0) &gt; 0.1:
                            r = cache.DNSM.CardBonusS
                            <i>temp</i> = str(cache.DNSM.CardBonusSdl[3])
                            d = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * cache.DNSM.CardBonusSdl[4]
                            R = cache.DNSM.CardBonusS
                            d += R[str(cache.DNSM.CardBonusSdl[3])]
                            <i>r</i>[<i>temp</i>] = d
            if e == -6:
                i = cache.DNSM
                s = new StringMap()
                <i>i.MealBonusesS</i> = <i>s</i>
                for index11 in range(74): # walks save.Ribbon[28..101]
                    MealINFO_entry = str(CustomLists.MealINFO[index11][5])
                    if &quot;PxLine&quot; == CustomLists.MealINFO[index11][5]:
… 20 unchanged lines
                        i[N] = b
            if e == -7:
                i = cache.DNSM
                <i>i.LabMFbonuses</i> = new StringMap()
                i = cache.DNSM.LabMFbonuses
                s = MainframeBonus(100)
                i[100] = s
                for <i>temp</i> in range(len(CustomLists.JewelDesc)):
                    i = cache.DNSM.LabMFbonuses
                    <i>i</i>[str((100 + <i>temp</i>))] = MainframeBonus(100 + <i>temp</i>)
                d = len(CustomLists.LabMainBonus)
                for <i>temp</i> in range(d):
                    i = cache.DNSM.LabMFbonuses
                    <i>i</i>[str(<i>temp</i>)] = MainframeBonus(<i>temp</i>)
                cache.DNSM.LabMFbonuses.YES = 1
                if cache.DNSM.LabMFbonuses[114] &gt; 0:
                    cache.DNSM.CalcTalentDN2 = 0
                    for index12 in range(10):
                        cache.DNSM.CalcTalentDN1 = index12
                        if save.Cooking[index12][0] == 0:
                            break
                        i = cache.DNSM
                        <i>i.CalcTalentDN2</i> = cache.DNSM.CalcTalentDN2 + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][6]
                        R = cache.DNSM
                        R.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][7]
                        i = cache.DNSM
                        <i>i.CalcTalentDN2</i> = cache.DNSM.CalcTalentDN2 + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][8]
                    i = cache.DNSM.LabMFbonuses
                    i[114] = cache.DNSM.LabMFbonuses[114]
                        * floor((cache.DNSM.CalcTalentDN2 + 0.5) / 25)
                if cache.DNSM.LabMFbonuses[9] &gt; 0:
                    s = CustomLists.MapAFKtarget.indexOf(&quot;mushG&quot;)
                    save.DummyNumber3 = s
                    save.DummyNumber4 = 0
                    if save.DummyNumber3 &gt;= 0:
                        save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0] - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        <i>o</i> = save.PlayerDATABASE
                        <i>o</i> = keys(<i>o</i>)
                        <i>u</i> = len(<i>o</i>)
                        g = 0
                        while g &lt; u:
                            d = <i>o</i>[g++]
                            if save.UserInfo[0] != d:
                                R = Engine.engine
                                save.DummyNumber4 += (
… 12 unchanged lines
                cache.DNSM.LabMFbonuses.GrStk = 0
                if cache.DNSM.LabMFbonuses[11] &gt; 0:
                    i = cache.DNSM.LabMFbonuses
                    <i>i.GrStk</i> = len(save.GreenStacks)
                i = cache.DNSM.LabMFbonuses
                i[11] = cache.DNSM.LabMFbonuses[11]
                    * len(save.GreenStacks)
            if e == -9:
                i = cache.DNSM
                <i>i.InitArtiBonz</i> = Sailing(&quot;ArtifactBonus&quot;, -1, 0)
                i = cache.DNSM
                <i>i.random39</i> = TalentEnh(-1)
                i = cache.DNSM
                <i>i.random39</i> = RiftStuff(&quot;skillLvRanks&quot;, 0)
        if e == 31:
            return Talent(1, 31 = SKILLAGE DAMAGE)
                * floor(cache.DNSM.CalcTalentMAP[31] / 5)
… 20 unchanged lines
            if b &gt;= 2.25 * i[save.AFKtarget].Defence:
                for index13 in range(6): # walks save.Refinery[3..8]
                    i = cache.DNSM
                    <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + save.Refinery[3 + index13][1]
                return cache.DNSM.CalcTalentDN1
            return 0
        if e == 146:
… 22 unchanged lines
            for index14 in range(len(save.GetPlayersUsernames)):
                if save.GetPlayersUsernames[index14] == save.UserInfo[0]:
                    i = cache.DNSM
                    <i>i.CalcTalentDN1</i> = cache.DNSM.CalcTalentDN1 + Talent(
                        1, 493 = SHARING SOME SMARTS
                    )
                elif save.CauldronJobs[1][index14] + 1 == save.CauldronJobs[1][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] + 1:
… 39 unchanged lines
                    s = PlayerAccTot()
                    R = save.MonsterDefinitionsGET
                    y = getLOG(s - 1.5 * R[save.AFKtarget].Defence)
                    <i>i.CalcTalentDN1</i> = y
                i = cache.DNSM.CalcTalentMAP
                i[645] = cache.DNSM.CalcTalentDN1
            return Talent(1, e)
… 9 unchanged lines
    i = CustomLists
    if &quot;ItemToCraftNAME&quot; not in i:
        i = CustomLists
        <i>i.ItemToCraftNAME</i> = CustomLists.ItemToCraftNAME()
    i = CustomLists
    if &quot;ItemToCraftCostTYPE&quot; not in i:
        i = CustomLists
        <i>i.ItemToCraftCostTYPE</i> = CustomLists.ItemToCraftCostTYPE()
    if len(save.ItemDefinitionsGET) == 0:
        save.ItemDefinitionsGET = FirebaseStorage.deepCopyMap(ItemDefinitions.get())
        R = Engine.engine
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions2.get())
        <i>o</i> = save.DummyMap
        <i>o</i> = keys(<i>o</i>)
        <i>u</i> = len(<i>o</i>)
        g = 0
        while g &lt; u:
            d = <i>o</i>[g++]
            i = save.ItemDefinitionsGET
            i[str(d)] = save.DummyMap[str(d)]
        save.DummyMap = new StringMap()
        R = Engine.engine
        save.DummyMap = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
        <i>o</i> = save.DummyMap
        <i>o</i> = keys(<i>o</i>)
        <i>u</i> = len(<i>o</i>)
        g = 0
        while g &lt; u:
            d = <i>o</i>[g++]
            i = save.ItemDefinitionsGET
            i[str(d)] = save.DummyMap[str(d)]
        save.DummyMap = new StringMap()
        ActionBlock(&quot;InitItemDefinitions&quot;, &quot;no&quot;, 0, 0)
    if Language() &gt;= 0:
        i = CustomLists
        <i>i.ItemNamesLANG</i> = LanguageLists2.ItemNamesLANG()
        <i>o</i> = save.ItemDefinitionsGET
        <i>o</i> = keys(<i>o</i>)
        <i>u</i> = len(<i>o</i>)
        g = 0
        while g &lt; u:
            d = <i>o</i>[g++]
            i = cache.DNSM
            <i>i.ItemLangNameDN</i> = CustomLists.ItemNamesLANG[0].indexOf(save.ItemDefinitionsGET[str(d)].displayName)
            if cache.DNSM.ItemLangNameDN &gt;= 0:
                R = save.ItemDefinitionsGET[str(d)]
                R.displayName = CustomLists.ItemNamesLANG[floor(Language() + 1)][floor(cache.DNSM.ItemLangNameDN)]
    i = cache.DNSM
    <i>i.ItemzzSellPricesz</i> = new StringMap()
    for index15 in range(len(CustomLists.ItemToCraftNAME)):
        cache.DNSM.CalcTalentDN1 = index15
        for index16 in range(len(CustomLists.ItemToCraftNAME[floor(cache.DNSM.CalcTalentDN1)])):
            cache.DNSM.CalcTalentDN2 = index16
            cache.DNSM.CalcTalentDN3 = 0
            i = cache.DNSM
            <i>i.CalcTalentDL1</i> = CustomLists.ItemToCraftCostTYPE[floor(cache.DNSM.CalcTalentDN1)][floor(cache.DNSM.CalcTalentDN2)]
            for index17 in range(len(cache.DNSM.CalcTalentDL1)):
                R = cache.DNSM
                R.CalcTalentDN3 = cache.DNSM.CalcTalentDN3 + RunCodeOfTypeXforThingY(
… 8 unchanged lines
</pre>

</details>
