# TalentCalc

1.22 → 1.23. *1 changed.*

### `TalentCalc`

*the change could not be isolated to a term, so the rule is shown whole.*


<details><summary>the whole rule</summary>

<pre>
<s>CardBonusSdl_entry2 = cache.DNSM.CardBonusSdl[4]</s>
<s>CardBonusSdl_entry = str(cache.DNSM.CardBonusSdl[3])</s>
t = cache.DNSM
if cache.DNSM.TotStatMAP is not set:
    t = cache.DNSM
… 61 unchanged lines
                if not (save.OptionsListAccount[89] &gt;= CustomLists.RANDOlist[53][r]):
                    break
                cache.DNSM.CalcTalentMAP.arena = r + 1
            <b>cache.DNSM.CalcTalentMAP.arenaCruc = 0</b>
            <b>if MenagerieStuff(&quot;UnlockOwned&quot;, 8, 0) == 1:</b>
                <b>for index in range(16):</b>
                    <b>if save.OptionsListAccount[628] &lt; CustomLists.RANDOlist[115][index]:</b>
                        <b>break</b>
                    <b>cache.DNSM.CalcTalentMAP.arenaCruc = index + 1</b>
            cache.DNSM.CalcTalentDN1 = 1000
            s = 0
            while s &lt; 9:
                <b>r = s</b>
                <b>s += 1</b>
                if (not (r <s>= s++</s>&gt; 8) or save.KillsLeft2Advance[100][0] &lt; 1)
                    and save.Lv0[r + 1] &lt; cache.DNSM.CalcTalentDN1:
                    t = cache.DNSM
                    t.CalcTalentDN1 = save.Lv0[r + 1]
… 11 unchanged lines
                cache.DNSM.CalcTalentDL2z.push(0)
            cache.DNSM.CalcTalentDT1 = &quot;No&quot;
            temp = save.PlayerDATABASE
            <s>o = len(</s>temp = keys(temp)
            <b>o = len(temp</b>)
            g = 0
            while g &lt; o:
                d = temp[g++]
                if save.PlayerDATABASE[str(d)].CharacterClass &gt;= 3
                    and save.PlayerDATABASE[str(d)].CharacterClass &lt; 6:
                    cache.DNSM.CalcTalentDT1 = d
            if &quot;No&quot; != cache.DNSM.CalcTalentDT1
                and cache.DNSM.CalcTalentDT1 != save.UserInfo[0]:
                for <i>index2</i> in range(9): # walks save.Lv0[1..9]
                    b = save.Lv0[<i>index2</i> + 1]
                    t = save.PlayerDATABASE
                    if b &lt; t[str(cache.DNSM.CalcTalentDT1)].Lv0[<i>index2</i> + 1]:
                        temp = cache.DNSM.CalcTalentDLz
                        o = str(CustomLists.TalentDescriptions[42][1][2])
                        g = CustomLists.TalentDescriptions[42][1][0]
                        d = CustomLists.TalentDescriptions[42][1][1]
                        y = save.PlayerDATABASE
                        temp[<i>index2</i>] = ArbitraryCode5Inputs(o, g, d, y[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0)
                        temp = cache.DNSM.CalcTalentDL2z
                        o = str(CustomLists.TalentDescriptions[43][1][2])
                        g = CustomLists.TalentDescriptions[43][1][0]
                        d = CustomLists.TalentDescriptions[43][1][1]
                        t = save.PlayerDATABASE
                        temp[<i>index2</i>] = ArbitraryCode5Inputs(o, g, d, t[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0)
            elif cache.DNSM.CalcTalentDT1 == save.UserInfo[0]
                and save.CharacterClass &gt;= 3
                and save.CharacterClass &lt; 6:
                for <i>index3</i> in range(9):
                    if TalentEnh(42 = LEFT HAND OF LEARNING) == 1:
                        b = cache.DNSM.CalcTalentDLz
                        temp = str(CustomLists.TalentDescriptions[42][1][2])
                        o = CustomLists.TalentDescriptions[42][1][0]
                        g = CustomLists.TalentDescriptions[42][1][1]
                        t = save.PlayerDATABASE
                        b[<i>index3</i>] = 2
                            * ArbitraryCode5Inputs(
                                temp, o, g,
                                t[str(cache.DNSM.CalcTalentDT1)].SkillLevels[42], 0, 0
… 4 unchanged lines
                        o = CustomLists.TalentDescriptions[43][1][0]
                        g = CustomLists.TalentDescriptions[43][1][1]
                        y = save.PlayerDATABASE
                        d[<i>index3</i>] = 2
                            * ArbitraryCode5Inputs(
                                temp, o, g,
                                y[str(cache.DNSM.CalcTalentDT1)].SkillLevels[43], 0, 0
… 4 unchanged lines
            t[43] = cache.DNSM.CalcTalentDL2z
            cache.DNSM.CalcTalentDN1 = 0
            temp = save.PlayerDATABASE
            <s>o = len(</s>temp = keys(temp)
            <b>o = len(temp</b>)
            g = 0
            while g &lt; o:
                d = temp[g++]
… 16 unchanged lines
            cache.DNSM.CalcTalentDN4 = 0
            cache.DNSM.CalcTalentDT1 = &quot;No&quot;
            temp = save.PlayerDATABASE
            <s>o = len(</s>temp = keys(temp)
            <b>o = len(temp</b>)
            g = 0
            while g &lt; o:
                d = temp[g++]
… 62 unchanged lines
            cache.DNSM.CalcTalentDN1 = 0
            for r in range(3):
                cache.DNSM.CalcTalentDN2 = r
                for <i>index4</i> in range(len(save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)])):
                    if save.StampLevelMAX[floor(cache.DNSM.CalcTalentDN2)][<i>index4</i>] &gt; 0.5:
                        t = cache.DNSM
                        t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
            t = cache.DNSM.CalcTalentMAP
… 15 unchanged lines
            cache.DNSM.CalcTalentMAP[616] = 0
            cache.DNSM.CalcTalentMAP[620] = 0
            temp = save.PlayerDATABASE
            <s>o = len(</s>temp = keys(temp)
            <b>o = len(temp</b>)
            g = 0
            while g &lt; o:
                d = temp[g++]
… 11 unchanged lines
            cache.DNSM.CalcTalentMAP[650] = 0
            for r in range(5):
                cache.DNSM.CalcTalentDN1 = r
                for <i>index5</i> in range(len(CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)])):
                    if CustomLists.RANDOlist[floor(82 + cache.DNSM.CalcTalentDN1)][<i>index5</i>] in save.Cards[1]:
                        t = cache.DNSM.CalcTalentMAP
                        t[650] = cache.DNSM.CalcTalentMAP[650] + 1
            cache.DNSM.CalcTalentMAP[656] = 0
            if &quot;Tutorial&quot; not in getCurrentSceneName():
                for <i>index6</i> in range(len(CustomLists.DreamChallenge)):
                    if save.WeeklyBoss[&quot;d_&quot; + <i>index6</i>] == -1:
                        t = cache.DNSM.CalcTalentMAP
                        t[656] = cache.DNSM.CalcTalentMAP[656] + 1
            t = cache.DNSM
            i = new StringMap()
            t.BoxRewards = i
            d = len(CustomLists.PostOffUpgradeInfo)
            for r in range(d):
                cache.DNSM.CalcTalentDN3 = r
                for <i>index7</i> in range(3):
                    t = cache.DNSM.BoxRewards
                    R = str(CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.CalcTalentDN3)][16 + <i>index7</i>])
                    i = PostOfficeINFO(
                        &quot;BonusAmount&quot;,
                        cache.DNSM.CalcTalentDN3, str(<i>index7</i>)
                    )
                    y = cache.DNSM.BoxRewards
                    A = i + y[str(CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.CalcTalentDN3)][16 + <i>index7</i>])]
                    t[R] = A
            if e == -2:
                t = cache.DNSM
                i = new StringMap()
                t.AlchBubbles = i
                for r in range(4):
                    cache.DNSM.CalcTalentDN2 = r
                    for I in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        <s>y = Engine.engine</s>
                        i = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][I][15])
                        <i>save.DummyText</i> = i
                        if (Companions(4 = Sheepie) == 1 or &quot;ACTIVE&quot; in save.DummyText and save.Number2Letter[floor(cache.DNSM.CalcTalentDN2)] + str(I) in save.CauldronBubbles[save.GetPlayersUsernames.indexOf(save.UserInfo[0])] or &quot;ACTIVE&quot; not in save.DummyText)
                            and save.CauldronInfo[floor(cache.DNSM.CalcTalentDN2)][I] &gt; 0:
                            t = cache.DNSM.AlchBubbles
… 57 unchanged lines
                                    b[R] = i
                for r in range(4):
                    cache.DNSM.CalcTalentDN2 = r
                    for <i>index8</i> in range(len(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)])):
                        <s>y = Engine.engine</s>i = str(CustomLists.AlchemyDescription[floor(cache.DNSM.CalcTalentDN2)][<i>index8</i>][15])
                        <i>save.DummyText</i> = i
                        if cache.DNSM.CalcTalentDN2 == 0:
                            if not (<i>index8</i> != 0
                                and <i>index8</i> != 2
                                and <i>index8</i> != 4
                                and <i>index8</i> != 7
                                and <i>index8</i> != 14):
                                t = cache.DNSM.AlchBubbles
                                R = save.DummyText
                                y = cache.DNSM.AlchBubbles
                                A = y[save.DummyText]
                                    * max(1, cache.DNSM.AlchBubbles.MultiOr)
                                t[R] = A
                        elif cache.DNSM.CalcTalentDN2 == 1:
                            if not (<i>index8</i> != 0
                                and <i>index8</i> != 6
                                and <i>index8</i> != 9
                                and <i>index8</i> != 12
                                and <i>index8</i> != 14):
                                t = cache.DNSM.AlchBubbles
                                R = save.DummyText
                                y = cache.DNSM.AlchBubbles
                                i = y[save.DummyText]
                                    * max(1, cache.DNSM.AlchBubbles.MultiGr)
                                t[R] = i
                        elif not (cache.DNSM.CalcTalentDN2 != 2
                            or <i>index8</i> != 0
                            and <i>index8</i> != 2
                            and <i>index8</i> != 6
                            and <i>index8</i> != 12
                            and <i>index8</i> != 14):
                            G = cache.DNSM.AlchBubbles
                            t = save.DummyText
                            y = cache.DNSM.AlchBubbles
… 81 unchanged lines
                cache.DNSM.CalcTalentDN2 = 0
                cache.DNSM.CalcTalentDN3 = 0
                temp = save.PlayerDATABASE
                <s>o = len(</s>temp = keys(temp)
                <b>o = len(temp</b>)
                g = 0
                while g &lt; o:
                    d = temp[g++]
… 56 unchanged lines
                    cache.DNSM.AlchBubbles.A6 = 0
                cache.DNSM.CalcTalentDN1 = 0
                temp = save.PlayerDATABASE
                <s>o = len(</s>temp = keys(temp)
                <b>o = len(temp</b>)
                g = 0
                while g &lt; o:
                    d = temp[g++]
                    for <i>index9</i> in range(13):
                        if save.PlayerDATABASE[str(d)].KillsLeft2Advance[251 + <i>index9</i>][0] &lt; 1:
                            t = cache.DNSM
                            t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + 1
                t = cache.DNSM.AlchBubbles
… 14 unchanged lines
                i = new StringMap()
                t.FamBonusQTYs = i
                temp = save.PlayerDATABASE
                <s>o = len(</s>temp = keys(temp)
                <b>o = len(temp</b>)
                g = 0
                while g &lt; o:
                    d = temp[g++]
… 11 unchanged lines
                        y = save.PlayerDATABASE
                        i = ReturnClasses(y[str(cache.DNSM.CalcTalentDT1)].CharacterClass)
                        G.CalcTalentDL1 = i
                    for <i>index10</i> in range(len(cache.DNSM.CalcTalentDL1)):
                        cache.DNSM.CalcTalentDN2 = <i>index10</i>
                        for I in range(2):
                            R = cache.DNSM
                            R.CalcTalentDN3 = FamilyBonsuesREAL(
… 27 unchanged lines
                                    * cache.DNSM.CalcTalentDL1[floor(cache.DNSM.CalcTalentDN2)]
                                ) + &quot;list&quot;
                                t[I] = cache.DNSM.CalcTalentDL2
            if e == -4<i>:</i>
                t = cache.DNSM
                <i>t.CardBonusS</i> = new StringMap()
                <s>, t.CardBonusS = i,</s>i = []
                <s>,</s>t = <b>cache.DNSM</b>
                cache.DNSM.CardBonusSdl = i
                <i>if</i> null != save.Cards[2]
                    and null != save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]<s>)</s>:
                    for r in range(10):
                        if &quot;B&quot; != save.Cards[2][r]:
                            t = cache.DNSM
… 4 unchanged lines
                                or r == 7
                                and chipBonuses(&quot;card2&quot;) == 1:
                                t = cache.DNSM.CardBonusS
                                b = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                                i = 2
                                    * (1 + Thingies(&quot;LegendPTS_bonus&quot;, 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        &quot;CardLv&quot;,
                                        str(save.Cards[2][r])
                                    )
                                    * <i>cache.DNSM.CardBonusSdl[4]</i>
                                y = cache.DNSM.CardBonusS
                                A = i + y[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                                t[b] = A
                            else:
                                G = cache.DNSM.CardBonusS
                                A = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                                i = (1 + Thingies(&quot;LegendPTS_bonus&quot;, 21, 0) / 100)
                                    * RunCodeOfTypeXforThingY(
                                        &quot;CardLv&quot;,
                                        str(save.Cards[2][r])
                                    )
                                    * <i>cache.DNSM.CardBonusSdl[4]</i>
                                y = cache.DNSM.CardBonusS
                                b = i + y[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                                G[A] = b
                    t = cache.DNSM
                    i = FirebaseStorage.deepCopyMap(cache.DNSM.CardBonusS)
… 59 unchanged lines
                        t = cache.DNSM.CardBonusS
                        t[str(CustomMaps.IDforCardBonus[12])] = 0
                    temp = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                    <s>o = len(</s>temp = keys(temp)
                    <b>o = len(temp</b>)
                    g = 0
                    while g &lt; o:
                        d = temp[g++]
                        t = cache.DNSM
                        i = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45][str(d)]
                        t.CardBonusSdl = i
                        if &quot;Mining&quot; in <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            and RiftStuff(&quot;RiftSkillBonus,0&quot;, 2) &gt; 0.1:
                            y = cache.DNSM.CardBonusS
                            R = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            A = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            t = cache.DNSM.CardBonusS
                            i = A + t[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            y[R] = i
                        elif &quot;Choppin&quot; in <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            and RiftStuff(&quot;RiftSkillBonus,2&quot;, 2) &gt; 0.1:
                            y = cache.DNSM.CardBonusS
                            R = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            b = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            G = cache.DNSM.CardBonusS
                            G = b + G[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            y[R] = G
                        elif &quot;Fishing&quot; in <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            and RiftStuff(&quot;RiftSkillBonus,3&quot;, 2) &gt; 0.1:
                            y = cache.DNSM.CardBonusS
                            t = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            i = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            R = cache.DNSM.CardBonusS
                            I = i + R[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            y[t] = I
                        elif &quot;Catching&quot; in <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            and RiftStuff(&quot;RiftSkillBonus,5&quot;, 2) &gt; 0.1:
                            y = cache.DNSM.CardBonusS
                            I = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            i = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            b = cache.DNSM.CardBonusS
                            b = i + b[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            y[I] = b
                        elif (&quot;Trapping&quot; in <i>str(cache.DNSM.CardBonusSdl[3])</i> or &quot;+{%_Shiny_Critter_Chance&quot; == cache.DNSM.CardBonusSdl[3])
                            and RiftStuff(&quot;RiftSkillBonus,6&quot;, 2) &gt; 0.1:
                            y = cache.DNSM.CardBonusS
                            I = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            s = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            t = cache.DNSM.CardBonusS
                            s += t[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            y[I] = s
                        elif (&quot;+{%_Charge_Rate&quot; == cache.DNSM.CardBonusSdl[3] or &quot;+{_Starting_Pts_in_Worship&quot; == cache.DNSM.CardBonusSdl[3] or &quot;+{%_Max_Charge&quot; == cache.DNSM.CardBonusSdl[3])
                            and RiftStuff(&quot;RiftSkillBonus,8&quot;, 2) &gt; 0.1:
                            b = cache.DNSM.CardBonusS
                            I = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            s = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            t = cache.DNSM.CardBonusS
                            s += t[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            b[I] = s
                        elif &quot;Spelunking&quot; in <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            and RiftStuff(&quot;RiftSkillBonus,18&quot;, 2) &gt; 0.1:
                            s = cache.DNSM.CardBonusS
                            y = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            d = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            r = cache.DNSM.CardBonusS
                            d += r[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            s[y] = d
                        elif &quot;+{%_Card_Drop_Chance&quot; == cache.DNSM.CardBonusSdl[3]
                            and Summoning(&quot;VaultUpgBonus&quot;, 44, 0) &gt; 0.1:
                            s = cache.DNSM.CardBonusS
                            r = <i>str(cache.DNSM.CardBonusSdl[3])</i>
                            d = RunCodeOfTypeXforThingY(&quot;CardLv&quot;, str(d))
                                * <i>cache.DNSM.CardBonusSdl[4]</i>
                            y = cache.DNSM.CardBonusS
                            d += y[<i>str(cache.DNSM.CardBonusSdl[3</i>]<b>)]</b>
                            s[r] = d
            if e == -6:
                t = cache.DNSM
                i = new StringMap()
                t.MealBonusesS = i
                for <i>index11</i> in range(74): # walks save.Ribbon[28..101]
                    MealINFO_entry = str(CustomLists.MealINFO[<i>index11</i>][5])
                    if &quot;PxLine&quot; == CustomLists.MealINFO[<i>index11</i>][5]:
                        t = cache.DNSM.MealBonusesS
                        R = MealINFO_entry
                        i = save.Meals[0][<i>index11</i>]
                            * CustomLists.MealINFO[<i>index11</i>][2]
                        y = cache.DNSM.MealBonusesS
                        A = i + y[MealINFO_entry]
                        t[R] = A
                    else:
                        t = cache.DNSM.MealBonusesS
                        R = MealINFO_entry
                        i = Summoning2(&quot;BonusMultiCook&quot;, <i>index11</i>, 0)
                            * CookingR(&quot;CookingMealBonusMultioo&quot;, 0, 0)
                            * Summoning(
                                &quot;RibbonBonus&quot;,
                                save.Ribbon[round(28 + <i>index11</i>)], 0
                            )
                            * save.Meals[0][<i>index11</i>]
                            * CustomLists.MealINFO[<i>index11</i>][2]
                        y = cache.DNSM.MealBonusesS
                        b = i + y[MealINFO_entry]
                        t[R] = b
… 13 unchanged lines
                cache.DNSM.LabMFbonuses.YES = 1
                if cache.DNSM.LabMFbonuses[114] &gt; 0:
                    cache.DNSM.CalcTalentDN2 = 0
                    for <i>index12</i> in range(10):
                        cache.DNSM.CalcTalentDN1 = <i>index12</i>
                        if save.Cooking[<i>index12</i>][0] == 0:
                            break
                        t = cache.DNSM
                        t.CalcTalentDN2 = cache.DNSM.CalcTalentDN2 + save.Cooking[floor(cache.DNSM.CalcTalentDN1)][6]
… 5 unchanged lines
                    t[114] = cache.DNSM.LabMFbonuses[114]
                        * floor((cache.DNSM.CalcTalentDN2 + 0.5) / 25)
                if cache.DNSM.LabMFbonuses[9] &gt; 0:
                    <s>y = Engine.engine</s>
                    i = CustomLists.MapAFKtarget.indexOf(&quot;mushG&quot;)
                    <i>save.DummyNumber3</i> = i
                    <i>save.DummyNumber4</i> = 0
                    if save.DummyNumber3 &gt;= 0:
                        <i>save.DummyNumber4</i> = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0] - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        temp = save.PlayerDATABASE
                        <s>o = len(</s>temp = keys(temp)
                        <b>o = len(temp</b>)
                        g = 0
                        while g &lt; o:
                            d = temp[g++]
                            if save.UserInfo[0] != d:
                                y = Engine.engine
                                <s>y.gameAttributes.DummyNumber4 =</s>save.DummyNumber4 +<b>=</b> (
                                    CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                                    - save.PlayerDATABASE[str(d)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                                )
… 44 unchanged lines
            b = PlayerAccTot()
            t = save.MonsterDefinitionsGET
            if b &gt;= 2.25 * t[save.AFKtarget].Defence:
                for <i>index13</i> in range(6): # walks save.Refinery[3..8]
                    t = cache.DNSM
                    t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + save.Refinery[3 + <i>index13</i>][1]
                return cache.DNSM.CalcTalentDN1
            return 0
        if e == 146:
… 19 unchanged lines
                * cache.DNSM.CalcTalentMAP[485]
        if e == 493:
            cache.DNSM.CalcTalentDN1 = 0
            for <i>index14</i> in range(len(save.GetPlayersUsernames)):
                if save.GetPlayersUsernames[<i>index14</i>] == save.UserInfo[0]:
                    t = cache.DNSM
                    t.CalcTalentDN1 = cache.DNSM.CalcTalentDN1 + Talent(
                        1, 493 = SHARING SOME SMARTS
                    )
                elif save.CauldronJobs[1][<i>index14</i>] + 1 == save.CauldronJobs[1][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] + 1:
                    y = cache.DNSM
                    A = cache.DNSM.CalcTalentDN1
                    i = str(CustomLists.TalentDescriptions[493][1][2])
                    b = CustomLists.TalentDescriptions[493][1][0]
                    G = CustomLists.TalentDescriptions[493][1][1]
                    t = save.PlayerDATABASE
                    i = A + ArbitraryCode5Inputs(
                        i, b, G,
                        t[str(save.GetPlayersUsernames[<i>index14</i>])].SkillLevels[493], 0, 0
                    )
                    y.CalcTalentDN1 = i
            return cache.DNSM.CalcTalentDN1
… 49 unchanged lines
        t = CustomLists
        t.ItemToCraftCostTYPE = CustomLists.ItemToCraftCostTYPE()
    if len(save.ItemDefinitionsGET) == 0:
        <b>save.ItemDefinitionsGET = FirebaseStorage.deepCopyMap(ItemDefinitions.get())</b>
        y = Engine.engine
        <i>save.DummyMap</i> = FirebaseStorage.deepCopyMap(ItemDefinitions2.get())
        temp = save.DummyMap
        <s>o = len(</s>temp = keys(temp)
        <b>o = len(temp</b>)
        g = 0
        while g &lt; o:
            d = temp[g++]
            t = save.ItemDefinitionsGET
            t[str(d)] = save.DummyMap[str(d)]
        <b>save.DummyMap = new StringMap()</b>
        y = Engine.engine
        <i>save.DummyMap</i> = FirebaseStorage.deepCopyMap(ItemDefinitions3.get())
        temp = save.DummyMap
        <s>o = len(</s>temp = keys(temp)
        <b>o = len(temp</b>)
        g = 0
        while g &lt; o:
            d = temp[g++]
            t = save.ItemDefinitionsGET
            t[str(d)] = save.DummyMap[str(d)]
        <i>save.DummyMap</i> = new StringMap()
        ActionBlock(&quot;InitItemDefinitions&quot;, &quot;no&quot;, 0, 0)
    if Language() &gt;= 0:
        t = CustomLists
        t.ItemNamesLANG = LanguageLists2.ItemNamesLANG()
        temp = save.ItemDefinitionsGET
        <s>o = len(</s>temp = keys(temp)
        <b>o = len(temp</b>)
        g = 0
        while g &lt; o:
            d = temp[g++]
… 4 unchanged lines
                y.displayName = CustomLists.ItemNamesLANG[floor(Language() + 1)][floor(cache.DNSM.ItemLangNameDN)]
    t = cache.DNSM
    t.ItemzzSellPricesz = new StringMap()
    for <i>index15</i> in range(len(CustomLists.ItemToCraftNAME)):
        cache.DNSM.CalcTalentDN1 = <i>index15</i>
        for <i>index16</i> in range(len(CustomLists.ItemToCraftNAME[floor(cache.DNSM.CalcTalentDN1)])):
            cache.DNSM.CalcTalentDN2 = <i>index16</i>
            cache.DNSM.CalcTalentDN3 = 0
            t = cache.DNSM
            t.CalcTalentDL1 = CustomLists.ItemToCraftCostTYPE[floor(cache.DNSM.CalcTalentDN1)][floor(cache.DNSM.CalcTalentDN2)]
            for <i>index17</i> in range(len(cache.DNSM.CalcTalentDL1)):
                y = cache.DNSM
                y.CalcTalentDN3 = cache.DNSM.CalcTalentDN3 + RunCodeOfTypeXforThingY(
                    &quot;SellPrice&quot;,
                    str(cache.DNSM.CalcTalentDL1[<i>index17</i>][0])
                )
                    * cache.DNSM.CalcTalentDL1[<i>index17</i>][1]
            t = cache.DNSM.ItemzzSellPricesz
            R = str(CustomLists.ItemToCraftNAME[floor(cache.DNSM.CalcTalentDN1)][floor(cache.DNSM.CalcTalentDN2)])
            t[R] = cache.DNSM.CalcTalentDN3
return 1
</pre>

</details>
